"""Chapter 22: design of the 3 T clinical magnet of the book.
Run it to write every number and every plot of the chapter (about half a minute):

    python companion/ch22/magnet.py

field.py  field, energy and forces of coaxial coils
design.py the three steps of the design
fem.py    the same magnet by finite elements (second route)
"""
from __future__ import annotations

import math
import os
import sys
import time

import numpy as np
from scipy.optimize import brentq, fsolve
from scipy.special import eval_legendre

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import constant, publish, write_csv, write_output  # noqa: E402
from ch22 import design as D  # noqa: E402
from ch22 import fem  # noqa: E402
from ch22 import field as F  # noqa: E402

MU0, TWO_PI = F.MU0, 2 * math.pi
B0, I0 = constant("clinical_field"), D.CURRENT
START = (0.010, 0.160, 0.035, 0.210, 0.370, 0.050, 0.510, 0.800, 0.080, 0.380, 0.800, 0.030)
NAMES = ("main 1", "main 2", "main 3", "shield")

# conductor (A-441, A-442)
METAL = (D.CELL_Z - 1e-4) * (D.CELL_R - 1e-4)      # m^2, 0.05 mm of insulation on each side
CU_SC = 8.0                                        # copper to NbTi, by area
A_SC = METAL / (1 + CU_SC)
JC_REF = 3.0e9                                     # A/m^2 at 5 T and 4.2 K, assumed strand value
T_BATH = 4.2
RHO_CU, RHO_NBTI = 8960.0, 6100.0                  # kg/m^3 (A-443)
STRUCTURE = 0.5                                    # kg of formers, bands, vessel per kg conductor (A-443)


# ---- NbTi, Bottura 2000, LHC strand ------------------------------------------------
def jc_nbti(b, temp):
    """Critical current density (A/m^2) of NbTi: Bottura's fit with the LHC set."""
    t, bc2 = temp / 9.2, 14.5 * (1 - (temp / 9.2) ** 1.7)
    x = b / bc2
    if x >= 1 or t >= 1:
        return 0.0
    return JC_REF * 27.04 / b * x**0.57 * (1 - x) ** 0.90 * (1 - t**1.7) ** 2.32


def load_line(b_peak, temp=T_BATH, scale=1.0):
    """I/I_ss: I_ss is where field and current, growing together, meet the critical curve."""
    s = brentq(lambda s: scale * A_SC * jc_nbti(s * b_peak, temp) - s * I0, 0.5, 20)
    return 1 / s


def sharing_temperature(b_peak, scale=1.0):
    return brentq(lambda t: scale * A_SC * jc_nbti(b_peak, t) - I0, 3.0, 9.0)


# ---- uniformity ---------------------------------------------------------------------
def deviation(coils, radius=D.R_DSV, n=181, ref=None):
    """(peak-to-peak, r.m.s. over the sphere's surface) in ppm of the central field."""
    t = np.linspace(0, np.pi / 2, n)
    b = F.field(coils, radius * np.sin(t), radius * np.cos(t))[0]
    q = 1e6 * (b / (ref or F.zonal(coils, 0)) - 1)
    w = np.sin(t)
    mean = np.trapezoid(q * w, t) / np.trapezoid(w, t)
    return float(q.max() - q.min()), float(np.sqrt(np.trapezoid((q - mean) ** 2 * w, t) / np.trapezoid(w, t)))


def zonal_ppm(coils, orders=range(2, 17, 2), radius=D.R_DSV):
    b0 = F.zonal(coils, 0)
    return {n: 1e6 * F.zonal(coils, n) * radius**n / b0 for n in orders}


def solenoid_ppm(a, length, radius=D.R_DSV):
    """Peak-to-peak deviation of a thin solenoid on the sphere."""
    t = np.linspace(1e-4, np.pi / 2, 91)
    b = F.sheet_field(a, -length / 2, length / 2, radius * np.sin(t), radius * np.cos(t))[0]
    b0 = MU0 * (length / 2) / math.hypot(a, length / 2)
    return 1e6 * float(b.max() - b.min()) / b0


def loop_pairs(pairs):
    """Equal radii 1: positions and relative currents of `pairs` pairs of loops that cancel the
    zonal terms 2, 4, ... 2(2 pairs - 1)."""
    guess = {1: [0.5], 2: [0.24, 0.94, 2.26], 3: [0.17, 0.56, 1.32, 1.2, 2.6]}[pairs]
    orders = range(2, 4 * pairs - 1, 2)

    def left(v):
        z, i = v[:pairs], np.r_[1.0, v[pairs:]]
        return [np.sum(i * F.loop_zonal(1.0, z, n)) / F.loop_zonal(1.0, 0.0, 0) for n in orders]
    v, _, ok, msg = fsolve(left, guess, full_output=True)
    if ok != 1:
        raise RuntimeError(msg)
    return v[:pairs], np.r_[1.0, v[pairs:]]


def loops_ppm(z, i, ratio):
    t = np.linspace(0, np.pi / 2, 181)
    b = sum(c * (F.loop_field(1.0, s * h, ratio * np.sin(t), ratio * np.cos(t))[0])
            for h, c in zip(z, i) for s in (1, -1))
    b0 = 2 * np.sum(i * F.loop_zonal(1.0, np.asarray(z), 0))
    return 1e6 * float(b.max() - b.min()) / b0


