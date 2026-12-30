@echo off
:: NOME: windows/elenca-avvio.bat
:: TITOLO: Elenca i programmi all'avvio
:: CATEGORIA: Ottimizzazione
:: RISCHIO: basso
:: DESCRIZIONE: Salva sul Desktop l'elenco dei programmi che partono con Windows, con il percorso. Poi scegliete voi cosa togliere dalle impostazioni.
:: USO: doppio clic. Non disattiva niente da solo.
:: Autore: Danilo D'Auria · licenza MIT · danilodauria.github.io/cassetta/
setlocal EnableExtensions
set "RAPPORTO=%USERPROFILE%\Desktop\avvio-windows.txt"
echo Creo l'elenco dei programmi all'avvio...
powershell -NoProfile -Command "Get-CimInstance Win32_StartupCommand | Select-Object Name,Command,Location,User | Format-List" > "%RAPPORTO%" 2>&1
echo.
echo Fatto: avvio-windows.txt sul Desktop.
echo Per disattivare una voce: Gestione attivita' (Ctrl+Maiusc+Esc) > App all'avvio.
pause
