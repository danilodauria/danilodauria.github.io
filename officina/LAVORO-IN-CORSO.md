# Lavoro in corso

Aggiornato il **3 dicembre 2026**. Serve a riprendere il filo da qualsiasi PC senza dover
rileggere la conversazione.

## Fatto di recente

| Cosa | Dove | Stato |
| --- | --- | --- |
| Portatile 1.2.0: GitHub offline, credenziali del computer, GUI, cronologia e ripristino | repo `danilodauria/portatile`, release `v1.2.0` | pubblicato, `.exe` provato |
| PWA di Portatile installabile, con icone e service worker `portatile-v4` | `danilodauria.github.io/portatile/` | online |
| Scheda «Portatile» nella home, con immagine, versione e link | `index.html`, `immagini/portatile.*` | online |
| Scheda «Artigianato Digitale» con immagine, versione 1.0.1 e link | `index.html`, `immagini/artigianato-digitale.*` | online |
| Naturopata Digitale: versione vera 1.3.53 (era 1.3.46) e fotografia rifatta | `progetti.json`, `immagini/naturopata-digitale.*` | online |
| Officina: strumenti comuni ai due PC | `officina/` | questo lavoro |

## Cosa resta da fare

1. **Traduzioni delle due schede nuove.** I testi di Portatile e Artigianato Digitale sono solo
   in italiano. Le altre cinque lingue li mostrano in italiano finché non si traducono. Si può
   fare con calma: `strumenti/i18n/estrai-testi.py` trova le frasi nuove.
2. **Fotografia di Naturopata Digitale senza il pannello di Neura.** Quella attuale è onesta ma
   ha la finestra dell'assistente aperta sulla scheda della pianta del giorno. Si rifà con
   `py -3 officina\scatta.py naturopata-digitale https://danilodauria.github.io/naturopata-digitale/`
   dopo aver chiuso il pannello (compare alla prima visita).
3. **Repository privato `danilodauria/riservati`.** Portatile non lo usa più (area riservata
   tolta). Decidere se cancellarlo o lasciarlo dov'è: cancellarlo è un'azione da fare a mano
   dalle impostazioni di GitHub, non da uno script.
4. **Controllo settimanale.** Dopo i prossimi push conviene guardare la scheda Actions →
   «Controllo settimanale» e vedere se segnala link o traduzioni da sistemare.
5. **Programma Portatile: prova su un disco vero.** `--prepara` non è ancora stato eseguito su
   una chiavetta o un HDD reale: la prima volta va guardato l'esito (specchio, archivio,
   libretto) e poi `--verifica`.

## Come si riprende

```powershell
cd "$env:USERPROFILE\Documenti\sito"
git pull --ff-only
py -3 officina\stato-lavoro.py --rete
```

Poi si sceglie una voce qui sopra. Prima di spegnere: `git push`.

## Regole di casa

- Un computer alla volta. Prima `git pull`, dopo `git push`.
- Commit con una riga sola, in italiano, che dice **perché**.
- Niente password nei file: le credenziali stanno nel gestore di Windows (`gh auth login`,
  `portatile --login`).
- Prima di dire «fatto»: guardare il risultato (la pagina online, il file, l'esito del comando).
