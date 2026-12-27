"""What the balance can prove: worst hiding places of magnetism in a screw or nut, and the limits that exclude them.

A weakly magnetic screw is cut into slices along its axis. Every slice has a non-negative amount of magnetism.
The readings and the field are then linear in these amounts, so the worst screw that still passes has
at most as many magnetic slices as there are readings: all such screws are tried.
"""
from __future__ import annotations

import itertools
import math

import numpy as np

from bookdata import read, write_output
from ch26.field import cube_field
from ch50 import pieces as p

GAP = 0.020                                  # magnet centre to the nearest metal, all readings
NUT_FLATS, NUT_H, NUT_BORE = 0.010, 0.0052, 0.00535      # M6 hexagon nut; bore: mean of the thread
V_NUT = (math.sqrt(3) / 2 * NUT_FLATS**2 - math.pi / 4 * NUT_BORE**2) * NUT_H
NUT_D = math.sqrt(4 / math.pi * math.sqrt(3) / 2) * NUT_FLATS    # disc with the area of the hexagon


SCREW_LIMITS = (25, 15)                      # mg: head down plus tip down; lying
TITANIUM_LIMITS = (5, 2)                     # mg: the same, for a screw that is said to be titanium
NUT_LIMIT = 40                               # mg: both faces together


def slices():
    """Middles, volumes and radii of 1 mm slices: 6 of the head, then 20 of the thread (seat of the head at 6 mm)."""
    z = (np.arange(26) + 0.5) * 1e-3
    head = z < p.HEAD_L
    return z, np.where(head, p.V_HEAD / 6, p.V_THREAD / 20), np.where(head, p.HEAD_R, p.THREAD_R)


def unit_pull(q):
    """Upward pull per susceptibility and volume at the points q above the cube, in mg per m3 (weak magnetism)."""
    side, br = read("ch26", "bench_magnet_cube_side"), read("ch26", "bench_magnet_remanence")

    def b2(x):
        return (cube_field(x, np.zeros((1, 3)), [0.0], side, br)**2).sum(axis=1)
    s = np.array([0, 0, 1e-5])
    return -(b2(q + s) - b2(q - s)) / 2e-5 / (2 * p.MU0) / p.G * 1e6


def disc(radius, n=60, inner=0.0):
    """Points spread evenly over a ring-shaped cross-section."""
    k = np.arange(n) + 0.5
    r, a = np.sqrt(inner**2 + (radius**2 - inner**2) * k / n), math.pi * (1 + math.sqrt(5)) * k
    return r * np.cos(a), r * np.sin(a)


def readings():
    """mg per unit susceptibility of each slice: head down, tip down, lying with the thread middle above the magnet.

    Lying, the rim of the head is 20 mm above the magnet centre, so the axis of the screw is at 25 mm."""
    z, v, r = slices()
    out = np.zeros((3, 26))
    for i in range(26):
        x, y = disc(r[i])
        out[0, i] = unit_pull(np.stack([x, y, np.full(60, GAP + z[i])], 1)).mean() * v[i]
        out[1, i] = unit_pull(np.stack([x, y, np.full(60, GAP + .026 - z[i])], 1)).mean() * v[i]
        out[2, i] = unit_pull(np.stack([np.full(60, z[i] - .016), x, GAP + p.HEAD_R + y], 1)).mean() * v[i]
    return out


def slice_fields(pts):
    """ppm per unit susceptibility at pts, for each screw place and slice: (4, 26, points)."""
    z, v, _ = slices()
    m = np.array([0, 0, p.B0 / p.MU0])
    return np.array([[p.ppm_of(pts, seat + u * (z[i] - p.HEAD_L), m * v[i]) for i in range(26)]
                     for seat, u in p.screw_places()])


def corners(rows, limits):
    """All corner points of {amounts >= 0, rows @ amounts <= limits} as rows of amounts."""
    n = rows.shape[1]
    out = [np.zeros(n)]
    for i in range(n):
        w = np.zeros(n); w[i] = (limits / rows[:, i]).min(); out.append(w)
    for pair in itertools.combinations(range(len(rows)), 2):
        a, lim = rows[list(pair)], limits[list(pair)]
        for i, j in itertools.combinations(range(n), 2):
            sub = a[:, [i, j]]
            if abs(np.linalg.det(sub)) < 1e-12 * np.abs(sub).max()**2:
                continue
            x = np.linalg.solve(sub, lim)
            w = np.zeros(n); w[[i, j]] = x
            if x.min() >= 0 and (rows @ w <= limits * (1 + 1e-9)).all():
                out.append(w)
    return np.array(out)


def worst(fields, amounts):
    """Upper bound for the peak-to-peak of all places together, each place with its own worst piece."""
    hi = sum((amounts @ f).max(axis=0) for f in fields)
    lo = sum((amounts @ f).min(axis=0) for f in fields)
    return float(hi.max() - lo.min())


