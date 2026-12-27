"""Chapter 52: numbers of the preamplifier board of the 50 mT bench. Run: python companion/ch52/board.py

Two boards, 60 x 40 mm, two layers, 1.5 mm: A has a whole ground plane, B has a slot that starts at the lower edge
and ends 3 mm below the upper edge (a command line was drawn on the back). Everything else is equal.
"""
from __future__ import annotations

import math
import os
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ch52.sheet import MU0, RHO_CU, THICK, Plane                          # noqa: E402  (sets the number of threads)
import numpy as np                                                       # noqa: E402
from scipy.linalg import eigh                                            # noqa: E402

from bookdata import publish, read, write_csv, write_output              # noqa: E402

PI, EPS0, C0, KB = math.pi, 8.8541878128e-12, 299792458.0, 1.380649e-23
F0 = read("ch11", "larmor_frequency_bench")
W0 = 2 * PI * F0
BAND, POINTS = read("ch36", "bench_image_bandwidth"), 64
B0 = 0.05
HZ_PER_T = F0 / B0

# [start: layout]
NX, NY, H = 60, 40, 1.5e-3  # 1 mm cells
SLOT = (30, 31, 0, 37)  # board B
INPUT = ((4, 31), (50, 31))  # input trace
SUPPLY = ((4, 8), (54, 8))  # 12 V trace
BEND = ((8, 8), (8, 32), (52, 32), (52, 8))  # two corners
# [end: layout]


def board(*holes):
    p = Plane(NX, NY, holes=holes, h=H)
    return p, p.trace(INPUT), p.trace(SUPPLY)


A = board()
B = board(SLOT)
STRAP = {"supply": board((30, 31, 0, 7), (30, 31, 10, 37)), "input": board((30, 31, 0, 30), (30, 31, 33, 37)),
         "both": board((30, 31, 0, 7), (30, 31, 10, 30), (30, 31, 33, 37))}       # strap 3 mm wide across the slot


def layout_c(slot=True, far=False):
    """Layout C, for the reader to judge: 50 x 40 mm, input and supply 6 mm apart, a closed slot of 24 mm under both."""
    p = Plane(50, 40, holes=[(24, 25, 8, 32)] if slot else (), h=H)
    y = 6 if far else 20
    return p, p.trace(((4, 26), (40, 26))), p.trace(((4, y), (44, y)))


LAYOUT_C = {"as drawn": layout_c(), "slot closed": layout_c(False), "supply moved, slot stays": layout_c(True, True),
            "slot closed, supply moved": layout_c(False, True)}


def transfer(b, f=F0):
    """Voltage in the input loop for 1 A in the supply trace."""
    p, i, v = b
    return p.impedance(v, i, f)


# ---- one trace -------------------------------------------------------------------------------------------
def trace_resistance(length, width, thickness=THICK):
    return RHO_CU * length / (width * thickness)


def rise_external(current, width, thickness=THICK):
    """Brooks and Adam 2019, fit to the IPC-2152 curves, trace on the surface, no plane near (K)."""
    mil = 25.4e-6
    return 215.3 * current ** 2 * (width / mil) ** -1.15 * (thickness / mil) ** -1.0


def rise_2221(current, width, thickness=THICK):
    area = width * thickness / 25.4e-6 ** 2
    return (current / (0.048 * area ** 0.725)) ** (1 / 0.44)


# ---- capacitor and converter --------------------------------------------------------------------------------
C_BIG, L_BIG, ESR = 8e-6, 3.0e-9, 5e-3                       # 10 uF part at 12 V; mounting 2.5 nH and part 0.5 nH
C_SMALL, L_SMALL, ESR_SMALL = 100e-9, 3.0e-9, 20e-3
F_SW, DUTY, RIPPLE, I_LOAD, ORDER = 425.28e3, 0.45, 0.100, 0.060, 5     # converter outside the magnet, assumed
L_CABLE, L_CHOKE = 0.7e-6, 2.2e-6                            # 1 m of cable; choke of the final design
NF = 1.3                                                     # dB, chapter 34


