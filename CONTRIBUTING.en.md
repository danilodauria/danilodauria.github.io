# How to contribute

Italian: [CONTRIBUTING.md](CONTRIBUTING.md)

Thank you for your interest. This is the site of **Danilo D'Auria — Tecnologia Gentile (Gentle Technology)**: a static page, with no database and no server, which must stay fast, accessible and readable even without Internet.

## Licences

- **Code** (HTML, CSS, JavaScript, Python scripts): [MIT](LICENSE).
- **Texts, logo, images and graphics**: [CC BY-NC-SA 4.0](LICENZA-CONTENUTI.md) — credit the author, no commercial use, same licence for derivative works.
- The programs shown in the cards each have their own licence.

By contributing you accept that your contribution is distributed under these licences.

## What you need

- **Python 3.12** and nothing else for the checks: the scripts use only the standard library.
- **Chromium/Playwright** only to regenerate PDFs and social previews (`strumenti/pdf/`, `strumenti/social/`), not for normal development.
- No `npm install`, no build: you change a file and open the site.

## How you work

1. Open a proposal or report a problem. Improvement ideas are added to `PROPOSTE.md` (Italian; English copy in `PROPOSTE.en.md`) in the right section, with a new code (`A…`, `M…`, `B…`).
2. Make your own branch (`git switch -c short-improvement`) and small commits, with one-line messages in Italian that say **why** something changes.
3. Do not put secrets, tokens, private addresses or customer data in the repository. If you find one, write to `danilodauria.site@gmail.com` and do not open a public issue (`SECURITY.md`).
4. Open a pull request explaining what changes and which checks you ran.

## Checks before a pull request

```bash
python3 strumenti/controlla-pagine.py      # local links and files, JSON, titles, weights, sitemap
python3 strumenti/link-esterni.py          # external links of the pages (about a minute)
python3 strumenti/sicurezza.py             # secrets, permissions, robots, offline list
python3 strumenti/numeri-readme.py         # aligns the numbers of the README
python3 strumenti/proposte.py --controlla  # codes of the list, no duplicates
```

For the site really online: `python3 strumenti/controlla-pagine.py --pubblicato` (or `--pubblicato --json`). If you touched `bandi.json` or `offerte.json`, run `python3 strumenti/notizie.py --senza-rete` to realign the backup copy in the page code; if you touched the code or the style, the file gets a new name and the references in `index.html` and `sw.js` must be updated together.

## House rules

- **Standard library only** in Python scripts, except for the cases already in use (Playwright for PDFs and previews).
- **No Google Fonts**: the fonts are in `fonti/` and are served from there.
- **Weight**: every page under 400 KB, the offline copy under 2 MB. The check turns red if someone puts images back inside the page.
- **Accessibility**: WCAG 2.1 AA, large text, contrast, keyboard navigation, useful `alt` texts. If you add an interactive element, also try it at 390 px width.
- **Guides** are generated with `strumenti/guide/crea-guide.py`; they are not edited by hand.
- **README = map**: every new file has its line saying what it is for.
- **The author signature** stays at the top of scripts and robots.
- **One change, one reason**: no unrequested refactors together with a fix.

## Time

There is no deadline: a small, checked change is better than a large, uncertain one.
