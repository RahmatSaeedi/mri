"""Design studio of volume 8: does an orange lose 5 % of its volume in ten weeks?

    python companion/ch61/studio.py
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bookdata import read, write_output  # noqa: E402

DECLINE = 0.05
GRADIENT_LIMIT = read("ch58", "limit_gradient_change") / 100         # largest change, warm or cold
GRADIENT_READ = 0.002                                                # u of the outside resistor, chapter 58
READING = 0.5 / 160                                                  # scatter of a length reading, chapter 60
EDGE = 0.006                                                         # assumed scatter of one volume by its edge
# hours, assumed, once: gradient by resistor, length on three axes, repeats of the orange, six fruits and water, known loss, whole sheet
HOURS = {"gradient": 1.0, "length": 0.7, "repeat": 0.3, "water": 3.0, "loss": 1.0, "sheet": 3.0}
CHOSEN = ("length", "repeat", "water", "loss")
CHANCE = 0.90                                                        # demand: a true decline of 5 % is reported at least this often
BUDGET = 6.0


# [start: volume]
def scan_u(plan, limit=GRADIENT_LIMIT):
    """Relative standard uncertainty of one volume."""
    if plan == "bottle":                                             # orange / bottle: the scale divides out
        return math.hypot(EDGE, EDGE)
    scale = limit / math.sqrt(3)                                     # evenly spread between the limits
    return math.hypot(3 * math.hypot(scale, READING), EDGE)          # all three axes with one common error


def difference_u(plan, limit=GRADIENT_LIMIT):
    """The same for the change between two weeks."""
    return math.sqrt(2) * scan_u(plan, limit)
# [end: volume]


def seen(u, decline=DECLINE):
    """Chance that a true decline passes the rule 'reported from two standard uncertainties on'."""
    return 0.5 * (1 + math.erf((decline / u - 2) / math.sqrt(2)))


def needed_u(chance=CHANCE, decline=DECLINE):
    """Largest uncertainty of the change that still meets the demand (by halving)."""
    lo, hi = 1e-4, decline
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if seen(mid, decline) >= chance else (lo, mid)
    return lo


def accepted(true, n, limit, runs=200000):
    """Share of comparisons of n fruits whose scatter stays within the limit."""
    import numpy as np
    return float((np.random.default_rng(61).normal(0, true, (runs, n)).std(axis=1, ddof=1) <= limit).mean())


def main():
    lines = [f"one volume, machine alone: {100 * scan_u('alone'):.2f} %; with bottle: {100 * scan_u('bottle'):.2f} %"]
    for name, plan, lim in (("machine alone, limit 1 %", "alone", .01), ("machine alone, limit 0.5 %", "alone", .005), ("machine alone, limit 0", "alone", 0.0), ("bottle", "bottle", .01)):
        u = difference_u(plan, lim)
        lines.append(f"  {name:28s} change: u {100 * u:.2f} %, reported from {200 * u:.1f} % on, decline of 5 % seen with {100 * seen(u):.0f} %")
    lines += [f"accepted reading for a limit of 0.5 %: {100 * (.005 - 2 * GRADIENT_READ):.1f} %",
              f"bottle lost 2 % water: true decline 5 % is read as {100 * (1 - .95 / .98):.1f} %; seen with {100 * seen(difference_u('bottle'), 1 - .95 / .98):.0f} %",
              f"u of the change 2.5 %: decline of 5 % seen with {100 * seen(.025):.0f} %",
              f"seen with at least 90 %: u of the change at most {100 * needed_u():.2f} %, of one volume {100 * needed_u() / math.sqrt(2):.2f} %, edge scatter {100 * needed_u() / 2:.2f} %",
              f"without the scatter of the scale reading: {100 * math.sqrt(2) * math.hypot(3 * .01 / math.sqrt(3), EDGE):.1f} %",
              f"hours: chosen {sum(HOURS[k] for k in CHOSEN):.1f}, all {sum(HOURS.values()):.1f}, budget {BUDGET}",
              f"six fruits, limit 1.1 %: true scatter 0.85 % accepted with {100 * accepted(.0085, 6, .011):.0f} %, 1.5 % with {100 * accepted(.015, 6, .011):.0f} %",
              f"exercise: edge 1.0 %, two images: u of the change {200 * .01 / math.sqrt(2):.2f} %, seen {100 * seen(2 * .01 / math.sqrt(2)):.0f} %"]
    for e in (.004, .006, .010, .015):
        u = 2 * e
        lines.append(f"  edge scatter {100 * e:.1f} %: change u {100 * u:.1f} %, seen {100 * seen(u):.0f} %")
    write_output(__file__, "d_studio", lines)


if __name__ == "__main__":
    main()
