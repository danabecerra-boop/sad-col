#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Estación 5 (paso 6) — Notificación a #sad-col.

Construye y envía el mensaje que avisa que una pieza quedó lista.
Por invariante del pipeline NUNCA se publica en `publish`: el resultado es
siempre un **borrador** que espera la aprobación de Dana en WordPress.

Uso:
    python3 scripts/notificar.py --task dom-cola2-001            # muestra el mensaje
    python3 scripts/notificar.py --task dom-cola2-001 --send     # lo envía a #sad-col
    python3 scripts/notificar.py --task dom-cola2-001 --tipo error --detalle "..."

Variables de entorno:
    GCHAT_WEBHOOK_SADCOL   webhook de Google Chat del canal #sad-col
"""
import json, os, sys, argparse, urllib.request, urllib.error
from datetime import datetime, timezone

HOME = os.environ.get("SAD_COL_HOME") or os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BASE = "https://siemprealdia.co/colombia"

SEMAFORO = {
    "VERDE":    ("🟢", "VERDE", "todos los controles pasaron"),
    "AMARILLO": ("🟡", "AMARILLO", "hay que revisar puntos importantes"),
    "ROJO":     ("🔴", "ROJO", "no se publica: falló un control crítico"),
}

def cargar_env():
    env = dict(os.environ)
    p = os.path.join(HOME, ".env")
    if os.path.exists(p):
        for line in open(p, encoding="utf-8"):
            line = line.strip()
            if line and not line.startswith("#") and "=" in line:
                k, v = line.split("=", 1)
                env.setdefault(k.strip(), v.strip().strip('"').strip("'"))
    return env

def leer_json(rel):
    p = os.path.join(HOME, rel)
    return json.load(open(p, encoding="utf-8")) if os.path.exists(p) else None

# ------------------------------------------------------------------ mensaje

def mensaje(tarea, draft, qa, estado, tipo="ok", detalle=None):
    """Devuelve el texto exacto del aviso a #sad-col."""
    L = []
    if tipo == "error":
        L.append("🔴 *SAD COL · Error en el pipeline*")
        L.append("")
        L.append(detalle or "Fallo sin detalle.")
        L.append("")
        L.append("_No se publicó nada. El borrador, si existía, sigue en `data/drafts/`._")
        return "\n".join(L)

    sem = (draft.get("semaforo") or "AMARILLO").upper()
    ico, nombre, nota = SEMAFORO.get(sem, SEMAFORO["AMARILLO"])
    accion = (draft.get("accion") or "").lower()

    # El desenlace se lee del ESTADO CONFIRMADO (lo que devolvió el CMS al escribir), nunca de
    # `accion`. Una tarea de ACTUALIZAR apunta a un post vivo pero el pipeline puede haber dejado un
    # borrador: derivar el mensaje de la intención anunciaba «PUBLICADO» sobre un draft, y entonces
    # la owner deja de revisar justo lo que le dijeron que ya estaba al aire.
    pub = None
    if estado and estado.get("publicaciones"):
        for p in reversed(estado["publicaciones"]):
            if str(p.get("task_id")) == str(draft.get("tarea_id")):
                pub = p
                break
    confirmado = str((pub or {}).get("estado") or "").lower()
    vivo_id = draft.get("wp_post_id") or (tarea or {}).get("wp_post_id")
    aplicado_vivo = confirmado in ("publish", "publicado", "publicada", "actualizado_vivo") and bool(vivo_id)
    es_borrador = confirmado in ("draft", "borrador") or (pub is None)
    titulo = draft.get("h1") or (tarea or {}).get("titulo") or "(sin título)"
    slug = draft.get("slug") or (tarea or {}).get("slug") or ""
    # en una revisión el slug real lleva sufijo; se muestra el que quedó en WordPress
    if pub and pub.get("slug"):
        slug = pub["slug"]
    # El id del mensaje es el del post que se escribió: en un borrador NO es el id vivo.
    pid = (pub or {}).get("wp_post_id") or (draft.get("wp_post_id") if aplicado_vivo else None)

    L.append(f"{ico} *SAD COL · Artículo actualizado en vivo*" if aplicado_vivo
             else f"{ico} *SAD COL · Borrador listo para su revisión*")
    L.append("")
    L.append(f"*{titulo}*")
    L.append(f"Slug: `{slug}`")
    L.append("Estado: *PUBLICADO* — el contenido nuevo ya está en la URL de siempre" if aplicado_vivo
             else "Estado: *DRAFT* — nada se publicó, la decisión final es suya")
    L.append(f"Semáforo QA: {ico} {nombre} — {nota}")

    # por qué este artículo
    if tarea:
        L.append("")
        L.append("_Por qué este artículo y no otro:_")
        L.append(f"· Cola: {tarea.get('cola') or tarea.get('accion')} · urgencia {tarea.get('urgencia','—')}")
        if tarea.get("sesiones_90d"):
            L.append(f"· {tarea['sesiones_90d']:,} sesiones en los últimos 90 días".replace(",", "."))
        for rz in (tarea.get("razones") or []):
            L.append(f"· {rz}")
        rd = tarea.get("redirect_301")
        if rd:
            L.append("")
            L.append(f"⚠️ *Requiere redirect 301* (no automático, coordinar con Dana):")
            L.append(f"{rd['de']}  →  {rd['a']}")

    # qué cambió
    if accion == "actualizar" and draft.get("cambios"):
        L.append("")
        L.append("_Qué cambió:_")
        for c in draft["cambios"]:
            L.append(f"· {c}")

    # QA
    if qa:
        c, i = qa.get("criticos", {}), qa.get("importantes", {})
        L.append("")
        L.append(f"_Control de calidad:_ {c.get('ok',0)}/{c.get('total',0)} críticos · "
                 f"{i.get('ok',0)}/{i.get('total',0)} importantes")
        for f in (qa.get("fallos_criticos") or [])[:4]:
            L.append(f"  🔴 {f}")
        for f in (qa.get("fallos_importantes") or [])[:4]:
            L.append(f"  🟡 {f}")

    # enlace
    L.append("")
    if aplicado_vivo:
        L.append(f"✅ *Actualización aplicada al artículo vivo, sin URL nueva.* "
                 f"El slug `{slug}` se conserva y la versión anterior queda en el "
                 f"historial de revisiones de WordPress, restaurable desde ahí. "
                 f"La fecha visible pasa a hoy, que es lo que se quiere en un refresco.")
        L.append("")
        if pid:
            L.append(f"*Editar:* {BASE}/wp-admin/post.php?post={pid}&action=edit")
    elif pid:
        if accion in ("actualizar", "actualiza", "refresh", "consolidar") and vivo_id:
            L.append(f"⚠️ *La URL viva no se tocó*: el post {vivo_id} sigue como estaba. "
                     f"El contenido nuevo está en el borrador de arriba.")
            L.append("")
        L.append(f"*Revise el borrador aquí:*")
        L.append(f"{BASE}/wp-admin/post.php?post={pid}&action=edit")
    else:
        L.append("_El borrador no llegó a WordPress: solo existe en local._")

    # Rank Math: se escribe por la ruta propia del plugin (no hay entrega manual).
    # Se lista lo que quedó para que Dana pueda verificarlo de un vistazo.
    rm = draft.get("rank_math") or {}
    titulo_seo = rm.get("titulo_seo") or draft.get("meta_title")
    meta_desc = rm.get("meta_descripcion") or draft.get("meta_description")
    focus = rm.get("focus_keyword") or draft.get("keyword_principal")
    if any((titulo_seo, meta_desc, focus)):
        L.append("")
        L.append("*SEO escrito en Rank Math (automático, nada que pegar a mano):*")
        if titulo_seo:
            L.append(f"Título SEO: {titulo_seo}")
        if meta_desc:
            L.append(f"Meta descripción: {meta_desc}")
        if focus:
            L.append(f"Focus keyword: {focus}")
        ubic = qa.get("ubicaciones_keyword") if qa else None
        if ubic:
            ok = sum(1 for k, v in ubic.items() if (v >= 1 if k.startswith("H2") else v))
            L.append(f"Keyword ubicada en {ok}/{len(ubic)} lugares estratégicos "
                     f"(título, párrafos, H2, meta título, meta descripción, slug)")
        if draft.get("faqs"):
            L.append(f"Schema: BlogPosting (primario) + FAQPage ({len(draft['faqs'])} preguntas)")

    # Lead magnet: el artículo no se entrega solo. Cada pieza deja una recomendación de
    # herramienta para que content strategy la desarrolle (calculadora, plantilla, matriz,
    # checklist descargable). Va en el aviso porque es una tarea para otra área, no un adorno.
    lm = draft.get("lead_magnet") or {}
    L.append("")
    if lm:
        L.append("*🎁 Herramienta recomendada (para content strategy)*")
        if lm.get("tipo"):
            L.append(f"Tipo: {lm['tipo']}")
        if lm.get("titulo"):
            L.append(f"Título propuesto: {lm['titulo']}")
        if lm.get("para_que"):
            L.append(f"Para qué sirve: {lm['para_que']}")
        if lm.get("que_incluye"):
            inc = lm["que_incluye"]
            L.append("Qué debe incluir: " + ("; ".join(inc) if isinstance(inc, list) else str(inc)))
        if lm.get("donde_se_usa"):
            L.append(f"Dónde se usa: {lm['donde_se_usa']}")
        if lm.get("por_que_ahora"):
            L.append(f"Por qué ahora: {lm['por_que_ahora']}")
        if lm.get("prioridad"):
            L.append(f"Prioridad: {lm['prioridad']}")
        if lm.get("insumos_del_articulo"):
            L.append(f"Insumos ya escritos que alimentan la herramienta: {lm['insumos_del_articulo']}")
    else:
        nota = str(draft.get("lead_magnet_nota") or "").strip()
        L.append("*🎁 Lead magnet:* no aplica" + (f" — {nota}" if nota else
                 " — el borrador no lo justificó (pedirlo antes de cerrar la pieza)."))

    if draft.get("tag_ids"):
        L.append("")
        L.append(f"Tags asignados (IDs): {', '.join(str(t) for t in draft['tag_ids'])}")

    L.append("")
    L.append(f"_{datetime.now(timezone.utc).astimezone().strftime('%d/%m/%Y %H:%M')} · "
             f"pipeline SAD COL · tarea {draft.get('tarea_id') or '—'}_")
    return "\n".join(L)

