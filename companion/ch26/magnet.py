"""The 50 mT Halbach magnet of the bench machine: field, tolerances, sorting, forces, temperature, stray field.

    python magnet.py            all outputs of the chapter, the CSV files of the figures and the handover file

The ring radii came from optimise.py. Axes: x along the bore, y up, z along B0.
"""
import math
import os
import sys
from functools import lru_cache

import numpy as np
from scipy.special import sph_harm_y

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bookdata import keep, publish, read, write_csv, write_output  # noqa: E402

from ch26.field import MU0, cube_field, cube_on_axis, dipole_field, directions, face_charges, force_torque  # noqa: E402
from ch26.optimise import dipole_sum, octant, ppm, reaction, rings_to_cubes, true_field, turned_back  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
SIDE, BR, DENSITY = 0.012, 1.35, 7500.0
CHI = (0.05, 0.15)                                    # recoil susceptibility along and across the magnetization
ALPHA = -0.0012                                       # remanence, per kelvin
GRADES = {"N48": (1.40, 955e3, -0.0075), "N45H": (1.35, 1353e3, -0.00605)}   # Br, least HcJ, its coefficient
HEAT_CAPACITY, GAMMA = 460.0, 42.577e6
# [start: rings]
PITCH = 0.022
RADII = [(202.4, 220.9), (187.9, 206.5), (188.4, 217.9), (201.9, 220.5), (181.4, 206.1), (182.5, 212.0),
         (192.2, 212.0), (203.0, 221.5), (165.8, 184.3), (163.0, 182.6), (163.0, 182.5), (163.0, 182.6),
         (163.1, 182.5)]                              # mm, from the middle ring outwards
NUMBERS = [(66, 72), (60, 66), (64, 74), (60, 70), (60, 70), (62, 72), (64, 72), (56, 64)] + 5 * [(54, 62)]
# [end: rings]
X, R, N = PITCH * np.arange(len(RADII)), np.array(RADII) / 1e3, np.array(NUMBERS)

# workmanship assumed for "as built": standard deviations, and one turn of each cube in the direction of its torque
STRENGTH, ANGLE, PLACE, RING, TURN = 0.005, math.radians(0.2), 1e-4, 2e-4, math.radians(0.1)


def sphere_points(radius, n=400):
    k = np.arange(n) + 0.5
    t, f = np.arccos(1 - 2 * k / n), math.pi * (1 + 5**0.5) * k
    return radius * np.stack([np.cos(t), np.sin(t) * np.sin(f), np.sin(t) * np.cos(f)], axis=-1)


@lru_cache
def _pockets():
    c, rule, _ = rings_to_cubes(X, R, N)
    return turned_back(c, rule, SIDE, BR, CHI)


def pocket_angles(c, rule):
    """Angle of every pocket: twice the position, less the calculated tilt of the magnetization."""
    return _pockets()


class Magnet:
    """All cubes with their reaction, and the response of the field on the 20 cm sphere to every small error."""

    def __init__(self, corrected=True, chi=CHI):
        self.c, self.rule, self.ring = rings_to_cubes(X, R, N)
        self.b = pocket_angles(self.c, self.rule) if corrected else self.rule
        self.e = directions(self.b)
        self.h, self.change = reaction(self.c, self.b, SIDE, BR, chi)
        self.total = BR * self.e + self.change                        # polarization, tesla
        self.moment = BR * SIDE**3 / MU0
        self.sphere = sphere_points(0.1)
        self.f0 = self.field(self.sphere)[:, 2]
        self.centre = self.field(np.zeros((1, 3)))[0, 2]

    def field(self, points):
        return cube_field(points, self.c, self.b, SIDE, BR) + dipole_field(points, self.c, self.change * SIDE**3 / MU0)

    def far(self, points):
        return dipole_field(points, self.c, self.total * SIDE**3 / MU0)

    # [start: responses]
    def unit(self, c, b, d=None):
        """Bz on the sphere of each cube alone (dipole): rows points, columns cubes."""
        d, r = directions(b) if d is None else d, self.sphere[:, None] - c[None]
        d2 = (r**2).sum(-1)
        return BR * SIDE**3 / (4 * np.pi) * (3 * r[..., 2] * (r * d[None]).sum(-1) / d2 - d[None, :, 2]) / d2**1.5

    def responses(self):
        h, w = 1e-4, 1e-3
        self.by_strength = self.unit(self.c, self.b)                             # per relative change
        self.by_angle = (self.unit(self.c, self.b + w) - self.unit(self.c, self.b - w)) / (2 * w)    # per radian
        self.by_lean = self.unit(self.c, self.b, np.tile([1.0, 0, 0], (len(self.c), 1)))   # out of the plane, radian
        self.by_place = [(self.unit(self.c + s, self.b) - self.unit(self.c - s, self.b)) / (2 * h)
                         for s in np.eye(3) * h]                                 # per metre
    # [end: responses]

    def torque(self):
        """Torque of all other cubes on each cube, positive in the direction of growing beta (N m)."""
        others = self.h + self.total / 3
        t = (self.e[:, 2] * others[:, 1] - self.e[:, 1] * others[:, 2]) * self.moment
        return np.where(np.abs(t) < 1e-6, 0.0, t)                     # exactly zero on the two axes of symmetry

    # [start: errors]
    def errors(self, rng, strength=STRENGTH, angle=ANGLE, place=PLACE, ring=RING, turn=TURN):
        """One possible set of building errors: strength, two angles (rad) and place (m) of every cube.

        A ring moves as a whole: one standard deviation for x, y, z or three."""
        n = len(self.c)
        d_strength = rng.normal(0, strength, n)
        d_angle = rng.normal(0, angle, (n, 2))                        # in the plane of the ring, out of it
        d_angle[:, 0] += turn * np.sign(self.torque_)
        d_place = rng.normal(0, place, (n, 3))
        _, number = np.unique(self.ring, return_inverse=True)
        d_place += rng.normal(0, ring, (number.max() + 1, 3))[number]
        return d_strength, d_angle, d_place

    def built(self, errors):
        """Bz on the sphere with these errors, to first order."""
        s, a, p = errors
        return (self.f0 + self.by_strength @ s + self.by_angle @ a[:, 0] + self.by_lean @ a[:, 1]
                + sum(g @ p[:, i] for i, g in enumerate(self.by_place)))
    # [end: errors]


# [start: ideal]
def ideal_cylinder(br, inner, outer):
    """Field inside an infinitely long cylinder with continuously turning magnetization (tesla)."""
    return br * math.log(outer / inner)


def length_factor(length, radius):
    """Centre field of a thin cylinder of finite length over that of an infinite one."""
    s = length / math.hypot(length, 2 * radius)
    return s * (3 - s * s) / 2
# [end: ideal]


def long_ring_harmonics(k, n_cubes, orders):
    """Weight of (r/R)^n in the field of n_cubes line dipoles whose angle is k times the position (1 = all agree)."""
    phi = 2 * np.pi * np.arange(n_cubes) / n_cubes
    return [abs(np.exp(1j * (k - 2 - n) * phi).mean()) for n in orders]


