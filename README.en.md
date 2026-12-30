# danilodauria.github.io

Italian: [README.md](README.md)

Presentation site of **Danilo D'Auria** — Tecnologia Gentile (Gentle Technology).

The page is a single file, `index.html`, and everything it needs is in here: fonts, translations, data, PDFs. The table says what each file is for, so you can find the one to touch right away.

## Today's numbers

`strumenti/numeri-readme.py` writes them by reading the repository again, and the weekly check keeps them aligned: this table does not age on its own. A run with no changes changes nothing.

<!--NUMERI-->
| Item | Count |
|---|---|
| HTML pages | 66 |
| Free guides | 6, in 6 languages |
| Site phrases | 1246, translated per language: 1216 · 1216 · 1216 · 1216 · 1216 |
| Public projects | 14 |
| Weight of `index.html` | 115 KB |
| Scripts in `strumenti/` | 49 |
| GitHub Actions robots | 10 |
| Files in the repository | 387 |
<!--/NUMERI-->

## Version 1.0.0 — stable point (1 December 2026)

The site is complete and checked: one page in six languages, six translated guides, PDFs and social previews, offline copy and automatic checks. The code is MIT, the content is CC BY-NC-SA 4.0. From here on it is released this way.

| Item | Where |
|---|---|
| What changed in this version | `CHANGELOG.md` (Italian) |
| How to contribute | `CONTRIBUTING.md` (Italian) · `CONTRIBUTING.en.md` (English) |
| Report a security problem | `SECURITY.md` (Italian) |
| Proposed improvements, with priority and status | `PROPOSTE.md` (Italian) · `PROPOSTE.en.md` (English) |

The site is published. The improvements still open are listed in `PROPOSTE.md` (codes B01, B06, B07, B08 and others).

