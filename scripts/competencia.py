#!/usr/bin/env python3
"""Barrido de competencia → huecos de contenido.

Lee los sitemaps de los competidores declarados en data/competidores.json, se queda con lo más
reciente, y compara cada tema contra las piezas vivas de siemprealdia.co/colombia. Lo que el
competidor publica y nosotros NO tenemos es una oportunidad; lo que ambos tenemos ya está
cubierto y no se toca (crear otra URL ahí sería canibalizarse a uno mismo).

La comparación es de TEMA, no de slug: reusa `canibalizacion.py`, que puntúa por rareza (IDF) y
devuelve el parecido más alto contra el corpus.

Salida: data/oportunidades.json
Uso:
    bin/py scripts/competencia.py            # barrido completo
    bin/py scripts/competencia.py --top 20   # cuántas oportunidades listar
    bin/py scripts/competencia.py --sitemaps 5
"""
import json
import os
import re
import sys
import unicodedata
import urllib.request
from datetime import datetime, timezone

HOME = os.environ.get("SAD_COL_HOME", "/opt/sad-col")
sys.path.insert(0, os.path.join(HOME, "scripts"))
UA = "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/122 Safari/537.36"

# Debajo de este parecido, el portal no cubre el tema.
UMBRAL_CUBIERTO = 0.30
# Lo que el competidor publica y no es un artículo de tema: promos, herramientas y eventos.
RUIDO = ("conferencia", "liquidador", "plantilla", "webinar", "curso", "diplomado", "podcast",
         "revista", "e-book", "ebook", "calculadora", "agenda", "evento", "foro", "capacitacion",
         "certificacion internacional", "asesoria especializada", "promocion", "descuento",
         # Su feed de novedades no es un tema: es un registro diario que nosotros no clonamos.
         "actualizacion normativa", "boletin de actualizacion", "circular externa", "ultimas noticias",
         "resumen normativo", "novedades de la semana", "repaso", "normograma", "proyecto de ley")
MESES = {"enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
         "septiembre", "setiembre", "octubre", "noviembre", "diciembre"}
# Menos piezas que esto en el clúster = tema suelto, no una línea de contenido.
MIN_CLUSTER = 2


def traer(url, timeout=30):
    r = urllib.request.Request(url, headers={"User-Agent": UA, "Accept": "application/xml,text/xml,*/*"})
    with urllib.request.urlopen(r, timeout=timeout) as f:
        return f.read().decode("utf-8", "replace")


def locs(xml):
    return [u.strip() for u in re.findall(r"<loc>\s*(?:<!\[CDATA\[)?(.*?)(?:\]\]>)?\s*</loc>", xml, re.S)]


def competidores():
    ruta = os.path.join(HOME, "data", "competidores.json")
    if not os.path.exists(ruta):
        with open(ruta, "w", encoding="utf-8") as f:
            json.dump([{"nombre": "Actualícese", "sitemap_index": "https://actualicese.com/sitemap_index.xml",
                        "sitemaps": 4}], f, ensure_ascii=False, indent=2)
    return json.load(open(ruta, encoding="utf-8"))


def titulo_desde_url(url):
    """El slug es un título suficiente para comparar temas; pedir el <title> de 4.000 URLs no."""
    s = url.rstrip("/").split("/")[-1]
    s = re.sub(r"-\d{3,}$", "", s)          # colas de ID
    s = s.replace("-", " ")
    s = re.sub(r"\s+", " ", s).strip()
    return s[:160]


def urls_competidor(c):
    xml = traer(c["sitemap_index"])
    hijos = [u for u in locs(xml) if "post-sitemap" in u]
    hijos.sort(key=lambda u: (len(u), u))
    salida = []
    for h in hijos[: int(c.get("sitemaps", 4))]:
        try:
            for u in locs(traer(h)):
                if u.startswith("http") and u.count("/") >= 4:
                    salida.append(u)
        except Exception as e:
            print(f"  ! {h}: {e}", file=sys.stderr)
    return salida


def es_ruido(titulo):
    t = unicodedata.normalize("NFKD", titulo.lower())
    t = "".join(c for c in t if not unicodedata.combining(c))
    return any(r in t for r in RUIDO)


MESES_RE = ("enero|febrero|marzo|abril|mayo|junio|julio|agosto|"
            "septiembre|setiembre|octubre|noviembre|diciembre")


def sin_fechas(titulo):
    """El slug del competidor trae la fecha de su nota («en septiembre de 2023...»). Nuestro
    articulo es perenne: la fecha lo vuelve obsoleto el mes siguiente."""
    t = str(titulo)
    t = re.sub(r"(?:\b(?:en|del|de)\s+)?\b\d{1,2}\s+de\s+(?:" + MESES_RE + r")\s+de\s+\d{4}",
               " ", t, flags=re.I)
    t = re.sub(r"(?:\b(?:en|durante|para)\s+)?\b(?:" + MESES_RE + r")\s+de\s+\d{4}", " ", t, flags=re.I)
    t = re.sub(r"\b(?:19|20)\d{2}\b", " ", t)
    t = re.sub(r"^(?:en|del|de|para|durante)\s+", "", t.strip(), flags=re.I)
    t = re.sub(r"\s{2,}", " ", t).strip(" ,.;-")
    t = re.sub(r"\s+(?:en|de|del|para|durante|con|por)$", "", t, flags=re.I)
    return t.strip(" ,.;-")


