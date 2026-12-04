# Code & Powered by: Octávio Filipe Pereira Gonçalves / CT7BFV
# © 2026 Octávio Filipe Pereira Gonçalves — Todos os direitos reservados
# Licença GPL v3 (https://www.gnu.org/licenses/gpl-3.0.pt-br.html | https://www.gnu.org/licenses/gpl-3.0.html.en)
# LogBeamOS Mobility: the catalogue of what is synchronised for each program and the engine that compares and
# copies it between the LogBeamOS installed on the PC and a LogBeamOS USB drive (idea of Bráulio Sousa, CT7APZ;
# decisions of the author, 28/11/2026). Used by mobility-raiz, as root; the window never gives it paths.
# - Each side ("pc", "pen") is a root folder: "/" for the PC and the mounted view of the drive (the drive's squashfs
#   with its "upper" layer on top, as the drive sees itself when it starts). Paths are logical: "casa:" (home),
#   "docs:", "desk:", "pics:" (the user's folders, by xdg user-dirs, so the language of each side does not matter)
#   and "wine:" (the user's Wine prefix, as wine-env.sh chooses it; inside Wine the user is always "logbeam").
# - Three-way, file by file, with one base per side: what that side had right after the last synchronisation, kept
#   in ~/.local/share/logbeamos/mobility/estado.json of that side. A file changed on one side only goes to the
#   other; a file changed on both sides is a conflict, decided by the user for the whole program. Logbooks are not
#   copied as files: their QSOs are joined (lb_mobility_qsos). The bases only count when both sides carry the same
#   pair mark; otherwise everything is compared as on the first time.
# - On the drive no symbolic link is followed: every parent of a path must be a real folder inside the drive, files
#   are opened with O_NOFOLLOW, and everything written gets the owner of that side's user.
# - Before a file is replaced or deleted, it goes to ~/.local/share/logbeamos/mobility/backups/<date> of that side
#   (the last 5 synchronisations are kept).
import datetime
import fnmatch
import glob
import hashlib
import json
import os
import re
import shutil
import sqlite3
import stat
import subprocess
import time
import uuid

import lb_mobility_qsos as qsos

VERSAO_ESTADO = 1
PASTA = ".local/share/logbeamos/mobility"
COPIAS_GUARDADAS = 5
WUSER = "logbeam"
MODELO_WINE = "opt/ham/wine"
LIMITE_TEXTO = 4 * 1024 * 1024
FOLGA_PEN = 64 * 1024 * 1024
PASTA_ADIF = "LogBeamOS Mobility"


def _p(chave, nome, itens, logbooks=(), registo=(), processos=(), excluir=(), defeito=True, aviso=None):
    return {"chave": chave, "nome": nome, "itens": list(itens), "logbooks": list(logbooks), "registo": list(registo),
            "processos": list(processos), "excluir": list(excluir), "defeito": defeito, "aviso": aviso}


# Items: (root, relative path, patterns kept inside a folder, or None for everything in it).
# Logbooks: (root, glob, type), type adif | log4om | n1mm | not1mm; the Log4OM ones come from its config.json.
# Processes: names as in /proc/<pid>/comm (15 characters at most), "wine" for any Wine program of the user, or
# "cmd:<word>" for a word of the command line (Python and Electron programs).
PROGRAMAS = [
    _p("wsjtx", "WSJT-X", [("casa", ".config/WSJT-X.ini", None), ("casa", ".local/share/WSJT-X", None)],
       logbooks=[("casa", ".local/share/WSJT-X/wsjtx_log.adi", "adif")], processos=["wsjtx", "jt9"],
       excluir=["*/wsjtx_syslog.log", "*/timer.out", "*.lock"]),
    _p("jtdx", "JTDX", [("casa", ".config/JTDX.ini", None), ("casa", ".local/share/JTDX", None)],
       logbooks=[("casa", ".local/share/JTDX/wsjtx_log.adi", "adif")], processos=["jtdx", "jt9"],
       excluir=["*.lock"]),
    _p("js8call", "JS8Call", [("casa", ".config/JS8Call.ini", None), ("casa", ".local/share/JS8Call", None)],
       logbooks=[("casa", ".local/share/JS8Call/js8call_log.adi", "adif")], processos=["js8call"],
       excluir=["*.lock"]),
    _p("decodium", "Decodium", [("casa", ".config/Decodium", None), ("casa", ".local/share/Decodium", None)],
       processos=["decodium"], excluir=["*.lock"]),
    _p("fldigi", "Fldigi", [("casa", ".fldigi", None)], logbooks=[("casa", ".fldigi/logs/*.adif", "adif")],
       processos=["fldigi"], excluir=["*/debug_log*.txt", "*/status_log.txt", "*.lock"]),
    _p("nbems", "Flmsg, Flamp, Flarq", [("casa", ".nbems", None)], processos=["flmsg", "flamp", "flarq"],
       excluir=["*/debug_log*.txt"]),
    _p("flrig", "Flrig", [("casa", ".flrig", None)], processos=["flrig"],
       excluir=["*/debug_log*.txt", "*/trace.txt"]),
    _p("qsstv", "QSSTV", [("casa", ".config/ON4QZ", None)], processos=["qsstv"]),
    _p("freedv", "FreeDV", [("casa", ".freedv", None), ("casa", ".config/freedv", None)], processos=["freedv"]),
    _p("qtel", "Qtel (EchoLink)", [("casa", ".config/SvxLink", None)], processos=["qtel"]),
    # LogBeamLink (EchoLink): the settings (favourites, alarms, agenda, refusal list) and the history of connections;
    # its activity log (.local/state) stays on each computer
    _p("logbeamlink", "LogBeamLink (EchoLink)", [("casa", ".config/logbeamlink", None),
                                                 ("casa", ".local/share/logbeamlink", None)],
       processos=["logbeamlink"], excluir=["*.toml.novo"]),
    _p("n1mm", "N1MM Logger+", [("docs", "N1MM Logger+", None)],
       logbooks=[("docs", "N1MM Logger+/**/*.s3db", "n1mm")], registo=["Software\\\\N1MM Logger+"],
       processos=["wine"], excluir=["*.s3db-journal", "*.s3db-wal", "*.s3db-shm"]),
    _p("log4om", "Log4OM 2", [("wine", "drive_c/users/%s/AppData/Roaming/Log4OM2" % WUSER, None),
                              ("docs", "LOG4OM2", None)],
       logbooks=[("log4om", "", "log4om")], processos=["wine"],
       excluir=["*/Activations.SQLite", "*/ExternalData.SQLite", "*/TileDBv5/*", "*/Log4OM2/temp/*",
                "*/Log4OM2/log/*", "*-journal", "*-wal", "*-shm"]),
    _p("wiresx", "WIRES-X", [("docs", "WIRESXA", None)],
       registo=["Software\\\\YAESUMUSEN", "Software\\\\Local AppWizard-Generated Applications\\\\WIRES-X"],
       processos=["wine"]),
    _p("not1mm", "Not1MM", [("casa", ".config/not1mm", None), ("casa", ".local/share/not1mm", None)],
       logbooks=[("casa", ".local/share/not1mm/*.db", "not1mm")], processos=["cmd:not1mm"],
       excluir=["*-journal", "*-wal", "*-shm"]),
    # CQRLOG: the logbook is the data folder of its own MariaDB server (a folder, not a file: see lb_mobility_qsos)
    _p("cqrlog", "CQRLOG", [("casa", ".config/cqrlog", None)],
       logbooks=[("casa", ".config/cqrlog/database", "cqrlog")], processos=["cqrlog", "mysqld", "mariadbd"],
       excluir=["*/ctyfiles/*", "*/dxcc_data/*"]),
    _p("klog", "KLog", [("casa", ".klog", None)], logbooks=[("casa", ".klog/logbook.dat", "klog")],
       processos=["klog"], excluir=["*-journal", "*-wal", "*-shm"]),
    _p("gridtracker2", "GridTracker2", [("casa", ".config/GridTracker2", None), ("docs", "GridTracker2", None)],
       processos=["cmd:gridtracker"]),
    _p("waveloggate", "WaveLogGate", [("casa", ".config/WavelogGate", None)], processos=["cmd:wavelog-gate"],
       excluir=["*/certs/*"]),
    _p("uplink", "LogBeam Uplink", [("casa", ".config/logbeam-uplink", None)],
       processos=["cmd:logbeam-uplink", "LogBeam.Linux"], excluir=["*/queue.json", "*/logs/*"]),
    _p("tqsl", "TQSL (LoTW)", [("casa", ".tqsl", None)], processos=["tqsl"], defeito=False, aviso="tqsl"),
    _p("sdrpp", "SDR++", [("casa", ".config/sdrpp", None)], processos=["sdrpp"]),
    _p("gqrx", "Gqrx", [("casa", ".config/gqrx", None)], processos=["gqrx"]),
    _p("gnuradio", "GNU Radio", [("casa", ".gnuradio", None), ("casa", ".grc_gnuradio", None)],
       processos=["cmd:gnuradio-companion"]),
    _p("satdump", "SatDump", [("casa", ".config/satdump", None)], processos=["satdump-ui", "satdump"]),
    _p("gpredict", "Gpredict", [("casa", ".config/Gpredict", None)], processos=["gpredict"], excluir=["*/logs/*"]),
    _p("direwolf", "Dire Wolf", [("casa", "direwolf.conf", None)], processos=["direwolf"]),
    _p("xastir", "Xastir", [("casa", ".xastir", None)], processos=["xastir"]),
    _p("pat", "Pat (Winlink)", [("casa", ".config/pat", None), ("casa", ".local/share/pat", None)],
       processos=["pat"]),
    _p("qdmr", "qdmr", [("casa", ".var/app/de.darc.dm3mat.qdmr/config", None),
                        ("casa", ".var/app/de.darc.dm3mat.qdmr/data", None), ("casa", ".config/dm3mat", None),
                        ("casa", ".local/share/dm3mat", None)], processos=["qdmr", "dmrconf"]),
    _p("wfview", "wfview", [("casa", ".config/wfview", None)], processos=["wfview"]),
    _p("xnec2c", "xnec2c", [("casa", ".xnec2c", None)], processos=["xnec2c"]),
    _p("radio", "radio", [("casa", ".config/logbeamos/radio.json", None), ("casa", ".config/alsa/asoundrc", None),
                          ("casa", ".config/systemd/user", ["logbeamos-*", "*/logbeamos-*"])],
       processos=["cmd:logbeamos-equipamento"]),
    _p("documentos", "documentos", [("docs", "", None), ("desk", "", None), ("pics", "", None)],
       excluir=["docs:N1MM Logger+/*", "docs:LOG4OM2/*", "docs:WIRESXA/*", "docs:GridTracker2/*",
                "docs:%s/*" % PASTA_ADIF, "desk:antes-de-instalar.desktop", "desk:ubiquity*.desktop",
                "*/.~lock.*#"]),
    _p("firefox", "Firefox", [("casa", ".mozilla/firefox", None)], processos=["firefox", "firefox-bin"],
       excluir=["*/cache2/*", "*/startupCache/*", "*/Crash Reports/*", "*/lock", "*/.parentlock",
                "*/sessionstore-backups/*", "*/safebrowsing/*", "*/storage/temporary/*"], defeito=False),
]
POR_CHAVE = {p["chave"]: p for p in PROGRAMAS}


