#!/usr/bin/env python3
"""Compuerta anti-canibalización.

Antes de crear una URL nueva se compara la propuesta (título + keyword + slug) contra las
1.060 piezas vivas del portal. Si ya existe una pieza que cubre el mismo tema, crear otra
la canibaliza: las dos compiten por la misma consulta y ninguna gana.

Tres veredictos:
  libre      · no hay nada parecido: se puede crear
  canibaliza · hay una pieza cercana: se crea solo si el ángulo se diferencia por escrito
  duplicado  · hay una pieza que YA es ese tema: no se crea, se actualiza esa URL

El cálculo es deliberadamente simple y auditable (sin modelos): tokens del título y la keyword,
similitud de slug y coincidencia de categoría. Se calibró contra los pares reales del portal
(«prima de servicios» / «liquidación de prima de servicios»), que deben salir en `canibaliza`.
"""
import json
import os
import re
import sys
import unicodedata
from difflib import SequenceMatcher

HOME = os.environ.get("SAD_COL_HOME", "/opt/sad-col")

STOP = set("""a al algo algun alguna algunas alguno algunos ante antes como con contra cual cuales
cuando de del desde donde dos el ella ellas ello ellos en entre era eres es esa esas ese eso esos
esta estas este esto estos fue ha hasta hay la las le les lo los mas me mi mis mucho muy nada ni no
nos o os otra para pero poco por porque que quien se sea segun ser si sin sobre son su sus te ti
tu tus un una unas uno unos y ya tu mas menos tras cada todo toda todos todas""".split())

# Cifras y años no distinguen temas: «2026» aparece en media redacción del portal.
RUIDO = re.compile(r"^(19|20)\d{2}$|^\d+([.,]\d+)?$")


def normalizar(texto):
    t = unicodedata.normalize("NFKD", str(texto or "").lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    t = re.sub(r"[^a-z0-9ñ ]+", " ", t)
    return t


def tokens(texto):
    out = set()
    for w in normalizar(texto).split():
        if len(w) < 3 or w in STOP or RUIDO.match(w):
            continue
        if w.endswith("es") and len(w) > 5:
            w = w[:-2]
        elif w.endswith("s") and len(w) > 4:
            w = w[:-1]
        out.add(w)
    return out


def cargar_corpus(ruta=None):
    ruta = ruta or os.path.join(HOME, "data", "interlinks.json")
    with open(ruta, encoding="utf-8") as f:
        return json.load(f)


def idf_corpus(piezas):
    """Peso de rareza por palabra. Sin esto, «contabilidad» —que aparece en media redacción—
    basta para declarar canibalización entre dos temas que no tienen nada que ver."""
    import math
    df = {}
    for p in piezas:
        for w in tokens(p.get("title")) | tokens(p.get("slug")):
            df[w] = df.get(w, 0) + 1
    n = max(1, len(piezas))
    return {w: math.log(1 + n / d) for w, d in df.items()}, math.log(1 + n)


def comparar(propuesta, piezas, categoria_id=None, excluir=()):
    """Devuelve las piezas ordenadas por parecido con la propuesta."""
    t_titulo = tokens(propuesta.get("titulo"))
    t_keyword = tokens(propuesta.get("keyword_principal") or propuesta.get("keyword"))
    t_prop = t_titulo | t_keyword
    idf, idf_max = idf_corpus(piezas)
    excluir = {str(x) for x in excluir if x}
    peso_total = sum(idf.get(w, idf_max) for w in t_prop) or 1.0
    slug_prop = normalizar(propuesta.get("slug") or "").strip().replace(" ", "-")
    if not t_prop:
        return []

    filas = []
    for p in piezas:
        if p.get("status") not in (None, "publish"):
            continue
        if str(p.get("id")) in excluir or str(p.get("slug")) in excluir:
            continue
        t_pieza = tokens(p.get("title")) | tokens(p.get("slug"))
        if not t_pieza:
            continue
        inter = t_prop & t_pieza
        # Jaccard ponderado por la propuesta: castiga crear algo que ya está cubierto,
        # sin premiar piezas gigantes que contienen todas las palabras del portal.
        jac = len(inter) / max(1, len(t_prop))
        slug_sim = SequenceMatcher(None, slug_prop, normalizar(p.get("slug") or "").replace(" ", "-")).ratio()
        misma_cat = categoria_id and categoria_id in (p.get("categorias") or [])
        # La keyword pesa más que el título: es la consulta por la que se pelea.
        kw_hit = len(t_keyword & t_pieza) / max(1, len(t_keyword)) if t_keyword else 0
        idf_comun = sum(idf.get(w, idf_max) for w in inter)
        rareza = idf_comun / peso_total
        score = 0.55 * rareza + 0.25 * kw_hit + 0.20 * slug_sim + (0.03 if misma_cat else 0)
        if inter:
            filas.append({
                "id": p.get("id"), "slug": p.get("slug"), "title": p.get("title"),
                "link": p.get("link"), "score": round(score, 3),
                "comunes": sorted(inter)[:8], "misma_categoria": bool(misma_cat),
            })
    filas.sort(key=lambda x: -x["score"])
    return filas


UMBRAL_DUPLICADO, UMBRAL_CANIBALIZA = 0.62, 0.40


def veredicto(filas):
    if not filas:
        return "libre", None
    top = filas[0]
    if top["score"] >= UMBRAL_DUPLICADO:
        return "duplicado", top
    if top["score"] >= UMBRAL_CANIBALIZA:
        return "canibaliza", top
    return "libre", top


def evaluar(propuesta, piezas=None, categoria_id=None, excluir=()):
    piezas = piezas if piezas is not None else cargar_corpus()
    filas = comparar(propuesta, piezas, categoria_id, excluir)
    v, top = veredicto(filas)
    return {"veredicto": v, "parecido": top, "alternativas": filas[:5]}


def main():
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        return 2
    propuesta = {}
    if args[0].endswith(".json"):
        propuesta = json.load(open(args[0], encoding="utf-8"))
    else:
        propuesta = {"titulo": args[0]}
        if len(args) > 1:
            propuesta["keyword_principal"] = args[1]
        if len(args) > 2:
            propuesta["slug"] = args[2]
    r = evaluar(propuesta, categoria_id=propuesta.get("categoria_id"))
    v, top = r["veredicto"], r["parecido"]
    print(f"veredicto: {v.upper()}")
    if top:
        print(f"  más parecido: {top['score']} · {top['title'][:80]}")
        print(f"  {top['link']}")
        print(f"  palabras en común: {', '.join(top['comunes'])}")
    for a in r["alternativas"][1:4]:
        print(f"  · {a['score']} {a['title'][:70]}")
    if v == "duplicado":
        print("\nNO crear: actualizar esa URL (conservando ID y canónica).")
    elif v == "canibaliza":
        print("\nSe puede crear solo si el ángulo se diferencia por escrito y se enlaza a la existente.")
    return 0 if v == "libre" else 1


if __name__ == "__main__":
    sys.exit(main())
