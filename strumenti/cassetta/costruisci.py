#!/usr/bin/env python3
"""Costruisce la pagina «Cassetta degli attrezzi» (cassetta/index.html) e il pacchetto
cassetta/cassetta-attrezzi.zip leggendo gli script veri in cassetta/script/.

Uso: python strumenti/cassetta/costruisci.py
Autore: Danilo D'Auria · codice MIT · testi e grafica CC BY-NC-SA 4.0.
"""
import html
import os
import re
import sys

QUI = os.path.dirname(os.path.abspath(__file__))
REPO = os.path.dirname(os.path.dirname(QUI))
CASSETTA = os.path.join(REPO, "cassetta")
SCRIPT = os.path.join(CASSETTA, "script")
PAGINA = os.path.join(CASSETTA, "index.html")
E = html.escape
OGGI = "28 dicembre 2026"

SISTEMI = [
    {"id": "windows", "nome": "Windows", "breve": "Windows 10 e 11 (dai comandi in su)", "ext": ".bat",
     "nota": "I file .bat si avviano con doppio clic; dove serve, tasto destro › «Esegui come amministratore»."},
    {"id": "linux", "nome": "Linux", "breve": "Debian e Ubuntu (e derivate)", "ext": ".sh",
     "nota": "I file .sh si avviano dal terminale con: bash nome-script.sh (con sudo se serve)."},
    {"id": "mac", "nome": "macOS", "breve": "Mac con macOS recente", "ext": ".sh",
     "nota": "I file .sh si avviano dal Terminale con: bash nome-script.sh (la password serve solo dove indicato)."},
]

SUITE = {
    "windows": [
        ("Installare e aggiornare", [
            ("Windows 11 — immagine ufficiale Microsoft", "https://www.microsoft.com/software-download/windows11",
             "Media Creation Tool e ISO per reinstallare o aggiornare."),
            ("ChristITStick / WinUtil — christitus.com", "https://christitus.com/win",
             "La suite di Chris Titus Tech (licenza MIT) per installare programmi, riparare, aggiornare, ottimizzare e togliere programmi. Si avvia da PowerShell come amministratore con: irm https://christitus.com/win | iex"),
            ("WinUtil su GitHub", "https://github.com/ChrisTitusTech/winutil",
             "Codice sorgente (licenza MIT) e istruzioni. Scaricatela solo dal sito ufficiale: il comando è anche nella sezione «I comandi pronti», qui sopra."),
            ("Sysinternals Suite — Microsoft", "https://learn.microsoft.com/en-us/sysinternals/downloads/sysinternals-suite",
             "Autoruns, Process Explorer, TCPView: diagnosi di processi, avvio e rete."),
        ]),
        ("Recuperare e pulire", [
            ("Hiren's BootCD PE", "https://www.hirensbootcd.org/download/",
             "Ambiente di avvio su chiavetta con strumenti di diagnosi e recupero."),
            ("Microsoft Defender Antivirus offline", "https://learn.microsoft.com/en-us/defender-endpoint/microsoft-defender-offline",
             "Scansione di sicurezza prima dell'avvio di Windows, integrata in Sicurezza di Windows."),
        ]),
        ("Creare chiavette di avvio", [
            ("Rufus", "https://rufus.ie/",
             "Scrive una ISO su chiavetta USB; va bene per Windows e Linux."),
            ("Ventoy", "https://www.ventoy.net/en/download.html",
             "Mette più ISO sulla stessa chiavetta: si sceglie all'avvio."),
            ("balenaEtcher", "https://etcher.balena.io/",
             "Interfaccia semplice per scrivere una ISO su USB o scheda SD."),
        ]),
    ],
    "linux": [
        ("Installare e aggiornare", [
            ("ChristITStick / LinUtil — christitus.com", "https://christitus.com/linux",
             "La suite per Linux di Chris Titus Tech (licenza MIT): si avvia dal terminale con: curl -fsSL https://christitus.com/linux | sh"),
            ("Debian — download ufficiale", "https://www.debian.org/download",
             "ISO stabile e istruzioni per chiavetta e verifica dell'impronta."),
            ("Ubuntu Desktop — download ufficiale", "https://ubuntu.com/download/desktop",
             "ISO per computer, con LTS supportata a lungo."),
            ("Timeshift", "https://github.com/linuxmint/timeshift",
             "Istantanee del sistema prima di un aggiornamento rischioso."),
        ]),
        ("Recuperare, partizionare, clonare", [
            ("SystemRescue", "https://systemrescue.org/",
             "Live di soccorso con GParted, fsck, TestDisk e strumenti di rete."),
            ("Clonezilla", "https://clonezilla.org/downloads.php",
             "Copia e ripristino di dischi interi."),
            ("GParted Live", "https://gparted.org/livecd.php",
             "Partizionare e ridimensionare dischi da chiavetta."),
            ("Rescuezilla", "https://rescuezilla.com/download",
             "Interfaccia grafica per clonare e salvare immagini di disco."),
        ]),
        ("Creare chiavette di avvio", [
            ("Ventoy", "https://www.ventoy.net/en/download.html",
             "Più ISO sulla stessa chiavetta."),
            ("balenaEtcher", "https://etcher.balena.io/",
             "Interfaccia semplice per scrivere una ISO su USB."),
        ]),
    ],
    "mac": [
        ("Installare e aggiornare", [
            ("macOS — aggiornamenti e versioni", "https://support.apple.com/macos",
             "Le versioni di macOS e come aggiornare in sicurezza."),
            ("Homebrew", "https://brew.sh/",
             "Il gestore di pacchetti da riga di comando: installa e aggiorna i programmi."),
        ]),
        ("Recuperare e salvare", [
            ("Time Machine — come si usa", "https://support.apple.com/102423",
             "La copia automatica di macOS: configurazione e ripristino."),
            ("Apple Diagnostics — come si avvia", "https://support.apple.com/guide/mac-help/use-apple-diagnostics-mac-mchlza48cbbf/mac",
             "Il controllo hardware di Apple all'avvio (Mela + D)."),
            ("balenaEtcher", "https://etcher.balena.io/",
             "Per scrivere la ISO di una live Linux su USB dal Mac."),
        ]),
        ("Avvio di emergenza in comune con Linux", [
            ("Ventoy", "https://www.ventoy.net/en/download.html",
             "Più ISO di soccorso sulla stessa chiavetta."),
            ("SystemRescue", "https://systemrescue.org/",
             "Live di soccorso per dischi e file di un PC che non parte."),
        ]),
    ],
}

# I percorsi guidati (le «maschere»): obiettivo -> passi per sistema.
# Ogni passo: t = testo, script = percorso dello script in cassetta/script/ (o None), cmd = comando da copiare.
def passo(t, script=None, cmd=None):
    return {"t": t, "script": script, "cmd": cmd}


