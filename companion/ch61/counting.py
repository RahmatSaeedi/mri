"""Strength of a test and number of tests: binomial counts of chapter 61.

    python companion/ch61/counting.py
"""
import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bookdata import write_csv, write_output  # noqa: E402


# [start: count]
def at_most(k, n, miss):
    """Chance of k or fewer misses in n independent tests."""
    return sum(math.comb(n, i) * miss**i * (1 - miss)**(n - i) for i in range(k + 1))


def needed(share, confidence, misses=0):
    """Smallest n for which `misses` misses still show a share of at least `share`."""
    n = misses + 1
    while at_most(misses, n, 1 - share) > 1 - confidence:
        n += 1
    return n
# [end: count]


def lower_bound(n, misses, confidence=0.95):
    """Smallest share that is not yet refuted by the count (one-sided, exact)."""
    lo, hi = 0.0, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if at_most(misses, n, 1 - mid) < 1 - confidence else (lo, mid)
    return lo


def extended(n, larger, miss):
    """Chance of acceptance if one miss in n is answered by going on to `larger` tests."""
    one = n * miss * (1 - miss)**(n - 1)
    return (1 - miss)**n + one * (1 - miss)**(larger - n)


def missed(blind, seen, n):
    """Chance that a present fault passes n repeats: a blind part, and a part that chance hides."""
    return blind + (1 - blind) * (1 - seen)**n


def main():
    lines = ["share at least 95 %, confidence 95 %:"]
    lines += [f"  {k} misses: n = {needed(.95, .95, k)}" for k in range(5)]
    lines += [f"0.95^58 = {.95**58:.4f}, 0.95^59 = {.95**59:.4f}",
              f"97 of 100: share at least {100 * lower_bound(100, 3):.1f} %; 100 of 100: {100 * lower_bound(100, 0):.1f} %; 98 of 100: {100 * lower_bound(100, 2):.1f} %",
              f"20 of 20: share at least {100 * lower_bound(20, 0):.1f} %; 3 misses of 124: {100 * lower_bound(124, 3):.1f} %",
              f"59 tests, after one miss 34 more: accepted at a share of 95 % with {100 * extended(59, 93, .05):.1f} %",
              "", "chance of acceptance        true share   95 %   97 %   98 %   99 %   99.5 %"]
    for k in (0, 1, 4):
        n = needed(.95, .95, k)
        lines.append(f"  {n:3d} tests, {k} allowed                  " + "  ".join(f"{100 * at_most(k, n, 1 - p):5.1f}" for p in (.95, .97, .98, .99, .995)))
    lines += ["", "a fault is present; chance that n repeats all pass (%)",
              "n                      1      2      3      5     10     30"]
    for blind, seen in ((0, .6), (.3, .6), (1, .6)):
        lines.append(f"blind {blind:.1f}, seen {seen:.1f}   " + "  ".join(f"{100 * missed(blind, seen, n):5.1f}" for n in (1, 2, 3, 5, 10, 30)))
    lines.append(f"two tests of different kind, each blind 0.3 and seen 0.6, once each: {100 * missed(.3, .6, 1)**2:.1f} %")
    lines.append(f"clean mornings for at most 1 in 10000: {math.ceil(math.log(.05) / math.log(1 - 1e-4))}, years of 250 days: {math.ceil(math.log(.05) / math.log(1 - 1e-4)) / 250:.0f}")
    write_output(__file__, "b_counting", lines)
    ps = [.90 + i * .001 for i in range(101)]
    write_csv("ch61-accept.csv", ("share", "none", "one", "four"),
              [(100 * p, *(100 * at_most(k, needed(.95, .95, k), 1 - p) for k in (0, 1, 4))) for p in ps])
    write_csv("ch61-repeat.csv", ("n", "free", "part", "blind"), [(n, *(100 * missed(b, .6, n) for b in (0, .3, 1))) for n in range(1, 11)])


if __name__ == "__main__":
    main()
