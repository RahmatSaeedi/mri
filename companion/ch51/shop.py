"""Workshop arithmetic of chapter 51: chains, fits, corners, printing, measuring, acceptance.

    python shop.py              outputs and CSV files (a few seconds); lengths in millimetres
"""
import itertools
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bookdata import read, write_csv, write_output  # noqa: E402


# [start: chain]
def chain(sensitivity, common, spread, limit):
    """Error of a sum: common part, one standard deviation of the random part, and the worst case."""
    s = np.asarray(sensitivity, float)
    return s.sum() * common, math.sqrt((s**2).sum()) * spread, np.abs(s).sum() * limit
# [end: chain]


def coins(step=0.1, parts=3):
    """All combinations of parts that are each +step or -step."""
    return sorted(round(sum(c), 6) for c in itertools.product((-step, step), repeat=parts))


# [start: montecarlo]
def simulated_length(n, common, spread, sets=100_000, seed=1):
    rng = np.random.default_rng(seed)
    t = common + rng.normal(0, spread, (sets, n))
    return t.sum(axis=1)
# [end: montecarlo]


def zone(half):
    """Square +-half against the circle through its corners: diameter, ratio of the areas."""
    d = 2 * math.sqrt(2) * half
    return d, math.pi * d**2 / 4 / (2 * half)**2


def corner_offset(radius):
    """Distance from both walls at which a sharp 90 degree corner stops on a rounded inner corner."""
    return radius * (1 - 1 / math.sqrt(2))


# [start: printer]
def printer(outside, pocket):
    """Two outside lengths of the test part and one pocket as ((drawing, measured), ...).

    Outside: measured = k L + c. Pocket: measured = k L - c. Returns k, c and the predicted pocket."""
    (l1, m1), (l2, m2) = outside
    k = (m1 - m2) / (l1 - l2)
    c = m1 - k * l1
    return k, c, k * pocket[0] - c


def file_size(wanted, k, c, inside=False):
    return (wanted + c) / k if inside else (wanted - c) / k
# [end: printer]


def printed_height(first, layer, wanted):
    """The two heights nearest to the wanted one that whole layers can give."""
    n = math.floor((wanted - first) / layer + 1e-9)
    return tuple(first + m * layer for m in ((n,) if abs(first + n * layer - wanted) < 1e-9 else (n, n + 1)))


def aluminium_expansion(kelvin=293.0):
    """1/K, slope of the NIST polynomial for the length change of 6061-T6 (18 to 300 K)."""
    b, c, d = -3.0389e-1, 8.7696e-3, -9.9821e-6
    return (b + 2 * c * kelvin + 3 * d * kelvin**2) * 1e-5


# [start: judge]
def judged_wrong(ratio, spread=0.5, n=4001):
    """Limits +-1, parts normal with this standard deviation, instrument error uniform within +-ratio.

    Shares of all parts: good parts rejected, bad parts accepted, bad parts made."""
    x = np.linspace(-4, 4, n)
    p = np.exp(-x**2 / 2 / spread**2)
    p /= p.sum()
    accept = np.clip((np.minimum(1, x + ratio) - np.maximum(-1, x - ratio)) / (2 * ratio), 0, 1)
    good = np.abs(x) <= 1
    return (p * good * (1 - accept)).sum(), (p * ~good * accept).sum(), (p * ~good).sum()
# [end: judge]


def beyond(z):
    return 0.5 * math.erfc(z / math.sqrt(2))


def capability(limit, common, spread):
    cp, cpk = limit / (3 * spread), (limit - abs(common)) / (3 * spread)
    return cp, cpk, 1e6 * (beyond((limit - common) / spread) + beyond((limit + common) / spread))


# [start: rough]
def rough_copper(rq, depth):
    """Hammerstad: resistance of rough copper over that of smooth copper."""
    return 1 + 2 / math.pi * math.atan(1.4 * (rq / depth)**2)
# [end: rough]


