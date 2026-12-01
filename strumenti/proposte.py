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
# Una voce può continuare sulle righe dopo, rientrate di qualche spazio: fanno parte del testo.
CONTINUAZIONE = re.compile(r"^\s+\S")


def leggi(percorso=LISTA):
    """Le sezioni del file, ognuna con le sue voci: (titolo, [(codice, fatta, testo)]).

    Il testo di una voce è tutto quello che segue il codice, righe di continuazione comprese
    (unite con uno spazio): così un elenco non perde mai la seconda metà di una voce.
    """
    sezioni = []
    corrente = None
    with open(percorso, encoding="utf-8") as f:
        for riga in f:
            riga = riga.rstrip("\n")
            titolo = SEZIONE.match(riga)
            if titolo:
                sezioni.append((titolo.group(1), []))
                corrente = None
                continue
            voce = VOCE.match(riga)
            if voce and sezioni:
                corrente = [voce.group(2), voce.group(1).lower() == "x", [voce.group(3).strip()]]
                sezioni[-1][1].append(corrente)
                continue
            if corrente and CONTINUAZIONE.match(riga):
                corrente[2].append(riga.strip())
                continue
            corrente = None
    return [(titolo, [(codice, fatta, " ".join(righe)) for codice, fatta, righe in voci])
            for titolo, voci in sezioni if voci]


def controlla(sezioni, percorso=LISTA):
    """I codici devono essere unici e nessuna voce deve restare fuori dalle sezioni."""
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
        print("Nessuna voce trovata in %s: il formato è «- [ ] A01 testo»." % percorso)
        return 1
    # Una voce scritta prima della prima sezione non verrebbe letta: il conto deve tornare.
    with open(percorso, encoding="utf-8") as f:
        scritte = sum(1 for riga in f if VOCE.match(riga.rstrip("\n")))
    lette = sum(len(voci) for _, voci in sezioni)
    if scritte != lette:
        print("Voci scritte: %d, voci lette: %d: una voce sta fuori da ogni sezione." % (scritte, lette))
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
    sezione = None
    for titolo, codice, testo in aperte:
        if titolo != sezione:
            print("%s:" % titolo)
            sezione = titolo
        print("  [%s] %s" % (codice, testo))
    if aperte:
        print("\nLa lista completa, con il motivo e lo stato, è in PROPOSTE.md.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
