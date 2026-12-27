#!/usr/bin/env python3
"""Build single volumes of either book: PDF, EPUB, Kindle EPUB and cover, with the volume number on them.

    python tools/build_volume.py 2                       # companion, volume 2, every format
    python tools/build_volume.py 2 --book first          # the same volume of the first book
    python tools/build_volume.py 1 2 3 --to pdf          # one format: pdf, epub or kindle (= EPUB + Kindle)
    python tools/build_volume.py all --jobs 6            # all eleven, six at the same time
    python tools/build_volume.py 2 --no-render           # only report the pages of the PDF in _volumes/

Results, in _volumes/ (tools/build_release.py gives them their shop names in _release/):

    mri-companion-vol2.pdf   .epub   -kindle.epub   -kindle-cover.jpg/.tif
    mri-first-vol2.pdf       ...

Where the number stands: on the cover (cover/volume.tex, printed on the approved cover), in the title
(title page, and the name a shop or a reading program shows) and on the page that opens the volume.

Every volume is rendered in a copy of the project, _render/<book>-vol<N>/, so the sources are not touched
and several can run side by side. The copy gets the scratch profile _quarto-vol.yml (chapters, title,
identifier, `bookvolume`); with it theme/volume-xref.lua prints a reference into another volume as text
("فصل ۴، جلد ۱") instead of an unresolved "?@sec-...". The volumes are listed in outline/chapters.yml.
"""
from __future__ import annotations

import argparse
import glob
import os
import re
import shutil
import subprocess
import sys
import time
import uuid
import zipfile
from concurrent.futures import ThreadPoolExecutor

import yaml

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import check_env  # noqa: E402
import check_glyphs  # noqa: E402

VOLUMES = os.path.join(ROOT, "_volumes")
RENDER = os.path.join(ROOT, "_render")
PROFILE = "_quarto-vol.yml"
LABELS = "_volume-labels.txt"
FA = str.maketrans("0123456789", "۰۱۲۳۴۵۶۷۸۹")
# folder of the project; name of the result files; colour of the number on the cover; name in the fixed
# identifier. NEVER change `ident` after publishing: the shops recognise a volume by it.
BOOKS = {
    "companion": {"project": ROOT, "slug": "mri-companion", "accent": "FFD166",
                  "ident": "farsi-mri-companion-volume"},
    "first": {"project": os.path.join(ROOT, "editions", "first"), "slug": "mri-first", "accent": "3FD0E0",
              "ident": "farsi-mri-first-book-volume"},
}
SHARED = ("theme", "tools", "fonts", "references", "cover", "outline", "data", "companion", "glossary", "diagrams")
LABEL_RE = re.compile(r"\{[^{}\n]*#((?:sec|fig|tbl|eq|exm|exr)-[\w-]+)")


def outline(project: str = ROOT) -> dict:
    """outline/chapters.yml. The first book lists its chapters under `volumes:` instead of `parts:`."""
    with open(os.path.join(project, "outline", "chapters.yml"), encoding="utf-8") as fh:
        out = yaml.safe_load(fh)
    volumes = out.get("volumes") or []
    if volumes and isinstance(volumes[0].get("chapters"), list):
        out["parts"] = [{"id": v["id"], "title_fa": f"جلد {fa(v['id'])}: {v['title_fa']}",
                         "chapters": v["chapters"]} for v in volumes]
        last = max(v["id"] for v in volumes)
        out["volumes"] = [{"n": v["id"],
                           "chapters": f"{min(c['n'] for c in v['chapters'])}-{max(c['n'] for c in v['chapters'])}"
                                       + (" and appendices" if v["id"] == last else "")} for v in volumes]
    return out


def fa(n: int) -> str:
    return str(n).translate(FA)


def volume_ranges(out: dict) -> tuple[dict[int, tuple[int, int]], int]:
    """{volume: (first chapter, last chapter)} and the appendix volume."""
    ranges, app_vol = {}, None
    for v in out["volumes"]:
        m = re.match(r"\s*(\d+)\s*-\s*(\d+)", str(v["chapters"]))
        if not m:
            sys.exit(f"build_volume: cannot read the chapter range of volume {v['n']}")
        ranges[int(v["n"])] = (int(m.group(1)), int(m.group(2)))
        if "append" in str(v["chapters"]):
            app_vol = int(v["n"])
    return ranges, app_vol or max(ranges)


