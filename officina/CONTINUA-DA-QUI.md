# Continuare il lavoro da qualsiasi PC

Questa guida serve a fare la stessa cosa da due computer: il PC di casa con Windows 10 e il
portatile con Windows 11. Non ci sono file "speciali" che vivono su un computer solo: tutto
quello che serve è nel repository su GitHub, e i tre strumenti che mancavano (aprire il sito in
locale, rifare le fotografie delle schede, sapere a che punto sei) ora sono nella cartella
`officina/` del repository. Si scaricano insieme al sito.

Non serve essere esperti: i passaggi sono cinque, una volta sola, e poi ogni sera sono tre.

---

## Cosa serve

- Un PC Windows 10 o 11 con la rete.
- Il tuo account GitHub (`danilodauria`).
- Dieci minuti la prima volta.
- Facoltativo ma consigliato: **Freebuff Desktop** installato anche sul secondo PC, con lo
  stesso account. Serve per far lavorare l'assistente sul progetto, come facciamo qui.

Non serve nessuna password scritta in un file: l'accesso lo tiene Windows nel suo
gestore di credenziali.

---

## Prima sera sul PC nuovo: sei passi

Tutti i comandi si scrivono in **PowerShell**. Per aprirla: tasto destro sul pulsante Start →
«Terminale» o «Windows PowerShell». Non serve essere amministratore.

### Passo 0 — Se il PC è nuovo, installa Git

Serve solo per il primo download. Se `git --version` risponde con un numero, salta al passo 1.
Altrimenti:

```powershell
winget install --id Git.Git -e --accept-source-agreements --accept-package-agreements
```

Alla fine **chiudi e riapri PowerShell**, altrimenti il comando non è ancora visibile.

### Passo 1 — Scaricare il repository (una volta sola)

Copia e incolla questa riga, poi Invio:

```powershell
git clone https://github.com/danilodauria/danilodauria.github.io.git "$env:USERPROFILE\Documenti\sito"
```

Il sito finisce in `C:\Users\<il tuo nome>\Documenti\sito`.

Se preferisci non usare il terminale: apri la pagina del repository su GitHub, premi il pulsante
verde **Code → Download ZIP**, scompatta l'archivio dove vuoi (la cartella può tenere il nome
che ha). Il passo 2 poi sistema tutto: se la cartella ha già i file ma non Git, lo inizializza
in quella cartella e la allinea a GitHub. Il nome della cartella non importa.

### Passo 2 — Preparare il PC (una volta sola)

Dalla cartella del sito (se hai scaricato lo ZIP, `cd "$env:USERPROFILE\Documenti\sito"`):

```powershell
cd "$env:USERPROFILE\Documenti\sito"
powershell -NoProfile -ExecutionPolicy Bypass -File officina\prepara-pc.ps1
```

Questo file guarda cosa c'è, installa solo quello che manca (Git, Python, GitHub CLI, con
`winget`), imposta nome ed email dei commit, collega l'accesso a GitHub, installa Pillow per le
fotografie e allinea la copia.

Se il clone del passo 1 non è riuscito, puoi partire direttamente da qui: lo script scarica il
repository da solo in `Documenti\sito`.

Per vedere cosa manca **senza installare niente**:

```powershell
powershell -NoProfile -ExecutionPolicy Bypass -File officina\prepara-pc.ps1 -Controlla
```

### Passo 3 — Collegare GitHub (una volta sola)

Lo fa il passo 2; se te lo chiede, rispondi alla domanda e autorizza nel browser:

```powershell
gh auth login --web
```

Alla fine, una riga di conferma:

```powershell
gh auth status
```

Deve dire `Logged in to github.com account danilodauria`. Da quel momento `git push` funziona
senza chiedere password, perché git usa lo stesso accesso.

### Passo 4 — Aprire il progetto in Freebuff

