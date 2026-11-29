# Code & Powered by: Octávio Filipe Pereira Gonçalves / CT7BFV
# © 2026 Octávio Filipe Pereira Gonçalves — Todos os direitos reservados
# Licença GPL v3 (https://www.gnu.org/licenses/gpl-3.0.pt-br.html | https://www.gnu.org/licenses/gpl-3.0.html.en)
# LogBeamOS Mobility: joins the QSOs of two copies of the same logbook (PC and USB drive) and copies the Windows
# registry keys of one program. Three-way, with one base per side: the base of a side is the list of QSOs that side
# had right after the last synchronisation. A QSO missing on one side that the other side did not change was
# deleted there, and is deleted on the other side too; it is not added back.
#   ADIF (WSJT-X, JTDX, JS8Call, Fldigi): the file is written again, unchanged records byte for byte.
#   SQLite: Log4OM 2 (table Log, key qsoid), N1MM+ and Not1MM (table DXLOG, key ID; contests are matched by name
#   and start date, because each database numbers them on its own), KLog (table log; bands, modes and logs are
#   matched by name).
#   MariaDB: CQRLOG (its data folder, on working copies with a private server; see the CQRLOG section).
# These functions work on plain files. lb_mobility calls them on working copies (never on the files in place, so a
# failure leaves the logbooks as they were, and SQLite never leaves files owned by root next to them) and only
# when the program is closed. When the QSO table does not have the same columns on both sides (different program
# versions), nothing is joined: lb_mobility writes the missing QSOs to an ADIF file for the user to import.
import decimal
import hashlib
import json
import os
import re
import shutil
import sqlite3
import subprocess
import time

# ---------------------------------------------------------------------------------------------------------------
# Three-way decision


def tres_vias(base_pc, base_pen, pc, pen, preferido="pc"):
    """All arguments {id: hash}. Returns (result, conflicts): result {id: "pc" | "pen"} says whose version each
    QSO that stays keeps; conflicts lists the ids changed in different ways on both sides (preferido wins)."""
    resultado, conflitos = {}, []
    for i in set(base_pc) | set(base_pen) | set(pc) | set(pen):
        p, n = pc.get(i), pen.get(i)
        mudou_pc, mudou_pen = p != base_pc.get(i), n != base_pen.get(i)
        if p is not None and n is not None:
            if p == n:
                resultado[i] = "pc"
            elif mudou_pc and not mudou_pen:
                resultado[i] = "pc"
            elif mudou_pen and not mudou_pc:
                resultado[i] = "pen"
            else:
                resultado[i] = preferido
                conflitos.append(i)
        elif p is not None:
            # only on the PC: deleted on the drive (it was there and the PC did not change it) or new / changed
            if not (i in base_pen and not mudou_pc):
                resultado[i] = "pc"
        elif n is not None:
            if not (i in base_pc and not mudou_pen):
                resultado[i] = "pen"
    return resultado, sorted(conflitos)


def contas(resultado, pc, pen, conflitos):
    """How many QSOs each side receives and loses."""
    return {
        "para_pen": sum(1 for i, s in resultado.items() if s == "pc" and pen.get(i) != pc[i]),
        "para_pc": sum(1 for i, s in resultado.items() if s == "pen" and pc.get(i) != pen[i]),
        "apagados_pc": sum(1 for i in pc if i not in resultado),
        "apagados_pen": sum(1 for i in pen if i not in resultado),
        "conflitos": len(conflitos), "total": len(resultado)}


def _resumo(pares):
    h = hashlib.sha1()
    for k, v in pares:
        h.update(str(k).encode("utf-8", "replace") + b"\x1f" + ("" if v is None else str(v)).encode("utf-8", "replace")
                 + b"\x1e")
    return h.hexdigest()[:20]


# ---------------------------------------------------------------------------------------------------------------
# ADIF

_ETIQUETA = re.compile(r"<([A-Za-z0-9_]+)(?::(\d+))?(?::[A-Za-z])?>")
CABECALHO = "LogBeamOS Mobility\n<adif_ver:5>3.1.4\n<programid:18>LogBeamOS Mobility\n<eoh>\n"


def adif_le(caminho):
    """(header, [(id, hash, raw text)]). Read as latin-1, so field lengths count bytes, as ADIF does."""
    with open(caminho, "rb") as f:
        texto = f.read().decode("latin-1")
    m = re.search(r"<eoh>", texto, re.I)
    cabecalho, pos = (texto[:m.end()], m.end()) if m else ("", 0)
    registos, campos, inicio = [], [], None
    while True:
        m = _ETIQUETA.search(texto, pos)
        if not m:
            break
        nome = m.group(1).upper()
        if inicio is None:
            inicio = m.start()
        if nome == "EOR":
            registos.append(_registo(campos, texto[inicio:m.end()]))
            campos, inicio, pos = [], None, m.end()
            continue
        n = int(m.group(2) or 0)
        campos.append((nome, texto[m.end():m.end() + n]))
        pos = m.end() + n
    return cabecalho, registos


