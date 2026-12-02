# Archivo normativo — Colombia (SAD COL)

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
- **IPC octubre 2026** — variación anual **6,30 %**, mensual **0,20 %** y año corrido **5,94 %**
  (DANE, boletín técnico del 09-11-2026). ✅
  <https://www.dane.gov.co/files/operaciones/IPC/oct2026/bol-IPC-oct2026.pdf>
- **IPC septiembre 2026 (comparativo)** — 6,29 % anual. **IPC octubre 2025** — 5,51 % anual. ✅ (misma serie)
- **Ingreso mensual de un trabajador en el mínimo con auxilio (2026)** — $2.000.000
  ($1.750.905 + $249.095). ✅ (cálculo declarado)
- **Topes que se recalculan cada 1 de enero con el nuevo SMMLV** — auxilio de transporte hasta 2 SMMLV;
  exoneración del art. 114-1 E.T. por trabajadores que devenguen menos de 10 SMMLV; tope de pensión
  25 SMMLV; IBC mínimo de independientes 1 SMMLV; aporte adicional al Fondo de Solidaridad desde
  4 SMMLV. ✅
- **Fijación del salario mínimo: plazos** — la Comisión Permanente de Concertación decide a más tardar
  el **15 de diciembre** y, sin consenso, el Gobierno lo fija por decreto a más tardar el **30 de
  diciembre** (parágrafo del art. 8 de la Ley 278 de 1996, condicionalmente exequible por Sentencia
  C-815 de 1999). ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/ley_0278_1996.html>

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
15. **Presentar 182 horas (42 × 52 ÷ 12) como el divisor legal de la hora ordinaria.** Es el promedio
    anual de horas efectivas que usan algunas firmas de nómina; ningún acto lo fija. El divisor es el
    del **Concepto 16177 del 8-08-2023**: 42 ÷ 6 × 30 = **210 horas** ($1.750.905 ÷ 210 = $8.338 en
    2026). Si la pieza necesita el promedio anual, lo nombra como metodología alterna y advierte que no
    sirve para liquidar recargos; nunca lo llama «el divisor». Hoy lo afirman el post 15589 y el
    borrador `col-cola2-020`: hay que corregirlo.

---


## 2. Tributario — renta, IVA, retenciones y régimen simple


### 2.1 Cifras base del año

- **UVT 2026** — UVT vigente para el año 2026: $52.374 (Resolución DIAN 000238 de 2025, art. 1, que sustituye el art. 1.2.1 de la Resolución Única 000227 de 2025). *(norma: 2025-12-15)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0238_2025.htm>
- **UVT 2025** — UVT vigente para el año 2025: $49.799 (Resolución DIAN 000193 de 2024, art. 1). *(norma: 2024-12-04)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0193_2024.htm>
- **UVT 2026 — metodología** — El ajuste anual de la UVT se hace por la variación del IPC de ingresos medios certificada por el DANE; para 2026 el IPC de 'clase media' certificado fue 5,17%. *(norma: 2025-12-15)* 🟨
  <https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0238_2025.htm>

### 2.2 IVA

- **IVA — tarifa general** — Tarifa general del IVA: 19% (art. 468 ET, texto de la Ley 1819 de 2016). *(norma: 2016-12-29)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm#468>
- **IVA — tarifa diferencial 5%** — Bienes gravados a la tarifa del 5% (art. 468-1 ET): lista taxativa encabezada por café (09.01), trigo, centeno, avena, maíz y arroz para uso industrial, harinas, aceites en bruto, azúcar, chocolate de mesa, pastas con huevo, entre otros. *(norma: 2016-12-29)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm#468-1>
- **IVA — bienes excluidos** — Los bienes del art. 424 ET están excluidos: su venta o importación no causa IVA (canasta básica: 01.03 animales vivos de la especie porcina, 01.04 ovinos/caprinos, 01.05 aves vivas, etc.). *(norma: 2016-12-29)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm#424>
- **IVA — servicios excluidos** — Servicios excluidos del IVA (art. 476 ET): se exceptúan, entre otros, los servicios médicos, odontológicos, hospitalarios, clínicos y de laboratorio para la salud humana (num. 1) y los servicios de administración de fondos del Estado y seguridad social (num. 2). *(norma: 2019-12-27)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm#476>
- **IVA — exentos (libros)** — Libros y revistas de carácter científico y cultural están exentos de IVA; la redacción vigente es la del art. 16 de la Ley 2615 de 2026. *(norma: 2026-01-01)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm#478>
- **IVA — exentos con devolución** — Solo conservan la calidad de exentos con derecho a devolución bimestral los bienes que se exporten, los vendidos a sociedades de comercialización internacional y los servicios prestados en el país y utilizados exclusivamente en el exterior (art. 481 ET). *(norma: 2016-12-29)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm#481>
- **IVA — responsable vs no responsable** — No hay que inscribirse como responsable de IVA si se cumplen TODAS estas condiciones: ingresos brutos del año anterior o en curso inferiores a 3.500 UVT, un solo establecimiento, sin franquicia/concesión/regalía, no ser usuario aduanero, contratos individuales inferiores a 3.500 UVT y consignaciones no superiores a 3.500 UVT (art. 437 par. 3 ET, adicionado por el art. 4 de la Ley 2010 de 2019). *(norma: 2019-12-27)* 🟨
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm#437>
- **Retención — IVA (RETEIVA)** — Retención en la fuente de IVA: hasta el 50% del impuesto según determine el Gobierno y, a falta de tarifa especial por decreto, 15% (art. 437-1 ET). *(norma: 2019-12-27)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm#437-1>

### 2.3 Impuesto de renta

- **Renta — personas jurídicas** — Tarifa general del impuesto sobre la renta para sociedades nacionales y asimiladas, establecimientos permanentes y personas jurídicas extranjeras: 35% (art. 240 ET, modificado por el art. 10 de la Ley 2277 de 2022). *(norma: 2022-12-13)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm#240>
- **Renta — sobretasa financiera** — Sobretasa del 5% (tarifa total 40%) para instituciones financieras, aseguradoras y reaseguradoras, comisionistas de bolsa, comisionistas agropecuarias, bolsas de bienes y productos agropecuarios y proveedores de infraestructura del mercado de valores, por los periodos gravables 2023 a 2027, aplicable solo si la renta gravable del año es igual o superior a 120.000 UVT. *(norma: 2022-12-13)* 🟨
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm#240>
- **Renta — tabla art. 241 (personas naturales)** — Tabla del art. 241 ET en UVT: 0-1.090 = 0%; >1.090-1.700 = 19%; >1.700-4.100 = 28%; >4.100-8.670 = 33%; >8.670-18.970 = 35%; >18.970-31.000 = 37%; >31.000 en adelante = 39%. *(norma: 2019-12-27)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=159687>
- **Renta — dividendos personas naturales** — Los dividendos que no constituyen renta ni ganancia ocasional (num. 3 art. 49 ET) integran la base gravable y se gravan con la tabla del art. 241; los dividendos gravados (par. 2 art. 49) van a la tarifa del art. 240 (35%). La retención en la fuente es 0% hasta 1.090 UVT y 15% sobre el exceso. *(norma: 2022-12-13)* 🟨
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm#242>
- **Renta — dividendos a sociedades nacionales** — Dividendos no constitutivos de renta pagados a sociedades nacionales: retención en la fuente del 10%, trasladable e imputable al beneficiario final (art. 242-1 ET, inciso modificado por el art. 12 de la Ley 2277 de 2022). *(norma: 2022-12-13)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm#242-1>
- **Renta — renta exenta 25%** — La renta exenta del 25% de los pagos laborales está limitada a 790 UVT anuales; se calcula después de restar ingresos no constitutivos, deducciones y las demás rentas exentas (art. 206 num. 10 ET, modificado por el art. 2 de la Ley 2277 de 2022). *(norma: 2022-12-13)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm#206>
- **Renta — tope de deducciones y rentas exentas** — Las rentas exentas y deducciones especiales de la cédula general no pueden exceder el 40% del resultado previo ni, en todo caso, 1.340 UVT anuales (art. 336 num. 3 ET, modificado por el art. 7 de la Ley 2277 de 2022). *(norma: 2022-12-13)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm#336>
- **Renta — comparación patrimonial** — Existe la renta líquida por comparación patrimonial: si la renta gravable más rentas exentas y ganancia ocasional neta resulta inferior al aumento del patrimonio líquido, la diferencia se considera renta gravable salvo prueba de causas justificativas (art. 236 ET). *(norma: Decreto 2053 de 1974 (texto compilado del art. 236 ET))* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm#236>
- **Declaración de renta 2026 — topes de obligación** — No están obligados a declarar renta las personas naturales y sucesiones ilíquidas no responsables de IVA que hayan obtenido ingresos brutos inferiores a 1.400 UVT y cuyo patrimonio bruto al último día del año no exceda 4.500 UVT (art. 592 num. 1 ET). *(norma: 2002-12-27)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm#592>
- **Declaración de renta 2026 — topes adicionales** — Tampoco está obligado a declarar quien, además del art. 592, cumpla estos topes: consumos con tarjeta de crédito hasta 1.400 UVT, compras y consumos totales hasta 1.400 UVT y consignaciones, depósitos o inversiones financieras hasta 1.400 UVT (art. 594-3 ET). *(norma: 2016-12-29)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm#594-3>
- **Renta 2026 — donaciones por la emergencia** — Las donaciones o pagos en especie recibidos directamente por personas naturales afectadas por la emergencia, hasta 2.600 UVT acumuladas por beneficiario, se consideran ingreso no constitutivo de renta ni ganancia ocasional (parágrafo transitorio al art. 87-1 ET, adicionado por el art. 12 del Decreto Legislativo 1419 de 2026). *(norma: 2026-01-01)* 🟨
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm#87-1>