def z_cap(f, c, l, r):
    w = 2 * PI * f
    return r + 1j * w * l + 1 / (1j * w * c)


def pulses(n, high, duty=DUTY):
    """Amplitude of the n-th harmonic of pulses between 0 and `high`."""
    return 2 * high / (n * PI) * abs(math.sin(n * PI * duty))


def triangle(n, ripple=RIPPLE, duty=DUTY):
    """Amplitude of the n-th harmonic of the ripple current (peak to peak `ripple`) of a converter's coil."""
    return ripple * abs(math.sin(n * PI * duty)) / (PI ** 2 * n ** 2 * duty * (1 - duty))


def line_current(l_choke=0.0, l_loop=L_BIG, c=C_BIG, ripple=RIPPLE, duty=DUTY):
    """Ripple current -> voltage on the output capacitor of the converter -> cable -> trace -> capacitor of the board."""
    f = ORDER * F_SW
    return triangle(ORDER, ripple, duty) * abs(z_cap(f, c, l_loop, ESR) / (2j * PI * f * (l_choke + L_CABLE) + z_cap(f, C_BIG, L_BIG, ESR)))


def pixel_noise():
    """Noise (V rms, as an emf in series with 50 ohm) in one column of the image, 290 K."""
    return math.sqrt(4 * KB * 290 * 50 * 10 ** (NF / 10) * BAND / POINTS)


def line_over_noise(b, current=None):
    return (line_current() if current is None else current) / math.sqrt(2) * abs(transfer(b, ORDER * F_SW)) / pixel_noise()


# ---- fields that enter ------------------------------------------------------------------------------------
def shell(f, a, t, sigma=1 / RHO_CU):
    """Outer over inner field for a closed thin shell of radius a in a uniform alternating field."""
    return abs(1 + 2j * PI * f * MU0 * sigma * t * a / 3)


def shell_thick(f, a, t, sigma=1 / RHO_CU):
    """The same for any thickness (t much smaller than a)."""
    k = np.sqrt(2j * PI * f * MU0 * sigma)
    return abs(np.cosh(k * t) + (k * a / 3 + 2 / (3 * k * a)) * np.sinh(k * t))


def column_share(f, n=POINTS):
    """Largest share of the amplitude of a steady line that one column of the image gets, and that column."""
    x = (f - F0) / (BAND / n)
    j = round(x)
    return abs(math.sin(PI * (x - j)) / (n * math.sin(PI * (x - j) / n))) if x != j else 1.0, j


def gradient_plate(plane, rate, field, f=50.0):
    """Heat (W) and largest torque (N m) of the plane while the field across it changes at `rate` (T/s) in `field` (T)."""
    loss, moment, _ = plane.in_field(f)
    w = 2 * PI * f
    return 2 * loss / w ** 2 * rate ** 2, abs(moment) / w * rate * field


def node_coupling(area=12e-6, eps_r=4.5, c_line=75e-12):
    """Stray capacitance (F) from the switching node to the input trace, both 1.5 mm above the plane (estimate)."""
    charge = EPS0 * eps_r * area / H
    d, a, b = (INPUT[0][1] - SUPPLY[0][1]) * 1e-3, (SUPPLY[1][0] - INPUT[1][0]) * 1e-3, (SUPPLY[1][0] - INPUT[0][0]) * 1e-3
    integral = (b / math.hypot(b, d) - a / math.hypot(a, d)) / d ** 2
    return charge * 2 * H * H / (4 * PI * EPS0) * integral * c_line


# ---- in the magnet ----------------------------------------------------------------------------------------
def demagnetizing(aspect):
    """Along the axis of an ellipsoid of revolution, length over diameter."""
    m = aspect
    if abs(m - 1) < 1e-9:
        return 1 / 3
    if m > 1:
        s = math.sqrt(m * m - 1)
        return (m / s * math.log(m + s) - 1) / (m * m - 1)
    s = math.sqrt(1 - m * m)
    return (1 - m / s * math.acos(m)) / (1 - m * m)