def describe(n: int, out: dict) -> dict:
    """Everything that names volume n: number, title, chapters."""
    if not out.get("parts"):
        sys.exit("build_volume: volumes group whole parts; outline/chapters.yml needs `parts:`")
    ranges, app_vol = volume_ranges(out)
    if n not in ranges:
        sys.exit(f"build_volume: no volume {n} in outline/chapters.yml")
    first, last = ranges[n]
    parts = [p for p in out["parts"] if any(first <= int(c["n"]) <= last for c in p["chapters"])]
    titles = [re.sub(r"^جلد\s+\S+\s*(?::|—)\s*", "", p["title_fa"]) for p in parts]
    span = f"فصل‌های {fa(first)} تا {fa(last)}" if last > first else f"فصل {fa(first)}"
    if n == app_vol and out.get("appendices"):
        span += " و پیوست‌ها"
    return {"n": n, "first": first, "last": last, "app_vol": app_vol, "ranges": ranges, "parts": parts,
            "title": "؛ ".join(titles), "span": span}


def base_title(project: str) -> str:
    with open(os.path.join(project, "_quarto.yml"), encoding="utf-8") as fh:
        return ((yaml.safe_load(fh) or {}).get("book") or {}).get("title") or ""


def write_profile(n: int, book: str = "companion", dest: str = ROOT) -> dict:
    project = BOOKS[book]["project"]
    out = outline(project)
    v = describe(n, out)
    first, last = v["first"], v["last"]
    title = f"{base_title(project)}، جلد {fa(n)}".lstrip("، ")
    lines = ["# scratch profile written by tools/build_volume.py -- safe to delete",
             "project:", f"  output-dir: _volumes/vol{n}",
             "book:",
             f'  title: "{title}"',
             f'  subtitle: "{v["title"]} ({v["span"]})"',
             "  chapters:", "    - index.qmd"]
    for part in v["parts"]:
        lines += [f'    - part: "{part["title_fa"]}"', "      chapters:"]
        lines += [f"        - chapters/{int(c['n']):02d}-{c['slug']}.qmd" for c in part["chapters"]
                  if first <= int(c["n"]) <= last]
    if os.path.exists(os.path.join(project, "references.qmd")):   # the reference list, with its heading
        lines.append("    - references.qmd")
    if n == v["app_vol"]:
        apps = [f"    - appendices/{a['id']}-{a['slug']}.qmd" for a in out.get("appendices") or []]
        if apps:   # Quarto rejects an empty `appendices:` key
            lines += ["  appendices:"] + apps
    if book == "first":
        lines += ["filters:", "  - path: theme/volume-xref.lua", "    at: pre-quarto"]
    # true chapter numbers in the EPUB (PDF: theme/chapter-number.lua; first book: see working_copy)
    lines += ["format:", "  epub:", f"    number-offset: [{first - 1}]"]
    # every volume is a book of its own for the stores: a fixed identifier for each
    ident = uuid.uuid5(uuid.NAMESPACE_URL, f"{BOOKS[book]['ident']}-{n}")
    lines.append(f'    identifier: "urn:uuid:{ident}"')
    vmap = ";".join(f"{k}:{a}-{b}" for k, (a, b) in sorted(v["ranges"].items()))
    lines += ["bookvolume:", f"  n: {n}", f'  map: "{vmap}"', f"  appendices: {v['app_vol']}"]
    if book == "first":
        lines += [f"  labels: {LABELS}", "  keepwords: true"]
    with open(os.path.join(dest, PROFILE), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(lines) + "\n")
    return v


def write_labels(v: dict, project: str, dest: str) -> int:
    """The first book's labels do not name their chapter: list where each label of ANOTHER volume stands."""
    here, places = set(), {}
    for path in sorted(glob.glob(os.path.join(project, "chapters", "*.qmd")) +
                       glob.glob(os.path.join(project, "appendices", "*.qmd"))):
        place = os.path.basename(path).split("-")[0]
        inside = (v["first"] <= int(place) <= v["last"]) if place.isdigit() else v["n"] == v["app_vol"]
        with open(path, encoding="utf-8") as fh:
            ids = LABEL_RE.findall(fh.read())
        for i in ids:
            here.add(i) if inside else places.setdefault(i, place)
    rows = [f"{i}\t{p}\n" for i, p in sorted(places.items()) if i not in here]
    with open(os.path.join(dest, LABELS), "w", encoding="utf-8", newline="\n") as fh:
        fh.writelines(rows)
    return len(rows)


