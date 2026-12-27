"""Shimming the 50 mT bench magnet with small magnet cubes in trays outside the main cubes.

    python bench.py       about a minute and a half, with seven processes

The magnet, its map and its building errors come from chapter 26. All fields of this file are deviations in
ppm of the mean field, unless a name says tesla. Every number is a simulation; no magnet was built or measured.
"""
import math
import os
import sys
from bisect import bisect
from multiprocessing import Pool

for _name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_name, "1")                    # one thread in each of the seven processes
import numpy as np  # noqa: E402

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bookdata import keep, publish, read, write_csv, write_output  # noqa: E402

from ch26 import magnet as m26  # noqa: E402
from ch26.field import MU0, directions  # noqa: E402
from ch27.harmonics import NAMES, basis, fit, named, pp, sphere_points  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
LIMIT = read("ch20", "bench_required_deviation")
GAMMA = 42.577e6
# [start: trays]
RADIUS, TRAYS, POCKETS, PITCH = 0.26, 16, 15, 0.036      # m; trays round the magnet, pockets along each
SIDES = np.array([0, 6, 8, 10, 12]) / 1e3                # m, the cubes in the drawer
BR = 1.35                                                # T, the same grade as the magnet
UNIT = BR * 0.006**3 / MU0                               # A m2, moment of a 6 mm cube
ONE = np.r_[(SIDES / 0.006)**3, 2 * 8, 3 * 8]            # moments in units; the last two: stacks of two and three
LEVELS = np.unique(np.r_[-ONE, ONE]) + 0.0                    # the cube may also stand the other way round
# [end: trays]
# errors of one shimming round: standard deviations (assumed)
SHIM = dict(strength=0.02, common=0.05, angle=math.radians(2), place=0.5e-3)
MAP = dict(points=200, noise=20.0, place=0.3e-3, offset=0.5e-3, drift=0.05)       # ppm, m, m, K left after reference
BETA = 30.0                                              # ppm per unit: penalty for the moments
LADDER = (10, 20, 30, 50, 100, 200, 300, 500)            # values tried on held-out points
MAGNETS = 40


INVERSE = np.linalg.pinv(basis(sphere_points(0.1, 400), 12)[0])          # field on 400 points -> coefficients


def places(radius=RADIUS, trays=TRAYS, pockets=POCKETS, pitch=PITCH):
    phi = 2 * np.pi * (np.arange(trays) + 0.5) / trays
    xs = pitch * (np.arange(pockets) - (pockets - 1) / 2)
    c = np.array([[x, radius * math.sin(p), radius * math.cos(p)] for x in xs for p in phi])
    return c, np.tile(2 * phi, pockets)


def dipole_z(points, c, b, moment=UNIT):
    """Bz (tesla) at the points of one dipole in each place: rows points, columns places."""
    r = points[:, None] - c[None]
    d2 = (r**2).sum(-1)
    e = directions(b)
    return 1e-7 * moment * (3 * r[..., 2] * (r * e[None]).sum(-1) / d2 - e[None, :, 2]) / d2**1.5


def dipole_vector(points, c, b, moment=UNIT):
    r = points[:, None] - c[None]
    d2 = (r**2).sum(-1)[..., None]
    e = directions(b)[None]
    return 1e-7 * moment * (3 * r * (r * e).sum(-1, keepdims=True) / d2 - e) / d2**1.5


class Bench:
    def __init__(self):
        g = m26.Magnet()
        g.responses()
        g.torque_ = g.torque()
        self.g, self.sphere = g, g.sphere                 # 400 points of radius 0.1 m
        self.b0 = g.f0.mean()
        self.c, self.b = places()
        self.s = 1e6 * dipole_z(self.sphere, self.c, self.b) / self.b0            # ppm per unit
        # the main cubes answer to the shims a little (recoil permeability 1.05): planned without, true with
        self.answer = 1e6 * self.reaction(self.c, self.b) / self.b0

    def reaction(self, c, b, along=0.05, across=0.15):
        """Field on the sphere of the moments that the shim cubes induce in the main cubes (first order)."""
        g, out = self.g, np.zeros((len(self.sphere), len(c)))
        for i in range(0, len(g.c), 400):
            cc, e = g.c[i:i + 400], g.e[i:i + 400, None]
            f = dipole_vector(cc, c, b)                   # (main cubes, places, 3)
            p = (f * e).sum(-1, keepdims=True) * e
            m = (along / (1 + along / 3) * p + across / (1 + across / 3) * (f - p)) * m26.SIDE**3 / MU0
            r = self.sphere[:, None] - cc[None]
            d2 = (r**2).sum(-1)
            for q in range(3):
                out += 1e-7 * (3 * r[..., 2] * r[..., q] / d2 - (q == 2)) / d2**1.5 @ m[..., q]
        return out

    def magnet(self, rng, scale=1.0, turn=1.0, reversed_cubes=0):
        """Deviation (ppm) of one built magnet; scale multiplies every assumed building error."""
        g = self.g
        errors = g.errors(rng, strength=scale * m26.STRENGTH, angle=scale * m26.ANGLE, place=scale * m26.PLACE,
                          ring=scale * m26.RING, turn=scale * turn * m26.TURN)
        if reversed_cubes:                                # strength -1 instead of +1
            errors[0][np.random.default_rng(rng.integers(2**32)).choice(len(g.c), reversed_cubes, False)] -= 2
        f = g.built(errors)
        return 1e6 * (f / f.mean() - 1)


