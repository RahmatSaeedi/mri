#!/usr/bin/env python3
"""Build the book's TikZ figures.

Pipeline (replaces the old XeLaTeX -> dvisvgm route):
    LuaLaTeX (babel bidi=basic, Renderer=Node)  ->  big-page PDF
    PyMuPDF  ->  crop to content bbox  ->  tight  <base>.pdf  +  <base>.svg

Why this route: the figures carry Persian (RTL) labels mixed with LTR math/code.
XeLaTeX + the `bidi` package mis-ordered multi-line nodes (first line of
text-width boxes, and whole `align` boxes, came out left-to-right). Compiling
with the *same* engine as the book body -- LuaLaTeX + babel `bidi=basic` --
renders Persian correctly; the picture is wrapped in `\\babelsublr` so the RTL
page does not mirror the geometry. SVGs are emitted as outlined glyphs
(`text_as_path`), which also avoids browsers re-applying bidi to <text>.

Usage:
    python tools/build_diagrams.py [GLOB ...]      # default GLOB='*'
    python tools/build_diagrams.py 'ch33-*' ch12-repeat

Up to six figures are built side by side. A failed compile is a failure even if an older PDF exists.
An SVG over about 1 MB (heat maps) is written as a 300 dpi picture inside the SVG; the PDF stays vector.
"""
import base64, os, sys, glob, fnmatch, subprocess
from concurrent.futures import ThreadPoolExecutor
from threading import Lock

try:
    import pymupdf as fitz  # PyMuPDF
    import numpy as np
except ImportError:
    sys.exit("PyMuPDF + numpy required:  pip install pymupdf numpy")

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DIAG = os.path.join(ROOT, "diagrams")
BORDER = 4.0  # pt margin around the cropped content
MAX_SVG = 1_000_000  # characters; a heat map of vector cells (pgfplots "matrix plot") reaches 17 MB
MUPDF = Lock()  # PyMuPDF must not run in two threads at once

# On Windows, TinyTeX lives per-user and may not be on PATH; add it. On Linux
# (CI) lualatex is already on PATH and this dir simply does not exist.
_tex = os.path.join(os.environ.get("APPDATA", ""), "TinyTeX", "bin", "windows")
if os.path.isdir(_tex):
    os.environ["PATH"] = _tex + os.pathsep + os.environ.get("PATH", "")

# The figures load Vazirmatn by path, but luaotfload still resolves it BY NAME
# when it embeds the font; if the repo's fonts/ folder is not in its index the
# PDF dies at the very end with "! error: (file ) (type 2): cannot find file ''"
# (and an interrupted run leaves an uncropped full-canvas PDF behind).
# OSFONTDIR puts fonts/ in the index (see docs/BUILD.md).
_fonts = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fonts")
if _fonts not in os.environ.get("OSFONTDIR", ""):
    os.environ["OSFONTDIR"] = _fonts + (os.pathsep + os.environ["OSFONTDIR"]
                                        if os.environ.get("OSFONTDIR") else "")


def build_one(base):
    """Compile base.tex, crop to content, write tight base.pdf + base.svg."""
    r = subprocess.run(["lualatex", "-interaction=nonstopmode", "-halt-on-error", base + ".tex"],
                       cwd=DIAG, capture_output=True, text=True, errors="replace")
    pdf = os.path.join(DIAG, base + ".pdf")
    if r.returncode != 0 or not os.path.exists(pdf):
        # Surface the real LaTeX error (e.g. a missing package on a CI runner)
        # instead of swallowing it — the last lines of lualatex's output say why.
        tail = "\n".join((r.stdout or "").splitlines()[-25:])
        print(f"--- lualatex FAILED for {base}.tex (exit {r.returncode}) ---\n{tail}\n--- end ---")
        return "PDF-FAIL"
    with MUPDF:
        return crop(base, pdf)


def crop(base, pdf):
    """Crop the compiled page to its ink and write PDF and SVG."""
    doc = fitz.open(pdf)
    page = doc[0]
    # Content bbox by *rendered pixels*, not vector ops: TikZ/pgfplots sometimes
    # emit an invisible full-page element (clip path, etc.) that fools a
    # get_drawings()/get_text() bbox into spanning the whole page (-> figure
    # ends up a tiny speck on a huge canvas). Non-white pixels are the truth.
    pm = page.get_pixmap(dpi=100)
    a = np.frombuffer(pm.samples, dtype=np.uint8).reshape(pm.height, pm.width, pm.n)
    mask = (a[:, :, :3] < 248).any(axis=2)
    ys, xs = np.where(mask)
    if len(xs) == 0:
        doc.close()
        return "EMPTY"
    sc = pm.width / page.rect.width  # pixels per pt (square DPI)
    x0, x1 = xs.min() / sc, xs.max() / sc
    y0, y1 = ys.min() / sc, ys.max() / sc
    cr = fitz.Rect(x0 - BORDER, y0 - BORDER, x1 + BORDER, y1 + BORDER) & page.rect
    # CropBox only. Do NOT also set_mediabox: it re-frames the page coordinates
    # and clips the content out (top-anchored figures render blank). \includegraphics
    # and all viewers honour the CropBox, so this crops correctly everywhere.
    page.set_cropbox(cr)
    svg = page.get_svg_image(text_as_path=True)
    if len(svg) > MAX_SVG:  # web version only: the same page as one picture; the PDF for print stays vector
        png = base64.b64encode(page.get_pixmap(dpi=300).tobytes("png")).decode("ascii")
        w, h = page.rect.width, page.rect.height
        svg = (f'<svg xmlns="http://www.w3.org/2000/svg" version="1.1" width="{w:.2f}" height="{h:.2f}" '
               f'viewBox="0 0 {w:.2f} {h:.2f}"><image width="{w:.2f}" height="{h:.2f}" '
               f'href="data:image/png;base64,{png}"/></svg>\n')
    pdf_bytes = doc.tobytes(garbage=4, deflate=True)
    doc.close()
    with open(pdf, "wb") as f:
        f.write(pdf_bytes)
    with open(os.path.join(DIAG, base + ".svg"), "w", encoding="utf-8") as f:
        f.write(svg)
    return "ok"


def main():
    if any(x.startswith("-") for x in sys.argv[1:]):
        sys.exit(__doc__)
    filters = [os.path.splitext(os.path.basename(a))[0] for a in sys.argv[1:]] or ["*"]
    bases = sorted(os.path.splitext(os.path.basename(f))[0]
                   for f in glob.glob(os.path.join(DIAG, "*.tex"))
                   if not os.path.basename(f).startswith("_"))
    unknown = [f for f in filters if not any(fnmatch.fnmatch(b, f) for b in bases)]
    bases = [b for b in bases if any(fnmatch.fnmatch(b, f) for f in filters)]
    fails = [(f, "NO SUCH FIGURE") for f in unknown]
    with ThreadPoolExecutor(int(os.environ.get("MRI_JOBS", "6"))) as pool:
        for i, (b, st) in enumerate(zip(bases, pool.map(build_one, bases)), 1):
            if st != "ok":
                fails.append((b, st))
            print(f"[{i:3d}/{len(bases)}] {b}: {st}", flush=True)
    # tidy the LaTeX intermediates of these figures only: another writer may be compiling
    for b in bases:
        for ext in ("aux", "log", "out"):
            try: os.remove(os.path.join(DIAG, f"{b}.{ext}"))
            except OSError: pass
    print(f"=== {len(bases)} figures built, {len(fails)} failure(s): {fails} ===")
    sys.exit(1 if fails else 0)


if __name__ == "__main__":
    main()
