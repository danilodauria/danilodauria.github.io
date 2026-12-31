"""Script temporaneo: aggiunge la scheda del Festival della Canzone e la sua vetrina."""
import io, json, os, re, subprocess, sys, tarfile, time, urllib.request

REPO = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PAGINA = os.path.join(REPO, "index.html")
NOME = "festival-della-canzone"
VERSIONE = "1.0.0"

CARD = '''      <article class="prog" id="p-festival" data-repo="festival-della-canzone">
        <div class="cima"><h3>Festival della Canzone</h3><span class="versione">v1.0.0</span></div>
        <figure class="scatto"><picture><source type="image/avif" srcset="vetrine/festival-della-canzone.avif"><source type="image/webp" srcset="vetrine/festival-della-canzone.webp"><img src="vetrine/festival-della-canzone.jpg" alt="Schermata del Festival della Canzone: il cantante sul palco illuminato con i comandi di riproduzione" width="960" height="600" loading="lazy"></picture></figure>
        <p class="ruolo">Il gioco del festival: scegli il cantante, il palco e la tua canzone. La giuria da casa vota con lo smartphone e la classifica si aggiorna in tempo reale.</p>
        <ul>
          <li><b>Cinque passi guidati</b>: cantante, palco, canzone, esibizione e giuria con codice QR e telecomando da telefono.</li>
          <li><b>Il cantante canta davvero</b>: la bocca si muove in sincronia con la tua canzone e il corpo segue il ritmo.</li>
          <li><b>Classifica, storico, media olimpica, proclamazione del vincitore</b> e guida completa in PDF. Funziona come app web offline, su Windows (.exe) e Linux (.deb).</li>
        </ul>
        <div class="piattaforme"><span>App web installabile</span><span>Windows .exe</span><span>Linux .deb</span><span>Offline</span></div>
        <div class="collegamenti"><a href="https://github.com/danilodauria/festival-della-canzone" target="_blank" rel="noopener">GitHub e download</a><a href="https://raw.githubusercontent.com/danilodauria/festival-della-canzone/main/public/guida.pdf" target="_blank" rel="noopener">Guida PDF</a></div>
      </article>

'''


def patch_testi():
    s = open(PAGINA, encoding="utf-8").read()
    if 'data-repo="festival-della-canzone"' in s:
        print("Scheda già presente.")
        return
    ancora = '      <article class="prog" id="p-fenice" data-repo="feniceos">'
    assert ancora in s, "ancora scheda FeniceOS non trovata"
    s = s.replace(ancora, CARD + ancora, 1)
    vecchio = "Nel portfolio trovate anche Musica Free e gli altri progetti, fuori dalla mappa."
    nuovo = "Nel portfolio trovate anche Musica Free, il Festival della Canzone e gli altri progetti, fuori dalla mappa."
    assert vecchio in s, "frase del portfolio non trovata"
    s = s.replace(vecchio, nuovo, 1)
    open(PAGINA, "w", encoding="utf-8").write(s)
    print("Scheda Festival aggiunta a index.html.")

    vet = os.path.join(REPO, "strumenti", "vetrine.py")
    v = open(vet, encoding="utf-8").read()
    if '"festival-della-canzone"' not in v:
        v = v.replace('    "nonni-teach": {"salta": True},\n',
                      '    "nonni-teach": {"salta": True},\n    "festival-della-canzone": {"salta": True},\n', 1)
        open(vet, "w", encoding="utf-8").write(v)
        print("Aggiunto a SCATTI con salta.")

    sj = os.path.join(REPO, "vetrine.json")
    stato = json.load(open(sj, encoding="utf-8"))
    if NOME not in stato:
        stato[NOME] = {"versione_foto": VERSIONE, "sezioni": sorted([
            "cantante", "palco", "canzone", "esibizione", "giuria con lo smartphone",
            "telecomando dei giurati", "prova giuria, timer, riapri, togli",
            "classifica, media olimpica, storico", "proclamazione del vincitore",
            "albo d'oro, salva/carica il festival, esporta",
            "schermo intero per tv o proiettore", "gioco offline e telefoni in wi-fi",
            "programma per windows e linux", "problemi comuni", "privacy e diritti",
        ])}
        json.dump(stato, open(sj, "w", encoding="utf-8"), ensure_ascii=False, indent=1, sort_keys=True)
        print("Aggiunto a vetrine.json.")


def scatta():
    from PIL import Image
    from playwright.sync_api import sync_playwright

    tmp = "/tmp/festival-src"
    os.makedirs(tmp, exist_ok=True)
    tgz = "/tmp/festival-src.tgz"
    urllib.request.urlretrieve(
        "https://codeload.github.com/danilodauria/festival-della-canzone/tar.gz/refs/heads/main", tgz)
    with tarfile.open(tgz, "r:gz") as tf:
        tf.extractall(tmp)
    src = os.path.join(tmp, os.listdir(tmp)[0])
    env = dict(os.environ, PORT="3108")
    srv = subprocess.Popen(["node", "server.mjs"], cwd=src, env=env,
                           stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    try:
        time.sleep(2.5)
        with sync_playwright() as p:
            br = p.chromium.launch(args=["--no-sandbox", "--autoplay-policy=no-user-gesture-required"])
            pg = br.new_page(viewport={"width": 1280, "height": 800}, locale="it-IT")
            base = "http://127.0.0.1:3108"
            pg.goto(base + "/?d=4", wait_until="load")
            pg.evaluate("try { localStorage.clear(); } catch (e) {}")
            pg.goto(base + "/?d=4", wait_until="load")
            time.sleep(1.2)

            def passo():
                return pg.evaluate("document.querySelector('.panel.active') ? document.querySelector('.panel.active').dataset.panel : ''")

            for _ in range(8):
                if passo() == "3":
                    break
                pg.click("#nextBtn"); time.sleep(0.4)
            pg.click("#demoBtn"); time.sleep(1.2)
            for _ in range(8):
                if passo() == "4":
                    break
                pg.click("#nextBtn"); time.sleep(0.4)
            time.sleep(0.8)
            pg.click("#playBtn"); time.sleep(2.4)
            png = pg.screenshot()
            br.close()
    finally:
        srv.terminate()
    im = Image.open(io.BytesIO(png)).convert("RGB").resize((960, 600), Image.LANCZOS)

    cartella = os.path.join(REPO, "vetrine")
    os.makedirs(cartella, exist_ok=True)

    def salva(est, formato, **opz):
        b = io.BytesIO()
        try:
            im.save(b, formato, **opz)
        except Exception as e:
            print("Formato %s non riuscito: %s" % (est, e))
            return False
        open(os.path.join(cartella, NOME + "." + est), "wb").write(b.getvalue())
        return True

    ok = salva("jpg", "JPEG", quality=74, optimize=True, progressive=True)
    salva("webp", "WEBP", quality=80, method=6)
    if not salva("avif", "AVIF", quality=62):
        try:
            import pillow_avif  # noqa: F401
            salva("avif", "AVIF", quality=62)
        except Exception as e:
            print("AVIF non disponibile:", e)
    print("Vetrina salvata:", ok, "jpg", os.path.getsize(os.path.join(cartella, NOME + ".jpg")) // 1024, "KB")


if __name__ == "__main__":
    patch_testi()
    if "--scatta" in sys.argv:
        scatta()
