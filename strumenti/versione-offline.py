#!/usr/bin/env python3
"""Calcola da sé la versione della copia offline di sw.js, leggendola dall'elenco BASE.

sw.js tiene una copia dei file del sito per quando manca Internet. La versione (VERSIONE) è
il nome della cassetta in cui il browser mette quella copia: finché resta la stessa, il browser
non si accorge che i file sono cambiati e continua a servire quelli vecchi. Prima andava alzata
a mano, e ci si dimenticava. Qui è l'impronta dell'elenco BASE: cambia quando cambia l'elenco,
e solo allora.

Lo esegue GitHub Actions (progetti.yml) dopo versioni-schede.py. Si può lanciare a mano:
    python3 strumenti/versione-offline.py
Solo libreria standard di Python. Autore: Danilo D'Auria - licenza MIT.
"""
import hashlib
import os
import re

QUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(QUI)
SERVICE = os.path.join(REPO, "sw.js")

RIGA_VERSIONE = r'var VERSIONE = "[^"]*";'


def elenco_offline(testo):
    """I nomi elencati in BASE, nell'ordine in cui stanno."""
    blocco = re.search(r"var BASE = \[(.*?)\];", testo, re.S)
    if not blocco:
        return None
    return re.findall(r'"([^"]*)"', blocco.group(1))


def impronta(elenco):
    """Otto caratteri che dipendono solo dai nomi elencati: stessa lista, stessa versione."""
    return "dd-" + hashlib.sha1("\n".join(elenco).encode("utf-8")).hexdigest()[:8]


def main():
    with open(SERVICE, encoding="utf-8") as f:
        testo = f.read()

    elenco = elenco_offline(testo)
    if not elenco:
        print("sw.js: non trovo la lista BASE (o è vuota): la versione non è stata toccata.")
        return 1

    nuova = impronta(elenco)
    attuale = re.search(r'var VERSIONE = "([^"]*)"', testo)
    if attuale and attuale.group(1) == nuova:
        print("Versione della copia offline già giusta: %s (%d file nella lista)."
              % (nuova, len(elenco)))
        return 0

    nuovo, quante = re.subn(RIGA_VERSIONE, 'var VERSIONE = "%s";' % nuova, testo, count=1)
    if not quante:
        print("sw.js: non trovo la riga «var VERSIONE = ...»: la versione non è stata toccata.")
        return 1

    with open(SERVICE, "w", encoding="utf-8") as f:
        f.write(nuovo)
    print("Versione della copia offline: %s → %s (%d file nella lista)."
          % (attuale.group(1) if attuale else "?", nuova, len(elenco)))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
