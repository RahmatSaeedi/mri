"""Iron pieces and shim coils for the 3 T magnet.

    python clinical.py      about one minute
"""
import math
import os
import sys

for _name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_name, "2")                    # many threads fight over small matrices
import numpy as np  # noqa: E402
from scipy.optimize import linprog

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bookdata import write_csv, write_output  # noqa: E402

from ch22 import field as f22  # noqa: E402
from ch27.harmonics import basis, pp, sphere_points  # noqa: E402

B0 = 3.0
SIGMA_300, SIGMA_0 = 217.5, 221.7        # A m2 per kg, saturated iron at 298.9 K and at 0 K (NASA TM X-2542)
DENSITY_FE = 7874.0
BLOCH = -1.5 * (1 - SIGMA_300 / SIGMA_0) / 298.9         # 1/K near 299 K, if the loss grows as T^1.5
SPHERE = 0.225                           # m, radius of the 45 cm sphere
# trays between the main and the shield layers of the gradient coil of chapter 29: copper to 0.402 m and from
# 0.4295 m, about 23 mm free after insulation. 300 g in a pocket of 70 x 90 mm is a pack of 6 mm. Assumed.
RADIUS, TRAYS, POCKETS, LENGTH, FULL = 0.415, 24, 15, 1.2, 0.100      # m, -, -, m, kg in one full pocket


# [start: iron]
def iron(points, centres, mass=1.0):
    """Bz (tesla) of saturated iron of this mass (kg) in each centre, magnetized along B0 = z."""
    r = points[:, None] - centres[None]
    d2 = (r**2).sum(-1)
    return 1e-7 * SIGMA_300 * mass * (3 * r[..., 2]**2 / d2 - 1) / d2**1.5
# [end: iron]


def trays():
    phi = 2 * np.pi * np.arange(TRAYS) / TRAYS
    z = LENGTH * (np.arange(POCKETS) / (POCKETS - 1) - 0.5)
    return np.array([[RADIUS * math.cos(p), RADIUS * math.sin(p), a] for a in z for p in phi])


def zpolar(points):
    """The basis of harmonics.py has its polar axis along x; here B0 and the bore are along z."""
    return points[:, [2, 1, 0]]


def error_field(points, rng, size, top=8, ratio=0.45):
    """A random building error: terms of order n shrink as (0.45)^n; scaled to `size` ppm peak to peak."""
    a, order = basis(zpolar(points), top, SPHERE)
    f = a[:, order > 0] @ (rng.normal(size=(order > 0).sum()) * ratio**order[order > 0])
    return f * size / pp(f)


# [start: least]
def least_iron(a, field, allowed, full=FULL):
    """Smallest mass in the pockets (0..full kg) that brings the field within `allowed` ppm; None if impossible."""
    n = a.shape[1]
    cost = np.r_[np.ones(n), 0.0]                        # the last unknown is the free mean of the field
    side = np.c_[a, -np.ones(len(a))]
    result = linprog(cost, A_ub=np.r_[side, -side], b_ub=np.r_[allowed / 2 - field, allowed / 2 + field],
                     bounds=[(0, full)] * n + [(None, None)], method="highs")
    return result.x[:n] if result.status == 0 else None
# [end: least]


def out_iron():
    d = math.hypot(0, RADIUS)
    m = SIGMA_300 * 0.010
    centre, near = -1e-7 * m / d**3, -1e-7 * m / (d - SPHERE)**3
    lines = [f"saturated iron: {SIGMA_300 * DENSITY_FE / 1e6:.3f} MA/m, mu0 M = {4e-7 * math.pi * SIGMA_300 * DENSITY_FE:.2f} T",
             f"10 g: {m:.3f} A m2; at {d:.3f} m beside B0 {centre * 1e6:.2f} uT = {centre / B0 * 1e6:.2f} ppm",
             f"nearest point of the 45 cm sphere: {near * 1e6:.1f} uT = {near / B0 * 1e6:.1f} ppm",
             f"temperature coefficient of the moment: {BLOCH:.2e} per K", "",
             f"10 g at distance {RADIUS} m from the bore axis, moved along the bore: field at the centre"]
    zs = np.linspace(0, 0.6, 61)
    v = iron(np.zeros((1, 3)), np.array([[RADIUS, 0, z] for z in zs]), 0.010)[0] / B0 * 1e6
    for z in (0, 0.15, 0.30, 0.45, 0.60):
        lines.append(f"  z = {z:.2f} m: {np.interp(z, zs, v):+.3f} ppm")
    lines.append(f"  the sign changes at z = {RADIUS / math.sqrt(2):.3f} m (54.7 degrees from B0)")
    write_csv("ch27-iron.csv", ("z", "p"), list(zip(zs, v)))
    write_output(__file__, "c_iron", lines)
    return centre / B0 * 1e6, near / B0 * 1e6