def _registo(campos, bruto):
    d = {}
    for k, v in campos:
        d.setdefault(k, v.strip())
    ident = "|".join([d.get("CALL", "").upper(), d.get("QSO_DATE", ""), d.get("TIME_ON", "")[:4],
                      d.get("BAND", "").lower(), d.get("MODE", "").upper()])
    return ident, _resumo(sorted((k, v.strip()) for k, v in campos)), bruto


def adif_qsos(caminho):
    """{id: hash} of an ADIF file (empty if it is missing)."""
    if not os.path.exists(caminho):
        return {}
    return {i: h for i, h, _b in adif_le(caminho)[1]}


def adif_escreve(caminho, cabecalho, brutos):
    texto = cabecalho
    if texto and not texto.endswith("\n"):
        texto += "\n"
    texto += "".join(b + "\n" for b in brutos)
    with open(caminho, "wb") as f:
        f.write(texto.encode("latin-1", "replace"))


def adif_junta(pc, pen, base_pc, base_pen, preferido="pc"):
    """Joins two ADIF files in place (either may be missing; it is then created). Returns the stats."""
    cab_pc, reg_pc = adif_le(pc) if os.path.exists(pc) else ("", [])
    cab_pen, reg_pen = adif_le(pen) if os.path.exists(pen) else ("", [])
    d_pc = {i: (h, b) for i, h, b in reg_pc}
    d_pen = {i: (h, b) for i, h, b in reg_pen}
    h_pc, h_pen = {i: v[0] for i, v in d_pc.items()}, {i: v[0] for i, v in d_pen.items()}
    res, conflitos = tres_vias(base_pc, base_pen, h_pc, h_pen, preferido)
    ordem, vistos, brutos, final = [i for i, _h, _b in reg_pc] + [i for i, _h, _b in reg_pen], set(), [], {}
    for i in ordem:
        if i in vistos or i not in res:
            continue
        vistos.add(i)
        h, b = (d_pc if res[i] == "pc" else d_pen)[i]
        brutos.append(b)
        final[i] = h
    for alvo, cab, h_alvo in ((pc, cab_pc or cab_pen, h_pc), (pen, cab_pen or cab_pc, h_pen)):
        if h_alvo != final or not os.path.exists(alvo):
            adif_escreve(alvo, cab or CABECALHO, brutos)
    return contas(res, h_pc, h_pen, conflitos)


# ---------------------------------------------------------------------------------------------------------------
# SQLite logbooks
#
# Each type: the QSO table, the column that identifies a QSO (when the program keeps one) and the columns that
# identify it otherwise, the columns left out of the summary, the auto-numbered column (numbered again by the
# target), and the columns that point to rows of other tables (refs). Refs are compared and copied by the content
# of the row they point to, never by its number, because each database numbers its own rows; a missing row is
# copied too when the program lets the user make it (contests, logs), not when it comes with the program (bands,
# modes: a QSO whose band or mode the other side does not know is not joined, and is counted).

_CONCURSO = {"tabela": "ContestInstance", "id": "ContestNR", "chave": ("ContestName", "StartDate"), "criar": True,
             "outros_ids": ("ContestID",)}
TIPOS = {
    "log4om": {"tabela": "Log", "id": "qsoid", "chave": ("qsodate", "callsign"), "excluir": (), "auto": None,
               "refs": {}},
    "n1mm": {"tabela": "DXLOG", "id": "ID", "chave": ("TS", "Call"), "excluir": (), "auto": None,
             "refs": {"ContestNR": _CONCURSO}},
    "not1mm": {"tabela": "DXLOG", "id": "ID", "chave": ("TS", "Call"), "excluir": ("Dirty",), "auto": None,
               "refs": {"ContestNR": _CONCURSO}},
    # KLog 2.3.3 (src/database.cpp): UNIQUE (call, qso_date, bandid, modeid, lognumber)
    "klog": {"tabela": "log", "id": None, "chave": ("call", "qso_date", "bandid", "modeid", "lognumber"),
             "excluir": (), "auto": "id",
             "refs": {"bandid": {"tabela": "band", "id": "id", "chave": ("name",), "criar": False},
                      "modeid": {"tabela": "mode", "id": "id", "chave": ("name", "submode"), "criar": False},
                      "lognumber": {"tabela": "logs", "id": "id", "criar": True,
                                    "chave": ("stationcall", "logdate", "comment", "logtype")}}},
}
_SEM_ID = {"", "0" * 16, "0" * 32}


