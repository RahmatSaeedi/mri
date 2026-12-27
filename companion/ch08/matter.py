"""Chapter 8: fields in matter, skin depth, eddy currents in the wall of the magnet bore.
Run it to write every number and every plot of the chapter:

    python companion/ch08/matter.py

SI units everywhere. Phasors: the real quantity is Re{X exp(+i w t)}.
Frequency offsets: f0 - f_ref, positive when the field is higher.
"""
from __future__ import annotations

import cmath
import math
import os
import sys

import numpy as np
from scipy.linalg import eigh
from scipy.special import iv, jv, kv

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import constant, publish, read, write_csv, write_output  # noqa: E402

PI = math.pi
MU0, C = constant("vacuum_permeability"), constant("speed_of_light")
EPS0 = 1 / (MU0 * C**2)
GBAR = constant("proton_gyromagnetic_ratio") / (2 * PI)
B_BENCH, B_CLIN = constant("bench_field"), constant("clinical_field")
F_BENCH, F_CLIN = GBAR * B_BENCH, GBAR * B_CLIN

# Susceptibility, SI volume, ppm (bone: Hopkins 1997, -0.90 in CGS; fat: Ong 2015, -8.8 to -8.3;
# air, aluminium, titanium, steel: Soliman 2016)
CHI = {"water": -9.05, "bone": -11.3, "fat": -8.4, "air": 0.36, "aluminium": 20.7, "titanium": 182.0,
       "steel_low": 3520.0, "steel_high": 6700.0}
# Conductivity, S/m
SIG = {"copper": 58.0e6,             # NBS Handbook 100
       "aluminium": 2.5e7,           # assumed 6061-T6: 43 % of copper; T.O. 33B-1-1 gives 40 to 48 %
       "steel": 1 / 7.17e-7}         # type 304 at 20 C, NBS report 9869
MUSCLE = {F_BENCH: (0.551, 768.0), 1.5 * GBAR: (0.688, 72.3), F_CLIN: (0.719, 63.5), 7 * GBAR: (0.770, 58.2)}  # IT'IS 5.0

# The wall of the bore (A-160, A-161) and the unshielded coil (A-162)
BORE = read("ch22", "clinical_warm_bore") / 2        # inner radius, m
LENGTH = read("ch22", "clinical_cryostat_length")    # m
WALL = {"aluminium": 5e-3, "steel": 3e-3}            # thickness, m
COIL_R = 0.38
COIL_H = math.sqrt(3) / 2 * COIL_R                   # half the distance of the two loops
SHIELD = (0.48, 3e-3, 2.5e8, 1.7)                    # cold thermal shield: radius, m; m; S/m; m (A-168)
RAMP = 45e-3 / 200                                   # s, from 0 to 45 mT/m at 200 T/m/s


# ---------------------------------------------------------------- shapes
N_SHAPE = {"long cylinder along the field": 0.0, "sphere": 1 / 3, "long cylinder across the field": 0.5,
           "thin plate across the field": 1.0}


def inside(chi, n):
    """Exact (H, B, M) in units of the applied H0 and B0 for a uniform linear body."""
    h = 1 / (1 + n * chi)
    return h, (1 + chi) * h, chi * h


def proton_shift(dchi, n):
    """Relative field at a water proton INSIDE the body, against the far field: Lorentz sphere taken out."""
    return (1 / 3 - n) * dchi


def outside_sphere(dchi, a, r, theta):
    """Relative change of B_z outside a sphere (first order in dchi)."""
    return dchi / 3 * (a / r) ** 3 * (3 * math.cos(theta) ** 2 - 1)


# ---------------------------------------------------------------- conductors
def skin_depth(f, sigma, mu_r=1.0):
    return math.sqrt(1 / (PI * f * MU0 * mu_r * sigma))


def wire_ratio(radius, f, sigma):
    """Exact R_ac / R_dc of a straight round wire far from others."""
    k = cmath.sqrt(-2j * PI * f * MU0 * sigma)
    x = k * radius
    return (x / 2 * jv(0, x) / jv(1, x)).real