class ErroMobility(Exception):
    def __init__(self, codigo, detalhe=""):
        super().__init__(codigo, detalhe)
        self.codigo, self.detalhe = codigo, detalhe


# ---------------------------------------------------------------------------------------------------------------
# The USB drive (no administrator needed: the window looks for it before asking for the password)

def arrancado_pela_pen():
    try:
        with open("/proc/cmdline", encoding="utf-8") as f:
            return "boot=casper" in f.read().split()
    except OSError:
        return False


def _corre(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, timeout=60)
    return r.returncode, (r.stdout + r.stderr).strip()


def blocos():
    cod, out = _corre(["lsblk", "-J", "-b", "-o", "NAME,PATH,TYPE,FSTYPE,LABEL,MOUNTPOINTS,SIZE,MODEL,VENDOR,TRAN"])
    if cod != 0:
        raise ErroMobility("lsblk", out)
    return json.loads(out).get("blockdevices") or []


def todos(b):
    yield b
    for c in b.get("children") or []:
        yield from todos(c)


def discos_do_sistema():
    """The disks that hold the running system's root, so they are never taken for a drive."""
    cod, out = _corre(["findmnt", "-n", "-o", "SOURCE", "/"])
    fonte = out.split("[")[0].strip() if cod == 0 else ""
    if not fonte:
        return set()
    cod, out = _corre(["lsblk", "-n", "-s", "-o", "PATH,TYPE", fonte])
    return {ln.split()[0] for ln in out.splitlines() if ln.split()[1:] == ["disk"]}


def pens_ligadas():
    """The LogBeamOS drives connected: a disk with the LogBeamOS ISO partition and the drive's data partition
    (ext4 "writable", or LUKS2 "logbeamos-dados" when the user protected it with a password)."""
    sistema = discos_do_sistema()
    pens = []
    for d in blocos():
        if d.get("type") not in ("disk", "loop") or d.get("path") in sistema:   # loop: an image of a drive
            continue
        filhos = d.get("children") or []
        iso = [c for c in filhos if c.get("fstype") == "iso9660" and (c.get("label") or "").startswith("LogBeamOS")]
        if not iso and d.get("fstype") == "iso9660" and (d.get("label") or "").startswith("LogBeamOS"):
            iso = [d]
        dados = [c for c in filhos if (c.get("fstype") == "ext4" and c.get("label") == "writable") or
                 (c.get("fstype") == "crypto_LUKS" and c.get("label") == "logbeamos-dados")]
        if iso and dados:
            fab, mod = (d.get("vendor") or "").strip(), (d.get("model") or "").strip()
            nome = mod if fab and mod.lower().startswith(fab.lower()) else " ".join(x for x in (fab, mod) if x)
            pens.append({"disco": d["path"], "nome": nome, "tamanho": d.get("size") or 0,
                         "versao": iso[0].get("label") or "", "iso": iso[0]["path"], "dados": dados[0]["path"],
                         "cifrada": dados[0].get("fstype") == "crypto_LUKS",
                         "aberta": bool(dados[0].get("children"))})
    return pens


# ---------------------------------------------------------------------------------------------------------------
# Sides

