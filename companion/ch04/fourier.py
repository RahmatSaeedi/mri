"""Chapter 4: spectra, convolution, sampling. Run it to write every number and plot:

    python companion/ch04/fourier.py

Convention of the book: S(f) = integral of s(t) exp(-i 2 pi f t) dt, inverse with exp(+i 2 pi f t) df, no
further factor; the same kernel for position x and k (turns per metre). A Larmor frequency Df ABOVE the
reference gives the signal exp(-i 2 pi Df t), hence a line at -Df of the frequency axis.
"""
from __future__ import annotations

import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import read, write_csv, write_output  # noqa: E402

PI = math.pi
RAW_RATE = 5000.0                 # samples/s that the receiver delivers (A-080)
WATER = -120.0                    # line of the water: 120 Hz above the reference (A-080)
PICKUP, PICKUP_SIZE = 2180.0, 0.04  # the disturbance: position on the axis (Hz), size (A-080)
RECORD = 0.2                      # s
T2S = read("ch12", "water_t2star_bench")
F0 = read("ch11", "larmor_frequency_bench")


# [start: core]
def spectrum(s, dt, f):
    """S(f) = sum of s(t) exp(-i 2 pi f t) dt for samples taken at t = 0, dt, 2 dt, ..."""
    t = np.arange(len(s)) * dt
    return np.array([np.sum(s * np.exp(-2j * np.pi * v * t)) * dt for v in np.atleast_1d(f)])


def apparent(f, rate):
    """Where an oscillation of frequency f appears after sampling: between -rate/2 and rate/2."""
    return f - rate * np.round(f / rate)


def candidates(seen, rate, limit):
    """Every frequency up to +-limit that would appear at `seen`."""
    m = np.arange(-20, 21)
    v = seen + m * rate
    return v[np.abs(v) <= limit]
# [end: core]


def sinc(x):
    return np.sinc(x)                                      # sin(pi x) / (pi x)


def square_coefficient(n):
    """c_n of a wave that is +1 in the first half of its period and -1 in the second."""
    return 2 / (1j * PI * n) if n % 2 else 0j


def coefficient(f, n, steps=20000):
    """Second route: the average of f(u) exp(-i 2 pi n u) over one period, u = t/T."""
    u = (np.arange(steps) + 0.5) / steps
    return np.mean(f(u) * np.exp(-2j * PI * n * u))


def partial(u, top):
    """Sum of the harmonics 1, 3, ..., top of the square wave."""
    return sum(4 / (PI * n) * np.sin(2 * PI * n * u) for n in range(1, top + 1, 2))


def receiver_file(keep, h=None, length=RECORD, water=1.0, pickup=PICKUP_SIZE):
    """Every `keep`-th value of the receiver's stream, with or without a filter h before."""
    t = np.arange(int(round(length * RAW_RATE))) / RAW_RATE
    s = water * np.exp(-t / T2S) * np.exp(2j * PI * WATER * t)
    s = s + pickup * np.exp(2j * PI * PICKUP * t + 1j)
    if h is not None:
        # half a filter of zeros before the start and after the end: the first output belongs to t = 0
        s = np.convolve(s, h, mode="same")
    return s[::keep], keep / RAW_RATE


def lowpass(cut, taps, rate=RAW_RATE):
    """Sinc of the pass band -cut..cut, cut off by a Hann window; sum of the values = 1."""
    n = np.arange(taps) - (taps - 1) / 2
    h = sinc(2 * cut / rate * n) * window("hann", n / (taps + 1))
    return h / h.sum()


def response(h, f, rate=RAW_RATE):
    n = np.arange(len(h)) - (len(h) - 1) / 2
    return np.array([np.sum(h * np.exp(-2j * PI * v * n / rate)) for v in np.atleast_1d(f)])


def window(name, u):
    """Window over -1/2 < u < 1/2 (u = k / (2 kmax))."""
    a = {"rect": (1,), "hann": (0.5, 0.5), "hamming": (0.54, 0.46), "blackman": (0.42, 0.5, 0.08)}[name]
    return sum(c * np.cos(2 * PI * m * u) for m, c in enumerate(a)) * (np.abs(u) < 0.5)


