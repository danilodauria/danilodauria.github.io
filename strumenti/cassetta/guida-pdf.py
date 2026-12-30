#!/usr/bin/env python3
"""Guida in PDF della cassetta degli attrezzi: pdf/Cassetta_attrezzi_tecnico.pdf.

Compone un documento A4 con i percorsi, la tabella degli script e i collegamenti utili
(letti dagli stessi dati della pagina) e lo stampa con Chromium/Playwright.
Uso: python strumenti/cassetta/guida-pdf.py http://127.0.0.1:8765/
Autore: Danilo D'Auria · testi CC BY-NC-SA 4.0 · codice MIT.
"""
import html
import os
import sys
import time

from playwright.sync_api import sync_playwright

QUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(QUI))
sys.path.insert(0, QUI)
sys.path.insert(0, os.path.join(REPO, "strumenti", "pdf"))
from costruisci import PERCORSI, SUITE, leggi_script  # noqa: E402
from accessibile import finisci  # noqa: E402

E = html.escape
USCITA = os.path.join(REPO, "pdf", "Cassetta_attrezzi_tecnico.pdf")
URL = (sys.argv[1] if len(sys.argv) > 1 else "http://127.0.0.1:8765/").rstrip("/") + "/"

STILE = """
@page { size: A4; margin: 17mm 15mm 19mm; }
* { box-sizing: border-box; }
body { margin: 0; color: #1c2730; font: 10.6pt/1.48 "Atkinson Hyperlegible", "Segoe UI", sans-serif; }
.copertina { min-height: 262mm; display: flex; flex-direction: column; justify-content: space-between; padding: 6mm 2mm 2mm; border-top: 6px solid #e8702a; }
.copertina .occhiello { font: 700 8.5pt/1.4 "JetBrains Mono", monospace; letter-spacing: .14em; text-transform: uppercase; color: #b8400c; }
.copertina h1 { font: 400 33pt/1.08 "Young Serif", Georgia, serif; margin: 4mm 0 5mm; color: #14232e; }
.copertina p.sommario { font-size: 13pt; color: #4f5c68; max-width: 150mm; }
.copertina ul { margin: 8mm 0 0; padding-left: 6mm; font-size: 11pt; }
.copertina li { margin: 2mm 0; }
.copertina .piede-cop { border-top: 1px solid #e6dccb; padding-top: 4mm; font-size: 9pt; color: #4f5c68; }
h2 { font: 400 19pt/1.15 "Young Serif", Georgia, serif; margin: 0 0 3mm; padding-bottom: 2mm; border-bottom: 2px solid #e8702a; color: #14232e; page-break-after: avoid; }
h3 { font: 400 13.5pt/1.2 "Young Serif", Georgia, serif; margin: 6mm 0 2mm; color: #b8400c; page-break-after: avoid; }
h4 { font: 700 10.8pt/1.3 "Atkinson Hyperlegible", sans-serif; margin: 4mm 0 1.5mm; color: #14232e; page-break-after: avoid; }
p { margin: 0 0 2.2mm; }
ul, ol { margin: 0 0 2.6mm; padding-left: 5.5mm; }
li { margin: 1.2mm 0; }
.sezione { page-break-before: always; }
.riquadro { background: #fbeedd; border-left: 3px solid #e8702a; border-radius: 2mm; padding: 3mm 4mm; margin: 3mm 0; font-size: 9.8pt; }
.verde { background: #e2f1e6; border-left-color: #2f7a4a; }
.comando { background: #14232e; color: #fde9b0; font: 9.6pt/1.5 "JetBrains Mono", "DejaVu Sans Mono", monospace; padding: 3mm 4mm; border-radius: 2mm; margin: 1.5mm 0 2.5mm; page-break-inside: avoid; }
table { width: 100%; border-collapse: collapse; margin: 2mm 0 4mm; font-size: 9.2pt; }
th { text-align: left; background: #14232e; color: #fde9b0; padding: 1.8mm 2mm; font-weight: 700; }
td { border-bottom: 1px solid #e6dccb; padding: 1.6mm 2mm; vertical-align: top; }
tr { page-break-inside: avoid; }
code { font: 8.8pt/1.4 "JetBrains Mono", monospace; background: #f2ecdf; padding: .2mm 1mm; border-radius: 1mm; }
.passo { margin: 1.4mm 0 1.4mm 0; padding-left: 7mm; position: relative; }
.passo .num { position: absolute; left: 0; top: 0; font: 700 8pt/1.8 "JetBrains Mono", monospace; width: 5mm; height: 5mm; border-radius: 50%; text-align: center; background: #14232e; color: #fde9b0; }
.passo code { display: inline-block; margin-top: .8mm; }
a { color: #b8400c; text-decoration: none; }
.link { font-size: 8.8pt; color: #4f5c68; word-break: break-all; }
.small { font-size: 8.8pt; color: #4f5c68; }
"""