def dipole_field(moment, r):
    return 2e-7 * moment / r ** 3


PARTS = {                                                    # magnetic moment (A m^2) at 50 mT, unfavourable values
    "capacitor": 2 * (0.64 + 1.12) * 1e-6 * 2e-6 * 4.85e5,
    "nickel": 5e-4 * 5e-6 * 4.85e5,
    "ferrite": 32e-9 * B0 / MU0 / 0.3,
    "screw": 0.6e-3 / 7850 * B0 / MU0 / 0.2}

COIL_R, COIL_LEN = 0.075, 0.15
COIL_X = read("ch33", "bench_coil_voltage_20uT") / read("ch33", "bench_coil_current_20uT")
COIL_Q = 47.0
COIL_B = 2 * 20e-6 / read("ch33", "bench_coil_current_20uT")           # T/A at the centre, oscillating field


def coil_field(outside):
    """Field per ampere on the axis, `outside` metres beyond the end of the coil."""
    f = lambda z: z / math.hypot(z, COIL_R)
    full = 2 * f(COIL_LEN / 2)
    return COIL_B * (f(outside + COIL_LEN) - f(outside)) / full


def added_resistance(plane, outside):
    loss, moment, _ = plane.in_field(F0)
    b = coil_field(outside)
    return 2 * loss * b ** 2, moment.real * b ** 2                      # ohm, change of inductance (H)


# ---- transmission line --------------------------------------------------------------------------------------
def microstrip(width, h, eps_r=4.4):
    """Hammerstad: characteristic impedance (ohm) and effective permittivity."""
    u = width / h
    e = (eps_r + 1) / 2 + (eps_r - 1) / 2 / math.sqrt(1 + 12 / u)
    z = 60 / math.sqrt(e) * math.log(8 / u + u / 4) if u <= 1 else 376.73 / math.sqrt(e) / (u + 1.393 + 0.667 * math.log(u + 1.444))
    return z, e


def width_for(z, h, eps_r=4.4):
    lo, hi = 0.01 * h, 20 * h
    for _ in range(80):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if microstrip(mid, h, eps_r)[0] > z else (lo, mid)
    return lo