# ---- stray field ---------------------------------------------------------------------
def stray_distance(coils, angle, level):
    """Distance from the centre at which |B| falls to `level`, along a ray (0 = axis)."""
    s, c = math.sin(angle), math.cos(angle)
    r = np.linspace(1.2, 25, 1200)
    b = np.hypot(*F.field(coils, r * s, r * c))
    i = np.flatnonzero(b > level)[-1]
    f = lambda q: float(np.hypot(*F.field(coils, [q * s], [q * c]))[0]) - level     # noqa: E731
    return brentq(f, r[i], r[i + 1])


def moment(coils):
    """Magnetic dipole moment (A m^2), both halves."""
    return sum(2 * j * (z2 - z1) * math.pi * (a2**3 - a1**3) / 3 for a1, a2, z1, z2, j in coils)


# ---- tolerances -----------------------------------------------------------------------
def tolerance_table(coils, step=1e-4, n=61):
    """Change of the relative field (ppm per mm) on the whole sphere when ONE of the eight
    windings moves along z, or grows in radius."""
    t = np.linspace(0, np.pi, n)
    r, z = D.R_DSV * np.sin(t), D.R_DSV * np.cos(t)

    def one(c):                                       # a single winding, no mirror image
        f = F.filaments([c], 6)[:, :36]
        return F.loop_field(f[0], f[1], r[:, None], z[:, None])[0] @ f[2]
    out = []
    for a1, a2, z1, z2, j in coils:
        base = one((a1, a2, z1, z2, j))
        axial = (one((a1, a2, z1 + step, z2 + step, j)) - base) / step
        radial = (one((a1 + step, a2 + step, z1, z2, j)) - base) / step
        out.append((1e6 * axial / B0 * 1e-3, 1e6 * radial / B0 * 1e-3))
    return t, out


def random_errors(coils, sigma_mm=0.2, trials=2000, seed=22):
    """Peak-to-peak deviation (ppm) of magnets whose eight windings all have random errors
    of position and radius (normal, standard deviation sigma_mm)."""
    t, table = tolerance_table(coils)
    ideal = 1e6 * (F.field(coils, D.R_DSV * np.sin(t), D.R_DSV * np.cos(t))[0] / B0 - 1)
    rng = np.random.default_rng(seed)
    shapes = [s for ax, ra in table for s in (ax, -ax[::-1], ra, ra[::-1])]
    q = ideal + sigma_mm * rng.normal(size=(trials, len(shapes))) @ np.array(shapes)
    return np.sort(q.max(axis=1) - q.min(axis=1))


def energy_regions(coils, h=0.01):
    """Energy of the field, integral of B^2/2mu0, inside |z| < 0.8 m, by distance from the axis."""
    edge = {"r < 0.45 m (bore)": (0, 0.45), "0.45 to 0.60 m (main windings)": (0.45, 0.60), "0.60 to 0.95 m": (0.60, 0.95)}
    out = {}
    z = np.arange(h / 2, 0.8, h)
    for name, (lo, hi) in edge.items():
        r = np.arange(lo + h / 2, hi, h)
        a, b = np.meshgrid(r, z)
        bz, br = F.field_inside(coils, a.ravel(), b.ravel())
        out[name] = float(np.sum((bz**2 + br**2) * a.ravel()) * 2 * TWO_PI * h * h / 2 / MU0)
    return out


def cells_as_coils(cells, d=0.01):
    """The cells of the linear program as coils, for the energy and the field."""
    return [(a - d / 2, a + d / 2, h - d / 2, h + d / 2, s * D.J) for a, h, s in zip(*cells) if abs(s) > 1e-6]


def sideways_ppm(coils, step=1e-3):
    """Peak-to-peak change (ppm) on the sphere when ONE winding moves sideways: -step dBz/dr cos(phi)."""
    t, e = np.linspace(1e-3, np.pi - 1e-3, 91), 1e-4
    r, z = D.R_DSV * np.sin(t), D.R_DSV * np.cos(t)
    out = []
    for c in coils:
        f = F.filaments([c], 6)[:, :36]
        up, down = (F.loop_field(f[0], f[1], (r + s)[:, None], z[:, None])[0] @ f[2] for s in (e, -e))
        out.append(2 * 1e6 * step * np.abs((up - down) / (2 * e)).max() / B0)
    return out


def harmonics_per_mm(coils):
    """Sensitivity matrix: zonal terms 1..4 (ppm at 0.225 m) for 1 mm error of one winding."""
    t, table = tolerance_table(coils, n=361)
    out = []
    for pair in table:
        out.append([[(2 * n + 1) / 2 * np.trapezoid(q * eval_legendre(n, np.cos(t)) * np.sin(t), t) for n in (1, 2, 3, 4)]
                    for q in pair])
    return np.array(out)                               # coil, (axial, radial), order


def inward_share(coils):
    """Share of the layers whose mean Bz (over the length) pushes them inwards."""
    out = []
    for a1, a2, z1, z2, j in coils:
        r, h = np.linspace(a1 + 1e-5, a2 - 1e-5, 201), np.linspace(z1 + 1e-4, z2 - 1e-4, 41)
        a, b = np.meshgrid(r, h, indexing="ij")
        bz = F.field_inside(coils, a.ravel(), b.ravel())[0].reshape(a.shape).mean(axis=1)
        out.append(float(np.mean(bz * j < 0)))
    return out


