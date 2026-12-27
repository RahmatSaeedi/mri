"""Field of small, weakly magnetic pieces near the imaging sphere, and their test on a balance.

Bench axes: x along the bore, y up, z along B0. Lengths in metres.
"""
from __future__ import annotations

import math

import numpy as np

from bookdata import constant, read, write_csv, write_output
from ch26.field import cube_field

MU0 = constant("vacuum_permeability")
B0 = constant("bench_field")
SPHERE = 0.10                                    # radius of the imaging sphere
G = 9.80665

# socket-head screw M6 x 20: (radius, start, length) of head and thread along the screw axis
HEAD_R, HEAD_L, THREAD_L = 0.005, 0.006, 0.020
THREAD_R = math.sqrt(20.1e-6 / math.pi)          # stress area of M6
SOCKET = 2 * math.sqrt(3) * 0.0025**2 * 0.003    # hexagonal hole, 5 mm across flats, 3 mm deep
V_HEAD = math.pi * HEAD_R**2 * HEAD_L - SOCKET
V_THREAD = math.pi * THREAD_R**2 * THREAD_L
MU_HEAD, MU_THREAD = 1.8, 1.2                    # highest head and usual thread, Weber and Fajans 1998
SCREW_RADIUS, SCREW_X = 0.122, 0.060             # distance from the axis; x of the seat of the head


def demag(length, diameter):
    """Demagnetizing factors (along the axis, across it) of the ellipsoid with this length and diameter."""
    m = length / diameter
    if abs(m - 1) < 1e-6:
        return 1 / 3, 1 / 3
    if m > 1:
        s = math.sqrt(m * m - 1)
        n = (m / s * math.log(m + s) - 1) / (m * m - 1)
    else:
        s = math.sqrt(1 - m * m)
        n = (1 - m / s * math.acos(m)) / (1 - m * m)
    return n, (1 - n) / 2


# [start: a]
def moment(chi, volume, length, diameter, axis, b0=B0):
    """Magnetic moment of a rod in the field b0 along z; shape enters through the demagnetizing factor."""
    axis = np.asarray(axis, float) / np.linalg.norm(axis)
    along, across = demag(length, diameter)
    h = np.array([0.0, 0.0, b0 / MU0])
    h_along = (h @ axis) * axis
    return chi * volume * (h_along / (1 + along * chi)
                           + (h - h_along) / (1 + across * chi))


def ppm_of(points, place, m, b0=B0):
    """Change of the field component along B0, in ppm, of a small piece."""
    d = points - place
    r = np.linalg.norm(d, axis=1)
    b = MU0 / 4 / math.pi * (3 * (d @ m) * d[:, 2] / r**5 - m[2] / r**3)
    return b / b0 * 1e6
# [end: a]


def sphere_points(n=6000, radius=SPHERE):
    """Evenly spread points on the surface: the extremes of a harmonic field lie there."""
    k = np.arange(n) + 0.5
    c, a = 1 - 2 * k / n, math.pi * (1 + math.sqrt(5)) * k
    s = np.sqrt(1 - c * c)
    return radius * np.stack([s * np.cos(a), s * np.sin(a), c], axis=1)


def span(v):
    return float(v.max() - v.min())


def screw_places():
    """Four screws parallel to the bore, two at each end of the frame, 45 degrees left and right below the axis.
    Returns the seat of the head and the direction seat to tip (towards the middle of the bore)."""
    return [(np.array([sx * SCREW_X, -SCREW_RADIUS / math.sqrt(2), sz * SCREW_RADIUS / math.sqrt(2)]),
             np.array([-sx, 0.0, 0.0])) for sx in (-1, 1) for sz in (-1, 1)]


def screw_ppm(points, seat, u, chi_head, chi_thread):
    head, thread = seat - u * HEAD_L / 2, seat + u * THREAD_L / 2
    return (ppm_of(points, head, moment(chi_head, V_HEAD, HEAD_L, 2 * HEAD_R, u))
            + ppm_of(points, thread, moment(chi_thread, V_THREAD, THREAD_L, 2 * THREAD_R, u)))


def four(points, chi_head, chi_thread=None):
    chi_thread = chi_head if chi_thread is None else chi_thread
    return sum(screw_ppm(points, p, u, chi_head, chi_thread) for p, u in screw_places())


def harmonic_basis(p, order):
    """Real solid harmonics up to `order`, from the recursion in x, y, z (columns)."""
    x, y, z = p.T
    c, s = [np.ones_like(x)], [np.zeros_like(x)]
    for m in range(1, order + 1):
        c.append(x * c[-1] - y * s[-1]); s.append(x * s[m - 1] + y * c[m - 1])
    r2, cols = x * x + y * y + z * z, []
    for m in range(order + 1):
        a, b = np.zeros_like(x), np.ones_like(x)
        for n in range(m, order + 1):
            cols.append(b * c[m])
            if m:
                cols.append(b * s[m])
            a, b = b, ((2 * n + 1) * z * b - (n + m) * r2 * a) / (n - m + 1)
    return np.stack(cols, axis=1)


