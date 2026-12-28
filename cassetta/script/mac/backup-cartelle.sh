#!/usr/bin/env bash
# NOME: mac/backup-cartelle.sh
# TITOLO: Copia documenti e foto su un disco esterno
# CATEGORIA: Backup
# RISCHIO: basso
# DESCRIZIONE: Copia le cartelle personali su un disco esterno con rsync, senza cancellare niente a destinazione.
# USO: bash backup-cartelle.sh /Volumes/NOMEDISCO/backup
# Autore: Danilo D'Auria · licenza MIT · danilodauria.github.io/cassetta/
set -euo pipefail
DEST="${1:-}"
if [ -z "$DEST" ]; then
  echo "Uso: bash backup-cartelle.sh /Volumes/NOME_DISCO/backup"
  echo "I dischi esterni stanno in /Volumes/"
  ls /Volumes 2>/dev/null || true
  exit 1
fi
case "$DEST" in "$HOME"/*) echo "La destinazione non puo' stare dentro la cartella personale."; exit 1 ;; esac
mkdir -p "$DEST"
echo "Copio in $DEST ..."
for CARTELLA in Documents Pictures Desktop Movies Downloads Music; do
  if [ -d "$HOME/$CARTELLA" ]; then
    echo "- $CARTELLA"
    rsync -aH --info=progress2 "$HOME/$CARTELLA/" "$DEST/$CARTELLA/"
  fi
done
echo
echo "Fatto. Espellete il disco dalla barra del Finder prima di staccarlo."
echo "Per la copia automatica: Time Machine (Impostazioni di Sistema > Generali > Time Machine)."