class ErroQSO(Exception):
    pass


def _liga(caminho, so_ler=False):
    if so_ler:
        return sqlite3.connect("file:%s?mode=ro" % caminho, uri=True)
    return sqlite3.connect(caminho)


def _q(nome):
    return '"%s"' % nome.replace('"', '""')


def _colunas(c, tabela):
    return [r[1] for r in c.execute("PRAGMA table_info(%s)" % _q(tabela))]


def _refs(c, tipo):
    """{column: {number: content}} for the columns of the type that point to rows of other tables."""
    res = {}
    for col, r in TIPOS[tipo]["refs"].items():
        try:
            campos = ", ".join("coalesce(%s, '')" % _q(x) for x in r["chave"])
            res[col] = {linha[0]: tuple(str(x) for x in linha[1:]) for linha in c.execute(
                "SELECT %s, %s FROM %s" % (_q(r["id"]), campos, _q(r["tabela"])))}
        except sqlite3.Error:
            res[col] = {}
    return res


def _ident(tipo, linha, cols, refs):
    t = TIPOS[tipo]
    if t["id"] and t["id"] in cols:
        v = linha[cols.index(t["id"])]
        if v is not None and str(v) not in _SEM_ID:
            return str(v)
    partes = []
    for n in t["chave"]:
        if n not in cols:
            continue
        v = linha[cols.index(n)]
        if n in refs:
            v = "/".join(refs[n].get(v, ("?", str(v))))
        partes.append(str("" if v is None else v).strip().upper())
    return "|".join(partes)


def _resumo_linha(tipo, linha, cols, refs):
    t = TIPOS[tipo]
    pares = []
    for n, v in zip(cols, linha):
        if n in t["excluir"] or n == t["auto"]:
            continue
        if n in refs:
            v = refs[n].get(v, ("?", str(v)))
        pares.append((n, v))
    return _resumo(pares)


def sqlite_qsos(caminho, tipo):
    """{id: hash} of the QSOs of one logbook (empty if the file is missing)."""
    if not os.path.exists(caminho):
        return {}
    t = TIPOS[tipo]
    c = _liga(caminho, so_ler=True)
    try:
        cols = _colunas(c, t["tabela"])
        if not cols:
            return {}
        refs = _refs(c, tipo)
        return {_ident(tipo, linha, cols, refs): _resumo_linha(tipo, linha, cols, refs)
                for linha in c.execute("SELECT * FROM %s" % _q(t["tabela"]))}
    finally:
        c.close()


def sqlite_compativeis(a, b, tipo):
    """True when the QSO table has the same columns in both files (a missing file is compatible)."""
    if not (os.path.exists(a) and os.path.exists(b)):
        return True
    ca, cb = _liga(a, True), _liga(b, True)
    try:
        return _colunas(ca, TIPOS[tipo]["tabela"]) == _colunas(cb, TIPOS[tipo]["tabela"]) != []
    finally:
        ca.close()
        cb.close()


def sqlite_junta(pc, pen, base_pc, base_pen, tipo, preferido="pc"):
    """Joins the QSOs of two SQLite logbooks in place. A missing file is first made as a copy of the other one
    without its QSOs. Returns the stats ("nao_juntados": QSOs left out because the other side lacks their band or
    mode)."""
    if not os.path.exists(pc) and not os.path.exists(pen):
        return contas({}, {}, {}, [])
    q_pc, q_pen = sqlite_qsos(pc, tipo), sqlite_qsos(pen, tipo)
    res, conflitos = tres_vias(base_pc, base_pen, q_pc, q_pen, preferido)
    est = contas(res, q_pc, q_pen, conflitos)
    est["nao_juntados"] = 0
    origem_original = {"pc": pc, "pen": pen}
    for lado, alvo, q_alvo in (("pc", pc, q_pc), ("pen", pen, q_pen)):
        outro = "pen" if lado == "pc" else "pc"
        q_outro = q_pen if lado == "pc" else q_pc
        origem = origem_original[outro]
        if not os.path.exists(alvo):
            shutil.copyfile(origem, alvo)
            _esvazia(alvo, tipo)
            q_alvo = {}
        trazer = [i for i, s in res.items() if s == outro and q_alvo.get(i) != q_outro[i]]
        tirar = [i for i in q_alvo if i not in res]
        n = _aplica(alvo, origem, tipo, trazer, tirar) if (trazer or tirar) else 0
        est["nao_juntados"] += n
        est["nao_juntados_" + lado] = n      # the side that lacks the band or mode
    return est