def after_shim(points, v, order):
    a = harmonic_basis(points / SPHERE, order)
    return v - a @ np.linalg.lstsq(a, v, rcond=None)[0]


# ---- cells: the independent route, and the force on the balance ---------------------------------------------------
def cells(h=0.001):
    """Cubes that fill head and thread, axis along the third coordinate, head from 0 to 6 mm."""
    out = []
    for r, z0, length, vol in ((HEAD_R, 0, HEAD_L, V_HEAD), (THREAD_R, HEAD_L, THREAD_L, V_THREAD)):
        g = np.arange(-6, 6) * h + h / 2
        x, y, z = [a.ravel() for a in np.meshgrid(g, g, z0 + (np.arange(round(length / h)) + 0.5) * h)]
        keep = np.hypot(x, y) < r
        n = keep.sum()
        out.append((np.stack([x, y, z], 1)[keep], np.full(n, vol / n)))
    p = np.concatenate([o[0] for o in out]); v = np.concatenate([o[1] for o in out])
    return p, v, p[:, 2] < HEAD_L


def solve_cells(field, chi, p, v):
    """Moments of cells that also magnetize one another (field: B at each cell, no simple shape assumed)."""
    n = len(p)
    d = p[:, None] - p[None]
    r = np.linalg.norm(d, axis=2) + np.eye(n)
    t = (3 * d[:, :, :, None] * d[:, :, None, :] / r[..., None, None]**5
         - np.eye(3) / r[..., None, None]**3) / 4 / math.pi
    t[np.arange(n), np.arange(n)] = -np.eye(3) / 3 / v[:, None, None]
    a = np.eye(3 * n) - (np.repeat(chi * v, 3)[:, None] * t.transpose(0, 2, 1, 3).reshape(3 * n, 3 * n))
    return np.linalg.solve(a, (np.repeat(chi * v, 3) * field.ravel() / MU0)).reshape(n, 3)


# [start: b]
def balance_grams(gap, chi_head, chi_thread, head_down=True):
    """Upward pull on the magnet cube, read as missing grams; gap from the cube centre to the nearest end."""
    side, br = read("ch26", "bench_magnet_cube_side"), read("ch26", "bench_magnet_remanence")
    p, v, is_head = cells()
    z = p[:, 2] if head_down else HEAD_L + THREAD_L - p[:, 2]
    p = np.stack([p[:, 0], p[:, 1], gap + z], axis=1)

    def b(q):
        return cube_field(q, np.zeros((1, 3)), [0.0], side, br)
    chi = np.where(is_head, chi_head, chi_thread)
    along, across = (np.where(is_head, *pair) for pair in
                     zip(demag(HEAD_L, 2 * HEAD_R), demag(THREAD_L, 2 * THREAD_R)))
    field = b(p)
    m = (chi * v)[:, None] / MU0 * np.stack([field[:, 0] / (1 + across * chi),
         field[:, 1] / (1 + across * chi), field[:, 2] / (1 + along * chi)], axis=1)
    step = np.array([0, 0, 1e-5])
    gradient = (b(p + step) - b(p - step)) / 2e-5
    return -(m * gradient).sum() / G * 1e3
# [end: b]


def simple_force(gap, chi_effective, volume):
    """Point piece on the axis of a point magnet: 3 chi V B^2/(mu0 z)."""
    m = read("ch26", "bench_magnet_remanence") * read("ch26", "bench_magnet_cube_side")**3 / MU0
    b = MU0 * m / (2 * math.pi * gap**3)
    return 3 * chi_effective * volume * b * b / (MU0 * gap)


def pull(chi, volume, length, diameter, gap):
    """Rod of one material standing on the magnet axis, summed over its length, in grams."""
    n = 400
    z = gap + (np.arange(n) + 0.5) * length / n
    along = demag(length, diameter)[0]
    m = read("ch26", "bench_magnet_remanence") * read("ch26", "bench_magnet_cube_side")**3 / MU0
    b = MU0 * m / (2 * math.pi * z**3)
    return (3 * chi / (1 + along * chi) * volume / n * b * b / (MU0 * z)).sum() / G * 1e3


# ---- the measured fall of the permeability with field (welded sample, read from the figure of the paper) ----------
FIELD_T = np.array([0, .025, .05, .075, .1, .125, .15, .2, .25, .3, .5, .75, 1.0])
SMALL_SIGNAL = np.array([65, 56, 42, 32, 22, 17, 13, 8, 6, 5, 3, 2, 1.5]) * 1e-3


def whole_field(b):
    """Total magnetization over total field, relative to its value in a very weak field.

    The paper measured with a small alternating field, so its curve is the slope dM/dH;
    the magnetization is the area below it. Beyond 1 T the last slope is kept."""
    f = np.append(FIELD_T, 3.0); s = np.append(SMALL_SIGNAL, SMALL_SIGNAL[-1])
    x = np.linspace(0, b, 4001); y = np.interp(x, f, s)
    return float(np.trapezoid(y, x) / b / s[0])


