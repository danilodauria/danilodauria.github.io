@echo off
rem avvia-sito.cmd - doppio clic: apre il sito in locale come su GitHub Pages.
rem Autore: Danilo D'Auria - licenza MIT. Funziona su Windows 10 e Windows 11.
setlocal
cd /d "%~dp0.."

where py >nul 2>nul
if errorlevel 1 goto senza_py
py -3 "officina\servi.py" . 8123
goto fine

:senza_py
where python >nul 2>nul
if errorlevel 1 goto senza_python
python "officina\servi.py" . 8123
goto fine

:senza_python
echo.
echo Python non risulta installato.
echo Apri PowerShell nella cartella del sito e lancia:  officina\prepara-pc.ps1
echo Oppure installa Python da https://www.python.org/downloads/windows/ (spunta "py launcher").
echo.
pause

:fine
endlocal