def _esvazia(caminho, tipo):
    c = _liga(caminho)
    try:
        c.execute("DELETE FROM %s" % _q(TIPOS[tipo]["tabela"]))
        c.commit()
    finally:
        c.close()


def _linhas(c, tipo, ids, refs):
    """(columns, {id: (rowid, row)}) for the given ids."""
    t = TIPOS[tipo]
    cols = _colunas(c, t["tabela"])
    quero, res = set(ids), {}
    for linha in c.execute("SELECT rowid, * FROM %s" % _q(t["tabela"])):
        i = _ident(tipo, linha[1:], cols, refs)
        if i in quero:
            res[i] = (linha[0], linha[1:])
    return cols, res


def _aplica(alvo, origem, tipo, trazer, tirar):
    """Deletes from alvo the QSOs in tirar and the old version of those in trazer, then inserts those of origem.
    One transaction: if anything fails, alvo stays as it was. Returns how many QSOs could not be joined."""
    t = TIPOS[tipo]
    c, o = _liga(alvo), _liga(origem, so_ler=True)
    c.isolation_level = None
    falhados = 0
    try:
        refs_a, refs_o = _refs(c, tipo), _refs(o, tipo)
        _cols, no_alvo = _linhas(c, tipo, set(trazer) | set(tirar), refs_a)
        cols_o, da_origem = _linhas(o, tipo, trazer, refs_o)
        inverso = {col: {v: k for k, v in m.items()} for col, m in refs_a.items()}
        c.execute("BEGIN")
        for i in set(trazer) | set(tirar):
            if i in no_alvo:
                c.execute("DELETE FROM %s WHERE rowid = ?" % _q(t["tabela"]), (no_alvo[i][0],))
        sql = "INSERT INTO %s (%s) VALUES (%s)" % (_q(t["tabela"]), ",".join(_q(x) for x in cols_o),
                                                    ",".join("?" * len(cols_o)))
        for i in trazer:
            if i not in da_origem:
                continue
            linha = list(da_origem[i][1])
            try:
                for col, r in t["refs"].items():
                    if col not in cols_o or linha[cols_o.index(col)] is None:
                        continue
                    k = cols_o.index(col)
                    conteudo = refs_o[col].get(linha[k])
                    if conteudo is None:
                        continue          # points to nothing on its own side: kept as it is
                    if conteudo in inverso[col]:
                        linha[k] = inverso[col][conteudo]
                    elif r["criar"]:
                        novo = _copia_ref(c, o, r, linha[k])
                        inverso[col][conteudo] = novo
                        linha[k] = novo
                    else:
                        raise ErroQSO(col)
            except ErroQSO:
                falhados += 1
                continue
            if t["auto"] and t["auto"] in cols_o:
                linha[cols_o.index(t["auto"])] = None
            c.execute(sql, linha)
        c.execute("COMMIT")
    except Exception:
        try:
            c.execute("ROLLBACK")
        except sqlite3.Error:
            pass
        raise
    finally:
        c.close()
        o.close()
    return falhados


def _copia_ref(c, o, r, numero):
    """Copies the row numero of table r["tabela"] from the source to the target, with the next free numbers."""
    cols = _colunas(o, r["tabela"])
    linha = list(o.execute("SELECT * FROM %s WHERE %s = ?" % (_q(r["tabela"]), _q(r["id"])), (numero,)).fetchone())
    novo = None
    for col in (r["id"],) + tuple(r.get("outros_ids", ())):
        if col in cols:
            v = c.execute("SELECT coalesce(max(%s), 0) + 1 FROM %s" % (_q(col), _q(r["tabela"]))).fetchone()[0]
            linha[cols.index(col)] = v
            if col == r["id"]:
                novo = v
    c.execute("INSERT INTO %s (%s) VALUES (%s)" % (_q(r["tabela"]), ",".join(_q(x) for x in cols),
                                                   ",".join("?" * len(cols))), linha)
    return novo