| File | What it contains |
|---|---|
| `index.html` | The complete page (projects, book, services, Green-Tech, partner memberships, calls, frequently asked questions, contacts) and the site search (button in the bar, or Ctrl K): it looks at sections, calls, offers, PDFs and the text inside the guides (which it downloads on first opening, in the chosen language), the light or dark theme at will (with no choice it follows the device), large text and high contrast |
| `script.<fingerprint>.js` | The page code (search, languages, computer test, calculators, booking and forms), kept outside `index.html`: the name carries the content fingerprint, so the browser can cache it forever and the service worker includes it in the offline copy. If the code changes, the file gets a new name (the fingerprint is of the content); in the page the characters above the fold have `preload` |
| `stile.<fingerprint>.css` | The page stylesheet (layout, colours, cards), kept outside `index.html` with the same scheme as the script: the name carries the content fingerprint, so the browser can cache it forever and the service worker includes it in the offline copy; the fonts stay in `fonti/fonti.css`. If the style changes, the file gets a new name |
| `404.html` | The page GitHub Pages shows when an address does not exist: it explains what happened and lists the **six guides** one by one, the **check-up booking**, the email and the home page, with a note in English. It has a `description` but no `canonical` (it has no address of its own) and asks search engines not to list it; it does not appear in the sitemap |
| `accessibilita.html` | The accessibility statement: which level the site aims at (WCAG 2.1 AA), what was checked, the limits that remain (PDFs not certified PDF/UA with an official validator, third-party videos) and how to report a problem; at the bottom there is the **disclaimer** (informational content and not advice, tools «as they are», limits of liability, consumer rights), linked from the footer of the home page. It is in the sitemap |
| `stato.html` | The public «Stato del sito» (Site status) page: date and result of the last weekly check, site version, published projects, open proposed improvements, phrases still to translate and things to fix or watch. The weekly check rewrites it (`strumenti/stato.py`) |
| `privacy.html` | The privacy notice: who the data controller is, what the site does not do, the booking data on Cal.com, cookie-free statistics with GoatCounter, the other providers (GitHub, Gmail), cookies, how long data is kept and the rights. It is linked from the footer of the home page and from the accessibility statement, and it is in the sitemap |
| `video/seconda-vita-digitale.mp4` | The video «Seconda vita digitale» (2 minutes and a half, 720×1280): the page downloads it only when you open it (`preload="none"`) and shows a placeholder drawn inside the page (SVG, 0 bytes of network) instead of an image: the JPEG `seconda-vita-digitale.jpg` (36 KB) stays only for the PDF booklet, which includes it |
| `video/seconda-vita-digitale.vtt` | The Italian subtitles of the video (57 captions, lines within 42 characters): the browser player loads them and shows them with the «CC» button; below the video there is the full transcript, written in the page |
| `bandi.json` | The list of calls: the page reads it again at every opening (green LED) |
| `bandi-archivio.json` | Calls closed for more than four months, moved here by the robot: the page shows them in the «Bandi conclusi» (Closed calls) section |
| `offerte.json` | Calendar of offers and products to compare: recurring dates (Black Friday, sales, Prime Day…) are recalculated every year by themselves |
| `fenice.svg` | The phoenix logo, also used as the card icon |
| `fonti/` | The site fonts in `.woff2` (Young Serif, Atkinson Hyperlegible, JetBrains Mono) and `fonti.css`: they are served from here, without calling Google. **On screen only Atkinson Hyperlegible is downloaded** (400 and 700, the two files in `preload`); Young Serif and JetBrains Mono are inside `@media print { … }`, so only printing and PDFs download them (checked: in print the five files are loaded again), while on screen headings use Georgia and labels use the system mono. First visit from a phone: from 47 requests and 336.6 KB to 43 and 177.4 KB |
| `progetti.json` | The projects and their versions: GitHub Actions updates it by itself every hour (it takes the highest version among Release, tags and package.json); in addition, when there is a connection, the page checks GitHub at once to see if a newer version is out. The **project descriptions** come from the GitHub repositories (the repository description): the robot copies them into this file, so a fix made by hand here is rewritten at the first run |
| `strumenti/aggiorna-progetti.py` | The script that reads danilodauria's repositories on GitHub. Before writing it checks that each project appears only once: the old quiz must not come back |
| `strumenti/versioni-schede.py` | Aligns the versions written inside `index.html` to `progetti.json`: the badge of each card and the backup copy of the list (`PROGETTI_SALVATI`), which is shown at once and also without a connection. The robot runs it after `aggiorna-progetti.py`, so old versions do not remain |
| `strumenti/numeri-readme.py` | Reads the repository again and rewrites the «Today's numbers» table here below (pages, guides, phrases per language, projects, weights, files): the weekly check runs it, and if nothing changed it does not touch the file |
| `strumenti/stato.py` | Writes `stato.html` with the data of the last weekly check: `strumenti/controllo-settimanale.py` calls it, and the robot saves it when it changes |
| `strumenti/versione-offline.py` | Computes the `VERSIONE` of `sw.js` by itself from the list of files to keep for offline use: it is the fingerprint of the list, so it changes when the list changes and only then. Before, it had to be raised by hand and was forgotten. The robot runs it right after `versioni-schede.py` |
| `strumenti/link-esterni.py` | Checks the **external links** of the pages, guides included: it contacts them once with the header of a normal visitor and reports those that no longer answer (a 404 becomes a «To do» item in the weekly notice, with the page where it is, instead of staying online). Addresses must be written as real links (`<a href>`): words that look like a domain inside the text are no longer searched, because after the two useful addresses of the guides became `<a>` that branch added no more URLs (removed `CITATO`, `EMAIL`, `NON_LINK` and `testo_visibile`). Before declaring a link dead it tries again with the **User-Agent of a real browser**: account.microsoft.com closes the connection to robots but answers normally in the browser, and so its **real 404s** become visible again (before, the exclusion hid them). `ESCLUSI` remains for the few sites that refuse **even** the browser, with the reason written next to it: today it is empty, because Amazon, the only one that was in it (it answered 503), answers 405 to HEAD (retried with GET), 200 to the book page and 404 to an invented address, and is checked like the others. When a site ends up in `ESCLUSI` it is opened by hand when the link changes, and the report says every week which ones remain out, **in how many pages** (with «… and N more» when there are more than three, instead of stopping at three as if they were all) and **with which exact address**. **The weekly check reads the same list too** for the sources of calls and offers (`controllo-settimanale.py` loads this file instead of keeping a copy), so a site that refuses robots does not appear among the things to do on either side. By hand: `python3 strumenti/link-esterni.py` |
| `strumenti/controlla-pagine.py` | Checks local links and files, JSON files, title length, fonts taken from Google (they must stay in `fonti/`) and sitemap addresses: by hand (`python3 strumenti/controlla-pagine.py`), from the weekly robot, or on the pages really online with `--pubblicato`, which opens the sitemap, pages, stylesheets and fonts of the site and reports what does not answer 200. Then it starts from the **repository sitemap** and asks the real site for the addresses that the online one does not list too: so a page **never published** (not present in any online sitemap) ends up among the **things to do to publish** instead of staying invisible — this is the case of the six SPID guides and of privacy and accessibility, which answered 404 online while the check said «aligned». The comparison also lives by hand: `--pubblicato` lists them among «Da sistemare» (to fix) and `--json` returns them in the `mancanti` field. It also keeps the **weight cap** (every page under 400 KB, the offline copy under 2 MB: if someone puts images back inside the page, the check turns red), reads the **structured data** (JSON-LD) of every page and reports an unreadable block or the **same offer listed twice** — it is the defect of 20 offers instead of 10, born because the price list was read both from `index.html` and from `script.<fingerprint>.js`, and the JSON stayed valid: `strumenti/seo/seo.py` now avoids it at the root, this check catches it if it comes back — and checks that every script in `strumenti/` and every robot carries the **author signature**, and that every social preview cited in the meta exists and every JPEG in `anteprime/` is cited by a page. It also reports a phone number or a `tel:` link added to a page: booking goes through email (A03) |
| `strumenti/controllo-script.py` | Compiles all `.py` files in `strumenti/`, subfolders included, **without running them**, and checks that the functions and constants other scripts call still exist (`controlla`, `controlla_pubblicato`, `esempi`, `ESCLUSI`, `leggi`…): if a name changes, the weekly check would break silently. It also checks that every script cited by the robots really exists. By hand: `python3 strumenti/controllo-script.py`; `.github/workflows/script.yml` runs it at every push |
| `strumenti/sicurezza.py` | The security check: secrets accidentally left in the repository, robot permissions, GitHub actions pinned to a fingerprint, addresses that from a data file could become commands, PDF reader version, service worker offline list, private files that GitHub Pages would serve anyway. With `--pubblicato` it also looks at the real site; it turns red if there is something to fix |
| `.github/workflows/progetti.yml` | The automatic update (every hour, and with the «Run workflow» button in the Actions tab) |
| `pdf/leggi.html` | The PDF reader for phones: it opens in a new tab (it uses PDF.js 4.10.38, Apache 2.0 licence, in `pdf/pdfjs/`; the version is in `pdf/pdfjs/versione.txt`). After a successful load it saves the document in the service worker's local copy, so without a connection it shows the pages instead of the notice |
| `pdf/` | The profile as PDF, for the screen and for printing: GitHub Actions rebuilds it by itself (`.github/workflows/pdf.yml`) when the site changes, when the projects change and every day for the calls |
| `guide/` | The free guides (backup, scams, selling or donating a device, passwords, faster PC, SPID/CIE/IO/PEC and digital signature) in six languages: Italian in `guide/`, the others in `guide/en/`, `guide/fr/`… They are written in `strumenti/guide/crea-guide.py` (translations in `strumenti/guide/guide_<language>.py`); the PDFs are made by the robot in `pdf/guide/`. At the end of each guide there is a discreet box, translated into the six languages, that invites you to the **free check-up** (`../#prenota`) and links the **PDF** of the language (`pdf/guide/<language>/<guide>.pdf`): it does not appear in print, where links would not be useful |
| `strumenti/guide/dati.py` | What the guides have in common: site address, six languages, guide birth dates (for `Article`), page address and social preview address. `crea-guide.py` and `strumenti/social/anteprime.py` read it, so the page and its image cannot tell different stories |
| `pdf/Danilo_DAuria_volantino.pdf`, `pdf/Danilo_DAuria_biglietti.pdf` | A4 flyer with tabs and business cards (10 per sheet): the PDF robot rebuilds them by itself (`strumenti/stampa/stampa.py`) with the site prices |
| `pdf/Kit_bandi_Danilo_DAuria.docx` / `.pdf` | The kit for calls: project sheet to adapt and membership letter (`strumenti/kit/kit-bandi.py`) |
| `pdf/info.json` | The number of pages of the PDFs: the site reads it and always shows the right one |
| `pdf/accessibilita-pdf.json` | The result of the automatic check of the basic PDF/UA requirements on all 51 PDFs of the site (tagged structure, language, title, author, embedded fonts, alternative text, bookmarks): `strumenti/pdf/accessibilita.py` writes it at every rebuild; if a PDF fails, the PDF robot stops red |
| `strumenti/pdf/accessibile.py` | Sets title, author, subject, keywords, language and the title in the reader bar in the PDFs, and brings them to version 1.7; the PDF generators use it (profile, guides, presentation, lesson, flyer, business cards, kit) |
| `strumenti/pdf/accessibilita.py` | Checks the basic PDF/UA requirements of all PDFs and writes `pdf/accessibilita-pdf.json`; it is not certification with veraPDF, it is the automatic check that keeps the PDFs tagged (`.github/workflows/pdf.yml` runs it) |
| `prenota.json` | The days and time slots proposed to book the check-up: you change them here, without touching the page. The request starts from the customer's email. If `link_prenotazione` is filled with the https address of the booking page (for example Cal.com), above the form the «Scegliete giorno e ora» (Choose day and time) button appears; leaving it empty, only the request by email remains. No phone number on the site: booking goes through email (decided on 28/12/2026, A03) |
| `lezioni.json` | The prices of **one-to-one lessons** (at home, package of 5, online, extra person, km included): you change the numbers here and the site shows them by itself, including the hourly price of the package. Starting values from the Italian average (20–30 € per hour) |
| `presentazione/` | The classroom presentation, 25 slides in Italian (`presentazione/index.html`) and in English (`presentazione/en/index.html`): `strumenti/presentazione/esporta.py` writes it from the real site data; bar with language, PDF, print and full screen; speaker notes with the n key; in the footer the date of the data. The robot `.github/workflows/presentazione.yml` regenerates it; `strumenti/presentazione/sfori.py` checks that no slide goes off the screen. Local backup copies are in `presentazione/backup/`, outside GitHub |
| `pdf/Danilo_DAuria_Presentazione.pdf`, `pdf/Danilo_DAuria_Presentazione_EN.pdf` | The presentation booklet (A4 landscape, one slide per page, speaker notes included) for the audience: the PDF robot rebuilds it with `strumenti/pdf/presentazione-pdf.py` |
| `pdf/Danilo_DAuria_Lezione_IT.pdf` … `_RO.pdf` | The lesson as PDF, one slide per A4 landscape page, in all six languages: the PDF robot rebuilds them with `strumenti/pdf/lezione-pdf.py`, which also checks that no slide overflows the page |
| `novita.json`, `feed.xml` | The site news and the feed (Atom): new versions and new projects are added by themselves every hour (`strumenti/novita.py`), with one entry per project at the latest version; entries with `"a_mano": true` are written by hand |
| `vetrine.json`, `strumenti/vetrine.py`, `vetrine/` | The cards of the programs in the home page update by themselves: the **numbers** (cards, questions, chapters…) follow the contents table of each program's README; if a **new section** appears in the README, the card gets a «Novità della x.y.z» (What's new in x.y.z) line (one per card: the new one replaces the old one, and after 90 days it disappears); when a **new version** comes out the card photograph is retaken from the program page and saved in `vetrine/<name>.jpg` (so the page does not carry half a megabyte of base64 images). `vetrine.json` remembers sections seen and photographed version |
| `strumenti/notizie.py`, `.github/workflows/notizie.yml` | Every morning it checks **calls** and the **offers calendar** again: check date always today, deadlines read from the sources when missing, **new notices** taken from official sources (they enter as «Segnalato» with the link; after 45 days they leave if nobody completes them), calls closed for more than 120 days moved to `bandi-archivio.json`, offer events already ended removed. It also updates the backup copies inside `script.<fingerprint>.js` (and, when they really change, the file name and the references in `index.html` and `sw.js`). `fonti-viste.json` remembers notices already seen |
| Site «at home» | Opened from the home GitHub (`http://localhost:8080` or from the PC address on the network), the page keeps links at home: those to `danilodauria.github.io` become local pages, those to `github.com/danilodauria` go to the home GitHub (port 3000). Links to other sites, if there is no Internet, show a notice with «Copia l'indirizzo» (Copy the address) instead of an error page. On GitHub Pages nothing changes |
| `sitemap.xml`, `robots.txt` | For Google: the list of pages in all languages. The structured data in the page (person, services with prices, book) are written by `strumenti/seo/seo.py` by reading the page itself again. Frequently asked questions stay in the page, visible, but without `FAQPage`: Google withdrew that type of data from results on 7 May 2026 |
| `anteprime/` | The image WhatsApp, Facebook, LinkedIn and X show when a guide is shared: one per guide and per language, plus one for the privacy notice and one for the accessibility statement (38 JPEGs of 1200×630, about 65 KB each). `strumenti/social/anteprime.py` draws them, with the site colours, fonts and phoenix, and takes title and introduction from the guides themselves: regenerating them is enough after changing a text, and the «Aggiorna il PDF» robot does it by itself when the contents change. There are also the **six home cards** (`home-it.jpg` … `home-ro.jpg`) and the background they are written on (`home-sfondo.png`: the gradient and phoenix of the historic card, with the writing erased) |
| `en/`, `fr/`, `es/`, `de/`, `ro/` | The doors of the other languages: ten lines each, with the meta and social data of that language, which send you straight to the translated site (`/?lang=xx`). They are needed because GitHub Pages serves only one `index.html` for `/?lang=en` and `/?lang=de` — the language is applied by JavaScript, which social robots do not run. `strumenti/social/anteprima-home.py` writes them, together with the six cards; they are `noindex`, not in the sitemap |
| `strumenti/social/anteprime.py` | Regenerates the previews after changing a title or description: `--html` writes the cards in `anteprime/_carte/`, `--rendi` photographs them into JPEG with Chromium and Playwright (like the PDFs). The file name comes from `dati.anteprima`, the same function that writes `og:image` in the page; the two cards of the standalone pages (privacy, accessibility) are in the `PAGINE` list, at the top of the script. The «Aggiorna il PDF» robot runs it too at every turn (B04) |
| `strumenti/seo/verifica.py` | Registers the verification codes of Google Search Console and Bing Webmaster Tools: it writes the meta tag in `index.html` and the file they ask for (`google….html`, `BingSiteAuth.xml`). `--stato` says whether the codes are there, where the sitemap is and whether `robots.txt` points to it |
| `i18n/` | The site in English, French, Spanish, German and Romanian. Translations are written by hand in `i18n/fonti/<language>.tsv`, then `python3 strumenti/i18n/componi.py`. New phrases still to translate stay in Italian and the weekly check reports them |
| `casi.json` | Real «before and after» cases, only with the customer's consent: they are prepared with the intervention sheet |
| `scheda/` | The intervention sheet for the technician (danilodauria.github.io/scheda/): it is filled in on the spot, printed for the customer, prepares the case for the site. It is not linked from the site |
| `cassetta/` | The technician's toolbox (danilodauria.github.io/cassetta/), linked from the footer of the home page: 20 commented scripts in `cassetta/script/` for Windows (`.bat`), Debian/Ubuntu Linux and macOS (`.sh`), sorted by system and category; guided paths (Repair, Update, Optimise, Back up) to tick off and print; the ready-made ChristITStick commands (WinUtil for Windows and LinUtil for Linux, with a «Copy» button), official suites and links (WinUtil and LinUtil from christitus.com, Sysinternals, Hiren's, Debian, Ubuntu, SystemRescue, Clonezilla, GParted Live, Rescuezilla, Ventoy, Rufus, balenaEtcher, Homebrew, Apple); `attrezzi.svg` artwork, ZIP bundle built in the browser the PDF guide `pdf/Cassetta_attrezzi_tecnico.pdf` and the commands manual `pdf/Manuale_Comandi_Danilo_DAuria.pdf`; the page is kept in the offline copy (`sw.js`) |
| `strumenti/cassetta/` | `costruisci.py` rebuilds `cassetta/index.html` and the ZIP from the real scripts (metadata in the first lines of each file); `guida-pdf.py SITE_URL` prints the PDF guide with Chromium/Playwright and tags it for accessibility |
| `strumenti/comandi/` | The commands book in PDF: `comandi-pdf.py` reads the HTML chapters in `libro/` (17 chapters, tables with command, explanation and example), adds cover, opening, licences, contents and back cover from `testi.py`, the style from `libro.css`, and prints `pdf/Manuale_Comandi_Danilo_DAuria.pdf` with Chromium/Playwright (tagged for accessibility); run by `.github/workflows/pdf.yml` |
| `vista.html`, `torna.js` | On the phone the project sites open with the site bar and the «← Sito» (← Site) button to go back |
| `manifest.webmanifest`, `sw.js`, `icone/` | The site installable as an app, which also works without Internet |
| `.github/workflows/controllo.yml` | The Monday check: source links and **external links of the pages, guides included** (and the same list of sites that block robots also applies to the **sources of calls and offers**, so they do not end up among the things to do only because they refuse automatic requests), calls about to expire, prices to review, missing translations, accessibility (WCAG 2.1 AA with axe-core, `strumenti/accessibilita/controlla.py`) and the site really online (`--pubblicato`): besides what the online sitemap lists, it compares the addresses of the repository sitemap with those that really answer, so never-published pages also reach the notice, in a «Da fare per pubblicare» (To do to publish) block with the paths to publish; it tries again calmly so as not to take a GitHub Pages delay for a fault. If there is something to do it opens an issue in the «Issues» tab (and GitHub sends an email) |
| `.github/workflows/sicurezza.yml` | The security check at every push that touches the page, cards, JSON or robots, and every Monday at 06:13 UTC: it writes nothing, if it finds something the run turns red and GitHub sends an email |
| `anteprima.png` | The image that appears when sharing the link on WhatsApp and social media |
| `HANDOFF.md` | The handover between AI assistants: rules common to all repositories, how to discover projects (future ones too), what belongs to robots and how to propose ideas without touching what works. Each repository also has its own `AGENTS.md` that points here |
| `HANDOFF-REGISTRO.md` | The log of handovers between AI assistants, additions only: one line per intervention, the most recent at the bottom |
| `strumenti/punto-di-ripristino.py` | Creates a restore point before a risky update: a `punto-YYYYMMDD-HHMM` tag on the current commit, a complete copy of the files (zip) in the sibling folder `../punti-di-ripristino/` and, with `--pubblica`, the tag on GitHub too. With `--installa-aggancio` it sets the `pre-push` hook on that computer. It keeps the 10 most recent copies |
| `strumenti/consegna.py` | At the end of the work it creates `aggiornamenti.bundle` with the new commits after the last restore point, the zip `backup-sito-YYYY-MM-DD-vN.zip` with all the files of the commit, copies them to the Downloads folder and prints path, size and sha256 of both: so there is no need to download them from the chat. `--da COMMIT` changes the starting point, `--destinazione` the folder |
| `strumenti/portatile.py` | The portable site: a single program that prepares a complete clone of the repository on an external disk (clone, zip archive with fingerprint, launchers for Windows/macOS/Linux and PDF booklet), opens the site with a local server on `127.0.0.1` even without Internet, checks updates on GitHub and applies them, also keeps the mirror with reference check, `git fsck` and a single package with sha256 fingerprint, installs itself as one daily Windows task that updates everything (`--installa`), copies everything to a second disk (`--copia`). It lays out the booklet by itself, without a browser |
| `strumenti/agganci/pre-push` | The hook that saves a local copy before every push: `strumenti/punto-di-ripristino.py --installa-aggancio` installs it, once per computer. It never blocks the push |
| `strumenti/sorveglianza.py` | The check of the «Sorveglianza» (Surveillance) robot: author and committer of every commit must be Danilo or the GitHub Actions robot, and the two licences must stay in place. By hand: `python3 strumenti/sorveglianza.py` (without a push event it checks only the licences) |
| `.github/workflows/sorveglianza.yml` | The robot that at every push to `main` runs `strumenti/sorveglianza.py`: if it finds a commit by an unknown author or a missing licence, the run turns red and GitHub sends an email |
| `.github/workflows/sito-online.yml` | The live-site robot, every day at 06:29 UTC: runs `strumenti/sito-online.py` and checks that home page, sitemap, feed, manifest, service worker, data, guides, toolbox, form, lesson, presentation, language doors and PDFs really answer. If something does not answer it opens or updates an issue in the «Issues» tab (and GitHub sends an email); if all is well it closes it. It writes nothing to the repository |
| `README.md` | This map (Italian): what each file is for, what the robots write, publication numbers. English: `README.en.md` |