def passi_html(os_id, ob_id):
    voci = []
    for i, p in enumerate(PERCORSI[os_id][ob_id], 1):
        extra = ""
        if p.get("cmd"):
            extra = ' <code>%s</code>' % E(p["cmd"])
        voci.append('<p class="passo"><span class="num">%d</span>%s%s</p>' % (i, E(p["t"]), extra))
    return "\n".join(voci)


def tabella_script(elenco, os_id):
    ordine = ["Diagnosi", "Rete", "Riparazione", "Aggiornamenti", "Ottimizzazione", "Backup"]
    voci = [s for s in elenco if s["os"] == os_id]
    voci.sort(key=lambda s: (ordine.index(s["meta"]["CATEGORIA"]) if s["meta"]["CATEGORIA"] in ordine else 99,
                             s["meta"]["TITOLO"].lower()))
    righe = []
    for s in voci:
        m = s["meta"]
        righe.append("<tr><td><code>%s</code></td><td><b>%s</b></td><td>%s</td><td>%s</td></tr>" % (
            E(s["nome"]), E(m["TITOLO"]), E(m["CATEGORIA"]), E(m["RISCHIO"])))
    return ('<table><thead><tr><th>File</th><th>Cosa fa</th><th>Categoria</th><th>Rischio</th></tr></thead>'
            '<tbody>%s</tbody></table>' % "\n".join(righe))


def suite_html(os_id):
    parti = []
    for gruppo, voci in SUITE[os_id]:
        righe = "".join('<li><b>%s</b> — %s<br><span class="link">%s</span></li>'
                        % (E(nome), E(nota), E(url)) for nome, url, nota in voci)
        parti.append("<h4>%s</h4><ul>%s</ul>" % (E(gruppo), righe))
    return "\n".join(parti)


def sezione_sistema(elenco, os_id, titolo, sottotitolo):
    nomi_ob = {"ripara": "Riparare", "aggiorna": "Aggiornare", "ottimizza": "Ottimizzare", "backup": "Mettere al sicuro i dati"}
    ob_html = "".join("<h3>%s</h3>\n%s" % (nomi_ob[o], passi_html(os_id, o)) for o in ("ripara", "aggiorna", "ottimizza", "backup"))
    return """<section class="sezione">
<h2>%s</h2>
<p>%s</p>
%s
<h3>Gli script per questo sistema</h3>
%s
<h3>Suite e link utili</h3>
%s
</section>""" % (E(titolo), sottotitolo, ob_html, tabella_script(elenco, os_id), suite_html(os_id))