def clave_tema(titulo, k=3):
    """Clave gruesa para agrupar variantes del mismo tema («exógena 2026», «exógena plazos»)."""
    from canibalizacion import tokens
    limpio = [w for w in tokens(titulo) if w not in MESES]
    t = sorted(limpio, key=len, reverse=True)[:k]
    return " ".join(t) or unicodedata.normalize("NFKD", titulo.lower())[:40]


def main():
    args = sys.argv[1:]
    top = 20
    if "--top" in args:
        top = int(args[args.index("--top") + 1])
    sitemaps_override = None
    if "--sitemaps" in args:
        sitemaps_override = int(args[args.index("--sitemaps") + 1])

    from canibalizacion import cargar_corpus, comparar

    corpus = cargar_corpus()
    print(f"corpus: {len(corpus)} piezas vivas")

    huecos, cubiertos, evaluadas = [], 0, 0
    for c in competidores():
        if sitemaps_override:
            c["sitemaps"] = sitemaps_override
        try:
            urls = urls_competidor(c)
        except Exception as e:
            print(f"! {c['nombre']}: sitemap inaccesible ({e})", file=sys.stderr)
            continue
        print(f"{c['nombre']}: {len(urls)} URLs recientes")
        for u in urls:
            titulo = titulo_desde_url(u)
            if len(titulo) < 25:          # slugs cortos no dicen nada
                continue
            if es_ruido(titulo):
                continue
            evaluadas += 1
            filas = comparar({"titulo": titulo}, corpus)
            mejor = filas[0] if filas else None
            if mejor and (mejor["score"] >= UMBRAL_CUBIERTO or len(mejor.get("comunes") or []) >= 2):
                cubiertos += 1
                continue
            huecos.append({
                "competidor": c["nombre"], "titulo": titulo, "url": u,
                "parecido_sad": mejor["score"] if mejor else 0.0,
                "sad_mas_cercano": mejor["link"] if mejor else None,
                "clave": clave_tema(titulo),
            })

    # Agrupar: un tema con 5 piezas en el competidor y 0 nuestras es una línea editorial,
    # no una nota suelta. Se conserva la de mejor señal por clúster.
    # Fusión por parecido: la clave por tokens deja separadas variantes del mismo tema
    # («interés bancario para créditos productivos» vs «interés bancario crédito de consumo»).
    from canibalizacion import tokens as _tok
    fusionados, usados = [], set()
    for i, h in enumerate(huecos):
        if i in usados:
            continue
        grupo = [h]
        usados.add(i)
        ti = _tok(h["titulo"])
        for j in range(i + 1, len(huecos)):
            if j in usados:
                continue
            tj = _tok(huecos[j]["titulo"])
            if not ti or not tj:
                continue
            jac = len(ti & tj) / len(ti | tj)
            if jac >= 0.5:
                grupo.append(huecos[j])
                usados.add(j)
        fusionados.append(grupo)
    clusters = {g[0]["clave"]: g for g in fusionados}
    oportunidades = []
    for clave, items in clusters.items():
        items.sort(key=lambda x: x["parecido_sad"])
        mejor = dict(items[0])
        mejor["piezas_competidor"] = len(items)
        limpio = sin_fechas(mejor["titulo"])
        mejor["titulo_limpio"] = limpio if len(limpio) >= 25 else mejor["titulo"]
        mejor["ejemplos"] = [i["url"] for i in items[1:4]]
        oportunidades.append(mejor)
    oportunidades.sort(key=lambda x: (-x["piezas_competidor"], x["parecido_sad"]))
    oportunidades = [o for o in oportunidades if o["piezas_competidor"] >= MIN_CLUSTER]

    salida = {
        "generado": datetime.now(timezone.utc).isoformat(),
        "competidores": [c["nombre"] for c in competidores()],
        "evaluadas": evaluadas, "cubiertas": cubiertos,
        "huecos": len(huecos), "oportunidades": len(oportunidades),
        "top": oportunidades[:top],
    }
    ruta = os.path.join(HOME, "data", "oportunidades.json")
    with open(ruta, "w", encoding="utf-8") as f:
        json.dump(salida, f, ensure_ascii=False, indent=2)

    print(f"\nevaluadas: {evaluadas} · ya cubiertas: {cubiertos} · huecos: {len(huecos)} "
          f"· oportunidades agrupadas: {len(oportunidades)}")
    print(f"escrito: {ruta}\n")
    for o in salida["top"][:8]:
        print(f"  [{o['piezas_competidor']}] {o['titulo'][:78]}")
        print(f"      {o['url']}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
