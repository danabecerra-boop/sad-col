#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Escribe taxonomias.json, productos_col.json y perfil.json de SAD Colombia con datos medidos."""
import json, os, re, html, base64, urllib.request, urllib.parse, statistics, collections

HERE = os.path.dirname(os.path.abspath(__file__))
HOME = os.path.dirname(HERE)
data = os.path.join(HOME, "data")
env = {}
for line in open(os.path.join(os.path.expanduser("~"), "sad-mex", ".env"), encoding="utf-8"):
    line = line.strip()
    if line and not line.startswith("#") and "=" in line:
        k, v = line.split("=", 1)
        env[k.strip()] = v.strip().strip('"').strip("'")
AUTH = base64.b64encode(f"{env['WP_USER']}:{env['WP_APP_PASSWORD']}".encode()).decode()
BASE = "https://siemprealdia.co/colombia/wp-json/wp/v2"

def get(path, **params):
    q = "&".join(f"{k}={urllib.parse.quote(str(v))}" for k, v in params.items())
    req = urllib.request.Request(f"{BASE}/{path}?{q}", headers={
        "Authorization": "Basic " + AUTH,
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Hermes-SADCol/1.0"})
    with urllib.request.urlopen(req, timeout=90) as r:
        return json.loads(r.read().decode("utf-8")), dict(r.headers)

cats, _ = get("categories", per_page=100)
tags, _ = get("tags", per_page=100, orderby="count", order="desc")
tax = {
    "sitio": "https://siemprealdia.co/colombia",
    "medido": "2026-11-21",
    "categorias": [{"id": c["id"], "slug": c["slug"], "name": c["name"], "count": c["count"]}
                   for c in cats if c["count"] > 0],
    "tags": [{"id": t["id"], "slug": t["slug"], "name": t["name"], "count": t["count"]}
             for t in tags if t["count"] > 0][:80],
}
json.dump(tax, open(os.path.join(data, "taxonomias.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)

productos = {
    "_nota": "Solo landings con HTTP 200 verificado el 2026-11-21 (curl con User-Agent de navegador). "
             "Las que dan 404 se listan abajo y el QA las bloquea.",
    "verificadas": [
        {"url": "https://www.alegra.com/colombia/", "nombre": "Alegra Colombia", "estado": 200},
        {"url": "https://www.alegra.com/colombia/contabilidad/", "nombre": "Alegra Contabilidad", "estado": 200},
        {"url": "https://www.alegra.com/colombia/facturacion-electronica/", "nombre": "Facturación electrónica", "estado": 200},
        {"url": "https://www.alegra.com/colombia/nomina/", "nombre": "Alegra Nómina", "estado": 200},
        {"url": "https://www.alegra.com/colombia/pos/", "nombre": "Alegra POS", "estado": 200},
    ],
    "no_existen": [
        {"url": "https://www.alegra.com/colombia/software-contable/", "estado": 404},
        {"url": "https://www.alegra.com/colombia/plan-contable/", "estado": 404},
    ],
}
json.dump(productos, open(os.path.join(data, "productos_col.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)

pre = json.load(open(os.path.join(os.path.expanduser("~"), "sad-col-work", "perfil_col.json"),
                     encoding="utf-8"))
fmt = json.load(open(os.path.join(os.path.expanduser("~"), "sad-col-work", "formato_col.json"),
                     encoding="utf-8"))
perfil = {
    "sitio": "https://siemprealdia.co/colombia",
    "rest": BASE,
    "medido": "2026-11-21",
    "total_posts": pre["total_posts"],
    "credencial": {"usuario": pre["me"]["name"], "rol": pre["me"]["roles"], "metodo": "Application Password (Basic)"},
    "categorias": pre["categorias"],
    "extension_palabras": pre["extension"],
    "voz": {"predominio": "tuteo", "medicion": "1 marca de usted en 120 piezas; 224 «tus» + 233 «tu» + 1.138 imperativos de tú",
            "voseo": "prohibido"},
    "estructura": pre["estructura"],
    "h2_delimitador": {"forma_dominante": "<!-- wp:heading -->",
                       "con_nivel_total": pre["estructura"]["h2_con_level_total"],
                       "forma_corta_total": pre["estructura"]["h2_forma_corta_total"]},
    "secciones_frecuencia": fmt["secciones"],
    "sumario_caracteres": {"mediana": 146, "p25": 141, "p75": 154, "rango_qa": "120-175"},
    "paleta": fmt["colores_top"][:12],
    "clases_componentes": fmt["clases_top"][:25],
    "cadencia_mensual": fmt["cadencia"],
    "landings_verificadas": [p["url"] for p in productos["verificadas"]],
}
json.dump(perfil, open(os.path.join(data, "perfil.json"), "w", encoding="utf-8"),
          ensure_ascii=False, indent=2)
print("escritos: taxonomias.json, productos_col.json, perfil.json")
print("categorias:", [(c["id"], c["slug"]) for c in tax["categorias"]])
print("tags:", len(tax["tags"]), "| primer tag:", tax["tags"][0] if tax["tags"] else None)