# [start: map]
def measured(sphere, truth, rng, points=200, noise=20.0, place=0.3e-3, offset=0.5e-3, drift=0.05, order="spiral",
             again=False, step=0.0):
    """One map: the places where the group believes it measured, and the values (ppm) it read.

    drift: kelvin, even in time. order: the points follow the spiral along the bore, or a random list.
    again: the first point is read once more at the end and a straight line is subtracted.
    step: the instrument shows whole steps of this size (ppm)."""
    asked = sphere_points(0.1, points)
    real = asked + rng.normal(0, place, asked.shape) + rng.normal(0, offset, 3)
    value = basis(real, 12)[0] @ (INVERSE @ truth)       # the field of order 0 to 12 at the real places
    time = np.linspace(0, 1, points)
    if order == "random":
        time = rng.permutation(time)
    value = value - 1200 * drift * time + rng.normal(0, noise, points)
    if again:
        first = int(time.argmin())
        last = value[first] - 1200 * drift + rng.normal(0, noise * math.sqrt(2))
        value = value - (last - value[first]) * time
    if step:
        value = step * np.round(value / step)
    return asked, value
# [end: map]


# [start: choose]
def choose(a, target, beta=BETA, levels=LEVELS, sweeps=40):
    """Moment of each place, from the list of levels, that makes |a w + target|^2 + beta^2 |w|^2 small.

    First the unlimited least-squares answer is rounded; then one pocket at a time takes its best level."""
    a = a - a.mean(0)
    target = target - target.mean()
    gram = a.T @ a + beta**2 * np.eye(a.shape[1])
    free = -np.linalg.solve(gram, a.T @ target)
    w = levels[abs(free[:, None] - levels[None]).argmin(1)]
    slope = gram @ w + a.T @ target
    middle = list((levels[1:] + levels[:-1]) / 2)
    for _ in range(sweeps):
        changed = False
        for j in range(len(w)):
            best = w[j] - slope[j] / gram[j, j]
            new = levels[bisect(middle, best)]
            if new != w[j]:
                slope += gram[:, j] * (new - w[j])
                w[j], changed = new, True
        if not changed:
            break
    return w, free
# [end: choose]


def held_out(a, value, ladder=LADDER, parts=5):
    """The penalty whose free solution leaves least at points that it has not seen."""
    part, best = np.arange(len(value)) % parts, []
    for beta in ladder:
        left = []
        for q in range(parts):
            inside = part != q
            m, t = a[inside], value[inside]
            m, t, shift, base = m - m.mean(0), t - t.mean(), m.mean(0), t.mean()
            w = -np.linalg.solve(m.T @ m + beta**2 * np.eye(m.shape[1]), m.T @ t)
            left.append((value[~inside] - base + (a[~inside] - shift) @ w)**2)
        best.append(np.concatenate(left).mean())
    return ladder[int(np.argmin(best))]


def placed(bench, w, rng, scale, strength=0.02, angle=math.radians(2), place=0.5e-3, **_):
    """True field (ppm) of the shim cubes as they really sit; only filled pockets are computed."""
    k = np.flatnonzero(w)
    c = bench.c[k] + rng.normal(0, place, (len(k), 3))
    s = 1e6 * dipole_z(bench.sphere, c, bench.b[k] + rng.normal(0, angle, len(k))) / bench.b0
    return (s + bench.answer[:, k]) @ (w[k] * (1 + scale) * (1 + rng.normal(0, strength, len(k))))