def wave_number(f, sigma, eps_r):
    """gamma = 1/depth + i 2 pi/wavelength for exp(+i w t - gamma x)."""
    w = 2 * PI * f
    return cmath.sqrt(1j * w * MU0 * sigma - w * w * MU0 * EPS0 * eps_r)


def crossing_time(d, sigma):
    """Slowest time constant of a field that enters a sheet of thickness d from both faces."""
    return MU0 * sigma * d * d / PI**2


def tube_time(a, d, sigma):
    """Long thin tube, uniform field along its axis."""
    return MU0 * sigma * a * d / 2


def mutual(r1, r2, gap):
    """Mutual inductance of coaxial loops (Maxwell), arrays allowed."""
    m = 4 * r1 * r2 / ((r1 + r2) ** 2 + gap**2)
    a, b, s, p = np.ones_like(m), np.sqrt(1 - m), m / 2, 0.5
    for _ in range(9):
        a, b, c = (a + b) / 2, np.sqrt(a * b), (a - b) / 2
        p *= 2
        s = s + p * c * c
    k = PI / (2 * a)
    q = np.sqrt(m)
    return MU0 * np.sqrt(r1 * r2) * ((2 / q - q) * k - 2 / q * k * (1 - s))


def gradient_of_loop(r, z):
    """dBz/dz at the origin, per ampere, of a loop of radius r in the plane z."""
    return 1.5 * MU0 * r * r * z / (r * r + z * z) ** 2.5


# [start: wall]
def wall_modes(sigma, d, n=360, radius=None):
    """The wall is cut into n rings. Each ring is a circuit with inductance and
    resistance. Returns time constants (s) and relative strengths alpha of the
    shortfall of the gradient at the centre."""
    a = (radius or BORE) + d / 2
    w = LENGTH / n
    z = (np.arange(n) + 0.5) * w - LENGTH / 2
    gap = np.abs(z[:, None] - z[None, :])
    gap[gap == 0] = math.exp(-1.5) * w              # mean distance inside one strip
    ind = mutual(a, a, gap)
    res = 2 * PI * a / (sigma * d * w)
    drive = mutual(a, COIL_R, z - COIL_H) - mutual(a, COIL_R, z + COIL_H)
    lam, vec = np.linalg.eigh(ind)   # patterns that keep their shape
    alpha = (vec.T @ drive) * (vec.T @ gradient_of_loop(a, z)) / lam
    alpha /= 2 * gradient_of_loop(COIL_R, COIL_H)
    order = np.argsort(-np.abs(alpha))
    return (lam / res)[order], alpha[order]


def fraction(modes, t, ramp=RAMP):
    """Gradient at the centre / commanded value, t after the ramp (s)."""
    tau, alpha = modes
    start = alpha * tau / ramp * (1 - np.exp(-ramp / tau))
    return 1 - float(np.sum(start * np.exp(-t / tau)))
# [end: wall]


def shell_modes(shells, n=240):
    """wall_modes for several coaxial metal tubes (radius, thickness, conductivity, length)."""
    a, z, w, res = [], [], [], []
    for radius, d, sigma, length in shells:
        s = length / n
        a += [radius] * n
        z += list((np.arange(n) + 0.5) * s - length / 2)
        w += [s] * n
        res += [2 * PI * radius / (sigma * d * s)] * n
    a, z, w = np.array(a), np.array(z), np.array(w)
    gap = np.abs(z[:, None] - z[None, :])
    np.fill_diagonal(gap, math.exp(-1.5) * w)
    ind = mutual(a[:, None], a[None, :], gap)
    drive = mutual(a, COIL_R, z - COIL_H) - mutual(a, COIL_R, z + COIL_H)
    tau, vec = eigh(ind, np.diag(res))
    alpha = (vec.T @ drive) * (vec.T @ gradient_of_loop(a, z)) / tau
    return tau, alpha / (2 * gradient_of_loop(COIL_R, COIL_H))


def with_shield(name):
    """The bore wall `name` with the cold shield behind it."""
    d = WALL[name]
    return shell_modes([(BORE + d / 2, d, SIG[name], LENGTH), SHIELD])


