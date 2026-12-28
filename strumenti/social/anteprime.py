#!/usr/bin/env python3
"""Anteprime social: una carta 1200×630 per ogni guida e ogni lingua, più le pagine
indicizzabili che non siano la home (informativa privacy, dichiarazione di accessibilità
e lezione in aula).

Le guide non hanno una figura propria da mostrare quando qualcuno ne condivide il link:
WhatsApp, Facebook, LinkedIn e X pescano il primo riquadro utile e spesso non c'è. Questo
script disegna la carta con i colori e i font del sito (notte, fuoco, oro, fenice), il titolo
della guida e la sua riga di presentazione, nella lingua della pagina.

Il testo non viene riscritto qui: si legge dalle guide (dati.carica) e il nome del file viene
da dati.anteprima, la stessa funzione che scrive `og:image` nella pagina. Cambiate un titolo e
le due cose cambiano insieme.

Le carte sono immagini vere (JPEG), non SVG: i social l'SVG non lo usano. Per renderle servono
un Chromium e Playwright, gli stessi che stampano i PDF delle guide.

Uso:
    python3 strumenti/social/anteprime.py            # scrive gli HTML e, se c'è Playwright, i JPEG
    python3 strumenti/social/anteprime.py --html     # solo gli HTML (per guardarli nel browser)
    python3 strumenti/social/anteprime.py --rendi    # solo i JPEG, dagli HTML già scritti

Autore: Danilo D'Auria - MIT.
"""
import html
import os
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(QUI))
OUT = os.path.join(REPO, "anteprime")
CARTE = os.path.join(OUT, "_carte")
sys.path.insert(0, os.path.join(REPO, "strumenti", "guide"))   # per dati.py
from dati import CODICI, carica   # noqa: E402

# Le pagine che non sono guide e possono essere condivise: file, lingua, titolo,
# descrizione e occhiello. Il nome del file è lo stesso che finisce in og:image nella
# pagina, così non possono divergere (lo controlla strumenti/controlla-pagine.py).
# La lezione in aula esiste in tutte e sei le lingue: una carta per ciascuna, con il titolo
# nella lingua della pagina.
PAGINE = [
    ("privacy-it", "it", "Che dati tratta questo sito, e cosa non fa.",
     "Niente cookie e nessuna profilazione: solo i dati che affidate voi, le statistiche senza cookie e i fornitori, con il loro ruolo.",
     "Il sito"),
    ("accessibilita-it", "it", "Un sito che si legge e si usa, anche senza mouse.",
     "Testo grande, alto contrasto, lettura ad alta voce, tastiera: cosa è stato controllato, quali limiti restano e come segnalare un problema.",
     "Accessibilità"),
    ("cassetta-it", "it", "La cassetta degli attrezzi del tecnico",
     "Script pronti, percorsi guidati e collegamenti utili per Windows, Linux e macOS: riparare, aggiornare, ottimizzare, anche senza Internet.",
     "Cassetta degli attrezzi"),
    ("stato-it", "it", "Come sta il sito, in chiaro.",
     "L'ultimo controllo automatico, la versione, le migliorie aperte e le cose ancora da sistemare, aggiornati a ogni controllo settimanale.",
     "Stato del sito"),
    ("lezione-it", "it", "Una sola visione, undici progetti",
     "Tecnologia Gentile: undici progetti, un solo patto. La lezione in 22 slide, da proiettare o stampare.",
     "Videolezione"),
    ("lezione-en", "en", "One vision, eleven projects",
     "Gentle Technology: eleven projects, one promise. The lesson in 22 slides, to project or to print.",
     "Video lesson"),
    ("lezione-fr", "fr", "Une seule vision, onze projets",
     "Technologie bienveillante : onze projets, une seule promesse. La leçon en 22 diapositives, à projeter ou à imprimer.",
     "Vidéoleçon"),
    ("lezione-es", "es", "Una sola visión, once proyectos",
     "Tecnología amable: once proyectos, una sola promesa. La lección en 22 diapositivas, para proyectar o imprimir.",
     "Videolección"),
    ("lezione-de", "de", "Eine Vision, elf Projekte",
     "Freundliche Technik: elf Projekte, ein Versprechen. Die Lektion in 22 Folien, zum Projizieren oder Drucken.",
     "Videolektion"),
    ("lezione-ro", "ro", "O singură viziune, unsprezece proiecte",
     "Tehnologia blândă: unsprezece proiecte, o singură promisiune. Lecția în 22 de diapozitive, de proiectat sau de tipărit.",
     "Videolecție"),
    ("presentazione-it", "it", "Presentazione: tutto il sito, in aula",
     "Presentazione del sito Danilo D'Auria, Tecnologia Gentile: progetti, guide, listino, privacy. Slide per schermo grande, passo passo.",
     "Presentazione"),
    ("presentazione-en", "en", "Presentation: the whole site, in class",
     "Presentation of the Danilo D'Auria site, Gentle Technology: projects, guides, price list, privacy. Slides for a big screen, step by step.",
     "Presentation"),
]

