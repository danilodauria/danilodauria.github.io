"""Crea le guide gratuite (guide/*.html) dai testi qui sotto. Le versioni PDF le fa strumenti/pdf/guide-pdf.py.
Per correggere una guida: modificate il testo qui e rilanciate  python3 strumenti/guide/crea-guide.py
Autore: Danilo D'Auria · testi CC BY-NC-SA 4.0 · codice MIT."""
import html, json, os, re, sys
QUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(QUI))
OUT = os.path.join(REPO, "guide")
os.makedirs(OUT, exist_ok=True)
E = html.escape
sys.path.insert(0, QUI)   # per trovare dati.py anche lanciando lo script da un'altra cartella
from dati import SITO, LOCALE, DATE, CODICI, percorso, anteprima, carica
AGGIORNATA = "novembre 2026"
AGGIORNATA_ISO = "2026-11-28"

# Ogni guida: id, titolo, sottotitolo per la scheda, introduzione, sezioni [(titolo, [paragrafi o ("lista", [...])])], box finale
GUIDE = [
 {"id": "backup", "titolo": "Il backup: foto e documenti al sicuro",
  "breve": "La regola del 3-2-1 e come attivare la copia automatica su Windows, Mac, Linux e telefono.",
  "intro": "Un computer si può riparare o ricomprare; le foto di famiglia e i documenti no. Il backup è una copia di sicurezza: la prima volta richiede mezz'ora, poi lavora da solo.",
  "sezioni": [
   ("La regola del 3-2-1", [("lista", [
     "<b>3 copie</b> dei vostri dati: l'originale e due copie.",
     "<b>2 supporti diversi</b>: per esempio il disco del computer e un disco esterno.",
     "<b>1 copia fuori casa</b> o online: un servizio cloud, oppure un disco tenuto da un familiare."])]),
   ("Su Windows", [
     "Collegate un disco esterno. Nel Pannello di controllo aprite <b>Cronologia file</b> e premete <b>Attiva</b>: Windows copierà da solo documenti, immagini, musica e desktop, ogni ora.",
     "Su Windows 11 c'è anche l'app <b>Backup di Windows</b>, che salva cartelle e impostazioni sull'account Microsoft (OneDrive, 5 GB gratuiti)."]),
   ("Su Mac", ["Collegate un disco esterno e aprite <b>Impostazioni di Sistema › Generali › Time Machine › Aggiungi disco di backup</b>. Il Mac fa da solo copie orarie, giornaliere e settimanali."]),
   ("Su Linux", ["Usate l'app <b>Backup</b> (Déjà Dup) o lo strumento di backup della vostra distribuzione: scegliete le cartelle da salvare, il disco esterno e la frequenza."]),
   ("Sul telefono", [("lista", [
     "<b>Android</b>: attivate il backup in Google Foto e nelle impostazioni di Google (15 GB gratuiti, condivisi con Gmail e Drive).",
     "<b>iPhone e iPad</b>: Impostazioni › il vostro nome › iCloud › Backup iCloud (5 GB gratuiti), oppure una copia sul computer."])]),
   ("Tre abitudini che fanno la differenza", [("lista", [
     "Scollegate il disco esterno quando la copia è finita: un virus non può raggiungerlo.",
     "Ogni tanto provate a recuperare un file: un backup che non si riapre non serve.",
     "Mettete un promemoria mensile nel calendario."])]),
  ],
  "box": "Il momento giusto per fare il backup è prima che succeda qualcosa. Se volete, lo configuro io insieme a voi."},

 {"id": "truffe", "titolo": "Truffe online: come riconoscerle e cosa fare",
  "breve": "I segnali d'allarme, le truffe più diffuse e cosa fare subito se ci siete cascati.",
  "intro": "I truffatori non attaccano il computer: attaccano la fretta e la fiducia. Quasi tutte le truffe hanno gli stessi segnali, e imparare a vederli è la difesa migliore.",
  "sezioni": [
   ("I segnali d'allarme", [("lista", [
     "<b>Fretta</b>: «entro 24 ore», «conto bloccato», «ultimo avviso».",
     "<b>Richiesta di codici</b>: password, PIN, il codice arrivato via SMS, i dati della carta.",
     "<b>Link</b> in SMS, email o WhatsApp che portano a una pagina dove inserire i vostri dati.",
     "<b>Mittente o sito strano</b>: l'indirizzo non è quello ufficiale, anche se il logo sembra giusto.",
     "<b>Pagamenti insoliti</b>: ricariche, bonifici istantanei, criptovalute, carte regalo.",
     "<b>Offerte troppo belle</b>: guadagni facili, premi, prodotti a metà prezzo."])]),
   ("Le truffe più diffuse", [("lista", [
     "Il finto SMS della banca o delle Poste che segnala un accesso sospetto.",
     "Il finto corriere: un pacco in giacenza e un piccolo pagamento da fare.",
     "Il finto operatore della banca che telefona, a volte con il numero vero falsificato, e chiede di spostare i soldi su un «conto sicuro».",
     "«Ciao mamma, ho cambiato numero» su WhatsApp, con una richiesta urgente di soldi.",
     "I falsi investimenti pubblicizzati con volti famosi.",
     "Il finto tecnico che chiede di installare un programma per controllare il computer a distanza."])]),
   ("Le regole d'oro", [("lista", [
     "Banca, Poste e forze dell'ordine non vi chiederanno mai codici, password o di spostare denaro.",
     "Nel dubbio, chiudete e richiamate voi il numero ufficiale: quello sul retro della carta o sul sito, scritto a mano.",
     "Non installate programmi su richiesta di chi vi chiama.",
     "Attivate le notifiche dei movimenti della carta.",
     "Prima di pagare in fretta, parlatene con qualcuno di fiducia."])]),
   ("Se ci siete cascati", [("lista", [
     "Bloccate subito la carta o il conto chiamando il numero ufficiale della banca.",
     "Cambiate le password, iniziando dall'email, e attivate la verifica in due passaggi.",
     "Se avete installato un programma per il controllo a distanza, spegnete il computer e fatelo controllare.",
     "Denunciate alla Polizia Postale, anche online su <a href=\"https://commissariatodips.it\" target=\"_blank\" rel=\"noopener\">commissariatodips.it</a>.",
     "Conservate SMS, email e ricevute: servono come prove."])]),
  ],
  "box": "Vergognarsi non serve: le truffe sono fatte da professionisti e colpiscono tutti. Parlarne aiuta anche gli altri a non cascarci."},

 {"id": "vendere-donare", "titolo": "Prima di vendere, regalare o buttare un computer o un telefono", "titolo_breve": "Vendere, regalare o buttare un computer",
  "breve": "Copiare i dati, uscire dagli account, cancellare tutto in sicurezza e dove portarlo.",
  "intro": "Un computer o un telefono contiene la vostra vita: foto, documenti, password, accessi alla banca. Prima che cambi mano, quattro passi.",
  "sezioni": [
   ("1. Copiate i dati", ["Fate un backup completo e controllate che si apra (c'è una guida apposta). Su WhatsApp salvate anche le chat."]),
   ("2. Uscite dagli account", [("lista", [
     "<b>Mac, iPhone e iPad</b>: disattivate «Trova il mio» e uscite dall'account Apple. Altrimenti resta il Blocco attivazione e il nuovo proprietario non può usarlo.",
     "<b>Android</b>: togliete l'account Google prima del ripristino, altrimenti il telefono chiederà la vostra password a chi lo riceve.",
     "<b>Windows</b>: uscite dall'account Microsoft e togliete il dispositivo dall'elenco su <a href=\"https://account.microsoft.com/devices\" target=\"_blank\" rel=\"noopener\">account.microsoft.com/devices</a>.",
     "Togliete la SIM e la scheda di memoria."])]),
   ("3. Cancellate tutto in modo sicuro", [("lista", [
     "<b>Windows 10 e 11</b>: Impostazioni › Sistema › Ripristino › Reimposta il PC › Rimuovi tutto, e nelle impostazioni aggiuntive attivate la pulizia dell'unità.",
     "<b>Mac recenti</b>: Impostazioni di Sistema › Generali › Trasferisci o inizializza › Inizializza contenuti e impostazioni.",
     "<b>iPhone e iPad</b>: Impostazioni › Generali › Trasferisci o inizializza › Inizializza contenuto e impostazioni.",
     "<b>Android</b>: Impostazioni › Sistema › Opzioni di ripristino › Cancella tutti i dati (il percorso cambia un po' da marca a marca).",
     "Se il disco è rotto o i dati sono molto delicati, la soluzione sicura è distruggerlo fisicamente."])]),
   ("4. Dove portarlo", [("lista", [
     "<b>Donatelo</b>: scuole, associazioni e centri anziani possono usarlo ancora per anni. Posso rigenerarlo prima.",
     "<b>Isola ecologica</b> del vostro Comune: il ritiro dei rifiuti elettronici (RAEE) è gratuito.",
     "<b>«Uno contro uno»</b>: il negozio ritira gratis l'apparecchio vecchio quando ne comprate uno equivalente.",
     "<b>«Uno contro zero»</b>: i negozi di elettronica con almeno 400 m² di vendita ritirano gratis i piccoli apparecchi sotto i 25 cm, come telefoni e caricabatterie, anche senza acquisto.",
     "Mai nell'indifferenziata: contiene materiali preziosi e sostanze inquinanti."])]),
  ],
  "box": "Se non siete sicuri di aver cancellato tutto, portatelo a me: lo faccio e vi lascio la scheda di cosa ho fatto."},

 {"id": "password", "titolo": "Password e accessi sicuri, senza impazzire",
  "breve": "Password che si ricordano, un gestore di password, la verifica in due passaggi, SPID e CIE.",
  "intro": "Non serve una memoria da campioni: servono poche regole e lo strumento giusto.",
  "sezioni": [
   ("Una buona password", [("lista", [
     "Lunga almeno 12–14 caratteri: per esempio una frase di quattro o cinque parole a caso, come «cavallo-matita-luna-forno».",
     "Mai la stessa per due siti, soprattutto quella dell'email.",
     "Niente nomi, date di nascita o sequenze come 123456."])]),
   ("Il gestore di password", [
     "È un'app che ricorda tutte le password per voi, protetta da una sola password principale. Scelte gratuite e affidabili: <b>Bitwarden</b> (su computer e telefono), <b>KeePassXC</b> (sul computer, senza Internet), oppure quello integrato nel browser o nel telefono."]),
   ("La verifica in due passaggi", [
     "Oltre alla password serve un codice dal telefono: anche se qualcuno scopre la password, non entra. Attivatela prima di tutto su email, banca e social.",
     "Quando la attivate vi vengono dati dei codici di recupero: stampateli e conservateli con i documenti importanti."]),
   ("SPID, CIE e codici via SMS", [("lista", [
     "Le credenziali SPID e il PIN della carta d'identità elettronica sono come le chiavi di casa: non si danno a nessuno.",
     "Se qualcuno vi chiede di leggergli un codice arrivato via SMS, o di approvare una notifica che non avete chiesto voi, è una truffa.",
     "Se vi fate aiutare, restate davanti allo schermo e digitate voi i codici."])]),
   ("Gli aggiornamenti", ["Installate sempre gli aggiornamenti del sistema, del browser e delle app: chiudono le porte che i truffatori usano per entrare."]),
  ],
  "box": "Iniziate da una cosa sola: cambiate la password dell'email e attivate la verifica in due passaggi. È la porta di tutti gli altri account."},

 {"id": "pc-veloce", "titolo": "Un computer più veloce, gratis, in un pomeriggio",
  "breve": "Programmi all'avvio, spazio libero, browser, pulizia e quando conviene un SSD.",
  "intro": "Prima di pensare a un computer nuovo, provate questi passi: spesso bastano.",
  "sezioni": [
   ("1. Meno programmi all'accensione", [("lista", [
     "<b>Windows</b>: aprite Gestione attività (Ctrl + Maiusc + Esc) › App di avvio e disattivate ciò che non serve appena acceso. L'antivirus lasciatelo attivo.",
     "<b>Mac</b>: Impostazioni di Sistema › Generali › Elementi login."])]),
   ("2. Spazio libero sul disco", [
     "Lasciate libero almeno il 15–20% del disco. Su Windows: Impostazioni › Sistema › Archiviazione › Consigli per la pulizia. Svuotate la cartella Download e il cestino, e disinstallate i programmi che non usate."]),
   ("3. Un browser leggero", ["Poche schede aperte, via le estensioni che non usate. Un solo browser basta."]),
   ("4. Aggiornamenti e un controllo", [
     "Aggiornate sistema e driver e fate una scansione con Microsoft Defender, già incluso in Windows.",
     "Diffidate dei «programmi per velocizzare il PC» pubblicizzati online: spesso rallentano il computer, o sono truffe."]),
   ("5. Polvere e calore", [
     "La polvere nelle ventole fa scaldare il computer, che si rallenta per proteggersi. A computer spento e scollegato, soffiate aria compressa a brevi colpi tenendo ferma la ventola.",
     "Se la batteria di un portatile è gonfia, smettete di usarlo e fatela sostituire: è pericolosa."]),
   ("Quando non basta", [("lista", [
     "<b>Disco meccanico</b>: sostituirlo con un SSD è il cambio che si sente di più.",
     "<b>4 GB di memoria o meno</b>: se si può, aggiungere RAM costa poco.",
     "<b>Sistema troppo pesante</b>: un Linux leggero ridà vita anche ai computer di dieci o quindici anni."])]),
  ],
  "box": "Volete sapere cosa conviene fare con il vostro computer? Fate il test di un minuto sul sito: vi dico la strada e il costo."},

 {"id": "spid-cie-io-pec", "titolo_breve": "SPID, CIE, IO, PEC e firma digitale", "titolo": "SPID, CIE, IO, PEC e firma digitale, spiegati con calma",
  "breve": "Cosa sono, a cosa servono, quanto costano e come si usano, senza gergo: la guida per chi ha più di sessant'anni.",
  "intro": "Cinque nomi che spaventano, per una cosa sola: dimostrare chi siete online, ricevere gli avvisi ufficiali e firmare un documento senza fare la fila allo sportello. La buona notizia è che la carta d'identità che avete in tasca basta per quasi tutto.",
  "sezioni": [
   ("Chi fa cosa, in due minuti", [("lista", [
     "<b>CIE</b> (carta d'identità elettronica): è il documento che vi dà il Comune. Serve per viaggiare e, con il PIN, per entrare nei siti della pubblica amministrazione con l'app <b>CieID</b>.",
     "<b>SPID</b>: un'altra chiave per gli stessi siti: nome utente, password e un codice sul telefono. Convive con la CIE: a novembre 2026 non c'è nessuna data di spegnimento, e le convenzioni con i gestori sono state rinnovate fino al 2027.",
     "<b>IO</b>: l'app dei servizi pubblici sul telefono: avvisi, pagamenti e documenti, comprese patente e tessera sanitaria.",
     "<b>PEC</b>: un'email con valore legale, come una raccomandata con ricevuta di ritorno.",
     "<b>Firma digitale</b>: la firma su un PDF che vale come quella a penna.",
     "Se avete già SPID, tenetelo. Se non lo avete, <b>la CIE basta</b> per entrare quasi ovunque: è gratuita e ce l'avete già."])]),
   ("La CIE: la carta che avete in tasca", [
     "La carta d'identità elettronica si chiede al Comune, oppure online se dovete rinnovare una CIE che avete già. Costa una ventina di euro, con piccole differenze da Comune a Comune, e arriva a casa in pochi giorni oppure la ritirate allo sportello.",
     "Dura dieci anni. Chi ha più di 70 anni e riceve la carta dal 30 luglio 2026 ha un documento che non scade più; il certificato digitale per i servizi online, però, ha comunque una sua scadenza e va rinnovato.",
     ("lista", [
       "Con la carta arrivano <b>PIN</b> (otto cifre) e <b>PUK</b>, in due momenti diversi: una parte la ritirate allo sportello, il resto arriva con la carta. Teneteli come le chiavi di casa.",
       "Per usarla sul telefono serve l'app <b>CieID</b>: si attiva mettendo la carta sul retro del telefono, vicino alla fotocamera, e digitando il PIN.",
       "Il PIN si blocca dopo tre errori e si sblocca con il PUK. Se perdete tutti e due, si rifà la procedura in Comune.",
       "Per i servizi che chiedono la sicurezza massima, la carta va appoggiata al telefono ogni volta: è una seccatura, ma è la garanzia che siete voi."])]),
   ("SPID: quando serve e quanto costa", [("lista", [
     "Serve un documento, la tessera sanitaria, un cellulare e un indirizzo email. Si fa online, in videochiamata oppure in un ufficio (Poste, Aruba, InfoCert, Namirial e altri).",
     "Da gennaio 2026 alcuni gestori fanno pagare un canone: Poste Italiane, per esempio, 6 euro all'anno dal secondo anno. La CIE, invece, resta gratuita.",
     "Prima di digitare password, controllate l'indirizzo nella barra del browser: i siti pubblici finiscono con <b>.gov.it</b> o sono quelli ufficiali dell'ente.",
     "Nessuno — banca, INPS, Comune, gestore SPID — deve chiedervi la password, il PIN o i codici che arrivano via SMS."])]),
   ("L'app IO: avvisi, pagamenti e documenti", [
     "IO è l'app dello Stato per il telefono: dentro ci sono i messaggi degli enti (una multa, una scadenza, un rimborso), i pagamenti con pagoPA e i documenti digitali.",
     ("lista", [
       "Si entra con SPID o con la CIE: scegliete quella che avete.",
       "<b>Documenti su IO</b>: patente e tessera sanitaria valgono come gli originali quando le mostrate, per esempio a un controllo.",
       "I pagamenti si fanno con la carta o con il conto, e la ricevuta resta dentro l'app.",
       "Se la usate poco va bene lo stesso: serve quando arriva un avviso, non tutti i giorni.",
       "IO si scarica solo da App Store e Google Play, e l'icona è blu con la scritta «IO»: le altre sono false."])]),
   ("La PEC: l'email che vale come una raccomandata", [
     "Una PEC è un indirizzo email speciale: quando scrivete a un altro indirizzo PEC ricevete una ricevuta di consegna, e il messaggio ha lo stesso valore di una raccomandata con ricevuta di ritorno. Il «domicilio digitale» è la PEC che communicate allo Stato per ricevere gli atti ufficiali: si registra su INAD, il sito dell'AgID.",
     ("lista", [
       "Esistono caselle <b>gratuite in ricezione</b>: per esempio SpidMail di Namirial, che si attiva con SPID, e SuperPEC, che fa pagare solo gli invii, circa due euro l'uno.",
       "Le caselle complete costano poco: Aruba, per esempio, 5 euro più IVA il primo anno e 9,90 euro più IVA dal secondo.",
       "La PEC si legge dal sito del fornitore o dalla sua app: è una casella separata dalla vostra email normale.",
       "Serve per disdire un contratto, scrivere a un ente o ricevere comunicazioni ufficiali. Per scrivere agli amici basta l'email di sempre."])]),
   ("Firma digitale: firmare un PDF dal tavolo di casa", [
     "Sono due strumenti diversi, spesso confusi. La <b>firma elettronica avanzata</b> si fa con la CIE e l'app <b>CieSign</b> (serve un telefono con NFC) oppure con il Software CIE e un lettore di carte: è gratuita e basta per la maggior parte delle istanze e dei contratti con la pubblica amministrazione.",
     "La <b>firma digitale</b> vera e propria, cioè la firma elettronica qualificata, serve per gli atti più delicati, come la compravendita di una casa. Si compra da un gestore (Aruba, InfoCert, Namirial, Poste), in genere fra i 40 e gli 80 euro ogni tre anni, e si usa con un'app o con una chiavetta.",
     ("lista", [
       "Per attivare CieSign servono PIN e PUK della carta.",
       "Dal 21 maggio 2026 anche l'app IO può firmare con la CIE: chiede il PIN e la carta appoggiata al telefono.",
       "Un PDF firmato non si può modificare senza che la firma lo segnali: è questo il suo valore."])]),
   ("Le truffe che usano questi nomi", [("lista", [
     "SMS o email che annunciano «SPID in scadenza», «CIE da rinnovare» o «PEC piena» e chiedono di cliccare: sono falsi. Gli avvisi veri arrivano dal sito o dall'app ufficiale.",
     "Chi telefona proponendo di «attivare SPID al telefono» e chiede codici sta tentando una truffa.",
     "Non condividete lo schermo del telefono con chi chiama: mentre condividete, vede i codici che digitate.",
     "Nel dubbio chiudete tutto e chiamate il numero ufficiale, oppure passate da me."])]),
  ],
  "box": "Non dovete fare tutto insieme: per la maggior parte delle pratiche basta la CIE che avete in tasca. Se volete, la attiviamo insieme in mezz'ora e vi lascio scritto cosa abbiamo fatto."},
]

