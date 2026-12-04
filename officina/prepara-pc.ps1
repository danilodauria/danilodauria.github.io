# prepara-pc.ps1 - prepara un PC Windows 10 o 11 al lavoro sul sito.
# Autore: Danilo D'Auria - licenza MIT.
#
# Cosa fa, in ordine, senza mai cancellare niente:
#   1. guarda cosa c'è già (Git, Python, GitHub CLI, Chrome o Edge);
#   2. installa solo quello che manca, con winget (chiede conferma a Windows);
#   3. imposta nome ed email dei commit, se non ci sono;
#   4. collega l'accesso a GitHub (gh auth login) e dice a git di usarlo;
#   5. installa Pillow dentro officina\.strumenti, senza toccare il Python di sistema;
#   6. se non c'è ancora, scarica il repository;
#   7. allinea la copia a GitHub e mostra lo stato del lavoro.
#
# Uso normale (doppio clic non funziona: serve PowerShell):
#   tasto destro sul file > "Esegui con PowerShell"
# oppure, dalla cartella del sito:
#   powershell -NoProfile -ExecutionPolicy Bypass -File officina\prepara-pc.ps1
#
# Solo controllo, senza installare e senza scrivere niente:
#   powershell -NoProfile -ExecutionPolicy Bypass -File officina\prepara-pc.ps1 -Controlla
#
# Se il file arriva da Internet, Windows lo blocca: si sblocca con
#   Unblock-File .\officina\prepara-pc.ps1

[CmdletBinding()]
param(
  [switch]$Controlla,
  [string]$Cartella = ""
)

$ErrorActionPreference = "Continue"
try { [Console]::OutputEncoding = [System.Text.Encoding]::UTF8 } catch { }

$Radice = Split-Path -Parent $PSScriptRoot
$Repository = "https://github.com/danilodauria/danilodauria.github.io.git"

function Titolo($testo) {
  Write-Host ""
  Write-Host "== $testo" -ForegroundColor Cyan
}

function Bene($testo) { Write-Host "   OK   $testo" -ForegroundColor Green }
function Manca($testo) { Write-Host "   MANCA $testo" -ForegroundColor Yellow }
function Nota($testo) { Write-Host "   $testo" -ForegroundColor DarkGray }

function HaComando($nome) {
  return ($null -ne (Get-Command $nome -ErrorAction SilentlyContinue))
}

function Prova($comando, $argomenti) {
  $precedente = $ErrorActionPreference
  $ErrorActionPreference = "SilentlyContinue"
  $uscita = & $comando @argomenti 2>&1
  $codice = $LASTEXITCODE
  $ErrorActionPreference = $precedente
  return [pscustomobject]@{ Codice = $codice; Testo = (($uscita | Out-String).Trim()) }
}

function Installa($identificativo, $nome) {
  if ($Controlla) {
    Manca "$nome - in modalità controllo non installo niente"
    return $false
  }
  if (-not (HaComando "winget")) {
    Manca "$nome - winget non c'è: installalo a mano da $identificativo"
    return $false
  }
  Write-Host "   Installo $nome con winget..." -ForegroundColor Yellow
  & winget install --id $identificativo -e --accept-source-agreements --accept-package-agreements
  if ($LASTEXITCODE -eq 0) {
    Bene "$nome installato (se il comando non risponde, chiudi e riapri PowerShell)"
    return $true
  }
  Manca "$nome - winget non è riuscito. Installalo a mano e rilancia questo file."
  return $false
}

Write-Host "Preparazione del PC al lavoro sul sito - Danilo D'Auria" -ForegroundColor White
if ($Controlla) { Write-Host "Modalità controllo: guardo e basta, non installo e non scrivo." -ForegroundColor Yellow }

# ---------------------------------------------------------------- 1. gli strumenti
Titolo "1. Gli strumenti"

$gitOk = $false
if (HaComando "git") {
  $v = Prova "git" @("--version")
  if ($v.Codice -eq 0) { $gitOk = $true; Bene ("Git " + $v.Testo) }
}
if (-not $gitOk) {
  Manca "Git"
  $gitOk = Installa "Git.Git" "Git"
}