### 2.4 Ganancia ocasional y patrimonio

- **Ganancia ocasional — tarifa general** — Ganancia ocasional de personas naturales residentes y sucesiones ilíquidas de causantes residentes: 15% (art. 314 ET, modificado por el art. 33 de la Ley 2277 de 2022). *(norma: 2022-12-13)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm#314>
- **Ganancia ocasional — loterías** — Ganancias ocasionales provenientes de loterías, rifas, apuestas y similares: 20% (art. 317 ET). *(norma: Ley 75 de 1986 (texto compilado del art. 317 ET))* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm#317>
- **Impuesto al patrimonio — personas naturales** — Impuesto al patrimonio (Ley 2277 de 2022, arts. 35-38): se causa por poseer al 1 de enero de cada año un patrimonio líquido igual o superior a 72.000 UVT; tarifas 0% hasta 72.000 UVT, 0,5% (>72.000-122.000), 1,0% (>122.000-239.000) y 1,5% (>239.000, solo años 2023 a 2026). *(norma: 2022-12-13)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm#296-3>
- **Impuesto al patrimonio — personas jurídicas 2026** — Para la vigencia 2026 las personas jurídicas y sociedades de hecho declarantes de renta (y los establecimientos permanentes) son sujetos pasivos del impuesto al patrimonio si su patrimonio líquido al 1 de marzo de 2026 es igual o superior a 200.000 UVT; tarifa 0,50% general y 1,6% para financieras, aseguradoras, comisionistas de bolsa y agropecuarias, bolsas de bienes, proveedores de infraestructura del mercado de valores y extractoras de carbón (CIIU 0510/0520) y petróleo (CIIU 0610). *(norma: 2026-02-24)* 🟨
  <https://normograma.dian.gov.co/dian/compilacion/docs/decreto_0173_2026.htm>
- **Normalización tributaria 2026** — Impuesto complementario de normalización tributaria por el año gravable 2026: 19% sobre el costo fiscal de los activos omitidos y pasivos inexistentes poseídos a 1 de abril de 2026 (Decreto Legislativo 240 de 2026, arts. 7 a 14). *(norma: 2026-03-12)* 🟨
  <https://normograma.dian.gov.co/dian/compilacion/docs/decreto_0240_2026.htm>
- **INC — juegos de suerte y azar por internet 2026** — Para 2026 los juegos de suerte y azar operados exclusivamente por internet están gravados con el impuesto nacional al consumo a la tarifa del 16%, sobre los ingresos brutos del juego (GGR) (Decreto Legislativo 240 de 2026, arts. 1 y 2, que adicionan los arts. 512-1 num. 4 y 512-22 ET). *(norma: 2026-03-12)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/decreto_0240_2026.htm>

### 2.5 Régimen Simple de Tributación (RST)

- **RST — tope de ingresos** — Pueden optar por el Régimen Simple las personas naturales con empresa o jurídicas cuyos ingresos brutos del año anterior sean INFERIORES a 100.000 UVT (art. 905 num. 2 ET). *(norma: 2021-12-31)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm#905>
- **RST — tarifas grupo 1** — Tarifas SIMPLE grupo 1 (tiendas pequeñas, minimercados, micromercados y peluquería): 1,2% (0-6.000 UVT), 2,8% (6.000-15.000), 4,4% (15.000-30.000) y 5,6% (30.000-100.000). *(norma: 2022-12-13)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm#908>
- **RST — tarifas grupo 2** — Tarifas SIMPLE grupo 2 (comercio al por mayor y detal, servicios técnicos y mecánicos con predominio material, industriales, telecomunicaciones y demás no listadas): 1,6% (0-6.000 UVT), 2,0% (6.000-15.000), 3,5% (15.000-30.000) y 4,5% (30.000-100.000). *(norma: 2022-12-13)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm#908>
- **RST — tarifas servicios profesionales** — Tarifas SIMPLE para servicios profesionales, de consultoría y científicos con predominio intelectual: 5,9% (0-6.000 UVT), 7,3% (6.000-15.000), 12% (15.000-30.000) y 14,5% (30.000-100.000). *(norma: 2021-12-31)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm#908>
- **RST — inscripción** — La opción por el SIMPLE se ejerce actualizando el RUT hasta el último día hábil de febrero del año gravable; una vez ejercida se mantiene todo el año (art. 909 ET). *(norma: 2021-12-31)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm#909>
- **RST — quiénes no pueden optar** — No pueden optar por el SIMPLE, entre otros: personas jurídicas extranjeras y sus establecimientos permanentes; personas naturales sin residencia; quienes configuren contrato realidad laboral; filiales, subsidiarias, agencias o sucursales; sociedades accionistas de otras sociedades; entidades financieras; y quienes desarrollen microcrédito, factoring, asesoría financiera, generación/comercialización de energía, fabricación/importación/comercialización de automóviles, importación de combustibles o armas, o ingresos pasivos >= 20% (art. 906 ET). *(norma: 2019-12-27)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm#906>

### 2.6 Retenciones en la fuente

- **Retención — honorarios y comisiones** — Retención por honorarios y comisiones: 11% cuando el beneficiario es persona jurídica o asimilada; 10% cuando es persona natural, salvo que supere 3.300 UVT en el año o por un mismo agente, caso en el cual es 11% (art. 1.2.4.3.1 DUR 1625 de 2016). *(norma: 2016-10-11)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/decreto_1625_2016.htm#1.2.4.3.1>
- **Retención — servicios** — Retención por servicios: 4% para contribuyentes declarantes de renta (art. 1.2.4.4.14 DUR); 6% para personas naturales no obligadas a declarar (art. 392 ET). *(norma: 2016-10-11)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/decreto_1625_2016.htm#1.2.4.4.14>
- **Retención — compras y otros ingresos** — Retención por compras y otros ingresos no sujetos a tarifa especial: 2,5% (art. 1.2.4.9.2 DUR 1625 de 2016). *(norma: 2016-10-11)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/decreto_1625_2016.htm#1.2.4.9.2>
- **Retención — arrendamientos** — Arrendamiento de bienes inmuebles: 3,5%; arrendamiento de bienes muebles distintos de inmuebles: 4% (arts. 1.2.4.10.6 y 1.2.4.4.10 DUR 1625 de 2016). *(norma: 2016-10-11)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/decreto_1625_2016.htm#1.2.4.10.6>
- **Retención — salarios (art. 383)** — Tabla de retención en la fuente por rentas de trabajo en UVT: 0-95 = 0%; >95-150 = 19%; >150-360 = 28%; >360-640 = 33%; >640-945 = 35%; >945-2.300 = 37%; >2.300 en adelante = 39%. *(norma: 2019-12-27)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=159687>
- **Retención — rendimientos financieros** — Rendimientos financieros: la tarifa general se fija en 10% sobre el 70% del pago (equivalente al 7%), pero los rendimientos de títulos de renta fija quedaron al 4% (arts. 1.2.4.2.5 y 1.2.4.2.83 DUR 1625 de 2016). *(norma: 2013-11-01)* 🟨
  <https://normograma.dian.gov.co/dian/compilacion/docs/decreto_1625_2016.htm#1.2.4.2.83>

### 2.8 Otros datos verificados


## 3. Laboral y seguridad social


### 3.1 Salario, auxilio y jornada

- **Salario mínimo 2026 (SMMLV)** — $1.750.905 mensuales, vigente desde el 1 de enero de 2026. Incremento del 23% ($327.405) frente a 2025. *(norma: 2025-12-29)* ✅
  <https://dapre.presidencia.gov.co/normativa/normativa/DECRETO%201469%20DEL%2029%20DE%20DICIEMBRE%20DE%202025.pdf>
