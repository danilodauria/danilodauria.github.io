#!/usr/bin/env python3
"""Consegna del lavoro: bundle, zip e impronte, copiati nella cartella Download.

A fine lavoro, con tutto già salvato in un commit:
    python3 strumenti/consegna.py

Cosa fa:
- prende l'ultimo punto di ripristino (etichetta punto-*) come punto di partenza;
- crea «aggiornamenti.bundle» con i soli commit nuovi di main, e lo verifica;
- crea «backup-sito-AAAA-MM-GG-vN.zip» con tutti i file del commit (N = commit nuovi),
  e controlla che l'archivio si apra;
- copia i due file nella cartella Download, oppure dove dice --destinazione;
- stampa percorso, dimensione e sha256 di entrambi, così l'impronta si confronta
  senza doverla copiare a mano da nessuna parte.

Opzioni:
    --destinazione CARTELLA   dove copiare (predefinita: la cartella Download)
    --da COMMIT               punto di partenza diverso dall'ultimo punto di ripristino
    --forza                   procede anche con modifiche non committate o senza punto di partenza
    --aiuto                   mostra questo testo

Esempi:
    python3 strumenti/consegna.py
    python3 strumenti/consegna.py --da a2cdbd3 --destinazione "D:/copie"

Solo libreria standard di Python. Autore: Danilo D'Auria - licenza MIT.
"""
import hashlib
import os
import shutil
import subprocess
import sys
import tempfile
import time
import zipfile

QUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(QUI)
NOME_BUNDLE = "aggiornamenti.bundle"
SCARICATI = os.environ.get("SITO_CONSEGNA") or os.path.join(os.path.expanduser("~"), "Downloads")
TENERE_BACKUP = 10


def pulisci_backup(destinazione):
    """Tiene gli ultimi TENERE_BACKUP backup, cancella i piu' vecchi."""
    if not os.path.isdir(destinazione):
        return []
    copie = [os.path.join(destinazione, n) for n in os.listdir(destinazione)
             if n.startswith("backup-sito-") and n.endswith(".zip")]
    copie.sort(key=os.path.getmtime, reverse=True)
    tolte = copie[TENERE_BACKUP:]
    for percorso in tolte:
        try:
            os.remove(percorso)
        except OSError:
            pass
    return tolte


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


def ultimo_punto():
    """L'etichetta punto-* più recente, o None se non ce n'è nessuna."""
    elenco = git("tag", "--list", "punto-*", "--sort=-creatordate", cattura=True)
    return elenco.splitlines()[0].strip() if elenco else None


def crea_bundle(percorso, base):
    """Il pacchetto con i commit nuovi di main, verificato subito."""
    if base:
        git("bundle", "create", percorso, "main", "^" + base)
    else:
        git("bundle", "create", percorso, "--all")
    git("bundle", "verify", percorso, cattura=True)
    return percorso


def crea_zip(percorso):
    """Tutti i file del commit attuale in uno zip, senza la storia di Git. Torna il numero di file."""
    git("archive", "--format=zip", "-o", percorso, "HEAD")
    with zipfile.ZipFile(percorso) as archivio:
        guasto = archivio.testzip()
        if guasto is not None:
            raise RuntimeError("archivio zip danneggiato in %s" % guasto)
        quanti = len(archivio.namelist())
    return quanti


def impronta(percorso):
    """sha256 del file, letto a pezzi per non caricare 20 MB in memoria."""
    calcolo = hashlib.sha256()
    with open(percorso, "rb") as file:
        for pezzo in iter(lambda: file.read(1048576), b""):
            calcolo.update(pezzo)
    return calcolo.hexdigest()


def main():
    argomenti = sys.argv[1:]
    if "--aiuto" in argomenti or "-h" in argomenti:
        print(__doc__)
        return 0

    base = None
    destinazione = SCARICATI
    for posizione, argomento in enumerate(argomenti):
        if argomento == "--destinazione" and posizione + 1 < len(argomenti):
            destinazione = argomenti[posizione + 1]
        elif argomento == "--da" and posizione + 1 < len(argomenti):
            base = argomenti[posizione + 1]
    forza = "--forza" in argomenti

    ramo = git("rev-parse", "--abbrev-ref", "HEAD", cattura=True)
    if ramo != "main":
        print("Attenzione: sei sul ramo «%s», non su main." % ramo)

    sporco = git("status", "--porcelain", cattura=True)
    if sporco and not forza:
        print("Ci sono modifiche non commesse: il pacchetto porta solo i commit e lo zip solo")
        print("i file del commit. Salva tutto in un commit, oppure usa --forza se va bene così.")
        return 1

    testa = git("rev-parse", "--short", "HEAD", cattura=True)
    if not base:
        base = ultimo_punto()
    if not base and not forza:
        print("Non trovo un punto di partenza (un'etichetta punto-*).")
        print("Indica --da COMMIT, oppure --forza per il pacchetto con tutta la storia.")
        return 1

    if base:
        nuovi = int(git("rev-list", "--count", "%s..HEAD" % base, cattura=True) or "0")
    else:
        nuovi = int(git("rev-list", "--count", "HEAD", cattura=True) or "0")

    giorno = time.strftime("%Y-%m-%d")
    nome_zip = "backup-sito-%s-v%d.zip" % (giorno, nuovi)
    os.makedirs(destinazione, exist_ok=True)

    lavoro = tempfile.mkdtemp(prefix="consegna-")
    copiati = []
    try:
        if nuovi:
            percorso_bundle = crea_bundle(os.path.join(lavoro, NOME_BUNDLE), base)
        percorso_zip = os.path.join(lavoro, nome_zip)
        quanti = crea_zip(percorso_zip)

        if nuovi:
            finale_bundle = os.path.join(destinazione, NOME_BUNDLE)
            shutil.copy2(percorso_bundle, finale_bundle)
            copiati.append(finale_bundle)
        finale_zip = os.path.join(destinazione, nome_zip)
        shutil.copy2(percorso_zip, finale_zip)
        copiati.append(finale_zip)

        print("Consegna pronta: commit %s." % testa)
        print("  Punto di partenza: %s" % (base or "nessuno, il pacchetto porta tutta la storia"))
        print("  Commit nuovi: %d" % nuovi)
        print("  File nello zip: %d" % quanti)
        print("")
        for percorso in copiati:
            dimensione = os.path.getsize(percorso)
            print("  %s" % percorso)
            print("    %d byte (%.1f MB)" % (dimensione, dimensione / 1048576.0))
            print("    sha256 %s" % impronta(percorso))
            print("")
        if not nuovi:
            print("Nessun commit nuovo dopo il punto di partenza: il pacchetto non serve, lo zip sì.")
            print("")
        tolte = pulisci_backup(destinazione)
        if tolte:
            print("Backup vecchi rimossi: %d (restano i %d piu' recenti)" % (len(tolte), TENERE_BACKUP))
            print("")
        print("Per controllare una copia, senza fidarsi di questo stampato:")
        print('  Get-FileHash "%s" -Algorithm SHA256' % copiati[0])
    finally:
        shutil.rmtree(lavoro, ignore_errors=True)
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except RuntimeError as errore:
        print("Errore: %s" % errore)
        sys.exit(1)