def documento(elenco):
    return """<!doctype html>
<html lang="it"><head><meta charset="utf-8">
<title>Cassetta degli attrezzi del tecnico</title>
<link rel="stylesheet" href="%sfonti/fonti.css">
<style>%s</style>
</head><body>
<section class="copertina">
  <div>
    <p class="occhiello">Tecnologia Gentile · Danilo D'Auria</p>
    <h1>Cassetta degli attrezzi del tecnico</h1>
    <p class="sommario">Riparare, aggiornare e ottimizzare computer Windows, Linux (Debian e Ubuntu) e macOS. Script pronti, percorsi guidati e collegamenti ufficiali, da usare con o senza Internet.</p>
    <ul>
      <li>%d script commentati in italiano, divisi per sistema e categoria;</li>
      <li>quattro percorsi per ogni sistema: ripara, aggiorna, ottimizza, metti al sicuro;</li>
      <li>le suite ufficiali dei sistemi operativi e gli strumenti di soccorso;</li>
      <li>come preparare una chiavetta di avvio e cosa non fare mai.</li>
    </ul>
  </div>
  <div class="piede-cop">
    <p>Versione del 30 dicembre 2026 · danilodauria.github.io/cassetta/</p>
    <p>Testi e grafica: CC BY-NC-SA 4.0 · script e codice: MIT · © 2026 Danilo D'Auria</p>
    <p class="small">Questa guida è informativa e gli script sono offerti «così come sono»: fate sempre un backup dei dati prima di qualunque riparazione.</p>
  </div>
</section>

<section class="sezione">
<h2>Prima di cominciare</h2>
<h3>Fate sempre una copia (regola del 3-2-1)</h3>
<p>Prima di toccare un computer, copiate i dati importanti: <b>tre copie</b>, su <b>due supporti diversi</b>, con <b>una copia fuori casa</b> o online. Un disco esterno e una copia nel cloud bastano per cominciare. Se il computer non parte, partite dalla copia: il sistema si reinstallerà dopo.</p>
<h3>Leggete lo script prima di eseguirlo</h3>
<p>Tutti gli script sono testo semplice, con commenti in italiano in cima: nome, titolo, categoria, rischio, descrizione e uso. Quelli con rischio «medio» chiedono conferma o i permessi di amministratore. Nessuno script invia dati online e nessuno contiene password o numeri di telefono.</p>
<div class="riquadro"><b>I cinque «mai».</b> Mai eseguire comandi copiati da una telefonata o da un popup; mai scaricare strumenti da siti di risultati sponsorizzati; mai togliere il disco del cliente prima di aver copiato i dati; mai lasciare il PC acceso sui dati del cliente senza consenso; mai disattivare i controlli di sicurezza per far passare un programma.</div>
<h3>La borsa del tecnico</h3>
<ul>
  <li>Chiavetta USB con Ventoy e dentro le ISO: Windows 11, Debian o Ubuntu, SystemRescue, Hiren&#x27;s BootCD PE, Clonezilla o Rescuezilla.</li>
  <li>Disco esterno per il backup, possibilmente con più spazio libero del disco da copiare.</li>
  <li>Cavo di rete, adattatore USB-Ethernet e un hotspot dal telefono.</li>
  <li>Un secondo computer o il telefono per cercare: questa guida, la pagina online e gli script.</li>
  <li>Blocco note e penna: i passi fatti, gli indirizzi, il nome del cliente per la scheda intervento.</li>
</ul>
<h3>Privacy e responsabilità</h3>
<p>I dati del cliente sono suoi: usateli solo per l&#x27;intervento, non copiateli su chiavette personali senza accordo, e restituite il disco di backup quando il lavoro è finito. In Europa vale il Regolamento GDPR (d.lgs. 196/2003 in Italia): chi tratta dati per conto di altri è un responsabile del trattamento e va nominato per iscritto. La scheda intervento del sito aiuta a raccogliere il consenso per i casi reali.</p>
</section>

<section class="sezione">
<h2>Il metodo in tre domande</h2>
<p>Prima di toccare qualunque cosa, rispondete a tre domande: <b>toglie i dati?</b> (allora si va in copia), <b>toglie alimentazione?</b> (allora si va in copia), <b>toglie sicurezza?</b> (allora si spiega, si chiede, si segna). Poi si sceglie il percorso giusto e si seguono i passi in ordine.</p>
<table>
  <thead><tr><th>Obiettivo</th><th>Quando</th><th>Per prima cosa</th></tr></thead>
  <tbody>
    <tr><td><b>Ripara</b></td><td>Il PC non parte, Internet non va, errori e blocchi</td><td>Rapporto di diagnosi, poi rete e file di sistema</td></tr>
    <tr><td><b>Aggiorna</b></td><td>Sistema o programmi vecchi, vulnerabilità</td><td>Backup, poi aggiornamenti del sistema e dei programmi</td></tr>
    <tr><td><b>Ottimizza</b></td><td>Avvio lento, disco pieno, programmi inutili</td><td>Elenco di cosa parte all&#x27;avvio e controllo dello spazio</td></tr>
    <tr><td><b>Metti al sicuro</b></td><td>Prima di ogni intervento importante</td><td>Copia su disco esterno e copia automatica attiva</td></tr>
  </tbody>
</table>
<div class="riquadro verde"><b>Un percorso non torna?</b> Fermatevi e chiedete. Un riavvio in più costa un minuto; una cartella cancellata costa molto di più.</div>
<h3>Gli script sono anche in pagina</h3>
<p>Nella pagina <b>danilodauria.github.io/cassetta/</b> trovate ogni script con i pulsanti «Copia» e «Scarica», il filtro per sistema e categoria, i percorsi interattivi da spuntare e stampare, e il pacchetto ZIP completo. La pagina si salva nel browser: senza Internet resta disponibile.</p>
</section>

%s

%s

%s

<section class="sezione">
<h2>Chiavette USB e avvio di emergenza</h2>
<h3>Preparare una chiavetta con Ventoy</h3>
<ol>
  <li>Scaricate Ventoy dal sito ufficiale <span class="link">https://www.ventoy.net/en/download.html</span> e installatelo sul computer.</li>
  <li>Collegate la chiavetta (almeno 16 GB, verrà svuotata) e installate Ventoy con il pulsante «Install»: serve conferma.</li>
  <li>Copiate sulla chiavetta le ISO scaricate dai siti ufficiali: Windows 11, Debian o Ubuntu, SystemRescue, Hiren&#x27;s BootCD PE.</li>
  <li>All&#x27;avvio del PC premete il tasto del menu di avvio (F12, F10, Esc o F9 a seconda del produttore) e scegliete la chiavetta.</li>
</ol>
<h3>Alternativa: una ISO per chiavetta</h3>
<p>Con <b>Rufus</b> (<span class="link">https://rufus.ie/</span>) su Windows o <b>balenaEtcher</b> (<span class="link">https://etcher.balena.io/</span>) su Windows, Linux e macOS si scrive una singola ISO. Attenzione: la chiavetta viene cancellata.</p>
<h3>Le live di soccorso, in ordine di uso</h3>
<ul>
  <li><b>SystemRescue</b> (<span class="link">https://systemrescue.org/</span>): fsck, GParted, TestDisk, copia dei file da un disco che non parte.</li>
  <li><b>Clonezilla</b> (<span class="link">https://clonezilla.org/downloads.php</span>) o <b>Rescuezilla</b> (<span class="link">https://rescuezilla.com/download</span>): copia e ripristino di dischi interi.</li>
  <li><b>GParted Live</b> (<span class="link">https://gparted.org/livecd.php</span>): partizioni e ridimensionamenti.</li>
  <li><b>Hiren&#x27;s BootCD PE</b> (<span class="link">https://www.hirensbootcd.org/download/</span>): strumenti per PC Windows che non partono.</li>
  <li><b>ChristITStick / WinUtil</b> (<span class="link">https://christitus.com/win</span>): da Windows, per installare programmi, riparare, aggiornare, ottimizzare e togliere programmi.</li>
</ul>
<h3>I comandi pronti: WinUtil e LinUtil (ChristITStick)</h3>
<p>Si copiano e si incollano: la suite di Chris Titus Tech (licenza MIT) si avvia con una riga sola. Usatela solo dall&#x27;indirizzo ufficiale <span class="link">christitus.com</span>.</p>
<p class="small"><b>Windows</b> · PowerShell come amministratore</p>
<p class="comando">irm https://christitus.com/win | iex</p>
<p class="small"><b>Linux</b> · terminale (Ctrl + Alt + T)</p>
<p class="comando">curl -fsSL https://christitus.com/linux | sh</p>
<p class="small">Tutti gli altri comandi — DOS, CMD e PowerShell per Windows, terminale Linux, ricette pronte, i «mai» da non fare — sono nel <b>Manuale dei comandi</b>: <span class="link">danilodauria.github.io/pdf/Manuale_Comandi_Danilo_DAuria.pdf</span> (si scarica anche dalla cassetta).</p>
<div class="riquadro"><b>Verificate sempre l&#x27;ISO.</b> Confrontate l&#x27;impronta SHA-256 con quella pubblicata dal sito ufficiale. Su Windows: <code>certutil -hashfile nome.iso SHA256</code>. Su Linux e macOS: <code>sha256sum nome.iso</code>.</div>
<h3>Rete che non va, anche da live</h3>
<p>Se il PC non parte ma serve solo recuperare i dati, usate SystemRescue: riconosce la rete, monta i dischi e permette di copiare i file su un disco esterno o su un servizio cloud dal browser. Non formattate mai prima di aver copiato i dati.</p>
</section>

<section class="sezione">
<h2>Sicurezza, truffe e buone maniere</h2>
<h3>Le truffe che colpiscono chi ripara PC</h3>
<ul>
  <li><b>Finto supporto Microsoft o del gestore telefonico:</b> chiamano, dicono che il PC è infetto e chiedono accesso remoto o codici. Riagganciate e richiamate voi il numero ufficiale.</li>
  <li><b>Programmi «gratuiti» dai risultati sponsorizzati:</b> scaricate sempre dal sito del produttore o dal repository ufficiale; su Windows usate <code>winget</code>, su Linux <code>apt</code>, su macOS Homebrew.</li>
  <li><b>USB trovata per strada:</b> non inseritela in un PC di lavoro. Se un cliente ve la porta, controllatela prima in un sistema isolato o con una live.</li>
  <li><b>Richieste di pagamento o carte regalo:</b> nessun tecnico serio le chiede; è una truffa.</li>
</ul>
<h3>Regole di igiene digitale da lasciare al cliente</h3>
<ul>
  <li>Aggiornamenti automatici accesi, su sistema e programmi.</li>
  <li>Password diverse per i servizi importanti e verifica in due passaggi dove si può (email, banca, acquisti).</li>
  <li>Backup automatico attivo e provato almeno una volta al mese.</li>
  <li>Account amministratore solo quando serve; per l&#x27;uso quotidiano un account standard.</li>
  <li>Niente estensioni del browser a caso; tenere solo quelle che si usano.</li>
</ul>
<h3>Licenze del software</h3>
<p>Il software che installate resta dei rispettivi produttori e va usato secondo la sua licenza: Windows e macOS sono a pagamento (Windows può restare attivo con la licenza legata al PC), Linux e la maggior parte degli strumenti liberi sono gratuiti. Non usate programmi «attivati» in modo irregolare sul PC di un cliente.</p>
<h3>Licenza di questa guida</h3>
<p>Testi e grafica: <b>CC BY-NC-SA 4.0</b> (condivisione con attribuzione, non commerciale, stessa licenza). Script e codice: <b>MIT</b>. Autore: Danilo D&#x27;Auria. Per il disclaimer completo: <span class="link">danilodauria.github.io/accessibilita.html#disclaimer</span>.</p>
</section>
</body></html>
""" % (URL, STILE, len(elenco),
       sezione_sistema(elenco, "windows", "Windows 10 e 11",
                       "I file <code>.bat</code> si avviano con doppio clic; dove serve, tasto destro e «Esegui come amministratore». <b>ChristITStick / WinUtil</b> è la suite completa per questo sistema: da PowerShell come amministratore si avvia con <code>irm https://christitus.com/win | iex</code>."),
       sezione_sistema(elenco, "linux", "Linux: Debian e Ubuntu",
                       "I file <code>.sh</code> si avviano dal terminale con <code>bash nome-script.sh</code>; dove serve: <code>sudo bash nome-script.sh</code>. Le istruzioni valgono anche per le derivate (Mint, Zorin). <b>ChristITStick / LinUtil</b> è la suite completa: si avvia con <code>curl -fsSL https://christitus.com/linux | sh</code>."),
       sezione_sistema(elenco, "mac", "macOS",
                       "I file <code>.sh</code> si avviano dal Terminale con <code>bash nome-script.sh</code>. Per i programmi c&#x27;è Homebrew (<span class=\"link\">https://brew.sh/</span>); per le copie automatiche Time Machine."))


