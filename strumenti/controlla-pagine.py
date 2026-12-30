#!/usr/bin/env python3
"""Controllo delle pagine del sito: link e file locali che non esistono, file JSON non validi,
titoli piu' lunghi del limite, caratteri presi da Google, dati strutturati illeggibili o con
la stessa offerta elencata due volte, indirizzi del sitemap che non corrispondono a una pagina.

Legge soltanto, non tocca niente. Esce con 0 se non c'e' nulla da sistemare, con 1 se c'e'.

A mano:            python3 strumenti/controlla-pagine.py
Su un'altra copia:  python3 strumenti/controlla-pagine.py /percorso/del/repository
Sul sito online:    python3 strumenti/controlla-pagine.py --pubblicato
Altro indirizzo:    python3 strumenti/controlla-pagine.py --pubblicato --indirizzo https://esempio.it
Solo l'esito:       python3 strumenti/controlla-pagine.py --json     (lo usa il robot settimanale)

Con --pubblicato non guarda i file del computer ma il sito vero: legge sitemap.xml, apre
ogni pagina e ogni file che cita (fogli di stile e caratteri compresi) e segnala quello che
non risponde 200, i caratteri ancora presi da Google e i titoli troppo lunghi. Poi parte dal
sitemap del repository e chiede al sito vero anche gli indirizzi che quello online non elenca:
una pagina mai pubblicata non compare in nessun sitemap online, e senza questo confronto non
arriverebbe mai nel resoconto (e' il caso della guida SPID, che online rispondeva 404). Serve
a sapere se quello che e' online e' davvero la versione che si e' preparata.

Autore: Danilo D'Auria - licenza MIT.
"""
import html
import json
import os
import re
import sys
import urllib.error
import urllib.parse
import urllib.request
import xml.etree.ElementTree as ET

RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITO = "https://danilodauria.github.io"
TITOLO_MAX = 70          # oltre questa lunghezza Google taglia il titolo nei risultati
# Tetto al peso: una pagina che porta dentro immagini o dati in base64 lievita in fretta,
# e chi ha un telefono lento o una linea debole la aspetta. Meglio accorgersene qui.
PAGINA_MAX = 400000      # byte di una pagina HTML
PRECACHE_MAX = 2000000   # byte della copia offline (lista BASE di sw.js)
FIRMA = "Danilo D'Auria"  # ogni script e ogni robot porta il nome dell'autore
# Cartelle che non fanno parte del sito: `_carte` e `_home` sono i fogli di lavoro delle
# anteprime social, in .gitignore, e non vengono mai pubblicati.
# «libro» sono i pezzi HTML del Manuale dei comandi (strumenti/comandi/libro/): non sono pagine del sito, li unisce comandi-pdf.py.
SALTA = {".git", "node_modules", "_carte", "_home", "backup", "libro"}
SCHEMI = ("#", "//", "http://", "https://", "mailto:", "tel:", "sms:", "data:", "javascript:", "blob:")
DETTAGLI_MAX = 10        # quanti esempi elencare per ogni tipo di problema
# I caratteri stanno tutti in fonti/ (self-hosted): se ricompare uno di questi domini,
# una pagina torna a scaricarli da Google, e va tolta la pagina a chi la visita.
DOMINI_CARATTERI = ("fonts.googleapis.com", "fonts.gstatic.com")
# Per leggere il sito online senza che la CDN di GitHub Pages serva la copia vecchia.
INTESTAZIONI = {
    "User-Agent": "controlla-pagine/1.0 (+https://danilodauria.github.io)",
    "Cache-Control": "no-cache",
    "Accept-Encoding": "identity",
}


def relativo(percorso, radice):
    return os.path.relpath(percorso, radice).replace(os.sep, "/")


def pagine_html(radice):
    """Tutte le pagine del sito, in ordine."""
    fuori = []
    for cartella, sottocartelle, nomi in os.walk(radice):
        sottocartelle[:] = [s for s in sottocartelle if s not in SALTA]
        for nome in nomi:
            if nome.lower().endswith(".html"):
                # Il file di verifica di Google (google…html) non è una pagina del sito.
                if re.match(r"google[A-Za-z0-9_-]+\.html$", nome):
                    continue
                fuori.append(os.path.join(cartella, nome))
    return sorted(fuori)


def testi(pagine):
    """Legge ogni pagina una volta sola e la restituisce con il suo percorso."""
    for pagina in pagine:
        with open(pagina, encoding="utf-8", errors="replace") as f:
            yield pagina, f.read()


def controlla_link(radice, pagine):
    """Riferimenti locali a file che non ci sono: link, immagini, script, fogli di stile."""
    mancanti = []
    for pagina, testo in testi(pagine):
        gia_visti = set()
        for trovato in re.finditer(r"""(?:href|src)\s*=\s*["']([^"']+)["']""", testo):
            voce = trovato.group(1).strip()
            if not voce or voce.startswith(SCHEMI):
                continue
            pulito = urllib.parse.unquote(voce.split("#")[0].split("?")[0])
            if not pulito:
                continue
            if pulito.startswith("/"):
                bersaglio = os.path.normpath(os.path.join(radice, pulito.lstrip("/")))
            else:
                bersaglio = os.path.normpath(os.path.join(os.path.dirname(pagina), pulito))
            if bersaglio in gia_visti:
                continue
            gia_visti.add(bersaglio)
            if not os.path.exists(bersaglio):
                mancanti.append("%s -> %s" % (relativo(pagina, radice), voce))
    return mancanti