# Python: su Windows "python" può essere il collegamento finto del Microsoft Store,
# che risponde e poi non fa niente. Il launcher "py" invece è affidabile.
$pyComando = $null
foreach ($prova in @(@("py", @("-3", "--version")), @("python", @("--version")))) {
  if (HaComando $prova[0]) {
    $v = Prova $prova[0] $prova[1]
    if ($v.Codice -eq 0 -and $v.Testo -match "Python") {
      $pyComando = $prova[0]
      Bene ("Python " + $v.Testo)
      break
    }
  }
}
# "py" usa il flag -3 per scegliere Python 3; "python" è già l'interprete giusto
# e non accetta quel flag. Memorizzo gli argomenti di base in base al comando trovato.
# Deve restare un array: assegnando il risultato di un if, PowerShell lo riduce
# a una stringa e gli argomenti si incollano in un unico pezzo ("-3C:\...").
$pyArgs = @()
if ($pyComando -eq "py") { $pyArgs = @("-3") }
if (-not $pyComando) {
  Manca "Python"
  if (Installa "Python.Python.3.12" "Python 3.12") { $pyComando = "py"; $pyArgs = @("-3") }
}
if (-not $pyComando) {
  Nota "Senza Python restano possibili solo le modifiche ai file di testo."
}

$ghOk = $false
if (HaComando "gh") {
  $v = Prova "gh" @("--version")
  if ($v.Codice -eq 0) { $ghOk = $true; Bene ("GitHub CLI " + ($v.Testo -split "`r?`n")[0]) }
}
if (-not $ghOk) {
  Manca "GitHub CLI"
  $ghOk = Installa "GitHub.cli" "GitHub CLI"
}

$browser = ""
foreach ($base in @($env:ProgramFiles, ${env:ProgramFiles(x86)}, $env:LOCALAPPDATA)) {
  if (-not $base) { continue }
  foreach ($prova in @((Join-Path $base "Google\Chrome\Application\chrome.exe"),
                       (Join-Path $base "Microsoft\Edge\Application\msedge.exe"))) {
    if (-not $browser -and (Test-Path $prova)) { $browser = $prova }
  }
}
if ($browser) { Bene ("Browser per le fotografie: " + $browser) }
else { Manca "Chrome o Edge (servono solo per le fotografie delle schede)" }

# ---------------------------------------------------------------- 2. chi firma i commit
Titolo "2. Chi firma i commit"
$nome = (Prova "git" @("config", "--global", "user.name")).Testo
$email = (Prova "git" @("config", "--global", "user.email")).Testo
if (-not $nome -or $nome -eq "danilodauria") {
  if ($Controlla) { Manca "nome dei commit (git config --global user.name)" }
  else { & git config --global user.name "Danilo D'Auria"; Bene "nome impostato: Danilo D'Auria" }
} else { Bene ("nome: " + $nome) }
if (-not $email) {
  if ($Controlla) { Manca "email dei commit (git config --global user.email)" }
  else { & git config --global user.email "danilodauria.site@gmail.com"; Bene "email impostata" }
} else { Bene ("email: " + $email) }

# ---------------------------------------------------------------- 3. accesso a GitHub
Titolo "3. Accesso a GitHub"
$accesso = Prova "gh" @("auth", "status")
if ($accesso.Codice -eq 0) {
  Bene "GitHub già collegato"
} else {
  Manca "accesso a GitHub"
  if ($Controlla) {
    Nota "stasera/sul PC nuovo: gh auth login --web"
  } else {
    Write-Host "   Apro la pagina di GitHub per il collegamento (una volta sola)." -ForegroundColor Yellow
    & gh auth login --hostname github.com --git-protocol https --web
    if ($LASTEXITCODE -eq 0) { Bene "GitHub collegato" }
    else { Manca "collegamento non riuscito: si può rifare con  gh auth login --web" }
  }
}
if (-not $Controlla -and (HaComando "gh")) {
  & gh auth setup-git | Out-Null
  Bene "git userà l'accesso di GitHub (nessuna password da scrivere)"
}

# ---------------------------------------------------------------- 4. Pillow per le fotografie
Titolo "4. Pillow (per rifare le fotografie delle schede)"
$strumenti = Join-Path $PSScriptRoot ".strumenti\python"
# La cartella è la prova che conta: l'uscita di python, da sola, può ingannare.
$pillowOk = Test-Path (Join-Path $strumenti "PIL")
if ($pillowOk) { Bene "Pillow già presente in officina\.strumenti" }
if (-not $pillowOk -and $pyComando) {
  # Nel Python di sistema accetto solo una risposta vera, con il numero di versione.
  $nelSistema = Prova $pyComando ($pyArgs + @("-c", "import PIL; print(PIL.__version__)"))
  if ($nelSistema.Codice -eq 0 -and $nelSistema.Testo -match '\d') {
    $pillowOk = $true
    Bene ("Pillow già presente nel Python di sistema (" + $nelSistema.Testo + ")")
  }
}
if (-not $pillowOk) {
  if ($Controlla) { Manca "Pillow (lo installa questo file dentro officina\.strumenti)" }
  elseif ($pyComando) {
    Write-Host "   Installo Pillow dentro officina\.strumenti (non tocca il Python di sistema)..." -ForegroundColor Yellow
    $cartella = Join-Path $PSScriptRoot ".strumenti\python"
    $argomentiPip = $pyArgs + @("-m", "pip", "install", "--quiet", "--disable-pip-version-check", "--target", $cartella, "pillow")
    & $pyComando @argomentiPip
    if (Test-Path (Join-Path $cartella "PIL")) { Bene "Pillow installato" }
    else { Manca "Pillow non installato (serve la rete): si può rifare con  py -3 -m pip install --target officina\.strumenti\python pillow" }
  }
}