def order_fit(points, field, top=10):
    """Least squares with all spherical terms up to order top; polar axis x."""
    r = np.linalg.norm(points, axis=1)[0]
    theta, phi = np.arccos(points[:, 0] / r), np.arctan2(points[:, 1], points[:, 2])
    columns, order = [], []
    for n in range(top + 1):
        for m in range(n + 1):
            y = sph_harm_y(n, m, theta, phi)
            columns.append(y.real)
            order.append(n)
            if m:
                columns.append(y.imag)
                order.append(n)
    a, order = np.stack(columns, axis=1), np.array(order)
    return a, order, np.linalg.lstsq(a, field, rcond=None)[0]


def order_table(points, field, top=10):
    """Peak-to-peak value on the sphere of all terms of one order n together (ppm)."""
    a, order, coefficient = order_fit(points, field, top)
    mean = field.mean()
    return {n: 1e6 * np.ptp(a[:, order == n] @ coefficient[order == n]) / mean for n in range(1, top + 1)}


def without_orders(points, field, last):
    """The field less its terms of order 1 to last."""
    a, order, coefficient = order_fit(points, field)
    low = (order > 0) & (order <= last)
    return field - a[:, low] @ coefficient[low]


def pair_force(ca, ma, cb, mb):
    """Force on the dipoles a from the dipoles b (newton), every pair; sum over all of a."""
    total = np.zeros(3)
    for s in range(0, len(ca), 300):
        r = ca[s:s + 300, None] - cb[None]
        d = np.sqrt((r**2).sum(-1, keepdims=True))
        u, m1, m2 = r / d, ma[s:s + 300, None], mb[None]
        a, b = (m1 * u).sum(-1, keepdims=True), (m2 * u).sum(-1, keepdims=True)
        f = 3 * MU0 / (4 * np.pi) / d**4 * (a * m2 + b * m1 + (m1 * m2).sum(-1, keepdims=True) * u - 5 * a * b * u)
        total += f.sum(axis=(0, 1))
    return total


def least_temperature_of_loss(br, hcj, beta, load, margin=1.0):
    """Temperature (C) at which load*Br(T)/mu0 reaches margin*HcJ(T)."""
    h, c = load * br / MU0, hcj * margin
    return 20 + (c - h) / (-beta * c + ALPHA * h)


def distances(magnet, d, level, moments=None):
    """Distance from the centre at which |B| falls to level, along each row of d, by halving an interval (m)."""
    d = np.atleast_2d(np.asarray(d, float))
    d = d / np.linalg.norm(d, axis=1, keepdims=True)
    m = magnet.total * SIDE**3 / MU0 if moments is None else moments
    near, far = np.full(len(d), 0.27), np.full(len(d), 1.8)
    for _ in range(11):
        middle = (near + far) / 2
        above = np.linalg.norm(dipole_field(middle[:, None] * d, magnet.c, m), axis=1) > level
        near, far = np.where(above, middle, near), np.where(above, far, middle)
    return (near + far) / 2


def write_demagnetization():
    """Model curves for the figure: straight recoil line, then a rounded fall that crosses zero at HcJ."""
    t = np.linspace(0, 1, 101)
    rows = []
    br, hc, beta = GRADES["N48"]
    for u in t:
        row = [u]
        for temperature in (20, 80):
            b0, h0 = br * (1 + ALPHA * (temperature - 20)), hc * (1 + beta * (temperature - 20))
            h = u * h0
            j = b0 * (1 - 0.05 * MU0 * h / b0) * max(0.0, 1 - u**24)
            row += [-h / 1e3, j, j - MU0 * h]
        rows.append(row)
    write_csv("ch26-demag.csv", ("u", "h20", "j20", "b20", "h80", "j80", "b80"), rows)


def reverse_field_inside(i, n=24):
    """-H along the magnetization over Br/mu0 at n^3 points inside cube i."""
    u = ((np.arange(n) + 0.5) / n - 0.5) * SIDE
    q = np.stack([v.ravel() for v in np.meshgrid(u, u, u)], axis=-1)
    e, side_ = G.e[i], np.array([0, G.e[i, 2], -G.e[i, 1]])
    p = G.c[i] + q[:, :1] * [1.0, 0, 0] + q[:, 1:2] * side_ + q[:, 2:] * e
    own = np.where(np.arange(len(G.c)) == i, 0.0, 1.0)
    moment = (G.change * own[:, None]) * SIDE**3 / MU0
    return -((cube_field(p, G.c, G.b, SIDE, BR) + dipole_field(p, G.c, moment)) @ e) / BR


def out_material():
    lines = ["grade   Br (T)  least HcJ   reverse field in the array (kA/m) and HcJ at",
             "                (kA/m)       20 C          60 C          80 C         100 C"]
    load = G.load
    rows = []
    for g, (br, hc, beta) in GRADES.items():
        cells = []
        for t in (20, 60, 80, 100):
            cells.append(f"{load * br * (1 + ALPHA * (t - 20)) / MU0 / 1e3:4.0f} {hc * (1 + beta * (t - 20)) / 1e3:5.0f}")
        lines.append(f"{g:6s} {br:5.2f}  {hc / 1e3:7.0f}   " + "    ".join(cells))
        rows.append((g, least_temperature_of_loss(br, hc, beta, load), least_temperature_of_loss(br, hc, beta, load, 0.8)))
    lines += ["", f"reverse field at the cube centre: {G.load_min:.3f} to {load:.3f} of Br/mu0 (single cube 0.333)"]
    lines += [f"{g}: field reaches HcJ at {a:.0f} C, 0.8 HcJ at {b:.0f} C" for g, a, b in rows]
    inside = reverse_field_inside(int(np.argmax(-(G.h * G.e).sum(axis=1))))
    peak = inside.max()
    lines += ["", "inside the worst cube, 24 x 24 x 24 points (reverse field over Br/mu0):",
              f"  median {np.median(inside):.3f}, 10 % of the volume above {np.percentile(inside, 90):.2f}, largest {peak:.2f}"]
    limits = {}
    for g, (br, hc, beta) in GRADES.items():
        limits[g] = least_temperature_of_loss(br, hc, beta, peak, 0.8)
        lines.append(f"  {g}: largest value reaches 0.8 HcJ at {limits[g]:.0f} C")
        for t in (20, 80, 110):
            q = inside * br * (1 + ALPHA * (t - 20)) / MU0 / (hc * (1 + beta * (t - 20)))
            lines.append(f"    {t:3d} C: largest {q.max():.2f} HcJ; volume above HcJ {100 * np.mean(q > 1):.0f} %, "
                         f"above 0.9 HcJ {100 * np.mean(q > 0.9):.0f} %")
    write_output(__file__, "a_material", lines)
    t = np.linspace(20, 140, 61)
    write_demagnetization()
    write_csv("ch26-coercivity.csv", ("t", "h48", "c48", "h45", "c45"),
              [(q, *[v for br, hc, beta in GRADES.values() for v in
                     (load * br * (1 + ALPHA * (q - 20)) / MU0 / 1e3, max(0, hc * (1 + beta * (q - 20))) / 1e3)]) for q in t])
    return limits


