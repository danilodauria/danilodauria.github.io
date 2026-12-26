#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Costruisce il pacchetto offline della lezione.

    py -3 strumenti/lezione/esporta.py      (dalla radice del sito g3)

Legge  lezione/lezione.md  e  i18n/<lingua>.json
Scrive lezione/index.html            (italiano)
       lezione/<lingua>/index.html   per en, fr, es, de, ro

Ogni frase italiana si cerca nel dizionario della lingua, segnaposto dei numeri
compresi. Una frase che non c'è resta in italiano e finisce nel conteggio
stampato a fine lavoro, così il buco si vede subito.

Barra, stile, navigazione e meta vengono dal motore comune strumenti/comune/slide.py,
lo stesso che usa la presentazione (strumenti/presentazione/esporta.py).

Un solo file per pagina, nessuna risorsa esterna, nessuna dipendenza: si apre da
disco (file://) e si stampa in PDF A4 orizzontale, note del relatore comprese.

Autore: Danilo D'Auria · MIT.
"""

import json
import pathlib
import re
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parents[1] / "comune"))
from slide import pagina, rendi_barra, rendi_slide  # noqa: E402

RADICE = pathlib.Path(__file__).resolve().parents[2]
SORGENTE = RADICE / "lezione" / "lezione.md"

TITOLO = "Una sola visione, undici progetti"
# I meta e la carta social dicono le stesse parole della pagina. Le carte le disegna
# strumenti/social/anteprime.py (voci "lezione-<lingua>" in PAGINE): se cambia qui,
# cambia anche là.
PAGINA = "https://danilodauria.github.io/lezione/"
# La carta social è una per lingua: anteprime/lezione-<lingua>.jpg, disegnata da
# strumenti/social/anteprime.py (voce "lezione-<lingua>" in PAGINE).
DESCRIZIONE = ("Tecnologia Gentile: undici progetti, un solo patto. "
               "La lezione in 22 slide, da proiettare o stampare.")

# Le sei pagine: l'italiano nella cartella della lezione, le altre in una sottocartella.
LINGUE = ["it", "en", "fr", "es", "de", "ro"]
LOCALE = {"it": "it_IT", "en": "en_GB", "fr": "fr_FR",
          "es": "es_ES", "de": "de_DE", "ro": "ro_RO"}

# Le parole della pagina che non stanno nella lezione: barra e meta.
ETICHETTE = {
    "it": {"sito": "← Il sito", "scaletta": "Scaletta", "pdf": "Scarica il PDF", "stampa": "Stampa",
           "schermo": "Schermo intero", "relatore": "Relatore", "lingua": "Lingua",
           "descrizione": DESCRIZIONE,
           "scarica_titolo": "Scarica la lezione",
           "scarica_testo": "Le sei versioni della lezione, una per lingua: scegliete il PDF da stampare o da inviare a scuole e associazioni."},
    "en": {"sito": "← The site", "scaletta": "Running order", "pdf": "Download PDF", "stampa": "Print",
           "schermo": "Full screen", "relatore": "Speaker", "lingua": "Language",
           "descrizione": "Gentle Technology: eleven projects, one promise. "
                          "The lesson in 22 slides, to project or to print.",
           "scarica_titolo": "Download the lesson",
           "scarica_testo": "The six versions of the lesson, one per language: choose the PDF to print or send to schools and associations."},
    "fr": {"sito": "← Le site", "scaletta": "Déroulé", "pdf": "Télécharger le PDF", "stampa": "Imprimer",
           "schermo": "Plein écran", "relatore": "Intervenant", "lingua": "Langue",
           "descrizione": "Technologie bienveillante : onze projets, une seule promesse. "
                          "La leçon en 22 diapositives, à projeter ou à imprimer.",
           "scarica_titolo": "Télécharger la leçon",
           "scarica_testo": "Les six versions de la leçon, une par langue : choisissez le PDF à imprimer ou à envoyer aux écoles et associations."},
    "es": {"sito": "← El sitio", "scaletta": "Guion", "pdf": "Descargar el PDF", "stampa": "Imprimir",
           "schermo": "Pantalla completa", "relatore": "Ponente", "lingua": "Idioma",
           "descrizione": "Tecnología amable: once proyectos, una sola promesa. "
                          "La lección en 22 diapositivas, para proyectar o imprimir.",
           "scarica_titolo": "Descargar la lección",
           "scarica_testo": "Las seis versiones de la lección, una por idioma: elige el PDF para imprimir o enviar a escuelas y asociaciones."},
    "de": {"sito": "← Die Website", "scaletta": "Ablauf", "pdf": "PDF herunterladen", "stampa": "Drucken",
           "schermo": "Vollbild", "relatore": "Referent", "lingua": "Sprache",
           "descrizione": "Freundliche Technik: elf Projekte, ein Versprechen. "
                          "Die Lektion in 22 Folien, zum Projizieren oder Drucken.",
           "scarica_titolo": "Die Lektion herunterladen",
           "scarica_testo": "Die sechs Fassungen der Lektion, eine pro Sprache: wählen Sie das PDF zum Drucken oder für Schulen und Vereine."},
    "ro": {"sito": "← Site-ul", "scaletta": "Scenariu", "pdf": "Descarcă PDF-ul", "stampa": "Imprimă",
           "schermo": "Ecran complet", "relatore": "Vorbitor", "lingua": "Limbă",
           "descrizione": "Tehnologia blândă: unsprezece proiecte, o singură promisiune. "
                          "Lecția în 22 de diapozitive, de proiectat sau de tipărit.",
           "scarica_titolo": "Descarcă lecția",
           "scarica_testo": "Cele șase versiuni ale lecției, una pe limbă: alege PDF-ul de tipărit sau de trimis la școli și asociații."},
}


def destinazione(lingua):
    """Dove finisce la pagina di una lingua."""
    if lingua == "it":
        return RADICE / "lezione" / "index.html"
    return RADICE / "lezione" / lingua / "index.html"


def indirizzo(lingua):
    """L'indirizzo pubblico della pagina, quello del canonical."""
    if lingua == "it":
        return PAGINA
    return PAGINA + lingua + "/"


# --- testo ---------------------------------------------------------------

def analizza(testo):
    """Trasforma il Markdown della lezione in una lista di slide."""
    slide = []
    corrente = None
    blocco = None

    for riga in testo.splitlines():
        riga = riga.rstrip()

        if riga.startswith("## "):
            corrente = {"titolo": riga[3:].strip(), "kicker": "", "blocchi": [], "note": []}
            slide.append(corrente)
            blocco = None
            continue
        if corrente is None:
            continue
        if not riga:
            blocco = None
            continue
        if riga.startswith("> Relatore:"):
            corrente["note"].append(riga[len("> Relatore:"):].strip())
            continue
        if riga.startswith("### "):
            blocco = {"tipo": "sezione", "testo": riga[4:].strip()}
            corrente["blocchi"].append(blocco)
            continue
        if riga.startswith("- "):
            if not blocco or blocco.get("tipo") != "elenco":
                blocco = {"tipo": "elenco", "voci": []}
                corrente["blocchi"].append(blocco)
            blocco["voci"].append(riga[2:].strip())
            continue
        if re.match(r"^\d+\.\s", riga):
            if not blocco or blocco.get("tipo") != "numerato":
                blocco = {"tipo": "numerato", "voci": []}
                corrente["blocchi"].append(blocco)
            blocco["voci"].append(re.sub(r"^\d+\.\s+", "", riga))
            continue
        if riga.startswith(">"):
            blocco = {"tipo": "citazione", "testo": riga[1:].strip()}
            corrente["blocchi"].append(blocco)
            continue
        if riga.startswith("*") and riga.endswith("*") and len(riga) > 2:
            if not corrente["blocchi"]:
                corrente["kicker"] = riga.strip("*").strip()
            else:
                blocco = {"tipo": "nota", "testo": riga.strip("*").strip()}
                corrente["blocchi"].append(blocco)
            continue

        blocco = {"tipo": "paragrafo", "testo": riga}
        corrente["blocchi"].append(blocco)

    return slide


# --- traduzioni ----------------------------------------------------------

def normalizza(testo):
    """La frase con i numeri al posto dei segnaposto: 2012 diventa {n0}."""
    numeri = []

    def sostituisci(trovato):
        numeri.append(trovato.group(0))
        return "{n" + str(len(numeri) - 1) + "}"

    return re.sub(r"\d+", sostituisci, testo), numeri


def traduttore(lingua, mancanti):
    """Una funzione che traduce una frase italiana, o la lascia com'è."""
    if lingua == "it":
        return lambda testo: testo

    dizionario = json.loads((RADICE / "i18n" / (lingua + ".json")).read_text(encoding="utf-8"))

    def traduci(testo):
        chiave = testo.replace("**", "").strip()
        if chiave in dizionario:
            return dizionario[chiave]
        forma, numeri = normalizza(chiave)
        if forma in dizionario:
            tradotto = dizionario[forma]
            for posizione, numero in enumerate(numeri):
                tradotto = tradotto.replace("{n" + str(posizione) + "}", numero)
            return tradotto
        mancanti.append(chiave)
        return testo

    return traduci


def scarica(lingua, etichette):
    """Il blocco «Scarica la lezione» con i PDF di tutte e sei le lingue."""
    base = "" if lingua == "it" else "../"
    nomi = {"it": "Italiano", "en": "English", "fr": "Français",
             "es": "Español", "de": "Deutsch", "ro": "Română"}
    voci = "".join(
        '<li><a href="' + base + '../pdf/Danilo_DAuria_Lezione_' + codice.upper() + '.pdf" download>'
        + nomi[codice] + " · PDF</a></li>" for codice in LINGUE)
    return ('\n    <section class="scarica" aria-label="' + etichette["scarica_titolo"] + '">\n'
            '      <h2>' + etichette["scarica_titolo"] + '</h2>\n'
            '      <p>' + etichette["scarica_testo"] + '</p>\n'
            '      <ul class="scarica-lingue">' + voci + '</ul>\n'
            '    </section>')


# --- scrittura -----------------------------------------------------------

def costruisci(lingua, slide, totale, traduci):
    """La pagina intera di una lingua."""
    etichette = ETICHETTE[lingua]
    titolo = traduci(TITOLO)
    descrizione = etichette["descrizione"]
    corpo = "\n    ".join(rendi_slide(s, i, totale, etichette, traduci)
                          for i, s in enumerate(slide, start=1))
    corpo += scarica(lingua, etichette)
    barra = rendi_barra(etichette, totale, lingua=lingua, lingue=LINGUE,
                        scaletta="scaletta-aula.html",
                        pdf="../pdf/Danilo_DAuria_Lezione_" + lingua.upper() + ".pdf")
    return pagina(titolo, descrizione, indirizzo(lingua),
                  "lezione-" + lingua + ".jpg", corpo, barra,
                  lingua=lingua, locale=LOCALE[lingua],
                  alternati=[(codice, indirizzo(codice)) for codice in LINGUE],
                  predefinito=PAGINA)


def main():
    if not SORGENTE.exists():
        raise SystemExit("Manca " + str(SORGENTE))

    slide = analizza(SORGENTE.read_text(encoding="utf-8"))
    if not slide:
        raise SystemExit("Nessuna slide riconosciuta: servono righe che iniziano con '## '.")

    totale = len(slide)
    print("Slide lette: " + str(totale))

    for lingua in LINGUE:
        mancanti = []
        traduci = traduttore(lingua, mancanti)
        pagina_html = costruisci(lingua, slide, totale, traduci)
        dove = destinazione(lingua)
        dove.parent.mkdir(parents=True, exist_ok=True)
        dove.write_text(pagina_html, encoding="utf-8")
        print(lingua + " · senza traduzione: " + str(len(mancanti))
              + " · " + str(dove.stat().st_size) + " byte · " + str(dove))
        for frase in mancanti:
            print("   manca: " + frase)


if __name__ == "__main__":
    main()