def main():
    # three holders, each +-0.1 mm
    c = np.array(coins())
    lines = ["three holders, each 0.1 mm too thick or too thin: sum of the errors (mm)"]
    lines += [f"  {v:+.1f}: {np.sum(c == v)} of {len(c)}" for v in sorted(set(c))]
    lines += [f"root of the mean square {math.sqrt((c**2).mean()):.4f} mm = 0.1 x sqrt(3) = {0.1 * math.sqrt(3):.4f}", "",
              "25 holders in a stack       common part   random part (one sigma)   worst case"]
    for name, common, spread in (("set A", 0.0, 0.10), ("set B", 0.098, 0.020)):
        a, b, w = chain(np.ones(25), common, spread, 0.25)
        lines.append(f"  {name}: {a:18.2f} {b:18.2f} {w:22.2f}")
    v = simulated_length(25, 0.0, 0.10)
    u = simulated_length(25, 0.098, 0.020)
    lines += [f"simulated, 100000 stacks: A {v.mean():.2f} +- {v.std():.2f}, B {u.mean():.2f} +- {u.std():.2f} mm",
              f"beyond +-1 mm: A {100 * np.mean(abs(v) > 1):.1f} %, B {100 * np.mean(abs(u) > 1):.0f} %",
              f"worst case +-0.25 mm in 25 holders: {25 * 0.25:.2f} mm"]
    write_output(__file__, "s_chain", lines)
    write_csv("ch51-coins.csv", ("s", "n"), [(q, np.sum(c == q)) for q in sorted(set(c))])

    d, ratio = zone(0.1)
    write_output(__file__, "s_zone", [
        f"square +-0.10 mm: corner {math.hypot(0.1, 0.1):.3f} mm from the wanted place",
        f"circle through the corners: diameter {d:.3f} mm, area {ratio:.3f} times the square",
        f"stack to ring 12 from the middle: 12 errors of 0.10 mm in a chain {0.1 * math.sqrt(12):.2f} mm, from one face 0.10 mm",
        "rod hole 10.20 to 10.40 mm, position 0.10 mm at the smallest hole: gauge pin "
        f"{10.20 - 0.10:.2f} mm; hole 10.40 may be off by {0.10 + 0.20:.2f} mm (diameter of the zone)"])

    small, big = 12.10 - 12.05, 12.17 - 11.95
    write_output(__file__, "s_fit", [
        "cube 12.00 +- 0.05 mm, pocket 12.10 + 0.07/0 mm",
        f"clearance {small:.2f} to {big:.2f} mm; a loose cube turns up to {math.degrees(big / 12):.2f} degree",
        f"cube pressed to two walls: centre moves by {0.05 / 2:.3f} mm for a side error of 0.05 mm",
        f"residual 0.02 mm across the side: {math.degrees(0.02 / 12):.2f} degree",
        f"H10 pocket without the 0.10 mm: clearance {12.00 - 12.05:.2f} to {12.07 - 11.95:.2f} mm",
        *(f"cutter radius {r:.1f} mm: the corner of the cube stops {corner_offset(r):.2f} mm from both walls" for r in (0.5, 1.0, 1.5, 3.0))])

    k, c0, pocket = printer(((200.0, 199.35), (20.0, 20.01)), (12.20, 12.06))
    lines = [f"k = {k:.5f}, c = {c0:+.4f} mm; pocket 12.20 predicted {pocket:.3f}, measured 12.06",
             f"file for an outside length of 200.00: {file_size(200.0, k, c0):.2f}; of 20.00: {file_size(20.0, k, c0):.2f}",
             f"file for a pocket of 12.12: {file_size(12.12, k, c0, True):.2f}",
             f"one factor from the pocket alone: {12.20 / 12.06:.4f}, 200 mm becomes {200 * 12.20 / 12.06 * k + c0:.2f} mm",
             f"readings wrong by 0.03 and 0.02 mm: k wrong by {math.hypot(0.03, 0.02) / 180:.5f}, 200 mm by {200 * math.hypot(0.03, 0.02) / 180:.2f} mm"]
    for first, layer in ((0.30, 0.20), (0.20, 0.20), (0.30, 0.30), (0.20, 0.15)):
        h = printed_height(first, layer, 22.0)
        lines.append(f"first layer {first:.2f}, others {layer:.2f} mm: " + " or ".join(f"{v:.2f}" for v in h) + " mm")
    write_output(__file__, "s_printer", lines)
    x = np.linspace(0, 200, 41)
    write_csv("ch51-printer.csv", ("l", "out", "in"), [(v, (k - 1) * v + c0, (k - 1) * v - c0) for v in x])

    lines = ["limits +-T, standard deviation of the parts T/2 (bad parts made: "
             f"{100 * judged_wrong(0.1)[2]:.1f} %)", "instrument error / T    good parts rejected (%)   bad parts accepted (%)"]
    rows = []
    for r in (0.02, *np.arange(1, 41) / 40):
        a, b, _ = judged_wrong(r)
        rows.append((r, 100 * a, 100 * b))
        if round(r, 3) in (0.02, 0.1, 0.2, 0.25, 0.4, 0.5, 1.0):
            lines.append(f"{r:12.2f} {100 * a:24.1f} {100 * b:24.1f}")
    alpha = aluminium_expansion()
    lines += ["", f"aluminium 6061: {alpha * 1e6:.1f}e-6 per K; ring of 300 mm, 10 K: {300 * alpha * 10:.3f} mm"]
    write_output(__file__, "s_measure", lines)
    write_csv("ch51-judge.csv", ("r", "reject", "accept"), rows)

    lines = ["set      Cp    Cpk   outside +-0.25 mm (per million)"]
    for name, common, spread in (("A", 0.0, 0.10), ("B", 0.098, 0.020), ("B with spread 0.05", 0.098, 0.05), ("centred, 3 sigma = T", 0.0, 0.25 / 3)):
        a, b, o = capability(0.25, common, spread)
        lines.append(f"{name:22s} {a:5.2f} {b:6.2f} {o:12.0f}")
    write_output(__file__, "s_capability", lines)

    deep, thin = 1e6 * read("ch08", "copper_skin_depth_bench"), 1e6 * read("ch08", "copper_skin_depth_clinical")
    lines = [f"skin depth: bench {deep:.1f} um, 3 T {thin:.2f} um", "Rq (um)    bench (%)    3 T (%)"]
    lines += [f"{r:6.1f} {100 * (rough_copper(r, deep) - 1):11.2f} {100 * (rough_copper(r, thin) - 1):11.1f}" for r in (0.4, 1, 2, 5, 10)]
    write_output(__file__, "s_rough", lines)

    share, b0 = 1e-6, read("ch26", "bench_magnet_field_centre")
    g = 0.010
    lines = [f"readout gradient {1e3 * g:.0f} mT/m: " + ", ".join(
        f"{p} ppm = {p * share * b0 * 1e6:.1f} uT = {p * share * 2.1289e6:.0f} Hz = {1e3 * p * share * b0 / g:.1f} mm" for p in (570, 1690))]
    write_output(__file__, "s_image", lines)

    # examples and exercises
    s = [0.10, 0.15, 0.05, 0.20]
    lines = [f"chain of four, limits {s}: worst {sum(s):.2f}, r.s.s. {math.sqrt(sum(q * q for q in s)):.3f} mm; without the largest "
             f"halved {math.sqrt(sum(q * q for q in (0.10, 0.15, 0.05, 0.10))):.3f}, smallest halved {math.sqrt(sum(q * q for q in (0.10, 0.15, 0.025, 0.20))):.3f}",
             f"lever: errors 0.1 and 0.1 mm at bearings 100 mm apart, point 300 mm further: {math.hypot(4 * 0.1, 3 * 0.1):.2f} mm random, "
             f"{4 * 0.1 - 3 * 0.1:.2f} mm common, {4 * 0.1 + 3 * 0.1:.2f} mm opposite",
             f"aluminium plate 400 mm, 15 K: {400 * alpha * 15:.3f} mm",
             f"cutter diameter 4 mm: corner offset {corner_offset(2):.2f} mm"]
    k2, c2, p2 = printer(((150.0, 149.70), (30.0, 30.06)), (20.00, 0))
    lines.append(f"printer 2: k {k2:.4f}, c {c2:+.3f}; pocket 20.00 becomes {p2:.2f}; file {file_size(20.0, k2, c2, True):.2f}; outside 100: file {file_size(100, k2, c2):.2f}")
    m = (0.5 - 2 * 0.02 * 5) / 25
    lines += [f"example 1: 25 holders within 0.5 mm, spread 0.02 (two sigma): common part at most {m:.3f} mm; "
              f"mean of ten holders uncertain by {2 * 0.02 / math.sqrt(10):.4f} mm (two sigma), of twelve {2 * 0.02 / math.sqrt(12):.4f}; "
              f"all 25 in three columns of at most 9 (longest {9 * 22} mm), 0.03 mm each: {3 * 0.03:.2f} mm, {3 * 0.03 / 25:.4f} mm per holder",
              f"height 22.10 with the factor of the plane: {k * 22.1:.2f} mm; bent holder 22.00 thick, 0.3 out of flat: envelope {22.0 + 0.3:.2f} mm",
              f"example 2: groove 2.40 in the file {file_size(2.40, k, c0, True):.2f}; diameter 230 in the file {file_size(230, k, c0):.2f}; "
              f"without it {230 * k + c0:.2f}, gradient per ampere {100 * ((230 / (230 * k + c0))**2 - 1):+.2f} %",
              "example 3: 3126 cubes, caliper " + "{:.0f} good ones rejected, {:.0f} bad ones accepted; micrometer {:.0f} and {:.0f}".format(
                  *(3126 * v for r in (0.4, 0.02) for v in judged_wrong(r)[:2]))]
    share = 2 * 1.35 * 0.012**3 / (4 * math.pi * 0.2**3)
    lines.append(f"exercise 1: cube at 200 mm: {share * 1e6:.1f} uT, 0.1 mm: {share * 0.3 / 200 * 1e6:.2f} uT, {share * 0.3 / 200 / b0 * 1e6:.1f} ppm")
    lines.append("exercise 2: four holders: " + ", ".join(f"{v:+.1f}: {coins(0.1, 4).count(v)}" for v in sorted(set(coins(0.1, 4)))))
    write_output(__file__, "s_exercises", lines)


if __name__ == "__main__":
    main()
