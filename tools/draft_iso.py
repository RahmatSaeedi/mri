#!/usr/bin/env python3
"""Render ONE chapter (or appendix) in its own copy of the project, so that several
writers can render at the same time.

    python tools/draft_iso.py 6            # chapter 6 -> _drafts/ch06.pdf
    python tools/draft_iso.py B            # appendix B -> _drafts/B.pdf
    python tools/draft_iso.py 6 11 24      # several, side by side, one PDF each

tools/draft.py shares .quarto/ and _draft/, so it allows one render at a time. Here each
chapter gets _render/<name>/ with the config, theme, fonts, tools, bibliography, its own
text and only the figures it prints; tools/draft.py then runs unchanged inside that copy.
At most SLOTS renders run at once over the whole machine (lock files in _render/). The
same checks are made: figures rebuilt when stale, lost characters, overfull lines.
"""
from __future__ import annotations

import os
import re
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import booklib  # noqa: E402
import build_all  # noqa: E402
import check_env  # noqa: E402
import draft  # noqa: E402

SLOTS = 8
RENDER = os.path.join(ROOT, "_render")
SHARED_DIRS = ("theme", "tools", "fonts", "references", "cover", "outline", "data",
               "companion", "glossary")
SHARED_FILES = ("_quarto.yml", "_quarto-full.yml", "index.qmd")


def take_slot() -> str:
    """One of SLOTS lock files; a lock whose process is gone is cleared."""
    os.makedirs(RENDER, exist_ok=True)
    said = False
    while True:
        for i in range(SLOTS):
            path = os.path.join(RENDER, f"slot{i}.lock")
            try:
                fd = os.open(path, os.O_CREAT | os.O_EXCL | os.O_WRONLY)
                os.write(fd, f"{os.getpid()} {time.ctime()}\n".encode())
                os.close(fd)
                return path
            except FileExistsError:
                if draft._holder_is_dead(path):
                    try:
                        os.remove(path)
                    except OSError:
                        pass
        if not said:
            print(f"draft_iso: {SLOTS} renders are running; waiting for a slot", flush=True)
            said = True
        time.sleep(4)


def sync(key: str, name: str) -> str:
    """Fresh copy of the sources this one chapter needs. .quarto/ is kept: it is a cache."""
    dest = os.path.join(RENDER, name)
    os.makedirs(dest, exist_ok=True)
    for d in SHARED_DIRS + ("chapters", "appendices", "diagrams"):
        shutil.rmtree(os.path.join(dest, d), ignore_errors=True)
    skip = shutil.ignore_patterns("__pycache__", ".pytest_cache")
    for d in SHARED_DIRS:
        if os.path.isdir(os.path.join(ROOT, d)):
            shutil.copytree(os.path.join(ROOT, d), os.path.join(dest, d), ignore=skip)
    for f in SHARED_FILES:
        shutil.copy2(os.path.join(ROOT, f), dest)
    chapters, appendices = draft.resolve([key])
    files = [p for c in chapters for p in booklib.chapter_files(c)]
    for a in appendices:
        files.append(os.path.join(ROOT, "appendices", f"{a['id']}-{a['slug']}.qmd"))
        folder = os.path.join(ROOT, "appendices", str(a["id"]))
        if os.path.isdir(folder):
            files += [os.path.join(folder, f) for f in os.listdir(folder) if f.endswith(".qmd")]
    figures = set()
    for p in files:
        if not os.path.exists(p):
            continue
        to = os.path.join(dest, os.path.relpath(p, ROOT))
        os.makedirs(os.path.dirname(to), exist_ok=True)
        shutil.copy2(p, to)
        figures |= set(re.findall(r"diagrams/([\w.-]+)\.(?:svg|pdf)", booklib.read(p)))
    os.makedirs(os.path.join(dest, "diagrams"), exist_ok=True)
    for base in figures:
        for ext in (".pdf", ".svg", ".tex"):          # copy2 keeps the dates: not stale
            src = os.path.join(ROOT, "diagrams", base + ext)
            if os.path.exists(src):
                shutil.copy2(src, os.path.join(dest, "diagrams"))
    pre = os.path.join(ROOT, "diagrams", "_preamble.tex")
    if os.path.exists(pre):
        shutil.copy2(pre, os.path.join(dest, "diagrams"))
    return dest


def one(key: str) -> tuple[str, int, str]:
    name = draft._name([key])
    chapters, appendices = draft.resolve([key])
    env = dict(check_env.tex_env(), PYTHONIOENCODING="utf-8", PYTHONUTF8="1")
    slot = take_slot()
    t0 = time.time()
    try:
        for base in draft.needed_figures(build_all.stale_figures(), chapters, appendices):
            p = subprocess.run([sys.executable, "tools/build_diagrams.py", base], cwd=ROOT,
                               env=env, capture_output=True, text=True, encoding="utf-8",
                               errors="replace")
            if p.returncode:
                return name, 1, f"figure {base} failed\n{p.stdout[-1500:]}{p.stderr[-1500:]}"
        dest = sync(key, name)
        p = subprocess.run([sys.executable, "tools/draft.py", key, "--to", "pdf"], cwd=dest,
                           env=env, capture_output=True, text=True, encoding="utf-8",
                           errors="replace")
        out = p.stdout + p.stderr
        if p.returncode:
            return name, p.returncode, out[-4000:]
        os.makedirs(os.path.join(ROOT, "_drafts"), exist_ok=True)
        for ext in (".pdf", ".log"):
            src = os.path.join(dest, "_drafts", name + ext)
            if os.path.exists(src):
                shutil.copyfile(src, os.path.join(ROOT, "_drafts", name + ext))
        over = subprocess.run([sys.executable, "tools/check_overflow.py",
                               os.path.join("_drafts", name + ".pdf")], cwd=ROOT, env=env,
                              capture_output=True, text=True, encoding="utf-8", errors="replace")
        keep = [s for s in out.splitlines() if "WARN" in s or "glyph" in s or " pp  " in s
                or "nresolved" in s or "not found" in s]
        # expected in every draft: links to other chapters, and figures already built as PDF
        keep = [s for s in keep if "crossref @sec-ch" not in s and "Skipping SVG conversion" not in s]
        tail = (over.stdout + over.stderr).strip().splitlines()[-6:]
        return name, 0, "\n".join(keep + tail) + f"\n{time.time() - t0:.0f} s -> _drafts/{name}.pdf"
    finally:
        os.remove(slot)


def main() -> int:
    booklib.utf8_console()
    keys = sys.argv[1:]
    if not keys or keys[0].startswith("-"):
        sys.exit(__doc__)
    draft.resolve(keys)
    bad = 0
    with ThreadPoolExecutor(SLOTS) as pool:
        for name, code, text in pool.map(one, keys):
            print(f"=== {name}: {'ok' if code == 0 else 'FAILED'}\n{text}", flush=True)
            bad |= code != 0
    return int(bad)


if __name__ == "__main__":
    sys.exit(main())
