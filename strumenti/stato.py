#!/usr/bin/env python3
"""Genera la pagina pubblica «Stato del sito» (stato.html) per il controllo settimanale.

La pagina dice quando è stato fatto l'ultimo controllo, che versione ha il sito e cosa resta
in sospeso: migliorie proposte aperte, frasi ancora da tradurre, cose da sistemare o da tenere
d'occhio trovate dal controllo settimanale. La chiama strumenti/controllo-settimanale.py a ogni
giro; a mano (senza controllo online): python3 strumenti/stato.py [CARTELLA_REPO].

Autore: Danilo D'Auria · licenza MIT.
"""
import datetime as dt
import html
import json
import os
import re
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
REPO_PREDEFINITO = os.path.dirname(QUI)
MESI = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto",
        "settembre", "ottobre", "novembre", "dicembre"]
STATO_ONLINE = {
    "allineato": "allineato: quello che risponde online è la versione preparata qui",
    "da guardare": "diverso da quello preparato qui (la pubblicazione può essere in ritardo, oppure non è arrivata)",
    "non controllato": "non controllato (il sito non ha risposto, oppure il controllo online non è partito)",
}
TETTO = 15  # quante voci mostrare per elenco; il resto diventa «… e altre N»


def data_it(d):
    return "%d %s %d" % (d.day, MESI[d.month - 1], d.year)


def semplice(testo):
    """Testo semplice da mostrare nel HTML: niente HTML vero, solo grassetto e codice."""
    t = html.escape(testo)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = re.sub(r"`([^`]+)`", r"<code>\1</code>", t)
    return t


def elenco(voci, vuoto="Nessuna."):
    if not voci:
        return "<p>%s</p>" % vuoto
    righe = ["<li>%s</li>" % semplice(v) for v in voci[:TETTO]]
    if len(voci) > TETTO:
        righe.append("<li>… e altre %d.</li>" % (len(voci) - TETTO))
    return "<ul>\n" + "\n".join(righe) + "\n</ul>"


def proposte_aperte(repo):
    try:
        sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
        from proposte import leggi
        voci = leggi(os.path.join(repo, "PROPOSTE.md"))
        fuori = []
        for titolo, elenco_voci in voci:
            if "Scartate" in titolo:
                continue
            for codice, fatta, testo in elenco_voci:
                if not fatta:
                    fuori.append("%s · %s" % (codice, testo))
        return fuori
    except Exception:
        return []


def traduzioni_mancanti(repo):
    try:
        mancanti = json.load(open(os.path.join(repo, "i18n", "mancanti.json"), encoding="utf-8"))
        return {k: len(v) for k, v in mancanti.items() if v}
    except Exception:
        return {}


def versione(repo):
    try:
        testo = open(os.path.join(repo, "README.md"), encoding="utf-8").read()
        m = re.search(r"^## Versione ([0-9][0-9.]*)", testo, re.M)
        if m:
            return m.group(1)
    except OSError:
        pass
    return "?"


def numero_progetti(repo):
    try:
        dati = json.load(open(os.path.join(repo, "progetti.json"), encoding="utf-8"))
        progetti = dati.get("progetti", dati) if isinstance(dati, dict) else dati
        return len(progetti)
    except Exception:
        return 0


