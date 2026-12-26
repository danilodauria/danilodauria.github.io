"""Requisiti di base PDF/UA per i PDF generati dal sito: titolo, autore, lingua, titolo nella barra.

Uso dalle altre parti: finisci(percorso, titolo, ...) riscrive il PDF con pypdf, senza toccare
l'albero della struttura etichettata, e lo porta alla versione 1.7.
Autore: Danilo D'Auria · licenza MIT.
"""
import os

from pypdf import PdfReader, PdfWriter
from pypdf.generic import BooleanObject, DictionaryObject, NameObject, TextStringObject

AUTORE = "Danilo D'Auria"


def finisci(percorso, titolo, argomento="", parole="", lingua=None, autore=AUTORE):
    """Aggiunge i dati mancanti e mette il titolo nella barra del lettore PDF."""
    lettore = PdfReader(percorso)
    scrittore = PdfWriter(clone_from=lettore)
    scrittore.pdf_header = "%PDF-1.7"
    meta = {"/Title": titolo, "/Author": autore}
    if argomento:
        meta["/Subject"] = argomento
    if parole:
        meta["/Keywords"] = parole
    scrittore.add_metadata(meta)
    radice = scrittore._root_object
    if lingua:
        radice[NameObject("/Lang")] = TextStringObject(lingua)
    elif "/Lang" not in radice:
        radice[NameObject("/Lang")] = TextStringObject("it-IT")
    vp = radice.get("/ViewerPreferences")
    if vp is None:
        vp = DictionaryObject()
        radice[NameObject("/ViewerPreferences")] = vp
    else:
        vp = vp.get_object()
    vp[NameObject("/DisplayDocTitle")] = BooleanObject(True)
    if "/StructTreeRoot" in radice:
        mi = radice.get("/MarkInfo")
        if mi is None:
            mi = DictionaryObject()
            radice[NameObject("/MarkInfo")] = mi
        else:
            mi = mi.get_object()
        mi[NameObject("/Marked")] = BooleanObject(True)
    temporaneo = percorso + ".tmp"
    with open(temporaneo, "wb") as fh:
        scrittore.write(fh)
    os.replace(temporaneo, percorso)
    return percorso