def axial_force_parts(coils):
    """Axial force (MN) on the end coil and on the shielding coil (upper half) from the main coils and
    from the shielding coils. A coil exerts no net force on itself."""
    def force(target, sources):
        a1, a2, z1, z2, j = target
        x, w = np.polynomial.legendre.leggauss(10)
        a, h = np.meshgrid((a1 + a2 + (a2 - a1) * x) / 2, (z1 + z2 + (z2 - z1) * x) / 2)
        br = F.field_inside(sources, a.ravel(), h.ravel())[1].reshape(a.shape)
        return float(np.sum(np.outer(w, w) * -j * br * TWO_PI * a) * (a2 - a1) * (z2 - z1) / 4) / 1e6
    return [(force(c, coils[:3]), force(c, coils[3:])) for c in (coils[2], coils[3])]


def design():
    """The magnet of the book: (cells of step 1, x of step 2, turns, coils of step 3)."""
    cells = D.start_map()
    x, _, _ = D.refine(START)
    turns, y = D.choose_turns(x)
    return cells, x, turns, D.wound(y, turns)


def main():
    began = time.time()
    cells, x, turns, coils = design()
    main_coils, shield = coils[:3], coils[3:]

    # ---- a: one solenoid --------------------------------------------------------------
    a_mean, length = 0.55, 1.6
    u = length / 2 / a_mean
    c2 = -1.5 / (1 + u * u) ** 2
    lines = [f"solenoid a = {a_mean} m, length {length} m: c2 = {c2:.4f}",
             f"on the axis at 0.225 m: c2 (z/a)^2 = {100 * c2 * (0.225 / a_mean)**2:.2f} %",
             f"ampere-turns for 3 T: {B0 * 2 * math.hypot(a_mean, 0.8) / MU0 / 1e6:.3f} MA"]
    lines += [f"length {q:5.1f} m: {solenoid_ppm(a_mean, q):9.1f} ppm peak-to-peak on the 45 cm sphere"
              for q in (1.6, 2.4, 3.2, 6.4)]
    lines.append(f"10 ppm needs {brentq(lambda q: solenoid_ppm(a_mean, q) - 10, 4, 40):.1f} m")
    write_output(__file__, "a_solenoid", lines)
    z = np.linspace(0, 0.4, 81)
    axis = lambda q: ((q / 2 - z) / np.hypot(a_mean, q / 2 - z) + (q / 2 + z) / np.hypot(a_mean, q / 2 + z)) / 2 \
        / (q / 2 / math.hypot(a_mean, q / 2)) - 1                                   # noqa: E731
    ours = F.field(coils, 0 * z, z)[0] / F.zonal(coils, 0) - 1
    write_csv("ch22-solenoid.csv", ("z", "short", "long", "design"),
              zip(100 * z, 100 * axis(1.6), 100 * axis(3.2), 100 * ours))

    # ---- b: zonal terms ---------------------------------------------------------------
    sol = [(0.549, 0.551, 0.0, 0.8, 1.0)]
    zs, zd = zonal_ppm(sol), zonal_ppm(coils)
    lines = ["n      solenoid 1.6 m      design      (ppm at 0.225 m on the axis)"]
    lines += [f"{n:<3d} {zs[n]:14.1f} {zd[n]:14.2f}" for n in zs]
    t = 0.7
    direct = 1e6 * (F.field(coils, [0.225 * math.sin(t)], [0.225 * math.cos(t)], 10)[0][0] / F.zonal(coils, 0) - 1)
    series = sum(v * eval_legendre(n, math.cos(t)) for n, v in zonal_ppm(coils, range(2, 41, 2)).items())
    lines += [f"off the axis (40.1 degrees): elliptic integrals {direct:.4f} ppm, zonal sum {series:.4f} ppm"]
    for n in (2, 4, 6):
        p = eval_legendre(n, np.linspace(-1, 1, 20001))
        lines.append(f"P{n}: from {p.min():.4f} to {p.max():.4f}, range {p.max() - p.min():.4f}")
    lines.append(f"1 ppm at 3 T = {1e-6 * B0 * constant('proton_gyromagnetic_ratio') / TWO_PI:.1f} Hz")
    write_output(__file__, "b_zonal", lines)
    write_csv("ch22-legendre.csv", ("theta", "p2", "p4", "p6"),
              [(q, *(eval_legendre(n, math.cos(math.radians(q))) for n in (2, 4, 6))) for q in range(0, 181, 2)])

    # ---- c: loops ---------------------------------------------------------------------
    ratio = 0.225 / a_mean
    lines = [f"sphere radius / loop radius = {ratio:.3f}", f"no pair, one loop: {loops_ppm([0.0], [0.5], ratio):.0f} ppm"]
    for k in (1, 2, 3):
        p, i = loop_pairs(k)
        lines.append(f"{k} pair(s): z/a = {', '.join(f'{v:.4f}' for v in p)}; currents "
                     f"{', '.join(f'{v:.3f}' for v in i)}; terms cancelled {2 * k - 1}; {loops_ppm(p, i, ratio):.1f} ppm")
    write_output(__file__, "c_loops", lines)
    zz = np.linspace(0, 1.6, 81)
    norm = {n: F.loop_zonal(1.0, zz, n) / F.loop_zonal(1.0, 0.0, 0) for n in (2, 4, 6)}
    write_csv("ch22-loopterms.csv", ("z", "n2", "n4", "n6"), zip(zz, *(norm[n] * ratio**n * 100 for n in (2, 4, 6))))

    # ---- d: the design ----------------------------------------------------------------
    pp, rms = deviation(coils)
    b_centre = F.zonal(coils, 0)
    nt = [a * b for a, b in turns]
    wire = [2 * n * math.pi * (c[0] + c[1]) for n, c in zip(nt, coils)]        # both halves, m
    lines = [f"J = {D.J / 1e6:.2f} A/mm2, cell {1e3 * D.CELL_Z} x {1e3 * D.CELL_R} mm",
             "coil     r_in    r_out    z_low    z_high  (mm)  layers turns/layer turns  km (both halves)"]
    lines += [f"{n:7s} {1e3 * c[0]:7.2f} {1e3 * c[1]:7.2f} {1e3 * c[2]:7.2f} {1e3 * c[3]:7.2f} {t_[0]:4d} {t_[1]:4d} {m:5d} {w / 1e3:6.2f}"
              for n, c, t_, m, w in zip(NAMES, coils, turns, nt, wire)]
    lines += [f"field in the centre {b_centre:.6f} T",
              f"45 cm sphere: {pp:.2f} ppm peak-to-peak, {rms:.2f} ppm rms",
              *(f"with all dimensions rounded to {10.0**(3 - k)} mm: "
                f"{deviation([(*(round(v, k) for v in c[:4]), c[4]) for c in coils])[0]:.2f} ppm" for k in (5, 4))]
    everywhere = D.start_map(depth=0.40)
    size = lambda c: 2 * np.sum(np.abs(c[2]) * TWO_PI * c[0]) * 1e-4                # noqa: E731
    part = lambda c: int(np.sum((np.abs(c[2]) > 0.02) & (np.abs(c[2]) < 0.98)))     # noqa: E731
    lines += [f"cells allowed {len(c[0])}: volume {size(c):.4f} m3, {part(c)} partly filled, "
              f"{int(np.sum((np.abs(c[2]) > 0.02) & (c[0] > 0.6) & (c[0] < 0.9)))} used between 0.60 and 0.90 m" for c in (cells, everywhere)]
    lines += [f"{200 * r:.0f} cm sphere: {deviation(coils, r)[0]:.2f} ppm peak-to-peak" for r in (0.15, 0.2, 0.25)]
    total = sum(wire)
    ampkm = total * I0 / 1e6
    lines += [f"conductor {total / 1e3:.2f} km, {ampkm:.1f} kA km; winding volume {D.volume(coils):.4f} m3 "
              f"(step 1: {2 * np.sum(np.abs(cells[2]) * TWO_PI * cells[0]) * 1e-4:.4f}, step 2: {D.volume(D.blocks(x)):.4f})"]
    # condition number of the sensitivity matrix: B0 and Z2..Z8 against five thin rings
    rings = np.array([[2 * F.loop_zonal(0.54, h, n) * D.R_DSV**n for h in (0.1, 0.25, 0.4, 0.55, 0.7)] for n in (0, 2, 4, 6, 8)])
    sv = np.linalg.svd(rings, compute_uv=False)
    lines.append(f"five ring pairs, five conditions: singular values {', '.join(f'{v / sv[0]:.2g}' for v in sv)} of the largest")
    write_output(__file__, "d_design", lines)
    write_csv("ch22-map.csv", ("z", "r", "share"), [(100 * h, 100 * a, s) for a, h, s in zip(*cells) if abs(s) > 0.02])
    sweep, seed = [], x
    for half in (0.80, 0.775, 0.75, 0.725, 0.70):
        s = seed.copy()
        s[[6, 7, 9, 10]] -= 0.0 if half == 0.80 else 0.025
        y, worst, _ = D.refine(s, half=half, steps=25)
        c = D.blocks(y)
        sweep.append((200 * half, deviation(c, n=61)[0], F.peak_field(c)[2][0], D.volume(c) * D.J / 1e6))
        seed = y
    write_csv("ch22-length.csv", ("length", "ppm", "peak", "kakm"), sweep)
    free = D.start_map(half=0.70, depth=0.16)
    free_coils = cells_as_coils(free)
    write_output(__file__, "d_length", ["winding length (cm), ppm p-p, peak field (T), kA km, load line"] +
                 [f"{a:6.1f} {b:7.1f} {c:6.2f} {d:6.1f} {load_line(c):6.3f}" for a, b, c, d in sweep] +
                 [f"load line 0.70 is reached at {brentq(lambda b: load_line(b) - 0.70, 4.5, 7):.2f} T",
                  f"free cells, 140 cm: {deviation(free_coils, n=61)[0]:.1f} ppm, {D.volume(free_coils) * D.J / 1e6:.0f} kA km, "
                  f"reversed cells next to the bore: {int(np.sum((free[2] < -0.02) & (free[0] < 0.8)))}"])

    # ---- e: shield --------------------------------------------------------------------
    bm, bs = F.zonal(main_coils, 0), F.zonal(shield, 0)
    alone = [(*c[:4], c[4] * B0 / bm) for c in main_coils]
    mm, ms = moment(main_coils), moment(shield)
    ni = [2 * n * I0 for n in nt]
    dist = {(k, lev, w): stray_distance(c, ang, lev) for k, c in (("with", coils), ("alone", alone))
            for lev in (0.5e-3, 0.9e-3) for w, ang in (("axis", 0.0), ("radius", math.pi / 2))}
    lines = [f"centre: main {bm:.3f} T, shield {bs:.3f} T; shield removes {-100 * bs / bm:.1f} % of the main field",
             f"ampere-turns: main {sum(ni[:3]) / 1e6:.3f} MA, shield {ni[3] / 1e6:.3f} MA",
             f"dipole moment: main {mm / 1e6:.3f} MA m2, shield {ms / 1e6:.3f}, sum {100 * (mm + ms) / mm:.1f} % of main"]
    lines += [f"{k:5s} |B| = {1e3 * lev:.1f} mT at {v:.2f} m on the {w}" for (k, lev, w), v in dist.items()]
    alone_w = F.energy_from_inductance(alone)
    lines.append(f"main coils alone at 3 T: {(mm * B0 / bm) / 1e6:.3f} MA m2, energy {alone_w / 1e6:.2f} MJ, "
                 f"{sum(ni[:3]) * B0 / bm / 1e6:.3f} MA turns")
    plain = cells_as_coils(D.start_map(stray=None))
    lines.append(f"uniform magnet without shield (linear program): {deviation(plain, n=61)[0]:.1f} ppm, "
                 f"energy {F.energy_from_inductance(plain) / 1e6:.2f} MJ, 0.5 mT at {stray_distance(plain, 0.0, 0.5e-3):.1f} m; "
                 f"main coils alone {deviation(alone, n=61)[0]:.0f} ppm")
    lines += [f"on the axis at {q} m: {float(F.field(coils, [0.0], [q])[0][0]):.3f} T" for q in (0.9, 1.5, 3.0)]
    hw = lambda c, r: float(np.hypot(*F.field(c, [0.0], [r]))[0])                  # noqa: E731
    lines.append(f"on the axis from 6 m to 12 m |B| falls to 1/{hw(alone, 6) / hw(alone, 12):.1f} (main alone), "
                 f"1/{hw(coils, 6) / hw(coils, 12):.1f} (with shield)")
    write_output(__file__, "e_shield", lines)
    angles = np.linspace(0, math.pi / 2, 46)
    write_csv("ch22-stray.csv", ("zw", "rw", "za", "ra"), [
        (p * math.cos(g), p * math.sin(g), q * math.cos(g), q * math.sin(g))
        for g in angles for p, q in [(stray_distance(coils, g, 0.5e-3), stray_distance(alone, g, 0.5e-3))]])

    # ---- f: conductor -----------------------------------------------------------------
    peaks = F.peak_field(coils, 41)
    b_max = max(p[0] for p in peaks)
    lines = [f"metal {1e6 * METAL:.3f} mm2, NbTi {1e6 * A_SC:.4f} mm2, J in NbTi {I0 / A_SC / 1e6:.0f} A/mm2",
             "coil    |B|     Bz     Br   (T)  r (m)   z (m)  I/Ic(B)  load line  T_share (K)"]
    lines += [f"{n:7s} {p[0]:5.2f} {p[1]:6.2f} {p[2]:6.2f} {p[3]:7.4f} {p[4]:7.4f} {I0 / A_SC / jc_nbti(p[0], T_BATH):6.3f}"
              f" {load_line(p[0]):8.3f} {sharing_temperature(p[0]):9.2f}" for n, p in zip(NAMES, peaks)]
    lines += [f"Jc at {b_max:.2f} T, 4.2 K: {jc_nbti(b_max, 4.2) / 1e6:.0f} A/mm2, Ic {A_SC * jc_nbti(b_max, 4.2):.0f} A",
              f"meeting point: {I0 / load_line(b_max):.0f} A, {b_max / load_line(b_max):.2f} T; "
              f"Jc there {jc_nbti(b_max / load_line(b_max), 4.2) / 1e6:.0f} A/mm2",
              f"peak / central field {b_max / B0:.3f}",
              f"with Jc(5 T, 4.2 K) = 2500 A/mm2: load line {load_line(b_max, scale=5 / 6):.3f}, "
              f"temperature margin {sharing_temperature(b_max, 5 / 6) - T_BATH:.2f} K"]
    write_output(__file__, "f_conductor", lines)
    write_csv("ch22-jc.csv", ("b", "i42", "i60"), [(b, A_SC * jc_nbti(b, 4.2), A_SC * jc_nbti(b, sharing_temperature(b_max)))
                                                  for b in np.linspace(3, 10.5, 76)])
    cellrows = []
    for a1, a2, z1, z2, _ in coils:
        nr, nz = max(3, round((a2 - a1) / 0.0105)), max(3, round((z2 - z1) / 0.0105))
        a, h = np.meshgrid(a1 + (np.arange(nr) + 0.5) * (a2 - a1) / nr, z1 + (np.arange(nz) + 0.5) * (z2 - z1) / nz)
        cellrows += list(zip(100 * h.ravel(), 100 * a.ravel(), np.hypot(*F.field_inside(coils, a.ravel(), h.ravel()))))
    write_csv("ch22-winding.csv", ("z", "r", "b"), cellrows)

    # ---- g: forces --------------------------------------------------------------------
    forces = F.body_forces(coils)
    lines = ["coil    mean J Bz r (MPa)  on metal (MPa)  innermost turn J Bz r (MPa)  axial force (MN, + = away from centre)"]
    fill = METAL / (D.CELL_Z * D.CELL_R)
    for n, c, f in zip(NAMES, coils, forces):
        h = np.linspace(c[2] + 1e-4, c[3] - 1e-4, 31)
        for_side = [abs(c[4]) * r * np.abs(F.field_inside(coils, np.full(31, r), h)[0]).max() for r in (c[0] + 1e-5, c[1] - 1e-5)]
        lines.append(f"{n:7s} {f[0] / 1e6:8.1f} {f[0] / 1e6 / fill:14.1f} {max(for_side) / 1e6:16.1f} {f[1] / 1e6:18.3f}")
    lines += [f"end coil {abs(forces[2][1]) / 9.81e3:.0f} tonnes-force, shield {abs(forces[3][1]) / 9.81e3:.0f}",
              f"magnetic pressure at 3 T {B0**2 / 2 / MU0 / 1e6:.3f} MPa = {B0**2 / 2 / MU0 / 1e5:.1f} bar, on the end coil's "
              f"inner surface {b_max**2 / 2 / MU0 / 1e5:.0f} bar"]
    lines += [f"{n}: axial force from the main coils {p:+.2f} MN, from the shielding coils {q:+.2f} MN"
              for n, (p, q) in zip(("end coil", "shield"), axial_force_parts(coils))]
    lines.append("layers pushed inwards (mean Bz over the length): " + ", ".join(f"{n} {100 * s:.0f} %" for n, s in zip(NAMES, inward_share(coils))))
    write_output(__file__, "g_forces", lines)

    # ---- h: energy --------------------------------------------------------------------
    w1 = F.energy_from_inductance(coils)
    w3 = sum(f[2] for f in forces)
    grids = [(h, *fem.solve(coils, h)) for h in (0.02, 0.01, 0.005)]
    w2 = grids[-1][1]
    ind = 2 * w1 / I0**2
    bore = B0**2 / 2 / MU0 * math.pi * R_BORE**2 * 1.6
    lines = [f"route 1, inductance of rings: {w1 / 1e6:.4f} MJ"]
    lines += [f"route 2, finite elements, {1e3 * g[0]:.0f} mm, {g[4]} unknowns: {g[1] / 1e6:.4f} MJ, centre {g[2]:.4f} T, "
              f"difference {100 * (g[1] / w1 - 1):+.3f} %" for g in grids]
    lines += [f"route 3, forces (virial): {w3 / 1e6:.4f} MJ, difference {100 * (w3 / w1 - 1):+.4f} %",
              f"L = 2W/I^2 = {ind:.2f} H at {I0:.0f} A", f"bore cylinder r = {R_BORE} m, 1.6 m long: {bore / 1e6:.2f} MJ, "
              f"L {2 * bore / I0**2:.1f} H; W/estimate {w1 / bore:.2f}",
              f"effective volume 2 mu0 W/B0^2 = {2 * MU0 * w1 / B0**2:.2f} m3",
              f"charging at 5 V: {5 / ind:.4f} A/s, {ind * I0 / 5 / 3600:.2f} h; per 10 V: {ind * I0 / 10 / 3600:.2f} h"]
    groups = [[c] for c in coils]
    self_w = [F.energy_from_inductance(g) for g in groups]
    wm, wsh = F.energy_from_inductance(main_coils), self_w[3]
    lines.append(f"main coils alone {wm / 1e6:.2f} MJ, shield alone {wsh / 1e6:.2f}, interaction {(w1 - wm - wsh) / 1e6:.2f}")
    m_cu, m_sc = total * (METAL - A_SC) * RHO_CU, total * A_SC * RHO_NBTI
    cond = m_cu + m_sc
    cold = cond * (1 + STRUCTURE)
    lines += [f"conductor mass {cond:.0f} kg (copper {m_cu:.0f}, NbTi {m_sc:.0f}); cold mass estimate {cold:.0f} kg",
              f"energy per conductor mass {w1 / cond / 1e3:.2f} J/g"]
    parts = energy_regions(coils)
    lines += [f"{n}: {v / 1e6:.2f} MJ, {100 * v / w1:.0f} %" for n, v in parts.items()]
    lines.append(f"all the rest: {(w1 - sum(parts.values())) / 1e6:.2f} MJ, {100 - 100 * sum(parts.values()) / w1:.0f} %")
    x15 = x * np.array([1, 1, 0.5] * 4)
    for half in (0.80, 0.775, 0.75):
        if half < 0.80:
            x15[[6, 7, 9, 10]] -= 0.025
        x15, _, _ = D.refine(x15, half=half, b0=1.5, j=100e6, stray=(2.5, 4.0, 0.49e-3))
        c15 = D.blocks(x15, j=100e6)
        lines.append(f"1.5 T case of the review, windings {200 * half:.0f} cm: {F.energy_from_inductance(c15) / 1e6:.2f} MJ, "
                     f"{D.volume(c15) * 100:.1f} kA km, {deviation(c15, n=61)[0]:.1f} ppm, peak {max(p[0] for p in F.peak_field(c15)):.2f} T")
    lines += [f"{n}: {w} MJ, {b} T, V_eff {2 * MU0 * w * 1e6 / b**2:.2f} m3" + (f", L {2 * w * 1e6 / i**2:.1f} H" if i else "")
              for n, b, w, i in PUBLISHED]
    write_output(__file__, "h_energy", lines)
    write_csv("ch22-energy.csv", ("b", "w"), [(b, w) for _, b, w, _ in PUBLISHED])
    write_csv("ch22-fem.csv", ("h", "err"), [(1e3 * g[0], 100 * (1 - g[1] / w1)) for g in grids])

    # ---- i: tolerances ----------------------------------------------------------------
    _, table = tolerance_table(coils)
    span = [(np.ptp(ax), np.ptp(ra)) for ax, ra in table]
    lines = ["one winding, 1 mm: along z, in radius (ppm peak-to-peak on the 45 cm sphere)"]
    lines += [f"{n:7s} {p:7.1f} {q:7.1f}" for n, (p, q) in zip(NAMES, span)]
    for sig in (0.05, 0.2, 0.5):
        q = random_errors(coils, sig)
        lines.append(f"all windings, random {sig} mm: median {np.median(q):.0f} ppm, 95 % below {q[int(0.95 * len(q))]:.0f} ppm")
    lines.append("one winding, 1 mm sideways: " + ", ".join(f"{n} {v:.0f} ppm" for n, v in zip(NAMES, sideways_ppm(coils))))
    lines.append("sensitivity matrix, ppm at 0.225 m per mm; orders 1, 2, 3, 4")
    lines += [f"{n:7s} {kind}: " + " ".join(f"{v:8.0f}" for v in row)
              for n, both in zip(NAMES, harmonics_per_mm(coils)) for kind, row in zip(("axial ", "radius"), both)]
    write_output(__file__, "i_tolerance", lines)
    write_csv("ch22-tolerance.csv", ("i", "axial", "radial"), [(k + 1, p, q) for k, (p, q) in enumerate(span)])

    examples(coils, w1, ind, nt)

    today = "2026-12-24"
    rec = lambda v, u_, note: {"value": float(f"{v:.4g}"), "unit": u_, "note": note, "tag": "computed",   # noqa: E731
                               "source": "companion/ch22/magnet.py", "retrieved": today}
    given = lambda v, u_, note: {"value": v, "unit": u_, "note": note, "tag": "assumed",                  # noqa: E731
                                 "source": "chosen for teaching, Ch 22", "retrieved": today}
    publish("ch22", {
        "clinical_current": given(I0, "A", "operating current of the 3 T design (A-001)"),
        "clinical_inductance": rec(ind, "H", "all eight coils in series at 500 A; from the energy, 2W/I^2"),
        "clinical_energy": rec(w1, "J", "stored energy at 3 T and 500 A"),
        "clinical_peak_field": rec(b_max, "T", "largest |B| on the conductor, inner surface of the end coils"),
        "clinical_peak_field_shield": rec(peaks[3][0], "T", "largest |B| on the conductor of the shielding coils"),
        "clinical_load_line": rec(load_line(b_max), "", "I/I_ss along the load line at 4.2 K; assumed Jc(5 T, 4.2 K) = 3000 A/mm2"),
        "clinical_sharing_temperature": rec(sharing_temperature(b_max), "K", "temperature at which Ic = 500 A at the peak field"),
        "clinical_conductor_length": rec(total, "m", "all eight coils"),
        "clinical_conductor_mass": rec(cond, "kg", "copper and NbTi, no insulation"),
        "clinical_cold_mass_estimate": rec(cold, "kg", "ESTIMATE: conductor plus 50 % (assumed) for formers, bands, helium vessel; no helium"),
        "clinical_conductor_metal_area": given(float(f"{METAL:.4g}"), "m^2", "bare conductor, 2.90 mm x 1.65 mm"),
        "clinical_copper_ratio": given(CU_SC, "", "copper to NbTi by area"),
        "clinical_winding_current_density": rec(D.J, "A/m^2", "500 A in an insulated cell of 3.00 mm x 1.75 mm"),
        "clinical_winding_inner_radius": rec(min(c[0] for c in coils), "m", "innermost turn"),
        "clinical_winding_outer_radius": rec(max(c[1] for c in coils), "m", "outermost turn, shielding coils"),
        "clinical_winding_length": rec(2 * max(c[3] for c in coils), "m", "from end to end of the windings"),
        "clinical_warm_bore": given(0.90, "m", "diameter of the warm bore of the cryostat, for a 70 cm patient bore"),
        "clinical_cryostat_length": given(1.80, "m", "windings plus 20 cm, rule of the review Parizh 2017"),
        "clinical_homogeneity_45cm": rec(pp, "ppm", "peak-to-peak on a 45 cm sphere, ideal windings on paper, before building errors and any shim; "
                                         "needs dimensions to 0.001 mm; 9.8 ppm at 0.01 mm, 35 ppm at 0.1 mm"),
        "clinical_stray_axial_05mT": rec(dist["with", 0.5e-3, "axis"], "m", "0.5 mT (5 G) line on the axis, from the centre"),
        "clinical_stray_radial_05mT": rec(dist["with", 0.5e-3, "radius"], "m", "0.5 mT (5 G) line in the plane z = 0, from the centre"),
        "clinical_stray_axial_09mT": rec(dist["with", 0.9e-3, "axis"], "m", "0.9 mT (9 G) line on the axis, from the centre"),
        "clinical_stray_radial_09mT": rec(dist["with", 0.9e-3, "radius"], "m", "0.9 mT (9 G) line in the plane z = 0, from the centre"),
        "clinical_hoop_stress_metal": rec(max(f[0] for f in forces) / fill, "Pa", "mean over the winding of the shielding coil, on the bare conductor"),
        "clinical_end_coil_force": rec(abs(forces[2][1]), "N", "axial force on one end coil, towards the centre"),
    })
    print(f"\n{time.time() - began:.0f} s")


