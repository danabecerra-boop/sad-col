#!/usr/bin/env bash
# =============================================================================
# SAD COL · Preparar un VPS Ubuntu 24.04 recién creado (Hetzner) para el pipeline.
#
# Uso, como root en la caja nueva:
#     bash provisionar_vps.sh <IP_o_nada>
#
# Antes de correrlo hay que dejar en /root/ dos archivos:
#     /root/sad_col_deploy_key   (llave privada read-only del repo)
#     /root/sad_col.env          (el .env del pipeline, con secretos)
#
# Lo que hace, en orden, y todo idempotente:
#   1. paquetes del sistema
#   2. usuario `hermes` (los jobs NO corren como root) + zona horaria UTC-4
#   3. Hermes Agent instalado para ese usuario
#   4. clon del repo privado en /opt/sad-col
#   5. .env con permisos 600
#   6. skills + jobs de cron (deploy/bootstrap.sh + deploy/instalar_jobs.sh)
#   7. cortafuegos: solo SSH
#
# Lo que NO hace: configurar el modelo. Eso se hace después con
# `hermes model` (o `hermes config set`), porque requiere la llave del gateway.
# =============================================================================
set -euo pipefail

REPO="git@github.com:danabecerra-boop/sad-col.git"
DEST="/opt/sad-col"
USUARIO="hermes"
ZONA="America/Santo_Domingo"
LLAVE="/root/sad_col_deploy_key"
ENV_FILE="/root/sad_col.env"

log()  { printf '\n\033[1;36m==> %s\033[0m\n' "$*"; }
ok()   { printf '  \033[32m✓\033[0m %s\n' "$*"; }
warn() { printf '  \033[33m⚠\033[0m %s\n' "$*"; }
die()  { printf '\n\033[1;31mERROR: %s\033[0m\n' "$*" >&2; exit 1; }

[ "$(id -u)" = "0" ] || die "correr como root (sudo -i)"
[ -f "$LLAVE" ]      || die "falta $LLAVE (llave de despliegue del repo)"
[ -f "$ENV_FILE" ]   || die "falta $ENV_FILE (el .env del pipeline)"

log "1/7 · paquetes del sistema"
export DEBIAN_FRONTEND=noninteractive
apt-get update -qq
apt-get install -y -qq python3 python3-venv python3-pip python3-yaml git curl openssl \
                     rsync ca-certificates ufw tzdata cron >/dev/null
ok "python3 $(python3 -V 2>&1 | awk '{print $2}'), git, curl, ufw"

log "2/7 · usuario y zona horaria"
if ! id "$USUARIO" >/dev/null 2>&1; then
  adduser --disabled-password --gecos "" "$USUARIO" >/dev/null
  ok "usuario $USUARIO creado"
else
  ok "usuario $USUARIO ya existe"
fi
ln -sf "/usr/share/zoneinfo/$ZONA" /etc/localtime
echo "$ZONA" > /etc/timezone
ok "zona horaria: $ZONA ($(date '+%H:%M %z'))"

log "3/7 · Hermes Agent"
if sudo -u "$USUARIO" bash -lc 'command -v hermes' >/dev/null 2>&1; then
  ok "hermes ya instalado: $(sudo -u "$USUARIO" bash -lc 'hermes --version' 2>/dev/null | head -1)"
else
  sudo -u "$USUARIO" bash -lc 'curl -fsSL https://hermes-agent.nousresearch.com/install.sh | bash' \
    || die "falló la instalación de Hermes"
  ok "hermes instalado"
fi
# El planificador de Hermes usa el cron del sistema para los jobs de script.
systemctl enable --now cron >/dev/null 2>&1 || true

log "4/7 · clon del repo privado"
if [ -d "$DEST/.git" ]; then
  git -C "$DEST" pull --ff-only >/dev/null && ok "repo actualizado en $DEST"
else
  mkdir -p "$(dirname "$DEST")"
  GIT_SSH_COMMAND="ssh -i $LLAVE -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new" \
    git clone "$REPO" "$DEST" >/dev/null
  ok "repo clonado en $DEST"
fi
chown -R "$USUARIO:$USUARIO" "$DEST"

log "5/7 · secretos"
install -m 600 -o "$USUARIO" -g "$USUARIO" "$ENV_FILE" "$DEST/.env"
# La credencial de Google (Search Console) es un archivo aparte, no una variable.
if [ -f /root/ga4-credentials.json ]; then
  install -m 600 -o "$USUARIO" -g "$USUARIO" /root/ga4-credentials.json "/home/$USUARIO/ga4-credentials.json"
  ok "credencial de Google instalada"
else
  warn "no hay /root/ga4-credentials.json: el planificador correrá sin Search Console"
fi
mkdir -p "$DEST/data/drafts" "$DEST/data/inbox" "$DEST/logs"
chown -R "$USUARIO:$USUARIO" "$DEST/data" "$DEST/logs"
ok ".env en $DEST/.env (600, dueño $USUARIO)"

log "6/7 · skills y jobs"
sudo -u "$USUARIO" bash -lc "cd $DEST && bash deploy/bootstrap.sh" || warn "bootstrap con avisos"
sudo -u "$USUARIO" bash -lc "cd $DEST && bash deploy/instalar_jobs.sh" || warn "instalador de jobs con avisos"
ok "jobs registrados (ver: sudo -u $USUARIO hermes cron list)"

log "7/7 · cortafuegos"
ufw --force reset >/dev/null 2>&1 || true
ufw default deny incoming >/dev/null
ufw default allow outgoing >/dev/null
ufw allow 22/tcp comment 'ssh' >/dev/null
# El 22 está filtrado desde la red de trabajo de la owner; el 2222 es la vía de entrada.
ufw allow 2222/tcp comment 'ssh alt' >/dev/null
ufw --force enable >/dev/null
ok "22 y 2222 abiertos (el 22 está filtrado en la red de origen)"

cat <<FIN

======================================================================
  VPS listo para SAD Colombia
======================================================================
  Proyecto : $DEST
  Usuario  : $USUARIO
  Pendiente: configurar el modelo del gateway

    sudo -u $USUARIO -i
    hermes model                     # elegir proveedor/modelo
    hermes doctor                    # comprobar que responde
    cd $DEST && bash bin/py scripts/pre_vuelo.py
    cd $DEST && bash bin/py scripts/pipeline.py --estado
    hermes cron list

  El pipeline arranca apagado en publicación si el .env trae
  SAD_COL_AUTOPUBLICAR_HASTA=NUNCA (solo borradores).
======================================================================
FIN
