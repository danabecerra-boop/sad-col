#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Calibración del QA contra el archivo vivo de Colombia (la prueba que importa):
el QA portado tiene que APROBAR piezas reales del portal, no solo rechazar basura."""
import json, os, re, sys, html, base64, urllib.request

HOME = os.path.expanduser("~/sad-col")
sys.path.insert(0, os.path.join(HOME, "scripts"))
import qa  # noqa: E402

env = {}
for line in open(os.path.join(os.path.expanduser("~"), "sad-mex", ".env"), encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#") and "=" in line:
        k, v = line.split("=", 1)
        env[k.strip()] = v.strip().strip('"').strip("'")
AUTH = base64.b64encode(f"{env['WP_USER']}:{env['WP_APP_PASSWORD']}".encode()).decode()

def get(path):
    req = urllib.request.Request("https://siemprealdia.co/colombia/wp-json/wp/v2/" + path, headers={
        "Authorization": "Basic " + AUTH, "User-Agent": "Mozilla/5.0"})
    return json.loads(urllib.request.urlopen(req, timeout=90).read().decode("utf-8"))

posts = get("posts?per_page=40&context=edit&orderby=date&order=desc"
            "&_fields=id,slug,link,title,content,excerpt,categories,tags")
cands = []
for p in posts:
    raw = p["content"]["raw"]
    # un borrador como el que entrega el productor: mismos campos del esquema
    draft = {
        "tarea_id": "control-col", "accion": "actualizar", "wp_post_id": p["id"],
        "url_canonica": p["link"],
        "keyword_principal": p["slug"].replace("-", " "),
        "categoria_id": (p.get("categories") or [1])[0],
        "tag_ids": p.get("tags") or [],
        "meta_title": html.unescape(re.sub("<[^>]+>", "", p["title"]["raw"]))[:60],
        "meta_description": re.sub("<[^>]+>", "", p["excerpt"]["raw"])[:160],
        "slug": p["slug"],
        "h1": html.unescape(re.sub("<[^>]+>", "", p["title"]["raw"])),
        "sumario": re.sub("<[^>]+>", "", p["excerpt"]["raw"]).strip(),
        "html": raw,
        "faqs": [{"pregunta": "?", "respuesta": "?"}] * len(re.findall(r"<h3", raw)),
        "origen": "vivo",
        "recurso": {"nombre": "recurso del clúster"},
        "datos_por_verificar": [],
    }
    r = qa.revisar(draft)
    cands.append((r, draft))

cands.sort(key=lambda x: (len(x[0]["fallos_criticos"]), len(x[0]["fallos_importantes"])))
print("piezas probadas:", len(cands))
for r, d in cands[:8]:
    print(f'{r["semaforo"]:<9} pal={r["palabras"]:>5} h2={r["bloques"]["h2"]:>2} '
          f'mod={r["bloques"]["modulos_html"]:>2} {d["slug"][:45]} | c={len(r["fallos_criticos"])} '
          f'i={len(r["fallos_importantes"])}')
print("\n--- la mejor pieza: fallos completos")
r, d = cands[0]
print(json.dumps({"criticos": r["fallos_criticos"], "importantes": r["fallos_importantes"]},
                 ensure_ascii=False, indent=1))
print("\n--- distribución de criticos en las 40 piezas vivas:")
import collections
print(collections.Counter(len(c[0]["fallos_criticos"]) for c in cands))
print("piezas sin críticos:", sum(1 for c in cands if not c[0]["fallos_criticos"]), "/", len(cands))
json.dump({"draft": cands[0][1], "qa": r}, open(os.path.join(HOME, "data", "drafts", "control_col.json"),
          "w", encoding="utf-8"), ensure_ascii=False)
print("control guardado: data/drafts/control_col.json")