- **Salario mínimo 2026: decreto transitorio tras la suspensión judicial** — El Consejo de Estado suspendió provisionalmente el Decreto 1469 de 2025 (Auto del 12 de febrero de 2026) y ordenó expedir un decreto transitorio. El Decreto 0159 del 19 de febrero de 2026 fijó el mismo valor: $1.750.905, hasta que se dicte sentencia. *(norma: 2026-02-19)* ✅
  <https://dapre.presidencia.gov.co/normativa/normativa/DECRETO%20No.%200159%20DEL%2019%20DE%20FEBRERO%20DE%202026.pdf>
- **Salario mínimo 2025 (comparativo)** — $1.423.500 mensuales, fijado por el Decreto 1572 del 24 de diciembre de 2024 (hoy derogado por el Decreto 1469 de 2025). *(norma: 2024-12-24)* ✅
  <https://dapre.presidencia.gov.co/normativa/normativa/DECRETO%20No.%200159%20DEL%2019%20DE%20FEBRERO%20DE%202026.pdf>
- **Auxilio de transporte 2026** — $249.095 mensuales para quienes devengan hasta 2 SMMLV (es decir, hasta $3.501.810 en 2026). No es salario ni base de aportes. *(norma: 2025-12-29)* ✅
  <https://dapre.presidencia.gov.co/normativa/normativa/DECRETO%201470%20DEL%2029%20DE%20DICIEMBRE%20DE%202025.pdf>
- **Jornada laboral: 42 horas semanales desde el 15 de julio de 2026** — Desde el 15 de julio de 2026 la jornada máxima ordinaria es de 42 horas semanales. La gradualidad de la Ley 2101 de 2021 ya se completó: no falta ninguna etapa. *(norma: 2021-07-15)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/ley_2101_2021.html>
- **Jornada diaria y distribución** — Máximo 8 horas diarias y 42 semanales, distribuibles de 5 a 6 días, con día de descanso y sin afectar el salario. *(norma: 2025-06-25)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=260676>

### 3.2 Recargos y horas extra

- **Divisor de horas para valor de la hora, recargos y extras: 210 con jornada de 42 h** — El
  Ministerio del Trabajo fijó la metodología en el **Concepto 16177 del 8 de agosto de 2023**
  (radicado 08SI2023120300000016177): horas diarias = horas semanales ÷ 6; horas del mes = horas
  diarias × 30; valor de la hora = salario mensual ÷ horas del mes. Con 42 horas: 42 ÷ 6 = 7 y
  7 × 30 = **210 horas** (con 44 horas eran 220). Con el mínimo de 2026: $1.750.905 ÷ 210 =
  **$8.338**. La base es el salario ordinario, **sin auxilio de transporte**. *(norma: 2023-08-08)* 🟨
  · Identificación: Concepto 16177 del 08-08-2023, radicado 08SI2023120300000016177. · El dominio
  `mintrabajo.gov.co` no fue accesible el 27-11-2026 (la delegación de `www.` no responde y el apex
  agota el tiempo), así que no se pudo pegar la URL del concepto: se deja el radicado como
  identificación y la cifra queda 🟨, no ✅.
- **Prohibido: presentar 182 horas (42 × 52 ÷ 12) como divisor legal** — ver §1, error 15.
- **Recargo nocturno 2026** — 35% sobre el valor del trabajo diurno. No hay gradualidad pendiente: el 35% rige desde 2003 y en 2026 se mantiene. *(norma: 1990-12-28)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/codigo_sustantivo_trabajo_pr005.html>
- **Hora nocturna: inicio a las 7:00 p.m.** — El trabajo nocturno corre de 7:00 p.m. a 6:00 a.m. desde el 25 de diciembre de 2025 (seis meses después de la sanción de la Ley 2466 de 2025, del 25 de junio de 2025). *(norma: 2025-06-25)* 🟨
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=260676>
- **Recargo dominical y festivo 2026** — 90% sobre el salario ordinario por las horas laboradas, vigente desde el 1 de julio de 2026. *(norma: 2025-06-25)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=260676>
- **Recargo por trabajo extra diurno y extra nocturno** — Hora extra diurna: 25%. Hora extra nocturna: 75%. Son recargos exclusivos, no acumulables entre sí. *(norma: 1990-12-28)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/codigo_sustantivo_trabajo_pr005.html>
- **Límite de horas extra** — Máximo 2 horas extra diarias y 12 semanales. *(norma: 2025-06-25)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=260676>

### 3.3 Seguridad social y parafiscales

- **Salud: cotización total y desglose** — 12,5% del IBC: 8,5% a cargo del empleador y 4% a cargo del trabajador. 1,5 puntos se trasladan a la subcuenta de solidaridad. *(norma: 1993-12-23)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/ley_0100_1993_pr004.html>
- **Pensión: cotización total y reparto vigente** — 16% del IBC: 75% lo paga el empleador (= 12% del IBC) y 25% el trabajador (= 4% del IBC). *(norma: 2024-07-16)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=246356>
- **Umbral Colpensiones vs. fondo privado** — Con IBC superior a 2,3 SMMLV el afiliado debe escoger una administradora del componente complementario de ahorro individual; hasta 2,3 SMMLV cotiza solo en el pilar contributivo (Colpensiones). Base máxima: 25 SMMLV. *(norma: 2024-07-16)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=246356>
- **Fondo de Solidaridad Pensional: escalas de aporte adicional** — Aporte adicional sobre el IBC: 1,5% entre 4 y 7 SMMLV; 1,8% entre 7 y 11; 2,5% entre 11 y 19; 2,8% entre 19 y 20; 3,0% por encima de 20 SMMLV. *(norma: 2024-07-16)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=246356>
- **ARL: niveles de riesgo y tarifas** — Niveles I a V con valor inicial: I 0,522%; II 1,044%; III 2,436%; IV 4,350%; V 6,960% del IBC. Rangos: mínimo 0,348% y máximo 8,700%. *(norma: 1994-08-03)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=8803>
- **Cajas de compensación familiar y SENA** — Cajas de compensación: 4% de la nómina. SENA: 2% de la nómina. Ambos a cargo del empleador. *(norma: 1982-01-22)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=4827>
- **ICBF** — 3% de la nómina mensual de salarios, a cargo del empleador. *(norma: 1988-12-29)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=74814>
- **Exoneración de aportes (salud, SENA e ICBF)** — Están exonerados de salud (8,5%), SENA (2%) e ICBF (3%) por trabajadores que devenguen menos de 10 SMMLV. Aplica a sociedades y también a personas naturales empleadoras, salvo que empleen menos de dos trabajadores. NO exonera pensión (12%), ARL ni cajas (4%). *(norma: 2016-12-29)* 🟨
  <http://www.secretariasenado.gov.co/senado/basedoc/estatuto_tributario_pr004.html>
- **Cotización de independientes: IBC mínimo** — IBC mínimo del 40% del valor mensualizado del contrato o de los ingresos, sin IVA; nunca inferior a 1 SMMLV ni superior a 25 SMMLV. *(norma: 2024-07-16)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=246356>
- **PILA como mecanismo de pago** — La Planilla Integrada de Liquidación de Aportes (PILA) liquida, recauda y distribuye los aportes del sistema pensional; el pago de aportes se hace por esa vía. *(norma: 2024-07-16)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=246356>
- **Carga patronal total 2026, con desglose** — Sin exoneración: salud 8,5% + pensión 12% + cajas 4% + SENA 2% + ICBF 3% = 29,5%, más ARL (0,522%–8,7%) → entre 30,02% y 38,2%. Con exoneración: pensión 12% + cajas 4% = 16%, más ARL → entre 16,52% y 24,7%. Adicional del Fondo de Solidaridad (1,5%–3%) solo si el IBC llega a 4 SMMLV. *(norma: 2026-11-21)* 🟨
  <http://www.secretariasenado.gov.co/senado/basedoc/ley_0100_1993_pr004.html>

### 3.3-bis Fechas de pago de aportes (PILA)

