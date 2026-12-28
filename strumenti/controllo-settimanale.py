"""Controllo settimanale del sito: link delle fonti, link interni e file locali, bandi in scadenza, date da rivedere, traduzioni mancanti, accessibilità, casi reali, sito pubblicato (comprese le pagine che il sito online non serve).
Il resoconto distingue quello che c'è nei file del repository, quello che manca perché la pubblicazione non è arrivata e quello che risponde davvero il sito online.
Scrive il resoconto in controllo.md e dice (variabile PROBLEMI) se c'è qualcosa da fare. Lo esegue GitHub Actions (controllo.yml),
che apre o aggiorna un avviso nella scheda «Issues» del repository: GitHub vi manda anche un'email.
Uso locale: python3 strumenti/controllo-settimanale.py [CARTELLA_REPO]. Autore: Danilo D'Auria · MIT."""
import datetime as dt, importlib.util, json, os, re, sys, urllib.parse, urllib.request, urllib.error

REPO = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # gli script fratelli (proposte.py)
OGGI = dt.date.today()
MESI = ["gennaio", "febbraio", "marzo", "aprile", "maggio", "giugno", "luglio", "agosto", "settembre", "ottobre", "novembre", "dicembre"]
def d_it(d): return "%d %s %d" % (d.day, MESI[d.month - 1], d.year)
def iso(s): return dt.date.fromisoformat(s)
def leggi(nome): return json.load(open(os.path.join(REPO, nome), encoding="utf-8"))

da_fare, attenzione, info = [], [], []
# Le righe del sito online stanno a parte: nel resoconto hanno una sezione loro, così non si
# confondono con quello che c'e' (o manca) nei file del repository.
pubblicato, pubblicato_avvisi, o_mancanti = [], 0, []


def controllo_del_sito(modulo, pausa=40, tentativi=3):
    """Il sito davvero online, aspettando solo quando serve davvero.

    Si riprova con una pausa **solo se il sito non risponde affatto** (rete assente, timeout,
    risposta di errore): li' puo' essere un disservizio passeggero di GitHub o una
    pubblicazione appena partita, e un secondo tentativo puo' smentire il primo. Se invece il
    sito risponde e le pagine sono diverse da quelle preparate qui, non c'e' niente da
    aspettare: e' una pubblicazione che non e' arrivata, e ripetere la stessa risposta dopo
    40 secondi allunga il controllo senza cambiare il risultato. Quello che si vede online
    nasce da una pubblicazione, quindi i suoi problemi diventano avvisi da tenere d'occhio.
    La differenza tra il sitemap del repository e le pagine che il sito serve davvero, invece,
    e' una cosa da fare (pubblicare), e torna a chi scrive il resoconto in `mancanti`.
    Restituisce (avvisi, info, stato, mancanti), dove lo stato e' "allineato", "da guardare"
    o "non controllato".
    """
    import time
    for tentativo in range(1, tentativi + 1):
        stato, _, _, errore = modulo.scarica(modulo.SITO + "/", {})
        if stato == 200:
            break
        if tentativo < tentativi:
            time.sleep(pausa)
            continue
        causa = "risposta %d" % stato if stato else errore
        return [], ["Sito pubblicato: non ha risposto (%s). Se il sito si apre, era un "
                    "disservizio passeggero di GitHub." % causa], "non controllato", []
    try:
        problemi, _, resoconto, mancanti = modulo.controlla_pubblicato(modulo.SITO)
    except Exception as errore:
        return [], ["Sito pubblicato: non si e' potuto controllare (%s)." % errore], "non controllato", []
    if not problemi and not mancanti:
        return [], ["Sito pubblicato: " + riga for riga in resoconto], "allineato", []
    avvisi = []
    if problemi:
        avvisi.append("Sito pubblicato: il sito che risponde non e' ancora quello preparato qui.")
        avvisi += ["Sito pubblicato: " + riga for riga in problemi[:12]]
        if len(problemi) > 12:
            avvisi.append("Sito pubblicato: ... e altre %d voci." % (len(problemi) - 12))
        avvisi.append("Sito pubblicato: se avete appena pubblicato, GitHub Pages puo' impiegare qualche "
                      "minuto. Altrimenti la pubblicazione non e' arrivata. In dubbio, rilanciate il controllo.")
    # Le pagine mai pubblicate non si ripetono qui: il resoconto le mette una volta sola,
    # nel blocco «Da fare per pubblicare».
    return avvisi, [], "da guardare", mancanti