def out_cube():
    lines = [f"cube {SIDE * 1e3:.0f} mm, Br {BR} T, moment {G.moment:.3f} A m2, mass {SIDE**3 * DENSITY * 1e3:.1f} g",
             "distance   distance   on the axis (mT)      error of the", "  (mm)      /side     exact     dipole     dipole (%)"]
    for d in (0.0061, 0.009, 0.012, 0.018, 0.024, 0.036, 0.060, 0.120, 0.163):
        e, p = cube_on_axis(d, SIDE, BR), 2e-7 * G.moment / d**3
        lines.append(f"{d * 1e3:6.1f}  {d / SIDE:8.2f}  {e * 1e3:9.3f} {p * 1e3:9.3f}  {100 * (p / e - 1):9.2f}")
    s = np.linspace(0.51, 4, 120)
    write_csv("ch26-cube.csv", ("d", "exact", "dipole"),
              [(q, cube_on_axis(q * SIDE, SIDE, BR) * 1e3, min(2e-4 * G.moment / (q * SIDE)**3, 9e3)) for q in s])
    p2 = 0.163
    lines += ["", f"one cube {p2 * 1e3:.0f} mm from the centre, on z: {2e-7 * G.moment / p2**3 * 1e6:.1f} uT; "
              f"on y, moment -z: {1e-7 * G.moment / p2**3 * 1e6:.1f} uT"]
    write_output(__file__, "b_cube", lines)


def out_ideal():
    ri, ro, rm, n = 0.1569, 0.1886, 0.1728, 116
    length = 25 * PITCH
    full = ideal_cylinder(BR, ri, ro)
    fill = n * SIDE**2 / (math.pi * (ro**2 - ri**2))
    lf = length_factor(length, rm)
    same_r = np.tile([0.163, 0.1825], (13, 1))
    same_n = np.tile([54, 62], (13, 1))
    direct = dipole_sum(np.zeros((1, 3)), X, same_r, same_n, SIDE, BR)[0]
    c, _, _ = rings_to_cubes(X, same_r, same_n)
    parallel = dipole_field(np.zeros((1, 3)), c, np.tile([0, 0, G.moment], (len(c), 1)))[0, 2]
    p = octant(0.1)
    same = dipole_sum(p, X, same_r, same_n, SIDE, BR)
    lines = [f"solid infinite cylinder {ri * 1e3:.1f} to {ro * 1e3:.1f} mm: {full * 1e3:.1f} mT",
             f"cubes fill {100 * fill:.1f} % of the ring and {100 * SIDE / PITCH:.1f} % of the length: "
             f"{full * fill * SIDE / PITCH * 1e3:.1f} mT",
             f"length factor {lf:.4f} (length {length * 1e3:.0f} mm, radius {rm * 1e3:.1f} mm): "
             f"{full * fill * SIDE / PITCH * lf * 1e3:.1f} mT",
             f"direct sum over {len(c)} cubes: {direct * 1e3:.2f} mT",
             f"the same cubes, all pointing along z: {parallel * 1e3:.2f} mT",
             f"25 equal rings, 20 cm sphere: {ppm(same):.0f} ppm, mean {same.mean() * 1e3:.2f} mT", "",
             "N line dipoles, angle k times the position: weight of order n = 0..9"]
    for k, m in ((0, 54), (1, 54), (2, 54), (3, 54), (4, 54), (2, 8)):
        lines.append(f"k={k} N={m:2d}: " + " ".join(f"{abs(w):4.2f}" for w in long_ring_harmonics(k, m, range(10))))
    lines += ["", "relative size (n+1)(r/R)^n of the first unwanted order n = N, r/R = 100/163:"]
    lines += [f"N={m:2d}: {(m + 1) * (100 / 163)**m:.1e}" for m in (8, 16, 24, 54)]
    one = 1.5 * 54 * BR * SIDE**3 / (4 * math.pi * 0.163**3)
    lines += ["", f"one ring, 54 cubes at 163 mm, 1.5 N Br a^3/(4 pi R^3): {one * 1e3:.2f} mT",
              f"one ring, 62 cubes at 182.5 mm: {1.5 * 62 * BR * SIDE**3 / (4 * math.pi * 0.1825**3) * 1e3:.2f} mT"]
    lines += ["", "two rings of radius R at +-s, 54 cubes, sphere of radius 0.3 R:"]
    q = octant(0.3 * 0.163)
    for s in (0.3, 1 / math.sqrt(6), 0.5, 0.6):
        f = dipole_sum(q, np.array([s * 0.163]), np.array([[0.163]]), np.array([[54]]), SIDE, BR)
        ax = dipole_sum(np.array([[u * 0.3 * 0.163, 0, 0] for u in np.linspace(0, 1, 9)]), np.array([s * 0.163]),
                        np.array([[0.163]]), np.array([[54]]), SIDE, BR)
        lines.append(f"s/R {s:.3f}: sphere {ppm(f):6.0f} ppm, bore axis {ppm(ax):6.0f} ppm")
    write_output(__file__, "c_ideal", lines)
    u = np.linspace(0, 6, 121)
    write_csv("ch26-length.csv", ("l", "f"), [(v, length_factor(v, 1.0) if v else 0) for v in u])
    line = np.linspace(-0.15, 0.15, 61)
    px = np.stack([line, 0 * line, 0 * line], axis=-1)
    e = dipole_sum(px, X, same_r, same_n, SIDE, BR)
    d = G.field(px)[:, 2]
    write_csv("ch26-profile.csv", ("x", "equal", "design"),
              [(100 * a, 1e3 * (b / e[30] - 1), 1e3 * (c1 / d[30] - 1)) for a, b, c1 in zip(line, e, d)])
    short = full * fill * SIDE / PITCH
    spread = dipole_sum(np.zeros((1, 3)), X, R, N, SIDE, BR)[0]
    write_csv("ch26-ladder.csv", ("i", "b"), [(i + 1, 1e3 * v) for i, v in enumerate((full, short, short * lf, spread, G.centre))])
    write_csv("ch26-rings.csv", ("x", "r"), [(s * a * 100, q * 100) for a, r in zip(X, R) for q in r for s in ((1, -1) if a else (1,))])


