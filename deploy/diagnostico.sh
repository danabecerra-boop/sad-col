#!/bin/sh
# Diagnóstico de arranque de SAD COL dentro del contenedor.
#
# Para qué: una tarea programada de una sola vez que diga, sin abrir diez pestañas, si el
# contenedor está sano. No publica nada y no escribe en WordPress: solo lee.
#
# Uso (tarea programada del panel, una sola vez):
#     cd /opt/sad-col && sh deploy/diagnostico.sh
set -u

cd "${SAD_COL_HOME:-/opt/sad-col}" || { echo "FALLA: no existe ${SAD_COL_HOME:-/opt/sad-col}"; exit 1; }
PY="sh bin/py"
fallas=0

echo "===================== SAD COL · diagnóstico ====================="
echo "raíz: $(pwd)   ·   $(date '+%Y-%m-%d %H:%M %Z')"

# --- 1. variables -------------------------------------------------------------------------
echo
echo "--- 1. variables en .env"
for k in WP_SITE_URL WP_USER WP_APP_PASSWORD GCHAT_WEBHOOK_SADCOL LITELLM_BASE_URL \
         LITELLM_API_KEY SAD_COL_AUTOPUBLICAR_HASTA GSC_SITE GSC_PREFIX; do
    if grep -q "^$k=..*" .env 2>/dev/null; then
        printf '  ✓ %s\n' "$k"
    else
        printf '  ✗ %s (falta o vacía)\n' "$k"; fallas=$((fallas+1))
    fi
done
echo "  variables escritas: $(grep -c '=' .env 2>/dev/null || echo 0)"

# --- 2. archivos que el pipeline necesita -------------------------------------------------
echo
echo "--- 2. archivos del proyecto"
for f in data/regulatory-facts.md data/interlinks.json data/taxonomias.json data/perfil.json \
         prompts/sistema.md skills/sad-col-blog/SKILL.md scripts/qa.py; do
    [ -e "$f" ] && printf '  ✓ %s\n' "$f" || { printf '  ✗ %s\n' "$f"; fallas=$((fallas+1)); }
done

# --- 3. WordPress -------------------------------------------------------------------------
echo
echo "--- 3. WordPress"
if $PY scripts/wp_publish.py --check 2>&1 | tail -6 | sed 's/^/  /'; then :; else
    echo "  ✗ la credencial no responde"; fallas=$((fallas+1))
fi

# --- 4. jobs registrados ------------------------------------------------------------------
echo
echo "--- 4. jobs de cron"
lista=$(hermes cron list 2>/dev/null)
for j in ingesta plan producir fuentes reporte diario auditor vigia; do
    if printf '%s' "$lista" | grep -q "Name: *sad-col-$j\$"; then
        printf '  ✓ sad-col-%s
' "$j"
    else
        printf '  ✗ sad-col-%s NO existe
' "$j"; fallas=$((fallas+1))
    fi
done
n_jobs=$(printf '%s' "$lista" | grep -c "Name: *sad-col-")
echo "  jobs de SAD COL: $n_jobs (se esperan 8)"
malos=$(hermes cron list 2>/dev/null | grep "Workdir:" | grep -vc "/opt/sad-col")
[ "$malos" -eq 0 ] || { echo "  ✗ $malos job(s) con Workdir distinto de /opt/sad-col"; fallas=$((fallas+1)); }

# --- 4bis. planificador
echo
echo "--- 4bis. planificador de cron"
lat=$(hermes cron status 2>/dev/null | grep -iE "ticker heartbeat: *[0-9]" | head -1 | sed 's/^ *//')
if [ -n "$lat" ]; then
    echo "  ✓ $lat"
else
    echo "  ✗ sin latido: los jobs no se disparan y «hermes cron run» falla"
    hermes cron status 2>/dev/null | sed 's/^/    /'
    fallas=$((fallas+1))
fi

# --- 5. pre-vuelo y modelo ----------------------------------------------------------------
echo
echo "--- 5. pre-vuelo"
$PY scripts/pre_vuelo.py 2>&1 | tail -8 | sed 's/^/  /' || fallas=$((fallas+1))

echo
echo "--- 6. modelo"
grep -A3 "^model:" /opt/data/config.yaml 2>/dev/null | sed 's/^/  /' || echo "  ! sin /opt/data/config.yaml"

# --- veredicto ----------------------------------------------------------------------------
echo
if [ "$fallas" -eq 0 ]; then
    echo "===================== SANO · listo para producir ====================="
    exit 0
else
    echo "===================== $fallas FALLA(S) · revisar arriba ====================="
    exit 1
fi
