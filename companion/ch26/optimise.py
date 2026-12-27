"""Choose the ring radii of a two-layer Halbach magnet for the smallest peak-to-peak deviation.

    python optimise.py                          the bench magnet of the book
    python optimise.py --rings 23 --pitch 22 --cube 12 --br 1.35 --rmin 150 --field 47 --sphere 180

Lengths in millimetres, field in millitesla. Two stages: a search over a table of radii (coordinate descent from
random starts), then linear programming on the continuous radii. The first pass treats every cube as a dipole; the
next passes add the difference between dipoles and real cubes with recoil susceptibility as a fixed correction.
The susceptibility here is the one along the magnetization, in every direction: turned_back() repairs the rest.
"""
import argparse
import json
import math
import os
import sys

import numpy as np
from scipy.optimize import linprog

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from ch26.field import MU0, cube_field, dipole_field, directions  # noqa: E402

GAP = 0.0065            # a cube with its corner room needs side + 6.5 mm along a ring and between layers
MAX_RADIUS_STEP = 0.003


def octant(radius, nt=16, nf=8):
    """Points on one eighth of a sphere; mirror symmetry gives the other seven."""
    t, f = np.meshgrid(np.linspace(0, np.pi / 2, nt), np.linspace(0, np.pi / 2, nf), indexing="ij")
    t, f = t.ravel(), f.ravel()
    return radius * np.stack([np.cos(t), np.sin(t) * np.sin(f), np.sin(t) * np.cos(f)], axis=-1)


# [start: ring]
def ring_field(points, x, radius, n, side, br):
    """Bz of n dipoles on a ring at x, and of its mirror image at -x."""
    phi = 2 * np.pi * np.arange(n) / n
    spoke = np.stack([np.zeros(n), np.sin(phi), np.cos(phi)], axis=-1)
    m = directions(2 * phi)                    # directions(b) = (0, sin b, cos b)
    out = np.zeros(len(points))
    for sx in ((x, -x) if x > 1e-9 else (0.0,)):
        r = points[:, None, :] - radius * spoke[None] - [sx, 0, 0]
        d2 = (r**2).sum(-1)
        along = (r * m[None]).sum(-1)
        bz = 3 * r[..., 2] * along / d2 - m[None, :, 2]
        out += (bz / d2**1.5).sum(1)
    return br * side**3 / (4 * np.pi) * out
# [end: ring]


def even_number(radius, side):
    """The largest even number of cubes that fits on a circle."""
    return 2 * math.floor(math.pi * radius / (side + GAP) + 1e-9)


def ppm(field):
    return 1e6 * (field.max() - field.min()) / field.mean()


def rings_to_cubes(x, radius, n):
    """Centres, angles and ring number of all cubes; radius and n have one column per layer."""
    centre, beta, ring = [], [], []
    for i, xi in enumerate(x):
        for sx in ((xi, -xi) if xi > 1e-9 else (0.0,)):
            for r, k in zip(radius[i], n[i]):
                phi = 2 * np.pi * np.arange(k) / k
                centre.append(np.stack([np.full(k, sx), r * np.sin(phi), r * np.cos(phi)], axis=-1))
                beta.append(2 * phi)
                ring.append(np.full(k, round(sx * 1e6)))
    return np.concatenate(centre), np.concatenate(beta), np.concatenate(ring)


# [start: react]
def reaction(centre, beta, side, br, chi):
    """mu0 H at every cube centre and the change of polarization that it causes (tesla).

    chi = (along, across) the magnetization, or one number for both.
    The magnet has three mirror planes, so only one eighth of the cubes is calculated."""
    along, across = np.broadcast_to(chi, 2)
    e = directions(beta)
    sign = np.where(centre < -1e-9, -1, 1)
    first = np.where((sign > 0).all(axis=1))[0]
    place = {tuple(k): i for i, k in enumerate(np.round(centre[first] * 1e7).astype(int))}
    copy = np.array([place[tuple(k)] for k in np.round(np.abs(centre) * 1e7).astype(int)])
    flip = np.stack([sign[:, 0] * sign[:, 2], sign[:, 1] * sign[:, 2], np.ones(len(centre))], axis=-1)
    r = centre[first][:, None] - centre[None]
    d2 = (r**2).sum(-1)
    d2[d2 == 0] = np.inf
    applied = cube_field(centre[first], centre, beta, side, br)          # its own -br/3 included
    h = applied
    for _ in range(3):
        full = h[copy] * flip
        change = across * full + (along - across) * (full * e).sum(axis=1, keepdims=True) * e
        m = change * side**3 / (4 * np.pi)
        h = applied - change[first] / 3 + (3 * r * (r * m[None]).sum(-1, keepdims=True) / d2[..., None]**2.5
                                           - m[None] / d2[..., None]**1.5).sum(1)
    return h[copy] * flip, change
# [end: react]


