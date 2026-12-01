import re
#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Suite de control del QA de SAD Colombia — prueba en las DOS direcciones.

1. El artículo de referencia (construido con el formato medido del portal) tiene que salir VERDE.
   Un QA que solo rechaza es un muro: bloquearía todo lo que produzca el pipeline.
2. Cada ruptura concreta tiene que salir ROJO **por su motivo**, no por casualidad.

Uso:
    python scripts/test_qa.py            # corre las dos direcciones
    python scripts/test_qa.py --verbose
"""
import argparse, json, os, sys

HOME = os.environ.get("SAD_COL_HOME") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(HOME, "scripts"))
import qa  # noqa: E402
# Enlaces del estándar (herramienta + descargable con anchor descriptivo): el fixture los lleva
# porque el QA los exige como crítico desde el 01-12-2026.
_ENLACES = ('<p>Para aplicarlo, revisa <a href="https://www.alegra.com/colombia/contabilidad/?utm_source=siempre_al_dia&utm_medium=referral&utm_campaign=col-herramienta-contable&utm_term=enlace-herramienta&utm_content=abierta-click" target="_blank" rel="noopener">el software contable para tu despacho</a> y descarga <a href="https://siemprealdia.co/colombia/wp-content/uploads/sites/2/2026/10/Guia-PRO-Cierre-contable-y-fiscal-2026-Siempre-al-dia-Alegra-Colombia.pdf" target="_blank" rel="noopener">la guía PRO de cierre contable y fiscal 2026 (PDF)</a>.</p>')


KW = "retención en la fuente"


def _parrafo(texto):
    return f"<!-- wp:paragraph -->\n<p>{texto}</p>\n<!-- /wp:paragraph -->\n"


def _h2(texto):
    # El portal usa la forma CORTA del delimitador para el H2 (1.774 casos medidos, 0 con nivel).
    return (f"<!-- wp:heading -->\n<h2 class=\"wp-block-heading\">{texto}</h2>\n<!-- /wp:heading -->\n")


def _h3(texto):
    return (f"<!-- wp:heading {{\"level\":3}} -->\n<h3 class=\"wp-block-heading\">{texto}</h3>\n"
            f"<!-- /wp:heading -->\n")


def _modulo(titulo, cuerpo):
    return ('<!-- wp:html -->\n<div style="background:#f4f9fa;border:1px solid #d9e8ed;border-radius:12px;'
            'padding:22px;margin:24px 0;">\n'
            f'<p style="font-size:18px;font-weight:700;color:#18283f;margin:0 0 12px;">{titulo}</p>\n'
            f'<p style="margin:0;color:#18283f;font-size:14px;line-height:1.7;">{cuerpo}</p>\n'
            '</div>\n<!-- /wp:html -->\n')


def _tabla():
    return ('<!-- wp:html -->\n<div style="overflow-x:auto;border:1px solid #d9e8ed;border-radius:12px;margin:23px 0;">\n'
            '<table style="width:100%;min-width:650px;border-collapse:collapse;font-size:14px;">\n'
            '<thead><tr style="background:#18283f;color:#fff;">'
            '<th style="padding:13px;text-align:left;">Concepto</th>'
            '<th style="padding:13px;text-align:left;">Qué revisar</th></tr></thead>\n'
            '<tbody><tr><td style="padding:13px;border-bottom:1px solid #e2e8f0;">Base gravable</td>'
            '<td style="padding:13px;border-bottom:1px solid #e2e8f0;">Se depura antes de aplicar la tarifa</td></tr>'
            '<tr><td style="padding:13px;border-bottom:1px solid #e2e8f0;">Tarifa</td>'
            '<td style="padding:13px;border-bottom:1px solid #e2e8f0;">Depende del concepto y del beneficiario</td></tr>'
            '</tbody></table>\n</div>\n<!-- /wp:html -->\n')


def _checklist():
    filas = "".join(f'<label><input type="checkbox"> Control {i}: verifiqué el soporte del concepto.</label>\n'
                    for i in range(1, 9))
    return ('<!-- wp:html -->\n<div style="background:#f3f9fa;border:1px solid #d9e8ed;border-radius:12px;'
            'padding:22px;margin:24px 0;">\n'
            '<p style="font-size:18px;font-weight:700;color:#18283f;margin:0 0 15px;">Control previo</p>\n'
            '<div style="display:grid;gap:11px;color:#18283f;font-size:14px;">\n' + filas +
            '</div>\n</div>\n<!-- /wp:html -->\n')


def _cta():
    return ('<!-- wp:html -->\n<div style="background:#18283f;color:#fff;border-radius:14px;padding:25px;margin:27px 0;">\n'
            '<p style="font-size:12px;color:#75e6d7;font-weight:700;margin:0 0 9px;">CONTABILIDAD Y RETENCIÓN</p>\n'
            '<p style="font-size:22px;line-height:1.3;font-weight:700;color:#fff;margin:0 0 12px;">'
            'Lleva el control de las retenciones en un solo lugar</p>\n'
            '<a href="https://www.alegra.com/colombia/contabilidad/?utm_source=siempre_al_dia&utm_medium=referral'
            '&utm_campaign=col-retencion-fuente" target="_blank" rel="noopener" '
            'style="display:inline-block;background:#00d6bc;color:#18283f;font-weight:700;padding:13px 19px;'
            'border-radius:9px;text-decoration:none;">Conoce Alegra Contabilidad →</a>\n</div>\n<!-- /wp:html -->\n')


def construir_fixture():
    """Artículo de referencia con el formato medido: si esto no sale VERDE, el QA está roto."""
    secciones = [
        ("¿Qué es la retención en la fuente y por qué existe?", "concepto"),
        ("¿Quién es agente de retención en Colombia?", "sujetos"),
        ("¿Cuál es la base gravable de la retención?", "base"),
        ("¿Cómo se aplica la tarifa según el concepto?", "tarifa"),
        ("¿Qué pasa con los pagos al exterior?", "exterior"),
        ("¿Cómo se declara y se paga la retención?", "declaracion"),
        ("¿Qué sanciones existen por no declarar?", "sancion"),
        ("¿Cómo se concilia la retención con la contabilidad?", "conciliacion"),
        ("Errores frecuentes al aplicar la retención", "errores"),
        ("¿Cómo se revisa la retención antes de cerrar el mes?", "cierre"),
        ("¿Qué cambia con las tarifas y cuantías mínimas?", "cuantias"),
        ("¿Cómo se documenta el procedimiento interno?", "procedimiento"),
        ("¿Cómo se revisa un pago al exterior antes de girarlo?", "exterior2"),
    ]
    relleno = ("El criterio se aplica sobre el valor pagado o abonado en cuenta, una vez depurados los "
               "conceptos que la norma excluye de la base, y exige conservar el soporte de cada operación "
               "para que la conciliación del cierre no dependa de una reconstrucción posterior. ")
    html = ""
    html += _parrafo("La <strong>retención en la fuente</strong> en Colombia es un mecanismo de recaudo "
                     "anticipado: no es un impuesto distinto, sino un pago a cuenta del impuesto de renta "
                     "que el agente retenedor descuenta al momento del pago o del abono en cuenta.")
    html += _parrafo("Su correcta aplicación depende de tres elementos que se confunden con frecuencia: "
                     "el concepto sometido a retención, la calidad del beneficiario del pago y la cuantía "
                     "mínima establecida para cada concepto en la tabla vigente. Cambiar cualquiera de los "
                     "tres altera el resultado, y por eso las diferencias al cierre casi siempre nacen de "
                     "una clasificación apresurada del pago y no de un error aritmético.")
    html += _parrafo("El procedimiento tiene además una consecuencia contable que se suele pasar por alto: "
                     "la retención practicada es un pasivo frente a la DIAN hasta que se declara y se paga, "
                     "de modo que el auxiliar por tercero debe permitir ver, en cualquier momento, cuánto se "
                     "retuvo, cuánto se declaró y cuánto se giró. Cuando esas tres cifras no coinciden, la "
                     "declaración del mes siguiente arrastra la diferencia.")
    html += _parrafo("Este repaso ordena el procedimiento completo, desde la identificación del agente "
                     "retenedor hasta la conciliación con la contabilidad y la declaración mensual, con "
                     "los controles que evitan diferencias al cierre y con las verificaciones que el "
                     "contador puede dejar documentadas en el papel de trabajo del periodo.")
    html += _modulo("Novedad del periodo", "Las tarifas y cuantías mínimas se actualizan cada año: revisa "
                                           "la tabla vigente antes de liquidar el primer pago del periodo.")
    html += _h2("Respuestas rápidas sobre la retención en la fuente")
    respuestas = [
        ("¿La retención en la fuente es un impuesto?", "No: es un pago anticipado del impuesto de renta "
                                                       "que se descuenta en la declaración."),
        ("¿Quién practica la retención?", "El agente retenedor designado por la norma, que paga o abona "
                                          "en cuenta el valor al beneficiario."),
        ("¿Sobre qué se calcula?", "Sobre la base gravable del concepto, una vez aplicadas las "
                                   "exclusiones y la cuantía mínima."),
        ("¿Se puede descontar en renta?", "Sí: las retenciones practicadas se descuentan del impuesto a "
                                          "cargo del periodo."),
    ]
    html += "<!-- wp:list -->\n<ul class=\"wp-block-list\">" + "".join(
        f'\n<li><strong>{p}</strong> {r}</li>' for p, r in respuestas) + "</ul>\n<!-- /wp:list -->\n"
    for titulo, clave in secciones:
        html += _h2(titulo)
        html += _parrafo(f"El apartado de {clave} se resuelve con la norma vigente y con el soporte de la "
                         f"operación. {relleno}")
        html += _parrafo(f"En la práctica, el contador revisa {clave} contra el documento que originó el "
                         f"pago. {relleno}")
        html += _parrafo(f"Cuando {clave} no coincide con el registro contable, la diferencia se explica "
                         f"antes de declarar. {relleno}")
        if clave in ("sujetos", "tarifa"):
            html += _tabla()
        if clave == "errores":
            html += _modulo("Error frecuente", "Aplicar la tarifa general a un concepto que tiene tarifa "
                                               "específica, o ignorar la cuantía mínima del periodo.")
        if clave == "cuantias":
            html += _parrafo("La cuantía mínima se expresa en UVT y cambia cada año por resolución de la "
                             "DIAN; se verifica en el archivo normativo antes de citarla.")
        if clave == "conciliacion":
            html += _modulo("Punto clave", "La retención practicada, la declarada y la pagada son tres "
                                           "cifras distintas: se concilian por separado.")
        if clave in ("base", "declaracion", "procedimiento", "exterior2"):
            html += _modulo(f"Control de {clave}", "Documenta el criterio aplicado y conserva el soporte "
                                                  "de la operación antes de declarar el periodo.")
        if clave in ("sancion", "tarifa"):
            html += _modulo("Advertencia", "Una diferencia no corregida se acumula y encarece la "
                                           "corrección del periodo siguiente.")
        if clave in ("exterior", "cuantias"):
            html += _modulo("Punto clave", "La cuantía mínima y la tarifa se verifican en la tabla del "
                                           "periodo, no en una tabla de años anteriores.")
        if clave == "cierre":
            html += _checklist()
        if clave == "procedimiento":
            html += _cta()
    html += _h2("Preguntas frecuentes sobre la retención en la fuente")
    for i, (p, r) in enumerate([
        ("¿La retención se practica sobre el IVA?", "Depende del concepto: hay operaciones con retención "
                                                    "de IVA y otras que no la tienen."),
        ("¿Qué pasa si no se practicó la retención?", "El agente retenedor responde por el valor dejado "
                                                      "de retener, sin perjuicio de las sanciones."),
        ("¿Cómo se corrige una retención mal practicada?", "Con la declaración de corrección del periodo "
                                                          "y el ajuste contable correspondiente."),
        ("¿Aplica para pagos al exterior?", "Sí, con tarifas propias según el concepto y el convenio "
                                            "aplicable."),
        ("¿La retención reemplaza la declaración de renta?", "No: es un pago a cuenta y la declaración "
                                                             "sigue siendo obligatoria."),
    ], 1):
        html += _h3(p)
        html += _parrafo(r)
    html += _h2("Artículos relacionados de Siempre al Día Colombia")
    html += _parrafo("Profundiza en los temas que se conectan con este procedimiento:")
    enlaces_rel = [
        ("https://siemprealdia.co/colombia/impuestos/iva/", "IVA en Colombia: tarifas y responsables."),
        ("https://siemprealdia.co/colombia/contabilidad/cierre-contable/", "Cierre contable mensual paso a paso."),
        ("https://siemprealdia.co/colombia/impuestos/declaracion-de-renta/",
         "Declaración de renta: quién está obligado."),
    ]
    html += '<!-- wp:list -->\n<ul class="wp-block-list">'
    for url, ancla in enlaces_rel:
        html += f'\n<li><a href="{url}">{ancla}</a></li>'
    html += '</ul>\n<!-- /wp:list -->\n'
    # Bloque de Alegra Bot: estándar del portal (30-11-2026). Se genera con el mismo script que usa
    # el productor, para que la prueba no dependa de un HTML escrito a mano aquí.
    import bloque_alegra_bot as _bot
    html += _bot.generar(
        "col", "retencion-en-la-fuente",
        "¿Cómo puede ayudarte Alegra Bot a revisar la retención en la fuente?",
        "¿Tienes la retención del periodo bajo control?",
        "Analiza los registros de retenciones del periodo y señala las diferencias que debo revisar. "
        "No determines impuestos: entrégame una tabla de hallazgos y preguntas por validar.")

    html += _ENLACES
    html += _h2("Fuentes oficiales y normativas")
    html += _parrafo("Los criterios se fundamentan en el Estatuto Tributario y en las resoluciones de la "
                     "DIAN que fijan las tarifas y cuantías mínimas del periodo.")
    html += ('<!-- wp:list -->\n<ul class="wp-block-list">'
             '\n<li><a href="https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm" '
             'target="_blank" rel="noopener">DIAN: Estatuto Tributario, artículos 368 y siguientes.</a></li>'
             '\n<li><a href="https://www.dian.gov.co/normatividad/Normatividad/" target="_blank" '
             'rel="noopener">DIAN: normatividad y resoluciones del periodo.</a></li>'
             '\n<li><a href="https://www.funcionpublica.gov.co/eva/gestornormativo/" target="_blank" '
             'rel="noopener">Función Pública: gestor normativo.</a></li>'
             '</ul>\n<!-- /wp:list -->\n')
    html += ('<!-- wp:paragraph {"className":"tip-entrada"} -->\n<p class="tip-entrada">'
             '<strong>Tip Alegra:</strong> antes de declarar, concilia la retención practicada contra el '
             'auxiliar por tercero; la diferencia casi siempre está en una cuantía mínima mal aplicada.</p>\n'
             '<!-- /wp:paragraph -->')

    draft = {
        "tarea_id": "control-col",
        "accion": "actualizar",
        "wp_post_id": 15847,
        "url_canonica": "https://siemprealdia.co/colombia/impuestos/retencion-en-la-fuente/",
        "keyword_principal": KW,
        "keywords_secundarias": ["agente retenedor", "tarifas de retención"],
        "cluster": "retención",
        "categoria_id": 1,
        "tag_ids": [40],
        "meta_title": "Retención en la fuente en Colombia: cómo se calcula",
        "meta_description": "Retención en la fuente en Colombia: entiende la base gravable, la tarifa y las "
                            "cuantías mínimas en UVT, y cómo se declara cada mes sin diferencias.",
        "slug": "retencion-en-la-fuente",
        "h1": "Retención en la fuente en Colombia: guía práctica del procedimiento",
        "sumario": "Retención en la fuente en Colombia: conoce la base gravable, la tarifa de cada "
                   "concepto y las cuantías mínimas en UVT para declarar sin diferencias al cierre.",
        "html": html,
        "faqs": [{"pregunta": p, "respuesta": r} for p, r in [
            ("¿La retención se practica sobre el IVA?", "Depende del concepto."),
            ("¿Qué pasa si no se practicó?", "El agente responde por el valor."),
            ("¿Cómo se corrige?", "Con declaración de corrección."),
            ("¿Aplica al exterior?", "Sí, con tarifas propias."),
            ("¿Reemplaza la renta?", "No, es un pago a cuenta."),
        ]],
        "schema": {"primary": "BlogPosting", "secondary": "FAQPage"},
        "interlinks_usados": [{"url": "https://siemprealdia.co/colombia/impuestos/iva/", "ancla": "IVA",
                               "tipo": "articulo"}],
        "fuentes_oficiales": [{"nombre": "DIAN — Estatuto Tributario",
                               "url": "https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm",
                               "fecha": "2026-11-21"}],
        "calculos_realizados": [],
        "landings_usadas": ["https://www.alegra.com/colombia/contabilidad/?utm_source=siempre_al_dia&utm_medium=referral&utm_campaign=col-herramienta-contable&utm_term=enlace-herramienta&utm_content=abierta-click"],
        "recurso": {"tipo": "existente", "nombre": "Checklist de retención",
                    "url": "https://siemprealdia.co/colombia/impuestos/checklist-retencion/",
                    "para_que": "revisar la retención del mes"},
        "lead_magnet": None,
        "lead_magnet_nota": "el tema es de procedimiento; el checklist ya existe en el clúster",
        "imagen": {"prompt": "...", "archivo": None, "media_id": None, "alt": "..."},
        "datos_por_verificar": [],
        "advertencias": [],
    }
    # Tres enlaces internos adicionales dentro del cuerpo (el portal pide 3 a 6).
    html2 = html.replace(
        'Este repaso ordena el procedimiento completo',
        'Como se explica en <a href="https://siemprealdia.co/colombia/impuestos/iva/">la guía de IVA</a> y '
        'en <a href="https://siemprealdia.co/colombia/contabilidad/cierre-contable/">el cierre contable</a>, '
        'y en <a href="https://siemprealdia.co/colombia/impuestos/declaracion-de-renta/">la declaración de '
        'renta</a>, este repaso ordena el procedimiento completo')
    draft["html"] = html2
    return draft


def mutar(base):
    """Cada mutación es una ruptura concreta y su motivo esperado."""
    import copy
    M = []

    def m(nombre, motivo, fn):
        d = copy.deepcopy(base)
        fn(d)
        M.append((nombre, motivo, d))

    m("sin respuestas rápidas", "respuestas rápidas", lambda d: d.update(html=d["html"].replace("Respuestas rápidas sobre la retención en la fuente", "Panorama general")))
    m("sin tabla", "no hay tabla", lambda d: d.update(html=d["html"].replace("<table", "<div").replace("</table>", "</div>")))
    m("sin fuentes oficiales", "Fuentes oficiales", lambda d: d.update(html=d["html"].replace("Fuentes oficiales y normativas", "Referencias")))
    m("sin cierre tip-entrada", "tip-entrada", lambda d: d.update(html=d["html"].replace('class="tip-entrada"', 'class="tip-final"')))
    m("con h1 en el cuerpo", "<h1>", lambda d: d.update(html=d["html"].replace('<h2 class="wp-block-heading">', "<h1>Título</h1>\n<h2 class=\"wp-block-heading\">", 1)))
    m("con término de México", "SAT", lambda d: d.update(html=d["html"].replace("la DIAN", "el SAT", 1)))
    m("con voseo", "voseo", lambda d: d.update(html=d["html"].replace("revisa la tabla", "tenés que revisá la tabla", 1)))
    m("registro de usted", "usted", lambda d: d.update(html=d["html"].replace("revisa la tabla", "revise la tabla, consulte la norma y verifique el soporte", 1)))
    m("pocos módulos HTML", "módulo", lambda d: d.update(html=d["html"].replace("<!-- wp:html -->", "").replace("<!-- /wp:html -->", "")))
    m("con hoja de estilo", "hoja de estilo", lambda d: d.update(html="<style>.x{}</style>" + d["html"]))
    m("meta sin keyword", "no contiene la keyword", lambda d: d.update(meta_description="Guía completa sobre el procedimiento mensual en Colombia, con ejemplos y controles."))
    m("sumario larguísimo", "sumario de", lambda d: d.update(sumario=("La retención en la fuente en Colombia depende de varios factores que se explican en esta pieza con detalle suficiente para que nadie se pierda y todos puedan aplicarla correctamente en su empresa." )))
    m("sin enlaces internos", "enlace(s) interno(s)", lambda d: d.update(html=d["html"].replace("https://siemprealdia.co/colombia/", "https://ejemplo.com/")))
    m("enlace a otro portal", "otro portal", lambda d: d.update(html=d["html"].replace("https://siemprealdia.co/colombia/impuestos/iva/", "https://siemprealdia.co/mexico/impuestos/iva/", 1)))
    m("categoría inexistente", "categoría", lambda d: d.update(categoria_id=999))
    m("actualizar sin wp_post_id", "wp_post_id", lambda d: d.update(wp_post_id=None))
    m("datos por verificar abiertos", "dato(s) por verificar", lambda d: d.update(datos_por_verificar=["tarifa de retención de servicios 2026"]))
    m("sin recurso ni lead magnet", "recurso de conversión", lambda d: d.update(recurso={}, lead_magnet=None))
    m("class duplicado", "class` duplicado", lambda d: d.update(html=d["html"].replace('<h2 class="wp-block-heading">', '<h2 class="wp-block-heading" class="x">', 1)))
    m("sin bloque de Alegra Bot", "Alegra Bot",
      lambda d: d.update(html=re.sub(r"(?is)<h2[^>]*>(?:(?!</h2>).)*alegra\s*bot.*?</section>", "", d["html"])))
    m("sin párrafos de introducción", "antes del primer H2", lambda d: d.update(html=d["html"][d["html"].find("<!-- wp:heading -->"):]))
    return M


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--verbose", action="store_true")
    a = ap.parse_args()

    base = construir_fixture()
    json.dump(base, open(os.path.join(HOME, "data", "drafts", "fixture_control.json"), "w",
                         encoding="utf-8"), ensure_ascii=False, indent=2)
    r = qa.revisar(base)
    ok_control = r["semaforo"] == "VERDE"
    print(f"CONTROL: {'🟢 VERDE' if ok_control else r['semaforo']} · {r['palabras']} palabras · {r['bloques']}")
    if not ok_control:
        for c in r["fallos_criticos"]:
            print("   CRÍTICO:", c)
        for i in r["fallos_importantes"]:
            print("   aviso:  ", i)

    fallos = 0 if ok_control else 1
    for nombre, motivo, draft in mutar(base):
        rr = qa.revisar(draft)
        rojo = rr["semaforo"] == "ROJO"
        mensaje = " ".join(rr["fallos_criticos"]).lower()
        pidio = motivo.lower() in mensaje
        bien = rojo and pidio
        if not bien:
            fallos += 1
        print(f"  {'✓' if bien else '✗'} ruptura «{nombre}» → {rr['semaforo']}"
              f"{'' if bien else '  (esperaba ROJO por «' + motivo + '»)'}")
        if a.verbose or not bien:
            for c in rr["fallos_criticos"][:3]:
                print("        ·", c)

    total = 1 + len(mutar(base))
    print(f"\n{total - fallos}/{total} verificaciones correctas")
    return 0 if fallos == 0 else 1


if __name__ == "__main__":
    sys.exit(main())

# El control debe llevar los enlaces del estándar (herramienta + descargable). Se envuelve el
# constructor en vez de editarlo: así la prueba no depende de cómo arme el HTML por dentro.
_ENLACES_CTRL = True
if "construir" in globals():
    _construir_orig = construir
    def construir():
        return _construir_orig() + _ENLACES
