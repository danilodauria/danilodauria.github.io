#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""Motore comune delle pagine a slide: lezione e presentazione.

Qui stanno una volta sola la barra in alto, lo stile, la navigazione da tastiera
e i meta della pagina (canonical, anteprima social, lingua). I due generatori,
strumenti/lezione/esporta.py e strumenti/presentazione/esporta.py, preparano
soltanto le slide e i testi.

Autore: Danilo D'Auria · licenza MIT.
"""

import html
import re

SITO = "https://danilodauria.github.io/"

IMMAGINE = re.compile("!" + r"\[([^\]]*)\]\(([^)]+)\)")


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


# --- slide ----------------------------------------------------------------

def rendi_blocchi(blocchi, traduci=None):
    """I blocchi di una slide. `traduci` è la funzione che traduce una frase."""
    t = traduci or (lambda x: x)
    parti = []
    for b in blocchi:
        tipo = b["tipo"]
        if tipo == "sezione":
            parti.append('<h2 class="sezione">' + inline(t(b["testo"])) + "</h2>")
        elif tipo == "elenco":
            voci = "".join("<li>" + inline(t(v)) + "</li>" for v in b["voci"])
            classe = ' class="compatto"' if b.get("compatto") else ""
            parti.append("<ul" + classe + ">" + voci + "</ul>")
        elif tipo == "numerato":
            voci = "".join("<li>" + inline(t(v)) + "</li>" for v in b["voci"])
            parti.append("<ol>" + voci + "</ol>")
        elif tipo == "citazione":
            parti.append("<blockquote>" + inline(t(b["testo"])) + "</blockquote>")
        elif tipo == "nota":
            parti.append('<p class="nota-testo">' + inline(t(b["testo"])) + "</p>")
        elif tipo == "codici":
            figure = "".join(
                '<div class="codice"><img src="' + attributo(img) + '" alt="QR: ' + attributo(t(nome))
                + '" width="70" height="70"><span class="didascalia">' + inline(t(nome)) + "</span></div>"
                for nome, img in b.get("voci") or [])
            parti.append('<div class="codici">' + figure + "</div>")
        else:
            parti.append("<p>" + inline(t(b["testo"])) + "</p>")
    return "\n      ".join(parti)


def rendi_slide(corrente, numero, totale, etichette, traduci=None, piede=""):
    """Una slide intera: titolo, kicker, domanda, corpo, link, note, numero.

    `piede` è una riga discreta accanto al numero, per esempio la data dei dati.
    """
    t = traduci or (lambda x: x)
    pezzi = ['<section class="slide" id="s' + str(numero) + '">']
    pezzi.append("<h1>" + inline(t(corrente["titolo"])) + "</h1>")
    if corrente.get("kicker"):
        pezzi.append('<p class="kicker">' + inline(t(corrente["kicker"])) + "</p>")
    if corrente.get("domanda"):
        pezzi.append('<aside class="domanda"><span class="domanda-etichetta">'
                     + inline(etichette["domanda"]) + "</span> "
                     + inline(t(corrente["domanda"])) + "</aside>")
    corpo = rendi_blocchi(corrente["blocchi"], traduci)
    if corpo:
        pezzi.append(corpo)
    if corrente.get("link"):
        pezzi.append('<p class="link-slide"><a href="' + attributo(corrente["link"])
                     + '" target="_blank" rel="noopener">Apri →</a></p>')
    if corrente.get("note"):
        note = " ".join(inline(t(n)) for n in corrente["note"])
        pezzi.append('<p class="relatore"><span>' + inline(etichette["relatore"])
                     + "</span> " + note + "</p>")
    numero_html = str(numero) + " / " + str(totale)
    if piede:
        numero_html += ' <span class="aggiornata">' + inline(piede) + "</span>"
    pezzi.append('<p class="numero">' + numero_html + "</p>")
    pezzi.append("</section>")
    return "\n    ".join(pezzi)


def rendi_barra(etichette, totale, lingua=None, lingue=None, scaletta=None, pdf=None):
    """La barra in alto: contatore, lingue, ritorno al sito, scaletta, PDF, stampa, schermo.

    La sezione delle lingue compare solo se si passano `lingua` e `lingue`.
    Scaletta e PDF compaiono solo se si passano i loro indirizzi relativi.
    """
    base = "" if lingua in (None, "it") else "../"
    righe = ['<header class="barra">',
             '  <span id="contatore">1 / ' + str(totale) + "</span>"]
    if lingua and lingue:
        righe.append('  <nav class="lingue" aria-label="' + attributo(etichette["lingua"]) + '">')
        for codice in lingue:
            nome = codice.upper()
            if codice == lingua:
                righe.append('    <span class="attuale" lang="' + codice + '">' + nome + "</span>")
            else:
                dove = base if codice == "it" else base + codice + "/"
                righe.append('    <a href="' + dove + '" hreflang="' + codice
                             + '" lang="' + codice + '">' + nome + "</a>")
        righe.append("  </nav>")
    righe.append('  <a class="voce" href="' + base + '../index.html">'
                 + inline(etichette["sito"]) + "</a>")
    if scaletta:
        righe.append('  <a class="voce" href="' + base + scaletta + '">'
                     + inline(etichette["scaletta"]) + "</a>")
    if pdf:
        righe.append('  <a class="voce pdf" href="' + base + pdf + '" download>'
                     + inline(etichette["pdf"]) + "</a>")
    righe.append('  <button type="button" onclick="window.print()">'
                 + inline(etichette["stampa"]) + "</button>")
    righe.append('  <button type="button" onclick="schermoIntero()">'
                 + inline(etichette["schermo"]) + "</button>")
    righe.append("</header>")
    return "\n".join(righe)


STILE = """
:root{--ink:#14232e;--soft:#53646f;--oro:#a4711a;--oro-testo:#7a5412;--carta:#f7f1e6;--velo:#ece1cd;--domanda:#1f3a2a}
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
.slide{position:relative;min-height:100vh;scroll-snap-align:start;background:var(--carta);padding:76px 76px 48px;display:flex;flex-direction:column;gap:8px}
.slide h1{font:600 40px/1.15 Georgia,"Times New Roman",serif;margin:0;max-width:28ch}
.kicker{color:var(--oro-testo);font-size:20px;margin:0}
.sezione{font-weight:600;font-size:15px;letter-spacing:.06em;text-transform:uppercase;color:var(--oro-testo);margin:10px 0 -5px}
p{margin:0;max-width:64ch}
ul,ol{margin:0;padding-left:24px;max-width:64ch}
li{margin:0 0 5px}
li:last-child{margin-bottom:0}
ul.compatto{columns:2;column-gap:32px;max-width:100%}
ul.compatto li{break-inside:avoid}
blockquote{margin:0;font:400 30px/1.35 Georgia,"Times New Roman",serif;max-width:36ch}
.nota-testo{color:var(--soft);font-style:italic}
.relatore{margin-top:auto;padding-top:14px;border-top:1px solid var(--velo);color:var(--soft);font-size:15px;max-width:72ch}
.relatore span{color:var(--oro-testo);text-transform:uppercase;font-size:12px;letter-spacing:.08em;margin-right:8px}
.numero{position:absolute;right:76px;bottom:24px;color:var(--soft);font-size:13px}
.aggiornata{margin-left:12px;font-size:12px}
.domanda{background:#eaf1ea;border-left:4px solid var(--domanda);padding:14px 18px;border-radius:8px;max-width:64ch}
.domanda-etichetta{display:block;font-size:12px;letter-spacing:.08em;text-transform:uppercase;color:var(--domanda);margin-bottom:4px;font-weight:600}
.domanda.highlight{outline:3px solid var(--oro);outline-offset:4px}
.link-slide a{color:var(--domanda);font-weight:600}
.codici{display:flex;flex-wrap:wrap;gap:8px 12px;max-width:100%}
.codici .codice{margin:0;width:88px;text-align:center;font-size:12px;line-height:1.2}
.codici .didascalia{display:block}
.codici img{display:block;width:70px;height:70px;margin:0 auto 2px;background:#fff}
.scarica{background:var(--carta);padding:84px 76px 56px;display:flex;flex-direction:column;gap:12px;scroll-snap-align:start}
.scarica h2{font:600 32px/1.15 Georgia,"Times New Roman",serif;margin:0}
.scarica-lingue{list-style:none;padding:0;margin:0;display:flex;flex-wrap:wrap;gap:10px 22px;max-width:100%}
.scarica-lingue a{color:var(--domanda);font-weight:600;font-size:18px}
@media (max-width:700px){.scarica{padding:76px 24px 56px}}
/* note del relatore: nascoste quando la pagina lo chiede (body.note-nascoste), tasto n per mostrarle */
.note-nascoste .relatore{display:none}
body.note-visibili .relatore{display:block}
@page{size:A4 landscape;margin:12mm}
@media print{
  body{background:#fff;font-size:17px;line-height:1.42}
  .barra{display:none}
  main{height:auto;overflow:visible}
  .slide{min-height:auto;page-break-after:always;padding:0 0 4mm 0;gap:5px}
  .slide:last-child{page-break-after:auto}
  .slide h1{font-size:32px}
  .kicker{font-size:17px}
  .sezione{margin:8px 0 -4px}
  li{margin-bottom:2px}
  blockquote{font-size:26px}
  .numero{position:static;align-self:flex-end;margin-top:4px}
  .relatore{display:block;margin-top:8px;padding-top:8px;font-size:13px}
  .note-nascoste .relatore{display:block}
  .scarica{display:none}
}
@media (max-width:700px){
  /* Sul telefono la barra resta su una riga: tasti più piccoli e niente
     «Schermo intero» (da tastiera è ancora il tasto f) e niente PDF. */
  .barra{height:44px;flex-wrap:nowrap;gap:4px;padding:0 8px;font-size:11px;overflow:hidden}
  .barra span{letter-spacing:0}
  .barra button,.barra .voce{padding:3px 7px;white-space:nowrap}
  .barra button:last-child{display:none}
  .barra .pdf{display:none}
  .lingue{gap:4px;font-size:10px;letter-spacing:.04em}
  .slide{padding:76px 24px 56px}
  .slide h1{font-size:30px}
  blockquote{font-size:23px}
  .numero{right:24px}
  .aggiornata{display:none}
  .domanda{max-width:100%}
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

function evidenziaDomanda() {
  const d = slides[posizione].querySelector(".domanda");
  if (!d) return;
  d.classList.add("highlight");
  d.scrollIntoView({ behavior: "smooth", block: "center" });
  setTimeout(function () { d.classList.remove("highlight"); }, 1800);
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
  } else if (tasto === "n") {
    document.body.classList.toggle("note-visibili");
  } else if (tasto === "q") {
    evidenziaDomanda();
  }
});

slides.forEach(function (s, n) {
  s.addEventListener("click", function (e) {
    if (e.target.closest("a")) return;
    mostra(n + 1);
  });
});

function numeroDaAncora() {
  const trovato = /^#s([0-9]+)$/.exec(window.location.hash);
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


# --- pagina ---------------------------------------------------------------

def pagina(titolo, descrizione, indirizzo, anteprima, corpo, barra,
           lingua="it", locale="it_IT", alternati=None, predefinito=None,
           note_nascoste=False):
    """La pagina intera: meta, anteprima social, barra, slide e script.

    `alternati` è una lista di (codice, indirizzo) per hreflang; `predefinito` è
    l'indirizzo x-default. `note_nascoste` nasconde le note del relatore finché
    non si preme il tasto n.
    """
    testa = [
        '<meta charset="utf-8">',
        '<meta name="viewport" content="width=device-width, initial-scale=1">',
        "<title>" + inline(titolo) + "</title>",
        '<meta name="description" content="' + attributo(descrizione) + '">',
        '<link rel="canonical" href="' + indirizzo + '">',
    ]
    if alternati:
        for codice, url in alternati:
            testa.append('<link rel="alternate" hreflang="' + codice + '" href="' + url + '">')
        if predefinito:
            testa.append('<link rel="alternate" hreflang="x-default" href="' + predefinito + '">')
    sociale = SITO + "anteprime/" + anteprima
    testa += [
        '<meta property="og:type" content="website">',
        '<meta property="og:site_name" content="Danilo D&#x27;Auria">',
        '<meta property="og:locale" content="' + locale + '">',
        '<meta property="og:title" content="' + attributo(titolo) + '">',
        '<meta property="og:description" content="' + attributo(descrizione) + '">',
        '<meta property="og:url" content="' + indirizzo + '">',
        '<meta property="og:image" content="' + sociale + '">',
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta property="og:image:type" content="image/jpeg">',
        '<meta property="og:image:alt" content="' + attributo(titolo) + '">',
        '<meta name="twitter:card" content="summary_large_image">',
        '<meta name="twitter:image" content="' + sociale + '">',
        '<meta name="twitter:title" content="' + attributo(titolo) + '">',
        '<meta name="twitter:description" content="' + attributo(descrizione) + '">',
        "<style>" + STILE + "</style>",
    ]
    body = '<body class="note-nascoste">' if note_nascoste else "<body>"
    return (
        "<!DOCTYPE html>\n"
        '<html lang="' + lingua + '">\n'
        "<head>\n"
        + "\n".join(testa) + "\n"
        "</head>\n"
        + body + "\n"
        + barra + "\n"
        '<main id="palco" tabindex="0">\n    ' + corpo + "\n</main>\n"
        "<script>" + SCRIPT + "</script>\n"
        "</body>\n"
        "</html>\n"
    )
