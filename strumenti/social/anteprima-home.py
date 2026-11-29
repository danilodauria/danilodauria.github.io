#!/usr/bin/env python3
"""La carta social della home nelle sei lingue, e le cinque pagine che la portano.

Perché servono due pezzi: GitHub Pages serve un solo index.html per /, /?lang=en e
/?lang=de — la lingua la applica il JavaScript, e nessuno scraper (Facebook, WhatsApp,
LinkedIn, X, Telegram) esegue JavaScript. Così ogni link in inglese mostrava la carta
italiana. Qui nascono:

  - anteprime/home-<lingua>.jpg, la carta 1200×630 nella lingua giusta;
  - /en/, /fr/, /es/, /de/, /ro/: pagine di una decina di righe con i meta di quella
    lingua, che rimandano subito al sito tradotto (/?lang=xx). Non è una copia del sito:
    è la porta da cui passano i robot che leggono i meta.

Il fondo della carta è anteprime/home-sfondo.png: la sfumatura, il sole e la fenice della
carta storica, con le scritte cancellate. Il testo non si riscrive qui: viene da
i18n/<lingua>.json, le stesse traduzioni del sito.

Uso:
    python3 strumenti/social/anteprima-home.py            # carte HTML + pagine /en/…
    python3 strumenti/social/anteprima-home.py --html     # solo le carte HTML
    python3 strumenti/social/anteprima-home.py --rendi    # solo i sei JPEG (serve Chromium)

Autore: Danilo D'Auria - MIT.
"""
import html
import json
import os
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(QUI))
OUT = os.path.join(REPO, "anteprime")
CARTE = os.path.join(OUT, "_home")
SITO = "https://danilodauria.github.io/"

# Le sei lingue e le loro etichette, come nel resto del sito.
LINGUE = [("it", "it_IT"), ("en", "en_US"), ("fr", "fr_FR"), ("es", "es_ES"), ("de", "de_DE"), ("ro", "ro_RO")]

# Le frasi italiane della carta: le altre lingue sono in i18n/<lingua>.json, con questa chiave.
FRASI = {
    "occhiello": "Tecnologia Gentile",
    "prima": "Ridò vita ai computer che il mercato chiama obsoleti, e aggiorno quelli nuovi.",
    "seconda": "E insegno a usarli",
    "forte": "con consapevolezza",
}
NOME = "Danilo D'Auria"

# Il testo del collegamento nelle pagine di lingua (l'italiano non ne ha bisogno: è la home).
INVITO = {
    "en": "Read the site in English",
    "fr": "Lire le site en français",
    "es": "Leer el sitio en español",
    "de": "Die Website auf Deutsch lesen",
    "ro": "Citiți site-ul în română",
}


def traduzioni(lingua):
    """Le quattro frasi della carta nella lingua richiesta."""
    if lingua == "it":
        return dict(FRASI)
    with open(os.path.join(REPO, "i18n", lingua + ".json"), encoding="utf-8") as f:
        mappa = json.load(f)
    return {chiave: mappa[frase] for chiave, frase in FRASI.items()}


def misura_slogan(testo):
    """Il tedesco è più lungo: la riga si rimpicciolisce per stare nei quattro versi della carta."""
    n = len(testo)
    if n <= 120:
        return 27
    if n <= 150:
        return 25
    if n <= 180:
        return 23
    return 21


def carta_html(lingua, t):
    slogan = "%s %s <b>%s</b>." % (html.escape(t["prima"]), html.escape(t["seconda"]), html.escape(t["forte"]))
    lungo = "%s %s %s." % (t["prima"], t["seconda"], t["forte"])
    return f"""<!doctype html>
<html lang="{lingua}">
<meta charset="utf-8">
<title>{html.escape(NOME)}</title>
<style>
  @font-face {{ font-family: 'Young Serif'; src: url('../../fonti/youngserif-400.woff2') format('woff2'); font-display: block; }}
  @font-face {{ font-family: 'Atkinson'; src: url('../../fonti/atkinson-400.woff2') format('woff2'); font-display: block; }}
  @font-face {{ font-family: 'Atkinson'; src: url('../../fonti/atkinson-700.woff2') format('woff2'); font-weight: 700; font-display: block; }}
  @font-face {{ font-family: 'JetBrains'; src: url('../../fonti/jetbrains-600.woff2') format('woff2'); font-display: block; }}
  html, body {{ margin: 0; }}
  .carta {{
    position: relative; width: 1200px; height: 630px; overflow: hidden;
    background: url('../home-sfondo.png') 0 0 / 1200px 630px no-repeat;
  }}
  .testo {{ position: absolute; left: 80px; top: 204px; width: 660px; }}
  .occhiello {{
    font-family: 'JetBrains', monospace; font-size: 21px; letter-spacing: .18em; margin: 0 0 26px;
    text-transform: uppercase; color: #fab23c;
  }}
  h1 {{
    font-family: 'Young Serif', Georgia, serif; font-weight: 400; font-size: 72px; line-height: .96;
    margin: 0 0 22px; color: #f6efe4; letter-spacing: -.01em; white-space: nowrap;
  }}
  .riga {{
    font-family: 'Atkinson', 'Segoe UI', system-ui, sans-serif; font-size: {misura_slogan(lungo)}px;
    line-height: 1.4; margin: 0; max-width: 620px; color: #c9d3da;
  }}
  .riga b {{ color: #f6efe4; font-weight: 700; }}
</style>
<body>
  <div class="carta">
    <div class="testo">
      <p class="occhiello">{html.escape(t["occhiello"])}</p>
      <h1>{html.escape(NOME)}</h1>
      <p class="riga">{slogan}</p>
    </div>
  </div>
</body>
</html>
"""


