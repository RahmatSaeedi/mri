"""Chapter 11: nuclear magnetization, resonance and the rotating frame.
Run it to write every number and every plot of the chapter:

    python companion/ch11/nmr.py

Vectors are tuples (x, y, z). Sign convention of the book: dM/dt = gamma M x B, so a
positive gamma turns M clockwise about the field, seen from the tip of the field.
"""
from __future__ import annotations

import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import ROOT, constant, publish, write_output  # noqa: E402

HBAR, KB, NA = constant("planck_reduced"), constant("boltzmann"), constant("avogadro")
MU0, GAMMA = constant("vacuum_permeability"), constant("proton_gyromagnetic_ratio")
TWO_PI = 2 * math.pi
GBAR = GAMMA / TWO_PI                              # Hz/T
B0_BENCH, B0_CLIN = constant("bench_field"), constant("clinical_field")
T_ROOM, T_BODY = constant("room_temperature"), constant("body_temperature")
B1 = 20e-6                                         # T, rotating amplitude (A-220)
RADIUS = 0.01                                      # m, water ball (A-221)


# [start: equilibrium]
def polarization(b0, temperature, gamma=GAMMA):
    """Mean projection of a spin-1/2 on the field, as a fraction of its maximum."""
    return math.tanh(gamma * HBAR * b0 / (2 * KB * temperature))


def magnetization(b0, temperature, density):
    """Equilibrium magnetization (A/m) of `density` spins 1/2 per cubic metre."""
    return density * (GAMMA * HBAR / 2) * polarization(b0, temperature)
# [end: equilibrium]


def proton_density(mass_density):
    """Protons per cubic metre in hydrogen nuclei of water: two in each molecule."""
    return 2 * mass_density / constant("water_molar_mass") * NA


def curie(b0, temperature, density, spin=0.5, gamma=GAMMA):
    """High-temperature law for any spin quantum number."""
    return density * gamma**2 * HBAR**2 * spin * (spin + 1) * b0 / (3 * KB * temperature)


def mean_moment_by_levels(b0, temperature, spin, gamma=GAMMA):
    """Second route: Boltzmann sum over the 2I+1 levels, no expansion."""
    m = [-spin + k for k in range(int(2 * spin) + 1)]
    w = [math.exp(gamma * HBAR * q * b0 / (KB * temperature)) for q in m]
    return gamma * HBAR * sum(a * b for a, b in zip(m, w)) / sum(w)


def mean_cosine(p, rings=2000):
    """Mean of cos(theta) over all directions when the density of directions is
    (1 + 3 p cos(theta)) / (4 pi): summed over rings of equal width in theta."""
    top = bottom = 0.0
    for k in range(rings):
        th = (k + 0.5) * math.pi / rings
        w = math.sin(th) * (1 + 3 * p * math.cos(th))
        top += w * math.cos(th)
        bottom += w
    return top / bottom


# [start: rotate]
def rotate(m, axis, angle):
    """M after a time in which dM/dt = gamma M x B turns it by `angle` about `axis`
    (a unit vector along B): a rotation by -angle in the right-hand sense."""
    c, s = math.cos(angle), -math.sin(angle)
    d = sum(a * b for a, b in zip(axis, m)) * (1 - c)
    cross = (axis[1] * m[2] - axis[2] * m[1],
             axis[2] * m[0] - axis[0] * m[2],
             axis[0] * m[1] - axis[1] * m[0])
    return tuple(c * v + s * k + d * a for v, k, a in zip(m, cross, axis))
# [end: rotate]


def pulse(f1, offset, duration, m=(0.0, 0.0, 1.0)):
    """Rectangular pulse in the rotating frame. f1 = gamma B1 / 2 pi and
    offset = f0 - f, both in Hz; the RF field lies along x'."""
    f_eff = math.hypot(f1, offset)
    if f_eff == 0:
        return m
    return rotate(m, (f1 / f_eff, 0.0, offset / f_eff), TWO_PI * f_eff * duration)


def transverse(m):
    return math.hypot(m[0], m[1])


