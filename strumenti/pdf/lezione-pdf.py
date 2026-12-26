#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""PDF della lezione, in tutte e sei le lingue: una slide per pagina A4 orizzontale,
con le note del relatore. Italiano, inglese, francese, spagnolo, tedesco e romeno.

Uso: python3 strumenti/pdf/lezione-pdf.py URL_DEL_SITO CARTELLA_USCITA [--sempre]
Rifà i PDF solo se la lezione è cambiata (impronta in CARTELLA_USCITA/lezione-impronta.txt);
--sempre li rifà comunque. Prima di salvare controlla che ogni PDF abbia esattamente una
pagina per slide, con il numero giusto in fondo: se una pagina sfora, il PDF vecchio
resta al suo posto e lo script esce con errore. Lo esegue GitHub Actions (.github/workflows/pdf.yml).

Autore: Danilo D'Auria · licenza MIT.
"""

import hashlib
import os
import re
import sys
import time

from playwright.sync_api import sync_playwright
from pypdf import PdfReader
from accessibile import finisci

URL, OUT = sys.argv[1].rstrip("/"), sys.argv[2]
SEMPRE = "--sempre" in sys.argv
CHROME = os.environ.get("CHROME") or (os.path.exists("/usr/bin/google-chrome") and "/usr/bin/google-chrome") or None
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
LINGUE = ["it", "en", "fr", "es", "de", "ro"]
PAGINE = []
for lingua in LINGUE:
    rel = "lezione/index.html" if lingua == "it" else "lezione/%s/index.html" % lingua
    PAGINE.append((rel, "Danilo_DAuria_Lezione_%s.pdf" % lingua.upper()))
SORGENTI = [os.path.join(REPO, rel) for rel, _ in PAGINE] + [
    os.path.join(REPO, "strumenti", "comune", "slide.py"),
    os.path.abspath(__file__)]

os.makedirs(OUT, exist_ok=True)
IMPRONTA = hashlib.sha256(b"".join(open(f, "rb").read() for f in SORGENTI if os.path.exists(f))).hexdigest()
FILE_IMPRONTA = os.path.join(OUT, "lezione-impronta.txt")

if not SEMPRE and os.path.exists(FILE_IMPRONTA) and open(FILE_IMPRONTA, encoding="utf-8").read().strip() == IMPRONTA \
        and all(os.path.exists(os.path.join(OUT, nome)) for _, nome in PAGINE):
    print("PDF della lezione già aggiornati: nessuna novità.")
    sys.exit(0)


def controlla(percorso, rel):
    """Una pagina per slide, numerata «i / N» in fondo. Torna (True, messaggio) o (False, motivo)."""
    html = open(os.path.join(REPO, rel), encoding="utf-8").read()
    totale = len(re.findall(r'<section class="slide"', html))
    if not totale:
        return False, "nessuna slide trovata in " + rel
    lettore = PdfReader(percorso)
    pagine = len(lettore.pages)
    if pagine != totale:
        return False, "%d pagine per %d slide: qualche slide sfora" % (pagine, totale)
    for i, pagina in enumerate(lettore.pages, 1):
        testo = " ".join((pagina.extract_text() or "").split())
        if not re.search(r"\b%d / %d\b" % (i, totale), testo):
            return False, "pagina %d senza il numero «%d / %d»: la numerazione non torna" % (i, i, totale)
    return True, "%d pagine, una per slide" % totale


with sync_playwright() as p:
    br = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"])
    errori = 0
    for rel, nome in PAGINE:
        if not os.path.exists(os.path.join(REPO, rel)):
            print("Salto " + rel + ": pagina mancante")
            errori += 1
            continue
        pg = br.new_page(viewport={"width": 1280, "height": 900})
        pg.goto(URL + "/" + rel.lstrip("/"), wait_until="load")
        titolo = pg.title()
        time.sleep(0.5)
        prova = os.path.join(OUT, nome + ".prova")
        pg.pdf(path=prova, prefer_css_page_size=True, print_background=True, tagged=True, outline=True)
        pg.close()
        ok, messaggio = controlla(prova, rel)
        if ok:
            destinazione = os.path.join(OUT, nome)
            os.replace(prova, destinazione)
            lingua = "it" if rel == "lezione/index.html" else rel.split("/")[1]
            finisci(destinazione, titolo, argomento="La lezione in slide: una sola visione, i progetti, il patto · danilodauria.github.io",
                    parole="lezione, slide, Tecnologia Gentile, Danilo D'Auria", lingua=lingua)
            print("Scritto: " + destinazione + " (" + messaggio + ")")
        else:
            os.remove(prova)
            print("PDF non salvato, " + nome + ": " + messaggio, file=sys.stderr)
            errori += 1
    br.close()

if errori:
    sys.exit(1)
open(FILE_IMPRONTA, "w", encoding="utf-8").write(IMPRONTA + "\n")