## Working from another PC and restore points

The copy that counts is the one on GitHub: each computer keeps its own, the same. If a PC is off or far away, you start again from another one with a clone, and before closing a session you publish (`git push`), so the work does not stay only on that computer. That is what was missing on 1 December 2026: the commits had been published, but on the second PC there was no clone.

On a new computer (Git required):

```bash
git clone https://github.com/danilodauria/danilodauria.github.io.git sito
cd sito
python strumenti/punto-di-ripristino.py --installa-aggancio
```

The last command puts in `.git/hooks/pre-push` a hook that, at every push, first saves a complete copy of the files (zip) in the sibling folder `punti-di-ripristino/` (it keeps the 10 most recent). It applies to that computer: it must be done once on every PC.

Before a risky update you create a restore point:

```bash
python strumenti/punto-di-ripristino.py --pubblica
```

It creates the tag `punto-YYYYMMDD-HHMM` on the current commit, a complete copy of the files (zip) in `../punti-di-ripristino/` and, with `--pubblica`, sends the tag to GitHub: the point stays online too. To go back:

```bash
unzip ../punti-di-ripristino/punto-YYYYMMDD-HHMM.zip -d sito-ripristino
```

Online tags are seen in GitHub → Tags; from there you can also create a Release. The same scheme applies to the other repositories: repository on GitHub, one clone per computer, a restore point before risky changes.

