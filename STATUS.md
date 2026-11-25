# STATUS — Free AI Coding Basics Guide

## What was built

A beginner manual on coding with free AI, delivered as both Markdown docs and a static HTML website. No build step, no server, no API keys required. Plain English, step by step, printable cheat sheet. Credits Asdale Dynamics, LLC throughout.

**Contents:**

- `LICENSE` — MIT License, copyright line exactly `Copyright (c) 2026 Asdale Dynamics, LLC`
- `README.md` — overview, quick start, and prominent Asdale Dynamics, LLC credit
- `docs/getting-started.md` — what you need, the big idea, first project
- `docs/free-editors.md` — VS Code, VSCodium, Zed, Neovim
- `docs/ai-assistants.md` — Continue, Aider, Cline/Roo Code, Ollama (local)
- `docs/prompts.md` — copy-and-paste prompts for beginners
- `docs/staying-in-control.md` — read code, test, Git, backups, safety checklist
- `docs/cheat-sheet.md` — one-page printable quick reference
- `site/index.html` — getting started
- `site/free-editors.html`
- `site/ai-assistants.html`
- `site/prompts.html`
- `site/staying-in-control.html`
- `site/cheat-sheet.html` — printable cheat sheet (print styles included)
- `site/style.css` — shared stylesheet with print media query
- `verify_site.py` — verification script
- `STATUS.md` — this file

**About:** Produced by Asdale Dynamics, LLC (Indiana, formed October 2026), founded by Dylan Asdale, registered nurse turned AI author. Credited in README.md, LICENSE, and the footer of every HTML page. Explains AI "like a friend would": plain English, step by step, never condescending.

## How to run it

**Option 1 — Markdown:** Open any file in `docs/` with a text editor or Markdown viewer.

**Option 2 — HTML site:** Open `site/index.html` in a web browser. Pages link to each other; no internet needed after you have the files.

**Option 3 — Print:** Open `docs/cheat-sheet.md` or `site/cheat-sheet.html` and print to one page.

**Run verification:** `python3 verify_site.py`

## Verification results

Ran `python3 verify_site.py`. Result: **VERIFICATION PASSED**.

Checks performed and passed:

- All 6 HTML pages exist
- Every page links to `style.css`
- All internal links between pages resolve to existing files
- Every page footer credits `Asdale Dynamics, LLC`
- Every page footer contains the exact copyright line `Copyright (c) 2026 Asdale Dynamics, LLC`
- `.github/workflows` is absent (no workflows added)
- `LICENSE` contains the exact copyright line `Copyright (c) 2026 Asdale Dynamics, LLC`
- `README.md` credits Asdale Dynamics, LLC
- All 6 docs markdown files exist
- No secrets or API-key placeholders detected in docs, site, or README

No build command or test framework applies (static HTML + Markdown). The verification script is the test.

## Known gaps

- No automated spellcheck or HTML validator run; pages are hand-written HTML5 and render in modern browsers.
- External links (tool download pages) were not fetched; users need internet to download editors/assistants the first time.
- Python is suggested for running example code but is not bundled; users install it separately from python.org (free).
- Git operations shown are introductory only; a full Git/GitHub chapter is planned separately.
- The cheat sheet is designed for one page but actual printed output depends on printer settings.
