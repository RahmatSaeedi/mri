"""Chapter 30: all numbers of the chapter.

    python making.py      about 10 seconds; writes expected/*.txt, handover.json and diagrams/data/ch30-*.csv
"""
from __future__ import annotations

import math
import os
import sys
from functools import lru_cache

for _name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_name, "2")
import numpy as np  # noqa: E402
from scipy.integrate import solve_bvp  # noqa: E402

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bookdata import publish, read, write_csv, write_output  # noqa: E402

from ch29 import coils as C  # noqa: E402
from ch30 import losses as LO  # noqa: E402
from ch30.tube import Tube  # noqa: E402

RHO, ALPHA, DENS, HEAT = 1.724e-8, 0.00393, 8960.0, 385.0           # copper at 20 C
B0, G, IMAX = 3.0, 45e-3, 1200.0
GAP, THIN = 2e-3, (4e-3, 3.5e-3)                                     # new gap; copper of primary and shield
KRESIN, KFILLED = 0.3, 1.0                                           # W/m/K: glass-epoxy, filled resin (assumed)
AC, DUTY, TOHOT = 2.3, 0.6, 1.15                                     # loss of all layers at 1 kHz over direct current (own model 1.8 and 2.4, a second model 1.8 to 3); share of time; warm copper
BANK, DESIGN, BUILD = read("ch31", "clinical_amplifier_voltage"), 3000.0, 1.3    # full bank of the amplifier; voltage the insulation is designed for, V; W/m/K that the filled resin must reach
WATER, CW, VISC = 998.0, 4180.0, 0.9e-6                              # kg/m3, J/kg/K, m2/s near 25 C
RIBBON = (dict(length=1.5, radius=0.415, wall=0.0605, poisson=0.3, density=2930.0))
YOUNG, ZETA = 15e9, 0.02
RAMP, PEAK = 0.16e-3, 18.64e-3                                       # head EPI of chapter 15
FAST, SLOW = 0.52e-3, 0.60e-3
IMPEDANCE = 413.0                                                    # rho c of air near 20 C


# ---- a: forces
def pressure(z, gradient=G, name="x"):
    """radial push of both layers on 1 m2 of the tube (radius 0.415 m), amplitude of cos(phi), N/m2"""
    c = C.coil(name)
    return sum(-B0 * gradient * c.dpsi(i, z) * la.a / RIBBON["radius"] * (np.abs(z) <= la.h) for i, la in enumerate(c.layers))


def forces():
    push, _ = C.band_forces(C.coil("x"))
    z = np.linspace(-0.76, 0.76, 6001)
    p = pressure(z)
    s = math.pi * RIBBON["radius"]
    zero = [v for v in z[3000:][np.nonzero(np.diff(np.sign(p[3000:])))[0]]]
    parts = [2 * s * np.trapezoid(np.where((np.abs(z) >= a) & (np.abs(z) < b), p, 0), z) for a, b in zip([0] + zero, zero + [0.76])]
    write_output(__file__, "a_forces", [
        f"1 m of wire, 1200 A, 3 T: {IMAX * B0:.0f} N; glue area 8.9 mm wide: {IMAX * B0 / 8.9e-3 / 1e6:.2f} MPa",
        f"x coil, middle band of one half: inner {push[0] / 1e3:.1f} kN, outer {push[1] / 1e3:.1f} kN, difference {(push[0] - push[1]) / 1e3:.1f} kN; both halves {2 * (push[0] - push[1]) / 1e3:.1f} kN",
        f"push of the tube changes sign at |z| = {', '.join(f'{v:.2f}' for v in zero)} m; force between the sign changes (kN, both halves, cos phi summed as a sideways force): {', '.join(f'{v / 2e3:.1f}' for v in parts)}; sum {sum(parts) / 2e3:.2f}",
        f"largest push {np.abs(p).max() / 1e3:.0f} kPa at 45 mT/m; mass of the tube {mass():.0f} kg",
        f"reversals in a year: 960 Hz, 8 h, 250 days: {960 * 8 * 3600 * 250:.2g} cycles"])
    write_csv("ch30-push.csv", ("z", "p"), [(100 * a, b / 1e3) for a, b in zip(z[::30], p[::30])])


