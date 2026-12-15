#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Costruisce la pagina presentazione/index.html.

    py -3 strumenti/presentazione/esporta.py      (dalla radice del sito g3)

Legge i dati veri del sito — progetti.json, guide/elenco.json, lezioni.json e il
listino della home (LISTINO e LICENZE_P in index.html) — e aggiunge slide fisse
(intro, struttura del sito, listino, privacy e accessibilità, uso in aula,
chiusura). Prezzi e numeri vengono dai dati, così restano allineati alla home.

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
import re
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

# La mappa dei progetti, come nella lezione: una radice, tre famiglie, il patto.
PROGETTO_RADICE = "feniceos"
FAMIGLIE = [
    ("Imparare", ["professore-digitale", "tutor-digitale", "grande-quiz"]),
    ("Capire e curarsi", ["psicologo-digitale", "naturopata-digitale", "consulente-digitale"]),
    ("Fare e conservare", ["artigianato-digitale", "portatile", "nonni-teach"]),
]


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


def prezzo(valore, da=False):
    """Il prezzo in grassetto; zero diventa GRATIS."""
    if valore == 0:
        return "**GRATIS**"
    return "**" + ("da " if da else "") + str(valore) + "\u00a0€**"


NUMERI = {1: "un", 2: "due", 3: "tre", 4: "quattro", 5: "cinque", 6: "sei",
          7: "sette", 8: "otto", 9: "nove", 10: "dieci", 11: "undici", 12: "dodici"}


def in_parole(n):
    return NUMERI.get(n, str(n))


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
        descrizione = (p.get("descrizione") or "").strip()
        # il titolo è già in cima alla slide: non si ripete nel testo
        if descrizione.casefold().startswith(p["titolo"].casefold()):
            descrizione = descrizione[len(p["titolo"]):].lstrip(" ·:—–-")
            descrizione = descrizione[:1].upper() + descrizione[1:]
        # spezza sulla "·" per avere punti leggibili
        parti = [x.strip() for x in descrizione.split("·") if x.strip()]
        blocchi = []
        if parti:
            blocchi.append(blocco("paragrafo", testo=parti[0]))
            if len(parti) > 1:
                blocchi.append(blocco("elenco", voci=parti[1:]))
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
