"""How the coils of the clinical magnet are found, in three steps.

1. `start_map`   linear programming: which cells of the allowed space should carry current?
2. `refine`      the eight blocks seen in step 1: ends and thicknesses, by repeated linear programs
3. `whole_turns` whole numbers of layers and turns; the positions are adjusted once more
"""
from __future__ import annotations

import numpy as np
from scipy.optimize import linprog

from ch22.field import TWO_PI, field, loop_field, loop_zonal

B0 = 3.0                                 # T, clinical_field
CURRENT = 500.0                          # A (A-001)
CELL_Z, CELL_R = 3.0e-3, 1.75e-3         # m, insulated conductor (A-441)
J = CURRENT / (CELL_Z * CELL_R)          # A/m^2, mean of the winding
R_IN, R_OUT, HALF = 0.500, 0.950, 0.800  # m, space for the windings (A-440)
R_DSV = 0.225                            # m, sphere of 45 cm
STRAY = (3.0, 5.0, 0.49e-3)              # m radial, m axial, T: just below 0.5 mT
PPM = 4.0                                # allowed deviation on the sphere, plus or minus


def stray_points(radial, axial, n=13):
    t = np.linspace(0, np.pi / 2, n)
    return radial * np.sin(t), axial * np.cos(t)


def sphere_points(radius=R_DSV, n=37):
    t = np.linspace(0, np.pi / 2, n)
    return radius * np.sin(t), radius * np.cos(t)


# [start: linear program]
def start_map(d=0.01, half=HALF, stray=STRAY, depth=0.10):
    """Cells of 1 cm x 1 cm, each with a share of -1 ... +1 of the full current density.
    Allowed cells: `depth` next to the bore, 5 cm at the outside. Least conductor volume,
    subject to a uniform sphere and a weak stray field (stray=None: no shield, no limit)."""
    z = np.arange(d / 2, half, d)
    radii = np.concatenate([np.arange(R_IN + d / 2, R_IN + depth, d), np.arange(R_OUT - 0.05 + d / 2, R_OUT, d)])
    if stray is None:
        radii = radii[radii < 0.8]
    a, h = (v.ravel() for v in np.meshgrid(radii, z, indexing="ij"))

    def per_cell(r, zz):
        up, down = (loop_field(a, s * h, r[:, None], zz[:, None]) for s in (1, -1))
        return [(u + v) * J * d * d for u, v in zip(up, down)]

    sphere = per_cell(*sphere_points())[0]
    rows = [sphere, -sphere]
    limit = [np.full(len(sphere), B0 * (1 + PPM * 1e-6)), np.full(len(sphere), -B0 * (1 - PPM * 1e-6))]
    if stray is not None:
        fz, fr = per_cell(*stray_points(*stray[:2]))
        rows += [np.cos(g) * fz + np.sin(g) * fr for g in np.arange(16) * TWO_PI / 16]
        limit += [np.full(len(fz), stray[2])] * 16
    A, b = np.vstack(rows), np.concatenate(limit)
    centre = 2 * loop_zonal(a, h, 0) * J * d * d
    # share = plus - minus, both between 0 and 1, so that |share| is linear
    best = linprog(np.r_[a, a], A_ub=np.hstack([A, -A]) / B0, b_ub=b / B0,
                   A_eq=np.r_[centre, -centre][None] / B0, b_eq=[1.0], bounds=(0, 1), method="highs")
    return a, h, best.x[: a.size] - best.x[a.size:]
# [end: linear program]


def blocks(x, r_in=R_IN, r_out=R_OUT, j=J):
    """x = (lower end, upper end, thickness) of three main coils and the shielding coil."""
    main = [(r_in, r_in + x[3 * i + 2], x[3 * i], x[3 * i + 1], j) for i in range(3)]
    return main + [(r_out - x[11], r_out, x[9], x[10], -j)]


def volume(coils):
    """Winding volume, both halves (m^3)."""
    return sum(TWO_PI * (a2**2 - a1**2) * (z2 - z1) for a1, a2, z1, z2, _ in coils)


def _state(coils, b0, stray, sphere):
    ppm = 1e6 * (field(coils, *sphere)[0] / b0 - 1)
    bz, br = field(coils, *stray_points(*stray[:2]))
    g = np.arange(24)[:, None] * TWO_PI / 24
    return ppm, ((np.cos(g) * bz + np.sin(g) * br) / stray[2]).ravel()