def near_share(p, t, f, row, half):
    """Share of the return current that crosses the middle of the board within `half` cells of `row`."""
    _, sx, _ = p.density(p.solve(t, f))
    s = sx[NX // 2]
    return abs(s[row - half:row + half + 1].sum() / s.sum())


def rec(value, unit, note, tag="computed"):
    return {"value": value, "unit": unit, "note": note, "tag": tag, "source": "companion/ch52/board.py", "retrieved": "2026-12-24"}


def main():
    p = A[0]
    u = p.trace(BEND)
    out = [f"sheet resistance {1e3 * p.rs:.3f} mohm per square; trace 46 x 1 mm {1e3 * trace_resistance(.046, 1e-3):.1f} mohm"]
    out += [f"rise of a 1 mm trace, {i} A: IPC-2152 fit {rise_external(i, 1e-3):.1f} K, IPC-2221 {rise_2221(i, 1e-3):.1f} K" for i in (0.06, 1, 2, 3)]
    r32 = read("ch32", "loop_resistance_thick_bench")
    for w in (1e-3, 5e-3):
        r = trace_resistance(.02, w)
        out.append(f"20 mm x {1e3 * w:.0f} mm in the resonant loop of chapter 32: {1e3 * r:.2f} mohm, SNR x {math.sqrt(r32 / (r32 + r)):.2f}")
    r = trace_resistance(.046, 1e-3)
    out.append(f"after matching, 50 ohm: loss {10 * math.log10(1 + r / 50) * 1e3:.2f} mdB")
    write_output(__file__, "a_trace", out)

    out = [f"{'f, Hz':>9s}{'R plane, mohm':>15s}{'L loop, nH':>12s}{'within 3.5 mm':>15s}{'lower 17 mm':>13s}"]
    for f in (50, 1e3, 1e4, 1e5, F0):
        z = p.impedance(u, u, f)
        _, sx, _ = p.density(p.solve(u, f)); s = sx[NX // 2]
        out.append(f"{f:9.0f}{1e3 * z.real:15.2f}{1e9 * z.imag / 2 / PI / f:12.1f}{abs(s[29:36].sum() / s.sum()):15.3f}{abs(s[:17].sum() / s.sum()):13.3f}")
    out.append(f"infinite plane, no resistance, within 3.5 mm: {2 / PI * math.atan(3.5 / 1.5):.3f}")
    for i, f in enumerate((50, 1e4, F0)):
        d, _, _ = p.density(p.solve(u, f))
        write_csv(f"ch52-return{i}.csv", ("x", "y", "d"), [(a + .5, b + .5, min(1.0, d[a, b] / 150)) for a in range(NX) for b in range(NY)])
    _, sx, _ = p.density(p.solve(u, 50))
    lines = []
    for x in range(12, 49):                                              # between two lines flows a fifth of the current
        c = np.concatenate([[0], np.cumsum(sx[x].real)]) / sx[x].real.sum()
        lines.append((x + .5, *(float(np.interp(q, c, np.arange(NY + 1))) for q in (.1, .3, .5, .7, .9))))
    write_csv("ch52-flow.csv", ("x", "a", "b", "c", "d", "e"), lines)
    write_output(__file__, "b_return", out)

    out = [f"{'board':14s}{'L input, nH':>12s}{'R12, uohm':>11s}{'M, pH':>9s}{'|Z12|, mohm':>13s}"]
    rows = {"A": A, "B": B, **{"strap " + k: v for k, v in STRAP.items()}}
    for n, b in rows.items():
        z, own = transfer(b), b[0].impedance(b[1], b[1], F0)
        out.append(f"{n:14s}{1e9 * own.imag / W0:12.2f}{1e6 * z.real:11.0f}{1e12 * z.imag / W0:9.0f}{1e3 * abs(z):13.2f}")
    for n in (0, 10, 20, 30, 34, 37):
        b = board((30, 31, 0, n)) if n else A
        out.append(f"slot {n:2d} mm from the edge: M {1e12 * transfer(b).imag / W0:7.0f} pH, |Z12| {1e3 * abs(transfer(b)):6.2f} mohm")
    for f in (50, 1e4, F0):
        out.append(f"{f:9.0f} Hz: Z12 A {1e3 * abs(transfer(A, f)):.3f}, B {1e3 * abs(transfer(B, f)):.3f} mohm")
    for n, b in (("a", A), ("b", B)):
        d, _, _ = b[0].density(b[0].solve(b[2], F0))
        write_csv(f"ch52-slot-{n}.csv", ("x", "y", "d"), [(i + .5, j + .5, min(1.0, d[i, j] / 150)) for i in range(NX) for j in range(NY) if b[0].cu[i, j]])
    write_output(__file__, "c_slot", out)

    f5 = ORDER * F_SW
    zc = z_cap(f5, C_BIG, L_BIG, ESR)
    out = [f"harmonic {ORDER}: {f5 / 1e3:.1f} kHz, offset {(f5 - F0) / 1e3:+.2f} kHz, column {(f5 - F0) / (BAND / POINTS):+.1f}",
           f"current of the harmonic in the coil of the converter {1e3 * triangle(ORDER):.2f} mA, voltage on its capacitor {1e6 * triangle(ORDER) * abs(zc):.1f} uV",
           f"capacitor: 1/wC {1e3 / (2 * PI * f5 * C_BIG):.1f}, wL {1e3 * 2 * PI * f5 * L_BIG:.1f}, |Z| {1e3 * abs(zc):.1f} mohm; ideal 10 uF {1e3 / (2 * PI * f5 * 10e-6):.1f}",
           f"self resonance 10 uF part {1 / (2 * PI * math.sqrt(C_BIG * L_BIG)) / 1e6:.2f} MHz, 100 nF {1 / (2 * PI * math.sqrt(C_SMALL * L_SMALL)) / 1e6:.2f} MHz",
           f"cable {2 * PI * f5 * L_CABLE:.1f} ohm; with choke {2 * PI * f5 * (L_CHOKE + L_CABLE):.1f} ohm",
           f"current in the supply trace {1e6 * line_current():.2f} uA; with choke {1e6 * line_current(L_CHOKE):.2f} uA; loop of 10 nH at the converter {1e6 * line_current(0, 10e-9):.1f} uA",
           f"|Z| of the same capacitor with 5 nH {1e3 * abs(z_cap(f5, C_BIG, 5e-9, ESR)):.0f} mohm, with 10 nH {1e3 * abs(z_cap(f5, C_BIG, 10e-9, ESR)):.0f}",
           f"left on the capacitor of the board {1e6 * line_current() * abs(zc):.2f} uV"]
    fs = np.geomspace(1e4, 1e8, 241)
    both = lambda f: 1 / (1 / z_cap(f, C_BIG, L_BIG, ESR) + 1 / z_cap(f, C_SMALL, L_SMALL, ESR_SMALL))
    write_csv("ch52-cap.csv", ("f", "ideal", "big", "both"), [(f / 1e6, 1e3 / (2 * PI * f * C_BIG), 1e3 * abs(z_cap(f, C_BIG, L_BIG, ESR)), 1e3 * abs(both(f))) for f in fs])
    peak = max(np.geomspace(3e6, 3e7, 2000), key=lambda f: abs(both(f)))
    out.append(f"both in parallel: peak {1e3 * abs(both(peak)):.0f} mohm at {peak / 1e6:.1f} MHz, big one alone there {1e3 * abs(z_cap(peak, C_BIG, L_BIG, ESR)):.0f}; at f5 {1e3 * abs(both(f5)):.1f} mohm")
    write_output(__file__, "d_cap", out)

    slew, gmax = read("ch29", "bench_slew"), read("ch29", "bench_gradient")
    dbdt = slew * 0.1
    tau = 1 / eigh(p.Rm, p.Lm, eigvals_only=True, subset_by_index=[0, 0])[0]
    out = [f"dB/dt at 10 cm {dbdt:.1f} T/s for {1e3 * gmax / slew:.2f} ms",
           f"input loop 46 x 1.5 mm: {1e6 * .046 * H * dbdt:.0f} uV; pigtail loop 2 cm2: {1e6 * 2e-4 * dbdt:.0f} uV; cable loop 0.3 m x 2 cm: {1e3 * .3 * .02 * dbdt:.0f} mV",
           f"cable loop 30 mohm, 1 uH: L/R {1e6 * 1e-6 / .03:.0f} us, current up to {.3 * .02 * dbdt / .03:.2f} A",
           f"longest time constant of the plane {1e6 * tau:.1f} us"]
    for a, t in ((.02, THICK), (.02, 200e-6)):
        out.append(f"closed box, radius {1e3 * a:.0f} mm, copper {1e6 * t:.0f} um: " + ", ".join(f"{f:.0f} Hz {20 * math.log10(shell(f, a, t)):.2f} (full {20 * math.log10(shell_thick(f, a, t)):.2f}) dB" for f in (50, 1e3, 2e4, F0)))
    for n, b in (("A", A), ("B", B)):
        for place, cell in (("right edge", (59, 20)), ("upper left corner", (4, 38))):
            t = b[0].trace(((4, 8), (cell[0], 8), cell))
            z = b[0].impedance(t, b[1], 50)
            out.append(f"ground loop, output connector at the {place}: board {n}, shared resistance with the input {1e3 * z.real:.2f} mohm, 0.6 A {.6e3 * z.real:.2f} mV")
    w, tq = gradient_plate(p, 200 * .3, 3.0)
    wb, tb = gradient_plate(p, dbdt, B0)
    out.append(f"plane across 60 T/s in 3 T: {w:.2f} W, torque {tq:.3f} N m; bench 3 T/s: {1e3 * wb:.1f} mW, {tb:.1e} N m")
    cm, v5 = node_coupling(), pulses(ORDER, 24.0)
    emf = 50 * 2 * PI * f5 * cm * v5
    out.append(f"switching node: harmonic {v5:.2f} V, {1e15 * cm:.2f} fF, emf {1e9 * emf:.0f} nV peak, {emf / math.sqrt(2) / pixel_noise():.0f} times the noise of a column")
    hot = p.impedance(p.trace(((50, 8), (54, 8))), A[1], f5)
    emf = pulses(ORDER, I_LOAD) * abs(hot)
    out.append(f"pulse loop 4 x 1.5 mm on this board: {1e3 * pulses(ORDER, I_LOAD):.1f} mA, M {1e12 * hot.imag / 2 / PI / f5:.1f} pH, {emf / math.sqrt(2) / pixel_noise():.0f} times the noise of a column")
    write_output(__file__, "e_fields", out)

    out = [f"{'part':12s}{'moment':>10s}" + "".join(f"{f'{100 * r:.1f} cm':>12s}" for r in (.01, .03, .06, .1)) + "   (Hz)"]
    for n, m in PARTS.items():
        out.append(f"{n:12s}{m:10.1e}" + "".join(f"{dipole_field(m, r) * HZ_PER_T:12.3g}" for r in (.01, .03, .06, .1)))
    for a in (.5, 1, 2, 3):
        n = demagnetizing(a)
        out.append(f"ferrite, length/diameter {a}: N {n:.3f}, flux density inside {1e3 * B0 * 2300 / (1 + 2299 * n):.0f} mT")
    r0 = COIL_X / COIL_Q
    out.append(f"coil: X {COIL_X:.0f} ohm, R {r0:.1f} ohm, {1e6 * COIL_B:.0f} uT/A at the centre")
    for d in (.01, .03, .05, .1):
        dr, dl = added_resistance(p, d)
        out.append(f"plane across the axis, {100 * d:.0f} cm beyond the end: field {1e6 * coil_field(d):.0f} uT/A, +{dr:.2f} ohm, Q {COIL_X / (r0 + dr):.1f}, resonance {-F0 * dl / (2 * COIL_X / W0) / 1e3:+.2f} kHz")
    write_output(__file__, "f_magnet", out)

    out = [f"noise of one column {1e9 * pixel_noise():.1f} nV rms; line current {1e6 * line_current():.2f} uA peak"]
    for n, b in rows.items():
        out.append(f"{n:14s} emf {1e9 * line_current() * abs(transfer(b, f5)) / math.sqrt(2):7.2f} nV rms, line / noise {line_over_noise(b):6.2f}")
    for n, i in (("with choke", line_current(L_CHOKE)), ("loop 10 nH", line_current(0, 10e-9)), ("duty 0.50", line_current(duty=.5)), ("duty 0.40", line_current(duty=.4)), ("ripple 0.3 A", line_current(ripple=.3)),
                 ("0.3 A 10 nH choke", line_current(L_CHOKE, 10e-9, ripple=.3)), ("10 nH choke", line_current(L_CHOKE, 10e-9)), ("ideal 10 uF", triangle(ORDER) / (2 * PI * f5) ** 2 / 10e-6 / L_CABLE)):
        out.append(f"{n:12s}: A {line_over_noise(A, i):.2f}, B {line_over_noise(B, i):.1f}")
    out.append("share of the line in one column: " + ", ".join(f"{f / 1e3:.2f} kHz {column_share(ORDER * f)[0]:.3f} in column {column_share(ORDER * f)[1]}" for f in (F_SW, 425.3e3)))
    for n, q in LAYOUT_C.items():
        z = transfer(q)
        out.append(f"layout C, {n:28s}: M {1e12 * z.imag / W0:6.0f} pH, |Z12| {1e3 * abs(z):6.2f} mohm")
    lim = pixel_noise() / 3 * math.sqrt(2) / line_current() / (2 * PI * f5)
    out.append(f"line below a third of the noise needs M below {1e12 * lim:.0f} pH")
    write_output(__file__, "j_answer", out)

    v = lambda e: C0 / math.sqrt(e)
    out = []
    for h in (1.5e-3, 0.2e-3):
        w = width_for(50, h); e = microstrip(w, h)[1]
        out.append(f"50 ohm on h = {1e3 * h:.1f} mm: width {1e3 * w:.2f} mm, eps_eff {e:.2f}, v {v(e):.3g} m/s, L' {50 / v(e) * 1e9:.0f} nH/m")
    z1, e1 = microstrip(1e-3, H)
    lz = z1 / v(e1) * 1e9
    q = Plane(80, 30, h=H); a, b = q.trace(((5, 15), (75, 15))), q.trace(((15, 15), (65, 15)))
    ls = (q.impedance(a, a, np.inf) - q.impedance(b, b, np.inf)) / .02 * 1e9
    out.append(f"1 mm trace: Z0 {z1:.0f} ohm, L' formula {lz:.0f}, program {ls:.0f} nH/m")
    ve = v(e1)
    out.append(f"wavelength on the board at {F0 / 1e6:.3f} MHz {ve / F0:.0f} m, phase over 46 mm {360 * .046 * F0 / ve:.2f} degrees; edge 5 ns {100 * ve * 5e-9 / 2:.0f} cm, 1 ns {100 * ve * 1e-9 / 2:.1f} cm")
    write_output(__file__, "k_line", out)

    out = ["slit parallel to two traces, 70 x 70 mm, 1.6 mm, 100 MHz (Iida 2012: measured, read from the figure)"]
    for w, m in ((0, -72), (30, -80.5), (40, -81), (50, -78)):
        q = Plane(70, 70, holes=[(0, 70, 35 - w // 2, 35 + w // 2)] if w else [], h=1.6e-3)
        x, y = q.trace(((10, 9), (60, 9))), q.trace(((10, 60), (60, 60)))
        l = q.impedance(x, y, np.inf)
        out.append(f"slit {w:2d} mm: M {1e12 * l:6.1f} pH, computed {20 * math.log10(2 * PI * 1e8 * abs(l) / 50):.1f} dB, measured {m} dB")
    write_output(__file__, "l_iida", out)

    publish("ch52", {
        "board_transfer_whole_plane": rec(round(1e3 * abs(transfer(A)), 3), "mohm", "supply trace to input loop, 2.129 MHz, plane whole"),
        "board_transfer_slot": rec(round(1e3 * abs(transfer(B)), 2), "mohm", "the same, slot of 37 mm from the edge under both traces"),
        "board_line_over_noise": rec([round(line_over_noise(A), 2), round(line_over_noise(B), 1)], "", "fifth harmonic of the converter over the noise of one column, boards A and B"),
        "board_line_frequency": rec(ORDER * F_SW, "Hz", "fifth harmonic of the assumed converter, 425.28 kHz, near the middle of one column"),
        "board_input_noise_column": rec(round(1e9 * pixel_noise(), 1), "nV", "rms emf in 312.5 Hz, 50 ohm, 290 K, noise figure 1.3 dB"),
        "board_supply_current": rec(I_LOAD, "A", "direct current of the preamplifier board", "assumed"),
        "board_coil_distance": rec(0.05, "m", "smallest distance of the plane from the end of the coil; edge-on where possible"),
    })


if __name__ == "__main__":
    main()
