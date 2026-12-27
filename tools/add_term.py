#!/usr/bin/env python3
"""Add glossary rows, one writer at a time, without two words for one concept.

    python tools/add_term.py NEW.csv        # columns en,fa,abbr,notes,first_chapter
    python tools/add_term.py --find WORD    # Persian or English

notes: a definition in one short Persian sentence; use «،», never an ASCII comma. A row whose
English name exists is not added: with the same Persian word an empty note or first_chapter is
filled in; with another Persian word it is REFUSED (use the glossary's word, or propose a change).
"""
import csv
import io
import os
import sys

import booklib
import filelock_simple as fl

CSV = os.path.join(booklib.ROOT, "glossary", "terms-fa-en.csv")
COLS = ["en", "fa", "abbr", "notes", "first_chapter"]


def rows(text):
    return list(csv.DictReader(io.StringIO(text.lstrip("\ufeff"))))


def main():
    booklib.utf8_console()
    if len(sys.argv) == 2 and sys.argv[1] in ("-h", "--help"):
        print(__doc__)
        return 0
    if len(sys.argv) == 3 and sys.argv[1] == "--find":
        for r in rows(booklib.read(CSV)):
            if sys.argv[2].lower() in (r["en"] + r["fa"] + (r["abbr"] or "")).lower():
                print(" | ".join(r[c] or "" for c in COLS))
        return 0
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    bad = 0
    with fl.lock(CSV):
        have = rows(booklib.read(CSV))
        for r in rows(booklib.read(sys.argv[1])):
            if None in r or any(r.get(c) is None for c in COLS):
                print(f"REFUSED {r.get('en')}: needs 5 columns, no ASCII comma in a field"); bad = 1; continue
            r = {c: r[c].strip() for c in COLS}
            old = next((h for h in have if h["en"].lower() == r["en"].lower()), None)
            twin = next((h for h in have if h["fa"] == r["fa"] and h is not old), None)
            if old and old["fa"] != r["fa"]:
                print(f"REFUSED {r['en']}: glossary says «{old['fa']}», you wrote «{r['fa']}»"); bad = 1
            elif old:
                for c in ("abbr", "notes", "first_chapter"):
                    old[c] = old[c] or r[c]
                print(f"exists  {r['en']} (first_chapter {old['first_chapter']})")
            else:
                if twin:
                    print(f"note    «{r['fa']}» is also {twin['en']}")
                have.append(r)
                print(f"added   {r['en']}")
        out = io.StringIO()
        w = csv.DictWriter(out, COLS, lineterminator="\n", extrasaction="ignore")
        w.writeheader()
        w.writerows(have)
        fl.write(CSV, out.getvalue())
    return bad


if __name__ == "__main__":
    sys.exit(main())