def _descend(x, make, cost, lower, upper, G, h, ppm_max, b0, stray, r_dsv, steps, first=0.02):
    """Repeated linear programs: replace all curves by tangents, move a limited step, accept
    the step only if cost + penalty falls. Penalties let the search start outside the limits."""
    sphere = sphere_points(r_dsv)
    state = lambda y: _state(make(y), b0, stray, sphere)                       # noqa: E731

    def merit(y, s):
        return cost(y) + 6e-3 * max(0, np.abs(s[0]).max() - ppm_max) + 6 * max(0, s[1].max() - 1)

    s, step, e, n = state(x), first, 1e-5, len(x)
    m = merit(x, s)
    for _ in range(steps):
        moved = [state(x + e * u) for u in np.eye(n)]
        d0, d1 = (np.array([(q[k] - s[k]) / e for q in moved]).T for k in (0, 1))
        dc = np.array([(cost(x + e * u) - cost(x)) / e for u in np.eye(n)])
        p, q = len(d0), len(d1)
        A = np.vstack([np.c_[d0, -np.ones(p), np.zeros(p)], np.c_[-d0, -np.ones(p), np.zeros(p)],
                       np.c_[d1, np.zeros(q), -np.ones(q)], np.c_[G, np.zeros((len(G), 2))]])
        b = np.concatenate([ppm_max - s[0], ppm_max + s[0], 1 - s[1], h - G @ x])
        gain = 0.0
        while step > 1e-7:
            box = [(max(-step, lo - v), min(step, up - v)) for lo, up, v in zip(lower, upper, x)]
            r = linprog(np.r_[dc, 6e-3, 6], A_ub=A, b_ub=b, bounds=box + [(0, None)] * 2, method="highs")
            if r.status == 0:
                y = x + r.x[:n]
                t = state(y)
                if merit(y, t) < m - 1e-9:
                    gain, x, s, m, step = m - merit(y, t), y, t, merit(y, t), min(1.5 * step, 0.05)
                    break
            step /= 3
        if gain < 1e-7:
            break
    return x, float(np.abs(s[0]).max()), float(s[1].max()) * stray[2]


def order_rules(gap=0.020, first=0.005):
    """Upper halves do not cross z = 0, neighbouring main coils keep a distance."""
    G, h = np.zeros((3, 12)), np.array([-first, -gap, -gap])
    G[0, 0] = -1
    G[1, [1, 3]] = 1, -1
    G[2, [4, 6]] = 1, -1
    return G, h


def refine(start, half=HALF, j=J, r_in=R_IN, r_out=R_OUT, b0=B0, stray=STRAY, r_dsv=R_DSV,
           ppm=PPM, steps=60):
    """Least winding volume for given limits: (x, largest deviation in ppm, stray field in T)."""
    make = lambda x: blocks(x, r_in, r_out, j)                                 # noqa: E731
    low = [0.005, 0.02, 0.004] * 3 + [0.005, 0.02, 0.004]
    high = [half, half, 0.16] * 3 + [half, half, 0.09]
    x = np.clip(np.asarray(start, float), low, high)
    return _descend(x, make, lambda v: volume(make(v)), low, high, *order_rules(), ppm, b0, stray, r_dsv, steps)


def turns_of(x):
    """Whole layers (even: the wire ends where it began) and whole turns per layer."""
    out = []
    for i in range(4):
        layers = 2 * round(x[3 * i + 2] / CELL_R / 2)
        per_layer = round((x[3 * i + 1] - x[3 * i]) * x[3 * i + 2] / (CELL_Z * CELL_R) / layers)
        out.append((layers, per_layer))
    return out


def wound(y, turns):
    """Coils from whole turns. y = four centres, three inner radii, outer radius of the shield."""
    out = []
    for i, (layers, per_layer) in enumerate(turns):
        t, w = layers * CELL_R, per_layer * CELL_Z
        a1 = y[4 + i] if i < 3 else y[7] - t
        out.append((a1, a1 + t, y[i] - w / 2, y[i] + w / 2, J if i < 3 else -J))
    return out


def whole_turns(x, turns):
    """Positions (rounded to 0.001 mm) that restore the field after rounding the turns."""
    w = [n * CELL_Z for _, n in turns]
    low = [0.005 + w[0] / 2, 0.0, 0.0, 0.0] + [R_IN] * 3 + [R_OUT - 0.012]
    high = [HALF - v / 2 for v in w] + [R_IN + 0.008] * 3 + [R_OUT]
    y = np.array([(x[3 * i] + x[3 * i + 1]) / 2 for i in range(4)] + [R_IN + 0.002] * 3 + [R_OUT - 0.002])
    G, h = np.zeros((2, 8)), np.array([-0.02 - (w[0] + w[1]) / 2, -0.02 - (w[1] + w[2]) / 2])
    G[0, [0, 1]] = 1, -1
    G[1, [1, 2]] = 1, -1
    make = lambda v: wound(v, turns)                                           # noqa: E731
    y, ppm, stray = _descend(np.clip(y, low, high), make, lambda v: 0.0, low, high, G, h, 0.0, B0,
                             STRAY, R_DSV, 60, first=0.004)
    return np.round(y, 6), ppm, stray


def choose_turns(x):
    """Eighteen neighbours of the rounded turns (one turn more or fewer in the layers of the
    two inner coils; two layers more in the end coil): the smallest deviation wins."""
    (l1, n1), (l2, n2), (l3, n3), shield = turns_of(x)
    ends = [(l3, n3), (l3 + 2, round(l3 * n3 / (l3 + 2)))]
    best = None
    for i in (0, -1, 1):
        for k in (0, -1, 1):
            for end in ends:
                t = [(l1, n1 + i), (l2, n2 + k), end, shield]
                y, ppm, _ = whole_turns(x, t)
                if best is None or ppm < best[0]:
                    best = (ppm, t, y)
    return best[1], best[2]
