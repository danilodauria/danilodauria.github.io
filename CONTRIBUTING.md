# Come contribuire

Grazie per l'interesse. Questo è il sito di **Danilo D'Auria — Tecnologia Gentile**: una pagina
statica, senza database e senza server, che deve restare veloce, accessibile e leggibile anche
senza Internet.

## Licenze

- **Codice** (HTML, CSS, JavaScript, script Python): [MIT](LICENSE).
- **Testi, logo, immagini e grafica**: [CC BY-NC-SA 4.0](LICENZA-CONTENUTI.md) — citare l'autore,
  niente uso commerciale, stessa licenza per le opere derivate.
- I programmi mostrati nelle schede hanno ognuno la propria licenza.

Contribuendo accetti che il tuo contributo sia distribuito con queste licenze.

## Cosa serve

- **Python 3.12** e nient'altro per i controlli: gli script usano solo la libreria standard.
- **Chromium/Playwright** solo per rigenerare PDF e anteprime social (`strumenti/pdf/`,
  `strumenti/social/`), non per lo sviluppo normale.
- Nessun `npm install`, nessun build: si modifica un file e si apre il sito.

## Come si lavora

1. Apri una proposta o segnala un problema. Le idee di miglioramento si aggiungono a
   `PROPOSTE.md` nella sezione giusta, con un codice nuovo (`A…`, `M…`, `B…`).
2. Fai un ramo tuo (`git switch -c miglioria-breve`) e commit piccoli, con messaggi a una riga
   in italiano che dicono **perché** cambia qualcosa.
3. Non inserire segreti, token, indirizzi privati o dati di clienti. Se ne trovi uno, scrivi a
   `danilodauria.site@gmail.com` e non aprire una issue pubblica (`SECURITY.md`).
4. Apri una pull request spiegando cosa cambia e quali controlli hai fatto.

## Controlli prima di una pull request

```bash
python3 strumenti/controlla-pagine.py      # link e file locali, JSON, titoli, pesi, sitemap
python3 strumenti/link-esterni.py          # link esterni delle pagine (circa un minuto)
python3 strumenti/sicurezza.py             # segreti, permessi, robot, lista offline
python3 strumenti/numeri-readme.py         # allinea i numeri del README
python3 strumenti/proposte.py --controlla  # codici della lista senza doppioni
```

Per il sito davvero online: `python3 strumenti/controlla-pagine.py --pubblicato` (o
`--pubblicato --json`). Se hai toccato `bandi.json` o `offerte.json`, lancia
`python3 strumenti/notizie.py --senza-rete` per riallineare la copia di riserva nel codice della
pagina; se hai toccato il codice o lo stile, il file prende un nome nuovo e i riferimenti in
`index.html` e `sw.js` vanno aggiornati insieme.

## Regole di casa

- **Solo libreria standard** negli script Python, salvo i casi già in uso (Playwright per PDF e
  anteprime).
- **Niente Google Fonts**: i caratteri stanno in `fonti/` e si servono da lì.
- **Peso**: ogni pagina sotto 400 KB, la copia offline sotto 2 MB. Il controllo diventa rosso se
  qualcuno rimette immagini dentro la pagina.
- **Accessibilità**: WCAG 2.1 AA, testo grande, contrasto, navigazione da tastiera, `alt` utili.
  Se aggiungi un elemento interattivo, prova anche a 390 px di larghezza.
- **Le guide** si generano con `strumenti/guide/crea-guide.py`; non si modificano a mano.
- **README = mappa**: ogni file nuovo ha la sua riga che dice a cosa serve.
- **La firma dell'autore** resta in testa agli script e ai robot.
- **Un cambiamento, un motivo**: niente refactor non richiesti insieme a una correzione.

## Idee, dubbi, tempi

Le priorità stanno in `PROPOSTE.md`; le cose importantissime si fanno subito, le altre restano in
lista e non si perdono. Non c'è una scadenza: meglio una modifica piccola e verificata che una
grande e incerta.