# [start: rounds]
def rounds(bench, truth, rng, n=2, beta=BETA, shim=SHIM, chart=MAP, levels=LEVELS):
    """Map, choose, place; then map again and choose the whole set anew. True deviation after every round.

    beta None: chosen anew for every map with held-out points."""
    history, w, shims = [pp(truth)], np.zeros(len(bench.c)), 0.0
    common = rng.normal(0, shim["common"])
    for _ in range(n):
        points, value = measured(bench.sphere, truth + shims, rng, **chart)
        a = 1e6 * dipole_z(points, bench.c, bench.b) / bench.b0
        rest = value - a @ w
        w, _ = choose(a, rest, beta or held_out(a, rest), levels)    # the map without the shims that are in it
        shims = placed(bench, w, rng, common, **shim)
        history.append(pp(truth + shims))
    return history, w, truth + shims
# [end: rounds]


def load_map():
    """Columns of the map of chapter 26: points inside the sphere, points on it, and the fields in tesla."""
    path = os.path.join(HERE, "..", "ch26", "field_map.csv")
    with open(path, encoding="utf-8") as fh:
        names = fh.readline().strip().split(",")
    data = np.genfromtxt(path, delimiter=",", skip_header=1)
    p = data[:, :3] / 1e3
    fields = {n: data[:, i] / 1e3 for i, n in enumerate(names) if n.endswith("_mT")}
    edge = np.linalg.norm(p, axis=1) > 0.0999
    edge[:np.flatnonzero(edge)[-1] - 399] = False        # the last 400 rows are the spread points of the surface
    return p, edge, fields


def relative(field, edge):
    return 1e6 * (field / field[edge].mean() - 1)


def out_orders(p, edge, fields):
    lines = ["ppm of the mean field, 20 cm sphere, polar axis x (bore); y up, z along B0", "",
             "field               " + "".join(f"{n[:-3][:14]:>16s}" for n in fields)]
    lines.append(f"{'peak to peak':20s}" + "".join(f"{pp(relative(f, edge)[edge]):16.0f}" for f in fields.values()))
    table = {n: named(p[edge], relative(f, edge)[edge]) for n, f in fields.items()}
    lines += [f"{q:20s}" + "".join(f"{table[n][q]:16.0f}" for n in fields) for q in NAMES]
    a, order = basis(p[edge], 12)
    for top in (1, 2, 3, 4, 6, 8, 10):
        cells = []
        for f in fields.values():
            d = relative(f, edge)[edge]
            c = np.linalg.lstsq(a, d, rcond=None)[0]
            cells.append(f"{pp(d - a[:, order <= top] @ c[order <= top]):16.0f}")
        lines.append(f"left after order {top:<3d} " + "".join(cells)[1:])
    f = fields["example_mT"]
    d = relative(f, edge)
    g = {q: table["example_mT"][q] * 1e-6 * f[edge].mean() / 0.1 * 1e3 for q in "xyz"}
    lines += ["", "linear terms as gradients (mT/m): " + ", ".join(f"{q} {v:+.3f}" for q, v in g.items())]
    for top in (4, 8, 12):
        inside = basis(p[~edge], top)[0] @ fit(p[edge], d[edge], top)
        lines.append(f"surface map continued to the {np.sum(~edge)} points inside, order <= {top:2d}: largest error "
                     f"{abs(inside - d[~edge]).max():.0f} ppm")
    r = np.linalg.norm(p, axis=1)
    lines += [f"peak to peak of the points inside radius {q * 1e3:.0f} mm: {pp(d[r < q + 1e-6]):.0f} ppm" for q in (0.05, 0.08)]
    write_output(__file__, "a_orders", lines)
    write_csv("ch27-orders.csv", ("i", "v"), [(i + 1, table["example_mT"][q]) for i, q in enumerate(NAMES)])
    return table["example_mT"], g


