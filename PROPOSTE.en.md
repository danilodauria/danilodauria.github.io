# Proposed improvements

Italian: [PROPOSTE.md](PROPOSTE.md)

The list of things that can still be improved, in order of priority. It is not a wish list: every item has a **fixed code** (`A01`, `M01`, `B01`…), so it can be cited in a commit, in a notice or in a discussion without confusing it with another.

**How it is kept alive**

- **Important** items are done at once and move to «Fatte» (Done), with date and commit; the others stay open and **are not deleted**: they are ticked (`[x]`) when done and moved to «Scartate» (Discarded) with the reason when they are no longer needed.
- Every handover re-reads the list and repeats the open items, from the highest priority; the weekly check writes their number in «Per informazione» (For information).
- Contributors add an item at the end of the right section, after checking that it does not already exist (`CONTRIBUTING.en.md`).
- `python3 strumenti/proposte.py` lists the open items, reading each item in full (continuation lines included); `--controlla` exits red if a code is repeated or if an item is not read.

## Fatte

- [x] P01 Comparison between the repository sitemap and the online one: never-published pages end up among the things to do to publish, they do not stay invisible (commit `ce6b7cf`).
- [x] P02 Complete count of missing pages, with only the examples cut to ten; the total of `--pubblicato` counts pages, not the report lines (`9b421b4`, `44207bb`).
- [x] P03 The backup copy of the calls inside the page code follows `bandi.json`, with file name and references recalculated (`085b0b9`).
- [x] P04 Erasmus+ 2027 call completed with amount, deadline and official source; the two duplicate automatic notices removed (`5603e16`).
- [x] P05 Invitation box and PDF link at the end of all guides, in the six languages (`b4fe99b`).
- [x] P06 External links tried again with a browser User-Agent, exclusions explained with page and address (`e8edd4b`).
- [x] P07 Version 1.0.0, changelog, contribution guidelines, security policy and this list with its checking tool (this handover).
- [x] P08 Guide PDFs regenerated from the current texts, in all six languages: the check-up invitation prints (without the link that downloads the PDF itself), 36 documents and 80 pages checked one by one (this handover). Fingerprints no longer depend on line endings: «already up to date» is valid on Windows too, without redoing everything at every run.
- [x] P09 Weekly check without useless waits: when the site answers but some pages are 404 it no longer makes three tries of 40 seconds, it waits only if the site does not answer at all (this handover).
- [x] P10 Script check at every push: syntax of all `.py` files in `strumenti/`, functions and constants that other scripts call, and scripts cited by robots that must really exist (`strumenti/controllo-script.py`, `.github/workflows/script.yml`, this handover).
- [x] P11 The **8 pages** that answered 404 were published (six SPID guides, privacy, accessibility) and the PDFs with the invitation: first the two repository histories were merged (56 local commits above the 37 that were online), then the push and the check on the real site (`5ffac98`).
- [x] A02 **Google Search Console** and **Bing Webmaster Tools** verified with `strumenti/seo/verifica.py` (meta tags in `index.html`, files `google….html` and `BingSiteAuth.xml`), after adding explicit `<head>` and `<body>` tags to the home page (`6fe869c`).
- [x] M02 English documentation: `README.en.md`, `CONTRIBUTING.en.md` and `PROPOSTE.en.md`, with the numbers of the English README updated by `strumenti/numeri-readme.py` (this handover).
- [x] M03 Public «Stato del sito» (Site status) page (`stato.html`): date and result of the last check, version, published projects, open proposed improvements, phrases to translate and things to fix or watch; the weekly check rewrites it with `strumenti/stato.py` and the robot saves it (this handover).
- [x] M04 Lightened `index.html` and the offline copy: CSS and large code moved out of `index.html` into `stile.<fingerprint>.css` and `script.<fingerprint>.js` (from 269 KB to 111 KB), duplicated fonts removed (it uses `fonti/fonti.css`), print-only fonts and the two old unused files removed from the offline copy; offline copy from 885 KB to 751 KB in 30 entries; the backup copy of `notizie.py` inside `script.<fingerprint>.js` works again (this handover).
- [x] M05 PDF accessibility: the 49 PDFs of the site (profile, guides in six languages, presentation, lesson, flyer, business cards, kit) now come out tagged from Chromium with title, author, language, structure, alternative text for images and QR codes, links and bookmarks; `strumenti/pdf/accessibile.py` sets the metadata and brings the PDFs to 1.7, `strumenti/pdf/accessibilita.py` checks the basic PDF/UA requirements at every rebuild and writes `pdf/accessibilita-pdf.json` (49 of 49 pass); this is not certification with veraPDF, the limits are stated in the declaration (this handover).
- [x] M06 The closed calls of `bandi-archivio.json` (closed for more than four months) now appear in the «Bandi conclusi» (Closed calls) section below the list, with title, body, what they fund, amount, closing date and link to the source; the backup copy is in   the code for when the Internet is missing (this handover).
- [x] M07 Amazon: the external link check now verifies the book link (`www.amazon.it`) too, like all the others. The site answers 405 to HEAD, retried with GET, 200 to   the book page and 404 to an invented address; removed from `ESCLUSI`, which stays empty and ready for a site that one day will refuse the browser too (this handover).
- [x] B03 Search inside calls and offers, and search restored: the search window (button in the bar or Ctrl K) had been lost by mistake in the M04 split (dialog, style and code were gone); now it is back and also finds every single call (including those closed in the archive)   and every offer and product of the calendar, with the new phrases in five languages (this handover).
- [x] B02 Optional dark theme: on the home page a button in the bar next to «A+» and high contrast chooses light or dark and remembers it (`dd-tema`); with no choice, and on the other pages, the site follows the device setting;   the choice is read before the stylesheet, to avoid a flash of the page; updated the text of `accessibilita.html` (this handover).
- [x] B04 Social previews generated by themselves: the «Aggiorna il PDF» robot now also runs `strumenti/social/anteprime.py` and saves `anteprime/` together with `pdf/` (with the right check for new files too); `pdf.yml` ignores `anteprime/**` so it does not restart by itself; the robot commit message becomes «PDF e anteprime aggiornati in automatico» (this handover).

