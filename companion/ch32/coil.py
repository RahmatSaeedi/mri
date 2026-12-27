"""Chapter 32: one receive loop beside a conducting load. Loop and load in; L, R, Q, capacitors, B1 and SNR out.

    python companion/ch32/coil.py                     # every number and every plot of the chapter
    python companion/ch32/coil.py --radius 0.05 --wire 0.003 --freq 127.7e6 --sigma 0.7 --eps 78 --gap 0.01 --distance 0.05

SI units. Phasors: the real quantity is Re{X exp(+i w t)}, X is a peak value.
`gap` is the height of the loop above the flat load, `distance` is measured from the PLANE OF THE LOOP.
"""
from __future__ import annotations

import argparse
import math
import os
import sys

import numpy as np
from scipy.optimize import brentq, minimize_scalar
from scipy.special import ellipe, ellipk, j0, j1

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import constant, publish, read, write_csv, write_output  # noqa: E402

PI = math.pi
MU0, C0, KB = constant("vacuum_permeability"), constant("speed_of_light"), constant("boltzmann")
EPS0 = 1 / (MU0 * C0**2)
F_BENCH, F_CLIN = read("ch11", "larmor_frequency_bench"), read("ch11", "larmor_frequency_clinical")
M_BENCH = read("ch11", "magnetization_water_bench_room")
COPPER = 58.0e6              # S/m, NBS Handbook 100
A, THIN, THICK = 0.05, 0.5e-3, 3e-3          # loop radius, two wire radii (A-640)
GAP, DIST = 0.01, 0.05                       # loop to load; loop plane to the point (A-641)
SIGMA, EPS_R = 0.7, 78.0                     # salt water in the tank (A-642)
Q_CAP = 1000.0                               # quality factor of the capacitors (A-643)
T_ROOM = 293.0
VOXEL = 64e-9                                # 4 mm cube


# ---------------------------------------------------------------- the loop alone
# [start: loop]
def inductance(a, rw):
    """Round loop, current on the surface of the wire."""
    return MU0 * a * (math.log(8 * a / rw) - 2)


def wire_resistance(a, rw, f, sigma=COPPER):
    """Skin effect, wire much thicker than the skin depth."""
    delta = math.sqrt(1 / (PI * f * MU0 * sigma))
    dc = 2 * PI * a / (sigma * PI * rw**2)
    return dc * (rw / (2 * delta) + 0.25)


def coil_resistance(a, rw, f):
    """Wire + capacitors + radiation into free space."""
    x = 2 * PI * f * inductance(a, rw)
    return wire_resistance(a, rw, f) + x / Q_CAP + 20 * PI**2 * (2 * PI * f * a / C0) ** 4
# [end: loop]


def field_axis(a, z):
    return MU0 * a * a / 2 / (a * a + z * z) ** 1.5


def field_static(a, rho, z):
    """(B_radial, B_axial) per ampere of a round loop, elliptic integrals."""
    rho = np.maximum(np.abs(np.asarray(rho, float)), 1e-9)
    s, d = (a + rho) ** 2 + z**2, (a - rho) ** 2 + z**2
    m = 4 * a * rho / s
    k, e = ellipk(m), ellipe(m)
    c = MU0 / (2 * PI * np.sqrt(s))
    return c * z / rho * (-k + (a * a + rho**2 + z**2) / d * e), c * (k + (a * a - rho**2 - z**2) / d * e)


# ---------------------------------------------------------------- the load
def load_static(a, gap, f, sigma):
    """Resistance added by a conducting half-space; the load does not change the field of the loop."""
    if gap == 0:
        return sigma * (MU0 * 2 * PI * f) ** 2 * a**3 / 3
    x, w = _grid(200 * max(1, a / gap) ** 0.0 + 20 * a / gap)
    return PI / 4 * sigma * (2 * PI * f * MU0) ** 2 * a**3 * float(np.sum(w * (j1(x) / x) ** 2 * np.exp(-2 * x * gap / a)))


def _grid(top, n=24):
    """Gauss points on panels of length 2 from 0 to top."""
    x, w = np.polynomial.legendre.leggauss(n)
    edges = np.arange(0, top + 2, 2.0)
    mid, half = (edges[1:] + edges[:-1]) / 2, 1.0
    return (mid[:, None] + half * x).ravel(), np.tile(w, len(mid))


