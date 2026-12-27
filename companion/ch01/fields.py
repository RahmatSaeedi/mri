"""Chapter 1: the field of one round coil, on its axis and beside it.
Run it to write every number and every plot of the chapter:

    python companion/ch01/fields.py

SI units. z is measured along the axis of the coil from its centre, rho is the distance
from the axis. The current runs so that the field in the centre points to +z.
"""
from __future__ import annotations

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import ROOT, constant, write_output  # noqa: E402

MU0 = constant("vacuum_permeability")
GBAR = constant("proton_gyromagnetic_ratio") / (2 * math.pi)
A = 0.10                       # m, radius of the test coil (A-020)
TURNS, CURRENT = 100, 5.0      # (A-020)
NI = TURNS * CURRENT
Z0, RHO0 = 0.10, 0.03          # m, place of the sample (A-021)
NS, RS = 1000, 0.005           # search coil: turns, radius in m (A-022)
Z_FAR = 1.0                    # m, end of the pull (A-022)
SEARCH = NS * math.pi * RS**2  # turns times area
mT, uT = 1e3, 1e6


# [start: axis]
def field(z):
    """Field on the axis (T); accepted here, derived in Chapter 7."""
    return MU0 * NI / (2 * A) * (1 + (z / A) ** 2) ** -1.5


def slope(z):
    """First derivative (T/m), by the chain rule."""
    return -3 * z / (A**2 + z**2) * field(z)


def curvature(z):
    """Second derivative (T/m^2)."""
    return 3 * (4 * z**2 - A**2) / (A**2 + z**2) ** 2 * field(z)


def beside_axis(rho, z):
    """(B_rho, B_z) near the axis, from the axis alone: no flux is lost
    (divergence zero) and no circulation in air (curl zero)."""
    return -rho / 2 * slope(z), field(z) - rho**2 / 4 * curvature(z)
# [end: axis]


# [start: current]
def biot_savart(rho, z, steps=720):
    """Second route: the field of the current itself, piece by piece around the
    winding. Uses neither the axis formula nor divergence nor curl."""
    b_rho = b_z = 0.0
    dphi = 2 * math.pi / steps
    for k in range(steps):
        p = (k + 0.5) * dphi
        dlx, dly = -A * math.sin(p) * dphi, A * math.cos(p) * dphi
        rx, ry, rz = rho - A * math.cos(p), -A * math.sin(p), z
        r3 = (rx * rx + ry * ry + rz * rz) ** 1.5
        b_rho += dly * rz / r3                     # x component of dl x r
        b_z += (dlx * ry - dly * rx) / r3
    k = MU0 * NI / (4 * math.pi)
    return k * b_rho, k * b_z
# [end: current]


# [start: numeric]
def central(f, x, h):
    """Central difference: error proportional to h^2."""
    return (f(x + h) - f(x - h)) / (2 * h)


def left_sum(f, a, b, n):
    h = (b - a) / n
    return h * sum(f(a + k * h) for k in range(n))


def trapezoid(f, a, b, n):
    h = (b - a) / n
    return h * (f(a) / 2 + sum(f(a + k * h) for k in range(1, n)) + f(b) / 2)


def simpson(f, a, b, n):
    """n must be even: each parabola covers two steps."""
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + 4 * sum(f(a + k * h) for k in range(1, n, 2))
                    + 2 * sum(f(a + k * h) for k in range(2, n, 2)))
# [end: numeric]


def pull_voltage(t, duration):
    """Voltage (V) of the search coil, pulled from Z0 to Z_FAR at constant speed."""
    v = (Z_FAR - Z0) / duration
    return -SEARCH * slope(Z0 + v * t) * v


def wire_field(r, current=CURRENT):
    return MU0 * current / (2 * math.pi * r)


def line_integral(vector, path, n=4000):
    """Sum of F . dl along path(s), s from 0 to 1, midpoint of each short piece."""
    total = 0.0
    p = path(0.0)
    for k in range(n):
        q, m = path((k + 1) / n), path((k + 0.5) / n)
        f = vector(m)
        total += sum(c * (b - a) for c, a, b in zip(f, p, q))
        p = q
    return total


def wire_vector(p):
    x, y = p
    r2 = x * x + y * y
    b = MU0 * CURRENT / (2 * math.pi)
    return -b * y / r2, b * x / r2


def circle(cx, cy, r):
    return lambda s: (cx + r * math.cos(2 * math.pi * s), cy + r * math.sin(2 * math.pi * s))


