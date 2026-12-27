"""Chapter 12: relaxation, the Bloch equations, echoes, steady state and diffusion.
Run it to write every number and every plot of the chapter:

    python companion/ch12/relax.py

Sign convention of the book: dM/dt = gamma M x B, so Mxy turns as exp(-i w t).
Times are in seconds, offsets in Hz, magnetization in units of M0.
"""
from __future__ import annotations

import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import ROOT, constant, publish, read, write_csv, write_output  # noqa: E402
from ch11 import nmr  # noqa: E402

TWO_PI = 2 * math.pi
GAMMA, HBAR, MU0 = nmr.GAMMA, nmr.HBAR, nmr.MU0
GBAR = GAMMA / TWO_PI
T_WATER = 3.0                      # s, T1 = T2 of oxygen-free water, rounded (A-240)
INHOM = 10e-6                      # half width of the bench field over the ball (A-241)
D_20, D_37, D_WM = 2.02e-9, 3.0e-9, 0.70e-9        # m^2/s
R_HH, TAU_HH = 154.1e-12, 2.16e-12                 # m, s: paschek2024water
# T1 (ms) of facts/physics-clinical.md, section 1.1, at these fields (T)
T1_TABLE = {"wm": {0.05: 290, 0.55: 490, 1.5: 650, 3: 840, 7: 1150},
            "gm": {0.05: 330, 0.55: 720, 1.5: 1100, 3: 1330, 7: 1900},
            "csf": {0.05: 3700, 0.55: 4300, 1.5: 4300, 3: 4300, 7: 4300},
            "fat": {0.05: 130, 0.55: 190, 1.5: 290, 3: 380, 7: 580}}


def mz_free(t, t1, start):
    """Longitudinal magnetization a time t after it had the value `start`."""
    return 1 + (start - 1) * math.exp(-t / t1)


def rate_sum(*times):
    return 1 / sum(1 / t for t in times)


# [start: step]
def free_step(m, dt, offset, t1, t2):
    """Exact solution over any time dt without RF: turn about z, shrink, regrow.
    m = (Mxy as a complex number, Mz); works on arrays of offsets too."""
    mxy, mz = m
    mxy = mxy * np.exp(-1j * TWO_PI * offset * dt - dt / t2)
    return mxy, 1 + (mz - 1) * math.exp(-dt / t1)


def hard_pulse(m, angle, phase=0.0):
    """Turn M by `angle` about the axis at `phase` from x' in the transverse plane."""
    mxy, mz = m
    u = mxy * np.exp(-1j * phase)                  # axis of the pulse becomes x'
    y, z = u.imag, mz
    c, s = math.cos(angle), math.sin(angle)
    return (u.real + 1j * (c * y + s * z)) * np.exp(1j * phase), c * z - s * y
# [end: step]


def derivative(m, bx, offset, t1, t2):
    """Right side of the Bloch equations in the rotating frame; bx = gamma B1 (rad/s)."""
    w = TWO_PI * offset
    x, y, z = m
    return np.array([w * y - x / t2, -w * x + bx * z - y / t2, -bx * y - (z - 1) / t1])


def runge_kutta(m, bx, offset, t1, t2, time, steps):
    """Second route: the equations themselves, stepped without any formula."""
    m, h = np.array(m, float), time / steps
    f = lambda v: derivative(v, bx, offset, t1, t2)  # noqa: E731
    for _ in range(steps):
        a = f(m)
        b = f(m + h / 2 * a)
        c = f(m + h / 2 * b)
        m = m + h / 6 * (a + 2 * b + 2 * c + f(m + h * c))
    return m


def matrix_solution(m, bx, offset, t1, t2, time):
    """M(t) = exp(At) (M(0) - Mss) + Mss with the eigenvectors of A."""
    w = TWO_PI * offset
    a = np.array([[-1 / t2, w, 0], [-w, -1 / t2, bx], [0, -bx, -1 / t1]])
    mss = -np.linalg.solve(a, np.array([0, 0, 1 / t1]))
    lam, v = np.linalg.eig(a)
    e = (v * np.exp(lam * time)) @ np.linalg.inv(v)
    return (e @ (np.array(m) - mss) + mss).real, mss, lam


def lorentz_offsets(half_width, n=20001):
    """n offsets (Hz) that share a Lorentzian distribution equally."""
    u = (np.arange(n) + 0.5) / n
    return half_width * np.tan(math.pi * (u - 0.5))


def echo_run(times, tau, offsets, t1, t2, angle=math.pi):
    """|sum| of all isochromats after 90(x), then `angle`(y) at tau."""
    start = hard_pulse((np.zeros(len(offsets), complex), np.ones(len(offsets))), math.pi / 2)
    turned = hard_pulse(free_step(start, tau, offsets, t1, t2), angle, math.pi / 2)
    out = []
    for t in times:
        m = free_step(start, t, offsets, t1, t2) if t < tau else \
            free_step(turned, t - tau, offsets, t1, t2)
        out.append(abs(m[0].mean()))
    return out