# [start: displaced]
def windings():
    """The magnet of chapter 22: inner and outer radius, lower and upper end (m), current density (A/m2)."""
    out = []
    with open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ch22", "expected", "d_design.txt"), encoding="utf-8") as fh:
        for line in fh:
            if line.startswith(("main ", "shield")):
                v = [float(q) / 1e3 for q in line[7:].split()[:4]]
                out.append((*v, (-1 if line.startswith("shield") else 1) * 500 / (3.0e-3 * 1.75e-3)))
    return out


def winding(points, coil, along=0.0, wider=0.0, aside=(0.0, 0.0)):
    """Bz (tesla) of ONE winding, moved along the bore, made larger in radius, moved sideways (m)."""
    a1, a2, z1, z2, j = coil
    f = f22.filaments([(a1 + wider, a2 + wider, z1 + along, z2 + along, j)], 6)[:, :36]      # no mirror image
    r = np.hypot(points[:, 0] - aside[0], points[:, 1] - aside[1])
    return f22.loop_field(f[0], f[1], r[:, None], points[:, 2][:, None])[0] @ f[2]


def displaced(points, moves):
    """Deviation (ppm) of the whole magnet; moves[(coil, side)] = (along, wider, x, y), side +1 or -1."""
    total = np.zeros(len(points))
    for i, (a1, a2, z1, z2, j) in enumerate(windings()):
        for side in (1, -1):
            low, high = (z1, z2) if side > 0 else (-z2, -z1)
            along, wider, x, y = moves.get((i, side), (0, 0, 0, 0))
            total += winding(points, (a1, a2, low, high, j), along, wider, (x, y))
    return 1e6 * (total / total.mean() - 1)
# [end: displaced]


def out_displaced(cases=8):
    """How far iron brings back a magnet whose windings are out of place."""
    p, check = sphere_points(SPHERE, 600), sphere_points(SPHERE, 1500)
    both, c = np.r_[p, check], trays()
    a, far = iron(p, c) / B0 * 1e6, iron(check, c) / B0 * 1e6
    slope = p[:, 2:] / SPHERE                                # the order-1 term along the bore

    def best(field, full, free=False):
        extra = [np.ones((len(p), 1))] + ([slope] if free else [])
        x = np.hstack([a, *extra])
        one = np.ones((len(p), 1))
        n = a.shape[1]
        r = linprog(np.r_[np.zeros(x.shape[1]), 1.0], A_ub=np.r_[np.c_[x, -one], np.c_[-x, -one]], b_ub=np.r_[-field, field],
                    bounds=[(0, full)] * n + [(None, None)] * (x.shape[1] - n) + [(0, None)], method="highs")
        return 2 * r.x[-1], r.x[:n], (r.x[n + 1] if free else 0.0)
    lines = [f"magnet of chapter 22 with windings out of place; 24 trays x 15 pockets at {RADIUS} m",
             "ppm peak to peak, 45 cm sphere; iron chosen on 600 points, result on 1500 others", "",
             "one end coil     before   pockets of            order 1 removed by",
             "along the bore            100 g  200 g  300 g   other means, 100 g"]
    table = {}
    for mm in (0.5, 1.0, 2.0):
        f = displaced(both, {(2, 1): (mm * 1e-3, 0, 0, 0)})
        chosen = [best(f[:600], q)[1] for q in (0.1, 0.2, 0.3)]
        v = [pp(f[600:] + far @ w) for w in chosen]
        w = best(f[:600], 0.1, True)
        table[mm] = (pp(f), *v, pp(f[600:] + far @ w[1] + w[2] * check[:, 2] / SPHERE))
        lines.append(f"{mm:.1f} mm {pp(f):15.0f} {v[0]:8.0f} {v[1]:6.0f} {v[2]:6.0f} {table[mm][4]:12.0f}")
        lines.append(f"       order 1 taken out: {w[2]:.0f} ppm at the edge = {abs(w[2]) * 1e-6 * B0 / SPHERE * 1e3:.1f} mT/m"
                     f"; iron {', '.join(f'{q.sum():.0f}' for q in chosen)} kg")
    before, after = [], []
    for k in range(cases):
        rng = np.random.default_rng(k)
        f = displaced(both, {(i, s): tuple(rng.normal(0, 2e-4, 4)) for i in range(4) for s in (1, -1)})
        before.append(pp(f))
        after.append(pp(f[600:] + far @ best(f[:600], 0.1)[1]))
    table["all"] = before, after
    lines += ["", "all windings, 0.2 mm (standard deviation) along the bore, in radius and sideways;",
              f"{cases} magnets, pockets of 100 g:",
              "    before " + " ".join(f"{v:6.0f}" for v in before), "    after  " + " ".join(f"{v:6.1f}" for v in after)]
    f = displaced(p, {(2, 1): (0.5e-3, 0, 0, 0)})
    w = least_iron(a, f, 10)
    mean = (a @ w).mean()
    lines += ["", f"least iron for 10 ppm, one end coil 0.5 mm: {w.sum():.1f} kg, mean field {mean:.0f} ppm",
              f"    per kelvin of the iron {BLOCH * mean:+.4f} ppm = {BLOCH * mean * B0 * 42.577:+.2f} Hz"]
    for sheet in (0.001, 0.005):
        lines.append(f"    pockets rounded to sheets of {sheet * 1e3:.0f} g: {pp(f + a @ (np.round(w / sheet) * sheet)):.1f} ppm")
    v = [best(error_field(p, np.random.default_rng(k), 1600), 0.1)[0] for k in range(4)]
    lines += [f"1600 ppm spread at random over orders 1 to 8, 100 g: {min(v):.0f} to {max(v):.0f} ppm (4 cases)"]
    write_output(__file__, "c_passive", lines)
    return table