def mass():
    r = RIBBON
    return 2 * math.pi * r["radius"] * r["wall"] * r["length"] * r["density"]


# ---- b: insulation
def insulation():
    v = BANK / 1e3
    lines = [f"between two axes, each symmetric about earth, full bank: {v:.2f} kV"]
    for g in (0.5, 1, 1.5, 2, 2.5):
        lines.append(f"gap {g} mm: {v / g:.2f} kV/mm")
    lines.append(f"designed for {DESIGN / 1e3:.1f} kV: {DESIGN / 1e6 / GAP:.2f} kV/mm at 2 mm; margin above the full bank {DESIGN - BANK:.0f} V = {100 * (DESIGN / BANK - 1):.0f} %; y needs {read('ch31', 'clinical_amplifier_voltage_needed')['y']:.0f} V")
    lines.append(f"eight resins over 2 mm, 1.9 to 4.5 kV: {1.9 / 2:.2f} to {4.5 / 2:.2f} kV/mm")
    r = {}
    for n in "xyz":
        for i, side in enumerate(("primary", "shield")):
            m = LO.RADII[n][i]
            r[n, i] = (1e3 * (m - THIN[i] / 2), 1e3 * (m + THIN[i] / 2))
    lines.append("copper from and to, mm: " + "; ".join(f"{n} {'primary' if i == 0 else 'shield'} {a:.2f} to {b:.2f}" for (n, i), (a, b) in r.items()))
    inner, outer = r["z", 0][1] + 2, r["z", 1][0] - 2
    lines.append(f"free after 2 mm of insulation on both sides: {inner:.2f} to {outer:.2f} = {outer - inner:.2f} mm; two rows of 8 mm pipe leave {outer - inner - 16:.2f} mm, one row {outer - inner - 8:.2f} mm")
    write_output(__file__, "b_insulation", lines)


# ---- c: heat path
def line_heat(gradient, width=None, thick=THIN[0], name="x"):
    i = gradient / read("ch29", f"clinical_{name}_efficiency")
    return i * i * RHO / ((width or read("ch29", f"clinical_{name}_strip_width")) * thick)


def strip_profile(gaps, k, q, spread=75.0, most=3.0):
    """temperature above the water along one arc of the densest turn; the pitch opens as 1/cos(phi), at most `most` times"""
    a, w, p0, t = 0.3875, 8.9e-3, 10.4e-3, THIN[0]
    end = a * math.radians(spread)
    pitch = lambda s: p0 * np.minimum(1 / np.maximum(np.cos(s / a), 1e-3), most)  # noqa: E731
    f = lambda s, y: np.vstack([y[1], (k * pitch(s) / (gaps * GAP) * y[0] - q) / (400 * w * t)])  # noqa: E731
    s = np.linspace(0, end, 200)
    sol = solve_bvp(f, lambda u, v: np.array([u[1], v[1]]), s, np.vstack([np.full(200, q * gaps * GAP / k / p0), np.zeros(200)]), tol=1e-6)
    return s, sol.sol(s)[0]


@lru_cache(None)
def alternating():
    return LO.factors("x"), LO.factors("x", solid=True), LO.factors("x", rho=RHO * 1.23)


def steady(k, gaps=3, duty=DUTY, coil="x"):
    """rise of the innermost copper at the closest turns, only coil x driven, its field heats y and z too; resistance at 30 C, no spreading"""
    q = line_heat(read("ch15", "head_epi_rms_gradient")) / read("ch29", "clinical_x_closest_pitch")
    a = alternating()[0][1]
    through = [a["x"], a["x"] + a["y"], a["x"] + a["y"] + a["z"]][:gaps]
    return q * GAP / k * sum(through) * duty * (1 + ALPHA * 10)