def endless_shells(shells, t):
    """Second route: endless tubes, step at t = 0, one small matrix for each wave number."""
    x, wt = np.polynomial.legendre.leggauss(300)
    total = coil = 0.0
    for k, w in zip(30 * (x + 1) + 1e-9, 30 * wt):
        a = np.array([s[0] for s in shells])
        green = np.array([[MU0 * q * iv(1, k * min(p, q)) * kv(1, k * max(p, q)) for q in a] for p in a])
        res = np.diag([1 / (s[1] * s[2]) for s in shells])
        source = MU0 * COIL_R * iv(1, k * COIL_R) * kv(1, k * a) * math.sin(k * COIL_H)
        lam, vec = np.linalg.eig(np.linalg.solve(green, res))
        start = np.linalg.solve(vec, np.linalg.solve(green, source))
        sheet = vec @ (start * np.exp(-lam * t))
        total += w * k**2 * float(np.sum(MU0 * a * kv(1, k * a) * sheet).real)
        coil += w * k**2 * MU0 * COIL_R * kv(1, k * COIL_R) * math.sin(k * COIL_H)
    return 1 - total / coil


def uniform_slowest(name, n=240):
    """Slowest pattern of the real wall in a uniform axial field."""
    d, a, w = WALL[name], BORE + WALL[name] / 2, LENGTH / n
    z = np.arange(n) * w
    gap = np.abs(z[:, None] - z[None, :])
    np.fill_diagonal(gap, math.exp(-1.5) * w)
    return float(np.linalg.eigvalsh(mutual(a, a, gap))[-1]) / (2 * PI * a / (SIG[name] * d * w))


def tube_gain(a, d, sigma, f):
    """Alternating axial field inside a long tube / field outside (amplitude), thickness resolved."""
    k = (1 + 1j) / skin_depth(f, sigma)
    return abs(1 / (cmath.cosh(k * d) + k * a / 2 * cmath.sinh(k * d)))


def during(modes, t, ramp=RAMP):
    """The same during the ramp, t from its start; relative to the final value."""
    tau, alpha = modes
    return t / ramp - float(np.sum(alpha * tau / ramp * (1 - np.exp(-t / tau))))


def endless_wall(sigma, d, t):
    """Second route: endless wall, step at t = 0, sum over waves along the axis (Bessel functions)."""
    a = BORE + d / 2
    x, w = np.polynomial.legendre.leggauss(400)
    k = 60 * (x + 1) / 2 + 1e-9
    w = w * 30
    tau = MU0 * sigma * a * d * iv(1, k * a) * kv(1, k * a)
    coil = np.sum(w * k**2 * np.sin(k * COIL_H) * kv(1, k * COIL_R))
    wall = np.sum(w * k**2 * np.sin(k * COIL_H) * kv(1, k * a) * iv(1, k * COIL_R) / iv(1, k * a) * np.exp(-t / tau))
    return 1 - wall / coil


def wall_magnetized(chi, d, z=0.0):
    """Relative field on the axis of the wall magnetized along z: two long windings, outer +M, inner -M."""
    def winding(a):
        up, down = LENGTH / 2 - z, LENGTH / 2 + z
        return (up / math.hypot(up, a) + down / math.hypot(down, a)) / 2
    return chi * (winding(BORE + d) - winding(BORE))


# ---------------------------------------------------------------- pre-emphasis
def pre_emphasis(alpha, tau):
    """Exact overshoot and time constant that cancel ONE exponential shortfall."""
    return alpha / (1 - alpha), tau * (1 - alpha)


def respond(command, dt, alpha, tau):
    """Gradient made by a command that starts from zero: de/dt = alpha dG/dt - e/tau, midpoint rule."""
    out, e, last = [], 0.0, 0.0
    for g in command:
        e = (e * (1 - dt / 2 / tau) + alpha * (g - last)) / (1 + dt / 2 / tau)
        out.append(g - e)
        last = g
    return out


def _rec(value, unit, note):
    return {"value": value, "unit": unit, "note": note, "tag": "computed",
            "source": "companion/ch08/matter.py", "retrieved": "2026-12-24"}