def out_design():
    turned = np.degrees(G.rule - G.b)
    radius = np.hypot(G.c[:, 1], G.c[:, 2])
    lines = ["ring at   radii of the cube centres   cubes     largest turning back",
             " x (mm)     inner     outer (mm)      in  out    inner  outer (degree)"]
    amplitude = []
    for x, r, n in zip(X, R, N):
        a = [np.abs(turned[(abs(G.c[:, 0] - x) < 1e-6) & (abs(radius - q) < 1e-6)]).max() for q in r]
        amplitude.append([round(float(v), 2) for v in a])
        lines.append(f"{'+-' if x else '  '}{x * 1e3:4.0f}    {r[0] * 1e3:6.1f}    {r[1] * 1e3:6.1f}          {n[0]}  {n[1]}"
                     f"    {a[0]:5.2f}  {a[1]:5.2f}")
    count = len(G.c)
    p = octant(0.1)
    dip = dipole_sum(p, X, R, N, SIDE, BR)
    ex = cube_field(p, G.c, G.rule, SIDE, BR)[:, 2]
    lines += ["", f"cubes {count}, magnet mass {count * SIDE**3 * DENSITY:.1f} kg, length {24 * PITCH * 1e3 + 12:.0f} mm",
              f"dipoles:                                 {dip.mean() * 1e3:7.3f} mT {ppm(dip):6.0f} ppm",
              f"real cubes, no recoil:                   {ex.mean() * 1e3:7.3f} mT {ppm(ex):6.0f} ppm"]
    for name, along, across in (("recoil 1.02 in every direction", 0.02, 0.02), ("recoil 1.05 in every direction", 0.05, 0.05),
                                ("recoil 1.08 in every direction", 0.08, 0.08), ("1.05 along, 1.12 across", 0.05, 0.12),
                                ("1.05 along, 1.15 across", 0.05, 0.15), ("1.05 along, 1.17 across", 0.05, 0.17)):
        f = U.f0 if across == CHI[1] else true_field(p, X, R, N, SIDE, BR, (along, across))
        lines.append(f"{name + ':':40s} {f.mean() * 1e3:7.3f} mT {ppm(f):6.0f} ppm")
    dense = G.field(sphere_points(0.1, 1000))[:, 2]
    lines += [f"{'1.05 and 1.15, pockets turned back:':40s} {dense.mean() * 1e3:7.3f} mT {ppm(dense):6.0f} ppm",
              f"centre {G.centre * 1e3:.3f} mT, {G.centre * GAMMA / 1e6:.4f} MHz; Br 1.32 to 1.38 T: "
              f"{G.centre * 1e3 * 1.32 / BR:.1f} to {G.centre * 1e3 * 1.38 / BR:.1f} mT, "
              f"{G.centre * GAMMA / 1e6 * 1.32 / BR:.2f} to {G.centre * GAMMA / 1e6 * 1.38 / BR:.2f} MHz", ""]
    i = int(np.argmax(np.abs(turned)))
    across = float(np.cross(G.e[i], G.h[i])[0])
    share = (CHI[1] - CHI[0]) * abs(across) / BR
    lines += ["tilt of one cube by hand (the cube with the largest tilt):",
              f"  x = {G.c[i, 0] * 1e3:.0f} mm, radius {radius[i] * 1e3:.1f} mm; mu0 H across the magnetization {abs(across):.3f} T",
              f"  (0.15 - 0.05) x {abs(across):.3f} / {BR} = {share:.4f} rad = {math.degrees(share):.2f} degree",
              f"  median over all cubes {np.median(np.abs(turned)):.2f} degree",
              f"  sign of the tilt = sign of the torque = sign of sin 2 phi: {signs_agree(turned)} of {count} cubes", ""]
    for d in (0.10, 0.15, 0.20, 0.22, 0.24):
        f = G.field(sphere_points(d / 2, 300))[:, 2]
        lines.append(f"sphere {d * 100:.0f} cm: {ppm(f):6.0f} ppm")
    write_output(__file__, "d_design", lines)
    phi = np.degrees(np.arctan2(G.c[:, 1], G.c[:, 2])) % 360
    text = ["x_mm,radius_mm,phi_deg,beta_rule_deg,turn_back_deg,pocket_beta_deg"]
    text += [f"{c[0] * 1e3:.0f},{r * 1e3:.1f},{f:.4f},{2 * f:.4f},{t:.2f},{2 * f - t:.4f}"
             for c, r, f, t in zip(G.c, radius, phi, turned) if c[0] > -1e-9]
    keep(os.path.join(HERE, "pocket_angles.csv"), "\n".join(text) + "\n")
    return ppm(dense), amplitude


def signs_agree(turned):
    """Cubes for which tilt, torque and sin 2 phi have one sign (cubes on the two axes: all three zero)."""
    rule = np.where(np.abs(np.sin(G.rule)) < 1e-9, 0, np.sign(np.sin(G.rule)))
    small = np.abs(turned) < 0.006                                     # below half a step of the pocket grid
    return int(((np.sign(G.torque_) == rule) & (small | (np.sign(turned) == rule))).sum())


def out_tolerance():
    lines = ["one kind of error at a time, 200 magnets, 20 cm sphere, ppm peak to peak",
             "error                                       median    95 % below"]
    zero = dict(strength=0, angle=0, place=0, ring=0, turn=0)
    every = np.hstack([G.by_strength, G.by_angle, G.by_lean, *G.by_place])

    def run(n=200, seed=1, start=None, **kw):
        rng = np.random.default_rng(seed)
        shift = 0 if start is None else start - G.f0
        draws = [G.errors(rng, **kw) for _ in range(n)]                # all magnets in one matrix product
        f = shift + G.f0 + (every @ np.stack([np.concatenate([s, a.T.ravel(), p.T.ravel()]) for s, a, p in draws], axis=1)).T
        return 1e6 * np.ptp(f, axis=1) / f.mean(axis=1)
    cases = (("strength 0.5 % of each cube", dict(strength=0.005)), ("strength 1 %", dict(strength=0.01)),
             ("angle 0.2 degree, two directions", dict(angle=math.radians(0.2))),
             ("angle 1 degree, two directions", dict(angle=math.radians(1.0))),
             ("place 0.1 mm, each direction", dict(place=1e-4)), ("ring along the bore 0.2 mm", dict(ring=(2e-4, 0, 0))),
             ("ring off centre 0.2 mm, two directions", dict(ring=(0, 2e-4, 2e-4))))
    lines.append(f"{'none (the design)':40s} {ppm(G.f0):9.0f}")
    for name, kw in cases:
        v = run(**{**zero, **kw})
        lines.append(f"{name:40s} {np.median(v):9.0f} {np.percentile(v, 95):12.0f}")
    turned = {t: ppm(G.built(G.errors(np.random.default_rng(1), **{**zero, "turn": math.radians(t)})))
              for t in (0.1, 0.25, 0.5, 0.8, 0.95, 1.2)}
    lines += ["", "all cubes turned in the direction of their torque, no other error:"]
    lines += [f"  {t:4.2f} degree {v:8.0f}" for t, v in turned.items()]
    write_csv("ch26-turn.csv", ("t", "p"), [(0, ppm(G.f0) / 1e3)] + [(t, v / 1e3) for t, v in turned.items()])
    a = math.radians(0.95)
    alike = ppm(G.built((np.zeros(len(G.c)), np.tile([a, 0.0], (len(G.c), 1)), np.zeros((len(G.c), 3)))))
    rng, coin = np.random.default_rng(1), []
    for _ in range(100):
        q = np.stack([a * rng.choice([-1, 1], len(G.c)), np.zeros(len(G.c))], axis=1)
        coin.append(ppm(G.built((np.zeros(len(G.c)), q, np.zeros((len(G.c), 3))))))
    lines += [f"  0.95 degree, all in the same sense: {alike:.0f}; each in a random sense: median {np.median(coin):.0f}"]
    lines += ["", "all errors together (0.5 %, 0.2 degree, 0.1 mm, ring 0.2 mm), and a systematic turn:"]
    result = {}
    for t in (0, 0.1, 0.2, 0.4, 0.95):
        v = run(turn=math.radians(t))
        result[t] = np.percentile(v, [5, 50, 95])
        lines.append("  turn {:4.2f} degree: 5 % {:6.0f}   median {:6.0f}   95 % {:6.0f}".format(t, *result[t]))
        if t == 0:
            lines.append(f"      of these {100 * np.mean(v <= 1600):.0f} % meet 1600 ppm")
    write_csv("ch26-built.csv", ("t", "m", "lo", "hi"), [(k, q[1] / 1e3, (q[1] - q[0]) / 1e3, (q[2] - q[1]) / 1e3) for k, q in result.items()])
    v = run()
    lines += ["", "turn 0.1 degree, other assumptions:            5 %  median    95 %"]
    p, other = G.sphere, {}
    for name, start, kw in (
            ("pockets for 1.15, material 1.12", Magnet(chi=(0.05, 0.12)).f0, {}),
            ("pockets for 1.15, material 1.17", Magnet(chi=(0.05, 0.17)).f0, {}),
            ("pockets not turned back, material 1.12", Magnet(False, (0.05, 0.12)).f0, {}),
            ("pockets not turned back, material 1.15", U.f0, {}),
            ("pockets not turned back, material 1.17", Magnet(False, (0.05, 0.17)).f0, {}),
            ("1 % strength, 0.7 degree", None, dict(strength=0.01, angle=math.radians(0.7))),
            ("1 % strength, 0.7 degree, turn 0.2", None, dict(strength=0.01, angle=math.radians(0.7), turn=math.radians(0.2)))):
        other[name] = np.percentile(run(start=start, **kw), [5, 50, 95])
        lines.append("  {:42s} {:6.0f}  {:6.0f}  {:6.0f}".format(name, *other[name]))
    half = G.f0 + G.by_strength @ (0.0025 * np.sign(G.c[:, 0]))
    lines += ["", f"two batches that differ by 0.5 %, one in each half of the length, no other error: {ppm(half):.0f}",
              f"share of the 200 magnets (turn 0.1 degree) that meet 1600 ppm: {100 * np.mean(v <= 1600):.1f} %"]
    seed = int(np.argmin(abs(np.array([ppm(G.built(G.errors(np.random.default_rng(1000 + s)))) for s in range(60)])
                             - np.median(v))))
    lines.append(f"example magnet: number {seed} of 60, the nearest to the median")
    write_output(__file__, "e_tolerance", lines)
    h = np.histogram(v / 1e3, bins=np.arange(0, 8.01, 0.4))
    write_csv("ch26-histogram.csv", ("x", "n"), [(h[1][i], h[0][i]) for i in range(len(h[0]))] + [(h[1][-1], 0)])
    return result, 1000 + seed, other


