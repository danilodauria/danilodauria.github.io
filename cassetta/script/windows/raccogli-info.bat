@echo off
:: NOME: windows/raccogli-info.bat
:: TITOLO: Raccogli le informazioni del PC
:: CATEGORIA: Diagnosi
:: RISCHIO: basso
:: DESCRIZIONE: Salva sul Desktop un rapporto con Windows, rete, dischi e driver. Non modifica niente e non invia dati online.
:: USO: doppio clic. Nessun permesso di amministratore.
:: Autore: Danilo D'Auria · licenza MIT · danilodauria.github.io/cassetta/
setlocal EnableExtensions
set "RAPPORTO=%USERPROFILE%\Desktop\report-pc-%COMPUTERNAME%.txt"
echo Creo il rapporto: %RAPPORTO%
(
  echo === RAPPORTO PC DEL %DATE% %TIME% ===
  echo.
  echo --- SISTEMA ---
  systeminfo
  echo.
  echo --- DISCHI ---
  powershell -NoProfile -Command "Get-CimInstance Win32_LogicalDisk | Select-Object DeviceID,DriveType,@{n='GB liberi';e={[math]::Round($_.FreeSpace/1GB,1)}},@{n='GB totali';e={[math]::Round($_.Size/1GB,1)}} | Format-Table -AutoSize"
  echo.
  echo --- RETE ---
  ipconfig /all
  echo.
  echo --- DRIVER ---
  driverquery
) > "%RAPPORTO%" 2>&1
echo.
echo Fatto. Il rapporto e' sul Desktop: report-pc-%COMPUTERNAME%.txt
echo Condividetelo solo con chi vi aiuta: contiene nome del PC e indirizzi di rete locali.
pause
