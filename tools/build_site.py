#!/usr/bin/env python3
"""Put the two books behind one landing page: _site/ is what GitHub and GitLab Pages serve.

    python tools/build_site.py                          # editions/first/_book + _book + _volumes -> _site/
    python tools/build_site.py --companion DIR --first DIR --volumes DIR --out DIR
    python tools/build_site.py --release _release      # the files as tools/build_release.py made them
    python tools/build_site.py --downloads URL         # web editions only: the files are on another site

    _site/index.html       site/index.html with the lists of files filled in
    _site/first/           web edition and files of the first book; volumes/ holds its eleven volumes
    _site/companion/       the same for the companion
    _site/chapters/...     old addresses (the first book used to be at the root): they lead to first/

It never renders anything, and it stops when a page of a book or a link of the landing page is missing.
"""
import argparse
import glob
import html
import os
import re
import shutil
import sys
from urllib.parse import quote, unquote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
FA = str.maketrans("0123456789.", "۰۱۲۳۴۵۶۷۸۹٫")
SKIP = shutil.ignore_patterns("kindle-preview", "*.tif", "*.kpf", "*.log", "*.tex",
                              "*.pdf", "*.epub")        # place_files() brings those, under their release names
NAMES = {"first": "MRI-first-book", "companion": "MRI-companion"}      # as in tools/build_release.py
KINDS = ((".pdf", "PDF"), (".epub", "EPUB"), ("-kindle.epub", "کیندل"))
VOLUME = re.compile(r"mri-(first|companion)-vol(\d+)(\.pdf|-kindle\.epub|\.epub)$")
LIMIT = 1_000_000_000        # GitHub Pages: a published site may be at most 1 GB
HOME = ('<div class="two-books-home" style="font-size:.85rem;padding:.2rem 0 .4rem">'
        '<a href="{up}index.html">هر دو کتاب</a> · <a href="{up}{other}/index.html">{name}</a></div>')


def size(path):
    return f"{max(os.path.getsize(path) / 1e6, .1):.1f}".translate(FA) + " مگابایت"


def row(path, label, base):
    href = quote(os.path.relpath(path, base).replace(os.sep, "/"))
    return f'<li><a href="{href}">{html.escape(label)}</a><span class="size">{size(path)}</span></li>'


def volume_titles(name):
    """{1: "مبانی ریاضی و فیزیک", ...} from the list of parts in the book's own configuration."""
    config = "_quarto-full.yml" if name == "companion" else os.path.join("editions", "first", "_quarto.yml")
    with open(os.path.join(ROOT, config), encoding="utf-8") as fh:
        parts = re.findall(r'- part: "جلد (\d+)\s*[:—]\s*([^"]+)"', fh.read())
    return {int(n): title for n, title in parts}


def files(name, out, downloads=""):
    """The downloads that exist: a missing format is left out, never a dead link."""
    folder = os.path.join(out, name)
    found = [row(p, label, out) for p, label in (
        (os.path.join(folder, NAMES[name] + ".pdf"), "PDF، همه کتاب"),
        (os.path.join(folder, NAMES[name] + ".epub"), "EPUB، همه کتاب"),
        (os.path.join(folder, NAMES[name] + "-kindle.epub"), "EPUB برای کیندل، همه کتاب")) if os.path.exists(p)]
    text = f'<ul class="files">{"".join(found)}</ul>' if found else ""
    rows = []
    for n, title in sorted(volume_titles(name).items()):
        links = []
        for end, label in KINDS:
            path = os.path.join(folder, "volumes", f"{NAMES[name]}-volume-{n:02d}{end}")
            if os.path.exists(path):
                href = quote(os.path.relpath(path, out).replace(os.sep, "/"))
                links.append(f'<a href="{href}" title="{size(path)}" aria-label="{label}، جلد {str(n).translate(FA)}">'
                             f'{label}</a>')
        if links:
            rows.append(f'<li><span><strong>جلد {str(n).translate(FA)}</strong>: {html.escape(title)}</span>'
                        f'<span class="kinds">{" · ".join(links)}</span></li>')
    if rows:
        text += f'<details><summary>جلد به جلد ({str(len(rows)).translate(FA)} جلد)</summary><ul class="files">{"".join(rows)}</ul></details>'
    if not text and downloads:
        text = (f'<ul class="files"><li><a href="{html.escape(downloads)}">PDF، EPUB و نسخه کیندل، همه کتاب و جلد به جلد: '
                f'در سایت گیت‌هاب</a></li></ul>')
    return text


def place_files(name, folder, volumes, release, out):
    """Every PDF and EPUB of a book gets its Latin release name, whatever Quarto called it."""
    dest = os.path.join(out, name)
    if release:
        src = os.path.join(release, name)
        found = [(p, os.path.basename(p)) for p in glob.glob(os.path.join(src, NAMES[name] + "*")) if p.endswith((".pdf", ".epub"))]
        found += [(p, os.path.join("volumes", os.path.basename(p))) for p in glob.glob(os.path.join(src, "volumes", NAMES[name] + "-*"))
                  if p.endswith((".pdf", ".epub"))]
    else:
        found = []
        for p in glob.glob(os.path.join(folder, "*.pdf")) + glob.glob(os.path.join(folder, "*.epub")):
            end = "-kindle.epub" if p.endswith("-kindle.epub") else os.path.splitext(p)[1]
            found.append((p, NAMES[name] + end))
        for p in glob.glob(os.path.join(volumes, "**", "mri-*"), recursive=True):
            m = VOLUME.search(os.path.basename(p))
            if m and m.group(1) == name:
                found.append((p, os.path.join("volumes", f"{NAMES[name]}-volume-{int(m.group(2)):02d}{m.group(3)}")))
    for src, rel in found:
        os.makedirs(os.path.dirname(os.path.join(dest, rel)), exist_ok=True)
        shutil.copy2(src, os.path.join(dest, rel))
    return len(found)


