"""Agreement of two ways to find the volume of a fruit: differences against means.

    python companion/ch61/agreement.py

The eight pairs are assumed for teaching.
"""
import math
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bookdata import write_csv, write_output  # noqa: E402

WATER = np.array([82, 110, 135, 160, 188, 215, 240, 270.0])         # mL, displaced water
IMAGE = WATER + np.array([11, 7, 13, 8, 6, 14, 9, 12.0])            # mL, from the image
ALLOWED = 8.0                                                       # mL, written before the comparison
T95 = {7: 2.365, 15: 2.131, 19: 2.093, 23: 2.069, 29: 2.045, 39: 2.023}   # Student t, two-sided 95 %


# [start: limits]
def limits(a, b):
    """Mean difference, scatter of the differences and the two limits of agreement."""
    d = b - a
    s = d.std(ddof=1)
    return d.mean(), s, d.mean() - 1.96 * s, d.mean() + 1.96 * s
# [end: limits]


def correlation(a, b):
    return float(np.corrcoef(a, b)[0, 1])


def relative_scatter(a, b):
    return float((2 * (b - a) / (a + b)).std(ddof=1))


def limit_doubt(s, n):
    """Half width of the 95 % interval of one limit of agreement (Bland and Altman 1986: standard error sqrt(3 s^2 / n))."""
    return T95[n - 1] * s * math.sqrt(3 / n)


def main():
    m, s, lo, hi = limits(WATER, IMAGE)
    close = 180 + (WATER - 82) / (270 - 82) * 16                     # the same differences, fruits of nearly one size
    lines = ["water " + " ".join(f"{v:.0f}" for v in WATER), "image " + " ".join(f"{v:.0f}" for v in IMAGE),
             f"r = {correlation(WATER, IMAGE):.4f}; mean difference {m:.1f} mL; s {s:.2f} mL; limits {lo:.1f} to {hi:.1f} mL; allowed {ALLOWED:.0f} mL",
             f"image taken twice as large: r = {correlation(WATER, 2 * IMAGE):.4f}",
             f"same differences, true volumes from {close.min():.0f} to {close.max():.0f} mL: r = {correlation(close, close + IMAGE - WATER):.2f}",
             f"relative differences (over the mean of both): s {100 * relative_scatter(WATER, IMAGE):.1f} %",
             f"mean difference taken away: {-1.96 * s:.1f} to {1.96 * s:.1f} mL"]
    for n in (8, 16, 20, 24, 30, 40):
        lines.append(f"  n = {n}: doubt of a limit {limit_doubt(s, n):.1f} mL, limit with doubt {1.96 * s + limit_doubt(s, n):.1f} mL")
    write_output(__file__, "c_agreement", lines)
    write_csv("ch61-agreement.csv", ("water", "image", "mean", "diff"), list(zip(WATER, IMAGE, (WATER + IMAGE) / 2, IMAGE - WATER)))


if __name__ == "__main__":
    main()
