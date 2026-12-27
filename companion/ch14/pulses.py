"""Chapter 14: give a pulse and a gradient, get the slice. Run it to write every number and plot:

    python companion/ch14/pulses.py

Signs of the book: in the frame that turns with the reference frequency, dM/dt = gamma M x B, a spin whose Larmor
frequency is Df above the reference turns as exp(-i 2 pi Df t), and B1 along x' turns M from z' towards +y'.
B1 is the complex envelope B1x + i B1y in tesla. Times in s, gradients in T/m, lengths in m.
"""
from __future__ import annotations

import math
import os
import sys

import numpy as np
from scipy.signal import firls

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import ROOT, keep, publish, read, write_csv, write_output  # noqa: E402
from ch11 import nmr  # noqa: E402

GAMMA = nmr.GAMMA                          # rad/s/T
GBAR = GAMMA / (2 * math.pi)               # Hz/T
F_BENCH = read("ch11", "larmor_frequency_bench")
BENCH = {"g": 10e-3, "slew": 30.0, "b1": 20e-6}      # A-260; 20 uT is the transmitter of chapter 11
CLINIC = {"g": 45e-3, "slew": 200.0, "b1": 15e-6}    # A-280 for B1


# [start: bloch]
def bloch(b1, g, dt, z, offset=0.0, start=(0.0, 0.0, 1.0)):
    """Turn M at every place z about the effective field, step by step.
    b1 (complex, T) and g (T/m): one value for each step dt.
    offset: Hz above the reference. Returns Mx + i My and Mz."""
    z = np.atleast_1d(np.asarray(z, float))
    m = np.repeat(np.array(start, float)[:, None], z.size, axis=1)
    for b, gz in zip(b1, g):
        w = np.array([np.full(z.size, GAMMA * b.real),
                      np.full(z.size, GAMMA * b.imag),
                      GAMMA * gz * z + 2 * math.pi * offset])
        size = np.linalg.norm(w, axis=0)
        n = w / np.where(size == 0, 1, size)
        c, s = np.cos(size * dt), np.sin(size * dt)
        # clockwise about n, because gamma > 0
        m = m * c + np.cross(m, n, axis=0) * s \
            + n * np.sum(n * m, axis=0) * (1 - c)
    return m[0] + 1j * m[1], m[2]
# [end: bloch]


def steps(duration, dt):
    return (np.arange(int(round(duration / dt))) + 0.5) * dt


# [start: sinc]
def windowed_sinc(tbw, duration, flip, dt=4e-6, window=0.5):
    """B1(t) in tesla. window 0: cut sinc, 0.5: Hann, 0.46: Hamming."""
    t = steps(duration, dt) - duration / 2
    shape = np.sinc(tbw * t / duration) \
        * (1 - window + window * np.cos(2 * math.pi * t / duration))
    return shape * flip / (GAMMA * shape.sum() * dt) + 0j
# [end: sinc]


def hard(duration, flip, dt=1e-6):
    n = int(round(duration / dt))
    return np.full(n, flip / (GAMMA * n * dt), complex)


def rephase(m, z, area):
    """A gradient area (T s/m, signed) after the pulse only turns the phase."""
    return m * np.exp(-2j * math.pi * GBAR * area * z)


def fourier(b1, g, dt, z, area=0.0):
    """Small flip angles: every step leaves i gamma B1 dt, then turned by the gradient still to come."""
    t = np.arange(len(b1)) + 0.5
    k = GBAR * (g * dt * (len(b1) - t) + area)
    return 1j * GAMMA * dt * np.exp(-2j * math.pi * np.outer(np.atleast_1d(z), k)) @ b1


