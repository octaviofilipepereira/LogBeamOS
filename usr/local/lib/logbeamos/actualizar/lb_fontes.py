# Code & Powered by: Octávio Filipe Pereira Gonçalves / CT7BFV
# © 2026 Octávio Filipe Pereira Gonçalves — Todos os direitos reservados
# Licença GPL v3 (https://www.gnu.org/licenses/gpl-3.0.pt-br.html | https://www.gnu.org/licenses/gpl-3.0.html.en)
# LogBeamOS: the software sources (apt) of the LogBeamOS Software Manager, 1.0.0-8. Author's decisions of 08/12/2026:
# - the sources that come with LogBeamOS (DE_ORIGEM) are only switched off and on again; the others (added by the user
#   or by another program) can be deleted, and their signing key goes with them when no other source uses it;
# - a source added in the manager gets a file of its own (NAME.sources, deb822), with its key in /etc/apt/keyrings;
# - the package lists, the Flatpak catalogues and the manager's own list are made again once a day, the first time
#   30 minutes after the computer starts (logbeamos-listas.timer), and with "Update Software Sources".
# Every source is one entry: one "deb" line of a .list file, or one stanza of a .sources file. The window reads them as
# the user; only programas-raiz (root) changes the files, and it checks everything again here.
import hashlib
import os
import re
import subprocess
import tempfile
import time
import unicodedata

PASTA = "/etc/apt/sources.list.d"
PRINCIPAL = "/etc/apt/sources.list"
CHAVES = "/etc/apt/keyrings"
# The files of the sources that come with LogBeamOS (the image 1.0.0)
DE_ORIGEM = ("official-package-repositories.list", "logbeamos.sources", "winehq-noble.sources")
# When the package lists were last made again, and the sources that failed then (the window shows both)
CARIMBO = "/var/lib/logbeamos/fontes-actualizadas"
F_FALHAS = "/var/lib/logbeamos/fontes-falhas"
MAX_CHAVE = 1024 * 1024

LINHA = re.compile(r"^(?P<off>#\s*)?(?P<tipo>deb|deb-src)\s+(?:\[(?P<opc>[^\]]*)\]\s+)?(?P<uri>[A-Za-z][A-Za-z0-9+.-]*:\S+)"
                   r"\s+(?P<suite>[^\s#]+)(?P<comp>(?:[ \t]+[^\s#]+)*)\s*(?:#.*)?$")
URI = re.compile(r"^https?://[A-Za-z0-9.-]+(:\d{1,5})?(/[A-Za-z0-9._~%/+@:=-]*)?$")
SUITE = re.compile(r"^[A-Za-z0-9._~/+-]+$")
COMPONENTE = re.compile(r"^[A-Za-z0-9._+-]+$")
CAMINHO = re.compile(r"^/[A-Za-z0-9._/+-]+$")
ARQUITECTURAS = {"amd64", "i386", "all"}


def _hash(texto):
    return hashlib.sha1(texto.encode("utf-8")).hexdigest()[:8]


def _ler(caminho):
    try:
        with open(caminho, encoding="utf-8", errors="replace") as f:
            return f.read()
    except OSError:
        return None


def _grava(caminho, texto, modo=0o644):
    """Written whole or not at all (a power cut must not leave apt with half a sources file)."""
    pasta = os.path.dirname(caminho)
    fd, tmp = tempfile.mkstemp(prefix=".lb-", dir=pasta)
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            f.write(texto)
        os.chmod(tmp, modo)
        os.replace(tmp, caminho)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


def _grava_bin(caminho, dados, modo=0o644):
    fd, tmp = tempfile.mkstemp(prefix=".lb-", dir=os.path.dirname(caminho))
    try:
        with os.fdopen(fd, "wb") as f:
            f.write(dados)
        os.chmod(tmp, modo)
        os.replace(tmp, caminho)
    except BaseException:
        if os.path.exists(tmp):
            os.unlink(tmp)
        raise


def _opcoes(texto):
    """{"arch": [...], "signed-by": path} of the options between brackets of a one-line source."""
    d = {}
    for par in (texto or "").split():
        k, sep, v = par.partition("=")
        if sep:
            d[k.strip().lower()] = v.strip()
    return d


