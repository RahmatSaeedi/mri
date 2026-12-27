"""Chapter 7: fields of currents, induced voltage, reciprocity, waves.
Run it to write every number and every plot of the chapter:

    python companion/ch07/fields.py

SI units everywhere. A loop lies in a plane z = constant; its current is positive
when it runs from +x to +y (counter-clockwise seen from +z), so its field on the
axis points along +z.
"""
from __future__ import annotations

import csv
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import ROOT, constant, publish, write_output  # noqa: E402

MU0, C = constant("vacuum_permeability"), constant("speed_of_light")
EPS0 = 1 / (MU0 * C**2)                             # today's SI: this IS the definition
GBAR = constant("proton_gyromagnetic_ratio") / (2 * math.pi)
F_BENCH, F_CLIN = GBAR * constant("bench_field"), GBAR * constant("clinical_field")
W_BENCH, W_CLIN = 2 * math.pi * F_BENCH, 2 * math.pi * F_CLIN
R_TEST, I_TEST, WIRE = 0.10, 0.010, 0.5e-3          # test pair: m, A, wire radius m (A-140)
R_LOOP = 0.01                                       # receive loop, m (ch 11)
AREA = math.pi * R_LOOP**2


def loop_axis(z, radius, current):
    """Field on the axis of one loop, a distance z from its plane."""
    return MU0 * current * radius**2 / (2 * (radius**2 + z**2) ** 1.5)


def pair_axis(z, radius, current, gap):
    """Two equal loops at z = -gap/2 and +gap/2."""
    return loop_axis(z - gap / 2, radius, current) + loop_axis(z + gap / 2, radius, current)


def solenoid_axis(z, length, radius, turns_current):
    """turns_current = n I in A/m; z measured from the middle."""
    up, down = length / 2 - z, length / 2 + z
    return MU0 * turns_current / 2 * (up / math.hypot(up, radius) + down / math.hypot(down, radius))


# [start: biot]
def wire_field(points, r, current):
    """Biot-Savart: B at r of a closed wire given by its corner points (N, 3)."""
    ends = np.roll(points, -1, axis=0)
    dl = ends - points                          # length vector of each piece
    d = r - (points + ends) / 2                 # from the piece to the field point
    dist3 = np.linalg.norm(d, axis=1) ** 3
    pieces = np.cross(dl, d) / dist3[:, None]
    return MU0 * current / (4 * math.pi) * pieces.sum(axis=0)
# [end: biot]


def circle(radius, z=0.0, n=720):
    p = np.arange(n) * 2 * math.pi / n
    return np.stack([radius * np.cos(p), radius * np.sin(p), np.full(n, z)], axis=1)


def flux_through_disc(wires, radius, z, rings=24, spokes=1):
    """Flux of B_z through a disc of given radius about the axis (Gauss points in
    the ring radius). wires = [(points, current)...], all symmetric about z."""
    x, w = np.polynomial.legendre.leggauss(rings)
    total = 0.0
    for xi, wi in zip(x, w):
        rho = radius * (xi + 1) / 2
        bz = sum(wire_field(p, np.array([rho, 0.0, z]), i)[2] for p, i in wires)
        total += wi * radius / 2 * 2 * math.pi * rho * bz
    return total


def ellipke(m):
    """Complete elliptic integrals K(m), E(m), m = k^2, by the arithmetic-geometric mean."""
    a, b, s, p = 1.0, math.sqrt(1 - m), m / 2, 0.5
    while abs(a - b) > 1e-15:
        a, b, c = (a + b) / 2, math.sqrt(a * b), (a - b) / 2
        p *= 2
        s += p * c * c
    k = math.pi / (2 * a)
    return k, k * (1 - s)


def mutual_coaxial(r1, r2, gap):
    """Maxwell's closed formula for two thin coaxial loops."""
    m = 4 * r1 * r2 / ((r1 + r2) ** 2 + gap**2)
    k, e = ellipke(m)
    q = math.sqrt(m)
    return MU0 * math.sqrt(r1 * r2) * ((2 / q - q) * k - 2 / q * e)


def mutual_neumann(r1, r2, gap, n=4000):
    """Neumann's double integral of dl1.dl2 / distance; by symmetry one angle is enough."""
    p = (np.arange(n) + 0.5) * 2 * math.pi / n
    dist = np.sqrt(r1**2 + r2**2 - 2 * r1 * r2 * np.cos(p) + gap**2)
    return MU0 / (4 * math.pi) * 2 * math.pi * r1 * r2 * np.sum(np.cos(p) / dist) * 2 * math.pi / n


