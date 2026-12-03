# PROMEMORIA — Prima prova su Windows 11

*Da usare appena accendi il PC Windows 11. Un passo alla volta, senza fretta.*

---

## 1. Preparazione della cartella del sito (scegli UNA delle due)

### Caso A — Hai clonato il repo con Git (cartella con `.git`)
Non devi fare nulla: la cartella è già pronta.

### Caso B — Hai scaricato il ZIP da GitHub (cartella senza `.git`, ma con `index.html`)
1. Apri **PowerShell** (non come amministratore) nella cartella del sito.
2. Lancia:
   ```
   .\officina\prepara-pc.ps1 -Controlla
   ```
   Ti dirà che la cartella ha `index.html` ma non è un repository Git.
3. Lancia senza `-Controlla`:
   ```
   .\officina\prepara-pc.ps1
   ```
   Lo script inizializza Git in quella cartella, la collega a GitHub e allinea tutto.
   La cartella può tenere il nome che ha (non serve rinominarla).

---

## 2. Controllo generale
```
.\officina\prepara-pc.ps1 -Controlla
```
Controlla: Python, Pillow, Git, stato del repository, immagini.

## 3. Stato del lavoro
```
py -3 officina\stato-lavoro.py
```
Elenco dei 10 progetti con immagini e versioni. Se manca qualcosa, lo segnala.

Con la rete:
```
py -3 officina\stato-lavoro.py --rete
```

## 4. Se qualcosa non funziona
- Copia l'output completo (o salvalo con `* > output.txt`) e incollalo nella chat.
- Errori tipici:
  - «Python non risulta installato» → installa Python da python.org (non lo stub del Microsoft Store).
  - «Unità non collegata» → ignora, non serve un disco esterno per questo test.
  - Pillow mancante → lo script lo installa in `officina\.strumenti\python`.

## 5. Cosa NON fare stasera
- Non lanciare `--prepara` su un disco esterno vero (serve un disco dedicato).
- Non modificare file a mano: se serve una correzione, la fa l'assistente.

## 6. Dopo il test
- Segnala qui l'output e gli errori.
- Se tutto va bene, il passo successivo è la prima vera prova di `--prepara` su un disco esterno.

---

*Promemoria creato il 03/12/2026. Aggiornare se cambiano gli script.*