# ------------------------------------------------------------------ envío

def enviar(texto, env, dry=True):
    hook = env.get("GCHAT_WEBHOOK_SADCOL", "").strip()
    if dry or not hook:
        print(texto)
        if not hook:
            print("\n" + "─" * 70)
            print("(sin GCHAT_WEBHOOK_SADCOL configurado — el mensaje NO se envió)")
        return False
    req = urllib.request.Request(
        hook, data=json.dumps({"text": texto}).encode(),
        headers={"Content-Type": "application/json; charset=UTF-8"})
    try:
        r = urllib.request.urlopen(req, timeout=45)
        print(f"enviado a #sad-col · HTTP {r.status}")
        # Registro de lo enviado: sin esto, la garantía diaria no sabe si el aviso ya salió y
        # puede repetirlo (dos mensajes por la misma pieza).
        try:
            from datetime import datetime as _dt
            import os as _os
            ruta = _os.path.join(os.path.dirname(os.path.dirname(_os.path.abspath(__file__))),
                                 "data", "avisos_enviados.jsonl")
            with open(ruta, "a", encoding="utf-8") as f:
                f.write(json.dumps({"ts": _dt.now().isoformat(timespec="seconds"),
                                    "inicio": texto[:160]}, ensure_ascii=False) + "\n")
        except Exception:
            pass
        return True
    except urllib.error.HTTPError as e:
        print(f"fallo al enviar: HTTP {e.code} {e.read()[:200]}")
    except Exception as e:
        print(f"fallo al enviar: {e}")
    return False

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--task", help="task_id o nombre de archivo del draft")
    ap.add_argument("--tipo", default="ok", choices=["ok", "error"])
    ap.add_argument("--detalle")
    ap.add_argument("--send", action="store_true", help="enviar de verdad a #sad-col")
    a = ap.parse_args()

    env = cargar_env()
    plan = leer_json("data/plan_editorial.json") or {}
    tareas = {t["task_id"]: t for t in plan.get("tareas", [])}

    draft = None
    if a.task:
        draft = leer_json(f"data/drafts/{a.task}.json") or \
                (tareas.get(a.task) and leer_json("data/drafts/task_001.json"))

    # la tarea del plan se busca por el tarea_id que trae el draft
    tid = (draft or {}).get("tarea_id") or a.task
    tarea = tareas.get(tid)

    qa = leer_json(f"data/drafts/{a.task}_qa.json") if a.task else None
    estado = leer_json("data/estado.json")

    texto = mensaje(tarea, draft or {}, qa, estado, a.tipo, a.detalle)
    enviar(texto, env, dry=not a.send)

if __name__ == "__main__":
    main()