def _entrada_linha(caminho, n, linha):
    if "cdrom:" in linha:      # the USB drive itself (casper), never shown
        return None
    m = LINHA.match(linha.strip())
    if not m:
        return None
    opc = _opcoes(m.group("opc"))
    nome = os.path.basename(caminho)
    return {"id": f"{nome}:{n}:{_hash(linha)}", "ficheiro": caminho, "formato": "linha", "n": n,
            "ligada": not m.group("off"), "tipos": [m.group("tipo")], "uris": [m.group("uri")],
            "suites": [m.group("suite")], "componentes": m.group("comp").split(),
            "arquitecturas": [a for a in opc.get("arch", "").split(",") if a],
            "chave": opc.get("signed-by", "") if CAMINHO.match(opc.get("signed-by", "")) else "",
            "nome": "", "de_origem": nome in DE_ORIGEM}


def _estrofes(texto):
    """The stanzas of a deb822 file: [(first line, last line, {field: value}, [comments])]. The comment lines right
    before a stanza belong to it (they go away with it)."""
    linhas = texto.split("\n")
    estrofes, campos, inicio, campo, comentarios, com_inicio = [], None, None, None, [], None
    for i, l in enumerate(linhas + [""]):
        if not l.strip():
            if campos is not None:
                estrofes.append((inicio, i - 1, campos, comentarios))
            campos, campo, comentarios, com_inicio = None, None, [], None
            continue
        if l.startswith("#"):
            if campos is None:
                if com_inicio is None:
                    com_inicio = i
                comentarios.append(l)
            continue
        if campos is None:
            campos, inicio = {}, (com_inicio if com_inicio is not None else i)
        if l[0] in " \t" and campo:
            campos[campo] += "\n" + l.strip()
            continue
        k, sep, v = l.partition(":")
        if sep:
            campo = k.strip().lower()
            campos[campo] = v.strip()
    return estrofes


def _entradas_deb822(caminho, texto):
    nome = os.path.basename(caminho)
    linhas = texto.split("\n")
    saida = []
    for n, (a, b, c, comentarios) in enumerate(_estrofes(texto)):
        if "uris" not in c:
            continue
        rotulo = ""
        for l in comentarios:
            m = re.match(r"^#\s*Name:\s*(.+)$", l)
            if m:
                rotulo = m.group(1).strip()
        chave = c.get("signed-by", "")
        saida.append({"id": f"{nome}:{n}:{_hash(chr(10).join(linhas[a:b + 1]))}", "ficheiro": caminho, "formato": "deb822",
                      "n": n, "ligada": c.get("enabled", "yes").strip().lower() not in ("no", "false", "0"),
                      "tipos": c.get("types", "deb").split(), "uris": c["uris"].split(),
                      "suites": c.get("suites", "").split(), "componentes": c.get("components", "").split(),
                      "arquitecturas": c.get("architectures", "").split(),
                      "chave": chave if CAMINHO.match(chave) else ("(embedded)" if chave else ""),
                      "nome": rotulo, "de_origem": nome in DE_ORIGEM})
    return saida


def ficheiros():
    fs = [PRINCIPAL] if os.path.exists(PRINCIPAL) else []
    try:
        fs += sorted(os.path.join(PASTA, f) for f in os.listdir(PASTA) if f.endswith((".list", ".sources")))
    except OSError:
        pass
    return fs


def lista():
    """Every source of the system, in the order of the files."""
    saida = []
    for f in ficheiros():
        texto = _ler(f)
        if texto is None:
            continue
        if f.endswith(".sources"):
            saida += _entradas_deb822(f, texto)
        else:
            for n, l in enumerate(texto.split("\n")):
                e = _entrada_linha(f, n, l)
                if e:
                    saida.append(e)
    return saida


def conhecida(e):
    """What the window calls a source of LogBeamOS: "base" (the base of the system: desktop, Firefox, Thunderbird),
    "logbeamos", "ubuntu", "wine", or None."""
    u = " ".join(e["uris"])
    # 1.0.0-9: the base comes from the LogBeamOS repository (logbeam.org/apt/base); the origin one is still the base
    if "packages.linuxmint.com" in u or "logbeam.org/apt/base" in u:
        return "base"
    if "logbeam.org" in u:
        return "logbeamos"
    if re.search(r"//[a-z.]*ubuntu\.com/", u):
        return "ubuntu"
    if "winehq.org" in u:
        return "wine"
    return None


def procura(id_):
    for e in lista():
        if e["id"] == id_:
            return e
    raise ValueError("the source changed in the meantime: open the list again")


def _sem_barra(u):
    return u.rstrip("/")


def existe(uri, suite):
    return any(_sem_barra(uri) in map(_sem_barra, e["uris"]) and suite in e["suites"] for e in lista())