FENICE = open(os.path.join(REPO, "fenice.svg"), encoding="utf-8").read()
FENICE = FENICE[FENICE.index("<svg"):]

CSS = """
:root { --notte:#14232e; --brace:#b8400c; --fuoco:#e8702a; --oro:#f2b33d; --alba:#fde9b0; --bg:#fbf6ee; --foglio:#fff; --ink:#1c2730; --ink2:#4f5c68; --linea:#e6dccb; --morbido:#fbeedd; --verde:#2f7a4a; --verde-morbido:#e2f1e6; color-scheme: light; }
@media (prefers-color-scheme: dark) { :root { --bg:#0f1a22; --foglio:#16242f; --ink:#ecf1f4; --ink2:#a7b5c0; --linea:#263a48; --morbido:#2a2117; --brace:#f2a35c; --verde:#74cf98; --verde-morbido:#15301f; color-scheme: dark; } }
* { box-sizing: border-box; }
.salta { position: absolute; left: -9999px; top: 0; }
.salta:focus { left: 8px; top: 8px; z-index: 9; padding: 8px 14px; border-radius: 8px; background: var(--oro); color: var(--notte); font-weight: 700; }
body { margin: 0; background: var(--bg); color: var(--ink); font: 1.0625rem/1.65 "Atkinson Hyperlegible", "Segoe UI", system-ui, sans-serif; }
.barra { background: var(--notte); color: #f6efe4; padding: 10px max(16px, env(safe-area-inset-left)); display: flex; align-items: center; gap: 12px; flex-wrap: wrap; }
.barra a.marchio { display: flex; align-items: center; gap: 10px; color: inherit; text-decoration: none; font-family: "Young Serif", Georgia, serif; }
.barra svg { width: 34px; height: 34px; }
.barra .azioni { margin-left: auto; display: flex; gap: 8px; flex-wrap: wrap; }
.barra .azioni a, .barra .azioni button { font: 700 .9rem inherit; font-family: inherit; padding: 7px 14px; border-radius: 99px; border: 1.5px solid rgba(253,233,176,.45); background: transparent; color: var(--alba); text-decoration: none; cursor: pointer; }
.barra .azioni .pieno { background: var(--oro); border-color: var(--oro); color: var(--notte); }
main { max-width: 760px; margin: 0 auto; padding: 36px 16px 56px; }
.label { font: .74rem/1.4 "JetBrains Mono", ui-monospace, monospace; letter-spacing: .12em; text-transform: uppercase; color: var(--ink2); }
h1, h2 { font-family: "Young Serif", Georgia, serif; font-weight: 400; line-height: 1.15; }
h1 { font-size: clamp(1.8rem, 1.3rem + 2vw, 2.5rem); margin: 8px 0 14px; }
h2 { font-size: 1.35rem; margin: 30px 0 8px; }
.intro { font-size: 1.15rem; color: var(--ink2); }
p { margin: 0 0 10px; }
ul { margin: 0 0 10px; padding-left: 22px; }
li { margin: 6px 0; }
.box { margin-top: 30px; padding: 16px 20px; border-radius: 14px; background: var(--verde-morbido); }
.lingue { display: flex; gap: 6px; flex-wrap: wrap; margin: 0 0 14px; }
.lingue a { font: 700 .8rem "JetBrains Mono", ui-monospace, monospace; padding: 4px 8px; border-radius: 6px; border: 1px solid var(--linea); color: var(--ink2); text-decoration: none; }
.lingue a[aria-current="true"] { background: var(--notte); color: #fde9b0; border-color: var(--notte); }
.invito { margin: 26px 0 0; padding: 14px 18px; border: 1px solid var(--linea); border-radius: 14px; background: var(--morbido); font-size: .95rem; }
.invito a { font-weight: 700; }
.piede { margin-top: 34px; padding-top: 14px; border-top: 1px solid var(--linea); font-size: .86rem; color: var(--ink2); }
a { color: var(--brace); }
@media print {
  @page { size: A4; margin: 16mm 16mm 18mm; }
  :root { --bg:#fff; --foglio:#fff; --ink:#1c2730; --ink2:#4f5c68; --linea:#e6dccb; --verde-morbido:#eaf5ed; }
  body { font-size: 10.5pt; }
  .barra { background: none; color: var(--ink); padding: 0 0 6mm; border-bottom: 1px solid var(--linea); }
  .barra .azioni, .lingue { display: none; }
  main { padding: 6mm 0 0; max-width: none; }
  h2 { break-after: avoid; } li, .box { break-inside: avoid; }
  .invito { display: none; }
  .piede a[data-torna], .piede a[data-torna] + br { display: none; }
}
"""