- **Plazos de autoliquidación y pago de aportes** — El artículo 3.2.2.1 del Decreto 780 de 2016, modificado por el Decreto 923 de 2017, fija el pago a más tardar en un día hábil del mes siguiente según los dos últimos dígitos del NIT o documento: 2° día hábil 00 al 07; 3° 08 al 14; 4° 15 al 21; 5° 22 al 28; 6° 29 al 35; 7° 36 al 42; 8° 43 al 49; 9° 50 al 56; 10° 57 al 63; 11° 64 al 69; 12° 70 al 75; 13° 76 al 81; 14° 82 al 87; 15° 88 al 93; 16° 94 al 99. Aplica a salud, pensiones, riesgos laborales, SENA, ICBF y cajas de compensación. *(norma: Decreto 923 de 2017, que modifica el art. 3.2.2.1 del Decreto 780 de 2016)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=81954>
- **Entidades públicas pagadoras de pensiones** — Las entidades públicas del orden nacional pagadoras de pensiones con nómina superior a 900.000 pensionados pagan a más tardar el primer día hábil del mes, sin importar los dígitos del NIT (parágrafo del art. 3.2.2.1). *(norma: Decreto 923 de 2017)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=81954>
- **Planilla electrónica obligatoria por tramos** — 20 o más cotizantes desde el 6 de marzo de 2017; 10 a 19 desde el 1 de noviembre de 2017; 5 a 9 desde el 1 de marzo de 2018; 3 o 4 en municipios distintos de categoría 5 y 6 desde el 1 de junio de 2018. Hasta 2 cotizantes (y hasta 4 en municipios de categoría 5 y 6) pueden usar planilla asistida. *(norma: Decreto 923 de 2017, art. 3.2.3.9 del Decreto 780 de 2016)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=81954>
- **Interés moratorio por aportes** — Los aportes no consignados dentro del plazo generan interés moratorio a cargo del empleador igual al que rige para el impuesto sobre la renta y complementarios (art. 23 de la Ley 100 de 1993), es decir, a la tasa del art. 635 del Estatuto Tributario. *(norma: Ley 100 de 1993, art. 23)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=5248>
- **Sanciones de la UGPP por omisión o mora** — 5 % del valor dejado de liquidar y pagar por cada mes o fracción de mes de retardo, sin exceder el 100 % del aporte, si el aportante atiende el requerimiento; 10 % por mes o fracción, sin exceder el 200 %, si no lo atiende y la UGPP liquida oficialmente. Si la declaración se presenta antes del requerimiento no hay sanción. *(norma: art. 179 de la Ley 1607 de 2012, modificado por el art. 314 de la Ley 1819 de 2016)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/ley_1607_2012_pr004.html>
- **Sanciones de la UGPP por inexactitud** — 35 % de la diferencia entre el valor a pagar y el declarado si corrige dentro del plazo de respuesta al requerimiento; 60 % de esa diferencia si la UGPP la determina en liquidación oficial. *(norma: art. 179 de la Ley 1607 de 2012, modificado por el art. 314 de la Ley 1819 de 2016)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/ley_1819_2016_pr006.html>
- **Independientes: pago mes vencido** — El pago de cotizaciones de los trabajadores independientes se efectúa mes vencido, por periodos mensuales, por PILA y con los ingresos percibidos en el mes anterior. *(norma: Decreto 1273 de 2018, art. 2.2.1.1.7 del Decreto 780 de 2016)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=87624>
- **IBC del independiente con prestación de servicios personales** — Mínimo el 40 % del valor mensualizado de cada contrato, sin incluir el IVA; nunca inferior a 1 SMMLV ni superior a 25 SMMLV. Si el contrato dura menos de un mes se cotiza por los días correspondientes. *(norma: Decreto 1273 de 2018, art. 3.2.7.1 del Decreto 780 de 2016)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=87624>
- **Retención y giro por el contratante** — Los contratantes personas jurídicas, patrimonios autónomos y consorcios o uniones temporales con al menos una persona jurídica retienen y giran los aportes del contratista por PILA, en los plazos del art. 3.2.2.1 y con los dos últimos dígitos del NIT del contratante; si no retienen, responden por el giro y por los intereses de mora. *(norma: Decreto 1273 de 2018, arts. 3.2.7.2 y 3.2.7.4)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=87624>
- **Reglas de aproximación de la PILA** — El Decreto 1990 de 2016 sustituyó el art. 3.2.1.5 del Decreto 780 de 2016 y fijó las reglas de aproximación de los valores de la planilla, además de unificar los plazos de pago de las clases de aportantes. *(norma: Decreto 1990 de 2016)* ✅
  <https://www.minsalud.gov.co/sites/rid/Lists/BibliotecaDigital/RIDE/DE/DIJ/decreto-1990-de-2016.pdf>

### 3.4 Prestaciones sociales y licencias

- **Prima de servicios** — 30 días de salario por año, pagada en dos cuotas: máximo 30 de junio y a más tardar los primeros 20 días de diciembre. Proporcional al tiempo trabajado del semestre. *(norma: 2016-07-01)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/codigo_sustantivo_trabajo_pr010.html>
- **Cesantías** — Un mes de salario por cada año de servicio y proporcionalmente por fracción de año; se consigna al fondo antes del 15 de febrero del año siguiente. *(norma: 1950-06-16)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/codigo_sustantivo_trabajo_pr008.html>
- **Intereses sobre cesantías** — 12% anual sobre el valor causado de cesantías, o proporcional por fracción de año. *(norma: 1990-12-28)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=167426>
- **Vacaciones** — 15 días hábiles consecutivos de vacaciones remuneradas por cada año de servicio. *(norma: 1950-06-16)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/codigo_sustantivo_trabajo_pr006.html>
- **Dotación** — Un par de zapatos y un vestido de labor cada 4 meses, gratis, para trabajadores con remuneración hasta 2 SMMLV y más de 3 meses de servicio. Entregas: 30 de abril, 31 de agosto y 20 de diciembre. *(norma: 1984-01-31)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/codigo_sustantivo_trabajo_pr007.html>
- **Licencia de maternidad** — 18 semanas remuneradas; mínimo 1 semana antes del parto. Se amplía en 2 semanas por parto múltiple o hijo con discapacidad, y por la diferencia gestacional en partos prematuros. *(norma: 2021-07-29)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/codigo_sustantivo_trabajo_pr007.html>
- **Licencia de paternidad** — 2 semanas remuneradas. *(norma: 2021-07-29)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/codigo_sustantivo_trabajo_pr007.html>
- **Licencia parental compartida** — Los padres pueden distribuir entre sí las últimas 6 semanas de la licencia de maternidad; la madre conserva como mínimo e intransferibles las primeras 12 semanas después del parto. *(norma: 2021-07-29)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/ley_2114_2021.html>
- **Licencia por luto** — 5 días hábiles remunerados por fallecimiento del cónyuge o compañero(a) permanente o de familiar hasta segundo grado de consanguinidad, primero de afinidad y primero civil. *(norma: 2009-01-05)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/codigo_sustantivo_trabajo_pr001.html>
- **Licencia por grave calamidad doméstica** — Existe licencia remunerada por grave calamidad doméstica debidamente comprobada, pero la ley laboral no fija un número de días. *(norma: 2025-06-25)* 🟨
  <http://www.secretariasenado.gov.co/senado/basedoc/codigo_sustantivo_trabajo_pr001.html>

## 4. Societario, contable y formalización


### 4.1 Sociedad por Acciones Simplificada (SAS)

- **SAS: constitución y número de accionistas** — La SAS puede constituirse por una o varias personas naturales o jurídicas (desde un solo accionista, sin máximo legal) y los accionistas responden solo hasta el monto de sus aportes. *(norma: 2008-12-05)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/ley_1258_2008.html>
- **SAS: constitución por documento privado** — La SAS se crea por contrato o acto unilateral en documento privado, autenticado e inscrito en el registro mercantil de la cámara de comercio del domicilio principal; no exige escritura pública. *(norma: 2008-12-05)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/ley_1258_2008.html>
- **SAS: contenido obligatorio del documento de constitución** — El documento de constitución debe expresar, entre otros, el capital autorizado, suscrito y pagado, la clase, número y valor nominal de las acciones y la forma y términos de pago. *(norma: 2008-12-05)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/ley_1258_2008.html>
- **SAS: objeto social** — El objeto puede enunciarse de forma concreta o declararse abierto: si no se expresa nada, se entiende que la sociedad puede realizar cualquier actividad lícita. *(norma: 2008-12-05)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/ley_1258_2008.html>
- **SAS: plazo para pagar el capital suscrito** — Las condiciones y plazos de suscripción y pago del capital pueden pactarse libremente, pero el plazo para pagar las acciones no puede exceder de dos años. *(norma: 2008-12-05)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/ley_1258_2008.html>
- **SAS: órgano de administración** — La SAS no está obligada a tener junta directiva; si no se pacta, todas las funciones de administración y representación legal recaen en el representante legal designado por la asamblea. *(norma: 2008-12-05)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/ley_1258_2008.html>
- **SAS: cuándo sí se requiere escritura pública** — La constitución de la SAS solo requiere escritura pública cuando los activos aportados incluyan bienes cuya transferencia exija esa formalidad (por ejemplo, inmuebles). *(norma: 2008-12-05)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/ley_1258_2008.html>
- **SAS: naturaleza y régimen tributario** — La SAS es siempre sociedad de capitales y de naturaleza comercial, cualquiera sea su objeto; para efectos tributarios se rige por las reglas de la sociedad anónima. *(norma: 2008-12-05)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/ley_1258_2008.html>
- **SAS: causales de disolución** — En 2026 la SAS tiene seis causales legales de disolución: vencimiento del término, imposibilidad de desarrollar el objeto, inicio de liquidación judicial, causales estatutarias, voluntad de los accionistas y orden de autoridad competente. *(norma: 2008-12-05)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/ley_1258_2008.html>
- **SAS: responsabilidad por uso fraudulento** — Si la SAS se usa en fraude a la ley o en perjuicio de terceros, accionistas y administradores responden solidariamente por las obligaciones y los perjuicios causados. *(norma: 2008-12-05)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/ley_1258_2008.html>
- **SAS: prohibición de negociar valores en el mercado público** — Las acciones y demás valores que emita una SAS no pueden inscribirse en el Registro Nacional de Valores y Emisores ni negociarse en bolsa. *(norma: 2008-12-05)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/ley_1258_2008.html>
- **NIIF: Grupo 3 (microempresas)** — Al Grupo 3 pertenecen las personas naturales y jurídicas obligadas a llevar contabilidad, quienes sin estarlo quieran hacerla valer como prueba, y las microempresas, siempre que cumplan seis requisitos de exclusión (no tener subsidiarias ni asociadas, no consolidar, entre otros). *(norma: 2015-12-14)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=76745>

