#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Controlla che nessuna slide della presentazione o della lezione esca dallo schermo.

    py -3 strumenti/presentazione/sfori.py      (dalla radice del sito g3)

Apre presentazione/index.html e presentazione/en/index.html e le sei pagine della
lezione (it, en, fr, es, de, ro) in Chromium a 1280×900, con le note del relatore
nascoste e visibili, e misura l'altezza di ogni slide.
Una slide più alta dello schermo è uno sforo: esce con 1 e dice quale.

Autore: Danilo D'Auria · licenza MIT.
"""

import os
import pathlib
import sys

from playwright.sync_api import sync_playwright

RADICE = pathlib.Path(__file__).resolve().parents[2]
PAGINE = ["presentazione/index.html", "presentazione/en/index.html",
          "lezione/index.html", "lezione/en/index.html", "lezione/fr/index.html",
          "lezione/es/index.html", "lezione/de/index.html", "lezione/ro/index.html"]
LARGHEZZA, ALTEZZA = 1280, 900


def chrome():
    """Il Chrome da usare, se c'è; altrimenti quello di Playwright."""
    for dove in (os.environ.get("CHROME"), "/usr/bin/google-chrome",
                 "C:/Program Files/Google/Chrome/Application/chrome.exe",
                 "C:/Program Files (x86)/Google/Chrome/Application/chrome.exe"):
        if dove and os.path.exists(dove):
            return dove
    return None


def misura(pagina):
    return pagina.evaluate("""() => Array.prototype.map.call(document.querySelectorAll('.slide'), (s, i) => ({
        n: i + 1, h: Math.round(s.getBoundingClientRect().height)}))""")


def main():
    problemi = []
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=chrome(), args=["--no-sandbox"])
        for rel in PAGINE:
            dove = RADICE / rel
            if not dove.exists():
                problemi.append(rel + ": pagina mancante")
                continue
            pg = br.new_page(viewport={"width": LARGHEZZA, "height": ALTEZZA})
            pg.goto(dove.as_uri(), wait_until="load")
            for note in (False, True):
                pg.evaluate("v => document.body.classList.toggle('note-visibili', v)", note)
                pg.wait_for_timeout(100)
                misure = misura(pg)
                for m in misure:
                    if m["h"] > ALTEZZA:
                        problemi.append("%s: slide %d (%s) alta %d px, oltre %d px" % (
                            rel, m["n"], "note visibili" if note else "note nascoste", m["h"], ALTEZZA))
                print(rel, "· note", "visibili" if note else "nascoste", "·", len(misure),
                      "slide · massima", max((m["h"] for m in misure), default=0), "px")
            pg.close()
        br.close()
    if problemi:
        print("Sfori trovati:")
        for x in problemi:
            print(" - " + x)
        sys.exit(1)
    print("Nessuno sforo: tutte le slide entro %d px." % ALTEZZA)


if __name__ == "__main__":
    main()
