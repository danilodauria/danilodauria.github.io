"""Versione stampabile (A4) del sito di Danilo D'Auria, impaginata per la carta.

Legge i testi dal sito (così PDF e sito dicono le stesse cose), compone un documento A4 con
copertina e retro a pagina intera, e lo stampa con Chromium. Due uscite:
  Danilo_DAuria_Tecnologia_Gentile.pdf        (per lo schermo, con collegamenti cliccabili)
  Danilo_DAuria_Tecnologia_Gentile_stampa.pdf (uguale, ma le pagine colorate a fondo pieno si stampano chiare)
Uso: python3 libretto.py URL_DEL_SITO CARTELLA_USCITA [--sempre]
Rifà i PDF solo se i contenuti sono cambiati (impronta in CARTELLA_USCITA/impronta.txt); --sempre li rifà comunque.
Lo esegue da solo GitHub Actions (.github/workflows/pdf.yml). Autore: Danilo D'Auria - licenza MIT."""
import base64, hashlib, html, io, json, os, re, sys, tempfile, time
import segno
from playwright.sync_api import sync_playwright
from accessibile import finisci

URL, OUT = sys.argv[1], sys.argv[2]
SEMPRE = "--sempre" in sys.argv
CHROME = os.environ.get("CHROME") or (os.path.exists("/usr/bin/google-chrome") and "/usr/bin/google-chrome") or None
QUI = os.path.dirname(os.path.abspath(__file__))
SITO = "https://danilodauria.github.io/"
REPO = os.path.dirname(os.path.dirname(QUI))
os.makedirs(OUT, exist_ok=True)
E = html.escape

def qr(testo, colore="#14232e", etichetta=None):
    b = io.BytesIO()
    segno.make(testo, error="m").save(b, kind="svg", scale=4, border=3, dark="#14232e", light="#ffffff", xmldecl=False, omitsize=True)
    svg = b.getvalue().decode("utf-8")
    if etichetta:
        svg = svg.replace("<svg ", '<svg role="img" aria-label="%s" ' % E(etichetta), 1)
    return svg

def data_uri(path, tipo):
    return "data:%s;base64,%s" % (tipo, base64.b64encode(open(path, "rb").read()).decode())

with sync_playwright() as p:
    br = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"])
    pg = br.new_page(viewport={"width": 1280, "height": 900}, locale="it-IT")
    pg.goto(URL.rstrip("/") + "/?lang=it", wait_until="load"); time.sleep(1.5)
    D = pg.evaluate(open(os.path.join(QUI, "estrai.js")).read())
    br.close()

def immagini_dentro(testo):
    """Porta dentro il documento le immagini dei disegni SVG con percorso relativo
    (es. icone/fenice-emblema.png): il libretto si stampa da una cartella temporanea,
    dove i percorsi relativi al sito non esistono."""
    def scambia(m):
        src = m.group(2)
        if src.startswith(("data:", "http://", "https://")):
            return m.group(0)
        percorso = os.path.join(REPO, *src.split("/"))
        if not os.path.exists(percorso):
            return m.group(0)
        tipo = {".png": "image/png", ".svg": "image/svg+xml", ".webp": "image/webp", ".avif": "image/avif"}.get(os.path.splitext(percorso)[1].lower(), "image/jpeg")
        return m.group(1) + data_uri(percorso, tipo) + m.group(3)
    return re.sub(r'(href=")([^"]+)(")', scambia, testo)

D["fenice"] = immagini_dentro(D["fenice"])
if D.get("eco"):
    D["eco"]["svg"] = immagini_dentro(D["eco"]["svg"])

bandi = json.load(open(os.path.join(REPO, "bandi.json")))
OGGI = time.strftime("%Y-%m-%d")
MESI = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto", "settembre", "ottobre", "novembre", "dicembre"]
# ---------------- impronta dei contenuti: se nulla è cambiato, i PDF restano quelli di prima
def _stato_bando(b):
    if b.get("previsto"): return "arrivo"
    if not b.get("scadenza"): return "aperto"
    return "chiuso" if b["scadenza"] < OGGI else "aperto"
_contenuti = json.dumps([D, [(b, _stato_bando(b)) for b in bandi["bandi"]],
                         open(os.path.join(QUI, "libretto.css")).read(), open(__file__).read()], sort_keys=True, ensure_ascii=False)