### 4.2 Matrícula mercantil y registro

- **Matrícula mercantil: obligación de inscribirse** — Todo comerciante está obligado a matricularse en el registro mercantil; la matrícula la llevan las cámaras de comercio. *(norma: 1971-03-27)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=41102>
- **Matrícula mercantil: cómo se liquida la tarifa** — Los derechos de matrícula y renovación se liquidan en unidades de valor básico (UVB) y en función de los activos ordinarios del comerciante, según la tabla del decreto único del sector comercio. *(norma: 2015-05-26)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=76608>
- **Renovación de la matrícula mercantil: plazo** — La matrícula mercantil se renueva cada año dentro de los tres primeros meses del año, es decir, el plazo vence el 31 de marzo. *(norma: 1971-03-27)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=41102>
- **Renovación: consecuencia de no renovar (sanción)** — Quien no renueva oportunamente queda sujeto a las sanciones del art. 37 del Código de Comercio, que impone la Superintendencia de Industria y Comercio; las cámaras remiten el listado de incumplidos. *(norma: 2014-07-11)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/ley_1727_2014.html>
- **Renovación: depuración del RUES y disolución** — Si una sociedad o persona jurídica no renueva la matrícula durante cinco años, queda disuelta y en estado de liquidación; las personas naturales y establecimientos con igual incumplimiento son cancelados del registro. *(norma: 2014-07-11)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/ley_1727_2014.html>
- **Establecimientos de comercio: inscripción en el registro** — La apertura de establecimientos de comercio y sucursales, y los actos que afecten su propiedad o administración, deben inscribirse en el registro mercantil. *(norma: 1971-03-27)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=41102>
- **Establecimientos de comercio: definición** — El establecimiento de comercio es un conjunto de bienes organizado por el empresario para realizar los fines de la empresa; una persona puede tener varios y uno puede pertenecer a varias personas. *(norma: 1971-03-27)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=41102>
- **RUES: origen legal** — El Registro Único Empresarial integra el registro mercantil y el registro único de proponentes, está a cargo de las cámaras de comercio y tiene validez general para todos los trámites y obligaciones. *(norma: 2000-07-10)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/ley_0590_2000.html>
- **RUES: depuración anual** — Las cámaras de comercio deben depurar anualmente la base de datos del RUES, con las consecuencias de disolución o cancelación para los registros no renovados en cinco años. *(norma: 2014-07-11)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/ley_1727_2014.html>

### 4.3 Otras formas societarias

- **Formas societarias: regla general de escritura pública** — Salvo la SAS, toda sociedad comercial se constituye por escritura pública. *(norma: 1971-03-27)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=41102>
- **LTDA: número máximo de socios** — La sociedad de responsabilidad limitada no puede tener más de 25 socios; si se supera el límite debe transformarse dentro de los dos meses siguientes. *(norma: 1971-03-27)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=41102>
- **LTDA: responsabilidad de los socios** — En la limitada los socios responden hasta el monto de sus aportes. *(norma: 1971-03-27)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=41102>
- **Sociedad anónima: número mínimo de accionistas** — La sociedad anónima no puede constituirse ni funcionar con menos de cinco accionistas. *(norma: 1971-03-27)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=41102>
- **Sociedad colectiva: responsabilidad de los socios** — En la sociedad colectiva todos los socios responden solidaria e ilimitadamente por las operaciones sociales, y cualquier pacto en contrario se tiene por no escrito. *(norma: 1971-03-27)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=41102>
- **Empresa unipersonal: naturaleza y constitución** — La empresa unipersonal permite a una persona natural o jurídica destinar parte de sus activos a una actividad mercantil; una vez inscrita en el registro mercantil forma persona jurídica y se crea por documento escrito. *(norma: 1995-12-20)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=6739>

### 4.4 Contabilidad y revisor fiscal

- **Contabilidad: obligación legal de llevarla** — La obligación de llevar contabilidad regular está en el Código de Comercio como deber de todo comerciante, no en el art. 19 de la Ley 222 de 1995. *(norma: 1971-03-27)* 🟨
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=41102>
- **Contabilidad: libros y forma de llevarla** — La contabilidad se lleva en idioma castellano, por partida doble y en libros registrados, de modo que dé una historia clara, completa y fidedigna de los negocios. *(norma: 1971-03-27)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=41102>
- **Contabilidad: soportes de los asientos** — Las operaciones se asientan en orden cronológico con referencia a los comprobantes de contabilidad que las respaldan. *(norma: 1971-03-27)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=41102>
- **Contabilidad: conservación de libros y papeles** — Los libros y papeles contables deben conservarse como mínimo diez años desde el cierre o el último asiento, y después pueden destruirse si se garantiza su reproducción exacta. *(norma: 1971-03-27)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=41102>
- **Revisor fiscal: quién está obligado a tenerlo** — Deben tener revisor fiscal las sociedades por acciones, las sucursales de compañías extranjeras y las sociedades donde la administración no corresponde a todos los socios cuando lo pida un número de socios excluidos que represente al menos el 20 % del capital. *(norma: 1971-03-27)* 🟨
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=41102>
- **Revisor fiscal: topes en SMMLV** — También es obligatorio el revisor fiscal en toda sociedad comercial cuyos activos brutos al 31 de diciembre del año anterior sean o excedan 5.000 SMMLV, o cuyos ingresos brutos del año anterior sean o excedan 3.000 SMMLV. *(norma: 1990-12-13)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=66148>
- **Revisor fiscal: debe ser contador público** — El revisor fiscal debe tener calidad de contador público, con tarjeta profesional. *(norma: 1990-12-13)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=66148>
- **CTCP: los conceptos no son obligatorios** — Los conceptos que las autoridades expiden como respuesta a consultas no son de obligatorio cumplimiento ni ejecución, salvo disposición legal en contrario; esa es la naturaleza de los conceptos del CTCP. *(norma: 2011-01-18)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/ley_1437_2011.html>
- **Jerarquía normativa contable: quién expide las normas** — Las normas de contabilidad, información financiera y aseguramiento las expiden conjuntamente los Ministerios de Hacienda y de Comercio, con fundamento en las propuestas del CTCP, que es el organismo de normalización técnica. *(norma: 2009-07-13)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/ley_1314_2009.html>

### 4.5 Marco técnico NIIF

- **NIIF: Grupo 1 (NIIF plenas)** — Al Grupo 1 pertenecen los emisores de valores, las entidades y negocios de interés público y las demás entidades con más de 200 trabajadores o activos totales superiores a 30.000 SMMLV que además cumplan uno de los parámetros de subordinación o comercio exterior. *(norma: 2015-12-14)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=76745>
- **NIIF: Grupo 2 (NIIF para las Pymes)** — El Grupo 2 es residual: lo conforman las entidades que no aplican el marco del Grupo 1 ni el del Grupo 3, y también las del Grupo 3 que opten voluntariamente por NIIF para las Pymes. *(norma: 2015-12-14)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=76745>
- **NIIF: Grupo 2, marco técnico aplicable** — Los preparadores del Grupo 2 aplican el marco del Anexo 2 del Decreto 2420 de 2015 para sus estados financieros individuales, separados, consolidados y combinados. *(norma: 2015-12-14)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=76745>
- **NIIF: cómo se determina hoy el tamaño de microempresa** — El criterio vigente para clasificar una microempresa es exclusivamente el nivel de ingresos por actividades ordinarias anuales medido en UVT según el sector: 23.563 UVT (manufacturero), 32.988 UVT (servicios) y 44.769 UVT (comercio). *(norma: 2015-05-26)* 🟨
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=76608>
- **NIIF: umbral de microempresa en UVT (sector manufacturero)** — En el sector manufacturero es microempresa la que tiene ingresos por actividades ordinarias anuales inferiores o iguales a 23.563 UVT. *(norma: 2015-05-26)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=76608>
- **NIIF: vigencia de los marcos técnicos** — El Decreto 2420 de 2015, que compila los marcos técnicos normativos, registra última actualización del 10 de marzo de 2026 (Decreto 0217 de 2026) y sigue siendo la norma vigente que compila los anexos NIIF. *(norma: 2015-12-14)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=76745>