# Come si dice «guida gratuita» nelle sei lingue: è l'occhiello in alto.
OCCHIELLO = {
    "it": "Guida gratuita",
    "en": "Free guide",
    "fr": "Guide gratuite",
    "es": "Guía gratuita",
    "de": "Kostenlose Anleitung",
    "ro": "Ghid gratuit",
}


def misura_titolo(titolo):
    """Il titolo si rimpicciolisce quando è lungo, così non esce dalla carta."""
    n = len(titolo)
    if n <= 26:
        return 78, 1.06
    if n <= 40:
        return 68, 1.08
    if n <= 58:
        return 60, 1.1
    if n <= 70:
        return 52, 1.14
    return 46, 1.16


def carta(lingua, titolo, descrizione, occhiello=None):
    px, interlinea = misura_titolo(titolo)
    return f"""<!doctype html>
<html lang="{lingua}">
<meta charset="utf-8">
<title>{html.escape(titolo)}</title>
<style>
  @font-face {{ font-family: 'Young Serif'; src: url('../../fonti/youngserif-400.woff2') format('woff2'); font-display: block; }}
  @font-face {{ font-family: 'Atkinson'; src: url('../../fonti/atkinson-400.woff2') format('woff2'); font-display: block; }}
  @font-face {{ font-family: 'Atkinson'; src: url('../../fonti/atkinson-700.woff2') format('woff2'); font-weight: 700; font-display: block; }}
  @font-face {{ font-family: 'JetBrains'; src: url('../../fonti/jetbrains-600.woff2') format('woff2'); font-display: block; }}
  html, body {{ margin: 0; padding: 0; }}
  .carta {{
    position: relative; width: 1200px; height: 630px; overflow: hidden; box-sizing: border-box;
    padding: 64px 80px 56px; background: #14232e; color: #f6efe4;
    font-family: 'Atkinson', 'Segoe UI', system-ui, sans-serif;
  }}
  .carta::before {{
    content: ""; position: absolute; inset: 0;
    background:
      radial-gradient(760px 520px at 92% 82%, rgba(232, 112, 42, .40), transparent 62%),
      radial-gradient(620px 420px at 4% 104%, rgba(184, 64, 12, .34), transparent 64%),
      radial-gradient(520px 320px at 100% 4%, rgba(242, 179, 61, .10), transparent 70%);
  }}
  .carta::after {{
    content: ""; position: absolute; left: 0; top: 0; bottom: 0; width: 10px;
    background: linear-gradient(180deg, #f2b33d, #e8702a 45%, #b8400c);
  }}
  .fenice {{
    position: absolute; right: 44px; bottom: -14px; width: 300px; height: auto;
    opacity: .96; filter: drop-shadow(0 18px 30px rgba(0, 0, 0, .35));
  }}
  .testo {{ position: relative; z-index: 2; max-width: 700px; }}
  .occhiello {{
    font-family: 'JetBrains', monospace; font-size: 21px; letter-spacing: .2em;
    text-transform: uppercase; color: #f2b33d; margin: 0 0 30px;
  }}
  .occhiello span {{ color: #c9d3da; letter-spacing: .16em; }}
  h1 {{
    font-family: 'Young Serif', Georgia, serif; font-weight: 400; font-size: {px}px;
    line-height: {interlinea}; margin: 0 0 26px; color: #f6efe4; letter-spacing: -.005em;
  }}
  .riga {{
    font-size: 25px; line-height: 1.44; color: #c9d3da; margin: 0; max-width: 620px;
    display: -webkit-box; -webkit-line-clamp: 3; -webkit-box-orient: vertical; overflow: hidden;
  }}
  .piede {{
    position: absolute; left: 80px; bottom: 46px; z-index: 2;
    font-family: 'JetBrains', monospace; font-size: 19px; color: #c9d3da;
    display: flex; align-items: center; gap: 14px;
  }}
  .piede b {{ color: #f2b33d; font-weight: 400; }}
  .piede i {{ display: block; width: 46px; height: 2px; background: #e8702a; font-style: normal; }}
</style>
<body>
  <div class="carta">
    <img class="fenice" src="../../fenice.svg" alt="">
    <div class="testo">
      <p class="occhiello">{html.escape(occhiello or OCCHIELLO[lingua])} <span>· Tecnologia Gentile</span></p>
      <h1>{html.escape(titolo)}</h1>
      <p class="riga">{html.escape(descrizione)}</p>
    </div>
    <p class="piede"><b>danilodauria.github.io</b><i></i>Danilo D'Auria</p>
  </div>
</body>
</html>
"""


