#!/usr/bin/env python3
"""Specchio del sito su un'unità esterna, con verifica finale e compito pianificato.

Aggiorna (o crea la prima volta) una copia completa del repository sul disco
esterno, poi controlla tre cose e le stampa:
  1. riferimenti: gli stessi rami e le stesse etichette di GitHub, allo stesso commit;
  2. integrita': git fsck non trova oggetti mancanti o rotti;
  3. sha256: impronta del pacchetto unico (bundle) salvato accanto allo specchio,
     scritta anche in un file .sha256, cosi' si puo' ricontrollare senza rifare il backup.

Uso:
    python3 strumenti/specchio.py --unita D:
    python3 strumenti/specchio.py --unita E: --senza-pacchetto
    python3 strumenti/specchio.py --installa --unita D: --ora 20:00
    python3 strumenti/specchio.py --stato
    python3 strumenti/specchio.py --disinstalla

Se l'unita' non e' collegata l'esecuzione finisce con un avviso e uscita 0: il compito
pianificato non riempie il registro di errori per un disco staccato.

Il compito pianificato e' un'attivita' di Windows (Utilità di pianificazione) che lancia
un file .cmd in %LOCALAPPDATA%\\SpecchioSito, con l'uscita in registro.txt della stessa
cartella. Non serve l'amministratore: l'attivita' gira per l'utente che la installa.

Solo libreria standard di Python. Autore: Danilo D'Auria - licenza MIT.
"""
import hashlib
import os
import re
import shutil
import subprocess
import sys
import tempfile
import time

QUI = os.path.dirname(os.path.abspath(__file__))
SCRIPT = os.path.abspath(__file__)
REMOTO = "https://github.com/danilodauria/danilodauria.github.io.git"
CARTELLA = "backup-sito"
SPECCHIO = "sito.git"
TENERE = 3
COMPITO = "Specchio sito"
DESTINAZIONE = os.environ.get("SITO_SPECCHIO") or ""


