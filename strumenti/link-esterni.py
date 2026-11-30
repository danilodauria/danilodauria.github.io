#!/usr/bin/env python3
"""Controllo dei link esterni citati nelle pagine del sito, guide comprese.

Un link esterno che muore non si vede a occhio: la pagina resta uguale, ma chi la legge
trova un vicolo cieco. Qui ogni indirizzo viene contattato una volta, con l'intestazione
di un visitatore normale; quello che non risponde finisce nel resoconto del controllo
settimanale, che apre (o aggiorna) l'avviso nella scheda Issues.

Nelle guide un indirizzo e' spesso scritto nel testo, senza collegamento («denunciate alla
Polizia Postale, anche online su commissariatodips.it»): e' un link lo stesso, perche' chi
legge lo ricopia a mano, quindi si controlla anche quello. Gli altri indirizzi scritti nel
testo non si guardano: fuori dalle guide una parola che somiglia a un dominio non e' un link.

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
    "account.microsoft.com": "Microsoft risponde solo ai browser: alle richieste automatiche "
                             "la connessione si chiude senza risposta",
}
# Stati che vogliono dire «non mi faccio guardare», non «sono morto».
BLOCCA = (401, 403, 405, 429, 503)
SCHEMI = ("#", "//", "mailto:", "tel:", "sms:", "data:", "javascript:", "blob:")
# Gli indirizzi scritti nel testo delle guide si cercano solo li'.
GUIDE = "guide/"
# Un dominio con un'estensione vera, con il percorso se c'e'. Prima e dopo non ci devono
# essere altre lettere, punti o la chiocciola: cosi' non si prende «danilodauria.site» dentro
# un indirizzo email, ne' «gov.it» quando nel testo c'e' scritto «.gov.it».
CITATO = re.compile(r"(?<![\w@.-])((?:[a-z0-9](?:[a-z0-9-]*[a-z0-9])?\.)+[a-z]{2,}(?:/[^\s<>\"'«»]*)?)(?![a-z0-9@])", re.I)
# Gli indirizzi email non sono link del sito, e il loro dominio non va controllato:
# si tolgono prima di cercare gli indirizzi scritti nel testo.
EMAIL = re.compile(r"[\w.+-]+@[\w.-]+\.\w+")
# Quello che somiglia a un dominio ma non e' un link: i vocabolari dei dati strutturati e i
# nomi usati negli esempi.
NON_LINK = {"schema.org", "www.w3.org", "w3.org", "example.com", "esempio.it"}


def pagine(radice):
    for cartella, sottocartelle, nomi in os.walk(radice):
        sottocartelle[:] = [s for s in sottocartelle if s not in SALTA]
        for nome in sorted(nomi):
            if nome.lower().endswith(".html"):
                yield os.path.join(cartella, nome)


def testo_visibile(pagina):
    """Quello che si legge nella pagina: via i tag, gli script, gli stili e le email."""
    testo = re.sub(r"(?is)<(script|style)\b.*?</\1>", " ", pagina)
    testo = html.unescape(re.sub(r"(?s)<[^>]+>", " ", testo))
    return EMAIL.sub(" ", testo)


def link_esterni(radice):
    """Gli indirizzi esterni distinti con le pagine che li citano, e quali sono solo nel testo.

    Restituisce (indirizzi, citati): in `citati` stanno gli indirizzi che nelle guide sono
    scritti nel testo senza essere collegamenti, cosi' il resoconto puo' dirlo.
    """
    trovati, testuali = {}, {}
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
        if corto.startswith(GUIDE):
            for voce in CITATO.finditer(testo_visibile(testo)):
                indirizzo = "https://" + voce.group(1).rstrip(".,;:")
                parti = urllib.parse.urlsplit(indirizzo)
                if parti.netloc.lower() in NON_LINK or parti.netloc.lower() == PROPRIO:
                    continue
                pulito = urllib.parse.urlunsplit((parti.scheme, parti.netloc.lower(), parti.path, parti.query, ""))
                testuali.setdefault(pulito, []).append(corto)
    citati = {indirizzo for indirizzo in testuali if indirizzo not in trovati}
    for indirizzo in citati:
        trovati[indirizzo] = testuali[indirizzo]
    return trovati, citati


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
    indirizzi, citati = link_esterni(radice)
    da_fare, info = [], []
    esclusi_visti, sconosciuti = {}, {}
    for indirizzo in sorted(indirizzi):
        dove = indirizzi[indirizzo]
        elenco = ", ".join(sorted(set(dove))[:3]) + ("…" if len(set(dove)) > 3 else "")
        host = dominio(indirizzo)
        if host in ESCLUSI:
            esclusi_visti.setdefault(host, set()).update(dove)
            continue
        stato = prova(indirizzo)
        # Un indirizzo scritto nel testo e' un link lo stesso: il resoconto lo dice, cosi'
        # si sa dove andare a correggerlo.
        nome = "Indirizzo citato" if indirizzo in citati else "Link esterno"
        if isinstance(stato, int) and stato < 400:
            continue
        if isinstance(stato, int) and stato in BLOCCA:
            sconosciuti.setdefault(host, set()).update(dove)
            info.append("%s non verificabile (%s) in %s: il sito blocca i controlli automatici. "
                        "Se lo avete cambiato, apritelo a mano: %s" % (nome, stato, elenco, indirizzo))
        else:
            da_fare.append("%s in %s: non risponde (%s). Va sostituito o tolto: %s"
                           % (nome, elenco, stato, indirizzo))
    for host, dove in sorted(esclusi_visti.items()):
        info.append("Link esterno non controllato in %s: %s. Apritelo a mano quando cambiate quel link."
                    % (", ".join(sorted(dove)[:3]), ESCLUSI[host]))
    for host, dove in sorted(sconosciuti.items()):
        info.append("Il sito %s non si lascia controllare in automatico: i link che portano lì (%s) "
                    "vanno aperti a mano." % (host, ", ".join(sorted(dove)[:3])))
    quante_pagine = len({p for v in indirizzi.values() for p in v})
    quanti_esclusi = len(esclusi_visti)
    solo_testo = ""
    if citati:
        quanti_citati = len(citati)
        solo_testo = " (di cui %d %s %s solo nel testo delle guide)" % (
            quanti_citati, "indirizzo" if quanti_citati == 1 else "indirizzi",
            "scritto" if quanti_citati == 1 else "scritti")
    info.insert(0, "Link esterni controllati: %d distinti%s, in %d %s; %d %s esclus%s dal controllo automatico."
                % (len(indirizzi), solo_testo, quante_pagine,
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