def out_sort():
    """Strength errors only: place the measured cubes so that their errors cancel on the sphere."""
    draws = [np.random.default_rng(k).normal(0, 0.005, len(G.c)) for k in range(41)]
    start = np.array([ppm(G.f0 + G.by_strength @ q) for q in draws])
    k = int(np.argmin(abs(start - np.median(start))))                     # an ordinary magnet, not a lucky one
    rng, true = np.random.default_rng(100 + k), draws[k]
    lines = ["strength errors of 0.5 % only; cubes measured, then exchanged by a program", "reading error   before   after (ppm)"]
    g = G.by_strength / G.f0.mean() * 1e6
    base = (G.f0 / G.f0.mean() - 1) * 1e6
    out = {}
    for noise in (0.0, 0.002):
        read_value = true + rng.normal(0, noise, len(true))
        order = np.arange(len(true))
        f = base + g @ read_value
        for _ in range(800):
            i, j = rng.integers(0, len(true), (2, 200))
            step = (g[:, i] - g[:, j]) * (read_value[order[j]] - read_value[order[i]])
            gain = (2 * (f - f.mean()) @ step + ((step - step.mean(0))**2).sum(0))
            k = gain.argmin()
            if gain[k] < 0:
                order[i[k]], order[j[k]] = order[j[k]], order[i[k]]
                f = f + step[:, k]
        before, after = np.ptp(base + g @ true), np.ptp(base + g @ true[order])
        out[noise] = (before, after)
        lines.append(f"  {100 * noise:4.1f} %      {before:7.0f}  {after:7.0f}")
    lines.append(f"  (the design without errors: {np.ptp(base):.0f})")
    write_output(__file__, "f_sorting", lines)
    return out