PERCORSI = {
    "windows": {
        "ripara": [
            passo("Fate subito una copia dei dati importanti su un disco esterno (vedi il percorso «Metti al sicuro»)."),
            passo("Raccogliete le informazioni del PC: salvate il rapporto sul Desktop e tenetelo a portata di mano.",
                  "windows/raccogli-info.bat", "raccogli-info.bat"),
            passo("Se «Internet non va» o i siti non si aprono: riparate rete e DNS (amministratore).",
                  "windows/ripara-rete.bat", "ripara-rete.bat"),
            passo("Riparate i file di sistema e controllate il disco C: senza riavvio (amministratore, 20-40 minuti).",
                  "windows/ripara-sistema.bat", "ripara-sistema.bat"),
            passo("Provate Windows Update: Impostazioni › Windows Update › Cerca aggiornamenti, poi riavviate."),
            passo("Se il PC non parte: create una chiavetta con Hiren's BootCD PE o Windows 11 e avviate da lì (F12 o Esc all'avvio)."),
        ],
        "aggiorna": [
            passo("Fate un backup o attivate Cronologia file su un disco esterno."),
            passo("Aggiornate tutti i programmi installati con Winget.",
                  "windows/aggiorna-tutto.bat", "aggiorna-tutto.bat"),
            passo("Aggiornate Windows: Impostazioni › Windows Update › Cerca aggiornamenti. Riavviate quando lo chiede."),
            passo("Controllate i driver: Impostazioni › Windows Update › Opzioni avanzate › Aggiornamenti facoltativi."),
            passo("Verificate che non resti niente in sospeso: riavviate e ripetete il controllo di Windows Update."),
        ],
        "ottimizza": [
            passo("Elencate i programmi che partono con Windows: il rapporto finisce sul Desktop.",
                  "windows/elenca-avvio.bat", "elenca-avvio.bat"),
            passo("Disattivate le voci inutili: Gestione attività › App all'avvio (non togliete driver o sicurezza)."),
            passo("Pulite i file temporanei (amministratore, chiede conferma).",
                  "windows/pulisci-file-temporanei.bat", "pulisci-file-temporanei.bat"),
            passo("Controllate lo spazio: Impostazioni › Sistema › Archiviazione › Pulizia consigliata."),
            passo("Fate un giro di Windows Update e riavviate: le prestazioni si misurano dopo il riavvio."),
        ],
        "backup": [
            passo("Collegate un disco esterno e copiate le cartelle personali con Robocopy (non cancella niente a destinazione).",
                  "windows/backup-cartelle.bat", "backup-cartelle.bat E:\\backup"),
            passo("Attivate anche la copia automatica: Pannello di controllo › Cronologia file › Attiva."),
            passo("Scollegate il disco quando la copia è finita e riprovate ad aprire un file: un backup che non si riapre non serve."),
            passo("Tenete una copia fuori casa o nel cloud per i documenti più importanti."),
        ],
    },
    "linux": {
        "ripara": [
            passo("Fate una copia dei dati (vedi «Metti al sicuro»), prima di toccare il sistema."),
            passo("Raccogliete sistema, dischi e servizi in errore in un rapporto nella vostra cartella.",
                  "linux/raccogli-info.sh", "bash raccogli-info.sh"),
            passo("Se la rete non va: riavviate il gestore di rete e svuotate la cache DNS.",
                  "linux/ripara-rete.sh", "sudo bash ripara-rete.sh"),
            passo("Sbloccate dpkg e riparate le dipendenze rotte.",
                  "linux/ripara-sistema.sh", "sudo bash ripara-sistema.sh"),
            passo("Controllate spazio e stato SMART del disco.",
                  "linux/controlla-disco.sh", "bash controlla-disco.sh"),
            passo("Se il disco ha errori: avviate da una chiavetta SystemRescue e usate fsck sul disco NON montato."),
        ],
        "aggiorna": [
            passo("Fate un backup o un'istantanea con Timeshift."),
            passo("Aggiornate apt, poi Snap e Flatpak se presenti.",
                  "linux/aggiorna-tutto.sh", "sudo bash aggiorna-tutto.sh"),
            passo("Se è stato aggiornato il kernel, riavviate; controllate con: needrestart."),
            passo("Verificate lo spazio dopo l'aggiornamento.",
                  "linux/controlla-disco.sh", "bash controlla-disco.sh"),
        ],
        "ottimizza": [
            passo("Controllate prima spazio e dischi.",
                  "linux/controlla-disco.sh", "bash controlla-disco.sh"),
            passo("Pulite pacchetti orfani, cache apt, log vecchi e anteprime (chiede conferma).",
                  "linux/pulisci-sistema.sh", "sudo bash pulisci-sistema.sh"),
            passo("Riducete i programmi all'avvio da Impostazioni › Applicazioni › Avvio (o «App di avvio» a seconda del desktop)."),
            passo("Togliete estensioni e temi inutili del desktop e riavviate."),
        ],
        "backup": [
            passo("Collegate un disco esterno e copiate le cartelle personali con rsync (non cancella niente a destinazione).",
                  "linux/backup-cartelle.sh", "bash backup-cartelle.sh /media/$USER/DISCO/backup"),
            passo("Smontate il disco in sicurezza prima di staccarlo (pulsante di espulsione o udisksctl unmount)."),
            passo("Provate ad aprire un file copiato: la copia si verifica, non si spera."),
            passo("Per i documenti più importanti tenete una copia fuori casa o nel cloud."),
        ],
    },
    "mac": {
        "ripara": [
            passo("Fate un backup con Time Machine su un disco esterno."),
            passo("Raccogliete macOS, hardware e dischi in un rapporto sul Desktop.",
                  "mac/raccogli-info.sh", "bash raccogli-info.sh"),
            passo("Se la rete non va: svuotate la cache DNS e riavviate il servizio dei nomi.",
                  "mac/ripara-rete.sh", "bash ripara-rete.sh"),
            passo("Eseguite Primo soccorso sul disco di avvio e leggete gli errori recenti.",
                  "mac/ripara-sistema.sh", "bash ripara-sistema.sh"),
            passo("Se serve di più: riavviate con Mela + R (Recupero) › Utility Disco › Primo soccorso."),
        ],
        "aggiorna": [
            passo("Fate un backup con Time Machine."),
            passo("Controllate aggiornamenti di macOS e aggiornate Homebrew.",
                  "mac/aggiorna-tutto.sh", "bash aggiorna-tutto.sh"),
            passo("Aggiornate le app dell'App Store da App Store › Aggiornamenti."),
            passo("Riavviate e ricontrollate: Impostazioni di Sistema › Generali › Aggiornamento software."),
        ],
        "ottimizza": [
            passo("Raccogliete hardware, dischi e stato di Homebrew.",
                  "mac/raccogli-info.sh", "bash raccogli-info.sh"),
            passo("Pulite le cache dell'utente (chiudete prima le applicazioni; chiede conferma).",
                  "mac/pulisci-cache.sh", "bash pulisci-cache.sh"),
            passo("Togliete i programmi inutili dall'avvio: Impostazioni di Sistema › Generali › Elementi di login."),
            passo("Controllate lo spazio: Impostazioni di Sistema › Generali › Archiviazione."),
        ],
        "backup": [
            passo("Collegate un disco esterno e copiate le cartelle personali con rsync (non cancella niente a destinazione).",
                  "mac/backup-cartelle.sh", "bash backup-cartelle.sh /Volumes/NOMEDISCO/backup"),
            passo("Attivate Time Machine: Impostazioni di Sistema › Generali › Time Machine › Aggiungi disco di backup."),
            passo("Espellete il disco dalla barra del Finder prima di staccarlo e provate ad aprire un file copiato."),
        ],
    },
}

OBIETTIVI = [
    ("ripara", "Ripara", "Il PC non parte, Internet non va, errori e blocchi."),
    ("aggiorna", "Aggiorna", "Sistema, programmi e driver in sicurezza."),
    ("ottimizza", "Ottimizza", "Avvio più rapido, spazio libero, meno cose inutili."),
    ("backup", "Metti al sicuro", "Prima di tutto: copia dei dati e assicurazione."),
]

CATEGORIE_ORDINE = ["Diagnosi", "Rete", "Riparazione", "Aggiornamenti", "Ottimizzazione", "Backup"]

ICONE = {
    "windows": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 5.5 10.5 4.4v7.1H3V5.5Zm8.8-1.3L21 2.8v8.7h-9.2V4.2ZM3 12.8h7.5v7.1L3 18.8v-6Zm8.8 0H21v8.4l-9.2-1.3v-7.1Z" fill="currentColor"/></svg>',
    "linux": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2.5c-2.6 0-4 2.2-4 4.7 0 1.5.3 2.6-.4 3.9C6.4 13 5 14.6 5 16.8 5 19 6.8 20 8.5 20c1 0 1.6-.4 2.2-.9h2.6c.6.5 1.2.9 2.2.9 1.7 0 3.5-1 3.5-3.2 0-2.2-1.4-3.8-2.6-5.7-.7-1.3-.4-2.4-.4-3.9 0-2.5-1.4-4.7-4-4.7Z" fill="none" stroke="currentColor" stroke-width="1.7"/><circle cx="10.4" cy="7.2" r="1" fill="currentColor"/><circle cx="13.6" cy="7.2" r="1" fill="currentColor"/><path d="M10.2 10.2c1 .8 2.6.8 3.6 0l-1.8 1.6-1.8-1.6Z" fill="currentColor"/><path d="M8.4 20.5c1-1.2 2.2-1.8 3.6-1.8s2.6.6 3.6 1.8" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linecap="round"/></svg>',
    "mac": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M16.4 12.6c0-2.1 1.7-3.1 1.8-3.2-1-1.4-2.5-1.6-3-1.6-1.3-.1-2.5.8-3.1.8-.7 0-1.7-.8-2.8-.8-1.4 0-2.8.9-3.5 2.2-1.5 2.6-.4 6.5 1.1 8.6.7 1 1.5 2.2 2.6 2.1 1 0 1.5-.7 2.8-.7s1.7.7 2.8.7c1.2 0 1.9-1 2.6-2 .8-1.2 1.1-2.3 1.2-2.4-.1 0-2.4-1-2.5-3.7ZM14.3 5.7c.6-.7 1-1.8.9-2.8-.9 0-2 .6-2.6 1.3-.6.7-1.1 1.8-.9 2.8 1 .1 2-.6 2.6-1.3Z" fill="currentColor"/></svg>',
    "ripara": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M14.7 6.3a4.5 4.5 0 0 0-6 5.7L3 17.7V21h3.3l5.7-5.7a4.5 4.5 0 0 0 5.7-6l-2.9 2.9-2.1-2.1 2.9-2.9-1-1Z" fill="none" stroke="currentColor" stroke-width="1.7" stroke-linejoin="round"/></svg>',
    "aggiorna": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M20 12a8 8 0 0 1-14.3 4.9M4 12a8 8 0 0 1 14.3-4.9" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round"/><path d="M18.5 3.5v4h-4M5.5 20.5v-4h4" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linecap="round" stroke-linejoin="round"/></svg>',
    "ottimizza": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M13 2 5 13.5h6L10 22l8-11.5h-6L13 2Z" fill="none" stroke="currentColor" stroke-width="1.8" stroke-linejoin="round"/></svg>',
    "backup": '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 3c4.4 0 8 1.6 8 3.5S16.4 10 12 10 4 8.4 4 6.5 7.6 3 12 3Z" fill="none" stroke="currentColor" stroke-width="1.7"/><path d="M4 6.5v5C4 13.4 7.6 15 12 15s8-1.6 8-3.5v-5M4 11.5v5C4 18.4 7.6 20 12 20s8-1.6 8-3.5v-5" fill="none" stroke="currentColor" stroke-width="1.7"/></svg>',
}


