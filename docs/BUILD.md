# Building the book: toolchain, workflow and pitfalls

*[فارسی](BUILD.fa.md)*

This guide takes a **brand-new computer** to the point where it builds every
edition of the book and can commit to the repository. Everything in it was
verified on 2026-11-13 by a clean-room run on Windows: a fresh clone, a fresh
TinyTeX, a fresh Python environment, and Java + epubcheck downloaded from the
internet, then the whole book built from scratch.

---

## 1. Quick start (Windows)

```powershell
# 1. Git, then the repository
winget install Git.Git            # then open a NEW PowerShell window
git clone https://github.com/RahmatSaeedi/mri.git
cd mri

# 2. Every tool the build needs (safe to re-run; skips what is installed)
powershell -ExecutionPolicy Bypass -File tools\setup_windows.ps1 `
    -GitName "Your Name" -GitEmail "you@example.com" -WithKindlePreviewer

# 3. In a NEW PowerShell window (so the PATH changes apply)
python tools\check_env.py         # every row should be OK
python tools\build_all.py         # builds everything into _book\ (70 min in the clean-room test)

# 4. Commit your source changes and the finished website _site/ (other outputs are git-ignored)
git status
git add -A
git commit -m "Describe the change"
git push
```

`-WithKindlePreviewer` is optional (Amazon's own conversion check, see §5);
the `-GitName/-GitEmail` pair is only needed once per computer.
Linux and macOS: §3.3.

---

## 2. What the build produces

Everything lands in `_book/`, which git ignores.

| File in `_book/` | What it is | Where it goes |
|---|---|---|
| `index.html` + `chapters/`, `site_libs/`, … | the website | GitHub Pages (the committed `_site/`, published by CI on every push to `main`) |
| `ساخت-دستگاه-پیشرفتهٔ-MRI--از-دبیرستان-تا-مهندسی.pdf` | print / PDF edition (about 2,900 pages) | readers, print |
| `ساخت-دستگاه-پیشرفتهٔ-MRI--از-دبیرستان-تا-مهندسی.epub` | the EPUB 3: MathML equations, vector figures | **Apple Books**, Google Play Books, Kobo, … |
| `MRI-kindle.epub` | Kindle edition (equations as text/PNG, figures as PNG, wrapping code) | **Amazon KDP only** |
| `MRI-kindle-cover.jpg` / `.tif` | Kindle marketing cover, 1781×2560 px, 300 DPI, sRGB | KDP cover upload |
| `kindle-preview/MRI-kindle_epub.kpf` | Kindle Previewer's conversion (only with `--kindle-previewer`) | open in Kindle Previewer |

Do not upload `MRI-kindle.epub` to Apple: it is the degraded copy made for
Amazon's converter. Apple gets the main EPUB.

---

### Two books

The repository holds two books. This guide applies to each of them, run from its own folder:

- the **companion** (the rewrite): the root of the repository; its Kindle file is `MRI-companion-kindle.epub`;
- the **first book**: `editions/first/`, a project of its own; its Kindle file is `MRI-kindle.epub` (`MRI-first-book-kindle.epub` in `_release/`).

**Every published version of both books, with one command:**

```powershell
python tools\build_release.py              # everything -> _release\first\, _release\companion\ and _site\
python tools\build_release.py companion    # one book; also --whole, --volumes, --reuse, --app
```

| In `_release\<book>\` | First book | Companion |
|---|---|---|
| whole book: `.pdf`, `.epub`, `-kindle.epub`, `-kindle-cover.jpg/.tif` | `MRI-first-book…` | `MRI-companion…` |
| each of the eleven volumes, the same five files, in `volumes\` | `MRI-first-book-volume-NN…` | `MRI-companion-volume-NN…` |

`--app` also builds one Windows app with both books: `_release\MRIStudyGuide_….msix`.

It renders in copies under `_render\`, checks every EPUB with epubcheck and every Kindle file with `kindle_audit.py`,
and copies nothing to `_release\` when one of them fails. One volume alone: `python tools\build_volume.py 3 --book first`
(results in `_volumes\`).

**Volume numbers.** The number stands on the cover, in the title (title page, shop, reading program) and on the page that
opens the volume. The cover of a volume is the approved cover of the book with number, title and chapters printed on it
by `cover/volume.tex`. Every volume has its own fixed identifier (`tools/build_volume.py`, `ident`).

`python tools/build_site.py` puts the web editions and files of both books behind the landing page
`site/index.html` in `_site/`. GitHub Pages carries both websites and all files; GitLab Pages carries both websites and
links to the files on GitHub Pages. `_site/` is committed (about 570 MB): GitHub renders nothing, it only publishes that
folder, so a change of the text reaches the readers only after `build_release.py` and a commit of `_site/`. Every
rebuilt PDF and EPUB stays in the git history, so commit `_site/` for a release, not for every small change. Each book has its own cover and a fixed `identifier` in `_quarto.yml`: never change it,
the stores recognise a book by it.

---

## 3. The toolchain

### 3.1 Versions the book was validated with

| Tool | Version | Used for | Installed by |
|---|---|---|---|
| Git | 2.52 | version control | `winget install Git.Git` |
| Quarto | 1.11.9 (bundles Pandoc 3.10) | renders HTML, PDF, EPUB | `winget install Posit.Quarto` |
| TinyTeX | TeX Live 2026, LuaHBTeX 1.24.0 | PDF, figures, Kindle equations | `quarto install tinytex --update-path` |
| TeX packages | 39 listed in [`tools/tex-packages.txt`](../tools/tex-packages.txt) | see the comments in that file | `tlmgr install …` |
| Python | 3.14.1 (3.10+ works) | all build tools | `winget install Python.Python.3.14` |
| Python packages | PyMuPDF 2.1, pypdfium2 5.15, Pillow 13, numpy 2.5, PyYAML 6.0 ([`requirements.txt`](../requirements.txt)) | figures, Kindle edition, checks | `pip install -r requirements.txt` |
| Java | 25 LTS (Temurin JRE, portable in `.tools/`) | runs epubcheck | `python tools/verify_epub.py --install-tools` |
| epubcheck | 5.4.0 (in `.tools/`) | the validator stores run | same command |
| Kindle Previewer | 4.0.4 (optional; Windows/macOS) | Amazon's own conversion check | `winget install Amazon.KindlePreviewer` |
| Fonts | Vazirmatn (in `fonts/`), Latin Modern (TeX) | body, code, math | nothing to install |

**Not needed:** a system-wide Vazirmatn install, a separate Pandoc (Quarto
uses its own), `make` on Windows, or administrator rights (only the winget
installers of Git/Python/Quarto may ask for approval).

`python tools/check_env.py` checks all of the above, plus the git settings
of §7, and prints the command that fixes anything missing.

### 3.2 What `tools/setup_windows.ps1` does

These are the manual steps the script automates. Each one is skipped when
already done.

1. **Git, Python, Quarto** via winget. A `python` that is only the Microsoft
   Store stub (`…\WindowsApps\python.exe`) does not count.
2. **TinyTeX** via `quarto install tinytex --update-path` (into
   `%APPDATA%\TinyTeX`).
3. **TeX packages.** Each line of `tools/tex-packages.txt` is checked with
   `kpsewhich`, and only the missing ones are installed
   (`tlmgr update --self`, then `tlmgr install …`). A fresh TinyTeX lacked
   `luatexbase ctablestack pgfplots fvextra` in the clean-room test.
4. **Font index.** It sets `OSFONTDIR` to the repo's `fonts\` folder and runs
   `luaotfload-tool --update --force`, so LuaTeX can find Vazirmatn by name
   (see §6).
5. **Python packages** with `python -m pip install -r requirements.txt`.
   Without admin rights pip installs into your user profile.
6. **Java + epubcheck** with `python tools\verify_epub.py --install-tools`,
   which downloads into `.tools\`.
7. **Kindle Previewer 4**, only with `-WithKindlePreviewer`.
8. **Git settings** for this repository: `core.quotepath false`,
   `core.longpaths true`, and your name and email if given.
9. **Final check** with `python tools\check_env.py`.

### 3.3 Linux and macOS

The same steps by hand. The CI workflow
([`.github/workflows/full-build.yml`](../.github/workflows/full-build.yml)) is the
tested Linux version of this recipe; the clean-room test above was on Windows.

```bash
# Quarto: https://quarto.org/docs/get-started/  (macOS: brew install --cask quarto)
quarto install tinytex --update-path            # then open a new terminal
tlmgr update --self                             # a fresh TinyTeX may refuse installs until this
tlmgr install $(grep -v '^\s*#' tools/tex-packages.txt | awk 'NF {print $1}')
OSFONTDIR="$PWD/fonts" luaotfload-tool --update --force
python3 -m venv .venv && . .venv/bin/activate   # .venv/ is git-ignored
pip install -r requirements.txt
python tools/verify_epub.py --install-tools     # Java + epubcheck into .tools/
git config core.quotepath false
python tools/check_env.py
python tools/build_all.py
```

Kindle Previewer exists for Windows and macOS only. On Linux the Kindle
edition is still built and checked with epubcheck and `kindle_audit.py`.

---

## 4. The build workflow

`python tools/build_all.py` runs these steps in order and stops at the first
failure. The times are from the clean-room build (all 228 figures from
scratch); a rebuild after a text edit skips step 2.

| Step | Command it runs | What it does | Time |
|---|---|---|---|
| 1 | `tools/check_env.py` | refuses to start if a required tool is missing | seconds |
| 2 | `tools/build_diagrams.py` | compiles each `diagrams/*.tex` whose PDF/SVG is missing, older than the source, or was never cropped (LuaLaTeX, then PyMuPDF crops it to a tight PDF for print and an SVG for the web) | ~20 min |
| 3 | `quarto render` | HTML site, PDF and EPUB **in one render**; Quarto's post-render hook then runs `tools/fix_epub.py`, which repairs what Pandoc's EPUB writer leaves for epubcheck/Apple | ~45 min |
| 4 | `tools/build_kindle_epub.py` | derives `MRI-kindle.epub`: equations become Unicode text or PNG, figures PNG (at most 5.5 MP), code listings wrap, navigation becomes 2 levels | ~3 min |
| 5 | `tools/make_kindle_cover.py` | renders `cover/cover.pdf` to the KDP marketing cover (JPEG + TIFF) | seconds |
| 6 | `tools/verify_epub.py --epubcheck-only` and `tools/kindle_audit.py` | epubcheck on both EPUBs, Apple's 5.6-megapixel image limit, the Kindle guideline audit | ~2 min (+~55 min with `--kindle-previewer`) |
| 7 | `git status` before vs after | lists anything the build changed outside the ignored folders (normally nothing) | seconds |

Options:

| Option | Effect |
|---|---|
| `--kindle-previewer` | also converts the Kindle EPUB with Kindle Previewer (Windows/macOS, about 55 min more) and keeps the KPF in `_book/kindle-preview/`. Not the main EPUB: Previewer chews on its ~40,000 MathML expressions for hours |
| `--skip-render` | reuses the HTML/PDF/EPUB already in `_book/` (rebuild only the Kindle edition, cover and checks) |
| `--force-diagrams` | rebuilds all 228 figures |
| `--no-kindle`, `--no-verify` | skip those steps |

### While writing

| You changed | Run |
|---|---|
| chapter text (`chapters/*.qmd`, `appendices/*.qmd`) | `quarto preview` for a live HTML preview; `python tools/build_all.py` before publishing |
| a figure (`diagrams/*.tex`) | `python tools/build_all.py` (rebuilds only that figure), or `python tools/build_diagrams.py <figure-name>` |
| the outline (`outline/chapters.yml`) | `python tools/gen_stubs.py` first. It regenerates the chapter list in `_quarto.yml`, so never edit that list by hand |
| any other setting in `_quarto.yml` | make the same change in the `_quarto.yml` template inside `tools/gen_stubs.py`, or the next `gen_stubs.py` run reverts it |
| the PDF's text pipeline (`theme/pdf-copytext.lua`) | `python tools/pdf_text_check.py OLD.pdf NEW.pdf --geometry`; then copy a few lines in Chrome, Edge and Firefox |

---

## 5. Before publishing

`build_all.py` already runs the first three checks.

- **epubcheck** passes on both EPUBs with 0 errors and 0 warnings. Apple and
  KDP reject on its errors.
- **Image size.** No image is over 5.6 megapixels (Apple's ITMS-9000 limit).
  `verify_epub.py` checks this for both books.
- **`kindle_audit.py`** passes all checks: the Kindle Publishing Guidelines
  2026.3 rules that no other tool reports.
- **Kindle Previewer:**
  `python tools/build_all.py --skip-render --kindle-previewer` should report
  *Success*, *Enhanced Typesetting: Supported*, 0 errors and 0 quality issues.
  Then open the KPF and look at a few chapters with code and equations.
- **KDP form:** choose **Persian** as the language. A mismatch with
  `<dc:language>fa</dc:language>` is the most common cause of KDP's
  "internal error".

---

## 6. Pitfalls, learned the hard way

- **Never render one format at a time.** Every `quarto render` first empties
  `_book/`, so `quarto render --to pdf` deletes the website, the EPUBs and the
  Kindle files. Use one `quarto render` (all formats), or `build_all.py`.
- **"os error 32 … remove '…\_book'".** Some program has `_book/` open, so
  Quarto cannot replace it. Close Explorer windows showing it, terminals whose
  current folder is inside it, and PDF/EPUB viewers showing a file from it.
  `check_env.py` tests for this.
- **Quarto does not install TeX packages for this project.**
  `_quarto.yml` sets `latex-auto-install: false`, because the auto-installer
  asks for a non-existent `hyphen-persian` and aborts the render. Every
  package must therefore be in `tools/tex-packages.txt`. TeX Live updates
  sometimes split packages: in 2026 `nameref` left `hyperref` and the PDF
  failed with `nameref.sty not found`. Add the new package to the list.
- **Vazirmatn by name.** The PDF's code font falls back to Vazirmatn for
  Persian characters, and that fallback finds the font by name. On a computer
  without Vazirmatn installed in Windows, LuaTeX only sees the repo's copy if
  `OSFONTDIR` points to `fonts/`; otherwise PDF finalisation crashes with
  `cannot find file ''`. `setup_windows.ps1`, `build_all.py`,
  `build_diagrams.py` and `build_kindle_epub.py` handle this; for a manual
  `quarto render`, set `OSFONTDIR` yourself. The same crash happened on the
  development PC itself (a TeX update had left its font index stale), so it is
  not only a new-computer problem.
- **Interrupted figure builds.** A figure whose build died after LuaLaTeX but
  before the crop keeps a full 3402 pt canvas with the drawing in one corner.
  Its date is newer than the source, so it looks up to date. In the PDF it
  printed as a large near-empty block, and on Kindle it became an
  11.6-megapixel image that Apple rejected. `build_all.py` now also rebuilds
  any figure whose PDF was never cropped.
- **Kindle Previewer:**
  - Only **one conversion at a time**; two at once both produce empty output
    with no error.
  - A full conversion takes about 55 minutes.
  - A killed conversion leaves `%TEMP%\kpr_cli_<name>_epub` behind, and every
    later conversion of a file with that name then fails in "Pre-processing"
    within seconds. `verify_epub.py` deletes that folder before converting.
  - Version 3 upgrades itself to 4 (an MSIX app) the first time it starts.
- **Persian file names and Java.** On Windows the JVM receives the Persian
  EPUB name as `????`, and epubcheck reports "File not found".
  `verify_epub.py` validates an ASCII-named copy.
- **The Python stub.** `python` can be the Microsoft Store placeholder.
  `check_env.py` flags it; install real Python (§3.1).
- **Code on Kindle.** Kindle supports only `white-space: normal | nowrap`, so
  a `<pre>` never wraps and long lines run off the screen.
  `build_kindle_epub.py` rewrites every listing into wrapping lines, and
  `kindle_audit.py` fails if a long `<pre>` line comes back.
- **Syntax colours for new languages.** Pandoc has no highlighter for Gmsh,
  Elmer or GetDP, so `theme/syntax/*.xml` adds KDE syntax definitions. For
  another language, add an XML file there, register it under
  `syntax-definitions:` in **both** `_quarto.yml` and `tools/gen_stubs.py`,
  and use it as the code block's language.
- **Downloads answering 403.** Some servers (the Adoptium Java API) reject
  Python's default user agent. `verify_epub.py` sends a generic one.

---

## 7. Git: what is tracked, what is generated

**Tracked (sources):**
- `chapters/`, `appendices/`, `index.qmd`, `outline/`, `glossary/`,
  `templates/`, `references/`
- `diagrams/*.tex`, `theme/`, `tools/`, `fonts/`
- `cover/` (`cover.tex`, `cover.pdf`, `cover.png`)
- `_quarto.yml`, `requirements.txt`, `.github/`, `docs/`

**Ignored (generated; safe to delete at any time):**

| Path | Recreated by |
|---|---|
| `_book/` | `build_all.py`. Never un-ignore it: it holds ~400 MB, and the 260 MB `.kpf` alone exceeds GitHub's 100 MB per-file limit, so the push would be rejected |
| `.quarto/` | Quarto |
| `.kindle-build/` | `build_kindle_epub.py` |
| `.tools/` | `verify_epub.py --install-tools` |
| `diagrams/*.pdf`, `*.svg`, `*.aux`, `*.log`, `*.xdv` | `build_all.py` (rebuilding all 228 figures takes about 20 minutes) |
| `__pycache__/`, `.venv/` | Python |
| `smoke-test.pdf`, `smoke-test.html`, `smoke-test_files/` | rendering `smoke-test.qmd` |
| `_*.py`, `_*.txt` | nothing: these are scratch files by convention |
| `.claude/`, `CLAUDE.local.md` | nothing: Claude Code's personal settings for this computer (permission rules, absolute paths). Never commit them |

**Settings.**
- `.gitattributes` stores every text file with LF line endings. On Windows,
  with Git's default `core.autocrlf=true`, the working copy has CRLF; the
  warning "CRLF will be replaced by LF" is expected and harmless.
- `core.quotepath false` makes `git status` show the Persian file names as
  text.
- `core.longpaths true` avoids Windows' 260-character limit inside `_book/`.

**Commit checklist:**
1. `python tools/build_all.py`. Its last step reports "the build left the git
   working tree as it found it".
2. `git status` shows only the source files you meant to change.
3. Commit and push. CI publishes the committed `_site/`; it renders nothing. For a release run
   `python tools/build_release.py` first (epubcheck and the Kindle audit are its gate). `full-build.yml`, started by
   hand under *Actions*, builds both books from the sources and publishes nothing. Turn publishing on once under
   *Settings → Pages → Source: GitHub Actions*.