def width(z, m, level=0.5):
    a = np.abs(m)
    i = np.nonzero(a >= level * a[len(a) // 2])[0]
    return float(z[i[-1]] - z[i[0]])


def shape_factors(b1):
    """(area over peak area, energy over the energy of a rectangular pulse of equal angle and duration)"""
    a = np.abs(b1)
    return float(abs(b1.sum()) / len(b1) / a.max()), float(np.mean(a**2) / abs(np.mean(b1))**2)


def forward(b1, dt):
    """Coefficients of the two polynomials A(w), B(w) of hard pulses."""
    A, B = np.zeros(len(b1), complex), np.zeros(len(b1), complex)
    A[0] = 1
    for n, b in enumerate(b1):
        c = math.cos(GAMMA * abs(b) * dt / 2)
        s = 1j * math.sin(GAMMA * abs(b) * dt / 2) * np.exp(1j * np.angle(b))
        if n:
            B = np.roll(B, 1)              # free precession: times w
        A, B = c * A - np.conj(s) * B, s * A + c * B
    return A, B


# [start: slr]
def inverse(A, B, dt):
    """Peel off one hard pulse after another, the last one first."""
    A, B, b1 = A.copy(), B.copy(), np.zeros(len(B), complex)
    for n in range(len(B) - 1, -1, -1):
        ratio = B[0] / A[0]                # i tan(phi/2) e^(i phase)
        phi = 2 * math.atan(abs(ratio))
        phase = np.angle(ratio) - math.pi / 2
        b1[n] = phi / (GAMMA * dt) * np.exp(1j * phase)
        c = math.cos(phi / 2)
        s = 1j * math.sin(phi / 2) * np.exp(1j * phase)
        A, B = c * A + np.conj(s) * B, -s * A + c * B
        B = np.append(B[1:], 0)            # undo the precession
        A[-1] = 0
    return b1
# [end: slr]


def partner(B, pad=16):
    """A(w) with |A|^2 + |B|^2 = 1 and no zero inside the unit circle."""
    n = 2 ** math.ceil(math.log2(pad * len(B)))
    size = np.sqrt(np.maximum(1 - np.abs(np.fft.fft(B, n))**2, 1e-14))
    c = np.fft.fft(np.log(size)) / n
    c[1:n // 2] *= 2
    c[n // 2 + 1:] = 0
    return np.fft.fft(np.exp(np.fft.ifft(c) * n))[:len(B)] / n


def bandwidth_filter(n, tbw, d1, d2):
    """Least-squares low-pass filter with gain 1 (n odd): the ideal |b| divided by its height.
    The width of the transition uses the filter estimate of Pauly 1991 as printed in open programs."""
    l1, l2 = math.log10(d1), math.log10(d2)
    dinf = (5.309e-3 * l1**2 + 7.114e-2 * l1 - 4.761e-1) * l2 + (-2.66e-3 * l1**2 - 5.941e-1 * l1 - 4.278e-1)
    w = dinf / tbw
    f = np.array([0, (1 - w) * tbw, (1 + w) * tbw, n]) / n
    return firls(n, f, [1, 1, 0, 0], weight=[1, d1 / d2])


def slr(kind, flip, tbw, duration, n=501, d1=0.01, d2=0.01):
    """kind: excitation, inversion, refocusing. d1, d2: ripple of the slice inside and outside.
    Returns b1 (T) and dt."""
    r1, r2 = {"excitation": (math.sqrt(d1 / 2), d2 / math.sqrt(2)), "inversion": (d1 / 8, math.sqrt(d2 / 2)),
              "refocusing": (d1 / 4, math.sqrt(d2))}[kind]
    b = math.sin(flip / 2) * bandwidth_filter(n, tbw, r1, r2)
    peak = np.abs(np.fft.fft(b, 16384)).max()
    if peak > 0.99999:                     # |b| cannot exceed 1
        b = b / peak * 0.99999
    dt = duration / n
    return inverse(partner(1j * b), 1j * b, dt), dt


def spinor(b1, g, dt, z, offset=0.0):
    """(a, b) of chapter 9 after the pulse, for every z; free precession factored as in the text"""
    A, B = forward(b1, dt)
    phi = 2 * math.pi * (GBAR * g * np.atleast_1d(z) + offset) * dt
    w = np.exp(-1j * np.outer(phi, np.arange(len(b1))))
    return w @ A, w @ B


# [start: energy]
def energy(b1, dt):
    """Integral of B1^2 dt in uT^2 ms: the heat of a pulse is proportional to it."""
    return float(np.sum(np.abs(b1)**2) * dt * 1e15)
# [end: energy]


# [start: verse]
def verse(b1, g0, dt, duration, gmax, slew, fine=20):
    """Same path in k, other speed: the gradient follows c / |B1|, below gmax and slew;
    c is chosen so that the pulse lasts `duration`. Returns b1, g on the raster dt."""
    n = len(b1)
    area = g0 * dt * n                     # T s/m
    s = (np.arange(n * fine) + 0.5) / (n * fine) * area
    ds = area / (n * fine)
    w = np.interp(s, (np.arange(n) + 0.5) / n * area, np.real(b1)) / g0     # B1 / G on the path

    def speed(c):
        v = np.minimum(c / np.maximum(np.abs(w), 1e-9), gmax)**2
        v[0], v[-1] = min(v[0], 2 * slew * ds), min(v[-1], 2 * slew * ds)
        for i in range(1, len(v)):
            v[i] = min(v[i], v[i - 1] + 2 * slew * ds)
        for i in range(len(v) - 2, -1, -1):
            v[i] = min(v[i], v[i + 1] + 2 * slew * ds)
        return np.sqrt(v)
    lo, hi = 1e-9, 1e-3
    for _ in range(50):
        c = math.sqrt(lo * hi)
        lo, hi = (c, hi) if np.sum(ds / speed(c)) > duration else (lo, c)
    g = speed(c)
    t = np.concatenate([[0], np.cumsum(ds / g)])
    edges = np.linspace(0, t[-1], int(round(duration / dt)) + 1)
    path = np.interp(edges, t, np.arange(len(t)) * ds)
    turn = np.interp(path, np.arange(len(t)) * ds, np.concatenate([[0], np.cumsum(w * ds)]))
    h = edges[1] - edges[0]
    return np.diff(turn) / h + 0j, np.diff(path) / h, h
# [end: verse]


def spinor_path(b1, g, dt, z, offset=0.0):
    """(a, b) step by step for a gradient that changes; symmetric precession, half before and half after"""
    z = np.atleast_1d(z)
    a, b = np.ones(z.size, complex), np.zeros(z.size, complex)
    for x, gz in zip(b1, g):
        half = np.exp(0.5j * math.pi * (GBAR * gz * z + offset) * dt)
        c = math.cos(GAMMA * abs(x) * dt / 2)
        s = 1j * math.sin(GAMMA * abs(x) * dt / 2) * np.exp(1j * np.angle(x))
        a, b = a * half, b / half
        a, b = c * a - np.conj(s) * b, s * a + c * b
        a, b = a * half, b / half
    return a, b


def secant(bw, mu, b1max, cut=0.01, dt=2e-5):
    """Hyperbolic secant: amplitude sech, frequency sweep of total width bw (Hz). Returns b1, dt."""
    beta = math.pi * bw / mu
    half = math.acosh(1 / cut) / beta
    t = steps(2 * half, dt) - half
    return b1max / np.cosh(beta * t) * np.exp(1j * mu * np.log(np.cosh(beta * t))), dt


def secant_mz(bw, mu, b1max, offset):
    """Exact Mz/M0 after an uncut hyperbolic secant."""
    beta = math.pi * bw / mu
    x, w1 = math.pi * np.asarray(offset, float) / beta, GAMMA * b1max / beta
    root = np.sqrt(complex(w1**2 - mu**2))
    u, v = math.pi * (x + mu / 2), math.pi * (x - mu / 2)
    return np.tanh(u) * np.tanh(v) + np.real(np.cos(math.pi * root)) / np.cosh(u) / np.cosh(v)


def crosstalk(order, gap, tr, t1, thickness, tbw=4.0, repeats=12, active=None, mid=None):
    """Signal of the middle slice over the signal of a slice alone, 90 degree pulses, Mxy destroyed before each pulse.
    order: slice numbers in time order, equally spaced in tr, or in its first part `active` (s) with a pause after it; gap: fraction of the thickness."""
    z = np.linspace(-1.5, 1.5, 601) * thickness
    g = tbw / (GBAR * thickness * 2e-3)
    b1 = windowed_sinc(tbw, 2e-3, math.pi / 2, dt=2e-5)
    mid = len(order) // 2 if mid is None else mid
    prof = {n: bloch(b1, np.full(len(b1), g), 2e-5, z - (n - mid) * thickness * (1 + gap)) for n in order}
    out = []
    for used in (order, [mid]):
        mz = np.ones(z.size)
        step = (active or tr) / len(order) if len(used) > 1 else tr
        waits = [step] * (len(used) - 1) + [tr - step * (len(used) - 1)]
        for _ in range(repeats):
            for n, wait in zip(used, waits):
                if n == mid:
                    s = abs(np.sum(rephase(prof[n][0], z, -g * 2e-3 / 2 * 1.04) * mz))
                mz = 1 + (mz * prof[n][1] - 1) * math.exp(-wait / t1)
        out.append(s)
    return out[0] / out[1]


def echo_train(flip, n=16, count=4096):
    """Echo amplitudes for equal refocusing angles, B1 along the magnetization, uniform slices, no relaxation."""
    phase = np.exp(-2j * math.pi * np.arange(count) / count)       # between pulse and echo, with crushers
    m, mz = np.full(count, 1j, complex), np.zeros(count)
    c, s, out = math.cos(flip), math.sin(flip), []
    for _ in range(n):
        m = m * phase
        x = m.real * c - mz * s            # rotation about y'
        mz = m.real * s + mz * c
        m = (x + 1j * m.imag) * phase
        out.append(abs(m.mean()))
    return out


# ---------------------------------------------------------------- the numbers of the lessons
DZ = 5e-3
G_B, BW_B = BENCH["g"], GBAR * BENCH["g"] * DZ
T_B = 4 / BW_B                             # 90 degree pulse of the bench, time-bandwidth product 4
RAMP_B = G_B**2 / BENCH["slew"] / 2
TUBE = np.linspace(-0.05, 0.05, 4001)      # A-281: the tube is 100 mm long, the plug 10 mm
Z = np.linspace(-0.015, 0.015, 3001)


def tubes(m):
    """Signals of the full tube and of the tube with the plug, in millimetres of fully excited water."""
    keep_ = np.abs(TUBE) >= 5e-3
    step = (TUBE[1] - TUBE[0]) * 1e3
    return abs(m.sum()) * step, abs((m * keep_).sum()) * step


def bench_slice(b1, dt, area, offset=0.0):
    m, _ = bloch(b1, np.full(len(b1), G_B), dt, TUBE, offset)
    return tubes(rephase(m, TUBE, area))


def a_selection():
    b = hard(294e-6, math.pi / 2)
    m, _ = bloch(b, np.full(len(b), G_B), 1e-6, Z)
    full, plug = bench_slice(b, 1e-6, RAMP_B)
    f2, p2 = bench_slice(b, 1e-6, -0.5 * G_B * 294e-6)
    write_output(__file__, "a_selection", [
        f"bench: {GBAR * G_B * 1e-6:.4f} kHz/mm; band for 5 mm {BW_B:.0f} Hz; z = 20 mm needs {GBAR * G_B * 0.02:.0f} Hz",
        f"clinic, 45 mT/m: band for 5 mm {GBAR * 45e-3 * DZ:.0f} Hz",
        f"rectangular 294 us: width at half height {width(Z, m) * 1e3:.1f} mm, in frequency {width(Z, m) * GBAR * G_B:.0f} Hz",
        f"signal after the ramp, no rephasing: full tube {full:.2f}, plug tube {plug:.2f} (mm of water, of 100 and 90)",
        f"with the half area reversed: {f2:.2f} and {p2:.2f}, ratio {p2 / f2:.3f}"] + scene_remainders(b))
    write_csv("ch14-hard.csv", ("z", "mxy"), [(x * 1e3, abs(y)) for x, y in zip(Z[::10], m[::10])])


def scene_remainders(b):
    """Vector sums of the 10 mm in the middle and of the rest, for several ways to switch the gradient off."""
    m, _ = bloch(b, np.full(len(b), G_B), 1e-6, TUBE)
    inside, step = np.abs(TUBE) < 5e-3, (TUBE[1] - TUBE[0]) * 1e3
    out = [f"share of the arrows (sizes) outside the plug {np.abs(m[~inside]).sum() / np.abs(m).sum():.3f}"]
    for name, area in (("no ramp", 0), ("50 T/m/s", G_B**2 / 100), ("30 T/m/s", RAMP_B), ("20 T/m/s", G_B**2 / 40)):
        r = rephase(m, TUBE, area)
        mid, rest = r[inside].sum() * step, r[~inside].sum() * step
        sign = "same" if (mid / rest).real > 0 else "opposite"
        out.append(f"{name}: middle {abs(mid):.2f}, rest {abs(rest):.2f}, {sign} direction, full tube {abs(mid + rest):.2f}")
    return out


def b_smalltip():
    lines = []
    for z in (0, 1 / (6 * GBAR * G_B * 1e-4), 1 / (3 * GBAR * G_B * 1e-4), 1 / (GBAR * G_B * 1e-4)):
        turn = GBAR * G_B * 1e-4 * z
        s = abs(sum(np.exp(-2j * math.pi * turn * n) for n in range(3)))
        b = np.zeros(201, complex)         # three pulses of 5 degrees, 0.1 ms apart, step 1 us
        b[[0, 100, 200]] = math.radians(5) / (GAMMA * 1e-6)
        m, _ = bloch(b, np.full(201, G_B), 1e-6, [z])
        lines.append(f"z {z * 1e3:5.2f} mm: {turn:.3f} turn per interval, sum of arrows {s:.3f} x 5 deg = "
                     f"{math.radians(5) * s:.4f}, Bloch {abs(m[0]):.4f}")
    write_output(__file__, "b_smalltip", lines)


def c_rephase():
    b = windowed_sinc(4, T_B, math.pi / 2)
    T = len(b) * 4e-6
    m, _ = bloch(b, np.full(len(b), G_B), 4e-6, Z)
    area = G_B * T / 2
    step = (Z[1] - Z[0]) * 1e3
    s = lambda f: abs(rephase(m, Z, -area * f).sum()) * step
    fr = np.linspace(-0.2, 2.2, 241)
    best = max(np.linspace(0.9, 1.2, 301), key=s)
    small = windowed_sinc(4, T_B, math.radians(5))
    ms, _ = bloch(small, np.full(len(b), G_B), 4e-6, Z)
    bs = max(np.linspace(0.9, 1.2, 301), key=lambda f: abs(rephase(ms, Z, -area * f).sum()))
    need = area + RAMP_B
    flat = need / G_B - G_B / BENCH["slew"]
    tc, gc = 1.6e-3, 4 / 1.6e-3 / GBAR / DZ
    ac = gc * tc / 2 + gc**2 / CLINIC["slew"] / 2
    write_output(__file__, "c_rephase", [
        f"half area {area * 1e6:.2f} mT ms/m = {GBAR * area:.0f} turns/m: {GBAR * area * DZ:.2f} turns across 5 mm",
        f"signal (mm): none {s(0):.3f}, half area {s(1):.3f}, best {s(best):.3f} at factor {best:.3f}; at 5 deg {bs:.3f}",
        f"bench: ramp {RAMP_B * 1e6:.2f}, rephaser {need * 1e6:.2f} mT ms/m, flat {flat * 1e3:.2f}, total {(need / G_B + G_B / BENCH['slew']) * 1e3:.2f} ms",
        f"clinic 1.6 ms: G {gc * 1e3:.2f} mT/m, area {ac * 1e6:.2f}, triangle peak {math.sqrt(ac * 200) * 1e3:.1f} mT/m, {2 * math.sqrt(ac / 200) * 1e3:.2f} ms"])
    write_csv("ch14-rephase.csv", ("factor", "signal"), [(f, s(f) / s(best)) for f in fr])


def d_sinc():
    lines, rows, prof = [], {}, {}
    for tbw, win in ((2, 0.5), (4, 0.0), (4, 0.5), (8, 0.5)):
        t = tbw / BW_B
        b = windowed_sinc(tbw, t, math.pi / 2, window=win)
        m, _ = bloch(b, np.full(len(b), G_B), 4e-6, Z)
        a = np.abs(m)
        edge = Z[(Z > 0) & (a < 0.9)][0], Z[(Z > 0) & (a > 0.1)][-1] if tbw > 3 or win else 0
        inner = Z[(Z > 0) & (a < 0.9)][0]
        outer = Z[(Z > inner) & (a < 0.1)][0]
        eta, chi = shape_factors(b)
        name = f"{tbw}{'h' if win else 'c'}"
        rows[name], prof[name] = b, a
        lines.append(f"TBW {tbw} {'Hann' if win else 'cut '}: {t * 1e3:.2f} ms, peak {np.abs(b).max() * 1e6:5.2f} uT, area factor {eta:.3f}, "
                     f"width {width(Z, m) * 1e3:.2f} mm, 90 to 10 % in {(outer - inner) * 1e3:.2f} mm, beyond 5 mm at most {a[np.abs(Z) > 5e-3].max():.3f}, energy {energy(b, 4e-6):.1f}")
    lines.append(f"5 mm at 45 mT/m and TBW 4: {4 / (GBAR * 45e-3 * DZ) * 1e3:.3f} ms, "
                 f"peak {np.abs(windowed_sinc(4, 4 / (GBAR * 45e-3 * DZ), math.pi / 2, dt=1e-6)).max() * 1e6:.1f} uT; "
                 f"15 uT allows {T_B * np.abs(rows['4h']).max() / 15e-6 * 1e3:.2f} ms")
    write_output(__file__, "d_sinc", lines)
    for name in rows:
        b = rows[name]
        write_csv(f"ch14-b1-{name}.csv", ("t", "b1"), [((i + 0.5) * 4e-3 - len(b) * 2e-3, x.real * 1e6) for i, x in enumerate(b)][::4])
        write_csv(f"ch14-slice-{name}.csv", ("z", "mxy"), [(x * 1e3, y) for x, y in zip(Z[::5], prof[name][::5])])


def e_large():
    lines = []
    for deg in (10, 30, 60, 90, 180):
        b = windowed_sinc(4, T_B, math.radians(deg))
        g = np.full(len(b), G_B)
        m, mz = bloch(b, g, 4e-6, Z)
        f = np.abs(fourier(b, G_B, 4e-6, Z))
        lines.append(f"{deg:3d} deg: centre Fourier {f[len(f) // 2]:.3f}, Bloch {abs(m[len(m) // 2]):.3f}; largest difference {np.abs(f - np.abs(m)).max():.3f}; "
                     f"width Fourier {width(Z, f) * 1e3:.2f}, Bloch {width(Z, m) * 1e3 if deg < 180 else 0:.2f}, (1-Mz)/2 {width(Z, (1 - mz) / 2) * 1e3:.2f} mm")
        if deg == 180:
            zz = np.array([0, 1e-3, 1.66e-3, 2.5e-3])
            s, flip = np.abs(fourier(b, G_B, 4e-6, zz)), (1 - bloch(b, g, 4e-6, zz)[1]) / 2
            for q in range(4):
                lines.append(f"  z {zz[q] * 1e3:.2f} mm: sum of angles {math.degrees(s[q]):.0f}, inverted if they added {math.sin(s[q] / 2)**2:.2f}, Bloch {flip[q]:.2f}")
            lines.append(f"  width if the angles added {width(Z, np.sin(f / 2)**2) * 1e3:.2f} mm")
        if deg in (30, 90, 180):
            y = np.abs(m) if deg < 180 else (1 - mz) / 2
            target = f if deg < 180 else f / f.max()
            write_csv(f"ch14-large-{deg}.csv", ("z", "bloch", "fourier"), [(x * 1e3, p, q) for x, p, q in zip(Z[::10], y[::10], target[::10])])
    write_output(__file__, "e_large", lines)


def f_slr():
    q = math.radians(45)
    b = np.array([q, q]) / (GAMMA * 1e-4) + 0j
    A, B = forward(b, 1e-4)
    lines = ["two pulses of 45 deg: A = " + ", ".join(f"{x.real:+.4f}" for x in A) + "; B = i(" + ", ".join(f"{x.imag:+.4f}" for x in B) + ")"]
    for turn in (0, 0.25, 0.5):
        w = np.exp(-2j * math.pi * turn)
        a_, b_ = A[0] + A[1] * w, B[0] + B[1] * w
        lines.append(f"  {turn:.2f} turn between: |b|^2 {abs(b_)**2:.4f}, Mz {1 - 2 * abs(b_)**2:+.4f}, Mxy {2 * abs(a_ * b_):.4f}")
    A, B = forward(np.radians([60, 30]) / (GAMMA * 1e-4) + 0j, 1e-4)
    lines.append(f"60 then 30 deg: constant terms {A[0].real:.3f} and {B[0].imag:.3f}, ratio {B[0].imag / A[0].real:.3f} = tan {math.degrees(math.atan(B[0].imag / A[0].real)):.0f} deg")
    p, dt = slr("excitation", math.pi / 2, 4, T_B)
    h = windowed_sinc(4, T_B, math.pi / 2)
    for name, x, d in (("SLR", p, dt), ("Hann", h, 4e-6)):
        m, _ = bloch(x, np.full(len(x), G_B), d, Z)
        a = np.abs(m)
        inner = Z[(Z > 0) & (a < 0.9)][0]
        outer = Z[(Z > inner) & (a < 0.1)][0]
        lines.append(f"{name} 90: peak {np.abs(x).max() * 1e6:.2f} uT, width {width(Z, m) * 1e3:.2f} mm, 90 to 10 % in {(outer - inner) * 1e3:.2f} mm, "
                     f"beyond 5 mm {a[np.abs(Z) > 5e-3].max():.4f}, energy {energy(x, d):.1f}")
        if name == "SLR":
            write_csv("ch14-slr90.csv", ("z", "mxy"), [(u * 1e3, v) for u, v in zip(Z[::5], a[::5])])
    write_output(__file__, "f_slr", lines)


def g_refocus():
    lines = []
    for name, x, d in (("Hann", windowed_sinc(4, T_B, math.pi), 4e-6), ("SLR", *slr("refocusing", math.pi, 4, T_B))):
        A, B = spinor(x, G_B, d, Z)
        q = np.abs(B)**2
        lines.append(f"{name} 180, 1.88 ms: peak {np.abs(x).max() * 1e6:.1f} uT, width of |b|^2 {width(Z, q) * 1e3:.2f} mm, energy {energy(x, d):.0f}")
        write_csv(f"ch14-refocus-{name.lower()}.csv", ("z", "q"), [(u * 1e3, v) for u, v in zip(Z[::5], q[::5])])
        peak = np.abs(x).max()
    for name, lim in (("bench", BENCH["b1"]), ("clinic", CLINIC["b1"])):
        t = T_B * peak / lim
        lines.append(f"{name}: at {lim * 1e6:.0f} uT at least {t * 1e3:.2f} ms, band {4 / t:.0f} Hz, G {4 / t / GBAR / DZ * 1e3:.2f} mT/m, fat shift {434 * t / 4 * 5:.2f} mm")
    for d1, d2 in ((0.001, 0.01), (0.05, 0.01), (0.01, 0.001)):
        x, _ = slr("refocusing", math.pi, 4, T_B, d1=d1, d2=d2)
        lines.append(f"errors {d1:.1%} inside, {d2:.1%} outside: peak {np.abs(x).max() * 1e6:.1f} uT, shortest at 15 uT {T_B * np.abs(x).max() / 15e-6 * 1e3:.2f} ms")
    write_output(__file__, "g_refocus", lines)


def h_neighbours():
    drift = 1.2e-3 * F_BENCH
    p, dt = slr("excitation", math.pi / 2, 4, T_B)
    lines = [f"fat 434 Hz: {434 / 2500 * 5:.2f} mm at 2.5 kHz, {434 / 1000 * 5:.2f} mm at 1 kHz; bench fat {3.4e-6 * F_BENCH:.1f} Hz = {3.4e-6 * F_BENCH / BW_B * 5:.3f} mm",
             f"bench drift {drift:.0f} Hz per degree = {drift / (GBAR * G_B) * 1e3:.2f} mm"]
    for deg in (0, 0.1, 0.2, 0.3, 0.4, 0.5, 1.0):
        full, plug = bench_slice(p, dt, -0.52 * G_B * T_B, deg * drift)
        lines.append(f"  {deg:.1f} degree: plug tube / full tube {plug / full:.4f}")
    for tr in (0.5, 3.0):
        for gap in (0.0, 0.1, 0.2):
            s = crosstalk(list(range(9)), gap, tr, 0.84, DZ)
            i = crosstalk([0, 2, 4, 6, 8, 1, 3, 5, 7], gap, tr, 0.84, DZ)
            lines.append(f"TR {tr} s, gap {gap:.0%}: in order {s:.3f}, every second slice first {i:.3f}")
    order = [0, 2, 4, 6, 8, 1, 3, 5, 7]
    lines.append(f"TR 3 s, no gap, all excitations in 1.5 s and a pause: first group {crosstalk(order, 0, 3, 0.84, DZ, active=1.5, mid=4):.3f}, second group {crosstalk(order, 0, 3, 0.84, DZ, active=1.5, mid=3):.3f}")
    t = np.linspace(-0.5, 0.5, 2001)
    for n in (2, 3, 4):
        e = lambda ph: np.abs(sum(np.exp(2j * math.pi * (4 * 6 * k * t) + 1j * f) for k, f in enumerate(ph)) * np.sinc(4 * t) * (0.5 + 0.5 * np.cos(2 * math.pi * t))).max()
        rng = np.random.default_rng(1)
        lines.append(f"{n} slices at once: peak {e(np.zeros(n)):.2f} with equal phases, best of 4000 random phase sets {min(e(rng.uniform(0, 2 * math.pi, n)) for _ in range(4000)):.2f}")
    write_output(__file__, "h_neighbours", lines)


def i_sar():
    lines, rows = [], []
    for deg in (30, 60, 90, 120, 150, 180):
        x, d = slr("refocusing", math.radians(deg), 4, T_B)
        e = float(np.sum(np.abs(GAMMA * x)**2) * d) / BW_B
        i = -8 * math.log(max(math.cos(math.radians(deg) / 2), 1e-9))
        lines.append(f"{deg:3d} deg: alpha^2 {math.radians(deg)**2:.2f}, SLR {e:.2f}, lower bound for a perfect slice {i:.2f}")
    for deg in np.linspace(0, 172, 87):
        rows.append((deg, math.radians(deg)**2, -8 * math.log(math.cos(math.radians(deg) / 2))))
    write_csv("ch14-energy.csv", ("deg", "square", "ideal"), rows)
    write_csv("ch14-energy-slr.csv", ("deg", "e"), [(deg, float(lines[k].split("SLR ")[1].split(",")[0])) for k, deg in enumerate((30, 60, 90, 120, 150, 180))])
    h = hard(1e-3, math.pi / 2)
    lines.append(f"rectangular 90 deg, 1 ms: {energy(h, 1e-6):.1f} uT^2 ms; 0.5 ms: {energy(hard(0.5e-3, math.pi / 2), 1e-6):.1f}")
    lines.append(f"(3/1.5)^2 = 4; from 3.5 and 2 uT: {(3.5 / 2)**2:.2f}; (127.7/2.129)^2 = {(127.731 / F_BENCH * 1e6)**2:.0f}")
    lines.append(f"2 W/kg for 6 minutes, 3.5 kJ/kg/K, no cooling: {2 * 360 / 3500:.2f} K")
    write_output(__file__, "i_sar", lines)


def j_budget():
    lines, slices, n, tr = [], 20, 16, 4.0
    ex, d = slr("excitation", math.pi / 2, 4, 2e-3)
    e90 = energy(ex, d)
    lines.append(f"90 deg 2 ms: peak {np.abs(ex).max() * 1e6:.1f} uT, energy {e90:.1f}; allowed per refocusing pulse {(4 * tr * 1e3 / slices - e90) / n:.1f}")

    def total(e):
        ms = slices * (e90 + n * e) / (tr * 1e3)
        return f"B1rms {math.sqrt(ms):.2f} uT, {ms / 4:.0%} of the limit"
    p180, d180 = slr("refocusing", math.pi, 4, T_B)
    t = T_B * np.abs(p180).max() / CLINIC["b1"]
    p, d = slr("refocusing", math.pi, 4, t)
    lines.append(f"180 deg, {t * 1e3:.2f} ms: peak {np.abs(p).max() * 1e6:.1f}, energy {energy(p, d):.1f}; {total(energy(p, d))}")
    T = 4e-3
    g0 = 4 / T / GBAR / DZ
    p, d = slr("refocusing", math.radians(120), 4, T)
    lines.append(f"120 deg, 4 ms, G {g0 * 1e3:.2f}: peak {np.abs(p).max() * 1e6:.2f}, energy {energy(p, d):.1f}; {total(energy(p, d))}")
    v, gv, h = verse(p, g0, d, T, 7e-3, CLINIC["slew"])
    mid = gv[len(gv) // 3:2 * len(gv) // 3].min()
    lines.append(f"the same with VERSE, at most 7 mT/m: peak {np.abs(v).max() * 1e6:.2f}, energy {energy(v, h):.1f}, G in the middle {mid * 1e3:.2f}; {total(energy(v, h))}")
    for off in (0, -100, -434):
        for name, x, gg, dd in (("plain", p, np.full(len(p), g0), d), ("VERSE", v, gv, h)):
            q = np.abs(spinor_path(x, gg, dd, Z, off)[1])**2
            k = np.nonzero(q > 0.5 * q.max())[0]
            lines.append(f"  {name} {off:5d} Hz: from {Z[k[0]] * 1e3:.2f} to {Z[k[-1]] * 1e3:.2f} mm, highest {q.max():.2f}")
            if off != -434:
                write_csv(f"ch14-verse-{name.lower()}{'-off' if off else ''}.csv", ("z", "q"), [(u * 1e3, w) for u, w in zip(Z[::10], q[::10])])
    gx = 4 / 2e-3 / GBAR / DZ
    for name, x, gg, dd in (("plain", p, np.full(len(p), g0), d), ("VERSE", v, gv, h)):
        s = []
        for off in (0, 100, 200, -434):
            m = np.abs(bloch(ex, np.full(len(ex), gx), 2e-3 / len(ex), Z, off)[0])
            s.append(np.sum(m * np.abs(spinor_path(x, gg, dd, Z, off)[1])**2))
        lines.append(f"  {name}: signal after both pulses at 100, 200, -434 Hz: " + ", ".join(f"{q / s[0]:.2f}" for q in s[1:]))
    v10, _, h10 = verse(p, g0, d, T, 10e-3, CLINIC["slew"])
    lines.append(f"VERSE below 10 mT/m: energy {energy(v10, h10):.1f}")
    share = slices * (2 + n * 4) / (tr * 1e3)
    m, _ = bloch(ex, np.full(len(ex), gx), 2e-3 / len(ex), Z)
    lines.append(f"transmitter on {share:.0%} of the time; clinic 90: width {width(Z, m) * 1e3:.2f} mm, G {gx * 1e3:.2f}, rephaser {(gx * 1e-3 + gx**2 / 2 / CLINIC['slew']) * 1e6:.2f} mT ms/m")
    pub = {"clinic_excitation_duration": rec(2e-3, "s", "90 degree SLR pulse of the clinical design, 5 mm, 9.4 mT/m"),
           "clinic_excitation_peak": rec(float(np.abs(ex).max()), "T", "its largest B1"),
           "clinic_excitation_energy": rec(e90, "uT^2 ms", "its integral of B1^2"),
           "clinic_refocusing_duration": rec(T, "s", "120 degree SLR pulse with VERSE, 5 mm"),
           "clinic_refocusing_peak_verse": rec(float(np.abs(v).max()), "T", "its largest B1"),
           "clinic_transmit_share": rec(share, "1", "share of time with RF on: 20 slices, 1 + 16 pulses, TR 4 s")}
    e120 = echo_train(math.radians(120))
    lines.append(f"echo train at 120 deg: first {e120[0]:.2f}, second {e120[1]:.2f}, mean of the later ones {np.mean(e120[5:]):.3f}")
    write_csv("ch14-verse-wave.csv", ("t", "b0", "g0", "b1", "g1"),
              [((k + 0.5) * d * 1e3, p[k].real * 1e6, g0 * 1e3, v[min(int(k * d / h), len(v) - 1)].real * 1e6, gv[min(int(k * d / h), len(v) - 1)] * 1e3) for k in range(0, len(p), 3)])
    b, d = slr("excitation", math.pi / 2, 4, T_B)
    full, plug = bench_slice(b, d, -0.52 * G_B * T_B)
    m, _ = bloch(b, np.full(len(b), G_B), d, Z)
    lines.append(f"bench: {T_B * 1e3:.2f} ms, peak {np.abs(b).max() * 1e6:.1f} uT, width {width(Z, m) * 1e3:.2f} mm, full {full:.2f}, plug {plug:.3f}, ratio {plug / full:.4f}, "
                 f"energy {energy(b, d):.1f}, B1rms at 1 s {math.sqrt(energy(b, d) / 1000):.3f} uT")
    write_output(__file__, "j_budget", lines)
    publish("ch14", {**pub,
        "bench_slice_pulse_duration": rec(T_B, "s", "90 degree SLR pulse for 5 mm at 10 mT/m, time-bandwidth product 4"),
        "bench_slice_pulse_peak": rec(float(np.abs(b).max()), "T", "its largest B1"),
        "clinic_refocusing_energy_verse": rec(energy(v, h), "uT^2 ms", "120 degrees, 5 mm, 4 ms, VERSE below 7 mT/m"),
        "clinic_b1rms_criterion": {"value": 2e-6, "unit": "T", "note": "design criterion of this book, no limit of the body: at 3 T two simulated bodies reach a whole-body, head or partial-body SAR limit of the normal mode at this B1+rms or above; no implant, no local burn",
                                     "tag": "document", "source": "Yao et al. 2021 (yao2021induced)", "retrieved": "2026-12-24"}})


def rec(value, unit, note):
    return {"value": value, "unit": unit, "note": note, "tag": "computed", "source": "companion/ch14/pulses.py", "retrieved": "2026-12-24"}


def k_adiabatic():
    lines, cut = [], []
    b, d = secant(1000, 5, 15e-6)
    zero = np.zeros(len(b))
    lines.append(f"sweep 1000 Hz, mu 5, 15 uT: {len(b) * d * 1e3:.1f} ms, energy {energy(b, d):.0f}; threshold {1000 / (2 * GBAR) * 1e6:.1f} uT")
    t = T_B * 41.4 / 15
    lines.append(f"SLR inversion of the same band at 1000 Hz: energy {energy(*slr('inversion', math.pi, 4, 4e-3)):.0f}")
    for u in (6, 8, 10, 12, 15, 20, 25):
        x, _ = secant(1000, 5, u * 1e-6)
        cut.append((u, bloch(x, zero, d, [0.0])[1][0], math.cos(math.pi * u / 15)))
        lines.append(f"  {u} uT: Mz {cut[-1][1]:+.3f}, exact without the cut {float(secant_mz(1000, 5, u * 1e-6, 0)):+.3f}, rectangular pulse {cut[-1][2]:+.3f}")
    write_output(__file__, "k_adiabatic", lines)
    off = np.linspace(-1200, 1200, 121)
    for u in (8, 15, 22.5):
        x, _ = secant(1000, 5, u * 1e-6, dt=4e-5)
        g = np.full(len(x), 1 / GBAR)      # 1 Hz per metre: z is the offset
        write_csv(f"ch14-hs-{int(u)}.csv", ("f", "mz"), list(zip(off, bloch(x, g, 4e-5, off)[1])))
    t = (np.arange(len(b)) + 0.5) * d * 1e3
    f = -np.gradient(np.unwrap(np.angle(b)), d) / 2 / math.pi
    write_csv("ch14-hs-wave.csv", ("t", "b1", "f"), [(x, abs(y) * 1e6, w) for x, y, w in list(zip(t, b, f))[::8]])


def x_exercises():
    g = 6 / 1.5e-3 / GBAR / 3e-3
    lines = [f"3 mm, TBW 6, 1.5 ms: band {6 / 1.5e-3:.0f} Hz, G {g * 1e3:.1f} mT/m, z = -30 mm: {-GBAR * g * 0.03:.0f} Hz",
             f"hard pulse 0.5 ms 90 deg, offsets 500 and 1000 Hz: " + ", ".join(f"{abs(bloch(hard(0.5e-3, math.pi / 2), np.zeros(500), 1e-6, [0.], f)[0][0]):.3f}" for f in (500, 1000)),
             f"15 to 25 deg and 1.5 to 3 T: {(25 / 15)**2:.2f}, {4 * (25 / 15)**2:.1f}"]
    b = windowed_sinc(4, T_B, math.pi / 2)
    m, _ = bloch(b, np.full(len(b), G_B), 4e-6, Z)
    two = b * 2 * np.cos(2 * math.pi * GBAR * G_B * 0.01 * (steps(len(b) * 4e-6, 4e-6) - T_B / 2))
    m2, _ = bloch(two, np.full(len(b), G_B), 4e-6, Z)
    lines.append(f"two slices at +-10 mm: peak {np.abs(two).max() * 1e6:.1f} uT, Mxy at +10 mm {abs(m2[np.argmin(np.abs(Z - 0.01))]):.3f}, energy ratio {energy(two, 4e-6) / energy(b, 4e-6):.2f}")
    write_output(__file__, "x_exercises", lines)


def main():
    for f in (a_selection, b_smalltip, c_rephase, d_sinc, e_large, f_slr, g_refocus, h_neighbours, i_sar, j_budget, k_adiabatic, x_exercises):
        f()


if __name__ == "__main__":
    main()
