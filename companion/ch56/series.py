"""Ten bench magnets on paper: who carries the fault, and what do small numbers of parts really say?

    python companion/ch56/series.py            all numbers of chapter 56
    python companion/ch56/series.py --zero 12  12 parts without a fault

The deliveries A, B, C of the program are called alef, jim, dal in the book.
No magnet of this file exists. Deliveries, dates and strengths are invented; fields come from chapter 26.
"""
import argparse
import math
import os
import sys
from collections import defaultdict

for _n in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_n, "1")
import numpy as np  # noqa: E402
from scipy import stats  # noqa: E402
from scipy.optimize import brentq  # noqa: E402

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bookdata import publish, read, write_csv, write_output  # noqa: E402

DAY = "2026-12-24"
MACHINES, RINGS = 10, 25


# [start: records]
def ring_records():
    """One line for every ring glued in the workshop: (ring, cubes, glue, machine, place in the machine)."""
    lines = []
    for ring in range(1, MACHINES * RINGS + 1):
        cubes = "A" if ring <= 80 else "B" if ring <= 160 else "C"
        glue = "G1" if ring <= 140 else "G2"
        machine, place = divmod(ring - 1, RINGS)
        lines.append((ring, cubes, glue, machine + 1, place + 1))
    return lines


def built(records, repairs):
    """What stands in each place today: a repair takes the old ring out and puts a new one in."""
    now = {(m, p): (ring, cubes, glue) for ring, cubes, glue, m, p in records}
    for m, p, ring, cubes, glue in repairs:
        now[m, p] = (ring, cubes, glue)
    return now


def where(now, cubes=None, glue=None):
    """Machine -> number of rings that match."""
    found = defaultdict(int)
    for (m, _), (_, c, g) in now.items():
        if (cubes is None or c == cubes) and (glue is None or g == glue):
            found[m] += 1
    return dict(sorted(found.items()))


REPAIRS = [(3, 9, 251, "C", "G2")]       # ring 9 of machine 3, broken in transport, replaced in month 8
# [end: records]


# [start: zero]
def upper(k, n, confidence=.95):
    """Largest fault share that still gives k or fewer faults in n parts with probability 1 - confidence."""
    return 1.0 if k >= n else float(stats.beta.ppf(confidence, k + 1, n - k))


def interval(k, n, confidence=.95):
    """Exact two-sided interval (Clopper and Pearson)."""
    a = (1 - confidence) / 2
    return (0.0 if k == 0 else float(stats.beta.ppf(a, k, n - k + 1)), upper(k, n, 1 - a))


def needed(share, confidence=.95):
    """Parts without a fault that show, with this confidence, a fault share below `share`."""
    return math.ceil(math.log(1 - confidence) / math.log(1 - share))


def accepted(share, n, c):
    """Chance that a delivery passes: at most c faults among n parts drawn at random."""
    return float(stats.binom.cdf(c, n, share))


def needed_of(lot, faults, confidence=.95):
    """Parts to draw from a small lot so that at least one of its faults is met."""
    return next(n for n in range(1, lot + 1) if stats.hypergeom.pmf(0, lot, faults, n) <= 1 - confidence + 1e-12)
# [end: zero]


# [start: capability]
def one_sided(mean, s, limit):
    """Distance of the mean from the limit in units of 3 s."""
    return abs(mean - limit) / (3 * s)


def lower_bound(c, n, confidence=.95):
    """Exact lower bound of a one-sided capability index (noncentral t), normal distribution."""
    t = 3 * c * math.sqrt(n)
    return brentq(lambda x: stats.nct.sf(t, n - 1, 3 * x * math.sqrt(n)) - (1 - confidence), 1e-6, c) if c > 0 else 0.0


def approximate_bound(c, n):
    """The usual approximation (Bissell), 95 %."""
    return c - 1.645 * math.sqrt(1 / (9 * n) + c * c / (2 * (n - 1)))
# [end: capability]


