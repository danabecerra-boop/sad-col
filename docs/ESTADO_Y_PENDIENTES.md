# SAD Colombia · Estado del proyecto y pendientes

Actualizado: **21 de noviembre de 2026** · Owner: Dana Becerra (Content Manager)

---

## ✅ Lo que está hecho y verificado con ejecución real

| Pieza | Cómo se comprobó |
|---|---|
| **Destino medido** | 1.060 posts, 5 categorías con IDs, cadencia 40-50 piezas/mes, extensión p25 3.030 · mediana 4.121 · p75 4.760 palabras, 18 H2, 12 módulos HTML, **tuteo** (1 marca de usted en 120 piezas) → `data/perfil.json` |
| **Formato medido en el crudo** | H2 con la **forma corta** del delimitador (1.774 casos vs 0 con `level:2`); cierre `p.tip-entrada` con «Tip Alegra» (91 %); bloque «Fuentes oficiales y normativas» (99 %); «Artículos relacionados» solo en 27 % → se exige como recomendación, no como crítico |
| **Extracto / sumario** | 141-154 caracteres (mediana 146), muy distinto de los 250-450 de los otros portales: el QA exige 120-175 y así el verificador no inventa discrepancias |
| **Credencial de WordPress** | Application Password de `danabecerra` (administrator) sobre `siemprealdia.co/colombia`; `wp_publish.py --check` en verde con todas las capabilities |
| **QA calibrado en las dos direcciones** | `scripts/test_qa.py`: artículo de control **VERDE** (3.306 palabras, 17 H2, 15 módulos) y **20 rupturas ROJO por su motivo** → 21/21 |
| **Verificador de hechos corregido** | `respaldo()` comparaba por subcadena: «47 %» se respaldaba dentro de un «24,7 %» ajeno. Ahora exige límite de cifra. Probado: 19 %, $1.750.905, $52.374, 35 % y 42 horas pasan; 47 % y $9.999.999 se bloquean |
| **Archivo normativo** | 183 hechos con fuente y fecha (157 CONFIRMADO, 18 MATIZADO, 5 NO VERIFICABLE), levantados por dominio con cita literal en `~/sad-col-work/investigacion/*_facts_col.json`. UVT 2026 ($52.374) y salario mínimo 2026 ($1.750.905) verificados contra la resolución y el decreto, no solo contra el corpus delegado |
| **Planificador sobre el sitio real** | `decidir.py` contra 1.060 URLs + Search Console: **395 tareas** (327 actualizar, 68 redirigir), cero señales falsas de nomenclatura extranjera, digest del día con 8 tareas |
| **Fuentes oficiales** | 15 URLs verificadas con HTTP real y su condición anotada (RSS o no); Secretaría del Senado y SUIN-Juriscol no responden desde esta red y quedan registradas |
| **Landings de producto** | 5 responden 200 (`/colombia/`, contabilidad, facturación electrónica, nómina, POS); 2 dan 404 (software-contable, plan-contable) y el QA las bloquea |
| **Purga de la semántica heredada** | `decidir.py` traía detectores de formularios dominicanos y tasas de Costa Rica, y un `RE_CARGAS` que marcaba SRL/SFS/AFP; reescrito para Colombia. `auditar.py`, `imagen.py`, `ingesta.py`, `paretos.py` y `pipeline.py` también |
| **Pieza real de punta a punta** | Borrador **16038** publicado como `draft`: 4.747 palabras, 19 H2, 15 módulos, imagen destacada **16040**, Rank Math (14 campos + BlogPosting/FAQPage), extracto = sumario y `verificar.py` sin una sola discrepancia. Las 12 URLs del artículo devuelven 200 y la aritmética de los 21 cálculos se recomprobó a mano. La URL viva 6450 **no se tocó**. |
| **Aviso al canal** | Webhook de SAD MEX/DOM configurado y probado con el aviso real del borrador 16038: **HTTP 200**. |
| **Secretos** | 70 archivos versionados, `.env` fuera del repo y el escáner de secretos en verde |

---

## 🔴 Lo que falta para que corra solo

1. ~~Webhook de Google Chat~~ **resuelto**: es el mismo espacio que SAD MEX y SAD DOM. Configurado y
   probado con un envío real (HTTP 200).
2. **Radar normativo**: este bundle no vigila normas. Hay que dar de alta `CO` en el agente de
   monitoreo multi-país (skill `radar-normativo-agente`) para que deje tareas en `data/inbox/`.
3. **Despliegue**: repo privado + `deploy/instalar_jobs.sh` en el servidor (ver `docs/COOLIFY.md`).
   Los horarios están desfasados de los de México para no pelear por el gateway.
4. **Purga de caché**: el sitio usa Varnish; tras publicar hay que purgar o la página sigue mostrando
   la versión anterior. `scripts/purgar_cache.py` necesita credenciales de Cloudways en el `.env`.

---

## Decisiones tomadas

- **El cierre es «Tip Alegra», no la entradilla.** En México `tip-entrada` marca la apertura; en
  Colombia marca el cierre. Heredar esa comprobación habría puesto ROJO a todo el archivo.
- **«Artículos relacionados» no es crítico.** Solo el 27 % del archivo lo tiene; exigirlo bloquearía
  la mayoría de las piezas correctas.
- **El largo se calibra al portal**: 3.000-4.800 palabras, no las 2.900-4.100 de México.
- **Cifras 🟨 no se publican sin su condición**, y las ⛔ van a la sección de prohibiciones del
  archivo normativo, nunca al cuerpo del artículo.
- **Las dos identidades del salario mínimo 2026 se declaran**: el Decreto 1469 de 2025 fue suspendido
  y volvió a regir el 09-07-2026 con el mismo valor. Escribir «fue suspendido» sin más es error.
