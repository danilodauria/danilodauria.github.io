#!/usr/bin/env python3
"""Fotografia del lavoro: dove sei, cosa manca, cosa è pronto.

Uguale sui due computer. Serve per capire in dieci secondi se la copia di Windows 11
e quella di Windows 10 sono allineate, quali progetti hanno la fotografia per il sito
e quali strumenti mancano su questa macchina.

Uso:
    py -3 officina/stato-lavoro.py            (senza rete: niente controlli su GitHub)
    py -3 officina/stato-lavoro.py --rete     (confronta anche con GitHub)

Solo libreria standard. Autore: Danilo D'Auria - licenza MIT.
"""
import json
import os
import shutil
import subprocess
import sys
import tempfile

QUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(QUI)
CON_RETE = "--rete" in sys.argv


def comando(*argomenti, cartella=None):
    """Esegue un comando e restituisce (codice, uscita). Mai da pipe."""
    try:
        with tempfile.TemporaryFile("w+", encoding="utf-8") as fuori, \
                tempfile.TemporaryFile("w+", encoding="utf-8") as dentro:
            esito = subprocess.run(list(argomenti), cwd=cartella or REPO,
                                   stdout=fuori, stderr=dentro)
            fuori.seek(0)
            dentro.seek(0)
            return esito.returncode, (fuori.read() + dentro.read()).strip()
    except FileNotFoundError:
        return 127, "comando non trovato"


def git(*argomenti):
    return comando("git", *argomenti, cartella=REPO)


def riga(titolo):
    print("")
    print("== %s" % titolo)


def main():
    print("Stato del lavoro - sito danilodauria.github.io")
    print("  Cartella: %s" % REPO)

    riga("1. Dove sei")
    codice, ramo = git("rev-parse", "--abbrev-ref", "HEAD")
    if codice != 0:
        print("  Questa cartella non è un repository Git: manca .git")
        return 1
    codice, testa = git("log", "-1", "--date=short", "--pretty=format:%h  %ad  %s")
    print("  Ramo:   %s" % ramo)
    print("  Ultimo: %s" % testa)
    codice, sporco = git("status", "--porcelain")
    modifiche = [r for r in sporco.splitlines() if r.strip()]
    if modifiche:
        print("  Da salvare: %d file" % len(modifiche))
        for voce in modifiche[:8]:
            print("    " + voce)
        if len(modifiche) > 8:
            print("    … e altri %d" % (len(modifiche) - 8))
    else:
        print("  Da salvare: niente, tutto committato")

    if CON_RETE:
        print("  Controllo GitHub…")
        codice, _ = git("fetch", "--quiet", "origin")
        if codice != 0:
            print("  GitHub non risponde (rete o accesso). Il resto funziona lo stesso.")
        else:
            _, indietro = git("rev-list", "--count", "HEAD..origin/main")
            _, avanti = git("rev-list", "--count", "origin/main..HEAD")
            print("  Commit da scaricare: %s   da mandare: %s" % (indietro.strip(), avanti.strip()))
            if indietro.strip() not in ("", "0"):
                print("  → prima di lavorare: git pull --ff-only")
            if avanti.strip() not in ("", "0"):
                print("  → c'è lavoro non ancora su GitHub: git push")

    riga("2. I progetti e le fotografie del sito")
    dati = os.path.join(REPO, "progetti.json")
    if os.path.isfile(dati):
        with open(dati, encoding="utf-8") as file:
            elenco = json.load(file).get("progetti", [])
        for progetto in elenco:
            nome = progetto.get("nome", "")
            jpg = os.path.join(REPO, "immagini", nome + ".jpg")
            webp = os.path.join(REPO, "immagini", nome + ".webp")
            avif = os.path.join(REPO, "immagini", nome + ".avif")
            stato = "".join(["J" if os.path.isfile(jpg) else "-",
                             "W" if os.path.isfile(webp) else "-",
                             "A" if os.path.isfile(avif) else "-"])
            print("  %-22s v%-9s immagini %s" % (nome, progetto.get("versione") or "-", stato))
        print("  (J = jpg, W = webp, A = avif; «---» vuol dire che la scheda non ha fotografia)")
    else:
        print("  progetti.json non trovato")

    riga("3. Gli strumenti di questa macchina")
    for etichetta, argomenti in (("Git", ("git", "--version")),
                                 ("Python (py)", ("py", "-3", "--version")),
                                 ("GitHub CLI", ("gh", "--version"))):
        codice, uscita = comando(*argomenti)
        prima = uscita.splitlines()[0] if uscita else "(nessuna risposta)"
        print("  %-12s %s" % (etichetta, prima if codice == 0 else "MANCA - " + prima))
    codice, _ = comando("gh", "auth", "status")
    print("  Accesso GitHub %s" % ("collegato" if codice == 0 else "da collegare (gh auth login)"))
    browser = percorsi_browser()
    print("  Browser        %s" % (browser[0] if browser else "Chrome o Edge non trovati"))
    print("  Pillow         %s" % ("presente" if pillow() else
                                   "manca (officina/prepara-pc.ps1 lo installa)"))

    riga("4. Cosa fare adesso")
    if modifiche:
        print("  Salva: git add -A ; git commit -m \"...\" ; git push")
    if CON_RETE:
        print("  Allinea: git pull --ff-only (prima di lavorare), git push (prima di cambiare PC)")
    print("  Apri il sito: doppio clic su officina\\avvia-sito.cmd")
    print("  Fotografia per una scheda: py -3 officina/scatta.py NOME URL")
    print("  Guida completa: officina/CONTINUA-DA-QUI.md")
    return 0


def percorsi_browser():
    """Chrome o Edge, dove li mettono gli installatori su Windows."""
    candidati = []
    for variabile in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
        base = os.environ.get(variabile)
        if not base:
            continue
        candidati.append(os.path.join(base, "Google", "Chrome", "Application", "chrome.exe"))
        candidati.append(os.path.join(base, "Microsoft", "Edge", "Application", "msedge.exe"))
    for percorso in candidati:
        if os.path.isfile(percorso):
            return [percorso]
    for nome in ("chrome", "msedge"):
        trovato = shutil.which(nome)
        if trovato:
            return [trovato]
    return []


def pillow():
    """Pillow può stare nella cartella degli strumenti, senza toccare il Python di sistema."""
    for percorso in (os.path.join(QUI, ".strumenti", "python"), None):
        argomenti = ["py", "-3", "-c",
                     "import sys; sys.path.insert(0, r'%s'); import PIL" % percorso
                     if percorso else "import PIL"]
        codice, _ = comando(*argomenti)
        if codice == 0:
            return True
    return False


if __name__ == "__main__":
    sys.exit(main())
