#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Costruisce la pagina presentazione/index.html (italiano) e presentazione/en/index.html (inglese).

    py -3 strumenti/presentazione/esporta.py      (dalla radice del sito g3)

Legge i dati veri del sito — progetti.json, guide/elenco.json, lezioni.json e il
listino della home (LISTINO e LICENZE_P in index.html) — e aggiunge slide fisse
(intro, struttura del sito, listino, privacy e accessibilità, uso in aula,
chiusura). Prezzi e numeri vengono dai dati, così restano allineati alla home.

Due lingue: italiano e inglese. I nomi dei progetti restano in italiano in tutte
e due. Ogni slide ha un riquadro «Domanda per i partecipanti» visibile a tutti,
e note del relatore nascoste fino al tasto n; nel piede c'è la data dei dati.

Barra, stile, navigazione e meta vengono dal motore comune strumenti/comune/slide.py,
lo stesso che usa la lezione (strumenti/lezione/esporta.py).

Prima di sovrascrivere, copia la pagina attuale in presentazione/backup/ e in
presentazione/precedente.html, tenendo gli ultimi 5 backup (la cartella è locale,
non va su GitHub).

Autore: Danilo D'Auria · MIT.
"""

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
    ("Imparare", ["professore-digitale", "tutor-digitale", "grande-quiz"]),
    ("Capire e curarsi", ["psicologo-digitale", "naturopata-digitale", "consulente-digitale"]),
    ("Fare e conservare", ["artigianato-digitale", "portatile", "nonni-teach"]),
]
FAMIGLIE_EN = [
    ("Learning", ["professore-digitale", "tutor-digitale", "grande-quiz"]),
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


# --- dati ----------------------------------------------------------------

def leggi_json(relativo):
    return json.loads((RADICE / relativo).read_text(encoding="utf-8"))


def leggi_listino():
    """Il listino dei servizi, preso dalla stessa LISTINO che usa la home."""
    codice = (RADICE / "index.html").read_text(encoding="utf-8")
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
    codice = (RADICE / "index.html").read_text(encoding="utf-8")
    return [(nome, tipo, int(valore)) for nome, tipo, valore in
            re.findall(r'\["\w+", "([^"]+)", "([^"]+)", (\d+)\]', codice)]


def data_dati():
    """La data dell'ultima modifica ai dati da cui nasce la presentazione."""
    try:
        esito = subprocess.run(
            ["git", "log", "-1", "--format=%cs", "--", "progetti.json",
             "guide/elenco.json", "lezioni.json", "index.html"],
            cwd=str(RADICE), capture_output=True, text=True, timeout=10)
        testo = esito.stdout.strip()
        if esito.returncode == 0 and testo:
            return testo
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


def prezzo(valore, da=False):
    """Il prezzo in grassetto; zero diventa GRATIS."""
    if valore == 0:
        return "**GRATIS**"
    return "**" + ("da " if da else "") + str(valore) + "\u00a0€**"


def prezzo_en(valore, da=False):
    """Il prezzo in grassetto; zero diventa FREE."""
    if valore == 0:
        return "**FREE**"
    return "**" + ("from " if da else "") + str(valore) + "\u00a0€**"


NUMERI = {1: "un", 2: "due", 3: "tre", 4: "quattro", 5: "cinque", 6: "sei",
          7: "sette", 8: "otto", 9: "nove", 10: "dieci", 11: "undici", 12: "dodici"}
NUMERI_EN = {1: "one", 2: "two", 3: "three", 4: "four", 5: "five", 6: "six",
             7: "seven", 8: "eight", 9: "nine", 10: "ten", 11: "eleven", 12: "twelve"}


def in_parole(n):
    return NUMERI.get(n, str(n))


def in_parole_en(n):
    return NUMERI_EN.get(n, str(n))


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
    blocchi = []
    if parti:
        blocchi.append(blocco("paragrafo", testo=parti[0]))
        if len(parti) > 1:
            blocchi.append(blocco("elenco", voci=parti[1:]))
    return blocchi


