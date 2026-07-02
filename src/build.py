#!/usr/bin/env python3
"""
Genera index.html (versión compañeros) y angel.html (versión personal) a partir de:
  - planificador.template.html  (plantilla con marcadores __PERSONA__, __CAL__, __PRESETS__, __GROUPINFO__, /*__SUBJECTS__*/)
  - data/*.json                 (horarios reales verificados del portal oficial UC3M)

Uso:  cd src && python3 build.py
Los datos provienen de https://aplicaciones.uc3m.es/consultaHorarios (plan 570, curso 2026/27).
"""
import json, os

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")
OUT  = os.path.dirname(HERE)  # raíz del repo

def load(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return json.load(f)

subjects_core = load("horarios_full.json")     # obligatorias 1º/2º + 2 optativas de 1º
optatives     = load("optativas_extra.json")   # habilidades + humanidades (2º, 3 ECTS)
dif_general   = load("dif_general.json")        # dificultad perfil general
modality      = load("modality.json")           # modalidad + dificultad de optativas
calendar_json = open(os.path.join(DATA, "calendar.json"), encoding="utf-8").read().strip()
group_info    = open(os.path.join(DATA, "groupinfo.html"), encoding="utf-8").read().strip()

# Dificultad desde el perfil de un desarrollador (asignaturas prácticas de programación bajan un nivel)
DIF_ANGEL = {
    "13870": "media", "13866": "dificil", "20768": "dificil", "13868": "facil",
    "15970": "media", "15971": "media", "20603": "media", "13869": "media",
    "20605": "facil", "15974": "facil", "13874": "media", "13877": "dificil",
    "13875": "facil", "18179": "facil", "20606": "media", "13883": "media",
    "13878": "media", "19893": "facil", "19790": "facil", "20604": "facil",
}

subjects = {}
for code, d in subjects_core.items():
    g = dif_general.get(code, {})
    subjects[code] = {
        "name": d.get("oficial") or d["name"], "curso": d["curso"], "cuatri": d["cuatri"],
        "ects": d["ects"], "tipo": d.get("tipo", "ob"), "pend": d["pend"],
        "difG": g.get("dif", "media"), "difA": DIF_ANGEL.get(code, g.get("dif", "media")),
        "modalidad": modality.get(code, {}).get("modalidad", ""), "motivo": g.get("motivo", ""),
        "groups": d["groups"],
    }
for e in optatives:
    code = e["code"]; m = modality.get(code, {}); dg = m.get("dif", "media")
    subjects[code] = {
        "name": e.get("oficial") or e["name"], "curso": 2, "cuatri": "C2", "ects": 3,
        "tipo": e["tipo"], "pend": False, "difG": dg, "difA": dg,
        "modalidad": m.get("modalidad", ""), "motivo": m.get("motivo", ""), "groups": e["groups"],
    }

def js_groups(groups):
    out = []
    for gnum in sorted(groups.keys()):
        rows = ",".join(
            '{d:"%s",ini:"%s",fin:"%s",wk:"%s",aula:%s}' % (
                r["d"], r["ini"], r["fin"], r.get("wk", ""), json.dumps(r.get("aula", ""), ensure_ascii=False))
            for r in groups[gnum])
        out.append('"%s":[%s]' % (gnum, rows))
    return "{" + ",".join(out) + "}"

def esc(s):
    return json.dumps(s, ensure_ascii=False)

lines = []
for code, d in subjects.items():
    lines.append(
        '"%s":{name:%s,curso:%d,cuatri:"%s",ects:%d,tipo:"%s",pend:%s,difG:"%s",difA:"%s",modalidad:%s,motivo:%s,groups:%s}'
        % (code, esc(d["name"]), d["curso"], d["cuatri"], d["ects"], d["tipo"],
           "true" if d["pend"] else "false", d["difG"], d["difA"],
           esc(d["modalidad"]), esc(d["motivo"]), js_groups(d["groups"])))
subjects_js = "const SUBJECTS = {\n " + ",\n ".join(lines) + "\n};"

presets_angel = json.dumps([
    {"t": "⭐ Recomendado 30 ECTS", "star": True, "codes": ["13866", "15974", "20605", "15971", "18179"], "g": "81"},
    {"t": "Tardes libres (clases de mañana)", "codes": ["15974", "20605", "13875", "18179", "13883"], "g": "81"},
    {"t": "Mañanas libres (clases de tarde)", "codes": ["15974", "13874", "18179", "13878"], "g": "83"},
    {"t": "Solo mis pendientes", "codes": ["13866", "20768", "15971"]},
], ensure_ascii=False)

with open(os.path.join(HERE, "planificador.template.html"), encoding="utf-8") as f:
    template = f.read()

def emit(persona, presets, filename):
    html = (template
            .replace("/*__SUBJECTS__*/", subjects_js)
            .replace("__CAL__", calendar_json)
            .replace("__PRESETS__", presets)
            .replace("__GROUPINFO__", group_info)
            .replace("__PERSONA__", persona))
    path = os.path.join(OUT, filename)
    with open(path, "w", encoding="utf-8") as fo:
        fo.write(html)
    print("escrito", path, len(html), "bytes")

emit("angel", presets_angel, "angel.html")     # versión personal (pendientes + planes)
emit("general", "[]", "index.html")             # versión compañeros (todas las de 1º)
print("OK ·", len(subjects), "asignaturas")
