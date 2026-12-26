#!/usr/bin/env python3
"""Tiene allineati i numeri scritti nel README (pagine, guide, frasi, progetti, pesi, file)
a quello che c'è davvero nel repository. Scrive solo il blocco fra <!--NUMERI--> e
<!--/NUMERI--> e solo se qualcosa è cambiato: un giro a vuoto non produce nessuna modifica.

Lo lancia il controllo settimanale subito dopo l'estrazione delle frasi, così il README non
invecchia da solo; a mano:  python3 strumenti/numeri-readme.py

Autore: Danilo D'Auria · licenza MIT.
"""
import json
import os
import re
import subprocess
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
README = os.path.join(REPO, "README.md")
README_EN = os.path.join(REPO, "README.en.md")
LINGUE = ["en", "fr", "es", "de", "ro"]
SALTA = {".git", "node_modules", "__pycache__", "_carte", "_home"}   # _carte e _home: fogli di lavoro delle anteprime, in .gitignore
INIZIO, FINE = "<!--NUMERI-->", "<!--/NUMERI-->"


def leggi_json(relativo):
    try:
        with open(os.path.join(REPO, relativo), encoding="utf-8") as f:
            return json.load(f)
    except (OSError, ValueError):
        return None


def conta_pagine():
    quante = 0
    for cartella, sottocartelle, nomi in os.walk(REPO):
        sottocartelle[:] = [s for s in sottocartelle if s not in SALTA]
        quante += sum(1 for n in nomi if n.lower().endswith(".html"))
    return quante


def conta_file(cartella, suffisso):
    base = os.path.join(REPO, cartella)
    if not os.path.isdir(base):
        return 0
    quante = 0
    for _, sottocartelle, nomi in os.walk(base):
        sottocartelle[:] = [s for s in sottocartelle if s not in SALTA]
        quante += sum(1 for n in nomi if n.endswith(suffisso))
    return quante


def file_tracciati():
    try:
        esito = subprocess.run(["git", "-C", REPO, "ls-files"], capture_output=True, text=True, check=True)
        elenco = [r for r in esito.stdout.splitlines() if r.strip()]
        if elenco:
            return len(elenco)
    except (OSError, subprocess.CalledProcessError):
        pass
    quante = 0
    for _, sottocartelle, nomi in os.walk(REPO):
        sottocartelle[:] = [s for s in sottocartelle if s not in SALTA]
        quante += len(nomi)
    return quante


def kb(byte):
    if byte >= 1000000:
        return ("%.2f" % (byte / 1000000.0)).replace(".", ",") + " MB"
    return "%d KB" % round(byte / 1000.0)


def dati():
    elenco = leggi_json("guide/elenco.json") or []
    lingue = max([len(g.get("lingue", [])) for g in elenco] or [0])
    it = leggi_json("i18n/it.json") or []
    tradotte = []
    for l in LINGUE:
        diz = leggi_json("i18n/%s.json" % l) or {}
        tradotte.append("%d" % len(diz))
    progetti = leggi_json("progetti.json") or []
    if isinstance(progetti, dict):              # il file ha una testa (date) e l'elenco dentro
        progetti = progetti.get("progetti") or []
    try:
        peso = os.path.getsize(os.path.join(REPO, "index.html"))
    except OSError:
        peso = 0
    # Il peso della copia offline lo misura `controlla-pagine.py`, dove serve davvero
    # (il tetto): qui non si ripete lo stesso conteggio in due posti.
    return {
        "pagine": conta_pagine(),
        "guide": len(elenco),
        "lingue": lingue,
        "frasi": len(it),
        "tradotte": tradotte,
        "progetti": len(progetti),
        "peso": kb(peso),
        "script": conta_file("strumenti", ".py"),
        "robot": conta_file(".github/workflows", ".yml"),
        "file": file_tracciati(),
    }


def numeri():
    d = dati()
    return [
        ("Pagine HTML", str(d["pagine"])),
        ("Guide gratuite", "%d, in %d lingue" % (d["guide"], d["lingue"])),
        ("Frasi del sito", "%d, tradotte per lingua: %s" % (d["frasi"], " · ".join(d["tradotte"]))),
        ("Progetti pubblici", str(d["progetti"])),
        ("Peso di `index.html`", d["peso"]),
        ("Script in `strumenti/`", str(d["script"])),
        ("Robot di GitHub Actions", str(d["robot"])),
        ("File nel repository", str(d["file"])),
    ]


def numeri_en():
    d = dati()
    return [
        ("HTML pages", str(d["pagine"])),
        ("Free guides", "%d, in %d languages" % (d["guide"], d["lingue"])),
        ("Site phrases", "%d, translated per language: %s" % (d["frasi"], " · ".join(d["tradotte"]))),
        ("Public projects", str(d["progetti"])),
        ("Weight of `index.html`", d["peso"]),
        ("Scripts in `strumenti/`", str(d["script"])),
        ("GitHub Actions robots", str(d["robot"])),
        ("Files in the repository", str(d["file"])),
    ]


def blocco(righe, lingua="it"):
    fuori = [INIZIO, "| Item | Count |" if lingua == "en" else "| Cosa | Quanti |", "|---|---|"]
    fuori += ["| %s | %s |" % (a, b) for a, b in righe]
    fuori.append(FINE)
    return "\n".join(fuori)


def aggiorna(percorso, lingua, righe):
    nome = os.path.basename(percorso)
    if not os.path.isfile(percorso):
        print("%s non trovato: niente da fare." % nome)
        return 1
    with open(percorso, encoding="utf-8") as f:
        testo = f.read()
    if INIZIO not in testo or FINE not in testo:
        print("%s: mancano i segnaposto %s … %s" % (nome, INIZIO, FINE))
        return 1
    nuovo = re.sub(re.escape(INIZIO) + r".*?" + re.escape(FINE),
                   lambda _: blocco(righe, lingua), testo, count=1, flags=re.S)
    if nuovo == testo:
        print("Numeri del %s: niente da cambiare." % nome)
        return 0
    with open(percorso, "w", encoding="utf-8") as f:
        f.write(nuovo)
    print("Numeri del %s aggiornati." % nome)
    return 0


def main():
    esito = 0
    esito = max(esito, aggiorna(README, "it", numeri()))
    esito = max(esito, aggiorna(README_EN, "en", numeri_en()))
    return esito


if __name__ == "__main__":
    sys.exit(main())
