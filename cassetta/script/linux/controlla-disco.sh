#!/usr/bin/env bash
# NOME: linux/controlla-disco.sh
# TITOLO: Controlla spazio e salute del disco
# CATEGORIA: Diagnosi
# RISCHIO: basso
# DESCRIZIONE: Mostra spazio, inode, dischi collegati e lo stato SMART se disponibile. Solo lettura, non ripara niente.
# USO: bash controlla-disco.sh
# Autore: Danilo D'Auria · licenza MIT · danilodauria.github.io/cassetta/
set -u
echo "--- Spazio ---"
df -h -x tmpfs -x devtmpfs
echo
echo "--- Inode (file esauriti?) ---"
df -i -x tmpfs -x devtmpfs
echo
echo "--- Dischi ---"
lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTS 2>/dev/null || lsblk
echo
if command -v smartctl >/dev/null 2>&1; then
  echo "--- Stato SMART ---"
  for D in /dev/sd? /dev/nvme?n1; do
    [ -b "$D" ] || continue
    echo "== $D"
    sudo smartctl -H "$D" 2>/dev/null | grep -E "SMART overall|result|PASSED|FAILED" || true
  done
  echo "(Se smartctl manca: sudo apt install smartmontools)"
else
  echo "Suggerimento: installate smartmontools per leggere lo stato SMART (sudo apt install smartmontools)."
fi