def out_points(bench, truth):
    """How many points: the whole field from N points, compared with the known field at 1000 other points."""
    check = sphere_points(0.1, 1000)
    c12 = INVERSE @ truth
    real = basis(check, 12)[0] @ c12
    rows, lines = [], ["points  highest   (N+1)^2   largest error on the sphere (ppm), median of 20 maps",
                       "        order N             noise 20 ppm   noise 200 ppm   noise 1000 ppm"]
    for n, top in ((16, 2), (36, 4), (64, 5), (100, 6), (200, 9), (400, 11), (1000, 12)):
        cells = []
        for noise in (20, 200, 1000):
            worst = []
            for k in range(20):
                q, v = measured(None, truth, np.random.default_rng(k), n, noise)
                worst.append(abs(basis(check, top)[0] @ fit(q, v, top) - real).max())
            cells.append(np.median(worst))
        rows.append((n, *cells))
        lines.append(f"{n:5d} {top:8d} {(top + 1)**2:10d} {cells[0]:14.0f} {cells[1]:15.0f} {cells[2]:16.0f}")
    lines += ["", "peak to peak that the raw readings show (ppm), 400 points:"]
    for noise in (0, 20, 200, 1000):
        v = [pp(truth + np.random.default_rng(k).normal(0, noise, 400)) for k in range(40)]
        lines.append(f"  noise {noise:4d} ppm: {np.median(v):.0f}")
    lines += ["", "error of the map at its own points (ppm, standard deviation), 200 points, no noise of the probe:"]
    for name, kw in (("place 0.3 mm", dict(place=0.3e-3)), ("place 1 mm", dict(place=1e-3)),
                     ("whole frame 0.5 mm", dict(offset=0.5e-3)), ("whole frame 2 mm", dict(offset=2e-3))):
        e = []
        for k in range(40):
            q, v = measured(None, truth, np.random.default_rng(k), **{**dict(points=200, noise=0, place=0, offset=0, drift=0), **kw})
            e.append(np.std(v - basis(q, 12)[0] @ c12))
        lines.append(f"  {name:20s} {np.median(e):6.1f}")
    for t in (1.0, 0.05):
        lines.append(f"  magnet warms by {t} K during the map: last reading {1200 * t:.0f} ppm too low")
    write_output(__file__, "b_points", lines)
    write_csv("ch27-points.csv", ("n", "a", "b", "c"), rows)


def out_hand(p, edge, fields):
    """One and two cubes of 12 mm on the B0 axis, by the dipole formula."""
    f = fields["example_mT"]
    d = 1e6 * (f / f[np.linalg.norm(p, axis=1) < 1e-6][0] - 1)
    b0 = f[edge].mean()
    m = BR * 0.012**3 / MU0
    poles = np.array([[0, 0, 0], [0, 0, .1], [0, 0, -.1], [0, .1, 0], [0, -.1, 0], [.1, 0, 0], [-.1, 0, 0]])
    c = np.array([[0, 0, RADIUS], [0, 0, -RADIUS]])
    s = 1e6 * dipole_z(poles, c, np.zeros(2), m) / b0
    value = np.r_[0, basis(poles[1:], 12)[0] @ fit(p[edge], d[edge], 12)]
    lines = [f"cube 12 mm, moment {m:.3f} A m2, at z = +-{RADIUS * 1e3:.0f} mm, moment along B0", "",
             "point        cube at +z (ppm)       cube at -z      field before",
             "            absolute  minus centre  minus centre  minus centre (ppm)"]
    for q, name in enumerate(("centre", "z = +10 cm", "z = -10 cm", "y = +10 cm", "y = -10 cm", "x = +10 cm", "x = -10 cm")):
        lines.append(f"{name:12s} {s[q, 0]:7.0f} {s[q, 0] - s[0, 0]:12.0f} {s[q, 1] - s[0, 1]:13.0f} {value[q]:16.0f}")
    a = (s - s[0])[1:3]
    one = -value[2] / a[1, 1]                            # the larger of the two values on the axis of B0
    two = np.linalg.solve(a, -value[1:3])
    full = 1e6 * dipole_z(p[edge], c, np.zeros(2), m) / b0
    lines += ["", f"one cube against the value at -z: {one:.2f} cubes", f"two unknowns: {two[0]:.3f} at +z and {two[1]:.3f} at -z"]
    for name, w in (("none", np.zeros(2)), ("one", np.array([0, one])), ("two", two)):
        after = np.round(value + (s - s[0]) @ w, 6) + 0.0      # no minus sign on a rounded zero
        lines.append(f"{name:5s} poles z {after[1]:6.0f} {after[2]:6.0f}, y {after[3]:6.0f} {after[4]:6.0f}, x {after[5]:6.0f} "
                     f"{after[6]:6.0f}; whole sphere {pp(d[edge] + full @ w):6.0f} ppm")
    write_output(__file__, "d_hand", lines)
    write_csv("ch27-hand.csv", ("i", "before", "after"),
              [(i, value[i], (value + (s - s[0]) @ two)[i]) for i in range(1, 7)])


