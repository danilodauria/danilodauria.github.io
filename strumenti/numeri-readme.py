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
LINGUE = ["en", "fr", "es", "de", "ro"]
SALTA = {".git", "node_modules", "__pycache__"}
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


def copia_offline():
    """Quante voci ha la lista BASE di sw.js e quanti byte sono davvero (una volta sola)."""
    try:
        with open(os.path.join(REPO, "sw.js"), encoding="utf-8") as f:
            contenuto = f.read()
    except OSError:
        return 0, 0
    blocco = re.search(r"var BASE = \[(.*?)\];", contenuto, re.S)
    if not blocco:
        return 0, 0
    voci = re.findall(r'"([^"]*)"', blocco.group(1))
    visti, totale = set(), 0
    for voce in voci:
        pulita = voce.split("?")[0].split("#")[0]
        if pulita in ("", ".", "./", "index.html"):
            percorso = os.path.join(REPO, "index.html")
            chiave = "index.html"
        elif pulita.endswith("/"):
            percorso, chiave = os.path.join(REPO, pulita + "index.html"), pulita + "index.html"
        else:
            percorso, chiave = os.path.join(REPO, pulita), pulita
        if chiave in visti:
            continue
        visti.add(chiave)
        if os.path.isfile(percorso):
            totale += os.path.getsize(percorso)
    return len(visti), totale


def kb(byte):
    if byte >= 1000000:
        return ("%.2f" % (byte / 1000000.0)).replace(".", ",") + " MB"
    return "%d KB" % round(byte / 1000.0)


def numeri():
    righe = []
    righe.append(("Pagine HTML", str(conta_pagine())))

    elenco = leggi_json("guide/elenco.json") or []
    lingue = max([len(g.get("lingue", [])) for g in elenco] or [0])
    righe.append(("Guide gratuite", "%d, in %d lingue" % (len(elenco), lingue)))

    it = leggi_json("i18n/it.json") or []
    tradotte = []
    for l in LINGUE:
        diz = leggi_json("i18n/%s.json" % l) or {}
        tradotte.append("%d" % len(diz))
    righe.append(("Frasi del sito", "%d, tradotte per lingua: %s" % (len(it), " · ".join(tradotte))))

    progetti = leggi_json("progetti.json") or []
    if isinstance(progetti, dict):              # il file ha una testa (date) e l'elenco dentro
        progetti = progetti.get("progetti") or []
    righe.append(("Progetti pubblici", str(len(progetti))))

    try:
        peso = os.path.getsize(os.path.join(REPO, "index.html"))
    except OSError:
        peso = 0
    righe.append(("Peso di `index.html`", kb(peso)))

    voci, byte = copia_offline()
    righe.append(("Copia offline (`sw.js`)", "%d voci, %s" % (voci, kb(byte))))

    righe.append(("Script in `strumenti/`", str(conta_file("strumenti", ".py"))))
    righe.append(("Robot di GitHub Actions", str(conta_file(".github/workflows", ".yml"))))
    righe.append(("File nel repository", str(file_tracciati())))
    return righe


def blocco(righe):
    fuori = [INIZIO, "| Cosa | Quanti |", "|---|---|"]
    fuori += ["| %s | %s |" % (a, b) for a, b in righe]
    fuori.append(FINE)
    return "\n".join(fuori)


def main():
    if not os.path.isfile(README):
        print("README.md non trovato: niente da fare.")
        return 1
    with open(README, encoding="utf-8") as f:
        testo = f.read()
    if INIZIO not in testo or FINE not in testo:
        print("README.md: mancano i segnaposto %s … %s" % (INIZIO, FINE))
        return 1
    nuovo = re.sub(re.escape(INIZIO) + r".*?" + re.escape(FINE), lambda _: blocco(numeri()), testo, count=1, flags=re.S)
    if nuovo == testo:
        print("Numeri del README: niente da cambiare.")
        return 0
    with open(README, "w", encoding="utf-8") as f:
        f.write(nuovo)
    print("Numeri del README aggiornati.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