def heat():
    rms = read("ch15", "head_epi_rms_gradient")
    q = line_heat(rms)
    flux = q / read("ch29", "clinical_x_closest_pitch")
    lines = [f"EPI: {rms * 1e3:.1f} mT/m rms = {rms / read('ch29', 'clinical_x_efficiency'):.0f} A; {q:.1f} W per metre of strip; {flux / 1e3:.2f} kW/m2 at the closest turns",
             f"direct current, one gap of 2 mm: {flux * GAP / KRESIN:.0f} K at k = {KRESIN}; three gaps {3 * flux * GAP / KRESIN:.0f} K"]
    for name, (t, l) in zip(("strips of one width, 20 C", "copper left between the turns, 20 C", "strips, 80 C"), alternating()):
        lines.append(f"962 Hz, {name}: all layers {t:.2f} times the direct-current heat; densest place, layers x, y, z: " + ", ".join(f"{l[n]:.2f}" for n in "xyz"))
    for k in (0.3, 0.6, 1.0, BUILD, 1.5):
        a = steady(k)
        x = f"{warm(a):.0f} K with the growing resistance, {30 + warm(a):.0f} C" if a * ALPHA / (1 + 10 * ALPHA) < 1 else "no steady state"
        lines.append(f"order x, y, z, pipes outside z, k {k}: rise {a:.0f} K at the resistance of 30 C; {x}")
    l = alternating()[0][1]
    for k in (KRESIN, BUILD):
        d = [flux * GAP / k * v * DUTY * (1 + ALPHA * 10) for v in (l["x"], l["x"] + l["y"], l["x"] + l["y"] + l["z"])]
        lines.append(f"k {k}: drops from x outwards {', '.join(f'{v:.1f}' for v in d)} K; above the water x {sum(d):.0f}, y {d[1] + d[2]:.0f}, z {d[2]:.0f} K")
    for n, k in ((3, KRESIN), (3, BUILD)):
        s, T = strip_profile(n, k, q)
        lines.append(f"{n} gaps, k {k}, direct current of x only: straight outwards {flux * n * GAP / k:.0f} K; with heat along the strip {T[0]:.0f} K, mean {T.mean():.0f} K")
    for name, duty, gaps in (("100 % of the time", 1, 3), ("80 % of the time", .8, 3), ("100 %, water inside z", 1, 2), ("60 %, water inside z", DUTY, 2)):
        a = steady(BUILD, gaps, duty)
        lines.append(f"k {BUILD}, {name}: {a:.1f} K, with the growing resistance {warm(a):.1f} K, {30 + warm(a):.0f} C")
    a = steady(KRESIN, 2)
    lines.append(f"k {KRESIN}, 60 %, water inside z: {a:.0f} K at the resistance of 30 C; with the growing resistance {30 + warm(a):.0f} C")
    qs = line_heat(rms, read("ch29", "clinical_y_strip_width"), THIN[1], "y") / 16.5e-3
    lines.append(f"y shield, closest pitch 16.5 mm: {qs / 1e3:.1f} kW/m2, one gap {qs * GAP / KRESIN:.0f} K at k = {KRESIN}, three gaps {3 * qs * GAP / KRESIN:.0f} K; {3 * qs * GAP / BUILD:.0f} K at k = {BUILD} (direct current)")
    lines.append(f"skin depth at 960 Hz {depth(960) * 1e3:.2f} mm")
    write_output(__file__, "c_heat", lines)


def warm(rise):
    """rise with a resistance that grows by ALPHA (of the value at 20 C) per kelvin; water at 30 C"""
    a = ALPHA / (1 + 10 * ALPHA)
    assert a * rise < 1, "no steady state"
    return rise / (1 - a * rise)


def depth(f):
    return math.sqrt(RHO / (math.pi * f * 4e-7 * math.pi))


def skin(t, f=960):
    g = lambda x: x * (math.sinh(2 * x) + math.sin(2 * x)) / (math.cosh(2 * x) - math.cos(2 * x))  # noqa: E731
    return g(t / 2 / depth(f)), g(t / depth(f))


