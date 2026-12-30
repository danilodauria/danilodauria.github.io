# Testi del libro dei comandi: copertina, apertura, licenze e quarta di copertina.
# Autore: Danilo D'Auria · testi e grafica CC BY-NC-SA 4.0 · codice MIT.
import html

EDIZIONE = "30 dicembre 2026"
E = html.escape


def copertina_html():
    return """
<section class="copertina">
  <div>
    <p class="cop-label">Tecnologia Gentile · Danilo D'Auria</p>
    <h1 class="cop-titolo">Comandi di <em>Windows</em> e <em>Linux</em></h1>
    <p class="cop-lead"><strong>Il manuale del tecnico:</strong> DOS, CMD e PowerShell da una parte, il terminale Debian, Ubuntu e Mint dall'altra. I comandi che servono davvero, con esempi, ricette pronte, i «mai» da ricordare e le licenze.</p>
    <div class="cop-dati">
      <div><b>CMD</b><span>Il prompt, erede del DOS</span></div>
      <div><b>PowerShell</b><span>Cmdlet, pipe, oggetti</span></div>
      <div><b>Terminale</b><span>Linux: file, dischi, rete, servizi</span></div>
      <div><b>Ricette</b><span>Ripara, aggiorna, pulisci, salva</span></div>
    </div>
    <div class="cop-codice">
      <p><span>C:\\&gt;</span> sfc /scannow &nbsp;·&nbsp; winget upgrade --all</p>
      <p><span>PS&gt;</span> irm https://christitus.com/win | iex</p>
      <p><span>$</span> sudo apt update &amp;&amp; sudo apt full-upgrade -y</p>
      <p><span>$</span> curl -fsSL https://christitus.com/linux | sh</p>
    </div>
  </div>
  <div class="cop-piede">
    <div><span>Danilo D'Auria · Tecnologia Gentile</span><b>danilodauria.github.io/cassetta</b><span>Edizione del %(edizione)s</span></div>
    <div class="lic">Codice e script: MIT<br>Testi e grafica: CC BY-NC-SA 4.0</div>
  </div>
</section>""" % {"edizione": E(EDIZIONE)}


def apertura_html():
    return """
<section class="capitolo">
  <p class="occhiello">Prima di cominciare</p>
  <h1>Come usare questo libro</h1>
  <div class="cap-filo"></div>
  <p class="lead">Questo libro raccoglie i comandi di riga di comando di Windows (CMD e PowerShell) e di Linux (Debian, Ubuntu, Mint e derivate), con una spiegazione breve e un esempio per ciascuno. Non è un elenco da imparare a memoria: è un manuale da tenere aperto accanto al computer.</p>
  <div class="due">
    <div>
      <h2 style="margin-top:0">Le tabelle</h2>
      <p>Ogni tabella ha tre colonne: il <b>comando</b>, <b>cosa fa</b> e un <b>esempio</b>. I comandi sono scritti come vanno digitati; le maiuscole e le minuscole non contano quasi mai in CMD e PowerShell, contano sempre in Linux.</p>
      <p>I segnaposto come <code>NOME</code>, <code>CARTELLA</code> o <code>file.txt</code> vanno sostituiti con i nomi veri. Tra parentesi trovate le scorciatoie: <code>gci</code> per <code>Get-ChildItem</code>, <code>apt</code> per il gestore dei pacchetti.</p>
    </div>
    <div>
      <h2 style="margin-top:0">Come si aprono</h2>
      <ul>
        <li><b>CMD</b>: Win + R, scrivete <code>cmd</code>, Invio. Per i comandi che cambiano il sistema: tasto destro sul menu Start › <b>Terminale (amministratore)</b> o <b>Prompt dei comandi (amministratore)</b>.</li>
        <li><b>PowerShell</b>: Win + R, scrivete <code>powershell</code>, Invio. Da amministratore: tasto destro sul menu Start › <b>Terminale (amministratore)</b>.</li>
        <li><b>Linux</b>: <code>Ctrl + Alt + T</code> apre il terminale. La password non si vede mentre si scrive: è normale. <code>sudo</code> chiede la password e la ricorda per qualche minuto.</li>
      </ul>
    </div>
  </div>
  <h2>Tre regole d'oro</h2>
  <ol>
    <li><b>Leggere prima di premere Invio.</b> Un comando con <code>del</code>, <code>rm</code>, <code>format</code>, <code>diskpart</code>, <code>mkfs</code>, <code>dd</code> o <code>sudo</code> può cancellare dati in un istante.</li>
    <li><b>Copia di sicurezza prima.</b> Prima di riparazioni, aggiornamenti e pulizie: tre copie, su due supporti diversi, con una copia fuori casa o online (la regola del 3-2-1).</li>
    <li><b>Un comando alla volta.</b> Si esegue, si legge il risultato, poi si passa al successivo. In caso di dubbio si chiede aiuto: <code>help</code> o <code>comando /?</code> in CMD, <code>Get-Help</code> in PowerShell, <code>man</code> e <code>--help</code> in Linux.</li>
  </ol>
  <div class="riquadro verde"><b class="tit">I comandi di questo libro sono gratuiti</b>
    <p>Questo PDF è libero: potete salvarlo, stamparlo e regalarlo, senza scopo di lucro e citando l'autore. Gli aggiornamenti sono su <b>danilodauria.github.io/cassetta</b>, insieme agli script pronti e alla guida della cassetta degli attrezzi.</p></div>
</section>"""


