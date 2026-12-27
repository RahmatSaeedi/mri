"""Runs every program of chapter 42 and writes expected/. make_files.py (needs pypulseq) is run by hand before it."""
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import bench, compare, train  # noqa: E401,E402
from bookdata import publish  # noqa: E402

if __name__ == "__main__":
    records = train.main()
    compare.main()
    records.update(bench.main())
    publish("ch42", {k: {"value": v, "unit": u, "note": n, "tag": "computed", "source": "companion/ch42", "retrieved": "2026-12-24"}
                     for k, (v, u, n) in records.items()})