def copy_project(book: str, name: str) -> str:
    """A fresh copy of a book's sources and built figures in _render/<name>/ (.quarto/ stays: a cache)."""
    project, dest = BOOKS[book]["project"], os.path.join(RENDER, name)
    mark = os.path.join(dest, ".working-copy")
    if os.path.isdir(dest) and os.listdir(dest) and not os.path.exists(mark):
        sys.exit(f"build_volume: {dest} was not made by this program; remove it yourself first")
    os.makedirs(dest, exist_ok=True)
    open(mark, "w").close()
    skip = shutil.ignore_patterns("__pycache__", ".pytest_cache", "tests", "*.log", "*.aux")
    for d in SHARED + ("chapters", "appendices"):
        shutil.rmtree(os.path.join(dest, d), ignore_errors=True)
        if os.path.isdir(os.path.join(project, d)):
            shutil.copytree(os.path.join(project, d), os.path.join(dest, d), ignore=skip)
    for f in ("_quarto.yml", "_quarto-full.yml", "index.qmd", "references.qmd"):
        if os.path.exists(os.path.join(project, f)):
            shutil.copy2(os.path.join(project, f), dest)
    return dest


def working_copy(n: int, book: str) -> tuple[str, dict]:
    """_render/<book>-vol<N>/ with what this volume needs, its profile and its cover."""
    import build_cover
    project = BOOKS[book]["project"]
    dest = copy_project(book, f"{book}-vol{n}")
    v = write_profile(n, book, dest)
    if book == "first":
        # The companion's volume filter, and a chapter list that comes from the profile alone:
        # Quarto ADDS the lists of a profile to those of _quarto.yml.
        shutil.copy2(os.path.join(ROOT, "theme", "volume-xref.lua"), os.path.join(dest, "theme"))
        config = os.path.join(dest, "_quarto.yml")
        with open(config, encoding="utf-8") as fh:
            text = fh.read()
        text, hits = re.subn(r"^  chapters:\n.*?(?=^bibliography:)", "", text, flags=re.S | re.M)
        if hits != 1:
            sys.exit("build_volume: no chapter list found in the first book's _quarto.yml")
        with open(config, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(text)
        # Without this the page that opens volume 8 reads "Part I" above "volume 8".
        with open(os.path.join(dest, "theme", "preamble.tex"), "a", encoding="utf-8", newline="\n") as fh:
            fh.write("\n\\renewcommand*{\\partformat}{}\n"
                     "\\renewcommand*{\\addparttocentry}[2]{\\addtocentrydefault{part}{}{#2}}\n")
        # LaTeX counts chapters from 1: start it at this volume's first chapter.
        with open(os.path.join(dest, "index.qmd"), "a", encoding="utf-8", newline="\n") as fh:
            fh.write(f"\n\n```{{=latex}}\n\\setcounter{{chapter}}{{{v['first'] - 1}}}\n```\n")
        write_labels(v, project, dest)
    for d, f in (("cover", "volume.tex"), ("diagrams", "_preamble.tex")):
        shutil.copy2(os.path.join(ROOT, d, f), os.path.join(dest, d, f))
    if not build_cover.volume_cover(os.path.join(dest, "cover"), fa(n), v["title"], v["span"],
                                    BOOKS[book]["accent"]):
        sys.exit(f"build_volume: the cover of volume {n} failed")
    return dest, v


def kept(n: int, book: str, end: str) -> str:
    return os.path.join(VOLUMES, f"{BOOKS[book]['slug']}-vol{n}{end}")


def build(n: int, book: str, formats: list[str]) -> None:
    os.makedirs(VOLUMES, exist_ok=True)
    env = check_env.tex_env()
    env["PYTHONUTF8"] = "1"
    env.pop("QUARTO_PROFILE", None)
    quarto = shutil.which("quarto", path=env.get("PATH")) or "quarto"
    dest, v = working_copy(n, book)

    def run(cmd: list[str], what: str) -> None:
        print(f"$ {what}", flush=True)
        if subprocess.run(cmd, cwd=dest, env=env).returncode != 0:
            sys.exit(f"build_volume: {book}, volume {n}: {what} failed")

    for fmt in ("pdf", "epub"):
        if fmt not in formats:
            continue
        run([quarto, "render", "--profile", "vol", "--to", fmt], f"quarto render --to {fmt}")
        # Quarto empties the output folder on every render: take each result out at once.
        found = glob.glob(os.path.join(dest, "_volumes", f"vol{n}", f"*.{fmt}"))
        if len(found) != 1:
            sys.exit(f"build_volume: {book}, volume {n}: {len(found)} {fmt} files after the render")
        shutil.copy2(found[0], kept(n, book, "." + fmt))
        if fmt == "pdf":
            check_glyphs.collect(dest, kept(n, book, ".log"))
            page_report(n, book)
        else:
            epub_report(kept(n, book, ".epub"), v)
    if "kindle" in formats:
        run([sys.executable, "tools/build_kindle_epub.py", kept(n, book, ".epub"),
             "-o", kept(n, book, "-kindle.epub")], "Kindle edition")
        run([sys.executable, os.path.join(ROOT, "tools", "make_kindle_cover.py"),
             "--src", os.path.join(dest, "cover", "cover.pdf"), "--out", VOLUMES,
             "--name", os.path.basename(kept(n, book, "-kindle-cover"))], "Kindle cover")
    print(f"build_volume: {book}, volume {n}: done", flush=True)


def epub_report(path: str, v: dict) -> None:
    with zipfile.ZipFile(path) as z:
        text = "".join(z.read(i).decode("utf-8") for i in z.namelist() if i.endswith(".xhtml"))
        opf = z.read(next(i for i in z.namelist() if i.endswith(".opf"))).decode("utf-8")
    title = re.search(r"<dc:title[^>]*>([^<]*)", opf).group(1)
    print(f"\n=== EPUB: {title} ===\n  unresolved references ('?@'): {text.count('?@')}", flush=True)
    if f"جلد {fa(v['n'])}" not in title:
        sys.exit("build_volume: the title in the EPUB does not name the volume")


def page_report(n: int, book: str = "companion") -> None:
    import pymupdf
    path = kept(n, book, ".pdf")
    if not os.path.exists(path):
        print(f"build_volume: no {os.path.relpath(path, ROOT)}")
        return
    doc = pymupdf.open(path)
    print(f"\n=== {book}, volume {n}: {doc.page_count} pages ({os.path.basename(path)}) ===")
    for level, title, page in doc.get_toc():
        if level <= 2:
            print(f"  {'  ' * (level - 1)}p. {page:4d}  {title}")
    unresolved = sum(page.get_text().count("?@") + page.get_text().count("@?")
                     for page in doc)   # RTL extraction reverses it
    print(f"  unresolved references ('?@'): {unresolved}", flush=True)


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        try:
            stream.reconfigure(encoding="utf-8", errors="replace")
        except (AttributeError, OSError, ValueError):
            pass
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("volumes", nargs="+", help="numbers, or `all`")
    ap.add_argument("--book", choices=sorted(BOOKS), default="companion")
    ap.add_argument("--to", choices=("pdf", "epub", "kindle"), help="one format only (kindle: EPUB + Kindle)")
    ap.add_argument("--jobs", type=int, default=1, help="how many volumes at the same time")
    ap.add_argument("--no-render", action="store_true", help="only report the pages of the PDFs in _volumes/")
    args = ap.parse_args()
    known = sorted(volume_ranges(outline(BOOKS[args.book]["project"]))[0])
    wanted = known if args.volumes == ["all"] else [int(x) for x in args.volumes]
    formats = {"pdf": ["pdf"], "epub": ["epub"], "kindle": ["epub", "kindle"]}.get(
        args.to, ["pdf", "epub", "kindle"])
    if args.no_render:
        for n in wanted:
            page_report(n, args.book)
        return 0
    if args.jobs <= 1 or len(wanted) == 1:
        for n in wanted:
            build(n, args.book, formats)
        return 0

    os.makedirs(RENDER, exist_ok=True)

    def one(n: int) -> int:
        t0, log = time.time(), os.path.join(RENDER, f"{args.book}-vol{n}.log")
        cmd = [sys.executable, os.path.abspath(__file__), str(n), "--book", args.book]
        with open(log, "w", encoding="utf-8") as fh:
            code = subprocess.run(cmd + (["--to", args.to] if args.to else []), cwd=ROOT, stdout=fh,
                                  stderr=subprocess.STDOUT).returncode
        print(f"build_volume: {args.book}, volume {n}: {'done' if code == 0 else 'FAILED'} after "
              f"{(time.time() - t0) / 60:.0f} min ({os.path.relpath(log, ROOT)})", flush=True)
        return code

    with ThreadPoolExecutor(args.jobs) as pool:
        return 1 if any(list(pool.map(one, wanted))) else 0


if __name__ == "__main__":
    sys.exit(main())
