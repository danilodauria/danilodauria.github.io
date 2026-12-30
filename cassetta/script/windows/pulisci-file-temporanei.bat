@echo off
:: NOME: windows/pulisci-file-temporanei.bat
:: TITOLO: Pulisci i file temporanei
:: CATEGORIA: Ottimizzazione
:: RISCHIO: medio
:: DESCRIZIONE: Cancella i file temporanei dell'utente e di Windows e svuota la cache di anteprima. Chiudete prima i programmi aperti.
:: USO: tasto destro > Esegui come amministratore. Chiede conferma; nessun file personale viene toccato.
:: Autore: Danilo D'Auria · licenza MIT · danilodauria.github.io/cassetta/
setlocal EnableExtensions
net session >nul 2>&1
if errorlevel 1 (
  echo Servono i permessi di amministratore: tasto destro sul file e "Esegui come amministratore".
  pause
  exit /b 1
)
echo Questa operazione cancella solo file temporanei e cache. Continuare? [S/N]
set /p RISPOSTA=
if /I not "%RISPOSTA%"=="S" exit /b 0
echo Pulisco la cartella temporanea dell'utente...
del /q /f /s "%TEMP%\*" >nul 2>&1
for /d %%D in ("%TEMP%\*") do rd /s /q "%%D" >nul 2>&1
echo Pulisco la cartella temporanea di Windows...
del /q /f /s "%WINDIR%\Temp\*" >nul 2>&1
for /d %%D in ("%WINDIR%\Temp\*") do rd /s /q "%%D" >nul 2>&1
echo Pulisco la cache di anteprima...
del /q /f /s "%LOCALAPPDATA%\Microsoft\Windows\Explorer\thumbcache_*.db" >nul 2>&1
echo.
echo Fatto. Per lo spazio su disco: Impostazioni > Sistema > Archiviazione > Pulizia consigliata.
pause
