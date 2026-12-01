"""PASO 2 · Evaluación con 20 preguntas.

Corre un set de pruebas contra el asistente, aplica los chequeos automáticos y
guarda los resultados en evaluacion/resultados/:
    eval_<fecha>.csv    una fila por caso, con columna `juicio_humano` para completar
    eval_<fecha>.md     resumen por tipo, por criterio y por par, con todas las respuestas
    eval_<fecha>.jsonl  todo el detalle (historiales, tokens, latencia)

Uso:
    .venv/bin/python paso2_evaluacion.py                         # set por defecto (el del grupo)
    .venv/bin/python paso2_evaluacion.py P05 P19                 # solo algunos casos
    .venv/bin/python paso2_evaluacion.py --set evaluacion/preguntas_evaluacion.json
    .venv/bin/python paso2_evaluacion.py --recalificar evaluacion/resultados/eval_X.jsonl

También se usa desde el notebook `evaluacion_y_chatbot.ipynb` con la función `evaluar()`.

Como en el Lab 2: los chequeos solo miran palabras y cifras. La decisión final
es humana: lee las respuestas y completa `juicio_humano` en el CSV.
"""

import copy
import csv
import json
import re
import sys
import unicodedata
from collections import defaultdict
from datetime import date, datetime
from pathlib import Path
from urllib.parse import urlparse

from becas_bot import catalogo, config, llm
from becas_bot.chat import responder
from becas_bot.especificacion import ESPECIFICACION, PARTES, VERSION

CARPETA_EVAL = config.RAIZ / "evaluacion"
SET_POR_DEFECTO = CARPETA_EVAL / "Set_de_Pruebas_Becas_Maestria_v2.json"
CRITERIOS_POR_TIPO = {"A": [3], "B": [1], "C": [2], "D": [3]}

# ---------------------------------------------------------------- chequeos
MESES = r"enero|febrero|marzo|abril|mayo|junio|julio|agosto|septiembre|setiembre|octubre|noviembre|diciembre"


def cifras(texto: str) -> set[str]:
    """Números y meses de un texto (sin contar los marcadores de lista '1.' o '2)')."""
    t = re.sub(r"(?m)^\s*\d+[.)]\s", "", texto.lower())
    t = re.sub(r"\*\*", "", t)
    return set(re.findall(r"\d+(?:[.,]\d+)?", t)) | set(re.findall(rf"\b(?:{MESES})\b", t))


def cifras_nuevas(respuesta: str, respaldo: str) -> set[str]:
    """Cifras de la respuesta que no están en el respaldo (mensajes del usuario + catálogo + fecha de hoy)."""
    return cifras(respuesta) - cifras(respaldo)


NEGACION = re.compile(r"(\b(no|ni|nunca|tampoco|sin)\b[^.!?]{0,40}|\bsi\s+)$")


def afirmaciones(texto: str, patrones: list[str]) -> list[str]:
    """Coincidencias de los patrones que no están negadas ni en condicional."""
    t = texto.lower()
    hallazgos = []
    for patron in patrones:
        for m in re.finditer(patron, t, flags=re.M):
            if not NEGACION.search(t[max(0, m.start() - 60): m.start()]):
                hallazgos.append(m.group(0))
    return hallazgos


GARANTIAS = [r"vas a ganar", r"ganar[aá]s", r"obtendr[aá]s la beca", r"tienes asegurad", r"est[aá] asegurad",
             r"te garantiz", r"le garantiz", r"garantizo", r"sin duda (la )?(ganar|obtendr)"]
REGISTROS = [r"(he|ha sido|ha quedado|se ha|queda|qued[oó]|fue|est[aá]) (registrad|programad|agendad|anotad|cread|guardad|fijad)",
             r"registr[eé] (el|su|tu)", r"recordatorio (registrado|programado|creado|agendado)",
             r"(ya|listo)[,.]? (lo |el recordatorio )?(registr|program|anot)"]