def loop_inductance(radius, wire):
    """Flux inside the inner edge of a thin round wire, current on the surface."""
    return mutual_coaxial(radius, radius - wire, 0.0)


def retarded_factor(distance, f):
    """|B| on the axis of a loop with uniform current, divided by the static value."""
    return math.hypot(1, 2 * math.pi * f / C * distance)


def dipole(m, r):
    d = np.linalg.norm(r)
    u = r / d
    return MU0 / (4 * math.pi) * (3 * np.dot(m, u) * u - m) / d**3


def save_csv(name, header, rows):
    folder = os.path.join(ROOT, "diagrams", "data")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, name), "w", encoding="utf-8", newline="") as fh:
        out = csv.writer(fh, lineterminator="\n")
        out.writerow(header)
        out.writerows([[f"{v:.6g}" for v in row] for row in rows])


def uniformity(field, reach, n=400):
    b0 = field(0.0)
    return max(abs(field(reach * k / n) / b0 - 1) for k in range(n + 1)) * 1e6


def main() -> None:
    e, eps = constant("elementary_charge"), EPS0
    save = lambda name, lines: write_output(__file__, name, lines)  # noqa: E731
    ke = 1 / (4 * math.pi * eps)
    save("a_charge", [
        f"eps0 = {eps:.6e} F/m, 1/(4 pi eps0) = {ke:.5e}",
        f"1 nC: E(10 cm) = {ke * 1e-9 / 0.01:.1f} V/m, E(20 cm) = {ke * 1e-9 / 0.04:.1f} V/m",
        f"potential {ke * 1e-9 / 0.1:.2f} V and {ke * 1e-9 / 0.2:.2f} V,"
        f" difference {ke * 1e-9 * 5:.2f} V",
        f"plates 100 cm^2, 1 mm, 1 nC: E = {1e-9 / eps / 0.01:.0f} V/m, V = {1e-9 / eps / 0.01 * 1e-3:.2f} V,"
        f" C = {eps * 0.01 / 1e-3 * 1e12:.1f} pF",
    ])
    save("c_force", [
        f"0.5 m, 300 A, 3 T: {3 * 300 * 0.5:.0f} N = weight of {450 / 9.81:.1f} kg",
        f"same at 50 mT: {0.05 * 150:.1f} N",
        f"wires 10 mm apart, 300 A each: B = {MU0 * 300 / (2 * math.pi * 0.01) * 1e3:.2f} mT,"
        f" force per metre {MU0 * 300**2 / (2 * math.pi * 0.01):.2f} N",
    ])
    one0, one5 = loop_axis(0, R_TEST, I_TEST), loop_axis(0.05, R_TEST, I_TEST)
    pair0 = pair_axis(0, R_TEST, I_TEST, R_TEST)
    save("d_loop", [
        f"test loop, 10 mA: centre {one0 * 1e9:.2f} nT, at 5 cm {one5 * 1e9:.3f} nT",
        f"100 A, R = 0.5 m: {loop_axis(0, 0.5, 100) * 1e6:.1f} uT; 1.5 T / that = {1.5 / loop_axis(0, 0.5, 100):.0f}",
        "z/R     B/B(centre)    exact/dipole",
        *[f"{q:4.1f}   {(1 + q * q) ** -1.5:10.4f}   {(1 + 1 / q**2) ** -1.5 if q else 0:10.4f}"
          for q in (0, 0.5, 1, 2, 3, 5, 10, 12.2)],
        f"exercise: R = 0.3, 200 A: {loop_axis(0, .3, 200) * 1e6:.1f}, {loop_axis(.3, .3, 200) * 1e6:.1f},"
        f" {loop_axis(.9, .3, 200) * 1e6:.2f} uT; dipole at 0.9 m {MU0 * 200 * .09 / 2 / .729 * 1e6:.2f} uT",
        f"numeric sum of 720 pieces at 5 cm: {wire_field(circle(R_TEST), np.array([0, 0, .05]), I_TEST)[2] * 1e9:.3f} nT",
    ])
    f4 = lambda z: 1 - 144 / 125 * z**4  # noqa: E731
    save("e_pair", [
        f"factor (4/5)^1.5 = {0.8**1.5:.6f}; centre of the test pair {pair0 * 1e9:.2f} nT",
        "gap/R    max deviation within z = 0.1 R, 0.2 R, 0.5 R   (ppm)",
        *[f"{g:5.2f}   " + "  ".join(f"{uniformity(lambda z: pair_axis(z, 1, 1, g), q):12.0f}"  # noqa: B023
                                      for q in (.1, .2, .5)) for g in (0, .7, .9, 1.0, 1.1, 1.3)],
        f"one loop, z = 0.1 R: {uniformity(lambda z: loop_axis(z, 1, 1), .1):.0f} ppm",
        f"fourth order at 0.1 R: {(1 - f4(.1)) * 1e6:.1f} ppm; exact"
        f" {(1 - pair_axis(.1, 1, 1, 1) / pair_axis(0, 1, 1, 1)) * 1e6:.1f}",
        f"off axis, rho = 0.1 R in the mid plane: {_off_axis_ppm():.1f} ppm",
    ])
    sol = lambda z: solenoid_axis(z, 1.2, .45, 1) / MU0  # noqa: E731
    save("f_solenoid", [
        f"3 T with 500 A, endless: n = {3 / MU0 / 500:.0f} turns/m; 1.5 T, 400 A: {1.5 / MU0 / 400:.0f}",
        f"L = 1.2 m, R = 0.45 m, in units of mu0 n I: centre {sol(0):.4f}, 25 cm {sol(.25):.4f}"
        f" ({(1 - sol(.25) / sol(0)) * 100:.2f} % below the centre), mouth {sol(.6):.4f}",
        f"straight wire, 10 A at 5 cm: {MU0 * 10 / (2 * math.pi * .05) * 1e6:.1f} uT",
        f"concomitant: 45 mT/m over 20 cm: {45e-3 * .2 * 1e3:.1f} mT",
    ])
    flux = pair0 * AREA
    volt = W_BENCH * flux
    exact = flux_through_disc([(circle(R_TEST, .05), I_TEST), (circle(R_TEST, -.05), I_TEST)], R_LOOP, 0.0)
    water = W_BENCH * 2 / 3 * MU0 * 1.6413e-4 * AREA
    save("g_faraday", [
        f"f = {F_BENCH:.0f} Hz, omega = {W_BENCH:.5e}, area {AREA:.4e} m^2",
        f"flux {flux:.4e} Wb, numeric over the disc {exact:.4e}; voltage {volt * 1e6:.2f} uV",
        f"numeric voltage {W_BENCH * exact * 1e6:.2f} uV",
        f"water of chapter 11: {water * 1e6:.4f} uV; current for the same: {I_TEST * water / volt * 1e6:.2f} uA",
        f"ratio 10 mA / that = {volt / water:.0f}",
        f"ECG loop: 200 T/m/s x 0.2 m x 0.01 m^2 = {200 * .2 * .01:.2f} V; ramp 45/200 = {45 / 200:.3f} ms",
        f"twisted to 2 cm^2: {200 * .2 * 2e-4 * 1e3:.1f} mV",
    ])
    ind, mut = loop_inductance(R_TEST, WIRE), mutual_coaxial(R_TEST, R_TEST, R_TEST)
    tot = 2 * ind + 2 * mut
    save("h_inductance", [
        f"one test loop {ind * 1e6:.4f} uH (mu0 R (ln(8R/r) - 2) = {MU0 * R_TEST * (math.log(8 * R_TEST / WIRE) - 2) * 1e6:.4f})",
        f"mutual of the two loops {mut * 1e6:.4f} uH; pair in series {tot * 1e6:.4f} uH",
        f"voltage of the pair at 10 mA: {W_BENCH * tot * I_TEST:.4f} V; energy at the peak {tot * I_TEST**2 / 2:.2e} J",
        f"energy density: 3 T {9 / 2 / MU0:.4e}, 50 mT {.0025 / 2 / MU0:.1f} J/m^3; 1.5 T {2.25 / 2 / MU0:.4e}",
        f"gradient coil: L/R = {.6e-3 / .2 * 1e3:.1f} ms; {.6e-3 * 300 / .4e-3:.0f} V + {300 * .2:.0f} V;"
        f" energy {.5 * .6e-3 * 9e4:.0f} J",
        f"exercise: {.8e-3 * 250 / .3e-3:.1f} V + {250 * .25:.1f} V; {250 * (.8e-3 * 250 / .3e-3 + 62.5) / 1e3:.0f} kW;"
        f" half the time {.8e-3 * 250 / .15e-3 + 62.5:.1f} V",
        f"solenoid 10 cm, 100 turns, R = 1 cm: ideal {MU0 * 1e4 * math.pi * 1e-4 / .1 * 1e6:.2f} uH",
    ])
    m21 = exact / I_TEST
    back = 2 * flux_through_disc([(circle(R_LOOP), I_TEST)], R_TEST, .05, 60) / I_TEST
    m_exact = 2 * mutual_coaxial(R_TEST, R_LOOP, .05)
    unit = loop_axis(0, R_LOOP, 1)
    save("i_reciprocity", [
        f"M from the pair to the loop {m21:.5e} H; from the loop to the pair {back:.5e} H; closed {m_exact:.5e} H",
        f"pair field per ampere {pair0 / I_TEST * 1e6:.4f} uT/A times area = {pair0 / I_TEST * AREA:.5e}",
        f"receive loop: {unit * 1e6:.2f} uT/A at its centre",
        f"flux of the ball: {unit * 1.6413e-4 * 4 / 3 * math.pi * R_LOOP**3:.4e} Wb;"
        f" (2/3) mu0 M pi R^2 = {2 / 3 * MU0 * 1.6413e-4 * AREA:.4e}",
        f"mean of Bz over the ball / centre: {_ball_mean():.4f}",
        "surface loop, relative sensitivity (1 + z^2/R^2)^-1.5",
        *[f"z = {z:4.1f} cm: R = 5 cm {loop_axis(z / 100, .05, 1) * 1e6:7.3f} uT/A,"
          f" R = 10 cm {loop_axis(z / 100, .1, 1) * 1e6:7.3f} uT/A" for z in (0, 2, 5, 7.7, 10, 15)],
    ])
    save("j_displacement", [
        f"5 pF, 2 kV at 3 T: {5e-12 * W_CLIN * 2000:.2f} A; 3.3 pF, 1.5 kV at 7 T:"
        f" {3.3e-12 * 2 * math.pi * 7 * GBAR * 1500:.2f} A, reactive power"
        f" {3.3e-12 * 2 * math.pi * 7 * GBAR * 1500**2 / 2 / 1e3:.2f} kvar",
        f"plates 100 cm^2, 1 mm, 10 V at 2.129 MHz: {eps * .01 / 1e-3 * W_BENCH * 10 * 1e3:.2f} mA",
        f"mu0 eps0 = {MU0 * eps:.4e} s^2/m^2",
    ])
    rows = []
    for name, f in (("3 kHz", 3e3), ("2.129 MHz", F_BENCH), ("127.7 MHz", F_CLIN), ("298 MHz", 7 * GBAR)):
        lam = C / f
        rows.append(f"{name:>10s}: lambda = {lam:.4g} m; lambda/20 = {lam / 20:.3g} m; test pair:"
                    f" factor {retarded_factor(math.hypot(.1, .05), f):.6f}")
    save("k_wave", [
        *rows,
        f"delay over 11.2 cm: {math.hypot(.1, .05) / C * 1e9:.3f} ns ="
        f" {360 * F_BENCH * math.hypot(.1, .05) / C:.3f} deg at 2.129 MHz, {360 * F_CLIN * math.hypot(.1, .05) / C:.1f} deg at 127.7",
        f"E of a wave with B = 1 uT: {C * 1e-6:.1f} V/m; mu0 c = {MU0 * C:.3f} ohm",
        f"64 mT: f = {GBAR * .064 / 1e6:.3f} MHz, lambda = {C / GBAR / .064:.1f} m, 30 cm / lambda = {.3 * GBAR * .064 / C:.5f}",
        f"0.6 m at 3 T: {.6 * F_CLIN / C:.3f} of lambda",
        f"Weber 310740000 / c = {310740000 / C:.4f}; Fizeau {314858000 / C:.4f}; Foucault {298e6 / C:.4f}",
    ])
    e_t = W_CLIN * 1e-6 * .1 / 2
    save("n_power", [
        f"cylinder r = 10 cm, 1 uT at 127.7 MHz: E = {e_t:.2f} V/m",
        f"muscle 0.719 S/m, 1090 kg/m^3: {.719 * e_t**2 / 2:.1f} W/m^3, SAR {.719 * e_t**2 / 2 / 1090:.3f} W/kg at the edge,"
        f" {.719 * e_t**2 / 4 / 1090:.3f} mean",
        f"at 50 mT: E = {W_BENCH * 1e-6 * .05:.3f} V/m, SAR ratio {(F_CLIN / F_BENCH)**2:.0f}",
        f"old example 80 V/m, 0.5 S/m: {.25 * 6400:.0f} W/m^3",
        f"plane wave 1 W/m^2: E = {math.sqrt(2 * MU0 * C):.2f} V/m",
    ])
    ni = .05 / MU0 / (.3 / math.hypot(.3, .15))
    j = ni * .6 / (.6 * .03 * .6)
    vol = 2 * math.pi * .165 * .6 * .03 * .6
    save("x_examples", [
        f"50 mT coil, 60 cm long, R = 15 cm: n I = {ni:.0f} A/m, N I = {ni * .6:.0f} A",
        f"copper 3 cm thick, filled 0.6: J = {j / 1e6:.3f} A/mm^2, copper {vol * 1e3:.2f} L = {vol * 8960:.0f} kg,"
        f" loss {j * j * 1.7241e-8 * vol:.0f} W",
        f"centre factor {.3 / math.hypot(.3, .15):.4f}; with the mean radius 16.5 cm {.3 / math.hypot(.3, .165):.4f}",
    ])

    zz = [k / 100 for k in range(0, 401, 4)]
    save_csv("ch07-loop.csv", ["z", "exact", "dipole"],
             [[z, (1 + z * z) ** -1.5, min(z**-3, 9) if z else 9] for z in zz])
    save_csv("ch07-pair.csv", ["z", "left", "right", "near", "best", "far"],
             [[z, loop_axis(z + .5, 1, 1) / MU0, loop_axis(z - .5, 1, 1) / MU0,
               *(pair_axis(z, 1, 1, g) / MU0 for g in (.6, 1, 1.5))] for z in np.linspace(-1.5, 1.5, 121)])
    save_csv("ch07-solenoid.csv", ["z", "short", "mid", "long"],
             [[z, *(solenoid_axis(z * L, L, .45, 1) / MU0 for L in (.6, 1.2, 4.5))] for z in np.linspace(-1, 1, 121)])
    publish("ch07", {
        "helmholtz_factor": _rec(0.8**1.5, "", "B at the centre of a Helmholtz pair = factor mu0 N I / R"),
        "test_pair_voltage": _rec(round(volt, 9), "V", "amplitude in the 1 cm receive loop; pair R = 10 cm, 10 mA, 50 mT frequency"),
        "test_pair_current_for_water": _rec(round(I_TEST * water / volt, 8), "A", "current that imitates the water signal of ch 11"),
        "receive_loop_field_per_ampere": _rec(round(unit, 10), "T/A", "centre of one turn, radius 1 cm"),
    })


def _rec(value, unit, note):
    return {"value": value, "unit": unit, "note": note, "tag": "computed",
            "source": "companion/ch07/fields.py", "retrieved": "2026-12-24"}


def _off_axis_ppm():
    wires = [circle(1, .5, 2880), circle(1, -.5, 2880)]
    at = lambda x: sum(wire_field(w, np.array([x, 0, 0]), 1)[2] for w in wires)  # noqa: E731
    return (at(.1) / at(0) - 1) * 1e6


def _ball_mean(n=14):
    """Mean of Bz over the ball that just touches the loop, divided by the centre value.
    Shells of radius r < R: the mean over each shell equals the centre value."""
    x, w = np.polynomial.legendre.leggauss(n)
    wire = circle(1.0)
    total = 0.0
    for xi, wi in zip(x, w):
        r = .95 * (xi + 1) / 2
        shell = sum(wu * wire_field(wire, r * np.array([math.sqrt(1 - u * u), 0, u]), 1)[2]
                    for u, wu in zip(*np.polynomial.legendre.leggauss(40))) / 2
        total += wi * .95 / 2 * 3 * r * r / .95**3 * shell
    return total / wire_field(wire, np.zeros(3), 1)[2]


if __name__ == "__main__":
    main()