def train(count, tau, offsets, t1, t2, angle, phase):
    """Echo amplitudes after 90(x) and `count` refocusing pulses at tau, 3 tau, ..."""
    m = hard_pulse((np.zeros(len(offsets), complex), np.ones(len(offsets))), math.pi / 2)
    out = []
    for _ in range(count):
        m = free_step(m, tau, offsets, t1, t2)
        m = hard_pulse(m, angle, phase)
        m = free_step(m, tau, offsets, t1, t2)
        out.append(m[0].mean())
    return out


def ernst(tr, t1):
    return math.acos(math.exp(-tr / t1))


def spoiled(angle, tr, t1):
    """Transverse magnetization right after each pulse in the steady state."""
    e1 = math.exp(-tr / t1)
    return math.sin(angle) * (1 - e1) / (1 - e1 * math.cos(angle))


def pulses(part, factor):
    """Smallest whole number of pulses that brings the distance down to `part`."""
    return math.ceil(math.log(part) / math.log(factor))


def approach(angle, tr, t1, count):
    """Mz just before pulse 1, 2, ... by applying pulse and recovery one after another."""
    m, out = 1.0, []
    for _ in range(count):
        out.append(m)
        m = mz_free(tr, t1, m * math.cos(angle))
    return out


# [start: bpp]
def dipolar_rates(w0, tau, r=R_HH):
    """1/T1 and 1/T2 (1/s) of two protons at distance r that tumble with one tau."""
    c = 0.3 * (MU0 / (4 * math.pi) * GAMMA**2 * HBAR / r**3) ** 2
    j = lambda w: tau / (1 + (w * tau) ** 2)  # noqa: E731
    return c * (j(w0) + 4 * j(2 * w0)), c / 2 * (3 * j(0) + 5 * j(w0) + 2 * j(2 * w0))
# [end: bpp]


def t1_minimum():
    """u = w0 tau with the largest 1/T1: bisection of the derivative."""
    f = lambda u: (1 - u**2) / (1 + u**2) ** 2 + 4 * (1 - 4 * u**2) / (1 + 4 * u**2) ** 2  # noqa: E731
    lo, hi = 0.3, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if f(mid) > 0 else (lo, mid)
    return lo


def b_pair(g, delta, sep):
    """Stejskal-Tanner b (s/m^2) of two rectangular pulses."""
    return (GAMMA * g * delta) ** 2 * (sep - delta / 3)


def b_numeric(gradient, end, n=20000):
    """Second route: b = integral of (gamma * integral of G)^2, midpoint sums."""
    dt = end / n
    g = np.array([gradient((k + 0.5) * dt) for k in range(n)])
    k_mid = GAMMA * (np.cumsum(g) - g / 2) * dt
    return float(np.sum(k_mid**2) * dt)


def pair_profile(g, delta, sep):
    return lambda t: g if t < delta else (-g if sep <= t < sep + delta else 0.0)


def random_walk(gradient, end, d, particles=100000, steps=250, seed=12):
    """Third route: molecules that take random steps; mean of exp(-i phase)."""
    rng = np.random.default_rng(seed)
    dt, x, phase = end / steps, np.zeros(particles), np.zeros(particles)
    for k in range(steps):
        step = rng.normal(0, math.sqrt(2 * d * dt), particles)
        phase += GAMMA * gradient((k + 0.5) * dt) * (x + step / 2) * dt
        x += step
    return abs(np.exp(-1j * phase).mean())


