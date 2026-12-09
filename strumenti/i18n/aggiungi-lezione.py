#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Aggiunge titoli e note della videolezione alle traduzioni del sito.

    py -3 strumenti/i18n/aggiungi-lezione.py

Legge  i18n/lezione.tsv      (italiano|en|fr|es|de|ro, una frase per riga)
Scrive i18n/it.json          (aggiunge le frasi italiane che mancano)
Scrive i18n/fonti/<l>.tsv    (accoda <sha1-6>\t<traduzione>, senza duplicati)

I codici sono gli stessi di componi.py: sha1(frase italiana)[:6].
Dopo questo script si lancia componi.py, che compila i dizionari.

Autore: Danilo D'Auria · MIT.
"""

import hashlib
import json
import pathlib

QUI = pathlib.Path(__file__).resolve().parent
I18N = QUI.parents[1] / "i18n"
LINGUE = ["en", "fr", "es", "de", "ro"]
SORGENTE = I18N / "lezione.tsv"


def leggi():
    righe = []
    testo = SORGENTE.read_text(encoding="utf-8")
    for numero, riga in enumerate(testo.splitlines(), start=1):
        riga = riga.strip()
        if not riga or riga.startswith("#"):
            continue
        pezzi = [p.strip() for p in riga.split("|")]
        if len(pezzi) != 6:
            raise SystemExit("Riga " + str(numero) + ": " + str(len(pezzi)) + " colonne invece di 6")
        righe.append(dict(zip(["it"] + LINGUE, pezzi)))
    return righe


def main():
    if not SORGENTE.exists():
        raise SystemExit("Manca " + str(SORGENTE))

    righe = leggi()
    chiavi = json.loads((I18N / "it.json").read_text(encoding="utf-8"))
    nuove = [r["it"] for r in righe if r["it"] not in chiavi]
    if nuove:
        chiavi.extend(nuove)
        (I18N / "it.json").write_text(
            json.dumps(sorted(chiavi), ensure_ascii=False, indent=0), encoding="utf-8"
        )
    print("frasi lette:", len(righe), "· nuove in it.json:", len(nuove))

    for lingua in LINGUE:
        file_tsv = I18N / "fonti" / (lingua + ".tsv")
        testo = file_tsv.read_text(encoding="utf-8") if file_tsv.exists() else ""

        presenti = set()
        for riga in testo.splitlines():
            if riga.strip() and not riga.startswith("#"):
                presenti.add(riga.split("\t")[0].strip())

        aggiunte = []
        for r in righe:
            codice = hashlib.sha1(r["it"].encode("utf-8")).hexdigest()[:6]
            if codice in presenti:
                continue
            traduzione = "=" if r[lingua] == r["it"] else r[lingua]
            aggiunte.append(codice + "\t" + traduzione)
            presenti.add(codice)

        if aggiunte:
            with file_tsv.open("w", encoding="utf-8") as f:
                f.write(testo)
                if testo and not testo.endswith("\n"):
                    f.write("\n")
                for riga in aggiunte:
                    f.write(riga + "\n")
        print(lingua, "· righe aggiunte:", len(aggiunte))


if __name__ == "__main__":
    main()
