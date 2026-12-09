#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Costruisce il pacchetto offline della lezione.

    py -3 strumenti/lezione/esporta.py      (dalla radice del sito g3)

Legge  lezione/lezione.md
Scrive lezione/index.html

Un solo file di uscita, nessuna risorsa esterna, nessuna dipendenza: si apre da
disco (file://) e si stampa in PDF A4 orizzontale, note del relatore comprese.

Autore: Danilo D'Auria · MIT.
"""

import html
import pathlib
import re

RADICE = pathlib.Path(__file__).resolve().parents[2]
SORGENTE = RADICE / "lezione" / "lezione.md"
DESTINAZIONE = RADICE / "lezione" / "index.html"

TITOLO = "Una sola visione, dieci progetti"
# I meta e la carta social dicono le stesse parole della pagina. La carta la disegna
# strumenti/social/anteprime.py (voce "lezione-it" in PAGINE): se cambia qui, cambia anche là.
PAGINA = "https://danilodauria.github.io/lezione/"
SOCIALE = "https://danilodauria.github.io/anteprime/lezione-it.jpg"
DESCRIZIONE = ("Tecnologia Gentile: dieci progetti, un solo patto. "
                "La lezione in 21 slide, da proiettare o stampare.")

IMMAGINE = re.compile("!" + r"\[([^\]]*)\]\(([^)]+)\)")


# --- testo ---------------------------------------------------------------


def inline(testo):
    """Grassetto, corsivo e immagini dentro una riga di testo."""
    testo = html.escape(testo, quote=False)
    testo = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", testo)
    testo = re.sub(r"\*(.+?)\*", r"<em>\1</em>", testo)
    return IMMAGINE.sub(r'<img src="\2" alt="\1">', testo)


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


# --- pagina --------------------------------------------------------------


def rendi_blocchi(blocchi):
    parti = []
    for b in blocchi:
        tipo = b["tipo"]
        if tipo == "sezione":
            parti.append('<h2 class="sezione">' + inline(b["testo"]) + "</h2>")
        elif tipo == "elenco":
            voci = "".join("<li>" + inline(v) + "</li>" for v in b["voci"])
            parti.append("<ul>" + voci + "</ul>")
        elif tipo == "numerato":
            voci = "".join("<li>" + inline(v) + "</li>" for v in b["voci"])
            parti.append("<ol>" + voci + "</ol>")
        elif tipo == "citazione":
            parti.append("<blockquote>" + inline(b["testo"]) + "</blockquote>")
        elif tipo == "nota":
            parti.append('<p class="nota-testo">' + inline(b["testo"]) + "</p>")
        else:
            parti.append("<p>" + inline(b["testo"]) + "</p>")
    return "\n      ".join(parti)


def rendi_slide(corrente, numero, totale):
    pezzi = ['<section class="slide" id="s' + str(numero) + '">']
    pezzi.append("<h1>" + inline(corrente["titolo"]) + "</h1>")
    if corrente["kicker"]:
        pezzi.append('<p class="kicker">' + inline(corrente["kicker"]) + "</p>")
    corpo = rendi_blocchi(corrente["blocchi"])
    if corpo:
        pezzi.append(corpo)
    if corrente["note"]:
        note = " ".join(inline(n) for n in corrente["note"])
        pezzi.append('<p class="relatore"><span>Relatore</span> ' + note + "</p>")
    pezzi.append('<p class="numero">' + str(numero) + " / " + str(totale) + "</p>")
    pezzi.append("</section>")
    return "\n    ".join(pezzi)


STILE = """
:root{--ink:#14232e;--soft:#53646f;--oro:#a4711a;--carta:#f7f1e6;--velo:#ece1cd}
*{box-sizing:border-box}
html,body{margin:0;height:100%}
body{background:var(--ink);color:var(--ink);font:400 19px/1.5 "Segoe UI",system-ui,sans-serif}
.barra{position:fixed;top:0;left:0;right:0;height:46px;display:flex;gap:10px;align-items:center;padding:0 18px;background:rgba(20,35,46,.94);color:var(--carta);font-size:14px;z-index:10}
.barra span{margin-right:auto;letter-spacing:.04em;color:var(--velo)}
.barra button,.barra .voce{font:inherit;color:var(--carta);background:transparent;border:1px solid rgba(247,241,230,.4);border-radius:999px;padding:5px 14px;cursor:pointer;text-decoration:none}
.barra button:hover,.barra .voce:hover{border-color:var(--carta)}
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
  .slide{padding:78px 24px 56px}
  .slide h1{font-size:30px}
  blockquote{font-size:23px}
  .numero{right:24px}
}
"""


SCRIPT = """
const slides = Array.prototype.slice.call(document.querySelectorAll(".slide"));
const contatore = document.getElementById("contatore");
let posizione = 0;

function aggiorna() {
  contatore.textContent = (posizione + 1) + " / " + slides.length;
}

function mostra(n) {
  posizione = Math.max(0, Math.min(slides.length - 1, n));
  slides[posizione].scrollIntoView({ behavior: "smooth", block: "start" });
  aggiorna();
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

if (window.location.hash) {
  const numero = parseInt(window.location.hash.replace("#s", ""), 10);
  if (numero >= 1 && numero <= slides.length) {
    posizione = numero - 1;
    slides[posizione].scrollIntoView({ block: "start" });
    aggiorna();
  }
}

const osservatore = new IntersectionObserver(function (voci) {
  voci.forEach(function (v) {
    if (v.isIntersecting) {
      posizione = slides.indexOf(v.target);
      aggiorna();
    }
  });
}, { threshold: 0.55 });
slides.forEach(function (s) { osservatore.observe(s); });
"""


# --- scrittura -----------------------------------------------------------


def main():
    if not SORGENTE.exists():
        raise SystemExit("Manca " + str(SORGENTE))

    slide = analizza(SORGENTE.read_text(encoding="utf-8"))
    if not slide:
        raise SystemExit("Nessuna slide riconosciuta: servono righe che iniziano con '## '.")

    totale = len(slide)
    corpo = "\n    ".join(rendi_slide(s, i, totale) for i, s in enumerate(slide, start=1))

    pagina = (
        "<!DOCTYPE html>\n"
        '<html lang="it">\n'
        "<head>\n"
        '<meta charset="utf-8">\n'
        '<meta name="viewport" content="width=device-width, initial-scale=1">\n'
        "<title>" + TITOLO + "</title>\n"
        '<meta name="description" content="' + DESCRIZIONE + '">\n'
        '<link rel="canonical" href="' + PAGINA + '">\n'
        '<meta property="og:type" content="website">\n'
        '<meta property="og:site_name" content="Danilo D&#x27;Auria">\n'
        '<meta property="og:locale" content="it_IT">\n'
        '<meta property="og:title" content="' + TITOLO + '">\n'
        '<meta property="og:description" content="' + DESCRIZIONE + '">\n'
        '<meta property="og:url" content="' + PAGINA + '">\n'
        '<meta property="og:image" content="' + SOCIALE + '">\n'
        '<meta property="og:image:width" content="1200">\n'
        '<meta property="og:image:height" content="630">\n'
        '<meta property="og:image:type" content="image/jpeg">\n'
        '<meta property="og:image:alt" content="' + TITOLO + '">\n'
        '<meta name="twitter:card" content="summary_large_image">\n'
        '<meta name="twitter:title" content="' + TITOLO + '">\n'
        '<meta name="twitter:description" content="' + DESCRIZIONE + '">\n'
        '<meta name="twitter:image" content="' + SOCIALE + '">\n'
        "<style>" + STILE + "</style>\n"
        "</head>\n"
        "<body>\n"
        '<header class="barra">\n'
        '  <span id="contatore">1 / ' + str(totale) + "</span>\n"
        '  <a class="voce" href="../index.html">← Il sito</a>\n'
        '  <a class="voce" href="scaletta-aula.html">Scaletta</a>\n'
        '  <button type="button" onclick="window.print()">Stampa</button>\n'
        '  <button type="button" onclick="schermoIntero()">Schermo intero</button>\n'
        "</header>\n"
        '<main id="palco">\n    ' + corpo + "\n</main>\n"
        "<script>" + SCRIPT + "</script>\n"
        "</body>\n"
        "</html>\n"
    )

    DESTINAZIONE.parent.mkdir(parents=True, exist_ok=True)
    DESTINAZIONE.write_text(pagina, encoding="utf-8")

    print("Slide lette: " + str(totale))
    print("Scritto: " + str(DESTINAZIONE))
    print("Peso: " + str(DESTINAZIONE.stat().st_size) + " byte")


if __name__ == "__main__":
    main()
