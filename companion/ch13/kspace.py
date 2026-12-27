"""Chapter 13: from the voltage of one coil to k-space. Run it to write every number and plot:

    python companion/ch13/kspace.py

Signs of the book: Mxy turns as exp(-i w0 t); the receiver multiplies by 2 exp(+i wref t); a field excess
G x therefore gives exp(-i 2 pi k x) with k = gammabar * integral of G dt, and an offset Df above the
reference gives exp(-i 2 pi Df t). Lengths in m, times in s, gradients in T/m, k in turns per metre.
"""
from __future__ import annotations

import math
import os
import sys

import numpy as np
from scipy.special import j1

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import ROOT, keep, publish, read, write_csv, write_output  # noqa: E402
from ch11 import nmr  # noqa: E402

GBAR = nmr.GAMMA / (2 * math.pi)          # Hz/T
F_BENCH = read("ch11", "larmor_frequency_bench")

# the closed box on the bench (A-260, A-261, A-262)
TUBE, RADIUS = 0.020, 0.004               # tube axes at (+-20, +-20) mm, inner radius
T1, T2, HWHM = 0.200, 0.150, 10e-6 * F_BENCH
T2S = 1 / (1 / T2 + 2 * math.pi * HWHM)
BENCH = {"g": 10e-3, "slew": 30.0}        # A-260
CLINIC = {"g": 30e-3, "slew": 200.0}      # A-265: working values, below the limits 45 mT/m, 200 T/m/s
FOV, N, DT, TR = 0.128, 64, 50e-6, 1.0    # A-263
PAIRS = {"A": [(TUBE, TUBE), (-TUBE, -TUBE)], "B": [(TUBE, -TUBE), (-TUBE, TUBE)]}


# [start: sum]
def signal_by_arrows(points, amount, offset, gx, gy, dt, flips=(), t2=math.inf):
    """Turn every arrow step by step and add them. No k and no transform is used here.
    points (n, 2) in m; gx, gy in T/m for each step dt;
    flips: step numbers of ideal 180 deg pulses."""
    x, y = np.asarray(points, float).T
    arrow = np.asarray(amount, complex).copy()
    out = [arrow.sum()]
    for n in range(len(gx)):
        if n in flips:                    # mirror in the x' axis
            arrow = np.conj(arrow)
        # Hz above the reference
        faster = GBAR * (gx[n] * x + gy[n] * y) + offset
        arrow = arrow * np.exp(-2j * np.pi * faster * dt - dt / t2)
        out.append(arrow.sum())
    return np.array(out)
# [end: sum]


# [start: k]
def k_path(g, dt, flips=()):
    """k after each step: area so far; a 180 deg pulse changes its sign."""
    k, out = 0.0, [0.0]
    for n in range(len(g)):
        if n in flips:
            k = -k
        k += GBAR * g[n] * dt
        out.append(k)
    return np.array(out)


def signal_by_formula(points, amount, kx, ky):
    """s(k) = sum of amount * exp(-i 2 pi (kx x + ky y))."""
    x, y = np.asarray(points, float).T
    turns = np.outer(kx, x) + np.outer(ky, y)
    return np.exp(-2j * np.pi * turns) @ np.asarray(amount, complex)
# [end: k]


def disc(kx, ky, x0, y0, r):
    """Transform of a uniform disc, divided by its area."""
    u = 2 * np.pi * r * np.hypot(kx, ky)
    shape = np.where(u < 1e-9, 1.0, 2 * j1(np.maximum(u, 1e-9)) / np.maximum(u, 1e-9))
    return shape * np.exp(-2j * np.pi * (kx * x0 + ky * y0))


# phantom of the lessons on regions: (x, y, radius, density) (A-264)
PHANTOM = [(0, 0, .050, 1.0), (-.020, .018, .012, .6), (.022, .016, .008, -.6), (-.022, -.018, .004, .8),
           (.0, -.026, .003, .8), (.022, -.018, .002, .8)]


def phantom_data(kx, ky):
    return sum(a * math.pi * r * r * disc(kx, ky, x, y, r) for x, y, r, a in PHANTOM)


