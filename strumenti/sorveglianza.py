#!/usr/bin/env python3
"""Sorveglianza del repository: chi ha scritto i commit e se le licenze ci sono.

A ogni push su main controlla i commit dell'evento; una volta a settimana (e quando
lo si lancia a mano) ricontrolla tutti i commit della storia, dal primo all'ultimo.
In tutti e due i casi controlla l'albero dei file: le due licenze devono esserci
con la licenza giusta e non devono comparire file di segreti.

Se qualcosa non torna esce con 1: l'esecuzione diventa rossa e GitHub manda
un'email. Non corregge niente, non scrive niente e non tocca il sito.

Solo libreria standard di Python. Autore: Danilo D'Auria - licenza MIT.
"""
import json
import os
import subprocess
import sys
import tempfile

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AMMESSI = {
    "danilodauria.site@gmail.com",
    "41898282+github-actions[bot]@users.noreply.github.com",
    "noreply@github.com",  # modifiche fatte dall'interfaccia di GitHub (web-flow)
    # indirizzi usati in passato dagli assistenti IA che hanno lavorato al sito
    "buffy@users.noreply.github.com",
    "cloud@freebuff.local",
    "noreply@codebuff.com",
    "actions@users.noreply.github.com",
}
LICENZE = {
    "LICENSE": "MIT License",
    "LICENZA-CONTENUTI.md": "BY-NC-SA",
}
SEGRETI = (".env", ".dev.vars")


def git(argomenti):
    """Esegue git e restituisce (codice di uscita, testo), senza pipe che possano restare appese."""
    with tempfile.TemporaryFile() as fuori:
        esito = subprocess.run(["git"] + argomenti, cwd=REPO,
                               stdout=fuori, stderr=subprocess.DEVNULL)
        fuori.seek(0)
        testo = fuori.read().decode("utf-8", "replace")
    return esito.returncode, testo


def commit_dell_evento():
    """I commit elencati nell'evento di push; vuoto se lo script parte a mano o a tempo."""
    percorso = os.environ.get("GITHUB_EVENT_PATH")
    if not percorso or not os.path.isfile(percorso):
        return []
    with open(percorso, encoding="utf-8") as f:
        evento = json.load(f)
    return evento.get("commits") or []


def commit_della_storia():
    """Tutti i commit della storia presi da git; None se la storia non è leggibile."""
    codice, testo = git(["log", "--format=%H%x1f%ae%x1f%ce"])
    if codice != 0:
        return None
    commit = []
    for riga in testo.splitlines():
        pezzi = riga.split("\x1f")
        if len(pezzi) == 3:
            commit.append({"id": pezzi[0],
                           "author": {"email": pezzi[1]},
                           "committer": {"email": pezzi[2]}})
    return commit


def storia_completa():
    """Falso se il clone è superficiale: lì git log vedrebbe solo gli ultimi commit."""
    codice, testo = git(["rev-parse", "--is-shallow-repository"])
    return codice != 0 or testo.strip() != "true"


def controlla_autori(commit):
    problemi = []
    for voce in commit:
        sha = (voce.get("id") or "")[:7]
        autore = (voce.get("author") or {}).get("email") or ""
        committente = (voce.get("committer") or {}).get("email") or ""
        for ruolo, email in (("autore", autore), ("committente", committente)):
            if email not in AMMESSI:
                problemi.append("commit %s: %s non riconosciuto (%s)" % (sha, ruolo, email or "vuoto"))
    return problemi


def controlla_albero():
    """Controlla l'elenco completo dei file del repository."""
    problemi = []
    codice, testo = git(["ls-files"])
    if codice != 0:
        return ["non riesco a leggere l'elenco dei file del repository"], 0
    file = [riga.strip() for riga in testo.splitlines() if riga.strip()]
    if not file:
        problemi.append("l'elenco dei file del repository è vuoto")
    for nome in LICENZE:
        if nome not in file:
            problemi.append("%s: non è nel repository" % nome)
    for nome in file:
        if os.path.basename(nome) in SEGRETI:
            problemi.append("%s: file di segreti nel repository" % nome)
    return problemi, len(file)


def controlla_licenze():
    problemi = []
    for nome, segno in LICENZE.items():
        percorso = os.path.join(REPO, nome)
        if not os.path.isfile(percorso):
            problemi.append("%s: manca" % nome)
            continue
        with open(percorso, encoding="utf-8", errors="replace") as f:
            testo = f.read()
        if len(testo.strip()) < 100:
            problemi.append("%s: vuoto o troppo corto" % nome)
        elif segno not in testo:
            problemi.append("%s: non contiene «%s»" % (nome, segno))
    return problemi


def main():
    problemi = []
    commit = commit_dell_evento()
    if commit:
        modo = "commit del push"
    else:
        commit = commit_della_storia()
        if commit is None:
            commit = []
            modo = "storia non disponibile"
            problemi.append("non riesco a leggere la storia dei commit")
        elif not storia_completa():
            modo = "clone superficiale"
            problemi.append("la copia del repository è superficiale (fetch-depth): "
                            "la storia non è completa, quindi il controllo degli autori non vale")
        else:
            modo = "tutta la storia"

    problemi += controlla_autori(commit)
    problemi_albero, quanti_file = controlla_albero()
    problemi += problemi_albero
    problemi += controlla_licenze()

    print("Commit controllati: %d (%s). File nel repository: %d." % (len(commit), modo, quanti_file))

    if problemi:
        print("\nDa sistemare:")
        for voce in problemi:
            print("  - " + voce)
        return 1
    print("Autori, file e licenze: tutto a posto.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