# [start: pockets]
def turned_back(centre, beta, side, br, chi, grid=math.radians(0.01)):
    """Pocket angles: each cube is turned back by the tilt that its larger softness across causes."""
    along, across = chi
    pocket = beta
    for _ in range(3):
        h, _ = reaction(centre, pocket, side, br, chi)
        e = directions(pocket)
        h_across = e[:, 2] * h[:, 1] - e[:, 1] * h[:, 2]          # positive towards growing beta
        pocket = beta - np.round((across - along) * h_across / br / grid) * grid
    return pocket
# [end: pockets]


def true_field(points, x, radius, n, side, br, chi, pocket=None):
    centre, beta, _ = rings_to_cubes(x, radius, n)
    beta = beta if pocket is None else pocket
    _, change = reaction(centre, beta, side, br, chi)
    return (cube_field(points, centre, beta, side, br)
            + dipole_field(points, centre, change * side**3 / MU0))[:, 2]


def dipole_sum(points, x, radius, n, side, br):
    return sum(ring_field(points, xi, r, k, side, br) for xi, rr, nn in zip(x, radius, n) for r, k in zip(rr, nn))


def search(table, target, rng):
    """Coordinate descent: table[ring, option, point]; one or two rings change at a time."""
    nx, no, _ = table.shape

    def cost(f):
        mean = f.mean(-1)
        return 1e6 * (f.max(-1) - f.min(-1)) / mean + 3e5 * np.maximum(0, 1 - mean / target)

    v = rng.integers(0, no, nx)
    f = table[np.arange(nx), v].sum(0)
    now = cost(f)
    while True:
        best, move = now, None
        for i in range(nx):
            fi = f - table[i, v[i]]
            c = cost(fi + table[i])
            if c.min() < best - 1e-6:
                best, move = c.min(), ((i, c.argmin()),)
            for j in range(i + 1, nx):
                c = cost(fi - table[j, v[j]] + table[i][:, None] + table[j][None])
                k = np.unravel_index(c.argmin(), c.shape)
                if c[k] < best - 1e-6:
                    best, move = c[k], ((i, k[0]), (j, k[1]))
        if move is None:
            return v
        for i, k in move:
            v[i] = k
        f = table[np.arange(nx), v].sum(0)
        now = cost(f)


def polish(points, x, radius, n, side, br, low, high, target, extra=0.0):
    """Sequential linear programming: smallest (max - min) with mean field >= target."""
    m, step, layer_gap = radius.size, MAX_RADIUS_STEP, side + GAP

    def score(f, r):
        return (ppm(f) + 3e6 * max(0, 0.9998 - f.mean() / target)
                + 1e7 * max(0, (layer_gap - np.diff(r, axis=1)).max() - 1e-6))

    f = extra + dipole_sum(points, x, radius, n, side, br)
    for _ in range(30):
        jac = np.stack([(ring_field(points, xi, r + 2e-4, k, side, br) - ring_field(points, xi, r - 2e-4, k, side, br))
                        / 4e-4 for xi, rr, nn in zip(x, radius, n) for r, k in zip(rr, nn)], axis=1)
        g, y = jac * 1e-3 / f.mean() * 1e6, f / f.mean() * 1e6            # ppm per millimetre, ppm
        one, zero = np.ones((len(f), 1)), np.zeros((len(f), 1))
        rows = [np.hstack([g, zero, -one]), np.hstack([-g, one, zero]), np.r_[-g.mean(0), 0, 0][None]]
        rhs = [-y, y, [1e6 * (1 - target / f.mean())]]
        for i in range(len(x)):
            row = np.zeros(m + 2)
            row[2 * i], row[2 * i + 1] = 1, -1
            rows.append(row[None])
            rhs.append([(radius[i, 1] - radius[i, 0] - layer_gap) * 1e3])
        lo = np.minimum(np.maximum((low - radius).ravel(), -step), 0) * 1e3
        hi = np.maximum(np.minimum((high - radius).ravel(), step), 0) * 1e3
        sol = linprog(np.r_[np.zeros(m), -1, 1], A_ub=np.vstack(rows), b_ub=np.concatenate(rhs),
                      bounds=[*zip(lo, hi), (None, None), (None, None)])
        if sol.x is not None:
            r2 = radius + sol.x[:m].reshape(radius.shape) * 1e-3
            f2 = extra + dipole_sum(points, x, r2, n, side, br)
            if score(f2, r2) < score(f, radius):
                radius, f = r2, f2
                continue
        step /= 2
        if step < 2e-5:
            break
    return radius, ppm(f)


