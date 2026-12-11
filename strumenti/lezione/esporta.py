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

Un solo file per pagina, nessuna risorsa esterna, nessuna dipendenza: si apre da
disco (file://) e si stampa in PDF A4 orizzontale, note del relatore comprese.

Autore: Danilo D'Auria · MIT.
"""

import html
import json
import pathlib
import re

RADICE = pathlib.Path(__file__).resolve().parents[2]
SORGENTE = RADICE / "lezione" / "lezione.md"

TITOLO = "Una sola visione, dieci progetti"
# I meta e la carta social dicono le stesse parole della pagina. Le carte le disegna
# strumenti/social/anteprime.py (voci "lezione-<lingua>" in PAGINE): se cambia qui,
# cambia anche là.
PAGINA = "https://danilodauria.github.io/lezione/"
# La carta social è una per lingua: anteprime/lezione-<lingua>.jpg, disegnata da
# strumenti/social/anteprime.py (voce "lezione-<lingua>" in PAGINE).
DESCRIZIONE = ("Tecnologia Gentile: dieci progetti, un solo patto. "
               "La lezione in 21 slide, da proiettare o stampare.")

# Le sei pagine: l'italiano nella cartella della lezione, le altre in una sottocartella.
LINGUE = ["it", "en", "fr", "es", "de", "ro"]
LOCALE = {"it": "it_IT", "en": "en_GB", "fr": "fr_FR",
          "es": "es_ES", "de": "de_DE", "ro": "ro_RO"}

# Le parole della pagina che non stanno nella lezione: barra e meta.
ETICHETTE = {
    "it": {"sito": "← Il sito", "scaletta": "Scaletta", "stampa": "Stampa",
           "schermo": "Schermo intero", "relatore": "Relatore", "lingua": "Lingua",
           "descrizione": DESCRIZIONE},
    "en": {"sito": "← The site", "scaletta": "Running order", "stampa": "Print",
           "schermo": "Full screen", "relatore": "Speaker", "lingua": "Language",
           "descrizione": "Gentle Technology: ten projects, one promise. "
                          "The lesson in 21 slides, to project or to print."},
    "fr": {"sito": "← Le site", "scaletta": "Déroulé", "stampa": "Imprimer",
           "schermo": "Plein écran", "relatore": "Intervenant", "lingua": "Langue",
           "descrizione": "Technologie bienveillante : dix projets, une seule promesse. "
                          "La leçon en 21 diapositives, à projeter ou à imprimer."},
    "es": {"sito": "← El sitio", "scaletta": "Guion", "stampa": "Imprimir",
           "schermo": "Pantalla completa", "relatore": "Ponente", "lingua": "Idioma",
           "descrizione": "Tecnología amable: diez proyectos, una sola promesa. "
                          "La lección en 21 diapositivas, para proyectar o imprimir."},
    "de": {"sito": "← Die Website", "scaletta": "Ablauf", "stampa": "Drucken",
           "schermo": "Vollbild", "relatore": "Referent", "lingua": "Sprache",
           "descrizione": "Freundliche Technik: zehn Projekte, ein Versprechen. "
                          "Die Lektion in 21 Folien, zum Projizieren oder Drucken."},
    "ro": {"sito": "← Site-ul", "scaletta": "Scenariu", "stampa": "Imprimă",
           "schermo": "Ecran complet", "relatore": "Vorbitor", "lingua": "Limbă",
           "descrizione": "Tehnologia blândă: zece proiecte, o singură promisiune. "
                          "Lecția în 21 de diapozitive, de proiectat sau de tipărit."},
}

IMMAGINE = re.compile("!" + r"\[([^\]]*)\]\(([^)]+)\)")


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


def inline(testo):
    """Grassetto, corsivo e immagini dentro una riga di testo."""
    testo = html.escape(testo, quote=False)
    testo = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", testo)
    testo = re.sub(r"\*(.+?)\*", r"<em>\1</em>", testo)
    return IMMAGINE.sub(r'<img src="\2" alt="\1">', testo)


def attributo(testo):
    """Testo sicuro dentro un attributo HTML."""
    return html.escape(testo, quote=True)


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


# --- pagina --------------------------------------------------------------


def rendi_blocchi(blocchi, traduci):
    parti = []
    for b in blocchi:
        tipo = b["tipo"]
        if tipo == "sezione":
            parti.append('<h2 class="sezione">' + inline(traduci(b["testo"])) + "</h2>")
        elif tipo == "elenco":
            voci = "".join("<li>" + inline(traduci(v)) + "</li>" for v in b["voci"])
            parti.append("<ul>" + voci + "</ul>")
        elif tipo == "numerato":
            voci = "".join("<li>" + inline(traduci(v)) + "</li>" for v in b["voci"])
            parti.append("<ol>" + voci + "</ol>")
        elif tipo == "citazione":
            parti.append("<blockquote>" + inline(traduci(b["testo"])) + "</blockquote>")
        elif tipo == "nota":
            parti.append('<p class="nota-testo">' + inline(traduci(b["testo"])) + "</p>")
        else:
            parti.append("<p>" + inline(traduci(b["testo"])) + "</p>")
    return "\n      ".join(parti)


def rendi_slide(corrente, numero, totale, traduci, etichette):
    pezzi = ['<section class="slide" id="s' + str(numero) + '">']
    pezzi.append("<h1>" + inline(traduci(corrente["titolo"])) + "</h1>")
    if corrente["kicker"]:
        pezzi.append('<p class="kicker">' + inline(traduci(corrente["kicker"])) + "</p>")
    corpo = rendi_blocchi(corrente["blocchi"], traduci)
    if corpo:
        pezzi.append(corpo)
    if corrente["note"]:
        note = " ".join(inline(traduci(n)) for n in corrente["note"])
        pezzi.append('<p class="relatore"><span>' + inline(etichette["relatore"]) + "</span> " + note + "</p>")
    pezzi.append('<p class="numero">' + str(numero) + " / " + str(totale) + "</p>")
    pezzi.append("</section>")
    return "\n    ".join(pezzi)


def rendi_barra(lingua, totale):
    """La barra in alto: contatore, lingue, ritorno al sito, scaletta, stampa, schermo."""
    etichette = ETICHETTE[lingua]
    # Da lezione/ si torna al sito con ../index.html; da lezione/<lingua>/ con ../../index.html.
    base = "" if lingua == "it" else "../"

    righe = ['<header class="barra">',
             '  <span id="contatore">1 / ' + str(totale) + "</span>",
             '  <nav class="lingue" aria-label="' + attributo(etichette["lingua"]) + '">']
    for codice in LINGUE:
        nome = codice.upper()
        if codice == lingua:
            righe.append('    <span class="attuale" lang="' + codice + '">' + nome + "</span>")
        else:
            dove = base if codice == "it" else base + codice + "/"
            righe.append('    <a href="' + dove + '" hreflang="' + codice + '" lang="' + codice + '">'
                         + nome + "</a>")
    righe.append("  </nav>")
    righe.append('  <a class="voce" href="' + base + '../index.html">'
                 + inline(etichette["sito"]) + "</a>")
    righe.append('  <a class="voce" href="' + base + 'scaletta-aula.html">'
                 + inline(etichette["scaletta"]) + "</a>")
    righe.append('  <button type="button" onclick="window.print()">'
                 + inline(etichette["stampa"]) + "</button>")
    righe.append('  <button type="button" onclick="schermoIntero()">'
                 + inline(etichette["schermo"]) + "</button>")
    righe.append("</header>")
    return "\n".join(righe)


STILE = """
:root{--ink:#14232e;--soft:#53646f;--oro:#a4711a;--carta:#f7f1e6;--velo:#ece1cd}
*{box-sizing:border-box}
html,body{margin:0;height:100%}
body{background:var(--ink);color:var(--ink);font:400 19px/1.5 "Segoe UI",system-ui,sans-serif}
.barra{position:fixed;top:0;left:0;right:0;height:46px;display:flex;gap:10px;align-items:center;padding:0 18px;background:rgba(20,35,46,.94);color:var(--carta);font-size:14px;z-index:10}
.barra span{margin-right:auto;letter-spacing:.04em;color:var(--velo)}
.barra button,.barra .voce{font:inherit;color:var(--carta);background:transparent;border:1px solid rgba(247,241,230,.4);border-radius:999px;padding:5px 14px;cursor:pointer;text-decoration:none}
.barra button:hover,.barra .voce:hover{border-color:var(--carta)}
.lingue{display:flex;gap:8px;align-items:center;font-size:12px;letter-spacing:.08em;text-transform:uppercase}
.lingue a{color:var(--velo);text-decoration:none}
.lingue a:hover{color:var(--carta)}
.lingue .attuale{color:var(--carta);border-bottom:1px solid var(--oro)}
main{height:100%;overflow-y:auto;scroll-snap-type:y mandatory}
.slide{position:relative;min-height:100vh;scroll-snap-align:start;background:var(--carta);padding:92px 76px 72px;display:flex;flex-direction:column;gap:16px}
.slide h1{font:600 40px/1.15 Georgia,"Times New Roman",serif;margin:0;max-width:28ch}
.kicker{color:var(--oro);font-size:20px;margin:0}
.sezione{font-weight:600;font-size:15px;letter-spacing:.06em;text-transform:uppercase;color:var(--oro);margin:16px 0 -6px}
p{margin:0;max-width:64ch}
ul,ol{margin:0;padding-left:24px;max-width:64ch}
li{margin:0 0 10px}
blockquote{margin:0;font:400 30px/1.35 Georgia,"Times New Roman",serif;max-width:36ch}
.nota-testo{color:var(--soft);font-style:italic}
.relatore{margin-top:auto;padding-top:18px;border-top:1px solid var(--velo);color:var(--soft);font-size:15px;max-width:72ch}
.relatore span{color:var(--oro);text-transform:uppercase;font-size:12px;letter-spacing:.08em;margin-right:8px}
.numero{position:absolute;right:76px;bottom:24px;color:var(--soft);font-size:13px}
@page{size:A4 landscape;margin:12mm}
@media print{
  body{background:#fff}
  .barra{display:none}
  main{height:auto;overflow:visible}
  .slide{min-height:auto;page-break-after:always;padding:0 0 10mm 0;gap:10px}
  .slide:last-child{page-break-after:auto}
  .numero{position:static;align-self:flex-end;margin-top:6px}
  .relatore{margin-top:14px}
}
@media (max-width:700px){
  /* Sul telefono la barra resta su una riga: tasti più piccoli e niente
     «Schermo intero», che da tastiera è ancora il tasto f. */
  .barra{height:44px;flex-wrap:nowrap;gap:4px;padding:0 8px;font-size:11px;overflow:hidden}
  .barra span{letter-spacing:0}
  .barra button,.barra .voce{padding:3px 7px;white-space:nowrap}
  .barra button:last-child{display:none}
  .lingue{gap:4px;font-size:10px;letter-spacing:.04em}
  .slide{padding:76px 24px 56px}
  .slide h1{font-size:30px}
  blockquote{font-size:23px}
  .numero{right:24px}
}
"""


SCRIPT = """
const slides = Array.prototype.slice.call(document.querySelectorAll(".slide"));
const contatore = document.getElementById("contatore");
let posizione = 0;
let bloccato = false;
let pronto = false;
let attesa = 0;

function aggiorna() {
  contatore.textContent = (posizione + 1) + " / " + slides.length;
}

function ancora(n) {
  return "#s" + (n + 1);
}

// L'indirizzo segue la slide: così il tasto indietro torna alla slide di prima e il
// collegamento a una slide si può salvare. Da file:// history non è sempre permesso:
// in quel caso si cambia solo l'ancora, che funziona comunque.
function scrivi(spingere) {
  const nuovo = ancora(posizione);
  if (window.location.hash === nuovo) return;
  try {
    history[spingere ? "pushState" : "replaceState"](null, "", nuovo);
  } catch (errore) {
    if (spingere) {
      window.location.hash = nuovo;
    } else {
      window.location.replace(nuovo);
    }
  }
}

function mostra(n, spingere) {
  posizione = Math.max(0, Math.min(slides.length - 1, n));
  bloccato = true;
  slides[posizione].scrollIntoView({ behavior: "smooth", block: "start" });
  aggiorna();
  scrivi(spingere !== false);
  clearTimeout(attesa);
  attesa = setTimeout(function () { bloccato = false; }, 700);
}

function schermoIntero() {
  if (document.fullscreenElement) {
    document.exitFullscreen();
  } else {
    document.documentElement.requestFullscreen();
  }
}

document.addEventListener("keydown", function (e) {
  const tasto = e.key;
  if (tasto === "ArrowRight" || tasto === "PageDown" || tasto === " ") {
    e.preventDefault();
    mostra(posizione + 1);
  } else if (tasto === "ArrowLeft" || tasto === "PageUp") {
    e.preventDefault();
    mostra(posizione - 1);
  } else if (tasto === "Home") {
    e.preventDefault();
    mostra(0);
  } else if (tasto === "End") {
    e.preventDefault();
    mostra(slides.length - 1);
  } else if (tasto === "f") {
    schermoIntero();
  } else if (tasto === "p") {
    window.print();
  }
});

slides.forEach(function (s, n) {
  s.addEventListener("click", function (e) {
    if (e.target.closest("a")) return;
    mostra(n + 1);
  });
});

function numeroDaAncora() {
  const trovato = /^#s(\\d+)$/.exec(window.location.hash);
  if (!trovato) return null;
  const numero = parseInt(trovato[1], 10);
  return numero >= 1 && numero <= slides.length ? numero : null;
}

const iniziale = numeroDaAncora();
if (iniziale !== null) {
  posizione = iniziale - 1;
  slides[posizione].scrollIntoView({ block: "start" });
  aggiorna();
}
setTimeout(function () { pronto = true; }, 400);

// Il tasto indietro del browser riporta alla slide precedente invece di uscire.
window.addEventListener("popstate", function () {
  const numero = numeroDaAncora();
  if (numero !== null) {
    mostra(numero - 1, false);
  }
});

const osservatore = new IntersectionObserver(function (voci) {
  voci.forEach(function (v) {
    if (!v.isIntersecting || !pronto) return;
    const n = slides.indexOf(v.target);
    if (n === posizione) return;
    posizione = n;
    aggiorna();
    if (!bloccato) scrivi(true);
  });
}, { threshold: 0.55 });
slides.forEach(function (s) { osservatore.observe(s); });
"""


# --- scrittura -----------------------------------------------------------


def costruisci(lingua, slide, totale, traduci):
    """La pagina intera di una lingua."""
    etichette = ETICHETTE[lingua]
    titolo = traduci(TITOLO)
    descrizione = etichette["descrizione"]
    corpo = "\n    ".join(rendi_slide(s, i, totale, traduci, etichette)
                          for i, s in enumerate(slide, start=1))

    testa = [
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        "<title>" + inline(titolo) + "</title>",
        '<meta name="description" content="' + attributo(descrizione) + '">',
        '<link rel="canonical" href="' + indirizzo(lingua) + '">',
    ]
    # Ogni pagina nomina le altre cinque: così chi arriva in inglese può passare all'italiano.
    for codice in LINGUE:
        testa.append('<link rel="alternate" hreflang="' + codice + '" href="'
                     + indirizzo(codice) + '">')
    testa.append('<link rel="alternate" hreflang="x-default" href="' + PAGINA + '">')
    testa += [
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="Danilo D&#x27;Auria">',
        '<meta property="og:locale" content="' + LOCALE[lingua] + '">',
        '<meta property="og:title" content="' + attributo(titolo) + '">',
        '<meta property="og:description" content="' + attributo(descrizione) + '">',
        '<meta property="og:url" content="' + indirizzo(lingua) + '">',
    ]
    # Ogni lingua ha la sua carta social (titolo nella lingua della pagina), così chi
    # condivide il link vede un'anteprima nella lingua giusta.
    sociale = "https://danilodauria.github.io/anteprime/lezione-" + lingua + ".jpg"
    testa += [
        '<meta property="og:image" content="' + sociale + '">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta property="og:image:type" content="image/jpeg">',
        '<meta property="og:image:alt" content="' + attributo(titolo) + '">',
        '<meta name="twitter:card" content="summary_large_image">',
        '<meta name="twitter:image" content="' + sociale + '">',
    ]
    testa += [
        '<meta name="twitter:title" content="' + attributo(titolo) + '">',
        '<meta name="twitter:description" content="' + attributo(descrizione) + '">',
        "<style>" + STILE + "</style>",
    ]

    return (
        "<!DOCTYPE html>\n"
        '<html lang="' + lingua + '">\n'
        "<head>\n"
        + "\n".join(testa) + "\n"
        "</head>\n"
        "<body>\n"
        + rendi_barra(lingua, totale) + "\n"
        '<main id="palco">\n    ' + corpo + "\n</main>\n"
        "<script>" + SCRIPT + "</script>\n"
        "</body>\n"
        "</html>\n"
    )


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
        pagina = costruisci(lingua, slide, totale, traduci)
        dove = destinazione(lingua)
        dove.parent.mkdir(parents=True, exist_ok=True)
        dove.write_text(pagina, encoding="utf-8")
        print(lingua + " · senza traduzione: " + str(len(mancanti))
              + " · " + str(dove.stat().st_size) + " byte · " + str(dove))
        for frase in mancanti:
            print("   manca: " + frase)


if __name__ == "__main__":
    main()