def corpo(blocchi):
    out = []
    for b in blocchi:
        if isinstance(b, tuple) and b[0] == "lista":
            out.append("<ul>" + "".join("<li>%s</li>" % x for x in b[1]) + "</ul>")
        else:
            out.append("<p>%s</p>" % b)
    return "".join(out)

# Indirizzo del sito, lingue, date, percorsi e nomi delle anteprime stanno in dati.py,
# insieme allo script che disegna le carte: così pagina e immagine non possono divergere.


def testata_social(lingua, g, titolo_pagina):
    """Le righe che decidono come appare il collegamento in WhatsApp, Facebook, LinkedIn e X."""
    url = SITO + percorso(lingua, g["id"])
    immagine = anteprima(lingua, g["id"])
    titolo = E(titolo_pagina)
    titoletto = E(g["titolo"])
    descrizione = E(g["breve"])
    return "\n".join([
        '<meta property="og:type" content="article">',
        '<meta property="og:site_name" content="Danilo D&#x27;Auria">',
        '<meta property="og:locale" content="%s">' % LOCALE[lingua],
        '<meta property="og:title" content="%s">' % titoletto,
        '<meta property="og:description" content="%s">' % descrizione,
        '<meta property="og:url" content="%s">' % url,
        '<meta property="og:image" content="%s">' % immagine,
        '<meta property="og:image:width" content="1200">',
        '<meta property="og:image:height" content="630">',
        '<meta property="og:image:type" content="image/jpeg">',
        '<meta property="og:image:alt" content="%s">' % titoletto,
        '<meta name="twitter:card" content="summary_large_image">',
        '<meta name="twitter:title" content="%s">' % titolo,
        '<meta name="twitter:description" content="%s">' % descrizione,
        '<meta name="twitter:image" content="%s">' % immagine,
    ])


