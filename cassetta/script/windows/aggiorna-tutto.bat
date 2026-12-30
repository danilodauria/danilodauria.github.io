@echo off
:: NOME: windows/aggiorna-tutto.bat
:: TITOLO: Aggiorna i programmi con Winget
:: CATEGORIA: Aggiornamenti
:: RISCHIO: basso
:: DESCRIZIONE: Aggiorna tutti i programmi installati con Winget (il gestore di pacchetti di Windows 10 e 11). Non tocca i file personali.
:: USO: doppio clic. Per Windows Update usate Impostazioni > Windows Update.
:: Autore: Danilo D'Auria · licenza MIT · danilodauria.github.io/cassetta/
setlocal EnableExtensions
where winget >nul 2>&1
if errorlevel 1 (
  echo Winget non e' presente. Installate "Programma di installazione app" da Microsoft Store, oppure aggiornate a mano.
  pause
  exit /b 1
)
echo Aggiorno l'elenco dei programmi...
winget upgrade --source winget
echo.
echo Aggiorno tutto quello che si puo' aggiornare...
winget upgrade --all --include-unknown --accept-source-agreements --accept-package-agreements
echo.
echo Finito. Riavviate se qualche programma lo chiede.
pause