def _waves(f, sigma, eps_r, reach):
    """Radial wave numbers k, weights of (k / g0) dk, g0 in air and g1 in the load. reach: shortest length (m)."""
    k0, x, w = 2 * PI * f / C0, *np.polynomial.legendre.leggauss(60)
    th, wt = PI / 4 * (x + 1), PI / 4 * w
    k_a, g_a, w_a = k0 * np.sin(th), 1j * k0 * np.cos(th), wt * k0 * np.sin(th) * -1j
    top = math.acosh(1 + 45 / reach / k0)
    n = 160
    edges = np.linspace(0, top, n + 1)
    u = ((edges[1:] + edges[:-1]) / 2)[:, None] + (top / n / 2) * x
    u, wu = u.ravel(), np.tile(w * top / n / 2, n)
    k_b, g_b, w_b = k0 * np.cosh(u), k0 * np.sinh(u), wu * k0 * np.cosh(u)
    k, g0, wk = np.r_[k_a, k_b], np.r_[g_a, g_b + 0j], np.r_[w_a, w_b + 0j]
    ww = 2 * PI * f
    g1 = np.sqrt(k**2 + 1j * ww * MU0 * (sigma + 1j * ww * EPS0 * eps_r))
    return k, wk, g0, g1


def load_wave(a, gap, f, sigma, eps_r):
    """Impedance added by the half-space, Maxwell's equations complete (same current all around the loop)."""
    k, wk, g0, g1 = _waves(f, sigma, eps_r, gap)
    return complex(1j * 2 * PI * f * MU0 * PI * a * a * np.sum(wk * (g0 - g1) / (g0 + g1) * j1(k * a) ** 2 * np.exp(-2 * g0 * gap)))


def field_wave(a, gap, f, sigma, eps_r, rho, depth):
    """Complex (B_radial, B_axial) per ampere in the load, `depth` below its surface."""
    k, wk, g0, g1 = _waves(f, sigma, eps_r, gap + depth)
    c = MU0 * a / 2 * wk * 2 * g0 / (g0 + g1) * j1(k * a) * np.exp(-g0 * gap - g1 * depth)
    rho = np.atleast_1d(np.asarray(rho, float))
    return (np.array([np.sum(c * g1 * j1(k * r)) for r in rho]), np.array([np.sum(c * k * j0(k * r)) for r in rho]))


def rotating(bx, by):
    """Sizes of the two rotating parts of a transverse field with phasors bx, by (B0 along +z, gamma > 0).
    plus: turns with the spins, exp(-i w t); minus: turns against them."""
    return np.abs(bx - 1j * by) / 2, np.abs(bx + 1j * by) / 2


# ---------------------------------------------------------------- circuit
# [start: match]
def match(r, x_l, z0=50.0):
    """Series capacitor C_t and capacitor C_m across the port: the two reactances, in ohm."""
    rest = math.sqrt(r * (z0 - r))        # reactance left over in the series branch
    return x_l - rest, z0 * r / rest      # |X| of C_t and of C_m
# [end: match]


def reflection(r, x_l, xt, xm, z0=50.0, detune=1.0):
    """|S11| of that circuit; detune = f / f0."""
    branch = r + 1j * (x_l * detune - xt / detune)
    z = 1 / (1 / branch + 1j * detune / xm)
    return abs((z - z0) / (z + z0))


def thermal(r_t):
    """r.m.s. noise voltage per square root of hertz; r_t = sum of resistance times temperature."""
    return math.sqrt(4 * KB * r_t)


def state(a, rw, f, sigma=SIGMA, eps_r=EPS_R, gap=GAP, dist=DIST, wave=True):
    """Everything about one loop at one frequency. SNR: voxel of water, 1 s of recording, 90 degree pulse."""
    w = 2 * PI * f
    x, rc = w * inductance(a, rw), coil_resistance(a, rw, f)
    rb = load_wave(a, gap, f, sigma, eps_r).real if wave else load_static(a, gap, f, sigma)
    beta = abs(field_wave(a, gap, f, sigma, eps_r, 0.0, dist - gap)[1][0]) if wave else field_axis(a, dist)
    r = rc + rb
    emf = w * beta * M_BENCH * (f / F_BENCH) * VOXEL
    return dict(L=x / w, X=x, Rc=rc, Rb=rb, R=r, Qu=x / rc, Ql=x / r, C=1 / (w * x), beta=beta, emf=emf,
                noise=thermal(T_ROOM * r), snr=emf / thermal(T_ROOM * r), b1w=beta / 2 * math.sqrt(2 / r))


