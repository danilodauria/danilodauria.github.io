#!/usr/bin/env bash
# NOME: linux/pulisci-sistema.sh
# TITOLO: Pulisci pacchetti, log e cache
# CATEGORIA: Ottimizzazione
# RISCHIO: medio
# DESCRIZIONE: Toglie i pacchetti non piu' usati, la cache di apt, i log vecchi e le anteprime. Non tocca documenti e foto.
# USO: sudo bash pulisci-sistema.sh
# Autore: Danilo D'Auria · licenza MIT · danilodauria.github.io/cassetta/
set -euo pipefail
if [ "$(id -u)" -ne 0 ]; then
  echo "Serve amministratore: sudo bash $0"
  exit 1
fi
read -r -p "Cancello solo pacchetti inutilizzati, cache e log vecchi. Continuare? [s/N] " R
case "$R" in s|S) ;; *) echo "Annullato."; exit 0 ;; esac
echo "[1/4] Pacchetti orfani..."
apt-get autoremove --purge -y
echo "[2/4] Cache dei pacchetti..."
apt-get clean
echo "[3/4] Log piu' vecchi di 14 giorni..."
journalctl --vacuum-time=14d || true
echo "[4/4] Cache e anteprime dell'utente..."
rm -rf "$HOME/.cache/thumbnails/"* "$HOME/.cache/mozilla/firefox/"*/cache2 2>/dev/null || true
if command -v flatpak >/dev/null 2>&1; then flatpak uninstall --unused -y || true; fi
echo
echo "Fatto. Per vedere lo spazio libero: df -h"
