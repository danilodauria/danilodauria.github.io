#!/usr/bin/env bash
# NOME: linux/aggiorna-tutto.sh
# TITOLO: Aggiorna il sistema e i programmi
# CATEGORIA: Aggiornamenti
# RISCHIO: basso
# DESCRIZIONE: Aggiorna Debian o Ubuntu con apt, poi Snap e Flatpak se presenti. Non tocca i file personali.
# USO: sudo bash aggiorna-tutto.sh
# Autore: Danilo D'Auria · licenza MIT · danilodauria.github.io/cassetta/
set -euo pipefail
if [ "$(id -u)" -ne 0 ]; then
  echo "Serve amministratore: sudo bash $0"
  exit 1
fi
echo "[1/3] apt..."
apt-get update
DEBIAN_FRONTEND=noninteractive apt-get full-upgrade -y
echo "[2/3] Snap (se presente)..."
if command -v snap >/dev/null 2>&1; then snap refresh || true; fi
echo "[3/3] Flatpak (se presente)..."
if command -v flatpak >/dev/null 2>&1; then flatpak update -y || true; fi
echo
echo "Fatto. Riavviate se e' stato aggiornato il kernel (controllate con: needrestart)."