## If someone changes the repository without permission

The local copy is useful, but it depends on **how** it is made. A normal clone (`git clone`) carries only the `main` branch: enough to put the files back, not for branches and tags. A **mirror** (`git clone --mirror`) carries everything and lets you put the repository back as it was:

```bash
git clone --mirror https://github.com/danilodauria/danilodauria.github.io.git sito.git
# if something goes wrong, from the computer where the mirror is:
git -C sito.git push --mirror https://github.com/danilodauria/danilodauria.github.io.git
```

`--mirror` overwrites the references on the remote and deletes those that are not in the mirror: it is used only when you are sure the mirror is the good copy. To put back only `main`: `git push --force-with-lease origin main`, after checking the right commit. The mirror must be kept outside the repository, on a different disk or computer, and updated with `git -C sito.git remote update`.

**Prevention** (GitHub settings, not code):

- two-step verification on the account, a long and unique password;
- a *ruleset* on the `main` branch that blocks force push and deletion and asks for a pull request, with an exemption for GitHub Actions robots (otherwise they cannot update the site);
- tokens and keys with the minimum permission, renewed; every now and then check deploy keys, webhooks and authorised OAuth applications;
- GitHub's security log to see logins and changes.

**The «Sorveglianza» robot** (`.github/workflows/sorveglianza.yml`) starts at every push to `main`: it checks that author and committer of every commit are Danilo or the GitHub Actions robot and that in the whole file list `LICENSE` and `LICENZA-CONTENUTI.md` are still there with the right licence and that no secrets file appears (`.env`, `.dev.vars`). Once a week, and when you run it by hand, it also checks all commits in history again, from first to last: if the repository copy is shallow (clone without full history) it says so and turns red, instead of silently checking only one commit. If something does not add up the run turns red and GitHub sends an email. It writes nothing, does not touch the site and is not a mandatory check: it cannot block a push or a publication.

