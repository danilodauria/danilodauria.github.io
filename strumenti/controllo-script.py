"""Controllo degli script di strumenti/: sintassi e funzioni che gli altri script chiamano davvero.
Uso: python3 strumenti/controllo-script.py [CARTELLA_REPO]   · Lo esegue GitHub Actions (script.yml) a ogni push.
Non esegue gli script: li legge e li compila, così dura un secondo e non tocca il sito.
Autore: Danilo D'Auria · MIT."""
import ast, os, re, sys

QUI = os.path.dirname(os.path.abspath(__file__))
REPO = sys.argv[1] if len(sys.argv) > 1 else os.path.dirname(QUI)

# Le funzioni e le costanti che **altri script chiamano davvero**: se cambiano nome o spariscono,
# il controllo settimanale e i robot si rompono in silenzio (o peggio, scrivono cose sbagliate),
# quindi il nome sbagliato si scopre qui invece che la settimana dopo.
CHIAVI = [
    ("strumenti/controlla-pagine.py", ("controlla", "controlla_pubblicato", "scarica", "esempi", "SITO")),
    ("strumenti/controllo-settimanale.py", ("controllo_del_sito",)),
    ("strumenti/link-esterni.py", ("controlla", "prova", "ESCLUSI")),
    ("strumenti/proposte.py", ("leggi", "controlla")),
    ("strumenti/numeri-readme.py", ("main",)),
    ("strumenti/sicurezza.py", ("main",)),
]
RIFERIMENTO = re.compile(r"\bpython3?\s+(strumenti/[A-Za-z0-9_./-]+\.py)")


def relativo(percorso):
    return os.path.relpath(percorso, REPO).replace(os.sep, "/")


def script():
    """Tutti i .py dentro strumenti/, anche nelle sottocartelle (guide, pdf, social, seo…)."""
    trovati = []
    for cartella, sottocartelle, file in os.walk(os.path.join(REPO, "strumenti")):
        sottocartelle[:] = [c for c in sottocartelle if c != "__pycache__"]
        for nome in file:
            if nome.endswith(".py"):
                trovati.append(os.path.join(cartella, nome))
    return sorted(trovati)


def nomi_definiti(albero):
    """I nomi che uno script mette a disposizione degli altri: funzioni, classi e costanti."""
    fuori = set()
    for nodo in albero.body:
        if isinstance(nodo, (ast.FunctionDef, ast.AsyncFunctionDef, ast.ClassDef)):
            fuori.add(nodo.name)
        elif isinstance(nodo, ast.Assign):
            for bersaglio in nodo.targets:
                if isinstance(bersaglio, ast.Name):
                    fuori.add(bersaglio.id)
    return fuori


def main():
    file = script()
    alberi, errori = {}, []
    for percorso in file:
        rel = relativo(percorso)
        try:
            albero = ast.parse(open(percorso, encoding="utf-8").read(), filename=rel)
        except SyntaxError as errore:
            riga = errore.lineno or "?"
            errori.append("%s: errore di sintassi alla riga %s (%s)." % (rel, riga, errore.msg))
            continue
        except OSError as errore:
            errori.append("%s: non si riesce a leggere (%s)." % (rel, errore))
            continue
        alberi[rel] = albero

    chiavi = 0
    for rel, attesi in CHIAVI:
        chiavi += len(attesi)
        if rel not in alberi:
            if os.path.exists(os.path.join(REPO, rel)):
                continue                      # esiste ma non si compila: già segnalato sopra
            errori.append("%s: non c'e' piu', ma altri script lo caricano." % rel)
            continue
        presenti = nomi_definiti(alberi[rel])
        for nome in attesi:
            if nome not in presenti:
                errori.append("%s: manca «%s», che altri script chiamano." % (rel, nome))

    cartella_robot = os.path.join(REPO, ".github", "workflows")
    robot, citati = 0, set()
    if os.path.isdir(cartella_robot):
        for nome in sorted(os.listdir(cartella_robot)):
            if not nome.endswith((".yml", ".yaml")):
                continue
            robot += 1
            testo = open(os.path.join(cartella_robot, nome), encoding="utf-8").read()
            for rel in RIFERIMENTO.findall(testo):
                citati.add(rel)
                if not os.path.isfile(os.path.join(REPO, rel)):
                    errori.append(".github/workflows/%s: lancia %s, che non esiste." % (nome, rel))

    print("Controllo degli script di strumenti/")
    print("  Script letti: %d." % len(file))
    print("  Funzioni e costanti chiave controllate: %d in %d script." % (chiavi, len(CHIAVI)))
    print("  Script lanciati dai %d robot: %d, tutti presenti sulla carta." % (robot, len(citati)))
    if errori:
        print("")
        for voce in errori:
            print("  - " + voce)
        print("")
        print("Da sistemare: %d %s. Il controllo esce rosso."
              % (len(errori), "cosa" if len(errori) == 1 else "cose"))
        sys.exit(1)
    print("")
    print("Tutto a posto.")


if __name__ == "__main__":
    main()
