#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Costruisce la pagina presentazione/index.html (italiano) e presentazione/en/index.html (inglese).

    py -3 strumenti/presentazione/esporta.py      (dalla radice del sito g3)

Legge i dati veri del sito — progetti.json, guide/elenco.json, lezioni.json e il
listino della home (LISTINO e LICENZE_P in index.html) — e aggiunge slide fisse
(intro, struttura del sito, listino, privacy e accessibilità, uso in aula,
chiusura). Prezzi e numeri vengono dai dati, così restano allineati alla home.

Due lingue: italiano e inglese. I nomi dei progetti restano in italiano in tutte e
due. Ogni slide ha un riquadro «Domanda per i partecipanti» visibile a tutti,
e note del relatore nascoste fino al tasto n; nel piede c'è la data dei dati.

Barra, stile, navigazione e meta vengono dal motore comune strumenti/comune/slide.py,
lo stesso che usa la lezione (strumenti/lezione/esporta.py).

Prima di sovrascrivere, copia la pagina attuale in presentazione/backup/ e in
presentazione/precedente.html, tenendo gli ultimi 5 backup (la cartella è locale,
non va su GitHub).

Autore: Danilo D'Auria · MIT.
"""

import base64
import io
import json
import pathlib
import re
import shutil
import subprocess
import sys
from datetime import datetime

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "comune"))
from slide import pagina, rendi_barra, rendi_slide  # noqa: E402

RADICE = pathlib.Path(__file__).resolve().parents[2]
DESTINAZIONE = RADICE / "presentazione" / "index.html"
BACKUP_DIR = RADICE / "presentazione" / "backup"
PRECEDENTE = RADICE / "presentazione" / "backup" / "precedente.html"

PAGINA = "https://danilodauria.github.io/presentazione/"
PAGINA_EN = PAGINA + "en/"
PAGINA_LEZIONE = "https://danilodauria.github.io/lezione/"
TITOLO = "Presentazione: tutto il sito, in aula"
TITOLO_EN = "Presentation: the whole site, in class"
DESCRIZIONE = ("Presentazione del sito Danilo D'Auria, Tecnologia Gentile: progetti, "
               "guide, listino, privacy. Slide per schermo grande, passo passo.")
DESCRIZIONE_EN = ("Presentation of the Danilo D'Auria site, Gentle Technology: projects, "
                  "guides, price list, privacy. Slides for a big screen, step by step.")
LINGUE = ["it", "en"]

ETICHETTE = {"sito": "← Il sito", "pdf": "Scarica il PDF", "stampa": "Stampa",
             "schermo": "Schermo intero", "relatore": "Relatore",
             "domanda": "Domanda per i partecipanti", "lingua": "Lingua"}
ETICHETTE_EN = {"sito": "← The site", "pdf": "Download PDF", "stampa": "Print",
                "schermo": "Full screen", "relatore": "Speaker",
                "domanda": "Question for the audience", "lingua": "Language"}

# La mappa dei progetti, come nella lezione: una radice, tre famiglie, il patto.
PROGETTO_RADICE = "feniceos"
FAMIGLIE = [
    ("Imparare", ["professore-digitale", "tutor-digitale", "grande-quiz", "catena-doro-tv"]),
    ("Capire e curarsi", ["psicologo-digitale", "naturopata-digitale", "consulente-digitale"]),
    ("Fare e conservare", ["artigianato-digitale", "portatile", "nonni-teach"]),
]
FAMIGLIE_EN = [
    ("Learning", ["professore-digitale", "tutor-digitale", "grande-quiz", "catena-doro-tv"]),
    ("Understanding and caring", ["psicologo-digitale", "naturopata-digitale", "consulente-digitale"]),
    ("Making and keeping", ["artigianato-digitale", "portatile", "nonni-teach"]),
]

# Descrizioni dei progetti in inglese (i nomi restano in italiano). Se un progetto
# nuovo non c'è, resta la descrizione italiana.
DESC_EN = {
    "artigianato-digitale": "Artigianato Digitale · Hands know the craft, the head makes it last: eight workshops, cards, review, quiz and certificate · Offline PWA in Italian, no account and no tracking.",
    "portatile": "Portatile · Your GitHub at home: Git clone of the site on HDD, SSD or USB stick, offline GitHub with the computer's credentials, check, history and PDF booklet. Python program with no dependencies, installable PWA.",
    "tutor-digitale": "Tutor Digitale: tech lessons tailored to you, from first steps to expert · random quizzes, exercises, clients, release form and PDF certificate · PWA, works offline too",
    "psicologo-digitale": "Psicologo Digitale · The listening room — session with Neura, six questionnaires, eight-step path and PDF report for the professional. Static, offline PWA in Italian.",
    "naturopata-digitale": "Naturopata Digitale · The herb garden: plants, remedies and natural wellbeing · Offline PWA in Italian, no account and no tracking.",
    "consulente-digitale": "Consulente Digitale: the brain that chooses, updates and optimises your devices · Windows · Linux · macOS",
    "nonni-teach": "Nonni Teach · Technology told calmly, one episode at a time: podcast and static site with feed, no account.",
    "feniceos": "FeniceOS · Lightweight, ready-to-use Debian-based live Linux distribution: for old and new computers.",
    "grande-quiz": "Il Grande Quiz dell'Informatica · Questions and interactive manuals to learn computer science by playing · offline, no account.",
    "professore-digitale": "Cattedra Digitale Portatile – offline digital literacy",
    "catena-doro-tv": "Catena d'Oro: TV Party Edition · Living-room multiplayer quiz for TV and smartphone, 100% offline, PWA in Italian with no account and no tracking.",
    "fioridiluce": "Website and WordPress theme for the Fiori di Luce ODV association — theme 1.0.5 with events, bookings, newsletter and a Support us page",
}

# Titoli e presentazioni delle guide in inglese, come nel sito.
GUIDE_EN = {
    "backup": ("Backups: your photos and documents kept safe",
               "The 3-2-1 rule and how to turn on automatic backup on Windows, Mac, Linux and phone."),
    "truffe": ("Online scams: how to recognise them and what to do",
               "Warning signs, the most common scams and what to do straight away if you've fallen for one."),
    "vendere-donare": ("Before selling, giving away or throwing out a computer or a phone",
                       "Copying your data, signing out of accounts, wiping everything safely and where to take it."),
    "password": ("Passwords and secure logins, without going crazy",
                 "Passwords you can remember, a password manager, two-step verification, digital ID."),
    "pc-veloce": ("A faster computer, for free, in one afternoon",
                  "Start-up programs, free space, browser, cleaning and when an SSD is worth it."),
    "spid-cie-io-pec": ("SPID, CIE, IO, PEC and digital signature, explained calmly",
                        "What they are, what they are for, what they cost and how to use them, without jargon: the guide for people over sixty."),
}

# Nomi del listino e tipi di licenza in inglese.
VOCE_EN = {
    "Linux": "Linux", "Windows": "Windows", "Mac": "Mac", "iPhone o iPad": "iPhone or iPad",
    "Check-up diagnostico": "Diagnostic check-up",
    "Seconda vita": "Second life",
    "Seconda vita Windows": "Second life Windows",
    "Seconda vita Mac": "Second life Mac",
    "Turbo": "Turbo", "Turbo Windows": "Turbo Windows", "Turbo Mac": "Turbo Mac",
    "Configurazione e trasferimento dati": "Setup and data transfer",
    "una tantum": "one-off", "un anno": "one year",
    "un anno, fino a 6 persone": "one year, up to 6 people",
}

MESI_IT = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno",
           "luglio", "agosto", "settembre", "ottobre", "novembre", "dicembre"]
MESI_EN = ["January", "February", "March", "April", "May", "June",
           "July", "August", "September", "October", "November", "December"]

NUMERI = {
    "it": {1: "un", 2: "due", 3: "tre", 4: "quattro", 5: "cinque", 6: "sei",
           7: "sette", 8: "otto", 9: "nove", 10: "dieci", 11: "undici", 12: "dodici",
           13: "tredici", 14: "quattordici", 15: "quindici"},
    "en": {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six",
           7: "seven", 8: "eight", 9: "nine", 10: "ten", 11: "eleven", 12: "twelve",
           13: "thirteen", 14: "fourteen", 15: "fifteen"},
}

# Tutti i testi fissi delle slide, lingua per lingua. I nomi dei progetti e i
# nomi del listino restano in italiano: le traduzioni sono in DESC_EN, GUIDE_EN e
# VOCE_EN. I segnaposto {n}, {N}, {l} ecc. vengono riempiti con i dati del sito.
TESTI = {
    "it": {
        "apertura_titolo": TITOLO,
        "apertura_kicker": "Per schermo grande, passo passo",
        "apertura_paragrafo": "Non presento {n} programmi: presento un modo di pensare l'informatica. "
                              "{N} progetti sono {n} porte dello stesso edificio.",
        "apertura_voci": [
            "**Gratis**, senza pubblicità e senza account",
            "**Offline**: dopo il primo avvio funziona anche senza rete",
            "**Italiano semplice**, frasi brevi, contrasto alto, testi ingrandibili",
            "**Codice MIT** e contenuti **CC BY-NC-SA 4.0**",
            "Nessun dato che esce dal dispositivo",
        ],
        "apertura_nota": "Apertura: il patto vale per tutti e {n} i progetti. Lasciarlo a schermo mentre si parla.",
        "apertura_domanda": "Cosa vi aspettate da oggi?",

        "struttura_titolo": "Come è fatto il sito",
        "struttura_kicker": "Tre parti, un solo patto",
        "struttura_home": "Home",
        "struttura_home_voci": [
            "Listino della rigenerazione (computer, lezioni, licenze)",
            "Le schede dei progetti con versione e link",
            "Le {g} guide pratiche",
            "Calcolatori di preventivo e di risparmio",
            "Prenotazione del primo incontro",
        ],
        "struttura_progetti": "Progetti",
        "struttura_progetti_testo": "{T} progetti, ognuno con la sua scheda.",
        "struttura_guide": "Guide",
        "struttura_guide_testo": "{G} guide passo passo, anche in {l} lingue.",
        "struttura_nota": "Mostrare la home dal vivo: il sito è la presentazione.",
        "struttura_domanda": "Quale parte del sito vi sembra più utile per voi?",

        "mappa_titolo": "{N} progetti, in una mappa",
        "mappa_kicker": "Una radice, tre famiglie, un solo patto",
        "mappa_radice": "La radice",
        "mappa_radice_testo": "**{titolo}** — il sistema che fa tornare usabile un computer vecchio",
        "mappa_famiglie": FAMIGLIE,
        "mappa_altri": "Altri progetti (fuori dalla famiglia)",
        "mappa_patto": "Il patto",
        "mappa_patto_testo": "Gratis, offline, senza account: {n} progetti, una sola promessa: nessuno resta fuori.",
        "mappa_nota": "Fermarsi su ogni famiglia e dire il nome dei progetti che contiene.",
        "mappa_domanda": "Quale progetto vi incuriosisce di più?",

        "qr_titolo": "I progetti, uno per uno",
        "qr_kicker": "Un codice per aprire ogni progetto dal telefono",
        "qr_nota": "Inquadrare il codice con la fotocamera del telefono: si apre il progetto, senza copiare indirizzi.",
        "qr_domanda": "Quale progetto aprite per primo?",

        "progetto_kicker": "Progetto del sito",
        "progetto_versione": "Versione ",
        "progetto_nota": "Aprire il progetto dal vivo, se la rete lo permette.",
        "progetto_domanda": "Quale problema reale risolve questo progetto per voi?",

        "guide_titolo": "Le {g} guide pratiche",
        "guide_kicker": "Saperi che si tramandano",
        "guide_nota": "Le guide esistono anche in {l} lingue.",
        "guide_domanda": "Quale guida vorreste leggere per prima?",

        "guida_kicker": "Guida pratica",
        "guida_lingue": "Disponibile in: ",
        "guida_nota": "Aprire la guida dal vivo.",
        "guida_domanda": "A chi la consigliereste?",

        "listino_computer_titolo": "Il listino: computer e dispositivi",
        "listino_computer_kicker": "Prezzi chiari, check-up sempre gratis",
        "listino_computer_sezione": "Rigenerazione computer e dispositivi",
        "listino_gratis_testo": "{gratis}: {prezzo} per tutti i computer.",
        "listino_computer_nota": "I prezzi si aggiornano nel listino della home: qui una sintesi.",
        "listino_computer_domanda": "Quale di questi servizi vi interessa di più?",

        "listino_lezioni_titolo": "Il listino: lezioni e licenze",
        "listino_lezioni_kicker": "Tutto il resto del listino",
        "listino_lezioni_sezione": "Lezioni",
        "listino_lezioni_voci": [
            "1 · Primo incontro — **GRATIS** (20 minuti)",
            "2 · Lezione a domicilio — {domicilio} l'ora",
            "3 · Pacchetto 5 lezioni — {pacchetto} (5 ore)",
            "4 · Lezione online — {online} l'ora",
        ],
        "listino_lezioni_piu": "Due persone della stessa famiglia: +{piu}\u00a0€ l'ora. "
                               "Spostamento compreso entro {km} km.",
        "listino_licenze_sezione": "Licenze",
        "listino_licenze_testo": "Prezzi ufficiali, licenze a parte: {voci}. "
                                 "Le alternative gratuite (LibreOffice, Pages, Numbers, Keynote) bastano per molti.",
        "listino_lezioni_nota": "Prezzi aggiornati dalla home.",
        "listino_lezioni_domanda": "Quale pacchetto vi sembra più adatto a voi?",

        "privacy_titolo": "Privacy e accessibilità",
        "privacy_kicker": "Cosa il sito fa e non fa",
        "privacy_fa": "Cosa fa",
        "privacy_fa_voci": [
            "Funziona offline dopo il primo avvio",
            "Nessun account, nessun tracciamento",
            "Nessun dato che esce dal dispositivo",
            "Contrasto alto, testi ingrandibili, navigazione da tastiera",
        ],
        "privacy_non": "Cosa non fa",
        "privacy_non_voci": [
            "Non è un corso a pagamento",
            "Non è un'app che chiede i tuoi dati",
            "Non è un marchio da comprare",
        ],
        "privacy_paragrafo": "Privacy e dichiarazione di accessibilità sono pagine a parte, in italiano.",
        "privacy_nota": "Leggere la dichiarazione di accessibilità se serve.",
        "privacy_domanda": "Cosa vi dà più fiducia in un sito del genere?",

        "aula_titolo": "Usarla in aula: tempi, soste e compiti",
        "aula_kicker": "25–30 minuti, oppure 12 nella versione breve",
        "aula_tempi": "Tempi e soste",
        "aula_tempi_voci": [
            "0–3′ · apertura",
            "3–8′ · struttura del sito",
            "8–12′ · mappa dei {n} progetti",
            "12–22′ · le schede: **tre, non {n}**",
            "22–26′ · listino, privacy, come si comincia",
            "26–30′ · la frase da portarsi a casa",
        ],
        "aula_pubblico": "Cosa far fare al pubblico",
        "aula_pubblico_voci": [
            "Alzata di mano: chi ha un computer fermo in casa?",
            "Il sito aperto sul telefono, provato in modalità aereo",
            "Un quiz solo, fatto tutti insieme",
            "Un foglietto: a chi lo mostrerei domani",
            "In chiusura: una domanda a testa, non un riassunto",
        ],
        "aula_nota": "Tre schede da fermare; se manca tempo, si tiene la mappa.",
        "aula_domanda": "Quale scheda fermiamo insieme oggi?",

        "promessa_titolo": "Una sola promessa",
        "promessa_kicker": "Tutti i progetti, in un elenco solo",
        "promessa_testo": "Gratis, offline, senza account, in italiano: {T} progetti e un solo patto: nessuno resta fuori.",
        "promessa_nota": "Lasciare a schermo durante le domande: c'è tutto il sito.",
        "promessa_domanda": "Quale progetto portereste a casa oggi?",

        "chiusura_titolo": "La frase da portarsi a casa",
        "chiusura_kicker": "Danilo D'Auria · Tecnologia Gentile",
        "chiusura_citazione": "La fenice non è un logo: è il gesto di far rinascere "
                              "quello che il mercato chiama vecchio. "
                              "{N} progetti, una sola promessa: nessuno resta fuori.",
        "chiusura_nota": "Ultima slide lasciata a schermo: contiene la promessa e l'indirizzo del sito.",
        "chiusura_domanda": "A chi lo mostrereste domani?",
    },
    "en": {
        "apertura_titolo": TITOLO_EN,
        "apertura_kicker": "For a big screen, step by step",
        "apertura_paragrafo": "I am not presenting {n} programs: I am presenting a way of thinking about computing. "
                              "{N} projects are {n} doors of the same building.",
        "apertura_voci": [
            "**Free**, no ads and no account",
            "**Offline**: after the first launch it works without a network too",
            "**Plain Italian**, short sentences, high contrast, text can be enlarged",
            "**MIT code** and **CC BY-NC-SA 4.0** content",
            "No data leaves the device",
        ],
        "apertura_nota": "Opening: the promise applies to all {n} projects. Leave it on screen while speaking.",
        "apertura_domanda": "What do you expect from today?",

        "struttura_titolo": "How the site is built",
        "struttura_kicker": "Three parts, one promise",
        "struttura_home": "Home",
        "struttura_home_voci": [
            "Price list for refurbishment (computers, lessons, licences)",
            "The project cards with version and link",
            "The {g} practical guides",
            "Quote and savings calculators",
            "Booking the first meeting",
        ],
        "struttura_progetti": "Projects",
        "struttura_progetti_testo": "{T} projects, each with its own card.",
        "struttura_guide": "Guides",
        "struttura_guide_testo": "{G} step-by-step guides, also in {l} languages.",
        "struttura_nota": "Show the home page live: the site is the presentation.",
        "struttura_domanda": "Which part of the site seems most useful to you?",

        "mappa_titolo": "The {n} projects, on one map",
        "mappa_kicker": "One root, three families, one promise",
        "mappa_radice": "The root",
        "mappa_radice_testo": "**{titolo}** — the system that makes an old computer usable again",
        "mappa_famiglie": FAMIGLIE_EN,
        "mappa_altri": "Other projects (outside the family)",
        "mappa_patto": "The promise",
        "mappa_patto_testo": "Free, offline, no account: {n} projects, one promise: nobody is left out.",
        "mappa_nota": "Stop at each family and say the names of the projects in it.",
        "mappa_domanda": "Which project makes you most curious?",

        "qr_titolo": "The projects, one by one",
        "qr_kicker": "A code to open each project from your phone",
        "qr_nota": "Point the phone camera at the code: the project opens, with no address to copy.",
        "qr_domanda": "Which project will you open first?",

        "progetto_kicker": "Project on the site",
        "progetto_versione": "Version ",
        "progetto_nota": "Open the project live, if the network allows it.",
        "progetto_domanda": "Which real problem does this project solve for you?",

        "guide_titolo": "The {g} practical guides",
        "guide_kicker": "Knowledge handed down",
        "guide_nota": "The guides are also available in {l} languages.",
        "guide_domanda": "Which guide would you like to read first?",

        "guida_kicker": "Practical guide",
        "guida_lingue": "Available in: ",
        "guida_nota": "Open the guide live.",
        "guida_domanda": "Who would you recommend it to?",

        "listino_computer_titolo": "The price list: computers and devices",
        "listino_computer_kicker": "Clear prices, check-up always free",
        "listino_computer_sezione": "Computer and device refurbishment",
        "listino_gratis_testo": "{gratis}: {prezzo} for all computers.",
        "listino_computer_nota": "Prices are updated in the home price list: this is a summary.",
        "listino_computer_domanda": "Which of these services interests you most?",

        "listino_lezioni_titolo": "The price list: lessons and licences",
        "listino_lezioni_kicker": "Everything else on the price list",
        "listino_lezioni_sezione": "Lessons",
        "listino_lezioni_voci": [
            "1 · First meeting — **FREE** (20 minutes)",
            "2 · Lesson at home — {domicilio} per hour",
            "3 · Pack of 5 lessons — {pacchetto} (5 hours)",
            "4 · Online lesson — {online} per hour",
        ],
        "listino_lezioni_piu": "Two people from the same family: +{piu}\u00a0€ per hour. "
                               "Travel included within {km} km.",
        "listino_licenze_sezione": "Licences",
        "listino_licenze_testo": "Official prices, licences aside: {voci}. "
                                 "Free alternatives (LibreOffice, Pages, Numbers, Keynote) are enough for many.",
        "listino_lezioni_nota": "Prices updated from the home page.",
        "listino_lezioni_domanda": "Which package seems best for you?",

        "privacy_titolo": "Privacy and accessibility",
        "privacy_kicker": "What the site does and does not do",
        "privacy_fa": "What it does",
        "privacy_fa_voci": [
            "Works offline after the first launch",
            "No account, no tracking",
            "No data leaves the device",
            "High contrast, enlargeable text, keyboard navigation",
        ],
        "privacy_non": "What it does not do",
        "privacy_non_voci": [
            "It is not a paid course",
            "It is not an app that asks for your data",
            "It is not a brand to buy",
        ],
        "privacy_paragrafo": "Privacy and accessibility are separate pages, in Italian.",
        "privacy_nota": "Read the accessibility statement if needed.",
        "privacy_domanda": "What gives you most trust in a site like this?",

        "aula_titolo": "Using it in class: timings, pauses and tasks",
        "aula_kicker": "25–30 minutes, or 12 in the short version",
        "aula_tempi": "Timings and pauses",
        "aula_tempi_voci": [
            "0–3′ · opening",
            "3–8′ · how the site is built",
            "8–12′ · map of the {n} projects",
            "12–22′ · the cards: **three, not {n}**",
            "22–26′ · price list, privacy, how to start",
            "26–30′ · the sentence to take home",
        ],
        "aula_pubblico": "What to ask the audience",
        "aula_pubblico_voci": [
            "Hands up: who has a computer sitting idle at home?",
            "The site open on the phone, tried in airplane mode",
            "One quiz only, done all together",
            "A slip of paper: who would I show it to tomorrow",
            "At the end: one question each, not a summary",
        ],
        "aula_nota": "Stop at three cards; if time is short, keep the map.",
        "aula_domanda": "Which card shall we look at together today?",

        "promessa_titolo": "One promise",
        "promessa_kicker": "All the projects, in one list",
        "promessa_testo": "Free, offline, no account, in Italian: {T} projects and one promise: nobody is left out.",
        "promessa_nota": "Leave it on screen during questions: the whole site is here.",
        "promessa_domanda": "Which project would you take home today?",

        "chiusura_titolo": "The sentence to take home",
        "chiusura_kicker": "Danilo D'Auria · Tecnologia Gentile",
        "chiusura_citazione": "The phoenix is not a logo: it is the gesture of bringing back to life "
                              "what the market calls old. "
                              "{N} projects, one promise: nobody is left out.",
        "chiusura_nota": "Last slide left on screen: it holds the promise and the site address.",
        "chiusura_domanda": "Who would you show it to tomorrow?",
    },
}

# --- dati ----------------------------------------------------------------

def leggi_json(relativo):
    return json.loads((RADICE / relativo).read_text(encoding="utf-8"))


def codice_della_pagina():
    """index.html più il codice esterno (script.<impronta>.js): il listino vive lì."""
    codice = (RADICE / "index.html").read_text(encoding="utf-8")
    for percorso in sorted(RADICE.glob("script.*.js")):
        codice += percorso.read_text(encoding="utf-8")
    return codice


def leggi_listino():
    """Il listino dei servizi, preso dalla stessa LISTINO che usa la home."""
    codice = codice_della_pagina()
    sistemi = []
    for nome, pacc in re.findall(r'\w+:\s*\{ nome: "([^"]+)", pacc: \[(.*?)\] \}', codice):
        voci = [(titolo, int(prezzo), bool(da)) for titolo, prezzo, da in
                re.findall(r'\["\w+", "([^"]+)", (\d+)(, true)?\]', pacc)]
        sistemi.append((nome, voci))
    if not sistemi:
        raise SystemExit("Listino non trovato nella home.")
    return sistemi


def leggi_licenze():
    """Le licenze a pagamento, con gli stessi prezzi del listino della home."""
    codice = codice_della_pagina()
    return [(nome, tipo, int(valore)) for nome, tipo, valore in
            re.findall(r'\["\w+", "([^"]+)", "([^"]+)", (\d+)\]', codice)]


def data_dati():
    """La data dell'ultima modifica ai dati da cui nasce la presentazione."""
    try:
        sorgenti = ["progetti.json", "guide/elenco.json", "lezioni.json", "index.html"]
        sorgenti += [p.name for p in sorted(RADICE.glob("script.*.js"))]
        esito = subprocess.run(
            ["git", "log", "-1", "--format=%cs", "--"] + sorgenti,
            cwd=str(RADICE), capture_output=True, text=True, timeout=10)
        if esito.returncode == 0 and esito.stdout.strip():
            return esito.stdout.strip()
    except Exception:
        pass
    try:
        return leggi_json("progetti.json").get("aggiornato") or datetime.now().strftime("%Y-%m-%d")
    except Exception:
        return datetime.now().strftime("%Y-%m-%d")


