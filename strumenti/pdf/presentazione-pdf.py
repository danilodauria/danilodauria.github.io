#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Libretto in PDF della presentazione, per chi partecipa: una slide per pagina A4
orizzontale, con le note del relatore. Italiano e inglese.

Uso: python3 strumenti/pdf/presentazione-pdf.py URL_DEL_SITO CARTELLA_USCITA [--sempre]
Rifà i PDF solo se la presentazione è cambiata (impronta in CARTELLA_USCITA/presentazione-impronta.txt);
--sempre li rifà comunque. Lo esegue GitHub Actions (.github/workflows/pdf.yml).

Autore: Danilo D'Auria · licenza MIT.
"""

import hashlib
import os
import sys
import time

from playwright.sync_api import sync_playwright
from accessibile import finisci

URL, OUT = sys.argv[1].rstrip("/"), sys.argv[2]
SEMPRE = "--sempre" in sys.argv
CHROME = os.environ.get("CHROME") or (os.path.exists("/usr/bin/google-chrome") and "/usr/bin/google-chrome") or None
REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
PAGINE = [("presentazione/index.html", "Danilo_DAuria_Presentazione.pdf"),
          ("presentazione/en/index.html", "Danilo_DAuria_Presentazione_EN.pdf")]
SORGENTI = [os.path.join(REPO, "presentazione", "index.html"),
            os.path.join(REPO, "presentazione", "en", "index.html"),
            os.path.join(REPO, "strumenti", "comune", "slide.py"),
            os.path.abspath(__file__)]

os.makedirs(OUT, exist_ok=True)
IMPRONTA = hashlib.sha256(b"".join(open(f, "rb").read() for f in SORGENTI if os.path.exists(f))).hexdigest()
FILE_IMPRONTA = os.path.join(OUT, "presentazione-impronta.txt")

if not SEMPRE and os.path.exists(FILE_IMPRONTA) and open(FILE_IMPRONTA, encoding="utf-8").read().strip() == IMPRONTA \
        and all(os.path.exists(os.path.join(OUT, nome)) for _, nome in PAGINE):
    print("PDF della presentazione già aggiornati: nessuna novità.")
    sys.exit(0)

with sync_playwright() as p:
    br = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"])
    for rel, nome in PAGINE:
        if not os.path.exists(os.path.join(REPO, rel)):
            print("Salto " + rel + ": pagina mancante")
            continue
        pg = br.new_page(viewport={"width": 1280, "height": 900})
        pg.goto(URL + "/" + rel.lstrip("/"), wait_until="load")
        titolo = pg.title()
        time.sleep(0.5)
        # Una slide per pagina A4 orizzontale: la stessa proporzione dello schermo 1280×900.
        pg.add_style_tag(content="@media print{.slide{zoom:0.75}}")
        destinazione = os.path.join(OUT, nome)
        pg.pdf(path=destinazione, prefer_css_page_size=True, print_background=True, tagged=True, outline=True)
        pg.close()
        finisci(destinazione, titolo, argomento="Presentazione del sito Danilo D'Auria · Tecnologia Gentile",
                parole="presentazione, Tecnologia Gentile, Danilo D'Auria", lingua="en" if "/en/" in rel else "it")
        print("Scritto: " + destinazione)
    br.close()

open(FILE_IMPRONTA, "w", encoding="utf-8").write(IMPRONTA + "\n")