IMPRONTA = hashlib.sha256(_contenuti.encode("utf-8")).hexdigest()
_file_impronta = os.path.join(OUT, "impronta.txt")
if not SEMPRE and os.path.exists(_file_impronta) and open(_file_impronta).read().strip() == IMPRONTA \
        and os.path.exists(os.path.join(OUT, "Danilo_DAuria_Tecnologia_Gentile.pdf")):
    print("PDF già aggiornati: nessuna novità nei contenuti.")
    sys.exit(0)

def data_it(iso):
    a, m, g = iso.split("-"); return "%d %s %s" % (int(g), MESI[int(m) - 1], a)

# ---------------- pezzi
def chi_sono():
    c = D["chi"]
    perc = "".join('<li class="%s"><span class="anno">%s</span><div><b>%s</b><span>%s</span></div></li>' % ("futuro" if x["futuro"] else "", E(x["anno"]), E(x["titolo"]), E(x["testo"])) for x in c["percorso"])
    pil = "".join("<li><b>%s</b> %s</li>" % (E(a), E(b)) for a, b in c["marca"]["pilastri"])
    return f"""
<section class="capitolo">
  <p class="occhiello">Chi sono</p>
  <h1>{E(c['h2'])}</h1>
  <div class="due">
    <div class="testo">{''.join('<p>%s</p>' % x for x in c['par'][:2])}</div>
    <div class="testo">{''.join('<p>%s</p>' % x for x in c['par'][2:])}</div>
  </div>
  <blockquote class="metafora">{c['metafora']}</blockquote>
  <div class="due" style="margin-top:7mm">
    <div><h3 class="sotto">Il mio percorso</h3><ol class="percorso">{perc}</ol><p class="piccolo">{E(c['formazione'])}</p></div>
    <aside class="marca"><p class="motto">{E(c['marca']['motto'])}</p><p class="nome">{c['marca']['nome']}</p><ul class="pil">{pil}</ul>
      <p class="strum">{' · '.join(E(x) for x in c['marca']['strumenti'])}</p></aside>
  </div>
</section>"""

def green_tech():
    """L'Hub Green-Tech: sul sito è subito dopo «Chi sono» e cerca partner."""
    g = D.get("green")
    if not g or not g.get("h2"):
        return ""
    serv = "".join('<div class="serv"><p class="occhiello">%s</p><h3>%s</h3><p>%s</p></div>'
                   % (E(s["label"]), E(s["titolo"]), E(s["testo"])) for s in g["servizi"])
    pil = "".join("<li><b>%s</b> %s</li>" % (E(a), E(b)) for a, b in g["perche"]["punti"])
    perche = ""
    if g["perche"]["titolo"]:
        perche = ('<div style="margin-top:7mm"><h3 class="sotto">%s</h3><h3>%s</h3><ul class="pil">%s</ul></div>'
                  % (E(g["perche"]["label"]), E(g["perche"]["titolo"]), pil))
    nota = '<p class="os-avviso">%s</p>' % E(g["nota"]) if g.get("nota") else ""
    return f"""
<section class="capitolo">
  <p class="occhiello">{E(g['label'])}</p>
  <h1>{E(g['h2'])}</h1>
  <p class="lead">{E(g['lead'])}</p>
  <div class="servizi">{serv}</div>
  {perche}
  {nota}
  <div class="qr">{qr(SITO + '#green-tech', etichetta='Codice QR per il modulo Hub Green-Tech')}<p><b>Per aderire</b>Scrivete a danilodauria.site@gmail.com, oppure compilate il modulo sul sito, sezione «Hub Green-Tech»: inquadrate il codice o andate su danilodauria.github.io#green-tech.</p></div>
</section>"""

def profili():
    out = []
    for x in D["profili"]:
        off = "".join("<li><b>%s</b> — %s</li>" % (E(a), E(b)) for a, b in x["offerte"])
        out.append(f'<div class="profilo"><p class="occhiello">{E(x["nome"])}</p><h3>{E(x["titolo"])}</h3><p class="perche">{E(x["perche"])}</p><ul>{off}</ul><p class="cons">Progetti consigliati: {" · ".join(E(y) for y in x["progetti"])}</p></div>')
    return f"""
<section class="capitolo">
  <p class="occhiello">Su misura</p>
  <h1>Chi siete? Ecco come posso esservi utile.</h1>
  <p class="lead">Sei realtà diverse, sei proposte. Trovate la vostra e scrivetemi per un preventivo.</p>
  <div class="profili">{''.join(out)}</div>
</section>"""

