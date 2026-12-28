#!/usr/bin/env bash
# NOME: mac/pulisci-cache.sh
# TITOLO: Pulisci le cache dell'utente
# CATEGORIA: Ottimizzazione
# RISCHIO: medio
# DESCRIZIONE: Svuota le cache delle applicazioni nella cartella personale (non i file). Chiudete prima le applicazioni aperte.
# USO: bash pulisci-cache.sh
# Autore: Danilo D'Auria · licenza MIT · danilodauria.github.io/cassetta/
set -u
read -r -p "Svuoto le cache delle applicazioni dell'utente. Continuare? [s/N] " R
case "$R" in s|S) ;; *) echo "Annullato."; exit 0 ;; esac
echo "Svuoto ~/Library/Caches ..."
rm -rf "$HOME/Library/Caches/"* 2>/dev/null || true
if command -v brew >/dev/null 2>&1; then
  echo "Pulisco le cache di Homebrew..."
  brew cleanup --prune=all
fi
echo
echo "Fatto. Lo spazio libero si vede in: Impostazioni di Sistema > Generali > Archiviazione."
echo "Non svuotate ~/Library se non sapete cosa c'e' dentro: contiene anche dati delle app."