# [start: stepping]
def lab_run(b0, field_xy, duration, per_cycle=100, every=0):
    """Second route: the laboratory frame. In each short step the TOTAL field at the
    middle of the step is taken as constant and M turns about it. No rotating frame,
    no effective field. field_xy(t) gives (Bx, By) in tesla."""
    n = max(1, round(duration * GBAR * b0 * per_cycle))
    dt, m, path = duration / n, (0.0, 0.0, 1.0), [(0.0, (0.0, 0.0, 1.0))]
    for k in range(n):
        bx, by = field_xy((k + 0.5) * dt)
        b = math.sqrt(bx * bx + by * by + b0 * b0)
        m = rotate(m, (bx / b, by / b, b0 / b), GAMMA * b * dt)
        if every and (k + 1) % every == 0:
            path.append(((k + 1) * dt, m))
    return m, path
# [end: stepping]


def rotating_field(b1, f):
    """Turns clockwise seen from +z, like the magnetization."""
    return lambda t: (b1 * math.cos(TWO_PI * f * t), -b1 * math.sin(TWO_PI * f * t))


def linear_field(b1, f):
    """2 B1 cos(wt) along x: two rotating fields of amplitude B1."""
    return lambda t: (2 * b1 * math.cos(TWO_PI * f * t), 0.0)


def constant_field(b1):
    return lambda t: (b1, 0.0)


def sweep(f1, span, duration, steps=40000):
    """Adiabatic sweep: the offset falls linearly from +span/2 to -span/2 (Hz)."""
    m, dt = (0.0, 0.0, 1.0), duration / steps
    for k in range(steps):
        m = pulse(f1, span / 2 - span * (k + 0.5) / steps, dt, m)
    return m


def landau_zener_mz(f1, span, duration):
    """Mz after an endless linear sweep; rate = d(offset)/dt in rad/s^2."""
    rate = TWO_PI * span / duration
    return 2 * math.exp(-math.pi * (TWO_PI * f1) ** 2 / (2 * rate)) - 1


def loop_voltage(b0, m_transverse, radius=RADIUS):
    """Amplitude (V) in one turn around the equator of a uniformly magnetized ball:
    the field inside is (2/3) mu0 M, so the flux is that field times pi r^2."""
    return GAMMA * b0 * (2 / 3) * MU0 * m_transverse * math.pi * radius**2


def demodulate(f0, f_ref, phase, time, average):
    """I + iQ of cos(2 pi f0 t + phase): multiply by 2 cos and 2 sin of the reference
    and average over `average` seconds around `time`."""
    n, i, q = 20000, 0.0, 0.0
    for k in range(n):
        t = time + average * ((k + 0.5) / n - 0.5)
        s = math.cos(TWO_PI * f0 * t + phase)
        i += 2 * s * math.cos(TWO_PI * f_ref * t) / n
        q += 2 * s * math.sin(TWO_PI * f_ref * t) / n
    return complex(i, q)


def directions(p, count=110):
    """(x, z) of `count` directions spread over a sphere with density 1 + 3 p cos."""
    out = []
    for k in range(count):
        u = (k + 0.5) / count                      # fraction of directions below z
        if p:                                      # solve (1+z)/2 + 3p(z^2-1)/4 = u
            a, b, c = 0.75 * p, 0.5, 0.5 - 0.75 * p - u
            z = (-b + math.sqrt(b * b - 4 * a * c)) / (2 * a)
        else:
            z = 2 * u - 1
        phi = k * math.pi * (3 - math.sqrt(5))
        out.append((math.sqrt(max(0.0, 1 - z * z)) * math.cos(phi), z))
    return out


def write_csv(name, header, rows):
    folder = os.path.join(ROOT, "diagrams", "data")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, name), "w", encoding="utf-8", newline="") as fh:
        writer = csv.writer(fh, lineterminator="\n")
        writer.writerow(header)
        writer.writerows([[f"{v:.6g}" for v in row] for row in rows])