def best_radius(f, rw, wave=True, dist=DIST, gap=GAP):
    hit = minimize_scalar(lambda a: -state(a, rw, f, wave=wave, dist=dist, gap=gap)["snr"], bounds=(max(.004, 1.5 * rw), .15), method="bounded")
    return hit.x, -hit.fun


# ---------------------------------------------------------------- two loops
def mutual_coplanar(a, d, n=400):
    """Two equal loops in one plane, centres d apart: Neumann's double sum."""
    t = (np.arange(n) + .5) * 2 * PI / n
    p, q = np.meshgrid(t, t)
    r = np.hypot(a * np.cos(p) - a * np.cos(q) - d, a * np.sin(p) - a * np.sin(q))
    return float(np.sum(np.cos(p - q) / r) * a * a * (2 * PI / n) ** 2 * MU0 / (4 * PI))


def _rec(value, unit, note):
    return {"value": value, "unit": unit, "note": note, "tag": "computed", "source": "companion/ch32/coil.py", "retrieved": "2026-12-24"}


def show(s, name=""):
    return [f"{name}L {s['L'] * 1e9:.1f} nH, wL {s['X']:.3f} ohm, C {s['C'] * 1e12:.4g} pF",
            f"  R coil {s['Rc'] * 1e3:.2f} mohm, R load {s['Rb'] * 1e3:.3f} mohm, sum {s['R'] * 1e3:.2f}; share of load {s['Rb'] / s['R']:.3f}",
            f"  Q empty {s['Qu']:.1f}, Q loaded {s['Ql']:.2f}; B per ampere {s['beta'] * 1e6:.3f} uT; B1+ {s['b1w'] * 1e6:.3f} uT per sqrt(W)",
            f"  emf {s['emf']:.3e} V, noise {s['noise']:.3e} V/sqrt(Hz), SNR (4 mm, 1 s) {s['snr']:.3g}"]