def snap(points, x, radius, n, side, br, target, extra, grid=1e-4):
    """Radii on a workshop grid (0.1 mm): one or two rings move by one grid step while the deviation falls."""
    radius = np.round(radius / grid) * grid
    base = extra + dipole_sum(points, x, radius, n, side, br)
    d = np.array([[(ring_field(points, xi, r + h, k, side, br) - ring_field(points, xi, r, k, side, br))
                   for h in (-grid, 0, grid)] for xi, rr, nn in zip(x, radius, n) for r, k in zip(rr, nn)])
    state = np.zeros(len(d), int)
    f, flat = base, radius.ravel()
    lowest = np.tile([radius.min(), 0.0], len(x))
    while True:
        best = None
        for i in range(len(d)):
            for a in (-1, 0, 1):
                if abs(state[i] + a) > 1 or flat[i] + (state[i] + a) * grid < lowest[i] - 1e-9:
                    continue
                fi = f - d[i, state[i] + 1] + d[i, state[i] + a + 1]
                for j in range(i, len(d)):
                    for b in ((0,) if j == i else (-1, 0, 1)):
                        if abs(state[j] + b) > 1 or flat[j] + (state[j] + b) * grid < lowest[j] - 1e-9:
                            continue
                        g = fi if j == i else fi - d[j, state[j] + 1] + d[j, state[j] + b + 1]
                        if ppm(g) < (best[0] if best else ppm(f)) - 1e-6 and g.mean() > target * 0.9995:
                            trial = (flat + state * grid)
                            trial[i] += a * grid
                            trial[j] += b * grid if j != i else 0
                            if np.diff(trial.reshape(-1, 2), axis=1).min() > side + GAP - 1e-9:
                                best = (ppm(g), i, a, j, b, g)
        if best is None:
            return np.round((flat + state * grid).reshape(radius.shape), 6)
        _, i, a, j, b, f = best
        state[i] += a
        state[j] += b if j != i else 0


def design(rings=25, pitch=0.022, side=0.012, br=1.35, r_min=0.163, r_max=0.203, target=0.05, sphere=0.2, chi=0.05,
           starts=1, seed=30, report=print):
    points = octant(sphere / 2)
    x = (np.arange(rings) - (rings - 1) / 2) * pitch
    x = x[x > -1e-9]
    layer = side + GAP
    options = np.array([(r, r + layer + g) for r in np.arange(r_min, r_max + 1e-9, 0.004) for g in (0.0025, 0.0065, 0.0105)])
    count = np.array([[even_number(r, side) for r in o] for o in options])
    table = np.array([[sum(ring_field(points, xi, r, k, side, br) for r, k in zip(o, c))
                       for o, c in zip(options, count)] for xi in x])
    aim, best = target * 1.02, None
    for s in range(starts):
        v = search(table, aim, np.random.default_rng(seed + s))
        n = count[v]
        low = np.maximum(r_min, n * layer / (2 * math.pi))
        high = np.stack([np.full(len(x), r_max), np.full(len(x), r_max + layer + 0.012)], axis=1)
        r, dev = polish(points, x, options[v], n, side, br, low, high, aim)
        report(f"start {s + 1}: {dev:6.0f} ppm (dipoles), {2 * n.sum() - n[0].sum()} cubes")
        if best is None or dev < best[0]:
            best = (dev, r, n, low, high)
    _, r, n, low, high = best
    for _ in range(3):
        extra = true_field(points, x, r, n, side, br, chi) - dipole_sum(points, x, r, n, side, br)
        r, _ = polish(points, x, r, n, side, br, low, high, target, extra)
        f = true_field(points, x, r, n, side, br, chi)
        report(f"real cubes, recoil included: {ppm(f):6.0f} ppm, {f.mean() * 1e3:.2f} mT")
    extra = true_field(points, x, r, n, side, br, chi) - dipole_sum(points, x, r, n, side, br)
    r = snap(points, x, r, n, side, br, target, extra)
    f = true_field(points, x, r, n, side, br, chi)
    report(f"radii on a 0.1 mm grid:      {ppm(f):6.0f} ppm, {f.mean() * 1e3:.2f} mT")
    return x, r, n


if __name__ == "__main__":
    a = argparse.ArgumentParser(description="ring radii of a two-layer Halbach magnet")
    for name, value in (("rings", 25), ("pitch", 22.0), ("cube", 12.0), ("br", 1.35), ("rmin", 163.0), ("rmax", 203.0),
                        ("field", 50.0), ("sphere", 200.0), ("chi", 0.05), ("starts", 1), ("seed", 30)):
        a.add_argument("--" + name, type=type(value), default=value)
    a.add_argument("--save", default="")
    o = a.parse_args()
    x, r, n = design(o.rings, o.pitch / 1e3, o.cube / 1e3, o.br, o.rmin / 1e3, o.rmax / 1e3, o.field / 1e3,
                     o.sphere / 1e3, o.chi, o.starts, o.seed)
    for xi, rr, nn in zip(x, r, n):
        print(f"x = +-{xi * 1e3:5.0f} mm   radii {rr[0] * 1e3:7.2f} {rr[1] * 1e3:7.2f} mm   cubes {nn[0]} {nn[1]}")
    if o.save:
        with open(o.save, "w", encoding="utf-8") as fh:
            json.dump({"x": x.tolist(), "r": r.tolist(), "n": n.tolist()}, fh)