def main() -> None:
    n_room = proton_density(constant("water_density_293K"))
    n_body = proton_density(constant("water_density_310K"))
    f_bench, f_clin = GBAR * B0_BENCH, GBAR * B0_CLIN
    m_bench = magnetization(B0_BENCH, T_ROOM, n_room)
    m_clin = magnetization(B0_CLIN, T_BODY, n_body)
    f1 = GBAR * B1
    t90 = 1 / (4 * f1)

    muN, g = constant("nuclear_magneton"), constant("proton_g_factor")
    write_output(__file__, "a_moment", [
        f"gamma = g muN / hbar = {g * muN / HBAR:.6e} rad/s/T; CODATA {GAMMA:.6e}",
        f"gamma / 2 pi = {GBAR / 1e6:.4f} MHz/T",
        f"largest z component gamma hbar / 2 = {GAMMA * HBAR / 2:.4e} J/T",
        f"muN / muB = 1/{constant('bohr_magneton') / muN:.1f};"
        f" electron / proton moment = {constant('electron_proton_moment_ratio'):.1f}",
        "nucleus  frequency ratio   MHz/T   receptivity from g^3 I(I+1) abundance",
        *[f"{name:7s}  {xi:.6f}   {xi * GBAR / 1e6:8.3f}   {xi**3 * i * (i + 1) / 0.75 * ab:.3e}"
          for name, xi, i, ab in NUCLEI],
    ])
    write_output(__file__, "b_precession", [
        "field (T)   frequency (MHz)",
        *[f"{b:8.3f}   {GBAR * b / 1e6:10.3f}" for b in (50e-6, 0.05, 0.064, 0.55, 1.5, 3, 7, 11.7)],
        f"one turn at 50 mT: {1e9 / f_bench:.1f} ns",
        f"error if gamma is used as if it were in Hz/T: {TWO_PI:.3f} times",
    ])
    volume = 4 / 3 * math.pi * RADIUS**3
    write_output(__file__, "c_polarization", [
        f"protons per m^3: {n_room:.4e} (293 K), {n_body:.4e} (310 K)",
        "field (T)  T (K)    x = hf/kT       P       1/P      M0 (A/m)  mu0 M0 (nT)",
        *[f"{b:7.3f} {t:7.0f}   {GAMMA * HBAR * b / KB / t:.3e}  {polarization(b, t):.3e}"
          f"  {1 / polarization(b, t):.3g}  {magnetization(b, t, n):.3e}"
          f"  {1e9 * MU0 * magnetization(b, t, n):.3f}"
          for b, t, n in ((B0_BENCH, T_ROOM, n_room), (1.5, T_BODY, n_body),
                          (B0_CLIN, T_BODY, n_body), (7, T_BODY, n_body))],
        f"fully polarized water, 293 K: {n_room * GAMMA * HBAR / 2:.1f} A/m",
        f"ball: {volume * 1e6:.3f} mL, {n_room * volume:.3e} protons,"
        f" P N = {polarization(B0_BENCH, T_ROOM) * n_room * volume:.2e}",
        f"mean cosine for directions with 1 + 3 P cos, P = 0.2: {mean_cosine(0.2):.6f}",
        f"tilt-free weights at 50 mT: 1 +- {3 * polarization(B0_BENCH, T_ROOM):.2e}",
        f"kT at 310 K = {KB * T_BODY:.3e} J; h f at 3 T = {GAMMA * HBAR * 3:.3e} J",
        f"P = 0.5 at 3 T needs T = {GAMMA * HBAR * 3 / (2 * KB * math.atanh(0.5)) * 1e3:.2f} mK",
    ])

    tilt = math.degrees(math.atan(B1 / B0_BENCH))
    m_steady, steady = lab_run(B0_BENCH, constant_field(B1), 5 / f_bench, 400, 4)
    m_tuned, tuned = lab_run(B0_BENCH, rotating_field(B1, f_bench), t90, 100, 500)
    f_wrong = f_bench * 0.999                      # the magnet is 0.1 % stronger
    m_off, off = lab_run(B0_BENCH, rotating_field(B1, f_wrong), t90, 100, 500)
    m_lin, _ = lab_run(B0_BENCH, linear_field(B1, f_bench), t90, 400)
    ang = lambda m: math.degrees(math.atan2(transverse(m), m[2]))  # noqa: E731
    write_output(__file__, "d_resonance", [
        f"B0/B1 = {B0_BENCH / B1:.0f}; steady field tilts the total field by {tilt:.4f} deg,"
        f" M by at most {max(ang(m) for _, m in steady):.4f} deg",
        f"tuned: {360 * B1 / B0_BENCH:.4f} deg in one turn; 90 deg after"
        f" {B0_BENCH / B1 / 4:.0f} turns = {1e6 * t90:.1f} us",
        f"laboratory frame, rotating field: angle {ang(m_tuned):.3f} deg, Mxy {transverse(m_tuned):.6f}",
        f"laboratory frame, linear field 2 B1 cos: angle {ang(m_lin):.3f} deg",
        f"laboratory frame, field 0.1 % off: angle {ang(m_off):.2f} deg,"
        f" Mxy {transverse(m_off):.4f}, largest angle {max(ang(m) for _, m in off):.2f}",
        f"wavelength at 3 T: {constant('speed_of_light') / f_clin:.2f} m; quantum"
        f" {HBAR * TWO_PI * f_clin / constant('elementary_charge'):.2e} eV",
    ])

    off_hz = f_bench * 0.001
    theta = math.degrees(math.atan2(f1, off_hz))
    m_rot = pulse(f1, off_hz, t90)
    same = pulse(f1, f1, t90)
    write_output(__file__, "e_rotating", [
        f"f1 = {f1:.1f} Hz, omega1 = {TWO_PI * f1:.0f} rad/s, 90 deg in {1e6 * t90:.2f} us,"
        f" 180 deg in {2e6 * t90:.1f} us",
        f"M after 90 deg about x': ({pulse(f1, 0, t90)[0]:+.3f}, {pulse(f1, 0, t90)[1]:+.3f},"
        f" {pulse(f1, 0, t90)[2]:+.3f})",
        f"offset 0.1 % = {off_hz:.0f} Hz = {off_hz / f1:.2f} f1; theta = {theta:.2f} deg;"
        f" f_eff = {math.hypot(f1, off_hz):.0f} Hz",
        f"turned by {360 * math.hypot(f1, off_hz) * t90:.1f} deg about B_eff:"
        f" M = ({m_rot[0]:+.4f}, {m_rot[1]:+.4f}, {m_rot[2]:+.4f}), Mxy {transverse(m_rot):.4f}",
        f"largest angle 2 theta = {2 * theta:.2f} deg",
        "offset/f1    Mxy after the 90 deg pulse     Mz      largest reachable Mxy",
        *[f"{r:8.2f}   {transverse(pulse(f1, r * f1, t90)):12.4f} {pulse(f1, r * f1, t90)[2]:22.4f}"
          f" {(1.0 if r <= 1 else 2 * r / (1 + r * r)):14.4f}" for r in (0, 0.1, 0.25, 0.5, 1, 1.5, 2, 2.5, 4, 10)],
        f"offset = f1: transition probability {(1 - same[2]) / 2:.4f}, on resonance 0.5",
        f"offset for Mxy >= 0.99 M0: {f1 * _edge(f1, t90, 0.99):.0f} Hz"
        f" = {_edge(f1, t90, 0.99):.3f} f1; in field {1e6 * _edge(f1, t90, 0.99) * f1 / f_bench:.0f} ppm",
        f"NdFeB, 1200 ppm per degree: 0.1 % is {1000 / 1200:.2f} deg;"
        f" the tolerance is {1e6 * _edge(f1, t90, 0.99) * f1 / f_bench / 1200:.2f} deg",
    ])

    v = loop_voltage(B0_BENCH, m_bench)
    write_output(__file__, "h_signal", [
        f"M0 of the ball {m_bench:.4e} A/m; field inside (2/3) mu0 M0 = {2 / 3 * MU0 * m_bench:.3e} T",
        f"omega0 = {TWO_PI * f_bench:.4e} rad/s; area {math.pi * RADIUS**2:.4e} m^2",
        f"voltage in one turn after 90 deg: {1e6 * v:.3f} uV",
        f"with the frequency 0.1 % off: {1e6 * v * transverse(m_rot):.3f} uV",
        f"with a steady field: at most {1e6 * v * math.sin(math.radians(2 * tilt)):.5f} uV",
        f"same ball at 3 T, 310 K: {1e3 * loop_voltage(3, m_clin):.3f} mV,"
        f" {loop_voltage(3, m_clin) / v:.0f} times; (B ratio)^2 = {(3 / 0.05)**2:.0f}",
        f"receiver 100 Hz below f0, 2.5 ms: phase"
        f" {math.degrees(_phase(demodulate(20100, 20000, 0, 2.5e-3, 2e-4))):+.1f} deg",
    ])

    sigma = constant("proton_shielding_water")
    write_output(__file__, "i_shift", [
        f"free - shielded proton at 3 T: {sigma * f_clin / 1e3:.2f} kHz of {f_clin / 1e6:.3f} MHz",
        "field (T)   3.4 ppm (Hz)   in phase again after (ms)",
        *[f"{b:8.3f}   {3.4e-6 * GBAR * b:10.1f} {1e3 / (3.4e-6 * GBAR * b):16.2f}"
          for b in (0.05, 1.5, 3, 7)],
    ])

    ratios = [0.5 + 0.02 * k for k in range(51)]
    write_output(__file__, "j_adiabatic", [
        "sweep 10 kHz in 10 ms, nominal f1 = 1000 Hz"
        f" (B1 = {1e6 * 1000 / GBAR:.1f} uT); hard pulse 0.5 ms",
        f"nominal: omega1^2 / rate = {(TWO_PI * 1000)**2 / (TWO_PI * 1e4 / 0.01):.2f}",
        "B1 / nominal    hard 180: Mz    sweep: Mz    endless sweep formula",
        *[f"{r:10.2f}   {pulse(1000 * r, 0, 0.5e-3)[2]:14.4f} {sweep(1000 * r, 1e4, 0.01)[2]:12.4f}"
          f" {landau_zener_mz(1000 * r, 1e4, 0.01):16.4f}" for r in (0.7, 1.0, 1.3)],
        f"half of B1: Mz {sweep(500, 1e4, 0.01)[2]:+.3f}",
        f"ten times faster (1 ms): Mz {sweep(1000, 1e4, 0.001)[2]:+.3f};"
        f" formula {landau_zener_mz(1000, 1e4, 0.001):+.3f}",
    ])

    # worked examples and exercises
    b1c = 5e-6
    f1c = GBAR * b1c
    chi = MU0 * m_clin / B0_CLIN
    m_p = NUCLEI[4][1]
    write_output(__file__, "x_examples", [
        f"3 T, B1 = 5 uT: f1 = {f1c:.1f} Hz; 90 deg in {1e3 / (4 * f1c):.3f} ms; turns"
        f" {f_clin / (4 * f1c):.0f}; B0/B1 = {3 / b1c:.0f}",
        f"  fat 434 Hz off: ratio {3.4e-6 * f_clin / f1c:.3f},"
        f" Mxy {transverse(pulse(f1c, 3.4e-6 * f_clin, 1 / (4 * f1c))):.3f},"
        f" Mz {pulse(f1c, 3.4e-6 * f_clin, 1 / (4 * f1c))[2]:+.3f}",
        f"fluorine at 50 mT: {NUCLEI[2][1] * f_bench / 1e6:.4f} MHz,"
        f" {(1 - NUCLEI[2][1]) * f_bench / 1e3:.1f} kHz below the proton;"
        f" 90 deg with 20 uT: {1e6 * t90 / NUCLEI[2][1]:.1f} us",
        f"ball at 50 mT cooled to 274 K: signal x {293 / 274:.3f}",
        f"tube r = 5 mm: volume x 1/8, one turn x {(0.5)**2}",
        f"1: 0.1 T: {GBAR * 0.1 / 1e6:.3f} MHz",
        f"3: P ratio 7 T / 64 mT = {7 / 0.064:.0f}; P = {polarization(7, 310):.3e},"
        f" {polarization(0.064, 310):.3e}",
        f"4: 1.5 T: hf = {GAMMA * HBAR * 1.5:.3e} J = {GAMMA * HBAR * 1.5 / 1.602176634e-19:.3e} eV;"
        f" kT/hf = {KB * 310 / (GAMMA * HBAR * 1.5):.3g}; wavelength {299792458 / (GBAR * 1.5):.2f} m",
        f"5: B1 23.5 uT: f1 {GBAR * 23.5e-6:.0f} Hz; 30, 90, 180 deg:"
        f" {1e6 / (12 * GBAR * 23.5e-6):.1f} {1e6 / (4 * GBAR * 23.5e-6):.1f}"
        f" {1e6 / (2 * GBAR * 23.5e-6):.1f} us",
        f"6: f1 500, offset 1000: theta {math.degrees(math.atan(0.5)):.2f}, f_eff"
        f" {math.hypot(500, 1000):.0f}; Mz {pulse(500, 1000, 5e-4)[2]:.3f},"
        f" Mxy {transverse(pulse(500, 1000, 5e-4)):.3f}; best {2 * 2 / 5:.2f}",
        f"7: tanh error x^2/3 with x = {polarization(3, 310):.3e}: {polarization(3, 310)**2 / 3:.1e}",
        f"8: opposed 1.5 T {500 / (3.4e-6 * GBAR * 1.5):.2f} ms, 3 T {500 / (3.4e-6 * f_clin):.2f} ms",
        f"9: nuclear susceptibility 3 T 310 K: {chi:.2e}; 9.0e-6 / chi = {9e-6 / chi:.0f}",
        f"10: 1.5 T, 1 ms: B1 = {1e6 / (4 * GBAR * 1e-3):.2f} uT; 0.5 ms: power x 4, energy x 2",
        f"11: 31P at 3 T: {m_p * f_clin / 1e6:.2f} MHz;"
        f" 90 deg with 5 uT {1e3 / (4 * f1c) / m_p:.2f} ms",
        f"12: 0.7 of 1000 Hz, exp term 0.01: rate"
        f" {math.pi * (TWO_PI * 700)**2 / (2 * math.log(100)):.3e} rad/s^2;"
        f" 10 kHz in {1e3 * TWO_PI * 1e4 / (math.pi * (TWO_PI * 700)**2 / (2 * math.log(100))):.1f} ms;"
        f" simulated Mz {sweep(700, 1e4, TWO_PI * 1e4 / (math.pi * (TWO_PI * 700)**2 / (2 * math.log(100))))[2]:.3f}",
    ])

    # Bloch-Siegert: linear field strong enough to see the shift (exercise 13)
    write_output(__file__, "y_siegert", siegert())

    # ---- plots ---------------------------------------------------------------
    write_csv("ch11-directions-off.csv", ("x", "z"), directions(0.0))
    write_csv("ch11-directions-on.csv", ("x", "z"), directions(0.2))
    write_csv("ch11-accumulate.csv", ("t", "tuned", "off", "steady"), [
        (1e6 * t, ang(a), ang(b), 2 * tilt * abs(math.sin(math.pi * f_bench * t)))
        for (t, a), (_, b) in zip(tuned, off)])
    # M seen from the laboratory: a field ratio of 60 instead of 2500, so that the turns show
    slow, path = B0_BENCH / 60, []
    _, path = lab_run(B0_BENCH, rotating_field(slow, f_bench), 1 / (4 * GBAR * slow), 60, 1)
    write_csv("ch11-frames.csv", ("lx", "ly", "rx", "ry"), [
        (*project(m), *project(rotate(m, (0, 0, 1.0), -TWO_PI * f_bench * t))) for t, m in path])
    write_csv("ch11-flip.csv", ("t", "mz", "mxy"), [
        (1e6 * t, pulse(f1, 0, t)[2], abs(pulse(f1, 0, t)[1]))
        for t in (4 * t90 * k / 160 for k in range(161))])
    write_csv("ch11-offres.csv", ("ratio", "mxy", "mz"), [
        (r, transverse(pulse(f1, r * f1, t90)), pulse(f1, r * f1, t90)[2])
        for r in (-6 + 0.05 * k for k in range(241))])
    for name, r in (("half", 0.5), ("far", 2.5)):
        write_csv(f"ch11-cone-{name}.csv", ("x", "y"), [
            project(pulse(1.0, r, k / 72 / math.hypot(1, r))) for k in range(73)])
    write_csv("ch11-adiabatic.csv", ("ratio", "hard", "sweep"), [
        (r, pulse(1000 * r, 0, 0.5e-3)[2], sweep(1000 * r, 1e4, 0.01, 8000)[2]) for r in ratios])

    today = "2026-12-24"
    rec = lambda v, u, note: {"value": v, "unit": u, "note": note, "tag": "computed",  # noqa: E731
                              "source": "companion/ch11/nmr.py", "retrieved": today}
    publish("ch11", {
        "larmor_frequency_bench": rec(round(f_bench), "Hz", "free proton, 50 mT"),
        "larmor_frequency_clinical": rec(round(f_clin), "Hz", "free proton, 3 T"),
        "polarization_bench_room": rec(float(f"{polarization(B0_BENCH, T_ROOM):.5g}"), "",
                                       "protons, 50 mT, 293 K"),
        "polarization_clinical_body": rec(float(f"{polarization(B0_CLIN, T_BODY):.5g}"), "",
                                          "protons, 3 T, 310 K"),
        "proton_density_water_room": rec(float(f"{n_room:.5g}"), "1/m^3", "pure water, 293 K"),
        "proton_density_water_body": rec(float(f"{n_body:.5g}"), "1/m^3", "pure water, 310 K"),
        "magnetization_water_bench_room": rec(float(f"{m_bench:.5g}"), "A/m",
                                              "pure water, 50 mT, 293 K"),
        "magnetization_water_clinical_body": rec(float(f"{m_clin:.5g}"), "A/m",
                                                 "pure water, 3 T, 310 K"),
    })