def out_weight(bench, truth, points=120, noise=200.0):
    """A noisy map of few points: what the program believes, and what the magnet really gets, for each weight."""
    q, v = measured(None, truth, np.random.default_rng(6), points, noise)
    a = 1e6 * dipole_z(q, bench.c, bench.b) / bench.b0
    weights = (1, 2, 5, 10, 20, 50, 100, 200, 500)

    # [start: held]
    def believed_and_true(beta):
        """Free moments (no limits): RMS left at the points used, at points held out, and p-p in the magnet."""
        def solve(k):
            m, t = a[k] - a[k].mean(0), v[k] - v[k].mean()
            return -np.linalg.solve(m.T @ m + beta**2 * np.eye(m.shape[1]), m.T @ t)
        all_points = np.arange(points)
        held = []
        for part in range(5):                            # every fifth point waits outside
            out = all_points % 5 == part
            w = solve(~out)
            e, inside = (v + a @ w), ~out
            held.append((e[out] - e[inside].mean())**2)
        w = solve(all_points)
        rest = v + a @ w
        return np.std(rest), math.sqrt(np.mean(np.concatenate(held))), pp(truth + bench.s @ w), np.abs(w).sum()
    # [end: held]
    rows = [(b, *believed_and_true(b)) for b in weights]
    lines = [f"map of {points} points, noise {noise:.0f} ppm; moments free, no limits, no rounding", "",
             "weight   left at the    left at points   true peak to    total moment",
             "beta     points used    held out (ppm)   peak (ppm)      (6 mm cubes)"]
    lines += [f"{b:5d} {r:12.0f} {h:15.0f} {t:15.0f} {n:14.0f}" for b, r, h, t, n in rows]
    best = min(rows, key=lambda r: r[2])
    lines += ["", f"held-out points choose beta = {best[0]}"]
    lines += ["", "exact map, unlimited moments: what each further step costs",
              "beta   true peak to peak (ppm)   total moment (6 mm cubes)   mass (g)"]
    ladder = []
    for b in (300, 150, 80, 40, 20, 10, 5, 2, 1):
        w = -np.linalg.solve(bench.s.T @ bench.s + b * b * np.eye(len(bench.c)), bench.s.T @ truth)
        n = np.abs(w).sum()
        ladder.append((n * 0.006**3 * 7.5e6, pp(truth + bench.s @ w)))
        lines.append(f"{b:4d} {ladder[-1][1]:15.0f} {n:28.0f} {ladder[-1][0]:18.0f}")
    write_output(__file__, "e_weight", lines)
    write_csv("ch27-weight.csv", ("b", "used", "held", "true"), [r[:4] for r in rows])
    return best[0]


def warm_top(bench):
    """Deviation (ppm) when the temperature rises evenly by 1 K from the lowest to the highest cube."""
    y = bench.g.c[:, 1]
    f = bench.g.by_strength @ (m26.ALPHA * (y - y.min()) / np.ptp(y))
    return 1e6 * (f - f.mean()) / bench.b0


def one(job):
    """One simulated magnet in a worker process."""
    seed, how, kw = job
    rng = np.random.default_rng(seed)
    return rounds(BENCH, BENCH.magnet(rng, **how), rng, **kw)


def start_worker():
    global BENCH
    BENCH = Bench()


