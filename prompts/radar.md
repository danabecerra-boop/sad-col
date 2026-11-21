# Contrato del agente de monitoreo normativo (externo)

Este pipeline **no vigila normas**. Un agente multi-país (COL, MEX, DOM, CRI) revisa la DIAN, el
Ministerio del Trabajo, la UGPP, la Superintendencia de Sociedades y el CTCP, y deja las novedades de
Colombia en `data/inbox/*.json`.

Esquema de la tarea entrante:

```json
{
  "pais": "CO",
  "titulo": "Nueva resolución de la DIAN sobre información exógena 2026",
  "fuente": "https://www.dian.gov.co/normatividad/...",
  "autoridad": "DIAN",
  "fecha_publicacion": "2026-11-18",
  "vigencia_desde": "2027-01-01",
  "tipo": "norma | criterio | aviso | iniciativa",
  "resumen": "…",
  "tiene_plazo": true,
  "al_frente": true,
  "evidencia": ["cita textual del acto"]
}
```

Reglas:
- Solo actos oficiales. **Prensa no es norma.**
- Un proyecto de ley se marca `tipo: iniciativa` y nunca se presenta como vigente.
- Sin dedupe no entra: si el `titulo` o la `fuente` ya están en `data/radar/historial.jsonl`, se
  descarta.
- El pipeline decide si eso se convierte en artículo nuevo, actualización o nada. El monitor no
  decide eso.