def out_forces():
    lines = ["two cubes, magnetized along the line between them", "side (mm)  gap (mm)   force (N)"]
    pull = {}
    for side in (0.012, 0.025, 0.05):
        for gap in (0.0, 0.005, 0.02):
            f, _ = force_torque(np.array([0, 0, side + gap]), 0.0, side, BR, (np.zeros((1, 3)), [0.0], BR), 24)
            pull[side, gap] = -f[2]
            lines.append(f"{side * 1e3:6.0f} {gap * 1e3:9.0f} {-f[2]:12.1f}")
    lines += [f"rough rule Br^2 A/(2 mu0): 12 mm {BR**2 * 0.012**2 / 2 / MU0:.0f} N, 50 mm {BR**2 * 0.05**2 / 2 / MU0:.0f} N", ""]
    gaps = np.linspace(0, 40, 41)
    rows = []
    for g in gaps:
        rows.append([g] + [-force_torque(np.array([0, 0, s + g / 1e3]), 0.0, s, BR, (np.zeros((1, 3)), [0.0], BR), 24)[0][2]
                           for s in (0.012, 0.025, 0.05)])
    write_csv("ch26-force.csv", ("g", "a", "b", "c"), rows)
    lines.append("one cube in the finished magnet (all other cubes, exact faces):")
    big = 0
    for v in (0.0, 0.264):
        idx = np.where((abs(G.c[:, 0] - v) < 1e-6) & (G.c[:, 1] >= -1e-9) & (G.c[:, 2] >= -1e-9))[0]
        size, tq = [], []
        for i in idx:
            keep_ = np.arange(len(G.c)) != i
            f, t = force_torque(G.c[i], G.b[i], SIDE, BR, (G.c[keep_], G.b[keep_], BR), 5)
            size.append(np.linalg.norm(f))
            tq.append(abs(t[0]))
        big = max(big, max(size))
        lines.append(f"  ring x = {v * 1e3:3.0f} mm: force up to {max(size):.1f} N, torque up to {max(tq) * 1e3:.0f} mN m")
    m = G.total * SIDE**3 / MU0
    last = abs(G.c[:, 0] - 0.264) < 1e-6
    lines += ["", "last ring brought to the finished stack; + = pushed away along the bore",
              "extra gap (mm)   axial force (N)"]
    curve = []
    for g in (0, 10, 20, 40, 60, 80, 120, 160, 240):
        f = pair_force(G.c[last] + [g / 1e3, 0, 0], m[last], G.c[~last], m[~last])
        curve.append((g, f[0]))
        if g in (0, 20, 40, 80, 160):
            lines.append(f"{g:8d} {f[0]:18.0f}")
    write_csv("ch26-ring-force.csv", ("g", "f"), curve)
    f = pair_force(G.c[last] + [0, 0.002, 0], m[last], G.c[~last], m[~last])
    f2 = pair_force(G.c[last] + [0, 0, 0.002], m[last], G.c[~last], m[~last])
    side_push = max(f[1], f2[2])
    lines.append(f"last ring 2 mm off centre: pushed further off with {f[1]:.0f} N (up), {f2[2]:.0f} N (along B0)")
    x = np.round(G.c[:, 0] / PITCH).astype(int)                            # -12 ... 12
    ring = {k: np.where(x == k)[0] for k in range(-12, 13)}
    push = {(i, j): pair_force(G.c[ring[i]], m[ring[i]], G.c[ring[j]], m[ring[j]])[0]
            for i in ring for j in ring if j < i}                          # force of ring j on ring i along the bore
    cuts = {k: sum(v for (i, j), v in push.items() if i > k >= j) for k in range(0, 12)}
    lines += ["", "magnet cut between two rings: force between the parts (N), + = repulsion",
              "  " + ", ".join(f"{k}/{k + 1}: {v:.0f}" for k, v in cuts.items())]
    pairs = {k: push[k + 1, k] for k in range(0, 12)}
    lines += ["two neighbouring rings alone (N):", "  " + ", ".join(f"{k}/{k + 1}: {v:.0f}" for k, v in pairs.items())]
    lines += ["", "building from the end x = -264 mm: axial force on each new ring (N), + =",
              "pushed away; rings that are pulled in at the end:",
              "ring (mm)   extra gap  50     20     10      5      0 mm"]
    pulled = [k for k in range(-11, 13) if sum(push[k, j] for j in range(-12, k)) < 0]
    for k in pulled:
        v = [pair_force(G.c[x == k] + [g / 1e3, 0, 0], m[x == k], G.c[x < k], m[x < k])[0] for g in (50, 20, 10, 5, 0)]
        lines.append(f"{k * 22:6d}          " + " ".join(f"{q:6.0f}" for q in v))
    lines.append(f"  these are {len(pulled)} of 24 rings; all others are pushed away in place")
    half, cut = cuts[0], max(cuts.values())
    # the same force from the field on a plane between the rings (Maxwell stress)
    q = np.arange(0.004, 0.6, 0.008)
    y, z = [v.ravel() for v in np.meshgrid(q, q)]
    b = G.field(np.stack([np.full(len(y), 0.011), y, z], axis=-1))
    stress = 4 * 0.008**2 * ((b[:, 0]**2 - b[:, 1]**2 - b[:, 2]**2) / (2 * MU0)).sum()
    lines += ["", f"12 rings on one side against the other 13: {half:.0f} N (dipoles); largest cut {cut:.0f} N",
              f"  the same from the field on the plane x = 11 mm: {-stress:.0f} N"]
    two = rings_to_cubes(np.array([0.0]), R[-1:], N[-1:])
    d = directions(two[1]) * G.moment
    lines.append("two single rings, 22 mm apart: " + f"{pair_force(two[0] + [PITCH, 0, 0], d, two[0], d)[0]:.0f} N")
    write_output(__file__, "g_forces", lines)
    return pull, big, curve[0][1], half, cut, min(pairs.values()), side_push


def out_temperature():
    mass = len(G.c) * SIDE**3 * DENSITY
    lines = [f"one degree warmer: {ALPHA * 1e6:.0f} ppm, {ALPHA * G.centre * GAMMA:.0f} Hz",
             f"0.3 degree: {0.3 * ALPHA * 1e6:.0f} ppm, {0.3 * ALPHA * G.centre * GAMMA:.0f} Hz",
             f"heat capacity of the magnets {mass * HEAT_CAPACITY / 1e3:.1f} kJ/K"]
    total, ha = mass * HEAT_CAPACITY + 35e3, 8.0 * 1.5
    tau = total / ha
    lines += [f"with 35 kJ/K of frame and 12 W/K to the air: time constant {tau / 60:.0f} min",
              f"air 2 K warmer: 0.3 K after {-tau * math.log(1 - 0.3 / 2) / 60:.0f} min",
              f"10 W from the gradient coil: {10 / ha:.2f} K, {10 / ha * ALPHA * 1e6:.0f} ppm at the end"]
    write_csv("ch26-drift.csv", ("t", "p"), [(q, 1e6 * ALPHA * 2 * (1 - math.exp(-q * 60 / tau))) for q in range(0, 241, 4)])
    extra = []
    for name, axis in (("top 1 K warmer than the bottom", 1), ("one end 1 K warmer than the other", 0)):
        span = np.ptp(G.c[:, axis])
        f = G.f0 + G.by_strength @ (ALPHA * G.c[:, axis] / span)
        add = np.ptp(G.by_strength @ (ALPHA * G.c[:, axis] / span)) / G.f0.mean() * 1e6
        extra.append(float(add))
        lines.append(f"{name}: extra {add:.0f} ppm peak to peak, total {ppm(f):.0f} ppm")
    write_output(__file__, "h_temperature", lines)
    return tau, extra


def out_stray():
    lines = ["distance from the centre (m) at which |B| falls below",
             "direction                    3 mT   0.9 mT   0.5 mT   0.5 mT, all cubes along z"]
    same = np.tile([0, 0, G.moment], (len(G.c), 1))
    names, axes = ("x, along the bore", "y, up", "z, along B0"), np.eye(3)
    v = [distances(G, axes, level) for level in (0.003, 0.0009, 0.0005)] + [distances(G, axes, 0.0005, same)]
    out = {name[0]: [float(q[i]) for q in v] for i, name in enumerate(names)}
    for name in names:
        q = out[name[0]]
        near = f"{q[0]:8.2f}" if q[0] > 0.29 else "   <0.29"
        lines.append(f"{name:26s} {near} {q[1]:8.2f} {q[2]:8.2f} {q[3]:12.2f}")
    a = np.radians(np.arange(0, 91, 3))
    xz = np.stack([np.cos(a), 0 * a, np.sin(a)], axis=-1)
    yz = np.stack([0 * a, np.sin(a), np.cos(a)], axis=-1)
    write_csv("ch26-stray.csv", ("a", "xz5", "yz5", "xz9", "yz9", "all"),
              list(zip(np.degrees(a), distances(G, xz, 0.0005), distances(G, yz, 0.0005), distances(G, xz, 0.0009),
                       distances(G, yz, 0.0009), distances(G, xz, 0.0005, same))))
    around = np.concatenate([sphere_points(1.0, 80), axes])
    worst = [float(distances(G, around, level).max()) for level in (0.0005, 0.0009)]
    rng = np.random.default_rng(2)
    rough = G.total * (1 + rng.normal(0, 0.01, len(G.c)))[:, None] * SIDE**3 / MU0
    lines += [f"largest in any direction: 0.9 mT {worst[1]:.2f} m, 0.5 mT {worst[0]:.2f} m",
              f"with 1 % scatter of the cubes: 0.5 mT on x at {distances(G, axes[:1], 0.0005, rough)[0]:.2f} m",
              f"far field at 4.6 m: all cubes in one direction {2e-7 * len(G.c) * G.moment / 4.6**3 * 1e4:.3f} gauss, "
              f"the array {2e-7 * np.linalg.norm(G.total.sum(0)) * SIDE**3 / MU0 / 4.6**3 * 1e4:.5f} gauss",
              f"moment of all cubes in one direction {len(G.c) * G.moment:.0f} A m2, of the array "
              f"{np.linalg.norm(G.total.sum(0)) * SIDE**3 / MU0:.0f} A m2"]
    write_output(__file__, "i_stray", lines)
    return out, worst