# ---------------------------------------------------------------- 5. la copia del sito
Titolo "5. La copia del sito"
if (Test-Path (Join-Path $Radice ".git")) {
  Bene "il repository è questo: $Radice"
  $testa = (Prova "git" @("-C", $Radice, "log", "-1", "--oneline")).Testo
  Nota $testa
  if (-not $Controlla) {
    & git -C $Radice fetch --quiet origin
    $indietro = (Prova "git" @("-C", $Radice, "rev-list", "--count", "HEAD..origin/main")).Testo
    if ($indietro -match '^\d+$' -and [int]$indietro -gt 0) {
      Write-Host "   Su GitHub ci sono $indietro commit nuovi: allineo." -ForegroundColor Yellow
      & git -C $Radice pull --ff-only origin main
    } else { Bene "allineato a GitHub" }
  }
} elseif (Test-Path (Join-Path $Radice "index.html")) {
  # Cartella con i file del sito ma senza .git: capita a chi ha scaricato il ZIP.
  # Non clono in una cartella nuova (sarebbe non vuota e git si bloccherebbe):
  # inizializzo il repository qui e lo allineo a GitHub.
  Bene "trovati i file del sito in $Radice (sembra un download ZIP)"
  if ($Controlla) {
    Nota "inizializzerei il repository qui e lo allineerei a GitHub"
  } elseif (-not $gitOk) {
    Manca "senza Git non posso inizializzare il repository"
  } else {
    Write-Host "   Inizializzo il repository in $Radice e lo allineo a GitHub..." -ForegroundColor Yellow
    # git init -b richiede Git 2.28+; sui PC più vecchi ripiego su symbolic-ref.
    $init = Prova "git" @("-C", $Radice, "init", "-b", "main")
    if ($init.Codice -ne 0) {
      & git -C $Radice init | Out-Null
      & git -C $Radice symbolic-ref HEAD refs/heads/main | Out-Null
    }
    $remote = Prova "git" @("-C", $Radice, "remote", "add", "origin", $Repository)
    if ($remote.Codice -ne 0) {
      & git -C $Radice remote set-url origin $Repository | Out-Null
    }
    & git -C $Radice fetch --quiet origin
    if ($LASTEXITCODE -eq 0) {
      & git -C $Radice reset --hard origin/main
      if ($LASTEXITCODE -eq 0) { Bene "repository inizializzato e allineato a GitHub" }
      else { Manca "allineamento non riuscito: controlla i messaggi sopra" }
    } else {
      Manca "download dal repository non riuscito (serve la rete)"
    }
  }
} else {
  if (-not $Cartella) { $Cartella = Join-Path $env:USERPROFILE "Documenti\sito" }
  if ($Controlla) {
    Nota "scaricherei il repository in $Cartella"
  } else {
    if (-not $gitOk) { Manca "senza Git non posso scaricare il repository" }
    else {
      Write-Host "   Scarico il repository in $Cartella ..." -ForegroundColor Yellow
      New-Item -ItemType Directory -Force -Path (Split-Path $Cartella -Parent) | Out-Null
      & git clone $Repository $Cartella
      if ($LASTEXITCODE -eq 0) { Bene "scaricato in $Cartella" } else { Manca "download non riuscito" }
    }
  }
}

# ---------------------------------------------------------------- 6. com'è messo il lavoro
Titolo "6. Com'è messo il lavoro"
if ($pyComando -and (Test-Path (Join-Path $Radice "officina\stato-lavoro.py"))) {
  $argomentiStato = $pyArgs + @((Join-Path $Radice "officina\stato-lavoro.py"))
  & $pyComando @argomentiStato
} else {
  Nota "lo stato lo stampa  py -3 officina\stato-lavoro.py"
}

Titolo "Fatto"
Write-Host "   Guida completa: officina\CONTINUA-DA-QUI.md" -ForegroundColor White
Write-Host "   Aprire il sito: doppio clic su officina\avvia-sito.cmd" -ForegroundColor White
Write-Host "   Rifare una fotografia: py -3 officina\scatta.py NOME URL" -ForegroundColor White
Write-Host ""
if ([Environment]::UserInteractive -and -not [Console]::IsInputRedirected) {
  Read-Host "Premi Invio per chiudere"
}
