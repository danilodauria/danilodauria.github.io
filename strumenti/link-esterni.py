#!/usr/bin/env python3
"""Controllo dei link esterni delle pagine del sito, guide comprese.

Un link esterno che muore non si vede a occhio: la pagina resta uguale, ma chi la legge
trova un vicolo cieco. Qui ogni indirizzo viene contattato una volta, con l'intestazione
di un visitatore normale; quello che non risponde finisce nel resoconto del controllo
settimanale, che apre (o aggiorna) l'avviso nella scheda Issues.

Prima di dichiarare morto un link si riprova con l'intestazione di un browser vero: certi
siti (account.microsoft.com) chiudono la connessione ai robot ma rispondono normalmente nel
browser, e con un browser un percorso inventato da' 404. Senza il secondo tentativo quel 404
restava nascosto. Qualche sito puo' rifiutare anche il browser: per quelli c'e' ESCLUSI, con il motivo scritto
accanto. Non e' un modo per ignorarli: sono pochi, si aprono a mano quando si cambia il link,
e il resoconto dice ogni settimana quali restano fuori, in quante pagine e con quale
indirizzo. Oggi l'elenco e' vuoto: Amazon, che ci stava (rispondeva 503), risponde 405 al
HEAD, che si riprova col GET, 200 alla scheda del libro e 404 a un indirizzo inventato,
quindi si controlla come tutti gli altri.

A mano:  python3 strumenti/link-esterni.py [CARTELLA_REPO]
Autore: Danilo D'Auria · licenza MIT.
"""
import html
import os
import re
import sys
import time
import urllib.error
import urllib.parse
import urllib.request

RADICE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SALTA = {".git", "node_modules"}
UA = "Mozilla/5.0 (compatible; controllo settimanale del sito danilodauria.github.io)"
# Il secondo tentativo, quando il primo non basta: l'intestazione di un browser vero.
UA_BROWSER = ("Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 "
              "(KHTML, like Gecko) Chrome/126.0.0.0 Safari/537.36")
PROPRIO = "danilodauria.github.io"
# Siti che rifiutano anche le richieste di un browser (non solo quelle dei robot): il link
# puo' essere vivo lo stesso, quindi si controlla a mano. Il motivo sta nel resoconto.
# Oggi e' vuoto: Amazon, l'unico che c'era (rispondeva 503), risponde 405 al HEAD (riprovato
# col GET), 200 alla scheda del libro e 404 a un indirizzo inventato, quindi si controlla.
ESCLUSI = {}
# Stati che vogliono dire «non mi faccio guardare», non «sono morto».
BLOCCA = (401, 403, 405, 429, 503)
SCHEMI = ("#", "//", "mailto:", "tel:", "sms:", "data:", "javascript:", "blob:")


def pagine(radice):
    for cartella, sottocartelle, nomi in os.walk(radice):
        sottocartelle[:] = [s for s in sottocartelle if s not in SALTA]
        for nome in sorted(nomi):
            if nome.lower().endswith(".html"):
                yield os.path.join(cartella, nome)


def link_esterni(radice):
    """Gli indirizzi esterni distinti, con le pagine che li collegano."""
    trovati = {}
    for pagina in pagine(radice):
        with open(pagina, encoding="utf-8", errors="replace") as f:
            testo = f.read()
        corto = os.path.relpath(pagina, radice).replace(os.sep, "/")
        for trovato in re.finditer(r"""(?:href|src)\s*=\s*["']([^"']+)["']""", testo):
            voce = html.unescape(trovato.group(1).strip())
            if not voce or voce.startswith(SCHEMI):
                continue
            if voce.startswith("/"):
                continue
            indirizzo = urllib.parse.urljoin("https://" + PROPRIO + "/" + corto, voce)
            parti = urllib.parse.urlsplit(indirizzo)
            if parti.scheme not in ("http", "https"):
                continue
            pulito = urllib.parse.urlunsplit((parti.scheme, parti.netloc, parti.path, parti.query, ""))
            if parti.netloc.lower() == PROPRIO:
                continue
            trovati.setdefault(pulito, []).append(corto)
    return trovati


def dominio(indirizzo):
    return urllib.parse.urlsplit(indirizzo).netloc.lower()


