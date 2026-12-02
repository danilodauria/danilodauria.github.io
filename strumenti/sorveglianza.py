#!/usr/bin/env python3
"""Sorveglianza del repository: chi ha scritto i commit e se le licenze ci sono.

A ogni push su main controlla i commit dell'evento:
- autore e committente devono essere Danilo o il robot di GitHub Actions;
- LICENSE e LICENZA-CONTENUTI.md devono esistere, non essere vuoti e contenere
  la licenza giusta (MIT per il codice, BY-NC-SA 4.0 per i contenuti).

Se qualcosa non torna esce con 1: l'esecuzione diventa rossa e GitHub manda
un'email. Non corregge niente e non scrive niente.

Solo libreria standard di Python. Autore: Danilo D'Auria - licenza MIT.
"""
import json
import os
import sys

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
AMMESSI = {
    "danilodauria.site@gmail.com",
    "41898282+github-actions[bot]@users.noreply.github.com",
    "noreply@github.com",  # modifiche fatte dall'interfaccia di GitHub (web-flow)
}
LICENZE = {
    "LICENSE": "MIT License",
    "LICENZA-CONTENUTI.md": "BY-NC-SA",
}


def commit_dell_evento():
    """I commit elencati nell'evento di push; vuoto se lo script parte a mano."""
    percorso = os.environ.get("GITHUB_EVENT_PATH")
    if not percorso or not os.path.isfile(percorso):
        return []
    with open(percorso, encoding="utf-8") as f:
        evento = json.load(f)
    return evento.get("commits") or []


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
    commit = commit_dell_evento()
    problemi = controlla_autori(commit)
    problemi += controlla_licenze()

    if commit:
        print("Commit controllati: %d." % len(commit))
    else:
        print("Nessun elenco di commit nell'evento: controllate solo le licenze.")

    if problemi:
        print("\nDa sistemare:")
        for voce in problemi:
            print("  - " + voce)
        return 1
    print("Autori e licenze: tutto a posto.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