### 4.6 Estados financieros

- **Estados financieros: periodicidad y corte** — Las sociedades deben cortar cuentas al 31 de diciembre y, por lo menos una vez al año, preparar y difundir estados financieros de propósito general debidamente certificados. *(norma: 1995-12-20)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/ley_0222_1995.html>
- **Estados financieros: certificación** — El representante legal y el contador público bajo cuya responsabilidad se prepararon los estados financieros deben certificarlos cuando se ponen a disposición de asociados o terceros. *(norma: 1995-12-20)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/ley_0222_1995.html>
- **Estados financieros: aprobación por la asamblea** — La asamblea debe reunirse ordinariamente al menos una vez al año, dentro de los tres meses siguientes al cierre del ejercicio, para considerar las cuentas y balances. *(norma: 1971-03-27)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=41102>
- **Estados financieros: depósito en la cámara de comercio** — Dentro del mes siguiente a la aprobación se deposita en la cámara de comercio del domicilio social copia de los estados financieros, sus notas y el dictamen, si lo hubiere. *(norma: 1995-12-20)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/ley_0222_1995.html>
- **Estados financieros: depósito en Supersociedades** — Si los estados financieros se depositan en la Superintendencia de Sociedades no hay que depositarlos también en la cámara de comercio. *(norma: 1995-12-20)* ✅
  <http://www.secretariasenado.gov.co/senado/basedoc/ley_0222_1995.html>
- **Estados financieros: quiénes reportan a Supersociedades** — Reportan los estados financieros de fin de ejercicio las sociedades comerciales, sucursales de sociedades extranjeras y empresas unipersonales vigiladas y controladas por la Superintendencia de Sociedades. *(norma: 2024 (cartilla Supersociedades))* ✅
  <https://www.supersociedades.gov.co/documents/80312/331022/Preguntas-Frecuentes-Informes-Empresariales.pdf>
- **Estados financieros: plazo 2026 ante Supersociedades** — El reporte de estados financieros de fin de ejercicio 2025 ante Supersociedades se escalona por los dos últimos dígitos del NIT: del 13 de abril al 11 de mayo de 2026; consolidados y combinados vencen el 29 de mayo de 2026. *(norma: 2026 (CURIF 2026))* ✅
  <https://www.supersociedades.gov.co/documents/80312/5719892/CURIF-2026.pdf>

### 4.7 Entidades sin ánimo de lucro

- **Entidades sin ánimo de lucro: registro** — Las personas jurídicas sin ánimo de lucro se inscriben en las cámaras de comercio con los mismos términos, tarifas y condiciones del registro mercantil de sociedades comerciales. *(norma: 2015-05-26)* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=76608>

### 4.8 Otros datos verificados

- **Facturación electrónica: obligatoriedad** — Quien es responsable de facturar debe hacerlo electrónicamente; la obligación de facturar nace del art. 615 del Estatuto Tributario y se desarrolla en el art. 1.6.1.4.1 del Decreto 1625 de 2016. *(norma: 2016-10-11)* ✅
  <https://micrositios.dian.gov.co/sistema-de-facturacion-electronica/debes-facturar-electronicamente>
- **Facturación electrónica: sistema gratuito de la DIAN** — La DIAN ofrece un servicio de software gratuito de facturación electrónica, con certificado de firma digital gratuito, para quienes deben o quieren facturar electrónicamente. *(norma: s.f. (página institucional DIAN))* ✅
  <https://micrositios.dian.gov.co/sistema-de-facturacion-electronica/facturacion-gratuita-dian>

## 5. Procedimiento tributario, facturación y sanciones


### 5.1 Facturación electrónica

- **Facturación electrónica · obligación** — El sistema de facturación comprende la factura de venta y los documentos equivalentes, más los documentos electrónicos que determine la DIAN; la factura electrónica de venta solo se entiende expedida cuando es validada por la DIAN y entregada al adquirente. *(norma: Ley 2155 de 2021 (art. 13), que modifica el art. 616-1 E.T.)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm>
- **Facturación electrónica · contingencia** — Si la DIAN no puede validar por razones tecnológicas propias, el obligado puede expedir y entregar la factura sin validación previa y debe transmitirla dentro de las 48 horas siguientes a que se solucione el inconveniente. *(norma: Ley 2155 de 2021 (art. 13), que modifica el art. 616-1 E.T.)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm>
- **Facturación electrónica · quién está obligado** — Están obligados a expedir factura electrónica de venta con validación previa los sujetos del art. 1.6.1.4.2 del DUR 1625 de 2016 y del art. 1.5.1.1.3.3 de la Resolución 227 de 2025 (en adelante, facturadores electrónicos). *(norma: Resolución DIAN 000227 de 23 de septiembre de 2025)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0227_2025.htm>
- **Facturación electrónica · plazo de expedición** — La factura (electrónica, de talonario o documento equivalente) debe expedirse por todas y cada una de las operaciones al momento de efectuarse la venta o prestación del servicio. *(norma: Resolución DIAN 000227 de 23 de septiembre de 2025)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0227_2025.htm>
- **Facturación electrónica · calendario permanente** — Quien constituya empresa o pase a ser responsable de IVA o de impuesto al consumo después de los calendarios 1 y 2 debe habilitarse y empezar a generar facturas electrónicas dentro de los dos meses siguientes al hecho. *(norma: Micrositio DIAN de Sistema de Facturación Electrónica (calendario vigente))* ✅
  <https://micrositios.dian.gov.co/sistema-de-facturacion-electronica/calendario>
- **Facturación electrónica · sistema gratuito DIAN** — La DIAN presta un servicio gratuito de facturación electrónica, sin límite de cantidad, montos, adquirentes, bienes o servicios, y también sirve para generar el documento soporte de nómina y el documento soporte de adquisiciones a no obligados. *(norma: Resolución DIAN 000227 de 23 de septiembre de 2025)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0227_2025.htm>
- **Facturación electrónica · documento soporte en adquisiciones a no obligados** — Deben generar y transmitir electrónicamente el documento soporte en adquisiciones a no obligados los adquirentes que sean facturadores electrónicos, contribuyentes de renta y responsables de IVA, cuando necesiten soportar costos, deducciones e impuestos descontables. *(norma: Resolución DIAN 000227 de 23 de septiembre de 2025)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0227_2025.htm>
- **Facturación electrónica · nota crédito** — La nota crédito es el mecanismo de anulación de la factura electrónica de venta; el número de la factura anulada no puede reutilizarse y debe quedar referenciado en la nota crédito. *(norma: Resolución DIAN 000227 de 23 de septiembre de 2025)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0227_2025.htm>
- **Facturación electrónica · no obligados a facturar** — No están obligados a expedir factura, entre otros, las personas naturales de los parágrafos 3 y 5 del art. 437 E.T. que sean no responsables de IVA y las personas naturales que solo vendan bienes excluidos o servicios no gravados con ingresos inferiores a 3.500 UVT. *(norma: Resolución DIAN 000227 de 23 de septiembre de 2025)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0227_2025.htm>
- **Facturación electrónica · sanciones asociadas** — La no transmisión en debida forma de los documentos del sistema de facturación se sanciona con el art. 651 E.T.; expedirlos sin requisitos, con el art. 652; y no expedirlos, con el art. 652-1. *(norma: Ley 2155 de 2021 (art. 13), que modifica el art. 616-1 E.T.)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm>

### 5.2 Nómina electrónica

- **Nómina electrónica · sujetos obligados** — Están obligados a generar y transmitir el documento soporte de pago de nómina electrónica los contribuyentes de renta que hagan pagos por relación laboral o legal y reglamentaria y pagos a pensionados a su cargo, cuando requieran soportar costos, deducciones e impuestos descontables. *(norma: Resolución DIAN 000227 de 23 de septiembre de 2025)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0227_2025.htm>
- **Nómina electrónica · plazo de transmisión** — El documento soporte de pago de nómina electrónica y sus notas de ajuste deben transmitirse dentro de los diez (10) primeros días del mes siguiente al del pago o abono en cuenta. *(norma: Resolución DIAN 000227 de 23 de septiembre de 2025)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0227_2025.htm>
- **Nómina electrónica · naturaleza del documento** — El documento soporte de pago de nómina electrónica es uno de los documentos electrónicos del sistema de facturación y se identifica con el CUNE. *(norma: Resolución DIAN 000227 de 23 de septiembre de 2025)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0227_2025.htm>

### 5.3 Información exógena

