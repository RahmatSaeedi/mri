#!/usr/bin/env python3
"""Add BibTeX entries to references/refs.bib, one writer at a time, without duplicates.

    python tools/add_ref.py NEW.bib       # entries from a file
    python tools/add_ref.py --replace NEW.bib   # correct entries that exist (same keys), only your own
    python tools/add_ref.py --find WORD   # is it already there? (key, title, doi, url)

An entry must have title, year, and doi or url, and `note = {Opened YYYY-MM-DD: what was read}`.
Copy title, authors, year and pages from the opened page or its public record, never from memory.
An entry whose doi, url or title is already in the file is refused, and the key to use is printed.
"""
import os
import re
import sys

import booklib
import filelock_simple as fl

BIB = os.path.join(booklib.ROOT, "references", "refs.bib")


def entries(text):
    out, i = [], 0
    for m in re.finditer(r"^@(\w+)\s*\{\s*([^,\s]+)\s*,", text, re.M):
        if m.start() < i or m.group(1).lower() == "comment":
            continue
        depth, j = 0, text.index("{", m.start())
        while j < len(text):
            depth += {"{": 1, "}": -1}.get(text[j], 0)
            j += 1
            if depth == 0:
                break
        else:
            sys.exit(f"add_ref: unbalanced braces in {m.group(2)}")
        out.append((m.group(2), text[m.start():j]))
        i = j
    return out


def field(body, name):
    m = re.search(rf"\b{name}\s*=\s*[{{\"](.*?)[}}\"]\s*,?\s*(?:\n|$)", body, re.S | re.I)
    return re.sub(r"[{}\s]+", " ", m.group(1)).strip().lower() if m else ""


def same(a, b):
    for f in ("doi", "url", "title"):
        x, y = field(a, f), field(b, f)
        if f == "doi":
            x, y = (re.sub(r"^https?://(dx\.)?doi\.org/", "", v) for v in (x, y))
        if x and x == y:
            return f
    return ""


def main():
    booklib.utf8_console()
    if len(sys.argv) == 2 and sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    if len(sys.argv) == 3 and sys.argv[1] == "--find":
        w = sys.argv[2].lower()
        for k, b in entries(booklib.read(BIB)):
            if w in b.lower():
                print(k, "|", field(b, "title"), "|", field(b, "year"), "|", field(b, "note")[:80])
        return 0
    if len(sys.argv) == 3 and sys.argv[1] == "--replace":
        with fl.lock(BIB):
            text = booklib.read(BIB)
            for k, b in entries(booklib.read(sys.argv[2])):
                old = next((b2 for k2, b2 in entries(text) if k2 == k), None)
                if old is None:
                    print(f"REFUSED {k}: no such key"); continue
                text = text.replace(old, b)
                print(f"replaced {k}")
            fl.write(BIB, text)
        return 0
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    new = entries(booklib.read(sys.argv[1]))
    bad = 0
    with fl.lock(BIB):
        text = booklib.read(BIB)
        have = entries(text)
        for k, b in new:
            why = [f for f in ("title", "year", "note") if not field(b, f)]
            if not (field(b, "doi") or field(b, "url")):
                why.append("doi or url")
            if why:
                print(f"REFUSED {k}: missing {', '.join(why)}"); bad = 1; continue
            twin = next(((k2, same(b, b2)) for k2, b2 in have if same(b, b2)), None)
            if twin:
                print(f"EXISTS  {k}: same {twin[1]} as @{twin[0]}; cite that key"); continue
            if any(k == k2 for k2, _ in have):
                print(f"REFUSED {k}: key in use for another work"); bad = 1; continue
            text = text.rstrip("\n") + "\n\n" + b + "\n"
            have.append((k, b))
            print(f"added   {k}")
        fl.write(BIB, text)
    return bad


if __name__ == "__main__":
    sys.exit(main())
