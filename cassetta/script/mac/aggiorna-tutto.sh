#!/usr/bin/env bash
# NOME: mac/aggiorna-tutto.sh
# TITOLO: Aggiorna macOS e Homebrew
# CATEGORIA: Aggiornamenti
# RISCHIO: basso
# DESCRIZIONE: Controlla gli aggiornamenti di macOS, aggiorna Homebrew se installato. Non tocca i file personali.
# USO: bash aggiorna-tutto.sh
# Autore: Danilo D'Auria · licenza MIT · danilodauria.github.io/cassetta/
set -u
echo "[1/2] Aggiornamenti di macOS disponibili:"
softwareupdate -l
echo
echo "Per installarli: Impostazioni di Sistema > Generali > Aggiornamento software (oppure: sudo softwareupdate -ia)."
echo
echo "[2/2] Homebrew..."
if command -v brew >/dev/null 2>&1; then
  brew update
  brew upgrade
  brew cleanup
else
  echo "Homebrew non installato: si installa da https://brew.sh (serve la password)."
fi
echo
echo "Fatto."