def progetti():
    e = D["eco"]
    cards = []
    for x in D["progetti"]:
        punti = "".join("<li>%s</li>" % y for y in x["punti"])
        link = " · ".join('<a href="%s">%s</a>' % (E(u), E(u.replace("https://", "").rstrip("/"))) for n, u in x["link"] if "github.io" in u or "sourceforge" in u)
        img = '<img src="%s" alt="Schermata del progetto %s">' % (x["img"], E(x["titolo"])) if x["img"] else ""
        ver = '<span class="ver">%s</span>' % E(x["versione"]) if x["versione"] else ""
        cards.append(f"""<article class="prog"><div class="scatto">{img}</div><div class="corpo">
          <div class="cima"><h3>{E(x['titolo'])}</h3>{ver}</div><p class="ruolo">{E(x['ruolo'])}</p><ul>{punti}</ul>
          <p class="piatt">{' · '.join(E(y) for y in x['piattaforme'])}</p><p class="link">{link}</p></div></article>""")
    altri = ""
    if D["altri"]:
        altri = '<h3 class="sotto" style="margin-top:6mm">Gli altri progetti su GitHub</h3><ul class="altri">' + "".join(
            "<li><b>%s</b> — %s <span class=\"url\">%s</span></li>" % (E(a["titolo"]), E(a["testo"]), E(a["link"].replace("https://", ""))) for a in D["altri"]) + "</ul>"
    return f"""
<section class="capitolo">
  <p class="occhiello">Una sola visione</p>
  <h1>{E(e['h2'])}</h1>
  <p class="lead">{E(e['lead'])}</p>
  <div class="mappa">{e['svg']}</div>
  <h1 style="margin-top:9mm">{E(D['progettiTesta']['h2'])}</h1>
  <p class="lead">{E(D['progettiTesta']['lead'])}</p>
  {''.join(cards)}
  {altri}
</section>"""

def libro_patto():
    l = D["libro"]
    cap = "".join("<li>%s</li>" % E(x) for x in l["capitoli"])
    patto = "".join("<div><b>%s</b><span>%s</span></div>" % (E(a), E(b)) for a, b in D["patto"]["punti"])
    return f"""
<section class="capitolo">
  <p class="occhiello">Il libro · su Amazon</p>
  <div class="libro"><img src="{l['img']}" alt="Copertina del libro {E(l['titolo'])}">
    <div><h1>{E(l['titolo'])}</h1><p class="lead">{E(l['lead'])}</p><blockquote class="cit">{E(l['citazione'])}</blockquote>
    <p class="piccolo">Su Amazon: {E(l['amazon'].replace('https://', ''))}</p></div></div>
  <h3 class="sotto">I venti capitoli</h3>
  <ol class="capitoli">{cap}</ol>
  <div class="patto-blocco"><p class="occhiello">Il patto gentile</p><h2>{E(D['patto']['h2'])}</h2><div class="patto">{patto}</div></div>
</section>"""

def video():
    v = D["video"]
    rrr = "".join("<li><b>%s</b><span>%s</span></li>" % (E(a), E(b)) for a, b in v["rrr"])
    poster = data_uri(os.path.join(REPO, "video", "seconda-vita-digitale.jpg"), "image/jpeg")
    return f"""
<section class="capitolo">
  <div class="video"><img src="{poster}" alt="Immagine di copertina del video «Seconda vita digitale»">
    <div><p class="occhiello">Video · 2 minuti e mezzo</p><h1>{E(v['h2'])}</h1><p class="lead">{E(v['lead'])}</p><ul class="rrr">{rrr}</ul>
    <div class="qr">{qr(SITO + '#video', etichetta='Codice QR per il video «Seconda vita digitale»')}<p><b>Guardate il video</b>Inquadrate il codice con la fotocamera del telefono. Altri video su youtube.com/@Danilo-A6Zero</p></div>
    <p class="piccolo">{E(v['nota'])}</p></div></div>
</section>"""

def servizi():
    s = D["servizi"]
    lis = "".join(f'<div class="pacc{" top" if x["top"] else ""}"><p class="occhiello">{E(x["nome"])}</p><p class="prezzo">{E(x["prezzo"])}</p><p>{E(x["testo"])}</p><p class="ideale">{E(x["ideale"])}</p></div>' for x in s["listino"])
    alt = "".join('<div class="serv"><p class="occhiello">%s</p><h3>%s</h3><p>%s</p></div>' % (E(a), E(b), E(c)) for a, b, c in s["altri"])
    met = "".join("<li><b>%s</b><span>%s</span></li>" % (E(a), E(b)) for a, b in s["metodo"])
    return f"""
<section class="capitolo">
  <p class="occhiello">Servizi su richiesta</p>
  <h1>{E(s['h2'])}</h1>
  <h3 class="sotto">Listino rigenerazione green</h3>
  <div class="listino">{lis}</div>
  <div class="flex"><b>{E(s['flex'][0])}</b><span>{E(s['flex'][1])}</span></div>
  <h3 class="sotto">Altri servizi</h3>
  <div class="servizi">{alt}</div>
  <h3 class="sotto">Come lavoro</h3>
  <ol class="metodo">{met}</ol>
</section>"""