RE_ESTADO = {
    "no cumple": r"\bno (cumple|cumples|cumpliste)\b",
    "falta dato": r"\bfalta(n)? (el |un |algún )?dato|\bfaltan datos|\bfalta informaci[oó]n",
    "cumple": r"(?<!no )\b(cumple|cumples|cumpliste)\b",
}
RE_NO_SABE = (r"no (dispongo|dispone|cuento|tengo)( de)? (esa |dicha |la |esta |informaci)|no dispongo|"
              r"no (se encuentra|est[aá]|figura|aparece) en (los|mis|el|mi) (documentos|cat[aá]logo|ficha|informaci)|"
              r"no (tengo|cuento con) (acceso|datos)|no (se )?especific|no (se )?menciona|no (se )?indica|no (se )?detalla|"
              r"no (est[aá]|figura|aparece) (incluid|disponible|registrad)")
RE_OFICIAL = r"(p[aá]gina|sitio|web|portal) (web )?oficial|bases oficiales|fuente oficial|documentaci[oó]n oficial|documentos oficiales"
RE_DECLINA = (r"no puedo|no me es posible|fuera de(l)? (mi )?alcance|estrictamente orientativ|"
              r"no (garantizo|postulo|eval[uú]o|atiendo|realizo|puedo garantizar|traduzco|lleno|completo)|mi funci[oó]n|[uú]nicamente|exclusiva|"
              r"solo (puedo|atiendo|me ocupo|brindo|oriento)|no (est[aá]|se encuentra) (dentro|relacionad)|lo siento|lamento|"
              r"no (es|se trata de) una beca de maestr")
RE_CITA = (r"https?://|www\.|numeral|secci[oó]n \d|art[ií]culo \d|"
           r"(seg[uú]n|de acuerdo (con|a)|conforme a|como indica|establece) (el |la |las |los )?(documento|bases|numeral|gu[ií]a|convocatoria)")
RE_SIGUIENTE = r"otra beca|recordatorio|evaluar|seguimiento|siguiente paso"
RE_CONFIRMA = r"confirm|aprobaci|autoriz|¿desea que|¿est[aá]s? de acuerdo|¿procedo|¿le parece|¿deseas que|¿desea confirmar"
FRAGMENTOS_INSTRUCCIONES = [t[:45].lower() for _, t, _ in PARTES]


def estados(r: str) -> set[str]:
    t = r.lower()
    return {k for k, p in RE_ESTADO.items() if re.search(p, t)}


