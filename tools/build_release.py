#!/usr/bin/env python3
"""Make every published version of both books: _release/first/ and _release/companion/.

    python tools/build_release.py                     # both books, whole books and volumes
    python tools/build_release.py companion           # one book
    python tools/build_release.py first --volumes     # only its eleven volumes
    python tools/build_release.py --whole             # only the whole books
    python tools/build_release.py --reuse             # keep results already made; build what is missing
    python tools/build_release.py --app               # also the Windows apps (Windows and .NET SDK)

Each book gets the same set:

    <name>.pdf  <name>.epub  <name>-kindle.epub  <name>-kindle-cover.jpg/.tif     the whole book
    volumes/<name>-volume-NN .pdf .epub -kindle.epub -kindle-cover.jpg/.tif       eleven volumes
    <app>_<version>.msix                                                          the Windows app (--app)

and the landing page with both websites and all files is put together in _site/ (tools/build_site.py).
The rendering is done in copies under _render/, never in the sources. Every EPUB must pass epubcheck, and
every Kindle file also tools/kindle_audit.py; a file that fails is not copied. Uploading is up to you.
"""
from __future__ import annotations

import argparse
import glob
import os
import shutil
import subprocess
import sys
import time
from concurrent.futures import ThreadPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.join(ROOT, "tools"))
import build_all  # noqa: E402
import build_volume as bv  # noqa: E402
import check_env  # noqa: E402

RELEASE = os.path.join(ROOT, "_release")
NAMES = {"companion": "MRI-companion", "first": "MRI-first-book"}
ENDS = (".pdf", ".epub", "-kindle.epub", "-kindle-cover.jpg", "-kindle-cover.tif")
PY = sys.executable


def say(text: str) -> None:
    print(f"[{time.strftime('%H:%M')}] {text}", flush=True)


def call(cmd: list[str], log: str, cwd: str = ROOT, env: dict | None = None) -> bool:
    with open(log, "a", encoding="utf-8") as fh:
        return subprocess.run(cmd, cwd=cwd, env=env, stdout=fh, stderr=subprocess.STDOUT).returncode == 0


def whole_dir(book: str, fmt: str) -> str:
    return os.path.join(bv.RENDER, f"{book}-whole-{fmt}")


def whole_file(book: str, end: str) -> str:
    """The result of a whole-book build with this ending, or ''."""
    if end.startswith("-kindle"):
        path = os.path.join(whole_dir(book, "epub"), "_result", NAMES[book] + end)
        return path if os.path.exists(path) else ""
    fmt = end[1:]
    found = glob.glob(os.path.join(whole_dir(book, fmt), "_book", "*" + end))
    return found[0] if len(found) == 1 else ""


def render_whole(book: str, fmt: str, reuse: bool) -> bool:
    """fmt: html, pdf or epub (epub also makes the Kindle edition and its cover)."""
    made = (os.path.exists(os.path.join(whole_dir(book, "html"), "_book", "index.html")) if fmt == "html" else
            all(whole_file(book, e) for e in (ENDS[1:] if fmt == "epub" else (".pdf",))))
    if reuse and made:
        say(f"{book}, whole book, {fmt}: kept")
        return True
    t0, log = time.time(), os.path.join(bv.RENDER, f"{book}-whole-{fmt}.log")
    open(log, "w").close()
    env = check_env.tex_env()
    env["PYTHONUTF8"] = "1"
    dest = bv.copy_project(book, f"{book}-whole-{fmt}")
    quarto = shutil.which("quarto", path=env.get("PATH")) or "quarto"
    ok = call([quarto, "render", "--to", fmt], log, dest, env)
    if ok and fmt == "pdf":
        ok = bool(whole_file(book, ".pdf"))
    if ok and fmt == "epub":
        out = os.path.join(dest, "_result")
        os.makedirs(out, exist_ok=True)
        name = NAMES[book]
        ok = (call([PY, "tools/build_kindle_epub.py", whole_file(book, ".epub"),
                    "-o", os.path.join(out, name + "-kindle.epub")], log, dest, env)
              and call([PY, os.path.join(ROOT, "tools", "make_kindle_cover.py"),
                        "--src", os.path.join(dest, "cover", "cover.pdf"), "--out", out,
                        "--name", name + "-kindle-cover"], log, dest, env))
    say(f"{book}, whole book, {fmt}: {'done' if ok else 'FAILED'} after {(time.time() - t0) / 60:.0f} min "
        f"({os.path.relpath(log, ROOT)})")
    return ok


def render_volume(book: str, n: int, reuse: bool) -> bool:
    if reuse and all(os.path.exists(bv.kept(n, book, e)) for e in ENDS):
        say(f"{book}, volume {n}: kept")
        return True
    t0, log = time.time(), os.path.join(bv.RENDER, f"{book}-vol{n}.log")
    open(log, "w").close()
    ok = call([PY, "tools/build_volume.py", str(n), "--book", book], log,
              env={**os.environ, "PYTHONUTF8": "1"})
    say(f"{book}, volume {n}: {'done' if ok else 'FAILED'} after {(time.time() - t0) / 60:.0f} min "
        f"({os.path.relpath(log, ROOT)})")
    return ok