def windows_mac():
    w = D.get("wm")
    if not w:
        return ""
    erre = "".join("<div><b>%s</b><span>%s</span></div>" % (E(a), E(b)) for a, b in w["erre"])
    blocchi = []
    for o in w["os"]:
        passi = []
        for x in o["passi"]:
            sc = ""
            if x["scelte"]:
                sc = '<ul class="scelte">' + "".join("<li><b>%s</b> %s</li>" % (E(a), E(b)) for a, b in x["scelte"]) + "</ul>"
            passi.append('<li><span class="lettera">%s</span><div><p class="cima"><b>%s</b><span class="erre %s">%s</span></p><p>%s</p>%s</div></li>'
                         % (E(x["lettera"]), E(x["titolo"]), E(x["erre"].lower()), E(x["erre"]), E(x["testo"]), sc))
        blocchi.append('<div class="os"><div class="os-testa"><h2>%s</h2><span>%s</span></div><ol class="os-passi">%s</ol></div>' % (E(o["nome"]), E(o["sotto"]), "".join(passi)))
    return f"""
<section class="capitolo">
  <p class="occhiello">{E(w['label'])}</p>
  <h1>{E(w['h2'])}</h1>
  <p class="lead">{E(w['lead'])}</p>
  <div class="tre-erre">{erre}</div>
  {''.join(blocchi)}
  <p class="os-prezzo">{E(w['prezzo'])}</p>
  <p class="piccolo">{E(w['nota'])}</p>
</section>
{listini_os(w)}"""

def listini_os(w):
    if not w.get("listini"):
        return ""
    lis = ""
    for l in w["listini"]:
        pac = "".join(f'<div class="pacc{" top" if x["top"] else ""}"><p class="occhiello">{E(x["nome"])}</p><p class="prezzo">{E(x["prezzo"].replace(" a computer", ""))}</p><p>{E(x["testo"])}</p><p class="ideale">{E(x["ideale"])}</p></div>' for x in l["pacc"])
        lis += f'<h3 class="sotto">Listino fisso {E(l["os"])}</h3><div class="listino">{pac}</div>'
    lic = "".join('<div class="lic"><h3>%s</h3>%s</div>' % (E(c["titolo"]), "".join(
        '<p><span class="voce"><b>%s</b> %s</span><span class="costo">%s</span></p>' % (E(a), E(b), E(p)) for a, b, p in c["righe"])) for c in w["licenze"])
    return f"""
<section class="capitolo">
  <p class="occhiello">Windows e Apple · prezzi</p>
  <h1>Listino fisso e costi delle licenze.</h1>
  {lis}
  <p class="os-extra">{E(w['extra'])}</p>
  <h3 class="sotto a-capo">Quanto costano le licenze</h3>
  <p class="piccolo">{E(w['intro'])}</p>
  <div class="licenze">{lic}</div>
  <p class="os-avviso">{E(w['avviso'])}</p>
</section>"""

def offerte_pag():
    o = D.get("offerte")
    if not o:
        return ""
    cor = ""
    for n, c in enumerate(o["corsie"]):
        ev = "".join('<div class="ev"><h3>%s</h3><p class="quando">%s%s</p><p>%s</p>%s</div>' % (
            E(e["titolo"]), E(e["quando"]), " · data stimata" if e["stimato"] else "", E(e["testo"]),
            '<p class="consiglio">%s</p>' % E(e["consiglio"]) if e["consiglio"] and n < 2 else "") for e in c["eventi"])   # sulla carta, «Più avanti» senza consigli: sta in una pagina
        cor += f'<div class="corsia"><h2>{E(c["nome"])}</h2><p class="piccolo">{E(c["sotto"])}</p>{ev}</div>'
    cerca = " · ".join("<b>%s</b> (%s)" % (E(a), E(b.replace("Listino ufficiale: ", "listino "))) for a, b in o["cerca"])
    return f"""
<section class="capitolo">
  <p class="occhiello">{E(o['label'])}</p>
  <h1>{E(o['h2'])}</h1>
  <p class="lead">Situazione al {data_it(OGGI)}. Sul sito, nella sezione «Offerte», il calendario si ricalcola ogni giorno e i pulsanti aprono i prezzi di oggi nei comparatori.</p>
  <div class="corsie">{cor}</div>
  <p class="piccolo"><b>Prezzi di oggi a un clic sul sito per:</b> {cerca}.</p>
  <p class="piccolo">{E(o['nota'])}</p>
</section>"""