# ---- elenco dei siti che bloccano i robot: uno solo per tutto il controllo
# strumenti/link-esterni.py tiene l'elenco ESCLUSI (oggi vuoto: Amazon risponde di nuovo, e
# account.microsoft.com si controlla con lo User-Agent del browser) con il
# motivo accanto. Si carica qui una volta sola e serve sia alle fonti di bandi e offerte, sia ai
# link delle pagine: cosi' i due elenchi non possono divergere, e un sito che chiude le richieste
# automatiche non finisce tra le cose da fare ne' qui ne' la'.
modulo_link, link_errore, ESCLUSI = None, None, {}
try:
    specifica = importlib.util.spec_from_file_location("link_esterni", os.path.join(REPO, "strumenti", "link-esterni.py"))
    modulo_link = importlib.util.module_from_spec(specifica)
    specifica.loader.exec_module(modulo_link)
    ESCLUSI = modulo_link.ESCLUSI
except Exception as e:
    link_errore = e

# ---- link delle fonti
def prova(url, tentativi=2):
    if modulo_link is not None:
        # Lo stesso doppio tentativo dei link delle pagine (prima da robot, poi da browser):
        # un sito che risponde solo ai browser non va dichiarato morto, e un suo 404 e' vero.
        return modulo_link.prova(url)
    req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0 (controllo settimanale del sito danilodauria.github.io)"})
    try:
        with urllib.request.urlopen(req, timeout=25) as r:
            return r.status
    except urllib.error.HTTPError as e:
        return e.code
    except Exception as e:
        if tentativi > 1:
            import time; time.sleep(5)
            return prova(url, tentativi - 1)
        return "errore: " + type(e).__name__

bandi, offerte = leggi("bandi.json"), leggi("offerte.json")
link = [("Bando «%s»" % b["titolo"], b["fonte"]) for b in bandi["bandi"] if b.get("fonte")]
link += [("Offerta «%s»" % e["titolo"], e["fonte"]) for e in offerte["eventi"] if e.get("fonte")]
link += [("Pulsante «%s» di %s" % (c["ufficiale"][0], c["nome"]), c["ufficiale"][1]) for c in offerte["cerca"] if c.get("ufficiale")]
visti = set()
for nome, url in link:
    if url in visti: continue
    visti.add(url)
    host = urllib.parse.urlsplit(url).netloc.lower()
    if host in ESCLUSI:
        # Il rifiuto di questi siti non dice niente sulla salute del link: si dice che non e'
        # stato controllato, con il motivo e l'indirizzo da aprire a mano.
        info.append("%s: fonte non controllata, %s. Se il link cambia, apritela a mano: %s"
                    % (nome, ESCLUSI[host], url))
        continue
    st = prova(url)
    if isinstance(st, int) and st < 400: continue
    if st in (401, 403, 405, 429, 503):
        info.append("%s: il sito blocca i controlli automatici (%s). Se volete, aprite il link a mano: %s" % (nome, st, url))
    else:
        da_fare.append("%s: il link non risponde (%s). Va sostituito: %s" % (nome, st, url))

# ---- bandi
for b in bandi["bandi"]:
    if b.get("auto"):
        attenzione.append("Bando segnalato in automatico «%s» (%s, %s): da completare con importo, scadenza e consiglio, o da togliere." % (b["titolo"], b["ente"], b["fonte"]))
    if b.get("fonte_ko"):
        attenzione.append("La fonte del bando «%s» non risponde più: %s" % (b["titolo"], b["fonte"]))
    if (b.get("nota_scadenza") or "").startswith("data letta in automatico"):
        info.append("Scadenza del bando «%s» letta in automatico dalla fonte: verificatela." % b["titolo"])
    if b.get("previsto"):
        info.append("Bando in arrivo «%s»: controllate se è stato pubblicato (%s)." % (b["titolo"], b.get("nota_scadenza", "")))
        continue
    if not b.get("scadenza"): continue
    g = (iso(b["scadenza"]) - OGGI).days
    if 0 <= g <= 14:
        attenzione.append("Il bando «%s» scade tra %d giorni (%s)." % (b["titolo"], g, d_it(iso(b["scadenza"]))))
    elif -30 <= g < 0:
        info.append("Il bando «%s» è chiuso dal %s: si può tenere tra i chiusi o togliere." % (b["titolo"], d_it(iso(b["scadenza"]))))