class Lado:
    """One side: its root, its user and the user's folders. confiar=True (the PC) accepts the user's own symbolic
    links (Documents on another disk, for example); the drive never gets that trust."""

    def __init__(self, nome, raiz, utilizador, confiar=False):
        self.nome, self.raiz, self.confiar = nome, os.path.realpath(raiz), confiar
        conta = _conta(self.raiz, utilizador)
        if conta is None:
            raise ErroMobility("sem_utilizador", str(utilizador))
        self.utilizador, self.uid, self.gid, casa = conta
        self.casa = self.no_lado(casa)
        self.pastas = {"casa": self.casa, "docs": self._xdg("DOCUMENTS", "Documents"),
                       "desk": self._xdg("DESKTOP", "Desktop"), "pics": self._xdg("PICTURES", "Pictures")}
        self.pastas["wine"] = self._prefixo()

    def no_lado(self, caminho):
        """An absolute path as the side sees it → the path here."""
        return os.path.normpath(os.path.join(self.raiz, caminho.lstrip("/")))

    def _xdg(self, chave, omissao):
        nome = None
        try:
            with open(os.path.join(self.casa, ".config", "user-dirs.dirs"), encoding="utf-8") as f:
                for ln in f:
                    m = re.match(r'\s*XDG_%s_DIR="(.*)"' % chave, ln)
                    if m:
                        nome = m.group(1)
        except OSError:
            pass
        if nome and nome.startswith("$HOME/"):
            nome = nome[6:]
        elif nome and nome.startswith("/"):
            rel = os.path.relpath(self.no_lado(nome), self.casa)
            nome = None if rel.startswith("..") else rel
        if not nome or nome in ("$HOME", "."):
            nome = omissao
        return os.path.join(self.casa, nome)

    def _prefixo(self):
        """The Wine prefix the user really uses (wine-env.sh), or None when there is none yet: a program of Wine
        that was never opened on this side has nothing to receive (writing into a missing prefix would stop
        wine-env.sh from making it)."""
        modelo = os.path.join(self.raiz, MODELO_WINE)
        try:
            if os.lstat(modelo).st_uid == self.uid:
                return modelo
        except OSError:
            pass
        proprio = os.path.join(self.casa, ".local/share/logbeamos/wine")
        return proprio if os.path.isdir(os.path.join(proprio, "drive_c")) else None

    def caminho(self, raiz, rel=""):
        base = self.pastas.get(raiz)
        if base is None:
            return None
        return os.path.normpath(os.path.join(base, rel)) if rel else base

    def seguro(self, caminho):
        """True when caminho is inside the side and, on the drive, every folder down to its parent is a real
        folder (not a symbolic link)."""
        caminho = os.path.normpath(caminho)
        if os.path.commonpath([self.raiz, caminho]) != self.raiz:
            return False
        if self.confiar:
            return True
        atual = self.raiz
        for parte in os.path.relpath(os.path.dirname(caminho), self.raiz).split(os.sep):
            if parte in ("", "."):
                continue
            atual = os.path.join(atual, parte)
            try:
                st = os.lstat(atual)
            except FileNotFoundError:
                return True   # the rest will be made as real folders
            if not stat.S_ISDIR(st.st_mode):
                return False
        return True

    def estado(self):
        return os.path.join(self.casa, PASTA, "estado.json")


def _conta(raiz, utilizador):
    """(name, uid, gid, home) from the side's own /etc/passwd; utilizador is a name or a uid."""
    try:
        with open(os.path.join(raiz, "etc/passwd"), encoding="utf-8") as f:
            for ln in f:
                c = ln.rstrip("\n").split(":")
                if len(c) >= 7 and (c[0] == str(utilizador) if not isinstance(utilizador, int)
                                    else c[2] == str(utilizador)):
                    return c[0], int(c[2]), int(c[3]), c[5]
    except OSError:
        pass
    return None


def utilizador_da_pen(raiz):
    """The drive's own user (made on its first start, recursos/utilizador) or the live session user."""
    try:
        with open(os.path.join(raiz, "var/lib/logbeamos/utilizador"), encoding="utf-8") as f:
            for ln in f:
                if ln.startswith("LOGIN="):
                    return ln.strip().split("=", 1)[1]
    except OSError:
        pass
    return "logbeam"


# ---------------------------------------------------------------------------------------------------------------
# What a program has on one side

def _excluido(prog, chave):
    rel = chave.split(":", 1)[1]
    for padrao in prog["excluir"]:
        if ":" in padrao.split("/")[0]:
            if fnmatch.fnmatch(chave, padrao):
                return True
        elif fnmatch.fnmatch(rel, padrao) or fnmatch.fnmatch("/" + rel, padrao):
            return True
    return False


def _resumo_ficheiro(caminho, utilizador):
    """SHA-256 of the file; in text files the user's home counts as /home/~, so the same file on two sides with
    different user names counts as the same."""
    h = hashlib.sha256()
    fd = os.open(caminho, os.O_RDONLY | os.O_NOFOLLOW)
    with os.fdopen(fd, "rb") as f:
        inicio = f.read(65536)
        if b"\0" not in inicio[:8192] and os.fstat(f.fileno()).st_size <= LIMITE_TEXTO:
            h.update((inicio + f.read()).replace(b"/home/%s" % utilizador.encode(), b"/home/~"))
        else:
            h.update(inicio)
            for bloco in iter(lambda: f.read(1 << 20), b""):
                h.update(bloco)
    return h.hexdigest()


def logbooks_de(lado, prog):
    """{logical key: type} of the program's logbooks on this side."""
    res = {}
    for raiz, padrao, tipo in prog["logbooks"]:
        if raiz == "log4om":
            for chave in _logbooks_log4om(lado):
                res[chave] = "log4om"
            continue
        base = lado.caminho(raiz)
        if base is None:
            continue
        for c in glob.glob(os.path.join(glob.escape(base), padrao), recursive=True):
            certo = os.path.isdir(c) if tipo in PASTAS else os.path.isfile(c)
            if lado.seguro(c) and certo and not os.path.islink(c) and (tipo in PASTAS or _e_logbook(c, tipo)):
                res["%s:%s" % (raiz, os.path.relpath(c, base))] = tipo
    return res


def _e_logbook(caminho, tipo):
    """A database file is a logbook only if it has the program's QSO table (1.0.0-4, the author's PC, 29/11/2026: N1MM+
    also keeps N1MM Admin.s3db and N1MM Packet Spots.s3db, without DXLOG, and the join failed on them with "no such
    table: DXLOG"). The other files of the folder are ordinary files, copied like the rest."""
    t = qsos.TIPOS.get(tipo)
    if not t:
        return True        # ADIF: a text file, always a logbook
    try:
        c = qsos._liga(caminho, so_ler=True)
        try:
            return bool(qsos._colunas(c, t["tabela"]))
        finally:
            c.close()
    except Exception:
        return False


PASTAS = ("cqrlog",)       # logbook types that are a folder


def _assinatura(pasta):
    """Size and time of every file of a folder logbook: when they are as at the last synchronisation, its QSOs are
    those of the base and no server needs to be started to read them."""
    h = hashlib.sha1()
    for p, ds, fs in os.walk(pasta):
        ds.sort()
        for f in sorted(fs):
            if f in qsos._NOSSOS:
                continue
            try:
                st = os.lstat(os.path.join(p, f))
            except OSError:
                continue
            h.update(("%s\x1f%d\x1f%d\x1e" % (os.path.relpath(os.path.join(p, f), pasta), st.st_size,
                                             st.st_mtime_ns)).encode("utf-8", "surrogateescape"))
    return h.hexdigest()


def _trabalho():
    """A folder for working copies: inside the helper's own folder when it exists (it is root's, in /run)."""
    import tempfile
    return tempfile.mkdtemp(prefix="trabalho-", dir="/run/logbeamos-mobility" if os.path.isdir(
        "/run/logbeamos-mobility") else None)


def _logbooks_log4om(lado):
    """The logbooks named in Log4OM's config.json (every user configuration), as logical keys."""
    cfg = lado.caminho("wine", "drive_c/users/%s/AppData/Roaming/Log4OM2/user/config.json" % WUSER)
    res = []
    if not cfg or not lado.seguro(cfg) or not os.path.isfile(cfg) or os.path.islink(cfg):
        return res
    try:
        with open(cfg, encoding="utf-8-sig") as f:
            d = json.load(f)
    except (OSError, ValueError):
        return res
    for u in d.get("UserConfigs") or []:
        db = (u or {}).get("DbConfiguration") or {}
        chave = chave_windows(db.get("Path") or "")
        if chave and chave.lower().endswith(".sqlite"):
            res.append(chave)
    return res


def chave_windows(caminho):
    """Logical key of a Windows path inside the user's Wine: C:\\users\\<x>\\Documents\\a → docs:a."""
    p = caminho.replace("\\", "/")
    m = re.match(r"^[Cc]:/users/[^/]+/(Documents|Desktop)/(.+)$", p)
    if m:
        return ("docs:" if m.group(1) == "Documents" else "desk:") + m.group(2)
    m = re.match(r"^[Cc]:/users/[^/]+/(.+)$", p)
    if m:
        return "wine:drive_c/users/%s/%s" % (WUSER, m.group(1))
    m = re.match(r"^[Cc]:/(.+)$", p)
    if m:
        return "wine:drive_c/" + m.group(1)
    return None


