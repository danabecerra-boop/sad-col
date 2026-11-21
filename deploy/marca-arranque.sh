#!/bin/sh
# Marca de arranque: si este archivo no existe, el entrypoint no se ejecutó y entonces el problema
# no está en los jobs ni en el planificador. Se escribe antes de cualquier otra cosa.
mkdir -p /var/log 2>/dev/null || true
printf '%s arranque (SAD_COL_HOME=%s)\n' "$(date -Is 2>/dev/null || date)" "${SAD_COL_HOME:-/opt/sad-col}" \
    >> /var/log/sad-col-arranque.log 2>/dev/null || true
