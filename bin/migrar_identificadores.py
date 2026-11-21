#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Migrador de identificadores SAD MEX -> SAD COL. Auditable: imprime solo nombres y conteos."""
import os, re, json, sys

ROOT = os.path.expanduser("~/sad-col")
EXT = {".py", ".md", ".sh", ".yaml", ".yml", ".json", ".txt", ".html", ".example", ""}
SKIP_DIRS = {".git", "__pycache__", "node_modules", "logs", "bin"}
SKIP_FILES = {"data/interlinks.json", "data/plan_editorial.json"}

# orden importa: lo largo primero
REGLAS = [
    ("SAD MÉXICO", "SAD COLOMBIA"), ("SAD México", "SAD Colombia"), ("SAD MEXICO", "SAD COLOMBIA"),
    ("SAD Mex", "SAD Col"),
    ("Siempre al Día México", "Siempre al Día Colombia"), ("SIEMPRE AL DÍA MÉXICO", "SIEMPRE AL DÍA COLOMBIA"),
    ("Siempre al día México", "Siempre al día Colombia"),
    ("siempre al día méxico", "siempre al día colombia"),
    ("siemprealdia.co/mexico", "siemprealdia.co/colombia"),
    ("siemprealdia.co/México", "siemprealdia.co/colombia"),
    ("alegra.com/mexico", "alegra.com/colombia"),
    ("/mexico/", "/colombia/"),
    ("/mexico", "/colombia"),
    ("SAD_MEX", "SAD_COL"), ("SADMEX", "SADCOL"),
    ("sad-mex", "sad-col"), ("sad_mex", "sad_col"),
    ("mex-cola", "col-cola"),
    ("mex-piloto", "col-piloto"),
    ("utm_campaign=mex-", "utm_campaign=col-"),
    ("productos_mex", "productos_col"),
    ("México", "Colombia"), ("MÉXICO", "COLOMBIA"), ("MEXICO", "COLOMBIA"),
    ("mexicano", "colombiano"), ("mexicana", "colombiana"),
    ("Mexicano", "Colombiano"), ("Mexicana", "Colombiana"),
    ("mexicanos", "colombianos"), ("mexicanas", "colombianas"),
    ("méxico", "colombia"),
]

def es_texto(p):
    if os.path.basename(p) in SKIP_FILES:
        return False
    if os.path.basename(p) == "Dockerfile":
        return True
    return os.path.splitext(p)[1] in EXT

cambios = {}
for base, dirs, files in os.walk(ROOT):
    dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
    for f in files:
        p = os.path.join(base, f)
        if not es_texto(p):
            continue
        try:
            s = open(p, encoding="utf-8").read()
        except (UnicodeDecodeError, PermissionError):
            continue
        orig = s
        n = 0
        for a, b in REGLAS:
            if a in s:
                c = s.count(a)
                n += c
                s = s.replace(a, b)
        if s != orig:
            open(p, "w", encoding="utf-8", newline="").write(s)
            cambios[os.path.relpath(p, ROOT)] = n

print(json.dumps(dict(sorted(cambios.items(), key=lambda kv: -kv[1])), ensure_ascii=False, indent=1))
print("archivos tocados:", len(cambios), "| reemplazos:", sum(cambios.values()))