def main() -> None:
    save = lambda name, lines: write_output(__file__, name, lines)  # noqa: E731
    ppm = 1e-6
    m_w = CHI["water"] * ppm * B_CLIN / MU0
    save("a_magnetization", [
        f"water at 3 T: M = {m_w:.2f} A/m; mu0 M = {MU0 * m_w * 1e6:.2f} uT",
        f"nuclear part at 310 K: {read('ch11', 'magnetization_water_clinical_body') * 1e3:.3f} mA/m,"
        f" ratio {abs(m_w) / read('ch11', 'magnetization_water_clinical_body'):.0f}",
        f"aluminium rod at 3 T: M = {CHI['aluminium'] * ppm * B_CLIN / MU0:.2f} A/m,"
        f" extra field {CHI['aluminium'] * 3:.1f} uT; H0 at 3 T = {B_CLIN / MU0:.4e} A/m",
        f"aluminium rod at 50 mT: {CHI['aluminium'] * ppm * B_BENCH / MU0:.3f} A/m, {CHI['aluminium'] * .05:.3f} uT",
    ])
    save("c_boundary", [
        "iron mu_r = 1000, angle in iron 80 deg -> in air"
        f" {math.degrees(math.atan(math.tan(math.radians(80)) / 1000)):.3f} deg",
        f"bore field from the wall, z = 0: aluminium 5 mm {wall_magnetized(CHI['aluminium'], 5e-3):.4f} ppm",
        *[f"steel 3 mm, chi = {c:.0f}: centre {wall_magnetized(c, 3e-3):.2f} ppm, at 22.5 cm"
          f" {wall_magnetized(c, 3e-3, .225):.2f} ppm, difference"
          f" {wall_magnetized(c, 3e-3, .225) - wall_magnetized(c, 3e-3):.2f}" for c in (3520., 6700.)],
        f"inside the metal: aluminium {CHI['aluminium'] * 3:.0f} uT, steel {3520 * 3e-3:.1f} to {6700 * 3e-3:.1f} mT",
    ])
    d_w, d_a = CHI["water"] - CHI["air"], CHI["air"] - CHI["water"]
    hz = lambda x, b=B_CLIN: x * ppm * GBAR * b  # noqa: E731
    save("d_shapes", [
        f"water against air: {d_w:.2f} ppm; proton frequency at 3 T {F_CLIN / 1e6:.3f} MHz: 1 ppm = {F_CLIN / 1e6:.1f} Hz",
        *[f"{s:32s} N = {n:.3f}  B {(1 - n) * d_w:7.2f} ppm   proton {proton_shift(d_w, n):6.2f} ppm"
          f" = {hz(proton_shift(d_w, n)):7.0f} Hz" for s, n in N_SHAPE.items()],
        f"air ball in tissue, dchi = {d_a:.2f}: pole {2 / 3 * d_a:.2f} ppm = {hz(2 / 3 * d_a):.0f} Hz,"
        f" side {-d_a / 3:.2f} ppm = {hz(-d_a / 3):.0f} Hz; at 2a {hz(d_a / 12):.0f} and {hz(-d_a / 24):.0f} Hz",
        f"the same at 50 mT: {hz(2 / 3 * d_a, .05):.1f} and {hz(-d_a / 3, .05):.1f} Hz",
        f"bone in tissue: {CHI['bone'] - CHI['water']:.2f} ppm; fat in tissue {CHI['fat'] - CHI['water']:.2f} ppm",
        f"titanium ball in tissue: pole {2 / 3 * (182 + 9.05):.1f} ppm = {hz(2 / 3 * (182 + 9.05)) / 1e3:.1f} kHz;"
        f" below 1 ppm beyond r/a = {(2 / 3 * (182 + 9.05)) ** (1 / 3):.2f}",
        f"exact iron ball mu_r = 1000: B/B0 = {inside(999, 1 / 3)[1]:.4f}",
    ])
    rows = []
    for name, s, er in (("copper", SIG["copper"], 1), ("steel 304", SIG["steel"], 1)):
        rows.append(f"{name:10s} 127.7 MHz: conduction/displacement = {s / (2 * PI * F_CLIN * EPS0 * er):.2e}")
    for f, (s, er) in MUSCLE.items():
        g = wave_number(f, s, er)
        rows.append(f"muscle {f / 1e6:7.2f} MHz: ratio {s / (2 * PI * f * EPS0 * er):.2f}, wavelength"
                    f" {200 * PI / g.imag:.1f} cm (no loss {100 * C / f / math.sqrt(er):.1f}), depth"
                    f" {100 / g.real:.2f} cm, metal formula {100 * skin_depth(f, s):.2f} cm,"
                    f" eps/sigma {er * EPS0 / s * 1e9:.2f} ns")
    rows.append(f"aluminium 1 kHz: conduction/displacement = {SIG['aluminium'] / (2e3 * PI * EPS0):.2e}")
    save("e_quasistatics", rows)
    save("f_skin", [
        *[f"{n:10s} " + "  ".join(f"{f:.4g} Hz: {skin_depth(f, s) * 1e3:.4g} mm" for f in (1e3, F_BENCH, F_CLIN))
          for n, s in SIG.items()],
        *[f"wall {n}: d = {d * 1e3:.0f} mm, crossing time {crossing_time(d, SIG[n]) * 1e6:.2f} us,"
          f" mu0 sigma = {MU0 * SIG[n]:.3f} s/m^2" for n, d in WALL.items()],
        f"copper foil 0.1 mm at 1 kHz: {0.1e-3 / skin_depth(1e3, SIG['copper']):.3f} of delta;"
        f" at 127.7 MHz {0.1e-3 / skin_depth(F_CLIN, SIG['copper']):.1f}, at 2.129 MHz {.1e-3 / skin_depth(F_BENCH, SIG['copper']):.2f}",
    ])
    modes = {n: wall_modes(SIG[n], d) for n, d in WALL.items()}
    lines = []
    for n, d in WALL.items():
        t0 = tube_time(BORE + d / 2, d, SIG[n])
        lines.append(f"{n}: sheet resistance {1e6 / SIG[n] / d:.1f} uohm, long tube {t0 * 1e3:.3f} ms,"
                     f" crossing {crossing_time(d, SIG[n]) * 1e6:.2f} us, ratio {t0 / crossing_time(d, SIG[n]):.0f}")
    save("g_tube", lines)
    lines = []
    for n, (tau, al) in modes.items():
        lines.append(f"{n}: sum of alpha {al.sum():.4f}; modes (ms, alpha) "
                     + ", ".join(f"({tau[i] * 1e3:.3f}, {al[i]:+.4f})" for i in range(4)))
        lines.append("   after the ramp (ms: fraction) " + ", ".join(
            f"{t}: {fraction(modes[n], t / 1e3):.4f}" for t in (0, .5, 1, 2, 3, 5, 10, 20, 50, 100)))
        three = 1 - sum(al[i] * tau[i] / RAMP * (1 - math.exp(-RAMP / tau[i])) * math.exp(-1e-3 / tau[i]) for i in range(3))
        lines.append(f"   three modes only, 1 ms: {three:.4f}; endless wall, step, 1 ms:"
                     f" {endless_wall(SIG[n], WALL[n], 1e-3):.4f}; this wall, step: {1 - float(np.sum(al * np.exp(-1e-3 / tau))):.4f}")
        t = next(k for k in range(1, 400000) if fraction(modes[n], k * 1e-6 * 1.0) > .99) if n == "steel" else \
            next(k for k in range(1, 400000) if fraction(modes[n], k * 1e-5) > .99) * 10
        lines.append(f"   99 % reached {t / 1e3:.2f} ms after the ramp")
    thin = wall_modes(SIG["aluminium"], 3e-3)
    lines.append(f"aluminium 3 mm: 1 ms {fraction(thin, 1e-3):.4f}; steel 5 mm {fraction(wall_modes(SIG['steel'], 5e-3), 1e-3):.4f}")
    lines.append(f"ramp {RAMP * 1e3:.3f} ms; coil radius {COIL_R} m, distance {2 * COIL_H:.3f} m")
    short = 1 - fraction(modes["steel"], 1e-3)
    lines.append(f"shield 1/20: steel shortfall {short / 20 * 100:.2f} %, aluminium {(1 - fraction(modes['aluminium'], 1e-3)) / 20 * 100:.2f} %;"
                 f" position error at 20 cm: {short * 200:.0f} mm, {short / 20 * 200:.1f} mm; aluminium"
                 f" {(1 - fraction(modes['aluminium'], 1e-3)) / 20 * 200:.1f} mm")
    save("h_response", lines)
    al3 = modes["aluminium"]
    lines.append("aluminium at 1 ms, shares: " + ", ".join(
        f"{al3[1][i] * al3[0][i] / RAMP * (1 - math.exp(-RAMP / al3[0][i])) * math.exp(-1e-3 / al3[0][i]):+.4f}" for i in range(3)))
    for n in WALL:
        two = with_shield(n)
        lines.append(f"{n} wall + cold shield: " + ", ".join(f"{t} ms {fraction(two, t / 1e3):.4f}" for t in (0, 1, 5, 10, 50))
                     + f"; shortfall / 20 at 1 ms {(1 - fraction(two, 1e-3)) * 5:.2f} %, at 10 ms {(1 - fraction(two, 1e-2)) * 5:.2f} %")
        lines.append(f"{n}: slowest pattern of the 1.8 m wall in a uniform field {uniform_slowest(n) * 1e3:.2f} ms;"
                     f" alternating field at 1 kHz that gets in {tube_gain(BORE + WALL[n] / 2, WALL[n], SIG[n], 1e3) * 100:.2f} %")
    lines.append(f"cold shield alone, long tube {tube_time(*SHIELD[:3]) * 1e3:.0f} ms")
    save("h_response", lines)
    ap, tp = pre_emphasis(.05, 8e-3)
    dt = 1e-5
    t = [k * dt for k in range(4001)]
    plain = respond([1.0] * len(t), dt, .05, 8e-3)
    fixed = respond([1 + ap * math.exp(-u / tp) for u in t], dt, .05, 8e-3)
    wrong = respond([1 + ap * math.exp(-u / (1.1 * tp)) for u in t], dt, .05, 8e-3)
    save("i_compensation", [
        f"alpha 0.05, tau 8 ms: overshoot {ap:.4f}, time constant {tp * 1e3:.2f} ms",
        f"plain: start {plain[0]:.4f}, 1 ms {plain[100]:.4f}; compensated: largest error"
        f" {max(abs(x - 1) for x in fixed) * 100:.4f} %",
        f"time constant 10 % too long: largest error {max(abs(x - 1) for x in wrong) * 100:.3f} %",
        "exercise alpha 0.2, tau 5 ms: overshoot {:.3f}, {:.2f} ms".format(*[pre_emphasis(.2, 5e-3)[0], pre_emphasis(.2, 5e-3)[1] * 1e3]),
        "exercise alpha 0.04 and 0.015, tau 2 and 50 ms, step: " + ", ".join(
            f"{u} ms {1 - .04 * math.exp(-u / 2) - .015 * math.exp(-u / 50):.4f}" for u in (1, 5, 100)),
    ])
    rw, rl = .5e-3, .05
    ind = MU0 * rl * (math.log(8 * rl / rw) - 2)
    rdc = 2 * PI * rl / (SIG["copper"] * PI * rw**2)
    rows = [f"loop 5 cm, wire 1 mm: L = {ind * 1e6:.3f} uH, R_dc = {rdc * 1e3:.2f} mohm"]
    for f in (1e3, F_BENCH, F_CLIN):
        d = skin_depth(f, SIG["copper"])
        q = wire_ratio(rw, f, SIG["copper"])
        rows.append(f"{f / 1e6:8.3f} MHz: delta {d * 1e6:8.2f} um, a/2delta {rw / 2 / d:7.3f}, +1/4 {rw / 2 / d + .25:7.3f},"
                    f" exact {q:7.3f}, R = {q * rdc * 1e3:.2f} mohm, wL = {2 * PI * f * ind:.3f} ohm, Q = {2 * PI * f * ind / q / rdc:.0f},"
                    f" Rs = {1e3 / SIG['copper'] / d:.3f} mohm")
    rad = 20 * PI**2 * (2 * PI * rl * F_CLIN / C) ** 4
    rows.append(f"radiation at 127.7 MHz: {rad * 1e3:.0f} mohm, Q with it {2 * PI * F_CLIN * ind / (q * rdc + rad):.0f}")
    rows.append(f"silver 6.3e7 at 127.7 MHz: {skin_depth(F_CLIN, 6.3e7) * 1e6:.2f} um, Rs ratio {math.sqrt(58 / 63):.3f}")
    save("j_wire", rows)
    rows = []
    for f, (s, er) in MUSCLE.items():
        g = wave_number(f, s, er)
        rows.append(f"{f / 1e6:7.2f} MHz, layer 30 cm, centre/edge {abs(1 / cmath.cosh(g * .15)):.3f}; at 5 cm from centre"
                    f" {abs(cmath.cosh(g * .05) / cmath.cosh(g * .15)):.3f}")
    save("k_tissue", rows)
    save("x_examples", [
        "tube of water, 50 mT: along {:.2f} Hz, across {:.2f} Hz".format(hz(proton_shift(d_w, 0), .05), hz(proton_shift(d_w, .5), .05)),
        f"copper tube, radius 0.30 m, 1 mm, 20 C: {tube_time(.3, 1e-3, SIG['copper']) * 1e3:.2f} ms;"
        f" crossing {crossing_time(1e-3, SIG['copper']) * 1e6:.2f} us; 2 mm {tube_time(.3, 2e-3, SIG['copper']) * 1e3:.2f} ms",
        f"  1 ms after a step of a uniform field: {1 - math.exp(-1e-3 / tube_time(.3, 1e-3, SIG['copper'])):.3f}",
        f"steel tube radius 0.45, 6 mm: {tube_time(.45, 6e-3, SIG['steel']) * 1e3:.2f} ms",
        f"bench: aluminium tube radius 0.15 m, 2 mm: {tube_time(.15, 2e-3, SIG['aluminium']) * 1e3:.2f} ms",
        f"copper foil 35 um, tube radius 0.37: {tube_time(.37, 35e-6, SIG['copper']) * 1e3:.3f} ms;"
        f" delta at 127.7 MHz {skin_depth(F_CLIN, SIG['copper']) * 1e6:.2f} um -> {35e-6 / skin_depth(F_CLIN, SIG['copper']):.1f} delta,"
        f" exp(-) = {math.exp(-35e-6 / skin_depth(F_CLIN, SIG['copper'])):.4f}",
        f"foil at 2.129 MHz: {35e-6 / skin_depth(F_BENCH, SIG['copper']):.2f} delta",
        f"steel skin depth at 1 kHz {skin_depth(1e3, SIG['steel']) * 1e3:.1f} mm",
        f"white matter 127.7 MHz (0.342, 52.6): ratio {.342 / (2 * PI * F_CLIN * EPS0 * 52.6):.2f}, wavelength"
        f" {200 * PI / wave_number(F_CLIN, .342, 52.6).imag:.1f} cm, depth {100 / wave_number(F_CLIN, .342, 52.6).real:.1f} cm",
        f"air ball radius 1 cm, 3 T: 1 ppm at r = {(2 / 3 * d_a) ** (1 / 3):.2f} cm on the axis",
        f"Lorentz: sphere of water in air {proton_shift(d_w, 1 / 3):.3f} ppm",
    ])
    # curves
    ts = [k * .005 for k in range(0, 1001)]
    al, st = modes["aluminium"], modes["steel"]
    one = lambda m, u: during(m, u / 1e3) if u / 1e3 < RAMP else fraction(m, u / 1e3 - RAMP)  # noqa: E731
    write_csv("ch08-response.csv", ("t", "command", "aluminium", "steel"),
              [(u, min(1, u / 1e3 / RAMP), one(al, u), one(st, u)) for u in ts[::4] + [5.0]])
    t_al, t_st = tube_time(BORE + 2.5e-3, 5e-3, SIG["aluminium"]), tube_time(BORE + 1.5e-3, 3e-3, SIG["steel"])
    write_csv("ch08-tube.csv", ("t", "aluminium", "steel"),
              [(u, 1 - math.exp(-u / 1e3 / t_al), 1 - math.exp(-u / 1e3 / t_st)) for u in np.linspace(0, 100, 201)])
    write_csv("ch08-skin.csv", ("x", "envelope", "t0", "t1"),
              [(x, math.exp(-x), math.exp(-x) * math.cos(-x), math.exp(-x) * math.cos(PI / 4 - x))
               for x in np.linspace(0, 5, 101)])
    write_csv("ch08-pre.csv", ("t", "command", "plain", "fixed"),
              [(k * dt * 1e3, 1 + ap * math.exp(-k * dt / tp), plain[k], fixed[k]) for k in range(0, 3001, 25)])
    write_csv("ch08-wire.csv", ("x", "ratio", "limit"),
              [(x, wire_ratio(x * 1e-3, 1 / (PI * MU0 * SIG["copper"] * 1e-6), SIG["copper"]), max(1, x / 2 + .25))
               for x in np.linspace(.02, 8, 134)])
    gs = [wave_number(f, *p) for f, p in MUSCLE.items()]
    write_csv("ch08-tissue.csv", ("x", "bench", "low", "clinical", "seven"),
              [(x, *(abs(cmath.cosh(g * x / 100) / cmath.cosh(g * .15)) for g in gs)) for x in np.linspace(-15, 15, 121)])
    for name, level in (("p1", 1.), ("p02", .2), ("m05", -.5), ("m01", -.1)):
        pts = []
        for q in np.linspace(0, 360, 361):
            u = math.radians(q)
            v = d_a / 3 * (3 * math.cos(u) ** 2 - 1) / level
            r = v ** (1 / 3) if v > 0 else 0
            pts.append((r * math.sin(u), r * math.cos(u)) if r > 1 else (math.nan, math.nan))
        write_csv(f"ch08-ball-{name}.csv", ("x", "z"), pts)
    write_csv("ch08-muscle.csv", ("f", "ratio"),    # Cole-Cole parameters of muscle, evaluated by the expert review
              [(2.13, 6.05), (3, 6.52), (5, 6.88), (7, 6.83), (10, 6.49), (20, 5.22), (40, 3.64), (63.9, 2.68), (127.7, 1.59), (298, .80)])
    publish("ch08", {
        "gradient_fraction_steel_and_cold_shield": _rec(round(fraction(with_shield("steel"), 1e-3), 4), "", "1 ms after the ramp, steel wall 3 mm and a cold aluminium shield (0.48 m, 3 mm, 250 MS/m, 1.7 m) behind it"),
        "copper_skin_depth_bench": _rec(round(skin_depth(F_BENCH, SIG["copper"]), 9), "m", "annealed copper, 58 MS/m, 2.129 MHz"),
        "copper_skin_depth_clinical": _rec(round(skin_depth(F_CLIN, SIG["copper"]), 9), "m", "annealed copper, 58 MS/m, 127.7 MHz"),
        "tube_time_aluminium": _rec(round(t_al, 6), "s", "long tube, radius 0.45 m, wall 5 mm, 25 MS/m, uniform axial field"),
        "tube_time_steel": _rec(round(t_st, 7), "s", "long tube, radius 0.45 m, wall 3 mm, type 304, uniform axial field"),
        "gradient_fraction_after_ramp_aluminium": _rec(round(fraction(al, 1e-3), 4), "", "1 ms after the ramp, unshielded z coil of radius 0.38 m, aluminium wall 5 mm"),
        "gradient_fraction_after_ramp_steel": _rec(round(fraction(st, 1e-3), 4), "", "1 ms after the ramp, unshielded z coil of radius 0.38 m, steel wall 3 mm"),
        "air_ball_shift_pole_clinical": _rec(round(hz(2 / 3 * d_a), 1), "Hz", "air ball in tissue, on its surface along B0, 3 T"),
    })


if __name__ == "__main__":
    main()