def data_in_parole(iso, lingua="it"):
    """2026-12-15 diventa «15 dicembre 2026» oppure «15 December 2026»."""
    try:
        anno, mese, giorno = iso.split("-")
        mesi = MESI_IT if lingua == "it" else MESI_EN
        return "%d %s %s" % (int(giorno), mesi[int(mese) - 1], anno)
    except Exception:
        return iso


def prezzo(valore, da=False, lingua="it"):
    """Il prezzo in grassetto; zero diventa GRATIS (FREE in inglese)."""
    if valore == 0:
        return "**FREE**" if lingua == "en" else "**GRATIS**"
    prefisso = ("from " if lingua == "en" else "da ") if da else ""
    return "**" + prefisso + str(valore) + "\u00a0€**"


def in_parole(n, lingua="it"):
    return NUMERI[lingua].get(n, str(n))


def qr_data_uri(testo):
    """Un QR in SVG come data URI (stessa libreria di volantino e biglietti)."""
    try:
        import segno
    except ImportError:
        return ""
    b = io.BytesIO()
    segno.make(testo, error="m").save(b, kind="svg", scale=3, border=2,
                                     dark="#14232e", light="#ffffff", xmldecl=False, omitsize=True)
    return "data:image/svg+xml;base64," + base64.b64encode(b.getvalue()).decode("ascii")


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