## Priorità bassa e contributi della community

- [ ] B01 New guides and new languages, with translations in `i18n/fonti/` and social previews.
- [x] B05 Fixed the old paragraph of the README (Italian and English): it no longer says that 8
  pages are left to publish nor cites the non-existent item A01; it now points to `PROPOSTE.md`
  for the open improvements. It is the first file read by whoever resumes the work (this delivery).
- [ ] B06 PDF/UA check with an official tool (veraPDF), as the limit already written in the
  accessibility declaration: today the PDFs are tagged but not certified. It needs an external
  tool, so it needs a decision from Danilo.
- [ ] B07 Rule to keep only the latest backups in the Download folder: `consegna.py` copies them
  at every handover and never removes them; `punto-di-ripristino.py` already keeps the last 10.
  It avoids losing time looking for the right backup and saves space.
- [ ] B08 `stato.html` closer to the truth between one check and the next: the number of open
  improvements is aligned only on Monday (on 28/12 it said 9 instead of 1). It can be recalculated
  when `PROPOSTE.md` changes, or the page can say that the figure is from the day of the check.

## Scartate

- [x] S01 Discarded: counting addresses «cited in the text» of the guides (removed in `2583fdb`, it added no real link).
- [x] S02 Discarded: excluding `account.microsoft.com` from external links (not needed, the check tries again with the browser User-Agent and sees the real 404s).
- [x] A03 Discarded (decided on 28/12/2026): publishing a phone number for booking. Only email remains, already linked to all forms and written in the privacy page; no extra personal data online, as `HANDOFF.md` asks. `strumenti/controlla-pagine.py` now reports a phone number or a `tel:` link added to a page.