def main():
    save = lambda name, lines: write_output(__file__, name, lines)  # noqa: E731
    machines = {"bench": F_BENCH, "clinical": F_CLIN}
    lines, st = [], {}
    for m, f in machines.items():
        for n, rw in (("thin", THIN), ("thick", THICK)):
            st[m, n] = s = state(A, rw, f)
            lines += show(s, f"{m} {n}: ")
            w = 2 * PI * f
            lines.append(f"  wire {wire_resistance(A, rw, f) * 1e3:.2f}, capacitors {s['X'] / Q_CAP * 1e3:.2f}, radiation {20 * PI**2 * (w * A / C0)**4 * 1e3:.3f} mohm;"
                         f" static load {load_static(A, GAP, f, SIGMA) * 1e3:.3f}, touching {load_static(A, 0, f, SIGMA) * 1e3:.3f}; ring-down 2L/R {2e6 * s['L'] / s['R']:.3f} us")
        lines.append(f"== {m}: SNR thick / thin = {st[m, 'thick']['snr'] / st[m, 'thin']['snr']:.3f}; sqrt Q empty {math.sqrt(st[m, 'thick']['Qu'] / st[m, 'thin']['Qu']):.3f}")
    save("a_two_loops", lines)

    lines = []
    for f in (F_BENCH, F_CLIN):
        for d in (0.0, .005, .01, .02, .05):
            z = load_wave(A, d or 1e-3, f, SIGMA, EPS_R)
            lines.append(f"{f / 1e6:.2f} MHz gap {d * 1e3:.0f} mm: static {load_static(A, d, f, SIGMA) * 1e3:.4g} mohm, wave {z.real * 1e3:.4g}, change of L {z.imag / (2 * PI * f) * 1e9:.2f} nH")
    for tesla, measured in ((1.0, 3.0), (1.5, 1.9), (3.0, 0.8)):
        # Kumar 2009: loops of 3 cm diameter, loss of SNR by the coil in dB
        for gap in (.002, .005):
            a, rw, f = .015, 1.6e-3, F_CLIN * tesla / 3
            rc, rb = coil_resistance(a, rw, f), load_wave(a, gap, f, SIGMA, EPS_R).real
            real = rb * (10 ** (measured / 10) - 1)
            lines.append(f"3 cm loop, {tesla} T, gap {gap * 1e3:.0f} mm: Rc {rc:.3f}, Rb {rb:.3f}, loss {10 * math.log10(1 + rc / rb):.2f} dB (reported {measured}); resistance of the real coil / model {real / rc:.2f}")
    save("b_load", lines)

    lines = []
    for (m, n), s in st.items():
        w = 2 * PI * machines[m]
        xt, xm = match(s["R"], s["X"])
        lines.append(f"{m} {n}: rest {s['X'] - xt:.3f} ohm; C_t {1e12 / (w * xt):.4g} pF, C_m {1e12 / (w * xm):.4g} pF; |S11| {reflection(s['R'], s['X'], xt, xm):.1e};"
                     f" the same capacitors, no load: {reflection(s['Rc'], s['X'], xt, xm):.3f}")
    for turns in (10,):
        s = st["bench", "thick"]
        lines.append(f"{turns} turns, same copper surface: R {s['R'] * turns**2:.2f} ohm, X {s['X'] * turns**2:.0f} ohm; C_t {1e12 / (2 * PI * F_BENCH * match(s['R'] * turns**2, s['X'] * turns**2)[0]):.1f} pF,"
                     f" C_m {1e12 / (2 * PI * F_BENCH * match(s['R'] * turns**2, s['X'] * turns**2)[1]):.0f} pF")
    k0 = 2 * PI * F_CLIN / C0
    lines.append("current at the gap / middle of the conductor: " + ", ".join(f"n = {n}: {math.cos(k0 * PI * A / n):.4f}" for n in (1, 2, 4)) + f"; bench n = 1: {math.cos(2 * PI * F_BENCH / C0 * PI * A):.6f}")
    for m in machines:
        s = st[m, "thick"]
        i = math.sqrt(2 / s["R"])
        lines.append(f"{m} thick, 1 W: {i:.2f} A, {i * s['X']:.1f} V over one capacitor, {i * s['X'] / 4:.1f} V over each of four; C of each of four {4 * s['C'] * 1e12:.4g} pF")
    save("c_circuit", lines)

    lines, y = [], np.array([-.03, 0, .03])
    for m, f in machines.items():
        br, bz = field_wave(A, GAP, f, SIGMA, EPS_R, np.abs(y), DIST - GAP)
        by = br * np.sign(y)
        plus, minus = rotating(bz, by)
        lines.append(f"{m}: y = -3, 0, 3 cm; B1+ per A " + ", ".join(f"{v * 1e6:.3f}" for v in plus) + "; B1- " + ", ".join(f"{v * 1e6:.3f}" for v in minus)
                     + f"; phase of lateral against axial at 3 cm {math.degrees(np.angle(br[2] / bz[2])):.1f} deg")
        lines.append(f"   static at the point: {field_axis(A, DIST) * 1e6:.3f}, wave {abs(bz[1]) * 1e6:.3f} uT/A")
    br, bz = field_wave(A, GAP, F_CLIN, SIGMA, EPS_R, [.03], DIST - GAP)
    lines.append(f"   3 T, 3 cm: axial {abs(bz[0]) * 1e6:.3f}, lateral {abs(br[0]) * 1e6:.3f} uT/A")
    save("d_rotating", lines)

    lines = []
    ref = {}
    for m, f in machines.items():
        for n, rw in (("thin", THIN), ("thick", THICK)):
            r, v = best_radius(f, rw)
            ref[m, n] = r, v
            lines.append(f"{m} {n}: best radius {r * 100:.2f} cm, SNR {v:.4g} = {v / st[m, n]['snr']:.3f} of the 5 cm loop, {v / st[m, 'thin']['snr']:.3f} of the thin 5 cm loop; share of load {state(r, rw, f)['Rb'] / state(r, rw, f)['R']:.3f}")
        for a in (.02, .025, .03, .035, .04, .06):
            s = state(a, THICK, f)
            lines.append(f"   thick a = {a * 100:.1f} cm: SNR / thin 5 cm {s['snr'] / st[m, 'thin']['snr']:.3f}, Rc {s['Rc'] * 1e3:.4g} mohm, Rb {s['Rb'] * 1e3:.4g}, Qu {s['Qu']:.0f}, Ql {s['Ql']:.1f}, beta {s['beta'] * 1e6:.2f}")
        for g in (.003, .005):
            lines.append(f"   gap {g * 1e3:.0f} mm, thin wire, a 3 cm, point 4 cm below the surface: {state(.03, THIN, f, gap=g, dist=.04 + g)['snr'] / st[m, 'thin']['snr']:.3f}")
    save("e_radius", lines)

    def border(rw, a=A):
        return brentq(lambda f: load_wave(a, GAP, f, SIGMA, EPS_R).real - coil_resistance(a, rw, f), 1e5, 6e7)
    lines = [f"load = coil: thin {border(THIN) / 1e6:.2f} MHz, thick {border(THICK) / 1e6:.2f} MHz; thick, a = 2.5 cm {border(THICK, .025) / 1e6:.2f}; thin a = 2.5 cm {border(THIN, .025) / 1e6:.2f}"]
    def slope(rw, f, a=A):
        g = 1.02
        return math.log(state(a, rw, f * g)["snr"] / state(a, rw, f / g)["snr"]) / 2 / math.log(g)
    for f in (F_BENCH / 10, F_BENCH, 10 * 1e6, 23.4e6, 63.87e6, F_CLIN):
        lines.append(f"{f / 1e6:7.2f} MHz: exponent thin {slope(THIN, f):.2f}, thick {slope(THICK, f):.2f}")
    r = {n: st["clinical", n]["snr"] / st["bench", n]["snr"] for n in ("thin", "thick")}
    lines.append(f"SNR 3 T / 50 mT: thin {r['thin']:.0f}, thick {r['thick']:.0f}; exponents {math.log(r['thin']) / math.log(60):.2f}, {math.log(r['thick']) / math.log(60):.2f}; 60^1 = 60, 60^(7/4) = {60**1.75:.0f}")
    for mt in (.0065, .05):
        f = F_BENCH * mt / .05
        lines.append(f"{mt * 1e3:.1f} mT, thin: share of load {state(A, THIN, f)['Rb'] / state(A, THIN, f)['R']:.4f}")
    save("f_frequency", lines)

    lines = []
    for d in (.10, .11, .12):
        mm = mutual_coplanar(A, d) if d > .1 else mutual_coplanar(A, .1006)
        lines.append(f"coplanar, centres {d * 100:.0f} cm: M {mm * 1e9:.3f} nH")
    s = st["clinical", "thick"]
    k = abs(mutual_coplanar(A, .11)) / s["L"]
    lines.append(f"k {k:.4f}; empty: k Q {k * s['Qu']:.1f}, split {F_CLIN * k / 1e6:.2f} MHz ({F_CLIN / math.sqrt(1 + k) / 1e6:.2f} and {F_CLIN / math.sqrt(1 - k) / 1e6:.2f}); width empty {F_CLIN / s['Qu'] / 1e3:.0f} kHz; loaded k Q {k * s['Ql']:.2f}, width {F_CLIN / s['Ql'] / 1e6:.1f} MHz")
    sb, s0 = st["bench", "thick"], st["clinical", "thick"]
    lines.append(f"bench thick: k Q loaded {k * sb['Ql']:.2f}, split {F_BENCH * k / 1e3:.1f} kHz, width {F_BENCH / sb['Ql'] / 1e3:.1f} kHz")
    save("g_pair", lines)

    # examples and exercises
    lines = []
    s = state(.04, 1e-3, F_CLIN)
    lines += show(s, "example: a 4 cm, wire 2 mm, 3 T: ")
    f15 = F_CLIN / 2
    lines += show(state(A, THICK, f15), "1.5 T thick: ")
    lines += show(state(.03, 1e-3, F_BENCH), "exercise bench a 3 cm, wire 2 mm: ")
    r, x = 9.0, 180.0
    xt, xm = match(r, x)
    lines.append(f"match R 9, X 180 at 127.7: rest {x - xt:.2f}, C_t {1e12 / (2 * PI * F_CLIN * xt):.2f}, C_m {1e12 / (2 * PI * F_CLIN * xm):.1f} pF")
    r, x = 4.0, 120.0
    xt, xm = match(r, x)
    lines.append(f"match R 4, X 120 at 63.87: rest {x - xt:.2f}, C_t {1e12 / (2 * PI * f15 * xt):.2f}, C_m {1e12 / (2 * PI * f15 * xm):.1f} pF")
    save("x_examples", lines)

    save("h_limits", limits(st))

    # curves
    curves(st)
    for m, f in machines.items():
        rows = [(100 * a, *[state(a, rw, f)["snr"] / st[m, "thin"]["snr"] for rw in (THIN, THICK)]) for a in np.linspace(.012, .12, 55)]
        write_csv(f"ch32-radius-{m}.csv", ("a", "thin", "thick"), rows)
        fr = np.linspace(.94, 1.06, 241) if m == "bench" else np.linspace(.8, 1.2, 241)
        rows = []
        for q in fr:
            rows.append((q * f / 1e6, *[1 / math.hypot(1, qq * (q - 1 / q)) for qq in (st[m, "thin"]["Qu"], st[m, "thick"]["Qu"], st[m, "thin"]["Ql"], st[m, "thick"]["Ql"])]))
        write_csv(f"ch32-width-{m}.csv", ("f", "thinU", "thickU", "thinL", "thickL"), rows)
    fs = np.geomspace(5e5, 2e8, 61)
    write_csv("ch32-resistance.csv", ("f", "thin", "thick", "load"),
              [(f / 1e6, coil_resistance(A, THIN, f), coil_resistance(A, THICK, f), load_wave(A, GAP, f, SIGMA, EPS_R).real) for f in fs])
    write_csv("ch32-snr.csv", ("f", "thin", "thick"), [(f / 1e6, state(A, THIN, f)["snr"], state(A, THICK, f)["snr"]) for f in fs])
    xs = np.linspace(-8, 8, 321)
    write_csv("ch32-pair.csv", ("x", "one", "empty", "loaded"), [(v, *_pair(v, k, s0)) for v in xs])
    contours(machines)

    publish("ch32", {
        "loop_resistance_thick_bench": _rec(round(sb["Rc"], 6), "ohm", "loop radius 5 cm, tube 6 mm, with capacitors of Q 1000, 2.129 MHz, nothing near"),
        "loop_resistance_thick_clinical": _rec(round(s0["Rc"], 4), "ohm", "the same at 127.7 MHz, with radiation"),
        "load_resistance_bench": _rec(round(sb["Rb"], 6), "ohm", "salt water 0.7 S/m, 1 cm from a loop of radius 5 cm, 2.129 MHz"),
        "load_resistance_clinical": _rec(round(s0["Rb"], 3), "ohm", "the same at 127.7 MHz, full wave"),
        "snr_gain_thick_bench": _rec(round(st["bench", "thick"]["snr"] / st["bench", "thin"]["snr"], 3), "", "tube 6 mm against wire 1 mm, radius 5 cm, point 5 cm from the loop plane"),
        "snr_gain_thick_clinical": _rec(round(st["clinical", "thick"]["snr"] / st["clinical", "thin"]["snr"], 3), "", "the same at 127.7 MHz"),
        "best_radius_bench": _rec(round(ref["bench", "thick"][0], 4), "m", "point 5 cm from the loop plane, tube 6 mm, load 1 cm away"),
        "best_radius_clinical": _rec(round(ref["clinical", "thick"][0], 4), "m", "the same at 127.7 MHz"),
        "loop_field_per_root_watt_clinical": _rec(round(s0["b1w"], 9), "T/W^0.5", "rotating part, thick loop, radius 5 cm, 5 cm from its plane, loaded"),
    })