PAGINA = """<!doctype html>
<html lang="it">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Stato del sito · Danilo D'Auria</title>
<meta name="description" content="L'ultimo controllo automatico del sito, la versione, le migliorie aperte e le cose ancora da sistemare, aggiornati a ogni controllo settimanale.">
<link rel="canonical" href="https://danilodauria.github.io/stato.html">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Danilo D&#x27;Auria">
<meta property="og:locale" content="it_IT">
<meta property="og:title" content="Stato del sito · Danilo D'Auria">
<meta property="og:description" content="L'ultimo controllo automatico, la versione del sito, le migliorie aperte e le cose ancora da sistemare.">
<meta property="og:url" content="https://danilodauria.github.io/stato.html">
<meta property="og:image" content="https://danilodauria.github.io/anteprime/stato-it.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:alt" content="Stato del sito · Danilo D'Auria">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="Stato del sito · Danilo D'Auria">
<meta name="twitter:description" content="L'ultimo controllo automatico, la versione del sito, le migliorie aperte e le cose ancora da sistemare.">
<meta name="twitter:image" content="https://danilodauria.github.io/anteprime/stato-it.jpg">
<link rel="icon" href="fenice.svg" type="image/svg+xml">
<link rel="manifest" href="manifest.webmanifest">
<meta name="theme-color" content="#14232e">
<link rel="stylesheet" href="fonti/fonti.css">
<!-- Stato del sito, generato da strumenti/stato.py. Testi © 2026 Danilo D'Auria, CC BY-NC-SA 4.0 · codice MIT. -->
<style>
:root { --notte:#14232e; --brace:#b8400c; --fuoco:#e8702a; --oro:#f2b33d; --alba:#fde9b0; --bg:#fbf6ee; --foglio:#fff; --ink:#1c2730; --ink2:#4f5c68; --linea:#e6dccb; --morbido:#fbeedd; --verde:#2f7a4a; --verde-morbido:#e2f1e6; color-scheme: light; }
@media (prefers-color-scheme: dark) { :root { --bg:#0f1a22; --foglio:#16242f; --ink:#ecf1f4; --ink2:#b0bec9; --linea:#263a48; --morbido:#2a2117; --brace:#f2a35c; --verde:#74cf98; --verde-morbido:#15301f; color-scheme: dark; } }
* { box-sizing: border-box; }
.salta { position: absolute; left: -9999px; top: 0; }
.salta:focus { left: 8px; top: 8px; z-index: 9; padding: 8px 14px; border-radius: 8px; background: var(--oro); color: var(--notte); font-weight: 700; }
body { margin: 0; background: var(--bg); color: var(--ink); font: 1.0625rem/1.65 "Atkinson Hyperlegible", "Segoe UI", system-ui, sans-serif; }
.barra { background: var(--notte); color: #f6efe4; padding: 10px max(16px, env(safe-area-inset-left)); display: flex; align-items: center; gap: 12px; flex-wrap: wrap; }
.barra a.marchio { color: inherit; text-decoration: none; font-family: "Young Serif", Georgia, serif; display: flex; align-items: center; gap: 10px; }
.barra img { width: 34px; height: 34px; }
.barra .azioni { margin-left: auto; display: flex; gap: 8px; flex-wrap: wrap; }
.barra .azioni a { font: 700 .9rem inherit; font-family: inherit; padding: 7px 14px; border-radius: 99px; border: 1.5px solid rgba(253,233,176,.45); color: var(--alba); text-decoration: none; }
.barra .azioni .pieno { background: var(--oro); border-color: var(--oro); color: var(--notte); }
main { max-width: 760px; margin: 0 auto; padding: 40px 16px 56px; }
.label { font: .74rem/1.4 "JetBrains Mono", ui-monospace, monospace; letter-spacing: .12em; text-transform: uppercase; color: var(--ink2); }
h1, h2, h3 { font-family: "Young Serif", Georgia, serif; font-weight: 400; line-height: 1.15; }
h1 { font-size: clamp(1.8rem, 1.3rem + 2vw, 2.5rem); margin: 8px 0 14px; }
h2 { font-size: 1.35rem; margin: 30px 0 8px; }
h3 { font-size: 1.1rem; margin: 20px 0 6px; }
.intro { font-size: 1.15rem; color: var(--ink2); }
p { margin: 0 0 10px; }
ul { margin: 0 0 10px; padding-left: 22px; }
li { margin: 6px 0; }
a { color: var(--brace); }
code { font-family: "JetBrains Mono", ui-monospace, monospace; font-size: .88em; }
.box { margin-top: 30px; padding: 16px 20px; border-radius: 14px; background: var(--verde-morbido); }
.nota { margin-top: 14px; padding: 14px 18px; border-radius: 12px; background: var(--morbido); border-left: 3px solid var(--fuoco); }
.piede { margin-top: 34px; padding-top: 14px; border-top: 1px solid var(--linea); font-size: .86rem; color: var(--ink2); }
</style>
</head>
<body>
<a class="salta" href="#contenuto">Salta al contenuto</a>
<header class="barra">
  <a class="marchio" href="./"><img src="fenice.svg" alt="" width="34" height="34"><span>Danilo D'Auria</span></a>
  <div class="azioni">
    <a href="./#guide">Guide gratuite</a>
    <a class="pieno" href="./">Torna al sito</a>
  </div>
</header>
<main id="contenuto" tabindex="-1">
  <p class="label">Stato del sito · aggiornato al {data}</p>
  <h1>Come sta il sito, in chiaro.</h1>
  <p class="intro">Ogni lunedì il controllo automatico del sito riscrive questa pagina: dice quando ha controllato, che versione c'è e cosa resta in sospeso. Se la data è vecchia di più di una settimana, il controllo probabilmente non è partito.</p>

  <h2>Ultimo controllo</h2>
  <p><b>Data:</b> {data}.</p>
  <p><b>Esito:</b> {esito}.</p>
  <p><b>Sito online:</b> {online}.</p>

  <h2>Versione</h2>
  <p>Versione del sito: <b>{versione}</b>. Progetti pubblicati: <b>{progetti}</b>.</p>

  <h2>Cose in sospeso</h2>
  <h3>Migliorie proposte aperte: {n_proposte} <small>(aggiornate al {data}, il giorno dell'ultimo controllo)</small></h3>
  {proposte}
  <h3>Frasi ancora da tradurre: {n_traduzioni}</h3>
  {traduzioni}
  <h3>Da sistemare nei file: {n_da_fare}</h3>
  {da_fare}
  <h3>Da pubblicare: {n_pubblicazione}</h3>
  {pubblicazione}
  <h3>Da tenere d'occhio: {n_attenzione}</h3>
  {attenzione}

  <p class="box">Questa pagina la scrive il controllo settimanale del sito, lo stesso che controlla i link, le scadenze, le traduzioni e il sito online. Se qualcosa non torna, scrivete a <a href="mailto:danilodauria.site@gmail.com">danilodauria.site@gmail.com</a>.</p>

  <p class="piede">Danilo D'Auria · Tecnologia Gentile · <a href="./">danilodauria.github.io</a> · <a href="accessibilita.html">Dichiarazione di accessibilità</a> · <a href="privacy.html">Informativa privacy</a> · testi CC BY-NC-SA 4.0</p>
</main>
</body>
</html>
"""