def dati_guida(g, lingua):
    """I dati strutturati della guida: Article e BreadcrumbList.

    HowTo non c'è più: Google l'ha ritirato dai risultati il 13 settembre 2023, quindi il
    blocco non veniva letto da nessuno e pesava su ogni pagina. I passi restano nel testo,
    dove servono a chi legge.
    """
    url = SITO + percorso(lingua, g["id"])
    data = DATE.get(g["id"], AGGIORNATA_ISO)
    autore = {"@type": "Person", "name": "Danilo D'Auria", "url": SITO}
    articolo = {"@type": "Article",
                "headline": g["titolo"],
                "name": g.get("titolo_breve") or g["titolo"],
                "description": g["breve"],
                "image": [anteprima(lingua, g["id"])],
                "inLanguage": lingua,
                "datePublished": data,
                "dateModified": data,
                "author": autore,
                "publisher": {"@type": "Organization", "name": "Danilo D'Auria", "url": SITO},
                "mainEntityOfPage": {"@type": "WebPage", "@id": url},
                "isPartOf": {"@type": "WebSite", "name": "Danilo D'Auria", "url": SITO}}
    briciole = {"@type": "BreadcrumbList", "itemListElement": [
        {"@type": "ListItem", "position": 1, "name": "Danilo D'Auria", "item": SITO},
        {"@type": "ListItem", "position": 2, "name": "Guide gratuite", "item": SITO + "index.html#guide"},
        {"@type": "ListItem", "position": 3, "name": g["titolo"], "item": url}]}
    return {"@context": "https://schema.org", "@graph": [articolo, briciole]}

