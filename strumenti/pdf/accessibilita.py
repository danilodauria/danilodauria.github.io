"""Controllo dei requisiti PDF/UA di base su tutti i PDF del sito.

Non è la certificazione PDF/UA (per quella serve un verificatore come veraPDF): controlla
le cose che possiamo garantire e correggere qui: etichetta della struttura, lingua, titolo,
autore, titolo visibile nella barra, versione PDF 1.7, font incorporati, testo alternativo
delle figure e segnalibri. Scrive pdf/accessibilita-pdf.json e esce rosso se qualcosa manca.
Uso: python3 strumenti/pdf/accessibilita.py   · Lo esegue GitHub Actions (pdf.yml).
Autore: Danilo D'Auria · licenza MIT.
"""
import glob
import json
import os
import re
import sys

from pypdf import PdfReader
from pypdf.generic import ArrayObject, DictionaryObject, IndirectObject

REPO = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
CARTELLA = os.path.join(REPO, "pdf")
RAPPORTO = os.path.join(CARTELLA, "accessibilita-pdf.json")
CRITERI = [
    "PDF 1.7 o successivo",
    "struttura etichettata (StructTreeRoot e MarkInfo /Marked)",
    "lingua dichiarata (/Lang)",
    "titolo e autore nei metadati",
    "titolo mostrato nella barra (/ViewerPreferences /DisplayDocTitle)",
    "font incorporati",
    "figure, moduli e formule con testo alternativo (/Alt)",
    "testo estraibile (non solo immagini)",
    "segnalibri (outline)",
]


def _oggetto(o):
    return o.get_object() if isinstance(o, (IndirectObject,)) else o


def _font_incorporati(lettore):
    """Controlla i font di ogni pagina. I Type3 sono disegnati dal PDF stesso: vanno bene."""
    totale = set()
    mancanti = set()
    for pagina in lettore.pages:
        risorse = _oggetto(pagina.get("/Resources"))
        if not isinstance(risorse, DictionaryObject):
            continue
        font = _oggetto(risorse.get("/Font"))
        if not isinstance(font, DictionaryObject):
            continue
        for _, voce in font.items():
            f = _oggetto(voce)
            if not isinstance(f, DictionaryObject):
                continue
            tipo = str(f.get("/Subtype", ""))
            nome = str(f.get("/BaseFont", "?"))
            if tipo == "/Type3":
                totale.add(nome if nome != "None" else "(Type3)")
                continue
            descrittore = _oggetto(f.get("/FontDescriptor"))
            if not isinstance(descrittore, DictionaryObject):
                figli = _oggetto(f.get("/DescendantFonts"))
                if isinstance(figli, ArrayObject) and len(figli):
                    descrittore = _oggetto(_oggetto(figli[0]).get("/FontDescriptor"))
            if not isinstance(descrittore, DictionaryObject):
                totale.add(nome)
                mancanti.add(nome)
                continue
            totale.add(nome)
            if not any(k in descrittore for k in ("/FontFile", "/FontFile2", "/FontFile3")):
                mancanti.add(nome)
    return len(totale), sorted(mancanti)


def _figure(radice):
    """Conta le figure e quelle senza testo alternativo nell'albero della struttura."""
    if "/StructTreeRoot" not in radice:
        return 0, []
    visto = set()
    figure = []
    senza_alt = []

    def cammina(o):
        if isinstance(o, IndirectObject):
            if o.idnum in visto:
                return
            visto.add(o.idnum)
            o = o.get_object()
        if isinstance(o, ArrayObject):
            for x in o:
                cammina(x)
            return
        if not isinstance(o, DictionaryObject):
            return
        tipo = str(o.get("/S", ""))
        if tipo in ("/Figure", "/Formula", "/Form"):
            alt = o.get("/Alt")
            etichetta = str(alt).strip() if alt is not None else ""
            figure.append(tipo)
            if not etichetta:
                senza_alt.append(tipo)
        if "/K" in o:
            cammina(o.raw_get("/K"))

    radice_struct = _oggetto(radice["/StructTreeRoot"])
    if isinstance(radice_struct, DictionaryObject) and "/K" in radice_struct:
        cammina(radice_struct.raw_get("/K"))
    return len(figure), senza_alt