# --- Signing keys
def le_chave(dados):
    """(key in binary form, [fingerprints]) of an OpenPGP public key, given in binary form or as ASCII armour.
    ValueError("chave") when it is not one (or when it carries a secret key)."""
    if not dados or len(dados) > MAX_CHAVE:
        raise ValueError("chave")
    with tempfile.TemporaryDirectory(prefix="lb-chave-") as d:
        os.chmod(d, 0o700)
        f = os.path.join(d, "chave")
        with open(f, "wb") as s:
            s.write(dados)
        env = dict(os.environ, LC_ALL="C")
        base = ["gpg", "--batch", "--no-tty", "--homedir", d, "--no-default-keyring", "--keyring", os.path.join(d, "vazio.gpg")]
        r = subprocess.run(base + ["--with-colons", "--show-keys", f], capture_output=True, env=env)
        linhas = r.stdout.decode("utf-8", "replace").splitlines()
        if r.returncode or not any(l.startswith("pub:") for l in linhas) or \
                any(l.startswith(("sec:", "ssb:")) for l in linhas):
            raise ValueError("chave")
        impressoes, depois_pub = [], False
        for l in linhas:
            if l.startswith("pub:"):
                depois_pub = True
            elif l.startswith("fpr:") and depois_pub:
                impressoes.append(l.split(":")[9])
                depois_pub = False
        if dados.lstrip().startswith(b"-----BEGIN PGP"):
            r = subprocess.run(base + ["--output", f + ".gpg", "--dearmor", f], capture_output=True, env=env)
            if r.returncode:
                raise ValueError("chave")
            with open(f + ".gpg", "rb") as s:
                dados = s.read()
        return dados, impressoes


def _de_pacote(caminho):
    """True when the file belongs to an installed package (dpkg): never deleted here."""
    return subprocess.run(["dpkg-query", "-S", caminho], capture_output=True).returncode == 0


def _livre(base, so_chave=False):
    """A file name not used yet by a source and its key (or only by a key): base, base-2, base-3…"""
    nome, i = base, 2
    while any(os.path.exists(p) for p in ([] if so_chave else [f"{PASTA}/{nome}.sources", f"{PASTA}/{nome}.list"]) +
              [f"{CHAVES}/{nome}.gpg"]):
        nome, i = f"{base}-{i}", i + 1
    return nome


def _base(nome):
    s = unicodedata.normalize("NFKD", nome).encode("ascii", "ignore").decode().lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:40] or "fonte"


def chaves_orfas(antes):
    """The key files of "antes" that no source uses any more and that no package owns: deleted. Returns them."""
    usadas = {e["chave"] for e in lista()}
    apagadas = []
    for c in antes:
        if c and c.startswith("/") and c not in usadas and os.path.isfile(c) and not _de_pacote(c):
            os.unlink(c)
            apagadas.append(c)
    return apagadas


# --- What the user types
def analisa(linha):
    """The parts of a source line typed by the user: "deb [arch=… signed-by=…] URI SUITE [COMPONENT …]".
    ValueError with the reason, a key of the window texts: "linha", "uri", "suite", "componentes"."""
    m = LINHA.match(" ".join((linha or "").split()))
    if not m or m.group("off"):
        raise ValueError("linha")
    uri, suite, comps = m.group("uri"), m.group("suite"), m.group("comp").split()
    if not URI.match(uri):
        raise ValueError("uri")
    if not SUITE.match(suite) or suite.startswith("/") or ".." in suite:
        raise ValueError("suite")
    if suite.endswith("/") and comps or not suite.endswith("/") and not comps or \
            not all(COMPONENTE.match(c) for c in comps):
        raise ValueError("componentes")
    opc = _opcoes(m.group("opc"))
    # Suppliers often list every architecture they publish ("arch=amd64,arm64,armhf"): only those of this computer stay
    arq = [a for a in opc.get("arch", "").split(",") if a]
    if any(not re.match(r"^[a-z0-9]+$", a) for a in arq):
        raise ValueError("linha")
    arq = [a for a in arq if a in ARQUITECTURAS]
    chave = opc.get("signed-by", "")
    return {"tipo": m.group("tipo"), "uri": uri, "suite": suite, "componentes": comps, "arquitecturas": arq,
            "chave": chave if CAMINHO.match(chave) else ""}


def ppa(texto, codinome):
    """("deb https://ppa.launchpadcontent.net/OWNER/NAME/ubuntu CODENAME main", OWNER, NAME) of "ppa:OWNER/NAME"."""
    m = re.match(r"^ppa:([a-z0-9][a-z0-9+.-]*)/([a-z0-9][a-z0-9+.-]*)$", (texto or "").strip())
    if not m:
        return None
    return f"deb https://ppa.launchpadcontent.net/{m.group(1)}/{m.group(2)}/ubuntu {codinome} main", m.group(1), m.group(2)


