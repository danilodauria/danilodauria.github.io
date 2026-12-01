# Sicurezza

## Versioni seguite

La versione stabile è la **1.x** (oggi 1.0.0, vedi `CHANGELOG.md`). Le correzioni di sicurezza
vanno sulla versione corrente di `main`.

## Come segnalare un problema

Scrivi in privato a **danilodauria.site@gmail.com**, con oggetto «Sicurezza sito». Non aprire una
issue pubblica e non incollare token, chiavi o dati di clienti in una issue, in una pull request
o in un messaggio pubblico.

Se puoi, indica:

- l'indirizzo o il file interessato;
- cosa succede e come riprodurlo;
- quanto è grave per chi visita il sito.

Risposta entro **7 giorni**; se il problema è confermato, la correzione arriva appena possibile e
la persona che l'ha segnalato viene citata, se lo desidera.

## Cosa rientra

- La pagina, gli script in `strumenti/` e i robot in `.github/workflows/`.
- La service worker e la copia offline (`sw.js`).
- I moduli che compongono email o richieste nel browser (non c'è un server che riceve dati).
- I file pubblicati da GitHub Pages, compresi PDF e immagini.

## Cosa non rientra

- I siti dei progetti collegati (hanno i loro repository e le loro politiche).
- I servizi di terze parti (GitHub, Cal.com, GoatCounter, Gmail): si segnalano ai rispettivi
  fornitori.
- Problemi che richiedono un accesso fisico al computer di Danilo o dati che il sito non tratta.

## Impegni

- Nessun segreto nel repository: se ne trovi uno, segnalalo subito e non usarlo.
- Nessun dato personale di clienti o visitatori viene salvato dal sito.
- Le azioni di GitHub sono fissate a un'impronta, non a un'etichetta.
- Chi segnala in buona fede non verrà penalizzato.
