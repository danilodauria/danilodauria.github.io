# Cambiamenti

Le versioni del sito. Ogni voce dice cosa è cambiato per chi lo usa, non solo per chi lo
sviluppa.

## Dopo la 1.0.0 — 1 dicembre 2026

- **Sito portatile**: `strumenti/portatile.py` prepara un clone completo di danilodauria.github.io su un disco esterno (Hdd, Ssd o pendrive), con l'archivio zip del giorno e la sua impronta sha256, tre lanciatori (Windows, macOS, Linux) e un libretto di istruzioni in PDF impaginato dal programma stesso. Apre il sito dal disco con un server locale, dice quando su GitHub ci sono aggiornamenti e li applica, mantiene anche lo specchio (mirror) con verifica di rami/etichette, `git fsck` e pacchetto unico con impronta sha256, si installa come **una sola** attività giornaliera di Windows che aggiorna tutto (`--sincronizza`), copia tutto su un secondo disco. Funziona senza Internet e senza dipendenze. `strumenti/specchio.py` è stato assorbito in questo programma.
- PDF delle guide rigenerati dai testi attuali, in tutte e sei le lingue: l'invito al check-up
  gratuito ora compare anche in stampa, senza il link che scarica il PDF stesso (che su carta non
  serve). 36 documenti, 80 pagine.
- Controllo settimanale più rapido: non ripete più tre volte la stessa attesa quando il sito
  risponde ma mancano pagine da pubblicare; aspetta solo se il sito non risponde affatto.
- Controllo automatico degli script a ogni push: sintassi di tutti i `.py` di `strumenti/`,
  funzioni e costanti che gli altri script chiamano, ed esistenza degli script citati dai robot.
- Le impronte dei PDF delle guide non dipendono più dai fine riga: prima, su Windows, ogni
  esecuzione considerava tutte e 36 le guide da rifare, e anche il robot poteva rifarle senza
  motivo. Ora la stessa guida dà la stessa impronta su Windows e su Linux.
- Punti di ripristino: prima di un aggiornamento rischioso
  `strumenti/punto-di-ripristino.py --pubblica` salva una copia completa dei file in locale e
  un'etichetta su GitHub; l'aggancio `pre-push` (installato una volta per computer) salva una
  copia locale prima di ogni push. Il README spiega come ripartire da un altro PC con un clone.
- Robot «Sorveglianza»: a ogni push su `main` controlla che i commit siano di Danilo o del
  robot di GitHub Actions e che `LICENSE` e `LICENZA-CONTENUTI.md` restino al loro posto; se
  qualcosa non torna l'esecuzione diventa rossa e arriva un'email. Il README spiega anche come
  usare uno specchio locale per rimettere il repository e quali impostazioni GitHub bloccano le
  modifiche non autorizzate. Una volta a settimana il robot ricontrolla anche **tutti** i commit della storia, dal primo all'ultimo (non solo gli ultimi 200), e l'intero elenco dei file, comprese le licenze e l'assenza di file di segreti. Se la copia del repository è superficiale lo segnala e l'esecuzione diventa rossa: meglio un errore che un controllo a metà.
- Nella dichiarazione di accessibilità c'è una voce **Disclaimer**: contenuti informativi e non consulenza (salute, legge, fisco, denaro), strumenti «così come sono», errori e aggiornamenti, collegamenti esterni, prenotazioni e preventivi, nomi e marchi, limiti di responsabilità, con i diritti dei consumatori e i casi dell'art. 1229 del Codice civile lasciati intatti. È collegata dal piede della pagina iniziale.

## 1.0.0 — 1 dicembre 2026

Primo punto stabile: il sito è completo e verificato, pronto da distribuire appena le otto pagine
preparate qui saranno pubblicate (vedi `PROPOSTE.md`, voce A01).

**Cosa c'è**

- Una pagina principale in sei lingue, con ricerca interna, calcolatori, prenotazione del
  check-up, moduli che compongono l'email nel browser e copia offline installabile.
- Sei guide gratuite in sei lingue (36 pagine), con PDF, anteprime social, invito al check-up e
  dichiarazione di accessibilità; privacy e pagina 404.
- Bandi, offerte, progetti e novità aggiornati dai robot di GitHub Actions.
- Controlli automatici: link locali ed esterni, JSON, titoli, pesi, accessibilità, sicurezza,
  sitemap, sito pubblicato comprese le pagine mai pubblicate, e numeri del README.

**Verificato in questa versione**

- 48 pagine HTML, 41 PDF, 251 file; ogni pagina sotto 400 KB, copia offline circa 1,03 MB.
- `controlla-pagine.py`: tutto a posto (48 pagine, sitemap 47 indirizzi, 44 immagini social).
- `link-esterni.py`: 18 link distinti in 14 pagine, 1 sito escluso e spiegato (Amazon, 503).
- `sicurezza.py`: nessun accesso non consentito.
- `controllo-settimanale.py`: verde sui file; le 8 pagine non ancora servite online sono nel
  blocco «Da fare per pubblicare».

**Aggiunto**

- `CONTRIBUTING.md`, `SECURITY.md`, `PROPOSTE.md` e questo changelog.
- `strumenti/proposte.py`, che elenca le migliorie aperte e controlla i codici; il controllo
  settimanale ne riporta il numero.

**Limiti noti**

- Verifica Google e Bing non ancora registrata: mancano i due codici.
- Nessun numero di telefono: la prenotazione passa dall'email.

**Pubblicato il 1 dicembre 2026**

- Le otto pagine che rispondevano 404 (sei guide SPID, privacy, accessibilità) e i PDF delle guide
  con l'invito al check-up sono online, verificati sul sito vero.
- Prima della pubblicazione le due storie del repository sono state fuse: la linea preparata qui
  (56 commit) sopra i 37 commit che nel frattempo erano arrivati online. Struttura e contenuti del
  sito sono quelli pubblicati; in più arrivano documenti, pagine, guide con l'invito, PDF e i
  controlli automatici.
