# Migliorie proposte

English: [PROPOSTE.en.md](PROPOSTE.en.md)

La lista delle cose che si possono ancora migliorare, in ordine di priorità. Non è un elenco di
desideri: ogni voce ha un **codice fisso** (`A01`, `M01`, `B01`…), così si può citare in un
commit, in un avviso o in una discussione senza confonderla con un'altra.

**Come si tiene viva**

- Le voci **importanti** si fanno subito e passano tra le «Fatte», con data e commit; le altre
  restano aperte e **non si cancellano**: si spuntano (`[x]`) quando sono fatte e si spostano tra
  le «Scartate» con il motivo quando non servono più.
- Ogni consegna rilegge la lista e ripete le aperte, dalla priorità più alta; il controllo
  settimanale ne scrive il numero in «Per informazione».
- Chi contribuisce aggiunge una voce in coda alla sezione giusta, dopo aver controllato che non
  esista già (`CONTRIBUTING.md`).
- `python3 strumenti/proposte.py` elenca le aperte, leggendo ogni voce per intero (righe di
  continuazione comprese); `--controlla` esce rosso se un codice si ripete o se una voce non
  viene letta.

## Fatte

- [x] P01 Confronto tra il sitemap del repository e quello online: le pagine mai pubblicate
  finiscono tra le cose da fare per pubblicare, non restano invisibili (commit `ce6b7cf`).
- [x] P02 Conteggio completo delle pagine mancanti, con solo gli esempi tagliati a dieci; il
  totale di `--pubblicato` conta le pagine, non le righe del riepilogo (`9b421b4`, `44207bb`).
- [x] P03 La copia di riserva dei bandi dentro il codice della pagina segue `bandi.json`, con
  nome del file e riferimenti ricalcolati (`085b0b9`).
- [x] P04 Bando Erasmus+ 2027 completato con importo, scadenza e fonte ufficiale; tolti i due
  avvisi automatici doppioni (`5603e16`).
- [x] P05 Riquadro di invito e link al PDF in coda a tutte le guide, nelle sei lingue (`b4fe99b`).
- [x] P06 Link esterni riprovati con lo User-Agent di un browser, esclusioni spiegate con pagina
  e indirizzo (`e8edd4b`).
- [x] P07 Versione 1.0.0, changelog, linee guida per contribuire, politica di sicurezza e questa
  lista con il suo strumento di controllo (questa consegna).
- [x] P08 PDF delle guide rigenerati dai testi attuali, in tutte e sei le lingue: l'invito al
  check-up si stampa (senza il link che scarica il PDF stesso), 36 documenti e 80 pagine
  controllate una per una (questa consegna). Le impronte non dipendono più dai fine riga:
  «già aggiornate» vale anche su Windows, senza rifare tutto a ogni esecuzione.
- [x] P09 Controllo settimanale senza attese inutili: quando il sito risponde ma alcune pagine
  sono 404 non fa più tre tentativi da 40 secondi, aspetta solo se il sito non risponde affatto
  (questa consegna).
- [x] P10 Controllo degli script a ogni push: sintassi di tutti i `.py` di `strumenti/`, funzioni
  e costanti che gli altri script chiamano, e script citati dai robot che devono esistere davvero
  (`strumenti/controllo-script.py`, `.github/workflows/script.yml`, questa consegna).
- [x] P11 Pubblicate le **8 pagine** che rispondevano 404 (sei guide SPID, privacy, accessibilità) e
  i PDF con l'invito: prima le due storie del repository sono state fuse (56 commit locali sopra i
  37 che erano online), poi il push e la verifica sul sito vero (`5ffac98`).
- [x] A02 Verificati **Google Search Console** e **Bing Webmaster Tools** con
  `strumenti/seo/verifica.py` (meta tag in `index.html`, file `google….html` e `BingSiteAuth.xml`),
  dopo aver aggiunto alla home i tag `<head>` e `<body>` espliciti (`6fe869c`).
- [x] M02 Documentazione in inglese: `README.en.md`, `CONTRIBUTING.en.md` e `PROPOSTE.en.md`,
  con i numeri del README in inglese aggiornati da `strumenti/numeri-readme.py` (questa consegna).
- [x] M03 Pagina pubblica «Stato del sito» (`stato.html`): data ed esito dell'ultimo controllo,
  versione, progetti pubblicati, migliorie proposte aperte, frasi da tradurre e cose da sistemare o
  tenere d'occhio; la riscrive il controllo settimanale con `strumenti/stato.py` e il robot la salva
  (questa consegna).
- [x] M04 Alleggeriti `index.html` e la copia offline: CSS e codice grande tolti da `index.html` e
  messi in `stile.<impronta>.css` e `script.<impronta>.js` (da 269 KB a 111 KB), caratteri duplicati
  tolti (si usa `fonti/fonti.css`), tolti dalla copia offline i caratteri usati solo in stampa e i
  due file vecchi non più usati; copia offline da 885 KB a 751 KB in 30 voci; rimessa in funzione
  la copia di riserva di `notizie.py` dentro `script.<impronta>.js` (questa consegna).
