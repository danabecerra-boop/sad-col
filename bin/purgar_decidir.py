#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Purga la semántica de México en decidir.py y la reemplaza por la de Colombia. Verifica que cada
reemplazo ocurra: un patch silencioso que no aplica es peor que no patchear."""
import re, sys

P = "scripts/decidir.py"
s = open(P, encoding="utf-8").read()
orig = s
fallos = []

def rep(old, new, n=1):
    global s
    if old not in s:
        fallos.append(old[:70])
        return
    s = s.replace(old, new, n)

rep('''# Nomenclatura tributaria RD: SOLO formularios/portales que NO son dominicanos.
# IR-1, IR-2, IR-3, IR-4, IR-13, IR-17, IT-1, IT-2, RC-01, RC-02 y la Oficina
# Virtual (OFV) son TODOS oficiales y vigentes en el SAT. Marcarlos como
# «obsoletos» construyó tareas URGENTE sobre una señal falsa (p. ej. la tarea
# dom-cola2-005, que acusaba de obsoleto lo que está vigente).
# Aquí solo van nombres EXTRANJEROS (D-101/D-150 de Centroamérica, ATV de Perú…).
PATRONES_NOMBRE = [
    (r"\\bD-\\d{3}\\b", "formulario D-", "formulario no dominicano"),
    (r"\\bATV\\b", "ATV", "OFV / e-CF"),
]''',
'''# Nomenclatura de OTRO país dentro de un artículo colombiano. Solo nombres EXTRANJEROS: los
# formularios colombianos (110, 210, 300, 350, 390, 490, 500, 510, 520, 540, 550, 1001-1012 y la
# PILA) son todos oficiales y vigentes. Marcarlos como «obsoletos» construye tareas URGENTE sobre
# una señal que no existe — el defecto que costó días en el pipeline de República Dominicana.
PATRONES_NOMBRE = [
    (r"\\bD-\\d{3}\\b", "formulario D-", "formulario centroamericano"),
    (r"\\bATV\\b", "ATV", "portal peruano"),
    (r"\\bCFDI\\b", "CFDI", "factura electrónica de venta"),
    (r"\\bDIOT\\b", "DIOT", "información exógena"),
    (r"\\bRESICO\\b", "RESICO", "Régimen Simple de Tributación"),
    (r"\\bTRIBU-?CR\\b", "TRIBU-CR", "RUT / DIAN"),
    (r"Formulario\\s+150\\b", "formulario 150", "formulario 110"),
    (r"\\bIR-\\d{1,2}\\b", "IR-", "formulario colombiano"),
    (r"\\bRC-0\\d\\b", "RC-", "formulario colombiano"),
    (r"\\bIT-1\\b", "IT-1", "formulario colombiano"),
    (r"\\bITBIS\\b", "ITBIS", "IVA"),
]''')

rep('''GATILLOS_EXPLICATIVOS = re.compile(r"(?:antes|antiguo|anterior|ya no|reemplaz\\w+|dej[oó] de|no se llama|se llamaba|migr\\w*|nomenclatura|obsolet\\w*|Costa\\s+Rica)", re.I)''',
'''GATILLOS_EXPLICATIVOS = re.compile(r"(?:antes|antiguo|anterior|ya no|reemplaz\\w+|dej[oó] de|no se llama|se llamaba|migr\\w*|nomenclatura|obsolet\\w*|extranjer\\w*|otro pa[íi]s|[Aa]rgentina|Chile|M[ée]xico|Per[úu]|Espa[ñn]a|Costa\\s+Rica|Rep[úu]blica\\s+Dominicana)", re.I)''')

rep('''      - el número del formulario que lo sustituye (150, 101, 102, 270…)
      - el portal vigente (NCF / e-CF (SAT))''',
'''      - el número del formulario que lo sustituye (110, 210, 350, 1007…)
      - el sistema vigente en Colombia (factura electrónica de venta / RUT)''')

rep('''                or bool(re.search(r"\\bTRIBU-?CR\\b|\\bOVI\\b", ctx, re.I))''',
'''                or bool(re.search(r"\\bRUT\\b|\\bNIT\\b|\\bDIAN\\b", ctx, re.I))''')

rep('''RE_CARGAS = re.compile(r"7[.,]09|7[.,]10|3[.,]04|2[.,]87|SRL|SFS|AFP|IMSS|IMSS", re.I)

def revisar_cargas(txt):
    """Comprueba que un artículo de IMSS no arrastre terminología de otro país."""
    if not RE_CARGAS.search(txt):
        return None
    if re.search(r"26[.,]83|CCSS|FODESAF|INS\\b|30[.,]42", txt, re.I):
        return "contiene cifras o terminología de cargas de Costa Rica"
    return None''',
'''# Términos de seguridad social de OTROS países del ecosistema. No se buscan tasas: se buscan
# instituciones que no existen en Colombia, que es la señal inequívoca de un texto heredado.
RE_CARGAS = re.compile(r"\\b(?:CCSS|FODESAF|SFS|AFP|IMSS|INFONAVIT|SRL|CCAO|OPF)\\b", re.I)

def revisar_cargas(txt):
    """Devuelve el motivo si el texto trae instituciones de seguridad social de otro país."""
    m = RE_CARGAS.search(txt)
    if not m:
        return None
    return f"menciona «{m.group(0)}», que no existe en el sistema colombiano"''')

rep('''VACIAS = {"de", "la", "el", "en", "dominicana", "republica", "para", "y", "o", "a", "los", "las", "del"}''',
'''# Palabras vacías del emparejador de temas. Incluye el vocabulario genérico de CUALQUIER título
# tributario y el nombre del país: con dos de estas, cualquier novedad «ya está cubierta» por
# cualquier artículo, y la novedad —que era lo que había que escribir— se entierra.
VACIAS = {
    "de", "la", "el", "en", "para", "y", "o", "a", "los", "las", "del", "con", "por", "sobre",
    "entre", "desde", "hasta", "que", "como", "sus", "una", "un",
    "colombia", "colombiana", "colombiano", "general", "nacional", "nuevo", "nueva", "nuevos",
    "cambios", "cambio", "guia", "impuesto", "impuestos", "tributario", "tributaria", "ley",
    "decreto", "resolucion", "circular", "concepto", "dian", "norma", "normativa", "actualizacion",
    "actualiza", "vigente", "plazo", "fecha", "obligacion", "obligaciones", "contribuyente",
    "contribuyentes", "declaracion", "presentacion", "presentar", "pago", "pagar", "2026", "2025",
}''')

rep('''                razones.append(f"usa nomenclatura de otro país, no de el SAT: {', '.join(terminos)}")''',
'''                razones.append(f"usa nomenclatura de otro país, no de la DIAN: {', '.join(terminos)}")''')

rep('''        # El peso mide la autoridad de la fuente: una consulta pública de SAT pesa 10 y
        # una condonación de el IMSS pesa 9. Pero para el dueño de una empresa no valen igual:''',
'''        # El peso mide la autoridad de la fuente: una resolución de la DIAN pesa 10 y
        # un concepto del CTCP pesa 6. Pero para el dueño de una empresa no valen igual:''')

rep('''        # señal: nomenclatura de OTRO país en un artículo dominicano → ACTUALIZAR''',
'''        # señal: nomenclatura de OTRO país en un artículo colombiano → ACTUALIZAR''')

open(P, "w", encoding="utf-8", newline="").write(s)
print("aplicados:", "sí" if s != orig else "NO", "| fallos:", fallos)

import py_compile
py_compile.compile(P, doraise=True)
print("compila")