def out_examples():
    """Numbers of the worked examples and exercises."""
    lines = []
    ro = 0.15 * math.exp(0.05 / BR / 0.2665)
    lines.append(f"example 1: bore radius 150 mm, 50 mT, fill 0.2665: ln = {0.05 / BR / 0.2665:.4f}, ro = {ro * 1e3:.1f} mm")
    lines.append(f"  length 540 mm at radius {(150 + ro * 1e3) / 2:.0f} mm: factor {length_factor(0.54, (0.15 + ro) / 2):.3f}")
    v = math.pi * (ro**2 - 0.15**2) * 0.54 * 0.2665
    lines.append(f"  magnet volume {v * 1e6:.0f} cm3, mass {v * DENSITY:.1f} kg")
    lines.append(f"example 2: 25 mm cube, moment {BR * 0.025**3 / MU0:.2f} A m2; at 50 cm "
                 f"{2e-7 * BR * 0.025**3 / MU0 / 0.5**3 * 1e6:.1f} uT on the axis; 0.5 mT at "
                 f"{(2e-7 * BR * 0.025**3 / MU0 / 5e-4)**(1 / 3) * 100:.1f} cm; force in contact "
                 f"{BR**2 * 0.025**2 / 2 / MU0:.0f} N (rule), "
                 f"{-force_torque(np.array([0, 0, 0.025]), 0.0, 0.025, BR, (np.zeros((1, 3)), [0.0], BR), 24)[0][2]:.0f} N (exact)")
    for lg, bg in ((0.30, 0.05), (0.29, 0.055)):
        lm = lg * bg / (BR - bg)
        lines.append(f"yoke, no leakage: gap {lg * 100:.0f} cm, {bg * 1e3:.0f} mT: total magnet thickness {lm * 1e3:.1f} mm, "
                     f"poles of 70 cm: {math.pi * 0.35**2 * lm * DENSITY:.0f} kg")
    lines.append(f"largest energy product at Br {BR} T: {BR**2 / 4 / MU0 / 1e3:.0f} kJ/m3")
    b10 = [BR * math.exp(0) * math.log(1 + q) for q in (0.5, 1.0)]
    lines.append(f"solid cylinder ro/ri = 1.5: {b10[0]:.2f} T; ro/ri = 2: {b10[1]:.2f} T")
    write_output(__file__, "x_examples", lines)


def out_harmonics(seed):
    err = G.errors(np.random.default_rng(seed))
    built = G.built(err)
    a, b = order_table(G.sphere, G.f0), order_table(G.sphere, built)
    lines = ["terms of one order on the 20 cm sphere, ppm peak to peak", "order    design   example magnet"]
    lines += [f"{n:4d} {a[n]:9.0f} {b[n]:11.0f}" for n in a]
    lines.append(f" all {ppm(G.f0):9.0f} {ppm(built):11.0f}")
    lines += [f"example magnet without the orders 1 to {n}: {ppm(without_orders(G.sphere, built, n)):.0f}" for n in (1, 2, 3)]
    write_output(__file__, "j_harmonics", lines)
    write_csv("ch26-harmonics.csv", ("n", "design", "built"), [(n, a[n], b[n]) for n in a])
    # field map for the shimming chapter
    g = np.arange(-100, 101, 20) / 1e3
    grid = np.stack([v.ravel() for v in np.meshgrid(g, g, g, indexing="ij")], axis=-1)
    grid = grid[(grid**2).sum(1) <= 0.1**2 + 1e-12]
    points = np.concatenate([grid, G.sphere])
    s, t, p = err
    nominal = dipole_field(points, G.c, G.moment * G.e)
    lean = t[:, 1:] * [1.0, 0, 0]
    changed = dipole_field(points, G.c + p, G.moment * (directions(G.b + t[:, 0]) + lean) * (1 + s)[:, None])
    ideal = G.field(points)[:, 2]
    error = (changed - nominal)[:, 2]
    real, plain = ideal + error, U.field(points)[:, 2] + error
    text = ["x_mm,y_mm,z_mm,design_mT,example_mT,example_uncorrected_mT"]
    text += [f"{q[0] * 1e3:.3f},{q[1] * 1e3:.3f},{q[2] * 1e3:.3f},{u * 1e3:.6f},{w * 1e3:.6f},{v * 1e3:.6f}"
             for q, u, w, v in zip(points, ideal, real, plain)]
    keep(os.path.join(HERE, "field_map.csv"), "\n".join(text) + "\n")
    return a, b, ppm(built), ppm(real[-len(G.sphere):]), ppm(plain[-len(G.sphere):]), len(grid)


def record(value, unit, note, tag="computed", source="companion/ch26/magnet.py"):
    return dict(value=value, unit=unit, note=note, tag=tag, source=source, retrieved="2026-12-24")