def git(*argomenti, cartella=None, cattura=False):
    """Esegue git in una cartella. Le uscite passano da file, mai da pipe."""
    comando = ["git"] + list(argomenti)
    dove = cartella or QUI
    if not cattura:
        esito = subprocess.run(comando, cwd=dove,
                               stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
        if esito.returncode != 0:
            raise RuntimeError("git %s non riuscito" % " ".join(argomenti))
        return ""
    with tempfile.TemporaryFile("w+", encoding="utf-8") as fuori, \
            tempfile.TemporaryFile("w+", encoding="utf-8") as dentro:
        esito = subprocess.run(comando, cwd=dove, stdout=fuori, stderr=dentro)
        fuori.seek(0)
        dentro.seek(0)
        uscita = fuori.read()
        errore = dentro.read()
    if esito.returncode != 0:
        raise RuntimeError("git %s: %s" % (" ".join(argomenti), errore.strip()))
    return uscita.strip()


def normalizza(percorso):
    """«D:» da solo significa la radice dell'unita': senza separatore Git non la trova."""
    percorso = percorso.strip().strip('"')
    if re.fullmatch(r"[A-Za-z]:", percorso):
        percorso += os.sep
    return os.path.abspath(percorso)


def unita_pronta(percorso):
    """C'e' la cartella e ci si puo' scrivere?"""
    if not os.path.isdir(percorso):
        return False
    prova = os.path.join(percorso, ".specchio-scrivibile")
    try:
        with open(prova, "w", encoding="utf-8") as file:
            file.write("prova")
        os.remove(prova)
    except OSError:
        return False
    return True


def prepara(percorso):
    """Crea lo specchio la prima volta, altrimenti lo aggiorna (rami, etichette, prune)."""
    if not os.path.isdir(percorso):
        git("clone", "--mirror", REMOTO, percorso, cattura=True)
        return "creato"
    git("remote", "update", "--prune", cartella=percorso, cattura=True)
    return "aggiornato"


def riferimenti_locali(percorso):
    """Rami ed etichette dello specchio: nome -> commit."""
    elenco = git("for-each-ref", "--format=%(refname) %(objectname)",
                 "refs/heads", "refs/tags", cartella=percorso, cattura=True)
    fuori = {}
    for riga in elenco.splitlines():
        if not riga.strip():
            continue
        nome, impronta = riga.split()
        fuori[nome] = impronta
    return fuori


def riferimenti_remoti(percorso):
    """Rami ed etichette su GitHub, letti adesso, non dal disco."""
    elenco = git("ls-remote", "--heads", "--tags", "origin",
                 cartella=percorso, cattura=True)
    fuori = {}
    for riga in elenco.splitlines():
        if not riga.strip():
            continue
        impronta, nome = riga.split()
        if nome.endswith("^{}"):
            continue          # etichetta annotata: vale il commit, non l'oggetto tag
        fuori[nome] = impronta
    return fuori


def confronta(locali, remoti):
    """Differenze fra specchio e GitHub, in italiano."""
    problemi = []
    for nome in sorted(set(remoti) - set(locali)):
        problemi.append("%s: c'e' su GitHub e non nello specchio." % nome)
    for nome in sorted(set(locali) - set(remoti)):
        problemi.append("%s: c'e' nello specchio e non su GitHub." % nome)
    for nome in sorted(set(locali) & set(remoti)):
        if locali[nome] != remoti[nome]:
            problemi.append("%s: specchio %s, GitHub %s."
                            % (nome, locali[nome][:9], remoti[nome][:9]))
    return problemi


def controlla_integrita(percorso):
    """git fsck leggero: verifica che ogni oggetto raggiungibile ci sia davvero."""
    try:
        git("fsck", "--connectivity-only", "--no-progress",
            cartella=percorso, cattura=True)
    except RuntimeError as errore:
        return False, str(errore)
    return True, ""


def impronta(percorso):
    """sha256 del file, letto a pezzi per non caricare tutto in memoria."""
    calcolo = hashlib.sha256()
    with open(percorso, "rb") as file:
        for pezzo in iter(lambda: file.read(1048576), b""):
            calcolo.update(pezzo)
    return calcolo.hexdigest()


def crea_pacchetto(percorso, cartella):
    """Un file unico con tutta la storia dello specchio, verificato e con la sua impronta."""
    nome = "sito-%s.bundle" % time.strftime("%Y-%m-%d")
    pacchetto = os.path.join(cartella, nome)
    git("bundle", "create", pacchetto, "--all", cartella=percorso)
    git("bundle", "verify", pacchetto, cartella=percorso, cattura=True)
    firma = impronta(pacchetto)
    with open(pacchetto + ".sha256", "w", encoding="utf-8", newline="\n") as file:
        file.write("%s  %s\n" % (firma, nome))
    return pacchetto, firma


def ruota(cartella):
    """Tiene i pacchetti piu' recenti e cancella i piu' vecchi."""
    pacchetti = sorted(n for n in os.listdir(cartella) if n.startswith("sito-") and n.endswith(".bundle"))
    tolte = 0
    for nome in pacchetti[:-TENERE] if len(pacchetti) > TENERE else []:
        for fine in ("", ".sha256"):
            percorso = os.path.join(cartella, nome + fine)
            if os.path.isfile(percorso):
                os.remove(percorso)
        tolte += 1
    return tolte


def esegui_specchio(unita, con_pacchetto=True):
    """Tutto il lavoro: aggiorna, confronta, controlla, salva il pacchetto. Torna 0 o 1."""
    radice = normalizza(unita)
    if not unita_pronta(radice):
        print("Unita' non collegata o non scrivibile: %s" % radice)
        print("Niente da fare. Lo specchio si aggiorna quando il disco c'e'.")
        return 0

    cartella = os.path.join(radice, CARTELLA)
    percorso = os.path.join(cartella, SPECCHIO)
    os.makedirs(cartella, exist_ok=True)

    esito = prepara(percorso)
    locali = riferimenti_locali(percorso)
    remoti = riferimenti_remoti(percorso)
    problemi = confronta(locali, remoti)
    if problemi:
        # un fetch durante un push puo' lasciare indietro di un giro: si riprova una volta
        git("remote", "update", "--prune", cartella=percorso, cattura=True)
        locali = riferimenti_locali(percorso)
        remoti = riferimenti_remoti(percorso)
        problemi = confronta(locali, remoti)

    sano, dettaglio = controlla_integrita(percorso)
    testa = locali.get("refs/heads/main", "")
    print("Specchio: %s (%s)" % (percorso, esito))
    print("  Riferimenti: %d rami/etichette; main %s"
          % (len(locali), testa[:9] if testa else "assente"))
    if problemi:
        for voce in problemi:
            print("  - " + voce)
        print("  Riferimenti NON allineati a GitHub: %d differenze." % len(problemi))
    else:
        print("  Riferimenti allineati a GitHub: %d su %d." % (len(locali), len(remoti)))
    print("  Integrita': %s" % ("nessun oggetto mancante (fsck uscita 0)" if sano
                                else "PROBLEMA - %s" % dettaglio))

    firma = ""
    if con_pacchetto:
        pacchetto, firma = crea_pacchetto(percorso, cartella)
        tolte = ruota(cartella)
        print("  Pacchetto: %s (%.1f MB)"
              % (pacchetto, os.path.getsize(pacchetto) / 1048576.0))
        print("    sha256 %s" % firma)
        print("    impronta anche in %s.sha256" % os.path.basename(pacchetto))
        if tolte:
            print("    Pacchetti vecchi rimossi: %d (restano i %d piu' recenti)." % (tolte, TENERE))

    if problemi or not sano:
        print("")
        print("Backup NON verificato: sistemare le voci segnate sopra prima di fidarsene.")
        return 1
    print("")
    print("Backup verificato: riferimenti, integrita'%s a posto."
          % (" e impronta" if con_pacchetto else ""))
    return 0


def decodifica(dati):
    """schtasks risponde nella codifica del terminale (cp850 in italiano), non in UTF-8."""
    for codifica in (os.device_encoding(1), "utf-8", "cp850", "cp1252"):
        if not codifica:
            continue
        try:
            return dati.decode(codifica)
        except UnicodeDecodeError:
            continue
    return dati.decode("utf-8", errors="replace")


def comando_esterno(comando):
    """Esegue un programma di Windows e torna (uscita, testo), senza mai sollevare per la codifica."""
    esito = subprocess.run(comando, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    return esito.returncode, decodifica(esito.stdout or b"")


def cartella_compito():
    base = os.environ.get("LOCALAPPDATA") or tempfile.gettempdir()
    return os.path.join(base, "SpecchioSito")


def installa(unita, ora):
    """Crea il lanciatore e l'attivita' giornaliera di Windows."""
    if os.name != "nt":
        print("L'installazione del compito pianificato e' prevista per Windows.")
        print("Su altri sistemi: mettere in cron «python3 %s --unita PERCORSO»." % SCRIPT)
        return 1
    if not re.fullmatch(r"([01]\d|2[0-3]):[0-5]\d", ora):
        print("L'ora va scritta come HH:MM, per esempio 20:00.")
        return 1

    dove = cartella_compito()
    os.makedirs(dove, exist_ok=True)
    lanciatore = os.path.join(dove, "specchio.cmd")
    registro = os.path.join(dove, "registro.txt")
    with open(lanciatore, "w", encoding="utf-8", newline="\r\n") as file:
        file.write("@echo off\r\n")
        file.write('echo ==== %%DATE%% %%TIME%% ==== >> "%s"\r\n' % registro)
        file.write('"%s" "%s" --unita "%s" >> "%s" 2>&1\r\n'
                   % (sys.executable, SCRIPT, unita, registro))

    comando = ["schtasks", "/Create", "/SC", "DAILY", "/ST", ora,
               "/TN", COMPITO, "/TR", '"%s"' % lanciatore, "/F"]
    uscita, testo = comando_esterno(comando)
    print(testo.strip())
    if uscita != 0:
        print("Non sono riuscito a creare l'attivita' pianificata.")
        return 1
    print("")
    print("Attivita' «%s» installata: ogni giorno alle %s." % (COMPITO, ora))
    print("  Lanciatore: %s" % lanciatore)
    print("  Registro:   %s" % registro)
    print("Prova subito: python3 \"%s\" --unita \"%s\"" % (SCRIPT, unita))
    return 0


def stato():
    if os.name != "nt":
        print("Lo stato dell'attivita' pianificata si legge solo su Windows.")
        return 1
    uscita, testo = comando_esterno(["schtasks", "/Query", "/TN", COMPITO, "/FO", "LIST"])
    print(testo.strip())
    return 0 if uscita == 0 else 1


def disinstalla():
    if os.name != "nt":
        print("La rimozione dell'attivita' pianificata si fa solo su Windows.")
        return 1
    uscita, testo = comando_esterno(["schtasks", "/Delete", "/TN", COMPITO, "/F"])
    print(testo.strip())
    if uscita != 0:
        return 1
    print("Attivita' rimossa. Lo specchio sul disco resta: si cancella a mano se non serve piu'.")
    return 0


def main():
    argomenti = sys.argv[1:]
    if "--aiuto" in argomenti or "-h" in argomenti:
        print(__doc__)
        return 0

    unita = DESTINAZIONE
    ora = "20:00"
    for posizione, argomento in enumerate(argomenti):
        if argomento == "--unita" and posizione + 1 < len(argomenti):
            unita = argomenti[posizione + 1]
        elif argomento == "--ora" and posizione + 1 < len(argomenti):
            ora = argomenti[posizione + 1]

    if "--stato" in argomenti:
        return stato()
    if "--disinstalla" in argomenti:
        return disinstalla()

    if "--installa" in argomenti:
        if not unita:
            print("Indica l'unita' da salvare, per esempio: --unita D:")
            return 1
        return installa(unita, ora)

    if not unita:
        print("Indica l'unita' esterna, per esempio: --unita D:")
        print("(oppure imposta la variabile SITO_SPECCHIO). Con --aiuto l'elenco completo.")
        return 1
    return esegui_specchio(unita, con_pacchetto="--senza-pacchetto" not in argomenti)


if __name__ == "__main__":
    try:
        sys.exit(main())
    except RuntimeError as errore:
        print("Errore: %s" % errore)
        sys.exit(1)
