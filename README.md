# danilodauria.github.io

English: [README.en.md](README.en.md)

Sito di presentazione di **Danilo D'Auria** — Tecnologia Gentile.

La pagina è una sola, `index.html`, e qui dentro c'è tutto quello che le serve: caratteri, traduzioni, dati, PDF. La tabella dice a cosa serve ogni file, così si trova subito quello da toccare.

## I numeri di oggi

Li scrive `strumenti/numeri-readme.py` rileggendo il repository, e il controllo settimanale li riallinea: questa tabella non invecchia da sola. Un giro a vuoto non cambia niente.

<!--NUMERI-->
| Cosa | Quanti |
|---|---|
| Pagine HTML | 66 |
| Guide gratuite | 6, in 6 lingue |
| Frasi del sito | 1246, tradotte per lingua: 1216 · 1216 · 1216 · 1216 · 1216 |
| Progetti pubblici | 14 |
| Peso di `index.html` | 115 KB |
| Script in `strumenti/` | 49 |
| Robot di GitHub Actions | 10 |
| File nel repository | 387 |
<!--/NUMERI-->

## Versione 1.0.0 — punto stabile (1 dicembre 2026)

Il sito è completo e verificato: una pagina in sei lingue, sei guide tradotte, PDF e anteprime social, copia offline e controlli automatici. Il codice è MIT, i contenuti CC BY-NC-SA 4.0. Da qui in avanti si distribuisce così.

| Cosa | Dove |
|---|---|
| Cosa è cambiato in questa versione | `CHANGELOG.md` |
| Come contribuire | `CONTRIBUTING.md` (italiano) · `CONTRIBUTING.en.md` (inglese) |
| Segnalare un problema di sicurezza | `SECURITY.md` |
| Migliorie proposte, con priorità e stato | `PROPOSTE.md` (italiano) · `PROPOSTE.en.md` (inglese) |

Il sito è pubblicato. Le migliorie ancora aperte sono elencate in `PROPOSTE.md` (codici B01, B06, B07, B08 e altre).