UI = {"marchio": "Danilo D'Auria · Guide gratuite", "sito": "← Sito", "stampa": "Stampa o salva in PDF",
         "label": "Guida gratuita · aggiornata a " + AGGIORNATA, "torna": "← Torna al sito e alle altre guide",
         "firma": "Guida di Danilo D'Auria · danilodauria.github.io · danilodauria.site@gmail.com",
         "licenza": "Testo con licenza Creative Commons BY-NC-SA 4.0: potete stamparla e condividerla liberamente, senza scopo di lucro, citando l'autore.",
         "invito": "Se vi è stata utile, il primo check-up è gratuito e senza impegno.",
         "prenota": "Prenotate il check-up", "pdf": "Scaricate la guida in PDF",
         "titolo": "Guide gratuite di Danilo D'Auria", "marca_titolo": "Danilo D'Auria", "piede_pdf": "Guide gratuite di Danilo D'Auria · danilodauria.github.io · CC BY-NC-SA 4.0",
         "salta": "Salta al contenuto"}
# I testi delle sei lingue, con la stessa forma: (interfaccia, guide).
LINGUE = {"it": (UI, GUIDE)}
for _lingua in CODICI:
    if _lingua != "it":
        LINGUE[_lingua] = carica(_lingua)

SCRIPT_TEL = """<script>
/* sul telefono e sul tablet ogni collegamento si apre in una nuova scheda */
(function () {
  if (!(/Android|iPhone|iPad|iPod|Mobile/i.test(navigator.userAgent) || (window.matchMedia && matchMedia("(pointer: coarse)").matches))) return;
  document.addEventListener("click", function (e) {
    var a = e.target.closest ? e.target.closest("a[href]") : null; if (!a) return;
    var h = a.getAttribute("href") || "";
    if (!h || h.charAt(0) === "#" || /^(mailto|tel|sms|javascript|data|blob):/i.test(h) || a.hasAttribute("download") || a.hasAttribute("data-lingua")) return;
    a.setAttribute("target", "_blank"); a.setAttribute("rel", "noopener");
  }, true);
})();
</script>"""