def caminho_de(lado, chave):
    raiz, rel = chave.split(":", 1)
    return lado.caminho(raiz, rel)


def raizes_comuns(pc, pen):
    """Only the roots both sides have are compared: a side without a Wine prefix yet (the program was never opened
    there) would otherwise see every file of the other side's prefix as missing."""
    comuns = {r for r in pc.pastas if pc.pastas[r] and pen.pastas.get(r)}
    pc.raizes = pen.raizes = comuns


def inventario(lado, prog, base=None, fora=()):
    """{logical key: entry} of the program's files on this side, without its logbooks (fora: their keys on both
    sides). An entry is {"t": "f", "s": size, "m": mtime_ns, "h": hash} or {"t": "l", "h": link target}. When size
    and time match the base entry, its hash is reused."""
    base, fora, res = base or {}, set(fora), {}
    for raiz, rel, manter in prog["itens"]:
        if getattr(lado, "raizes", None) is not None and raiz not in lado.raizes:
            continue
        topo = lado.caminho(raiz, rel)
        if topo is None or not lado.seguro(topo):
            continue
        try:
            st = os.lstat(topo)
        except OSError:
            continue
        if stat.S_ISLNK(st.st_mode):
            if not lado.confiar:
                continue      # a program folder or file that is a link, on the drive: left alone
            if os.path.isdir(topo):
                st = os.stat(topo)
        if stat.S_ISDIR(st.st_mode):
            for pasta, dirs, ficheiros in os.walk(topo, followlinks=lado.confiar):
                if not lado.seguro(os.path.join(pasta, "x")):
                    dirs[:] = []
                    continue
                ligacoes = [] if lado.confiar else [d for d in dirs if os.path.islink(os.path.join(pasta, d))]
                dirs[:] = [d for d in dirs if d not in ligacoes]
                for nome in ficheiros + ligacoes:
                    c = os.path.join(pasta, nome)
                    if manter and not any(fnmatch.fnmatch(os.path.relpath(c, topo), m) for m in manter):
                        continue
                    chave = "%s:%s" % (raiz, os.path.relpath(c, lado.caminho(raiz)))
                    if chave in fora or any(chave.startswith(f + "/") for f in fora) or _excluido(prog, chave):
                        continue      # logbooks (and everything inside a folder logbook) are joined, not copied
                    e = _entrada(c, lado, base.get(chave))
                    if e:
                        res[chave] = e
        elif rel:
            chave = "%s:%s" % (raiz, rel)
            if chave not in fora and not _excluido(prog, chave):
                e = _entrada(topo, lado, base.get(chave))
                if e:
                    res[chave] = e
    return res


def _entrada(c, lado, anterior):
    try:
        st = os.lstat(c)
    except OSError:
        return None
    if stat.S_ISLNK(st.st_mode):
        alvo = os.readlink(c)
        casa = "/home/%s" % lado.utilizador
        if alvo.startswith("/") and not (alvo == casa or alvo.startswith(casa + "/")):
            # A link that points outside the user's home is not synchronised, on either side. 1.0.0-5: on the PC it
            # was copied, the drive (for safety) never counted it, and the program stayed "Changed on the PC" for
            # ever (author's test, Xastir). A link of the PC to a folder is still followed (Documents on another disk).
            return None
        return {"t": "l", "h": alvo.replace(casa, "/home/~")}
    if not stat.S_ISREG(st.st_mode):
        return None
    if anterior and anterior.get("t") == "f" and anterior.get("s") == st.st_size and \
            anterior.get("m") == st.st_mtime_ns:
        h = anterior["h"]
    else:
        try:
            h = _resumo_ficheiro(c, lado.utilizador)
        except OSError:
            return None
    return {"t": "f", "s": st.st_size, "m": st.st_mtime_ns, "h": h}


def qsos_de(lado, chave, tipo, base=None):
    """{id: hash} of a logbook. A folder logbook (CQRLOG) is read on a working copy, with a private server, unless
    its files are as at the last synchronisation (base of this side), whose list of QSOs is then still right."""
    c = caminho_de(lado, chave)
    if not c or not lado.seguro(c) or os.path.islink(c) or not _existe(lado, chave):
        return {}
    try:
        if tipo == "adif":
            return qsos.adif_qsos(c)
        if tipo in PASTAS:
            base = base or {}
            if (base.get("assinaturas") or {}).get(chave) == _assinatura(c) and chave in (base.get("qsos") or {}):
                return base["qsos"][chave]
            t = _trabalho()
            try:
                copia = os.path.join(t, "logbook")
                shutil.copytree(c, copia, symlinks=True)
                return qsos.cqrlog_qsos(copia)
            finally:
                shutil.rmtree(t, ignore_errors=True)
        return qsos.sqlite_qsos(c, tipo)
    except Exception:
        return {}


def _existe(lado, chave):
    c = caminho_de(lado, chave)
    return bool(c) and (os.path.isfile(c) or os.path.isdir(c)) and not os.path.islink(c)


# ---------------------------------------------------------------------------------------------------------------
# State and pairing

def le_estado(lado):
    try:
        with open(lado.estado(), encoding="utf-8") as f:
            d = json.load(f)
        if d.get("versao") == VERSAO_ESTADO:
            d.setdefault("programas", {})
            d.setdefault("escolhas", {})
            return d
    except (OSError, ValueError):
        pass
    return {"versao": VERSAO_ESTADO, "marca": None, "programas": {}, "escolhas": {}}


def par(e_pc, e_pen):
    """igual | primeira (neither side was ever synchronised) | pen_nova (only the drive never was) | outro_pc (the
    drive was synchronised with another PC, or this PC with another drive)."""
    m_pc, m_pen = e_pc.get("marca"), e_pen.get("marca")
    if m_pc and m_pc == m_pen:
        return "igual"
    if not m_pc and not m_pen:
        return "primeira"
    if m_pc and not m_pen:
        return "pen_nova"
    return "outro_pc"


# ---------------------------------------------------------------------------------------------------------------
# Comparison

def compara(base_pc, base_pen, inv_pc, inv_pen):
    """Plan for the files of one program: {key: action}, action para_pen | para_pc | apaga_pc | apaga_pen |
    conflito (keys with nothing to do are left out)."""
    plano = {}
    for k in set(base_pc) | set(base_pen) | set(inv_pc) | set(inv_pen):
        p, n = inv_pc.get(k), inv_pen.get(k)
        hp, hn = (p or {}).get("h"), (n or {}).get("h")
        mudou_pc = hp != (base_pc.get(k) or {}).get("h")
        mudou_pen = hn != (base_pen.get(k) or {}).get("h")
        if p and n:
            if hp == hn and p["t"] == n["t"]:
                continue
            if mudou_pc and not mudou_pen:
                plano[k] = "para_pen"
            elif mudou_pen and not mudou_pc:
                plano[k] = "para_pc"
            else:
                plano[k] = "conflito"
        elif p:
            plano[k] = "apaga_pc" if (k in base_pen and not mudou_pc) else "para_pen"
        elif n:
            plano[k] = "apaga_pen" if (k in base_pc and not mudou_pen) else "para_pc"
    return plano


def _plano(pc, pen, bp, bn, inv_pc, inv_pen):
    """compara, without what can never be done (1.0.0-5): a file of the PC whose place on the drive is under a
    symbolic link of the drive. The copy is refused for safety (Escrita.copia), so it was refused at every
    synchronisation and the program stayed "Changed on the PC" for ever; now the file stays only on the PC."""
    plano = compara(bp.get("ficheiros") or {}, bn.get("ficheiros") or {}, inv_pc, inv_pen)
    for k, acao in list(plano.items()):
        if acao == "para_pen":
            c = caminho_de(pen, k)
            if not c or not pen.seguro(c):
                del plano[k]
    return plano