def out_answer(bench, p, edge, fields, pool, count=MAGNETS):
    def many(how, **kw):
        return pool.map(one, [(k, how, kw) for k in range(count)], chunksize=2)

    def row(name, h, last=-1):
        a, b = np.array([q[0][0] for q in h]), np.array([q[0][last] for q in h])
        lines.append(f"{name:33s} {np.median(a):6.0f} {np.percentile(b, 5):6.0f} {np.median(b):6.0f}"
                     f" {np.percentile(b, 95):6.0f} {b.max():6.0f} {np.sum(b <= LIMIT):3d}/{len(b)}")
        return np.median(a), np.percentile(b, 5), np.median(b), np.percentile(b, 95), np.sum(b <= LIMIT)
    lines = [f"{count} simulated magnets in every row; peak to peak in the 20 cm sphere; beta = {BETA:.0f} unless named", "",
             "                                  before  after (ppm)               below",
             "case                              median    5 % median   95 %  worst  1600"]
    base = many({})
    result = row("the group's plan, first round", base, 1), row("the group's plan, second round", base)
    cubes = np.array([np.count_nonzero(q[1]) for q in base]), np.array([np.abs(q[1]).sum() for q in base]) * 0.006**3 * 7500
    lines += [f"filled pockets {np.median(cubes[0]):.0f} of {len(bench.c)}, mass {np.median(cubes[1]):.2f} kg", ""]
    perfect = dict(points=400, noise=0, place=0, offset=0, drift=0)
    still = dict(strength=0, common=0, angle=0, place=0)
    tests = {
        "no error in map and shims": ({}, dict(shim=still, chart=perfect)),
        "  only the map without error": ({}, dict(chart=perfect)),
        "  only the shims without error": ({}, dict(shim=still)),
        "beta chosen by held-out points": ({}, dict(beta=None)),
        "50 points, held out": ({}, dict(chart={**MAP, "points": 50}, beta=None)),
        "noise 200 ppm, held out": ({}, dict(chart={**MAP, "noise": 200}, beta=None)),
        "noise 1000 ppm, beta 30": ({}, dict(chart={**MAP, "noise": 1000})),
        "noise 1000 ppm, held out": ({}, dict(chart={**MAP, "noise": 1000}, beta=None)),
        "noise 1000, 1000 points, held out": ({}, dict(chart={**MAP, "noise": 1000, "points": 1000}, beta=None)),
        "reading step 1000 ppm, held out": ({}, dict(chart={**MAP, "step": 1000}, beta=None)),
        "1 K drift, along the bore": ({}, dict(chart={**MAP, "drift": 1.0})),
        "1 K drift, random order": ({}, dict(chart={**MAP, "drift": 1.0, "order": "random"})),
        "1 K drift, first point again": ({}, dict(chart={**MAP, "drift": 1.0, "again": True})),
        "frame 2 mm": ({}, dict(chart={**MAP, "offset": 2e-3})),
        "shims 5 % each": ({}, dict(shim={**SHIM, "strength": 0.05})),
        "shims 5 deg": ({}, dict(shim={**SHIM, "angle": math.radians(5)})),
        "shims 2 mm": ({}, dict(shim={**SHIM, "place": 2e-3})),
        "only 10 mm cubes, or none": ({}, dict(levels=np.array([-1, 0, 1]) * (10 / 6)**3)),
        "no shim cube turned round": ({}, dict(levels=LEVELS[LEVELS >= 0])),
        "one main cube reversed": (dict(reversed_cubes=1), {}),
        "three main cubes reversed": (dict(reversed_cubes=3), {}),
        "loose pockets of chapter 26": (dict(turn=9.5), {})}
    other = {n: row(n, many(how, **kw)) for n, (how, kw) in tests.items()}
    lines += ["", "all building errors of the magnet multiplied:"]
    start = []
    for scale in (1, 1.5, 2, 2.5, 3, 4, 6):
        start.append(row(f"  times {scale}", many(dict(scale=scale))))
    write_csv("ch27-start.csv", ("before", "low", "median", "high"), [v[:4] for v in start])
    lines += ["", "maps of chapter 26 themselves, 20 different sets of map and shim errors:"]
    named_maps = {}
    for name, f in fields.items():
        if name == "design_mT":
            continue
        d = relative(f, edge)[edge]
        h = [rounds(bench, d, np.random.default_rng(100 + k)) for k in range(20)]
        named_maps[name] = row("  " + name[:-3], h), h
    warm = warm_top(bench)
    lin = basis(bench.sphere, 1)[0]
    plain = [pp(q[2] + warm) for q in base]
    lines += ["", f"top 1 K warmer than the bottom: {pp(warm):.0f} ppm alone; after shimming, median {np.median(plain):.0f}, "
              f"95 % {np.percentile(plain, 95):.0f} ppm"]
    flat = [pp(q[2] - lin @ np.linalg.lstsq(lin, q[2], rcond=None)[0]) for q in base]
    lines += [f"linear terms of the shimmed magnets taken out by the gradient coils: median {np.median(flat):.0f} ppm"]
    write_output(__file__, "j_answer", lines)
    bins = np.arange(0, 5001, 250)
    a, b = np.histogram([q[0][0] for q in base], bins)[0], np.histogram([q[0][-1] for q in base], bins)[0]
    write_csv("ch27-histogram.csv", ("x", "before", "after"), [(bins[i], a[i], b[i]) for i in range(len(a))] + [(bins[-1], 0, 0)])
    return result, other, start, named_maps, cubes, (pp(warm), np.median(plain))