# ---- migliorie proposte: la lista sta in PROPOSTE.md e il resoconto la ricorda ogni settimana
# (le aperte si contano con lo stesso lettore di strumenti/proposte.py, non con una regola a parte)
try:
    from proposte import leggi as leggi_proposte
    aperte = sum(1 for titolo, voci in leggi_proposte(os.path.join(REPO, "PROPOSTE.md"))
                 if "Scartate" not in titolo for _, fatta, _ in voci if not fatta)
    if aperte:
        info.append("Migliorie proposte ancora aperte: %d, dalla priorita' piu' alta (PROPOSTE.md)." % aperte)
except (OSError, ImportError):
    pass

eta_b = (OGGI - iso(bandi["aggiornato"])).days
if eta_b > 30:
    da_fare.append("L'elenco dei bandi non viene rivisto da %d giorni: chiedete a Claude di cercare i bandi nuovi." % eta_b)

# ---- offerte e prezzi delle licenze
eta_o = (OGGI - iso(offerte["aggiornato"])).days
if eta_o > 120:
    da_fare.append("Il calendario delle offerte non viene rivisto da %d giorni." % eta_o)
pagina = open(os.path.join(REPO, "index.html"), encoding="utf-8").read()
m = re.search(r"prezzi delle licenze verificati il (\d{1,2}) (\w+) (\d{4})", pagina)
if m and m.group(2) in MESI:
    verif = dt.date(int(m.group(3)), MESI.index(m.group(2)) + 1, int(m.group(1)))
    if (OGGI - verif).days > 90:
        da_fare.append("I prezzi delle licenze Windows e Office sono stati verificati il %s: è ora di ricontrollarli." % d_it(verif))
for e in offerte["eventi"]:
    if e.get("dal") and e.get("scadenza"):
        g = (iso(e["dal"]) - OGGI).days
        if 0 <= g <= 60:
            attenzione.append("«%s» tra %d giorni: avvisate i clienti che hanno ancora Windows 10." % (e["titolo"], g))

# ---- casi reali
try:
    casi = leggi("casi.json")["casi"]
    for k in casi:
        for campo in ("cliente", "contatto", "seriale"):
            if campo in k:
                da_fare.append("Nel caso «%s» c'è il campo «%s», che non va pubblicato: toglietelo." % (k.get("titolo", "?"), campo))
    info.append("Casi reali pubblicati: %d." % len(casi))
except Exception as e:
    da_fare.append("casi.json non è leggibile: %s" % e)

# ---- traduzioni (le prepara strumenti/i18n/estrai-testi.py, se è stato eseguito prima)
f_trad = os.path.join(REPO, "i18n", "mancanti.json")
if os.path.exists(f_trad):
    mancanti = json.load(open(f_trad, encoding="utf-8"))
    tot = {k: len(v) for k, v in mancanti.items() if v}
    if tot:
        da_fare.append("Frasi del sito ancora da tradurre: " + ", ".join("%s %d" % (k.upper(), n) for k, n in sorted(tot.items())) +
                       ". Chiedete a Claude di completare le traduzioni (finché mancano, quelle frasi restano in italiano).")
        # L'elenco, non solo il numero: così l'avviso dice quali frasi mancano e in quali lingue.
        per_frase = {}
        for lingua, frasi in sorted(mancanti.items()):
            for frase in frasi:
                per_frase.setdefault(frase, []).append(lingua.upper())
        for frase, lingue in sorted(per_frase.items()):
            da_fare.append("Da tradurre in %s: «%s»" % ("/".join(lingue), frase))