# [start: z2]
def on_axis_terms(radius, z):
    """Coefficients of 1, z^2 and z^4 of a pair of loops at +-z with 1 A (tesla/m^n), from a fit on the axis."""
    s = np.linspace(-0.06, 0.06, 25)
    b = sum(2e-7 * math.pi * radius**2 / (radius**2 + (s - q)**2)**1.5 for q in (z, -z))
    c = np.polyfit(s / 0.06, b, 8)[::-1]
    return c[0], c[2] / 0.06**2, c[4] / 0.06**4


def z2_coil(radius):
    """Two loop pairs with opposite current: no field at the centre, no z^4 term. Positions (m) and ratio of currents."""
    best = None
    for h1 in np.linspace(0.05, 0.9, 86) * radius:
        for h2 in np.linspace(0.6, 1.6, 101) * radius:
            if h2 < h1 + 0.1 * radius:
                continue
            a, b = on_axis_terms(radius, h1), on_axis_terms(radius, h2)
            k = -a[0] / b[0]
            z2, z4 = a[1] + k * b[1], a[2] + k * b[2]
            if abs(k) <= 4.0 and abs(z4) * radius**2 < 0.05 * abs(z2) and (best is None or abs(z2) > abs(best[3])):
                best = (h1, h2, k, z2, z4)
    return best
# [end: z2]


def out_active(clare=19.43e-6):
    """A Z2 coil of radius 0.38 m that is strong enough for 95 % of heads (Clare 2005)."""
    radius, need = 0.38, clare / 0.2**2
    h1, h2, k, z2, z4 = z2_coil(radius)
    turns = 20
    current = need / abs(z2) / turns
    length = 2 * (2 * math.pi * radius) * turns * (1 + abs(k))
    resist = 1.72e-8 * length / 4e-6
    lines = [f"needed Z2: {clare * 1e6:.2f} uT at 0.2 m = {need * 1e6:.0f} uT/m2; at 0.1 m "
             f"{need * 0.01 * 42.577e6:.0f} Hz", f"loops of radius {radius} m at +-{h1:.3f} m and +-{h2:.3f} m, ratio of currents {k:.2f}",
             f"one turn: {z2 * 1e6:.3f} uT/m2 per A;  z^4 term at 0.1 m {100 * z4 / z2 * 0.01:.1f} % of z^2",
             f"{turns} and {turns * abs(k):.0f} turns per loop: {current:.2f} A, wire {length:.0f} m of 4 mm2, {resist:.2f} ohm, "
             f"{resist * current**2:.2f} W",
             f"twice the field: {4 * resist * current**2:.2f} W"]
    write_output(__file__, "d_active", lines)
    s = np.linspace(-0.3, 0.3, 61)
    pair = [sum(2e-7 * math.pi * radius**2 / (radius**2 + (s - q)**2)**1.5 for q in (h, -h)) for h in (h1, h2)]
    scale = current * turns * 1e6
    write_csv("ch27-coil.csv", ("z", "inner", "outer", "sum", "ideal"),
              [(100 * v, scale * a, scale * k * b, scale * (a + k * b), -need * 1e6 * v * v)
               for v, a, b in zip(s, *pair)])
    return need, current, resist * current**2


def records():
    need, current, _ = out_active()
    return {"clinical_shim_z2_strength": (round(need * 1e6, -1), "uT/m2", "enough for 95 % of 418 heads at 3 T (Clare 2005)", "document"),
            "clinical_iron_temperature": (round(BLOCH * 1e6), "ppm/K", "relative change of the moment of saturated iron near 300 K; estimate from T^1.5; the fitted function of Evans 2014 gives -87")}


if __name__ == "__main__":
    out_iron()
    out_displaced()
    out_active()
