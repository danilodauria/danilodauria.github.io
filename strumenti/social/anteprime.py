#!/usr/bin/env python3
"""Anteprime social delle guide: una carta 1200×630 per ogni guida e ogni lingua.

Le guide non hanno una figura propria da mostrare quando qualcuno ne condivide il link:
WhatsApp, Facebook, LinkedIn e X pescano il primo riquadro utile e spesso non c'è. Questo
script disegna la carta con i colori e i font del sito (notte, fuoco, oro, fenice), il titolo
della guida e la sua riga di presentazione, nella lingua della pagina.

Le carte sono immagini vere (PNG), non SVG: i social l'SVG non lo usano. Per questo servono un
Chromium e Playwright, gli stessi che stampano i PDF delle guide.

Uso:
    python3 strumenti/social/anteprime.py            # scrive gli HTML e, se c'è Playwright, i PNG
    python3 strumenti/social/anteprime.py --html     # solo gli HTML (per guardarli nel browser)
    python3 strumenti/social/anteprime.py --rendi    # solo i PNG, dagli HTML già scritti

Autore: Danilo D'Auria - MIT.
"""
import html
import json
import os
import re
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(QUI))
OUT = os.path.join(REPO, "anteprime")
CARTE = os.path.join(OUT, "_carte")
SITO = "https://danilodauria.github.io/"

# Come si dice «guida gratuita» nelle sei lingue: è l'occhiello in alto.
OCCHIELLO = {
    "it": "Guida gratuita",
    "en": "Free guide",
    "fr": "Guide gratuite",
    "es": "Guía gratuita",
    "de": "Kostenlose Anleitung",
    "ro": "Ghid gratuit",
}


def pagina(lingua, ident):
    """Il percorso della pagina della guida dentro il sito."""
    return "guide/" + ("" if lingua == "it" else lingua + "/") + ident + ".html"


def leggi(percorso):
    with open(percorso, encoding="utf-8") as f:
        return f.read()


def testo(blocco):
    """Toglie i tag e riporta le entità HTML alla lettera giusta."""
    return html.unescape(re.sub(r"<[^>]+>", "", blocco)).replace("\n", " ").strip()


def guida(lingua, ident):
    s = leggi(os.path.join(REPO, pagina(lingua, ident)))
    titolo = testo(re.search(r"<h1[^>]*>(.*?)</h1>", s, re.S).group(1))
    descrizione = html.unescape(
        re.search(r'<meta name="description" content="([^"]*)"', s).group(1))
    return titolo, descrizione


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


def carta(lingua, titolo, descrizione):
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
      <p class="occhiello">{html.escape(OCCHIELLO.get(lingua, OCCHIELLO["it"]))} <span>· Tecnologia Gentile</span></p>
      <h1>{html.escape(titolo)}</h1>
      <p class="riga">{html.escape(descrizione)}</p>
    </div>
    <p class="piede"><b>danilodauria.github.io</b><i></i>Danilo D'Auria</p>
  </div>
</body>
</html>
"""


def elenco():
    """Le guide e le lingue in cui esistono, lette da elenco.json."""
    voci = json.load(open(os.path.join(REPO, "guide", "elenco.json"), encoding="utf-8"))
    for g in voci:
        for lingua in g.get("lingue", ["it"]):
            if os.path.exists(os.path.join(REPO, pagina(lingua, g["id"]))):
                yield lingua, g["id"]


def scrivi_html():
    os.makedirs(CARTE, exist_ok=True)
    quante = 0
    for lingua, ident in elenco():
        titolo, descrizione = guida(lingua, ident)
        percorso = os.path.join(CARTE, "%s-%s.html" % (ident, lingua))
        with open(percorso, "w", encoding="utf-8") as f:
            f.write(carta(lingua, titolo, descrizione))
        quante += 1
    print("carte pronte: %d HTML in anteprime/_carte/" % quante)


def rendi():
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("Playwright non c'è: gli HTML sono pronti, i PNG no.")
        return 1
    os.makedirs(OUT, exist_ok=True)
    quante, byte = 0, 0
    with sync_playwright() as p:
        navigatore = p.chromium.launch()
        pagina_web = navigatore.new_page(viewport={"width": 1200, "height": 630})
        for lingua, ident in elenco():
            sorgente = "file://" + os.path.join(CARTE, "%s-%s.html" % (ident, lingua))
            pagina_web.goto(sorgente)
            pagina_web.evaluate("() => document.fonts.ready")
            uscita = os.path.join(OUT, "%s-%s.jpg" % (ident, lingua))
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