# ---- coerenza dei fonti delle traduzioni: ogni codice di i18n/fonti/<lingua>.tsv deve
# corrispondere a una frase di i18n/it.json e comparire nel dizionario della lingua
# (lo stesso controllo di strumenti/i18n/componi.py, qui senza riscrivere i file).
try:
    import hashlib
    _chiavi = json.load(open(os.path.join(REPO, "i18n", "it.json"), encoding="utf-8"))
    _per_codice = {hashlib.sha1(k.encode("utf-8")).hexdigest()[:6]: k for k in _chiavi}
    for _lingua in ("en", "fr", "es", "de", "ro"):
        _f = os.path.join(REPO, "i18n", "fonti", _lingua + ".tsv")
        _dizionario = os.path.join(REPO, "i18n", _lingua + ".json")
        if not os.path.exists(_f):
            continue
        _diz = json.load(open(_dizionario, encoding="utf-8")) if os.path.exists(_dizionario) else {}
        _sconosciuti, _non_composti = [], []
        for _numero, _riga in enumerate(open(_f, encoding="utf-8"), 1):
            _riga = _riga.rstrip("\n")
            if not _riga.strip() or _riga.startswith("#"):
                continue
            _cod = _riga.split("\t")[0].strip()
            if _cod not in _per_codice:
                _sconosciuti.append("%s (riga %d)" % (_cod, _numero))
            elif _per_codice[_cod] not in _diz:
                _non_composti.append(_cod)
        if _sconosciuti:
            da_fare.append("Traduzioni %s: %d codici in i18n/fonti/%s.tsv non corrispondono a nessuna frase di i18n/it.json (%s)."
                           % (_lingua.upper(), len(_sconosciuti), _lingua, ", ".join(_sconosciuti[:5])))
        if _non_composti:
            da_fare.append("Traduzioni %s: %d frasi dei fonti non sono nel dizionario i18n/%s.json (lanciate componi.py): %s."
                           % (_lingua.upper(), len(_non_composti), _lingua, ", ".join(_non_composti[:5])))
except Exception as e:
    info.append("Controllo dei fonti delle traduzioni non riuscito: %s" % e)

# ---- accessibilità (la prepara strumenti/accessibilita/controlla.py con axe-core, se è stato eseguito prima)
f_acc = os.path.join(REPO, "accessibilita.json")
if os.path.exists(f_acc):
    for pag in json.load(open(f_acc, encoding="utf-8")):
        if pag.get("errore"):
            info.append("Accessibilità: la pagina «%s» non si è potuta controllare." % pag["pagina"])
        for v in pag.get("violazioni", []):
            voce = "Accessibilità, %s: %s (%s, %d punti, per esempio %s)." % (pag["pagina"], v["aiuto"], v["regola"], v["quanti"], ", ".join(v["dove"][:2]))
            (da_fare if v.get("gravita") in ("critical", "serious") else attenzione).append(voce)
    if not any(pag.get("violazioni") for pag in json.load(open(f_acc, encoding="utf-8"))):
        info.append("Accessibilità (WCAG 2.1 AA, axe-core): nessun problema sulle pagine controllate.")

# ---- pagine: link locali, file JSON, lunghezza dei titoli, indirizzi del sitemap
# Li controlla strumenti/controlla-pagine.py, lo stesso che si può lanciare a mano:
#   python3 strumenti/controlla-pagine.py
modulo = None
try:
    import importlib.util
    specifica = importlib.util.spec_from_file_location("controlla_pagine", os.path.join(REPO, "strumenti", "controlla-pagine.py"))
    modulo = importlib.util.module_from_spec(specifica)
    specifica.loader.exec_module(modulo)
    p_problemi, p_attenzione, p_info = modulo.controlla(REPO)
    da_fare += p_problemi
    attenzione += p_attenzione
    info += p_info
except Exception as e:
    info.append("Controllo delle pagine non riuscito: %s" % e)

# ---- link esterni, guide comprese: un link morto deve arrivare qui, non restare online
# Li controlla strumenti/link-esterni.py, con l'elenco dei siti che bloccano i robot:
#   python3 strumenti/link-esterni.py
# (il modulo e' gia' caricato in cima, insieme all'elenco ESCLUSI: non si ricarica)
if modulo_link is None:
    info.append("Controllo dei link esterni non riuscito: %s" % link_errore)
else:
    try:
        e_da_fare, e_info = modulo_link.controlla(REPO)
        da_fare += e_da_fare
        info += e_info
    except Exception as e:
        info.append("Controllo dei link esterni non riuscito: %s" % e)

# ---- il sito davvero online: quello che vede chi arriva (con la pazienza di controllo_del_sito)
# Gli avvisi sulle pagine online restano nella sezione «Sito pubblicato»; le pagine che il
# sito non serve affatto finiscono invece tra le cose da fare (pubblicare), che e' l'unica
# azione possibile. In entrambi i casi contano come "problemi=si".
sito_online = "non controllato"
if modulo:
    o_attenzione, o_info, sito_online, o_mancanti = controllo_del_sito(modulo)
    pubblicato_avvisi = len(o_attenzione)
    pubblicato += ["**Da guardare:** " + riga.replace("Sito pubblicato: ", "") for riga in o_attenzione]
    pubblicato += [riga.replace("Sito pubblicato: ", "") for riga in o_info]