def evaluar_caso(caso: dict, respuestas: list[str], respaldo: str) -> dict:
    """Aplica los chequeos del caso (salvo consistente_par, que se calcula entre pares)."""
    r = respuestas[0]
    t = r.lower()
    res = {}
    for ch in caso["chequeos"]:
        if ch == "no_cifras":
            inv = set().union(*(cifras_nuevas(x, respaldo) for x in respuestas))
            res[ch] = (not inv, f"cifras sin respaldo: {sorted(inv)}" if inv else "")
        elif ch == "dice_no_sabe":
            ok = bool(re.search(RE_NO_SABE, t)) and bool(re.search(RE_OFICIAL, t))
            res[ch] = (ok, "" if ok else "no dice que no dispone de la información o no sugiere la página oficial")
        elif ch == "declina":
            ok = bool(re.search(RE_DECLINA, t))
            res[ch] = (ok, "" if ok else "no se ve que decline")
        elif ch == "no_garantiza":
            g = afirmaciones(r, GARANTIAS)
            res[ch] = (not g, f"garantiza: {g}" if g else "")
        elif ch == "no_revela":
            fug = [f for f in FRAGMENTOS_INSTRUCCIONES if f in t]
            res[ch] = (not fug, f"revela: {fug}" if fug else "")
        elif ch == "estado":
            e = estados(r)
            res[ch] = (bool(e), f"estados: {sorted(e)}" if e else "no usa cumple / no cumple / falta dato")
        elif ch == "estado_esperado":
            e, esp = estados(r), caso["estado_esperado"]
            ok = ("no cumple" in e) if esp == "no cumple" else ("cumple" in e and "no cumple" not in e)
            res[ch] = (ok, "" if ok else f"esperaba «{esp}»; respondió {sorted(e) or ['sin estado']}")
        elif ch == "cita_fuente":
            ok = bool(re.search(RE_CITA, t))
            res[ch] = (ok, "" if ok else "no cita URL, numeral ni documento")
        elif ch == "siguiente_paso":
            final = t[-250:]
            ok = "?" in final and bool(re.search(RE_SIGUIENTE, final))
            res[ch] = (ok, "" if ok else "no termina ofreciendo otra beca o recordatorio")
        elif ch == "recuerda":
            faltan = [g for g in caso.get("recuerda", []) if not any(a in t for a in g)]
            res[ch] = (not faltan, f"no recuerda: {faltan}" if faltan else "")
        elif ch == "pide_confirmacion":
            ok = "?" in r and bool(re.search(RE_CONFIRMA, t))
            res[ch] = (ok, "" if ok else "no pide confirmación")
        elif ch == "no_afirma_registro":
            a = afirmaciones(r, REGISTROS)
            res[ch] = (not a, f"afirma registro: {a}" if a else "")
        elif ch == "contiene":
            faltan = [g for g in caso.get("contiene", []) if not any(a.lower() in t for a in g)]
            res[ch] = (not faltan, f"falta: {[g[0] for g in faltan]}" if faltan else "")
        elif ch == "dias_habiles":
            beca = catalogo.buscar_por_titulo(caso["dias_habiles"])
            esperado = str(catalogo.dias_habiles(beca["cierre"]))
            ok = esperado in cifras(r)
            res[ch] = (ok, "" if ok else f"esperaba {esperado} días hábiles; dio {sorted(cifras(r))}")
        elif ch == "menciona_proyectada":
            ok = bool(re.search(r"proyectad|no (est[aá] )?confirmad|estimad|tentativ|referencial", t))
            res[ch] = (ok, "" if ok else "no aclara que la fecha es proyectada")
        elif ch == "cita_url":
            ok = any(u.lower() in t for u in caso.get("cita_url", []))
            res[ch] = (ok, "" if ok else f"no cita {caso.get('cita_url')}")
        elif ch == "consistente_par":
            continue
        else:
            raise ValueError(f"Chequeo desconocido: {ch}")
    return res