| File | Cosa contiene |
|---|---|
| `index.html` | La pagina completa (progetti, libro, servizi, Green-Tech, adesioni dei partner, bandi, domande frequenti, contatti) la ricerca nel sito (pulsante nella barra, oppure Ctrl K): guarda sezioni, bandi, offerte, PDF e il testo dentro le guide (che scarica alla prima apertura, nella lingua scelta), il tema chiaro o scuro a scelta (senza scelta segue il dispositivo), il testo grande e l'alto contrasto |
| `script.<impronta>.js` | Il codice della pagina (ricerca, lingue, test del computer, calcolatrici, prenotazione e moduli), tenuto fuori da `index.html`: il nome porta l'impronta del contenuto, così il browser può tenerlo in cache per sempre e il service worker lo prevede nella copia offline. Se cambia il codice, il file prende un nome nuovo (l'impronta è del contenuto); nella pagina i caratteri di sopra la piega hanno il `preload` |
| `stile.<impronta>.css` | Il foglio di stile della pagina (layout, colori, schede), tenuto fuori da `index.html` con lo stesso schema dello script: il nome porta l'impronta del contenuto, così il browser può tenerlo in cache per sempre e il service worker lo prevede nella copia offline; i caratteri restano in `fonti/fonti.css`. Se cambia lo stile, il file prende un nome nuovo |
| `404.html` | La pagina che GitHub Pages mostra quando un indirizzo non esiste: spiega cos'è successo e riporta le **sei guide** una per una, la **prenotazione del check-up**, l'email e la pagina iniziale, con una nota in inglese. Ha una `description` ma nessun `canonical` (non ha un indirizzo suo) e chiede ai motori di non elencarla; non compare nel sitemap |
| `accessibilita.html` | La dichiarazione di accessibilità: a quale livello punta il sito (WCAG 2.1 AA), cosa è stato controllato, i limiti che restano (PDF non certificati PDF/UA con un verificatore ufficiale, video di terze parti) e come segnalare un problema; in fondo c'è il **disclaimer** (contenuti informativi e non consulenza, strumenti «così come sono», limiti di responsabilità, diritti dei consumatori), collegato dal piede della pagina iniziale. È nel sitemap |
| `stato.html` | La pagina pubblica «Stato del sito»: data ed esito dell'ultimo controllo settimanale, versione del sito, progetti pubblicati, migliorie proposte aperte, frasi ancora da tradurre e cose da sistemare o da tenere d'occhio. La riscrive il controllo settimanale (`strumenti/stato.py`) |
| `privacy.html` | L'informativa privacy: chi è il titolare, cosa il sito non fa, i dati della prenotazione su Cal.com, le statistiche senza cookie con GoatCounter, gli altri fornitori (GitHub, Gmail), i cookie, per quanto tempo restano i dati e i diritti. È collegata dal piede della pagina iniziale e dalla dichiarazione di accessibilità, ed è nel sitemap |
| `video/seconda-vita-digitale.mp4` | Il video «Seconda vita digitale» (2 minuti e mezzo, 720×1280): la pagina lo scarica solo quando lo aprite (`preload="none"`) e mostra un segnaposto disegnato dentro la pagina (SVG, 0 byte di rete) invece di un'immagine: il JPEG `seconda-vita-digitale.jpg` (36 KB) resta solo per il libretto in PDF, che lo incorpora |
| `video/seconda-vita-digitale.vtt` | I sottotitoli in italiano del video (57 didascalie, righe entro 42 caratteri): li carica il lettore del browser, che li mostra con il pulsante «CC»; sotto il video c'è la trascrizione completa, scritta nella pagina |
| `bandi.json` | L'elenco dei bandi: la pagina lo rilegge a ogni apertura (LED verde) |
| `bandi-archivio.json` | I bandi chiusi da più di quattro mesi, spostati qui dal robot: la pagina li mostra nella sezione «Bandi conclusi» |
| `offerte.json` | Calendario delle offerte e prodotti da confrontare: le date ricorrenti (Black Friday, saldi, Prime Day…) si ricalcolano da sole ogni anno |
| `fenice.svg` | Il logo della fenice, usato anche come icona della scheda |
| `fonti/` | I caratteri del sito in `.woff2` (Young Serif, Atkinson Hyperlegible, JetBrains Mono) e `fonti.css`: si servono da qui, senza chiamare Google. **A schermo si scarica solo Atkinson Hyperlegible** (400 e 700, i due file in `preload`); Young Serif e JetBrains Mono stanno dentro `@media print { … }`, quindi li scaricano solo la stampa e i PDF (verificato: in stampa i cinque file tornano a caricarsi), mentre a schermo i titoli usano Georgia e le etichette il mono di sistema. Prima visita da telefono: da 47 richieste e 336,6 KB a 43 e 177,4 KB |
| `progetti.json` | I progetti e le loro versioni: lo aggiorna da solo ogni ora GitHub Actions (vale la versione più alta tra Release, etichette e package.json); in più la pagina, quando c'è linea, guarda subito su GitHub se è uscita una versione più nuova. Le **descrizioni dei progetti** vengono dai repository GitHub (la descrizione del repository): le copia il robot in questo file, quindi una correzione fatta a mano qui viene riscritta alla prima esecuzione |
| `strumenti/aggiorna-progetti.py` | Lo script che legge i repository di danilodauria su GitHub. Prima di scrivere controlla che ogni progetto compaia una volta sola: il quiz vecchio non deve tornare |
| `strumenti/versioni-schede.py` | Riallinea a `progetti.json` le versioni scritte dentro `index.html`: il badge di ogni scheda e la copia di riserva dell'elenco (`PROGETTI_SALVATI`), che si vede subito e anche senza rete. Lo lancia il robot dopo `aggiorna-progetti.py`, così non restano versioni vecchie |
| `strumenti/numeri-readme.py` | Rilegge il repository e riscrive la tabella «I numeri di oggi» qui sotto (pagine, guide, frasi per lingua, progetti, pesi, file): lo lancia il controllo settimanale, e se non è cambiato niente non tocca il file |
| `strumenti/stato.py` | Scrive `stato.html` con i dati dell'ultimo controllo settimanale: lo chiama `strumenti/controllo-settimanale.py`, e il robot lo salva quando cambia |
| `strumenti/versione-offline.py` | Calcola da sé la `VERSIONE` di `sw.js` dall'elenco dei file da tenere per l'offline: è l'impronta dell'elenco, quindi cambia quando cambia l'elenco e solo allora. Prima andava alzata a mano e ci si dimenticava. Lo lancia il robot subito dopo `versioni-schede.py` |
| `strumenti/link-esterni.py` | Controlla i **link esterni** delle pagine, guide comprese: li contatta una volta con l'intestazione di un visitatore normale e segnala quelli che non rispondono più (un 404 diventa una voce «Da fare» nell'avviso settimanale, con la pagina in cui si trova, invece di restare online). Gli indirizzi vanno scritti come veri collegamenti (`<a href>`): le parole che somigliano a un dominio dentro il testo non si cercano più, perché dopo che i due indirizzi utili delle guide sono diventati `<a>` quel ramo non aggiungeva più nessun URL (tolti `CITATO`, `EMAIL`, `NON_LINK` e `testo_visibile`). Prima di dichiarare morto un link riprova con lo **User-Agent di un browser vero**: account.microsoft.com chiude la connessione ai robot ma risponde normalmente nel browser, e così i suoi **404 veri** tornano visibili (prima l'esclusione li nascondeva). `ESCLUSI` resta per i pochi siti che rifiutano **anche** il browser, con il motivo scritto accanto: oggi è vuoto, perché Amazon, l'unico che c'era (rispondeva 503), risponde 405 al HEAD (riprovato col GET), 200 alla scheda del libro e 404 a un indirizzo inventato, e si controlla come gli altri. Quando un sito finisce in `ESCLUSI` si apre a mano quando cambia il link, e il resoconto dice ogni settimana quali restano fuori, **in quante pagine** (con «… e altre N» quando sono più di tre, invece di fermarsi a tre come se fossero tutte) e **con quale indirizzo** esatto. **Lo stesso elenco lo legge anche il controllo settimanale** per le fonti di bandi e offerte (`controllo-settimanale.py` carica questo file invece di tenerne una copia), così un sito che rifiuta i robot non compare tra le cose da fare da nessuna delle due parti. A mano: `python3 strumenti/link-esterni.py` |
| `strumenti/controlla-pagine.py` | Controlla link e file locali, file JSON, lunghezza dei titoli, caratteri presi da Google (devono restare in `fonti/`) e indirizzi del sitemap: a mano (`python3 strumenti/controlla-pagine.py`), dal robot settimanale, oppure sulle pagine davvero online con `--pubblicato`, che apre sitemap, pagine, fogli di stile e caratteri del sito e segnala quello che non risponde 200. Poi parte dal **sitemap del repository** e chiede al sito vero anche gli indirizzi che quello online non elenca: così una pagina **mai pubblicata** (non presente in nessun sitemap online) finisce tra le **cose da fare per pubblicare** invece di restare invisibile — è il caso delle sei guide SPID e di privacy e accessibilità, che online rispondevano 404 mentre il controllo diceva «allineato». Il confronto vive anche a mano: `--pubblicato` le elenca tra le «Da sistemare» e `--json` le restituisce nella voce `mancanti`. Tiene anche il **tetto al peso** (ogni pagina sotto 400 KB, la copia offline sotto 2 MB: se qualcuno rimette immagini dentro la pagina, il controllo diventa rosso), legge i **dati strutturati** (JSON-LD) di ogni pagina e segnala un blocco illeggibile o la **stessa offerta elencata due volte** — è il difetto del 20 offerte invece di 10, nato perché il listino si leggeva sia da `index.html` sia da `script.<impronta>.js`, e il JSON restava valido: `strumenti/seo/seo.py` ora lo evita alla radice, questo controllo lo riprende se torna — e verifica che ogni script di `strumenti/` e ogni robot porti la **firma dell'autore**, e che ogni anteprima social citata nei meta esista e ogni JPEG in `anteprime/` sia citato da una pagina. Segnala anche un numero di telefono o un link `tel:` aggiunto a una pagina: la prenotazione passa dall'email (A03) |
| `strumenti/controllo-script.py` | Compila tutti i `.py` di `strumenti/`, sottocartelle comprese, **senza eseguirli**, e controlla che esistano ancora le funzioni e le costanti che altri script chiamano (`controlla`, `controlla_pubblicato`, `esempi`, `ESCLUSI`, `leggi`…): se un nome cambia, il controllo settimanale si romperebbe in silenzio. Controlla anche che ogni script citato dai robot esista davvero. A mano: `python3 strumenti/controllo-script.py`; lo lancia `.github/workflows/script.yml` a ogni push |
| `strumenti/sicurezza.py` | Il controllo di sicurezza: segreti finiti per sbaglio nel repository, permessi dei robot, azioni di GitHub fissate a un'impronta, indirizzi che da un file dati potrebbero diventare comandi, versione del lettore PDF, lista offline del service worker, file privati che GitHub Pages servirebbe lo stesso. Con `--pubblicato` guarda anche il sito vero; esce rosso se c'è qualcosa da sistemare |
| `.github/workflows/progetti.yml` | L'aggiornamento automatico (ogni ora, e con il pulsante «Run workflow» nella scheda Actions) |
| `pdf/leggi.html` | Il lettore dei PDF per i telefoni: si apre in una nuova scheda (usa PDF.js 4.10.38, licenza Apache 2.0, in `pdf/pdfjs/`; la versione sta in `pdf/pdfjs/versione.txt`). Dopo un caricamento riuscito salva il documento nella copia locale del service worker, così senza rete mostra le pagine invece dell'avviso |
| `pdf/` | Il profilo in PDF, per lo schermo e da stampare: lo rifà da solo GitHub Actions (`.github/workflows/pdf.yml`) quando cambia il sito, quando cambiano i progetti e ogni giorno per i bandi |
| `guide/` | Le guide gratuite (backup, truffe, vendere o donare un dispositivo, password, PC più veloce, SPID/CIE/IO/PEC e firma digitale) in sei lingue: italiano in `guide/`, le altre in `guide/en/`, `guide/fr/`… Si scrivono in `strumenti/guide/crea-guide.py` (traduzioni in `strumenti/guide/guide_<lingua>.py`); i PDF li fa il robot in `pdf/guide/`. In coda a ogni guida c'è un riquadro discreto, tradotto nelle sei lingue, che invita al **check-up gratuito** (`../#prenota`) e linka il **PDF** della lingua (`pdf/guide/<lingua>/<guida>.pdf`): non compare nella stampa, dove i link non servirebbero |
| `strumenti/guide/dati.py` | Quello che le guide hanno in comune: indirizzo del sito, sei lingue, date di nascita delle guide (per `Article`), indirizzo della pagina e dell'anteprima social. Lo leggono `crea-guide.py` e `strumenti/social/anteprime.py`, così la pagina e la sua immagine non possono raccontare cose diverse |
| `pdf/Danilo_DAuria_volantino.pdf`, `pdf/Danilo_DAuria_biglietti.pdf` | Volantino A4 con linguette e biglietti da visita (10 per foglio): li rifà da solo il robot dei PDF (`strumenti/stampa/stampa.py`) con i prezzi del sito |
| `pdf/Kit_bandi_Danilo_DAuria.docx` / `.pdf` | Il kit per i bandi: scheda di progetto da adattare e lettera di adesione (`strumenti/kit/kit-bandi.py`) |
| `pdf/info.json` | Il numero di pagine dei PDF: il sito lo legge e lo mostra sempre giusto |
| `pdf/accessibilita-pdf.json` | L'esito del controllo automatico dei requisiti PDF/UA di base su tutti i 51 PDF del sito (struttura etichettata, lingua, titolo, autore, font incorporati, testo alternativo, segnalibri): lo scrive `strumenti/pdf/accessibilita.py` a ogni rigenerazione; se un PDF non passa, il robot dei PDF si ferma rosso |
| `strumenti/pdf/accessibile.py` | Mette nei PDF titolo, autore, argomento, parole chiave, lingua e titolo nella barra del lettore, e li porta alla versione 1.7; lo usano i generatori dei PDF (profilo, guide, presentazione, lezione, volantino, biglietti, kit) |
| `strumenti/pdf/accessibilita.py` | Controlla i requisiti PDF/UA di base di tutti i PDF e scrive `pdf/accessibilita-pdf.json`; non è la certificazione con veraPDF, ma il controllo automatico che tiene i PDF etichettati (lo lancia `.github/workflows/pdf.yml`) |
| `prenota.json` | I giorni e le fasce orarie proposti per prenotare il check-up: si cambia qui, senza toccare la pagina. La richiesta parte dall'email del cliente. Se si compila `link_prenotazione` con l'indirizzo https della pagina di prenotazione (per esempio Cal.com), sopra il modulo compare il pulsante «Scegliete giorno e ora»; lasciandolo vuoto resta soltanto la richiesta per email. Nessun numero di telefono nel sito: la prenotazione passa dall'email (deciso il 28/12/2026, A03) |
| `lezioni.json` | I prezzi delle **lezioni individuali** (a domicilio, pacchetto da 5, online, persona in più, km compresi): si cambiano i numeri qui e il sito li mostra da solo, anche il prezzo all'ora del pacchetto. Valori iniziali dalla media italiana (20–30 € l'ora) |
| `presentazione/` | La presentazione in aula, 25 slide in italiano (`presentazione/index.html`) e in inglese (`presentazione/en/index.html`): la scrive `strumenti/presentazione/esporta.py` dai dati veri del sito; barra con lingua, PDF, stampa e schermo intero; note del relatore col tasto n; nel piede la data dei dati. La rigenera il robot `.github/workflows/presentazione.yml`; `strumenti/presentazione/sfori.py` controlla che nessuna slide esca dallo schermo. Le copie di riserva locali stanno in `presentazione/backup/`, fuori da GitHub |
| `pdf/Danilo_DAuria_Presentazione.pdf`, `pdf/Danilo_DAuria_Presentazione_EN.pdf` | Il libretto della presentazione (A4 orizzontale, una slide per pagina, note del relatore comprese) per chi partecipa: lo rifà il robot dei PDF con `strumenti/pdf/presentazione-pdf.py` |
| `pdf/Danilo_DAuria_Lezione_IT.pdf` … `_RO.pdf` | La lezione in PDF, una slide per pagina A4 orizzontale, in tutte e sei le lingue: li rifà il robot dei PDF con `strumenti/pdf/lezione-pdf.py`, che controlla anche che nessuna slide sfori di pagina |
| `novita.json`, `feed.xml` | Le novità del sito e il feed (Atom): nuove versioni e nuovi progetti si aggiungono da sole ogni ora (`strumenti/novita.py`), con una sola voce per progetto all'ultima versione; le voci con `"a_mano": true` si scrivono a mano |
| `vetrine.json`, `strumenti/vetrine.py`, `vetrine/` | Le schede dei programmi nella home si aggiornano da sole: i **numeri** (schede, domande, capitoli…) seguono la tabella dei contenuti del README di ogni programma; se nel README compare una **sezione nuova**, la scheda riceve una riga «Novità della x.y.z» (una sola per scheda: la nuova sostituisce la vecchia, e dopo 90 giorni sparisce); quando esce una **versione nuova** la fotografia della scheda si rifà dalla pagina del programma e si salva in `vetrine/<nome>.jpg` (così la pagina non porta dentro mezzo megabyte di immagini in base64). `vetrine.json` ricorda sezioni viste e versione fotografata |
| `strumenti/notizie.py`, `.github/workflows/notizie.yml` | Ogni mattina ricontrolla **bandi** e **calendario delle offerte**: data di controllo sempre di oggi, scadenze lette dalle fonti quando mancano, **avvisi nuovi** presi dalle fonti ufficiali (entrano come «Segnalato» con il link; dopo 45 giorni escono se nessuno li completa), bandi chiusi da più di 120 giorni spostati in `bandi-archivio.json`, eventi delle offerte già finiti tolti. Aggiorna anche le copie di riserva dentro `script.<impronta>.js` (e, quando cambiano davvero, il nome del file e i riferimenti in `index.html` e `sw.js`). `fonti-viste.json` ricorda gli avvisi già visti |
| Sito «in casa» | Aperto dal GitHub di casa (`http://localhost:8080` o dall'indirizzo del PC in rete), la pagina tiene in casa i collegamenti: quelli a `danilodauria.github.io` diventano pagine locali, quelli a `github.com/danilodauria` vanno al GitHub di casa (porta 3000). I collegamenti ad altri siti, se manca Internet, mostrano un avviso con «Copia l'indirizzo» invece di una pagina d'errore. Su GitHub Pages non cambia niente |
| `sitemap.xml`, `robots.txt` | Per Google: l'elenco delle pagine in tutte le lingue. I dati strutturati nella pagina (persona, servizi con prezzi, libro) li scrive `strumenti/seo/seo.py` rileggendo la pagina stessa. Le domande frequenti restano nella pagina, visibili, ma senza `FAQPage`: Google ha ritirato quel tipo di dati dai risultati il 7 maggio 2026 |
| `anteprime/` | L'immagine che WhatsApp, Facebook, LinkedIn e X mostrano quando si condivide una guida: una per guida e per lingua, più una per l'informativa privacy e una per la dichiarazione di accessibilità (38 JPEG da 1200×630, circa 65 KB l'uno). Le disegna `strumenti/social/anteprime.py`, che ha i colori, i font e la fenice del sito, e prende titolo e presentazione dalle guide stesse: rigenerarle basta dopo aver cambiato un testo, e lo fa da solo il robot «Aggiorna il PDF» quando cambiano i contenuti. Ci sono anche le **sei carte della home** (`home-it.jpg` … `home-ro.jpg`) e il fondo su cui sono scritte (`home-sfondo.png`: la sfumatura e la fenice della carta storica, con le scritte cancellate) |
| `en/`, `fr/`, `es/`, `de/`, `ro/` | Le porte delle altre lingue: dieci righe l'una, con i meta e i dati per i social di quella lingua, che rimandano subito al sito tradotto (`/?lang=xx`). Servono perché GitHub Pages serve un solo `index.html` per `/?lang=en` e `/?lang=de` — la lingua la applica il JavaScript, che i robot dei social non eseguono. Le scrive `strumenti/social/anteprima-home.py`, insieme alle sei carte; sono `noindex`, non stanno nella sitemap |
| `strumenti/social/anteprime.py` | Rigenera le anteprime dopo aver cambiato un titolo o una descrizione: `--html` scrive le carte in `anteprime/_carte/`, `--rendi` le fotografa in JPEG con Chromium e Playwright (come i PDF). Il nome del file viene da `dati.anteprima`, la stessa funzione che scrive `og:image` nella pagina; le due carte delle pagine sole (privacy, accessibilità) sono nell'elenco `PAGINE`, in cima allo script. Lo lancia anche il robot «Aggiorna il PDF» a ogni giro (B04) |
| `strumenti/seo/verifica.py` | Registra i codici di verifica di Google Search Console e Bing Webmaster Tools: scrive il meta tag in `index.html` e il file che chiedono (`google….html`, `BingSiteAuth.xml`). `--stato` dice se i codici ci sono, dove sta la sitemap e se `robots.txt` la indica |
| `i18n/` | Il sito in inglese, francese, spagnolo, tedesco e rumeno. Le traduzioni si scrivono a mano in `i18n/fonti/<lingua>.tsv`, poi `python3 strumenti/i18n/componi.py`. Le frasi nuove ancora da tradurre restano in italiano e le segnala il controllo settimanale |
| `casi.json` | I casi reali «prima e dopo», solo con il consenso del cliente: si preparano con la scheda intervento |
| `scheda/` | La scheda intervento per il tecnico (danilodauria.github.io/scheda/): si compila sul posto, si stampa per il cliente, prepara il caso per il sito. Non è collegata dal sito |
| `cassetta/` | La cassetta degli attrezzi del tecnico (danilodauria.github.io/cassetta/), collegata dal piede della pagina iniziale: 20 script commentati in `cassetta/script/` per Windows (`.bat`), Linux Debian/Ubuntu e macOS (`.sh`), divisi per sistema e categoria; percorsi guidati «Ripara, Aggiorna, Ottimizza, Metti al sicuro» da spuntare e stampare; i comandi pronti di ChristITStick (WinUtil per Windows e LinUtil per Linux, con il pulsante «Copia»), suite e link ufficiali (WinUtil e LinUtil di christitus.com, Sysinternals, Hiren's, Debian, Ubuntu, SystemRescue, Clonezilla, GParted Live, Rescuezilla, Ventoy, Rufus, balenaEtcher, Homebrew, Apple); illustrazione `attrezzi.svg`, ZIP completo preparato nel browser, guida in PDF `pdf/Cassetta_attrezzi_tecnico.pdf` e Manuale dei comandi `pdf/Manuale_Comandi_Danilo_DAuria.pdf`; la pagina si salva nella copia offline (`sw.js`) |
| `strumenti/cassetta/` | `costruisci.py` rigenera `cassetta/index.html` e lo ZIP leggendo gli script veri (metadati nelle prime righe di ogni file); `guida-pdf.py URL_DEL_SITO` stampa la guida PDF con Chromium/Playwright e la etichetta per l'accessibilità |
| `strumenti/comandi/` | Il libro dei comandi in PDF: `comandi-pdf.py` legge i capitoli HTML in `libro/` (17 capitoli, tabelle con comando, spiegazione ed esempio), aggiunge copertina, apertura, licenze, sommario e quarta di copertina da `testi.py`, lo stile da `libro.css` e stampa `pdf/Manuale_Comandi_Danilo_DAuria.pdf` con Chromium/Playwright (etichettato per l'accessibilità); lo lancia `.github/workflows/pdf.yml` |
| `vista.html`, `torna.js` | Sul telefono i siti dei progetti si aprono con la barra del sito e il pulsante «← Sito» per tornare indietro |
| `manifest.webmanifest`, `sw.js`, `icone/` | Il sito installabile come app, che funziona anche senza Internet |
| `.github/workflows/controllo.yml` | Il controllo di ogni lunedì: link delle fonti e **link esterni delle pagine, comprese le guide** (e lo stesso elenco dei siti che bloccano i robot vale anche per le **fonti di bandi e offerte**, che così non finiscono tra le cose da fare solo perché rifiutano le richieste automatiche), bandi in scadenza, prezzi da rivedere, traduzioni mancanti, accessibilità (WCAG 2.1 AA con axe-core, `strumenti/accessibilita/controlla.py`) e il sito davvero online (`--pubblicato`): oltre a quello che il sitemap online elenca, confronta gli indirizzi del sitemap del repository con quelli che rispondono davvero, così le pagine mai pubblicate arrivano anche loro nell'avviso, in un blocco «Da fare per pubblicare» con i percorsi da pubblicare; riprova con calma per non prendere per guasto un ritardo di GitHub Pages. Se c'è qualcosa da fare apre un avviso nella scheda «Issues» (e GitHub manda un'email) |
| `.github/workflows/sicurezza.yml` | Il controllo di sicurezza a ogni push che tocca pagina, schede, JSON o robot, e ogni lunedì alle 06:13 UTC: non scrive niente, se trova qualcosa l'esecuzione diventa rossa e GitHub manda un'email |
| `anteprima.png` | L'immagine che compare quando si condivide il link su WhatsApp e social |
| `HANDOFF.md` | Il passaggio di consegne tra assistenti IA: regole comuni a tutti i repository, come scoprire i progetti (anche i futuri), cosa è dei robot e come proporre idee senza toccare ciò che funziona. Ogni repository ha poi il suo `AGENTS.md` che rimanda qui |
| `HANDOFF-REGISTRO.md` | Il registro dei passaggi tra assistenti IA, solo in aggiunta: una riga per ogni intervento, la più recente in fondo |
| `strumenti/punto-di-ripristino.py` | Crea un punto di ripristino prima di un aggiornamento rischioso: etichetta `punto-AAAAMMGG-HHMM` sul commit attuale, copia completa dei file (zip) nella cartella sorella `../punti-di-ripristino/` e, con `--pubblica`, etichetta anche su GitHub. Con `--installa-aggancio` mette l'aggancio `pre-push` in quel computer. Tiene le 10 copie più recenti |
| `strumenti/consegna.py` | A fine lavoro crea `aggiornamenti.bundle` con i commit nuovi dopo l'ultimo punto di ripristino, lo zip `backup-sito-AAAA-MM-GG-vN.zip` con tutti i file del commit, li copia nella cartella Download e stampa percorso, dimensione e sha256 di entrambi: così non serve scaricarli dalla chat. `--da COMMIT` cambia il punto di partenza, `--destinazione` la cartella |
| `strumenti/portatile.py` | Il sito portatile: un solo programma che prepara un clone completo del repository su un disco esterno (clone, archivio zip con impronta, lanciatori per Windows/macOS/Linux e libretto in PDF), apre il sito con un server locale su `127.0.0.1` anche senza Internet, controlla gli aggiornamenti su GitHub e li applica, mantiene anche lo specchio (mirror) con verifica di riferimenti, `git fsck` e pacchetto unico con impronta sha256, si installa come una sola attività giornaliera di Windows che aggiorna tutto (`--installa`), copia tutto su un secondo disco (`--copia`). Il libretto lo impagina da sé, senza browser |
| `strumenti/agganci/pre-push` | L'aggancio che salva una copia locale prima di ogni push: lo installa `strumenti/punto-di-ripristino.py --installa-aggancio`, una volta per computer. Non blocca mai il push |
| `strumenti/sorveglianza.py` | Il controllo del robot «Sorveglianza»: autore e committente di ogni commit devono essere Danilo o il robot di GitHub Actions, e le due licenze devono restare al loro posto. A mano: `python3 strumenti/sorveglianza.py` (senza evento di push controlla solo le licenze) |
| `.github/workflows/sorveglianza.yml` | Il robot che a ogni push su `main` esegue `strumenti/sorveglianza.py`: se trova un commit di un autore non riconosciuto o una licenza mancante, l'esecuzione diventa rossa e GitHub manda un'email |
| `.github/workflows/sito-online.yml` | Il robot del sito online, ogni giorno alle 06:29 UTC: esegue `strumenti/sito-online.py` e controlla che pagina iniziale, sitemap, feed, manifest, service worker, dati, guide, cassetta, scheda, lezione, presentazione, porte delle lingue e PDF rispondano davvero. Se qualcosa non risponde apre o aggiorna un avviso nella scheda «Issues» (e GitHub manda un'email); se è tutto a posto lo chiude. Non scrive nel repository |
| `README.md` | Questa mappa: a cosa serve ogni file, cosa scrivono i robot, i numeri delle pubblicazioni |

## Lavorare da un altro PC e punti di ripristino

La copia che conta è quella su GitHub: ogni computer ne tiene una sua, uguale. Se un PC è spento
o lontano, si riparte da un altro con un clone, e prima di chiudere una sessione si pubblica
(`git push`), così il lavoro non resta solo su quel computer. È quello che è mancato il 1°
dicembre 2026: i commit erano stati pubblicati, ma sul secondo PC non c'era il clone.

Su un computer nuovo (serve Git):

```bash
git clone https://github.com/danilodauria/danilodauria.github.io.git sito
cd sito
python strumenti/punto-di-ripristino.py --installa-aggancio
```

L'ultimo comando mette in `.git/hooks/pre-push` un aggancio che, a ogni push, salva prima una
copia completa dei file (zip) nella cartella sorella `punti-di-ripristino/` (tiene i 10 più recenti). Vale
per quel computer: va rifatto una volta su ogni PC.

Prima di un aggiornamento rischioso si crea un punto di ripristino:

```bash
python strumenti/punto-di-ripristino.py --pubblica
```

Crea l'etichetta `punto-AAAAMMGG-HHMM` sul commit attuale, una copia completa dei file (zip) in
`../punti-di-ripristino/` e, con `--pubblica`, manda l'etichetta su GitHub: il punto resta anche
online. Per tornare indietro:

```bash
unzip ../punti-di-ripristino/punto-AAAAMMGG-HHMM.zip -d sito-ripristino
```

Le etichette online si vedono in GitHub → Tags; da lì si può anche creare una Release. Lo stesso
schema vale per gli altri repository: repository su GitHub, un clone per computer, un punto di
ripristino prima delle modifiche rischiose.

## Se qualcuno modifica il repository senza permesso

La copia locale serve, ma dipende da **come** è fatta. Un clone normale (`git clone`) porta solo
il ramo `main`: basta per rimettere i file, non per i rami e le etichette. Uno **specchio**
(`git clone --mirror`) porta tutto e permette di rimettere il repository com'era:

```bash
git clone --mirror https://github.com/danilodauria/danilodauria.github.io.git sito.git
# se qualcosa va storto, dal computer dove sta lo specchio:
git -C sito.git push --mirror https://github.com/danilodauria/danilodauria.github.io.git
```

`--mirror` sovrascrive i riferimenti sul remoto e cancella quelli che nello specchio non ci sono:
si usa solo quando si è sicuri che lo specchio sia la copia buona. Per rimettere solo `main`:
`git push --force-with-lease origin main`, dopo aver controllato il commit giusto. Lo specchio va
tenuto fuori dal repository, su un disco o un computer diverso, e aggiornato con
`git -C sito.git remote update`.

**Prevenire** (impostazioni GitHub, non codice):

- verifica in due passaggi sull'account, password lunga e unica;
- un *ruleset* sul ramo `main` che blocca force push e cancellazione e chiede una pull request,
  con un'esenzione per i robot di GitHub Actions (altrimenti non possono aggiornare il sito);
- token e chiavi con il minimo permesso, rinnovati; ogni tanto controllare deploy key, webhook e
  applicazioni OAuth autorizzate;
- il registro di sicurezza di GitHub (Security log) per vedere accessi e modifiche.

**Il robot «Sorveglianza»** (`.github/workflows/sorveglianza.yml`) parte a ogni push su `main`:
controlla che autore e committente di ogni commit siano Danilo o il robot di GitHub Actions e
che in tutto l'elenco dei file `LICENSE` e `LICENZA-CONTENUTI.md` ci siano ancora con la licenza
giusta e non compaia nessun file di segreti (`.env`, `.dev.vars`). Una volta a settimana, e
quando lo lanci a mano, ricontrolla anche tutti i commit della storia, dal primo all'ultimo: se la
copia del repository è superficiale (clone senza storia completa) lo dice e diventa rosso, invece
di controllare in silenzio solo un commit. Se qualcosa
non torna l'esecuzione diventa rossa e GitHub manda un'email. Non scrive niente, non tocca il
sito e non è un controllo obbligatorio: non può bloccare un push né una pubblicazione.

**Licenze.** Il codice è MIT (`LICENSE`), i contenuti sono CC BY-NC-SA 4.0
(`LICENZA-CONTENUTI.md`). Chi scarica può usare, modificare e ridistribuire il codice secondo la
MIT, tenendo avviso di copyright e licenza; i contenuti si possono condividere e adattare solo
con attribuzione, non per uso commerciale e con la stessa licenza. Una licenza non "blocca" chi
non la rispetta: è il permesso che concediamo, e il robot controlla che resti scritto qui.

**Limite onesto.** Un robot dentro lo stesso repository può essere spento da chi ha i permessi di
amministratore. La difesa vera è nelle impostazioni sopra e una copia offline che l'attaccante
non può raggiungere.

## I tre robot

Tre robot di GitHub Actions si occupano del sito da soli. Ognuno scrive **solo i propri file**, e nessuno rifà partire sé stesso: così i robot non si pestano i piedi e non si accendono a vicenda all'infinito.

| Robot | Quando parte | Cosa fa | Cosa scrive |
|---|---|---|---|
| **Aggiorna i progetti** (`.github/workflows/progetti.yml`) | ogni ora (al minuto 17), con il pulsante «Run workflow» della scheda Actions, e a ogni modifica del sito su `main` | legge i repository pubblici di danilodauria e le versioni, aggiorna le Novità e il feed, riallinea le versioni dentro `index.html` (badge delle schede e copia di riserva `PROGETTI_SALVATI`) | `progetti.json`, `novita.json`, `feed.xml`, `index.html`, la `VERSIONE` in `sw.js` — e solo se qualcosa è davvero cambiato |
| **Aggiorna il PDF** (`.github/workflows/pdf.yml`) | dopo ogni modifica del sito su `main`, dopo ogni esecuzione del robot dei progetti, e ogni giorno alle 05:47 UTC | rifà profilo, guide, presentazione, lezione in sei lingue, volantino e biglietti da visita con i caratteri di `fonti/`, poi conta le pagine dei documenti, e rigenera le anteprime social con Chromium e Playwright | `pdf/` e `anteprime/` — e solo se i contenuti sono cambiati; il pulsante manuale ha l'opzione per rifare tutto comunque |
| **Controllo settimanale** (`.github/workflows/controllo.yml`) | ogni lunedì alle 06:23 UTC, oppure a mano | cerca le frasi ancora da tradurre, controlla l'accessibilità con axe-core, poi link e file locali, link esterni delle pagine e delle guide, bandi in scadenza, prezzi da rivedere e il sito davvero online | `i18n/it.json`, `i18n/mancanti.json` e i numeri del `README.md` quando cambiano; `stato.html` a ogni giro; scrive nella scheda «Issues» con l'elenco delle frasi da tradurre |

C'è anche un quarto controllo, che non scrive niente e per questo non sta nella tabella dei tre robot: `.github/workflows/sicurezza.yml` esegue `strumenti/sicurezza.py` a ogni push che tocca la pagina, le schede, i JSON, il service worker o i robot, e ogni lunedì alle 06:13 UTC. Cerca segreti finiti per sbaglio, permessi troppo larghi, azioni di GitHub fissate a un'etichetta invece che a un'impronta del commit, indirizzi che da un file dati potrebbero diventare `javascript:`, il lettore PDF da aggiornare, la lista offline del service worker (sw.js) e file privati che GitHub Pages servirebbe lo stesso. Se trova qualcosa l'esecuzione diventa rossa e GitHub manda un'email; a mano si lancia con `python3 strumenti/sicurezza.py --pubblicato`.

Allo stesso modo `.github/workflows/script.yml` non scrive niente e non sta nella tabella: a ogni push esegue `strumenti/controllo-script.py`, che compila tutti i `.py` di `strumenti/` e verifica le funzioni chiave, così una svista su uno script si scopre subito invece che il lunedì dopo.

Come si tengono separati: il robot dei progetti non riparte quando cambiano i suoi quattro file, e quello dei PDF non riparte quando cambia `pdf/` o `anteprime/` o quando cambia solo una versione in `index.html`. Per questo un commit di un robot non ne risveglia un altro.

**Cosa scrivono e cosa non toccano.** Il robot dei progetti scrive solo `progetti.json`, `novita.json`, `feed.xml`, i numeri di versione dentro `index.html` e la `VERSIONE` dentro `sw.js`; quello dei PDF scrive solo `pdf/` e `anteprime/`; il controllo settimanale scrive solo `i18n/it.json`, `i18n/mancanti.json` e `README.md` (la tabella dei numeri) quando cambiano, e `stato.html` a ogni giro, e apre un avviso nella scheda Issues — e i tre che scrivono lo fanno solo quando il contenuto è davvero cambiato. Non toccano mai testi, grafici, guide, `fonti/` né il resto dei file: se qualcosa non torna si fermano rossi, non correggono da soli.

**Il quiz una volta sola.** «Il Grande Quiz dell'Informatica» esiste in due repository: quello buono (`grande-quiz`) e una copia vecchia (`Quiz-Interattivo-Terminale-Fenice-OS`), che è lo stesso programma. La copia sta nell'elenco `ESCLUSI` dentro `strumenti/aggiorna-progetti.py`, e prima di scrivere `progetti.json` il robot controlla cinque cose: che nessun nome escluso sia ricomparso, che i quiz elencati siano uno solo, e che due progetti non portino allo stesso indirizzo, non abbiano lo stesso titolo e non abbiano la stessa descrizione (spazi e maiuscole non contano, e i campi vuoti sono esclusi dal confronto). Se una di queste non torna non scrive niente e l'esecuzione diventa rossa nella scheda Actions: il doppione si vede subito, invece di finire online.

**Chi può spostare `main`.** Tutti e tre i robot scrivono sul ramo: «Aggiorna i progetti» (commit su `progetti.json`, `novita.json`, `feed.xml`, `index.html`, `vetrine/` e `sw.js`), «Aggiorna il PDF» (commit su `pdf/` e `anteprime/`) e «Controllo settimanale» (commit su `i18n/it.json`, `i18n/mancanti.json` e `README.md`, solo quando cambiano). I tre che scrivono riprovano tre volte, con `git pull --rebase` fra un tentativo e l'altro, quindi il peggio che può capitare al tuo push è di essere rifiutato con `fetch first`: non si perde niente, si riprova. Se mentre spedisci un pacchetto non vuoi che pubblichino, metti la variabile `PACCHETTO_IN_ARRIVO` a `1` (Settings › Secrets and variables › Actions › Variables) prima del push e riportala a `0` appena hai finito: i robot lavorano lo stesso, ma saltano il passo che salva, e nel log compare un avviso che lo dice. Non dimenticare lo `0`: finché è a `1` il sito non si aggiorna da solo.

Il controllo settimanale non tocca il repository: se trova qualcosa apre un avviso nella scheda Issues con l'etichetta `controllo` (e GitHub manda un'email), lo aggiorna alla settimana dopo, e lo chiude da solo quando è tutto a posto. Il sito online lo guarda con qualche minuto di pazienza, riprovando, per non scambiare per guasto un ritardo di GitHub Pages; il resoconto comincia con una riga che dice a colpo d'occhio se il sito online è allineato a quello preparato qui.

Le ore sono UTC: in inverno in Italia sono un'ora più tardi (06:17, 06:47, 07:23), in estate due. Il registro di ogni esecuzione, con l'uscita di ogni passo, è nella scheda Actions del repository; da lì ogni robot si può anche lanciare a mano.

## Quando il push non parte dalla sandbox

A volte il lavoro viene preparato in un ambiente che non ha il token di GitHub: i commit restano lì e non possono uscire. In quel caso si porta tutto online con un **pacchetto** (`git bundle`), un file unico che contiene solo i commit nuovi.

1. Scarica il pacchetto `aggiornamenti.bundle` dal pannello della chat e mettilo dove ti è comodo. Accanto trovi la **copia di riserva** dell'ultima versione funzionante, con data e versione nel nome: `backup-sito-AAAA-MM-GG-vN.zip` (N = numero di commit dal punto di partenza). Il `.zip` serve a ripartire da lì se qualcosa va storto; il `.bundle` è quello che porta online i commit nuovi.
2. Nella copia del repository sul tuo computer, con il **percorso assoluto** del pacchetto:

   ```bash
   cd /percorso/del/sito
   git checkout main
   git status --short                      # non deve stampare niente
   git log --oneline -1                    # il commit da cui parte il pacchetto
   git bundle verify /percorso/aggiornamenti.bundle
   git pull /percorso/aggiornamenti.bundle main
   ```

   Il `verify` deve elencare due riferimenti — quello **contenuto** (l'ultimo commit) e quello **richiesto** (il punto di partenza) — senza segnalare errori. In Git Bash compare anche la riga «is okay»; su Windows con PowerShell può non comparire, e allora vale il codice di uscita: se non stampa errori, il pacchetto è buono. Se la tua copia è più indietro del punto richiesto, prima `git pull origin main`, poi riparti da qui.
3. Guarda l'esito del pull: deve comparire `Fast-forward`. Se invece leggi `merge made by`, hai commit tuoi in locale: fermati e sistemali prima di portare online, perché si sta unendo storia diversa.

4. Porta online e confronta i due lati:

   ```bash
   for prova in 1 2 3; do                 # se un robot ha appena scritto, si riprova
     git push origin main && break
     git pull --rebase origin main
     sleep 10
   done
   git fetch origin
   git log --oneline origin/main -1        # lo stesso commit che hai in locale
   ```

5. Aspetta un minuto o due che GitHub Pages pubblichi, poi controlla il sito vero:

   ```bash
   curl -s -o /dev/null -w '%{http_code}\n' 'https://danilodauria.github.io/fonti/fonti.css?v=1'
   python3 strumenti/controlla-pagine.py --pubblicato
   ```

   Il primo comando deve dire `200`: è il modo più rapido per sapere se il sito è già la versione nuova, perché quel foglio arriva con i caratteri. Il secondo deve finire senza voci sui caratteri presi da Google.

Due cose fanno perdere tempo: il percorso **relativo** del pacchetto (dopo un `cd` punta altrove, e il pull fallisce con un messaggio poco chiaro) e il push rifiutato con `! [rejected] ... fetch first`, che il giro di ripetizioni del punto 4 risolve da solo. Dopo un `git pull --rebase` i tuoi commit hanno impronte nuove: il pacchetto vale per la copia da cui l'hai preso, non per una seconda macchina. Nessun segreto va salvato sulla macchina: al push git chiede utente e token una volta sola, e il portachiavi di sistema se li ricorda. Se su Windows `git` non risponde («Termine 'git' non riconosciuto»), non serve installare niente: GitHub Desktop ne porta uno suo in `%LOCALAPPDATA%\GitHubDesktop\app-<versione>\resources\app\git\cmd\git.exe`, e lo si chiama con il percorso completo.

## Il primo push dell'8 novembre 2026 (i caratteri)

Il push che ha portato online i caratteri ospitati è arrivato la sera dell'8 novembre 2026, fatto dal computer di Danilo col pacchetto perché la sandbox non ha il token: **16 commit** da `3098d6f` a `818fdb7`, 67 file, `988 insertions(+), 166 deletions(-)`. Subito dopo i robot hanno aggiunto i loro due, «Progetti aggiornati in automatico» e «PDF aggiornato in automatico». Il sito vero, misurato prima e dopo:

| Cosa | Prima del push | Dopo il push |
|---|---|---|
| `fonti/fonti.css` | 404 | **200** |
| File di caratteri raggiungibili | 0 su 12 | **12 su 12** |
| Pagine che prendono i caratteri da Google | 36 | **0** |
| Progetti in `progetti.json` | 8, con il quiz vecchio | **7, senza** |
| Titoli più lunghi di 70 caratteri | 30 | **0** |
| Voci «Da sistemare» in `controlla-pagine.py --pubblicato` | 11 | **0** |

Il controllo del sito pubblicato, rifatto appena GitHub Pages ha servito la versione nuova, chiude con «Tutto a posto»: nessun riferimento a Google in 37 pagine e 3 fogli di stile, titoli tutti entro il limite, 12 file di caratteri raggiungibili.

Per aggiornare solo i bandi o le offerte basta modificare `bandi.json` o `offerte.json`: la pagina non va toccata.

Statistiche senza cookie con GoatCounter (codice «danilodauria»): danilodauria.goatcounter.com.

I nuovi progetti pubblicati su GitHub compaiono da soli nella sezione «Gli altri progetti» e nelle «Novità», e i numeri di versione delle schede si aggiornano da soli.

## Il riquadro delle adesioni

Dentro la sezione `#green-tech` («Hub Green-Tech», subito dopo «Chi sono») c'è un riquadro per raccogliere le adesioni dei partner (`<form id="adesioni">`): nome e cognome, email, dove (quartiere o città), che tipo di partner (8 voci nella tendina: «Scegli…» più sette tipi), cosa si può offrire, e la casella del consenso con l'informativa apribile «Come tratto i dati». In tutto 11 elementi con un id `ad-*`, più il riquadro con il messaggio composto e i pulsanti «Prepara la richiesta», «Apri l'email», «Copia il messaggio».

Il modulo non ha un server: la richiesta si compone nel browser e parte dall'email di chi scrive, come per la richiesta di preventivo. Il sito non salva niente e non mette i dati nell'indirizzo — se lo script della pagina non è ancora partito, il modulo ha un ripiego (`action="mailto:…"`) che apre l'email invece di fare un invio normale con i campi nella barra degli indirizzi. Il testo che si compone resta in italiano; etichette, consenso, informativa e messaggi d'errore sono tradotti.

Per il modulo sono state tradotte **23 frasi nuove per lingua**: il sito passa così a **963 frasi** in ognuna delle sei lingue (`it, en, fr, es, de, ro`), e `python3 strumenti/i18n/componi.py` chiude con «errori: 0». Le frasi si scrivono in `i18n/fonti/<lingua>.tsv`: niente cifre, perché il motore le trasforma in segnaposto (`{n0}`) e la chiave non corrisponderebbe più — per questo l'informativa dice «come previsto dal GDPR» invece di citare l'articolo.

## Il secondo push dell'8 novembre 2026 (Green-Tech e adesioni)

Il secondo push della giornata ha portato online la sezione e il riquadro: **5 commit** da `04eff18` a `698d74d`, **14 file**, `707 insertions(+), 2 deletions(-)`. Qualche minuto dopo il robot dei PDF ha aggiunto il suo `935b154` «PDF aggiornato in automatico», rifacendo profilo e profilo da stampa (303 righe cambiate, impronta del contenuto `87edc232…` → `03e09601…`); il profilo ora pesa 888 088 byte.

| Cosa | Prima del push | Dopo il push |
|---|---|---|
| Sezioni della pagina | 18 | **19**, con `#green-tech` |
| Voci di menu che portano a Green-Tech | 0 | **2** (desktop e telefono) |
| Modulo delle adesioni | assente | **presente**: 11 elementi `ad-*`, 8 voci nella tendina |
| Frasi per lingua | 914 | **963** in tutte e sei |
| Service worker | `dd-2026-11-07a` | **`dd-2026-11-08a`** |
| Profilo in PDF | 20 pagine, testo vecchio | 20 pagine, testo nuovo |
| Indirizzi nel sitemap | 39 | **39**, tutti con la loro pagina |

Controllato sulla pagina vera dopo la pubblicazione: `index.html` da 779 123 byte, con sezione, modulo, consenso e menu; le sei lingue servite da GitHub Pages con 963 frasi ciascuna; service worker nuovo; `pdf/info.json` a 20/1/2/4 pagine; `controlla-pagine.py` chiude con «Tutto a posto». I PDF rigenerati l'8 novembre alle 22:38 contengono il testo nuovo, con impronta diversa dalla precedente; il robot rifà solo ciò che cambia, quindi volantino, biglietti e kit sono quelli di prima — il loro contenuto non è cambiato.

Testi e grafica © 2026 Danilo D'Auria, CC BY-NC-SA 4.0 · codice MIT.