# ---- resoconto
# La differenza tra il sitemap del repository e il sito vero non e' un problema dei file: e'
# una pubblicazione che non e' arrivata. Per questo ha un blocco «Da fare» suo, con le pagine
# da pubblicare, invece di restare solo in «Sito pubblicato» o sparire perche' il sitemap
# online non le elenca nemmeno.
pubblicazione = []
if o_mancanti:
    percorsi = [riga.split(" -> ")[0] for riga in o_mancanti]
    # Il numero e' quello vero di tutte le pagine; si tagliano solo gli esempi mostrati.
    prime, resto = modulo.esempi(percorsi)
    elenco = ", ".join(prime) + (" … e altre %d pagine" % resto if resto else "")
    pubblicazione.append("Pubblicate con `pubblica.cmd` le %d pagine preparate qui che il sito online non "
                         "serve (mai pubblicate, o pubblicazione non arrivata): %s. Se avete appena pubblicato, "
                         "GitHub Pages puo' impiegare qualche minuto: rilanciate il controllo."
                         % (len(o_mancanti), elenco))

# ---- pagina pubblica «Stato del sito»: la riscrive questo controllo a ogni giro
# (data dell'ultimo controllo, versione, migliorie aperte, traduzioni mancanti, cose da fare)
try:
    from stato import scrivi as scrivi_stato
    scrivi_stato(REPO, OGGI, da_fare, attenzione, pubblicazione, sito_online, pubblicato_avvisi)
except Exception as e:
    da_fare.append("La pagina «Stato del sito» (stato.html) non si è potuta aggiornare: %s" % e)

def blocco(titolo, voci): return ("### %s\n\n" % titolo + "\n".join("- [ ] " + v if titolo.startswith("Da fare") else "- " + v for v in voci) + "\n\n") if voci else ""
def blocco_pubblicato(voci):
    if not voci: return ""
    return ("### Sito pubblicato\n\n"
            "Quello che risponde davvero online. Qui non c'e' niente da correggere nei file: se qualcosa non "
            "torna, la pubblicazione non e' arrivata o non e' completa.\n\n"
            + "\n".join("- " + v for v in voci) + "\n\n")
# Prima riga: a colpo d'occhio, se il sito che risponde e' quello preparato qui.
RIGHE_STATO = {
    "allineato": "**Sito online: allineato** - quello che risponde e' la versione preparata qui.",
    "da guardare": "**Sito online: diverso da quello preparato** - le pagine mancanti sono in «Da fare per pubblicare», "
                   "gli altri dettagli in «Sito pubblicato»; se avete appena pubblicato, puo' essere un ritardo di GitHub Pages.",
    "non controllato": "**Sito online: non controllato** - il sito non ha risposto, oppure il controllo non e' partito.",
}
corpo = "Controllo automatico del %s.\n\n" % d_it(OGGI)
corpo += RIGHE_STATO.get(sito_online, RIGHE_STATO["non controllato"]) + "\n\n"
corpo += ("Il resoconto distingue **nei file** (quello che c'e' nel repository), **da pubblicare** "
          "(la differenza con il sito vero) e **sito pubblicato** (quello che risponde davvero online).\n\n")
corpo += (blocco("Da fare nei file", da_fare) + blocco("Da fare per pubblicare", pubblicazione)
          + blocco_pubblicato(pubblicato)
          + blocco("Da tenere d'occhio nei file", attenzione) + blocco("Per informazione", info))
if not (da_fare or pubblicazione or attenzione or pubblicato_avvisi):
    corpo += ("Tutto in ordine: nessun link rotto, nessuna scadenza imminente, niente da rivedere, "
              "e il sito online e' quello preparato qui.\n")
corpo = corpo.rstrip() + "\n\n_Questo avviso lo scrive ogni lunedì il robot del sito (.github/workflows/controllo.yml)._\n"
open(os.path.join(REPO, "controllo.md"), "w", encoding="utf-8").write(corpo)
print(corpo)
problemi = "si" if (da_fare or pubblicazione or attenzione or pubblicato_avvisi) else "no"
if os.environ.get("GITHUB_OUTPUT"):
    open(os.environ["GITHUB_OUTPUT"], "a").write("problemi=%s\n" % problemi)