def main():
    global G, U
    G, U = Magnet(), Magnet(corrected=False)
    G.responses()
    G.torque_ = G.torque()
    along = -(G.h * G.e).sum(axis=1) / BR
    G.load, G.load_min = along.max(), along.min()
    safe = out_material()
    out_cube()
    out_ideal()
    paper, amplitude = out_design()
    tol, seed, other = out_tolerance()
    out_sort()
    pull, cube_force, ring_force, half, cut, attraction, side_push = out_forces()
    tau, extra = out_temperature()
    stray, worst = out_stray()
    out_examples()
    a, b, one, mapped, plain, n_grid = out_harmonics(seed)
    print(f"example magnet: {one:.0f} ppm to first order, {mapped:.0f} ppm in the map, without corrected "
          f"pockets {plain:.0f}, {n_grid} grid points")
    n, r3 = len(G.c), lambda v: float(f"{v:.3g}")
    publish("ch26", {
        "bench_magnet_field_centre": record(round(G.centre, 5), "T", "design field at the centre at 20 C"),
        "bench_magnet_clear_bore": record(0.30, "m", "free diameter inside the holders of the cubes", "assumed", "chosen, Ch 26"),
        "bench_magnet_length": record(0.54, "m", "outer faces of the first and last ring; frame not included"),
        "bench_magnet_rings": record(25, "", "rings of two layers, 22 mm apart; radii in companion/ch26/magnet.py"),
        "bench_magnet_cubes": record(n, "", "12 mm cubes, sintered NdFeB grade N45H"),
        "bench_magnet_cube_side": record(SIDE, "m", "side of one cube", "assumed", "chosen, Ch 26"),
        "bench_magnet_remanence": record(BR, "T", "nominal, N45H at 20 C", "document", "arnold2015neo"),
        "bench_magnet_recoil_permeability": record(1 + CHI[0], "", "relative, along the magnetization", "assumed",
                                                    "usual value, Ch 26"),
        "bench_magnet_recoil_permeability_across": record(1 + CHI[1], "", "relative, across the magnetization; published "
                                                          "values 1.12 to 1.17", "assumed", "bahrdt2011permanent"),
        "bench_magnet_ring_positions": record([round(float(v), 3) for v in X], "m", "x of the 13 independent rings; the others "
                                              "are mirror images", "computed", "companion/ch26/optimise.py"),
        "bench_magnet_ring_radii": record([[round(float(q), 4) for q in v] for v in R], "m", "radii of the cube centres (inner, outer layer) in "
                                          "the order of bench_magnet_ring_positions", "computed", "companion/ch26/optimise.py"),
        "bench_magnet_ring_numbers": record([[int(k) for k in v] for v in N], "", "cubes per layer, the same order", "computed",
                                            "companion/ch26/optimise.py"),
        "bench_magnet_pocket_turn_back": record(amplitude, "deg", "largest turning back per ring and layer; every pocket in "
                                                "companion/ch26/pocket_angles.csv"),
        "bench_magnet_pocket_turn_back_largest": record(max(map(max, amplitude)), "deg", "largest of all pockets"),
        "bench_magnet_least_corner_radius": record(round(float(R.min()) - SIDE / math.sqrt(2), 4), "m", "corner of a cube nearest "
                                                   "to the bore axis, in any orientation"),
        "bench_magnet_field_centre_least": record(round(G.centre * 1.32 / BR, 4), "T", "if the batch has Br 1.32 T"),
        "bench_magnet_field_centre_largest": record(round(G.centre * 1.38 / BR, 4), "T", "if the batch has Br 1.38 T"),
        "bench_magnet_moment_all_parallel": record(r3(n * G.moment), "A m2", "all cubes in one direction (box, store)"),
        "bench_magnet_extra_ppm_per_kelvin_vertical": record(r3(extra[0]), "ppm/K", "top warmer than the bottom, 20 cm sphere"),
        "bench_magnet_extra_ppm_per_kelvin_bore": record(r3(extra[1]), "ppm/K", "one end warmer than the other, 20 cm sphere"),
        "bench_magnet_uncorrected_built_homogeneity_20cm": record(
            r3(other["pockets not turned back, material 1.15"][1]), "ppm", "median if the pockets are not turned back"),
        "bench_magnet_built_homogeneity_20cm_p05": record(r3(tol[0.1][0]), "ppm", "5 % of the magnets are below; scatter for one "
                                                          "set of assumptions"),
        "bench_magnet_built_homogeneity_20cm_soft112": record(r3(other["pockets for 1.15, material 1.12"][1]), "ppm",
                                                              "median if the recoil permeability across is 1.12"),
        "bench_magnet_built_homogeneity_20cm_soft117": record(r3(other["pockets for 1.15, material 1.17"][1]), "ppm",
                                                              "median if the recoil permeability across is 1.17"),
        "bench_magnet_mass": record(round(n * SIDE**3 * DENSITY, 1), "kg", "cubes only, density 7500 kg/m3"),
        "bench_magnet_total_mass_estimate": record(75.0, "kg", "cubes and frame; rough, the frame is not designed here",
                                                   "assumed", "estimate, Ch 26"),
        "bench_magnet_outer_diameter": record(0.48, "m", "cubes to 0.46 m plus the wall of the holders", "assumed",
                                              "estimate, Ch 26"),
        "bench_magnet_temperature_coefficient": record(ALPHA, "1/K", "of remanence and of the field", "document", "arnold2015neo"),
        "bench_magnet_design_homogeneity_20cm": record(r3(paper), "ppm", "peak to peak, on paper, no building errors"),
        "bench_magnet_built_homogeneity_20cm": record(r3(tol[0.1][1]), "ppm", "peak to peak before shimming, median of 200 "
                                                      "simulated magnets with assumed workmanship"),
        "bench_magnet_built_homogeneity_20cm_p95": record(r3(tol[0.1][2]), "ppm", "the same, 95 % of the magnets are below"),
        "bench_magnet_loose_homogeneity_20cm": record(r3(tol[0.95][1]), "ppm", "the same with 0.2 mm loose pockets, all cubes "
                                                      "turned 0.95 degree by their torque"),
        "bench_magnet_example_homogeneity_20cm": record(r3(mapped), "ppm", "column example_mT of companion/ch26/field_map.csv"),
        "bench_magnet_example_order1": record(r3(b[1]), "ppm", "peak to peak of all terms of order 1, example magnet"),
        "bench_magnet_example_order2": record(r3(b[2]), "ppm", "the same, order 2"),
        "bench_magnet_example_order3": record(r3(b[3]), "ppm", "the same, order 3"),
        "bench_magnet_example_order4": record(r3(b[4]), "ppm", "the same, order 4"),
        "bench_magnet_stray_05mT_bore": record(r3(stray["x"][2]), "m", "0.5 mT on the bore axis, from the centre; design"),
        "bench_magnet_stray_05mT_vertical": record(r3(stray["y"][2]), "m", "0.5 mT on y"),
        "bench_magnet_stray_05mT_b0": record(r3(stray["z"][2]), "m", "0.5 mT on z, along B0"),
        "bench_magnet_stray_05mT_largest": record(r3(worst[0]), "m", "0.5 mT, largest distance in any direction"),
        "bench_magnet_stray_09mT_bore": record(r3(stray["x"][1]), "m", "0.9 mT on the bore axis, from the centre; design"),
        "bench_magnet_stray_09mT_largest": record(r3(worst[1]), "m", "0.9 mT, largest distance in any direction"),
        "bench_magnet_cube_pair_force": record(r3(pull[0.012, 0.0]), "N", "two cubes in contact, attracting"),
        "bench_magnet_cube_force": record(r3(cube_force), "N", "largest force on one cube in the finished magnet"),
        "bench_magnet_end_ring_force": record(r3(ring_force), "N", "axial force that pushes the last ring away, in place"),
        "bench_magnet_halves_force": record(r3(half), "N", "axial force between 12 rings and the other 13"),
        "bench_magnet_largest_cut_force": record(r3(cut), "N", "largest axial force between two parts of the finished magnet"),
        "bench_magnet_ring_attraction": record(r3(-attraction), "N", "two neighbouring rings (154 and 176 mm) that attract"),
        "bench_magnet_sideways_force_2mm": record(r3(side_push), "N", "last ring 2 mm off centre, pushed further off"),
        "bench_magnet_warmest": record(math.floor(safe["N45H"] / 10) * 10, "C", "largest reverse field inside any cube of the "
                                       "finished array stays below 0.8 of the least HcJ"),
        "bench_magnet_time_constant": record(r3(tau), "s", "assumed frame 35 kJ/K and 12 W/K to the air"),
    })


if __name__ == "__main__":
    main()