def axis(n=N, fov=FOV):
    return (np.arange(n) - n // 2) / fov


def image(data, fov=FOV):
    """Sum over k of data * exp(+i 2 pi k x), written with the inverse FFT; pixel centres at (n-N/2)*dx."""
    return np.fft.fftshift(np.fft.ifft2(np.fft.ifftshift(data))) * data.size / fov ** 2


def trapezoid(area, g, slew):
    """Shortest pulse of a given area (T s/m) from zero to zero: (duration, peak, ramp, flat)."""
    if area >= g * g / slew:
        return area / g + g / slew, g, g / slew, area / g - g / slew
    peak = math.sqrt(area * slew)
    return 2 * peak / slew, peak, peak / slew, 0.0


def epi(width, lines, g, slew, sampled_ramps=False):
    """(line time, spacing of lines, readout time) for a flat-top or ramp-sampled zigzag."""
    area = width / GBAR
    if sampled_ramps:
        t = trapezoid(area, g, slew)[0]
        return t, t, lines * t
    flat, turn = area / g, 2 * g / slew
    return flat, flat + turn, lines * flat + (lines - 1) * turn


def concomitant(g, z, b0):
    """Extra Larmor frequency (Hz) of the transverse field g*z; z is the distance along B0."""
    return GBAR * (g * z) ** 2 / (2 * b0)


def fill_by_symmetry(rows):
    """Rows (first index, ky = -N/2 ... N/2-1) that are NaN become the conjugate of the mirrored row;
    a row without a measured mirror row (such as -N/2) becomes zero."""
    d, n = rows.copy(), rows.shape[0]
    for j in np.flatnonzero(np.isnan(rows).any(axis=1)):
        m = (n - j) % n
        ok = j != 0 and not np.isnan(rows[m]).any()
        d[j] = np.conj(rows[m][(n - np.arange(n)) % n]) if ok else 0
    return d


def snr_after_filling(n, missing):
    """SNR of the real image against the full data when `missing` rows repeat their mirror rows:
    a repeated pair adds with one noise, variance 4 instead of 2, so n + 2*missing instead of n."""
    return 1 / math.sqrt(1 + 2 * missing / n)


# ------------------------------------------------------------------ outputs
def a_sum():
    lines = ["change of the slow factor in one period / change of the carrier (2 pi)"]
    for name, f0, g, r, rate in (("bench 50 mT, 10 mT/m, 5 cm", F_BENCH, 10e-3, .05, 1 / T2S),
                                 ("clinical 3 T, 45 mT/m, 25 cm", GBAR * 3, 45e-3, .25, 1 / .046)):
        grad = GBAR * g * r
        lines.append(f"{name}: gradient {grad:10.0f} Hz = {100 * grad / f0:.2f} % of f0;"
                     f" decay {rate / (2 * math.pi * f0):.1e}")
    write_output(__file__, "a_sum", lines)


def b_gradient():
    g = 1e-3
    lines = [f"gammabar {GBAR / 1e6:.3f} MHz/T",
             f"1 mT/m at 20 mm: {GBAR * 1e-3 * .02:.1f} Hz"]
    for ms in (0.2, 0.294, 0.587, 1.174):
        k = GBAR * g * ms * 1e-3
        turns = k * .02
        s = signal_by_formula([(TUBE, 0), (-TUBE, 0)], [1, 1], [k], [0])[0]
        lines.append(f"1 mT/m for {ms:5.3f} ms: k = {k:6.2f} /m, turns at 20 mm {turns:.4f}, sum {s.real:+.3f}")
    lines.append(f"10 mT/m: speed {GBAR * 10e-3 / 1000:.2f} /m per ms, 10 us -> {GBAR * 10e-3 * 1e-5:.3f} /m")
    write_output(__file__, "b_gradient", lines)


def c_equation():
    dt = 5e-6
    t = np.arange(0, 640) * dt
    gx = np.where(t < 1e-3, -5.87e-3, 3.67e-3)
    gy = np.where(t < 1e-3, 2e-3, 0)
    rng = np.random.default_rng(13)
    r = RADIUS * np.sqrt(rng.random(4000))
    a = 2 * np.pi * rng.random(4000)
    x0 = np.where(np.arange(4000) % 2, TUBE, -TUBE)
    pts = np.c_[x0 + r * np.cos(a), x0 + r * np.sin(a)]
    df = 20.0
    direct = signal_by_arrows(pts, np.full(4000, 1 / 4000), df, gx, gy, dt, t2=.15)
    kx, ky, tt = k_path(gx, dt), k_path(gy, dt), np.arange(641) * dt
    formula = signal_by_formula(pts, np.full(4000, 1 / 4000), kx, ky) * np.exp(-2j * np.pi * df * tt - tt / .15)
    lines = [f"4000 arrows, 640 steps: largest difference {np.max(abs(direct - formula)):.1e}"]
    for g, r_, b0, name in ((10e-3, .05, .05, "bench"), (45e-3, .10, 3, "clinical"), (45e-3, .20, 3, "clinical")):
        lines.append(f"concomitant {name}, G r = {g * r_ * 1e3:.2f} mT: {concomitant(g, r_, b0):.0f} Hz")
    lines.append(f"bench, readout 3.67 mT/m at 5 cm: {concomitant(3.67e-3, .05, .05):.1f} Hz, "
                 f"in 3.2 ms {concomitant(3.67e-3, .05, .05) * 3.2e-3:.3f} turn")
    lines.append(f"T2* of the water in the box {T2S * 1e3:.2f} ms, half width {HWHM:.1f} Hz")
    write_output(__file__, "c_equation", lines)


def design():
    g = 1 / (GBAR * DT * FOV)
    return {"dk": 1 / FOV, "kmax": N / FOV / 2, "g": g, "tread": N * DT, "bw": 1 / DT}


def d_journey():
    q = design()
    area = q["kmax"] / GBAR
    lines = [f"half of the readout: k = {q['kmax']:.0f} /m, area {area * 1e6:.3f} mT ms/m"]
    for g in (10e-3, 5.872e-3):
        lines.append(f"  flat pulse of {g * 1e3:.2f} mT/m lasts {area / g * 1e3:.3f} ms")
    d, p, r, f = trapezoid(area, BENCH["g"], BENCH["slew"])
    lines.append(f"  bench limits: peak {p * 1e3:.2f} mT/m, ramp {r * 1e3:.3f}, flat {f * 1e3:.3f}, total {d * 1e3:.3f} ms")
    lines.append(f"speed 10 mT/m {GBAR * .01 / 1000:.1f}, 45 mT/m {GBAR * .045 / 1000:.0f} /m per ms")
    lines.append(f"decay by the centre of k 2.6 ms after excitation: {math.exp(-2.6e-3 / T2S):.3f}")
    write_output(__file__, "d_journey", lines)


def e_readout():
    q = design()
    lines = [f"dk {q['dk']:.4f} /m, kmax {q['kmax']:.0f} /m, pixel {FOV / N * 1e3:.1f} mm",
             f"BW {q['bw']:.0f} Hz, G {q['g'] * 1e3:.3f} mT/m, readout {q['tread'] * 1e3:.2f} ms, "
             f"{q['bw'] / N:.1f} Hz per pixel",
             f"bench at 10 mT/m: dt {1 / (GBAR * .01 * FOV) * 1e6:.2f} us, BW {GBAR * .01 * FOV:.0f} Hz, "
             f"readout {N / (GBAR * .01 * FOV) * 1e3:.3f} ms",
             f"head 256 mm, 256 points, BW 128 kHz: dt {1e6 / 128e3:.4f} us, Tread {256 / 128e3 * 1e3:.2f} ms, "
             f"G {128e3 / (GBAR * .256) * 1e3:.2f} mT/m, dk {1 / .256:.4f}, kmax {128 / .256:.0f}",
             f"decay during 3.2 ms: {math.exp(-3.2e-3 / T2S):.3f}"]
    write_output(__file__, "e_readout", lines)


def f_second():
    q = design()
    kd = 1 / (4 * TUBE)                               # 12.5 /m on both axes
    lines = [f"kx = ky = {kd} /m: 1 mT/m for {kd / GBAR / 1e-3 * 1e3:.3f} ms on both axes"]
    for name, p in PAIRS.items():
        s = signal_by_formula(p, [1, 1], [kd, kd, 0], [kd, 0, kd])
        d = float(disc(np.array(kd), np.array(kd), 0, 0, RADIUS).real)
        lines.append(f"  {name}: thin tubes {np.round(s.real, 3)}, factor of the tube {d:.3f}")
    ky = axis()
    tp = 1e-3
    lines.append(f"phase pulses of {tp * 1e3:.0f} ms: step {q['dk'] / GBAR / tp * 1e3:.4f} mT/m, "
                 f"largest {q['kmax'] / GBAR / tp * 1e3:.3f} mT/m")
    lines.append(f"ky from {ky[0]:.1f} to {ky[-1]:.1f} /m; time {N * TR:.0f} s; "
                 f"receiver open {N * q['tread'] * 1e3:.0f} ms = {100 * q['tread'] / TR:.2f} % of the time")
    lines.append(f"both gradients on together, tube pair A read along the diagonal: "
                 f"+-{TUBE * math.sqrt(2) * 1e3:.1f} mm; pair B: 0")
    write_output(__file__, "f_second", lines)


def write_image(name, im):
    x = (np.arange(im.shape[1]) - im.shape[1] // 2) * FOV / im.shape[1] * 1e3
    write_csv(name, ("x", "y", "v"), [(a, b, round(float(im[j, i]), 4)) for j, b in enumerate(x)
                                      for i, a in enumerate(x)])


def g_regions():
    kx, ky = np.meshgrid(axis(), axis())
    full = phantom_data(kx, ky)
    inner = (abs(kx) <= 8 / FOV) & (abs(ky) <= 8 / FOV) & (kx < 8 / FOV) & (ky < 8 / FOV)
    im = {"all": image(full), "in": image(full * inner), "out": image(full * ~inner)}
    e = np.sum(abs(full) ** 2)
    lines = [f"centre: {inner.sum()} of {full.size} points = {100 * inner.mean():.2f} %, "
             f"energy {100 * np.sum(abs(full * inner) ** 2) / e:.2f} %",
             f"largest imaginary part of the full image {abs(im['all'].imag).max():.3f}",
             f"mean of the image {im['all'].real.mean():.4f}, s(0)/FOV^2 {full[N // 2, N // 2].real / FOV ** 2:.4f}",
             f"mean of the outer image {im['out'].real.mean():.1e}"]
    x = (np.arange(N) - N // 2) * FOV / N

    def at(a, X, Y):
        return a.real[np.argmin(abs(x - Y)), np.argmin(abs(x - X))]
    for X, Y, r, d in PHANTOM[1:]:
        lines.append(f"tube r={r * 1e3:.0f} mm, density {1 + d:.1f}: all {at(im['all'], X, Y):.2f}, "
                     f"centre {at(im['in'], X, Y):.2f}, outer {at(im['out'], X, Y):+.2f}")
    # the time stamp: long-T2* tube against short-T2* tube at two echo times
    for te in (2.6e-3, 10e-3):
        lines.append(f"echo at {te * 1e3:.1f} ms: T2* 7.1 ms -> {math.exp(-te / T2S):.3f}, "
                     f"T2* 50 ms -> {math.exp(-te / .05):.3f}, ratio {math.exp(-te / T2S + te / .05):.2f}")
    logd = np.log10(np.maximum(abs(full) / abs(full).max(), 1e-4))
    write_image("ch13-data.csv", logd)                      # axes: 1/FOV steps scaled like the image
    n = np.arange(N) - N // 2
    X, Y = np.meshgrid(n * FOV / N, n * FOV / N)
    one = 2 * np.real(full[N // 2 + 3, N // 2 + 4] * np.exp(2j * np.pi * (4 * X + 3 * Y) / FOV)) / FOV ** 2
    lines.append(f"point (4, 3) steps: period {FOV * 1e3 / 5:.1f} mm, amplitude with its mirror {abs(one).max():.4f}")
    write_output(__file__, "g_regions", lines)
    write_image("ch13-one.csv", one / abs(one).max())
    write_image("ch13-reg-all.csv", np.clip(im["all"].real, 0, 2))
    write_image("ch13-reg-in.csv", np.clip(im["in"].real, 0, 2))
    write_image("ch13-reg-out.csv", np.clip(im["out"].real, -1, 1))


def h_hermitian():
    k = 12.5
    pts, m = [(.020, 0), (-.010, 0)], np.array([1.0, 2.0])
    lines = []
    for label, amount in (("real", m), ("same phase 60 deg", m * np.exp(1j * math.pi / 3)),
                          ("first tube 60 deg", m * np.exp(1j * np.array([math.pi / 3, 0])))):
        s = signal_by_formula(pts, amount, [k, -k], [0, 0])
        lines.append(f"{label:20s} s(k) = {s[0]:+.3f}  s(-k) = {s[1]:+.3f}  | {abs(s[0]):.3f} {abs(s[1]):.3f}")
    kx, ky = np.meshgrid(axis(), axis())
    x = (np.arange(N) - N // 2) * FOV / N
    X, Y = np.meshgrid(x, x)
    base = image(phantom_data(kx, ky))
    for turns in (0.0, 0.25):
        # smooth phase: 90 degrees at 5 cm from the centre when turns = 0.25
        ph = np.exp(-2j * np.pi * turns * (X ** 2 + Y ** 2) / .05 ** 2)
        d = np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(base.real * ph))) * FOV ** 2 / base.size
        half = d.copy()
        half[N // 2 + 1:, :] = np.nan                       # measured: rows -32 ... 0
        err = np.sqrt(np.mean(abs(abs(image(fill_by_symmetry(half))) - abs(base.real)) ** 2)
                      / np.mean(base.real ** 2))
        lines.append(f"33 of 64 lines (-32 ... 0), rest by symmetry, phase {360 * turns:.0f} deg at 5 cm: error {100 * err:.1f} %")
    lines.append(f"40 of 64 lines: {40 * TR:.0f} s, 24 rows repeated, SNR {snr_after_filling(64, 24):.3f}")
    write_output(__file__, "h_hermitian", lines)


def i_bandwidth():
    lines = ["BW kHz  dt us  Tread ms  G mT/m  Hz/pixel  noise  shift(100 Hz) mm"]
    for bw in (10e3, 20e3, 40e3):
        g = bw / (GBAR * FOV)
        lines.append(f"{bw / 1e3:5.0f} {1e6 / bw:7.1f} {N / bw * 1e3:8.2f} {g * 1e3:8.2f} {bw / N:9.1f}"
                     f" {math.sqrt(bw / 20e3):7.3f} {100 / (GBAR * g) * 1e3:8.3f}")
    lines.append(f"field half width {HWHM:.1f} Hz at 20 kHz: {HWHM / (20e3 / N):.3f} pixel")
    lines.append(f"fat at 3 T: {3.4e-6 * GBAR * 3:.0f} Hz; 256 mm, 256 points, 64 kHz: {3.4e-6 * GBAR * 3 / 250:.2f} pixels;"
                 f" 128 kHz: {3.4e-6 * GBAR * 3 / 500:.2f}")
    lines.append(f"fat at 50 mT: {3.4e-6 * F_BENCH:.1f} Hz")
    write_output(__file__, "i_bandwidth", lines)


def j_coverage():
    w = N / FOV
    v = GBAR * BENCH["g"]
    lines = [f"bench: {N} lines of {w:.0f} /m = {N * w:.0f} /m; speed {v / 1000:.1f} /m per ms; "
             f"shortest {N * w / v * 1e3:.1f} ms = {N * w / v / T2S:.1f} T2*"]
    a, b, c = epi(w, N, **BENCH)
    lines.append(f"  zigzag: line {a * 1e3:.3f}, turn {(b - a) * 1e3:.3f}, spacing {b * 1e3:.3f} ms, all {c * 1e3:.1f} ms")
    lines.append(f"  ramp-sampled zigzag: spacing {epi(w, N, **BENCH, sampled_ramps=True)[1] * 1e3:.3f} ms, "
                 f"all {epi(w, N, **BENCH, sampled_ramps=True)[2] * 1e3:.1f} ms")
    disc_path = math.pi * (w / 2) ** 2 * FOV
    lines.append(f"  both gradients at full strength: {N * w / v / 2 ** .5 * 1e3:.1f} ms; without the corners "
                 f"(length {disc_path:.0f} /m) {disc_path / v / 2 ** .5 * 1e3:.1f} ms; half of it "
                 f"{disc_path / v / 8 ** .5 * 1e3:.1f} ms = {disc_path / v / 8 ** .5 / T2S:.1f} T2*")
    for m in (1, 2, 4, 8):
        t = epi(w, m, **BENCH)[2]
        lines.append(f"  {m} lines per excitation: {t * 1e3:5.2f} ms, {N // m} excitations, end/start {math.exp(-t / T2S):.2f}")
    wc = N / .224
    vc = GBAR * CLINIC["g"]
    a, b, c = epi(wc, N, **CLINIC)
    lines.append(f"head 224 mm: line width {wc:.1f} /m, path {N * wc:.0f} /m, speed {vc / 1000:.0f} /m per ms, "
                 f"shortest {N * wc / vc * 1e3:.1f} ms")
    lines.append(f"  zigzag 30 mT/m: line {a * 1e3:.3f}, turn {(b - a) * 1e3:.3f}, spacing {b * 1e3:.3f}, all {c * 1e3:.1f} ms"
                 f", end/start at T2* 46 ms {math.exp(-c / .046):.2f}")
    e = epi(500, 64, **CLINIC)
    lines.append(f"  box of 128 mm, 2 mm: line {e[0] * 1e3:.3f}, all {e[2] * 1e3:.1f} ms; "
                 f"head 224 mm, 2 mm: 112 lines, {epi(500, 112, **CLINIC)[2] * 1e3:.1f} ms")
    lines.append(f"  slow axis: {1 / (N * b):.1f} Hz per pixel; neighbours along kx {a / N * 1e6:.1f} us; "
                 f"fat {3.4e-6 * GBAR * 3 * N * b:.1f} pixels")
    c45 = epi(wc, N, .045, 200.)
    best = math.sqrt(wc / GBAR * 200 / 2)
    lines.append(f"  45 mT/m: spacing {c45[1] * 1e3:.3f} ms; best {best * 1e3:.1f} mT/m: {epi(wc, N, best, 200.)[1] * 1e3:.3f} ms")
    lines.append(f"  25 Hz offset along the slow axis: {25 * N * b:.2f} pixels")
    lines.append(f"radial: spokes {math.ceil(math.pi * N / 2)} for N = 64, {math.ceil(math.pi * 128)} for 256; "
                 f"golden angle {180 / ((1 + 5 ** .5) / 2):.3f} deg")
    write_output(__file__, "j_coverage", lines)
    th = np.linspace(0, 2 * np.pi * 5, 400)
    keep(os.path.join(ROOT, "diagrams", "data", "ch13-spiral.dat"), "".join(
        f"{v * math.cos(v) / th[-1]:.5f} {v * math.sin(v) / th[-1]:.5f}\n" for v in th))


def x_exercises():
    lines = [f"1) 20 mT/m, 0.5 ms: k {GBAR * .02 * .5e-3:.1f} /m, period {1e3 / (GBAR * .02 * .5e-3):.2f} mm",
             f"ramp of the readout: {(design()['g'] ** 2 / 60) * 1e6:.3f} mT ms/m of {design()['kmax'] / GBAR * 1e6:.3f}"]
    # bipolar pulse: two flat lobes of 10 mT/m, 2 ms each, spin at 0.10 m/s
    m1 = -.01 * (2e-3) ** 2
    lines.append(f"4) bipolar 10 mT/m, 2+2 ms, 0.10 m/s: turns {-GBAR * m1 * .1:+.3f}")
    lines.append(f"5) both gradients 3.67 mT/m: |G| {3.67 * 2 ** .5:.2f} mT/m")
    write_output(__file__, "x_exercises", lines)


def main():
    for f in (a_sum, b_gradient, c_equation, d_journey, e_readout, f_second, g_regions, h_hermitian, i_bandwidth,
              j_coverage, x_exercises):
        f()
    q = design()
    src = dict(tag="computed", source="companion/ch13/kspace.py", retrieved="2026-12-24")
    publish("ch13", {
        "bench_readout_gradient": dict(value=round(q["g"], 7), unit="T/m", note="FOV 128 mm, 64 points, 20 kHz", **src),
        "bench_k_step": dict(value=q["dk"], unit="1/m", note="FOV 128 mm", **src),
        "bench_k_max": dict(value=q["kmax"], unit="1/m", note="pixel 2 mm", **src),
        "bench_path_time": dict(value=round(N * 2 * q["kmax"] / (GBAR * .01), 5), unit="s",
                                note="64 lines at 10 mT/m, no turning time", **src),
        "head_epi_spacing": dict(value=round(epi(N / .224, N, **CLINIC)[1], 7), unit="s",
                                 note="224 mm, 64 lines, 30 mT/m, 200 T/m/s, flat-top sampling", **src)})


if __name__ == "__main__":
    main()