- **Información exógena · norma aplicable** — La información exógena de los años gravables 2024 y siguientes se rige por el Título 3 de la Resolución DIAN 000227 de 2025 (Resolución Única en Materia Tributaria, Aduanera y Cambiaria), que compiló los obligados y formatos. *(norma: Resolución DIAN 000227 de 23 de septiembre de 2025)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0227_2025.htm>
- **Información exógena · modificatoria 2025** — La Resolución DIAN 000233 de 30 de octubre de 2025 modifica y adiciona parcialmente la Resolución 000227 de 2025 en materia de reporte de información tributaria (nuevos sujetos, nuevas versiones de formato y formatos 2821, 2822, 2854 y 2856). *(norma: Resolución DIAN 000233 de 30 de octubre de 2025 (D.O. 53.290 de 31 de octubre de 2025))* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0233_2025.htm>
- **Información exógena · tope personas naturales** — Deben reportar las personas naturales con ingresos brutos superiores a 11.800 UVT en el año a reportar o en el anterior, cuando las rentas de capital y/o no laborales superen 2.400 UVT; para los del SIMPLE el tope es 11.800 UVT sin considerar el tipo de ingreso. *(norma: Resolución DIAN 000227 de 23 de septiembre de 2025)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0227_2025.htm>
- **Información exógena · tope personas jurídicas** — Deben reportar las personas jurídicas y asimiladas y demás entidades públicas y privadas con ingresos brutos superiores a 2.400 UVT en el año a reportar o en el inmediatamente anterior. *(norma: Resolución DIAN 000227 de 23 de septiembre de 2025)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0227_2025.htm>
- **Información exógena · enajenación de acciones** — El socio o accionista que no suministre la información a la sociedad debe reportar directamente cuando la enajenación individual o acumulada en el año sea igual o superior a 5.000 UVT. *(norma: Resolución DIAN 000227 de 23 de septiembre de 2025)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0227_2025.htm>
- **Información exógena · activos digitales** — Los proveedores de servicios de activos digitales con operaciones en el país e ingresos brutos superiores a 1.400 UVT son sujetos obligados a reportar las operaciones de conversión de sus usuarios (formato 2856). *(norma: Resolución DIAN 000233 de 30 de octubre de 2025 (adiciona el num. 21 al art. 1.3.1.1 de la Res. 227 de 2025))* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0227_2025.htm>
- **Información exógena · plazo general** — El plazo general de la exógena anual vence en abril (grandes contribuyentes) y entre mayo y junio (personas jurídicas y naturales), no en febrero del año siguiente. *(norma: Resolución DIAN 000227 de 23 de septiembre de 2025)* 🟨
  <https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0227_2025.htm>
- **Información exógena · prórroga del año gravable 2025** — Para la exógena del año gravable 2025 la DIAN prorrogó vencimientos en 2026: los grandes contribuyentes con NIT terminado en 1, 2 y 3 pasaron del calendario de abril a 14, 15 y 19 de mayo de 2026. *(norma: Resolución DIAN 000012 de 29 de abril de 2026)* ✅
  <https://www.dian.gov.co/impuestos/sociedades/ExogenaTributaria/CalendarioExogena/Paginas/vigencia-2025.aspx>
- **Información exógena · formato 1001** — El formato 1001 reporta pagos o abonos en cuenta y retenciones practicadas; su versión cambió a la 11 con efectos desde el año gravable 2026. *(norma: Resolución DIAN 000233 de 30 de octubre de 2025 (modifica el art. 1.3.5.2.1 para los años gravables 2026 y siguientes))* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0227_2025.htm>
- **Información exógena · formato 1007** — El formato 1007 reporta los ingresos recibidos en el año por los obligados de los numerales 4, 5 y 7 del art. 1.3.1.1. *(norma: Resolución DIAN 000227 de 23 de septiembre de 2025)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0227_2025.htm>
- **Información exógena · formato 1005** — El formato 1005 reporta el IVA descontable; desde el año gravable 2026 se eliminó la columna del IVA llevado como mayor valor del costo o gasto para evitar duplicidad con el 1001. *(norma: Resolución DIAN 000233 de 30 de octubre de 2025 (art. 6, para los años gravables 2026 y siguientes))* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0227_2025.htm>
- **Información exógena · formato 1647** — El formato 1647 reporta los ingresos recibidos para terceros residentes fiscales y sociedades domiciliadas en Colombia. *(norma: Resolución DIAN 000233 de 30 de octubre de 2025 (art. 9, para los años gravables 2026 y siguientes))* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0227_2025.htm>
- **Información exógena · formato 1010** — El formato 1010 (versión 9) reporta socios, accionistas, comuneros, cooperados y asociados con su porcentaje de participación. *(norma: Resolución DIAN 000227 de 23 de septiembre de 2025)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0227_2025.htm>
- **Información exógena · sanción por no enviar o enviar mal** — La sanción del art. 651 E.T. es una multa de hasta 7.500 UVT: 1 % de las sumas no suministradas, 0,7 % de las suministradas con error, 0,5 % de las extemporáneas, y 0,5 UVT por cada dato cuando no hay base; se reduce al 50 % si la omisión se subsana antes de que se notifique la sanción, y al 70 % si se subsana dentro de los dos meses siguientes a la notificación. *(norma: Ley 2277 de 2022 (art. 80), que modifica el art. 651 E.T.)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm>
- **Información exógena · UVT aplicable** — La UVT para 2026 es de $52.374, lo que fija todos los topes de la exógena del año gravable 2026. *(norma: Resolución DIAN 000238 de 15 de diciembre de 2025)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0227_2025.htm>
- **Información exógena · formato 1009** — El formato 1009 (versión 7) reporta los saldos de cuentas por pagar al 31 de diciembre y solo se exige cuando el saldo acumulado por acreedor es igual o superior a 12 UVT. *(norma: Resolución DIAN 000227 de 23 de septiembre de 2025)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0227_2025.htm>
- **Información exógena · formato 1008** — El formato 1008 (versión 7) reporta los saldos de cuentas por cobrar al 31 de diciembre y solo se exige cuando el saldo acumulado por deudor es igual o superior a 12 UVT. *(norma: Resolución DIAN 000227 de 23 de septiembre de 2025)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0227_2025.htm>

### 5.4 Sanciones

- **Sanciones · extemporaneidad** — La sanción por extemporaneidad es del 5 % del impuesto a cargo o retención por cada mes o fracción de mes de retardo, sin exceder el 100 %. *(norma: Estatuto Tributario, art. 641 (texto original; la base alterna en UVT viene de la Ley 1111 de 2006))* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm>
- **Sanciones · corrección de declaraciones** — Quien corrige después del vencimiento y antes del emplazamiento para corregir paga el 10 % del mayor valor a pagar o menor saldo a favor; si corrige después del emplazamiento o del auto de inspección y antes del requerimiento especial, el 20 %. *(norma: Ley 1819 de 2016 (art. 285), que modifica el art. 644 E.T.)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm>
- **Sanciones · inexactitud** — La sanción por inexactitud es del 100 % de la diferencia entre el saldo a pagar o a favor determinado oficialmente y el declarado; sube al 200 % si se omiten activos o se incluyen pasivos inexistentes y al 160 % en casos de abuso en materia tributaria. *(norma: Ley 1819 de 2016 (art. 288), que modifica el art. 648 E.T.)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm>
- **Sanciones · intereses moratorios** — El interés moratorio se liquida diariamente a la tasa equivalente a la tasa de usura vigente para crédito de consumo certificada por la Superintendencia Financiera, menos dos puntos; la DIAN publica la tasa en su página web. *(norma: Ley 1819 de 2016 (art. 279), que modifica el art. 635 E.T.)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm>
- **Sanciones · principio de favorabilidad y gradualidad** — Si la sanción la liquida el propio contribuyente, se reduce al 50 % cuando no cometió la misma conducta en los 2 años anteriores y no hay pliego de cargos ni requerimiento especial; al 75 % si no la cometió en el año anterior. *(norma: Ley 1819 de 2016 (art. 282), que modifica el art. 640 E.T.)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm>
- **Sanciones · límites a la proporcionalidad** — La proporcionalidad y la gradualidad del art. 640 no aplican, entre otras, a la sanción por no facturar (art. 652-1), a la del numeral 4 del art. 658-3 ni a las de los arts. 669, 671, 672 y 673. *(norma: Ley 1819 de 2016 (art. 282), parágrafo 3 del art. 640 E.T.)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm>

### 5.5 Devoluciones

- **Devoluciones · término para devolver** — La DIAN debe devolver los saldos a favor de renta e IVA dentro de los 50 días siguientes a la solicitud presentada en debida forma; el plazo es de 30 días para operadores económicos autorizados. *(norma: Ley 1430 de 2010 (art. 19), que modifica el art. 855 E.T.)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm>
- **Devoluciones · suspensión del término** — El término para devolver o compensar se puede suspender hasta por 90 días para que Fiscalización adelante la investigación, en los supuestos taxativos del art. 857-1. *(norma: Ley 223 de 1995 (art. 142), que modifica el art. 857-1 E.T.)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm>
- **Devoluciones · silencio administrativo positivo** — El silencio administrativo positivo no está consagrado en el E.T. como regla general de la devolución; el que existe en el procedimiento de devoluciones es el del recurso contra la resolución que impone la sanción por devolución improcedente, cuando se presentó con garantía. *(norma: Ley 1819 de 2016 (art. 293), parágrafo 1 del art. 670 E.T.)* 🟨
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm>
- **Devoluciones · derecho a solicitar** — Los contribuyentes o responsables que liquiden saldos a favor en sus declaraciones pueden solicitar su devolución. *(norma: Ley 223 de 1995 (art. 49), que modifica el art. 850 E.T.)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm>

