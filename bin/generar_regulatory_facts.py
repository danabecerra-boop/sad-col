#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Construye data/regulatory-facts.md de SAD Colombia desde el corpus de investigación delegada.

Reglas que aplica:
  · CONFIRMADO   -> ✅  (publicable tal cual)
  · MATIZADO     -> 🟨  (se puede nombrar la figura; la cifra exige la condición)
  · NO_VERIFICABLE -> ⛔ (va a la sección de prohibiciones, nunca como dato)
Cada línea lleva su fuente y la fecha de la norma: una cifra sin fecha de vigencia es una cifra que
caduca sin avisar.
"""
import json, os, textwrap

INV = os.path.join(os.path.expanduser("~"), "sad-col-work", "investigacion")
OUT = os.path.join(os.path.expanduser("~"), "sad-col", "data", "regulatory-facts.md")

DOMINIOS = [
    ("tributario_facts_col.json", "Tributario — renta, IVA, retenciones y régimen simple", [
        ("Cifras base del año", ["UVT"]),
        ("IVA", ["IVA"]),
        ("Impuesto de renta", ["Renta"]),
        ("Ganancia ocasional y patrimonio", ["Ganancia ocasional", "Impuesto al patrimonio",
                                             "Normalización", "INC", "comparación patrimonial"]),
        ("Régimen Simple de Tributación (RST)", ["RST"]),
        ("Retenciones en la fuente", ["Retención", "ReTEICA"]),
        ("Declaración de renta: quién está obligado", ["Declaración de renta"]),
    ]),
    ("laboral_facts_col.json", "Laboral y seguridad social", [
        ("Salario, auxilio y jornada", ["Salario", "Auxilio", "Jornada"]),
        ("Recargos y horas extra", ["Recargo", "Hora nocturna", "Límite de horas"]),
        ("Seguridad social y parafiscales", ["Salud", "Pensión", "Colpensiones", "Fondo de Solidaridad",
                                            "ARL", "Cajas", "ICBF", "Exoneración", "Carga patronal",
                                            "PILA", "independientes"]),
        ("Prestaciones sociales y licencias", ["Prima", "Cesantías", "Intereses", "Vacaciones", "Dotación",
                                               "Licencia"]),
    ]),
    ("societario_facts_col.json", "Societario, contable y formalización", [
        ("Sociedad por Acciones Simplificada (SAS)", ["SAS"]),
        ("Matrícula mercantil y registro", ["Matrícula", "Renovación", "Establecimientos", "RUES"]),
        ("Otras formas societarias", ["Formas societarias", "LTDA", "Sociedad anónima", "Sociedad colectiva",
                                      "Empresa unipersonal"]),
        ("Contabilidad y revisor fiscal", ["Contabilidad", "Revisor fiscal", "Jerarquía", "CTCP"]),
        ("Marco técnico NIIF", ["NIIF"]),
        ("Estados financieros", ["Estados financieros"]),
        ("Entidades sin ánimo de lucro", ["Entidades sin ánimo"]),
    ]),
    ("procedimiento_facts_col.json", "Procedimiento tributario, facturación y sanciones", [
        ("Facturación electrónica", ["Facturación"]),
        ("Nómina electrónica", ["Nómina electrónica"]),
        ("Información exógena", ["Información exógena"]),
        ("Sanciones", ["Sanciones"]),
        ("Devoluciones", ["Devoluciones"]),
        ("Régimen Simple: procedimiento", ["Régimen SIMPLE"]),
        ("RUT y no responsables de IVA", ["RUT", "No responsable"]),
        ("Plazos de la declaración de renta 2026", ["Declaración de renta 2026"]),
    ]),
]

MARCA = {"CONFIRMADO": "✅", "MATIZADO": "🟨", "NO_VERIFICABLE": "⛔"}

CABECERA = """# Archivo normativo — Colombia (SAD COL)

**Qué es este archivo.** La fuente de verdad de toda cifra que publique el portal. Si un dato no está
aquí, no se escribe: va a `datos_por_verificar` y la pieza no pasa la compuerta de hechos.

**Marcas**

| Marca | Significa | Publicable |
|---|---|---|
| ✅ | leído en fuente primaria oficial (acto, resolución, decreto, ley) | sí, tal cual |
| 🟨 | concordante sin primaria o dependiente de una condición | solo nombrando la figura o con la condición escrita |
| ⛔ | no verificable | nunca |

**Jerarquía.** Si este archivo y un acto oficial se contradicen, **manda el acto** y el archivo se
corrige. Si un organismo contradice su propio material auxiliar, manda la resolución o el decreto que
crea la regla. Una cifra prorrogada invalida la fecha original: se cita la prórroga.

