#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Ajustes de despliegue de SAD Colombia: marca residual, zona horaria y horarios propios."""
import glob

for p in glob.glob('deploy/*.txt'):
    s = open(p, encoding='utf-8').read()
    if 'SAD MEX' in s:
        open(p, 'w', encoding='utf-8', newline='').write(s.replace('SAD MEX', 'SAD COL'))
        print('marca corregida:', p)

p = 'deploy/prompt-auditor.txt'
s = open(p, encoding='utf-8').read()
s = s.replace('que falte el bloque «Conclusión», que no haya checklist',
              'que falte el bloque «Tip Alegra», que no haya checklist')
s = s.replace('el manual 2026', 'el estándar 2026')
open(p, 'w', encoding='utf-8', newline='').write(s)

p = 'deploy/instalar_jobs.sh'
s = open(p, encoding='utf-8').read()
fallos = []

def rep(old, new):
    global s
    if old not in s:
        fallos.append(old[:70])
        return
    s = s.replace(old, new, 1)

rep('# America/Costa_Rica.', '# America/Santo_Domingo (UTC-4 fijo en el VPS).')
rep('hermes cron create "15 4 * * 1-5"        "Ingesta', 'hermes cron create "22 4 * * 1-5"        "Ingesta')
rep('echo "  + $nombre creado  [15 4 * * 1-5]  (sin modelo)"',
    'echo "  + $nombre creado  [22 4 * * 1-5]  (sin modelo)"')
rep('crear "sad-col-plan" "40 4 * * 1-5"', 'crear "sad-col-plan" "47 4 * * 1-5"')
rep("""# Producción: primera ola a las 04:50 para que a las 07:30 haya algo publicable; segunda
# ola a las 13:00 solo si el agente decide que hay una segunda pieza que vale la pena.
crear "sad-col-producir" "50 4,13 * * 1-5\"""",
    """# Producción: primera ola a las 04:57 (desfasada de la de México para no pelear por el gateway)
# para que a las 07:32 haya algo publicable; segunda ola a las 13:05 solo si el agente decide que
# hay una segunda pieza que vale la pena.
crear "sad-col-producir" "57 4,13 * * 1-5\"""")
rep('(texto legal en consultoria.gov.do, o la institucion que administra el tema)',
    '(la DIAN, el Ministerio del Trabajo, la UGPP, la Superintendencia de Sociedades, el CTCP o Función Pública, según el tema)')
rep('hermes cron create "30,55 7 * * 1-5"', 'hermes cron create "32,56 7 * * 1-5"')
rep('echo "  + $nombre creado  [30,55 7 * * 1-5]  (sin modelo)"',
    'echo "  + $nombre creado  [32,56 7 * * 1-5]  (sin modelo)"')
rep('# Dos pasadas: a las 07:30 rescata si hace falta; a las 07:55 cierra el margen y avisa.',
    '# Dos pasadas: a las 07:32 rescata si hace falta; a las 07:56 cierra el margen y avisa.')
rep('hermes cron create "5 8,16 * * 1-5"', 'hermes cron create "10 8,16 * * 1-5"')
rep('echo "  + $nombre creado  [5 8,16 * * 1-5]  (sin modelo)"',
    'echo "  + $nombre creado  [10 8,16 * * 1-5]  (sin modelo)"')
rep('hermes cron create "0 10 * * 5"', 'hermes cron create "15 10 * * 5"')
rep('echo "  + $nombre creado  [0 10 * * 5]"', 'echo "  + $nombre creado  [15 10 * * 5]"')

open(p, 'w', encoding='utf-8', newline='').write(s)
print('fallos:', fallos)