def out_example(bench, p, edge, fields, h):
    """The set for the example magnet whose result is nearest to the median of its 20 trials; the map after shimming."""
    last = np.array([q[0][-1] for q in h])
    k = int(abs(last - np.median(last)).argmin())
    history, w, field = h[k]
    d = relative(fields["example_mT"], edge)
    c = INVERSE @ (field - d[edge])                      # the shims alone, continued inwards
    after = d + basis(p, 12)[0] @ c
    after[edge] = field
    b0 = fields["example_mT"][edge].mean()
    rows = ["x_mm,y_mm,z_mm,example_mT,shimmed_mT"]
    rows += [",".join(f"{v:.6g}" for v in (*(1e3 * a), 1e3 * f, 1e3 * b0 * (1 + 1e-6 * s)))
             for a, f, s in zip(p, fields["example_mT"], after)]
    keep(os.path.join(HERE, "field_map_shimmed.csv"), "\n".join(rows) + "\n")
    lines = [f"example magnet: {history[0]:.0f} ppm, after round one {history[1]:.0f}, after round two {history[2]:.0f}", "",
             "pocket content (+ along the magnet's own direction, - turned round):"]
    for v in LEVELS:
        lines.append(f"  {v:+7.2f} units: {np.sum(np.isclose(w, v)):3d}")
    lines += ["", "trays 1 to 16 (rows), pockets along the bore (columns), moment in units of a 6 mm cube:"]
    grid = w.reshape(POCKETS, TRAYS).T
    lines += [" ".join(f"{v:4.0f}" for v in r) for r in grid]
    a, order = basis(p[edge], 12)
    size = {}
    for name, f in (("before", d[edge]), ("after", field)):
        cc = np.linalg.lstsq(a, f, rcond=None)[0]
        size[name] = [pp(a[:, order == n] @ cc[order == n]) for n in range(1, 11)]
    left = named(p[edge], field)
    grad = {q: left[q] * 1e-6 * b0 / 0.1 * 1e3 for q in "xyz"}
    mean = b0 * (1 + 1e-6 * field.mean())
    facts = dict(mean=mean, surface=float(np.std(field)), inside=float(np.std(after[~edge])), grad=grad)
    lines += ["", f"mean field after shimming {mean * 1e3:.3f} mT; RMS deviation {facts['surface']:.0f} ppm on the sphere, "
              f"{facts['inside']:.0f} ppm at the {np.sum(~edge)} points inside",
              "linear terms after shimming (mT/m): " + ", ".join(f"{q} {v:+.4f}" for q, v in grad.items())]
    lines += ["", "order   before   after (ppm, all terms of one order)"]
    lines += [f"{n:4d} {x:9.0f} {y:7.0f}" for n, x, y in zip(range(1, 11), *size.values())]
    write_output(__file__, "j_example", lines)
    write_csv("ch27-byorder.csv", ("n", "before", "after"), list(zip(range(1, 11), *size.values())))
    write_csv("ch27-tray.csv", ("t", "x", "w"), [(t + 1, 100 * PITCH * (i - (POCKETS - 1) / 2), grid[t, i])
                                               for t in range(TRAYS) for i in range(POCKETS)])
    return history, w, facts


def forces(bench, cubes=1):
    """Largest force (N) and torque (N m) of the magnet on a stack of 12 mm cubes, and the field there (T).

    Also the force of an equal stack in the next pocket along the bore. Every stack is one dipole."""
    m, h = cubes * BR * 0.012**3 / MU0, 1e-4
    e = directions(bench.b)
    f = np.zeros_like(bench.c)
    for i in range(3):
        s = np.eye(3)[i] * h
        f[:, i] = m * ((bench.g.far(bench.c + s) - bench.g.far(bench.c - s)) * e).sum(1) / (2 * h)
    b = bench.g.far(bench.c)
    return (np.linalg.norm(f, axis=1).max(), m * np.linalg.norm(np.cross(e, b), axis=1).max(), np.linalg.norm(b, axis=1).max(),
            3e-7 * m**2 / PITCH**4)


def one_cube(bench, distance):
    """Peak to peak (ppm) on the sphere of one 6 mm cube on the axis of B0, moment along B0; 20000 points."""
    return pp(1e6 * dipole_z(sphere_points(0.1, 20000), np.array([[0, 0, distance]]), np.zeros(1))[:, 0] / bench.b0)