def codinome():
    """The Ubuntu release LogBeamOS is built on (noble): the one PPAs are published for."""
    for f in ("/etc/os-release", "/etc/upstream-release/lsb-release"):
        texto = _ler(f) or ""
        m = re.search(r"^(?:UBUNTU_CODENAME|DISTRIB_CODENAME)=\"?([a-z]+)", texto, re.M)
        if m:
            return m.group(1)
    return "noble"


def versao_ubuntu():
    """24.04: the Ubuntu release LogBeamOS is built on, as the window names its sources."""
    m = re.search(r'^DISTRIB_RELEASE="?([\d.]+)', _ler("/etc/upstream-release/lsb-release") or "", re.M)
    return m.group(1) if m else "24.04"


def nome_valido(nome):
    nome = " ".join((nome or "").split())
    if not nome or len(nome) > 60 or any(unicodedata.category(c)[0] == "C" for c in nome):
        raise ValueError("nome")
    return nome


# --- Changes (programas-raiz, as root)
def cria(nome, linha, chave=None):
    """A new source in a file of its own, with its key. Returns (sources file, key file or "", [fingerprints])."""
    nome = nome_valido(nome)
    p = analisa(linha)
    if existe(p["uri"], p["suite"]):
        raise ValueError("existe")
    base = _livre(_base(nome))
    texto = ["# LogBeamOS: source added in the LogBeamOS Software Manager", f"# Name: {nome}", f"Types: {p['tipo']}",
             f"URIs: {p['uri']}", f"Suites: {p['suite']}"]
    if p["componentes"]:
        texto.append("Components: " + " ".join(p["componentes"]))
    if p["arquitecturas"]:
        texto.append("Architectures: " + " ".join(p["arquitecturas"]))
    f_chave, impressoes = "", []
    if chave:
        binario, impressoes = le_chave(chave)
        os.makedirs(CHAVES, mode=0o755, exist_ok=True)
        f_chave = f"{CHAVES}/{base}.gpg"
        _grava_bin(f_chave, binario)
        texto.append(f"Signed-By: {f_chave}")
    elif p["chave"] and os.path.isfile(p["chave"]):
        texto.append(f"Signed-By: {p['chave']}")
    try:
        _grava(f"{PASTA}/{base}.sources", "\n".join(texto) + "\n")
    except BaseException:
        if f_chave and os.path.exists(f_chave):
            os.unlink(f_chave)
        raise
    return f"{PASTA}/{base}.sources", f_chave, impressoes


def _linhas_da_estrofe(e):
    texto = _ler(e["ficheiro"]) or ""
    a, b, _, _ = _estrofes(texto)[e["n"]]
    return texto.split("\n"), a, b


def liga(id_, ligar):
    """Switches a source on or off (any source, those of LogBeamOS included)."""
    e = procura(id_)
    if e["ligada"] == ligar:
        return e
    if e["formato"] == "linha":
        linhas = (_ler(e["ficheiro"]) or "").split("\n")
        l = linhas[e["n"]]
        linhas[e["n"]] = re.sub(r"^\s*#\s*", "", l) if ligar else "# " + l.lstrip()
    else:
        linhas, a, b = _linhas_da_estrofe(e)
        campos = [i for i in range(a, b + 1) if re.match(r"^enabled\s*:", linhas[i], re.I)]
        for i in reversed(campos):
            del linhas[i]
        if not ligar:
            primeiro = next(i for i in range(a, b + 1) if linhas[i].strip() and not linhas[i].startswith("#"))
            linhas.insert(primeiro, "Enabled: no")
    _grava(e["ficheiro"], "\n".join(linhas))
    return e


def apaga(id_):
    """Deletes a source that did not come with LogBeamOS, and its key when nothing else uses it. Returns the deleted
    key files."""
    e = procura(id_)
    if e["de_origem"]:
        raise ValueError("origem")
    if e["formato"] == "linha":
        linhas = (_ler(e["ficheiro"]) or "").split("\n")
        del linhas[e["n"]]
    else:
        linhas, a, b = _linhas_da_estrofe(e)
        del linhas[a:b + 1]
        while a < len(linhas) and a > 0 and not linhas[a].strip() and not linhas[a - 1].strip():
            del linhas[a]
    resto = "\n".join(linhas)
    vazio = not any(_entrada_linha(e["ficheiro"], n, l) for n, l in enumerate(linhas)) if e["formato"] == "linha" \
        else not any("uris" in c for _, _, c, _ in _estrofes(resto))
    if vazio and e["ficheiro"] != PRINCIPAL:
        os.unlink(e["ficheiro"])
    else:
        _grava(e["ficheiro"], resto)
    return chaves_orfas([e["chave"]])


