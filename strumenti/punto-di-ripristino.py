#!/usr/bin/env python3
"""Punti di ripristino del sito: un'etichetta su GitHub e un pacchetto sul computer.

Prima di un aggiornamento rischioso:
    python3 strumenti/punto-di-ripristino.py --pubblica

Cosa fa:
- crea l'etichetta punto-AAAAMMGG-HHMM sul commit attuale;
- salva nella cartella sorella «punti-di-ripristino/» un pacchetto git completo
  (tutti i rami e le etichette), leggibile anche senza Internet;
- con --pubblica manda l'etichetta su GitHub, cosi' il punto e' anche online;
- tiene gli ultimi 10 pacchetti e cancella i piu' vecchi.

Per rimettere il sito a quel punto:
    git clone ../punti-di-ripristino/punto-AAAAMMGG-HHMM.bundle sito-ripristino
    git -C sito-ripristino switch --detach punto-AAAAMMGG-HHMM

Con --installa-aggancio mette in .git/hooks/pre-push l'aggancio che salva un
pacchetto locale prima di ogni push (va fatto una volta su ogni computer).

Solo libreria standard di Python. Autore: Danilo D'Auria - licenza MIT.
"""
import os
import subprocess
import sys
import time

QUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(QUI)
PUNTI = os.path.join(os.path.dirname(REPO), "punti-di-ripristino")
AGGANCIO = os.path.join(QUI, "agganci", "pre-push")
TENERE = 10


def git(*argomenti):
    """Esegue git nel repository e restituisce l'uscita, senza stamparla."""
    esito = subprocess.run(["git"] + list(argomenti), cwd=REPO,
                           stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                           text=True)
    if esito.returncode != 0:
        raise RuntimeError("git %s: %s" % (" ".join(argomenti), esito.stderr.strip()))
    return esito.stdout.strip()


def nome_etichetta():
    """punto-AAAAMMGG-HHMM; se esiste gia' aggiunge i secondi, poi un contatore."""
    base = "punto-" + time.strftime("%Y%m%d-%H%M")
    esistenti = set(git("tag", "--list", base + "*").split())
    if base not in esistenti:
        return base
    con_secondi = base + "-" + time.strftime("%S")
    if con_secondi not in esistenti:
        return con_secondi
    numero = 2
    while "%s-%d" % (con_secondi, numero) in esistenti:
        numero += 1
    return "%s-%d" % (con_secondi, numero)


def crea_pacchetto(etichetta):
    """Salva tutti i rami e le etichette in un bundle e lo verifica."""
    os.makedirs(PUNTI, exist_ok=True)
    percorso = os.path.join(PUNTI, etichetta + ".bundle")
    git("bundle", "create", percorso, "--all")
    git("bundle", "verify", percorso)
    return percorso


def pulisci():
    """Tiene i pacchetti piu' recenti, cancella i piu' vecchi."""
    if not os.path.isdir(PUNTI):
        return []
    pacchetti = [os.path.join(PUNTI, n) for n in os.listdir(PUNTI)
                 if n.endswith(".bundle")]
    pacchetti.sort(key=os.path.getmtime, reverse=True)
    tolti = pacchetti[TENERE:]
    for percorso in tolti:
        os.remove(percorso)
    return tolti


def installa_aggancio():
    """Copia l'aggancio pre-push in .git/hooks, con fine riga LF."""
    with open(AGGANCIO, "rb") as f:
        contenuto = f.read().replace(b"\r\n", b"\n")
    cartella = os.path.join(REPO, ".git", "hooks")
    os.makedirs(cartella, exist_ok=True)
    destinazione = os.path.join(cartella, "pre-push")
    with open(destinazione, "wb") as f:
        f.write(contenuto)
    try:
        os.chmod(destinazione, 0o755)
    except OSError:
        pass
    print("Aggancio installato in %s" % os.path.relpath(destinazione, REPO))
    print("Da ora, prima di ogni push, un pacchetto locale finisce in %s" % PUNTI)


def main():
    argomenti = sys.argv[1:]
    if "--installa-aggancio" in argomenti:
        installa_aggancio()
        return 0
    if "--aiuto" in argomenti or "-h" in argomenti:
        print(__doc__)
        return 0

    modifiche = git("status", "--porcelain")
    if modifiche:
        print("Attenzione: ci sono modifiche non salvate in un commit.")
        print("Il punto di ripristino contiene solo i commit, non queste modifiche.")

    etichetta = nome_etichetta()
    git("tag", "-a", etichetta, "-m", "Punto di ripristino del " + time.strftime("%d/%m/%Y %H:%M"))
    percorso = crea_pacchetto(etichetta)

    if "--pubblica" in argomenti:
        git("push", "origin", etichetta)
        print("Etichetta pubblicata su GitHub: %s" % etichetta)
    else:
        print("Etichetta creata solo in locale: %s (aggiungi --pubblica per GitHub)" % etichetta)

    tolti = pulisci()
    print("Pacchetto: %s" % percorso)
    if tolti:
        print("Pacchetti vecchi rimossi: %d (restano i %d piu' recenti)" % (len(tolti), TENERE))
    print("Per tornare a questo punto:")
    print("  git clone \"%s\" sito-ripristino" % percorso)
    print("  git -C sito-ripristino switch --detach %s" % etichetta)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except RuntimeError as errore:
        print("Errore: %s" % errore)
        sys.exit(1)