# ---- d: water
def load():
    """heat to remove: head EPI on x, copper as built, loss of all layers at 1 kHz, warm copper, share of time; other axes 20 % of x"""
    w = read("ch29", "clinical_x_resistance_built") * (read("ch15", "head_epi_rms_gradient") / read("ch29", "clinical_x_efficiency"))**2
    return w, w * AC * DUTY * TOHOT, 1.2 * w * AC * DUTY * TOHOT


def sum_resistance():
    """resistance of the x coil with thin copper over the old one, by wire length of the two layers"""
    n = np.genfromtxt(os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ch29", "wires_x.csv"), delimiter=",", names=True)
    d = {0: 0.0, 1: 0.0}
    for k in np.unique(n["loop"]):
        p = n[n["loop"] == k]
        x = np.stack([p["x_m"], p["y_m"], p["z_m"]], 1)
        d[int(p["layer"][0])] += float(np.linalg.norm(np.diff(x, axis=0), axis=1).sum())
    return (d[0] * 5 / 4 + d[1] * 5 / 3.5) / (d[0] + d[1])


def pipe(power, rise, circuits, bore=6e-3, length=15.0):
    flow = power / (WATER * CW * rise) / circuits
    v = flow / (math.pi * bore**2 / 4)
    re = v * bore / VISC
    f = 64 / re if re < 2300 else 0.316 * re**-0.25
    h = 0.023 * re**0.8 * 6.1**0.4 * 0.6 / bore
    return dict(flow=flow, v=v, re=re, f=f, drop=f * length / bore * WATER * v * v / 2, h=h, wall=power / circuits / (math.pi * bore * length) / h)


def water():
    w = load()
    lines = [f"resistance x {sum_resistance():.2f}; x coil alone {w[0] / 1e3:.1f} kW cold and direct; design {w[1] / 1e3:.1f} kW; with 20 % for the other axes {w[2] / 1e3:.1f} kW",
             f"total flow for 38 kW: {[(dt, round(38e3 / WATER / CW / dt * 6e4, 1)) for dt in (5, 10, 20)]} (K, L/min)"]
    for n in (20, 40, 60):
        p = pipe(38e3, 10, n)
        lines.append(f"{n} circuits of 15 m, bore 6 mm: {p['flow'] * 6e4:.2f} L/min, {p['v']:.2f} m/s, Re {p['re']:.0f}, f {p['f']:.4f}, {p['drop'] / 1e3:.0f} kPa, "
                     f"h {p['h']:.0f} W/m2/K, wall above water {p['wall']:.1f} K")
    side, high = 6.8e-3, 4.5e-3                                          # bore of a hollow z bar 7 mm high
    hyd = 2 * side * high / (side + high)
    v = 38e3 / WATER / CW / 10 / 20 / (side * high)
    lines.append(f"hollow z bar, bore 6.8 x 4.5 mm, 20 circuits of 15 m: {v:.2f} m/s, {0.316 * (v * hyd / VISC)**-0.25 * 15 / hyd * WATER * v * v / 2e3:.0f} kPa")
    write_output(__file__, "d_water", lines)


# ---- e: full gradient from cold
def time_to(rise, current=IMAX, area=None, factor=1.0):
    j = current / (area or read("ch29", "clinical_x_strip_width") * THIN[0])
    rate = factor * RHO * j * j / DENS / HEAT
    return math.log(1 + ALPHA * rise) / (ALPHA * rate), rate, j


def cold():
    lines = []
    for r in (10, 30, 50, 70):
        t, rate, j = time_to(r)
        lines.append(f"from 20 C by {r} K: {t:.1f} s (steady current)")
    shield = read("ch29", "clinical_x_strip_width") * THIN[1]
    for name, area in (("primary", None), ("shield", shield)):
        full, rate_, j_ = time_to(70, area=area)
        lines.append(f"{name}: {j_ / 1e6:.1f} A/mm2, {rate_:.2f} K/s at 20 C; 20 to 90 C {full:.1f} s; 80 to 90 C {full - time_to(60, area=area)[0]:.1f} s")
    lines.append(f"{j / 1e6:.1f} A/mm2; first {rate:.2f} K/s; time for heat to cross 2 mm (rc d L/k): glass-epoxy {DENS * HEAT * THIN[0] * GAP / 10.4 * 8.9 / KRESIN:.0f} s, k {BUILD} {DENS * HEAT * THIN[0] * GAP / 10.4 * 8.9 / BUILD:.0f} s")
    res = [read("ch29", f"clinical_{n}_resistance_built") * read("ch29", f"clinical_{n}_current")**2 for n in "xyz"]
    lines.append(f"heat at 45 mT/m, copper as built: {[round(v / 1e3) for v in res]} kW, all three {sum(res) / 1e3:.0f} kW; vector of 45 mT/m shared evenly {sum(res) / 3e3:.0f} kW")
    lines.append(f"iron 8 kg, -95 ppm/K: 3.2 Hz per kelvin (chapter 27); 5 K {5 * 3.2:.0f} Hz; coil 1 mm off centre at 45 mT/m: {.001 * G * 42.577e6:.0f} Hz while the gradient is on; "
                 f"eddy share 0.013 of it: {.001 * G * .013 * 42.577e6:.0f} Hz")
    write_output(__file__, "e_cold", lines)


# ---- g, h: the tube
@lru_cache(None)
def tube(young=YOUNG, n=1, density=RIBBON["density"]):
    return Tube(**{**RIBBON, "density": density}, young=young, n=n, terms=16)


def beam(young=YOUNG, density=RIBBON["density"]):
    """slender beam, free ends: thin round tube, I/A = R^2/2"""
    return 4.730**2 / 2 / math.pi * math.sqrt(young / density) * RIBBON["radius"] / math.sqrt(2) / RIBBON["length"]**2


def weight_a(f):
    f2 = f * f
    r = 12194**2 * f2 * f2 / ((f2 + 20.6**2) * math.sqrt((f2 + 107.7**2) * (f2 + 737.9**2)) * (f2 + 12194**2))
    return 20 * math.log10(r) + 2.0


def share(n, spacing, peak=PEAK, ramp=RAMP):
    """amplitude of odd harmonic n of the alternating trapezoid"""
    x = math.pi * n * ramp / 2 / spacing
    return 4 * peak / math.pi / n * math.sin(x) / x


def speed(freq, gradient, young=YOUNG, zeta=ZETA, density=RIBBON["density"]):
    """largest outward displacement and rms speed over the whole surface, for a sinusoidal gradient of this amplitude"""
    t = tube(young, 1, density)
    w = np.abs(t.motion(pressure(t.z, gradient), freq, zeta)[0])
    return w.max(), 2 * math.pi * freq * math.sqrt((w**2 * t.w).sum() / RIBBON["length"] / 4)


def decibel(v):
    return 20 * math.log10(IMPEDANCE * v / 2e-5)


def level(spacing, young=YOUNG, zeta=ZETA, density=RIBBON["density"]):
    total = 0
    for n in range(1, 12, 2):
        f = n / 2 / spacing
        if f < 6000:
            total += 10**((decibel(speed(f, share(n, spacing), young, zeta, density)[1]) + weight_a(f)) / 10)
    return 10 * math.log10(total)


def train(spacing, young=YOUNG, zeta=ZETA, lines=64):
    """rms wall speed as a level with A-weighting for one real train: starts from rest, mean over the train, ring-down included"""
    t = tube(young)
    keep = [i for i in range(len(t.f)) if 20 < t.f[i] < 6000]
    dt, n = 1e-5, 16384
    time = np.arange(n) * dt
    node = np.concatenate([[0, RAMP / 2]] + [[(k + 1) * spacing, (k + 1) * spacing + RAMP] for k in range(lines)])
    sign = np.concatenate([[0, 1]] + [[(-1)**k, (-1)**(k + 1)] for k in range(lines)])
    sign[-1] = 0
    g = PEAK * np.interp(time, node, sign, right=0)
    s = np.fft.rfft(g)
    f = np.fft.rfftfreq(n, dt)
    q = t.push(pressure(t.z, 1.0))[keep]
    o, w0 = 2 * math.pi * f[:, None], 2 * math.pi * t.f[keep]
    v = 1j * o * s[:, None] * q / (w0**2 - o**2 + 2j * zeta * w0 * o) @ (t.v[:, keep].T @ t.radial)
    a = np.array([0 if x < 20 else 10**(weight_a(x) / 20) for x in f])
    power = (np.abs(v)**2 * t.w).sum(1) * a**2
    mean = 2 * power.sum() / n / (lines * spacing / dt) / RIBBON["length"] / 2
    return decibel(math.sqrt(mean))


def shapes():
    lines = [f"tube: {mass():.0f} kg; slender-beam formula {beam():.0f} Hz"]
    for e in (8e9, 15e9, 20e9, 30e9):
        lines.append(f"E {e / 1e9:.0f} GPa: " + "; ".join(f"n={n}: {', '.join(f'{v:.0f}' for v in tube(e, n).elastic(20)[:4])}" for n in (0, 1, 2)) + " Hz")
    t = tube()
    k = [i for i in range(len(t.f)) if t.f[i] > 20][:12]
    q = t.push(pressure(t.z))
    for i in k:
        w = t.v[:, i] @ t.radial
        lines.append(f"   n = 1, {t.f[i]:.0f} Hz: push {q[i]:.0f}; radial motion changes sign at z = {', '.join(f'{v:.2f}' for v in t.z[np.nonzero(np.diff(np.sign(w)))[0]])} m")
    lines.append(f"density x 1.3 (tray of iron, more copper): {tube(density=1.3 * 2930).elastic(20)[1]:.0f} Hz instead of {t.elastic(20)[1]:.0f}")
    held = {}
    for n in range(1, 7):
        held[n] = Tube(.59, .18775, .0115, 2.8e9, .39, 1200, n, ends="held").elastic(20)[0]
    paper = {1: (500.9, None), 2: (258.4, 240.1), 3: (257.1, 257.4), 4: (413.7, 422.1), 5: (654.1, 658.4), 6: (932.9, 942.9)}
    for n, f in held.items():
        a, b = paper[n]
        lines.append(f"test tube of Wang 2005, n = {n}: ours {f:.0f} Hz, their formula {a:.0f}, measured {b or 'none'}; ratio to formula {f / a:.3f}" + (f", to measurement {f / b:.2f}" if b else ""))
    write_output(__file__, "g_shapes", lines)
    ends = [i for i in k if abs(q[i]) > 100][:2]
    z = np.linspace(-1, 1, 81)
    from numpy.polynomial import legendre as P
    m = 16
    prof = []
    for i in ends:
        w = P.legval(z, t.v[2 * m:3 * m, i])
        prof.append(w / np.abs(w).max() * np.sign(w[40]))
    write_csv("ch30-shapes.csv", ("z", "one", "two"), [(75 * a, b, c) for a, b, c in zip(z, *prof)])


def sound():
    lines = []
    for name, s in (("fast", FAST), ("slow", SLOW)):
        f = .5 / s
        w, v = speed(f, share(1, s))
        lines.append(f"{name}: spacing {s * 1e3:.2f} ms, {f:.0f} Hz, first harmonic {share(1, s) * 1e3:.1f} mT/m, largest motion {w * 1e6:.1f} um, rms speed {v * 1e3:.1f} mm/s, "
                     f"{decibel(v):.1f} dB; all harmonics {level(s):.1f} dB(A); third harmonic {3 * f:.0f} Hz {decibel(speed(3 * f, share(3, s))[1]):.1f} dB")
    for e in (12e9, 15e9, 18e9, 20e9, 25e9, 30e9):
        lines.append(f"E {e / 1e9:.0f} GPa, second bending {[round(v) for v in tube(e).elastic(20)[:4]]} Hz: fast {level(FAST, e):.1f}, slow {level(SLOW, e):.1f}, difference {level(SLOW, e) - level(FAST, e):+.1f} dB")
    grid = np.arange(10, 30.01, 0.25)
    diff = np.array([level(SLOW, e * 1e9) - level(FAST, e * 1e9) for e in grid])
    write_csv("ch30-stiffness.csv", ("e", "d"), list(zip(grid, diff)))
    for d in (.01, .02, .05):
        y = diff if d == .02 else np.array([level(SLOW, e * 1e9, d) - level(FAST, e * 1e9, d) for e in grid])
        cross = [round(float(grid[i] - y[i] * .25 / (y[i + 1] - y[i])), 1) for i in range(len(y) - 1) if y[i] * y[i + 1] < 0]
        lines.append(f"10 to 30 GPa, damping {d}: slow train louder in {100 * (y > 0).mean():.0f} %, sign changes at {cross} GPa; more than 3 dB either way in {100 * (np.abs(y) > 3).mean():.0f} %")
    lines.append(f"one real train of 64 lines: fast {train(FAST):.1f}, slow {train(SLOW):.1f}, difference {train(SLOW) - train(FAST):+.1f} dB(A)")
    for d in (.01, .02, .03, .05):
        lines.append(f"damping {d}: difference {level(SLOW, zeta=d) - level(FAST, zeta=d):+.1f} dB")
    for m in (1.3, 1.5, 2):
        lines.append(f"density x {m}: fast {level(FAST, density=m * 2930):.1f}, slow {level(SLOW, density=m * 2930):.1f} dB(A)")
    s = 0.72e-3
    lines.append(f"spacing 0.72 ms: {level(s):.1f} dB(A) at 15 GPa, {level(s, 20e9):.1f} at 20 GPa, {level(s, 30e9):.1f} at 30 GPa")
    lines.append("A-weighting: " + ", ".join(f"{f} Hz {weight_a(f):+.1f}" for f in (100, 250, 500, 1000, 2000, 4000)))
    lines.append(f"110 dB: {2e-5 * 10**5.5:.2f} Pa, plane wave {2e-5 * 10**5.5 / IMPEDANCE * 1e3:.1f} mm/s, at 960 Hz amplitude {2e-5 * 10**5.5 / IMPEDANCE * math.sqrt(2) / 2 / math.pi / 960 * 1e6:.1f} um")
    write_output(__file__, "h_sound", lines)
    f = np.arange(200, 1500, 5.0)
    r = [decibel(speed(x, PEAK)[1]) for x in f]
    write_csv("ch30-response.csv", ("f", "a", "b"), [(x, y, decibel(speed(x, PEAK, 20e9)[1])) for x, y in zip(f, r)])


# ---- k: bench
def bench():
    b = 0.05                                                         # T, bench magnet
    lines = []
    for n in ("bore", "b0", "up"):
        i, r = read("ch29", f"bench_{n}_current"), read("ch29", f"bench_{n}_resistance")
        length = r * math.pi * (1e-3)**2 / RHO
        m = length * math.pi * 1e-6 * DENS
        lines.append(f"{n}: {length:.0f} m of wire, {m:.2f} kg; force {i * b:.2f} N/m; {i * i * r:.0f} W heats the copper by {i * i * r / m / HEAT:.3f} K/s; "
                     f"share of time for the mean limit {read('ch29', 'bench_mean_power_limit') / (i * i * r) * 100:.0f} %")
    write_output(__file__, "k_bench", lines)


def hand_over():
    r = lambda v, u, n, t="computed": {"value": v, "unit": u, "note": n, "tag": t, "source": "chapter 30, companion/ch30/making.py", "retrieved": "2026-12-24"}  # noqa: E731
    k = steady(BUILD)
    publish("ch30", {
        "clinical_layer_gap": r(GAP, "m", "between neighbouring copper layers, instead of 1 and 0.5 mm of the first drawing; radii of the middles and order x, y, z kept", "assumed"),
        "clinical_copper_thickness": r(list(THIN), "m", "primary, shield; 5 mm in the first drawing", "assumed"),
        "clinical_resistance_factor": r(round(sum_resistance(), 2), "", "each axis, direct current, against 5 mm copper"),
        "clinical_insulation_voltage": r(BANK, "V", "between two axes, each symmetric about earth, full bank of chapter 31", "assumed"),
        "clinical_insulation_design_voltage": r(DESIGN, "V", "between two axes; partial discharge must start above it (2 mm, 1.5 kV/mm); choose again if the measured resistance at 1 kHz needs a higher bank", "assumed"),
        "clinical_loss_factor_960Hz": r(AC, "", "heat of all copper layers at 960 Hz over the direct-current heat of the driven axis; estimate, 1.8 to 3; to be measured", "assumed"),
        "clinical_loss_factor_range": r([1.8, 3.0], "", "range of the estimate", "assumed"),
        "clinical_heat_load": r(round(load()[2], -3), "W", "head EPI 60 % of the time, other axes 20 % of x; 30 to 50 kW with the range of the loss factor"),
        "clinical_water_flow": r(round(38e3 / WATER / CW / 10 * 6e4, 0), "L/min", "38 kW, 10 K"),
        "clinical_resin_conductivity_needed": r(BUILD, "W/m/K", "across the 2 mm gaps, so that the closest turns of x stay near 80 C with water at 30 C; a demand, not a product", "assumed"),
        "clinical_copper_temperature": r(round(30 + warm(k), -1), "C", "closest turns of x, head EPI 60 % of the time, no spreading along the strip"),
        "clinical_inner_surface_temperature": r(round(30 + warm(k), -1), "C", "inner surface of the coil before liner and air gap; upper estimate, equal to the copper of x"),
        "clinical_full_gradient_time": r(round(time_to(70)[0], 0), "s", "no permitted time: 45 mT/m on one axis, primary layer from 20 to 90 C, no cooling, direct current"),
        "clinical_full_gradient_time_shield": r(8.0, "s", "the same for the thinner shield layer (8.3), rounded down; this one decides"),
        "clinical_full_gradient_time_hot": r(1.0, "s", "shield layer from 80 to 90 C (1.1), rounded down"),
        "clinical_lead_force": r(IMAX * B0, "N/m", "single lead across the field"),
        "clinical_coil_mass": r(round(mass(), -1), "kg", "three axes with resin, without shims"),
        "clinical_tube_young": r(YOUNG, "Pa", "whole layered tube; must be measured on the real one", "assumed"),
        "clinical_tube_damping": r(ZETA, "", "every mode", "assumed"),
        "clinical_bending_modes": r([round(v) for v in tube().elastic(20)[:4]], "Hz", "free tube, one full wave round the tube, 15 GPa; the second and third are not excited by the x coil"),
        "clinical_sound_difference": r(round(level(SLOW) - level(FAST), 0), "dB(A)", "wall vibration, 15 GPa assumed; sign changes with the stiffness; echo spacing 0.60 minus 0.52 ms"),
        "clinical_forbidden_echo_spacings": r([[0.37, 0.43], [0.54, 0.64], [0.97, 1.07]], "ms", "example: 5 % round the excited modes at 15 GPa", "assumed"),
        "clinical_iron_shift": r(3.2, "Hz/K", "8 kg of shim iron, chapter 27"),
        "clinical_offset_shift": r(round(.001 * G * 42.577e6, -2), "Hz", "coil 1 mm off centre along its gradient, 45 mT/m"),
        "bench_duty_for_limit": r([5, 15, 13], "%", "bore, B0, up; each coil alone, 3.6 W")})


def main():
    for f in (forces, insulation, heat, water, cold, shapes, sound, bench, hand_over):
        f()


if __name__ == "__main__":
    main()