1. Installa Freebuff Desktop (se non c'è già) e accedi con lo stesso account.
2. Apri la cartella `C:\Users\<il tuo nome>\Documenti\sito`.
3. Chiedi quello che serve, come fai sul PC di casa: «controlla il sito», «aggiungi la scheda
   di…», «fai la fotografia di…».

Se non usi Freebuff, va bene anche il terminale: tutti gli strumenti funzionano da soli.

### Passo 5 — Prova che tutto funzioni

```powershell
py -3 officina\stato-lavoro.py --rete
```

Deve stampare il ramo, l'ultimo commit, i progetti con le loro fotografie e gli strumenti
presenti. Se dice `Commit da scaricare: 0` e `da mandare: 0`, i due computer sono allineati.

Per vedere il sito come sarà online:

```powershell
officina\avvia-sito.cmd
```

Si apre il browser su `http://127.0.0.1:8123/`. Per chiudere: `Ctrl+C` nella finestra nera.

---

## Le tre regole d'oro

1. **Prima di lavorare: `git pull --ff-only`.** Porta sul PC quello che è stato fatto sull'altro.
2. **Prima di spegnere: `git push`.** Manda su GitHub quello che hai fatto.
3. **Mai lavorare sui due PC nello stesso momento.** Un computer alla volta: è l'unico modo per
   non trovarsi due versioni diverse dello stesso file.

Se ti dimentichi la regola 1, git non cancella niente: si ferma e ti avvisa. Basta chiedere
all'assistente di sistemare, oppure:

```powershell
git pull --rebase
```

---

## La sera tipica, in tre righe

```powershell
cd "$env:USERPROFILE\Documenti\sito"
git pull --ff-only
py -3 officina\stato-lavoro.py --rete
```

Poi lavori. Alla fine:

```powershell
git add -A
git commit -m "Cosa ho cambiato, in una riga"
git push
```

Se lavori con Freebuff, questi tre comandi li fa lui quando glielo chiedi («carica su GitHub»).

---

## Gli strumenti dell'officina

| Comando | Cosa fa |
| --- | --- |
| `officina\avvia-sito.cmd` | apre il sito in locale, compresso come su GitHub Pages |
| `py -3 officina\stato-lavoro.py --rete` | dice dove sei, cosa manca, se i PC sono allineati |
| `py -3 officina\scatta.py NOME URL` | rifà la fotografia di una scheda: jpg, webp e avif in `immagini/` |
| `py -3 strumenti\aggiorna-progetti.py` | rilegge da GitHub versioni e descrizioni dei progetti |
| `py -3 strumenti\versioni-schede.py` | allinea i numeri di versione nelle schede della home |
| `py -3 strumenti\vetrine.py` | controlla testi e immagini delle schede (con `--scatti` le rifà) |
| `officina\prepara-pc.ps1 -Controlla` | dice cosa manca su questo PC senza installare niente |
| `powershell -File officina\prepara-pc.ps1` | prepara il PC (strumenti, accesso, Pillow, clone) |

Esempio di fotografia nuova:

```powershell
py -3 officina\scatta.py artigianato-digitale https://danilodauria.github.io/artigianato-digitale/
git add immagini/artigianato-digitale.*
git commit -m "Nuova fotografia di Artigianato Digitale"
git push
```

Lo script apre la pagina con Chrome o Edge in modo invisibile, aspetta che si disegni, controlla
che non sia vuota e salva i tre formati a 960×600, gli stessi che usa il sito.

---

## Se qualcosa non va

| Messaggio | Cosa fare |
| --- | --- |
| `git non è riconosciuto` | lancia `officina\prepara-pc.ps1`, poi chiudi e riapri PowerShell |
| `python` si apre il Microsoft Store | usa sempre `py -3`, non `python` |
| `impossibile eseguire lo script perché l'esecuzione di script è disabilitata` | usa la forma lunga: `powershell -NoProfile -ExecutionPolicy Bypass -File officina\prepara-pc.ps1` |
| `Il file non è firmato digitalmente` o lo script «da Internet» è bloccato | `Unblock-File .\officina\prepara-pc.ps1` |
| `gh: non autenticato` | `gh auth login --web` |
| `Updates were rejected` al push | prima `git pull --rebase`, poi `git push` |
| `CONFLICT` dopo un pull | non toccare niente: chiedi all'assistente di risolvere, oppure `git merge --abort` |
| La porta 8123 è occupata | `py -3 officina\servi.py . 8124` |
| Le fotografie non vengono | serve Chrome o Edge; senza Pillow lancia `prepara-pc.ps1` |
| Gli accenti si vedono male nella finestra nera | è solo l'aspetto della console: i file sono giusti |

---

## Dove sono i file

```
Documenti\sito\                  il repository del sito (uguale sui due PC)
├─ index.html                    la pagina del sito
├─ progetti.json                 elenco e versioni dei progetti, letto da GitHub
├─ immagini\                     le fotografie delle schede (jpg, webp, avif)
├─ strumenti\                    gli script del sito (progetti, schede, PDF, controlli)
└─ officina\                     quello che serve per lavorare da qualsiasi PC
   ├─ CONTINUA-DA-QUI.md         questa guida
   ├─ LAVORO-IN-CORSO.md         a che punto siamo e cosa resta
   ├─ prepara-pc.ps1             prepara un PC nuovo
   ├─ avvia-sito.cmd             apre il sito in locale
   ├─ servi.py                   il server locale
   ├─ scatta.py                  le fotografie delle schede
   ├─ stato-lavoro.py            lo stato del lavoro
   └─ .strumenti\                Pillow, installato qui (non nel Python di sistema)
```

Il programma **Portatile** (il clone su supporto esterno) è un repository separato:
`https://github.com/danilodauria/portatile`. Anche quello si scarica con `git clone` e si
prepara con `py -3 portatile.py --login` e `--prepara --unita D:`.

---

## Una nota tecnica, per capire

Su Windows `index.html` aperto con doppio clic non si comporta come online: alcune cose
(ricerca, copia offline) hanno bisogno di un indirizzo web. Per questo `avvia-sito.cmd` accende
un piccolo server solo su `127.0.0.1`, cioè visibile soltanto a quel computer: nessuno sulla
rete può vederlo. È la stessa idea del programma Portatile.

Autore: Danilo D'Auria · codice MIT · contenuti CC BY-NC-SA 4.0.