def psf(name, x):
    """Transform of the window by its formula, x in units of 1/(2 kmax); a sum of shifted sincs."""
    a = {"rect": (1,), "hann": (0.5, 0.5), "hamming": (0.54, 0.46), "blackman": (0.42, 0.5, 0.08)}[name]
    out = a[0] * sinc(x)
    for m, c in enumerate(a[1:], 1):
        out = out + c / 2 * (sinc(x - m) + sinc(x + m))
    return out / a[0]


def window_facts(name):
    x = np.linspace(0, 30, 300001)
    p = np.abs(psf(name, x))
    half = x[np.argmax(p < 0.5)]
    zero = {"rect": 1, "hann": 2, "hamming": 2, "blackman": 3}[name]
    side = p[x > zero].max()
    dx = x[1] - x[0]
    step = 0.5 + np.concatenate([[0], np.cumsum((psf(name, x[1:]) + psf(name, x[:-1])) / 2) * dx])
    a0 = {"rect": 1, "hann": .5, "hamming": .54, "blackman": .42}[name]
    # area of the PSF = window at k = 0 divided by a0
    area = float(window(name, np.array([0.0]))[0]) / a0
    step = 0.5 + (step - 0.5) / area
    return 2 * half, zero, 20 * math.log10(side), step.max() - 1