def one_cube():
    """Change of the field on the 20 cm sphere when one cube of ring 14 turns until it touches (ppm)."""
    from ch26 import magnet as m26
    g = m26.Magnet()
    g.responses()
    b0 = g.f0.mean()
    mine = np.flatnonzero(np.unique(g.ring, return_inverse=True)[1] == 13)
    change = g.by_angle[:, mine] * math.radians(ANGLE_FREE) / b0 * 1e6
    change = change - change.mean(axis=0)
    phi = np.arctan2(g.c[mine, 1], g.c[mine, 2]) % (2 * math.pi)          # from the main field, as in chapter 26
    radius = np.hypot(g.c[mine, 1], g.c[mine, 2])
    inner = [i for i in np.argsort(phi) if 0 < phi[i] < math.pi / 2 and radius[i] < radius.min() + .006]
    turn = np.sign(g.torque()[mine])
    several = {n: np.abs(change[:, inner[:n]] @ turn[inner[:n]]) for n in LOOSE if n <= len(inner)}
    row = [i for i in np.argsort(phi) if radius[i] < radius.min() + .006]
    six = [np.abs(change[:, w] @ turn[w]).max() for w in ([row[(k + j) % len(row)] for j in range(6)] for k in range(len(row)))]
    pattern = np.sqrt((change**2).mean(axis=0) * 200) / (20 * math.sqrt(2))     # fit of one known pattern to 200 points
    exact = lambda i: abs(m26.force_torque(g.c[i], g.b[i], m26.SIDE, m26.BR, (np.delete(g.c, i, 0), np.delete(g.b, i), m26.BR), 5)[1][0])  # noqa: E731
    middle = np.flatnonzero(np.unique(g.ring, return_inverse=True)[1] == 12)
    rough = np.abs(g.torque())                                     # dipoles: only to find the cubes worth an exact sum
    worst = lambda cubes: max(exact(i) for i in cubes[np.argsort(rough[cubes])[-8:]])  # noqa: E731
    torques = worst(middle), worst(mine), worst(mine[np.array(row)])
    return dict(big=np.abs(change).max(axis=0), n=len(mine), several=several, inner=len(inner), six=six, pattern=pattern,
                torque=torques)


LOOSE = (1, 2, 4, 6, 8, 10)              # neighbouring cubes of the inner row in one quadrant
ANGLE_FREE = 0.95                         # degrees, loose cube in its pocket (chapter 26)
NEED = 4.0                                # MPa, smallest strength of a joint after ageing: choice of the team, a little over four times the load


def experiment():
    """Invented strengths (MPa) of 6 joints for each pair of cube and glue; fresh and after warm, wet weeks."""
    rng = np.random.default_rng(5)
    mean = {("B", "G1"): (10.4, 8.9), ("B", "G2"): (10.6, 8.7), ("C", "G1"): (10.5, 1.4), ("C", "G2"): (10.3, 1.5)}
    fresh = {k: np.round(rng.normal(a, .8, 6), 1) for k, (a, b) in mean.items()}
    aged = {k: np.round(np.clip(rng.normal(b, .7 if k[0] == "B" else .5, 6), .1, None), 1) for k, (a, b) in mean.items()}
    return fresh, aged


def effects(x):
    """Main effects of cubes and glue and their interaction, each with a 95 % half width (pooled s)."""
    m = {k: v.mean() for k, v in x.items()}
    n = 6
    s = math.sqrt(np.mean([v.var(ddof=1) for v in x.values()]))
    half = stats.t.ppf(.975, 4 * (n - 1)) * s / math.sqrt(n)
    a, b, c, d = m["B", "G1"], m["B", "G2"], m["C", "G1"], m["C", "G2"]
    return (c + d - a - b) / 2, (b + d - a - c) / 2, (d - c) - (b - a), half, 2 * half


def witnesses():
    """Invented strengths of the joints that every session of five rings left in a drawer; pulled after the find."""
    rng = np.random.default_rng(7)
    b = np.round(rng.normal(8.8, .8, 16), 1)
    c = np.round(np.clip(rng.normal(2.2, 1.0, 19), .1, None), 1)
    return b, c


# [start: studio]
def harmonics_in(band, f, spread):
    """Which harmonics of a converter (kHz, relative spread) can fall into the band?"""
    return [n for n in range(1, 40) if n * f * (1 + spread) >= band[0] and n * f * (1 - spread) <= band[1]]
# [end: studio]


def rec(value, unit, note, tag="computed"):
    return dict(value=value, unit=unit, note=note, tag=tag, source="companion/ch56/series.py", retrieved=DAY)