def figure_lines():
    """Lines of equal field change of ONE screw in the plane across the bore through its middle."""
    import contourpy
    a = np.linspace(-.14, .14, 281)
    zz, yy = np.meshgrid(a, a)
    pts = np.stack([np.full(zz.size, .05), yy.ravel(), zz.ravel()], axis=1)
    v = screw_ppm(pts, *screw_places()[3], .8, .2).reshape(zz.shape)
    lines = contourpy.contour_generator(a * 1e3, a * 1e3, v)
    for name, level in (("p300", 300), ("p100", 100), ("p30", 30), ("p10", 10), ("m100", -100), ("m30", -30), ("m10", -10), ("zero", 0)):
        rows = []
        for line in lines.lines(level):
            if len(line) > 12:
                rows += [tuple(q) for q in line[::2]] + [tuple(line[-1])] + [(math.nan, math.nan)]
        write_csv(f"ch50-map-{name}.csv", ("z", "y"), rows)


CASES = (("annealed, data sheet", 1.004, 1.004), ("all 1.02", 1.02, 1.02), ("all 1.2", 1.2, 1.2),
         ("head 1.8, thread 1.2", 1.8, 1.2), ("all 1.8", 1.8, 1.8))


def main():
    pts = sphere_points()
    out = [f"volume of head {V_HEAD*1e9:.0f} mm3, thread {V_THREAD*1e9:.0f} mm3, together {(V_HEAD+V_THREAD)*1e9:.0f} mm3",
           "four screws, peak to peak in the 20 cm sphere"]
    places = screw_places()
    out.append(f"distance screw head to centre {np.linalg.norm(places[0][0])*1e3:.0f} mm")
    for name, a, b in CASES:
        v = four(pts, a - 1, b - 1)
        one = screw_ppm(pts, *places[0], a - 1, b - 1)
        out.append(f"{name:<24s} one {span(one):8.2f}  four {span(v):8.2f} ppm   ({v.min():.0f} to {v.max():.0f})")
    v = four(pts, .8, .2)
    for n in (1, 2, 3, 4, 6):
        out.append(f"left after ideal removal of all orders up to {n}: {span(after_shim(pts, v, n)):.0f} ppm")
    for name, chi in (("316 screw 1.015", .015), ("titanium", 182e-6), ("brass 1e-3", 1e-3), ("brass 1e-2", 1e-2),
                      ("brass 0.2", .2), ("plastic", 1e-5)):
        out.append(f"{name:<18s} {span(four(pts, chi)):8.3f} ppm")
    out.append(f"field of 50 mT: whole susceptibility {whole_field(.05):.3f} of the weak-field value; 3 T: {whole_field(3):.3f}")
    write_output(__file__, "screws", out)

    out = ["the four steel screws farther from the middle, all distances scaled"]
    for k in (1, 1.5, 2, 2.5, 3, 3.5):
        far = sum(ppm_of(pts, k * s - u * HEAD_L / 2, moment(.8, V_HEAD, HEAD_L, 2 * HEAD_R, u))
                  + ppm_of(pts, k * s + u * THREAD_L / 2, moment(.2, V_THREAD, THREAD_L, 2 * THREAD_R, u)) for s, u in places)
        out.append(f"seat {k*np.linalg.norm(places[0][0])*1e3:4.0f} mm from the middle: {span(far):7.1f} ppm")
    for mu in (1.4, 1.6, 1.8):
        out.append(f"head {mu}, thread 1.2: {span(four(pts, mu - 1, .2)):.0f} ppm; head {mu}, thread 1.05: {span(four(pts, mu - 1, .05)):.0f}")
    write_output(__file__, "farther", out)
    chis = np.logspace(-5, 0, 60)
    write_csv("ch50-ladder.csv", ("chi", "ppm"), [(x, span(four(pts, x))) for x in chis])
    figure_lines()

    # one screw head as a point: line towards and beside, and the sign map for the figure
    m = moment(.8, V_HEAD, HEAD_L, 2 * HEAD_R, (0, 0, 1))
    out = [f"moment of one head lying along B0 {m[2]*1e3:.2f} mA m2"]
    for d in (.03, .04, .06, .08, .12):
        out.append(f"distance {d*1e3:4.0f} mm: along B0 {ppm_of(np.array([[0,0,d]]), np.zeros(3), m)[0]:8.1f}, "
                   f"beside {ppm_of(np.array([[0,d,0]]), np.zeros(3), m)[0]:8.1f} ppm")
    write_output(__file__, "one_head", out)

    out = ["screw above the magnet cube, missing grams"]
    for gap in (.02, .025, .03, .04):
        row = [balance_grams(gap, .8, .2), balance_grams(gap, .8, .2, False), balance_grams(gap, .004, .004),
               balance_grams(gap, .015, .015)]
        out.append(f"gap {gap*1e3:.0f} mm: head down {row[0]:.3f}, thread down {row[1]:.4f}, annealed {row[2]*1e3:.1f} mg, 1.015 {row[3]*1e3:.1f} mg")
    write_output(__file__, "balance", out)


if __name__ == "__main__":
    main()
