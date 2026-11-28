#!/usr/bin/env python3
"""Registra i codici di verifica di Google Search Console e Bing Webmaster Tools.

La verifica la rilascia il servizio, dentro il vostro account: Google e Bing danno un codice
da mettere in pagina (meta tag) oppure in un file da caricare nella radice del sito. Questo
script fa tutte e due le cose insieme, così la verifica passa appena il sito è pubblicato e
non c'è da toccare index.html a mano (né da sbagliare l'ordine delle righe).

Uso:
    python3 strumenti/seo/verifica.py --stato
    python3 strumenti/seo/verifica.py google CODICE
    python3 strumenti/seo/verifica.py bing CODICE

Dopo: commit, pubblicazione (pubblica.cmd), poi nel servizio premete «Verifica».
Solo libreria standard di Python. Autore: Danilo D'Auria - MIT.
"""
import os
import re
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(QUI))
PAGINA = os.path.join(REPO, "index.html")
SITO = "https://danilodauria.github.io/"
SITEMAP = SITO + "sitemap.xml"

META = {
    "google": ("google-site-verification", "google"),
    "bing": ("msvalidate.01", "BingSiteAuth.xml"),
}
CODICE = re.compile(r"^[A-Za-z0-9_-]{8,80}$")


def leggi_pagina():
    with open(PAGINA, encoding="utf-8") as f:
        return f.read()


def scrivi_pagina(testo):
    with open(PAGINA, "w", encoding="utf-8") as f:
        f.write(testo)


def meta_attuale(testo, servizio):
    nome = META[servizio][0]
    m = re.search(r'<meta name="%s" content="([^"]*)">' % re.escape(nome), testo)
    return m.group(1) if m else None


def metti_meta(testo, servizio, valore):
    """Scrive il meta tag (o lo aggiorna) subito dopo il <title>, senza duplicati."""
    nome = META[servizio][0]
    riga = '<meta name="%s" content="%s">' % (nome, valore)
    if meta_attuale(testo, servizio) is not None:
        return re.sub(r'<meta name="%s" content="[^"]*">' % re.escape(nome), riga, testo, count=1)
    m = re.search(r"<title>[^<]*</title>\n", testo)
    if not m:
        raise SystemExit("index.html: non trovo il <title>, non ho toccato niente.")
    return testo[: m.end()] + riga + "\n" + testo[m.end():]


def scrivi_file_google(codice):
    percorso = os.path.join(REPO, "google%s.html" % codice)
    with open(percorso, "w", encoding="utf-8") as f:
        f.write("google-site-verification: google%s.html\n" % codice)
    return os.path.basename(percorso)


def scrivi_file_bing(codice):
    percorso = os.path.join(REPO, "BingSiteAuth.xml")
    with open(percorso, "w", encoding="utf-8") as f:
        f.write('<?xml version="1.0"?>\n<users>\n\t<user>%s</user>\n</users>\n' % codice)
    return "BingSiteAuth.xml"


def stato():
    testo = leggi_pagina()
    print("Verifica di Google: ", end="")
    codice_google = meta_attuale(testo, "google")
    print(("meta tag «%s»" % codice_google) if codice_google else "non ancora registrata")
    file_google = [n for n in os.listdir(REPO) if n.startswith("google") and n.endswith(".html")]
    if file_google:
        print("  file di Google:", ", ".join(file_google))
    print("Verifica di Bing:   ", end="")
    codice_bing = meta_attuale(testo, "bing")
    print(("meta tag «%s»" % codice_bing) if codice_bing else "non ancora registrata")
    if os.path.exists(os.path.join(REPO, "BingSiteAuth.xml")):
        print("  file di Bing: BingSiteAuth.xml")
    mappa = os.path.join(REPO, "sitemap.xml")
    if os.path.exists(mappa):
        with open(mappa, encoding="utf-8") as f:
            quante = len(re.findall(r"<loc>", f.read()))
        print("Sitemap: %s (%d indirizzi)" % (SITEMAP, quante))
    print("robots.txt:", "con la riga Sitemap" if "Sitemap:" in open(os.path.join(REPO, "robots.txt"), encoding="utf-8").read() else "SENZA la riga Sitemap")
    return 0


def registra(servizio, codice):
    codice = codice.strip()
    if not CODICE.match(codice):
        print("Codice non valido: servono solo lettere, numeri, trattino e trattino basso.")
        return 1
    testo = leggi_pagina()
    scrivi_pagina(metti_meta(testo, servizio, codice))
    if servizio == "google":
        nome = scrivi_file_google(codice)
    else:
        nome = scrivi_file_bing(codice)
    print("Verifica di %s registrata: meta tag in index.html e file %s." % (
        "Google" if servizio == "google" else "Bing", nome))
    print("Ora: commit, pubblicazione, poi «Verifica» nel servizio e invio della sitemap")
    print("(%s)." % SITEMAP)
    return 0


def main():
    if len(sys.argv) < 2 or sys.argv[1] in ("--stato", "-s", "--help", "-h"):
        return stato()
    servizio = sys.argv[1].lower()
    if servizio not in META:
        print("Servizio sconosciuto: usate «google» o «bing».")
        return 1
    if len(sys.argv) < 3:
        print("Manca il codice: python3 strumenti/seo/verifica.py %s CODICE" % servizio)
        return 1
    return registra(servizio, sys.argv[2])


if __name__ == "__main__":
    raise SystemExit(main())