def leggi_script():
    """Legge tutti gli script e i loro metadati (righe CHIAVE: valore in testa al file)."""
    elenco = []
    for os_id in ("windows", "linux", "mac"):
        cartella = os.path.join(SCRIPT, os_id)
        for nome in sorted(os.listdir(cartella)):
            percorso = os.path.join(cartella, nome)
            if not nome.lower().endswith((".bat", ".sh", ".ps1", ".command")):
                continue
            grezzo = open(percorso, "rb").read()
            testo = grezzo.decode("utf-8").replace("\r\n", "\n")
            if nome.lower().endswith(".bat") and b"\r\n" not in grezzo:
                # I .bat su Windows stanno meglio con la fine riga CRLF.
                open(percorso, "wb").write(testo.replace("\n", "\r\n").encode("utf-8"))
            meta = {}
            prefisso = "::" if nome.lower().endswith((".bat", ".cmd")) else "#"
            for riga in testo.splitlines()[:14]:
                trovato = re.match(r"\s*%s\s*([A-Z]+):\s*(.+?)\s*$" % re.escape(prefisso), riga)
                if trovato and trovato.group(1) not in meta:
                    meta[trovato.group(1)] = trovato.group(2)
            rel = os_id + "/" + nome
            for chiave in ("NOME", "TITOLO", "CATEGORIA", "RISCHIO", "DESCRIZIONE", "USO"):
                if chiave not in meta:
                    raise SystemExit("Manca %s in cassetta/script/%s" % (chiave, rel))
            if meta["NOME"] != rel:
                raise SystemExit("NOME diverso dal percorso in cassetta/script/%s" % rel)
            if meta["RISCHIO"] not in ("basso", "medio", "alto"):
                raise SystemExit("RISCHIO non valido in %s: %s" % (rel, meta["RISCHIO"]))
            if "Danilo D'Auria" not in testo:
                raise SystemExit("Manca la firma dell'autore in %s" % rel)
            elenco.append({"os": os_id, "rel": rel, "nome": nome, "testo": testo, "meta": meta})
    return elenco


def slug(rel):
    return "s-" + re.sub(r"[^a-z0-9]+", "-", rel.lower()).strip("-")


def schede_html(elenco):
    parti = []
    for os_id in ("windows", "linux", "mac"):
        voci = [s for s in elenco if s["os"] == os_id]
        voci.sort(key=lambda s: (CATEGORIE_ORDINE.index(s["meta"]["CATEGORIA"])
                                 if s["meta"]["CATEGORIA"] in CATEGORIE_ORDINE else 99,
                                 s["meta"]["TITOLO"].lower()))
        schede = []
        for s in voci:
            m = s["meta"]
            sid = slug(s["rel"])
            colore = "medio" if m["RISCHIO"] == "medio" else "basso"
            schede.append(
                '<article class="scheda" id="%s" data-os="%s" data-categoria="%s">\n'
                '  <div class="scheda-testa">\n'
                '    <span class="chip cat">%s</span>\n'
                '    <span class="chip rischio %s">%s</span>\n'
                '  </div>\n'
                '  <h3>%s</h3>\n'
                '  <p class="scheda-files">%s</p>\n'
                '  <p class="scheda-desc">%s</p>\n'
                '  <p class="scheda-uso"><b>Come si usa:</b> %s</p>\n'
                '  <div class="azioni-script">\n'
                '    <button type="button" class="btn copia" data-copia="%s">Copia</button>\n'
                '    <a class="btn" href="script/%s" download>Scarica %s</a>\n'
                '  </div>\n'
                '  <details>\n'
                '    <summary>Vedi il codice</summary>\n'
                '    <pre class="codice" id="%s-codice"><code>%s</code></pre>\n'
                '  </details>\n'
                '</article>' % (
                    sid, os_id, E(m["CATEGORIA"]), E(m["CATEGORIA"]), colore,
                    "da fare con attenzione" if colore == "medio" else "sicuro",
                    E(m["TITOLO"]), E(s["rel"]), E(m["DESCRIZIONE"]), E(m["USO"]),
                    sid, E(s["rel"]), E(s["nome"]), sid, E(s["testo"])))
        parti.append(
            '<div class="sezione-os" data-os-pannello="%s" hidden>\n'
            '<p class="nota-os">%s</p>\n%s\n</div>' % (
                os_id, E([x for x in SISTEMI if x["id"] == os_id][0]["nota"]), "\n".join(schede)))
    return "\n".join(parti)


def collegamenti_html():
    parti = []
    for s in SISTEMI:
        blocchi = []
        for gruppo, voci in SUITE[s["id"]]:
            righe = []
            for nome, url, nota in voci:
                righe.append('<li><a href="%s" target="_blank" rel="noopener">%s</a> <span class="link-nota">%s</span></li>'
                             % (E(url), E(nome), E(nota)))
            blocchi.append('<h3>%s</h3>\n<ol>\n%s\n</ol>' % (E(gruppo), "\n".join(righe)))
        parti.append('<div class="blocco-suite" id="suite-%s">\n<h2 class="titolo-suite">%s <small>%s</small></h2>\n%s\n</div>'
                     % (s["id"], E(s["nome"]), E(s["breve"]), "\n".join(blocchi)))
    return "\n".join(parti)