def flux_through_cylinder(vector_rho_z, rho, z1, z2, n=60):
    """Outward flux (top + bottom, side) of (F_rho, F_z) from a closed cylinder."""
    ends = 0.0
    for k in range(n):
        r = (k + 0.5) * rho / n
        ring = 2 * math.pi * r * rho / n
        ends += ring * (vector_rho_z(r, z2)[1] - vector_rho_z(r, z1)[1])
    side = sum(2 * math.pi * rho * (z2 - z1) / n
               * vector_rho_z(rho, z1 + (k + 0.5) * (z2 - z1) / n)[0] for k in range(n))
    return ends, side


def wire_gradient(x, y, current=CURRENT):
    """Partial derivatives (T/m) of the size of the field of a long straight wire."""
    r2 = x * x + y * y
    b = wire_field(math.sqrt(r2), current)
    return -b * x / r2, -b * y / r2


def tilt(b):
    return math.degrees(math.atan2(b[0], b[1]))


def field_line(rho, z, length, step=0.001):
    """Points of a field line, midpoint steps along the direction of B."""
    pts = [(rho, z)]
    for _ in range(int(length / step)):
        b = biot_savart(rho, z, 120)
        n = math.hypot(*b)
        m = biot_savart(rho + step / 2 * b[0] / n, z + step / 2 * b[1] / n, 120)
        n = math.hypot(*m)
        rho, z = rho + step * m[0] / n, z + step * m[1] / n
        pts.append((rho, z))
    return pts


def save(name, lines):
    write_output(__file__, name, lines)


def write_csv(name, header, rows):
    folder = os.path.join(ROOT, "diagrams", "data")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, name), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows([[f"{v:.6g}" for v in row] for row in rows])