def flip_image(plus, minus, centre=1, degrees=90.0):
    """Flip angles and signal (sine times receive field) when the pulse gives `degrees` at the point `centre`."""
    angle = np.radians(degrees) * plus / plus[centre]
    return np.degrees(angle), np.sin(angle) * minus


def limits(st):
    """How far the statements of the chapter hold: gap, capacitors, small loops, turns, salt, a third machine."""
    lines, radii = ["SNR against a loop of 5 cm, point 5 cm from the plane, 127.7 MHz"], (.005, .010, .015, .018, .0224, .03, .05)
    body = lambda a: (lambda s: s["beta"] / math.sqrt(s["Rb"]))(state(a, THICK, F_CLIN))  # noqa: E731
    for name, fn in (("load only, static, loop on the surface", lambda a: field_axis(a, DIST) / a**1.5),
                     ("load only, static, gap 1 cm", lambda a: field_axis(a, DIST) / math.sqrt(load_static(a, GAP, F_CLIN, SIGMA))),
                     ("load only, full wave, gap 1 cm", body), ("tube, both, gap 1 cm", lambda a: state(a, THICK, F_CLIN)["snr"])):
        lines.append(f"  {name}: " + ", ".join(f"{100 * a:.2f} cm {fn(a) / fn(.05):.2f}" for a in radii))

    global Q_CAP
    keep = Q_CAP
    for Q_CAP in (300.0, 1000.0, 2000.0, 3000.0):
        q = {(f, rw): state(A, rw, f) for f in (F_BENCH, F_CLIN) for rw in (THIN, THICK)}
        lines.append(f"capacitor Q {Q_CAP:.0f}: tube / wire {q[F_BENCH, THICK]['snr'] / q[F_BENCH, THIN]['snr']:.2f} and {q[F_CLIN, THICK]['snr'] / q[F_CLIN, THIN]['snr']:.3f};"
                     f" share of capacitors in the tube loop at 127.7 MHz {q[F_CLIN, THICK]['X'] / Q_CAP / q[F_CLIN, THICK]['Rc']:.2f}")
    Q_CAP = keep

    small = {rw: state(.02, rw, F_CLIN) for rw in (THIN, 1e-3, THICK)}
    lines.append("radius 2 cm, 3 T: SNR against 1 mm wire: 2 mm wire {:.3f}, tube {:.3f}; share of the coil in the noise {:.2f}, {:.2f}, {:.2f}".format(
        small[1e-3]["snr"] / small[THIN]["snr"], small[THICK]["snr"] / small[THIN]["snr"], *[1 - v["Rb"] / v["R"] for v in small.values()]))

    for rw in (THIN, THICK):
        double = minimize_scalar(lambda a: -(lambda v: v["emf"] / math.sqrt(2 * v["Rc"] + v["Rb"]))(state(a, rw, F_CLIN)), bounds=(.01, .08), method="bounded")  # noqa: B023
        lines.append(f"3 T, wire radius {rw * 1e3} mm, twice the resistance of the coil: best radius {100 * double.x:.2f} cm")

    s, copper = state(.04, THICK, F_BENCH), wire_resistance(.04, THICK, F_BENCH)
    lines.append("bench, tube of 4 cm, copper resistance raised by proximity: " + ", ".join(
        f"x {x}: {s['snr'] / st['bench', 'thin']['snr'] * math.sqrt(s['R'] / (s['R'] + (x - 1) * copper)):.2f}" for x in (1, 1.5, 2)))

    br, bz = field_wave(A, GAP, F_CLIN, SIGMA, EPS_R, [.03, 0, .03], DIST - GAP)
    plus, minus = rotating(bz, br * np.array([-1, 0, 1]))
    angle, image = flip_image(plus, minus)
    lines.append("90 degrees on the axis; y = -3, 0, 3 cm: angles " + ", ".join(f"{v:.1f}" for v in angle) + "; signal " + ", ".join(f"{v * 1e6:.2f}" for v in image)
                 + "; small angle: " + ", ".join(f"{v * 1e12:.2f}" for v in plus * minus))
    for name, sig, eps in (("salt water", SIGMA, EPS_R), ("water without salt", 1e-6, EPS_R), ("conductivity only", SIGMA, 1.0), ("neither", 1e-6, 1.0)):
        br, bz = field_wave(A, GAP, F_CLIN, sig, eps, [.03], DIST - GAP)
        p, m = rotating(bz, br)
        lines.append(f"  {name}: B1+ / B1- at 3 cm {p[0] / m[0]:.2f}; resistance of the load {load_wave(A, GAP, F_CLIN, sig, eps).real:.3g} ohm")

    f = 6 * F_BENCH
    for n, rw in (("wire", THIN), ("tube", THICK)):
        s, (a, v) = state(A, rw, f), best_radius(f, rw)
        b = state(a, rw, f)
        lines.append(f"0.3 T, {f / 1e6:.2f} MHz, {n}: radius 5 cm Rc {s['Rc']:.3f}, Rb {s['Rb']:.3f} ohm, share of load {s['Rb'] / s['R']:.2f}; best radius {100 * a:.1f} cm, C {b['C'] * 1e9:.2f} nF, circumference {2 * PI * a:.3f} m")
    lines.append(f"0.3 T: wavelength in air / 20 = {C0 / f / 20:.2f} m; 3 T {C0 / F_CLIN / 20:.3f} m; drop of the current for 1/20: {1 - math.cos(PI / 20):.4f}")
    s, w = st["bench", "thick"], 2 * PI * F_BENCH
    lines.append(f"tube, conductor at 2.129 MHz: skin depth {1e6 * math.sqrt(2 / (w * MU0 * COPPER)):.1f} um")
    return lines