def nut_places():
    """Centres of the four nuts, flush with the tips of the screws."""
    return [(seat + u * (p.THREAD_L - NUT_H / 2), u) for seat, u in p.screw_places()]


def nut_ppm(pts, chi):
    return sum(p.ppm_of(pts, c, p.moment(chi, V_NUT, NUT_H, NUT_D, u)) for c, u in nut_places())


def nut_rows():
    """mg per unit susceptibility of five slices of a nut, for its two faces."""
    h = NUT_H / 5
    x, y = disc(NUT_D / 2, inner=NUT_BORE / 2)
    a = np.array([unit_pull(np.stack([x, y, np.full(60, GAP + (i + .5) * h)], 1)).mean() * V_NUT / 5 for i in range(5)])
    return np.array([a, a[::-1]])


def nut_fields(pts):
    m, h = np.array([0, 0, p.B0 / p.MU0]), NUT_H / 5
    return np.array([[p.ppm_of(pts, c + u * (i - 2) * h, m * V_NUT / 5) for i in range(5)] for c, u in nut_places()])


def total_bound(pts):
    """Titanium screws and brass nuts that just pass, each with its worst distribution."""
    r = readings()
    a = worst(slice_fields(pts), corners(np.array([r[0] + r[1], r[2]]), np.array(TITANIUM_LIMITS, float)))
    b = worst(nut_fields(pts), corners(nut_rows().sum(axis=0)[None], np.array([float(NUT_LIMIT)])))
    return a + b


def main():
    pts = p.sphere_points(3000)
    r, f = readings(), slice_fields(pts)
    out = ["readings of a uniform screw, mg: head down, tip down, sum; lying"]
    for name, chi in (("1.2", .2), ("1.02", .02), ("1.015", .015), ("1.004", .004), ("titanium", 182e-6)):
        a = r.sum(axis=1) * chi
        out.append(f"{name:<9s} {a[0]:8.2f} {a[1]:7.2f} {a[0]+a[1]:8.2f}; {a[2]:7.2f}")
    two = np.array([r[0] + r[1]])
    c2 = corners(two, np.array([25.0]))
    out.append(f"sum 25 mg only: worst four screws {worst(f, c2):.0f} ppm, four alike "
               f"{max(p.span((f.sum(axis=0).T @ w)) for w in c2):.0f} ppm, slice {c2.sum(axis=0).argmax()}")
    for i in (0, 3, 8, 12, 16, 20, 25):
        w = c2[1 + i]
        out.append(f"  all in slice {i:2d} ({i-5.5:+.1f} mm from the seat): {p.span(f.sum(axis=0).T @ w):5.1f} ppm, lying {r[2] @ w:5.1f} mg")
    thread = np.r_[np.zeros(6), np.ones(20)]
    for nm, w in (("head", 1 - thread), ("thread", thread)):
        w = w * 25 / (two[0] @ w)
        out.append(f"25 mg all in a uniform {nm}: {p.span(f.sum(axis=0).T @ w):.1f} ppm, lying {r[2] @ w:.1f} mg")
    for s2, s3 in ((25, 17), SCREW_LIMITS, (25, 12), TITANIUM_LIMITS):
        c = corners(np.array([two[0], r[2]]), np.array([s2, s3], float))
        out.append(f"limits sum {s2} and lying {s3} mg: worst four {worst(f, c):.1f} ppm")
    out.append(f"nut volume {V_NUT*1e9:.0f} mm3")
    n = nut_rows()
    for chi in (1e-3, .2):
        out.append(f"four nuts, susceptibility {chi}: {p.span(nut_ppm(pts, chi)):.1f} ppm; reading of one face {n[0].sum()*chi:.1f} mg")
    g = nut_fields(pts)
    for lim in (60, NUT_LIMIT, 20):
        c = corners(np.array([n.sum(axis=0)]), np.array([float(lim)]))
        out.append(f"nut, both faces together at most {lim} mg: worst four {worst(g, c):.1f} ppm; uniform "
                   f"{p.span(nut_ppm(pts, lim/n.sum())):.1f} ppm, chi {lim/n.sum():.4f}")
    out.append(f"titanium screws and brass nuts that just pass: at most {total_bound(pts):.1f} ppm together")
    e = read("ch26", "bench_magnet_cube_side"), read("ch26", "bench_magnet_remanence")
    b = float(cube_field(np.array([[0, 0, GAP]]), np.zeros((1, 3)), [0.0], *e)[0, 2])
    out.append(f"field of the cube at 20 mm {b*1e3:.1f} mT; 30 mg there: chi V {p.MU0*GAP*30e-6*p.G/(3*b*b)*1e9:.2f} mm3")
    write_output(__file__, "limits", out)


if __name__ == "__main__":
    main()