def edge(x, kmax, name="rect"):
    """Image of a step (0 for x<0, 1 for x>0) from its spectrum between -kmax and kmax."""
    g = np.linspace(-60, 60, 240001)
    p = psf(name, g)
    c = np.cumsum((p[1:] + p[:-1]) / 2) * (g[1] - g[0])
    c = np.concatenate([[0], c])
    c = c - c[len(c) // 2]
    # the whole area under the PSF is the window at k = 0, here divided by its mean (= the PSF at x = 0)
    area = {"rect": 1, "hann": 2, "hamming": 1 / .54, "blackman": 1 / .42}[name]
    return 0.5 + np.interp(2 * kmax * x, g, c) / area


def dft(x):
    """The definition, as a matrix product."""
    n = len(x)
    m = np.outer(np.arange(n), np.arange(n))
    return np.exp(-2j * PI * m / n) @ np.asarray(x)


def fft(x):
    """Halving: even and odd entries, then the butterfly. Length must be a power of two."""
    n = len(x)
    if n == 1:
        return np.array(x, dtype=complex)
    e, o = fft(x[::2]), fft(x[1::2])
    w = np.exp(-2j * PI * np.arange(n // 2) / n) * o
    return np.concatenate([e + w, e - w])


def two_lines(f, length, gap):
    """|S| of two equal signals, `gap` hertz apart, in phase at t = 0, recorded for `length`."""
    one = lambda v: length * sinc(v * length) * np.exp(-1j * PI * v * length)  # noqa: E731
    return np.abs(one(f - gap / 2) + one(f + gap / 2))


def peaks(record, gap, phase, t2=1e9):
    """Places of the maxima (above half the largest) of two lines at +-gap/2, and the height in the middle."""
    f = np.linspace(-3 * gap, 3 * gap, 1201)
    one = lambda f0: (1 - np.exp(-(1 / t2 + 2j * PI * (f - f0)) * record)) / (1 / t2 + 2j * PI * (f - f0))  # noqa: E731
    a = np.abs(one(-gap / 2) + np.exp(1j * phase) * one(gap / 2))
    top = [k for k in range(1, 1200) if a[k] > a[k - 1] and a[k] > a[k + 1] and a[k] > a.max() / 2]
    return f[top], a[600] / a.max()


PHASES = np.arange(72) * 2 * PI / 72


def main():
    save = lambda name, lines: write_output(__file__, name, lines)  # noqa: E731
    files = {keep: receiver_file(keep) for keep in (5, 4)}
    fref = F0 + WATER
    supply = (fref - PICKUP) / 21
    lines = []
    for keep, (s, dt) in files.items():
        rate = 1 / dt
        f = np.arange(-rate / 2, rate / 2, 1.0)
        a = np.abs(spectrum(s, dt, f))
        top = f[np.argmax(a)]
        rest = np.abs(f - WATER) > 100
        lines += [f"rate {rate:.0f}: {len(s)} samples; water {1e3 * a[np.argmin(abs(f - WATER))]:.2f} ms at"
                  f" {f[~rest][np.argmax(a[~rest])]:.0f} Hz; second {1e3 * a[rest].max():.2f} ms at"
                  f" {f[rest][np.argmax(a[rest])]:.0f} Hz (largest at {top:.0f})"]
    save("0_opening", lines + [
        f"water f0 = {F0:.0f} Hz, reference {fref:.0f} Hz, disturbance {fref - PICKUP:.0f} Hz",
        f"supply = {supply:.1f} Hz; 21 x 101265 Hz = {21 * 101265} Hz, distance {fref - 21 * 101265:.0f} Hz",
        f"width of the water line 1/(pi T2*) = {1 / PI / T2S:.1f} Hz (T2* = {1e3 * T2S:.2f} ms)"])

    sq = lambda u: np.where(u < 0.5, 1.0, -1.0)  # noqa: E731
    tri = lambda u: 1 - 4 * np.abs(u - 0.5)  # noqa: E731
    save("a_series", [
        *[f"n={n}: c_n by average {coefficient(sq, n):.5f}; formula {square_coefficient(n):.5f};"
          f" sine amplitude {4 / PI / n if n % 2 else 0:.4f}" for n in (1, 2, 3, 5, 21)],
        *[f"triangle n={n}: 2|c_n| = {2 * abs(coefficient(tri, n)):.6f}; 8/(pi n)^2 = {8 / (PI * n) ** 2:.6f}" for n in (1, 3, 5, 21)],
        f"power of the first harmonic of the square wave: {8 / PI ** 2:.4f}; 1+3+5: {8 / PI ** 2 * (1 + 1 / 9 + 1 / 25):.4f}",
        f"at u=0.25: 1 term {partial(0.25, 1):.3f}, 3 terms {partial(0.25, 5):.3f}, 11 terms {partial(0.25, 21):.3f}",
        *[f"largest value with harmonics up to {top}: {partial(np.linspace(0, .25, 20001), top).max():.4f}" for top in (1, 5, 21, 201)],
        f"harmonics of 101265 Hz: 19: {19 * 101265} 21: {21 * 101265} 23: {23 * 101265}"])

    u = (np.arange(8) + 0.5) / 8
    save("b_transform", ["eight arrows of a signal with 1 turn in the record; trial frequency, length of the mean",
        *[f"  f T = {v}: {abs(np.mean(np.exp(2j * PI * (1 - v) * u))):.3f}  sinc {abs(sinc(1 - v)):.3f}" for v in (0, .5, 1, 1.5, 2)],
        f"direct sum, 1 ms rect at 700 Hz: {spectrum(np.ones(1000), 1e-6, 700)[0]:.6e}; |.|/T {abs(spectrum(np.ones(1000), 1e-6, 700)[0]) / 1e-3:.4f};"
        f" sinc {sinc(.7):.4f}",
        f"half width of sinc: {half_sinc():.4f}, full {2 * half_sinc():.4f}"])

    b = np.convolve([0, 4, 0, 0, 2, 0], [.25, .5, .25], mode="same")
    f = np.linspace(-4, 4, 9)
    save("d_convolution", [f"0 4 0 0 2 0 with 1/4 1/2 1/4: {b}",
        f"mean over 2 ms: factor at 100, 250, 500 Hz: {', '.join(f'{sinc(v * 2e-3):.3f}' for v in (100, 250, 500))}",
        f"trapezoid 1.2 ms * 0.2 ms: S(0) = 1.2 ms; at 2 kHz {1.2 * sinc(2.4) * sinc(.4):.4f} ms, square alone {1.2 * sinc(2.4):.4f}",
        f"direct: {trapezoid(2000) * 1e3:.4f} ms",
        f"at 5 kHz: {1.2 * sinc(6) * sinc(1):.4f}; at 4.6: {1.2 * sinc(1.2 * 4.6) * sinc(.92):.5f}, square alone {1.2 * sinc(1.2 * 4.6):.4f}"])

    gap = 3.4e-6 * F0
    fine = np.linspace(-gap, gap, 2001)
    out = [f"fat - water at 50 mT: {gap:.2f} Hz; 1/gap = {1e3 / gap:.0f} ms"]
    for k in (0.5, 1, 3):
        a = two_lines(fine, k / gap, gap) / (k / gap)
        out.append(f"T = {1e3 * k / gap:.0f} ms: middle {a[1000]:.3f}, at the centre of a line {a[1500]:.3f}, largest {a.max():.3f}")
    out += [f"in-phase points, distance 1/(2 kmax): middle {2 * sinc(.5):.3f}, at a point {1 + abs(sinc(1.)):.3f};"
            f" distance 1.5: middle {2 * sinc(.75):.3f}, at a point {1 + sinc(1.5):.3f}",
            f"needed T2* for width = gap: {1e3 / PI / gap:.0f} ms; line width now {1 / PI / T2S:.1f} Hz",
            f"record 0.2 s: 1.21/T = {1.2067 / .2:.1f} Hz; 60 ms: {1.2067 / .06:.1f}; e^-(T/T2*) at 30 ms {math.exp(-.03 / T2S):.3f}"]
    for k in (1, 1.5, 3):
        found = [peaks(k, 1, p) for p in PHASES]
        out.append(f"record {k}/gap: in phase at {np.round(found[0][0], 2)}, opposite at {np.round(found[36][0], 2)}; two peaks for"
                   f" {sum(len(p) == 2 for p, _ in found)} of 72 phases, largest middle {max(m for _, m in found):.2f}")
    for rec in (.256, .512):
        found = [peaks(rec, 4, p, .15)[0] for p in PHASES]
        apart = [p[1] - p[0] for p in found if len(p) == 2]
        out.append(f"example, 4 Hz, T2* 150 ms, record {rec} s: two peaks for {len(apart)} of 72; apart {min(apart):.2f} to {max(apart):.2f} Hz")
    out.append(f"nearest distance to the water {ppm(200):.1f} ppm; line width {ppm(1 / PI / T2S):.1f} ppm")
    save("e_record", out)

    save("f_windows", ["window, FWHM and first zero in units of 1/(2kmax), ratio to rect, largest side lobe dB, overshoot of a step",
        *[f"{n:9s} {w:.3f} {z} {w / window_facts('rect')[0]:.2f} {sd:6.1f} {100 * o:6.2f} %"
          for n in ("rect", "hann", "hamming", "blackman") for w, z, sd, o in [window_facts(n)]],
        f"Si(pi) = {si(PI):.4f}; 1/2 + Si(pi)/pi = {0.5 + si(PI) / PI:.4f}; then {0.5 + si(2 * PI) / PI:.4f}",
        f"edge at kmax 0.5 /mm: x = 1 mm {edge(1., .5):.4f}, 2 mm {edge(2., .5):.4f}, 3 mm {edge(3., .5):.4f}",
        f"edge at kmax 1 /mm: x = 0.5 mm {edge(.5, 1.):.4f}, x = 1 mm {edge(1., 1.):.4f}",
        f"Hann, kmax 0.5: 0.5 mm {edge(.5, .5, 'hann'):.3f}, 1 mm {edge(1., .5, 'hann'):.3f}",
        f"10-90 % width of the edge: rect {rise('rect'):.2f}, hann {rise('hann'):.2f}"])

    t = np.arange(-4000, 4001) * 1e-3
    x = lambda v: sinc(300 * (v - .0004)) ** 2  # noqa: E731   band +-300 Hz
    save("g_sampling", [
        f"band +-300 Hz, value at 0.37 ms from samples at 1000/s: {np.sum(x(t) * sinc((.37e-3 - t) / 1e-3)):.6f}; true {x(.37e-3):.6f}",
        f"the same at 400/s: {np.sum(x(np.arange(-4000, 4001) / 400) * sinc(.37e-3 * 400 - np.arange(-4000, 4001))):.4f}",
        "a real 60, 150, 240 Hz cosine at 200/s is seen at " + ", ".join(f"{abs(apparent(v, 200)):.0f}" for v in (60, 150, 240)) + " Hz"])

    n16 = np.arange(16)
    A, B = np.exp(2j * PI * 3 * n16 / 16), np.exp(2j * PI * 3.5 * n16 / 16)
    save("h_dft", [
        f"DFT of (1, i, -1, -i): {np.round(dft([1, 1j, -1, -1j]), 12)}",
        f"DFT of (1, 1, 0, 0): {np.round(dft([1, 1, 0, 0]), 12)}",
        "|X|/16 at 3 steps: " + " ".join(f"{abs(v) / 16:.3f}" for v in dft(A)),
        "|X|/16 at 3.5 steps: " + " ".join(f"{abs(v) / 16:.3f}" for v in dft(B)),
        f"midway loss {2 / PI:.3f} = {20 * math.log10(2 / PI):.2f} dB; Hann {midway('hann'):.3f} = {20 * math.log10(midway('hann')):.2f} dB",
        f"256 x 256: direct {256 ** 4:.3e}; FFT {2 * 256 * 128 * 8} products; ratio {256 ** 4 / (2 * 256 * 128 * 8):.0f}",
        f"512 x 512: direct {512 ** 4:.3e}; FFT {2 * 512 * 256 * 9}; ratio {512 ** 4 / (2 * 512 * 256 * 9):.0f}",
        f"own fft against the definition: {np.abs(fft(B) - dft(B)).max():.1e}"])

    save("i_space", [f"object 100 mm: step below {1 / .1:.0f} per m; FOV 80 mm needs step {1 / .08:.1f} per m; 20 mm folds",
        f"FOV 128 mm, 128 values: step {1 / .128:.4f} per m, 2 kmax = {128 / .128:.0f} per m, pixel 1 mm"])

    c5, c4 = candidates(180, 1000, 2500), candidates(-320, 1250, 2500)
    h = lowpass(500, 81)
    keepf = receiver_file(5, h, length=.4)[0]
    g = np.random.default_rng(4).standard_normal(200_000)
    filt = np.convolve(g, h, mode="valid")
    save("j_alias", [f"candidates at 1000/s: {c5}", f"candidates at 1250/s: {c4}",
        f"common: {common(c5, c4)}",
        f"without the limit up to 10 kHz: {common(candidates(180, 1000, 10000), candidates(-320, 1250, 10000))}",
        f"mean of 5 values: factor at 2180 Hz {abs(response(np.ones(5) / 5, 2180)[0]):.4f}, at 120 {abs(response(np.ones(5) / 5, 120)[0]):.4f}",
        "81-value filter: " + ", ".join(f"{v} Hz {abs(response(h, v)[0]):.5f}" for v in (0, 120, 300, 400, 500, 600, 700, 2180)),
        f"largest factor above 600 Hz: {np.abs(response(h, np.arange(600, 2501, 2))).max():.5f}",
        f"largest deviation from 1 below 400 Hz: {np.abs(np.abs(response(h, np.arange(0, 401, 2))) - 1).max():.5f}",
        f"line left at 180 Hz after the filter: {abs(np.mean((keepf * np.exp(-2j * PI * 180 * np.arange(len(keepf)) * 1e-3))[100:])):.2e} of 0.04",
        f"largest factor between 2000 and 2400 Hz: {np.abs(response(h, np.arange(2000, 2401, 1))).max():.1e}",
        f"noise: one of five without filter {g[::5].std():.3f}, with filter {filt[::5].std():.3f}; sqrt(sum h^2) {math.sqrt((h ** 2).sum()):.3f};"
        f" 1/sqrt 5 {1 / math.sqrt(5):.3f}",
        f"mean of 5 against 2180 at 1/{1 / abs(response(np.ones(5) / 5, 2180)[0]):.1f}; filter 1/{1 / abs(response(h, 2180)[0]):.0f}"])

    late = receiver_file(1, water=1)[0]
    late = np.convolve(late, h, mode="valid")[::5]
    f = np.arange(-160, -79, 1.0)
    save("j_filter", [
        "the same 81 values at 1000/s: " + ", ".join(f"{v} Hz {abs(response(h, v, 1000.0)[0]):.6f}" for v in (80, 100, 120, 180)),
        f"water line, zeros before the start {1e3 * np.abs(spectrum(receiver_file(5, h)[0], 1e-3, f)).max():.2f} ms; first 40 outputs lost"
        f" {1e3 * np.abs(spectrum(late, 1e-3, f)).max():.2f} ms",
        f"factor at 520 Hz {abs(response(h, 520)[0]):.2f}, 550 Hz {abs(response(h, 550)[0]):.2f}",
        f"supply for -2820 Hz: {(fref + 2820) / 21:.0f} Hz, for 7180 Hz: {(fref - 7180) / 21:.0f} Hz"])

    fc = read("ch11", "larmor_frequency_clinical")
    save("x_examples", [
        f"3 T at 50 M/s: {apparent(fc, 50e6) / 1e6:.3f} MHz; band +-250 kHz: {apparent(fc - .25e6, 50e6) / 1e6:.3f} to {apparent(fc + .25e6, 50e6) / 1e6:.3f}",
        f"3 T at 64 M/s: {apparent(fc, 64e6) / 1e6:.3f} MHz; at 51.1 M/s {apparent(fc, 51.1e6) / 1e6:.3f}",
        f"jitter for 1 degree: {1 / 360 / fc * 1e12:.1f} ps",
        f"175 Hz at 120/s: {apparent(175, 120):.0f} Hz",
        f"+-62.5 kHz, 512: step {1e6 / 125e3:.0f} us, record {512 / 125e3 * 1e3:.3f} ms, {125e3 / 512:.0f} Hz per point",
        f"half power: |sinc|^2 half width {half_sinc(.5 ** .5):.3f}",
        f"8 Hz apart need 1/8 s = 125 ms; 2 Hz detail 0.5 s; 600 Hz wide 600/s, 300 samples",
        f"-3.92 dB: {1 - 2 / PI:.3f} loss; Hann {1 - midway('hann'):.3f}",
        f"sum 1/n^2 odd = {sum(1 / n ** 2 for n in range(1, 200001, 2)):.5f}, pi^2/8 = {PI ** 2 / 8:.5f}",
        f"Gauss: sd product {gauss_product():.5f}, 1/(4 pi) {1 / 4 / PI:.5f}",
        f"wheel: 24 pictures/s, 8 spokes, 2.875 turns/s: {apparent(23, 24):.0f} spoke steps/s = {apparent(23, 24) / 8:.3f} turns/s"])

    # ---- plots -----------------------------------------------------------------
    for keep, (s, dt) in files.items():
        f = np.arange(-.5 / dt, .5 / dt + .5, 1.0)
        write_csv(f"ch04-opening-{keep}.csv", ("f", "s"), zip(f, 1e3 * np.abs(spectrum(s, dt, f))))
    s, dt = receiver_file(1)
    f = np.arange(-2500, 2500.5, 2.0)
    write_csv("ch04-all.csv", ("f", "s"), zip(f, 1e3 * np.abs(spectrum(s, dt, f))))
    s, dt = receiver_file(5, h)
    f = np.arange(-500, 500.5, 1.0)
    write_csv("ch04-clean.csv", ("f", "s"), zip(f, 1e3 * np.abs(spectrum(s, dt, f))))
    u = np.linspace(0, 1, 801)
    write_csv("ch04-series.csv", ("u", "one", "three", "eleven"), zip(u, partial(u, 1), partial(u, 5), partial(u, 21)))
    v = np.linspace(-2, 4, 301)
    write_csv("ch04-winding.csv", ("f", "s"), zip(v, np.abs(sinc(v - 1))))
    f = np.linspace(-5, 5, 401)
    write_csv("ch04-pair.csv", ("f", "long", "short"), zip(f, np.abs(sinc(f)), .25 * np.abs(sinc(.25 * f))))
    x = np.linspace(-10, 10, 2001)
    obj = 1.0 * ((x > -5) & (x < -3)) + .6 * ((x > 1) & (x < 1.6)) + .6 * ((x > 2.6) & (x < 3.2))
    blur = np.maximum(0, 1 - np.abs(x) / 1.2) / 1.2
    im = np.convolve(obj, blur, mode="same") * (x[1] - x[0])
    write_csv("ch04-blur.csv", ("x", "obj", "h", "im"), list(zip(x, obj, blur, im))[200:1801:4])
    k = np.linspace(-1.5, 1.5, 301)
    so = np.abs([np.sum(obj * np.exp(-2j * PI * q * x)) * .01 for q in k])
    sh = sinc(1.2 * k) ** 2
    write_csv("ch04-blur-k.csv", ("k", "obj", "h", "im"), zip(k, so, sh, so * sh))
    f = np.linspace(-20, 20, 401)
    write_csv("ch04-record.csv", ("f", "a", "b", "c"), zip(f, *[two_lines(f, q / gap, gap) / (q / gap) for q in (.5, 1, 3)]))
    x = np.linspace(-6, 10, 801)
    write_csv("ch04-ringing.csv", ("x", "low", "high", "hann"), zip(x, edge(x, .5), edge(x, 1.5), edge(x, .5, "hann")))
    v = np.linspace(0, 8, 401)
    write_csv("ch04-leak.csv", ("m", "on", "off"), zip(v, abs(dirichlet(v - 3)), abs(dirichlet(v - 3.5))))
    write_csv("ch04-leak-points.csv", ("m", "on", "off"), [(m, abs(dft(A)[m]) / 16, abs(dft(B)[m]) / 16) for m in range(9)])
    t = np.linspace(0, 10, 801)
    write_csv("ch04-same.csv", ("t", "slow", "fast"), zip(t, np.cos(2 * PI * .18 * t), np.cos(2 * PI * -.82 * t)))
    write_csv("ch04-same-points.csv", ("t", "s"), [(q, math.cos(2 * PI * .18 * q)) for q in range(11)])


def ppm(hertz):
    return 1e6 * hertz / F0


def common(a, b):
    return [int(v) for v in sorted(set(np.round(a)) & set(np.round(b)))]


def dirichlet(d, n=16):
    """|DFT| / n of an oscillation d steps away, for any (also fractional) d."""
    return np.array([np.mean(np.exp(-2j * PI * v * np.arange(n) / n)) for v in np.atleast_1d(d)])


def midway(name):
    """Height half a step away from the centre, relative to the centre."""
    return float(psf(name, np.array([0.5]))[0])


def half_sinc(level=0.5):
    a, b = 0.0, 1.0
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if sinc(m) > level else (a, m)
    return a


def si(x, n=20000):
    u = (np.arange(n) + 0.5) * x / n
    return float(np.sum(np.sin(u) / u) * x / n)


def rise(name):
    x = np.linspace(-3, 3, 60001)
    e = edge(x, 0.5, name)
    return x[np.argmax(e > .9)] - x[np.argmax(e > .1)]


def trapezoid(f, n=140000):
    t = (np.arange(n) + .5) / n * 1.4e-3 - .7e-3
    g = np.clip((.7e-3 - np.abs(t)) / .2e-3, 0, 1)
    return float(np.sum(g * np.cos(2 * PI * f * t)) * 1.4e-3 / n)


def gauss_product():
    t = np.linspace(-6, 6, 4001)
    s = np.exp(-PI * t ** 2)
    S = np.array([np.sum(s * np.exp(-2j * PI * v * t)) * (t[1] - t[0]) for v in t])
    sd = lambda q: math.sqrt(np.sum(t ** 2 * np.abs(q) ** 2) / np.sum(np.abs(q) ** 2))  # noqa: E731
    return sd(s) * sd(S)


if __name__ == "__main__":
    main()
