"""Thickness, position and turn errors of the printed holders of the 50 mT magnet, and what they do to the field.

    python holders.py           outputs, CSV files of the figures and the handover file (about one minute)

Lengths in metres inside, millimetres in print. Axes of chapter 26: x along the bore, y up, z along B0.
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bookdata import publish, read, write_csv, write_output  # noqa: E402

from ch26 import magnet as M  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
SIDE, PITCH = read("ch26", "bench_magnet_cube_side"), M.PITCH
RINGS, MIDDLE = read("ch26", "bench_magnet_rings"), 12
LIMIT, RMS, SCATTER_B = 0.25e-3, 1e-4, 2e-5
DATE = "2026-12-24"


# [start: chain]
def positions(thickness_error):
    """Error of the place of every ring centre when the holders are stacked face to face.

    A ring centre lies half a holder beyond the face that carries it. Zero is the middle ring."""
    place = np.cumsum(thickness_error, axis=0) - thickness_error / 2
    return place - place[MIDDLE]
# [end: chain]


def ppm(field):
    return 1e6 * np.ptp(field, axis=0) / field.mean(axis=0)


class Bench:
    """The magnet of chapter 26 and the response of Bz on its 20 cm sphere to the place of each ring."""

    def __init__(self):
        self.g = g = M.Magnet()
        g.responses()
        g.torque_ = g.torque()
        number = np.round(g.c[:, 0] / PITCH).astype(int) + MIDDLE
        self.along = np.stack([g.by_place[0][:, number == k].sum(axis=1) for k in range(RINGS)], axis=1)  # T per m
        self.f0, self.number = g.f0, number
        self.fit, self.order, _ = M.order_fit(g.sphere, g.f0)

    # [start: field]
    def field(self, thickness_error):
        """Bz on the sphere for one column of thickness errors per magnet, to first order."""
        return self.f0[:, None] + self.along @ positions(thickness_error)
    # [end: field]

    def ppm(self, thickness_error):
        return ppm(self.field(thickness_error))

    def without_orders(self, field, last):
        c = np.linalg.lstsq(self.fit, field, rcond=None)[0]
        low = (self.order > 0) & (self.order <= last)
        return field - self.fit[:, low] @ c[low]


# [start: sets]
def scattered(rng, n):
    """Set A: scatter about the drawing, total length right, root mean square 0.10 mm."""
    t = rng.normal(size=(RINGS, n))
    t -= t.mean(axis=0)
    return RMS * t / np.sqrt((t**2).mean(axis=0))


def alike(rng, n):
    """Set B: nearly the same error in every holder, root mean square 0.10 mm."""
    t = rng.normal(size=(RINGS, n))
    t -= t.mean(axis=0)
    t *= SCATTER_B / np.sqrt((t**2).mean(axis=0))
    return t + math.sqrt(RMS**2 - SCATTER_B**2)
# [end: sets]


def example(bench, sets):
    """The set nearest to the median, among those inside the limits; read with a step of 0.01 mm."""
    q = bench.ppm(sets)
    inside = np.abs(sets).max(axis=0) <= LIMIT
    k = int(np.argmin(np.where(inside, abs(q - np.median(q)), np.inf)))
    t = np.round(sets[:, k], 5)
    return t, q


def percent(v):
    return np.percentile(v, [5, 50, 95])


def line(name, v):
    a, b, c = percent(v)
    return f"{name:46s} {a:6.0f} {b:7.0f} {c:7.0f}"


# [start: axis]
def ring_on_axis(x, r, n):
    """Bz on the bore axis, at the distance x from a ring of n cubes at radius r (dipoles)."""
    phi = 2 * np.pi * np.arange(n) / n
    ry, rz, my, mz = -r * np.sin(phi), -r * np.cos(phi), np.sin(2 * phi), np.cos(2 * phi)
    d = math.sqrt(x * x + r * r)
    return M.BR * SIDE**3 / (4 * np.pi) * (3 * rz * (ry * my + rz * mz) / d**5 - mz / d**3).sum()


def axis_sensitivity(point=0.1, h=1e-6):
    """ppm by which Bz(point) - Bz(centre) grows when ONE holder is 0.1 mm thicker; rings -12 ... 12."""
    def slope(p, i):                                   # derivative with respect to the place of ring i
        return sum((ring_on_axis(p - i * PITCH - h, r, n) - ring_on_axis(p - i * PITCH + h, r, n)) / (2 * h)
                   for r, n in zip(M.R[abs(i)], M.N[abs(i)]))
    k = range(-MIDDLE, MIDDLE + 1)
    centre = sum(ring_on_axis(-i * PITCH, r, n) for i in k for r, n in zip(M.R[abs(i)], M.N[abs(i)]))
    w = np.array([slope(point, i) - slope(0.0, i) for i in k])
    return 1e6 * w @ positions(np.eye(RINGS) * 1e-4) / centre
# [end: axis]


def axis_split(k, point=0.1, h=1e-6):
    """Holder k 0.1 mm thicker: change of Bz at the point and at the centre, each in ppm of the centre field."""
    move = positions(1e-4 * np.eye(RINGS)[:, k + MIDDLE])
    def change(p):
        return sum(move[i + MIDDLE] * (ring_on_axis(p - i * PITCH - h, r, n) - ring_on_axis(p - i * PITCH + h, r, n)) / (2 * h)
                   for i in range(-MIDDLE, MIDDLE + 1) for r, n in zip(M.R[abs(i)], M.N[abs(i)]))
    centre = sum(ring_on_axis(-i * PITCH, r, n) for i in range(-MIDDLE, MIDDLE + 1) for r, n in zip(M.R[abs(i)], M.N[abs(i)]))
    return 1e6 * change(point) / centre, 1e6 * change(0.0) / centre


# [start: rods]
def rod_play(rng, magnets, zone=0.0, same_side=False, rod=10.0, hole=(10.2, 10.4)):
    """Place of every ring across the bore (m): the hole of a holder rests on the rod on one side.

    Rows: y (up) and z (along the field). Same side: every holder hangs down, the play has one direction."""
    play = (rng.uniform(*hole, (RINGS, magnets)) - rod) / 2
    angle = np.full_like(play, np.pi) if same_side else rng.uniform(0, 2 * np.pi, play.shape)
    r, a = zone / 2 * np.sqrt(rng.uniform(size=play.shape)), rng.uniform(0, 2 * np.pi, play.shape)
    return 1e-3 * np.stack([play * np.cos(angle) + r * np.cos(a), play * np.sin(angle) + r * np.sin(a)])
# [end: rods]


def rods(bench):
    """The holes of the rods place the rings across the bore; no other error."""
    across = [np.stack([bench.g.by_place[i][:, bench.number == k].sum(axis=1) for k in range(RINGS)], axis=1) for i in (1, 2)]
    rng, out = np.random.default_rng(12), {}
    for name, zone, same in (("any side", 0.0, False), ("any side, position 0.10", 0.1, False),
                             ("same side", 0.0, True), ("same side, position 0.10", 0.1, True)):
        y, z = rod_play(rng, 2000, zone, same)
        out[name] = percent(ppm(bench.f0[:, None] + across[0] @ y + across[1] @ z))
    even = -1.5e-4 * np.ones((RINGS, 1))
    out["equal holes"] = 3 * (float(ppm(bench.f0[:, None] + across[0] @ even)[0]),)
    z = 1e-4 * np.random.default_rng(12).uniform(1, 2, (RINGS, 2000))
    out["same side, along the field"] = percent(ppm(bench.f0[:, None] - across[1] @ z))
    write_output(__file__, "i_rods", ["rod 10.00 mm, holes 10.20 to 10.40 mm; place across the bore from the play alone, 2000 magnets",
                                      "ppm on the 20 cm sphere                            5 %  median    95 %"]
                 + [f"{k:46s} {v[0]:6.0f} {v[1]:7.0f} {v[2]:7.0f}" for k, v in out.items()])
    return out


def one_cube():
    """Cube on the z axis, 163 mm from the centre: change of Bz (ppm of the centre field) by hand and exactly."""
    b0, d, near = read("ch26", "bench_magnet_field_centre"), 0.163, 0.063
    share = 2 * M.BR * SIDE**3 / (4 * math.pi * d**3)
    step, side, turn = 1e-4, 5e-5, math.radians(0.1)
    rows = [("moved 0.1 mm towards the centre", 3 * step / d, 3 * step / near),
            ("side 0.05 mm larger", 3 * side / SIDE, 3 * side / SIDE)]
    lines = [f"one cube 163 mm from the centre: {share * 1e6:.1f} uT; 63 mm from the edge of the sphere: "
             f"{share * (d / near)**3 * 1e6:.0f} uT", "                                      centre (ppm)   edge (ppm)"]
    out = {}
    for name, a, b in rows:
        out[name] = (1e6 * share * a / b0, 1e6 * share * (d / near)**3 * b / b0)
        lines.append(f"{name:38s} {out[name][0]:8.1f} {out[name][1]:12.0f}")
    out["turned"] = (1e6 * share * (1 - math.cos(turn)) / b0,)
    out["turned45"] = 1e6 * share / 2 * math.sin(turn) / b0
    lines.append(f"turned 0.1 degree on the z axis: {out['turned'][0]:.4f} ppm at the centre")
    lines.append(f"turned 0.1 degree at 45 degrees, half of the largest share times the angle: {out['turned45']:.2f} ppm")
    write_output(__file__, "a_one_cube", lines)
    return share, out


def budget(bench):
    """All errors of chapter 26 together; one of them halved at a time.

    The field is linear in the errors, so each kind is drawn once and then scaled."""
    g, n, magnets, rng = bench.g, len(bench.g.c), 400, np.random.default_rng(7)
    normal = lambda *shape: rng.normal(size=(*shape, magnets))  # noqa: E731
    move, ring = normal(n, 3), normal(RINGS, 3)[bench.number]
    q = g.by_place
    part = dict(strength=M.STRENGTH * g.by_strength @ normal(n),
                angle=M.ANGLE * (g.by_angle @ normal(n) + g.by_lean @ normal(n)),
                place=M.PLACE * sum(q[i] @ move[:, i] for i in range(3)),
                along=M.RING * q[0] @ ring[:, 0], across=M.RING * sum(q[i] @ ring[:, i] for i in (1, 2)),
                turn=(M.TURN * g.by_angle @ np.sign(g.torque_))[:, None])
    base = dict.fromkeys(part, 1.0)

    def run(factor):
        return ppm(g.f0[:, None] + sum(factor[k] * part[k] for k in part))
    lines, out = ["400 magnets with all errors of chapter 26; ppm, 20 cm sphere",
                  "what is made better                              median"], {}
    out["all"] = float(np.median(run(base)))
    lines.append(f"{'nothing':46s} {out['all']:8.0f}")
    for k in base:
        for f in (0.5, 0.0):
            out[k, f] = float(np.median(run({**base, k: f})))
        lines.append(f"{k + ': half the error':46s} {out[k, 0.5]:8.0f}\n{k + ': no error at all':46s} {out[k, 0.0]:8.0f}")
    out["ring", 0.5] = float(np.median(run({**base, "along": 0.5, "across": 0.5})))
    lines.append(f"{'ring, all three directions: half':46s} {out['ring', 0.5]:8.0f}")
    out["both"] = float(np.median(run({**base, "along": 0.5, "across": 0.5, "turn": 0.5})))
    lines.append(f"{'ring and turn: half':46s} {out['both']:8.0f}")
    out["wide"] = float(np.median(run({**base, "place": 2.0})))
    lines.append(f"{'place of each cube: twice the error':46s} {out['wide']:8.0f}")
    write_output(__file__, "b_budget", "\n".join(lines).split("\n"))
    # the two sets of holders inside a magnet that has all other errors
    others = sum(part[k] for k in part if k != "along")
    a, b = scattered(rng, 400), alike(rng, 400)
    full = {"others": ppm(g.f0[:, None] + others), "A": ppm(bench.field(a) + others), "B": ppm(bench.field(b) + others)}
    write_output(__file__, "g_full_magnet", ["all errors of chapter 26 except the place of the rings along the bore,",
                                             "ppm on the 20 cm sphere, 400 magnets               5 %  median    95 %"]
                 + [line({"others": "holders perfect", "A": "holders of set A", "B": "holders of set B"}[k], v)
                    for k, v in full.items()]
                 + [f"A better than B: {100 * np.mean(full['A'] < full['B']):.0f} % with the same other errors, "
                    f"{100 * np.mean(full['A'][:, None] < full['B'][None]):.0f} % of all random pairs"])
    return out, full


def two_sets(bench):
    rng = np.random.default_rng(51)
    n = 2000
    a, b = scattered(rng, n), alike(rng, n)
    (ta, qa), (tb, qb) = example(bench, a), example(bench, b)
    half = np.where(np.arange(RINGS) < MIDDLE, RMS, -RMS)
    half[MIDDLE] = 0
    even = np.full(RINGS, RMS)

    def one(t):
        return float(bench.ppm(t[:, None])[0])
    fa, fb = bench.field(ta[:, None])[:, 0], bench.field(tb[:, None])[:, 0]
    out = dict(design=float(ppm(bench.f0)), A=float(ppm(fa)), B=float(ppm(fb)), a=percent(qa), b=percent(qb),
               even=one(even), minus=one(-even), half=one(half),
               length_a=float(ta.sum()), length_b=float(tb.sum()), inside=float(np.mean(np.abs(a).max(axis=0) <= LIMIT)),
               better=float(np.mean(qa < qb)))
    corrected = bench.ppm(b - tb.mean())
    out["corrected"] = float(np.median(corrected))
    out["mean_shift"] = float(1e6 * (fb.mean() / bench.f0.mean() - 1))
    lines = [f"2000 sets of each kind, r.m.s. deviation {RMS * 1e3:.2f} mm; no other error",
             "ppm on the 20 cm sphere                            5 %  median    95 %", line("A: scatter, total length right", qa),
             line("B: common 0.098 mm, scatter 0.020 mm", qb), line("B, one number subtracted from all", corrected)]
    for last in (1, 2):
        qa_, qb_ = ppm(bench.without_orders(bench.field(a[:, :500]), last)), ppm(bench.without_orders(bench.field(b[:, :500]), last))
        out["left", last] = (float(np.median(qa_)), float(np.median(qb_)))
        lines.append(line(f"A without the orders 1 to {last}", qa_))
        lines.append(line(f"B without the orders 1 to {last}", qb_))
    halves = bench.field(half[:, None])
    out["half_left"] = float(ppm(bench.without_orders(halves, 1))[0])
    ramp = np.linspace(-1, 1, RINGS)
    ramp *= RMS / np.sqrt((ramp**2).mean())
    out["ramp"] = one(ramp)
    loose = np.random.default_rng(8).normal(size=(RINGS, n))
    loose = (loose - loose.mean(axis=0)) / loose.std(axis=0)
    out["b_wide"] = float(np.median(bench.ppm(5e-5 * loose + math.sqrt(RMS**2 - 5e-5**2))))
    lines += [f"half and half without the order 1: {out['half_left']:.0f}; thickness drifts from holder to holder, r.m.s. 0.10 mm: "
              f"{out['ramp']:.0f} (length right)", f"B with scatter 0.05 instead of 0.02 mm, median: {out['b_wide']:.0f}"]
    lines += [f"design, perfect holders: {out['design']:.0f}; all holders + 0.10 mm: {out['even']:.0f}; all - 0.10 mm: {out['minus']:.0f}",
              f"12 holders + 0.10 mm on one side, 12 holders - 0.10 mm on the other: {out['half']:.0f}",
              f"share of sets A with every holder inside +-0.25 mm: {100 * out['inside']:.0f} %",
              f"a random A is better than a random B in {100 * out['better']:.1f} % of the pairs", "",
              "the two sets of the story (read in steps of 0.01 mm), thickness - 22.00 in 0.01 mm:",
              "A " + " ".join(f"{round(1e5 * v):d}" for v in ta), "B " + " ".join(f"{round(1e5 * v):d}" for v in tb),
              f"A: length {550 + 1e3 * ta.sum():.2f} mm, rms {1e3 * np.sqrt((ta**2).mean()):.3f} mm, {out['A']:.0f} ppm",
              f"B: length {550 + 1e3 * tb.sum():.2f} mm, rms {1e3 * np.sqrt((tb**2).mean()):.3f} mm, {out['B']:.0f} ppm",
              f"mean field with B: {out['mean_shift']:.0f} ppm"]
    out["place_a"], out["place_b"] = 1e3 * np.abs(positions(ta)).max(), 1e3 * np.abs(positions(tb)).max()
    lines.append(f"largest error of place: A {out['place_a']:.2f} mm, B {out['place_b']:.2f} mm")
    write_output(__file__, "c_two_sets", lines)
    k = np.arange(-MIDDLE, MIDDLE + 1)
    write_csv("ch51-thickness.csv", ("k", "a", "b"), list(zip(k, 1e3 * ta, 1e3 * tb)))
    write_csv("ch51-place.csv", ("k", "a", "b"), list(zip(k, 1e3 * positions(ta), 1e3 * positions(tb))))
    # field on the bore axis (dipoles; design subtracted, so only the change is used)
    x = np.linspace(-0.1, 0.1, 41)

    def axis(t):
        p = positions(t)
        return np.array([sum(ring_on_axis(u - i * PITCH - p[i + MIDDLE], r, m) for i in k
                             for r, m in zip(M.R[abs(i)], M.N[abs(i)])) for u in x])
    zero, ga, gb = axis(np.zeros(RINGS)), axis(ta), axis(tb)
    c = zero[20]
    da, db = 1e6 * ((ga - ga[20]) - (zero - c)) / c, 1e6 * ((gb - gb[20]) - (zero - c)) / c
    write_csv("ch51-axis.csv", ("x", "a", "b"), list(zip(100 * x, da, db)))
    out["axis"] = (float(da[-1]), float(db[-1]))
    # swapping the holders of the rings k and -k: 2^12 orders, chosen with readings that have an error of 0.02 mm
    bits = np.array([[(j >> i) & 1 for i in range(MIDDLE)] for j in range(2**MIDDLE)], bool).T
    noise = np.random.default_rng(5)

    def orders(t):
        up, low = np.repeat(t[MIDDLE + 1:, None], bits.shape[1], 1), np.repeat(t[:MIDDLE][::-1, None], bits.shape[1], 1)
        return np.concatenate([np.where(bits, up, low)[::-1], np.full((1, bits.shape[1]), t[MIDDLE]), np.where(bits, low, up)])
    before, after = [], []
    for j in range(40):
        t = a[:, j]
        chosen = int(np.argmin(bench.ppm(orders(t + noise.normal(0, 2e-5, RINGS)))))
        before.append(one(t))
        after.append(one(orders(t)[:, chosen]))
    out["swap"] = (float(np.median(before)), float(np.median(after)))
    chosen = int(np.argmin(bench.ppm(orders(ta + noise.normal(0, 2e-5, RINGS)))))
    out["swap_story"] = one(orders(ta)[:, chosen])
    write_output(__file__, "h_swap", ["exchange holders between the rings k and -k (same pockets), 4096 possible orders,",
                                      "chosen from readings with an error of 0.02 mm (standard deviation):",
                                      f"40 sets A, median before {out['swap'][0]:.0f}, after {out['swap'][1]:.0f} ppm",
                                      f"set A of the story: before {out['A']:.0f}, after {out['swap_story']:.0f} ppm"])
    return out


def grid(bench):
    """Medians for other spreads: stacked holders, and rings placed from one common face."""
    rng = np.random.default_rng(3)
    lines, out = ["median ppm on the 20 cm sphere, 2000 sets, no other error",
                  "deviation (mm)   scatter, stacked   scatter, from one face   the same for all"], {}
    for s in (0.02, 0.05, 0.10, 0.15, 0.20):
        q = s * 1e-3 * rng.normal(size=(RINGS, 2000))
        stacked, comb = np.median(bench.ppm(q)), np.median(ppm(bench.f0[:, None] + bench.along @ q))
        out[s] = tuple(float(v) for v in (stacked, comb, bench.ppm(np.full((RINGS, 1), s * 1e-3))[0]))
        lines.append(f"{s:9.2f} {out[s][0]:18.0f} {out[s][1]:20.0f} {out[s][2]:20.0f}")
    write_output(__file__, "d_other_spreads", lines)
    write_csv("ch51-spread.csv", ("s", "chain", "comb", "same"), [(0, *3 * [ppm(bench.f0)])] + [(k, *v) for k, v in out.items()])
    return out


def signs():
    s = axis_sensitivity()
    common, rss, worst = s.sum(), math.sqrt((s**2).sum()), np.abs(s).sum()
    lines = ["change of Bz(100 mm) - Bz(0) on the bore axis, ppm for ONE holder 0.1 mm thicker",
             "ring  " + " ".join(f"{k:4d}" for k in range(-12, 1)), "ppm   " + " ".join(f"{v:4.0f}" for v in s[:13]),
             "ring  " + " ".join(f"{k:4d}" for k in range(1, 13)), "ppm   " + " ".join(f"{v:4.0f}" for v in s[13:]), "",
             "all 0.1 mm                length (mm)   field (ppm)", f"the same sign               2.5          {common:6.0f}",
             f"random signs, r.s.s.        0.5          {rss:6.0f}", f"the worst signs             2.5          {worst:6.0f}"]
    lines.append(f"left holders alone {s[:12].sum():.0f}, middle {s[12]:.0f}, right holders alone {s[13:].sum():.0f}")
    # the two sets of the story, holders in groups of five
    data = np.genfromtxt(os.path.join(HERE, "..", "..", "diagrams", "data", "ch51-thickness.csv"), delimiter=",", skip_header=1)
    lines += ["", "group of holders     sum of the sensitivities   set A   set B (ppm)"]
    groups = [(lo, s[lo + 12:lo + 17].sum(), *(float(s[lo + 12:lo + 17] @ data[lo + 12:lo + 17, c]) / 0.1 for c in (1, 2)))
              for lo in (-12, -7, -2, 3, 8)]
    lines += [f"{lo:4d} to {lo + 4:3d} {u:22.0f} {a:16.0f} {b:7.0f}" for lo, u, a, b in groups]
    lines.append("{:11s} {:22.0f} {:16.0f} {:7.0f}".format("sum", *(sum(g[i] for g in groups) for i in (1, 2, 3))))
    for i in (-2, 7):
        lines.append("holder {}: field at 100 mm {:+.0f}, at the centre {:+.0f} ppm".format(i, *axis_split(i)))
    write_output(__file__, "e_signs", lines)
    write_csv("ch51-signs.csv", ("k", "s"), list(zip(range(-12, 13), s)))
    return s, common, rss, worst


def clinical():
    """Eight windings of the 3 T magnet on paper: errors of their places along the axis, r.m.s. 0.1 mm."""
    from ch22 import design as D
    from ch22 import field as F
    from ch22 import magnet as Q
    coils = Q.design()[3]
    t, table = Q.tolerance_table(coils)
    ideal = 1e6 * (F.field(coils, D.R_DSV * np.sin(t), D.R_DSV * np.cos(t))[0] / Q.B0 - 1)
    shape = np.array([(ax, -ax[::-1]) for ax, _ in table]).reshape(-1, len(t))      # ppm per mm, each winding alone
    z = np.array([(q, -q) for q in ((c[2] + c[3]) / 2 for c in coils)]).ravel()
    stretch = 0.1 * z / math.sqrt((z**2).mean())
    away = 0.1 * np.sign(z)
    q = np.ptp(ideal + 0.1 * np.random.default_rng(4).normal(size=(4000, len(z))) @ shape, axis=1)
    out = dict(design=float(np.ptp(ideal)), stretch=float(np.ptp(ideal + stretch @ shape)),
               outward=float(np.ptp(ideal + away @ shape)), random=percent(q),
               one=[float(np.ptp(ideal + 0.1 * v)) for v in shape[::2]], relative=0.1 / math.sqrt((z**2).mean()) / 1e3)
    write_output(__file__, "f_clinical", [
        "3 T magnet of chapter 22, eight windings, 45 cm sphere, ppm peak to peak",
        f"design {out['design']:.0f}", "places along the axis wrong by 0.1 mm (root mean square):",
        f"  stretched in proportion ({100 * out['relative']:.3f} % of the length): {out['stretch']:.0f}",
        f"  every winding 0.1 mm outwards: {out['outward']:.0f}",
        "  independent errors: 5 % {:.0f}, median {:.0f}, 95 % {:.0f}".format(*out["random"]),
        "  one winding alone, 0.1 mm: " + ", ".join(f"{v:.0f}" for v in out["one"]) + f"  (centres {', '.join(f'{v:.2f}' for v in z[::2])} m)"])
    return out


def cases(bench):
    """One table: how large is the error in millimetres, and what does it do on the 20 cm sphere?"""
    g, n = bench.g, len(bench.g.c)
    radial = g.c * [0, 1, 1]
    radial = radial / np.linalg.norm(radial, axis=1)[:, None]
    out = {}
    out["radius"] = float(ppm(g.f0 + 1e-4 * sum(g.by_place[i] @ radial[:, i] for i in (1, 2))))
    near = int(np.argmin(abs(g.c[:, 0]) + abs(np.hypot(g.c[:, 1], g.c[:, 2]) - 0.163) + abs(g.c[:, 1]) + (g.c[:, 2] < 0)))
    out["cube"] = float(np.ptp(1e-4 * g.by_place[2][:, near]) / g.f0.mean() * 1e6)
    ring = 1e6 * np.ptp(1e-4 * bench.along, axis=0) / g.f0.mean()
    out["ring"] = (float(ring.min()), float(ring.max()))
    q = g.by_place
    rng = np.random.default_rng(6)
    out["place"] = float(np.median(ppm(g.f0[:, None] + sum(q[i] @ (1e-4 * rng.normal(size=(n, 200))) for i in range(3)))))
    out["turn"] = float(ppm(g.f0 + g.by_angle @ (math.radians(0.1) * np.sign(g.torque_))))
    write_output(__file__, "a_cases", [
        "ppm peak to peak on the 20 cm sphere (design alone: %.0f)" % ppm(g.f0),
        f"all radii 0.1 mm larger:                         {out['radius']:.0f}",
        f"one cube of the inner layer 0.1 mm (its share):  {out['cube']:.0f}",
        f"one ring 0.1 mm along the bore (its share):      {out['ring'][0]:.0f} to {out['ring'][1]:.0f}",
        f"every cube 0.1 mm at random, 3 directions:       {out['place']:.0f}",
        f"every cube turned 0.1 degree by its torque:      {out['turn']:.0f}",
        f"  (0.1 degree is {1e3 * SIDE * math.radians(0.1):.3f} mm across a cube of 12 mm)"])
    return out


def record(value, unit, note, tag="computed", source="companion/ch51/holders.py"):
    return dict(value=value, unit=unit, note=note, tag=tag, source=source, retrieved=DATE)


def main():
    bench = Bench()
    one_cube()
    cases(bench)
    budget(bench)
    two = two_sets(bench)
    grid(bench)
    rod = rods(bench)
    signs()
    clinical()
    r3 = lambda v: float(f"{v:.3g}")  # noqa: E731
    publish("ch51", {
        "bench_holder_thickness": record(PITCH, "m", "nominal thickness of one printed holder, equal to the pitch of the rings"),
        "bench_holder_scatter_ppm": record(r3(two["a"][1]), "ppm", "25 stacked holders, r.m.s. deviation 0.10 mm, total length "
                                           "right, no other error; median, 20 cm sphere"),
        "bench_holder_common_ppm": record(r3(two["b"][1]), "ppm", "the same r.m.s. deviation, nearly the same in every holder"),
        "bench_holder_half_ppm": record(r3(two["half"]), "ppm", "12 holders 0.1 mm thicker on one side, 12 thinner on the other"),
        "bench_rod_play_ppm": record(r3(rod["any side"][1]), "ppm", "holes 10.20 to 10.40 mm on rods of 10.00 mm, every holder resting on "
                                     "another side, no other error; median, 20 cm sphere"),
        "bench_rod_same_side_ppm": record(r3(rod["same side, position 0.10"][1]), "ppm", "all holders resting on the same side of the rods, "
                                          "position zone of the holes 0.10 mm; median, 20 cm sphere"),
    })


if __name__ == "__main__":
    main()