def scrivi(repo=None, oggi=None, da_fare=(), attenzione=(), pubblicazione=(),
           sito_online="non controllato", pubblicato_avvisi=0):
    """Riscrive stato.html con i dati dell'ultimo controllo."""
    repo = repo or REPO_PREDEFINITO
    oggi = oggi or dt.date.today()
    proposte = proposte_aperte(repo)
    traduzioni = traduzioni_mancanti(repo)
    cose = len(da_fare) + len(pubblicazione)
    occhio = len(attenzione) + pubblicato_avvisi
    if cose == 0 and occhio == 0 and sito_online == "allineato":
        esito = "tutto in ordine: nessun link rotto, nessuna scadenza imminente, niente da rivedere e il sito online è quello preparato qui"
    else:
        esito = "%d da sistemare, %d da tenere d'occhio" % (cose, occhio)
    if traduzioni:
        dettaglio = ", ".join("%s %d" % (k.upper(), n) for k, n in sorted(traduzioni.items()))
        traduzioni_html = "<p>%s.</p>" % html.escape(dettaglio)
    else:
        traduzioni_html = "<p>Tutte le frasi del sito sono tradotte nelle sei lingue.</p>"
    valori = {
        "data": data_it(oggi),
        "esito": html.escape(esito),
        "online": html.escape(STATO_ONLINE.get(sito_online, STATO_ONLINE["non controllato"])),
        "versione": html.escape(versione(repo)),
        "progetti": numero_progetti(repo),
        "n_proposte": len(proposte),
        "proposte": elenco(proposte, "Nessuna miglioria aperta."),
        "n_traduzioni": sum(traduzioni.values()),
        "traduzioni": traduzioni_html,
        "n_da_fare": len(da_fare),
        "da_fare": elenco(da_fare, "Niente da sistemare."),
        "n_pubblicazione": len(pubblicazione),
        "pubblicazione": elenco(pubblicazione, "Niente da pubblicare."),
        "n_attenzione": len(attenzione),
        "attenzione": elenco(attenzione, "Niente da tenere d'occhio."),
    }
    pagina = PAGINA
    for chiave, valore in valori.items():
        pagina = pagina.replace("{%s}" % chiave, str(valore))
    with open(os.path.join(repo, "stato.html"), "w", encoding="utf-8") as f:
        f.write(pagina)
    return pagina


if __name__ == "__main__":
    repo = sys.argv[1] if len(sys.argv) > 1 else REPO_PREDEFINITO
    scrivi(repo)
    print("stato.html scritto in %s (senza controllo online: lo aggiorna il controllo settimanale)." % repo)
