"""What does one stricter line of the requirements page cost?

For every page a linear program looks for the least conductor that satisfies it: cells of about
1.25 cm x 1.25 cm fill the whole space allowed for the windings, and each carries between -1 and +1
of the full current density. This is the method of Ch 22 (design.start_map) with a free page and
the whole space. "No solution" therefore means: no arrangement of these cells does it.
"""
from __future__ import annotations

import numpy as np
from scipy.optimize import linprog

from ch22 import design as D
from ch22 import field as F

TWO_PI = 2 * np.pi
STRAY = (3.0, 5.0)                                 # m, radial and axial distance of the 0.5 mT line
GAP = 0.15                                         # m, from the patient bore (0.35 m) to the first turn


# [start: page]
def page(field=3.0, sphere=0.45, deviation=8.0, stray=STRAY, bore=0.70, length=1.60, outer=0.95, level=0.49e-3,
         density=D.J, cell=0.0125, peak=False):
    """Energy (MJ), conductor (kA km) and, if asked, the peak field on the winding (T) of the magnet
    with the least conductor, or None if there is none. density: A/m^2 of a full cell.
    deviation: peak to peak on the sphere, ppm; bore: patient bore, m; length: windings, m."""
    r_in, half = bore / 2 + GAP, length / 2
    nr, nz = round((outer - r_in) / cell), round(half / cell)
    dr, dz = (outer - r_in) / nr, half / nz
    a, h = (v.ravel() for v in np.meshgrid(r_in + (np.arange(nr) + 0.5) * dr, (np.arange(nz) + 0.5) * dz, indexing="ij"))
    amp = density * dr * dz                            # ampere-turns of a full cell

    def per_cell(r, z):
        up, down = (F.loop_field(a, s * h, r[:, None], z[:, None]) for s in (1, -1))
        return [(u + v) * amp for u, v in zip(up, down)]

    inside = per_cell(*D.sphere_points(sphere / 2))[0]
    rows = [inside, -inside]
    limit = [np.full(len(inside), field * (1 + deviation / 2e6)), np.full(len(inside), -field * (1 - deviation / 2e6))]
    if stray is not None:
        fz, fr = per_cell(*D.stray_points(*stray))
        rows += [np.cos(g) * fz + np.sin(g) * fr for g in np.arange(16) * TWO_PI / 16]
        limit += [np.full(len(fz), level)] * 16
    A, b = np.vstack(rows), np.concatenate(limit)
    centre = 2 * F.loop_zonal(a, h, 0) * amp
    best = linprog(np.r_[a, a], A_ub=np.hstack([A, -A]) / field, b_ub=b / field,
                   A_eq=np.r_[centre, -centre][None] / field, b_eq=[1.0], bounds=(0, 1), method="highs")
    if best.status != 0:
        return None
    share = best.x[: a.size] - best.x[a.size:]
    coils = [(p - dr / 2, p + dr / 2, q - dz / 2, q + dz / 2, s * density) for p, q, s in zip(a, h, share) if abs(s) > 1e-6]
    result = F.energy_from_inductance(coils) / 1e6, 2 * TWO_PI * amp * float(np.sum(a * np.abs(share))) / 1e6
    return result + (peak_on_winding(a, h, share * amp, dr, dz),) if peak else result
# [end: page]


def peak_on_winding(a, h, turns, dr, dz):
    """Largest field at the corners of the cells that carry current. Each cell is 2 x 2 loops."""
    on = np.abs(turns) > 1e-3 * np.abs(turns).max()
    a, h, turns = a[on], h[on], turns[on]
    r = np.concatenate([a + p * dr / 2 for p in (-1, 1) for _ in (0, 1)])
    z = np.concatenate([h + q * dz / 2 for _ in (0, 1) for q in (-1, 1)])
    bz = br = 0.0
    for p in (-1, 1):
        for q in (-1, 1):
            for s in (1, -1):
                fz, fr = F.loop_field(a + p * dr / 4, s * (h + q * dz / 4), r[:, None], z[:, None])
                bz, br = bz + fz @ turns / 4, br + fr @ turns / 4
    return float(np.hypot(bz, br).max())


TEN = {                                            # one number of the page 10 % stricter
    "base": {},
    "field 3.3 T": {"field": 3.3},
    "patient bore 77 cm": {"bore": 0.77},
    "windings 144 cm": {"length": 1.44},
    "sphere 49.5 cm": {"sphere": 0.495},
    "stray 2.7 x 4.5 m": {"stray": (2.7, 4.5)},
    "deviation 7.2 ppm": {"deviation": 7.2},
}
S3 = {"bore": 0.77, "length": 1.44, "sphere": 0.495}
FIVE = {"field": 3.3, "bore": 0.77, "sphere": 0.495, "stray": (2.7, 4.5), "deviation": 7.2}
SIX = {**FIVE, "length": 1.44}
OTHER = {
    "bore 77, outer radius 98.5 cm": {"bore": 0.77, "outer": 0.985},
    "deviation 4 ppm": {"deviation": 4.0},
    "deviation 0.8 ppm": {"deviation": 0.8},
    "sphere 45.36 cm (0.8 % larger)": {"sphere": 0.4536},
    "field 1.5 T": {"field": 1.5},
    "bore 60 cm": {"bore": 0.60},
    "no limit on the stray field": {"stray": None},
    "0.9 mT line at 3 x 5 m": {"level": 0.89e-3},
    "all but length and bore": {k: v for k, v in FIVE.items() if k != "bore"},
    "all but the length": FIVE,
    "all six": SIX,
    "bore, length and sphere": S3,
    "bore and length": {"bore": 0.77, "length": 1.44},
    "length and sphere": {"length": 1.44, "sphere": 0.495},
    "bore and sphere": {"bore": 0.77, "sphere": 0.495},
    "all six, 120 A/mm2": {**SIX, "density": 120e6},
    "all six, 140 A/mm2": {**SIX, "density": 140e6},
    "all six, 150 A/mm2": {**SIX, "density": 150e6},
}
STURDY = {                                         # the same six steps in another basic design
    "cells 1.0 cm": {"cell": 0.010},
    "outer radius 0.90 m": {"outer": 0.90},
    "outer radius 1.05 m": {"outer": 1.05},
    "76 A/mm2": {"density": 76e6},
    "120 A/mm2": {"density": 120e6},
}


def _one(item):
    return item[0], page(**item[1])


def table(cases):
    from concurrent.futures import ProcessPoolExecutor
    with ProcessPoolExecutor(8) as pool:
        return dict(pool.map(_one, cases.items()))


def sturdy():
    """Rise of the energy (%) for the six single steps, in five other basic designs."""
    r = table({(name, step): {**fixed, **TEN[step]} for name, fixed in STURDY.items() for step in TEN})
    return {name: (r[name, "base"][0], [100 * (r[name, step][0] / r[name, "base"][0] - 1) for step in TEN if step != "base"])
            for name in STURDY}
