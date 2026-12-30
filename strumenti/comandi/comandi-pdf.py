#!/usr/bin/env python3
"""Libro dei comandi in PDF: pdf/Manuale_Comandi_Danilo_DAuria.pdf.

Un manuale A4 con copertina, sommario, tutti i comandi di DOS/CMD e PowerShell per
Windows, il terminale Linux (Debian, Ubuntu, Mint), le ricette pronte, i comandi di
ChristITStick (WinUtil e LinUtil), le licenze e la quarta di copertina.
I capitoli sono i file HTML in strumenti/comandi/libro/ (in ordine di numero): qui si
leggono, si aggiungono copertina, apertura, sommario e quarta, e si stampa con Chromium.

Uso: python strumenti/comandi/comandi-pdf.py   (oppure: python strumenti/comandi/comandi-pdf.py URL)
Autore: Danilo D'Auria · testi e grafica CC BY-NC-SA 4.0 · codice MIT.
"""
import base64
import html
import os
import re
import shutil
import sys
import tempfile
import time

QUI = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, QUI)
from testi import copertina_html, apertura_html, licenze_html, retro_html  # noqa: E402

REPO = os.path.dirname(os.path.dirname(QUI))
LIBRO = os.path.join(QUI, "libro")
USCITA = os.path.join(REPO, "pdf", "Manuale_Comandi_Danilo_DAuria.pdf")
TITOLO = "Comandi di Windows e Linux · il manuale del tecnico"
E = html.escape

PARTI = {
    "Windows": ("I", "Windows: DOS, CMD e PowerShell",
                "<b>CMD</b> (il prompt dei comandi, erede del DOS) e <b>PowerShell</b> (l'ambiente moderno, a oggetti): "
                "cartelle, dischi, rete, servizi, utenti, aggiornamenti, più il comando del pacchetto <b>ChristITStick WinUtil</b>."),
    "Linux": ("II", "Linux: il terminale (Debian, Ubuntu, Mint)",
              "File e cartelle, dischi e backup, pacchetti con <b>apt</b>, rete, processi, servizi, utenti, più il comando di "
              "<b>LinUtil</b>. Vale anche per le derivate: Mint, Zorin OS, Pop!_OS, MX Linux (con systemd)."),
    "Fondo": ("III", "In fondo: ricette pronte e sicurezza",
               "Le sequenze complete da copiare e incollare, i comandi da non dare <b>mai</b>, le buone abitudini "
               "per non perdere i dati, e il riepilogo di licenze e fonti."),
}

CSS = open(os.path.join(QUI, "libro.css"), encoding="utf-8").read()


def caratteri_del_sito():
    """I caratteri di fonti/ dentro il PDF come data: URI: nessuna richiesta esterna."""
    cartella = os.path.join(REPO, "fonti")

    def dentro(m):
        dati = base64.b64encode(open(os.path.join(cartella, m.group(1)), "rb").read()).decode()
        return 'url("data:font/woff2;base64,%s") format("woff2")' % dati
    css = open(os.path.join(cartella, "fonti.css"), encoding="utf-8").read()
    return re.sub(r'url\("([^"]+\.woff2)"\) format\("woff2"\)', dentro, css)


def leggi_capitoli():
    """Tutti i capitoli dai file di libro/: [(numero, parte, titolo, html)] in ordine di numero."""
    voci = []
    for nome in sorted(os.listdir(LIBRO)):
        if not nome.endswith(".html"):
            continue
        testo = open(os.path.join(LIBRO, nome), encoding="utf-8").read()
        for pezzo in re.split(r'(?=<section class="capitolo")', testo):
            if not pezzo.startswith('<section class="capitolo"'):
                continue
            tag = pezzo[:pezzo.index(">") + 1]
            def attr(k):
                m = re.search(r'data-%s="([^"]*)"' % k, tag)
                return html.unescape(m.group(1)) if m else ""
            voci.append((int(attr("num")), attr("parte"), attr("titolo"), pezzo.strip()))
    voci.sort(key=lambda v: v[0])
    if not voci:
        raise SystemExit("Nessun capitolo in strumenti/comandi/libro/")
    return voci


