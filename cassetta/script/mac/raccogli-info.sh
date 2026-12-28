#!/usr/bin/env bash
# NOME: mac/raccogli-info.sh
# TITOLO: Raccogli le informazioni del Mac
# CATEGORIA: Diagnosi
# RISCHIO: basso
# DESCRIZIONE: Salva sul Desktop un rapporto con macOS, hardware, dischi e Homebrew. Non modifica niente.
# USO: bash raccogli-info.sh   (su macOS)
# Autore: Danilo D'Auria · licenza MIT · danilodauria.github.io/cassetta/
set -u
DESKTOP="$HOME/Desktop"
RAPPORTO="$DESKTOP/report-mac-$(hostname -s)-$(date +%F).txt"
{
  echo "=== RAPPORTO MAC DEL $(date) ==="
  echo; echo "--- SISTEMA ---"
  sw_vers
  uname -m
  echo; echo "--- HARDWARE ---"
  system_profiler SPHardwareDataType 2>/dev/null | sed -n '1,20p'
  echo; echo "--- DISCHI ---"
  diskutil list
  df -h
  echo; echo "--- RETE ---"
  ifconfig | grep -E "^[a-z0-9]+:|inet " | head -30
  echo; echo "--- HOMEBREW ---"
  if command -v brew >/dev/null 2>&1; then brew doctor 2>&1 | head -40; else echo "Homebrew non installato."; fi
} > "$RAPPORTO" 2>&1
echo "Fatto. Rapporto salvato in: $RAPPORTO"