**Licences.** The code is MIT (`LICENSE`), the content is CC BY-NC-SA 4.0 (`LICENZA-CONTENUTI.md`). Whoever downloads may use, modify and redistribute the code under MIT, keeping the copyright and licence notice; the content may be shared and adapted only with attribution, not for commercial use and with the same licence. A licence does not "block" those who do not respect it: it is the permission we grant, and the robot checks that it stays written here.

**Honest limit.** A robot inside the same repository can be turned off by someone with administrator permissions. The real defence is in the settings above and an offline copy that the attacker cannot reach.

## The three robots

Three GitHub Actions robots take care of the site by themselves. Each writes **only its own files**, and none restarts itself: so robots do not step on each other's feet and do not turn each other on forever.

| Robot | When it starts | What it does | What it writes |
|---|---|---|---|
| **Aggiorna i progetti** (Update projects, `.github/workflows/progetti.yml`) | every hour (at minute 17), with the «Run workflow» button of the Actions tab, and at every change of the site on `main` | reads danilodauria's public repositories and versions, updates the News and the feed, aligns the versions inside `index.html` (card badges and backup copy `PROGETTI_SALVATI`) | `progetti.json`, `novita.json`, `feed.xml`, `index.html`, the `VERSIONE` in `sw.js` — and only if something really changed |
| **Aggiorna il PDF** (Update PDF, `.github/workflows/pdf.yml`) | after every change of the site on `main`, after every run of the projects robot, and every day at 05:47 UTC | rebuilds profile, guides, presentation, lesson in six languages, flyer and business cards with the fonts from `fonti/`, then counts the pages of the documents, and regenerates the social previews with Chromium and Playwright | `pdf/` and `anteprime/` — and only if the contents changed; the manual button has the option to rebuild everything anyway |
| **Controllo settimanale** (Weekly check, `.github/workflows/controllo.yml`) | every Monday at 06:23 UTC, or by hand | looks for phrases still to translate, checks accessibility with axe-core, then local links and files, external links of pages and guides, calls about to expire, prices to review and the site really online | `i18n/it.json`, `i18n/mancanti.json` and the numbers of `README.md` (and `README.en.md`) when they change; `stato.html` at every run; writes in the «Issues» tab with the list of phrases to translate |

