#!/usr/bin/env python3
"""Punti di ripristino del sito: un'etichetta su GitHub e una copia completa sul computer.

Prima di un aggiornamento rischioso:
    python3 strumenti/punto-di-ripristino.py --pubblica

Cosa fa:
- crea l'etichetta punto-AAAAMMGG-HHMM sul commit attuale;
- salva nella cartella sorella «punti-di-ripristino/» una copia completa dei file
  (zip, circa 21 MB), apribile anche senza Git e senza Internet;
- con --pubblica manda l'etichetta su GitHub: la storia resta online e il punto
  si ritrova anche da un altro computer;
- tiene le ultime 10 copie e cancella le piu' vecchie.

Per rimettere il sito a quel punto:
    unzip ../punti-di-ripristino/punto-AAAAMMGG-HHMM.zip -d sito-ripristino
oppure, in un clone del repository:
    git switch --detach punto-AAAAMMGG-HHMM

Con --installa-aggancio mette in .git/hooks/pre-push l'aggancio che salva una
copia locale prima di ogni push (va fatto una volta su ogni computer).

Solo libreria standard di Python. Autore: Danilo D'Auria - licenza MIT.
"""
import os
import subprocess
import sys
import tempfile
import time

QUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(QUI)
PUNTI = os.environ.get("SITO_PUNTI") or os.path.join(os.path.dirname(REPO), "punti-di-ripristino")
AGGANCIO = os.path.join(QUI, "agganci", "pre-push")
TENERE = 10


def git(*argomenti, cattura=False):
    """Esegue git nel repository. Le uscite passano da file, mai da pipe."""
    comando = ["git"] + list(argomenti)
    if not cattura:
        esito = subprocess.run(comando, cwd=REPO,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if esito.returncode != 0:
            raise RuntimeError("git %s non riuscito" % " ".join(argomenti))
        return ""
    with tempfile.TemporaryFile("w+", encoding="utf-8") as fuori, \
            tempfile.TemporaryFile("w+", encoding="utf-8") as dentro:
        esito = subprocess.run(comando, cwd=REPO, stdout=fuori, stderr=dentro)
        fuori.seek(0)
        dentro.seek(0)
        uscita = fuori.read()
        errore = dentro.read()
    if esito.returncode != 0:
        raise RuntimeError("git %s: %s" % (" ".join(argomenti), errore.strip()))
    return uscita.strip()


def nome_etichetta():
    """punto-AAAAMMGG-HHMM; se esiste gia' aggiunge i secondi, poi un contatore."""
    base = "punto-" + time.strftime("%Y%m%d-%H%M")
    esistenti = set(git("tag", "--list", base + "*", cattura=True).split())
    if base not in esistenti:
        return base
    con_secondi = base + "-" + time.strftime("%S")
    if con_secondi not in esistenti:
        return con_secondi
    numero = 2
    while "%s-%d" % (con_secondi, numero) in esistenti:
        numero += 1
    return "%s-%d" % (con_secondi, numero)


def crea_istantanea(etichetta):
    """Salva tutti i file del commit attuale in uno zip, senza la storia di Git."""
    os.makedirs(PUNTI, exist_ok=True)
    percorso = os.path.join(PUNTI, etichetta + ".zip")
    git("archive", "--format=zip", "-o", percorso, "HEAD")
    if not os.path.isfile(percorso):
        raise RuntimeError("istantanea non creata: %s" % percorso)
    return percorso


def pulisci():
    """Tiene le istantanee piu' recenti, cancella le piu' vecchie."""
    if not os.path.isdir(PUNTI):
        return []
    copie = [os.path.join(PUNTI, n) for n in os.listdir(PUNTI)
             if n.endswith(".zip")]
    copie.sort(key=os.path.getmtime, reverse=True)
    tolte = copie[TENERE:]
    for percorso in tolte:
        os.remove(percorso)
    return tolte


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
    print("Da ora, prima di ogni push, una copia finisce in %s" % PUNTI)


def main():
    argomenti = sys.argv[1:]
    if "--installa-aggancio" in argomenti:
        installa_aggancio()
        return 0
    if "--aiuto" in argomenti or "-h" in argomenti:
        print(__doc__)
        return 0

    modifiche = git("status", "--porcelain", cattura=True)
    if modifiche:
        print("Attenzione: ci sono modifiche non salvate in un commit.")
        print("L'istantanea contiene solo i file del commit, non queste modifiche.")

    etichetta = nome_etichetta()
    git("tag", "-a", etichetta, "-m", "Punto di ripristino del " + time.strftime("%d/%m/%Y %H:%M"))
    percorso = crea_istantanea(etichetta)

    if "--pubblica" in argomenti:
        git("push", "origin", etichetta, cattura=True)
        print("Etichetta pubblicata su GitHub: %s" % etichetta)
    else:
        print("Etichetta creata solo in locale: %s (aggiungi --pubblica per GitHub)" % etichetta)

    tolte = pulisci()
    print("Copia completa: %s (%.1f MB)" % (percorso, os.path.getsize(percorso) / 1048576.0))
    if tolte:
        print("Copie vecchie rimosse: %d (restano le %d piu' recenti)" % (len(tolte), TENERE))
    print("Per tornare a questo punto:")
    print("  unzip \"%s\" -d sito-ripristino" % percorso)
    print("oppure, in un clone del repository: git switch --detach %s" % etichetta)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except RuntimeError as errore:
        print("Errore: %s" % errore)
        sys.exit(1)
