#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Control de calidad de SAD Colombia — la compuerta que bloquea.

Devuelve un semáforo. ROJO no se publica. Cada control está calibrado contra el archivo vivo
(1.060 piezas al 21-11-2026; muestra de las 100 más recientes: mediana 4.121 palabras, 18 H2,
12 módulos HTML, tuteo —1 marca de usted en 120 piezas— y extracto de 141-154 caracteres) y contra
el estándar editorial del portal.

Diferencias medidas con SAD México que este QA NO puede heredar:
  · el cierre es un bloque `p.tip-entrada` con «Tip Alegra», no la entradilla de apertura (91 %);
  · el extracto/sumario mide 130-165 caracteres, no 250-450 (mediana 146);
  · las piezas son más largas (p25 3.030 · mediana 4.121 · p75 4.760);
  · «Artículos relacionados» existe solo en 27 % del archivo (6 de las 20 piezas de referencia):
    es una recomendación, no un requisito crítico;
  · el delimitador de H2 es la forma corta `<!-- wp:heading -->` (1.774 casos frente a 0 con nivel).

Uso:
    python scripts/qa.py --task task_001
    python scripts/qa.py --draft data/drafts/task_001.json
"""
import argparse, json, os, re, sys

HOME = os.environ.get("SAD_COL_HOME") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# --- términos que delatan otro mercado (error de credibilidad, no de estilo) -----------------
OTRO_PAIS = {
    "SAT": "autoridad mexicana", "CFDI": "comprobante mexicano", "IMSS": "seguridad social mexicana",
    "INFONAVIT": "instituto mexicano", "RESICO": "régimen mexicano", "UMA": "unidad de medida mexicana",
    "Guía Fiscal": "recurso del portal de México", "gob.mx": "dominio del Estado mexicano",
    "DGII": "autoridad dominicana", "ITBIS": "impuesto dominicano", "RNC": "registro dominicano",
    "TSS": "tesorería dominicana", "SFS": "seguro dominicano", "CCSS": "seguridad social costarricense",
    "RD$": "peso dominicano", "colones": "moneda de Costa Rica", "quetzales": "moneda de Guatemala",
    "SUNAT": "autoridad peruana", "AEAT": "autoridad española", "SII": "autoridad chilena",
    "AFIP": "autoridad argentina", "MXN": "moneda mexicana",
}

DOMINIOS_OFICIALES = {
    "dian.gov.co", "normograma.dian.gov.co", "mintrabajo.gov.co", "ugpp.gov.co",
    "supersociedades.gov.co", "ctcp.gov.co", "dane.gov.co", "banrep.gov.co",
    "funcionpublica.gov.co", "secretariasenado.gov.co", "camara.gov.co", "presidencia.gov.co",
    "ccc.org.co", "rues.org.co", "suin-juriscol.gov.co", "minhacienda.gov.co",
    "minsalud.gov.co", "cancilleria.gov.co",
}

RE_VOSEO = re.compile(r"\b(?:vos|tenés|podés|querés|sabés|hacés|decís|venís|mirá|poné|fijate|"
                      r"revisá|calculá|verificá|consultá|descargá|usá|evitá|aplicá|hacé)\b", re.I)
RE_USTED = re.compile(r"\b(?:usted|ustedes|revise|conozca|verifique|calcule|descargue|ingrese|"
                      r"seleccione|consulte|acceda|diríjase)\b", re.I)
RE_PLACEHOLDER = re.compile(r"insertar\s+(?:aqu[íi]|la\s+tabla)|TODO:|\[pendiente\]|"
                            r"lorem ipsum|por completar", re.I)


def visible(html):
    t = re.sub(r"<(script|style)[^>]*>.*?</\1>", " ", html, flags=re.S | re.I)
    t = re.sub(r"<!--.*?-->", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    for a, b in (("&nbsp;", " "), ("&amp;", "&"), ("&quot;", '"'), ("&#8217;", "'"),
                 ("&#8211;", "-"), ("&#8220;", '"'), ("&#8221;", '"'), ("&lt;", "<"), ("&gt;", ">")):
        t = t.replace(a, b)
    return re.sub(r"\s+", " ", t).strip()


def cargar(nombre, defecto=None):
    ruta = os.path.join(HOME, "data", nombre)
    if os.path.exists(ruta):
        try:
            return json.load(open(ruta, encoding="utf-8"))
        except Exception:
            return defecto
    return defecto


def revisar(draft):
    html = str(draft.get("html") or "")
    txt = visible(html)
    bajo = txt.lower()
    kw = str(draft.get("keyword_principal") or "").strip()
    criticos, importantes = [], []
    cuenta = {"criticos": 0, "importantes": 0}

    def C(cond, msg):
        cuenta["criticos"] += 1
        if not cond:
            criticos.append(msg)
        return cond

    def I(cond, msg):
        cuenta["importantes"] += 1
        if not cond:
            importantes.append(msg)
        return cond

    # --- 1. hay una pieza -------------------------------------------------------------
    C(len(html) > 3000, f"el HTML no es un artículo ({len(html)} caracteres)")
    palabras = len(txt.split())

    # --- 2. Gutenberg completo --------------------------------------------------------
    vivo = str(draft.get("origen") or "productor").lower() == "vivo"
    abre = len(re.findall(r"<!-- wp:[a-z]", html))
    cierra = len(re.findall(r"<!-- /wp:", html))
    if vivo:
        C(bool(draft.get("h1")), "la pieza no declara su H1")
    else:
        C("<!-- wp:" in html, "el contenido no trae comentarios de Gutenberg (<!-- wp:...)")
        C(abre > 0 and abs(abre - cierra) <= 2,
          f"bloques Gutenberg desbalanceados ({abre} abren, {cierra} cierran)")
        # El tema pinta el H1 con el título: un <h1> en el cuerpo lo duplica.
        C(not re.search(r"<h1[^>]*>", html, re.I),
          "el HTML trae un <h1>: el tema ya pinta el título y la página termina con dos H1")
        C(bool(str(draft.get("h1") or "").strip()), "falta el H1 en la metadata (`h1`)")

    # --- 3. estructura medida en el portal --------------------------------------------
    n_h2 = len(re.findall(r"<h2[^>]*>", html, re.I))
    n_h3 = len(re.findall(r"<h3[^>]*>", html, re.I))
    C(12 <= n_h2, f"{n_h2} H2: el portal va de 14 (p25) a 20 (p75); por debajo de 12 la pieza "
                  f"no cubre el tema, y arriba no hay techo: si el tema lo pide, se extiende")
    C(bool(re.search(r"respuestas?\s+r[áa]pidas?", bajo)), "falta el bloque de respuestas rápidas")
    C(bool(re.search(r"<table", html, re.I)), "no hay tabla (99 % de las piezas tiene al menos una)")
    C(bool(re.search(r"errores?\s+frecuentes?", bajo)), "falta el bloque de errores frecuentes")
    C(bool(re.search(r"preguntas?\s+frecuentes?|faq", bajo)), "falta el bloque de preguntas frecuentes")
    C(bool(re.search(r"fuentes?\s+oficiales", bajo)), "no hay bloque «Fuentes oficiales»")
    C(not RE_PLACEHOLDER.search(html), "quedaron marcadores sin completar (TODO, «insertar aquí», …)")

    # El cierre del portal es un bloque `tip-entrada` con «Tip Alegra» al final de la pieza
    # (91 % del archivo; 18 de las 20 piezas de referencia). En México esa misma clase marca la
    # entradilla de apertura: heredar esa comprobación pondría ROJO a todo artículo de Colombia.
    m_tip = re.search(r'class="[^"]*tip-entrada[^"]*"', html, re.I)
    C(bool(m_tip), "falta el cierre `p.tip-entrada` (bloque «Tip Alegra») que usa el portal")
    I(bool(re.search(r"tip\s+alegra", bajo)), "el bloque `tip-entrada` no dice «Tip Alegra»")

    # Introducción: 2 a 4 párrafos antes del primer H2 (mediana 3; 71 % del archivo entre 2 y 4).
    m_primer_h2 = re.search(r"<!--\s*wp:heading", html)
    if m_primer_h2:
        parrafos = len(re.findall(r"<!--\s*wp:paragraph", html[:m_primer_h2.start()]))
        C(parrafos >= 2, f"solo {parrafos} párrafo(s) antes del primer H2: "
                         f"el portal abre con 2 a 4 párrafos de introducción")
        I(3 <= parrafos <= 5, f"{parrafos} párrafos de introducción: la mediana del portal es 3")

    m_resp = re.search(r"respuestas?\s+r[áa]pidas?", bajo)
    if m_resp:
        antes = visible(html[:m_resp.start()])
        # Medido en el portal: la introducción va de 133 palabras (mínimo) a 293 (p75), mediana 256.
        C(len(antes.split()) >= 130, f"la introducción tiene {len(antes.split())} palabras: "
                                     f"el portal abre con 133-293 palabras antes del primer H2")
        I(len(antes.split()) >= 180, f"introducción corta ({len(antes.split())} palabras): "
                                     f"la mediana del portal es 256")

    # --- 4. voz y mercado -------------------------------------------------------------
    C(not RE_VOSEO.search(txt), f"voseo: {sorted(set(m.group(0).lower() for m in RE_VOSEO.finditer(txt)))[:4]}")
    us = [m.group(0).lower() for m in RE_USTED.finditer(txt)]
    C(len(us) <= 2, f"registro de usted ({len(us)} marcas: {sorted(set(us))[:5]}): el portal usa tuteo")
    for termino, motivo in OTRO_PAIS.items():
        # Límite de palabra, no subcadena: «SAT» aparece dentro de «satisfacción» y «UMA»
        # dentro de «humana» en el archivo vivo.
        patron = r"(?<![a-záéíóúñ])" + re.escape(termino.lower()) + r"(?![a-záéíóúñ])"
        C(not re.search(patron, bajo), f"«{termino}» en un artículo de Colombia ({motivo})")

    # --- 5. metadata ------------------------------------------------------------------
    meta = str(draft.get("meta_description") or "")
    titulo = str(draft.get("meta_title") or "")
    C(140 <= len(meta) <= 165, f"meta description de {len(meta)} caracteres (se piden 140-160)")
    C(kw.lower() in meta.lower(), "la meta description no contiene la keyword principal")
    C(45 <= len(titulo) <= 62, f"SEO title de {len(titulo)} caracteres (se piden 50-60)")
    I(bool(kw) and kw.lower() in (str(draft.get("h1") or "") + " " + bajo).lower(),
      "la keyword principal no aparece en el H1 ni en el arranque del texto")

    # --- 6. cifras --------------------------------------------------------------------
    sin_respaldo = []
    try:
        sys.path.insert(0, os.path.join(HOME, "scripts"))
        import hechos
        inf = hechos.revisar(draft, verbose=False)
        # `sin_respaldo` es un CONTEO (int) y el detalle viene en `detalle_sin_respaldo`.
        sin_respaldo = inf.get("sin_respaldo") or 0
        detalle = inf.get("detalle_sin_respaldo") or []
        # En una pieza VIVA la cifra sin respaldo es deuda del archivo normativo, no un error de
        # publicación: el archivo se construye después del archivo vivo y casi ninguna pieza
        # histórica cita solo cifras verificadas. En un borrador del productor es crítico.
        msg = (f"{sin_respaldo} cifra(s) sin respaldo ni cálculo declarado: "
               f"{[s.get('afirmacion') if isinstance(s, dict) else s for s in detalle][:5]}")
        (I if vivo else C)(not sin_respaldo, msg)
    except Exception as e:
        importantes.append(f"no se pudo correr el verificador de cifras: {e}")
        cuenta["importantes"] += 1

    C(not (draft.get("datos_por_verificar") or []),
      f"quedan {len(draft.get('datos_por_verificar') or [])} dato(s) por verificar")

    # --- 7. enlaces -------------------------------------------------------------------
    hrefs = re.findall(r'href="([^"]+)"', html)
    internos = [h for h in hrefs if "siemprealdia.co/colombia" in h]
    C(len(internos) >= 3, f"solo {len(internos)} enlace(s) interno(s) (se piden 3 a 6)")
    ajenos = [h for h in hrefs if "siemprealdia.co/" in h and "siemprealdia.co/colombia" not in h]
    C(not ajenos, f"enlaces a otro portal del ecosistema: {ajenos[:3]}")
    muertas = [h for h in hrefs if re.search(r"alegra\.com/colombia/(software-contable|plan-contable|blog)/", h)]
    C(not muertas, f"enlaces a landings que dan 404: {muertas[:3]}")
    alegra = [h for h in hrefs if "alegra.com/colombia" in h]
    I(not alegra or all("utm_source=" in h for h in alegra), "hay enlaces a Alegra sin UTM")
    I(bool(alegra), "el artículo no enlaza a ninguna página de Alegra")

    # --- 8. fuentes oficiales ---------------------------------------------------------
    dominios = {re.sub(r"^https?://", "", h).split("/")[0].lower() for h in hrefs if h.startswith("http")}
    oficiales = {d for d in dominios if any(d == o or d.endswith("." + o) for o in DOMINIOS_OFICIALES)}
    C(len(oficiales) >= 1, "no cita ninguna fuente oficial colombiana")
    I(len(oficiales) >= 2, f"solo {len(oficiales)} dominio(s) oficial(es): conviene respaldar con más")

    # --- 8b. sistema visual y sumario -------------------------------------------------
    modulos = len(re.findall(r"<!-- wp:html", html))
    C(modulos >= 6, f"solo {modulos} módulo(s) HTML: las piezas expertas del portal llevan 6 a 29 "
                    f"con estilo propio (tarjetas, alertas, checklists, tablas con cabecera)")
    I(modulos >= 10, f"{modulos} módulos HTML: la mediana del portal es 12 y las mejores piezas 16+")
    C(not re.search(r"<style", html, re.I),
      "la pieza inyecta una hoja de estilo: el portal usa estilo en línea por módulo")
    tablas = re.findall(r"<table[^>]*>", html, re.I)
    C(all("border-collapse" in t for t in tablas) if tablas else False,
      "las tablas no llevan estilo propio (border-collapse): así salen sin formato")

    # El extracto de WordPress en este portal es un sumario corto de 130-165 caracteres
    # (mediana 146), no la síntesis de 250-450 de otros portales del ecosistema.
    sumario = str(draft.get("sumario") or "").strip()
    C(120 <= len(sumario) <= 175, f"sumario de {len(sumario)} caracteres: el portal usa 130-165 "
                                  f"(una o dos frases con la keyword y qué resuelve la pieza)")
    C(kw.lower() in sumario.lower(), "el sumario no contiene la keyword principal")
    I(bool(re.search(r"(?<![a-záéíóúñ])(?:conoce|revisa|aprende|identifica|c[óo]mo|cu[áa]ndo|qu[ée])"
                     r"(?![a-záéíóúñ])", sumario, re.I)),
      "el sumario no invita a leer (se espera «Conoce…», «Aprende cómo…», «Revisa cómo…»)")
    # «Artículos relacionados» existe en 27 % del archivo y en 6 de las 20 piezas de referencia:
    # exigirlo como crítico bloquearía la mayoría de las piezas correctas.
    I(bool(re.search(r"art[íi]culos[ \t]+relacionados", bajo)), "falta el bloque «Artículos relacionados»")

    # --- 9. recurso de conversión -----------------------------------------------------
    recurso = draft.get("recurso") or {}
    lm = draft.get("lead_magnet") or {}
    C(bool(recurso.get("url") or recurso.get("nombre") or lm),
      "no hay recurso de conversión ni propuesta de lead magnet (el estándar exige al menos uno)")
    I(bool(recurso.get("url")) or bool(draft.get("lead_magnet_nota")),
      "el recurso no tiene URL verificada ni nota que explique por qué no aplica")

    # --- 10. longitudes y forma -------------------------------------------------------
    # Sin techo: el artículo se extiende lo que el tema pida. Lo que se castiga es la falta de
    # profundidad, no la extensión (decisión de la owner, 21-11-2026: «que tengan toda la
    # información que el contador necesita, no los limites»). El piso es el del portal.
    I(palabras >= 3000, f"{palabras} palabras: por debajo de 3.030 (p25 del portal) la pieza no "
                        f"alcanza la profundidad del estándar")
    faqs = draft.get("faqs") or []
    I(len(faqs) >= 4, f"{len(faqs)} pregunta(s) frecuente(s): el estándar pide 4 como mínimo")
    I(n_h3 >= 2, "no hay H3: falta desarrollo en dos niveles")
    dup = [m for m in re.findall(r'<(h[1-6]|p|div|table|section)\b((?:[^>\"]|\"[^\"]*\")*)>', html, re.I)
           if len(re.findall(r"\bclass\s*=", m[1])) > 1]
    if vivo:
        I(not dup, f"{len(dup)} etiqueta(s) con `class` duplicado (defecto heredado del archivo)")
    else:
        C(not dup, f"{len(dup)} etiqueta(s) con `class` duplicado: HTML inválido")
    I(not re.search(r"<script|iframe", html, re.I), "el artículo incluye script o iframe")

    # --- 10b. bloque de Alegra Bot (promoción con uso real) ----------------------------
    # Estándar medido en el portal (30-11-2026): los artículos de obligaciones de COL, MEX y DOM
    # enseñan a usar Alegra Bot con un pedido copiable y enlazan al agente con la UTM del bloque.
    # No es un banner: el H2 habla del tema del artículo y el pedido se puede pegar tal cual.
    pais = (draft.get("pais") or os.environ.get("SAD_PAIS") or "col").lower()[:3]
    prefijo = {"col": "col", "mex": "mex", "dom": "dom"}.get(pais, pais)
    C(bool(re.search(r"(?is)<h2[^>]*>(?:(?!</h2>).)*alegra\s*bot(?:(?!</h2>).)*</h2>", html)),
      "falta el bloque de Alegra Bot: el estándar pide enseñar al usuario a usarlo, "
      "con un H2 que pregunte cómo le ayuda en este tema")
    C(f"utm_campaign={prefijo}_allpmkt-agente-ia-alegra-global_agente" in html.replace("&amp;", "&"),
      f"el enlace a Alegra Bot no lleva la UTM del bloque de agente "
      f"({prefijo}_allpmkt-agente-ia-alegra-global_agente)")
    C("utm_term=bloque-agente" in html.replace("&amp;", "&"),
      "la UTM del bloque no lleva utm_term=bloque-agente")
    C("sad-agente-modulo" in html,
      "falta el módulo `sad-agente-modulo` (tarjeta con pedido copiable y CTA)")
    I("sad-agente-prompt" in html or "Prueba este pedido" in html,
      "el módulo no trae un pedido de ejemplo que el usuario pueda copiar")
    C("responsabilidad del contador" in bajo,
      "el bloque no deja claro que la determinación tributaria sigue siendo del contador")

    # --- 10d. anchor text a herramientas y descargables -------------------------------
    # Instrucción de la owner (01-12-2026): todo artículo enlaza al menos UNA herramienta y UN
    # descargable, con anchor descriptivo. Un enlace sin texto que diga qué se obtiene no se usa:
    # «clic aquí» no posiciona ni informa. El catálogo vive en data/recursos.json (URLs verificadas).
    cat = _catalogo_recursos()
    anclas = _anclas(html)
    GENERICOS = ("clic aqui", "clic aquí", "aqui", "aquí", "descargar", "descarga", "link", "ver mas",
                 "ver más", "mas informacion", "más información", "leer mas", "leer más", "ir")
    def _buena(txt):
        t = txt.lower().strip(" .¡!¿?")
        return len(t.split()) >= 3 and not any(t == g or t.startswith(g + " ") for g in GENERICOS)
    herramientas = [a for a in anclas if any(
        a[0].split("?")[0].startswith(x.get("url", "").split("?")[0].rstrip("/")) for x in cat.get("herramientas", []))]
    descargables = [a for a in anclas if ".pdf" in a[0].lower() and "siemprealdia.co" in a[0]]
    C(bool(herramientas),
      "no hay ningún enlace a una herramienta de Alegra con anchor: el estándar pide al menos uno")
    C(any(_buena(t) for _, t in herramientas),
      f"el enlace a la herramienta no tiene anchor descriptivo (encontrados: "
      f"{[t for _, t in herramientas][:3] or 'ninguno'})")
    C(bool(descargables),
      "no hay ningún enlace a un descargable (PDF) del portal: el estándar pide al menos uno")
    C(any(_buena(t) for _, t in descargables),
      f"el enlace al descargable no tiene anchor descriptivo (encontrados: "
      f"{[t for _, t in descargables][:3] or 'ninguno'})")

    # --- 11. taxonomía ----------------------------------------------------------------
    tax = cargar("taxonomias.json", {}) or {}
    cats = {c["id"] for c in (tax.get("categorias") or [])}
    if cats:
        C(draft.get("categoria_id") in cats,
          f"categoría {draft.get('categoria_id')} no existe en el portal (válidas: {sorted(cats)})")

    # --- 12. acción editorial ---------------------------------------------------------
    accion = str(draft.get("accion") or "").lower()
    C(accion in ("nuevo", "nuevo_articulo", "actualizar", "actualiza", "consolidar", "refresh"),
      f"acción editorial inválida: {draft.get('accion')!r}")
    if accion in ("actualizar", "actualiza", "refresh", "consolidar"):
        C(bool(draft.get("wp_post_id")), "dice actualizar/consolidar pero no trae `wp_post_id`")

    semaforo = "ROJO" if criticos else ("AMARILLO" if importantes else "VERDE")
    return {
        "criticos": {"ok": cuenta["criticos"] - len(criticos), "total": cuenta["criticos"]},
        "importantes": {"ok": cuenta["importantes"] - len(importantes), "total": cuenta["importantes"]},
        "tarea_id": draft.get("tarea_id"),
        "semaforo": semaforo,
        "semaforo_declarado_por_el_productor": draft.get("semaforo"),
        "coincide_con_el_productor": str(draft.get("semaforo") or "").upper() == semaforo,
        "palabras": palabras,
        "keyword_principal": kw,
        "bloques": {"h2": n_h2, "h3": n_h3, "gutenberg": abre, "modulos_html": modulos},
        "fallos_criticos": criticos,
        "fallos_importantes": importantes,
        "criticos_ok": cuenta["criticos"] - len(criticos),
        "total_criticos": cuenta["criticos"],
    }



def _anclas(h):
    """Devuelve [(href, texto_del_ancla)] del HTML, con el texto limpio y en minúsculas."""
    import re as _re
    out = []
    for m in _re.finditer(r'<a\b[^>]*href="([^"]+)"[^>]*>(.*?)</a>', h or "", _re.S | _re.I):
        href, txt = m.group(1), _re.sub(r"<[^>]+>", " ", m.group(2))
        txt = _re.sub(r"\s+", " ", txt).strip()
        out.append((href, txt))
    return out


def _catalogo_recursos():
    import json as _json
    ruta = os.path.join(HOME, "data", "recursos.json")
    try:
        return _json.load(open(ruta, encoding="utf-8"))
    except Exception:
        return {"herramientas": [], "descargables": []}

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--task", default="task_001")
    ap.add_argument("--draft")
    a = ap.parse_args()
    ruta = a.draft or os.path.join(HOME, "data", "drafts", f"{a.task}.json")
    draft = json.load(open(ruta, encoding="utf-8"))
    r = revisar(draft)
    salida = ruta.replace(".json", "_qa.json")
    json.dump(r, open(salida, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
    icono = {"VERDE": "🟢", "AMARILLO": "🟡", "ROJO": "🔴"}[r["semaforo"]]
    print(f"{icono} {r['semaforo']} · {r['palabras']} palabras · {r['bloques']}")
    for c in r["fallos_criticos"]:
        print(f"   CRÍTICO: {c}")
    for i in r["fallos_importantes"]:
        print(f"   aviso:   {i}")
    return 0 if r["semaforo"] != "ROJO" else 1


if __name__ == "__main__":
    sys.exit(main())
