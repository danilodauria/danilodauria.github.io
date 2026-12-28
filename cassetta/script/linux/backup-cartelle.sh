#!/usr/bin/env bash
# NOME: linux/backup-cartelle.sh
# TITOLO: Copia documenti e foto su un disco esterno
# CATEGORIA: Backup
# RISCHIO: basso
# DESCRIZIONE: Copia le cartelle personali su un disco esterno con rsync, senza cancellare niente a destinazione.
# USO: bash backup-cartelle.sh /media/nome/DISCO/backup
# Autore: Danilo D'Auria · licenza MIT · danilodauria.github.io/cassetta/
set -euo pipefail
DEST="${1:-}"
if [ -z "$DEST" ]; then
  echo "Uso: bash backup-cartelle.sh /percorso/del/disco/backup"
  echo "Esempio: bash backup-cartelle.sh /media/$USER/DISCO/backup"
  exit 1
fi
case "$DEST" in "$HOME"/*) echo "La destinazione non puo' stare dentro la cartella personale."; exit 1 ;; esac
mkdir -p "$DEST"
echo "Copio in $DEST ..."
for CARTELLA in Documenti Documents Immagini Pictures Desktop Scrivania Video Videos Download Scaricati Musica Music; do
  if [ -d "$HOME/$CARTELLA" ]; then
    echo "- $CARTELLA"
    rsync -aH --info=progress2 "$HOME/$CARTELLA/" "$DEST/$CARTELLA/"
  fi
done
echo
echo "Fatto. Per scollegare il disco in sicurezza: udisksctl unmount -b /dev/sdX1 (o il pulsante di espulsione)."
