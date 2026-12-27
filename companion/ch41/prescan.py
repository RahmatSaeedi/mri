"""Chapter 41: the calibration before the scan: which number gives 90 degrees, and in which order the settings are found.

Pulse of 300 us with one height; signal of an ordinary echo-free reading: sin(angle), the largest signal is 1.
Noise 0.02 (standard deviation of each of the two channels). All data here are simulated.
"""
from __future__ import annotations

import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import read, write_csv, write_output  # noqa: E402

N90 = {"morning": 19600, "afternoon": 22000}         # assumed; the program does not know them
SERIES = np.arange(2000, 32001, 2000)                # 16 numbers, a pulse every 1.5 s
NOISE, TR, T1 = 0.02, 0.5, 0.25
F0 = read("ch11", "larmor_frequency_bench")


def signal(n, n90):
    return np.sin(np.pi / 2 * np.asarray(n, float) / n90)


def measured(n, n90, rng, noise=NOISE, gain=1.0, full=None):
    """Magnitude of a noisy reading; `full`: largest value that the converter can give."""
    s = gain * signal(n, n90) + rng.normal(0, noise, np.shape(n))
    if full is not None:
        s = np.clip(s, -full, full)
    return np.hypot(s, rng.normal(0, noise, np.shape(n)))


# [start: two]
def two_pulses(s1, s2, n):
    """Number for 90 degrees from the signals of the numbers n and 2n."""
    return n * 90 / math.degrees(math.acos(s2 / (2 * s1)))
# [end: two]


# [start: top]
def top(numbers, signals):
    """Number of the largest signal; the parabola through it and its two neighbours
    gives the place between the numbers. None: the series did not contain the top."""
    i = int(np.argmax(signals))
    if i == 0 or i == len(numbers) - 1:
        return None
    a, b, c = signals[i - 1:i + 2]
    return numbers[i] + (numbers[1] - numbers[0]) * (a - c) / (2 * (a - 2 * b + c))
# [end: top]


def sine_fit(numbers, signals, trial=np.arange(8000, 60001, 25)):
    """Least squares over all points: height free, 90 degree number from the list `trial`."""
    m = np.abs(signal(np.asarray(numbers)[:, None], trial[None, :]))
    h = (m * np.asarray(signals)[:, None]).sum(0) / (m * m).sum(0)
    return float(trial[np.argmin(((np.asarray(signals)[:, None] - h * m) ** 2).sum(0))])


def brightness(angle, tr=TR, t1=T1):
    """Signal of a gradient echo in the steady state over that of 90 degrees (transverse rest destroyed)."""
    e, a = math.exp(-tr / t1), math.radians(angle)
    return math.sin(a) / (1 - e * math.cos(a))


def off_resonance(n, n90, df, dur=300e-6):
    """Transverse part after a block pulse with the frequency wrong by df (Hz)."""
    f1 = np.asarray(n, float) / n90 * .25 / dur
    fe = np.hypot(f1, df)
    th = 2 * np.pi * fe * dur
    s, c = f1 / np.maximum(fe, 1e-9), df / np.maximum(fe, 1e-9)
    mz = c * c + s * s * np.cos(th)
    return np.sqrt(np.maximum(0, 1 - mz * mz))


def series_with_recovery(n90, t1, every=1.5, uneven=0.0):
    """Signals of the series without noise when the magnetization has only `every` seconds to come back (T1 in s) and the
    transmit field is uneven (relative standard deviation, normal distribution over the object)."""
    w = np.linspace(-3, 3, 61) if uneven else np.zeros(1)
    p, mz, out = np.exp(-w * w / 2), np.ones(len(w)), []
    for n in SERIES:
        a = np.pi / 2 * n / n90 * (1 + uneven * w)
        out.append(float((p * mz * np.sin(a)).sum() / p.sum()))
        mz = 1 + (mz * np.cos(a) - 1) * math.exp(-every / t1)
    return np.abs(out)