CSS = """
:root { --notte:#14232e; --notte2:#1d3443; --brace:#b8400c; --fuoco:#e8702a; --oro:#f2b33d; --alba:#fde9b0; --bg:#fbf6ee; --foglio:#fff; --ink:#1c2730; --ink2:#4f5c68; --linea:#e6dccb; --morbido:#fbeedd; --verde:#2f7a4a; --verde-morbido:#e2f1e6; color-scheme: light; }
@media (prefers-color-scheme: dark) { :root { --bg:#0f1a22; --foglio:#16242f; --ink:#ecf1f4; --ink2:#b0bec9; --linea:#263a48; --morbido:#2a2117; --brace:#f2a35c; --verde:#74cf98; --verde-morbido:#15301f; color-scheme: dark; } }
* { box-sizing: border-box; }
[hidden] { display: none !important; }
html { scroll-behavior: smooth; }
.salta { position: absolute; left: -9999px; top: 0; }
.salta:focus { left: 8px; top: 8px; z-index: 99; padding: 8px 14px; border-radius: 8px; background: var(--oro); color: var(--notte); font-weight: 700; }
body { margin: 0; background: var(--bg); color: var(--ink); font: 1.0625rem/1.6 "Atkinson Hyperlegible", "Segoe UI", system-ui, sans-serif; }
a { color: var(--brace); }
a:focus-visible, button:focus-visible, summary:focus-visible, input:focus-visible { outline: 3px solid var(--oro); outline-offset: 2px; }
.barra { background: var(--notte); color: #f6efe4; padding: 10px max(16px, env(safe-area-inset-left)); display: flex; align-items: center; gap: 12px; flex-wrap: wrap; position: sticky; top: 0; z-index: 20; }
.barra a.marchio { color: inherit; text-decoration: none; font-family: "Young Serif", Georgia, serif; display: flex; align-items: center; gap: 10px; }
.barra img { width: 34px; height: 34px; }
.barra .azioni { margin-left: auto; display: flex; gap: 8px; flex-wrap: wrap; }
.barra .azioni a { font: 700 .88rem inherit; font-family: inherit; padding: 7px 14px; border-radius: 99px; border: 1.5px solid rgba(253,233,176,.45); color: var(--alba); text-decoration: none; }
.barra .azioni .pieno { background: var(--oro); border-color: var(--oro); color: var(--notte); }
.sfondo { background: linear-gradient(160deg, var(--notte) 0%, var(--notte2) 62%, #3a2413 100%); color: #f6efe4; }
.hero { max-width: 1080px; margin: 0 auto; padding: 34px 18px 40px; display: grid; grid-template-columns: 1.25fr .9fr; gap: 26px; align-items: center; }
.label { font: .74rem/1.4 "JetBrains Mono", ui-monospace, monospace; letter-spacing: .13em; text-transform: uppercase; color: var(--oro); }
.hero h1 { font-family: "Young Serif", Georgia, serif; font-weight: 400; line-height: 1.1; font-size: clamp(2rem, 1.4rem + 2.6vw, 3.1rem); margin: 10px 0 14px; color: #fff7ea; }
.hero p.intro { font-size: 1.13rem; color: #e6dccb; max-width: 620px; }
.hero figure { margin: 0; text-align: center; }
.hero figure img { width: 100%; max-width: 340px; height: auto; }
.hero .pulsanti { display: flex; flex-wrap: wrap; gap: 10px; margin-top: 20px; }
.btn { display: inline-flex; align-items: center; gap: 7px; font: 700 .93rem "Atkinson Hyperlegible", sans-serif; padding: 10px 17px; border-radius: 99px; border: 2px solid var(--linea); background: var(--foglio); color: var(--ink); cursor: pointer; text-decoration: none; line-height: 1.2; }
.btn.pieno { background: var(--oro); border-color: var(--oro); color: var(--notte); }
.btn.scuro { background: transparent; border-color: rgba(253,233,176,.5); color: var(--alba); }
.link-zip { font: inherit; color: var(--brace); background: none; border: 0; padding: 0; cursor: pointer; text-decoration: underline; }
.btn:hover { filter: brightness(1.04); }
.fascia { background: var(--notte); color: #f2ead9; font-size: .92rem; padding: 10px 18px; text-align: center; }
.fascia b { color: var(--oro); }
main { max-width: 1080px; margin: 0 auto; padding: 10px 18px 60px; }
section { margin-top: 42px; }
h2 { font-family: "Young Serif", Georgia, serif; font-weight: 400; font-size: clamp(1.5rem, 1.2rem + 1.2vw, 2rem); line-height: 1.15; margin: 0 0 6px; }
.sottotitolo { color: var(--ink2); margin: 0 0 18px; max-width: 760px; }
/* Percorsi guidati */
.maschera { display: grid; grid-template-columns: 340px 1fr; gap: 18px; align-items: start; }
.scelta-box, .piano { background: var(--foglio); border: 1px solid var(--linea); border-radius: 16px; padding: 16px 18px; }
.scelta-box h3, .piano h3 { margin: 0 0 8px; font-size: 1rem; }
.gruppo-bottoni { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 14px; }
.scegli-os, .scegli-ob { font: 700 .88rem "Atkinson Hyperlegible", sans-serif; padding: 8px 14px; border-radius: 10px; border: 1.5px solid var(--linea); background: var(--bg); color: var(--ink); cursor: pointer; }
.scegli-os[aria-pressed="true"], .scegli-ob[aria-pressed="true"] { background: var(--notte); border-color: var(--notte); color: var(--alba); }
.ob { display: grid; grid-template-columns: 38px 1fr; gap: 4px 10px; width: 100%; text-align: left; align-items: center; padding: 10px 12px; border-radius: 12px; border: 1.5px solid var(--linea); background: var(--bg); color: var(--ink); cursor: pointer; margin-bottom: 8px; font: inherit; }
.ob svg { width: 26px; height: 26px; grid-row: span 2; color: var(--brace); }
.ob b { font-size: .98rem; }
.ob span { font-size: .82rem; color: var(--ink2); line-height: 1.3; }
.ob[aria-pressed="true"] { border-color: var(--fuoco); background: var(--morbido); box-shadow: inset 4px 0 0 var(--fuoco); }
.piano-testa { display: flex; flex-wrap: wrap; gap: 10px; align-items: baseline; justify-content: space-between; border-bottom: 1px solid var(--linea); padding-bottom: 10px; margin-bottom: 12px; }
.piano-testa h3 { font-family: "Young Serif", Georgia, serif; font-weight: 400; font-size: 1.3rem; margin: 0; }
.progresso { font-size: .86rem; color: var(--ink2); }
ol.passi { list-style: none; counter-reset: passo; padding: 0; margin: 0; display: grid; gap: 10px; }
ol.passi > li { counter-increment: passo; display: grid; grid-template-columns: 28px 1fr; gap: 4px 10px; padding: 10px 12px; border: 1px solid var(--linea); border-radius: 12px; background: var(--bg); }
ol.passi > li::before { content: counter(passo); font: 700 .85rem "JetBrains Mono", monospace; width: 26px; height: 26px; border-radius: 50%; background: var(--notte); color: var(--alba); display: grid; place-items: center; grid-row: span 3; }
.passo-riga { display: flex; align-items: flex-start; gap: 8px; }
.passo-riga input { width: 20px; height: 20px; flex: none; margin-top: 2px; accent-color: var(--fuoco); }
.passo-azioni { display: flex; flex-wrap: wrap; gap: 8px; align-items: center; margin-left: 28px; }
.passo-azioni code { font: .82rem/1.4 "JetBrains Mono", ui-monospace, monospace; background: #14232e; color: #fde9b0; padding: 4px 8px; border-radius: 7px; overflow-wrap: anywhere; }
.btn.mini { padding: 6px 12px; font-size: .82rem; }
.piano-azioni { display: flex; flex-wrap: wrap; gap: 8px 14px; align-items: center; margin-top: 14px; }
.avvertenza { margin-top: 12px; padding: 10px 14px; border-radius: 10px; background: var(--morbido); border-left: 3px solid var(--fuoco); font-size: .9rem; }
/* Schede script */
.barra-os { display: flex; flex-wrap: wrap; gap: 10px; align-items: center; margin-bottom: 14px; }
.tab-os { display: inline-flex; align-items: center; gap: 8px; font: 700 .95rem "Atkinson Hyperlegible", sans-serif; padding: 9px 16px; border-radius: 99px; border: 2px solid var(--linea); background: var(--foglio); color: var(--ink); cursor: pointer; }
.tab-os svg { width: 20px; height: 20px; }
.tab-os[aria-selected="true"] { background: var(--notte); border-color: var(--notte); color: var(--alba); }
.cerca { display: flex; align-items: center; gap: 8px; margin-left: auto; }
.cerca label { font-size: .85rem; color: var(--ink2); }
.cerca input { font: 1rem "Atkinson Hyperlegible", sans-serif; padding: 8px 12px; border-radius: 99px; border: 1.5px solid var(--linea); background: var(--foglio); color: var(--ink); min-width: 190px; }
.nota-os { font-size: .92rem; color: var(--ink2); margin: 0 0 14px; }
.griglia-schede { display: grid; grid-template-columns: repeat(auto-fill, minmax(min(100%, 310px), 1fr)); gap: 14px; }
.scheda { background: var(--foglio); border: 1px solid var(--linea); border-radius: 15px; padding: 14px 16px 12px; display: flex; flex-direction: column; }
.scheda-testa { display: flex; gap: 6px; flex-wrap: wrap; margin-bottom: 6px; }
.chip { font: 700 .72rem/1 "JetBrains Mono", ui-monospace, monospace; letter-spacing: .04em; padding: 5px 8px; border-radius: 99px; text-transform: uppercase; }
.chip.cat { background: var(--morbido); color: var(--brace); }
.chip.rischio.basso { background: var(--verde-morbido); color: var(--verde); }
.chip.rischio.medio { background: #fde2cf; color: #8a3a10; }
@media (prefers-color-scheme: dark) { .chip.rischio.medio { background: #3a2413; color: #ffc79e; } }
.scheda h3 { font-family: "Young Serif", Georgia, serif; font-weight: 400; font-size: 1.22rem; line-height: 1.2; margin: 0 0 2px; }
.scheda-files { font: .78rem "JetBrains Mono", ui-monospace, monospace; color: var(--ink2); margin: 0 0 8px; }
.scheda-desc { margin: 0 0 8px; font-size: .95rem; }
.scheda-uso { margin: 0 0 10px; font-size: .84rem; color: var(--ink2); }
.azioni-script { display: flex; flex-wrap: wrap; gap: 8px; margin-bottom: 8px; }
details summary { cursor: pointer; font-weight: 700; font-size: .86rem; color: var(--brace); }
pre.codice { margin: 8px 0 0; padding: 12px 12px; border-radius: 10px; background: #101b24; color: #e9eef2; font: .78rem/1.5 "JetBrains Mono", ui-monospace, monospace; overflow-x: auto; max-height: 340px; white-space: pre; }
.vuoto { color: var(--ink2); font-style: italic; }
/* Link suite */
.suite { display: grid; gap: 18px; }
.blocco-suite { background: var(--foglio); border: 1px solid var(--linea); border-radius: 16px; padding: 16px 20px; }
.titolo-suite { display: flex; align-items: center; gap: 10px; flex-wrap: wrap; font-size: 1.35rem; margin: 0 0 6px; }
.titolo-suite small { font-family: "Atkinson Hyperlegible", sans-serif; font-size: .82rem; font-weight: 400; color: var(--ink2); }
.blocco-suite h3 { font-size: 1rem; margin: 16px 0 4px; color: var(--brace); }
.blocco-suite ol { margin: 0; padding-left: 22px; }
.blocco-suite li { margin: 7px 0; }
.link-nota { display: block; font-size: .86rem; color: var(--ink2); }
/* Guida PDF */
.riquadro-pdf { display: grid; grid-template-columns: 1fr auto; gap: 16px; align-items: center; background: linear-gradient(140deg, var(--verde-morbido), var(--foglio)); border: 1px solid var(--linea); border-radius: 16px; padding: 20px 22px; }
.riquadro-pdf h3 { font-family: "Young Serif", Georgia, serif; font-weight: 400; font-size: 1.35rem; margin: 0 0 6px; }
.riquadro-pdf ul { margin: 6px 0 0; padding-left: 20px; font-size: .93rem; }
.comandi-pronti { display: grid; grid-template-columns: 1fr 1fr; gap: 16px; margin: 14px 0 0; }
.comando-pronto { background: #101b24; color: #e9eef2; border-radius: 16px; padding: 18px 20px; display: flex; flex-direction: column; gap: 10px; }
.comando-pronto h3 { font-family: "Young Serif", Georgia, serif; font-weight: 400; font-size: 1.2rem; color: var(--alba); margin: 0; }
.comando-pronto p { margin: 0; font-size: .9rem; color: #cfd9e0; }
.comando-pronto code { background: rgba(253,233,176,.12); color: #fde9b0; }
.comando-pronto pre.codice { margin: 0; padding: 12px 14px; background: rgba(8,14,18,.6); border: 1px solid rgba(253,233,176,.28); color: #fde9b0; font-size: .86rem; white-space: pre-wrap; word-break: break-all; max-height: none; }
.comando-pronto .btn { align-self: flex-start; background: var(--oro); border-color: var(--oro); color: var(--notte); }
@media (max-width: 760px) { .comandi-pronti { grid-template-columns: 1fr; } }
.licenza { background: var(--foglio); border: 1px solid var(--linea); border-radius: 16px; padding: 16px 20px; font-size: .93rem; }
.licenza b { color: var(--ink); }
.piede { margin-top: 40px; padding-top: 14px; border-top: 1px solid var(--linea); font-size: .86rem; color: var(--ink2); }
.vivo { min-height: 1.2em; font-size: .85rem; color: var(--verde); }
@media (max-width: 820px) {
  .hero { grid-template-columns: 1fr; padding-top: 24px; }
  .hero figure { order: -1; }
  .hero figure img { max-width: 220px; }
  .maschera { grid-template-columns: 1fr; }
  .riquadro-pdf { grid-template-columns: 1fr; }
  .cerca { margin-left: 0; width: 100%; }
  .cerca input { flex: 1; min-width: 0; }
}
@media print {
  @page { size: A4; margin: 16mm 15mm; }
  body { background: #fff; color: #1c2730; font-size: 10.5pt; }
  .barra, .sfondo, .fascia, .maschera .scelta-box, #script, #link, #pdf-guida, #licenza, .piede, .salta, .piano-azioni, .avvertenza { display: none !important; }
  main { max-width: none; padding: 0; }
  section { margin: 0; }
  #percorsi > .sottotitolo, #percorsi > h2 { display: none; }
  .maschera { display: block; }
  .piano { border: 0; padding: 0; }
  .piano::before { content: "Cassetta degli attrezzi · scheda intervento · danilodauria.github.io"; display: block; font-size: 8.5pt; color: #4f5c68; border-bottom: 2px solid #e8702a; padding-bottom: 3mm; margin-bottom: 5mm; }
  ol.passi > li { break-inside: avoid; background: #fff; border-color: #cfc4b2; }
  .passo-azioni .btn { display: none; }
  #comandi-pronti .btn { display: none !important; }
}
"""