def togli_titolo(descrizione, titolo):
    """La descrizione non ripete il titolo, che è già in cima alla slide."""
    if descrizione.casefold().startswith(titolo.casefold()):
        descrizione = descrizione[len(titolo):].lstrip(" ·:—–-")
        descrizione = descrizione[:1].upper() + descrizione[1:]
    return descrizione


def blocchi_descrizione(descrizione, titolo):
    """Descrizione in paragrafo e punti separati da «·»."""
    descrizione = togli_titolo(descrizione, titolo)
    parti = [x.strip() for x in descrizione.split("·") if x.strip()]
    if not parti:
        return []
    blocchi = [blocco("paragrafo", testo=parti[0])]
    if len(parti) > 1:
        blocchi.append(blocco("elenco", voci=parti[1:]))
    return blocchi


def costruisci_slide(lingua="it"):
    """Le slide nella lingua scelta (it o en), dagli stessi dati veri del sito."""
    T = TESTI[lingua]
    desc = DESC_EN if lingua == "en" else {}
    guide_trad = GUIDE_EN if lingua == "en" else {}
    voci_trad = VOCE_EN if lingua == "en" else {}
    s = []

    progetti = leggi_json("progetti.json")["progetti"]
    guide = leggi_json("guide/elenco.json")
    lezioni = leggi_json("lezioni.json")
    listino = leggi_listino()
    licenze = leggi_licenze()

    # «undici» sono i progetti della famiglia (radice + tre famiglie): gli altri,
    # come Fioridiluce, restano in «Altri progetti (fuori dalla famiglia)». Così i
    # numeri sono gli stessi della home e della lezione.
    per_nome = {p["nome"]: p for p in progetti}
    nomi_famiglia = [PROGETTO_RADICE] + [n for _, nomi in T["mappa_famiglie"] for n in nomi]
    n_famiglia = len({n for n in nomi_famiglia if n in per_nome})
    n_progetti = in_parole(n_famiglia, lingua)
    n_tutti = in_parole(len(progetti), lingua)
    n_guide = in_parole(len(guide), lingua)
    n_lingue = in_parole(len({l for g in guide for l in g.get("lingue", ["it"])}), lingua)
    N = n_progetti.capitalize()
    TUTTI = n_tutti.capitalize()
    G = n_guide.capitalize()

    valori = {"n": n_progetti, "N": N, "t": n_tutti, "T": TUTTI, "g": n_guide, "G": G, "l": n_lingue}

    def testo(chiave, **kw):
        return T[chiave].format(**{**valori, **kw})

    def voci(chiave):
        return [v.format(**valori) for v in T[chiave]]

    def guida(g):
        return guide_trad.get(g["id"], (g["titolo"], g["breve"]))

    # 1. apertura
    s.append(slide(
        T["apertura_titolo"],
        T["apertura_kicker"],
        blocchi=[
            blocco("paragrafo", testo=testo("apertura_paragrafo")),
            blocco("elenco", voci=T["apertura_voci"]),
        ],
        note=[testo("apertura_nota")],
        domanda=T["apertura_domanda"],
    ))

    # 2. struttura del sito
    s.append(slide(
        T["struttura_titolo"],
        T["struttura_kicker"],
        blocchi=[
            blocco("sezione", testo=T["struttura_home"]),
            blocco("elenco", voci=voci("struttura_home_voci")),
            blocco("sezione", testo=T["struttura_progetti"]),
            blocco("paragrafo", testo=testo("struttura_progetti_testo")),
            blocco("sezione", testo=T["struttura_guide"]),
            blocco("paragrafo", testo=testo("struttura_guide_testo")),
        ],
        note=[T["struttura_nota"]],
        domanda=T["struttura_domanda"],
    ))

    # 3. mappa dei progetti
    titoli = {p["nome"]: p["titolo"] for p in progetti}
    usati = set()
    blocchi_mappa = []
    if PROGETTO_RADICE in titoli:
        blocchi_mappa += [
            blocco("sezione", testo=T["mappa_radice"]),
            blocco("paragrafo", testo=testo("mappa_radice_testo", titolo=titoli[PROGETTO_RADICE])),
        ]
        usati.add(PROGETTO_RADICE)
    for famiglia, nomi in T["mappa_famiglie"]:
        presenti = [titoli[n] for n in nomi if n in titoli]
        if presenti:
            blocchi_mappa += [blocco("sezione", testo=famiglia),
                              blocco("paragrafo", testo=" · ".join(presenti))]
            usati.update(nomi)
    altri = [t for n, t in titoli.items() if n not in usati]
    if altri:
        blocchi_mappa += [blocco("sezione", testo=T["mappa_altri"]),
                          blocco("paragrafo", testo=" · ".join(altri))]
    blocchi_mappa += [
        blocco("sezione", testo=T["mappa_patto"]),
        blocco("paragrafo", testo=testo("mappa_patto_testo")),
    ]
    s.append(slide(
        testo("mappa_titolo"),
        T["mappa_kicker"],
        blocchi=blocchi_mappa,
        note=[T["mappa_nota"]],
        domanda=T["mappa_domanda"],
    ))

    # i QR dei progetti (famiglia prima, poi gli altri): per aprirli dal telefono
    voci_qr = []
    visti_qr = set()
    for nome in nomi_famiglia + [p["nome"] for p in progetti]:
        if nome in visti_qr or nome not in per_nome:
            continue
        visti_qr.add(nome)
        p = per_nome[nome]
        img = qr_data_uri(p.get("sito") or p.get("github") or "")
        if img:
            voci_qr.append((p["titolo"], img))
    if voci_qr:
        s.append(slide(
            T["qr_titolo"],
            T["qr_kicker"],
            blocchi=[blocco("codici", voci=voci_qr)],
            note=[T["qr_nota"]],
            domanda=T["qr_domanda"],
        ))

    # una slide per progetto
    for p in progetti:
        descrizione = (desc.get(p.get("nome")) or (p.get("descrizione") or "")).strip()
        blocchi = blocchi_descrizione(descrizione, p["titolo"])
        firma = []
        if (p.get("versione") or "").strip():
            firma.append(T["progetto_versione"] + p["versione"])
        if (p.get("linguaggio") or "").strip():
            firma.append(p["linguaggio"])
        if firma:
            blocchi.append(blocco("paragrafo", testo=" · ".join(firma)))
        s.append(slide(
            p["titolo"],
            T["progetto_kicker"],
            blocchi=blocchi,
            note=[T["progetto_nota"]],
            domanda=T["progetto_domanda"],
            link=p.get("sito", ""),
        ))

    # le guide
    s.append(slide(
        testo("guide_titolo"),
        T["guide_kicker"],
        blocchi=[
            blocco("elenco", voci=[" — ".join(guida(g)) for g in guide]),
        ],
        note=[testo("guide_nota")],
        domanda=T["guide_domanda"],
    ))

    # una slide per guida
    for g in guide:
        titolo_g, breve_g = guida(g)
        s.append(slide(
            titolo_g,
            T["guida_kicker"],
            blocchi=[
                blocco("paragrafo", testo=breve_g),
                blocco("paragrafo", testo=T["guida_lingue"] + ", ".join(g.get("lingue", ["it"]))),
            ],
            note=[T["guida_nota"]],
            domanda=T["guida_domanda"],
            link="https://danilodauria.github.io/guide/" + g["id"] + ".html",
        ))

    # listino
    gratis = list(dict.fromkeys(titolo for _, voci_servizio in listino for titolo, valore, _ in voci_servizio
                                if valore == 0))
    voci_listino = []
    for nome, voci_servizio in listino:
        pezzi = []
        for titolo, valore, da in voci_servizio:
            if valore == 0:
                continue
            nome_voce = titolo.split(" · ")[0]
            pezzi.append(voci_trad.get(nome_voce, nome_voce) + " " + prezzo(valore, da, lingua))
        if pezzi:
            voci_listino.append("**" + voci_trad.get(nome, nome) + "**: " + ", ".join(pezzi))
    prezzi_lezioni = {
        "domicilio": prezzo(lezioni["domicilio_ora"], lingua=lingua),
        "pacchetto": prezzo(lezioni["pacchetto_5"], lingua=lingua),
        "online": prezzo(lezioni["online_ora"], lingua=lingua),
    }
    voci_lezioni = [v.format(**prezzi_lezioni) for v in T["listino_lezioni_voci"]]
    voci_licenze = [nome + " **" + str(valore) + "\u00a0€** (" + voci_trad.get(tipo, tipo) + ")"
                    for nome, tipo, valore in licenze]
    testo_licenze = T["listino_licenze_testo"].format(voci=" · ".join(voci_licenze))
    blocchi_listino = [
        blocco("sezione", testo=T["listino_computer_sezione"]),
        blocco("elenco", voci=voci_listino),
    ]
    if gratis:
        nomi_gratis = ", ".join(voci_trad.get(x, x) for x in gratis)
        blocchi_listino.insert(1, blocco("paragrafo", testo=T["listino_gratis_testo"].format(
            gratis=nomi_gratis, prezzo=prezzo(0, lingua=lingua))))
    s.append(slide(
        T["listino_computer_titolo"],
        T["listino_computer_kicker"],
        blocchi=blocchi_listino,
        note=[T["listino_computer_nota"]],
        domanda=T["listino_computer_domanda"],
    ))

    s.append(slide(
        T["listino_lezioni_titolo"],
        T["listino_lezioni_kicker"],
        blocchi=[
            blocco("sezione", testo=T["listino_lezioni_sezione"]),
            blocco("elenco", voci=voci_lezioni),
            blocco("paragrafo", testo=T["listino_lezioni_piu"].format(
                piu=lezioni["persona_in_piu_ora"], km=lezioni["km_compresi"])),
            blocco("sezione", testo=T["listino_licenze_sezione"]),
            blocco("paragrafo", testo=testo_licenze),
        ],
        note=[T["listino_lezioni_nota"]],
        domanda=T["listino_lezioni_domanda"],
    ))

    # privacy e accessibilità
    s.append(slide(
        T["privacy_titolo"],
        T["privacy_kicker"],
        blocchi=[
            blocco("sezione", testo=T["privacy_fa"]),
            blocco("elenco", voci=T["privacy_fa_voci"]),
            blocco("sezione", testo=T["privacy_non"]),
            blocco("elenco", voci=T["privacy_non_voci"]),
            blocco("paragrafo", testo=T["privacy_paragrafo"]),
        ],
        note=[T["privacy_nota"]],
        domanda=T["privacy_domanda"],
    ))

    # uso in aula
    s.append(slide(
        T["aula_titolo"],
        T["aula_kicker"],
        blocchi=[
            blocco("sezione", testo=T["aula_tempi"]),
            blocco("elenco", voci=voci("aula_tempi_voci")),
            blocco("sezione", testo=T["aula_pubblico"]),
            blocco("elenco", voci=T["aula_pubblico_voci"]),
        ],
        note=[T["aula_nota"]],
        domanda=T["aula_domanda"],
    ))

    # una sola promessa: tutti i progetti in un elenco solo, con il link alla lezione
    s.append(slide(
        T["promessa_titolo"],
        T["promessa_kicker"],
        blocchi=[
            blocco("paragrafo", testo=T["promessa_testo"].format(**valori)),
            blocco("elenco", voci=[p["titolo"] for p in progetti], compatto=True),
        ],
        note=[T["promessa_nota"]],
        domanda=T["promessa_domanda"],
        link=PAGINA_LEZIONE,
    ))

    # chiusura
    s.append(slide(
        T["chiusura_titolo"],
        T["chiusura_kicker"],
        blocchi=[
            blocco("citazione", testo=testo("chiusura_citazione")),
        ],
        note=[T["chiusura_nota"]],
        domanda=T["chiusura_domanda"],
    ))

    return s