def costruisci_slide():
    """Le slide in italiano, dai dati veri del sito."""
    s = []

    progetti = leggi_json("progetti.json")["progetti"]
    guide = leggi_json("guide/elenco.json")
    lezioni = leggi_json("lezioni.json")
    listino = leggi_listino()
    licenze = leggi_licenze()

    n_progetti = in_parole(len(progetti))
    n_guide = in_parole(len(guide))
    n_lingue = in_parole(len({l for g in guide for l in g.get("lingue", ["it"])}))

    # 1. apertura
    s.append(slide(
        "Presentazione: tutto il sito, in aula",
        "Per schermo grande, passo passo",
        blocchi=[
            blocco("paragrafo", testo=f"Non presento {n_progetti} programmi: presento un modo di pensare l'informatica. "
                                     f"{n_progetti.capitalize()} progetti sono {n_progetti} porte dello stesso edificio."),
            blocco("elenco", voci=[
                "**Gratis**, senza pubblicità e senza account",
                "**Offline**: dopo il primo avvio funziona anche senza rete",
                "**Italiano semplice**, frasi brevi, contrasto alto, testi ingrandibili",
                "**Codice MIT** e contenuti **CC BY-NC-SA 4.0**",
                "Nessun dato che esce dal dispositivo",
            ]),
        ],
        note=[f"Apertura: il patto vale per tutti e {n_progetti} i progetti. Lasciarlo a schermo mentre si parla."],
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
                f"I {n_progetti} progetti con versione e link",
                f"Le {n_guide} guide pratiche",
                "Calcolatori di preventivo e di risparmio",
                "Prenotazione del primo incontro",
            ]),
            blocco("sezione", testo="Progetti"),
            blocco("paragrafo", testo=f"{n_progetti.capitalize()} app, tutte PWA, tutte offline, tutte in italiano."),
            blocco("sezione", testo="Guide"),
            blocco("paragrafo", testo=f"{n_guide.capitalize()} guide passo passo, anche in {n_lingue} lingue."),
        ],
        note=["Mostrare la home dal vivo: il sito è la presentazione."],
        domanda="Quale parte del sito vi sembra più utile per voi?",
    ))

    # 3. mappa dei progetti
    titoli = {p["nome"]: p["titolo"] for p in progetti}
    usati = set()
    blocchi_mappa = []
    if PROGETTO_RADICE in titoli:
        blocchi_mappa += [
            blocco("sezione", testo="La radice"),
            blocco("paragrafo", testo="**" + titoli[PROGETTO_RADICE] + "** — il sistema che fa tornare usabile un computer vecchio"),
        ]
        usati.add(PROGETTO_RADICE)
    for famiglia, nomi in FAMIGLIE:
        presenti = [titoli[n] for n in nomi if n in titoli]
        if presenti:
            blocchi_mappa += [blocco("sezione", testo=famiglia),
                              blocco("paragrafo", testo=" · ".join(presenti))]
            usati.update(nomi)
    altri = [t for n, t in titoli.items() if n not in usati]
    if altri:
        blocchi_mappa += [blocco("sezione", testo="Altri progetti"),
                          blocco("paragrafo", testo=" · ".join(altri))]
    blocchi_mappa += [
        blocco("sezione", testo="Il patto"),
        blocco("paragrafo", testo=f"Gratis, offline, senza account: {n_progetti} progetti, una sola promessa: nessuno resta fuori."),
    ]
    s.append(slide(
        f"I {n_progetti} progetti, in una mappa",
        "Una radice, tre famiglie, un solo patto",
        blocchi=blocchi_mappa,
        note=["Fermarsi su ogni famiglia e dire il nome dei progetti che contiene."],
        domanda="Quale progetto vi incuriosisce di più?",
    ))

    # una slide per progetto
    for p in progetti:
        blocchi = blocchi_descrizione((p.get("descrizione") or "").strip(), p["titolo"])
        firma = []
        if (p.get("versione") or "").strip():
            firma.append("Versione " + p["versione"])
        if (p.get("linguaggio") or "").strip():
            firma.append(p["linguaggio"])
        if firma:
            blocchi.append(blocco("paragrafo", testo=" · ".join(firma)))
        s.append(slide(
            p["titolo"],
            "Progetto del sito",
            blocchi=blocchi,
            note=["Aprire il progetto dal vivo, se la rete lo permette."],
            domanda="Quale problema reale risolve questo progetto per voi?",
            link=p.get("sito", ""),
        ))

    # le guide
    s.append(slide(
        f"Le {n_guide} guide pratiche",
        "Saperi che si tramandano",
        blocchi=[
            blocco("elenco", voci=[g["titolo"] + " — " + g["breve"] for g in guide]),
        ],
        note=[f"Le guide esistono anche in {n_lingue} lingue."],
        domanda="Quale guida vorreste leggere per prima?",
    ))

    # una slide per guida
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

    # listino
    gratis, voci_listino = [], []
    for nome, voci in listino:
        for titolo, valore, da in voci:
            if valore == 0 and titolo not in gratis:
                gratis.append(titolo)
        pezzi = [titolo.split(" · ")[0] + " " + prezzo(valore, da)
                 for titolo, valore, da in voci if valore > 0]
        if pezzi:
            voci_listino.append("**" + nome + "**: " + ", ".join(pezzi))
    voci_lezioni = [
        "1 · Primo incontro — **GRATIS** (20 minuti)",
        f"2 · Lezione a domicilio — {prezzo(lezioni['domicilio_ora'])} l'ora",
        f"3 · Pacchetto 5 lezioni — {prezzo(lezioni['pacchetto_5'])} (5 ore)",
        f"4 · Lezione online — {prezzo(lezioni['online_ora'])} l'ora",
    ]
    voci_licenze = [nome + " **" + str(valore) + "\u00a0€** (" + tipo + ")"
                    for nome, tipo, valore in licenze]
    testo_licenze = ("Prezzi ufficiali, licenze a parte: " + " · ".join(voci_licenze)
                     + ". Le alternative gratuite (LibreOffice, Pages, Numbers, Keynote) bastano per molti.")
    blocchi_listino = [
        blocco("sezione", testo="Rigenerazione computer e dispositivi"),
        blocco("elenco", voci=voci_listino),
    ]
    if gratis:
        blocchi_listino.insert(1, blocco("paragrafo", testo=", ".join(gratis) + ": " + prezzo(0) + " per tutti i computer."))
    s.append(slide(
        "Il listino: computer e dispositivi",
        "Prezzi chiari, check-up sempre gratis",
        blocchi=blocchi_listino,
        note=["I prezzi si aggiornano nel listino della home: qui una sintesi."],
        domanda="Quale di questi servizi vi interessa di più?",
    ))

    s.append(slide(
        "Il listino: lezioni e licenze",
        "Tutto il resto del listino",
        blocchi=[
            blocco("sezione", testo="Lezioni"),
            blocco("elenco", voci=voci_lezioni),
            blocco("paragrafo", testo=f"Due persone della stessa famiglia: +{lezioni['persona_in_piu_ora']}\u00a0€ l'ora. "
                                     f"Spostamento compreso entro {lezioni['km_compresi']} km."),
            blocco("sezione", testo="Licenze"),
            blocco("paragrafo", testo=testo_licenze),
        ],
        note=["Prezzi aggiornati dalla home."],
        domanda="Quale pacchetto vi sembra più adatto a voi?",
    ))

    # privacy e accessibilità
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

    # come si usa in aula
    s.append(slide(
        "Usarla in aula: tempi, soste e compiti",
        "25–30 minuti, oppure 12 nella versione breve",
        blocchi=[
            blocco("sezione", testo="Tempi e soste"),
            blocco("elenco", voci=[
                "0–3′ · apertura",
                "3–8′ · struttura del sito",
                f"8–12′ · mappa dei {n_progetti} progetti",
                f"12–22′ · le schede: **tre, non {n_progetti}**",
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
        note=["Tre schede da fermare; se manca tempo, si tiene la mappa."],
        domanda="Quale scheda fermiamo insieme oggi?",
    ))

    # chiusura
    s.append(slide(
        "La frase da portarsi a casa",
        "Danilo D'Auria · Tecnologia Gentile",
        blocchi=[
            blocco("citazione", testo=f"La fenice non è un logo: è il gesto di far rinascere "
                                      f"quello che il mercato chiama vecchio. "
                                      f"{n_progetti.capitalize()} progetti, "
                                      f"una sola promessa: nessuno resta fuori."),
        ],
        note=["Ultima slide lasciata a schermo: contiene la promessa e l'indirizzo del sito."],
        domanda="A chi lo mostrereste domani?",
    ))

    return s


def costruisci_slide_en():
    """Le slide in inglese, dagli stessi dati veri del sito."""
    s = []

    progetti = leggi_json("progetti.json")["progetti"]
    guide = leggi_json("guide/elenco.json")
    lezioni = leggi_json("lezioni.json")
    listino = leggi_listino()
    licenze = leggi_licenze()

    n_progetti = in_parole_en(len(progetti))
    n_guide = in_parole_en(len(guide))
    n_lingue = in_parole_en(len({l for g in guide for l in g.get("lingue", ["it"])}))

    # 1. apertura
    s.append(slide(
        TITOLO_EN,
        "For a big screen, step by step",
        blocchi=[
            blocco("paragrafo", testo=f"I am not presenting {n_progetti} programs: I am presenting a way of thinking about computing. "
                                     f"{n_progetti.capitalize()} projects are {n_progetti} doors of the same building."),
            blocco("elenco", voci=[
                "**Free**, no ads and no account",
                "**Offline**: after the first launch it works without a network too",
                "**Plain Italian**, short sentences, high contrast, text can be enlarged",
                "**MIT code** and **CC BY-NC-SA 4.0** content",
                "No data leaves the device",
            ]),
        ],
        note=[f"Opening: the promise applies to all {n_progetti} projects. Leave it on screen while speaking."],
        domanda="What do you expect from today?",
    ))

    # 2. struttura del sito
    s.append(slide(
        "How the site is built",
        "Three parts, one promise",
        blocchi=[
            blocco("sezione", testo="Home"),
            blocco("elenco", voci=[
                "Price list for refurbishment (computers, lessons, licences)",
                f"The {n_progetti} projects with version and link",
                f"The {n_guide} practical guides",
                "Quote and savings calculators",
                "Booking the first meeting",
            ]),
            blocco("sezione", testo="Projects"),
            blocco("paragrafo", testo=f"{n_progetti.capitalize()} apps, all PWAs, all offline, all in Italian."),
            blocco("sezione", testo="Guides"),
            blocco("paragrafo", testo=f"{n_guide.capitalize()} step-by-step guides, also in {n_lingue} languages."),
        ],
        note=["Show the home page live: the site is the presentation."],
        domanda="Which part of the site seems most useful to you?",
    ))

    # 3. mappa dei progetti
    titoli = {p["nome"]: p["titolo"] for p in progetti}
    usati = set()
    blocchi_mappa = []
    if PROGETTO_RADICE in titoli:
        blocchi_mappa += [
            blocco("sezione", testo="The root"),
            blocco("paragrafo", testo="**" + titoli[PROGETTO_RADICE] + "** — the system that makes an old computer usable again"),
        ]
        usati.add(PROGETTO_RADICE)
    for famiglia, nomi in FAMIGLIE_EN:
        presenti = [titoli[n] for n in nomi if n in titoli]
        if presenti:
            blocchi_mappa += [blocco("sezione", testo=famiglia),
                              blocco("paragrafo", testo=" · ".join(presenti))]
            usati.update(nomi)
    altri = [t for n, t in titoli.items() if n not in usati]
    if altri:
        blocchi_mappa += [blocco("sezione", testo="Other projects"),
                          blocco("paragrafo", testo=" · ".join(altri))]
    blocchi_mappa += [
        blocco("sezione", testo="The promise"),
        blocco("paragrafo", testo=f"Free, offline, no account: {n_progetti} projects, one promise: nobody is left out."),
    ]
    s.append(slide(
        f"The {n_progetti} projects, on one map",
        "One root, three families, one promise",
        blocchi=blocchi_mappa,
        note=["Stop at each family and say the names of the projects in it."],
        domanda="Which project makes you most curious?",
    ))

    # una slide per progetto
    for p in progetti:
        descrizione = (DESC_EN.get(p.get("nome")) or (p.get("descrizione") or "")).strip()
        blocchi = blocchi_descrizione(descrizione, p["titolo"])
        firma = []
        if (p.get("versione") or "").strip():
            firma.append("Version " + p["versione"])
        if (p.get("linguaggio") or "").strip():
            firma.append(p["linguaggio"])
        if firma:
            blocchi.append(blocco("paragrafo", testo=" · ".join(firma)))
        s.append(slide(
            p["titolo"],
            "Project on the site",
            blocchi=blocchi,
            note=["Open the project live, if the network allows it."],
            domanda="Which real problem does this project solve for you?",
            link=p.get("sito", ""),
        ))

    # le guide
    def guida_en(g):
        return GUIDE_EN.get(g["id"], (g["titolo"], g["breve"]))

    s.append(slide(
        f"The {n_guide} practical guides",
        "Knowledge handed down",
        blocchi=[
            blocco("elenco", voci=[guida_en(g)[0] + " — " + guida_en(g)[1] for g in guide]),
        ],
        note=[f"The guides are also available in {n_lingue} languages."],
        domanda="Which guide would you like to read first?",
    ))

    # una slide per guida
    for g in guide:
        titolo_en, breve_en = guida_en(g)
        s.append(slide(
            titolo_en,
            "Practical guide",
            blocchi=[
                blocco("paragrafo", testo=breve_en),
                blocco("paragrafo", testo="Available in: " + ", ".join(g.get("lingue", ["it"]))),
            ],
            note=["Open the guide live."],
            domanda="Who would you recommend it to?",
            link="https://danilodauria.github.io/guide/" + g["id"] + ".html",
        ))

    # listino
    gratis, voci_listino = [], []
    for nome, voci in listino:
        for titolo, valore, da in voci:
            if valore == 0 and titolo not in gratis:
                gratis.append(titolo)
        pezzi = [VOCE_EN.get(titolo.split(" · ")[0], titolo.split(" · ")[0]) + " " + prezzo_en(valore, da)
                 for titolo, valore, da in voci if valore > 0]
        if pezzi:
            voci_listino.append("**" + VOCE_EN.get(nome, nome) + "**: " + ", ".join(pezzi))
    voci_lezioni = [
        "1 · First meeting — **FREE** (20 minutes)",
        f"2 · Lesson at home — {prezzo_en(lezioni['domicilio_ora'])} per hour",
        f"3 · Pack of 5 lessons — {prezzo_en(lezioni['pacchetto_5'])} (5 hours)",
        f"4 · Online lesson — {prezzo_en(lezioni['online_ora'])} per hour",
    ]
    voci_licenze = [nome + " **" + str(valore) + "\u00a0€** (" + VOCE_EN.get(tipo, tipo) + ")"
                    for nome, tipo, valore in licenze]
    testo_licenze = ("Official prices, licences aside: " + " · ".join(voci_licenze)
                     + ". Free alternatives (LibreOffice, Pages, Numbers, Keynote) are enough for many.")
    blocchi_listino = [
        blocco("sezione", testo="Computer and device refurbishment"),
        blocco("elenco", voci=voci_listino),
    ]
    if gratis:
        nomi_gratis = ", ".join(VOCE_EN.get(x, x) for x in gratis)
        blocchi_listino.insert(1, blocco("paragrafo", testo=nomi_gratis + ": " + prezzo_en(0) + " for all computers."))
    s.append(slide(
        "The price list: computers and devices",
        "Clear prices, check-up always free",
        blocchi=blocchi_listino,
        note=["Prices are updated in the home price list: this is a summary."],
        domanda="Which of these services interests you most?",
    ))

    s.append(slide(
        "The price list: lessons and licences",
        "Everything else on the price list",
        blocchi=[
            blocco("sezione", testo="Lessons"),
            blocco("elenco", voci=voci_lezioni),
            blocco("paragrafo", testo=f"Two people from the same family: +{lezioni['persona_in_piu_ora']}\u00a0€ per hour. "
                                     f"Travel included within {lezioni['km_compresi']} km."),
            blocco("sezione", testo="Licences"),
            blocco("paragrafo", testo=testo_licenze),
        ],
        note=["Prices updated from the home page."],
        domanda="Which package seems best for you?",
    ))

    # privacy e accessibilità
    s.append(slide(
        "Privacy and accessibility",
        "What the site does and does not do",
        blocchi=[
            blocco("sezione", testo="What it does"),
            blocco("elenco", voci=[
                "Works offline after the first launch",
                "No account, no tracking",
                "No data leaves the device",
                "High contrast, enlargeable text, keyboard navigation",
            ]),
            blocco("sezione", testo="What it does not do"),
            blocco("elenco", voci=[
                "It is not a paid course",
                "It is not an app that asks for your data",
                "It is not a brand to buy",
            ]),
            blocco("paragrafo", testo="Privacy and accessibility are separate pages, in Italian."),
        ],
        note=["Read the accessibility statement if needed."],
        domanda="What gives you most trust in a site like this?",
    ))

    # uso in aula
    s.append(slide(
        "Using it in class: timings, pauses and tasks",
        "25–30 minutes, or 12 in the short version",
        blocchi=[
            blocco("sezione", testo="Timings and pauses"),
            blocco("elenco", voci=[
                "0–3′ · opening",
                "3–8′ · how the site is built",
                f"8–12′ · map of the {n_progetti} projects",
                f"12–22′ · the cards: **three, not {n_progetti}**",
                "22–26′ · price list, privacy, how to start",
                "26–30′ · the sentence to take home",
            ]),
            blocco("sezione", testo="What to ask the audience"),
            blocco("elenco", voci=[
                "Hands up: who has a computer sitting idle at home?",
                "The site open on the phone, tried in airplane mode",
                "One quiz only, done all together",
                "A slip of paper: who would I show it to tomorrow",
                "At the end: one question each, not a summary",
            ]),
        ],
        note=["Stop at three cards; if time is short, keep the map."],
        domanda="Which card shall we look at together today?",
    ))

    # chiusura
    s.append(slide(
        "The sentence to take home",
        "Danilo D'Auria · Tecnologia Gentile",
        blocchi=[
            blocco("citazione", testo=f"The phoenix is not a logo: it is the gesture of bringing back to life "
                                      f"what the market calls old. "
                                      f"{n_progetti.capitalize()} projects, "
                                      f"one promise: nobody is left out."),
        ],
        note=["Last slide left on screen: it holds the promise and the site address."],
        domanda="Who would you show it to tomorrow?",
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
    for lingua, funzione in (("it", costruisci_slide), ("en", costruisci_slide_en)):
        slide = funzione()
        if not slide:
            raise SystemExit("Nessuna slide generata (" + lingua + ").")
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
