#!/usr/bin/env bash
# NOME: linux/ripara-sistema.sh
# TITOLO: Ripara i pacchetti e gli aggiornamenti interrotti
# CATEGORIA: Riparazione
# RISCHIO: medio
# DESCRIZIONE: Sblocca dpkg, ripara le dipendenze rotte e riallinea gli aggiornamenti su Debian e Ubuntu. Non cancella i dati personali.
# USO: sudo bash ripara-sistema.sh
# Autore: Danilo D'Auria · licenza MIT · danilodauria.github.io/cassetta/
set -euo pipefail
if [ "$(id -u)" -ne 0 ]; then
  echo "Serve amministratore: sudo bash $0"
  exit 1
fi
echo "[1/4] Sblocco eventuali pacchetti interrotti (dpkg)..."
dpkg --configure -a || true
echo "[2/4] Riparo le dipendenze rotte..."
apt-get -f install -y
echo "[3/4] Aggiorno l'elenco dei pacchetti..."
apt-get update
echo "[4/4] Controllo i servizi in errore..."
systemctl --failed --no-pager || true
echo
echo "Fatto. Se un servizio e' in errore, di solito si ripara con: sudo systemctl restart NOME"
echo "Per il disco, avviate il PC da una chiavetta e usate fsck (vedi la guida PDF)."
