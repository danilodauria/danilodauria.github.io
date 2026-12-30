@echo off
:: NOME: windows/ripara-sistema.bat
:: TITOLO: Ripara i file di sistema e il disco
:: CATEGORIA: Riparazione
:: RISCHIO: medio
:: DESCRIZIONE: Controlla e ripara i file di Windows (DISM e SFC) e fa la scansione del disco C: senza riavvio. Puo' richiedere 20-40 minuti.
:: USO: tasto destro > Esegui come amministratore. Prima fate un backup dei dati.
:: Autore: Danilo D'Auria · licenza MIT · danilodauria.github.io/cassetta/
setlocal EnableExtensions
net session >nul 2>&1
if errorlevel 1 (
  echo Servono i permessi di amministratore: tasto destro sul file e "Esegui come amministratore".
  pause
  exit /b 1
)
echo [1/3] Controllo l'immagine di Windows (DISM)...
DISM /Online /Cleanup-Image /RestoreHealth
echo.
echo [2/3] Controllo i file di sistema (SFC)...
sfc /scannow
echo.
echo [3/3] Scansione del disco C: (senza riavvio)...
chkdsk C: /scan
echo.
echo Finito. Se restano errori, riavviate e ripetete. Riferimento: eventi in Visualizzatore eventi.
pause