R_BORE = 0.45
# name, T, MJ, A: the sources stand in the chapter
PUBLISHED = [("Siemens demonstrator 2017", 1.494, 4.47, 468), ("compact 7 T head", 7.0, 16.5, 448),
             ("7 T Minnesota", 7.0, 78.9, None), ("10.5 T Minnesota", 10.5, 279, None), ("Iseult 11.7 T", 11.72, 338, 1470)]


def examples(coils, w1, ind, nt):
    """Worked examples and exercises."""
    u, a = 0.9, 0.55
    c2_sol = -1.5 / (1 + (0.6 / a) ** 2) ** 2
    c2_pair = 1.5 * (4 * u * u - 1) / (1 + u * u) ** 2
    lines = [f"ex 1: solenoid 1.2 m, a = 0.55: c2 = {c2_sol:.4f}; pair u = 0.9: {c2_pair:.4f}; ratio {-c2_sol / c2_pair:.4f}; "
             f"B main {B0 / (1 - c2_sol / c2_pair):.3f} T"]
    for a_s in (0.75, 0.95):
        k = (0.55 / a_s) ** 2
        g = lambda r: 1 / math.hypot(r, 0.8)                                        # noqa: E731
        lines.append(f"ex 2: shield radius {a_s}: ampere-turn ratio {k:.3f}, central loss {k * g(a_s) / g(0.55):.3f}, "
                     f"wire ratio {k * a_s / 0.55:.3f}")
    lines += [f"ex 3: same coils at 1.5 T: 250 A, {w1 / 4e6:.2f} MJ, L {ind:.1f} H, peak {F.peak_field(coils)[2][0] / 2:.2f} T",
              f"same field shape with 1000 A conductor (half the turns): L {ind / 4:.1f} H",
              f"exercise: 5 ppm at 3 T {5e-6 * B0 * constant('proton_gyromagnetic_ratio') / TWO_PI:.0f} Hz",
              f"exercise: 7 T scaled {w1 / 1e6 * (7 / 3)**2:.1f} MJ, pressure {7**2 / 2 / MU0 / 1e5:.0f} bar",
              f"exercise: end coil hoop with J 150 A/mm2, 5 T, 0.5 m {150e6 * 5 * 0.5 / 1e6:.0f} MPa"]
    small = D.refine(START, r_in=0.45, steps=60)
    c = D.blocks(small[0], r_in=0.45)
    lines.append(f"60 cm class, windings from 0.45 m: {F.energy_from_inductance(c) / 1e6:.2f} MJ, {D.volume(c) * D.J / 1e6:.1f} kA km, "
                 f"peak {max(p[0] for p in F.peak_field(c)):.2f} T, {deviation(c, n=61)[0]:.1f} ppm")
    pair_at = F.MU0 / a * (1 + u * u) ** -1.5                    # field of a pair per ampere-turn of each loop
    lines.append(f"ex 1: pair field {B0 - B0 / (1 - c2_sol / c2_pair):.3f} T needs {(B0 - B0 / (1 - c2_sol / c2_pair)) / pair_at / 1e6:.3f} MA turns in each loop")
    big = brentq(lambda q: loops_ppm([0.5], [1.0], q) - 10, 0.01, 0.3)
    lines.append(f"Helmholtz pair: 10 ppm sphere has radius {big:.4f} a")
    lines.append(f"5.85 T (150 cm): load line {load_line(5.85):.3f}, T_share {sharing_temperature(5.85):.2f} K, Ic {A_SC * jc_nbti(5.85, 4.2):.0f} A")
    m_main, m_shield = moment(coils[:3]), moment(coils[3:])
    rest = m_main + 0.9 * m_shield
    lines.append(f"shield 10 % weak: moment {rest / 1e6:.3f} MA m2, 0.5 mT at {(2e-7 * rest / 0.5e-3)**(1 / 3):.2f} m by the dipole formula, "
                 f"{stray_distance([*coils[:3], (*coils[3][:4], 0.9 * coils[3][4])], 0.0, 0.5e-3):.2f} m by the program")
    lines.append(f"torque in 50 uT: {(m_main + m_shield) * 5e-5:.1f} N m, without shield {m_main * B0 / F.zonal(coils[:3], 0) * 5e-5:.0f} N m")
    t, table = tolerance_table(coils)
    q = np.sum(table[2][0] * np.cos(t) * np.sin(t)) / np.sum(np.cos(t) ** 2 * np.sin(t))
    lines.append(f"end coil 1 mm outwards: linear term {q:.1f} ppm at 0.225 m")
    write_output(__file__, "x_examples", lines)


if __name__ == "__main__":
    main()