There is also a fourth check, which writes nothing and therefore is not in the table of the three robots: `.github/workflows/sicurezza.yml` runs `strumenti/sicurezza.py` at every push that touches the page, cards, JSON, service worker or robots, and every Monday at 06:13 UTC. It looks for accidentally left secrets, permissions that are too broad, GitHub actions pinned to a tag instead of a commit fingerprint, addresses that from a data file could become `javascript:`, the PDF reader to update, the service worker offline list (sw.js) and private files that GitHub Pages would serve anyway. If it finds something the run turns red and GitHub sends an email; by hand it is run with `python3 strumenti/sicurezza.py --pubblicato`.

In the same way `.github/workflows/script.yml` writes nothing and is not in the table: at every push it runs `strumenti/controllo-script.py`, which compiles all `.py` files in `strumenti/` and checks the key functions, so a slip on a script is found at once instead of the Monday after.

How they are kept separate: the projects robot does not restart when its four files change, and the PDF one does not restart when `pdf/` or `anteprime/` changes or when only a version changes in `index.html`. So a robot commit does not wake another robot.

**What they write and what they do not touch.** The projects robot writes only `progetti.json`, `novita.json`, `feed.xml`, the version numbers inside `index.html` and the `VERSIONE` inside `sw.js`; the PDF one writes only `pdf/` and `anteprime/`; the weekly check writes only `i18n/it.json`, `i18n/mancanti.json` and `README.md` (the numbers table) when they change, and `stato.html` at every run, and opens an issue in the Issues tab — and the three that write do so only when the content really changed. They never touch texts, graphics, guides, `fonti/` or the rest of the files: if something does not add up they stop red, they do not fix it by themselves.