def main():
    elenco = leggi_script()
    os.makedirs(os.path.dirname(USCITA), exist_ok=True)
    documento_html = documento(elenco)
    with sync_playwright() as p:
        br = p.chromium.launch(args=["--no-sandbox"])
        pg = br.new_page(viewport={"width": 1000, "height": 1200}, locale="it-IT")
        pg.set_content(documento_html, wait_until="load")
        pg.evaluate("document.fonts.ready")
        time.sleep(0.6)
        pg.emulate_media(media="print", color_scheme="light")
        piede = ('<div style="width:100%;font-family:sans-serif;font-size:7.5px;color:#4f5c68;padding:0 15mm;display:flex;justify-content:space-between">'
                 "<span>Cassetta degli attrezzi del tecnico · Danilo D'Auria · danilodauria.github.io/cassetta · CC BY-NC-SA 4.0</span>"
                 '<span class="pageNumber"></span></div>')
        pg.pdf(path=USCITA, format="A4", print_background=True, display_header_footer=True,
               header_template="<span></span>", footer_template=piede,
               margin={"top": "16mm", "bottom": "18mm", "left": "15mm", "right": "15mm"},
               tagged=True, outline=True)
        titolo = pg.title()
        br.close()
    finisci(USCITA, titolo or "Cassetta degli attrezzi del tecnico", lingua="it-IT",
            argomento="Guida per tecnici: script, percorsi e suite per Windows, Linux e macOS",
            parole="cassetta degli attrezzi, assistenza PC, Windows, Linux, Ubuntu, macOS, backup, riparazione")
    print("PDF:", os.path.relpath(USCITA, REPO), "·", os.path.getsize(USCITA), "byte")
    return 0


if __name__ == "__main__":
    sys.exit(main())