def curves(st):
    """Path of the port impedance while C_m grows; path of the tip of the field at three points."""
    s = st["clinical", "thick"]
    xt, xm = match(s["R"], s["X"])
    branch = s["R"] + 1j * (s["X"] - xt)
    z = [1 / (1 / branch + 1j * u / xm) for u in np.linspace(0, 1, 61)]
    write_csv("ch32-match.csv", ("re", "im"), [(v.real, v.imag) for v in z])
    br, bz = field_wave(A, GAP, F_CLIN, SIGMA, EPS_R, [.03, 0, .03], DIST - GAP)
    by = br * np.array([-1, 0, 1])
    rows = [[c for x, y in zip(bz, by) for c in ((x * p).real * 1e6, (y * p).real * 1e6)] for p in np.exp(1j * np.linspace(0, 2 * PI, 73) - 1j * np.angle(bz[1]))]
    write_csv("ch32-ellipse.csv", ("ax", "ay", "bx", "by", "cx", "cy"), rows)


def _pair(x_mhz, k, s):
    """|current| in loop 1 of two tuned loops, normalized to one loop at resonance; empty and loaded."""
    f = F_CLIN + x_mhz * 1e6
    out = []
    for q, kk in ((s["Qu"], 0.0), (s["Qu"], k), (s["Ql"], k)):
        z = 1 / q + 1j * (f / F_CLIN - F_CLIN / f)
        out.append(abs(z / (z * z + (kk * f / F_CLIN) ** 2)) / q)
    return out