def sqlite_para_adif(origem, tipo, ids, destino):
    """Writes to destino an ADIF file with the QSOs ids of origem: the main fields, for the user to import in the
    program when the two databases cannot be joined. Returns how many QSOs were written."""
    c = _liga(origem, so_ler=True)
    try:
        refs = _refs(c, tipo)
        cols, linhas = _linhas(c, tipo, ids, refs)
    finally:
        c.close()
    low = [x.lower() for x in cols]
    if tipo == "log4om":
        mapa = {"callsign": "CALL", "band": "BAND", "mode": "MODE", "freq": "FREQ", "rstsent": "RST_SENT",
                "rstrcvd": "RST_RCVD", "gridsquare": "GRIDSQUARE", "name": "NAME", "comment": "COMMENT"}
        data = "qsodate"
    elif tipo == "klog":
        mapa = {"call": "CALL", "rst_sent": "RST_SENT", "rst_rcvd": "RST_RCVD", "gridsquare": "GRIDSQUARE",
                "name": "NAME", "comment": "COMMENT", "freq": "FREQ"}
        data = "qso_date"
    else:
        mapa = {"call": "CALL", "mode": "MODE", "snt": "RST_SENT", "rcv": "RST_RCVD", "gridsquare": "GRIDSQUARE",
                "name": "NAME", "comment": "COMMENT"}
        data = "ts"
    saida = [CABECALHO]
    for _i, (_rid, linha) in sorted(linhas.items()):
        campos = [(adif, str(linha[low.index(col)])) for col, adif in mapa.items()
                  if col in low and linha[low.index(col)] not in (None, "")]
        if data in low and linha[low.index(data)]:
            s = str(linha[low.index(data)]).replace("T", " ")
            campos += [("QSO_DATE", s[:10].replace("-", "")), ("TIME_ON", s[11:19].replace(":", ""))]
        if tipo in ("n1mm", "not1mm") and "freq" in low and linha[low.index("freq")]:
            campos.append(("FREQ", "%.6f" % (float(linha[low.index("freq")]) / 1000.0)))
        if tipo == "klog":
            banda = refs["bandid"].get(linha[cols.index("bandid")]) if "bandid" in cols else None
            modo = refs["modeid"].get(linha[cols.index("modeid")]) if "modeid" in cols else None
            if banda:
                campos.append(("BAND", banda[0].lower()))
            if modo:
                campos.append(("MODE", modo[0]))
                if modo[1] and modo[1] != modo[0]:
                    campos.append(("SUBMODE", modo[1]))
        saida.append("".join("<%s:%d>%s" % (k, len(v.encode("latin-1", "replace")), v) for k, v in campos)
                     + "<eor>\n")
    with open(destino, "wb") as f:
        f.write("".join(saida).encode("latin-1", "replace"))
    return len(linhas)


# ---------------------------------------------------------------------------------------------------------------
# CQRLOG: the MariaDB data folder of the program (~/.config/cqrlog/database). Joined on working copies of the two
# folders, each with a private server (the system's mariadbd on a socket inside the working copy, no network, no
# passwords), the way CQRLOG itself runs its database. Each log is a database cqrlogNNN, with the QSOs in
# cqrlog_main (CQRLOG 2.5.2); a QSO is the same QSO when callsign, date, time, band and mode are the same (CQRLOG's
# own duplicate check). CQRLOG's triggers write every insert and delete to log_changes, for the uploads to online
# logs: the rows this joining causes there are deleted again, so that each side keeps only its own pending uploads
# (a QSO is uploaded by the side where it was made). A log that exists on one side only is copied whole to the
# other side (tables, rows, views and triggers) with an empty log_changes.

MARIADBD = next((x for x in ("/usr/sbin/mariadbd", "/usr/sbin/mysqld") if os.path.exists(x)), "/usr/sbin/mariadbd")
MARIADB = next((x for x in ("/usr/bin/mariadb", "/usr/bin/mysql") if os.path.exists(x)), "/usr/bin/mariadb")
_LOG_CQR = re.compile(r"^cqrlog\d{3}$")
_CHAVE_CQR = ("callsign", "qsodate", "time_on", "band", "mode")
_NOSSOS = (".mobility.sock", ".mobility.pid", ".mobility.err")


def _desfaz_escape(s):
    """Undoes the escaping of the mariadb client in batch mode (\\n, \\t, \\0, \\\\)."""
    return re.sub(r"\\(.)", lambda m: {"n": "\n", "t": "\t", "0": "\0"}.get(m.group(1), m.group(1)), s)