- [x] M05 Accessibilità dei PDF: i 49 PDF del sito (profilo, guide in sei lingue, presentazione,
  lezione, volantino, biglietti, kit) escono ora etichettati da Chromium con titolo, autore, lingua,
  struttura, testo alternativo per immagini e codici QR, collegamenti e segnalibri;
  `strumenti/pdf/accessibile.py` sistema i metadati e porta i PDF a 1.7, `strumenti/pdf/accessibilita.py`
  controlla a ogni rigenerazione i requisiti PDF/UA di base e scrive `pdf/accessibilita-pdf.json`
  (49 su 49 a posto); non è la certificazione con veraPDF, i limiti sono scritti nella dichiarazione
  (questa consegna).
- [x] M06 I bandi chiusi di `bandi-archivio.json` (chiusi da più di quattro mesi) si vedono ora
  nella sezione «Bandi conclusi» sotto l'elenco, con titolo, ente, cosa finanzia, importo, data di
  chiusura e link alla fonte; la copia di riserva sta nel codice per quando manca Internet (questa
  consegna).
- [x] M07 Amazon: il controllo dei link esterni ora verifica anche quello del libro
  (`www.amazon.it`) come tutti gli altri. Il sito risponde 405 al HEAD, riprovato col GET,
  200 alla scheda del libro e 404 a un indirizzo inventato; tolto da `ESCLUSI`, che resta
  vuoto e pronto per un sito che un giorno rifiuterà anche il browser (questa consegna).
- [x] B03 Ricerca dentro bandi e offerte, e ricerca ripristinata: la finestra di ricerca
  (pulsante nella barra o Ctrl K) era stata persa per sbaglio nel passaggio M04 (dialogo, stile
  e codice non c'erano più); ora c'è di nuovo e in più trova ogni singolo bando (anche i chiusi
    in archivio) e ogni offerta e prodotto del calendario, con le frasi nuove in cinque lingue
  (questa consegna).
- [x] B02 Tema scuro a scelta: nella pagina iniziale un pulsante nella barra accanto a «A+» e
  all'alto contrasto sceglie chiaro o scuro e lo memorizza (`dd-tema`); senza scelta, e nelle
  altre pagine, il sito segue l'impostazione del dispositivo; la scelta si legge prima del foglio
  di stile, per non far lampeggiare la pagina; aggiornato il testo di `accessibilita.html`
    (questa consegna).
- [x] B04 Anteprime social generate da sole: il robot «Aggiorna il PDF» ora lancia anche
  `strumenti/social/anteprime.py` e salva `anteprime/` insieme a `pdf/` (con il controllo
  giusto anche per i file nuovi); `pdf.yml` ignora `anteprime/**` per non ripartire da sé; il
  messaggio di commit del robot diventa «PDF e anteprime aggiornati in automatico»
  (questa consegna).

## Priorità bassa e contributi della community

- [ ] B01 Nuove guide e nuove lingue, con le traduzioni in `i18n/fonti/` e le anteprime social.
- [x] B05 Corretto il paragrafo vecchio del README (italiano e inglese): non dice più che mancano
  da pubblicare le 8 pagine né cita la voce A01 inesistente; ora rimanda a `PROPOSTE.md` per le
  migliorie aperte. È il primo file che legge chi riprende il lavoro (questa consegna).
- [ ] B06 Controllo PDF/UA con uno strumento ufficiale (veraPDF), come limite già scritto nella
  dichiarazione di accessibilità: oggi i PDF sono etichettati ma non certificati. Richiede uno
  strumento esterno, quindi serve una decisione di Danilo.
- [ ] B07 Regola per tenere solo gli ultimi backup nella cartella Download: `consegna.py` li copia
  a ogni consegna e non ne toglie mai; `punto-di-ripristino.py` tiene già gli ultimi 10.
  Serve a non perdere tempo a cercare il backup giusto e a non occupare spazio.
- [ ] B08 `stato.html` più vicino alla realtà tra un controllo e l'altro: il numero delle migliorie
  aperte si allinea solo il lunedì (il 28/12 diceva 9 invece di 1). Si può ricalcolare quando
  cambia `PROPOSTE.md`, oppure scrivere nella pagina che il dato è del giorno del controllo.


## Scartate

- [x] S01 Scartata: contare gli indirizzi «citati nel testo» delle guide (tolto in `2583fdb`,
  non aggiungeva nessun collegamento vero).
- [x] S02 Scartata: escludere `account.microsoft.com` dai link esterni (non serve, il controllo
  riprova con lo User-Agent del browser e vede i 404 veri).
- [x] A03 Scartata (deciso il 28/12/2026): pubblicare un numero di telefono per la prenotazione.
  Resta solo l'email, già collegata a tutti i moduli e scritta nella privacy; nessun dato
  personale in più online, come chiede `HANDOFF.md`. `strumenti/controlla-pagine.py` ora
  segnala un numero di telefono o un link `tel:` aggiunto a una pagina.
