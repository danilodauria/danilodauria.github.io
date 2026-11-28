#!/usr/bin/env python3
"""Controllo dei link esterni citati nelle pagine del sito, guide comprese.

Un link esterno che muore non si vede a occhio: la pagina resta uguale, ma chi la legge
trova un vicolo cieco. Qui ogni indirizzo viene contattato una volta, con l'intestazione
di un visitatore normale; quello che non risponde finisce nel resoconto del controllo
settimanale, che apre (o aggiorna) l'avviso nella scheda Issues.

Qualche sito rifiuta per principio le richieste automatiche: per quelli c'e' ESCLUSI, con
il motivo scritto accanto. Non e' un modo per ignorarli: sono pochi, si aprono a mano
quando si cambia il link, e il resoconto dice ogni settimana quali restano fuori.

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
PROPRIO = "danilodauria.github.io"
# Siti che rispondono alle richieste automatiche con un rifiuto, non con la pagina:
# il link puo' essere vivo lo stesso, quindi si controlla a mano. Il motivo sta nel resoconto.
ESCLUSI = {
    "www.amazon.it": "Amazon risponde 503 alle richieste automatiche",
}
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
    """Gli indirizzi esterni distinti, ognuno con le pagine che lo citano."""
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


def prova(indirizzo, tentativi=2, attesa=8):
    """Lo stato HTTP, con un secondo tentativo se la rete singhiozza."""
    ultimo = "nessuna risposta"
    for tentativo in range(1, tentativi + 1):
        for metodo in ("HEAD", "GET"):
            richiesta = urllib.request.Request(
                indirizzo, method=metodo,
                headers={"User-Agent": UA, "Accept": "text/html,application/pdf,*/*"})
            try:
                with urllib.request.urlopen(richiesta, timeout=10) as risposta:
                    return risposta.status
            except urllib.error.HTTPError as errore:
                ultimo = errore.code
                # Tanti siti non rispondono al HEAD: si riprova con il GET, senza allarmarsi.
                if metodo == "HEAD" and errore.code in (400, 403, 405, 501):
                    continue
                return errore.code
            except Exception as errore:
                ultimo = "errore: " + type(errore).__name__
        if tentativo < tentativi:
            time.sleep(attesa)
    return ultimo


def controlla(radice=None):
    """Restituisce (da_fare, info): i link morti e quello che c'e' da sapere."""
    radice = radice or RADICE
    indirizzi = link_esterni(radice)
    da_fare, info = [], []
    esclusi_visti, sconosciuti = {}, {}
    controllati = 0
    for indirizzo in sorted(indirizzi):
        dove = indirizzi[indirizzo]
        elenco = ", ".join(sorted(set(dove))[:3]) + ("…" if len(set(dove)) > 3 else "")
        host = dominio(indirizzo)
        if host in ESCLUSI:
            esclusi_visti.setdefault(host, set()).update(dove)
            continue
        controllati += 1
        stato = prova(indirizzo)
        if isinstance(stato, int) and stato < 400:
            continue
        if isinstance(stato, int) and stato in BLOCCA:
            sconosciuti.setdefault(host, set()).update(dove)
            info.append("Link esterno non verificabile (%s) in %s: il sito blocca i controlli automatici. "
                        "Se lo avete cambiato, apritelo a mano: %s" % (stato, elenco, indirizzo))
        else:
            da_fare.append("Link esterno in %s: non risponde (%s). Va sostituito o tolto: %s"
                           % (elenco, stato, indirizzo))
    for host, dove in sorted(esclusi_visti.items()):
        info.append("Link esterno non controllato in %s: %s. Apritelo a mano quando cambiate quel link."
                    % (", ".join(sorted(dove)[:3]), ESCLUSI[host]))
    for host, dove in sorted(sconosciuti.items()):
        info.append("Il sito %s non si lascia controllare in automatico: i link che portano lì (%s) "
                    "vanno aperti a mano." % (host, ", ".join(sorted(dove)[:3])))
    quante_pagine = len({p for v in indirizzi.values() for p in v})
    quanti_esclusi = len(esclusi_visti)
    info.insert(0, "Link esterni controllati: %d distinti, in %d %s; %d %s esclusi dal controllo automatico."
                % (len(indirizzi), quante_pagine, "pagina" if quante_pagine == 1 else "pagine",
                   quanti_esclusi, "sito" if quanti_esclusi == 1 else "siti"))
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
