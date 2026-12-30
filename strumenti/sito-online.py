#!/usr/bin/env python3
"""Sito online: controllo giornaliero delle pagine e dei file pubblicati.

Apre una lista breve di indirizzi del sito pubblicato e verifica che rispondano 200.
Se qualcosa non risponde, apertura/aggiornamento dell'avviso «Sito online» nella scheda Issues
(lo fa il robot .github/workflows/sito-online.yml) e uscita con 1.
Non scrive nel repository: legge solo il sito online.

Uso: python3 strumenti/sito-online.py [--rapporto PERCORSO] [--indirizzo URL]
Autore: Danilo D'Auria - licenza MIT.
"""
import datetime
import os
import sys
import time
import urllib.error
import urllib.request

SITO = "https://danilodauria.github.io/"
TENTATIVI = 3
PAUSA = 5

# (percorso, descrizione): la pagina iniziale, i dati, le pagine piu' usate e i file che il sito promette.
INDIRIZZI = [
    ("", "Pagina iniziale"),
    ("sitemap.xml", "Sitemap"),
    ("robots.txt", "robots.txt"),
    ("feed.xml", "Feed delle novita"),
    ("manifest.webmanifest", "Manifest dell'app"),
    ("sw.js", "Copia offline (service worker)"),
    ("progetti.json", "Elenco progetti"),
    ("novita.json", "Novita"),
    ("bandi.json", "Bandi"),
    ("offerte.json", "Offerte"),
    ("stato.html", "Stato del sito"),
    ("privacy.html", "Informativa privacy"),
    ("accessibilita.html", "Dichiarazione di accessibilita"),
    ("guide/backup.html", "Guida Backup"),
    ("guide/truffe.html", "Guida Truffe"),
    ("cassetta/", "Cassetta degli attrezzi"),
    ("scheda/", "Scheda intervento"),
    ("lezione/", "Lezione"),
    ("presentazione/", "Presentazione"),
    ("en/", "Porta inglese"),
    ("pdf/Cassetta_attrezzi_tecnico.pdf", "Guida PDF della cassetta"),
    ("pdf/Manuale_Comandi_Danilo_DAuria.pdf", "Manuale dei comandi (PDF)"),
    ("pdf/accessibilita-pdf.json", "Esito accessibilita dei PDF"),
]


def scarica(url):
    """Stato HTTP dell'indirizzo, con qualche tentativo per i guasti passeggeri di GitHub."""
    ultimo = None
    for n in range(TENTATIVI):
        richiesta = urllib.request.Request(url, headers={"User-Agent": "sito-online-danilodauria"})
        try:
            with urllib.request.urlopen(richiesta, timeout=25) as risposta:
                return risposta.status
        except urllib.error.HTTPError as errore:
            ultimo = errore.code
            if errore.code < 500:
                return errore.code            # 404 e simili: riprovare non serve
        except (urllib.error.URLError, OSError) as errore:
            ultimo = "errore di rete (%s)" % type(errore).__name__
        if n + 1 < TENTATIVI:
            time.sleep(PAUSA * (n + 1))
    return ultimo


def main():
    argomenti = sys.argv[1:]
    if "--aiuto" in argomenti or "-h" in argomenti:
        print(__doc__)
        return 0
    sito = SITO
    rapporto = None
    for posizione, argomento in enumerate(argomenti):
        if argomento == "--indirizzo" and posizione + 1 < len(argomenti):
            sito = argomenti[posizione + 1]
        elif argomento == "--rapporto" and posizione + 1 < len(argomenti):
            rapporto = argomenti[posizione + 1]
    if not sito.endswith("/"):
        sito += "/"

    problemi = []
    for percorso, descrizione in INDIRIZZI:
        esito = scarica(sito + percorso)
        ok = isinstance(esito, int) and 200 <= esito < 400
        if not ok:
            problemi.append((percorso, descrizione, esito))
        print("%-36s %-34s %s" % (percorso or "/", descrizione,
                                  "ok (%s)" % esito if ok else "PROBLEMA (%s)" % esito))

    quando = datetime.datetime.now(datetime.timezone.utc).strftime("%d/%m/%Y %H:%M UTC")
    righe = ["Sito online: controllo del %s." % quando, ""]
    if problemi:
        righe.append("Indirizzi controllati: %d. Non rispondono: %d." % (len(INDIRIZZI), len(problemi)))
        righe.append("")
        for percorso, descrizione, esito in problemi:
            righe.append("- **%s** (`%s%s`): risposta %s." % (descrizione, sito, percorso, esito))
        righe.append("")
        righe.append("Se il problema resta per piu' di un controllo, guardate l'ultima pubblicazione "
                     "(GitHub Pages) o rilanciate il sito online a mano.")
    else:
        righe.append("Tutti gli indirizzi controllati hanno risposto: %d su %d." % (len(INDIRIZZI), len(INDIRIZZI)))
        righe.append("")
        righe.append("- Pagina iniziale, sitemap, feed, manifest e service worker: a posto.")
        righe.append("- Dati (progetti, novita, bandi, offerte): a posto.")
        righe.append("- Guide, cassetta, scheda, lezione, presentazione e porte delle lingue: a posto.")
        righe.append("- PDF e esito di accessibilita dei PDF: a posto.")
    righe.append("")
    righe.append("_Questo avviso lo scrive ogni giorno il robot del sito online "
                 "(.github/workflows/sito-online.yml)._")

    if rapporto:
        cartella = os.path.dirname(os.path.abspath(rapporto))
        if cartella and not os.path.isdir(cartella):
            os.makedirs(cartella, exist_ok=True)
        with open(rapporto, "w", encoding="utf-8", newline="\n") as file:
            file.write("\n".join(righe) + "\n")

    if problemi:
        print("\nDa sistemare: %d indirizzi non rispondono." % len(problemi))
        return 1
    print("\nTutto a posto: tutti gli indirizzi rispondono.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