def sonda(indirizzo, agente, tentativi=2, attesa=8):
    """Lo stato HTTP con quell'intestazione, con un secondo tentativo se la rete singhiozza."""
    ultimo = "nessuna risposta"
    for tentativo in range(1, tentativi + 1):
        for metodo in ("HEAD", "GET"):
            richiesta = urllib.request.Request(
                indirizzo, method=metodo,
                headers={"User-Agent": agente, "Accept": "text/html,application/pdf,*/*"})
            try:
                with urllib.request.urlopen(richiesta, timeout=10) as risposta:
                    return risposta.status
            except urllib.error.HTTPError as errore:
                ultimo = errore.code
                # Il HEAD non e' affidabile: account.microsoft.com risponde 404 al HEAD e 200
                # al GET (che poi porta al login). Ogni errore del HEAD si riprova col GET,
                # cosi' un 404 vero e' quello del GET.
                if metodo == "HEAD":
                    continue
                return errore.code
            except Exception as errore:
                ultimo = "errore: " + type(errore).__name__
        if tentativo < tentativi:
            time.sleep(attesa)
    return ultimo


def prova(indirizzo):
    """Lo stato HTTP: prima da robot, poi, se non basta, da browser vero.

    account.microsoft.com chiude la connessione ai robot e risponde a un browser: senza il
    secondo tentativo il link finiva tra gli esclusi e un suo 404 vero restava invisibile.
    Il risultato del browser vince quando arriva; altrimenti resta quello del primo tentativo.
    """
    stato = sonda(indirizzo, UA)
    if isinstance(stato, int) and stato < 400:
        return stato
    stato_browser = sonda(indirizzo, UA_BROWSER)
    if isinstance(stato_browser, int):
        return stato_browser
    return stato


def elenco_breve(voci, singolare, plurale, massimo=3):
    """Le prime voci e, se sono di piu', quante ne restano: un elenco tagliato lo deve dire."""
    voci = sorted(set(voci))
    if len(voci) <= massimo:
        return ", ".join(voci)
    resto = len(voci) - massimo
    return "%s … e %s %s" % (", ".join(voci[:massimo]), "un'altra" if resto == 1 else "altre %d" % resto,
                             singolare if resto == 1 else plurale)


def controlla(radice=None):
    """Restituisce (da_fare, info): i link morti e quello che c'e' da sapere."""
    radice = radice or RADICE
    indirizzi = link_esterni(radice)
    da_fare, info = [], []
    esclusi_visti, sconosciuti = {}, {}
    for indirizzo in sorted(indirizzi):
        dove = indirizzi[indirizzo]
        elenco = elenco_breve(dove, "pagina", "pagine")
        host = dominio(indirizzo)
        if host in ESCLUSI:
            pagine_host, indirizzi_host = esclusi_visti.setdefault(host, (set(), set()))
            pagine_host.update(dove)
            indirizzi_host.add(indirizzo)
            continue
        stato = prova(indirizzo)
        nome = "Link esterno"
        if isinstance(stato, int) and stato < 400:
            continue
        if isinstance(stato, int) and stato in BLOCCA:
            sconosciuti.setdefault(host, set()).update(dove)
            info.append("%s non verificabile (%s) in %s: il sito blocca i controlli automatici. "
                        "Se lo avete cambiato, apritelo a mano: %s" % (nome, stato, elenco, indirizzo))
        else:
            da_fare.append("%s in %s: non risponde (%s). Va sostituito o tolto: %s"
                           % (nome, elenco, stato, indirizzo))
    for host, (dove, indirizzi_host) in sorted(esclusi_visti.items()):
        info.append("Link esterno non controllato in %s: %s. Apritelo a mano quando cambiate quel link: %s"
                    % (elenco_breve(dove, "pagina", "pagine"), ESCLUSI[host],
                       elenco_breve(indirizzi_host, "indirizzo", "indirizzi")))
    for host, dove in sorted(sconosciuti.items()):
        info.append("Il sito %s non si lascia controllare in automatico: i link che portano lì (%s) "
                    "vanno aperti a mano." % (host, elenco_breve(dove, "pagina", "pagine")))
    quante_pagine = len({p for v in indirizzi.values() for p in v})
    quanti_esclusi = len(esclusi_visti)
    info.insert(0, "Link esterni controllati: %d distinti, in %d %s; %d %s esclus%s dal controllo automatico."
                % (len(indirizzi), quante_pagine,
                   "pagina" if quante_pagine == 1 else "pagine",
                   quanti_esclusi, "sito" if quanti_esclusi == 1 else "siti",
                   "o" if quanti_esclusi == 1 else "i"))
    return da_fare, info


def main():
    da_fare, info = controlla(sys.argv[1] if len(sys.argv) > 1 else None)
    for riga in info:
        print("·", riga)
    for riga in da_fare:
        print("DA FARE:", riga)
    print("Tutto a posto." if not da_fare else "Link da sistemare: %d." % len(da_fare))
    return 1 if da_fare else 0


if __name__ == "__main__":
    sys.exit(main())