# name, frequency ratio to 1H in TMS (IUPAC 2001, Tables 1 and 2), spin, abundance
NUCLEI = [("1H", 1.0, 0.5, 0.999885), ("13C", 0.25145020, 0.5, 0.0107),
          ("19F", 0.94094011, 0.5, 1.0), ("23Na", 0.26451900, 1.5, 1.0),
          ("31P", 0.40480742, 0.5, 1.0)]


def _phase(z):
    return math.atan2(z.imag, z.real)


def _edge(f1, duration, level):
    r = 0.0
    while transverse(pulse(f1, (r + 0.001) * f1, duration)) >= level:
        r += 0.001
    return r


def project(m):
    """Oblique drawing of a unit vector: x' towards the reader, y' right, z up."""
    return m[1] - 0.45 * m[0], m[2] - 0.35 * m[0]


def slow_turning(b0, b1, f):
    """Rate (Hz) of the slow turning under the linear field 2 B1 cos: the rotation left
    after ONE period of the field, found in the laboratory frame from its trace."""
    n, dt, trace = 2000, 1 / f / 2000, 0.0
    field = linear_field(b1, f)
    for start in range(3):
        m = tuple(1.0 if k == start else 0.0 for k in range(3))
        for k in range(n):
            bx, _ = field((k + 0.5) * dt)
            b = math.hypot(bx, b0)
            m = rotate(m, (bx / b, 0.0, b0 / b), GAMMA * b * dt)
        trace += m[start]
    return math.acos(max(-1.0, min(1.0, (trace - 1) / 2))) * f / TWO_PI


def siegert(b0=0.001, b1=2e-5):
    """Frequency at which the slow turning is slowest (= resonance), against f0."""
    f0, f1 = GBAR * b0, GBAR * b1
    h = f1 / 2                                     # rate^2 = f1^2 + (f - centre)^2
    a, b, c = (slow_turning(b0, b1, f0 + d) ** 2 for d in (-h, 0.0, h))
    shift = h * (a - c) / (2 * (a - 2 * b + c))
    return [f"B0 = 1 mT, B1 = 0.02 mT: f0 = {f0:.0f} Hz, f1 = {f1:.1f} Hz",
            f"resonance {shift:+.2f} Hz from f0; f1^2 / (4 f0) = {f1**2 / (4 * f0):.2f} Hz",
            f"at 50 mT with 20 uT the shift is {(GBAR * 20e-6)**2 / (4 * GBAR * 0.05):.3f} Hz"]


if __name__ == "__main__":
    main()