def carte():
    """Ogni carta da disegnare: le guide in tutte le lingue, poi le due pagine sole.

    Titolo e presentazione sono gli stessi che finiscono nell'<h1>, nella descrizione e nei
    meta della pagina, perché vengono dallo stesso dizionario.
    """
    for lingua in CODICI:
        for g in carica(lingua)[1]:
            yield {"file": "%s-%s" % (g["id"], lingua), "lingua": lingua, "titolo": g["titolo"],
                   "descrizione": g["breve"], "occhiello": OCCHIELLO[lingua]}
    for file, lingua, titolo, descrizione, occhiello in PAGINE:
        yield {"file": file, "lingua": lingua, "titolo": titolo,
               "descrizione": descrizione, "occhiello": occhiello}


def scrivi_html():
    os.makedirs(CARTE, exist_ok=True)
    quante = 0
    for c in carte():
        with open(os.path.join(CARTE, c["file"] + ".html"), "w", encoding="utf-8") as f:
            f.write(carta(c["lingua"], c["titolo"], c["descrizione"], c["occhiello"]))
        quante += 1
    print("carte pronte: %d HTML in anteprime/_carte/" % quante)


def rendi():
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("Playwright non c'è: gli HTML sono pronti, i JPEG no.")
        return 1
    os.makedirs(OUT, exist_ok=True)
    quante, byte = 0, 0
    with sync_playwright() as p:
        navigatore = p.chromium.launch()
        pagina_web = navigatore.new_page(viewport={"width": 1200, "height": 630})
        for c in carte():
            sorgente = "file://" + os.path.join(CARTE, c["file"] + ".html")
            pagina_web.goto(sorgente)
            pagina_web.evaluate("() => document.fonts.ready")
            uscita = os.path.join(OUT, c["file"] + ".jpg")
            # JPEG e non PNG: la carta è quasi tutta sfumatura e testo, e il PNG pesava sei volte tanto.
            pagina_web.locator(".carta").screenshot(path=uscita, type="jpeg", quality=80)
            byte += os.path.getsize(uscita)
            quante += 1
        navigatore.close()
    print("anteprime pronte: %d JPEG, %d byte in tutto (media %d)" % (quante, byte, byte // max(quante, 1)))
    return 0


def main():
    if "--rendi" not in sys.argv:
        scrivi_html()
    if "--html" in sys.argv:
        return 0
    return rendi()


if __name__ == "__main__":
    raise SystemExit(main())