def processos_abertos(uid):
    """(comm, command line) of the user's processes on the PC."""
    res = []
    for d in os.listdir("/proc"):
        if not d.isdigit():
            continue
        try:
            if os.stat("/proc/" + d).st_uid != uid:
                continue
            with open("/proc/%s/comm" % d, encoding="utf-8", errors="replace") as f:
                comm = f.read().strip()
            with open("/proc/%s/cmdline" % d, "rb") as f:
                cmd = f.read().replace(b"\0", b" ").decode("utf-8", "replace").strip()
            res.append((comm, cmd))
        except OSError:
            continue
    return res


def aberto(prog, abertos):
    for nome in prog["processos"]:
        if nome == "wine":
            if any(c in ("wineserver", "wine", "wine64", "wine-preloader", "wine64-preloader") for c, _cmd in abertos):
                return True
        elif nome.startswith("cmd:"):
            palavra = nome[4:]
            for _c, cmd in abertos:
                partes = cmd.split()
                if any(os.path.basename(x) == palavra or os.path.basename(x).startswith(palavra) for x in partes[:3]):
                    return True
        elif any(c == nome[:15] for c, _cmd in abertos):
            return True
    return False


def _bases(e_pc, e_pen, ch, usar_base):
    bp = (e_pc["programas"].get(ch) or {}) if usar_base else {}
    bn = (e_pen["programas"].get(ch) or {}) if usar_base else {}
    return bp, bn


def _livros(pc, pen, prog):
    return {**logbooks_de(pen, prog), **logbooks_de(pc, prog)}


def _decide_livro(chave, bp, bn, ex_pc, ex_pen):
    """For a logbook file missing on one side: "apaga_pen" / "apaga_pc" when it was deleted there on purpose (it
    existed after the last synchronisation), None when the QSOs are to be joined."""
    if not ex_pc and chave in (bp.get("livros") or []):
        return "apaga_pen"
    if not ex_pen and chave in (bn.get("livros") or []):
        return "apaga_pc"
    return None


def analisa(pc, pen, e_pc, e_pen, abertos):
    """What the window shows: one entry per program that has something on either side."""
    estado_par = par(e_pc, e_pen)
    usar_base = estado_par == "igual"
    raizes_comuns(pc, pen)
    lista = []
    for prog in PROGRAMAS:
        ch = prog["chave"]
        bp, bn = _bases(e_pc, e_pen, ch, usar_base)
        livros = _livros(pc, pen, prog)
        inv_pc = inventario(pc, prog, bp.get("ficheiros"), livros)
        inv_pen = inventario(pen, prog, bn.get("ficheiros"), livros)
        plano = _plano(pc, pen, bp, bn, inv_pc, inv_pen)
        lbs = []
        for k in sorted(livros):
            tipo = livros[k]
            ex_pc, ex_pen = _existe(pc, k), _existe(pen, k)
            apagar = _decide_livro(k, bp, bn, ex_pc, ex_pen)
            q_pc, q_pen = qsos_de(pc, k, tipo, bp), qsos_de(pen, k, tipo, bn)
            res, conf = qsos.tres_vias((bp.get("qsos") or {}).get(k, {}), (bn.get("qsos") or {}).get(k, {}),
                                       q_pc, q_pen)
            est = qsos.contas(res, q_pc, q_pen, conf)
            compat = tipo == "adif" or tipo in PASTAS or _compativeis(pc, pen, k, tipo)
            lbs.append({"chave": k, "tipo": tipo, "compativeis": compat, "apagar": apagar, **est})
        reg = _plano_registo(pc, pen, prog, bp, bn)
        if not inv_pc and not inv_pen and not lbs and reg is None:
            continue
        muda_qsos = any(x["apagar"] or x["para_pc"] or x["para_pen"] or x["apagados_pc"] or x["apagados_pen"]
                        for x in lbs)
        conflitos = sorted(k for k, a in plano.items() if a == "conflito") + (["registo"] if reg == "conflito" else [])
        para_pen = sum(1 for a in plano.values() if a in ("para_pen", "apaga_pen")) + (reg == "para_pen")
        para_pc = sum(1 for a in plano.values() if a in ("para_pc", "apaga_pc")) + (reg == "para_pc")
        if conflitos:
            sit = "conflito"
        elif para_pen and para_pc:
            sit = "dois"
        elif para_pen:
            sit = "para_pen"
        elif para_pc:
            sit = "para_pc"
        elif muda_qsos:
            sit = "qsos"
        else:
            sit = "igual"
        lista.append({
            "chave": ch, "nome": prog["nome"], "situacao": sit, "para_pen": para_pen, "para_pc": para_pc,
            "conflitos": conflitos, "logbooks": lbs, "tamanho_pen": _tamanho(plano, inv_pc, "para_pen"),
            "aberto": aberto(prog, abertos), "aviso": prog["aviso"],
            "marcado": e_pc.get("escolhas", {}).get(ch, prog["defeito"]),
            "sem_wine_pc": _precisa_wine(prog) and pc.pastas["wine"] is None,
            "sem_wine_pen": _precisa_wine(prog) and pen.pastas["wine"] is None})
    return {"par": estado_par, "programas": lista, "versoes": {"pc": versao_update(pc), "pen": versao_update(pen)}}


def versao_update(lado):
    """The LogBeamOS Update version of one side ('' if unknown): the window warns when the drive is older than the PC
    (1.0.0-4, author, 29/11/2026: settings of newer programs copied to older ones)."""
    try:
        with open(os.path.join(lado.raiz, "usr/share/logbeamos/versao-update"), encoding="utf-8") as f:
            return f.read().strip()
    except OSError:
        return ""


def _tamanho(plano, inv, acao):
    return sum((inv.get(k) or {}).get("s", 0) for k, a in plano.items() if a in (acao, "conflito"))


def _precisa_wine(prog):
    return any(r == "wine" for r, _rel, _m in prog["itens"]) or bool(prog["registo"])


def _compativeis(pc, pen, chave, tipo):
    try:
        return qsos.sqlite_compativeis(caminho_de(pc, chave), caminho_de(pen, chave), tipo)
    except Exception:
        return False


def _reg(lado):
    w = lado.pastas["wine"]
    return os.path.join(w, "user.reg") if w else None


def _resumo_reg(lado, prog):
    r = _reg(lado)
    if not prog["registo"] or not r or not lado.seguro(r) or os.path.islink(r):
        return None
    return qsos.reg_resumo(r, prog["registo"])


def _plano_registo(pc, pen, prog, bp, bn):
    if not prog["registo"]:
        return None
    hp, hn = _resumo_reg(pc, prog), _resumo_reg(pen, prog)
    if hp is None and hn is None:
        return None
    if hp == hn:
        return "igual"
    if hp is None:
        return "para_pc" if _reg(pc) else "igual"
    if hn is None:
        return "para_pen" if _reg(pen) else "igual"
    mudou_pc, mudou_pen = hp != bp.get("registo"), hn != bn.get("registo")
    if mudou_pc and not mudou_pen:
        return "para_pen"
    if mudou_pen and not mudou_pc:
        return "para_pc"
    return "conflito"


# ---------------------------------------------------------------------------------------------------------------
# Writing