def controlla(percorso):
    relativo = os.path.relpath(percorso, REPO).replace(os.sep, "/")
    problemi = []
    dati = {"pagine": 0, "lingua": None, "titolo": None, "etichettato": False,
            "figure": 0, "senza_alt": 0, "font": 0, "segnalibri": 0}
    try:
        lettore = PdfReader(percorso)
        radice = lettore.trailer["/Root"]
        info = lettore.metadata or {}
        dati["pagine"] = len(lettore.pages)
        versione = re.search(r"(\d+)\.(\d+)", str(lettore.pdf_header))
        if not versione or (int(versione.group(1)), int(versione.group(2))) < (1, 7):
            problemi.append("versione %s, serve 1.7 o successiva" % lettore.pdf_header)
        struttura = "/StructTreeRoot" in radice
        mark = _oggetto(radice.get("/MarkInfo"))
        marcato = isinstance(mark, DictionaryObject) and bool(mark.get("/Marked"))
        dati["etichettato"] = struttura and marcato
        if not struttura:
            problemi.append("manca StructTreeRoot: PDF non etichettato")
        elif not marcato:
            problemi.append("MarkInfo /Marked non è vero")
        lingua = radice.get("/Lang")
        dati["lingua"] = str(lingua) if lingua else None
        if not lingua or not re.match(r"^[a-zA-Z]{2,3}(-[a-zA-Z0-9]{2,8})*$", str(lingua)):
            problemi.append("lingua mancante o non valida")
        titolo = info.get("/Title")
        dati["titolo"] = str(titolo).strip() if titolo else None
        if not dati["titolo"]:
            problemi.append("titolo mancante")
        autore = str(info.get("/Author") or "").strip()
        if "Danilo D'Auria" not in autore:
            problemi.append("autore mancante o diverso da Danilo D'Auria")
        vp = _oggetto(radice.get("/ViewerPreferences"))
        if not isinstance(vp, DictionaryObject) or not bool(vp.get("/DisplayDocTitle")):
            problemi.append("manca ViewerPreferences /DisplayDocTitle")
        font_totali, font_mancanti = _font_incorporati(lettore)
        dati["font"] = font_totali
        if font_mancanti:
            problemi.append("font non incorporati: " + ", ".join(font_mancanti[:5]))
        figure, senza_alt = _figure(radice)
        dati["figure"] = figure
        dati["senza_alt"] = len(senza_alt)
        if senza_alt:
            problemi.append("%d figure senza testo alternativo" % len(senza_alt))
        segnalibri = len(lettore.outline) if lettore.outline else 0
        dati["segnalibri"] = segnalibri
        if not segnalibri:
            problemi.append("nessun segnalibro (outline)")
        testo = " ".join(" ".join((p.extract_text() or "").split()) for p in lettore.pages)
        if len(testo) < 20:
            problemi.append("testo non estraibile (documento fatto di sole immagini?)")
    except Exception as e:
        problemi.append("PDF illeggibile: %s" % e)
    dati["problemi"] = problemi
    dati["esito"] = "a posto" if not problemi else "da correggere"
    return relativo, dati


def main():
    files = sorted(set(glob.glob(os.path.join(CARTELLA, "*.pdf")) +
                       glob.glob(os.path.join(CARTELLA, "guide", "**", "*.pdf"), recursive=True)))
    documenti = {}
    errori = 0
    for percorso in files:
        relativo, dati = controlla(percorso)
        documenti[relativo] = dati
        if dati["problemi"]:
            errori += 1
            print("DA CORREGGERE", relativo, "·", "; ".join(dati["problemi"]))
        else:
            print("a posto", relativo, "· %d pagine, lingua %s, %d figure, %d segnalibri" %
                  (dati["pagine"], dati["lingua"], dati["figure"], dati["segnalibri"]))
    rapporto = {
        "pdf": len(files),
        "a_posto": len(files) - errori,
        "esito": "a posto" if not errori else "da correggere",
        "criteri": CRITERI,
        "documenti": documenti,
    }
    testo = json.dumps(rapporto, ensure_ascii=False, indent=1, sort_keys=True) + "\n"
    if not os.path.exists(RAPPORTO) or open(RAPPORTO, encoding="utf-8").read() != testo:
        open(RAPPORTO, "w", encoding="utf-8", newline="\n").write(testo)
    print("PDF controllati: %d, a posto: %d, da correggere: %d" %
          (rapporto["pdf"], rapporto["a_posto"], errori))
    return 1 if errori else 0


if __name__ == "__main__":
    sys.exit(main())