def contours(machines):
    import contourpy
    y, d = np.linspace(-.10, .10, 81), np.linspace(.0, .10, 41)
    for m, f in machines.items():
        maps = []
        for dep in d:
            br, bz = field_wave(A, GAP, f, SIGMA, EPS_R, np.abs(y), dep)
            maps.append(rotating(bz, br * np.sign(y)))
        for i, part in enumerate(("plus", "minus")):
            z = np.array([p[i] for p in maps]) * 1e6
            gen = contourpy.contour_generator(100 * y, 100 * d, z)
            for lev in (4, 2, 1, .5):
                rows = []
                for line in gen.lines(lev):
                    rows += [(float(u), float(v)) for u, v in line[::2]] + [(math.nan, math.nan)]
                write_csv(f"ch32-map-{m}-{part}-{str(lev).replace('.', '')}.csv", ("y", "d"), rows or [(math.nan, math.nan)])


if __name__ == "__main__":
    if len(sys.argv) > 1:
        p = argparse.ArgumentParser()
        for n, v in (("radius", A), ("wire", THICK), ("freq", F_CLIN), ("sigma", SIGMA), ("eps", EPS_R), ("gap", GAP), ("distance", DIST)):
            p.add_argument("--" + n, type=float, default=v)
        q = p.parse_args()
        s = state(q.radius, q.wire, q.freq, q.sigma, q.eps, q.gap, q.distance)
        print("\n".join(show(s)))
        if s["R"] < 50:
            xt, xm = match(s["R"], s["X"])
            print(f"  match to 50 ohm: C_t {1e12 / (2 * PI * q.freq * xt):.4g} pF, C_m {1e12 / (2 * PI * q.freq * xm):.4g} pF")
    else:
        main()
