#!/usr/bin/env python3
"""La fotografia di una scheda del sito, uguale sui due computer.

Apre la pagina indicata con Chrome o Edge in modalità invisibile (1280x800), aspetta
che si disegni, controlla che non sia vuota e salva in `immagini/` i tre formati che
usa il sito: jpg, webp e avif, ridotti a 960x600. Poi basta fare commit e push.

Uso:
    py -3 officina/scatta.py portatile https://danilodauria.github.io/portatile/
    py -3 officina/scatta.py artigianato-digitale https://... --attesa 8
    py -3 officina/scatta.py portatile http://127.0.0.1:8123/ --pagina locale

Serve Pillow: lo installa `officina/prepara-pc.ps1` dentro officina/.strumenti,
senza toccare il Python di sistema.
Autore: Danilo D'Auria - licenza MIT.
"""
import os
import shutil
import subprocess
import sys
import tempfile
import time

QUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(QUI)
sys.path.insert(0, os.path.join(QUI, ".strumenti", "python"))

ARGOMENTI = [a for a in sys.argv[1:] if not a.startswith("--")]
ATTESA = 5.0
USCITA = os.path.join(REPO, "immagini")
for indice, argomento in enumerate(sys.argv):
    if argomento == "--attesa" and indice + 1 < len(sys.argv):
        ATTESA = float(sys.argv[indice + 1])
    elif argomento == "--uscita" and indice + 1 < len(sys.argv):
        USCITA = os.path.abspath(sys.argv[indice + 1])


def errore(testo):
    print("STOP: " + testo)
    return 1


def browser():
    candidati = []
    for variabile in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA"):
        base = os.environ.get(variabile)
        if not base:
            continue
        candidati.append(os.path.join(base, "Google", "Chrome", "Application", "chrome.exe"))
        candidati.append(os.path.join(base, "Microsoft", "Edge", "Application", "msedge.exe"))
    for percorso in candidati:
        if os.path.isfile(percorso):
            return percorso
    for nome in ("chrome", "msedge"):
        trovato = shutil.which(nome)
        if trovato:
            return trovato
    return ""


def scatta(url, png):
    """Chrome resta aperto dopo lo scatto: si aspetta il file e poi si chiude."""
    profilo = tempfile.mkdtemp(prefix="portatile-scatto-")
    comando = [browser(), "--headless=new", "--disable-gpu", "--hide-scrollbars",
               "--no-first-run", "--no-default-browser-check",
               "--user-data-dir=" + profilo,
               "--window-size=1280,800",
               "--virtual-time-budget=%d" % int(ATTESA * 1000),
               "--screenshot=" + png, url]
    processo = subprocess.Popen(comando, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    scadenza = time.time() + ATTESA + 25
    while time.time() < scadenza:
        if os.path.isfile(png) and os.path.getsize(png) > 5000:
            time.sleep(0.4)                      # il file è finito di scriversi
            break
        if processo.poll() is not None and os.path.isfile(png):
            break
        time.sleep(0.5)
    try:
        processo.terminate()
        processo.wait(timeout=8)
    except Exception:
        processo.kill()
    shutil.rmtree(profilo, ignore_errors=True)
    return os.path.isfile(png) and os.path.getsize(png) > 5000


def principale():
    if len(ARGOMENTI) < 2:
        print(__doc__)
        return 1
    nome, url = ARGOMENTI[0], ARGOMENTI[1]
    if not nome.replace("-", "").isalnum():
        return errore("il nome deve usare solo lettere, numeri e trattini: %s" % nome)
    if not browser():
        return errore("Chrome o Edge non trovati. Installane uno, oppure apri il sito a mano e salva uno scatto.")
    try:
        from PIL import Image
    except ImportError:
        return errore("manca Pillow: lancia  powershell -ExecutionPolicy Bypass -File officina\\prepara-pc.ps1")

    os.makedirs(USCITA, exist_ok=True)
    png = os.path.join(tempfile.gettempdir(), "scatto-%s.png" % nome)
    if os.path.isfile(png):
        os.remove(png)
    print("Fotografo %s" % url)
    if not scatta(url, png):
        return errore("lo scatto non è riuscito (la pagina risponde? serve la rete?).")

    immagine = Image.open(png).convert("RGB").resize((960, 600), Image.LANCZOS)
    colori = immagine.resize((48, 30)).getcolors(48 * 30)
    if len(colori or []) < 40:
        return errore("la pagina sembra vuota o di errore: la fotografia non è stata salvata.")

    jpg = os.path.join(USCITA, nome + ".jpg")
    immagine.save(jpg, "JPEG", quality=78, optimize=True, progressive=True)
    immagine.save(os.path.join(USCITA, nome + ".webp"), "WEBP", quality=80, method=6)
    avif = "-"
    try:
        immagine.save(os.path.join(USCITA, nome + ".avif"), "AVIF", quality=62)
        avif = "sì"
    except Exception:
        avif = "no (Pillow senza supporto AVIF: restano jpg e webp)"
    os.remove(png)

    print("")
    print("Salvate in immagini/:")
    print("  %s.jpg   %.0f KB" % (nome, os.path.getsize(jpg) / 1024))
    print("  %s.webp  %.0f KB" % (nome, os.path.getsize(os.path.join(USCITA, nome + ".webp")) / 1024))
    print("  %s.avif  %s" % (nome, avif))
    print("")
    print("Adesso: git add immagini/%s.* ; git commit -m \"Nuova fotografia di %s\" ; git push" % (nome, nome))
    return 0


if __name__ == "__main__":
    sys.exit(principale())