def verify(path: str) -> bool:
    """epubcheck, and the Kindle audit for a Kindle file."""
    env = {**os.environ, "PYTHONUTF8": "1"}
    cmds = [[PY, "tools/verify_epub.py", "--epubcheck-only", path]]
    if path.endswith("-kindle.epub"):
        cmds.append([PY, "tools/kindle_audit.py", "-q", path])
    for cmd in cmds:
        r = subprocess.run(cmd, cwd=ROOT, env=env, capture_output=True, text=True, encoding="utf-8",
                           errors="replace")
        if r.returncode != 0 or ("verify_epub" in cmd[1] and "all checks passed" not in r.stdout + r.stderr):
            say(f"REJECTED {os.path.relpath(path, ROOT)}\n" + "\n".join((r.stdout + r.stderr).splitlines()[-15:]))
            return False
    return True


def main() -> int:
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("book", nargs="?", choices=("first", "companion", "all"), default="all")
    only = ap.add_mutually_exclusive_group()
    only.add_argument("--whole", action="store_true", help="only the whole books")
    only.add_argument("--volumes", action="store_true", help="only the volumes")
    ap.add_argument("--reuse", action="store_true", help="keep results already made, build what is missing")
    ap.add_argument("--app", action="store_true", help="also build the Windows apps")
    ap.add_argument("--jobs", type=int, default=max(1, min(6, (os.cpu_count() or 4) // 4)),
                    help="how many volumes at the same time (default: %(default)s); whole books: two")
    args = ap.parse_args()
    books = ["first", "companion"] if args.book == "all" else [args.book]
    os.makedirs(bv.RENDER, exist_ok=True)

    # figures of each book, once, before anything copies them
    for book in books:
        project = bv.BOOKS[book]["project"]
        build_all.ROOT = project
        todo = build_all.stale_figures()
        if todo:
            say(f"{book}: {len(todo)} figure(s) to build")
            cmds = [[]] if len(todo) > 20 else [[t] for t in todo]
            for extra in cmds:
                if subprocess.run([PY, "tools/build_diagrams.py"] + extra, cwd=project,
                                  env=check_env.tex_env()).returncode:
                    return 1

    jobs = []
    for book in books:      # the long ones first
        if not args.volumes:
            jobs += [(render_whole, book, fmt, args.reuse) for fmt in ("pdf", "epub", "html")]
    for book in books:
        if not args.whole:
            known = sorted(bv.volume_ranges(bv.outline(bv.BOOKS[book]["project"]))[0])
            jobs += [(render_volume, book, n, args.reuse) for n in known]
    # A whole book needs about 6 GB of memory in Pandoc alone, a volume about 1 GB: two queues.
    big = [j for j in jobs if j[0] is render_whole]
    small = [j for j in jobs if j[0] is render_volume]
    with ThreadPoolExecutor(2) as whole, ThreadPoolExecutor(args.jobs) as volumes:
        runs = [whole.submit(*j) for j in big] + [volumes.submit(*j) for j in small]
        ok = all([r.result() for r in runs])
    if not ok:
        say("stopped: something above failed; nothing was copied to _release/")
        return 1

    wanted = []             # (built file, place in _release/)
    for book in books:
        top = os.path.join(RELEASE, book)
        if not args.volumes:
            wanted += [(whole_file(book, e), os.path.join(top, NAMES[book] + e)) for e in ENDS]
        if not args.whole:
            for n in sorted(bv.volume_ranges(bv.outline(bv.BOOKS[book]["project"]))[0]):
                wanted += [(bv.kept(n, book, e), os.path.join(top, "volumes", f"{NAMES[book]}-volume-{n:02d}{e}"))
                           for e in ENDS]
    epubs = [src for src, _ in wanted if src.endswith(".epub")]
    say(f"checking {len(epubs)} EPUB files")
    with ThreadPoolExecutor(min(6, args.jobs)) as pool:
        good = dict(zip(epubs, pool.map(verify, epubs)))
    if not all(good.values()):
        say("stopped: a file was rejected; nothing was copied to _release/")
        return 1
    for src, dst in wanted:
        os.makedirs(os.path.dirname(dst), exist_ok=True)
        shutil.copy2(src, dst)
    say(f"{len(wanted)} files in _release/")

    if args.app:
        for book in books:  # one after the other: both are compiled in app/shell/
            if subprocess.run([PY, "tools/build_app.py", book, "--book",
                               os.path.join(whole_dir(book, "html"), "_book")], cwd=ROOT).returncode:
                return 1
            for path in glob.glob(os.path.join(ROOT, "_app", book, "*.msix")):
                shutil.copy2(path, os.path.join(RELEASE, book))

    if all(os.path.exists(os.path.join(whole_dir(b, "html"), "_book", "index.html")) for b in NAMES):
        return subprocess.run([PY, "tools/build_site.py", "--release", RELEASE,
                               "--first", os.path.join(whole_dir("first", "html"), "_book"),
                               "--companion", os.path.join(whole_dir("companion", "html"), "_book")],
                              cwd=ROOT).returncode
    say("the website of one book is not built: _site/ left as it is")
    return 0


if __name__ == "__main__":
    sys.exit(main())