JS = r"""
(function () {
  var OS = ["windows", "linux", "mac"];
  var stato = { os: "windows", obiettivo: "ripara" };
  var SCRIPTS = window.CASSETTA_SCRIPT || {};
  var PERCORSI = window.CASSETTA_PERCORSI || {};
  var etichetteOs = { windows: "Windows", linux: "Linux", mac: "macOS" };
  var etichetteOb = { ripara: "Ripara", aggiorna: "Aggiorna", ottimizza: "Ottimizza", backup: "Metti al sicuro" };

  /* --- Schede script: schede per sistema e ricerca --- */
  function mostraOs(os) {
    document.querySelectorAll(".tab-os").forEach(function (b) {
      b.setAttribute("aria-selected", b.getAttribute("data-os") === os ? "true" : "false");
    });
    document.querySelectorAll(".sezione-os").forEach(function (p) {
      p.hidden = p.getAttribute("data-os-pannello") !== os;
    });
    filtra();
  }
  function filtra() {
    var q = (document.getElementById("cerca-testo").value || "").toLowerCase().trim();
    var visibili = 0, totali = 0;
    document.querySelectorAll(".sezione-os").forEach(function (p) {
      if (p.hidden) return;
      p.querySelectorAll(".scheda").forEach(function (c) {
        totali++;
        var ok = !q || c.textContent.toLowerCase().indexOf(q) !== -1;
        c.hidden = !ok;
        if (ok) visibili++;
      });
    });
    document.getElementById("conta-script").textContent = visibili + " di " + totali + " script";
    document.getElementById("nessun-risultato").hidden = visibili !== 0;
  }
  document.querySelectorAll(".tab-os").forEach(function (b) {
    b.addEventListener("click", function () { mostraOs(b.getAttribute("data-os")); });
  });
  document.getElementById("cerca-testo").addEventListener("input", filtra);

  var LEGGIMI =     "CASSETTA DEGLI ATTREZZI DEL TECNICO\r\n" +
    "Danilo D'Auria \u00b7 danilodauria.github.io/cassetta/\r\n" +
    "\r\n" +
    "Come si usa\r\n" +
    "- Windows: doppio clic sul file .bat; dove serve, tasto destro > Esegui come amministratore.\r\n" +
    "- Linux (Debian/Ubuntu) e macOS: dal Terminale, nella cartella di questo file:\r\n" +
    "    bash nome-script.sh        (per i comandi che lo richiedono: sudo bash nome-script.sh)\r\n" +
    "- Leggete sempre il file prima di eseguirlo: e' testo semplice con i commenti in italiano.\r\n" +
    "- Fate un backup dei dati prima di qualunque riparazione o pulizia.\r\n" +
    "\r\n" +
    "Sicurezza\r\n" +
    "Gli script non inviano dati online, non contengono credenziali ne' numeri di telefono.\r\n" +
    "Sono offerti cosi' come sono, senza garanzia: nessuno script sostituisce la diagnosi.\r\n" +
    "\r\n" +
    "Licenza\r\n" +
    "Codice MIT \u00b7 testi e grafica CC BY-NC-SA 4.0 \u00b7 \u00a9 2026 Danilo D'Auria.\r\n";
  var CRC = [];
  (function () { for (var n = 0; n < 256; n++) { var c = n; for (var k = 0; k < 8; k++) c = (c & 1) ? (0xEDB88320 ^ (c >>> 1)) : (c >>> 1); CRC[n] = c >>> 0; } })();
  function crc32(u8) { var crc = 0xFFFFFFFF; for (var i = 0; i < u8.length; i++) crc = (crc >>> 8) ^ CRC[(crc ^ u8[i]) & 0xFF]; return (crc ^ 0xFFFFFFFF) >>> 0; }
  function creaZip(voci) {
    var enc = new TextEncoder(), parti = [], centro = [], offset = 0;
    voci.forEach(function (v) {
      var nome = enc.encode(v.nome), dati = enc.encode(v.dati), crc = crc32(dati);
      var lh = new DataView(new ArrayBuffer(30));
      lh.setUint32(0, 0x04034b50, true); lh.setUint16(4, 20, true); lh.setUint16(6, 0x0800, true);
      lh.setUint16(8, 0, true); lh.setUint16(10, 0, true); lh.setUint16(12, 0x21, true);
      lh.setUint32(14, crc, true); lh.setUint32(18, dati.length, true); lh.setUint32(22, dati.length, true);
      lh.setUint16(26, nome.length, true); lh.setUint16(28, 0, true);
      parti.push(lh.buffer, nome, dati);
      var cd = new DataView(new ArrayBuffer(46));
      cd.setUint32(0, 0x02014b50, true); cd.setUint16(4, 20, true); cd.setUint16(6, 20, true); cd.setUint16(8, 0x0800, true);
      cd.setUint16(10, 0, true); cd.setUint16(12, 0, true); cd.setUint16(14, 0x21, true);
      cd.setUint32(16, crc, true); cd.setUint32(20, dati.length, true); cd.setUint32(24, dati.length, true);
      cd.setUint16(28, nome.length, true); cd.setUint32(42, offset, true);
      centro.push(cd.buffer, nome);
      offset += 30 + nome.length + dati.length;
    });
    var dimC = centro.reduce(function (s, p) { return s + (p.byteLength || p.length); }, 0);
    var fine = new DataView(new ArrayBuffer(22));
    fine.setUint32(0, 0x06054b50, true); fine.setUint16(8, voci.length, true); fine.setUint16(10, voci.length, true);
    fine.setUint32(12, dimC, true); fine.setUint32(16, offset, true);
    return new Blob(parti.concat(centro, [fine.buffer]), { type: "application/zip" });
  }
  function scaricaZip() {
    var voci = [{ nome: "cassetta-attrezzi/LEGGIMI.txt", dati: LEGGIMI }];
    document.querySelectorAll(".scheda").forEach(function (c) {
      var rel = c.querySelector(".scheda-files").textContent.trim();
      var pre = c.querySelector("pre.codice");
      if (!pre) return;
      var testo = pre.textContent;
      if (rel.slice(-4) === ".bat") testo = testo.replace(/\n/g, "\r\n");
      voci.push({ nome: "cassetta-attrezzi/script/" + rel, dati: testo });
    });
    var blob = creaZip(voci), url = URL.createObjectURL(blob);
    var a = document.createElement("a"); a.href = url; a.download = "cassetta-attrezzi.zip";
    document.body.appendChild(a); a.click(); document.body.removeChild(a);
    setTimeout(function () { URL.revokeObjectURL(url); }, 4000);
  }
  document.querySelectorAll("[data-scarica-zip]").forEach(function (b) { b.addEventListener("click", scaricaZip); });

  /* --- Copia negli appunti --- */
  function copia(testo, bottone) {
    function fatto() {
      var vecchio = bottone.textContent;
      bottone.textContent = "Copiato";
      setTimeout(function () { bottone.textContent = vecchio; }, 1600);
    }
    if (navigator.clipboard && navigator.clipboard.writeText) {
      navigator.clipboard.writeText(testo).then(fatto).catch(function () { copiaVecchio(testo); fatto(); });
    } else { copiaVecchio(testo); fatto(); }
  }
  function copiaVecchio(testo) {
    var t = document.createElement("textarea");
    t.value = testo; t.setAttribute("readonly", ""); t.style.position = "fixed"; t.style.left = "-9999px";
    document.body.appendChild(t); t.select();
    try { document.execCommand("copy"); } catch (e) {}
    document.body.removeChild(t);
  }
  document.querySelectorAll("[data-copia]").forEach(function (b) {
    b.addEventListener("click", function () {
      var pre = document.getElementById(b.getAttribute("data-copia") + "-codice");
      if (pre) copia(pre.textContent.replace(/\r\n/g, "\n"), b);
    });
  });

  /* --- Percorsi guidati --- */
  function renderPiano() {
    var os = stato.os, ob = stato.obiettivo;
    var passi = (PERCORSI[os] && PERCORSI[os][ob]) || [];
    var lista = document.getElementById("lista-passi");
    lista.innerHTML = "";
    document.getElementById("piano-titolo").textContent = etichetteOb[ob] + " · " + etichetteOs[os];
    var fatti = 0;
    passi.forEach(function (p, i) {
      var li = document.createElement("li");
      var riga = document.createElement("label");
      riga.className = "passo-riga";
      var cb = document.createElement("input");
      cb.type = "checkbox"; cb.id = "passo-" + i;
      cb.addEventListener("change", aggiornaProgresso);
      var span = document.createElement("span");
      span.textContent = p.t;
      riga.appendChild(cb); riga.appendChild(span);
      li.appendChild(riga);
      if (p.script && SCRIPTS[p.script]) {
        var sc = SCRIPTS[p.script];
        var az = document.createElement("div");
        az.className = "passo-azioni";
        var code = document.createElement("code");
        code.textContent = p.cmd || sc.nome;
        az.appendChild(code);
        var copiaBtn = document.createElement("button");
        copiaBtn.type = "button"; copiaBtn.className = "btn mini"; copiaBtn.textContent = "Copia comando";
        copiaBtn.addEventListener("click", function () { copia(p.cmd || sc.nome, copiaBtn); });
        az.appendChild(copiaBtn);
        var link = document.createElement("a");
        link.className = "btn mini"; link.href = sc.file; link.setAttribute("download", ""); link.textContent = "Scarica";
        az.appendChild(link);
        var schedaLink = document.createElement("a");
        schedaLink.className = "btn mini"; schedaLink.href = "#" + sc.ancora; schedaLink.textContent = "Vedi scheda";
        schedaLink.addEventListener("click", function () { mostraOs(sc.os); });
        az.appendChild(schedaLink);
        li.appendChild(az);
      }
      lista.appendChild(li);
    });
    document.getElementById("piano-vuoto").hidden = passi.length !== 0;
    aggiornaProgresso();
  }
  function aggiornaProgresso() {
    var caselle = document.querySelectorAll("#lista-passi input[type=checkbox]");
    var fatte = 0;
    caselle.forEach(function (c) { if (c.checked) fatte++; });
    document.getElementById("progresso").textContent = caselle.length ? ("Passi fatti: " + fatte + " di " + caselle.length) : "";
  }
  document.querySelectorAll(".scegli-os").forEach(function (b) {
    b.addEventListener("click", function () {
      stato.os = b.getAttribute("data-os");
      document.querySelectorAll(".scegli-os").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      renderPiano();
    });
  });
  document.querySelectorAll(".scegli-ob").forEach(function (b) {
    b.addEventListener("click", function () {
      stato.obiettivo = b.getAttribute("data-ob");
      document.querySelectorAll(".scegli-ob").forEach(function (x) { x.setAttribute("aria-pressed", x === b ? "true" : "false"); });
      renderPiano();
    });
  });
  document.getElementById("stampa-piano").addEventListener("click", function () { window.print(); });

  /* Avvio */
  mostraOs("windows");
  renderPiano();
})();
"""


