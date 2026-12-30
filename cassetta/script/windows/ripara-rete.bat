@echo off
:: NOME: windows/ripara-rete.bat
:: TITOLO: Ripara la rete e il DNS
:: CATEGORIA: Rete
:: RISCHIO: basso
:: DESCRIZIONE: Svuota la cache DNS, rinnova l'indirizzo e reimposta il protocollo di rete. La connessione cade per pochi secondi.
:: USO: tasto destro > Esegui come amministratore. Utile per "Internet non va" o siti che non si aprono.
:: Autore: Danilo D'Auria · licenza MIT · danilodauria.github.io/cassetta/
setlocal EnableExtensions
net session >nul 2>&1
if errorlevel 1 (
  echo Servono i permessi di amministratore: tasto destro sul file e "Esegui come amministratore".
  pause
  exit /b 1
)
echo [1/4] Svuoto la cache DNS...
ipconfig /flushdns
echo [2/4] Rinnovo l'indirizzo di rete...
ipconfig /release >nul
ipconfig /renew
echo [3/4] Reimposto il catalogo Winsock...
netsh winsock reset
echo [4/4] Reimposto lo stack IP...
netsh int ip reset
echo.
echo Fatto. Riavviate il PC per applicare tutto.
ipconfig /all
pause