def add_home(folder, other, name):
    """A line under the title of the side bar leads to the landing page and to the other book."""
    n = 0
    for path in glob.glob(os.path.join(folder, "**", "*.html"), recursive=True):
        with open(path, encoding="utf-8") as fh:
            text = fh.read()
        up = "../" * (os.path.relpath(path, folder).count(os.sep) + 1)
        new, k = re.subn(r'(<div class="sidebar-title[^"]*">)', lambda m: HOME.format(up=up, other=other, name=name) + m.group(1),
                         text, count=1)
        if k:
            n += 1
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(new)
    return n


def redirects(first, out):
    n = 0
    for path in glob.glob(os.path.join(first, "**", "*.html"), recursive=True):
        rel = os.path.relpath(path, first).replace(os.sep, "/")
        if rel == "index.html":
            continue
        target = "../" * rel.count("/") + "first/" + quote(rel)
        dest = os.path.join(out, *rel.split("/"))
        os.makedirs(os.path.dirname(dest), exist_ok=True)
        with open(dest, "w", encoding="utf-8", newline="\n") as fh:
            fh.write(f'<!DOCTYPE html><html lang="fa" dir="rtl"><head><meta charset="utf-8"><title>این صفحه جابه‌جا شد</title>'
                     f'<link rel="canonical" href="{target}"><script>location.replace("{target}"+location.hash)</script>'
                     f'<meta http-equiv="refresh" content="0; url={target}"></head>'
                     f'<body><p><a href="{target}">این صفحه به نشانی تازه رفته است.</a></p></body></html>\n')
        n += 1
    return n


def main():
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--first", default=os.path.join(ROOT, "editions", "first", "_book"))
    ap.add_argument("--companion", default=os.path.join(ROOT, "_book"))
    ap.add_argument("--volumes", default=os.path.join(ROOT, "_volumes"))
    ap.add_argument("--release", default="", help="take the files from here instead (tools/build_release.py)")
    ap.add_argument("--downloads", default="", help="address of the site that has the files, when this one has none")
    ap.add_argument("--out", default=os.path.join(ROOT, "_site"))
    a = ap.parse_args()
    for name, folder in (("first", a.first), ("companion", a.companion)):
        pages = glob.glob(os.path.join(folder, "chapters", "*.html"))
        if len(pages) < 77 or not os.path.exists(os.path.join(folder, "index.html")):
            sys.exit(f"build_site: {name}: {len(pages)} of 77 chapter pages in {folder}")
        with open(os.path.join(folder, "index.html"), encoding="utf-8") as fh:
            title = re.search(r"<title>(.*?)</title>", fh.read(), re.S).group(1)
        if ("کتاب همراه" in title) != (name == "companion"):
            sys.exit(f"build_site: {folder} holds the other book, not `{name}`: {title.strip()}")
    out = os.path.abspath(a.out)
    if os.path.exists(out):
        if not os.path.exists(os.path.join(out, ".two-books")) and os.listdir(out):
            sys.exit(f"build_site: {out} was not made by this program; remove it yourself first")
        shutil.rmtree(out)
    os.makedirs(out)
    open(os.path.join(out, ".two-books"), "w").close()
    open(os.path.join(out, ".nojekyll"), "w").close()
    shutil.copytree(a.first, os.path.join(out, "first"), ignore=SKIP)
    shutil.copytree(a.companion, os.path.join(out, "companion"), ignore=SKIP)
    for name in ("Vazirmatn-Regular.ttf", "Vazirmatn-Bold.ttf"):
        os.makedirs(os.path.join(out, "fonts"), exist_ok=True)
        shutil.copy2(os.path.join(ROOT, "fonts", name), os.path.join(out, "fonts", name))
    # with --downloads nothing is placed: git tracks old files of the first book in `_book`
    placed = {name: 0 if a.downloads else place_files(name, folder, a.volumes, a.release, out)
              for name, folder in (("first", a.first), ("companion", a.companion))}
    linked = (add_home(os.path.join(out, "first"), "companion", "کتاب همراه"),
              add_home(os.path.join(out, "companion"), "first", "کتاب نخست"))
    with open(os.path.join(ROOT, "site", "index.html"), encoding="utf-8") as fh:
        page = fh.read()
    for name in ("first", "companion"):
        page = page.replace("{{files:" + name + "}}", files(name, out, a.downloads))
    with open(os.path.join(out, "index.html"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write(page)
    shutil.copy2(os.path.join(ROOT, "site", "privacy.html"), out)     # the Microsoft Store asks for it
    moved = redirects(os.path.join(out, "first"), out)
    bad = [h for h in re.findall(r'(?:href|src)="([^"#]+)"', page)
           if "://" not in h and not os.path.exists(os.path.join(out, unquote(h)))]
    if "{{" in re.sub(r"<!--.*?-->", "", page, flags=re.S):
        bad.append("an unfilled {{...}} mark")
    total = sum(os.path.getsize(os.path.join(d, f)) for d, _, fs in os.walk(out) for f in fs)
    print(f"build_site: files: {placed}")
    print(f"build_site: {out}: {total / 1e6:.0f} MB; {linked[0]} + {linked[1]} pages carry the link to the other book; "
          f"{moved} old addresses lead to first/; {len(bad)} dead link(s) on the landing page {bad}")
    if total > LIMIT:
        print("build_site: over 1 GB: GitHub Pages will refuse this site")
    return 1 if bad or total > LIMIT or not all(linked) else 0


if __name__ == "__main__":
    sys.exit(main())
