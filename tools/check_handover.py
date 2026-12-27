#!/usr/bin/env python3
"""Check the numbers that chapters hand to each other (companion/bookdata.py).

    python tools/check_handover.py

A quantity has one owner chapter. It is published by name with six fields (value,
unit, note, tag, source, retrieved) and read by name. If the owner renames a key the
reader breaks silently at the next run -- so this finds it now.

ERRORS (exit 1)
  * a name read with read("chNN", "key") or constant("key") that nobody publishes
  * a published value or constant with a field missing, or an unknown tag
"""
from __future__ import annotations

import glob
import json
import os
import re
import sys

import booklib

sys.path.insert(0, os.path.join(booklib.ROOT, "companion"))

READ = re.compile(r"""\bread\(\s*["'](ch\d\d)["']\s*,\s*["']([^"']+)["'](\s*\+)?""")
CONSTANT = re.compile(r"""\bconstant\(\s*["']([^"']+)["']""")


def main() -> int:
    booklib.utf8_console()
    try:
        import bookdata
    except ImportError:
        print("check_handover: no companion/bookdata.py; nothing to check")
        return 0
    errors, published = [], {}
    constants = bookdata.load_constants()
    for name, rec in constants.items():
        errors += [f"data/constants.yml: {name}: {p}" for p in bookdata.problems(rec)]
    for path in sorted(glob.glob(os.path.join(booklib.ROOT, "companion", "ch*", "expected", "handover.json"))):
        chapter = os.path.basename(os.path.dirname(os.path.dirname(path)))
        published[chapter] = json.loads(booklib.read(path))
        for name, rec in published[chapter].items():
            errors += [f"{booklib.rel(path)}: {name}: {p}" for p in bookdata.problems(rec)]
    reads = 0
    for path in sorted(glob.glob(os.path.join(booklib.ROOT, "companion", "**", "*.py"), recursive=True)):
        if os.path.basename(path) == "bookdata.py":
            continue
        for number, line in enumerate(booklib.read(path).splitlines(), 1):
            where = f"{booklib.rel(path)}:{number}"
            for chapter, key, joined in READ.findall(line):
                reads += 1
                names = published.get(chapter, {})
                # read("chNN", "start_" + x): some published name must begin with that start
                if key not in names and not (joined and any(n.startswith(key) for n in names)):
                    errors.append(f"{where}: {chapter} does not publish '{key}'")
            for key in CONSTANT.findall(line):
                reads += 1
                if key not in constants:
                    errors.append(f"{where}: data/constants.yml has no '{key}'")
    for line in errors:
        print("ERROR  " + line)
    print(f"\ncheck_handover: {len(constants)} constant(s), {sum(map(len, published.values()))} published "
          f"value(s) from {len(published)} chapter(s), {reads} read(s) by name: {len(errors)} error(s)")
    return 1 if errors else 0


if __name__ == "__main__":
    sys.exit(main())