**Corpus de trabajo.** Los hechos se levantaron por dominio y con cita literal en
`~/sad-col-work/investigacion/*_facts_col.json` (tributario, laboral, societario, procedimiento). Ese
corpus guarda la cita textual y la URL de cada dato, y es la evidencia para auditar cualquier cifra de
este archivo.

**Medido el:** 21 de noviembre de 2026. Cada línea lleva su norma y su fecha; una tabla de tasas sin
fecha de vigencia es una tabla que caduca.

---

## 0. Cifras base del año 2026

- **UVT 2026** — $52.374 (Resolución DIAN 000238 de 15-12-2025, art. 1). ✅
  <https://www.dian.gov.co/normatividad/Normatividad/Resoluci%C3%B3n%20000238%20de%2015-12-2025.pdf>
- **UVT 2025 (comparativo)** — $49.799 (Resolución DIAN 000193 de 2024). ✅
- **Salario mínimo 2026 (SMMLV)** — $1.750.905 mensuales, incremento del 23 % ($327.405) frente a
  2025 (Decreto 1469 de 29-12-2025). ✅
- **Estado judicial del salario mínimo 2026** — el Consejo de Estado suspendió provisionalmente el
  Decreto 1469 de 2025 (Auto del 12-02-2026) y el Gobierno expidió el **Decreto 0159 de 19-02-2026**
  con el mismo valor como transitorio; la suspensión fue levantada el **9 de julio de 2026** y el
  Decreto 1469 volvió a regir, con la demanda de nulidad aún sin sentencia de fondo. El valor **no
  cambió**: $1.750.905. Escribir «el salario mínimo fue suspendido» sin decir que volvió a regir es
  error factual. ✅ (Decreto 0159 de 2026 · comunicado Ministerio del Trabajo del 09-10-2026)
- **Auxilio de transporte 2026** — $249.095 mensuales para quienes devengan hasta **2 SMMLV**
  ($3.501.810 en 2026); Decreto 1470 de 2025. No es salario ni base de aportes a salud, pensión,
  ARL o parafiscales. ✅
- **Auxilio de transporte en prestaciones** — se incluye en la base de **prima de servicios** y de
  **cesantías e intereses**, y **no** en la de vacaciones ni en la de aportes. 🟨 (regla legal
  consolidada; verificar el acto —art. 7 de la Ley 1 de 1963— antes de publicar el cálculo)
- **Salario mínimo 2025 (comparativo)** — $1.423.500 (Decreto 1572 de 24-12-2024, derogado por el
  Decreto 1469 de 2025). ✅
- **Salario mínimo diario 2026** — $58.363,50 (mensual ÷ 30). ✅ (cálculo declarado)

---

## 1. Errores que este archivo prohíbe (leer antes de escribir)

Estas frases son **error crítico**, aunque el artículo esté bien escrito:

1. **«La tasa de seguridad social es del X %».** No existe una tasa única: salud, pensión, ARL, caja,
   SENA e ICBF son conceptos distintos, con bases y topes distintos. Siempre desglosado.
2. **Sumar la carga parafiscal en un solo porcentaje sin desglose.** El total solo se publica con su
   composición y con el supuesto de exoneración (o su ausencia).
3. **Presentar la exoneración como total.** El art. 114-1 del Estatuto Tributario (creado por el
   art. 108 de la Ley 1607 de 2012) exonera salud (8,5 %), SENA (2 %) e ICBF (3 %) por trabajadores
   que devenguen **menos de 10 SMMLV**; **no** exonera pensión, ARL ni caja de compensación.
4. **Citar la jornada de 2023 como vigente.** Desde el **15 de julio de 2026** la jornada máxima
   ordinaria es de **42 horas semanales**.
5. **Presentar el recargo nocturno como «en transición».** El 35 % rige desde 2003; lo que cambió es
   el **inicio de la hora nocturna (7:00 p.m.)** desde el **25-12-2025** y el recargo dominical y
   festivo (90 % desde el 01-07-2026), ambos por la **Ley 2466 de 2025**. Atribuir el cambio de hora a
   la Ley 2101 de 2021 —que solo redujo la jornada— es error factual.
6. **Usar «UVT» y «salario mínimo» como sinónimos**, o calcular topes en UVT con la UVT de otro año.
7. **Confundir IVA generado, descontable y a pagar.** Y llamar «costo» al IVA.
8. **Decir que la retención en la fuente «es un impuesto».** Es un pago anticipado que se descuenta en
   la declaración de renta.
