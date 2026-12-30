@echo off
:: NOME: windows/backup-cartelle.bat
:: TITOLO: Copia documenti e foto su un disco esterno
:: CATEGORIA: Backup
:: RISCHIO: basso
:: DESCRIZIONE: Copia Documenti, Immagini, Desktop, Video, Download e Musica su un disco esterno con Robocopy. Non cancella niente dal disco di destinazione.
:: USO: da Prompt dei comandi: backup-cartelle.bat E:\backup  (cambiate E:\backup con il vostro disco).
:: Autore: Danilo D'Auria · licenza MIT · danilodauria.github.io/cassetta/
setlocal EnableExtensions
if "%~1"=="" (
  echo Uso: backup-cartelle.bat PERCORSO_DI_DESTINAZIONE
  echo Esempio: backup-cartelle.bat E:\backup
  pause
  exit /b 1
)
set "DEST=%~1"
if not exist "%DEST%" mkdir "%DEST%"
echo Copio le cartelle personali in %DEST% ...
for %%C in (Documents Pictures Desktop Videos Downloads Music) do (
  if exist "%USERPROFILE%\%%C" (
    echo - %%C
    robocopy "%USERPROFILE%\%%C" "%DEST%\%%C" /E /R:1 /W:1 /NP /LOG+:"%DEST%\backup-log.txt"
  )
)
echo.
echo Fatto. Controllate che il disco esterno si scolleghi con "Rimozione sicura".
echo Il registro della copia e' in %DEST%\backup-log.txt
pause