def controlla_json(radice):
    """File JSON che non si aprono (il sito li legge a ogni visita). Restituisce (rotti, quanti)."""
    rotti, quanti = [], 0
    for cartella, sottocartelle, nomi in os.walk(radice):
        sottocartelle[:] = [s for s in sottocartelle if s not in SALTA]
        for nome in sorted(nomi):
            if not nome.lower().endswith(".json"):
                continue
            quanti += 1
            percorso = os.path.join(cartella, nome)
            try:
                with open(percorso, encoding="utf-8") as f:
                    json.load(f)
            except Exception as errore:
                rotti.append("%s: %s" % (relativo(percorso, radice), str(errore).split("\n")[0]))
    return rotti, quanti


def nodi(dati):
    """Tutti i dizionari dentro un dato strutturato, anche dentro le liste e dentro @graph."""
    if isinstance(dati, dict):
        yield dati
        for valore in dati.values():
            yield from nodi(valore)
    elif isinstance(dati, list):
        for valore in dati:
            yield from nodi(valore)


def controlla_dati_strutturati(radice, pagine):
    """Dati strutturati (JSON-LD) illeggibili, o con la stessa offerta elencata due volte.

    Il listino dei dati strutturati si costruisce da solo leggendo il listino della pagina. Se
    quella lettura lo prende due volte (per esempio dal file HTML e dal suo script), il
    risultato resta un JSON valido e nessun altro controllo se ne accorge, ma Google vede
    offerte doppie. Qui ogni offerta si confronta con le altre della stessa pagina.
    Restituisce (illeggibili, doppioni, pagine_con_dati, offerte_totali).
    """
    illeggibili, doppioni = [], []
    pagine_con_offerte = offerte_totali = 0
    for pagina, testo in testi(pagine):
        blocchi = re.findall(r'<script[^>]*type="application/ld\+json"[^>]*>(.*?)</script>', testo, re.S)
        if not blocchi:
            continue
        offerte = {}
        offerte_qui = 0
        for numero, blocco in enumerate(blocchi, 1):
            try:
                dati = json.loads(blocco)
            except Exception as errore:
                illeggibili.append("%s (blocco %d): %s"
                                   % (relativo(pagina, radice), numero, str(errore).split("\n")[0]))
                continue
            for nodo in nodi(dati):
                if nodo.get("@type") != "Offer":
                    continue
                offerte_totali += 1
                offerte_qui += 1
                servizio = nodo.get("itemOffered")
                firma = (nodo.get("name"),
                         servizio.get("name") if isinstance(servizio, dict) else servizio,
                         str(nodo.get("price", "")),
                         json.dumps(nodo.get("priceSpecification", {}), sort_keys=True, ensure_ascii=False))
                offerte[firma] = offerte.get(firma, 0) + 1
        if offerte_qui:
            pagine_con_offerte += 1
        for firma, quante in offerte.items():
            if quante > 1:
                doppioni.append("%s: «%s» elencata %d volte" % (relativo(pagina, radice), firma[0], quante))
    return illeggibili, doppioni, pagine_con_offerte, offerte_totali


def controlla_testa(radice, pagine):
    """I meta di verifica di Google e Bing devono stare dentro <head>, prima del <body>."""
    problemi = []
    for pagina, testo in testi(pagine):
        basso = testo.lower()
        presenti = [tag for tag in ("google-site-verification", "msvalidate.01") if basso.find(tag) != -1]
        if not presenti:
            continue
        inizio = basso.find("<head")
        fine = basso.find("</head>")
        nome = relativo(pagina, radice)
        if inizio == -1 or fine == -1 or fine < inizio:
            problemi.append("%s: manca <head>…</head>" % nome)
            continue
        for tag in presenti:
            pos = basso.find(tag)
            if not (inizio < pos < fine):
                problemi.append("%s: il meta «%s» non è dentro <head>" % (nome, tag))
    return problemi


def controlla_titoli(radice, pagine):
    """Titoli piu' lunghi del limite e pagine senza titolo."""
    lunghi, senza = [], []
    for pagina, testo in testi(pagine):
        trovato = re.search(r"<title>(.*?)</title>", testo, re.S)
        if not trovato:
            senza.append(relativo(pagina, radice))
            continue
        titolo = re.sub(r"\s+", " ", html.unescape(trovato.group(1))).strip()
        if len(titolo) > TITOLO_MAX:
            lunghi.append("%s (%d caratteri): %s" % (relativo(pagina, radice), len(titolo), titolo))
    return lunghi, senza


