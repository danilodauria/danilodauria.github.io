#!/usr/bin/env bash
# NOME: linux/raccogli-info.sh
# TITOLO: Raccogli le informazioni del PC
# CATEGORIA: Diagnosi
# RISCHIO: basso
# DESCRIZIONE: Salva nella cartella personale un rapporto con sistema, memoria, dischi, rete e servizi in errore. Non modifica niente.
# USO: bash raccogli-info.sh
# Autore: Danilo D'Auria · licenza MIT · danilodauria.github.io/cassetta/
set -u
RAPPORTO="$HOME/report-pc-$(hostname)-$(date +%F).txt"
{
  echo "=== RAPPORTO PC DEL $(date) ==="
  echo; echo "--- SISTEMA ---"
  (lsb_release -a 2>/dev/null || cat /etc/os-release) | head -8
  uname -a
  echo; echo "--- MEMORIA ---"
  free -h
  echo; echo "--- DISCHI ---"
  df -h -x tmpfs -x devtmpfs
  lsblk -o NAME,SIZE,FSTYPE,MOUNTPOINTS 2>/dev/null
  echo; echo "--- RETE ---"
  ip -brief address 2>/dev/null
  ip route 2>/dev/null
  echo; echo "--- SERVIZI IN ERRORE ---"
  systemctl --failed --no-pager 2>/dev/null
  echo; echo "--- ULTIMI ERRORI DEL SISTEMA ---"
  journalctl -p 3 -b --no-pager 2>/dev/null | tail -30
} > "$RAPPORTO" 2>&1
echo "Fatto. Rapporto salvato in: $RAPPORTO"
echo "Condividetelo solo con chi vi aiuta: contiene nome del PC e indirizzi di rete locali."