def pagina(l, g, UI):
    """L'HTML di una guida in una lingua: testi, meta per i social e dati strutturati."""
    su = "../" if l == "it" else "../../"
    pdf = su + "pdf/guide/" + ("" if l == "it" else l + "/") + g["id"] + ".pdf"
    sez = "".join("<h2>%s</h2>%s" % (E(t), corpo(bl)) for t, bl in g["sezioni"])
    lingue = " ".join('<a href="%s%s" lang="%s" hreflang="%s" data-lingua%s>%s</a>' % (su, percorso(x, g["id"]), x, x, ' aria-current="true"' if x == l else "", x.upper()) for x in LINGUE)
    alt = "\n".join('<link rel="alternate" hreflang="%s" href="https://danilodauria.github.io/%s">' % (x, percorso(x, g["id"])) for x in LINGUE)
    LD = json.dumps(dati_guida(g, l), ensure_ascii=False, indent=1).replace("</", "<\\/")
    return f"""<!doctype html>
<html lang="{l}">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>{E(g.get('titolo_breve') or g['titolo'])} · {E(UI.get('marca_titolo') or UI['titolo'])}</title>
<meta name="description" content="{E(g['breve'])}">
{testata_social(l, g, g.get('titolo_breve') or g['titolo'])}
<link rel="canonical" href="https://danilodauria.github.io/{percorso(l, g['id'])}">
{alt}
<script type="application/ld+json">{LD}</script>
<link rel="icon" href="{su}fenice.svg" type="image/svg+xml">
<link rel="manifest" href="{su}manifest.webmanifest">
<meta name="theme-color" content="#14232e">
<link rel="stylesheet" href="{su}fonti/fonti.css">
<style>{CSS}</style>
<body>
<a class="salta" href="#contenuto">{E(UI['salta'])}</a>
<header class="barra">
  <a class="marchio" href="{su}">{FENICE}<span>{E(UI['marchio'])}</span></a>
  <div class="azioni">
    <a href="{su}#guide" data-torna>{E(UI['sito'])}</a>
    <button type="button" class="pieno" onclick="window.print()">{E(UI['stampa'])}</button>
  </div>
</header>
<main id="contenuto" tabindex="-1">
  <p class="lingue">{lingue}</p>
  <p class="label">{E(UI['label'])}</p>
  <h1>{E(g['titolo'])}</h1>
  <p class="intro">{E(g['intro'])}</p>
  {sez}
  <p class="box">{E(g['box'])}</p>
  <p class="invito">{E(UI['invito'])} <a href="{su}#prenota">{E(UI['prenota'])}</a> · <a href="{pdf}" target="_blank" rel="noopener">{E(UI['pdf'])}</a></p>
  <p class="piede"><a href="{su}#guide" data-torna>{E(UI['torna'])}</a><br>{E(UI['firma'])}<br>{E(UI['licenza'])}</p>
</main>
<script src="{su}torna.js"></script>
{SCRIPT_TEL}
</body>
</html>
"""


def crea():
    """Scrive le pagine di tutte le lingue, guide/elenco.json e guide/piedi.json."""
    conta = 0
    for l, (UI, elenco) in LINGUE.items():
        if l != "it":
            os.makedirs(os.path.join(OUT, l), exist_ok=True)
        # Ogni lingua deve avere le stesse guide, nello stesso ordine: se una traduzione
        # ne salta una, qui si ferma invece di scrivere mezzo sito.
        assert [g["id"] for g in elenco] == [g["id"] for g in GUIDE], l
        for g in elenco:
            dest = os.path.join(OUT, g["id"] + ".html") if l == "it" else os.path.join(OUT, l, g["id"] + ".html")
            open(dest, "w", encoding="utf-8").write(pagina(l, g, UI))
            conta += 1

    json.dump([{"id": g["id"], "titolo": g["titolo"], "breve": g["breve"], "lingue": list(LINGUE)} for g in GUIDE],
              open(os.path.join(OUT, "elenco.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    json.dump({l: UI["piede_pdf"] for l, (UI, _) in LINGUE.items()}, open(os.path.join(OUT, "piedi.json"), "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    return conta


if __name__ == "__main__":
    print("guide create:", crea())