def controlla_anteprime(radice, pagine):
    """Ogni pagina che si condivide deve citare un'anteprima che esiste, e ogni anteprima una pagina.

    Le anteprime si citano in un meta, non in un href: il controllo dei link non le vede, e un
    JPEG rinominato o scordato non darebbe nessun errore fino a quando qualcuno non condivide
    il link. Restituisce (mancanti, orfane, doppie, quante_citate).
    """
    cartella = os.path.join(radice, "anteprime")
    mancanti, citate = [], {}
    for pagina, testo in testi(pagine):
        for trovato in re.finditer(r'<meta\s+property="og:image"\s+content="([^"]+)"', testo):
            voce = html.unescape(trovato.group(1)).strip()
            if not voce.startswith(SITO):
                continue                       # immagine ospitata altrove: non è roba nostra
            rel = urllib.parse.unquote(voce[len(SITO):].lstrip("/"))
            citate[rel] = citate.get(rel, 0) + 1
            if not os.path.isfile(os.path.join(radice, rel)):
                mancanti.append("%s -> %s" % (relativo(pagina, radice), voce))
    orfane = []
    if os.path.isdir(cartella):
        orfane = ["anteprime/%s (nessuna pagina la cita)" % nome for nome in sorted(os.listdir(cartella))
                  if nome.lower().endswith(".jpg") and "anteprime/" + nome not in citate]
    doppie = ["%s (citata da %d pagine)" % (rel, quante) for rel, quante in sorted(citate.items()) if quante > 1]
    return mancanti, orfane, doppie, len(citate)


def fogli_di_stile(radice):
    """Tutti i fogli di stile .css del sito, in ordine: anche loro possono importare caratteri."""
    fuori = []
    for cartella, sottocartelle, nomi in os.walk(radice):
        sottocartelle[:] = [s for s in sottocartelle if s not in SALTA]
        for nome in nomi:
            if nome.lower().endswith(".css"):
                fuori.append(os.path.join(cartella, nome))
    return sorted(fuori)


def controlla_caratteri(radice, pagine):
    """Caratteri presi da Google invece che da fonti/. Restituisce (colpevoli, quante_pagine, quanti_fogli)."""
    fogli = fogli_di_stile(radice)
    colpevoli = []
    for percorso, testo in list(testi(pagine)) + list(testi(fogli)):
        for dominio in DOMINI_CARATTERI:
            if dominio in testo:
                colpevoli.append("%s -> %s" % (relativo(percorso, radice), dominio))
                break
    return colpevoli, len(pagine), len(fogli)


def controlla_sitemap(radice):
    """Indirizzi del sitemap senza pagina. Restituisce (mancanti, quanti_indirizzi)."""
    percorso = os.path.join(radice, "sitemap.xml")
    if not os.path.isfile(percorso):
        return ["manca sitemap.xml"], 0
    try:
        albero = ET.parse(percorso).getroot()
    except Exception as errore:
        return ["sitemap.xml non e' XML valido: %s" % str(errore).split("\n")[0]], 0

    quanti, mancanti = 0, []
    for elemento in albero.iter():
        if not elemento.tag.endswith("loc") or not elemento.text:
            continue
        indirizzo = elemento.text.strip()
        quanti += 1
        rel = urllib.parse.unquote(indirizzo.replace(SITO, "", 1)).split("#")[0].split("?")[0]
        if rel in ("", "/"):
            continue
        bersaglio = os.path.normpath(os.path.join(radice, rel.lstrip("/")))
        if os.path.isdir(bersaglio):
            bersaglio = os.path.join(bersaglio, "index.html")
        if not os.path.exists(bersaglio):
            mancanti.append(indirizzo)
    return mancanti, quanti


def scarica(indirizzo, cache):
    """Scarica un indirizzo una volta sola. Restituisce (stato, tipo, testo, errore).

    Lo stato 0 vuol dire che non si e' riusciti a parlare col server, e allora `errore`
    dice perche'. Il testo viene decodificato solo per le risposte che possono contenerlo.
    """
    if indirizzo in cache:
        return cache[indirizzo]
    esito = (0, "", "", "nessuna risposta")
    try:
        with urllib.request.urlopen(urllib.request.Request(indirizzo, headers=INTESTAZIONI), timeout=20) as risposta:
            tipo = risposta.headers.get("Content-Type", "")
            dati = risposta.read()
            leggibile = any(parola in tipo for parola in ("text", "json", "xml", "javascript"))
            esito = (risposta.status, tipo, dati.decode("utf-8", "replace") if leggibile else "", "")
    except urllib.error.HTTPError as errore:
        esito = (errore.code, "", "", "")
    except Exception as errore:                      # rete assente, nome non risolto, timeout
        esito = (0, "", "", str(errore).split("\n")[0])
    cache[indirizzo] = esito
    return esito


def stesso_sito(indirizzo, base):
    """Vero se l'indirizzo resta dentro il sito che stiamo controllando."""
    return indirizzo == base or indirizzo.startswith(base + "/")