def pagina(elenco):
    os_bottoni = "".join(
        '<button type="button" class="tab-os" role="tab" aria-selected="%s" data-os="%s">%s<span>%s</span></button>'
        % ("true" if s["id"] == "windows" else "false", s["id"], ICONE[s["id"]], E(s["nome"]))
        for s in SISTEMI)
    os_scelta = "".join(
        '<button type="button" class="scegli-os" aria-pressed="%s" data-os="%s">%s</button>'
        % ("true" if s["id"] == "windows" else "false", s["id"], E(s["nome"]))
        for s in SISTEMI)
    ob_scelta = "".join(
        '<button type="button" class="ob scegli-ob" aria-pressed="%s" data-ob="%s">%s<span><b>%s</b><span>%s</span></span></button>'
        % ("true" if oid == "ripara" else "false", oid, ICONE[oid], E(nome), E(descr))
        for oid, nome, descr in OBIETTIVI)
    js_dati = {
        "script": {s["rel"]: {"nome": s["nome"], "file": "script/" + s["rel"], "ancora": slug(s["rel"]), "os": s["os"]}
                   for s in elenco},
        "percorsi": PERCORSI,
    }
    dati_js = "window.CASSETTA_SCRIPT=%s;window.CASSETTA_PERCORSI=%s;" % (
        __import__("json").dumps(js_dati["script"], ensure_ascii=False),
        __import__("json").dumps(js_dati["percorsi"], ensure_ascii=False))
    totale = len(elenco)
    testa = """<!doctype html>
<html lang="it">
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<title>Cassetta degli attrezzi del tecnico · Danilo D'Auria</title>
<meta name="description" content="La cassetta degli attrezzi per l'assistenza: script pronti per Windows, Linux e macOS, percorsi guidati per riparare, aggiornare e ottimizzare, collegamenti alle suite ufficiali e guida in PDF da scaricare.">
<link rel="canonical" href="https://danilodauria.github.io/cassetta/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Danilo D&#x27;Auria">
<meta property="og:locale" content="it_IT">
<meta property="og:title" content="La cassetta degli attrezzi del tecnico">
<meta property="og:description" content="Script pronti, percorsi guidati e collegamenti utili per Windows, Linux e macOS: riparare, aggiornare, ottimizzare, anche senza Internet.">
<meta property="og:url" content="https://danilodauria.github.io/cassetta/">
<meta property="og:image" content="https://danilodauria.github.io/anteprime/cassetta-it.jpg">
<meta property="og:image:width" content="1200">
<meta property="og:image:height" content="630">
<meta property="og:image:type" content="image/jpeg">
<meta property="og:image:alt" content="La cassetta degli attrezzi del tecnico">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="La cassetta degli attrezzi del tecnico">
<meta name="twitter:description" content="Script pronti, percorsi guidati e collegamenti utili per Windows, Linux e macOS.">
<meta name="twitter:image" content="https://danilodauria.github.io/anteprime/cassetta-it.jpg">
<link rel="icon" href="../fenice.svg" type="image/svg+xml">
<link rel="manifest" href="../manifest.webmanifest">
<meta name="theme-color" content="#14232e">
<link rel="stylesheet" href="../fonti/fonti.css">
<!-- Cassetta degli attrezzi per l'assistenza · testi e grafica © 2026 Danilo D'Auria, CC BY-NC-SA 4.0 · codice MIT -->
<style>__CSS__</style>
"""
    corpo = """
<a class="salta" href="#contenuto">Salta al contenuto</a>
<header class="barra">
  <a class="marchio" href="../"><img src="../fenice.svg" alt="" width="34" height="34"><span>Danilo D'Auria</span></a>
  <div class="azioni">
    <a href="../guide/">Guide gratuite</a>
    <a href="../pdf/Cassetta_attrezzi_tecnico.pdf" download>Guide PDF</a>
    <a href="../pdf/Manuale_Comandi_Danilo_DAuria.pdf" download>Manuale PDF</a>
    <a class="pieno" href="../">Torna al sito</a>
  </div>
</header>
<div class="sfondo">
  <div class="hero">
    <div>
      <p class="label">Cassetta degli attrezzi · per tecnici e appassionati</p>
      <h1>Ripara, aggiorna, ottimizza. Anche senza Internet.</h1>
      <p class="intro">Script pronti all'uso per Windows, Linux (Debian e Ubuntu) e macOS, percorsi guidati che dicono cosa fare in ordine, le suite ufficiali dei sistemi operativi e una guida in PDF da portare con sé. Questa pagina si salva nel browser: senza rete resta la cassetta, con i comandi da copiare e i file da scaricare.</p>
      <div class="pulsanti">
        <a class="btn pieno" href="#percorsi">Apri un percorso guidato</a>
        <a class="btn scuro" href="#script">Vai agli script</a>
        <a class="btn scuro" href="#github-di-casa">GitHub di casa (.exe / .deb)</a>
        <a class="btn scuro" href="../pdf/Cassetta_attrezzi_tecnico.pdf" download>Scarica la guida PDF</a>
        <a class="btn scuro" href="../pdf/Manuale_Comandi_Danilo_DAuria.pdf" download>Manuale dei comandi PDF</a>
        <button type="button" class="btn scuro" data-scarica-zip>Scarica tutto (.zip)</button>
      </div>
    </div>
    <figure>
      <img src="attrezzi.svg" width="680" height="520" alt="Illustrazione: una cassetta degli attrezzi con chiave inglese, cacciavite e la fenice del sito.">
    </figure>
  </div>
</div>
<p class="fascia"><b>__TOTALE__ script</b> divisi per sistema e categoria · 4 percorsi guidati · <b>guida PDF</b> e <b>manuale dei comandi PDF</b> · funziona anche offline</p>
<main id="contenuto" tabindex="-1">

  <section id="github-di-casa" aria-labelledby="titolo-gdc">
    <h2 id="titolo-gdc">GitHub di casa: il tuo GitHub sul PC, anche senza Internet</h2>
    <p class="sottotitolo">Un programma unico che installa e configura tutto da solo: un sosia di GitHub (Gitea su Windows, Forgejo su Linux) con i tuoi repository, il sito e i progetti in locale su <code>http://localhost:8080</code> e un pulsante che scarica le novità da GitHub. Chiede solo il nome utente GitHub, l'email e una password per l'account di casa. Funziona offline: Windows 10/11 a 64 bit, Linux Debian, Ubuntu, Mint e derivate.</p>
    <div class="riquadro-pdf">
      <div>
        <h3>Come si usa</h3>
        <ul>
          <li><b>Windows 10 e 11 (64 bit):</b> scarica l'eseguibile e fai doppio clic. Chiede i permessi di amministratore, installa Git e Python se mancano, Gitea, il programma di sincronizzazione e i pulsanti sul Desktop.</li>
          <li><b>Linux Debian, Ubuntu, Mint:</b> scarica il pacchetto <code>.deb</code> e installalo con <code>sudo apt install ./GitHubDiCasa-Linux.deb</code>, poi avvia «Installa GitHub di casa» dal menu e inserisci anche la password del computer.</li>
          <li><b>Passo passo, comandi e configurazione:</b> <a href="https://github.com/danilodauria/github-di-casa">github.com/danilodauria/github-di-casa</a>.</li>
        </ul>
        <p>Dopo l'installazione: GitHub di casa su <code>http://localhost:3000</code>, sito e progetti su <code>http://localhost:8080</code>, controllo automatico delle novità ogni 30 minuti. Windows 7 e 8.1 non possono avere il server Gitea: lì si usa l'archivio sfogliabile con <code>AGGIORNA-ARCHIVIO.bat</code>.</p>
      </div>
      <div style="display:flex;flex-direction:column;gap:8px;">
        <a class="btn pieno" href="https://github.com/danilodauria/github-di-casa/releases/latest/download/GitHubDiCasa-Windows.exe" download>Scarica per Windows (.exe)</a>
        <a class="btn pieno" href="https://github.com/danilodauria/github-di-casa/releases/latest/download/GitHubDiCasa-Linux.deb" download>Scarica per Linux (.deb)</a>
        <a class="btn scuro" href="https://github.com/danilodauria/github-di-casa#leggi-prima">Guida passo passo</a>
      </div>
    </div>
  </section>

  <section id="comandi-pronti" aria-labelledby="titolo-comandi-pronti">
    <h2 id="titolo-comandi-pronti">I comandi pronti: WinUtil e LinUtil (ChristITStick)</h2>
    <p class="sottotitolo">Una riga da copiare e incollare: <b>WinUtil</b> su Windows e <b>LinUtil</b> su Linux sono la suite gratuita e open source (licenza MIT) di Chris Titus Tech per installare programmi, applicare ritocchi, riparare e ottimizzare. Si usano solo dall'indirizzo ufficiale <code>christitus.com</code>.</p>
    <div class="comandi-pronti">
      <div class="comando-pronto">
        <h3>Windows · WinUtil (PowerShell come amministratore)</h3>
        <p>Apri PowerShell come amministratore (tasto destro sul menu Start › Terminale (amministratore)), incolla il comando e premi Invio. Compare la finestra di WinUtil: Install, Tweaks, Config, Updates, Winfeatures, Fixes.</p>
        <pre class="codice" id="winutil-codice"><code>irm https://christitus.com/win | iex</code></pre>
        <button type="button" class="btn copia" data-copia="winutil">Copia il comando</button>
        <p>Oppure tutto in un colpo da <b>Win + R</b> (Esegui): <code>powershell -NoProfile -ExecutionPolicy Bypass -Command "irm https://christitus.com/win | iex"</code></p>
      </div>
      <div class="comando-pronto">
        <h3>Linux · LinUtil (terminale)</h3>
        <p>Apri il terminale (Ctrl + Alt + T), incolla il comando e premi Invio. Si apre il menu di LinUtil (si usa con le frecce e Invio) con i programmi e gli strumenti da installare.</p>
        <pre class="codice" id="linutil-codice"><code>curl -fsSL https://christitus.com/linux | sh</code></pre>
        <button type="button" class="btn copia" data-copia="linutil">Copia il comando</button>
        <p>Vale per Debian, Ubuntu, Mint e le altre distribuzioni: lo script scarica il programma adatto al PC.</p>
      </div>
    </div>
    <p class="nota-os">I due comandi eseguono codice scaricato da Internet: usali solo dall'indirizzo ufficiale, mai da link ricevuti per messaggio. <b>Vuoi tutti gli altri comandi?</b> Il <a href="../pdf/Manuale_Comandi_Danilo_DAuria.pdf" download>Manuale dei comandi</a> in PDF (17 capitoli, da salvare o stampare) spiega DOS, CMD e PowerShell per Windows e il terminale Linux, con esempi, ricette pronte e i comandi da non fare mai.</p>
  </section>

  <section id="percorsi" aria-labelledby="titolo-percorsi">
    <h2 id="titolo-percorsi">Percorsi guidati: dite cosa serve, la cassetta prepara la scheda</h2>
    <p class="sottotitolo">Scegliete il sistema e l'obiettivo. Compare una scheda con i passi nell'ordine giusto, i comandi da copiare e gli script da scaricare. Potete spuntare i passi fatti e stamparla: in stampa esce solo la scheda.</p>
    <div class="maschera">
      <div class="scelta-box">
        <h3>Sistema</h3>
        <div class="gruppo-bottoni" role="group" aria-label="Scegli il sistema operativo">__OS_SCELTA__</div>
        <h3>Obiettivo</h3>
        <div role="group" aria-label="Scegli l'obiettivo">__OB_SCELTA__</div>
      </div>
      <div class="piano" id="piano" aria-live="polite">
        <div class="piano-testa">
          <h3 id="piano-titolo">Ripara · Windows</h3>
          <span class="progresso" id="progresso"></span>
        </div>
        <ol class="passi" id="lista-passi"></ol>
        <p id="piano-vuoto" hidden class="vuoto">Nessun percorso per questa scelta.</p>
        <div class="piano-azioni">
          <button type="button" class="btn" id="stampa-piano">Stampa la scheda</button>
          <button type="button" class="btn" onclick="document.getElementById('lista-passi').querySelectorAll('input[type=checkbox]').forEach(function(c){c.checked=false;c.dispatchEvent(new Event('change'));})">Azzera le spunte</button>
        </div>
        <p class="avvertenza"><b>Prima di tutto:</b> copiate i dati importanti. Gli script con il bollino «da fare con attenzione» chiedono conferma o i permessi di amministratore e non cancellano file personali. Leggete sempre il codice prima di eseguirlo: è lì sotto, in chiaro.</p>
      </div>
    </div>
  </section>

  <section id="script" aria-labelledby="titolo-script">
    <h2 id="titolo-script">Script pronti all'uso</h2>
    <p class="sottotitolo">Ogni script è un file di testo leggibile, con commenti in italiano e la licenza MIT. Potete copiarlo, scaricarlo o guardarlo prima di usarlo. Non invia dati online e non contiene numeri di telefono o credenziali.</p>
    <div class="barra-os">
      <div role="tablist" aria-label="Sistema degli script" style="display:flex;flex-wrap:wrap;gap:8px;">__OS_BOTTONI__</div>
      <div class="cerca">
        <label for="cerca-testo">Cerca</label>
        <input type="search" id="cerca-testo" placeholder="rete, backup, disco...">
      </div>
    </div>
    <p class="nota-os" aria-live="polite"><span id="conta-script"></span> · per gli script del sistema scelto. <button type="button" class="link-zip" data-scarica-zip>Scarica tutto in un solo ZIP</button>.</p>
    __SCHEDE__
    <p id="nessun-risultato" hidden class="vuoto">Nessuno script con questa parola. Provate con «rete», «disco», «backup» o «aggiorna».</p>
  </section>

  <section id="link" aria-labelledby="titolo-link">
    <h2 id="titolo-link">Suite e link utili, in ordine</h2>
    <p class="sottotitolo">I collegamenti ufficiali dei sistemi operativi e gli strumenti di soccorso, divisi per sistema e per scopo. Si aprono in una scheda nuova: senza Internet il browser mostra un avviso, ma la cassetta resta.</p>
    <div class="suite">__LINK__</div>
  </section>

  <section id="pdf-guida" aria-labelledby="titolo-pdf">
    <h2 id="titolo-pdf">Le guide in PDF, da scaricare</h2>
    <div class="riquadro-pdf">
      <div>
        <h3>Cassetta degli attrezzi del tecnico</h3>
        <p>Una guida A4 da stampare e tenere nella borsa: preparazione e sicurezza, riparare, aggiornare e ottimizzare su Windows, Linux e macOS, la tabella di tutti gli script, le chiavette di avvio e i link utili.</p>
        <ul>
          <li>prima pagina di consigli: backup, licenze, cosa non fare mai;</li>
          <li>i tre percorsi per ogni sistema, con i comandi;</li>
          <li>elenco completo degli script e delle suite;</li>
          <li>PDF etichettato, con segnalibri e font incorporati.</li>
        </ul>
      </div>
      <a class="btn pieno" href="../pdf/Cassetta_attrezzi_tecnico.pdf" download>Scarica il PDF</a>
    </div>
    <div class="riquadro-pdf" style="margin-top:16px;">
      <div>
        <h3>Comandi di Windows e Linux · il manuale del tecnico</h3>
        <p>Un vero manuale A4 da salvare sul dispositivo o stampare, con copertina e quarta di copertina: tutti i comandi DOS, CMD e PowerShell per Windows e il terminale Linux (Debian, Ubuntu, Mint), il traduttore CMD‑PowerShell, i comandi di WinUtil e LinUtil, le ricette pronte e i «mai» da non fare.</p>
        <ul>
          <li>17 capitoli con tabelle: comando, cosa fa, esempio;</li>
          <li>comandi in chiaro, da copiare e incollare, anche dalla carta;</li>
          <li>ricette complete per riparare, aggiornare, fare backup, liberare spazio;</li>
          <li>licenze: testi e grafica CC BY-NC-SA 4.0, codice e script MIT.</li>
        </ul>
      </div>
      <a class="btn pieno" href="../pdf/Manuale_Comandi_Danilo_DAuria.pdf" download>Scarica il manuale</a>
    </div>
  </section>

  <section id="offline" aria-labelledby="titolo-offline">
    <h2 id="titolo-offline">Portarla con sé, anche senza rete</h2>
    <ul>
      <li><b>Nel browser:</b> questa pagina si salva da sola nella copia offline del sito. La prima volta che la aprite con Internet, il browser la conserva; senza rete la riaprite e resta lì, con tutti gli script da copiare.</li>
      <li><b>Su una chiavetta:</b> scaricate il <button type="button" class="link-zip" data-scarica-zip>pacchetto completo</button>, il <a href="../pdf/Cassetta_attrezzi_tecnico.pdf" download>PDF della guida</a> e il <a href="../pdf/Manuale_Comandi_Danilo_DAuria.pdf" download>Manuale dei comandi</a>: dentro c'è tutto, anche senza browser.</li>
      <li><b>Sul computer del cliente:</b> gli script Windows sono <code>.bat</code> e si leggono con il Blocco note; quelli Linux e macOS sono <code>.sh</code> e si leggono con qualsiasi editor di testo.</li>
    </ul>
  </section>

  <section id="licenza" aria-labelledby="titolo-licenza">
    <h2 id="titolo-licenza">Licenza, sicurezza e responsabilità</h2>
    <div class="licenza">
      <p><b>Licenze.</b> Gli script e il codice di questa pagina sono <b>MIT</b> (usateli, modificate come volete, tenendo autore e licenza). I testi, la guida PDF, il Manuale dei comandi e la grafica sono <b>CC BY-NC-SA 4.0</b>: si condividono con attribuzione, senza uso commerciale e con la stessa licenza. Autore: Danilo D'Auria.</p>
      <p><b>Prima di usarli.</b> Gli script sono offerti «così come sono», senza garanzia che funzionino su ogni computer o che non causino perdita di dati. Fate sempre un backup, leggete il codice e usate la testa: nessuno script può sostituire la diagnosi di chi guarda il PC. I comandi con <code>sudo</code> o «Esegui come amministratore» cambiano il sistema: usateli solo se capite cosa fanno.</p>
      <p><b>Collegamenti e marchi.</b> I siti collegati non sono miei e valgono le loro condizioni; Windows, Linux, macOS, ChristITStick e gli altri nomi appartengono ai rispettivi titolari e sono citati solo per indirizzarvi agli strumenti giusti. Per limiti e diritti dei consumatori vale il <a href="../accessibilita.html#disclaimer">disclaimer del sito</a>.</p>
    </div>
  </section>

  <p class="piede">Danilo D'Auria · Tecnologia Gentile · <a href="../">danilodauria.github.io</a> · <a href="../accessibilita.html">Accessibilità</a> · <a href="../privacy.html">Informativa privacy</a> · <a href="../stato.html">Stato del sito</a> · testi CC BY-NC-SA 4.0 · codice MIT</p>
</main>
<script>__DATI__</script>
<script>__JS__</script>
</html>
"""
    corpo = (corpo.replace("__TOTALE__", str(totale))
             .replace("__OS_SCELTA__", os_scelta)
             .replace("__OB_SCELTA__", ob_scelta)
             .replace("__OS_BOTTONI__", os_bottoni)
             .replace("__SCHEDE__", schede_html(elenco))
             .replace("__LINK__", collegamenti_html())
             .replace("__DATI__", dati_js)
             .replace("__JS__", JS))
    return testa.replace("__CSS__", CSS) + corpo


def main():
    elenco = leggi_script()
    if len(elenco) < 6:
        raise SystemExit("Troppi pochi script: controllo cassetta/script/")
    testo = pagina(elenco)
    if os.path.exists(PAGINA):
        vecchio = open(PAGINA, encoding="utf-8").read()
        if vecchio == testo:
            print("Pagina già aggiornata.")
        else:
            open(PAGINA, "w", encoding="utf-8", newline="\n").write(testo)
            print("Pagina riscritta: cassetta/index.html")
    else:
        open(PAGINA, "w", encoding="utf-8", newline="\n").write(testo)
        print("Pagina creata: cassetta/index.html")
    for s in elenco:
        print(" -", s["rel"], "·", s["meta"]["CATEGORIA"], "· rischio", s["meta"]["RISCHIO"])
    print("Script: %d · pagina: %d byte" % (len(elenco), len(testo.encode("utf-8"))))
    return 0


if __name__ == "__main__":
    sys.exit(main())