**The quiz only once.** «Il Grande Quiz dell'Informatica» exists in two repositories: the good one (`grande-quiz`) and an old copy (`Quiz-Interattivo-Terminale-Fenice-OS`), which is the same program. The copy is in the `ESCLUSI` list inside `strumenti/aggiorna-progetti.py`, and before writing `progetti.json` the robot checks five things: that no excluded name has come back, that the listed quizzes are only one, and that two projects do not lead to the same address, do not have the same title and do not have the same description (spaces and capitals do not count, and empty fields are excluded from the comparison). If one of these does not add up it writes nothing and the run turns red in the Actions tab: the duplicate is seen at once, instead of ending up online.

**Who can move `main`.** All three robots write to the branch: «Aggiorna i progetti» (commits on `progetti.json`, `novita.json`, `feed.xml`, `index.html`, `vetrine/` and `sw.js`), «Aggiorna il PDF» (commits on `pdf/` and `anteprime/`) and «Controllo settimanale» (commits on `i18n/it.json`, `i18n/mancanti.json` and `README.md`, only when they change). The three that write try three times, with `git pull --rebase` between attempts, so the worst that can happen to your push is to be refused with `fetch first`: nothing is lost, you try again. If while sending a package you do not want them to publish, set the `PACCHETTO_IN_ARRIVO` variable to `1` (Settings › Secrets and variables › Actions › Variables) before the push and set it back to `0` as soon as you are done: the robots work anyway, but they skip the saving step, and a notice in the log says so. Do not forget the `0`: while it is at `1` the site does not update by itself.

The weekly check does not touch the repository: if it finds something it opens an issue in the Issues tab with the `controllo` label (and GitHub sends an email), updates it the following week, and closes it by itself when everything is in order. It looks at the online site with a few minutes of patience, trying again, so as not to mistake a GitHub Pages delay for a fault; the report starts with a line that says at a glance whether the online site is aligned with the one prepared here.

The hours are UTC: in winter in Italy they are one hour later (06:17, 06:47, 07:23), in summer two. The log of every run, with the output of every step, is in the Actions tab of the repository; from there each robot can also be started by hand.

## When the push does not start from the sandbox

Sometimes the work is prepared in an environment without the GitHub token: the commits stay there and cannot go out. In that case you bring everything online with a **bundle** (`git bundle`), a single file that contains only the new commits.

1. Download the `aggiornamenti.bundle` package from the chat panel and put it where you like. Next to it you find the **backup copy** of the last working version, with date and version in the name: `backup-sito-YYYY-MM-DD-vN.zip` (N = number of commits from the starting point). The `.zip` is to restart from there if something goes wrong; the `.bundle` is what brings the new commits online.
2. In the repository copy on your computer, with the **absolute path** of the package:

   ```bash
   cd /path/to/site
   git checkout main
   git status --short                      # it must print nothing
   git log --oneline -1                    # the commit the package starts from
   git bundle verify /path/aggiornamenti.bundle
   git pull /path/aggiornamenti.bundle main
   ```

   The `verify` must list two references — the **contained** one (the last commit) and the **required** one (the starting point) — without reporting errors. In Git Bash the line «is okay» also appears; on Windows with PowerShell it may not appear, and then the exit code counts: if it prints no errors, the package is good. If your copy is behind the required point, first `git pull origin main`, then start again from here.
3. Look at the outcome of the pull: `Fast-forward` must appear. If instead you read `merge made by`, you have commits of your own locally: stop and fix them before bringing them online, because you are merging different histories.

4. Bring online and compare the two sides:

   ```bash
   for prova in 1 2 3; do                 # if a robot has just written, try again
     git push origin main && break
     git pull --rebase origin main
     sleep 10
   done
   git fetch origin
   git log --oneline origin/main -1        # the same commit you have locally
   ```

