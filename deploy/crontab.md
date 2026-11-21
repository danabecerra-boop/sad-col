# SAD Colombia · Programación de los jobs

Los horarios se interpretan en la **zona horaria del host** que corre Hermes, no en la de Colombia.
En el VPS la zona es **America/Santo_Domingo (UTC−4 fijo)**, así que `04:57` del job son las
**03:57** en Bogotá. Después de migrar de host hay que revisar `hermes cron list`: los horarios se
desplazan con la zona.

Registro: **una sola vez**, con el usuario que corre Hermes (`deploy/instalar_jobs.sh`, que resuelve
la ruta del proyecto sola y es idempotente).

Los jobs de Colombia están **desfasados de los de México** (que corren a las 04:20/04:45/04:55) para
que dos productores no peleen por el gateway del modelo a la misma hora.

---

## El principio: qué decide cada corrida

Cada job tiene **una** responsabilidad, y el paso de información entre ellos son **archivos**, no
memoria del agente:

```
inbox (monitor multi-país) ──▶ ingesta ──▶ data/tareas_entrantes.json
                                              │
                     paretos del equipo ──▶ decidir.py ──▶ data/plan_editorial.json
                                                                    │
                                                                    ▼
                     productor ──▶ cerrar ──▶ qa.py ──▶ hechos.py ──▶ WP (draft o publish)
                                                                    │
                                                                    ▼
                                                          aviso al canal
```

Un job que no encuentra trabajo **no inventa trabajo**: termina y lo dice.

---

## Horarios (L-V salvo donde se indique)

| Hora (host) | Job | Qué hace | Modelo |
|---|---|---|---|
| 04:22 | `sad-col-ingesta` | valida `data/inbox/*.json` y arma la cola entrante | no |
| 04:47 | `sad-col-plan` | paretos + GSC + gaps → `data/plan_editorial.json` + digest del día | sí |
| 04:57 y 13:05 | `sad-col-producir` | escribe **una** pieza por corrida y la pasa por las compuertas | sí |
| 07:32 y 07:56 | `sad-col-diario` | garantía: hay una pieza publicada antes de las 08:00 | no |
| 08:10 y 16:10 | `sad-col-vigia` | avisa si el pipeline falló o corrió sin dejar nada | no |
| viernes 15:00 | `sad-col-fuentes` | convierte afirmaciones sin respaldo en fuentes primarias | sí |
| viernes 10:15 | `sad-col-auditor` | audita credibilidad de lo publicado | sí |
| lunes 08:30 | `sad-col-reporte` | reporte semanal al canal | sí |

---

## 1. `sad-col-ingesta` — 04:22, sin modelo

Lee `data/inbox/*.json` del agente de monitoreo multi-país, valida (`pais` tiene que ser `CO`, con
`url_fuente` obligatoria), deduplica por `(norma, slug, título)` y deja la cola en
`data/tareas_entrantes.json`. Las tareas entrantes van a **Cola 0** del plan.

Sin inbox, el job no hace nada y el planificador trabaja con actualizaciones y gaps.

## 2. `sad-col-plan` — 04:47

1. Si hay un `.xlsx` nuevo en `data/paretos/`, `scripts/paretos.py` lo traduce a
   `data/plan_paretos.json`. Es **instrucción del equipo de SEO** y manda: entra como Cola 0.
2. `scripts/decidir.py` fusiona paretos + declives reales de Search Console + gaps → plan del día.
3. Prioriza por impacto: Cola 0; luego gaps por volumen×(1/dificultad); y la Cola 2 por
   **impresiones recuperables** (`gsc.py --paginas`), no por tráfico pasado.
4. Anti-canibalización contra las 1.060 URLs vivas antes de proponer un artículo nuevo.

**Cadencia:** dos piezas por día hábil como techo, una por turno. Un día sin novedad se cubre con
paretos.

## 3. `sad-col-producir` — 04:57 y 13:05

El único job que escribe en el blog. **Una pieza por corrida.**

La corrida de la mañana es la que garantiza la cadencia; la de la tarde es opcional y solo produce
si hay una razón (novedad con plazo, caída de métricas, algo que pierde valor al envejecer).

El estado final lo decide `pipeline.py`, nunca el prompt: deja la pieza **publicada** si pasaron las
tres compuertas y el semáforo está dentro de `SAD_COL_AUTOPUBLICAR_HASTA`; en cualquier otro caso
queda **en borrador**.

Detalles que ya costaron caro y están en el prompt:

- **Reclamar la tarea** antes de escribir (`scripts/reclamar.py`), y reclamar **una sola**.
- **No leer `data/plan_editorial.json`** completo: se usa `data/plan_del_dia.json` (el plan pesa
  cientos de miles de caracteres y leerlo entero multiplica la latencia de cada respuesta).
- **ACTUALIZAR viaja con `wp_post_id` y `url_canonica`**: sin ellos se crea un `<slug>-revision`,
  que es exactamente la URL duplicada que el dueño prohíbe.

## 4. `sad-col-diario` — 07:32 y 07:56, sin modelo

La red que evita un día en blanco. Dos pasadas: la primera rescata el mejor borrador que ya tenga las
tres compuertas en verde; la segunda cierra el margen y, si no hay nada rescatable, **publica el
motivo**. Nunca publica algo que no pasó las compuertas: un día en blanco con la razón dicha es
preferible a una pieza sin verificar.

## 5. `sad-col-vigia` — 08:10 y 16:10, sin modelo

El único job que existe para avisar cuando **el pipeline no corrió**. Revisa corridas fallidas en las
últimas 26 h, corridas que terminaron sin dejar nada, días sin piezas y fuentes caídas. Solo habla
si hay problema.

## 6. `sad-col-fuentes` — viernes 15:00

Recorre `data/investigacion/_pendientes_*.md` y `data/drafts/*_hechos.json`, busca la **fuente
primaria** de cada afirmación (DIAN, Ministerio del Trabajo, UGPP, Superintendencia de Sociedades,
CTCP, Función Pública), pega la frase textual con su URL y consolida lo estable en
`data/regulatory-facts.md`. Lo que no se puede respaldar se marca `NO PUBLICABLE` y se anota en
`data/investigacion/_no_publicable.md`.

## 7. `sad-col-auditor` — viernes 10:15

Capa independiente del productor: mira lo **publicado**, no el borrador. Reporta solo FALSO,
DESACTUALIZADO o un enlace oficial roto. La falta de un bloque del estándar en una pieza vieja es
deuda editorial, no un error de credibilidad.

## 8. `sad-col-reporte` — lunes 08:30

Qué se publicó, qué espera revisión, qué está bloqueado y por qué. Honesto con los bloqueos: si algo
lleva más de una semana parado, se dice.

---

## Pendiente de decidir con Dana

- **Canal de Google Chat**: falta el webhook del espacio de SAD Colombia
  (`GCHAT_WEBHOOK_SADCOL`). Sin él, `notificar.py` avisa por consola que el mensaje **no** se envió
  — el pipeline publica igual, pero nadie se entera.
- **Radar**: este bundle **no vigila normas**. Hay que dar de alta `CO` en el agente de monitoreo
  multi-país (skill `radar-normativo-agente`) para que alimente `data/inbox/`.
