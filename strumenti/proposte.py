#!/usr/bin/env python3
"""Legge PROPOSTE.md: elenca le migliorie ancora aperte e controlla i codici.

La lista delle migliorie sta in PROPOSTE.md, divisa in sezioni (Fatte, Priorità alta, media,
bassa, Scartate). Ogni voce comincia con un codice fisso, per esempio `A01` o `M03`: così si può
citare in un commit o in un avviso senza confonderla con un'altra.

Uso:
    python3 strumenti/proposte.py              elenca le aperte, dalla priorità più alta
    python3 strumenti/proposte.py --controlla  esce rosso se un codice si ripete o manca

Solo libreria standard di Python. Autore: Danilo D'Auria - licenza MIT.
"""
import os
import re
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
LISTA = os.path.join(os.path.dirname(QUI), "PROPOSTE.md")

SEZIONE = re.compile(r"^## (.+?)\s*$")
VOCE = re.compile(r"^- \[( |x|X)\] ([A-Z]\d{2})\s+(.+)$")


def leggi(percorso=LISTA):
    """Le sezioni del file, ognuna con le sue voci: (titolo, [(codice, fatta, testo)])."""
    sezioni = []
    with open(percorso, encoding="utf-8") as f:
        for riga in f:
            titolo = SEZIONE.match(riga)
            if titolo:
                sezioni.append((titolo.group(1), []))
                continue
            voce = VOCE.match(riga.rstrip("\n"))
            if voce and sezioni:
                sezioni[-1][1].append((voce.group(2), voce.group(1).lower() == "x", voce.group(3)))
    return [s for s in sezioni if s[1]]


def controlla(sezioni):
    """I codici devono essere unici e le voci devono stare sotto una sezione."""
    visti, doppi = {}, []
    for titolo, voci in sezioni:
        for codice, _, _ in voci:
            if codice in visti:
                doppi.append("%s (in «%s» e in «%s»)" % (codice, visti[codice], titolo))
            else:
                visti[codice] = titolo
    for doppio in doppi:
        print("Codice ripetuto: %s" % doppio)
    if not visti:
        print("Nessuna voce trovata in %s: il formato è «- [ ] A01 testo»." % LISTA)
        return 1
    return 1 if doppi else 0


def main():
    sezioni = leggi()
    if "--controlla" in sys.argv[1:]:
        esito = controlla(sezioni)
        if not esito:
            print("Codici delle proposte: %d, nessun doppione." % sum(len(v) for _, v in sezioni))
        return esito

    totale = sum(len(v) for _, v in sezioni)
    aperte = [(t, c, x) for t, v in sezioni if "Scartate" not in t
              for c, fatta, x in v if not fatta]
    fatte = sum(1 for t, v in sezioni if "Scartate" not in t for _, fatta, _ in v if fatta)
    scartate = sum(len(v) for t, v in sezioni if "Scartate" in t)
    print("Migliorie proposte: %d in tutto, %d fatte, %d aperte, %d scartate." %
          (totale, fatte, len(aperte), scartate))
    for titolo, codice, testo in aperte:
        print("  [%s] %s — %s" % (codice, titolo, testo))
    if aperte:
        print("\nLa lista completa, con il motivo e lo stato, è in PROPOSTE.md.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
