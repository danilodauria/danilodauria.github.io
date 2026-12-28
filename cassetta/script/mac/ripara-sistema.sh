#!/usr/bin/env bash
# NOME: mac/ripara-sistema.sh
# TITOLO: Verifica il disco di avvio (Primo soccorso)
# CATEGORIA: Riparazione
# RISCHIO: medio
# DESCRIZIONE: Esegue Primo soccorso (diskutil verifyVolume) sul disco di avvio e mostra gli errori recenti del sistema.
# USO: bash ripara-sistema.sh   (chiede la password di amministratore)
# Autore: Danilo D'Auria · licenza MIT · danilodauria.github.io/cassetta/
set -u
echo "[1/2] Primo soccorso sul disco di avvio (sola lettura)..."
sudo diskutil verifyVolume /
echo
echo "[2/2] Errori recenti del sistema (ultimi 30 minuti)..."
log show --last 30m --predicate 'messageType == error' --style compact 2>/dev/null | tail -20
echo
echo "Fatto. Per riparare davvero: riavviate in Recupero (Mela + R all'avvio) > Utility Disco > Primo soccorso."
echo "Prima di qualunque riparazione, fate un backup con Time Machine."