### 5.6 Régimen Simple: procedimiento

- **Régimen SIMPLE · anticipo bimestral** — Los contribuyentes del SIMPLE están obligados a pagar un anticipo bimestral a través de los recibos electrónicos del régimen, que debe incluir la información de ingresos por cada municipio o distrito. *(norma: Ley 2277 de 2022 (art. 44), parágrafo 4 del art. 908 E.T.)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm>
- **Régimen SIMPLE · declaración anual** — El SIMPLE exige una declaración anual consolidada, sin perjuicio del anticipo bimestral, que es obligatorio aun sin saldo a pagar; el anticipo se descuenta del valor a pagar en la declaración anual. *(norma: Ley 2010 de 2019 (art. 74), que modifica el art. 910 E.T.)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm>
- **Régimen SIMPLE · plazo de la declaración anual** — La declaración anual consolidada del SIMPLE vence en abril, del décimo primer al décimo quinto día hábil según los dos últimos dígitos del NIT. *(norma: Decreto 1625 de 2016, art. 1.6.1.13.2.50 (modificado por el Decreto 2229 de 2023))* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=83233>

### 5.7 RUT y no responsables de IVA

- **RUT · naturaleza y actualización** — El RUT es el mecanismo único de identificación y clasificación; la inscripción debe hacerse antes del inicio de la actividad y la actualización puede hacerse por medios electrónicos. *(norma: Decreto Ley 2106 de 2019 (art. 44), parágrafo 3 del art. 555-2 E.T.)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm>
- **RUT · sanción por no actualizar** — No actualizar el RUT dentro del mes siguiente al hecho que genera la actualización cuesta 1 UVT por cada día de retraso; si la desactualización es de dirección o actividad económica, 2 UVT por día. *(norma: Ley 1111 de 2006 (art. 49), numeral 3 del art. 658-3 E.T.)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm>
- **No responsable de IVA · condiciones** — Para ser no responsable de IVA la persona natural debe cumplir TODAS estas condiciones: ingresos brutos inferiores a 3.500 UVT, un solo establecimiento, sin franquicia o regalía, no ser usuario aduanero, sin contratos individuales de 3.500 UVT o más y consignaciones o inversiones que no superen 3.500 UVT. *(norma: Ley 2010 de 2019 (art. 4), parágrafo 3 del art. 437 E.T.)* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm>

### 5.8 Plazos de la declaración de renta 2026

- **Declaración de renta 2026 · grandes contribuyentes** — La declaración de renta de los grandes contribuyentes vence en abril (del séptimo al décimo sexto día hábil según el último dígito del NIT) y se paga en tres cuotas: febrero, abril y junio. *(norma: Decreto 1625 de 2016, art. 1.6.1.13.2.11 (modificado por el Decreto 2229 de 2023))* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=83233>
- **Declaración de renta 2026 · personas jurídicas** — Las personas jurídicas distintas de los grandes contribuyentes declaran y pagan la primera cuota en mayo (del séptimo al décimo sexto día hábil según el último dígito del NIT) y la segunda cuota en julio. *(norma: Decreto 1625 de 2016, art. 1.6.1.13.2.12 (modificado por el Decreto 2229 de 2023))* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=83233>
- **Declaración de renta 2026 · personas naturales** — Las personas naturales y las sucesiones ilíquidas declaran y pagan en una sola cuota entre agosto y octubre, según los dos últimos dígitos del NIT. *(norma: Decreto 1625 de 2016, art. 1.6.1.13.2.15 (modificado por el Decreto 2229 de 2023))* ✅
  <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=83233>
- **Declaración de renta 2026 · formularios** — El formulario 110 se usa para personas jurídicas y asimiladas, personas naturales no residentes y sucesiones ilíquidas de causantes no residentes; el 210, para personas naturales y asimiladas residentes y sucesiones ilíquidas de causantes residentes. *(norma: Resolución DIAN 000044 de 14 de marzo de 2024 (compilada como art. 1.2.2.12 de la Res. 227 de 2025))* ✅
  <https://normograma.dian.gov.co/dian/compilacion/docs/resolucion_dian_0227_2025.htm>

### 5.9 Otros datos verificados


## 6. Prohibido publicar (⛔ no verificable)

Estos datos no se pudieron confirmar en fuente primaria al 21-11-2026. No se
escriben: si el artículo los necesita, la tarea se bloquea hasta verificarlos.

- ⛔ **Renta — tope de 5.040 UVT (dato desactualizado)** (Tributario — renta, IVA, retenciones y régimen simple) — El límite conjunto de deducciones y rentas exentas ya NO es de 5.040 UVT: desde el año gravable 2023 el art. 336 ET fija 1.340 UVT (40%). · intento: <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm#336>
- ⛔ **ReTEICA (retención de ICA)** (Tributario — renta, IVA, retenciones y régimen simple) — No se pudo verificar tarifa de ReTEICA para Bogotá ni Medellín en fuente oficial del listado permitido. · intento: <>
- ⛔ **SAS: obligación de revisor fiscal** (Societario, contable y formalización) — No se pudo verificar si una SAS está obligada a tener revisor fiscal por el solo hecho de ser 'sociedad por acciones' (art. 203 del Código de Comercio) o solo cuando supera los topes de la Ley 43 de 1990. · intento: <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=41102>
- ⛔ **Matrícula mercantil: monto exacto de la tarifa 2026** (Societario, contable y formalización) — No fue posible verificar el valor en pesos ni los rangos exactos de la tabla tarifaria vigente para 2026. · intento: <https://www.funcionpublica.gov.co/eva/gestornormativo/norma.php?i=76608>
- ⛔ **Información exógena · calendario del año gravable 2026** (Procedimiento tributario, facturación y sanciones) — A noviembre de 2026 la DIAN no ha publicado un calendario propio de exógena para el año gravable 2026 (que se reporta en 2027); la página de Calendario Exógena solo ofrece pestañas hasta 'Vigencia 2025'. · intento: <https://www.dian.gov.co/impuestos/sociedades/ExogenaTributaria/CalendarioExogena/Paginas/default.aspx>
- ⛔ **Régimen SIMPLE · agrupación de pagos** (Procedimiento tributario, facturación y sanciones) — No se encontró en el Estatuto Tributario ni en el DUR 1625 de 2016 una figura de 'agrupación de pagos' del SIMPLE distinta de la obligación de reportar en el recibo electrónico bimestral los ingresos por cada municipio o distrito. · intento: <https://normograma.dian.gov.co/dian/compilacion/docs/estatuto_tributario.htm>
- ⛔ **Cronograma intermedio de la concertación del salario mínimo 2027** (Laboral y seguridad social) — Las fechas de trámite distintas de los dos plazos legales (26-11, 27-11, 07-12, 09-12, 10-12, 11 y 14-12, 21 a 23-12, 24-12 y 28-12) provienen de la nota de prensa del Ministerio del Trabajo del 18-11-2026, que no se pudo abrir al 27-11-2026: `www.mintrabajo.gov.co` tiene la delegación rota (sus servidores de nombres no responden) y el apex agota el tiempo; no hay copia en Wayback y el navegador del entorno no arranca. Las ocho coberturas de prensa consultadas coinciden entre sí, pero prensa no es fuente primaria. **Solo son publicables los plazos del art. 8 de la Ley 278 de 1996 (15 y 30 de diciembre)**, que sí están leídos en el acto. · intento: <https://mintrabajo.gov.co/web/guest/aprobado-cronograma-para-la-concertaci%C3%B3n-del-salario-m%C3%ADnimo-de-2027-en-colombia>

---

## Actualizaciones verificadas — 01-12-2026

- 🟨 **Ley de Rescate Económico (Proyecto de Ley 477 de 2026 Cámara):** la ponencia **no se radicó**
  el 29 de octubre como se informó al inicio; fue **aplazada por falta de acuerdos** y las comisiones
  económicas quedaron citadas para el **2 de diciembre de 2026**. Según el ponente faltan cerca de
  **$15 billones** de recaudo por acordar. Sigue **sin ser ley**: ninguna tarifa del proyecto se aplica
  hasta su aprobación y promulgación. Fuentes: Cámara de Representantes (citación de comisiones) y
  prensa del 01-12-2026 (El Tiempo, La FM, Infobae).