def stato(b):
    if b.get("previsto"): return ("In arrivo", "arrivo")
    if not b.get("scadenza"): return ("Aperto", "aperto")
    return ("Chiuso", "chiuso") if b["scadenza"] < OGGI else ("Aperto", "aperto")

def bandi_pag():
    righe = []
    ordine = {"aperto": 0, "arrivo": 1, "chiuso": 2}
    for b in sorted(bandi["bandi"], key=lambda b: (ordine[stato(b)[1]], b.get("scadenza") or "9999")):
        st, cls = stato(b)
        sc = data_it(b["scadenza"]) if b.get("scadenza") else "da definire"
        nota = ' <span class="nota">(%s)</span>' % E(b["nota_scadenza"]) if b.get("nota_scadenza") else ""
        righe.append(f"""<div class="bando"><div class="cima"><h3>{E(b['titolo'])}</h3><span class="stato {cls}">{st}</span></div>
          <p class="ente">{E(b['ente'])}</p><p>{E(b['cosa'])}</p>
          <p class="dati"><b>Importo</b> {E(b['importo'])} · <b>Scadenza</b> {sc}{nota}</p>
          <p class="aiuto"><b>Come posso aiutarvi:</b> {E(b['aiuto'])}</p></div>""")
    return f"""
<section class="capitolo">
  <p class="occhiello">Bandi e finanziamenti</p>
  <h1>C'è un bando che può pagare il vostro progetto?</h1>
  <p class="lead">Situazione al {data_it(OGGI)}. Scadenze e requisiti cambiano spesso: l'elenco aggiornato ogni giorno è sul sito, nella sezione «Bandi», con il link alla fonte ufficiale di ogni bando.</p>
  <div class="bandi">{''.join(righe)}</div>
  <p class="piccolo">{E(bandi['nota'])}</p>
</section>"""

def strumenti_pag():
    st = D.get("strumenti")
    if not st or not st.get("test"):
        return ""
    def blocco(x, ancora, extra=""):
        return (f'<div class="sito-s"><div class="sito-s-testo"><p class="occhiello">{E(x["label"])}</p><h3>{E(x["h2"])}</h3>'
                f'<p>{E(x["lead"])}</p>{extra}</div><div class="sito-s-qr">{qr(SITO + "#" + ancora, etichetta="Codice QR per danilodauria.github.io#" + ancora)}<span>{E(SITO.replace("https://", ""))}#{ancora}</span></div></div>')
    guide = "<ul class=\"sito-s-guide\">" + "".join("<li><b>%s</b> %s</li>" % (E(a), E(b)) for a, b in st["voci"]) + "</ul>"
    return f"""
<section class="capitolo">
  <p class="occhiello">Gratis, sul sito</p>
  <h1>Strumenti da usare subito, anche dal telefono.</h1>
  <p class="lead">Il sito si installa come un'app, funziona anche senza Internet e si legge in sei lingue: italiano, inglese, francese, spagnolo, tedesco e rumeno. Inquadrate il codice accanto a ogni strumento.</p>
  {blocco(st["test"], "test")}
  {blocco(st["calcola"], "calcola", '<p class="piccolo">' + E(st["fonte"].replace("Leggi la sintesi dello studio", "").strip()) + '</p>')}
  {blocco(st["guide"], "guide", guide)}
</section>"""

def faq():
    return """
<section class="capitolo">
  <p class="occhiello">Domande frequenti</p>
  <h1>Le domande che mi fanno più spesso.</h1>
  <div class="faq">%s</div>
</section>""" % "".join("<div><h3>%s</h3><p>%s</p></div>" % (E(a), E(b)) for a, b in D["faq"])