def main():
    bench = Bench()
    p, edge, fields = load_map()
    truth = relative(fields["example_mT"], edge)[edge]
    terms, gradients = out_orders(p, edge, fields)
    out_points(bench, truth)
    out_hand(p, edge, fields)
    beta = out_weight(bench, truth)
    with Pool(7, start_worker) as pool:
        result, other, start, maps, cubes, warm = out_answer(bench, p, edge, fields, pool)
    history, w, facts = out_example(bench, p, edge, fields, maps["example_mT"][1])
    force, torque, stray, near = forces(bench)
    stack = forces(bench, 3)
    share = np.linalg.norm(bench.answer) / np.linalg.norm(bench.s)
    write_output(__file__, "d_place", [
        f"trays outside: radius {RADIUS * 1e3:.0f} mm, {TRAYS} trays x {POCKETS} pockets = {len(bench.c)} pockets, "
        f"{PITCH * 1e3:.0f} mm apart, length {PITCH * (POCKETS - 1) * 1e3:.0f} mm",
        "6 mm cube on the axis of B0, moment along B0, peak to peak on the sphere (20000 points):",
        *(f"    {d * 1e3:.0f} mm from the centre: {one_cube(bench, d):.0f} ppm" for d in (RADIUS, 0.143, 0.14)),
        f"12 mm cube outside: force up to {force:.2f} N, torque up to {torque:.3f} N m, field of the magnet up to {stray * 1e3:.1f} mT; "
        f"equal cube in the next pocket {near:.2f} N",
        f"stack of three: force up to {stack[0]:.1f} N, equal stack in the next pocket {stack[3]:.1f} N (dipoles)",
        f"mean field of the example magnet {bench.b0 * 1e3:.3f} mT (design), {fields['example_mT'][edge].mean() * 1e3:.3f} mT (example)",
        f"answer of the main cubes to the shims: {100 * share:.1f} % of the field of the shims"])
    from ch27 import monitor
    drift = monitor.out_drift()
    now = "computed"

    def rec(value, unit, note, tag=now):
        return dict(value=value, unit=unit, note=note, tag=tag, source="companion/ch27/bench.py", retrieved="2026-12-24")
    q1, q2 = result
    publish("ch27", {
        "bench_shimmed_homogeneity_20cm": rec(round(q2[2], -1), "ppm", "peak to peak after two rounds, median of 40 simulated magnets"),
        "bench_shimmed_homogeneity_20cm_p5": rec(round(q2[1], -1), "ppm", "the same, 5 % are below"),
        "bench_shimmed_homogeneity_20cm_p95": rec(round(q2[3], -1), "ppm", "the same, 95 % are below"),
        "bench_shimmed_example_20cm": rec(round(history[-1], -1), "ppm", "column shimmed_mT of companion/ch27/field_map_shimmed.csv; B0 only, no errors of the gradient coils"),
        "bench_shim_warm_top_20cm": rec(round(warm[1], -1), "ppm", "median after shimming when the top is 1 K warmer than the bottom"),
        "bench_shimmed_mean_field": rec(round(facts["mean"] * 1e3, 3), "mT", "mean on the 20 cm sphere, example magnet after shimming, 20 C"),
        "bench_shimmed_rms_surface": rec(round(facts["surface"]), "ppm", "standard deviation on the 20 cm sphere, example magnet"),
        "bench_shimmed_rms_inside": rec(round(facts["inside"]), "ppm", "the same over the 20 mm grid inside the sphere"),
        **{f"bench_shimmed_gradient_{q}": rec(round(v, 4), "mT/m", "linear term left after shimming, example magnet; x along the bore, y up, z along B0")
           for q, v in facts["grad"].items()},
        "bench_outer_diameter_with_trays": rec(0.54, "m", "smallest value: 12 mm cubes at 0.26 m, stacks lying along the tray width, 3 mm of cover", "assumed"),
        "bench_map_points": rec(MAP["points"], "", "points on the 20 cm sphere", "assumed"),
        "bench_map_noise": rec(MAP["noise"], "ppm", "standard deviation of one reading", "assumed"),
        "bench_shim_tray_radius": rec(RADIUS, "m", "centres of the shim cubes, outside the main array", "assumed"),
        "bench_shim_mass": rec(round(float(np.median(cubes[1])), 2), "kg", "shim cubes, median"),
        "bench_example_gradient_x": rec(round(gradients["x"], 3), "mT/m", "linear term of the example magnet before shimming"),
        "bench_example_gradient_y": rec(round(gradients["y"], 3), "mT/m", "the same"),
        "bench_example_gradient_z": rec(round(gradients["z"], 3), "mT/m", "the same"),
        **{k: rec(*v) for k, v in drift.items()},
        **{k: rec(*v) for k, v in __import__("ch27.clinical", fromlist=["x"]).records().items()}})


if __name__ == "__main__":
    main()