5. Wait a minute or two for GitHub Pages to publish, then check the real site:

   ```bash
   curl -s -o /dev/null -w '%{http_code}\n' 'https://danilodauria.github.io/fonti/fonti.css?v=1'
   python3 strumenti/controlla-pagine.py --pubblicato
   ```

   The first command must say `200`: it is the quickest way to know whether the site is already the new version, because that stylesheet arrives with the fonts. The second must end without entries about fonts taken from Google.

Two things waste time: the **relative** path of the package (after a `cd` it points elsewhere, and the pull fails with an unclear message) and the push refused with `! [rejected] ... fetch first`, which the repeat loop of point 4 solves by itself. After a `git pull --rebase` your commits have new fingerprints: the package is valid for the copy you took it from, not for a second machine. No secret must be saved on the machine: at push git asks for user and token once, and the system keychain remembers them. If on Windows `git` does not answer («Termine 'git' non riconosciuto»), there is no need to install anything: GitHub Desktop carries its own in `%LOCALAPPDATA%\GitHubDesktop\app-<version>\resources\app\git\cmd\git.exe`, and you call it with the full path.

## The first push of 8 November 2026 (the fonts)

The push that brought the self-hosted fonts online arrived on the evening of 8 November 2026, made from Danilo's computer with the package because the sandbox does not have the token: **16 commits** from `3098d6f` to `818fdb7`, 67 files, `988 insertions(+), 166 deletions(-)`. Right after, the robots added their two, «Progetti aggiornati in automatico» and «PDF aggiornato in automatico». The real site, measured before and after:

| Item | Before the push | After the push |
|---|---|---|
| `fonti/fonti.css` | 404 | **200** |
| Font files reachable | 0 out of 12 | **12 out of 12** |
| Pages taking fonts from Google | 36 | **0** |
| Projects in `progetti.json` | 8, with the old quiz | **7, without it** |
| Titles longer than 70 characters | 30 | **0** |
| «Da sistemare» (To fix) entries in `controlla-pagine.py --pubblicato` | 11 | **0** |

The check of the published site, redone as soon as GitHub Pages served the new version, closes with «Tutto a posto» (All in order): no reference to Google in 37 pages and 3 stylesheets, all titles within the limit, 12 font files reachable.

To update only the calls or the offers it is enough to change `bandi.json` or `offerte.json`: the page does not need to be touched.

Cookie-free statistics with GoatCounter (code «danilodauria»): danilodauria.goatcounter.com.

New projects published on GitHub appear by themselves in the «Gli altri progetti» (Other projects) section and in the «Novità» (News), and the version numbers of the cards update by themselves.

## The memberships box

Inside the `#green-tech` section («Hub Green-Tech», right after «Chi sono») there is a box to collect partner memberships (`<form id="adesioni">`): first name and last name, email, where (district or city), what kind of partner (8 entries in the menu: «Scegli…» plus seven types), what can be offered, and the consent checkbox with the notice openable as «Come tratto i dati» (How I handle data). In all 11 elements with an `ad-*` id, plus the box with the composed message and the buttons «Prepara la richiesta», «Apri l'email», «Copia il messaggio».

The form has no server: the request is composed in the browser and starts from the writer's email, as for the quote request. The site saves nothing and does not put data in the address — if the page script has not started yet, the form has a fallback (`action="mailto:…"`) that opens the email instead of doing a normal send with the fields in the address bar. The composed text stays in Italian; labels, consent, notice and error messages are translated.

For the form, **23 new phrases per language** were translated: the site thus goes to **963 phrases** in each of the six languages (`it, en, fr, es, de, ro`), and `python3 strumenti/i18n/componi.py` closes with «errori: 0». Phrases are written in `i18n/fonti/<language>.tsv`: no digits, because the engine turns them into placeholders (`{n0}`) and the key would no longer match — this is why the notice says «as required by the GDPR» instead of citing the article.

## The second push of 8 November 2026 (Green-Tech and memberships)

The second push of the day brought the section and the box online: **5 commits** from `04eff18` to `698d74d`, **14 files**, `707 insertions(+), 2 deletions(-)`. A few minutes later the PDF robot added its `935b154` «PDF aggiornato in automatico», rebuilding profile and print profile (303 lines changed, content fingerprint `87edc232…` → `03e09601…`); the profile now weighs 888,088 bytes.

| Item | Before the push | After the push |
|---|---|---|
| Page sections | 18 | **19**, with `#green-tech` |
| Menu entries leading to Green-Tech | 0 | **2** (desktop and phone) |
| Memberships form | absent | **present**: 11 `ad-*` elements, 8 entries in the menu |
| Phrases per language | 914 | **963** in all six |
| Service worker | `dd-2026-11-07a` | **`dd-2026-11-08a`** |
| Profile as PDF | 20 pages, old text | 20 pages, new text |
| Addresses in the sitemap | 39 | **39**, all with their page |

Checked on the real page after publication: `index.html` of 779,123 bytes, with section, form, consent and menu; the six languages served by GitHub Pages with 963 phrases each; new service worker; `pdf/info.json` at 20/1/2/4 pages; `controlla-pagine.py` closes with «Tutto a posto». The PDFs regenerated on 8 November at 22:38 contain the new text, with a different fingerprint from the previous one; the robot redoes only what changes, so flyer, business cards and kit are the previous ones — their content has not changed.

Texts and graphics © 2026 Danilo D'Auria, CC BY-NC-SA 4.0 · code MIT.