def main() -> None:
    b0, s0, c0 = field(Z0), slope(Z0), curvature(Z0)
    save("a_derivative", [
        f"centre {field(0) * mT:.4f} mT",
        "z (cm)  Bz (mT)",
        *[f"{100 * z:5.2f}   {field(z) * mT:.4f}" for z in
          (0, .05, .08, .09, .095, .099, .0999, .10, .1001, .101, .105, .11, .12, .15, .20)],
        "secant from 10 cm:  h (cm)   difference (mT)   slope (mT/m)",
        *[f"   {100 * h:6.2f}   {(field(Z0 + h) - b0) * mT:10.6f}   {(field(Z0 + h) - b0) / h * mT:9.3f}"
          for h in (.05, .02, .01, .001, .0001)],
        *[f"   {-100 * h:6.2f}   from the left                {(field(Z0 - h) - b0) / -h * mT:9.3f}"
          for h in (.02, .01, .001, .0001)],
        f"derivative {s0 * mT:.4f} mT/m; central difference h = 1 cm {central(field, Z0, .01) * mT:.4f},"
        f" h = 2 cm {central(field, Z0, .02) * mT:.4f}",
        f"1 mm error of position: {abs(s0) * 1e-3 * uT:.2f} uT = {abs(s0) * 1e-3 / b0 * 100:.2f} %",
    ])
    zs = min(range(1, 3000), key=lambda k: slope(k * 1e-4)) * 1e-4
    save("b_rules", [
        f"steepest at z = {100 * zs:.2f} cm: {slope(zs) * mT:.3f} mT/m, field {field(zs) * mT:.4f} mT",
        *[f"z = {100 * z:4.0f} cm  B' = {slope(z) * mT:8.3f} mT/m  B'' = {curvature(z) * mT:9.2f} mT/m^2"
          for z in (0, .05, .10, .15, .20)],
        "sin(x)/x: " + ", ".join(f"{x}: {math.sin(x) / x:.7f}" for x in (.5, .1, .01)),
        f"50 Hz hum: amplitude 1 uT in the search coil: {2 * math.pi * 50 * 1e-6 * SEARCH * 1e6:.2f} uV",
    ])
    save("c_taylor", [
        "z (cm)  true    line    parabola (mT)   errors (uT)",
        *[f"{100 * (Z0 + h):5.1f}  {field(Z0 + h) * mT:.4f}  {(b0 + s0 * h) * mT:.4f}"
          f"  {(b0 + s0 * h + c0 * h * h / 2) * mT:.4f}   {(field(Z0 + h) - b0 - s0 * h) * uT:8.2f}"
          f"  {(field(Z0 + h) - b0 - s0 * h - c0 * h * h / 2) * uT:8.2f}"
          for h in (.005, .01, .02, .04, .08)],
        "series about the centre at z = 12 cm, orders 0, 2, 4, 6 (mT): " + ", ".join(
            f"{field(0) * mT * sum(k * 1.44**n for n, k in enumerate((1, -1.5, 1.875, -2.1875)[:m])):.2f}" for m in (1, 2, 3, 4)),
        f"B'' at 10 cm: {c0 * mT:.3f} mT/m^2",
        "angle (deg)  rad   relative error of sin x = x (%)  of cos x = 1 - x^2/2 (absolute)",
        *[f"{d:3d}  {math.radians(d):.5f}  {(math.radians(d) / math.sin(math.radians(d)) - 1) * 100:.4f}"
          f"   {math.cos(math.radians(d)) - 1 + math.radians(d)**2 / 2:.2e}" for d in (1, 5, 10, 30)],
    ])
    linkage = SEARCH * (b0 - field(Z_FAR))
    rows = []
    for n in (6, 12, 24, 48):
        f = lambda t: pull_voltage(t, 1.0)          # noqa: E731
        rows.append(f"{n:4d}  " + "  ".join(f"{rule(f, 0, 1, n) * uT:8.3f} ({(rule(f, 0, 1, n) / linkage - 1) * 100:+8.3f} %)"
                                              for rule in (left_sum, trapezoid, simpson)))
    save("d_integral", [
        f"turns x area = {SEARCH:.6f} m^2; field at 1 m: {field(Z_FAR) * uT:.3f} uT",
        f"flux linkage lost = {linkage * uT:.3f} uV s",
        f"start voltage: 1 s {pull_voltage(0, 1) * mT:.4f} mV, 0.5 s {pull_voltage(0, .5) * mT:.4f} mV",
        *[f"area for a pull of {T} s (4000 steps): {trapezoid(lambda t: pull_voltage(t, T), 0, T, 4000) * uT:.4f} uV s"
          for T in (.5, 1.0, 2.0)],
        f"field from the area: {linkage / SEARCH * mT:.4f} mT + {field(Z_FAR) * mT:.4f} = {b0 * mT:.4f} mT",
        "steps   left sum             trapezoid            Simpson   (uV s, pull of 1 s)", *rows,
        f"mean over the disc of the search coil: {(b0 - RS**2 / 8 * c0) * mT:.4f} mT"
        f" ({-RS**2 / 8 * c0 / b0 * 100:.3f} %)",
        "1 - exp(-x): " + ", ".join(f"{x}: {1 - math.exp(-x):.3f}" for x in (1, 2, 3, 5)),
    ])
    bx, by = wire_gradient(.03, .04)
    save("e_gradient", [
        f"wire 5 A at (3, 4) cm: B {wire_field(.05) * uT:.3f} uT, gradient ({bx * 1e4:.3f}, {by * 1e4:.3f}) uT/cm,"
        f" size {math.hypot(bx, by) * 1e4:.3f}, B/r {wire_field(.05) / .05 * 1e4:.3f}",
        f"5, 6, 7 cm: {wire_field(.05) * uT:.1f}, {wire_field(.06) * uT:.1f}, {wire_field(.07) * uT:.1f} uT; first cm removes {(wire_field(.05) - wire_field(.06)) * uT:.1f}",
        f"5 mm along x: predicted {bx * .005 * uT:.3f} uT, true {(wire_field(math.hypot(.035, .04)) - wire_field(.05)) * uT:.3f} uT",
        f"G = (10, 20) mT/m: size {math.hypot(10, 20):.2f}, angle {math.degrees(math.atan2(20, 10)):.1f} deg",
        f"probe 1 m/s outward, current falling 1 A/s: {s0 * mT:.3f} + {-b0 / CURRENT * mT:.3f} = {(s0 - b0 / CURRENT) * mT:.3f} mT/s",
        f"1 mm and 0.05 A: {s0 * 1e-3 * uT:.2f} uT and {b0 * .05 / CURRENT * uT:.2f} uT",
        f"45 mT/m over 25 cm: {GBAR * .045 * .25 / 1e3:.1f} kHz",
    ])
    loop = math.pi * .01**2
    r1, r2, height = .01, .05, .10
    save("f_flux", [
        f"loop 1 cm, 50 mT: {.05 * loop * uT:.3f} uWb; at 60 deg {.05 * loop * .5 * uT:.3f}",
        f"wire {CURRENT} A: B(1 cm) = {wire_field(.01) * uT:.1f} uT, B(5 cm) = {wire_field(.05) * uT:.1f} uT,"
        f" B(3 cm) = {wire_field(.03) * uT:.2f} uT",
        f"flux through 4 cm x 10 cm: {MU0 * CURRENT * height / (2 * math.pi) * math.log(r2 / r1) * 1e9:.2f} nWb;"
        f" strips (200): {left_sum(lambda r: wire_field(r + .0001) * height, r1, r2, 200) * 1e9:.2f};"
        f" field in the middle x area {wire_field(.03) * height * .04 * 1e9:.2f}",
    ])
    ends, side = flux_through_cylinder(biot_savart, RHO0, .095, .105)
    save("g_divergence", [
        f"disc 3 cm: area {math.pi * RHO0**2 * 1e4:.3f} cm^2",
        f"B on the axis at 9.5, 10.5 cm: {field(.095) * mT:.4f}, {field(.105) * mT:.4f} mT,"
        f" difference {(field(.095) - field(.105)) * mT:.4f}",
        f"closed cylinder 9.5 to 10.5 cm (from the current): ends {ends * 1e9:.3f} nWb,"
        f" side {side * 1e9:.3f} nWb, sum {(ends + side) * 1e9:.4f}",
        f"side field from the axis alone: {-RHO0 / 2 * s0 * mT:.4f} mT; from the current {biot_savart(RHO0, Z0)[0] * mT:.4f} mT",
    ])
    around = line_integral(wire_vector, circle(0, 0, .03))
    beside = line_integral(wire_vector, circle(.06, 0, .03))
    odd = line_integral(wire_vector, circle(.01, .005, .03))
    axis = trapezoid(field, -.4, .4, 80)
    save("h_circulation", [
        f"mu0 I = {MU0 * CURRENT * uT:.4f} uT m",
        f"circle around the wire {around * uT:.4f}, shifted circle {odd * uT:.4f}, beside it {beside * uT:.5f}",
        f"axis -40..40 cm, step 1 cm: {axis * mT:.4f} mT m; whole axis mu0 N I = {MU0 * NI * mT:.4f};"
        f" fraction {axis / (MU0 * NI):.4f}",
        f"turns from the partial integral {axis / (MU0 * CURRENT):.1f}; closed form fraction {.4 / math.hypot(.4, A):.4f}",
    ])
    near, exact = beside_axis(RHO0, Z0), biot_savart(RHO0, Z0)
    mid, mid_exact = beside_axis(RHO0, 0.0), biot_savart(RHO0, 0.0)
    five, five_exact = beside_axis(RHO0, .05), biot_savart(RHO0, .05)
    lines = ["place               B_rho    B_z     size    angle (deg)   (mT)"]
    for name, b in (("sample, from axis", near), ("sample, current", exact),
                    ("middle, from axis", mid), ("middle, current", mid_exact),
                    ("z=5 cm, from axis", five), ("z=5 cm, current", five_exact)):
        lines.append(f"{name:18s} {b[0] * mT:.4f}  {b[1] * mT:.4f}  {math.hypot(*b) * mT:.4f}  {tilt(b):.2f}")
    for r in (.01, .02, .03, .05):
        a, e = beside_axis(r, Z0), biot_savart(r, Z0)
        lines.append(f"rho = {100 * r:.0f} cm: B_rho {a[0] * mT:.4f} / {e[0] * mT:.4f}, B_z {a[1] * mT:.4f} / {e[1] * mT:.4f},"
                     f" error {math.hypot(a[0] - e[0], a[1] - e[1]) / math.hypot(*e) * 100:.2f} %")
    lines.append(f"axis value: {b0 * mT:.4f}; axis minus size at the sample {(b0 / math.hypot(*exact) - 1) * 100:.2f} %")
    lines.append(f"rho^2/4 B'' = {RHO0**2 / 4 * c0 * mT:.4f} mT")
    lines.append(f"tilt under 5 deg at rho = 3 cm for z up to "
                 f"{max(k for k in range(0, 100) if tilt(biot_savart(RHO0, k * 1e-3)) < 5) / 10:.1f} cm")
    def places(angle, f, top=600):
        """Distances (cm) at which the tilt at rho = 3 cm crosses the angle."""
        t = [f(k * 1e-3) - angle for k in range(top)]
        return ", ".join(f"{(k + t[k] / (t[k] - t[k + 1])) / 10:.1f}" for k in range(1, top - 1) if t[k] * t[k + 1] < 0)

    def quick(z):
        return math.degrees(math.atan(-RHO0 / 2 * slope(z) / field(z)))

    for angle in (5, 10):
        lines.append(f"tilt {angle} deg at z = {places(angle, quick)} cm (ratio to the axis field);"
                     f" {places(angle, lambda z: tilt(biot_savart(RHO0, z, 180)))} cm (current)")
    lines.append(f"true tilt at z = 2.0 cm: {tilt(biot_savart(RHO0, .02)):.2f} deg; largest tilt"
                 f" {max(tilt(biot_savart(RHO0, k * 1e-3, 180)) for k in range(50, 150)):.1f} deg")
    save("i_curl", lines)
    G, rr = .045, .20
    save("j_potential", [
        f"45 mT/m, 20 cm beside the axis: B_rho = {G * rr / 2 * mT:.2f} mT;"
        f" size of the 3 T field grows by {(math.hypot(3, G * rr / 2) - 3) * uT:.2f} uT",
        f"middle plane, 3 cm: +{(mid_exact[1] / field(0) - 1) * 100:.2f} % (current), "
        f"+{(mid[1] / field(0) - 1) * 100:.2f} % (axis)",
    ])
    mean = b0 - RHO0**2 / 8 * c0
    n = 400
    disc = sum(biot_savart((k + .5) * RHO0 / n, Z0, 180)[1] * 2 * math.pi * (k + .5) * RHO0 / n * RHO0 / n
               for k in range(n)) / (math.pi * RHO0**2)
    save("k_coordinates", [
        f"mean over a disc of 3 cm: {mean * mT:.4f} mT; from the current {disc * mT:.4f};"
        f" wrong weight {(b0 - RHO0**2 / 12 * c0) * mT:.4f}",
        f"gauss integral by trapezoid: {trapezoid(lambda x: math.exp(-x * x), -8, 8, 200):.6f}"
        f" sqrt(pi) = {math.sqrt(math.pi):.6f}",
    ])
    gm, sr, flat = .045, 200.0, 1e-3
    area = gm * (flat + gm / sr)
    save("x_examples", [
        f"rise {gm / sr * 1e6:.0f} us, area {area * 1e6:.3f} mT/m ms = uT s/m, k = {GBAR * area:.0f} per m",
        f"wire radius 1 mm, 5 A: surface {wire_field(1e-3) * mT:.4f} mT, J = {CURRENT / math.pi / 1e-6 / 1e6:.4f} A/mm^2,"
        f" half radius {wire_field(1e-3) / 2 * mT:.4f} mT, curl {MU0 * CURRENT / math.pi / 1e-6:.4f} T/m",
        f"0.05 ppm of 7 T: {7 * .05e-6 * uT:.2f} uT; 0.1 ppm of 3 T: {.3:.2f} uT",
        f"flux 2e-12 Wb at 63.87 and 127.7 MHz: {2 * math.pi * 63.87e6 * 2e-12 * mT:.3f}, {2 * math.pi * 127.73e6 * 2e-12 * mT:.3f} mV",
        f"cos error below 1e-3 up to {math.degrees(.024 ** .25):.1f} deg",
        f"moving spin: G = 10 mT/m, x0 = 0, v = 0.5 m/s, t = 10 ms: turns {GBAR * .01 * .5 * .01**2 / 2:.2f}"
        f" (old formula {GBAR * .01 * .5 * .01**2:.2f})",
        f"decay: S(20 ms) = 0.7, S(60 ms) = 0.3: tau = {40 / math.log(7 / 3):.1f} ms",
    ])

    write_csv("ch01-axis.csv", ["z", "b", "db"], [(k / 2, field(k / 200) * mT, slope(k / 200) * mT) for k in range(0, 61)])
    write_csv("ch01-readings.csv", ["z", "b"], [(k, field(k / 100) * mT) for k in range(4, 21, 2)])
    write_csv("ch01-taylor.csv", ["z", "b", "line", "parabola"], [
        (z, field(z / 100) * mT, (b0 + s0 * (z / 100 - Z0)) * mT,
         (b0 + s0 * (z / 100 - Z0) + c0 / 2 * (z / 100 - Z0) ** 2) * mT) for z in [4 + k * .25 for k in range(57)]])
    write_csv("ch01-pull.csv", ["t", "slow", "fast"], [
        (t, pull_voltage(t, 1.0) * mT, pull_voltage(t, .5) * mT if t <= .5 else float("nan"))
        for t in [k / 100 for k in range(101)]])
    for k, r in enumerate((.01, .02, .03, .04, .05)):
        start = r * .62
        write_csv(f"ch01-line-{k + 1}.csv", ["z", "rho"], [(100 * z, 100 * p) for p, z in field_line(start, 0.0, .19)][::5])


if __name__ == "__main__":
    main()