def main():
    save = lambda n, lines: write_output(__file__, n, lines)  # noqa: E731
    records = ring_records()
    now, drawing = built(records, REPAIRS), built(records, [])

    c14 = one_cube()
    big, n14, several, inner = (c14[k] for k in ("big", "n", "several", "inner"))
    edge = [6 * m / .012**3 / 1e6 for m in c14["torque"]]
    stress = read("ch26", "bench_magnet_cube_force") / 144
    save("a_hidden", [f"ring 14: {n14} cubes; one cube turned {ANGLE_FREE} degrees, largest change on the sphere (ppm):",
                      f"  smallest {big.min():.0f}, median {np.median(big):.0f}, largest {big.max():.0f}",
                      f"  share of cubes above 140 ppm: {np.mean(big > 140):.2f}",
                      f"  neighbours of the inner row that turn together ({inner} in one quadrant): "
                      + ", ".join(f"{k}: {v.max():.0f}" for k, v in several.items()),
                      f"noise of the difference of two readings: {20*math.sqrt(2):.0f} ppm, five times: {100*math.sqrt(2):.0f}",
                      f"any six neighbours of the inner row: {min(c14['six']):.0f} to {max(c14['six']):.0f} ppm, median {np.median(c14['six']):.0f}",
                      f"fit of the pattern of one cube to 200 points: {c14['pattern'].min():.1f} to {c14['pattern'].max():.1f} times the noise, median {np.median(c14['pattern']):.1f}",
                      f"stress from the largest force, 12.6 N on 144 mm2: {stress:.3f} MPa",
                      "torque on one cube (N m), middle ring / ring 14 / its inner row: " + " / ".join(f"{m:.2f}" for m in c14["torque"]),
                      "edge stress 6 M / a^3 (MPa): " + " / ".join(f"{e:.2f}" for e in edge),
                      f"fresh joint 10.4 MPa: {10.4/edge[0]:.0f} times; demand {NEED} MPa: {NEED/edge[0]:.1f} times"])

    lines = [f"cubes {c}, glue {g}: rings per machine {where(now, c, g)}, sum {sum(where(now, c, g).values())}"
             for c, g in (("A", "G1"), ("B", "G1"), ("B", "G2"), ("C", "G2"))]
    lines += [f"all with G2: {where(now, glue='G2')}, sum {sum(where(now, glue='G2').values())}",
              f"all with C: {where(now, 'C')}, sum {sum(where(now, 'C').values())} of {len(now)}",
              f"with C, without the repair book: {where(drawing, 'C')}, sum {sum(where(drawing, 'C').values())}",
              f"first ring with C in the plan: {min(r for r, c, *_ in records if c == 'C')}"]
    save("b_chain", lines)
    write_csv("ch56-rings.csv", ("machine", "place", "kind"),
              [(m, p, dict(A=0, B=1, C=3)[c] + (c == "B" and g == "G2")) for (m, p), (_, c, g) in sorted(now.items())])

    save("e_zero", [f"no fault in {n:4d}: share up to {100*upper(0, n):.1f} %" for n in (3, 4, 10, 16, 30, 59, 100, 299)]
         + [f"below {100*p:g} %: {needed(p)} parts" for p in (.1, .05, .01, .001)]
         + [f"plan n={n}, c={c}: passes with 1/2/5/10 % faults: " + " ".join(f"{100*accepted(p, n, c):.0f}" for p in (.01, .02, .05, .1))
            for n, c in ((20, 0), (50, 0), (50, 1), (125, 2), (299, 0))]
         + [f"lot of {N}, {d} faults: draw {needed_of(N, d)}" for N, d in ((100, 1), (100, 5), (20, 1), (10, 1), (1000, 10))])
    grid = np.linspace(0, .12, 61)
    write_csv("ch56-oc.csv", ("p", "a", "b", "c"),
              [(100*p, *(100*accepted(p, n, c) for n, c in ((20, 0), (50, 1), (299, 0)))) for p in grid])

    mean, s, n = .02, .055, 10
    c = one_sided(mean, s, .25)
    lines = [f"10 holders: mean {mean:+.2f}, s {s} mm, limit 0.25: Cpk {c:.2f}, lower bound {lower_bound(c, n):.2f} (approx. {approximate_bound(c, n):.2f})"]
    lines += [f"same estimate from {k:3d} parts: at least {lower_bound(c, k):.2f}; estimate needed for 1.00: "
              f"{brentq(lambda x: lower_bound(x, k) - 1, 1, 9):.2f}, for 1.33: {brentq(lambda x: lower_bound(x, k) - 1.33, 1, 12):.2f}"
              for k in (5, 10, 25, 50, 100)]
    out = lambda q: 1e6 * stats.norm.sf(3 * q)  # noqa: E731
    lines += [f"beyond the nearer limit, normal distribution: index {q}: {out(q):.1f} per million" for q in (.8, round(lower_bound(c, n), 2), 1.0, 1.33, round(c, 2))]
    lines += [f"stack of 25: {25*(22+mean):.2f} mm; 95 % upper limit from the mean of ten: {25*(22+mean+stats.t.ppf(.95, 9)*s/math.sqrt(10)):.2f} mm"]
    save("f_capability", lines)
    write_csv("ch56-capability.csv", ("n", "low"), [(k, lower_bound(c, k)) for k in (*range(4, 30), *range(30, 101, 5))])

    fresh, aged = experiment()
    lines = [f"{a}+{b}: fresh {x.mean():.1f} ({x.std(ddof=1):.1f}); aged {aged[a, b].mean():.1f} ({aged[a, b].std(ddof=1):.1f})  "
             + " ".join(f"{v:.1f}" for v in aged[a, b]) for (a, b), x in fresh.items()]
    for name, x in (("fresh", fresh), ("aged", aged)):
        e = effects(x)
        lines.append(f"{name}: cubes {e[0]:+.1f} +- {e[3]:.1f}, glue {e[1]:+.1f} +- {e[3]:.1f}, interaction {e[2]:+.1f} +- {e[4]:.1f} MPa")
    save("g_cause", lines)
    write_csv("ch56-cause.csv", ("x", "fresh", "aged"),
              [(i + (j - 2.5) * .07, f, a) for i, k in enumerate(fresh) for j, (f, a) in enumerate(zip(fresh[k], aged[k]))])

    b, cw = witnesses()
    bad = int((cw < NEED).sum())
    cb, cb4 = one_sided(b.mean(), b.std(ddof=1), NEED), one_sided(b[-4:].mean(), b[-4:].std(ddof=1), NEED)
    save("i_answer", [f"witness joints of B: {len(b)}, below {NEED} MPa: {(b < NEED).sum()}; mean {b.mean():.1f}, s {b.std(ddof=1):.2f}, smallest {b.min()}",
                      f"  count alone: share up to {100*upper(0, len(b)):.0f} %",
                      f"  strengths: index {cb:.2f}, at least {lower_bound(cb, len(b)):.2f}",
                      f"  the last four (B with G2): {b[-4:]}, index {cb4:.2f}, at least {lower_bound(cb4, 4):.2f}; count alone {100*upper(0, 4):.0f} %",
                      f"witness joints of C: {len(cw)}, below: {bad}; mean {cw.mean():.1f}, largest {cw.max()}",
                      *(f"  magnet {m}: {', '.join(f'{x:.1f}' for x in v)}" for m, v in ((7, cw[:3]), (8, cw[3:8]), (9, cw[8:13]), (10, cw[13:18]), (3, cw[18:]))),
                      f"rings replaced: {sum(where(now, 'C').values())} of 250, machines {list(where(now, 'C'))}"])

    f0 = 2128.9
    band = (f0 - 52, f0 + 52)                       # width of the search, chapter 55
    lines = [f"water band {band[0]:.1f} to {band[1]:.1f} kHz"]
    lines += [f"converter {f} kHz +-{100*d:g} %: harmonics in the band {harmonics_in(band, f, d)}" for f, d in ((425.28, .0), (425.28, .02), (500, .1), (600, .05))]
    lines += [f"  600 kHz: 3rd {3*570} to {3*630}, 4th {4*570} to {4*630} kHz",
              f"holders of the second printer: mean +0.08, s 0.03: Cpk {one_sided(.08, .03, .25):.2f}, at least {lower_bound(one_sided(.08, .03, .25), 10):.2f}; stack {25*22.08:.1f} of 551 mm",
              f"  stack, 95 % bound from the mean of 10: {25*(.08 - 1.833*.03/math.sqrt(10)) + 550:.2f} mm at least",
              f"stand: 37 Hz at 75 kg becomes {37*math.sqrt(75/95):.1f} Hz at 95 kg",
              f"no fault in 5 joints: up to {100*upper(0, 5):.0f} %",
              *(f"{n} joints, mean {m}, s {q}: index {one_sided(m, q, NEED):.2f}, at least {lower_bound(one_sided(m, q, NEED), n):.2f} (approx. {approximate_bound(one_sided(m, q, NEED), n):.2f})"
                for n, m, q in ((5, 8.4, .8), (10, 8.6, .7)))]
    save("s_studio", lines)

    publish("ch56", {
        "series_magnets": rec(MACHINES, "1", "bench magnets in the imagined series", "assumed"),
        "series_opened_magnets": rec(len(where(now, "C")) - 1, "1", "magnets to be opened besides magnet 7"),
        "series_rings_replaced": rec(sum(where(now, "C").values()), "1", "rings with cubes of the changed delivery, of 250"),
        "one_cube_turn_ppm": rec(int(round(float(np.median(big)), -1)), "ppm", "largest change on the 20 cm sphere, one cube of ring 14 turned 0.95 degrees; median cube"),
        "joint_stress": rec(round(stress, 2), "MPa", "largest force on one cube over one face of it"),
        "joint_edge_stress": rec(round(edge[0], 1), "MPa", "largest torque on one cube, glued on one face, 6 M / a^3"),
        "joint_strength_required": rec(NEED, "MPa", "smallest strength of a glued joint after ageing, choice of the story", "assumed")})


if __name__ == "__main__":
    a = argparse.ArgumentParser()
    a.add_argument("--zero", type=int, metavar="N")
    q = a.parse_args()
    if q.zero:
        print(f"no fault in {q.zero}: share up to {100*upper(0, q.zero):.1f} % (95 % confidence)")
    else:
        main()