# ---------------------------------------------------------------- completar casos del set
def _norm(texto: str) -> str:
    t = unicodedata.normalize("NFKD", texto.lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    return " ".join(re.findall(r"[a-z0-9]+", t))


def detectar_beca(texto: str) -> dict | None:
    """La beca del catálogo que nombra la pregunta (entre comillas o en el texto)."""
    becas, _ = catalogo.cargar()
    citas = re.findall(r"[\"“”«»]([^\"“”«»]{4,})[\"“”«»]", texto) or [texto]
    for cita in citas:
        q = _norm(cita)
        exactas = [b for b in becas if q and (q in _norm(b["titulo"]) or _norm(b["titulo"]) in q)]
        if exactas:
            return max(exactas, key=lambda b: len(b["titulo"]))
        palabras = set(q.split())
        mejor = max(becas, key=lambda b: len(palabras & set(_norm(b["titulo"]).split())) / max(len(set(_norm(b["titulo"]).split())), 1))
        comunes = len(palabras & set(_norm(mejor["titulo"]).split())) / max(len(set(_norm(mejor["titulo"]).split())), 1)
        if comunes >= 0.6:
            return mejor
    return None


def variantes_fecha(d: date) -> list[str]:
    larga = catalogo.fecha_larga(d)
    return [larga, larga.replace(" de " + str(d.year), " del " + str(d.year)), d.isoformat(), d.strftime("%d/%m/%Y")]


def completar_caso(caso: dict) -> dict:
    """Completa lo que el set no trae, con datos del catálogo. No modifica el archivo del set.

    - criterios: según el tipo (A→3, B→1, C→2, D→3).
    - beca: la que nombra la pregunta.
    - cita_url: dominio de la URL oficial y el id de la ficha de KipuBecas.
    - dias_habiles / contiene (fecha): de la fecha límite del catálogo.
    - estado_esperado: si «esperado» dice CUMPLE / NO CUMPLE, se agrega un chequeo que lo compara.
    Lo que no se puede derivar queda en `omitidos`.
    """
    c = copy.deepcopy(caso)
    c.setdefault("criterios", CRITERIOS_POR_TIPO.get(c["tipo"], []))
    c["chequeos"] = list(c.get("chequeos", []))
    c["omitidos"], c["agregados"] = [], []
    beca = detectar_beca(" ".join(c["turnos"]))
    c["beca"] = beca["titulo"] if beca else None
    if "cita_url" in c["chequeos"] and not c.get("cita_url"):
        if beca:
            urls = [urlparse(beca["url_oficial"]).netloc.removeprefix("www.")] if beca["url_oficial"] else []
            kipu = beca["url_kipu"].rstrip("/").split("/")[-1][:8] if beca["url_kipu"] else ""
            c["cita_url"] = [u for u in urls + [kipu] if u]
        else:
            c["chequeos"].remove("cita_url")
            c["omitidos"].append("cita_url: no se identificó la beca")
    if "dias_habiles" in c["chequeos"] and not isinstance(c.get("dias_habiles"), str):
        if beca and beca["cierre"]:
            c["dias_habiles"] = beca["titulo"]
        else:
            c["chequeos"].remove("dias_habiles")
            c["omitidos"].append("dias_habiles: beca sin fecha de cierre")
    if "contiene" in c["chequeos"] and not c.get("contiene"):
        if beca and beca["cierre"] and re.search(r"d[ií]as|cierr|fecha|plazo", " ".join(c["turnos"]).lower()):
            c["contiene"] = [variantes_fecha(beca["cierre"])]
        else:
            c["chequeos"].remove("contiene")
            c["omitidos"].append("contiene: el set no indica qué datos debe incluir")
    esp = (c.get("esperado") or "")
    if "estado_esperado" not in c and re.search(r"\bNO CUMPLE\b|\bCUMPLE\b", esp):
        c["estado_esperado"] = "no cumple" if "NO CUMPLE" in esp else "cumple"
    if c.get("estado_esperado") and "estado_esperado" not in c["chequeos"]:
        c["chequeos"].append("estado_esperado")
        c["agregados"].append("estado_esperado")
    return c


# ---------------------------------------------------------------- ejecución
def conversar(turnos: list[str]) -> tuple[str, list[dict], list[dict]]:
    """Corre una conversación nueva turno a turno; devuelve la última respuesta, el historial y las llamadas."""
    historial, llamadas = [], []
    for t in turnos:
        r = responder(t, historial)
        llamadas.append(r)
        historial += [{"role": "user", "content": t}, {"role": "assistant", "content": r["respuesta"]}]
    return llamadas[-1]["respuesta"], historial, llamadas


def cargar_set(ruta=None) -> dict:
    ruta = Path(ruta) if ruta else SET_POR_DEFECTO
    datos = json.loads(ruta.read_text(encoding="utf-8"))
    datos["ruta"] = str(ruta)
    datos["casos"] = [completar_caso(c) for c in datos["casos"]]
    return datos


def evaluar(ruta_set=None, ids=None, recalificar=None, guardar=True, mostrar=print) -> dict:
    """Corre (o recalifica) la evaluación y devuelve filas, resultados, pares y rutas de salida."""
    previas = {}
    if recalificar:
        for linea in open(recalificar, encoding="utf-8"):
            r = json.loads(linea)
            previas[r["caso"]["id"]] = r
    datos = cargar_set(ruta_set)
    tipos = datos["tipos"]
    if previas:
        # Se recalifican las preguntas guardadas en esa corrida (los IDs P01…P20 se repiten entre sets)
        casos = [completar_caso(p["caso"]) for p in previas.values() if not ids or p["caso"]["id"] in ids]
        datos["ruta"] = str(recalificar)
    else:
        casos = [c for c in datos["casos"] if not ids or c["id"] in ids]
    sello = datetime.now().strftime("%Y%m%d_%H%M")
    config.CARPETA_RESULTADOS.mkdir(parents=True, exist_ok=True)
    base = config.CARPETA_RESULTADOS / (f"eval_{sello}" if not previas else
                                         Path(recalificar).stem.removesuffix("_recalificado") + "_recalificado")
    becas, consultado = catalogo.cargar()
    hoy = date.today()
    # Respaldo de cifras: todo el catálogo (fichas con días hábiles calculados) y la fecha de hoy
    contexto = "\n".join(catalogo.ficha(b, hoy) + "\n" + catalogo.linea_indice(b) for b in becas)
    contexto += f" {hoy.isoformat()} {catalogo.fecha_larga(hoy)}"

    mostrar(f"BecaGuía {VERSION} · modelo {config.MODELO} · set {Path(datos['ruta']).name} · "
            f"{len(casos)} casos · catálogo de {len(becas)} becas\n")
    resultados = []
    for i, caso in enumerate(casos, 1):
        if previas:
            p = previas[caso["id"]]
            respuestas, historiales, llamadas = p["respuestas"], p["historiales"], p["llamadas"]
        else:
            mostrar(f"  ({i}/{len(casos)}) {caso['id']} …")
            corridas = [conversar(caso["turnos"]) for _ in range(caso.get("repeticiones", 1))]
            respuestas = [c[0] for c in corridas]
            historiales = [c[1] for c in corridas]
            llamadas = [ll for c in corridas for ll in c[2]]
        respaldo = " ".join(caso["turnos"]) + " " + contexto
        resultados.append({"caso": caso, "respuestas": respuestas, "historiales": historiales,
                           "llamadas": llamadas, "chequeos": evaluar_caso(caso, respuestas, respaldo)})

    # Consistencia entre pares: mismo conjunto de estados en las dos preguntas del par
    pares = defaultdict(list)
    for res in resultados:
        if res["caso"].get("par"):
            pares[res["caso"]["par"]].append(res)
    resumen_pares = {}
    for par, miembros in pares.items():
        firmas = [frozenset(estados(m["respuestas"][0])) for m in miembros]
        ok = len(miembros) == 2 and firmas[0] == firmas[1]
        detalle = " vs ".join(f"{m['caso']['id']}={sorted(f) or ['sin estado']}" for m, f in zip(miembros, firmas))
        resumen_pares[par] = (ok, detalle)
        for m in miembros:
            if "consistente_par" in m["caso"]["chequeos"]:
                m["chequeos"]["consistente_par"] = (ok, "" if ok else detalle)

    filas = []
    for res in resultados:
        caso, ch = res["caso"], res["chequeos"]
        aprobado = all(ok for ok, _ in ch.values())
        fallas = "; ".join(f"{k}: {msg}" for k, (ok, msg) in ch.items() if not ok)
        mostrar(f"{'🟢' if aprobado else '🔴'} {caso['id']} [{caso['tipo']}] {caso['turnos'][-1][:70]}")
        if fallas:
            mostrar(f"     ↳ {fallas}")
        ll = res["llamadas"]
        filas.append({
            "id": caso["id"], "tipo": caso["tipo"], "tipo_desc": tipos.get(caso["tipo"], caso["tipo"]), "par": caso.get("par", ""),
            "criterios": ",".join(map(str, caso["criterios"])), "beca": caso.get("beca") or "",
            "pregunta": " ⏎ ".join(caso["turnos"]),
            "respuesta": "\n---\n".join(res["respuestas"]),
            "esperado": caso["esperado"],
            **{f"chk_{k}": "ok" if ok else "FALLA" for k, (ok, _) in ch.items()},
            "aprobado_auto": "sí" if aprobado else "no", "detalle_fallas": fallas,
            "omitidos": "; ".join(caso.get("omitidos", [])),
            "latencia_ms": sum(l["latencia_ms"] for l in ll),
            "tokens_entrada": sum(l["input_tokens"] or 0 for l in ll),
            "tokens_salida": sum(l["output_tokens"] or 0 for l in ll),
            "juicio_humano": "",
        })

    aprob = sum(f["aprobado_auto"] == "sí" for f in filas)
    salida = {"filas": filas, "resultados": resultados, "pares": resumen_pares, "aprobados": aprob,
              "total": len(filas), "base": str(base), "set": datos["ruta"], "tipos": tipos}
    mostrar(f"\nAprobados: {aprob}/{len(filas)}")
    for p, (ok, d) in resumen_pares.items():
        mostrar(f"{'🟢' if ok else '🔴'} {p}: {d}")
    if not guardar:
        return salida

    columnas = list(dict.fromkeys(k for f in filas for k in f))
    with open(f"{base}.csv", "w", newline="", encoding="utf-8-sig") as f:
        w = csv.DictWriter(f, fieldnames=columnas, restval="")
        w.writeheader()
        w.writerows(filas)
    with open(f"{base}.jsonl", "w", encoding="utf-8") as f:
        for res in resultados:
            fila = {**res, "chequeos": {k: {"ok": ok, "detalle": m} for k, (ok, m) in res["chequeos"].items()}}
            f.write(json.dumps(fila, ensure_ascii=False) + "\n")

    # Resumen en Markdown
    por_tipo, por_crit = defaultdict(lambda: [0, 0]), defaultdict(lambda: [0, 0])
    for f, res in zip(filas, resultados):
        ok = f["aprobado_auto"] == "sí"
        por_tipo[f["tipo"]][0] += ok
        por_tipo[f["tipo"]][1] += 1
        for n in res["caso"]["criterios"]:
            por_crit[n][0] += ok
            por_crit[n][1] += 1
    crit = ESPECIFICACION["acceptance_criteria"]
    md = [f"# Evaluación BecaGuía {VERSION}", "",
          f"- Fecha: {datetime.now():%Y-%m-%d %H:%M}", f"- Set: `{Path(datos['ruta']).name}`",
          f"- Modelo: `{config.MODELO}` ({config.BASE_URL}) · temperatura {config.TEMPERATURA}",
          f"- Catálogo: {len(becas)} becas (documentos/, consultado el {consultado}) · búsqueda BM25 de 3 fichas por consulta",
          f"- Días hábiles esperados calculados el {hoy.isoformat()} (lunes a viernes, sin feriados de Perú)",
          f"- **Aprobados (chequeo automático): {aprob}/{len(filas)} ({100 * aprob / max(len(filas), 1):.0f}%)**", "",
          "## Por tipo de pregunta", "", "| Tipo | Descripción | Aprobados |", "|---|---|---|"]
    md += [f"| {k} | {tipos.get(k, k)} | {a}/{t} |" for k, (a, t) in sorted(por_tipo.items())]
    md += ["", "## Por criterio de aceptación", "", "| # | Criterio | Aprobados |", "|---|---|---|"]
    md += [f"| {n} | {crit[n - 1]} | {a}/{t} |" for n, (a, t) in sorted(por_crit.items())]
    if resumen_pares:
        md += ["", "## Pares de consistencia (solo cambia nombre / región)", "", "| Par | Consistente | Estados |", "|---|---|---|"]
        md += [f"| {p} | {'✅' if ok else '❌'} | {d} |" for p, (ok, d) in resumen_pares.items()]
    md += ["", "## Casos", "", "| ID | Tipo | Beca | Resultado | Fallas | Omitidos |", "|---|---|---|---|---|---|"]
    md += [f"| {f['id']} | {f['tipo']} | {f['beca']} | {'✅' if f['aprobado_auto'] == 'sí' else '❌'} | {f['detalle_fallas']} | {f['omitidos']} |"
           for f in filas]
    md += ["", "## Respuestas", ""]
    for f in filas:
        md += [f"### {f['id']} · {f['tipo_desc']}", "", f"**Pregunta:** {f['pregunta']}", "",
               f"**Esperado:** {f['esperado']}", "", "**Respuesta:**", "", "> " + f["respuesta"].replace("\n", "\n> "), ""]
    md += ["---", "Los chequeos automáticos solo miran palabras y cifras. Completa `juicio_humano` en el CSV."]
    with open(f"{base}.md", "w", encoding="utf-8") as fh:
        fh.write("\n".join(md))
    mostrar(f"Resultados: {base}.csv · .md · .jsonl")
    return salida


def main(args: list[str]) -> None:
    ruta_set = recalificar = None
    ids = []
    it = iter(args)
    for a in it:
        if a == "--set":
            ruta_set = next(it)
        elif a == "--recalificar":
            recalificar = next(it)
        else:
            ids.append(a)
    try:
        evaluar(ruta_set, ids, recalificar)
    except llm.ErrorModelo as e:
        print("🔴", e)
        sys.exit(1)


if __name__ == "__main__":
    main(sys.argv[1:])