class Escrita:
    """File operations of one synchronisation: backup first, owner of the side, no symbolic link of the drive
    followed."""

    def __init__(self, pc, pen, carimbo):
        self.pc, self.pen, self.carimbo = pc, pen, carimbo
        self.copias = {"pc": os.path.join(pc.casa, PASTA, "backups", carimbo),
                       "pen": os.path.join(pen.casa, PASTA, "backups", carimbo)}
        # Sides where a backup was really made (1.0.0-4: the summary said "on the PC and on the drive" even when only
        # the drive had replaced files, and the PC's backup folder did not exist)
        self.feitas = set()

    def lado(self, nome):
        return self.pc if nome == "pc" else self.pen

    def pasta(self, lado, caminho):
        """Makes the folders down to caminho, owned by the side's user when inside the home or the Wine prefix."""
        if not lado.seguro(os.path.join(caminho, "x")):
            raise ErroMobility("ligacao", caminho)
        falta, c = [], caminho
        while not os.path.lexists(c):
            falta.append(c)
            c = os.path.dirname(c)
        for d in reversed(falta):
            os.mkdir(d, 0o755)
            dentro = [x for x in (lado.casa, lado.pastas["wine"]) if x and os.path.commonpath([x, d]) == x]
            if dentro:
                os.lchown(d, lado.uid, lado.gid)

    def guarda(self, nome_lado, chave, caminho):
        """Copy of a file about to be replaced or deleted, in that side's backup folder."""
        lado = self.lado(nome_lado)
        if not os.path.lexists(caminho):
            return
        destino = os.path.join(self.copias[nome_lado], chave.replace(":", "/", 1))
        self.pasta(lado, os.path.dirname(destino))
        if os.path.lexists(destino):
            return
        if os.path.islink(caminho):
            os.symlink(os.readlink(caminho), destino)
        else:
            shutil.copyfile(caminho, destino, follow_symlinks=False)
        os.lchown(destino, lado.uid, lado.gid)
        self.feitas.add(nome_lado)

    def copia(self, chave, de, para):
        """Copies one file or link from side de to side para ("pc" / "pen")."""
        o, d = self.lado(de), self.lado(para)
        origem, destino = caminho_de(o, chave), caminho_de(d, chave)
        if not origem or not destino or not o.seguro(origem) or not d.seguro(destino):
            raise ErroMobility("ligacao", chave)
        if os.path.isdir(destino) and not os.path.islink(destino):
            raise ErroMobility("pasta_no_lugar", chave)
        self.guarda(para, chave, destino)
        self.pasta(d, os.path.dirname(destino))
        tmp = os.path.join(os.path.dirname(destino), ".mobility-%s" % uuid.uuid4().hex[:8])
        st = os.lstat(origem)
        if stat.S_ISLNK(st.st_mode):
            alvo = os.readlink(origem)
            if o.utilizador != d.utilizador:
                alvo = re.sub(r"^/home/%s(?=/|$)" % re.escape(o.utilizador), "/home/" + d.utilizador, alvo)
            os.symlink(alvo, tmp)
            os.lchown(tmp, d.uid, d.gid)
        else:
            fd = os.open(origem, os.O_RDONLY | os.O_NOFOLLOW)
            with os.fdopen(fd, "rb") as f:
                dados = f.read()
            if o.utilizador != d.utilizador and len(dados) <= LIMITE_TEXTO and b"\0" not in dados[:8192]:
                dados = re.sub(rb"/home/%s(?=/|\"|'|\s|$)" % re.escape(o.utilizador.encode()),
                               b"/home/" + d.utilizador.encode(), dados)
            fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
            with os.fdopen(fd, "wb") as f:
                f.write(dados)
                os.fchown(f.fileno(), d.uid, d.gid)
                os.fchmod(f.fileno(), stat.S_IMODE(st.st_mode) & 0o777)
            os.utime(tmp, ns=(st.st_atime_ns, st.st_mtime_ns))
        os.replace(tmp, destino)

    def apaga(self, chave, em):
        lado = self.lado(em)
        c = caminho_de(lado, chave)
        if not c or not lado.seguro(c) or not os.path.lexists(c) or (os.path.isdir(c) and not os.path.islink(c)):
            return
        self.guarda(em, chave, c)
        os.unlink(c)

    def instala(self, nome_lado, chave, novo):
        """Puts the working copy novo in place of the side's file (backup first; owner of the side, mode kept)."""
        lado = self.lado(nome_lado)
        destino = caminho_de(lado, chave)
        if not destino or not lado.seguro(destino) or os.path.islink(destino):
            raise ErroMobility("ligacao", chave)
        try:
            modo = stat.S_IMODE(os.lstat(destino).st_mode)
        except OSError:
            modo = 0o644
        self.guarda(nome_lado, chave, destino)
        self.pasta(lado, os.path.dirname(destino))
        tmp = os.path.join(os.path.dirname(destino), ".mobility-%s" % uuid.uuid4().hex[:8])
        shutil.copyfile(novo, tmp)
        os.lchown(tmp, lado.uid, lado.gid)
        os.chmod(tmp, modo)
        os.replace(tmp, destino)
        for extra in ("-wal", "-shm", "-journal"):
            if os.path.lexists(destino + extra) and not os.path.islink(destino + extra):
                os.unlink(destino + extra)

    def guarda_pasta(self, nome_lado, chave, caminho):
        """Copy of a folder logbook about to be replaced or deleted, in that side's backup folder."""
        lado = self.lado(nome_lado)
        destino = os.path.join(self.copias[nome_lado], chave.replace(":", "/", 1))
        if os.path.lexists(destino) or not os.path.isdir(caminho):
            return
        self.pasta(lado, os.path.dirname(destino))
        shutil.copytree(caminho, destino, symlinks=True, ignore=shutil.ignore_patterns(*qsos._NOSSOS))
        _dono_arvore(destino, lado.uid, lado.gid)
        self.feitas.add(nome_lado)

    def instala_pasta(self, nome_lado, chave, nova):
        """Puts the working copy of a folder logbook in place of the side's folder (backup first; every file owned
        by the side's user, modes kept). The old folder is only removed after the new one is in place."""
        lado = self.lado(nome_lado)
        destino = caminho_de(lado, chave)
        if not destino or not lado.seguro(destino) or os.path.islink(destino):
            raise ErroMobility("ligacao", chave)
        self.guarda_pasta(nome_lado, chave, destino)
        self.pasta(lado, os.path.dirname(destino))
        tmp, velho = destino + ".mobility-novo", destino + ".mobility-velho"
        for x in (tmp, velho):
            if os.path.lexists(x):
                shutil.rmtree(x) if os.path.isdir(x) and not os.path.islink(x) else os.unlink(x)
        shutil.copytree(nova, tmp, symlinks=True, ignore=shutil.ignore_patterns(*qsos._NOSSOS))
        _dono_arvore(tmp, lado.uid, lado.gid)
        if os.path.isdir(destino):
            os.rename(destino, velho)
        os.rename(tmp, destino)
        shutil.rmtree(velho, ignore_errors=True)

    def apaga_pasta(self, chave, em):
        lado = self.lado(em)
        c = caminho_de(lado, chave)
        if not c or not lado.seguro(c) or os.path.islink(c) or not os.path.isdir(c):
            return
        self.guarda_pasta(em, chave, c)
        shutil.rmtree(c)

    def limpa_copias(self):
        for nome, lado in (("pc", self.pc), ("pen", self.pen)):
            topo = os.path.dirname(self.copias[nome])
            try:
                antigas = sorted(os.listdir(topo))
            except OSError:
                continue
            for velha in antigas[:-COPIAS_GUARDADAS]:
                c = os.path.join(topo, velha)
                if lado.seguro(c) and os.path.isdir(c) and not os.path.islink(c):
                    shutil.rmtree(c, ignore_errors=True)


def _tamanho_livro(lado, chave):
    """Bytes of a logbook on one side: the file, or every file of a folder logbook (0 when it is not there)."""
    c = caminho_de(lado, chave)
    try:
        if c and os.path.isfile(c):
            return os.path.getsize(c)
        if c and os.path.isdir(c) and not os.path.islink(c):
            return sum(os.lstat(os.path.join(p, f)).st_size for p, _d, fs in os.walk(c) for f in fs)
    except OSError:
        pass
    return 0