9. **Presentar un proyecto de ley o una demanda en curso como norma vigente.** Se declara su etapa.
10. **Citar cifras de México, Perú, Chile, Argentina, España, República Dominicana o Costa Rica** (SAT,
    CFDI, IMSS, INFONAVIT, RESICO, UMA, SUNAT, SII, AFIP, AEAT, ITBIS, RNC, DGII, TSS, SFS, CCSS, RD$,
    colones, MXN) en un artículo colombiano.
11. **Publicar un dato en ⛔ o con 🟨 sin la condición.** Si la cifra no es ✅, se nombra la figura.
12. **Presentar el Régimen Simple como un régimen «sin impuestos».** Sustituye renta e ICA por una
    tarifa única por grupo de actividad, con anticipos bimestrales.
13. **Usar el tope conjunto de 5.040 UVT.** Desde el año gravable 2023 el art. 336 ET fija **1.340 UVT**
    (40 % de la renta líquida) como límite conjunto de deducciones y rentas exentas.
14. **Decir que la exógena vence en febrero.** Vence entre abril y junio, según el último dígito del
    NIT; y el calendario del año gravable 2026 no está publicado a noviembre de 2026.

---
"""


def cargar(nombre):
    ruta = os.path.join(INV, nombre)
    if not os.path.exists(ruta):
        return []
    d = json.load(open(ruta, encoding="utf-8"))
    return d if isinstance(d, list) else d.get("hechos", [])


def encaja(tema, claves):
    t = tema.lower()
    return any(k.lower() in t for k in claves)


def linea(h):
    dato = " ".join(str(h.get("dato", "")).split())
    fuente = h.get("fuente_url") or ""
    fecha = h.get("fecha_norma") or ""
    marca = MARCA.get(str(h.get("estado", "")).upper(), "🟨")
    extra = f" *(norma: {fecha})*" if fecha else ""
    return f"- **{h['tema']}** — {dato}{extra} {marca}\n  <{fuente}>"


def main():
    partes = [CABECERA]
    prohibidos = []
    for numero, (archivo, titulo, secciones) in enumerate(DOMINIOS, start=2):
        hechos = cargar(archivo)
        if not hechos:
            continue
        partes.append(f"\n## {numero}. {titulo}\n")
        usados = set()
        for nombre_sec, claves in secciones:
            sel = [h for i, h in enumerate(hechos)
                   if i not in usados and encaja(h["tema"], claves)
                   and str(h.get("estado")).upper() != "NO_VERIFICABLE"
                   and "desactualiz" not in str(h.get("tema", "")).lower()]
            if not sel:
                continue
            partes.append(f"\n### {numero}.{secciones.index((nombre_sec, claves)) + 1} {nombre_sec}\n")
            for h in sel:
                usados.add(hechos.index(h))
                partes.append(linea(h))
        resto = [h for i, h in enumerate(hechos) if i not in usados]
        if resto:
            partes.append(f"\n### {numero}.{len(secciones) + 1} Otros datos verificados\n")
            for h in resto:
                # Un dato que el propio corpus marca como superado no entra como cifra publicable:
                # si quedara en el archivo, el verificador respaldaría justo el error que corrige.
                if (str(h.get("estado")).upper() == "NO_VERIFICABLE"
                        or "desactualiz" in str(h.get("tema", "")).lower()):
                    prohibidos.append((titulo, h))
                else:
                    partes.append(linea(h))
        prohibidos += [(titulo, h) for h in hechos if str(h.get("estado")).upper() == "NO_VERIFICABLE"]

    partes.append("\n## 6. Prohibido publicar (⛔ no verificable)\n")
    if prohibidos:
        partes.append("Estos datos no se pudieron confirmar en fuente primaria al 21-11-2026. No se\n"
                      "escriben: si el artículo los necesita, la tarea se bloquea hasta verificarlos.\n")
        vistos = set()
        for titulo, h in prohibidos:
            clave = (h.get("tema"), str(h.get("dato"))[:80])
            if clave in vistos:
                continue
            vistos.add(clave)
            partes.append(f"- ⛔ **{h['tema']}** ({titulo}) — {h.get('dato')} · intento: "
                          f"<{h.get('fuente_url')}>")
    else:
        partes.append("- (ninguno)")

    texto = "\n".join(partes) + "\n"
    open(OUT, "w", encoding="utf-8", newline="").write(texto)
    print(f"escrito {OUT}: {len(texto):,} caracteres, {texto.count(chr(10)+'- ')} hechos")


if __name__ == "__main__":
    main()
