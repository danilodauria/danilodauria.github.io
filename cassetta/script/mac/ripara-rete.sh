#!/usr/bin/env bash
# NOME: mac/ripara-rete.sh
# TITOLO: Ripara il DNS e mostra la rete
# CATEGORIA: Rete
# RISCHIO: basso
# DESCRIZIONE: Svuota la cache DNS di macOS, riavvia il servizio dei nomi e mostra servizi e indirizzi di rete.
# USO: bash ripara-rete.sh   (chiede la password di amministratore)
# Autore: Danilo D'Auria · licenza MIT · danilodauria.github.io/cassetta/
set -u
echo "[1/3] Svuoto la cache DNS..."
sudo dscacheutil -flushcache
sudo killall -HUP mDNSResponder 2>/dev/null || true
echo "[2/3] Servizi di rete..."
networksetup -listallnetworkservices
echo "[3/3] Indirizzi..."
ifconfig | grep -E "^[a-z0-9]+:|inet " | head -30
echo
echo "Fatto. Se non si naviga: Impostazioni di Sistema > Rete > Dettagli > DNS, oppure spegnete e riaccendete il Wi-Fi."