def _peso(plano, inv_pc, inv_pen, fica, pc, pen, livros):
    """(bytes, items) one program's synchronisation goes through, for the progress bar (1.0.0-5): each file copied
    counts its size, each file deleted counts as one item, each logbook counts both sides (they are copied to the
    working folder to be joined). A conflict with no choice is left alone, so it does not count."""
    b = n = 0
    for k, acao in plano.items():
        if acao == "conflito":
            acao = {"pc": "para_pen", "pen": "para_pc"}.get(fica)
        if acao == "para_pen":
            b, n = b + (inv_pc.get(k) or {}).get("s", 0), n + 1
        elif acao == "para_pc":
            b, n = b + (inv_pen.get(k) or {}).get("s", 0), n + 1
        elif acao in ("apaga_pc", "apaga_pen"):
            n += 1
    for k in livros:
        b, n = b + _tamanho_livro(pc, k) + _tamanho_livro(pen, k), n + 1
    return b, n


def espaco_na_pen(pen, pc, e_pc, e_pen, escolhas, pesos=None):
    """(bytes the drive will receive, bytes free on it). pesos, when given (a dict), gets for each program the
    (bytes, items) of _peso, from the same pass (1.0.0-5: the progress bar of the synchronisation)."""
    usar_base = par(e_pc, e_pen) == "igual"
    raizes_comuns(pc, pen)
    total = 0
    for ch in escolhas:
        prog = POR_CHAVE.get(ch)
        if not prog:
            continue
        bp, bn = _bases(e_pc, e_pen, ch, usar_base)
        livros = _livros(pc, pen, prog)
        inv_pc = inventario(pc, prog, bp.get("ficheiros"), livros)
        inv_pen = inventario(pen, prog, bn.get("ficheiros"), livros)
        plano = _plano(pc, pen, bp, bn, inv_pc, inv_pen)
        total += _tamanho(plano, inv_pc, "para_pen")
        for k in livros:
            total += _tamanho_livro(pc, k)
        if pesos is not None:
            pesos[ch] = _peso(plano, inv_pc, inv_pen, escolhas[ch], pc, pen, livros)
    return total, shutil.disk_usage(pen.casa).free


class _Andamento:
    """How far the synchronisation is (1.0.0-5), told through avisa: ("total", bytes, items, programs) once,
    ("feito", bytes, items) at most every 0.25 s and at the end of each program. Inside a program the real sizes are
    added; at its end the count is set to the planned total so far, so that it never runs past the end."""

    def __init__(self, avisa, pesos, ordem):
        self.avisa, self.pesos, self.ordem = avisa, pesos, ordem
        self.b = self.n = 0
        self.ate_b = self.ate_n = 0           # planned total of the programs already done
        self.ultimo = 0.0
        self.total_b = sum(pesos.get(ch, (0, 0))[0] for ch in ordem)
        self.total_n = sum(pesos.get(ch, (0, 0))[1] for ch in ordem)
        avisa("total", self.total_b, self.total_n, len(ordem))

    def conta(self, b, n=1):
        b_prog, n_prog = self.pesos.get(self.actual, (0, 0))
        self.b = min(self.b + b, self.ate_b + b_prog)
        self.n = min(self.n + n, self.ate_n + n_prog)
        agora = time.monotonic()
        if agora - self.ultimo >= 0.25:
            self.ultimo = agora
            self.avisa("feito", self.b, self.n)

    def programa(self, ch):
        self.actual = ch
        self.avisa("programa", ch, self.ordem.index(ch), len(self.ordem))

    def fim_programa(self):
        b_prog, n_prog = self.pesos.get(self.actual, (0, 0))
        self.ate_b, self.ate_n = self.ate_b + b_prog, self.ate_n + n_prog
        self.b, self.n = self.ate_b, self.ate_n
        self.ultimo = time.monotonic()
        self.avisa("feito", self.b, self.n)


def sincroniza(pc, pen, e_pc, e_pen, escolhas, marcados, trabalho, avisa=lambda *a: None):
    """escolhas: {key: "pc" | "pen" | None} of the programs to synchronise; the value decides the conflicts.
    marcados: {key: bool}, the boxes the user could change (kept as the choice for next time).
    trabalho: an empty folder for the working copies. Returns a summary per program."""
    pesos = {}
    precisa, livre = espaco_na_pen(pen, pc, e_pc, e_pen, escolhas, pesos)
    if precisa + FOLGA_PEN > livre:
        raise ErroMobility("espaco", "%d %d" % (precisa, livre))
    anda = _Andamento(avisa, pesos, [ch for ch in escolhas if ch in POR_CHAVE])
    carimbo = datetime.datetime.now().strftime("%Y%m%d-%H%M%S-") + uuid.uuid4().hex[:4]
    esc = Escrita(pc, pen, carimbo)
    usar_base = par(e_pc, e_pen) == "igual"
    raizes_comuns(pc, pen)
    marca = e_pc.get("marca") if usar_base else uuid.uuid4().hex
    novo_pc = {"versao": VERSAO_ESTADO, "marca": marca, "programas": dict(e_pc["programas"]) if usar_base else {},
               "escolhas": dict(e_pc.get("escolhas") or {})}
    novo_pen = {"versao": VERSAO_ESTADO, "marca": marca, "programas": dict(e_pen["programas"]) if usar_base else {},
                "escolhas": {}}
    for ch, v in marcados.items():
        if ch in POR_CHAVE:
            novo_pc["escolhas"][ch] = bool(v)
    resumo = {}
    for ch, fica in escolhas.items():
        prog = POR_CHAVE.get(ch)
        if prog is None:
            continue
        anda.programa(ch)
        bp, bn = _bases(e_pc, e_pen, ch, usar_base)
        livros = _livros(pc, pen, prog)
        inv_pc = inventario(pc, prog, bp.get("ficheiros"), livros)
        inv_pen = inventario(pen, prog, bn.get("ficheiros"), livros)
        plano = _plano(pc, pen, bp, bn, inv_pc, inv_pen)
        r = {"copiados_pen": 0, "copiados_pc": 0, "apagados_pc": 0, "apagados_pen": 0, "logbooks": [], "erros": []}
        antes = set(esc.feitas)
        for k, acao in sorted(plano.items()):
            try:
                if acao == "conflito":
                    if fica not in ("pc", "pen"):
                        continue
                    acao = "para_pen" if fica == "pc" else "para_pc"
                if acao == "para_pen":
                    esc.copia(k, "pc", "pen")
                    r["copiados_pen"] += 1
                elif acao == "para_pc":
                    esc.copia(k, "pen", "pc")
                    r["copiados_pc"] += 1
                elif acao == "apaga_pc":
                    esc.apaga(k, "pc")
                    r["apagados_pc"] += 1
                elif acao == "apaga_pen":
                    esc.apaga(k, "pen")
                    r["apagados_pen"] += 1
            except (OSError, ErroMobility) as e:
                r["erros"].append("%s: %s" % (k, e))
            origem = inv_pc if acao == "para_pen" else inv_pen if acao == "para_pc" else {}
            anda.conta((origem.get(k) or {}).get("s", 0))
        finais = {}      # QSOs of the folder logbooks after joining, so that no server is started again
        for k, tipo in sorted(livros.items()):
            avisa("logbook", ch, k)
            tam_livro = _tamanho_livro(pc, k) + _tamanho_livro(pen, k)
            try:
                apagar = _decide_livro(k, bp, bn, _existe(pc, k), _existe(pen, k))
                if apagar:
                    lado_ap = "pen" if apagar == "apaga_pen" else "pc"
                    if tipo in PASTAS:
                        esc.apaga_pasta(k, lado_ap)
                    else:
                        esc.apaga(k, lado_ap)
                    r["logbooks"].append({"chave": k, "tipo": tipo, "apagado": apagar})
                else:
                    info = _junta_logbook(esc, pc, pen, k, tipo, (bp.get("qsos") or {}).get(k, {}),
                                          (bn.get("qsos") or {}).get(k, {}), fica or "pc", trabalho, carimbo)
                    if "finais" in info:
                        finais[k] = info.pop("finais")
                    r["logbooks"].append(info)
            except Exception as e:  # the logbook stays as it was on both sides
                r["erros"].append("%s: %s" % (k, e))
            anda.conta(tam_livro)
        reg = _plano_registo(pc, pen, prog, bp, bn)
        if reg == "conflito" and fica in ("pc", "pen"):
            reg = "para_pen" if fica == "pc" else "para_pc"
        if reg in ("para_pen", "para_pc"):
            try:
                _copia_registo(esc, pc, pen, prog, "pc" if reg == "para_pen" else "pen", trabalho)
            except Exception as e:
                r["erros"].append("registo: %s" % e)
        r["copias"] = sorted(esc.feitas - antes)        # sides where this program's backups went
        tocados = set(plano)
        for nome, lado, inv, novo, base in (("pc", pc, inv_pc, novo_pc, bp), ("pen", pen, inv_pen, novo_pen, bn)):
            ja = {k: v for k, v in inv.items() if k not in tocados}
            liv = _livros(pc, pen, prog)
            existem = [k for k in liv if _existe(lado, k)]
            novo["programas"][ch] = {
                "ficheiros": inventario(lado, prog, ja, liv),
                "qsos": {k: finais[k][nome] if k in finais else qsos_de(lado, k, liv[k], base) for k in existem},
                "assinaturas": {k: _assinatura(caminho_de(lado, k)) for k in existem if liv[k] in PASTAS},
                "livros": sorted(existem),
                "registo": _resumo_reg(lado, prog)}
        resumo[ch] = r
        anda.fim_programa()
    agora = datetime.datetime.now().isoformat(timespec="seconds")
    novo_pc["ultima"] = novo_pen["ultima"] = agora
    _grava_estado(esc, "pc", novo_pc)
    _grava_estado(esc, "pen", novo_pen)
    esc.limpa_copias()
    return resumo