def sommario_html(capitoli):
    righi = []
    parte_corrente = None
    for num, parte, titolo, _ in capitoli:
        if parte != parte_corrente:
            if parte_corrente is not None:
                righi.append("</ol>")
            nome_parte, titolo_parte = PARTI.get(parte, (parte, parte, ""))[:2]
            righi.append("<h2>Parte %s · %s</h2><ol class='indice'>" % (E(nome_parte), E(titolo_parte)))
            parte_corrente = parte
        righi.append('<li><span class="n">%d</span><span>%s</span></li>' % (num, E(titolo)))
    if parte_corrente is not None:
        righi.append("</ol>")
    return """
<section class="capitolo sommario">
  <p class="occhiello">Indice</p>
  <h1>Sommario</h1>
  <div class="cap-filo"></div>
  <p class="lead">Prima la parte teorica e pratica di Windows (CMD e PowerShell), poi tutto il terminale Linux. In fondo: le ricette pronte, i comandi da non fare mai, le licenze e i contatti.</p>
  %s
</section>""" % ("\n".join(righi))


def parte_html(nome, capitoli_della_parte):
    numero, titolo, descr = PARTI.get(nome, ("", nome, ""))
    voci = "".join('<li><span class="n">%d</span><span>%s</span></li>' % (n, E(t)) for n, _, t, _ in capitoli_della_parte)
    return """
<section class="parte">
  <p class="parte-label">Parte %s</p>
  <p class="num">%s</p>
  <h1>%s</h1>
  <p class="lead">%s</p>
  <ol class="indice">%s</ol>
</section>""" % (E(numero), E(numero), E(titolo), descr, voci)


def documento(capitoli):
    pezzi = [copertina_html(), apertura_html(), licenze_html(), sommario_html(capitoli)]
    parte_corrente, gruppo = None, []
    for voce in capitoli:
        if voce[1] != parte_corrente:
            if gruppo:
                pezzi.append(parte_html(parte_corrente, gruppo))
            parte_corrente, gruppo = voce[1], []
        gruppo.append(voce)
    if gruppo:
        pezzi.append(parte_html(parte_corrente, gruppo))
    for _, _, _, html_capitolo in capitoli:
        pezzi.append(html_capitolo)
    pezzi.append(retro_html())
    return """<!doctype html>
<html lang="it"><head><meta charset="utf-8">
<title>Comandi di Windows e Linux · il manuale del tecnico</title>
<style>%s
%s</style></head><body>
%s
</body></html>""" % (caratteri_del_sito(), CSS, "\n".join(pezzi))


def main():
    from playwright.sync_api import sync_playwright
    sys.path.insert(0, os.path.join(REPO, "strumenti", "pdf"))
    from accessibile import finisci

    capitoli = leggi_capitoli()
    os.makedirs(os.path.dirname(USCITA), exist_ok=True)
    cartella = tempfile.mkdtemp(prefix="comandi-html-")
    percorso_html = os.path.join(cartella, "comandi.html")
    with open(percorso_html, "w", encoding="utf-8") as f:
        f.write(documento(capitoli))
    chrome = os.environ.get("CHROME") or (os.path.exists("/usr/bin/google-chrome") and "/usr/bin/google-chrome") or None
    with sync_playwright() as p:
        br = p.chromium.launch(executable_path=chrome, args=["--no-sandbox"])
        pg = br.new_page()
        pg.goto("file://" + percorso_html, wait_until="load")
        pg.evaluate("document.fonts.ready")
        time.sleep(0.8)
        pg.pdf(path=USCITA, print_background=True, prefer_css_page_size=True, tagged=True, outline=True)
        br.close()
    shutil.rmtree(cartella, ignore_errors=True)
    finisci(USCITA, TITOLO, lingua="it-IT",
            argomento="Manuale dei comandi di Windows (DOS, CMD, PowerShell) e Linux (terminale Debian, Ubuntu, Mint)",
            parole="comandi, CMD, PowerShell, DOS, terminale, Linux, Ubuntu, Debian, WinUtil, LinUtil, Danilo D'Auria")
    print("PDF:", os.path.relpath(USCITA, REPO), "·", os.path.getsize(USCITA), "byte ·", len(capitoli), "capitoli")
    return 0


if __name__ == "__main__":
    sys.exit(main())
