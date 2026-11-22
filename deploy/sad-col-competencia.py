#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Job sin modelo: barrido de competencia y cálculo de huecos de contenido.

Corre antes del planificador. Lee los sitemaps de los competidores declarados en
data/competidores.json, compara temas contra las piezas vivas del portal y escribe
data/oportunidades.json, de donde `decidir.py` saca la Cola 3 · Hueco de competencia.

No habla por el canal si todo va bien: el aviso útil es la tarea que aparece en el plan.
Si el sitemap del competidor está caído, sí lo dice — un hueco que no se calculó se nota
meses después, cuando el competidor ya posicionó.

Uso (lo pone el instalador en la carpeta de scripts de Hermes):
    python sad-col-competencia.py
"""
import json
import os
import subprocess
import sys
from datetime import datetime

def _resolver_home():
    """El job corre sin SAD_COL_HOME: el planificador no hereda el entorno del shell. Antes caía en
    ~/sad-col, que no existe en el servidor, y el barrido fallaba en silencio."""
    for cand in (os.environ.get("SAD_COL_HOME"), "/opt/sad-col", os.path.expanduser("~/sad-col")):
        if cand and os.path.isdir(os.path.join(cand, "scripts")):
            return cand
    return os.environ.get("SAD_COL_HOME") or "/opt/sad-col"


HOME = _resolver_home()
LOG = os.path.join(HOME, "logs", "competencia.log")


def log(linea):
    os.makedirs(os.path.dirname(LOG), exist_ok=True)
    with open(LOG, "a", encoding="utf-8") as f:
        f.write(f"{datetime.now().isoformat(timespec='seconds')} {linea}\n")


def main():
    script = os.path.join(HOME, "scripts", "competencia.py")
    if not os.path.exists(script):
        print(f"✗ no existe {script}")
        return 1
    env = dict(os.environ, SAD_COL_HOME=HOME)
    r = subprocess.run([sys.executable, script, "--top", "20"], cwd=HOME, env=env,
                       capture_output=True, text=True, timeout=1800)
    salida = (r.stdout or "") + (r.stderr or "")
    log(salida.strip()[:4000])
    if r.returncode != 0:
        print("✗ el barrido de competencia falló")
        print(salida.strip()[-1200:])
        return r.returncode
    ruta = os.path.join(HOME, "data", "oportunidades.json")
    try:
        d = json.load(open(ruta, encoding="utf-8"))
    except Exception as e:
        print(f"✗ oportunidades.json ilegible: {e}")
        return 1
    log(f"evaluadas={d.get('evaluadas')} huecos={d.get('huecos')} oportunidades={d.get('oportunidades')}")
    # Silencio si todo va bien: el plan ya lo dice.
    return 0


if __name__ == "__main__":
    sys.exit(main())