def indirizzi_del_sitemap(base, cache):
    """Le pagine da controllare, lette dal sitemap online. Senza sitemap, almeno la home."""
    stato, _, testo, errore = scarica(base + "/sitemap.xml", cache)
    if stato != 200:
        causa = "non raggiungibile (%s)" % errore if stato == 0 else "risposta %d" % stato
        return [base + "/"], ["sitemap.xml: %s" % causa]

    indirizzi = []
    for trovato in re.finditer(r"<loc>\s*([^<]+?)\s*</loc>", testo):
        voce = html.unescape(trovato.group(1)).strip()
        # Il sitemap nomina sempre l'indirizzo pubblico: per provare un'altra copia
        # (un server locale, un'anteprima) basta cambiare la testa.
        if base != SITO and voce.startswith(SITO):
            voce = base + voce[len(SITO):]
        if stesso_sito(voce, base):
            indirizzi.append(voce)
    return (indirizzi or [base + "/"]), []


def esempi(voci, massimo=DETTAGLI_MAX):
    """Le prime voci e quante restano fuori, per chi deve mostrarne solo alcune.

    Si tagliano gli esempi, mai il numero: le pagine mai pubblicate si contano tutte e
    se ne mostrano alcune, altrimenti il resoconto direbbe «10» anche quando sono di piu'.
    """
    return list(voci)[:massimo], max(0, len(voci) - massimo)


def indirizzi_del_repository(radice=None):
    """Gli indirizzi del sitemap del repository: quello che il sito dovrebbe pubblicare."""
    percorso = os.path.join(radice or RADICE, "sitemap.xml")
    if not os.path.isfile(percorso):
        return []
    try:
        albero = ET.parse(percorso).getroot()
    except Exception:
        return []
    fuori = []
    for elemento in albero.iter():
        if elemento.tag.endswith("loc") and elemento.text:
            voce = elemento.text.strip()
            if voce and voce not in fuori:
                fuori.append(voce)
    return fuori


def controlla_mai_pubblicate(base, indirizzi_online, cache):
    """Gli indirizzi preparati qui che il sito online non serve affatto.

    Il controllo del sito pubblicato legge il sitemap online: una pagina che non e' mai stata
    pubblicata non compare li', quindi non veniva controllata e non finiva mai nel resoconto.
    Qui si parte dal sitemap del repository e si chiede al sito vero, uno per uno, gli indirizzi
    che quello online non elenca. Restituisce (assenti, info): tutti gli indirizzi che il sito
    non serve, senza l'intestazione, cosi' chi li usa puo' contarli e metterli tra le cose da fare.
    """
    locali = indirizzi_del_repository()
    if not locali:
        return [], []
    online = set(indirizzi_online)
    assenti, non_elencate = [], []
    for voce in locali:
        # Il sitemap nomina sempre l'indirizzo pubblico: per provare un'altra copia
        # (un server locale, un'anteprima) si cambia la testa, come per il sitemap online.
        indirizzo = base + voce[len(SITO):] if base != SITO and voce.startswith(SITO) else voce
        if not stesso_sito(indirizzo, base) or indirizzo in online:
            continue                       # gia' controllata nel giro sulle pagine online
        stato, _, _, errore = scarica(indirizzo, cache)
        corto = indirizzo.replace(base, "") or "/"
        if stato == 200:
            non_elencate.append(corto)     # c'e', ma il sitemap online e' indietro
        else:
            assenti.append("%s -> %s" % (corto, "risposta %d" % stato if stato else errore))
    info = []
    if non_elencate:
        info.append("Pagine che rispondono online ma non sono nel sitemap online: %d (%s). "
                    "Il sitemap pubblicato e' indietro."
                    % (len(non_elencate), ", ".join(non_elencate[:DETTAGLI_MAX])))
    return assenti, info


# Dentro i fogli di stile: url("atkinson-400.woff2") puo' stare con o senza virgolette.
URL_IN_CSS = re.compile(r"""url\(\s*["']?([^"')]+)["']?\s*\)""")