def slice_signal(scale, tr=TR, t1=T1):
    """Signal of the whole slice in the steady state: slice pulse of the chapter times `scale`, one offset after the other,
    then the slice gradient balanced. scale 1: 90 degrees at the centre."""
    from compiler import SHAPE
    off = np.linspace(-6000, 6000, 1201)                                    # Hz; 5 mm are about 2100 Hz
    m, z = np.zeros(len(off), complex), np.ones(len(off))
    turn = np.exp(-2j * np.pi * off * 1e-6)
    for a in scale * math.pi / 2 * SHAPE:                                    # about x, 1 us each
        y = m.imag * math.cos(a) + z * math.sin(a)
        z = z * math.cos(a) - m.imag * math.sin(a)
        m = (m.real + 1j * y) * turn
    e = math.exp(-tr / t1)
    m = m * (1 - e) / (1 - e * z)
    return abs(np.sum(m * np.exp(2j * np.pi * off * len(SHAPE) * 1e-6 / 2)))


def spread(x):
    x = np.asarray(x, float)
    return f"mean {x.mean():8.0f}, standard deviation {x.std():6.0f}, furthest {x[np.argmax(np.abs(x - np.median(x)))]:8.0f}"


def main():
    n2 = N90["afternoon"]
    rng = np.random.default_rng(41)
    one = measured(SERIES, n2, rng)
    out = ["one simulated calibration of the afternoon object (number, signal without noise, with noise):"]
    out += [f"   {n:6d} {n / n2 * 90:6.1f} degree {signal(n, n2):.3f} {s:.3f}" for n, s in zip(SERIES, one)]
    i = int(np.argmax(one))
    out.append(f"largest {one[i]:.3f} at {SERIES[i]}, neighbours {one[i - 1]:.3f} and {one[i + 1]:.3f}: parabola {top(SERIES, one):.0f}; fit of a sine through all {sine_fit(SERIES, one):.0f}; true {n2}")
    write_csv("ch41-calibration.csv", ("n", "s"), list(zip(SERIES / 1000, one)))
    f = np.linspace(0, 34000, 171)
    write_csv("ch41-calibration-line.csv", ("n", "s"), list(zip(f / 1000, signal(f, n2))))
    s1, s2 = signal(8000, n2), signal(16000, n2)
    out.append(f"two pulses without noise, 8000 and 16000: {s1:.3f}, {s2:.3f}, ratio {s2 / s1:.3f}, half {s2 / s1 / 2:.4f}, angle {math.degrees(math.acos(s2 / s1 / 2)):.2f}, result {two_pulses(s1, s2, 8000):.0f}; "
               f"from the rounded signals {two_pulses(round(float(s1), 3), round(float(s2), 3), 8000):.0f}")
    k = 5000
    runs = [measured(SERIES, n2, rng) for _ in range(k)]
    out.append(f"{k} repetitions: largest point {spread([SERIES[int(np.argmax(r))] for r in runs])}")
    tops = [top(SERIES, r) for r in runs]
    out.append(f"   parabola {spread([t for t in tops if t is not None])}, without a top {sum(t is None for t in tops)}")
    out.append(f"   sine through all {spread([sine_fit(SERIES, r) for r in runs[:1000]])}")
    for n in (1000, 2000, 4000, 8000, 12000):
        r, lost = [], 0
        for _ in range(k):
            a, b = measured(np.array([n, 2 * n]), n2, rng)
            if b < 2 * a:
                r.append(two_pulses(a, b, n))
            else:
                lost += 1
        out.append(f"   two pulses {n} and {2 * n}: median {np.median(r):.0f}, middle half {np.quantile(r, .25):.0f} to {np.quantile(r, .75):.0f}, no result {lost / k:.3f}")
    n0 = 9000
    a, b = signal(15000, n0), signal(30000, n0)
    out.append(f"started too far: object with 9000, pulses 15000 and 30000 = {150} and {300} degree: signals {a:.3f} and {b:.3f}; magnitudes give {two_pulses(abs(a), abs(b), 15000):.0f}, with sign {two_pulses(a, b, 15000):.0f}")
    out.append(f"numbers of the morning on the afternoon object: angle {90 * 19600 / n2:.2f} degree, sine {signal(19600, n2):.4f}, brightness {brightness(90 * 19600 / n2) / brightness(90):.4f}")
    for m in (2, 3, 4, 5, 8, 11):
        x = SERIES[m - 1]
        out.append(f"series ends after {m:2d} pulses, last number taken: {x} = {90 * x / n2:.2f} degree, sine {signal(x, n2):.4f}, brightness {brightness(90 * x / n2) / brightness(90):.4f}")
    out.append(f"first three signals of the run above: {one[0]:.3f} {one[1]:.3f} {one[2]:.3f}; top() says {top(SERIES[:3], one[:3])}")
    for a in (30, 60, 70, 80, 90, 100, 110):
        out.append(f"   wanted 90, got {a}: sine {math.sin(math.radians(a)):.3f}, brightness {brightness(a) / brightness(90):.3f}; echo of a 90/180 pair {math.sin(math.radians(a)) ** 3:.3f}")
    whole = slice_signal(1)
    for x in (6000, 10000, 19600):
        out.append(f"whole slice, calibration number {x}: brightness {slice_signal(x / n2) / whole:.4f}; at the centre of the slice {brightness(90 * x / n2) / brightness(90):.4f}")
    for t1 in (.25, .5, 1.0, 2.5):
        x = sine_fit(SERIES, series_with_recovery(n2, t1))
        out.append(f"series without noise, T1 {t1} s, a pulse each 1.5 s: sine gives {x:.0f}, {100 * (x / n2 - 1):+.1f} per cent")
    for u in (.1, .2, .3):
        x = sine_fit(SERIES, series_with_recovery(n2, .01, uneven=u))
        out.append(f"transmit field uneven by {100 * u:.0f} per cent (standard deviation): {x:.0f}, {100 * (x / n2 - 1):+.1f} per cent")
    write_output(__file__, "b_calibration", out)

    out = [f"magnet of the bench: {1.2e-3 * F0:.0f} Hz per degree Celsius; 90 degree pulse of 300 us: {.25 / 300e-6:.0f} Hz"]
    fine = np.arange(1000, 60001, 20)
    curves = {}
    for df in (0, 200, 500, 1000, 2555):
        s = off_resonance(fine, n2, df)
        j = int(np.argmax(s > s[:1650].max() - 1e-9)) if df else int(np.argmax(s[:2000]))
        inside = fine[:1551]                          # up to 32 000
        j = int(np.argmax(s[:1551]))
        out.append(f"frequency wrong by {df:5d} Hz: largest signal {s[j]:.3f} at {inside[j]}, {100 * (inside[j] / n2 - 1):+.1f} per cent; at 22000 {off_resonance(n2, n2, df):.3f}")
        curves[df] = s[:1651:25]
    write_csv("ch41-offres.csv", ("n", "a", "b", "c"), [(x / 1000, *v) for x, *v in zip(fine[:1651:25], curves[0], curves[1000], curves[2555])])
    x = sine_fit(SERIES, off_resonance(SERIES, n2, 1000))
    out.append(f"sine through the 16 signals with 1000 Hz: {x:.0f}, {100 * (x / n2 - 1):+.1f} per cent")
    clipped = measured(SERIES, n2, np.random.default_rng(5), gain=1.0, full=.7)
    flat = SERIES[clipped > .69]
    out.append(f"receiver full at 0.7 of the largest signal: numbers {flat[0]} to {flat[-1]} give the same value; first of them = {90 * flat[0] / n2:.0f} degree; "
               f"true range {n2 / 90 * math.degrees(math.asin(.7)):.0f} to {n2 / 90 * (180 - math.degrees(math.asin(.7))):.0f}")
    f = brightness(90) / brightness(90 * 6000 / n2)
    out.append(f"receiver set with 24.5 degree instead of 90, same sequence: the right echo is {f:.2f} times larger = {20 * math.log10(f):.1f} dB")
    write_output(__file__, "c_order", out)


if __name__ == "__main__":
    main()