def main() -> None:
    e = math.exp
    b0, b3 = constant("bench_field"), constant("clinical_field")
    f0 = read("ch11", "larmor_frequency_bench")
    v0 = 1e6 * nmr.loop_voltage(b0, read("ch11", "magnetization_water_bench_room"))
    half = INHOM * f0
    t2p = 1 / (TWO_PI * half)
    t2s = rate_sum(T_WATER, t2p)
    off = lorentz_offsets(half)

    write_output(__file__, "a_longitudinal", [
        f"voltage right after the pulse {v0:.4f} uV; T1 of the water {T_WATER} s",
        f"Mz 0.1 s after 90 deg: {mz_free(0.1, T_WATER, 0):.4f};"
        f" second 90 deg pulse gives {v0 * mz_free(0.1, T_WATER, 0):.4f} uV",
        *[f"  after {n} T1: distance left {e(-n):.4f}, Mz {1 - e(-n):.4f}" for n in (1, 2, 3, 5)],
        f"95 % after {math.log(20):.3f} T1 = {T_WATER * math.log(20):.2f} s;"
        f" 99 % after {math.log(100):.3f} T1 = {T_WATER * math.log(100):.2f} s",
        f"white matter 3 T: 95 % after {840 * math.log(20):.0f} ms",
    ])
    write_output(__file__, "b_transverse", [
        *[f"  after {n} T2: Mxy left {e(-n):.4f}" for n in (1, 2, 3, 5)],
        f"water, 0.1 s: {e(-0.1 / T_WATER):.4f}",
        f"white matter 3 T (T2 70 ms): 50 ms {e(-50 / 70):.3f}; 100 ms {e(-100 / 70):.3f};"
        f" Mz after 100 ms {1 - e(-100 / 840):.3f}, after 350 ms {1 - e(-350 / 840):.3f}",
        f"white matter: 1/T2 = {1 / 0.07:.2f}, 1/(2 T1) = {1 / 1.68:.3f} 1/s, share {0.07 / 1.68:.3f}",
        f"local field of a neighbour proton: {1e3 * MU0 / (4 * math.pi) * GAMMA * HBAR / 2 / R_HH**3:.3f} mT",
    ])

    # Bloch equations: length, second route, relaxation during a pulse
    w1 = TWO_PI / 4 / 2e-3
    exact, mss, lam = matrix_solution((0, 0, 1), w1, 0, 0.84, 0.07, 2e-3)
    rk = runge_kutta((0, 0, 1), w1, 0, 0.84, 0.07, 2e-3, 2000)
    free = free_step((1.0, 0.0), 0.1, 20.0, 0.84, 0.07)
    rkf = runge_kutta((1, 0, 0), 0, 20.0, 0.84, 0.07, 0.1, 4000)
    lens = [math.hypot(e(-t / 0.07), 1 - e(-t / 0.84)) for t in np.arange(0, 3, 0.001)]
    write_output(__file__, "c_bloch", [
        f"length of M in white matter: smallest {min(lens):.3f} at {np.argmin(lens)} ms",
        f"free, 20 Hz, 100 ms: formula {free[0].real:+.5f} {free[0].imag:+.5f} {free[1]:.5f}",
        f"                   stepped {rkf[0]:+.5f} {rkf[1]:+.5f} {rkf[2]:.5f}",
        f"2 ms pulse, nominal 90 deg, white matter: My {exact[1]:.4f}, Mz {exact[2]:+.4f};"
        f" stepped My {rk[1]:.4f}, Mz {rk[2]:+.4f}",
        f"  exp(-tp/T2) = {e(-2 / 70):.4f}; exp(-tp/2 (1/T1+1/T2)) = {e(-1 / 70 - 1 / 840):.4f}",
        f"  steady state under the pulse {mss[0]:.4f} {mss[1]:.4f} {mss[2]:.6f}; eigenvalues"
        f" {', '.join(f'{x:.2f}' for x in lam)}",
        f"T2 = 0.45 ms (compact bone), same pulse: My {matrix_solution((0, 0, 1), w1, 0, .84, 4.5e-4, 2e-3)[0][1]:.3f}",
    ])

    numeric = abs(free_step((np.ones(len(off), complex), 0.0), 0.02, off, 3, 3)[0].mean())
    sig = TWO_PI * 21.29
    write_output(__file__, "d_t2star", [
        f"half width {half:.2f} Hz of {f0} Hz; T2' = {1e3 * t2p:.3f} ms; T2* = {1e3 * t2s:.3f} ms",
        f"line width 1/(pi T2*) = {1 / math.pi / t2s:.2f} Hz",
        *[f"  t = {t:3.0f} ms: factor {e(-t / 1e3 / t2s):.3e}, {v0 * e(-t / 1e3 / t2s):.3e} uV"
          for t in (10, 20, 40, 100)],
        f"  one tenth after {1e3 * t2s * math.log(10):.1f} ms;"
        f" turns of a +-half-width isochromat in 20 ms: {half * 0.02:.2f}",
        f"sum of {len(off)} isochromats, 20 ms: {numeric:.4f}; formula {e(-0.02 / t2s):.4f}",
        f"white matter 3 T: T2 70, T2* 46: T2' = {1 / (1 / 46 - 1 / 70):.0f} ms, half width"
        f" {1e3 * (1 / 46 - 1 / 70) / TWO_PI:.2f} Hz = {1e3 * (1 / 46 - 1 / 70) / TWO_PI / 127.73:.3f} ppm",
        f"0.1 ppm at 3 T, T2 70: half width {12.77:.2f} Hz, T2' {1e3 / TWO_PI / 12.773:.2f} ms,"
        f" T2* {rate_sum(70, 1e3 / TWO_PI / 12.773):.2f} ms",
        f"Gauss with s.d. 21.29 Hz: 5 ms {e(-(sig * 5e-3)**2 / 2):.3f}, 20 ms {e(-(sig * 0.02)**2 / 2):.4f};"
        f" Lorentz: {e(-5e-3 / t2p):.3f}, {e(-0.02 / t2p):.4f}",
    ])

    s100, s95 = echo_run([0.1, 0.095], 0.05, off, T_WATER, T_WATER)
    r100, = echo_run([0.1], 0.05, off, T_WATER, T_WATER, math.radians(150))
    write_output(__file__, "e_echo", [
        f"echo at 100 ms: {s100:.4f} (isochromats), {e(-0.1 / T_WATER):.4f} (formula);"
        f" voltage {v0 * e(-0.1 / T_WATER):.4f} uV",
        f"5 ms before the echo: {s95:.4f}; formula {e(-0.095 / 3 - 0.005 / t2p):.4f}",
        f"without 180 deg: {v0 * 1e6 * e(-0.1 / t2s):.2f} pV",
        f"second 90 deg instead: {v0 * mz_free(0.1, T_WATER, 0):.4f} uV; ratio"
        f" {e(-0.1 / 3) / mz_free(0.1, 3, 0):.1f}",
        f"refocusing by 150 deg only: {r100:.4f}; sin^2(75 deg) x decay"
        f" {math.sin(math.radians(75))**2 * e(-0.1 / 3):.4f}",
        f"white matter 3 T, 80 ms: spin echo {e(-80 / 70):.3f}; without 180 {e(-80 / 46):.3f}",
    ])

    ang = math.radians(171)
    few = lorentz_offsets(half, 4001)
    cp = [abs(z) for z in train(24, 0.005, few, T_WATER, T_WATER, ang, 0.0)]
    mg = [abs(z) for z in train(24, 0.005, few, T_WATER, T_WATER, ang, math.pi / 2)]
    write_output(__file__, "f_train", [
        "171 deg instead of 180, echoes every 10 ms (T1 = T2 = 3 s, T2' = 7.5 ms)",
        "echo   same phase (CP)   phase shifted (CPMG)    exp(-t/T2)",
        *[f"{n:4d} {cp[n - 1]:14.3f} {mg[n - 1]:18.3f} {e(-0.01 * n / 3):18.3f}" for n in (1, 2, 5, 10, 15, 20, 24)],
        f"CP is smallest at echo {min(range(24), key=lambda k: cp[k]) + 1} and grows again to {max(cp[13:]):.2f}",
    ])

    tr, tm = 0.010, 0.84
    tis = (("white", 840), ("grey", 1330))
    a_e = ernst(10, 840)
    contrast = {}
    for name, mw, mg0 in (("equal M0", 1, 1), ("M0 as water content 0.70, 0.82", .70, .82)):
        d = lambda a: mw * spoiled(a, 10, 840) - mg0 * spoiled(a, 10, 1330)  # noqa: B023,E731
        top = max((math.radians(k / 100) for k in range(1, 9000)), key=d)
        contrast[name] = (f"{name}: at the Ernst angle of white difference {d(a_e) / mw / spoiled(a_e, 10, 840):.3f}"
                          f" of white, {d(a_e) / d(top):.3f} of the largest, which is at {math.degrees(top):.1f} deg;"
                          f" there white {spoiled(top, 10, 840):.4f} ({spoiled(top, 10, 840) / spoiled(a_e, 10, 840):.3f}),"
                          f" grey {spoiled(top, 10, 1330):.4f}")
    ap = approach(math.radians(15), tr, tm, 400)
    ss = ap[-1]
    write_output(__file__, "h_steady", [
        f"bench, 90 deg every 0.1 s: Mz before each later pulse {approach(math.pi / 2, .1, 3, 9)[-1]:.4f}",
        *[f"{n} 3 T, TR 10 ms: E1 {e(-10 / t):.5f}, Ernst {math.degrees(ernst(10, t)):.2f} deg,"
          f" small-angle {math.degrees(math.sqrt(20 / t)):.2f}, S {spoiled(ernst(10, t), 10, t):.4f},"
          f" S(90) {spoiled(math.pi / 2, 10, t):.4f}" for n, t in tis],
        f"15 deg, white: Mz steady {ss:.4f} = {(1 - e(-10 / 840)) / (1 - e(-10 / 840) * math.cos(math.radians(15))):.4f};"
        f" a = {e(-10 / 840) * math.cos(math.radians(15)):.5f};"
        f" 1/e after {-1 / math.log(e(-10 / 840) * math.cos(math.radians(15))):.1f} pulses,"
        f" 1 % after {math.log(.01) / math.log(e(-10 / 840) * math.cos(math.radians(15))):.0f}",
        f"white {spoiled(a_e, 10, 840):.4f}, grey {spoiled(a_e, 10, 1330):.4f} at the Ernst angle of white",
        *contrast.values(),
        "TR (ms)   E1     Ernst    S      S/sqrt(TR) x sqrt(2 T1), T1 = 840 ms",
        *[f"{x:5d} {e(-x / 840):9.4f} {math.degrees(ernst(x, 840)):7.1f} {spoiled(ernst(x, 840), x, 840):8.4f}"
          f" {spoiled(ernst(x, 840), x, 840) * math.sqrt(1680 / x):9.3f}" for x in (5, 10, 50, 200, 2000)],
    ])
    write_output(__file__, "g_inversion", [
        *[f"{n}: null {t * math.log(2):.0f} ms" for n, t in
          (("water", 3000), ("CSF", 4300), ("fat 0.55 T", 190), ("fat 1.5 T", 290), ("fat 3 T", 380),
           ("white 3 T", 840), ("grey 3 T", 1330))],
        f"at the CSF null: white {mz_free(4300 * math.log(2), 840, -1):.3f}, grey {mz_free(4300 * math.log(2), 1330, -1):.3f}",
        f"CSF with TR 9 s: null {4300 * math.log(2 / (1 + e(-9000 / 4300))):.0f} ms",
        f"inversion only to -0.9: factor ln(1.9) = {math.log(1.9):.3f}",
        f"TI 600 ms, 3 T: white {mz_free(600, 840, -1):+.3f}, grey {mz_free(600, 1330, -1):+.3f}, fat {mz_free(600, 380, -1):+.3f}",
        f"|M| pair: white at 500 {mz_free(500, 840, -1):+.3f}; same size at"
        f" {840 * math.log(2 / (1 - abs(mz_free(500, 840, -1)))):.0f} ms",
    ])

    u = t1_minimum()
    w0, w3 = TWO_PI * GBAR * b0, TWO_PI * GBAR * b3
    loc = MU0 / (4 * math.pi) * GAMMA * HBAR / 2 / R_HH**3
    r1, r2 = dipolar_rates(w0, TAU_HH)
    write_output(__file__, "i_motion", [
        f"field of the partner {1e3 * loc:.3f} mT; gamma B = {GAMMA * loc:.3e} rad/s;"
        f" frozen: 1 rad after {1e6 / (GAMMA * loc):.1f} us",
        f"step angle {GAMMA * loc * TAU_HH:.2e} rad; 1 rad after {1 / ((GAMMA * loc)**2 * TAU_HH):.0f} s",
        f"pair of one molecule, tau 2.16 ps: 1/T1 = {r1:.4f}, 1/T2 = {r2:.4f} 1/s; T1 {1 / r1:.2f} s;"
        f" at 3 T 1/T1 {dipolar_rates(w3, TAU_HH)[0]:.4f}",
        "measured, 298 K: 0.280 1/s, about one half from the partner in the molecule",
        f"minimum of T1 at w0 tau = {u:.4f}: 50 mT {1e9 * u / w0:.1f} ns, 1.5 T {2e9 * u / w3:.2f} ns, 3 T {1e9 * u / w3:.3f} ns",
        f"  T1 there: 50 mT {1e3 / dipolar_rates(w0, u / w0)[0]:.2f} ms, 3 T {1e3 / dipolar_rates(w3, u / w3)[0]:.1f} ms;"
        f" T1/T2 {dipolar_rates(w0, u / w0)[1] / dipolar_rates(w0, u / w0)[0]:.3f}",
        "tau        T1, T2 at 50 mT (s)        T1, T2 at 3 T (s)",
        *[f"{t:.0e}  " + "  ".join(f"{1 / x:.3e}" for x in (*dipolar_rates(w0, t), *dipolar_rates(w3, t)))
          for t in (1e-12, 1e-10, 1e-9, 1e-8, 1e-7, 1e-6)],
        f"activation energy from T1 of water 0 and 25 C (1.59, 3.37 s):"
        f" {8.314 * math.log(3.37 / 1.59) / (1 / 273.15 - 1 / 298.15) / 1e3:.1f} kJ/mol;"
        f" predicted at 35 C {3.37 * e(math.log(3.37 / 1.59) / (1 / 273.15 - 1 / 298.15) * (1 / 298.15 - 1 / 308.15)):.2f} s (4.30 measured)",
        f"old exercise: tau0 = 1 ps, Ea = 18 kJ/mol gives tau(310 K) = {e(18000 / 8.314 / 310):.0f} ps",
    ])
    slope = lambda k, a, b: math.log(T1_TABLE[k][b] / T1_TABLE[k][a]) / math.log(b / a)  # noqa: E731
    write_output(__file__, "j_tissue", [
        "exponent of T1 against field, 0.55 to 7 T: "
        + ", ".join(f"{k} {slope(k, 0.55, 7):.2f}" for k in T1_TABLE),
        f"white matter law 0.583 B^0.382: 3 T {583 * 3**.382:.0f}, 0.064 T {583 * .064**.382:.0f} ms",
        f"grey - white: 50 mT {330 / 290 - 1:.3f}, 3 T {1330 / 840 - 1:.3f} of white;"
        f" 50 mT to 3 T: field x 60, white x {840 / 290:.2f}",
        f"blood 22 ms per degree of 1650: {22 / 16.5:.2f} % per degree",
        f"best contrast after 90 deg, 50 mT: t = {math.log(330 / 290) / (1 / 290 - 1 / 330):.0f} ms, difference"
        f" {max(e(-t / 330) - e(-t / 290) for t in range(1, 3000)):.3f};"
        f" 3 T: t = {math.log(1330 / 840) / (1 / 840 - 1 / 1330):.0f} ms,"
        f" {max(e(-t / 1330) - e(-t / 840) for t in range(1, 5000)):.3f}",
    ])

    te, g = 0.1, 0.010
    b_c = GAMMA**2 * g**2 * te**3 / 12
    prof = lambda t: g if t < te / 2 else -g  # noqa: E731
    b_ball = GAMMA**2 * (INHOM * b0 / 0.01) ** 2 * te**3 / 12
    write_output(__file__, "k_diffusion", [
        f"rms displacement of water at 20 C in 0.1 s: {1e6 * math.sqrt(2 * D_20 * te):.1f} um; in 1 s"
        f" {1e6 * math.sqrt(2 * D_20):.0f} um; across 1 cm: {0.01**2 / 2 / D_20 / 3600:.1f} h",
        f"gradient 10 mT/m, echo at 100 ms: b = {b_c * 1e-6:.1f} s/mm^2 (integral {b_numeric(prof, te) * 1e-6:.1f})",
        f"  factor exp(-bD) = {e(-b_c * D_20):.4f}; random walk {random_walk(prof, te, D_20):.4f}",
        f"  frequency difference over 20 um: {GBAR * g * 20e-6:.2f} Hz",
        f"field of the ball, 0.5 uT over 1 cm: b = {b_ball * 1e-6:.4f} s/mm^2, loss {b_ball * D_20:.1e}",
        f"echo at 50 ms: factor {e(-b_c / 8 * D_20):.3f}",
    ])
    b1 = b_pair(0.04, 0.02, 0.03)
    pp = pair_profile(0.04, 0.02, 0.03)
    write_output(__file__, "l_pair", [
        f"40 mT/m, 20 ms, 30 ms: b = {b1 * 1e-6:.1f} s/mm^2 (integral {b_numeric(pp, .05) * 1e-6:.1f});"
        f" gamma G delta / 2 pi = {GBAR * 0.04 * 0.02:.0f} turns/m, one turn in {1e6 / (GBAR * 0.04 * 0.02):.1f} um",
        f"  white matter 0.70e-3: {e(-b1 * D_WM):.3f} (random walk {random_walk(pp, .05, D_WM):.3f});"
        f" free water 37 C: {e(-b1 * D_37):.4f} (random walk {random_walk(pp, .05, D_37):.4f})",
        f"  stroke example 0.50e-3: {e(-b1 * .5e-9):.3f}; ratio to 0.70: {e(b1 * .2e-9):.3f}",
        f"  moving 0.1 mm/s for 30 ms: phase {360 * GBAR * .04 * .02 * 1e-4 * .03:.1f} deg",
    ])

    # exercises and examples
    gap = 0.010
    def shortest(gmax, b=1e9):
        lo, hi = 1e-3, 0.1
        for _ in range(60):
            mid = (lo + hi) / 2
            lo, hi = (mid, hi) if b_pair(gmax, mid, mid + gap) < b else (lo, mid)
        return lo
    a20, a40 = (e(-5 / 1330) * math.cos(math.radians(x)) for x in (20, 40))
    d1, d2 = shortest(.045), shortest(.080)
    b_x = b_pair(.03, .015, .04)
    sys2 = np.linalg.eigvals(np.array([[-1 - 2, 18], [2, -1 - 18]]))
    write_output(__file__, "x_exercises", [
        f"muscle 3 T (1250, 29): 50 ms {e(-50 / 29):.3f}; 95 % after {1250 * math.log(20):.0f} ms",
        f"water length minimum {min(math.hypot(x, 1 - x) for x in np.linspace(0, 1, 1001)):.4f} at {3 * math.log(2):.2f} s",
        f"0.05 ppm: 3 T half width {.05 * 127.732:.2f} Hz T2' {1e3 / TWO_PI / (.05 * 127.732):.1f} T2* {rate_sum(70, 1e3 / TWO_PI / (.05 * 127.732)):.1f};"
        f" 1.5 T {.05 * 63.866:.2f} Hz {1e3 / TWO_PI / (.05 * 63.866):.1f} {rate_sum(80, 1e3 / TWO_PI / (.05 * 63.866)):.1f} ms",
        f"20 deg, TR 5, T1 1330: a {a20:.5f}, 2 % after {pulses(.02, a20)} pulses"
        f" = {5 * pulses(.02, a20)} ms; 40 deg: a {a40:.5f}, {pulses(.02, a40)}",
        f"30 mT/m, 15, 40 ms: b {b_x * 1e-6:.0f}; free water {e(-b_x * D_37):.3f}, white {e(-b_x * D_WM):.3f}",
        f"b = 1000, gap 10 ms: 45 mT/m delta {1e3 * d1:.1f} ms, echo {1e3 * (2 * d1 + gap):.1f} ms;"
        f" 80 mT/m {1e3 * d2:.1f}, {1e3 * (2 * d2 + gap):.1f} ms; gain {e((2 * d1 - 2 * d2) / .07):.2f}",
        f"two pools k = 2 and 18 1/s, T1 = 1 s: rates {sorted(-sys2.real)}",
        f"fat 1.5 T example: null {290 * math.log(2):.0f}; at that time white {mz_free(290 * math.log(2), 650, -1):+.3f},"
        f" grey {mz_free(290 * math.log(2), 1100, -1):+.3f}",
        f"liver 1.5 T, 0.55 T (T2 46, 65; T2* 31, 43): T2' {1 / (1 / 31 - 1 / 46):.0f}, {1 / (1 / 43 - 1 / 65):.0f} ms;"
        f" 30 ms: {e(-30 / 46):.3f} {e(-30 / 31):.3f}; {e(-30 / 65):.3f} {e(-30 / 43):.3f}",
        f"20 mT/m, 60 ms constant gradient free water 37 C: b {GAMMA**2 * .02**2 * .06**3 / 12e6:.0f}, factor {e(-GAMMA**2 * .02**2 * .06**3 / 12 * D_37):.4f}",
        f"90 deg repeated: S/sqrt(TR) at 1.2564 T1 {(1 - e(-1.2564)) / math.sqrt(1.2564 * 3):.4f},"
        f" at 9 s {(1 - e(-3)) / 3:.4f} per sqrt(s); optimum"
        f" {max(range(1, 400), key=lambda k: (1 - e(-k / 100)) / math.sqrt(k / 100)) / 100} T1",
        f"liquid with tau 10 ns: 50 mT T1 {1e3 / dipolar_rates(w0, 1e-8)[0]:.2f} T2 {1e3 / dipolar_rates(w0, 1e-8)[1]:.2f} ms;"
        f" 3 T {1e3 / dipolar_rates(w3, 1e-8)[0]:.0f}, {1e3 / dipolar_rates(w3, 1e-8)[1]:.1f} ms",
        f"Euler limit, water, 21.3 Hz: {1e6 * 2 * 3 / (1 + (TWO_PI * 21.29 * 3)**2):.1f} us",
        f"1 ppm: T2* {1e3 * rate_sum(3, 1 / (TWO_PI * 2.129)):.1f} ms; Gauss 21.29 Hz: 1/e after"
        f" {1e3 * math.sqrt(2) / (TWO_PI * 21.29):.2f} ms",
        f"5 mT/m, 60 ms: b {GAMMA**2 * .005**2 * .06**3 / 12e6:.1f}, factor {e(-GAMMA**2 * .005**2 * .06**3 / 12 * D_37):.3f}",
    ])

    # the small lesion of the second half: T1 1300, T2 120 ms (A-245), white matter 840, 70 ms, equal M0
    ti = 4300 * math.log(2)
    flair = [abs(mz_free(ti, t1, -1)) * e(-80 / t2) for t1, t2 in ((1300, 120), (840, 70))]
    fast = [spoiled(math.radians(15), 10, t1) for t1 in (1300, 840)]
    write_output(__file__, "n_lesion", [
        f"image 1, TI {ti:.0f} ms, echo 80 ms: Mz lesion {mz_free(ti, 1300, -1):.3f}, white {mz_free(ti, 840, -1):.3f};"
        f" signal {flair[0]:.3f}, {flair[1]:.3f}, ratio {flair[0] / flair[1]:.2f}",
        f"image 2, 15 deg every 10 ms: lesion {fast[0]:.4f}, white {fast[1]:.4f}, ratio {fast[0] / fast[1]:.2f}",
        f"with more water in the lesion (x 0.82/0.70): ratios {flair[0] / flair[1] * .82 / .70:.2f}, {fast[0] / fast[1] * .82 / .70:.2f}",
    ])

    # ---- plots -------------------------------------------------------------
    write_csv("ch12-recovery.csv", ("t", "mz", "dist"),
              [(t, 1 - e(-t / 3), e(-t / 3)) for t in np.linspace(0, 15, 151)])
    rng = np.random.default_rng(5)
    walk = rng.normal(0, 1, (12, 3)).cumsum(axis=1)
    walk -= walk.mean(axis=0)
    for name, ph in (("0", np.zeros(12)), ("1", 0.75 * walk[:, 0]), ("2", 1.6 * walk[:, 2] / 1.4)):
        ph = ph + math.pi / 2
        s = np.exp(1j * ph).mean()
        write_csv(f"ch12-phases-{name}.csv", ("u", "v"), [(math.cos(p), math.sin(p)) for p in ph])
        write_csv(f"ch12-phases-sum-{name}.csv", ("u", "v"), [(s.real, s.imag)])
        print("phases", name, abs(s))
    write_csv("ch12-bloch.csv", ("t", "mxy", "mz", "len"),
              [(1e3 * t, e(-t / .07), 1 - e(-t / .84), math.hypot(e(-t / .07), 1 - e(-t / .84)))
               for t in np.concatenate([np.linspace(0, .3, 61), np.linspace(.32, 3, 68)])])
    write_csv("ch12-fid.csv", ("t", "si", "env", "t2"),
              [(1e3 * t, e(-t / t2s) * math.cos(TWO_PI * 200 * t), e(-t / t2s), e(-t / 3))
               for t in np.linspace(0, .04, 401)])
    times = np.concatenate([np.linspace(0, .0499, 60), np.linspace(.05, .13, 161)])
    write_csv("ch12-echo.csv", ("t", "s", "t2"),
              [(1e3 * t, s, e(-t / 3)) for t, s in zip(times, echo_run(times, .05, off, 3, 3))])
    write_csv("ch12-train.csv", ("n", "cp", "mg", "t2"),
              [(n + 1, cp[n], mg[n], e(-.01 * (n + 1) / 3)) for n in range(24)])
    write_csv("ch12-inversion.csv", ("t", "wm", "gm", "csf", "awm", "acsf"),
              [(t, *(mz_free(t, x, -1) for x in (840, 1330, 4300)), abs(mz_free(t, 840, -1)),
                abs(mz_free(t, 4300, -1))) for t in np.linspace(0, 6000, 241)])
    write_csv("ch12-ernst.csv", ("a", "wm", "gm"),
              [(a, spoiled(math.radians(a), 10, 840), spoiled(math.radians(a), 10, 1330))
               for a in np.linspace(0, 90, 181)])
    write_csv("ch12-approach.csv", ("n", "mz"), [(n + 1, ap[n]) for n in range(0, 151, 5)])
    e1, c15 = e(-10 / 840), math.cos(math.radians(15))
    saw, m = [], (1 - e1) / (1 - e1 * c15)
    for k in range(3):
        saw += [(10 * k, m)] + [(10 * k + t, mz_free(t, 840, m * c15)) for t in np.linspace(0, 10, 11)]
    write_csv("ch12-repeat.csv", ("t", "mz"), saw + [(30, m * c15)])
    write_csv("ch12-bpp.csv", ("tau", "t1l", "t2l", "t1h", "t2h"),
              [(t, *(1 / x for x in (*dipolar_rates(w0, t), *dipolar_rates(w3, t))))
               for t in np.logspace(-12, -5.5, 131)])
    for k, row in T1_TABLE.items():
        write_csv(f"ch12-tissue-{k}.csv", ("b", "t1"), list(row.items()))
    rng = np.random.default_rng(8)
    n = 200
    steps = rng.normal(0, math.sqrt(2 * D_20 * te / n), (n, 3))
    x = np.vstack([np.zeros(3), steps.cumsum(axis=0)]) * 1e6 + 30.0
    gs = np.array([g if k < n // 2 else -g for k in range(n)])
    phi = np.vstack([np.zeros(3), (gs[:, None] * (x[1:] + x[:-1]) / 2e6 * GBAR * te / n).cumsum(axis=0)])
    still = np.concatenate([[0], np.cumsum(gs * 30e-6 * GBAR * te / n)])
    write_csv("ch12-walk.csv", ("t", "x1", "x2", "x3", "p1", "p2", "p3", "still"),
              [(1e3 * k * te / n, *x[k], *(360 * phi[k]), 360 * still[k]) for k in range(n + 1)])
    print("final phases (deg)", 360 * phi[-1], "x", x[-1])

    rec = lambda v, u_, note: {"value": v, "unit": u_, "note": note, "tag": "computed",  # noqa: E731
                               "source": "companion/ch12/relax.py", "retrieved": "2026-12-24"}
    publish("ch12", {
        "water_t2star_bench": rec(float(f"{t2s:.4g}"), "s", "oxygen-free water ball, field half width 10 ppm"),
        "echo_voltage_bench_100ms": rec(float(f"{v0 * e(-.1 / 3):.4g}"), "uV", "one turn, 180 deg at 50 ms"),
        "t1_minimum_omega_tau": rec(round(u, 4), "", "single correlation time, two like spins 1/2"),
    })


if __name__ == "__main__":
    main()