def controlla_pubblicato(indirizzo=None):
    """Gli stessi controlli, ma sulle pagine vere: quelle che vede chi visita il sito.

    Restituisce (problemi, attenzione, info, mancanti) come `controlla`, piu' in fondo la
    differenza tra il sitemap del repository e quello che il sito serve davvero: sono le
    pagine mai pubblicate, che il robot settimanale mette tra le cose da fare.
    """
    base = (indirizzo or SITO).rstrip("/")
    cache = {}
    problemi, attenzione, info = [], [], []
    mancanti = []

    indirizzi, problemi_sitemap = indirizzi_del_sitemap(base, cache)
    problemi += problemi_sitemap

    colpevoli, rotti, senza, lunghi = [], [], [], []
    fogli, caratteri = set(), set()
    pagine_lette = 0

    for pagina in indirizzi:
        corto = pagina.replace(base, "") or "/"
        stato, tipo, testo, errore = scarica(pagina, cache)
        if stato != 200:
            rotti.append("%s -> %s" % (corto, "risposta %d" % stato if stato else errore))
            continue
        if "html" not in tipo:
            # Il sitemap elenca anche i PDF: per quelli basta che rispondano.
            continue
        pagine_lette += 1

        trovato = re.search(r"<title>(.*?)</title>", testo, re.S)
        if not trovato:
            senza.append(corto)
        else:
            titolo = re.sub(r"\s+", " ", html.unescape(trovato.group(1))).strip()
            if len(titolo) > TITOLO_MAX:
                lunghi.append("%s (%d caratteri): %s" % (corto, len(titolo), titolo))

        for dominio in DOMINI_CARATTERI:
            if dominio in testo:
                colpevoli.append("%s -> %s" % (corto, dominio))
                break

        for risorsa in re.finditer(r"""(?:href|src)\s*=\s*["']([^"']+)["']""", testo):
            voce = risorsa.group(1).strip()
            if not voce or voce.startswith(SCHEMI):
                continue
            bersaglio = urllib.parse.urljoin(pagina, voce.split("#")[0].split("?")[0])
            if not stesso_sito(bersaglio, base):
                continue
            stato_r, _, contenuto, errore_r = scarica(bersaglio, cache)
            if stato_r != 200:
                rotti.append("%s -> %s (%s)" % (corto, voce,
                                                "risposta %d" % stato_r if stato_r else errore_r))
                continue
            if not bersaglio.endswith(".css"):
                continue
            fogli.add(bersaglio)
            for dominio in DOMINI_CARATTERI:
                if dominio in contenuto:
                    colpevoli.append("%s -> %s" % (bersaglio.replace(base, ""), dominio))
                    break
            for dentro in URL_IN_CSS.finditer(contenuto):
                file_carattere = urllib.parse.urljoin(bersaglio, dentro.group(1).strip())
                if not stesso_sito(file_carattere, base):
                    continue
                stato_f, _, _, errore_f = scarica(file_carattere, cache)
                if stato_f != 200:
                    rotti.append("%s -> %s (%s)" % (bersaglio.replace(base, ""), dentro.group(1).strip(),
                                                    "risposta %d" % stato_f if stato_f else errore_f))
                else:
                    caratteri.add(file_carattere)

    # Il sitemap online elenca solo quello che e' gia' stato pubblicato: il confronto con
    # quello del repository trova le pagine che online mancano del tutto. Se il sitemap
    # online non si e' potuto leggere, il controllo delle pagine lo dice gia' e non ha senso
    # chiedere al sito tutti gli altri indirizzi uno per uno.
    if not problemi_sitemap:
        mancanti, i_mai = controlla_mai_pubblicate(base, indirizzi, cache)
        info += i_mai

    if rotti:
        problemi.append("Pagine o file che non rispondono 200: %d" % len(rotti))
        problemi += rotti[:DETTAGLI_MAX]
    if colpevoli:
        problemi.append("Caratteri caricati da Google invece che da fonti/: %d" % len(colpevoli))
        problemi += colpevoli[:DETTAGLI_MAX]
    else:
        info.append("Caratteri: nessun riferimento a Google in %d pagine e %d fogli di stile."
                    % (pagine_lette, len(fogli)))
    if senza:
        problemi.append("Pagine senza <title>: %d" % len(senza))
        problemi += senza[:DETTAGLI_MAX]
    if lunghi:
        attenzione.append("Titoli piu' lunghi di %d caratteri: %d (Google li taglia nei risultati)"
                          % (TITOLO_MAX, len(lunghi)))
        attenzione += lunghi[:DETTAGLI_MAX]
    else:
        info.append("Titoli entro %d caratteri: tutti." % TITOLO_MAX)

    info.insert(0, "Indirizzi controllati: %d, di cui pagine HTML: %d (%s)."
                % (len(indirizzi), pagine_lette, base))
    info.append("File di caratteri raggiungibili: %d." % len(caratteri))
    return problemi, attenzione, info, mancanti


def byte_della_copia_offline(radice):
    """Quanti byte pesa la lista BASE di sw.js, contando una volta sola i file ripetuti."""
    percorso_sw = os.path.join(radice, "sw.js")
    if not os.path.isfile(percorso_sw):
        return None, 0
    with open(percorso_sw, encoding="utf-8", errors="replace") as f:
        contenuto = f.read()
    blocco = re.search(r"var BASE = \[(.*?)\];", contenuto, re.S)
    if not blocco:
        return None, 0
    visti, totale = set(), 0
    for voce in re.findall(r'"([^"]*)"', blocco.group(1)):
        pulita = voce.split("?")[0].split("#")[0]
        if pulita in ("", ".", "./", "index.html"):
            file_locale, chiave = os.path.join(radice, "index.html"), "index.html"
        elif pulita.endswith("/"):
            file_locale, chiave = os.path.join(radice, pulita + "index.html"), pulita + "index.html"
        else:
            file_locale, chiave = os.path.join(radice, pulita), pulita
        if chiave in visti:
            continue
        visti.add(chiave)
        if os.path.isfile(file_locale):
            totale += os.path.getsize(file_locale)
    return len(visti), totale