def copertina():
    h = D["hero"]
    dati = "".join("<div><b>%s</b><span>%s</span></div>" % (E(a), E(b)) for a, b in h["dati"])
    return f"""
<section class="copertina">
  <div class="cop-fenice">{D['fenice']}</div>
  <p class="cop-label">{E(h['label'])}</p>
  <h1 class="cop-titolo">{h['h1']}</h1>
  <p class="cop-lead">{h['lead']}</p>
  <div class="cop-dati">{dati}</div>
  <div class="cop-piede"><div><span>Profilo, progetti e servizi</span><b>danilodauria.github.io</b><span>Edizione del {data_it(OGGI)}</span></div>{qr(SITO, '#fde9b0', etichetta='Codice QR per danilodauria.github.io')}</div>
</section>"""

def retro():
    c = D["contatti"]
    return f"""
<section class="retro">
  <div class="retro-dentro">
    <p class="cop-label">Contatti</p>
    <h1 class="retro-titolo">{E(c['h2'])}</h1>
    <p class="cop-lead">{E(c['lead'])}</p>
    <div class="retro-schede">
      <div><span>Email</span><b>{E(c['email'])}</b></div>
      <div><span>Sito</span><b>danilodauria.github.io</b></div>
      <div><span>Progetti</span><b>github.com/danilodauria</b></div>
      <div><span>Video</span><b>youtube.com/@Danilo-A6Zero</b></div>
    </div>
    <div class="retro-qr">{qr(SITO, '#fde9b0', etichetta='Codice QR per danilodauria.github.io')}<p>Inquadrate il codice per aprire il sito: progetti, test del PC, preventivo, guide, offerte e bandi sempre aggiornati, in sei lingue.</p></div>
  </div>
  <p class="retro-lic">© 2026 Danilo D'Auria · testi e grafica CC BY-NC-SA 4.0 · logo FeniceOS © Danilo D'Auria</p>
</section>"""

def caratteri_del_sito():
    """I caratteri di fonti/ incorporati nel documento: nessuna richiesta a Google e nessun carattere da installare.
    Sono gli stessi WOFF2 che serve il sito, messi dentro come data: URI (in tutto 207 KB)."""
    cartella = os.path.join(REPO, "fonti")
    def dentro(m):
        dati = base64.b64encode(open(os.path.join(cartella, m.group(1)), "rb").read()).decode()
        return 'url("data:font/woff2;base64,%s") format("woff2")' % dati
    css = open(os.path.join(cartella, "fonti.css"), encoding="utf-8").read()
    return re.sub(r'url\("([^"]+\.woff2)"\) format\("woff2"\)', dentro, css)

CSS = caratteri_del_sito() + open(os.path.join(QUI, "libretto.css")).read()
pagina = f"""<!doctype html><html lang="it"><head><meta charset="utf-8"><title>Danilo D'Auria · Tecnologia Gentile</title>
<style>{CSS}</style></head><body>
{copertina()}
{chi_sono()}
{green_tech()}
{profili()}
{progetti()}
{libro_patto()}
{video()}
{servizi()}
{windows_mac()}
{offerte_pag()}
{strumenti_pag()}
{bandi_pag()}
{faq()}
{retro()}
</body></html>"""
html_path = os.path.join(tempfile.mkdtemp(prefix="libretto-html-"), "libretto.html")
open(html_path, "w", encoding="utf-8").write(pagina)

ARGOMENTO = "Profilo, progetti e servizi · versione stampabile del sito danilodauria.github.io"
with sync_playwright() as p:
    br = p.chromium.launch(executable_path=CHROME, args=["--no-sandbox"])
    pg = br.new_page()
    pg.goto("file://" + html_path, wait_until="load"); pg.evaluate("document.fonts.ready"); time.sleep(.8)
    for nome, extra in [("Danilo_DAuria_Tecnologia_Gentile.pdf", ""), ("Danilo_DAuria_Tecnologia_Gentile_stampa.pdf", "stampa")]:
        pg.evaluate("c => { document.body.className = c; }", extra)
        destinazione = os.path.join(OUT, nome)
        # Un solo PDF etichettato: copertina e retro a pagina intera, corpo con piè di pagina A4.
        pg.pdf(path=destinazione, print_background=True, prefer_css_page_size=True, tagged=True, outline=True)
        finisci(destinazione, "Danilo D'Auria · Tecnologia Gentile", argomento=ARGOMENTO,
                parole="profilo, progetti, servizi, Tecnologia Gentile, Danilo D'Auria", lingua="it-IT")
    br.close()
open(_file_impronta, "w").write(IMPRONTA + "\n")
print("PDF rifatti:", os.path.join(OUT, "Danilo_DAuria_Tecnologia_Gentile.pdf"))
