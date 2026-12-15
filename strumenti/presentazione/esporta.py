#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Costruisce la pagina presentazione/index.html.

    py -3 strumenti/presentazione/esporta.py      (dalla radice del sito g3)

Legge progetti.json e guide/elenco.json e aggiunge slide fisse (intro, struttura
del sito, listino, privacy e accessibilità, uso in aula, chiusura).

Una sola lingua per ora (italiano). Ogni slide ha un riquadro «Domanda per i
partecipanti» visibile a tutti, e note del relatore nascoste fino al tasto n.

Barra, stile, navigazione e meta vengono dal motore comune strumenti/comune/slide.py,
lo stesso che usa la lezione (strumenti/lezione/esporta.py).

Prima di sovrascrivere, copia la pagina attuale in presentazione/backup/ e in
presentazione/precedente.html, tenendo gli ultimi 5 backup.

Autore: Danilo D'Auria · MIT.
"""

import json
import pathlib
import shutil
import sys
from datetime import datetime

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "comune"))
from slide import pagina, rendi_barra, rendi_slide  # noqa: E402

RADICE = pathlib.Path(__file__).resolve().parents[2]
DESTINAZIONE = RADICE / "presentazione" / "index.html"
BACKUP_DIR = RADICE / "presentazione" / "backup"
PRECEDENTE = RADICE / "presentazione" / "backup" / "precedente.html"

PAGINA = "https://danilodauria.github.io/presentazione/"
TITOLO = "Presentazione: tutto il sito, in aula"
DESCRIZIONE = ("Presentazione del sito Danilo D'Auria, Tecnologia Gentile: progetti, "
               "guide, listino, privacy. Slide per schermo grande, passo passo.")

ETICHETTE = {"sito": "← Il sito", "stampa": "Stampa", "schermo": "Schermo intero",
             "relatore": "Relatore", "domanda": "Domanda per i partecipanti"}


# --- slide ----------------------------------------------------------------

def slide(titolo, kicker="", blocchi=None, note=None, domanda="", link=""):
    return {
        "titolo": titolo,
        "kicker": kicker,
        "blocchi": blocchi or [],
        "note": note or [],
        "domanda": domanda,
        "link": link,
    }


def blocco(tipo, **kw):
    return {"tipo": tipo, **kw}


def costruisci_slide():
    s = []

    # 1. apertura
    s.append(slide(
        "Presentazione: tutto il sito, in aula",
        "Per schermo grande, passo passo",
        blocchi=[
            blocco("paragrafo", testo="Non presento dieci programmi: presento un modo di pensare l'informatica. "
                                     "Dieci progetti sono dieci porte dello stesso edificio."),
            blocco("elenco", voci=[
                "**Gratis**, senza pubblicità e senza account",
                "**Offline**: dopo il primo avvio funziona anche senza rete",
                "**Italiano semplice**, frasi brevi, contrasto alto, testi ingrandibili",
                "**Codice MIT** e contenuti **CC BY-NC-SA 4.0**",
                "Nessun dato che esce dal dispositivo",
            ]),
        ],
        note=["Apertura: il patto vale per tutti e dieci i progetti. Lasciarlo a schermo mentre si parla."],
        domanda="Cosa vi aspettate da oggi?",
    ))

    # 2. struttura del sito
    s.append(slide(
        "Come è fatto il sito",
        "Tre parti, un solo patto",
        blocchi=[
            blocco("sezione", testo="Home"),
            blocco("elenco", voci=[
                "Listino della rigenerazione (computer, lezioni, licenze)",
                "I dieci progetti con versione e link",
                "Le sei guide pratiche",
                "Calcolatori di preventivo e di risparmio",
                "Prenotazione del primo incontro",
            ]),
            blocco("sezione", testo="Progetti"),
            blocco("paragrafo", testo="Dieci app, tutte PWA, tutte offline, tutte in italiano."),
            blocco("sezione", testo="Guide"),
            blocco("paragrafo", testo="Sei guide passo passo, anche in sei lingue."),
        ],
        note=["Mostrare la home dal vivo: il sito è la presentazione."],
        domanda="Quale parte del sito vi sembra più utile per voi?",
    ))

    # 3. mappa dei dieci progetti
    FALLBACK_DESCRIZIONI = {
        "naturopata-digitale": "Naturopata Digitale · Il sapere gentile delle piante: 70 schede, manuale interattivo, fitoalimurgia, sopravvivenza, i Discorsi di Mattioli e l'assistente locale Neura.",
        "nonni-teach": "Nonni Teach · Un podcast dove i nonni insegnano: ricordi, mestieri, ricette, parole e consigli raccontati con la loro voce, con le interviste condotte da Neura.",
        "feniceos": "FeniceOS · Un sistema libero (Debian 12 con ambiente MATE) in italiano, per far tornare usabili i computer che il mercato considera obsoleti.",
        "grande-quiz": "Il Grande Quiz dell'Informatica · 264 domande per l'alfabetizzazione digitale: quiz con timer, scheda risposte, schermo domande da proiettare, più manuale e vademecum interattivi.",
    }
    progetti = json.loads((RADICE / "progetti.json").read_text(encoding="utf-8"))["progetti"]
    for p in progetti:
        if not (p.get("descrizione") or "").strip():
            p["descrizione"] = FALLBACK_DESCRIZIONI.get(p.get("nome", ""), "")
    titoli = [p["titolo"] for p in progetti]
    s.append(slide(
        "I dieci progetti, in una mappa",
        "Tre famiglie, un solo patto",
        blocchi=[
            blocco("elenco", voci=titoli),
            blocco("paragrafo", testo="La radice tiene su tutto, le tre famiglie sono i bisogni reali "
                                     "(imparare, capire, fare), il patto in fondo è ciò che rende i "
                                     "dieci progetti una famiglia sola."),
        ],
        note=["Toccare ogni riquadro mentre si dice il nome dei progetti che contiene."],
        domanda="Quale progetto vi incuriosisce di più?",
    ))

    # 4-13. una slide per progetto
    for p in progetti:
        descrizione = (p.get("descrizione") or "").strip()
        # spezza sulla "·" per avere punti leggibili
        parti = [x.strip() for x in descrizione.split("·") if x.strip()]
        blocchi = []
        if parti:
            blocchi.append(blocco("paragrafo", testo=parti[0]))
            if len(parti) > 1:
                blocchi.append(blocco("elenco", voci=parti[1:]))
        blocchi.append(blocco("paragrafo", testo="Versione " + p.get("versione", "") +
                                            " · " + p.get("linguaggio", "")))
        s.append(slide(
            p["titolo"],
            "Progetto del sito",
            blocchi=blocchi,
            note=["Aprire il progetto dal vivo, se la rete lo permette."],
            domanda="Quale problema reale risolve questo progetto per voi?",
            link=p.get("sito", ""),
        ))

    # 14. le guide
    guide = json.loads((RADICE / "guide" / "elenco.json").read_text(encoding="utf-8"))
    s.append(slide(
        "Le sei guide pratiche",
        "Saperi che si tramandano",
        blocchi=[
            blocco("elenco", voci=[g["titolo"] + " — " + g["breve"] for g in guide]),
        ],
        note=["Le guide esistono anche in sei lingue."],
        domanda="Quale guida vorreste leggere per prima?",
    ))

    # 15. una slide per guida
    for g in guide:
        s.append(slide(
            g["titolo"],
            "Guida pratica",
            blocchi=[
                blocco("paragrafo", testo=g["breve"]),
                blocco("paragrafo", testo="Disponibile in: " + ", ".join(g.get("lingue", ["it"]))),
            ],
            note=["Aprire la guida dal vivo."],
            domanda="A chi la consigliereste?",
            link="https://danilodauria.github.io/guide/" + g["id"] + ".html",
        ))

    # 16. listino
    s.append(slide(
        "Il listino",
        "Prezzi chiari, check-up sempre gratis",
        blocchi=[
            blocco("sezione", testo="Rigenerazione computer"),
            blocco("elenco", voci=[
                "1 · Check-up diagnostico — **GRATIS**",
                "2 · Seconda vita — **45 €** a computer",
                "3 · Turbo (hardware + software) — **85 €** a computer",
            ]),
            blocco("sezione", testo="Lezioni"),
            blocco("elenco", voci=[
                "1 · Primo incontro — **GRATIS** (20 minuti)",
                "2 · Lezione a domicilio — **25 €** l'ora",
                "3 · Pacchetto 5 lezioni — **110 €** (5 ore)",
                "4 · Lezione online — **20 €** l'ora",
            ]),
            blocco("paragrafo", testo="Due persone della stessa famiglia: +10 € l'ora. "
                                     "Spostamento compreso entro 15 km."),
            blocco("sezione", testo="Licenze"),
            blocco("paragrafo", testo="Windows, Office, Apple: prezzi ufficiali, licenze a parte. "
                                     "Le alternative gratuite (LibreOffice, Pages, Numbers, Keynote) bastano per molti."),
        ],
        note=["I prezzi si aggiornano nel listino della home: qui una sintesi."],
        domanda="Quale pacchetto vi sembra più adatto a voi?",
    ))

    # 17. privacy e accessibilità
    s.append(slide(
        "Privacy e accessibilità",
        "Cosa il sito fa e non fa",
        blocchi=[
            blocco("sezione", testo="Cosa fa"),
            blocco("elenco", voci=[
                "Funziona offline dopo il primo avvio",
                "Nessun account, nessun tracciamento",
                "Nessun dato che esce dal dispositivo",
                "Contrasto alto, testi ingrandibili, navigazione da tastiera",
            ]),
            blocco("sezione", testo="Cosa non fa"),
            blocco("elenco", voci=[
                "Non è un corso a pagamento",
                "Non è un'app che chiede i tuoi dati",
                "Non è un marchio da comprare",
            ]),
            blocco("paragrafo", testo="Privacy e dichiarazione di accessibilità sono pagine a parte, in italiano."),
        ],
        note=["Leggere la dichiarazione di accessibilità se serve."],
        domanda="Cosa vi dà più fiducia in un sito del genere?",
    ))

    # 18. come si usa in aula
    s.append(slide(
        "Usarla in aula: tempi, soste e compiti",
        "25–30 minuti, oppure 12 nella versione breve",
        blocchi=[
            blocco("sezione", testo="Tempi e soste"),
            blocco("elenco", voci=[
                "0–3′ · apertura",
                "3–8′ · struttura del sito",
                "8–12′ · mappa dei dieci progetti",
                "12–22′ · le schede: **tre, non dieci**",
                "22–26′ · listino, privacy, come si comincia",
                "26–30′ · la frase da portarsi a casa",
            ]),
            blocco("sezione", testo="Cosa far fare al pubblico"),
            blocco("elenco", voci=[
                "Alzata di mano: chi ha un computer fermo in casa?",
                "Il sito aperto sul telefono, provato in modalità aereo",
                "Un quiz solo, fatto tutti insieme",
                "Un foglietto: a chi lo mostrerei domani",
                "In chiusura: una domanda a testa, non un riassunto",
            ]),
        ],
        note=["Le tre schede da fermare si scelgono sul pubblico. Se resta poco tempo, "
              "si saltano le schede non scelte e si tiene la mappa."],
        domanda="Quale scheda fermiamo insieme oggi?",
    ))

    # 19. chiusura
    s.append(slide(
        "La frase da portarsi a casa",
        "Danilo D'Auria · Tecnologia Gentile",
        blocchi=[
            blocco("citazione", testo="La fenice non è un logo: è il gesto di far rinascere "
                                      "quello che il mercato chiama vecchio. Dieci progetti, "
                                      "una sola promessa: nessuno resta fuori."),
        ],
        note=["Ultima slide lasciata a schermo: contiene la promessa e l'indirizzo del sito."],
        domanda="A chi lo mostrereste domani?",
    ))

    return s


# --- scrittura ------------------------------------------------------------

def costruisci(slide, totale):
    corpo = "\n    ".join(rendi_slide(s, i, totale, ETICHETTE)
                          for i, s in enumerate(slide, start=1))
    barra = rendi_barra(ETICHETTE, totale)
    return pagina(TITOLO, DESCRIZIONE, PAGINA, "presentazione-it.jpg",
                  corpo, barra, lingua="it", locale="it_IT", note_nascoste=True)


def backup_precedente():
    if not DESTINAZIONE.exists():
        return
    BACKUP_DIR.mkdir(parents=True, exist_ok=True)
    ts = datetime.now().strftime("%Y%m%d-%H%M%S")
    shutil.copy2(DESTINAZIONE, BACKUP_DIR / ("presentazione-" + ts + ".html"))
    shutil.copy2(DESTINAZIONE, PRECEDENTE)
    # tieni gli ultimi 5 backup
    backup = sorted(BACKUP_DIR.glob("presentazione-*.html"))
    for vecchio in backup[:-5]:
        vecchio.unlink()


def main():
    slide = costruisci_slide()
    if not slide:
        raise SystemExit("Nessuna slide generata.")
    totale = len(slide)
    print("Slide generate: " + str(totale))

    pagina_html = costruisci(slide, totale)

    DESTINAZIONE.parent.mkdir(parents=True, exist_ok=True)
    backup_precedente()
    DESTINAZIONE.write_text(pagina_html, encoding="utf-8")
    print("Scritto: " + str(DESTINAZIONE) + " (" + str(DESTINAZIONE.stat().st_size) + " byte)")


if __name__ == "__main__":
    main()