class Mariadb:
    """A private MariaDB server on a working copy of a CQRLOG data folder."""

    def __init__(self, pasta):
        self.pasta = pasta
        self.sock = os.path.join(pasta, _NOSSOS[0])
        self.p = subprocess.Popen(
            [MARIADBD, "--no-defaults", "--datadir=" + pasta, "--socket=" + self.sock, "--skip-networking",
             "--skip-grant-tables", "--user=root", "--pid-file=" + os.path.join(pasta, _NOSSOS[1]),
             "--log-error=" + os.path.join(pasta, _NOSSOS[2]), "--innodb-buffer-pool-size=16M",
             "--character-set-server=utf8", "--collation-server=utf8_bin", "--skip-log-bin"],
            stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        fim = time.time() + 120
        while time.time() < fim:
            if self.p.poll() is not None:
                raise ErroQSO("mariadb: " + self._registo())
            if os.path.exists(self.sock) and self._corre("SELECT 1", ignora=True) is not None:
                return
            time.sleep(0.3)
        self.fecha()
        raise ErroQSO("mariadb: sem resposta")

    def _registo(self):
        try:
            with open(os.path.join(self.pasta, _NOSSOS[2]), encoding="utf-8", errors="replace") as f:
                return f.read()[-400:]
        except OSError:
            return ""

    def _corre(self, sql, db=None, ignora=False):
        cmd = [MARIADB, "--no-defaults", "--socket=" + self.sock, "-u", "root", "-N", "-B",
               "--default-character-set=utf8mb4"] + ([db] if db else [])
        r = subprocess.run(cmd, input=sql, capture_output=True, text=True, encoding="utf-8", errors="replace",
                           timeout=900)
        if r.returncode != 0:
            if ignora:
                return None
            raise ErroQSO("sql: " + r.stderr.strip()[:400])
        return [[_desfaz_escape(x) for x in ln.split("\t")] for ln in r.stdout.split("\n") if ln != ""]

    def linhas(self, sql, db=None):
        return self._corre(sql, db)

    def fecha(self):
        if self.p.poll() is None:
            self._corre("SHUTDOWN", ignora=True)
            try:
                self.p.wait(120)
            except subprocess.TimeoutExpired:
                self.p.kill()
                self.p.wait()
        for f in _NOSSOS:
            try:
                os.unlink(os.path.join(self.pasta, f))
            except OSError:
                pass

    def __enter__(self):
        return self

    def __exit__(self, *_a):
        self.fecha()


def _lit(v):
    if v is None:
        return "NULL"
    if isinstance(v, bool):
        return "1" if v else "0"
    if isinstance(v, (int, decimal.Decimal)):
        return str(v)
    s = str(v).replace("\\", "\\\\").replace("'", "\\'").replace("\n", "\\n").replace("\r", "\\r").replace("\0", "\\0")
    return "'%s'" % s


def _colunas_cqr(srv, db, tabela):
    return [r[0] for r in srv.linhas(
        "SELECT column_name FROM information_schema.columns WHERE table_schema = %s AND table_name = %s "
        "ORDER BY ordinal_position" % (_lit(db), _lit(tabela)))]


def _json(cols):
    return "JSON_OBJECT(%s)" % ", ".join("%s, `%s`" % (_lit(c), c) for c in cols)


def _logs_cqr(srv):
    return {r[0] for r in srv.linhas("SHOW DATABASES") if _LOG_CQR.match(r[0])}


def _qsos_cqr(srv, db):
    """{id: (row number, values, hash)} of the QSOs of one CQRLOG log."""
    cols = [c for c in _colunas_cqr(srv, db, "cqrlog_main") if c != "id_cqrlog_main"]
    res = {}
    for linha in srv.linhas("SELECT id_cqrlog_main, %s FROM cqrlog_main" % _json(cols), db):
        d = json.loads(linha[1], parse_float=decimal.Decimal)
        ident = db + "|" + "|".join(str(d.get(k) if d.get(k) is not None else "").strip().upper() for k in _CHAVE_CQR)
        res[ident] = (int(linha[0]), d, _resumo(sorted((k, d[k]) for k in d)))
    return cols, res


def _tem_tabela(srv, db, tabela):
    return bool(srv.linhas("SELECT 1 FROM information_schema.tables WHERE table_schema = %s AND table_name = %s"
                           % (_lit(db), _lit(tabela))))


def _aplica_cqr(alvo, db, trazer, tirar, q_alvo, q_origem):
    if not trazer and not tirar:
        return
    limpa = _tem_tabela(alvo, db, "log_changes")
    antes = int(alvo.linhas("SELECT coalesce(max(id), 0) FROM log_changes", db)[0][0]) if limpa else 0
    sql = ["START TRANSACTION;"]
    ids = sorted({q_alvo[i][0] for i in set(trazer) | set(tirar) if i in q_alvo})
    if ids:
        sql.append("DELETE FROM cqrlog_main WHERE id_cqrlog_main IN (%s);" % ",".join(str(x) for x in ids))
    for i in trazer:
        d = q_origem[i][1]
        sql.append("INSERT INTO cqrlog_main (%s) VALUES (%s);" % (",".join("`%s`" % c for c in d),
                                                                  ",".join(_lit(d[c]) for c in d)))
    if limpa:
        sql.append("DELETE FROM log_changes WHERE id > %d;" % antes)
    sql.append("COMMIT;")
    alvo.linhas("\n".join(sql), db)


def _copia_log_cqr(origem, alvo, db):
    """Copies a whole CQRLOG log (database) from one server to the other: tables and rows first (no trigger yet, so
    nothing goes to log_changes), then views and triggers; log_changes stays empty."""
    cs = origem.linhas("SELECT default_character_set_name, default_collation_name FROM information_schema.schemata "
                       "WHERE schema_name = %s" % _lit(db))[0]
    alvo.linhas("CREATE DATABASE `%s` CHARACTER SET %s COLLATE %s" % (db, cs[0], cs[1]))
    tabelas = origem.linhas("SELECT table_name, table_type FROM information_schema.tables WHERE table_schema = %s"
                            % _lit(db))
    sql = ["SET FOREIGN_KEY_CHECKS = 0;"]
    for nome, tipo in tabelas:
        if tipo == "BASE TABLE":
            sql.append(origem.linhas("SHOW CREATE TABLE `%s`" % nome, db)[0][1] + ";")
    alvo.linhas("\n".join(sql), db)
    for nome, tipo in tabelas:
        if tipo != "BASE TABLE" or nome == "log_changes":
            continue
        cols = _colunas_cqr(origem, db, nome)
        linhas = origem.linhas("SELECT %s FROM `%s`" % (_json(cols), nome), db)
        for i in range(0, len(linhas), 200):
            bloco = ["SET FOREIGN_KEY_CHECKS = 0;"]
            for (js,) in linhas[i:i + 200]:
                d = json.loads(js, parse_float=decimal.Decimal)
                bloco.append("INSERT INTO `%s` (%s) VALUES (%s);" % (nome, ",".join("`%s`" % c for c in d),
                                                                      ",".join(_lit(d[c]) for c in d)))
            alvo.linhas("\n".join(bloco), db)
    def sem_definidor_vazio(ddl):      # a server without users writes DEFINER=`` (or ``@``), which cannot be created
        return re.sub(r"DEFINER=``(@``)?\s*", "", ddl)
    extra = []
    for nome, tipo in tabelas:
        if tipo == "VIEW":
            extra.append(sem_definidor_vazio(origem.linhas("SHOW CREATE VIEW `%s`" % nome, db)[0][1]) + ";")
    for (nome,) in origem.linhas("SELECT trigger_name FROM information_schema.triggers WHERE trigger_schema = %s"
                                 % _lit(db)):
        extra += ["DELIMITER $$", sem_definidor_vazio(origem.linhas("SHOW CREATE TRIGGER `%s`" % nome, db)[0][2]) + "$$",
                  "DELIMITER ;"]
    if extra:
        alvo.linhas("\n".join(extra), db)


def cqrlog_qsos(pasta):
    """{id: hash} of every QSO of every log of a CQRLOG data folder (a working copy: a server is started on it)."""
    if not os.path.isdir(pasta):
        return {}
    with Mariadb(pasta) as s:
        res = {}
        for db in _logs_cqr(s):
            res.update({i: v[2] for i, v in _qsos_cqr(s, db)[1].items()})
        return res


def cqrlog_junta(pc, pen, base_pc, base_pen, preferido="pc"):
    """Joins two CQRLOG data folders (working copies) in place. A missing folder is made as a copy of the other.
    Returns (stats, {"pc": {id: hash}, "pen": {id: hash}}, {"pc": changed, "pen": changed})."""
    if not os.path.isdir(pc) and not os.path.isdir(pen):
        return contas({}, {}, {}, []), {"pc": {}, "pen": {}}, {"pc": False, "pen": False}
    if not os.path.isdir(pc) or not os.path.isdir(pen):
        origem, destino = (pen, pc) if not os.path.isdir(pc) else (pc, pen)
        shutil.copytree(origem, destino, symlinks=True)
        for f in _NOSSOS:
            if os.path.lexists(os.path.join(destino, f)):
                os.unlink(os.path.join(destino, f))
        try:
            q = cqrlog_qsos(destino)
        except (ErroQSO, OSError):
            q = {}       # no MariaDB on this PC: the folder still goes whole to the other side, only not counted
        lado = "pc" if destino == pc else "pen"
        res = {i: ("pen" if lado == "pc" else "pc") for i in q}
        est = contas(res, q if lado == "pen" else {}, q if lado == "pc" else {}, [])
        return est, {"pc": q, "pen": q}, {"pc": lado == "pc", "pen": lado == "pen"}
    est = contas({}, {}, {}, [])
    est.update({"incompativeis": [], "logs_copiados": 0})
    finais, mudou = {"pc": {}, "pen": {}}, {"pc": False, "pen": False}
    with Mariadb(pc) as a, Mariadb(pen) as b:
        logs_a, logs_b = _logs_cqr(a), _logs_cqr(b)
        for db in sorted(logs_a | logs_b):
            if db not in logs_b:
                _copia_log_cqr(a, b, db)
                mudou["pen"] = True
                est["logs_copiados"] += 1
            elif db not in logs_a:
                _copia_log_cqr(b, a, db)
                mudou["pc"] = True
                est["logs_copiados"] += 1
            if _colunas_cqr(a, db, "cqrlog_main") != _colunas_cqr(b, db, "cqrlog_main"):
                est["incompativeis"].append(db)
                continue
            _c, qa = _qsos_cqr(a, db)
            _c, qb = _qsos_cqr(b, db)
            h_a, h_b = {i: v[2] for i, v in qa.items()}, {i: v[2] for i, v in qb.items()}
            pref = db + "|"
            res, conf = tres_vias({k: v for k, v in base_pc.items() if k.startswith(pref)},
                                  {k: v for k, v in base_pen.items() if k.startswith(pref)}, h_a, h_b, preferido)
            parcial = contas(res, h_a, h_b, conf)
            for k in ("para_pen", "para_pc", "apagados_pc", "apagados_pen", "conflitos", "total"):
                est[k] += parcial[k]
            for alvo, nome, q_alvo, q_outro, outro in ((a, "pc", qa, qb, "pen"), (b, "pen", qb, qa, "pc")):
                trazer = [i for i, s in res.items() if s == outro and (q_alvo.get(i) or (0, 0, None))[2] != q_outro[i][2]]
                tirar = [i for i in q_alvo if i not in res]
                if trazer or tirar:
                    _aplica_cqr(alvo, db, trazer, tirar, q_alvo, q_outro)
                    mudou[nome] = True
        for nome, s in (("pc", a), ("pen", b)):
            for db in _logs_cqr(s):
                finais[nome].update({i: v[2] for i, v in _qsos_cqr(s, db)[1].items()})
    return est, finais, mudou


# ---------------------------------------------------------------------------------------------------------------
# Wine registry (user.reg): only the keys of one program


def reg_le(caminho):
    """(head lines, [(key, lines)]); the key as Wine writes it, backslashes doubled."""
    with open(caminho, encoding="utf-8", errors="surrogateescape") as f:
        linhas = f.read().split("\n")
    cabeca, seccoes, atual = [], [], None
    for ln in linhas:
        if ln.startswith("[") and "]" in ln:
            atual = (ln[1:ln.index("]")], [ln])
            seccoes.append(atual)
        elif atual is None:
            cabeca.append(ln)
        else:
            atual[1].append(ln)
    return cabeca, seccoes


def _do_programa(chave, prefixos):
    k = chave.lower()
    return any(k == p.lower() or k.startswith(p.lower() + "\\\\") for p in prefixos)


def reg_resumo(caminho, prefixos):
    """Summary of the program's keys (Wine's time stamps left out), or None when there are none."""
    if not os.path.exists(caminho):
        return None
    _c, sec = reg_le(caminho)
    esc = [(k, "\n".join(x for x in ls[1:] if not x.startswith("#time=")).strip())
           for k, ls in sec if _do_programa(k, prefixos)]
    return _resumo(sorted(esc)) if esc else None


def reg_copia(origem, destino, prefixos):
    """Replaces the program's keys in destino (written in place) with those of origem; other keys stay."""
    _c, sec_o = reg_le(origem)
    cabeca, sec_d = reg_le(destino)
    ficam = [s for s in sec_d if not _do_programa(s[0], prefixos)]
    trazidas = []
    for k, ls in sec_o:
        if _do_programa(k, prefixos):
            ls = list(ls)
            while ls and ls[-1] == "":
                ls.pop()
            trazidas.append((k, ls + [""]))
    if ficam:
        ultima = list(ficam[-1][1])
        while ultima and ultima[-1] == "":
            ultima.pop()
        ficam[-1] = (ficam[-1][0], ultima + [""])
    texto = "\n".join(cabeca + [ln for _k, ls in ficam + trazidas for ln in ls]).rstrip("\n") + "\n"
    with open(destino, "w", encoding="utf-8", errors="surrogateescape") as f:
        f.write(texto)