def controlla_peso(radice, pagine):
    """Pagine e copia offline oltre il tetto."""
    pesanti = []
    for pagina in pagine:
        peso = os.path.getsize(pagina)
        if peso > PAGINA_MAX:
            pesanti.append("%s: %d byte (tetto %d)" % (relativo(pagina, radice), peso, PAGINA_MAX))
    voci, byte = byte_della_copia_offline(radice)
    if voci is not None and byte > PRECACHE_MAX:
        pesanti.append("copia offline: %d byte in %d voci (tetto %d)" % (byte, voci, PRECACHE_MAX))
    return pesanti, voci, byte


def controlla_firme(radice):
    """Ogni script in strumenti/ e ogni robot porta il nome dell'autore: è la firma del lavoro."""
    senza = []
    base = os.path.join(radice, "strumenti")
    for cartella, sottocartelle, nomi in os.walk(base):
        sottocartelle[:] = [s for s in sottocartelle if s not in SALTA]
        for nome in sorted(nomi):
            if not nome.endswith(".py"):
                continue
            percorso = os.path.join(cartella, nome)
            with open(percorso, encoding="utf-8", errors="replace") as f:
                if FIRMA not in f.read():
                    senza.append(relativo(percorso, radice))
    robot = os.path.join(radice, ".github", "workflows")
    if os.path.isdir(robot):
        for nome in sorted(os.listdir(robot)):
            if not nome.endswith((".yml", ".yaml")):
                continue
            percorso = os.path.join(robot, nome)
            with open(percorso, encoding="utf-8", errors="replace") as f:
                if FIRMA not in f.read():
                    senza.append(relativo(percorso, radice))
    return senza


NUMERI_IN_LETTERE = {
    "un": 1, "due": 2, "tre": 3, "quattro": 4, "cinque": 5, "sei": 6, "sette": 7,
    "otto": 8, "nove": 9, "dieci": 10, "undici": 11, "dodici": 12, "tredici": 13,
    "quattordici": 14, "quindici": 15, "sedici": 16, "diciassette": 17, "diciotto": 18,
    "diciannove": 19, "venti": 20,
}


def controlla_numeri(radice):
    """I numeri della famiglia devono tornare in home, presentazione e lezione.

    La frase «Undici progetti, una famiglia.», i nodi della mappa, i progetti della
    famiglia nella presentazione e le schede della lezione devono contare lo stesso
    numero; ogni nodo della mappa deve avere la sua scheda e ogni scheda il suo
    progetto in progetti.json. Così, quando arriva un progetto nuovo, un numero
    dimenticato si vede subito invece di restare online.
    """
    problemi = []
    try:
        casa = open(os.path.join(radice, "index.html"), encoding="utf-8").read()
        progetti = json.load(open(os.path.join(radice, "progetti.json"), encoding="utf-8"))["progetti"]
    except Exception as e:
        return ["Numeri dei progetti: non riesco a leggere i file (%s)." % e]
    m = re.search(r"<h2>([A-Za-zÀ-ÿ]+) progetti, una famiglia\.</h2>", casa)
    nodi_mappa = re.findall(r'<g class="nodo[^"]*" data-vai="(p-[^"]+)"', casa)
    if not m:
        problemi.append("Numeri: manca la frase «… progetti, una famiglia.» nella home.")
    else:
        numero = NUMERI_IN_LETTERE.get(m.group(1).lower())
        if numero is None:
            problemi.append("Numeri: «%s» non è un numero in lettere conosciuto (home)." % m.group(1))
        elif numero != len(nodi_mappa):
            problemi.append("Numeri: la home dice «%s progetti» (%d) ma la mappa ha %d nodi di progetto."
                            % (m.group(1), numero, len(nodi_mappa)))
    schede = dict((ident, repo) for ident, repo in re.findall(
        r'<article class="prog[^"]*" id="([^"]+)" data-repo="([^"]+)"', casa))
    for nodo in nodi_mappa:
        if nodo not in schede:
            problemi.append("Numeri: il nodo della mappa «%s» non ha una scheda." % nodo)
    nomi = {p["nome"] for p in progetti}
    for ident, repo in schede.items():
        if repo not in nomi:
            problemi.append("Numeri: la scheda %s (data-repo=%s) non è in progetti.json." % (ident, repo))
    try:
        import ast
        albero = ast.parse(open(os.path.join(radice, "strumenti", "presentazione", "esporta.py"),
                                encoding="utf-8").read())
        famiglie = radice_nome = None
        for n in albero.body:
            if isinstance(n, ast.Assign):
                for t in n.targets:
                    if isinstance(t, ast.Name) and t.id == "FAMIGLIE":
                        famiglie = ast.literal_eval(n.value)
                    if isinstance(t, ast.Name) and t.id == "PROGETTO_RADICE":
                        radice_nome = ast.literal_eval(n.value)
        if famiglie is None:
            problemi.append("Numeri: FAMIGLIE non trovato in strumenti/presentazione/esporta.py.")
        else:
            famiglia = {radice_nome} if radice_nome else set()
            for _, nomi_fam in famiglie:
                famiglia.update(nomi_fam)
            if len(famiglia) != len(nodi_mappa):
                problemi.append("Numeri: la presentazione ha %d progetti nella famiglia, la mappa della home ne ha %d."
                                % (len(famiglia), len(nodi_mappa)))
            for nome in sorted(famiglia):
                if nome not in schede.values():
                    problemi.append("Numeri: il progetto della famiglia «%s» non ha una scheda nella home." % nome)
    except Exception as e:
        problemi.append("Numeri: non riesco a leggere la presentazione (%s)." % e)
    try:
        lezione = open(os.path.join(radice, "lezione", "lezione.md"), encoding="utf-8").read()
        titoli = {p["titolo"] for p in progetti}
        quante = sum(1 for riga in lezione.splitlines()
                     if riga.startswith("## ") and riga[3:].strip() in titoli)
        if quante != len(nodi_mappa):
            problemi.append("Numeri: la lezione ha %d schede di progetto, la mappa della home ne ha %d."
                            % (quante, len(nodi_mappa)))
    except Exception as e:
        problemi.append("Numeri: non riesco a leggere la lezione (%s)." % e)
    return problemi