def _dono_arvore(raiz, uid, gid):
    for p, ds, fs in os.walk(raiz):
        os.lchown(p, uid, gid)
        for x in ds + fs:
            os.lchown(os.path.join(p, x), uid, gid)


def _junta_pasta(esc, a, b, chave, base_pc, base_pen, preferido, trabalho):
    """A folder logbook (CQRLOG): both folders copied to the working folder, joined there (each with its private
    server), and put back only on the side that changed."""
    d = os.path.join(trabalho, uuid.uuid4().hex[:8])
    os.makedirs(d)
    try:
        w = {"pc": os.path.join(d, "pc"), "pen": os.path.join(d, "pen")}
        for real, copia in ((a, w["pc"]), (b, w["pen"])):
            if os.path.isdir(real) and not os.path.islink(real):
                shutil.copytree(real, copia, symlinks=True, ignore=shutil.ignore_patterns(*qsos._NOSSOS))
        est, finais, mudou = qsos.cqrlog_junta(w["pc"], w["pen"], base_pc, base_pen, preferido)
        for n in ("pc", "pen"):
            if mudou[n]:
                esc.instala_pasta(n, chave, w[n])
        return {"chave": chave, "tipo": "cqrlog", **est, "finais": finais}
    finally:
        shutil.rmtree(d, ignore_errors=True)


def _junta_logbook(esc, pc, pen, chave, tipo, base_pc, base_pen, preferido, trabalho, carimbo):
    a, b = caminho_de(pc, chave), caminho_de(pen, chave)
    if not (a and b and pc.seguro(a) and pen.seguro(b)) or os.path.islink(a) or os.path.islink(b):
        raise ErroMobility("ligacao", chave)
    if tipo in PASTAS:
        return _junta_pasta(esc, a, b, chave, base_pc, base_pen, preferido, trabalho)
    d = os.path.join(trabalho, uuid.uuid4().hex[:8])
    os.makedirs(d)
    try:
        w = {"pc": os.path.join(d, "pc"), "pen": os.path.join(d, "pen")}
        for real, copia in ((a, w["pc"]), (b, w["pen"])):
            if os.path.isfile(real):
                shutil.copyfile(real, copia)
                for extra in ("-wal", "-shm"):
                    if os.path.isfile(real + extra) and not os.path.islink(real + extra):
                        shutil.copyfile(real + extra, copia + extra)
        if tipo != "adif":
            for x in w.values():
                if os.path.exists(x + "-wal"):
                    c = sqlite3.connect(x)
                    c.execute("PRAGMA wal_checkpoint(TRUNCATE)")
                    c.close()
        antes = {n: _hash(x) for n, x in w.items()}
        info = {"chave": chave, "tipo": tipo}
        if tipo == "adif":
            info.update(qsos.adif_junta(w["pc"], w["pen"], base_pc, base_pen, preferido))
        elif qsos.sqlite_compativeis(w["pc"], w["pen"], tipo):
            info.update(qsos.sqlite_junta(w["pc"], w["pen"], base_pc, base_pen, tipo, preferido))
        else:
            # different program versions: nothing is joined; each side gets an ADIF file with the QSOs it lacks
            q_pc, q_pen = qsos.sqlite_qsos(w["pc"], tipo), qsos.sqlite_qsos(w["pen"], tipo)
            info["incompativeis"] = True
            nome = os.path.basename(chave.split(":", 1)[1]).rsplit(".", 1)[0]
            for lado, origem, falta in (("pen", w["pc"], [i for i in q_pc if i not in q_pen]),
                                        ("pc", w["pen"], [i for i in q_pen if i not in q_pc])):
                if falta:
                    ficheiro = "%s-%s.adi" % (nome, carimbo)
                    saida = os.path.join(d, ficheiro)
                    n = qsos.sqlite_para_adif(origem, tipo, falta, saida)
                    destino = "docs:%s/%s" % (PASTA_ADIF, ficheiro)
                    esc.instala(lado, destino, saida)
                    info["adif_" + lado] = [destino, n]
            return info
        for n, x in w.items():
            if os.path.exists(x) and _hash(x) != antes[n]:
                esc.instala(n, chave, x)
        return info
    finally:
        shutil.rmtree(d, ignore_errors=True)


def _hash(c):
    if not os.path.exists(c):
        return None
    h = hashlib.sha256()
    with open(c, "rb") as f:
        for bloco in iter(lambda: f.read(1 << 20), b""):
            h.update(bloco)
    return h.hexdigest()


def _copia_registo(esc, pc, pen, prog, de, trabalho):
    para = "pen" if de == "pc" else "pc"
    origem, destino = _reg(esc.lado(de)), _reg(esc.lado(para))
    if not origem or not destino or not os.path.isfile(destino) or os.path.islink(destino):
        return
    d = os.path.join(trabalho, uuid.uuid4().hex[:8])
    os.makedirs(d)
    try:
        w = os.path.join(d, "user.reg")
        shutil.copyfile(destino, w)
        qsos.reg_copia(origem, w, prog["registo"])
        esc.instala(para, "wine:user.reg", w)
    finally:
        shutil.rmtree(d, ignore_errors=True)


def _grava_estado(esc, nome_lado, dados):
    lado = esc.lado(nome_lado)
    destino = lado.estado()
    esc.pasta(lado, os.path.dirname(destino))
    tmp = destino + ".novo"
    if os.path.lexists(tmp):
        os.unlink(tmp)
    fd = os.open(tmp, os.O_WRONLY | os.O_CREAT | os.O_EXCL | os.O_NOFOLLOW, 0o600)
    with os.fdopen(fd, "w", encoding="utf-8") as f:
        json.dump(dados, f, ensure_ascii=False)
        os.fchown(f.fileno(), lado.uid, lado.gid)
    os.replace(tmp, destino)
