# QA legible de SAD Colombia (el que bloquea es `scripts/qa.py`)

Una pieza se publica si pasa las tres compuertas. Este archivo es el resumen para leer; el
veredicto real lo da el código, calibrado contra el archivo vivo (1.060 piezas).

## Estructura
- [ ] H1 en la metadata, **no** en el cuerpo (el tema pinta el título).
- [ ] 2 a 4 párrafos de introducción antes del primer H2, con la keyword.
- [ ] Respuestas rápidas: 3 a 5, cada una autónoma (AEO).
- [ ] Desarrollo en H2/H3 (12 a 26 H2; mediana 18).
- [ ] Al menos una tabla con `border-collapse` y cabecera oscura.
- [ ] Errores frecuentes con entradilla.
- [ ] Checklist de control cuando la intención lo pida.
- [ ] FAQ de 4 a 8 preguntas.
- [ ] Fuentes oficiales y normativas con autoridad, documento y enlace.
- [ ] Cierre `p.tip-entrada` con «Tip Alegra».
- [ ] Artículos relacionados (recomendado, no obligatorio).
- [ ] Recurso de conversión (existente con URL, o propuesta declarada).

## Voz y mercado
- [ ] Tuteo colombiano; cero usted, cero voseo.
- [ ] Cero términos de otro mercado (SAT, CFDI, IMSS, INFONAVIT, RESICO, UMA, DGII, ITBIS, RNC,
      TSS, SFS, CCSS, RD$, colones, MXN).
- [ ] Nomenclatura colombiana: DIAN, IVA, retención en la fuente, ReteIVA, ReteICA, UVT, RUT, NIT,
      PILA, NIIF, PUC, exógena, Régimen Simple, SAS, revisor fiscal.

## Datos
- [ ] Cada cifra en `data/regulatory-facts.md` (✅) o declarada en `calculos_realizados`.
- [ ] `datos_por_verificar` vacío.
- [ ] La seguridad social va **desglosada**: salud, pensión, ARL, caja, SENA e ICBF son conceptos
      distintos; nunca una «tasa única».
- [ ] La exoneración del art. 108 de la Ley 1607 de 2012 se declara con su requisito.
- [ ] Fechas y vigencias comprobadas; un proyecto de ley se declara como proyecto.

## Metadata
- [ ] SEO title 45–62 caracteres.
- [ ] Meta description 140–165 con la keyword exacta.
- [ ] Sumario (extracto) 130–165 caracteres con la keyword.
- [ ] Slug corto, coherente con la ruta y sin año.
- [ ] Categoría válida del portal (1 impuestos · 19 contabilidad · 20 finanzas · 31 derecho laboral ·
      33 estudiantes).