def pagina_lingua(lingua, locale, t):
    """La porta /en/: i meta di quella lingua, e subito il sito tradotto."""
    titolo = "%s · %s" % (NOME, t["occhiello"])
    descrizione = "%s %s %s." % (t["prima"], t["seconda"], t["forte"])
    immagine = "anteprime/home-%s.jpg" % lingua
    indirizzo = SITO + lingua + "/"
    return f"""<!doctype html>
<html lang="{lingua}">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(titolo)}</title>
<meta name="description" content="{html.escape(descrizione)}">
<meta name="robots" content="noindex, follow">
<link rel="canonical" href="{SITO}">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Danilo D&#x27;Auria">
<meta property="og:locale" content="{locale}">
<meta property="og:title" content="{html.escape(titolo)}">
<meta property="og:description" content="{html.escape(descrizione)}">
<meta property="og:url" content="{indirizzo}">
<meta property="og:image" content="{SITO}{immagine}">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:alt" content="{html.escape(titolo)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(titolo)}">
<meta name="twitter:description" content="{html.escape(descrizione)}">
<meta name="twitter:image" content="{SITO}{immagine}">
<link rel="stylesheet" href="/fonti/fonti.css">
<style>
  html, body {{ margin: 0; height: 100%; background: #14232e; color: #f6efe4; }}
  body {{ display: grid; place-items: center; text-align: center; padding: 24px;
         font: 1.1rem/1.6 "Atkinson Hyperlegible", "Segoe UI", system-ui, sans-serif; }}
  a {{ color: #f2b33d; font-weight: 700; }}
</style>
<body>
  <p><a href="/?lang={lingua}">{html.escape(INVITO[lingua])}</a></p>
  <script>location.replace("/?lang={lingua}");</script>
</body>
</html>
"""


def scrivi():
    """Scrive le carte HTML e le cinque pagine di lingua. Restituisce quante cose ha scritto."""
    os.makedirs(CARTE, exist_ok=True)
    quante = 0
    for lingua, locale in LINGUE:
        t = traduzioni(lingua)
        with open(os.path.join(CARTE, lingua + ".html"), "w", encoding="utf-8") as f:
            f.write(carta_html(lingua, t))
        quante += 1
        if lingua != "it":
            cartella = os.path.join(REPO, lingua)
            os.makedirs(cartella, exist_ok=True)
            with open(os.path.join(cartella, "index.html"), "w", encoding="utf-8") as f:
                f.write(pagina_lingua(lingua, locale, t))
            quante += 1
    print("scritti: %d carte HTML in anteprime/_home/ e %d pagine di lingua" % (len(LINGUE), len(LINGUE) - 1))
    return quante


def rendi():
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        print("Playwright non c'è: gli HTML sono pronti, i JPEG no.")
        return 1
    quante = 0
    with sync_playwright() as p:
        navigatore = p.chromium.launch()
        pagina_web = navigatore.new_page(viewport={"width": 1200, "height": 630})
        for lingua, _ in LINGUE:
            pagina_web.goto("file://" + os.path.join(CARTE, lingua + ".html"))
            pagina_web.evaluate("() => document.fonts.ready")
            pagina_web.locator(".carta").screenshot(
                path=os.path.join(OUT, "home-%s.jpg" % lingua), type="jpeg", quality=85)
            quante += 1
        navigatore.close()
    print("anteprime della home: %d JPEG in anteprime/" % quante)
    return 0


def main():
    if "--rendi" not in sys.argv:
        scrivi()
    if "--html" in sys.argv:
        return 0
    return rendi()


if __name__ == "__main__":
    raise SystemExit(main())
