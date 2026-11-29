"""I dati comuni delle guide: indirizzo del sito, lingue, date, percorsi delle pagine e delle anteprime.

Li leggono `crea-guide.py` (che scrive le pagine, i loro meta e i dati strutturati) e
`strumenti/social/anteprime.py` (che disegna le carte da condividere). Tenendoli qui, il titolo
di una guida, la sua descrizione e il nome della sua immagine vengono da una riga sola di codice:
un'anteprima non può più raccontare una cosa diversa dalla pagina che accompagna.

Autore: Danilo D'Auria - licenza MIT.
"""
import importlib.util
import os

QUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(QUI))
SITO = "https://danilodauria.github.io/"

# Le sei lingue, nell'ordine in cui compaiono nel selettore delle pagine (l'etichetta è il codice in maiuscolo).
CODICI = ["it", "en", "fr", "es", "de", "ro"]
LOCALE = {"it": "it_IT", "en": "en_US", "fr": "fr_FR", "es": "es_ES", "de": "de_DE", "ro": "ro_RO"}

# La data in cui ogni guida è nata, presa dalla storia del repository: serve ad Article.
DATE = {"backup": "2026-11-05", "truffe": "2026-11-05", "vendere-donare": "2026-11-05",
        "password": "2026-11-05", "pc-veloce": "2026-11-05", "spid-cie-io-pec": "2026-11-28"}


def percorso(lingua, gid):
    """Dove sta la pagina di una guida dentro il sito."""
    return ("guide/%s.html" % gid) if lingua == "it" else ("guide/%s/%s.html" % (lingua, gid))


def anteprima(lingua, gid):
    """L'immagine che i social mostrano quando si condivide questa pagina."""
    return SITO + "anteprime/%s-%s.jpg" % (gid, lingua)


def carica(lingua):
    """I testi di una lingua: (interfaccia, guide).

    L'italiano sta in crea-guide.py, le traduzioni in guide_<lingua>.py. Importare crea-guide.py
    non scrive niente: la scrittura delle pagine parte solo dal suo `crea()`.
    """
    nome = "crea-guide" if lingua == "it" else "guide_" + lingua
    spec = importlib.util.spec_from_file_location(nome.replace("-", "_"), os.path.join(QUI, nome + ".py"))
    modulo = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(modulo)
    return modulo.UI, modulo.GUIDE
