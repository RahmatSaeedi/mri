"""Mark a chapter as finished: python tools/close_chapter.py NN

Writes `status: verified` at the end of the chapter's entry in outline/chapters.yml. Run it after accept.py is clean and every page was seen.
"""
import os
import re
import sys

import yaml

import booklib

PATH = os.path.join(booklib.ROOT, "outline", "chapters.yml")


def main() -> int:
    booklib.utf8_console()
    number = int(sys.argv[1])
    with open(PATH, encoding="utf-8", newline="") as fh:
        lines = fh.read().split("\n")
    end = "\r" if lines[0].endswith("\r") else ""
    start = next(i for i, s in enumerate(lines) if re.match(rf"\s*- n: {number}\s*$", s))
    stop = next((i for i in range(start + 1, len(lines)) if re.match(r"\s*- (n|id):|\S", lines[i])), len(lines))
    while not lines[stop - 1].strip():
        stop -= 1
    if any(re.match(r"\s*status:", s) for s in lines[start:stop]):
        print(f"chapter {number}: a status is already there")
        return 1
    lines.insert(stop, "        status: verified" + end)
    text = "\n".join(lines)
    yaml.safe_load(text)
    with open(PATH, "w", encoding="utf-8", newline="") as fh:
        fh.write(text)
    print(f"chapter {number}: verified")
    return 0


if __name__ == "__main__":
    sys.exit(main())