def licenze_html():
    return """
<section class="capitolo">
  <p class="occhiello">Licenze, fonti, responsabilità</p>
  <h1>Licenze e fonti</h1>
  <div class="cap-filo"></div>
  <div class="due">
    <div>
      <h2 style="margin-top:0">I testi e la grafica</h2>
      <p><b>Testi, impaginazione, copertina e grafica</b>: © 2026 Danilo D'Auria, licenza <b>Creative Commons BY-NC-SA 4.0</b> (attribuzione, non commerciale, stessa licenza). Potete condividere e stampare questo libro citando l'autore; non potete venderlo; le opere che ne derivano vanno condivise con la stessa licenza.</p>
      <h2>Il codice e gli script</h2>
      <p><b>Codice e script</b> del sito e delle suite collegate (WinUtil e LinUtil di Chris Titus Tech, licenza <b>MIT</b>): usateli, modificate e ridistribuite come volete, tenendo il nome dell'autore e la licenza. La licenza MIT si trova anche nel file <code>LICENSE</code> del sito e di <code>github-di-casa</code>.</p>
    </div>
    <div>
      <h2 style="margin-top:0">I marchi e i programmi</h2>
      <p>Windows, CMD, PowerShell e i nomi delle suite Microsoft sono marchi di Microsoft Corporation. Debian, Ubuntu, Linux Mint e gli altri nomi citati appartengono ai rispettivi titolari. I programmi che installate restano dei loro autori e vanno usati secondo la loro licenza; questo libro li cita solo per indicarvi il comando giusto.</p>
      <h2>Le fonti</h2>
      <ul>
        <li>Documentazione Microsoft di Windows, CMD e PowerShell.</li>
        <li>Documentazione di Debian e Ubuntu; manuali <code>man</code> dei comandi.</li>
        <li>Sito ufficiale ChristITStick: <code>christitus.com/windows-tool</code>, e LinUtil su GitHub.</li>
        <li>Pagina e PDF della <b>Cassetta degli attrezzi</b>: <code>danilodauria.github.io/cassetta</code>.</li>
      </ul>
    </div>
  </div>
  <div class="riquadro rosso"><b class="tit">Responsabilità</b>
    <p>Questo manuale è informativo. I comandi sono offerti «così come sono»: variano con la versione del sistema, con le autorizzazioni e con la configurazione del PC. Chi li esegue è responsabile delle modifiche fatte al proprio computer: fate sempre una copia di sicurezza dei dati prima di qualunque riparazione, pulizia o reinstallazione. Per i limiti di legge e i diritti dei consumatori vale il disclaimer del sito: <b>danilodauria.github.io/accessibilita.html#disclaimer</b>.</p></div>
  <div class="riquadro"><b class="tit">Le licenze del software che incontrerete</b>
    <p>Windows e Office sono a pagamento (Windows può restare attivo con la licenza legata al PC); Linux, LibreOffice, GIMP, VLC, Firefox e la maggior parte degli strumenti liberi citati sono gratuiti. WinUtil e LinUtil sono software libero con licenza MIT. Non usate programmi «attivati» in modo irregolare sul PC di un cliente.</p></div>
</section>"""


def retro_html():
    return """
<section class="retro">
  <div>
    <p class="cop-label">Comandi di Windows e Linux · il manuale del tecnico</p>
    <h1 class="retro-titolo">Il computer si comanda anche a parole.</h1>
    <p class="cop-lead">Un manuale da tenere sul computer e da stampare: le tabelle dei comandi di <strong>CMD</strong> e <strong>PowerShell</strong>, il <strong>terminale Linux</strong> (Debian, Ubuntu, Mint), le ricette pronte per riparare, aggiornare, pulire e mettere al sicuro, e i comandi di <strong>WinUtil</strong> e <strong>LinUtil</strong>.</p>
    <div class="retro-schede">
      <div><span>Il sito</span><b>danilodauria.github.io</b></div>
      <div><span>La cassetta e gli script</span><b>danilodauria.github.io/cassetta</b></div>
      <div><span>Email</span><b>danilodauria.site@gmail.com</b></div>
      <div><span>GitHub</span><b>github.com/danilodauria</b></div>
    </div>
    <div class="retro-schede" style="grid-template-columns:1fr 1fr 1fr; margin-top:0">
      <div><span>Parte I</span><b>Windows</b></div>
      <div><span>Parte II</span><b>Linux</b></div>
      <div><span>In fondo</span><b>Ricette e licenze</b></div>
    </div>
    <div class="riquadro" style="background:rgba(8,14,18,.45); border-left-color:#f2b33d; color:#e8dccb; margin-top:8mm">
      <b class="tit" style="color:#fde9b0">Licenze</b>
      <p>© 2026 Danilo D'Auria · <b style="color:#fde9b0">testi e grafica: CC BY-NC-SA 4.0</b> (attribuzione, non commerciale, stessa licenza) · <b style="color:#fde9b0">codice e script: MIT</b>. WinUtil e LinUtil sono di Chris Titus Tech (MIT). Windows, PowerShell e gli altri nomi sono marchi dei rispettivi titolari. I comandi sono offerti «così come sono»: fate sempre una copia dei dati prima di usarli.</p>
    </div>
  </div>
  <p class="retro-lic"><b>Danilo D'Auria · Tecnologia Gentile</b> — Danilo D'Auria, ideatore e sviluppatore di FeniceOS, autore di «Tecnologia Gentile: Informatica Sostenibile». Edizione del %s · danilodauria.github.io/cassetta</p>
</section>""" % E(EDIZIONE)