def poe_chave(id_, chave):
    """A new signing key for a source that did not come with LogBeamOS (a source of another program whose key is
    missing, for example). Returns (key file, [fingerprints])."""
    e = procura(id_)
    if e["de_origem"]:
        raise ValueError("origem")
    binario, impressoes = le_chave(chave)
    antiga = e["chave"] if e["chave"].startswith("/") else ""
    outras = sum(1 for x in lista() if x["chave"] == antiga)
    if antiga and antiga.startswith(CHAVES + "/") and outras == 1 and not _de_pacote(antiga):
        f_chave = antiga
    else:
        os.makedirs(CHAVES, mode=0o755, exist_ok=True)
        f_chave = f"{CHAVES}/{_livre(_base(e['nome'] or os.path.basename(e['ficheiro']).rsplit('.', 1)[0]), True)}.gpg"
    _grava_bin(f_chave, binario)
    if e["formato"] == "linha":
        linhas = (_ler(e["ficheiro"]) or "").split("\n")
        m = LINHA.match(linhas[e["n"]].strip())
        opc = [o for o in (m.group("opc") or "").split() if not o.lower().startswith("signed-by=")]
        opc.append(f"signed-by={f_chave}")
        linhas[e["n"]] = ("# " if m.group("off") else "") + f"{m.group('tipo')} [{' '.join(opc)}] {m.group('uri')} " \
            f"{m.group('suite')}" + (" " + " ".join(m.group("comp").split()) if m.group("comp").split() else "")
    else:
        linhas, a, b = _linhas_da_estrofe(e)
        i = a
        fim = b
        while i <= fim:
            if re.match(r"^signed-by\s*:", linhas[i], re.I):
                j = i + 1
                while j <= fim and linhas[j][:1] in (" ", "\t"):
                    j += 1
                del linhas[i:j]
                fim -= j - i
                continue
            i += 1
        primeiro = next(k for k in range(a, fim + 1) if linhas[k].strip() and not linhas[k].startswith("#"))
        linhas.insert(fim + 1 if fim >= primeiro else primeiro, f"Signed-By: {f_chave}")
    _grava(e["ficheiro"], "\n".join(linhas))
    if antiga and antiga != f_chave:
        chaves_orfas([antiga])
    return f_chave, impressoes


# --- The daily refresh
def rede_para_fundo():
    """None when a download in the background may go ahead; otherwise the reason: no Internet connection, or a metered
    connection (mobile data). Asked to NetworkManager; without it, apt itself tells."""
    def propriedade(nome):
        r = subprocess.run(["busctl", "get-property", "org.freedesktop.NetworkManager", "/org/freedesktop/NetworkManager",
                            "org.freedesktop.NetworkManager", nome], capture_output=True, text=True)
        partes = r.stdout.split()
        return int(partes[1]) if not r.returncode and len(partes) == 2 and partes[1].isdigit() else None
    estado = propriedade("State")
    if estado is None:
        return None
    if estado < 70:           # NM_STATE_CONNECTED_GLOBAL
        return "no Internet connection"
    if propriedade("Metered") in (1, 3):   # NM_METERED_YES, NM_METERED_GUESS_YES
        return "metered connection"
    return None


def guarda_falhas(falhas):
    """The sources that failed in the last refresh, [(URL SUITE, reason)], for the window (it shows them in red)."""
    os.makedirs(os.path.dirname(F_FALHAS), exist_ok=True)
    _grava(F_FALHAS, "".join(f"{f}\t{' '.join(m.split())}\n" for f, m in falhas))


def falhas():
    """{URL SUITE: reason} of the sources that failed in the last refresh."""
    return dict(l.split("\t", 1) for l in (_ler(F_FALHAS) or "").splitlines() if "\t" in l)


def falha_de(e, todas):
    """The reason why this source failed in the last refresh, or None."""
    uris = [u.rstrip("/") for u in e["uris"]]
    for f, m in todas.items():
        partes = f.split()
        if partes and partes[0].rstrip("/") in uris and (len(partes) < 2 or partes[1] in e["suites"]):
            return m
    return None


def marca():
    os.makedirs(os.path.dirname(CARIMBO), exist_ok=True)
    _grava(CARIMBO, time.strftime("%Y-%m-%d %H:%M:%S") + "\n")


def ultima():
    """When the package lists were last made again (epoch seconds), or None."""
    try:
        return os.path.getmtime(CARIMBO)
    except OSError:
        return None


def feita_hoje():
    t = ultima()
    return t is not None and time.strftime("%Y-%m-%d", time.localtime(t)) == time.strftime("%Y-%m-%d")
