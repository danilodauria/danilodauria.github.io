#!/usr/bin/env bash
# NOME: linux/ripara-rete.sh
# TITOLO: Riavvia la rete e svuota la cache DNS
# CATEGORIA: Rete
# RISCHIO: basso
# DESCRIZIONE: Riavvia NetworkManager o systemd-networkd, svuota la cache DNS e mostra indirizzi e rotte. La connessione cade per pochi secondi.
# USO: sudo bash ripara-rete.sh
# Autore: Danilo D'Auria · licenza MIT · danilodauria.github.io/cassetta/
set -u
if [ "$(id -u)" -ne 0 ]; then
  echo "Serve amministratore: sudo bash $0"
  exit 1
fi
if systemctl is-active --quiet NetworkManager 2>/dev/null; then
  echo "Riavvio NetworkManager..."
  systemctl restart NetworkManager
elif systemctl is-active --quiet systemd-networkd 2>/dev/null; then
  echo "Riavvio systemd-networkd..."
  systemctl restart systemd-networkd
else
  echo "Nessun gestore di rete automatico trovato: riavviate il PC o controllate la connessione a mano."
fi
if command -v resolvectl >/dev/null 2>&1; then
  resolvectl flush-caches 2>/dev/null || true
fi
echo
echo "--- Indirizzi ---"
ip -brief address 2>/dev/null || ifconfig
echo "--- Rotta predefinita ---"
ip route 2>/dev/null | head -5
echo
echo "Fatto. Se non si naviga: controllate il DNS in /etc/resolv.conf o nelle impostazioni di rete."