# --- scrittura ------------------------------------------------------------

def destinazione(lingua):
    if lingua == "it":
        return DESTINAZIONE
    return RADICE / "presentazione" / lingua / "index.html"


def indirizzo(lingua):
    return PAGINA if lingua == "it" else PAGINA_EN


def costruisci(lingua, slide, totale, data_testo):
    if lingua == "it":
        etichette, titolo, descrizione = ETICHETTE, TITOLO, DESCRIZIONE
        pdf = "../pdf/Danilo_DAuria_Presentazione.pdf"
        piede = "Dati aggiornati al " + data_testo
        locale = "it_IT"
    else:
        etichette, titolo, descrizione = ETICHETTE_EN, TITOLO_EN, DESCRIZIONE_EN
        pdf = "../pdf/Danilo_DAuria_Presentazione_EN.pdf"
        piede = "Data updated on " + data_testo
        locale = "en_GB"
    corpo = "\n    ".join(rendi_slide(s, i, totale, etichette, piede=piede)
                          for i, s in enumerate(slide, start=1))
    barra = rendi_barra(etichette, totale, lingua=lingua, lingue=LINGUE, pdf=pdf)
    return pagina(titolo, descrizione, indirizzo(lingua), "presentazione-" + lingua + ".jpg",
                  corpo, barra, lingua=lingua, locale=locale,
                  alternati=[(codice, indirizzo(codice)) for codice in LINGUE],
                  predefinito=PAGINA, note_nascoste=True)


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
    data_iso = data_dati()
    for lingua in LINGUE:
        slide = costruisci_slide(lingua)
        totale = len(slide)
        print("Slide generate (" + lingua + "): " + str(totale))
        data_testo = data_in_parole(data_iso, lingua)
        pagina_html = costruisci(lingua, slide, totale, data_testo)
        dove = destinazione(lingua)
        dove.parent.mkdir(parents=True, exist_ok=True)
        if lingua == "it":
            backup_precedente()
        dove.write_text(pagina_html, encoding="utf-8")
        print("Scritto: " + str(dove) + " (" + str(dove.stat().st_size) + " byte)")


if __name__ == "__main__":
    main()