# Decisione su A03 (28/12/2026): la prenotazione passa dall'email e nel sito non si pubblica
# nessun numero di telefono (lo chiede anche HANDOFF.md §4). Qui si cerca un link tel: e i
# numeri scritti nel testo, così un numero aggiunto per sbaglio si vede subito.
TEL_LINK = re.compile(r"""href\s*=\s*["']tel:""", re.I)
TEL_NUMERO = re.compile(r"\+39[\s.-]?\d[\d\s.-]{5,}\d|\b3\d{2}[\s.-]?\d{3}[\s.-]?\d{4}\b")


def controlla_telefono(radice, pagine):
    """Numeri di telefono o link tel: pubblicati nelle pagine: non devono esserci."""
    trovati = []
    for pagina, testo in testi(pagine):
        dove = relativo(pagina, radice)
        if TEL_LINK.search(testo):
            trovati.append("%s: c'è un link tel: (la prenotazione passa dall'email)" % dove)
        numero = TEL_NUMERO.search(testo)
        if numero:
            trovati.append("%s: sembra un numero di telefono (%s…): la prenotazione passa "
                           "dall'email" % (dove, numero.group(0)[:20]))
    return trovati


def controlla(radice=None):
    """Controlla tutto e restituisce tre elenchi di righe pronte: (problemi, attenzione, info)."""
    radice = os.path.abspath(radice or RADICE)
    pagine = pagine_html(radice)
    problemi, attenzione, info = [], [], []

    link = controlla_link(radice, pagine)
    if link:
        problemi.append("Link o file locali che non esistono: %d" % len(link))
        problemi += link[:DETTAGLI_MAX]
    else:
        info.append("Link e file locali: tutti a posto.")

    rotti, quanti_json = controlla_json(radice)
    if rotti:
        problemi.append("File JSON non validi: %d" % len(rotti))
        problemi += rotti
    else:
        info.append("File JSON letti: %d, nessun errore." % quanti_json)

    illeggibili, doppioni, pagine_dati, offerte_dati = controlla_dati_strutturati(radice, pagine)
    if illeggibili:
        problemi.append("Dati strutturati non leggibili: %d" % len(illeggibili))
        problemi += illeggibili[:DETTAGLI_MAX]
    if doppioni:
        problemi.append("Offerte elencate due volte nei dati strutturati: %d" % len(doppioni))
        problemi += doppioni[:DETTAGLI_MAX]
    if not (illeggibili or doppioni) and pagine_dati:
        info.append("Dati strutturati: %d offerte in %d %s, nessun doppione."
                    % (offerte_dati, pagine_dati, "pagina" if pagine_dati == 1 else "pagine"))

    mancanti, quanti_url = controlla_sitemap(radice)
    if mancanti:
        problemi.append("Indirizzi del sitemap senza pagina: %d" % len(mancanti))
        problemi += mancanti[:DETTAGLI_MAX]
    elif quanti_url:
        info.append("Sitemap: %d indirizzi, tutti con la loro pagina." % quanti_url)

    google, quante_pagine, quanti_fogli = controlla_caratteri(radice, pagine)
    if google:
        problemi.append("Caratteri caricati da Google invece che da fonti/: %d" % len(google))
        problemi += google[:DETTAGLI_MAX]
    else:
        info.append("Caratteri: nessun riferimento a Google in %d pagine e %d fogli di stile."
                    % (quante_pagine, quanti_fogli))

    testa = controlla_testa(radice, pagine)
    if testa:
        problemi.append("Meta di verifica fuori da <head>: %d" % len(testa))
        problemi += testa[:DETTAGLI_MAX]
    else:
        info.append("Intestazione: i meta di verifica stanno dentro <head>.")

    lunghi, senza = controlla_titoli(radice, pagine)
    if senza:
        problemi.append("Pagine senza <title>: %d" % len(senza))
        problemi += senza[:DETTAGLI_MAX]
    if lunghi:
        attenzione.append("Titoli piu' lunghi di %d caratteri: %d (Google li taglia nei risultati)"
                          % (TITOLO_MAX, len(lunghi)))
        attenzione += lunghi[:DETTAGLI_MAX]
    else:
        info.append("Titoli entro %d caratteri: tutti." % TITOLO_MAX)

    mancanti_ant, orfane, doppie, quante_ant = controlla_anteprime(radice, pagine)
    for quale, righe in (("Immagini social citate dai meta ma non presenti", mancanti_ant),
                         ("Anteprime social senza la pagina che le cita", orfane),
                         ("Anteprime social citate da più pagine", doppie)):
        if righe:
            problemi.append("%s: %d" % (quale, len(righe)))
            problemi += righe[:DETTAGLI_MAX]
    if not (mancanti_ant or orfane or doppie) and quante_ant:
        info.append("Immagini social citate nei meta: %d, tutte presenti; nessuna carta di anteprime/ "
                    "senza la sua pagina." % quante_ant)

    pesanti, voci_offline, byte_offline = controlla_peso(radice, pagine)
    if pesanti:
        problemi.append("File sopra il tetto di peso: %d" % len(pesanti))
        problemi += pesanti[:DETTAGLI_MAX]
    else:
        copia = (", copia offline %d byte in %d voci (tetto %d)" % (byte_offline, voci_offline, PRECACHE_MAX)
                 if voci_offline else "")
        info.append("Peso entro i limiti: ogni pagina sotto %d KB%s." % (PAGINA_MAX // 1000, copia))

    firma = controlla_firme(radice)
    if firma:
        problemi.append("File senza la firma dell'autore (%s): %d" % (FIRMA, len(firma)))
        problemi += firma[:DETTAGLI_MAX]
    else:
        info.append("Firma dell'autore: presente in tutti gli script e in tutti i robot.")

    numeri = controlla_numeri(radice)
    if numeri:
        problemi += numeri[:DETTAGLI_MAX]
    else:
        info.append("Numeri dei progetti: home, presentazione e lezione dicono lo stesso numero.")

    telefoni = controlla_telefono(radice, pagine)
    if telefoni:
        problemi.append("Numeri di telefono o link tel: nelle pagine: %d" % len(telefoni))
        problemi += telefoni[:DETTAGLI_MAX]
    else:
        info.append("Contatti: nessun numero di telefono o link tel: nelle pagine; "
                    "la prenotazione passa dall'email.")

    info.insert(0, "Pagine controllate: %d." % len(pagine))
    return problemi, attenzione, info


def main():
    argomenti = sys.argv[1:]
    if "--pubblicato" in argomenti:
        indirizzo = SITO
        for posizione, argomento in enumerate(argomenti):
            if argomento == "--indirizzo" and posizione + 1 < len(argomenti):
                indirizzo = argomenti[posizione + 1]
            elif argomento.startswith("--indirizzo="):
                indirizzo = argomento.split("=", 1)[1]
        problemi, attenzione, info, mancanti = controlla_pubblicato(indirizzo)
        testata = "Controllo del sito pubblicato su %s" % indirizzo.rstrip("/")
    else:
        cartelle = [a for a in argomenti if not a.startswith("--")]
        radice = os.path.abspath(cartelle[0]) if cartelle else RADICE
        problemi, attenzione, info = controlla(radice)
        mancanti = []
        testata = "Controllo delle pagine di %s" % radice

    if "--json" in argomenti:
        print(json.dumps({"problemi": problemi, "attenzione": attenzione, "info": info,
                          "mancanti": mancanti}, ensure_ascii=False))
        return 1 if (problemi or mancanti) else 0

    # A schermo le pagine mancanti sono un problema come gli altri, con il numero vero e
    # qualche esempio; nel JSON restano nella loro voce, senza doppioni. Il totale conta le
    # cose vere (ogni pagina mancante e ogni altro problema), non le righe con cui le si
    # impagina: intestazione ed «… e altre N pagine» non sono cose da sistemare.
    cose = len(problemi)
    if mancanti:
        prime, resto = esempi(mancanti)
        problemi = (["Pagine preparate qui che il sito online non serve: %d "
                     "(mai pubblicate, o pubblicazione non arrivata)" % len(mancanti)]
                    + prime + problemi)
        if resto:
            problemi.insert(1 + len(prime), "… e altre %d pagine." % resto)
        cose += len(mancanti)

    print(testata + "\n")
    for riga in info:
        print("  %s" % riga)
    if attenzione:
        print("\nDa tenere d'occhio:")
        for riga in attenzione:
            print("  - %s" % riga)
    if problemi:
        print("\nDa sistemare:")
        for riga in problemi:
            print("  - %s" % riga)
        print("\n%d cose da sistemare." % cose)
        return 1
    print("\nTutto a posto." if not attenzione else "\nNiente da sistemare.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
