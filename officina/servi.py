#!/usr/bin/env python3
"""Server locale del sito, uguale su Windows 10 e Windows 11.

Serve la cartella del sito su 127.0.0.1 (solo questo computer) comprimendo i testi
come fa GitHub Pages, così quello che si vede in locale è quello che si vedrà online.
Nessuna cache: si ricarica sempre il file appena salvato.

Uso:  py -3 officina/servi.py . 8123     (oppure doppio clic su avvia-sito.cmd)
Solo libreria standard. Autore: Danilo D'Auria - licenza MIT.
"""
import gzip
import http.server
import os
import sys
import threading
import webbrowser

CARTELLA = os.path.abspath(sys.argv[1] if len(sys.argv) > 1 else ".")
PORTA = int(sys.argv[2]) if len(sys.argv) > 2 else 8123
INDIRIZZO = "127.0.0.1"
TIPI = {
    ".html": "text/html; charset=utf-8",
    ".css": "text/css; charset=utf-8",
    ".js": "text/javascript; charset=utf-8",
    ".json": "application/json",
    ".svg": "image/svg+xml",
    ".xml": "application/xml",
    ".webmanifest": "application/manifest+json",
}


class Mano(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k):
        super().__init__(*a, directory=CARTELLA, **k)

    def do_GET(self):
        percorso = self.translate_path(self.path)
        if os.path.isdir(percorso):
            percorso = os.path.join(percorso, "index.html")
        estensione = os.path.splitext(percorso)[1].lower()
        if (estensione in TIPI and os.path.isfile(percorso)
                and "gzip" in self.headers.get("Accept-Encoding", "")):
            with open(percorso, "rb") as file:
                corpo = gzip.compress(file.read(), 6)
            self.send_response(200)
            self.send_header("Content-Type", TIPI[estensione])
            self.send_header("Content-Encoding", "gzip")
            self.send_header("Content-Length", str(len(corpo)))
            self.send_header("Cache-Control", "no-cache")
            self.end_headers()
            self.wfile.write(corpo)
            return
        super().do_GET()

    def end_headers(self):
        self.send_header("Access-Control-Allow-Origin", "*")
        super().end_headers()

    def log_message(self, *a):
        pass


def main():
    if not os.path.isfile(os.path.join(CARTELLA, "index.html")):
        print("Non trovo index.html in %s" % CARTELLA)
        print("Lancia questo comando dalla cartella del sito, oppure passa il percorso.")
        return 1
    indirizzo = "http://%s:%d/" % (INDIRIZZO, PORTA)
    try:
        server = http.server.ThreadingHTTPServer((INDIRIZZO, PORTA), Mano)
    except OSError:
        print("La porta %d è occupata: prova 8124." % PORTA)
        return 1
    print("Sito in funzione: %s" % indirizzo)
    print("  Cartella: %s" % CARTELLA)
    print("  Solo su questo computer. Per chiudere: Ctrl+C.")
    threading.Thread(target=lambda: (webbrowser.open(indirizzo)), daemon=True).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nChiuso.")
    finally:
        server.server_close()
    return 0


if __name__ == "__main__":
    sys.exit(main())
