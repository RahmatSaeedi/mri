"""Numbers of the lessons of chapter 57: readings, budget, limits, instruments, phantom, examples.

    python companion/ch57/measure.py
"""
import cmath
import math
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bookdata import constant, read, write_csv, write_output  # noqa: E402

EULER = 0.5772156649


def phi(z):
    return 0.5 * math.erfc(-z / math.sqrt(2))


# ---- readings and budget
def mean_error(common, scatter, n):
    """Usual error of the mean of n readings: common part and scatter."""
    return math.hypot(common, scatter / math.sqrt(n))


def rss(*parts):
    return math.sqrt(sum(p * p for p in parts))


def uniform(half):
    return half / math.sqrt(3)


def with_common(signs, common, own):
    """Relative doubt of a product of powers: one common and one own error per factor."""
    return math.hypot(common * sum(signs), own * math.sqrt(sum(s * s for s in signs)))


def pass_probability(true, limit, relative):
    """Reading normal about the true value; accepted at or above the limit."""
    return phi((true - limit) / (relative * true))


# ---- oscilloscope and probe
def one_pole(f, band):
    return 1 / math.sqrt(1 + (f / band)**2)


def seen_frequency(f, rate):
    r = f % rate
    return min(r, rate - r)


def resonance(l, c):
    return 1 / (2 * math.pi * math.sqrt(l * c))


def without_probe(f1, f2):
    """Resonance without a probe from the readings with one and with two equal probes."""
    return 1 / math.sqrt(2 / f1**2 - 1 / f2**2)


# ---- network analyser, one port
def raw(gamma, d, t, s):
    return d + t * gamma / (1 - s * gamma)


def three_standards(m_short, m_open, m_load):
    a, b = m_open - m_load, m_load - m_short
    return m_load, 2 * a * b / (a + b), (a - b) / (a + b)


def corrected(m, d, t, s):
    return (m - d) / (t + s * (m - d))


def db(x):
    return 20 * math.log10(abs(x))


def through_cable(gamma, f, length, loss=0.0, velocity=0.66):
    """Reflection seen before a cable: two passes of delay and loss (dB, one way)."""
    turn = 2 * 360 * f * length / (velocity * 299792458.0)
    return gamma * 10**(-2 * loss / 20) * cmath.exp(-1j * math.radians(turn)), turn


def impedance(gamma, z0=50.0):
    return z0 * (1 + gamma) / (1 - gamma)


# ---- spectrum analyser
def noise_level(rbw, nf):
    return 10 * math.log10(constant("boltzmann") * 290 * 1000) + 10 * math.log10(rbw) + nf


LOG_ERROR = 10 * EULER / math.log(10)              # mean of the decibels of noise is this much below its mean power


def noise_factor(enr_db, y_db):
    return 10**(enr_db / 10) / (10**(y_db / 10) - 1)


# ---- phantom and probe droplet
def droplet(k, radius):
    x = 2 * math.pi * k * radius
    return 1.0 if x == 0 else 3 * (math.sin(x) - x * math.cos(x)) / x**3


def main():
    r = read("ch29", "bench_bore_resistance")
    lead, scatter = 0.200, 0.003
    lines = [f"coil {r:.3f} ohm, leads and contacts {lead:.3f} ohm, scatter {scatter:.3f} ohm", "   n   two wires: usual error (mohm)   four wires (mohm)"]
    rng = np.random.default_rng(57)
    x = rng.normal(0, scatter, 100)
    for n in (1, 4, 25, 100):
        lines.append(f"{n:4d} {1e3 * mean_error(lead, scatter, n):16.2f} {1e3 * scatter / math.sqrt(n):22.2f}")
    write_output(__file__, "b_readings", lines)
    run = np.cumsum(x) / np.arange(1, 101)
    write_csv("ch57-readings.csv", ("n", "one", "mean"), [(k + 1, r + lead + x[k], r + lead + run[k]) for k in range(100)])

    v, rl = 8.1, 50.0
    p = v * v / (2 * rl)
    gain, res, rep = uniform(2.0), uniform(1.0), 0.5
    u = rss(2 * gain, res, 2 * rep)
    lines = [f"P = {p:.4f} W; V 1 % larger: {(1.01 * v)**2 / (2 * rl) / p:.4f}",
             f"scope gain {gain:.2f} %, resistor {res:.2f} %, scatter {rep:.2f} %",
             f"parts of P: {2 * gain:.2f}, {res:.2f}, {2 * rep:.2f} %; together {u:.2f} %, k = 2 {2 * u:.1f} %; {p * u / 100:.4f} W, {2 * p * u / 100:.3f} W",
             f"resistor ten times better: {rss(2 * gain, res / 10, 2 * rep):.2f} %; scope gain halved: {rss(gain, res, 2 * rep):.2f} %",
             f"two voltages, common {gain:.2f} % and own {rep:.2f} %: product {with_common((1, 1), gain, rep):.2f} %, ratio {with_common((1, -1), gain, rep):.2f} %, "
             f"naive root of squares {math.sqrt(2) * math.hypot(gain, rep):.2f} %"]
    write_output(__file__, "c_budget", lines)

    rel = 1 / math.sqrt(2 * 399)
    accept = 86.0
    lines = [f"relative doubt of an s.d. from 400 pixels {100 * rel:.2f} %, from 100 images {100 / math.sqrt(2 * 99):.2f} %",
             f"80 (1 + 2 x 0.035) = {80 * (1 + 2 * rel):.2f}; for 100 images {80 * (1 + 2 / math.sqrt(198)):.2f}",
             "true SNR   accepted at 80 (%)   accepted at 86 (%)"]
    for t in (70, 76, 80, 84, 86, 90, 95, 100):
        lines.append(f"{t:6d} {100 * pass_probability(t, 80, rel):16.1f} {100 * pass_probability(t, accept, rel):18.1f}")
    write_output(__file__, "d_limit", lines)
    write_csv("ch57-limit.csv", ("t", "bare", "guard"), [(t, 100 * pass_probability(t, 80, rel), 100 * pass_probability(t, accept, rel)) for t in np.arange(68, 102.1, .5)])

    fb, fc = read("ch11", "larmor_frequency_bench"), read("ch11", "larmor_frequency_clinical")
    window = read("ch13", "bench_path_time")
    lines = ["bandwidth   2.129 MHz   127.7 MHz (part of the amplitude)   rise (ns)"]
    for b in (20e6, 100e6, 200e6, 500e6, 1e9):
        lines.append(f"{b / 1e6:7.0f} MHz {one_pole(fb, b):9.4f} {one_pole(fc, b):11.3f} {0.35 / b * 1e9:24.2f}")
    lines += [f"edge 20 ns seen with 3.5 ns: {rss(20, 3.5):.2f} ns; edge 2 ns: {rss(2, 3.5):.2f} ns",
              f"bandwidth for 1 % and 3 % error at 127.7 MHz: {fc / math.sqrt(1 / .99**2 - 1) / 1e6:.0f}, {fc / math.sqrt(1 / .97**2 - 1) / 1e6:.0f} MHz"]
    for m in (1e5, 1e6, 1e7):
        rate = m / window
        lines.append(f"memory {m:.0e} in {1e3 * window:.2f} ms: {rate / 1e6:.3f} MS/s, wave seen at {seen_frequency(fb, rate) / 1e6:.3f} MHz")
    lines.append(f"8 bits over 10 V: step {10 / 256 * 1e3:.0f} mV; 12 bits {10 / 4096 * 1e3:.1f} mV")
    write_output(__file__, "e_scope", lines)
    write_csv("ch57-band.csv", ("f", "b100", "b500"), [(f, one_pole(f, 100), one_pole(f, 500)) for f in np.geomspace(1, 1000, 121)])

    reactance = read("ch33", "bench_coil_voltage_20uT") / read("ch33", "bench_coil_current_20uT")
    l = reactance / (2 * math.pi * fb)
    c = 1 / (2 * math.pi * fb * reactance)
    f1, f2 = resonance(l, c + 12e-12), resonance(l, c + 24e-12)
    lines = [f"transmit coil of the bench: {reactance:.0f} ohm, {l * 1e6:.0f} uH, {c * 1e12:.1f} pF",
             f"one probe of 12 pF: {f1 / 1e6:.3f} MHz; two: {f2 / 1e6:.3f} MHz; without: {without_probe(f1, f2) / 1e6:.3f} MHz",
             f"rounded readings 1.62 and 1.36: {without_probe(1.62, 1.36):.3f} MHz",
             f"0.01 MHz in each reading: parts {2 * (2.129 / 1.62)**3 * .01:.3f} and {(2.129 / 1.36)**3 * .01:.3f}, together {rss(2 * (2.129 / 1.62)**3, (2.129 / 1.36)**3) * .01:.3f} MHz",
             f"straight line in f instead of 1/f^2: {(2 * f1 - f2) / 1e6:.3f} MHz",
             f"width f0/Q with Q 47: {fb / 47 / 1e3:.0f} kHz; 10 Mohm against {47 * reactance / 1e3:.0f} kohm",
             f"probe 12 pF: {1 / (2 * math.pi * fb * 12e-12) / 1e3:.1f} kohm at 2.129 MHz, {1 / (2 * math.pi * fc * 12e-12):.0f} ohm at 127.7 MHz",
             f"ground lead 200 nH with 9.5 pF: {resonance(200e-9, 9.5e-12) / 1e6:.0f} MHz; 10 nH: {resonance(10e-9, 9.5e-12) / 1e6:.0f} MHz"]
    write_output(__file__, "f_probe", lines)
    write_csv("ch57-loading.csv", ("c", "inv"), [(q, 1 / (resonance(l, c + q * 1e-12) / 1e6)**2) for q in np.linspace(0, 26, 27)])

    d, t, s = .05, .9, .1
    m = [raw(g, d, t, s) for g in (-1, 1, 0)]
    found = three_standards(*m)
    lines = [f"raw short {m[0]:.4f}, open {m[1]:.4f}, load {m[2]:.4f}; found d {found[0]:.3f}, t {found[1]:.3f}, s {found[2]:.3f}",
             f"coil with 0.10: raw {raw(.1, d, t, s):.4f}, corrected {corrected(raw(.1, d, t, s), *found):.4f}",
             f"rounded: raw 0.141 corrected {corrected(.141, .05, .9, .1):.4f}",
             f"check 100 ohm: {50 / 150:.4f}; raw {raw(1 / 3, d, t, s):.4f}",
             f"left directivity 40 dB: 0.10 is read {db(.11):.1f} to {db(.09):.1f} dB; 0.02 {db(.03):.1f} to {db(.01):.1f} dB"]
    for f in (fb, fc):
        for g in (.3,):
            seen, turn = through_cable(g, f, 3)
            z = impedance(seen)
            lines.append(f"3 m cable, {f / 1e6:.3f} MHz: turn {turn:.1f} deg (rest {turn % 360:.1f}); {impedance(g):.1f} ohm is read as {z.real:.1f} {z.imag:+.1f}j, size {abs(seen):.2f}")
    for loss in (0, .5, 1, 2, 3):
        lines.append(f"cable {loss} dB: true 0.50 ({db(.5):.1f} dB) is read {abs(through_cable(.5, fc, 3, loss)[0]):.3f} ({db(through_cable(.5, fc, 3, loss)[0]):.1f} dB); open {10**(-loss / 10):.3f}")
    write_output(__file__, "g_plane", lines)

    lines = ["RBW (kHz)  noise (dBm), noise figure 20 dB"]
    lines += [f"{b / 1e3:8.0f} {noise_level(b, 20):10.1f}" for b in (1e3, 1e4, 1e5)]
    for b in (1e3, 1e4, 1e5):
        lines.append(f"line of -110 dBm in RBW {b / 1e3:.0f} kHz: display {10 * math.log10(10**-11.0 + 10**(noise_level(b, 20) / 10)):.1f} dBm")
    nf = read("ch34", "chain_noise_figure")
    z = np.random.default_rng(3).exponential(size=1_000_000)
    lines += [f"mean of decibels below mean power: {LOG_ERROR:.3f} dB; simulated {-10 * np.log10(z).mean():.3f}",
              f"chain of chapter 34: {nf:.2f} dB, read with mean of decibels {nf - LOG_ERROR:.2f} dB",
              f"two readings 1 and 100: mean {10 * math.log10(50.5):.1f} dB, mean of decibels 10.0 dB"]
    write_output(__file__, "h_spectrum", lines)
    rows = []
    for f in np.linspace(-150, 150, 301):
        shape = [math.exp(-4 * math.log(2) * (f / b)**2) for b in (3, 30)]
        rows.append((f, *(10 * math.log10(10**-11.0 * q + 10**(noise_level(1e3 * b, 20) / 10)) for q, b in zip(shape, (3, 30)))))
    write_csv("ch57-rbw.csv", ("f", "narrow", "wide"), rows)

    t0 = 2.5
    c50 = (1 / .3 - 1 / t0) / 20.46
    c3 = (1 / .3 - 1 / t0) / 6.97
    big = .04
    lines = [f"manganese for T1 300 ms: {c50:.3f} mM at 64 mT, {c3:.3f} mM at 3 T; the second at 64 mT gives {1e3 / (1 / t0 + 20.46 * c3):.0f} ms",
             f"nickel for T1 300 ms at 64 mT: {(1 / .3 - 1 / t0) / .59:.1f} mM",
             f"magnetization {100 / 293:.2f} % per K; {COMMON_PERCENT / (100 / 293):.1f} K for {COMMON_PERCENT} %",
             f"bottle of 4 cm radius: swirl decays with {big**2 / (3.8317**2 * 1.0e-6):.0f} s, to 1 % in {big**2 / (3.8317**2 * 1.0e-6) * math.log(100) / 60:.0f} min; "
             f"heat by conduction alone {big**2 / (2.4048**2 * 1.43e-7) / 60:.0f} min, from 5 K to 0.1 K {big**2 / (2.4048**2 * 1.43e-7) / 3600 * math.log(1.602 * 50):.1f} h",
             f"gain change of {COMMON_PERCENT} % is {20 * math.log10(1 + COMMON_PERCENT / 100):.2f} dB",
             f"flip angle error {100 * read('ch41', 'calibration_number_fit_error'):.1f} % at 90 degrees: signal {100 * (1 - math.cos(math.pi / 2 * .008)):.4f} % smaller; "
             f"1.7 % smaller needs an angle wrong by {100 * math.acos(1 - .017) / (math.pi / 2):.0f} %",
             f"with a refocusing pulse wrong by the same part: {100 * math.acos((1 - .017)**(1 / 3)) / (math.pi / 2):.1f} %",
             f"field error of a probe 0.1 mm out of place in 10 mT/m: {1e6 * .010 * 1e-4:.1f} uT"]
    write_output(__file__, "i_phantom", lines)

    lines = []
    for radius in (.4e-3, .5e-3, 1e-3):
        lines.append(f"droplet radius {1e3 * radius:.1f} mm: " + ", ".join(f"pixel {p} mm: {droplet(500 / p, radius):.3f}" for p in (2, 1, .5)) + f"; first zero at pixel {1e3 / (2 * 4.4934 / (2 * math.pi * radius)):.2f} mm")
    lines.append(f"80 mT/m, radius 0.5 mm: signal zero after {4.4934 / (2 * math.pi * constant_gamma() * .08 * .5e-3) * 1e3:.2f} ms")
    e = read("ch29", "clinical_y_eddy_after_1ms")
    lines.append(f"3 T design, y: gradient missing 1 ms after the ramp {100 * e:.1f} %")
    write_output(__file__, "k_field", lines)

    # worked examples and exercises
    rate = read("ch27", "bench_drift_rate")
    lines = [f"example 1: frequency at the first reading, scatter 4 Hz, drift at most {rate} Hz/s, 1 s per reading, clock +-1 ppm"]
    for n in (1, 2, 4, 5, 8, 16):
        a, b, c1 = 4 / math.sqrt(n), uniform(rate * (n - 1) / 2), uniform(fb * 1e-6)
        lines.append(f"  n {n:2d}: {a:.2f} {b:.2f} {c1:.2f} -> {rss(a, b, c1):.2f} Hz")
    x = np.arange(16.0)
    start = 4 * math.sqrt(1 / 16 + x.mean()**2 / ((x - x.mean())**2).sum())
    lines.append(f"  straight line through 16 readings: start value {start:.2f} Hz, with the clock {rss(start, uniform(fb * 1e-6)):.2f} Hz")
    f = noise_factor(15, 14)
    a, b = 10 * math.log10(noise_factor(15.2, 14) / f), 10 * math.log10(f / noise_factor(15, 14.1))
    lines += [f"example 2: ENR 15 dB, Y 14 dB: 31.6/(25.1 - 1) = {f:.3f}, {10 * math.log10(f):.2f} dB; ENR 0.2 dB larger {10 * math.log10(noise_factor(15.2, 14)):.2f}; Y 0.1 dB larger {10 * math.log10(noise_factor(15, 14.1)):.2f}; "
              f"parts {a:.3f} and {b:.3f}, together {rss(a, b):.3f} dB",
              f"example 3: read 0.080 +- 0.010 before a cable of 1.5 dB: {.08 * 10**.15:.3f} +- {.01 * 10**.15:.3f}",
              f"exercise 1: {uniform(.02):.4f}; exercise 3: 5 ns with 200 MHz: {rss(5, 1.75):.2f} ns, true from 5.3 read: {math.sqrt(5.3**2 - 1.75**2):.2f}",
              f"exercise 4: 9.00 and 8.40 MHz: {without_probe(9, 8.4):.2f} MHz; C over probe {1 / ((9.0 / 8.4)**2 - 1) - 1:.2f}",
              f"exercise 5: QL 180, depth 0.33: beta {.67 / 1.33:.3f}, Q0 {180 * (1 + .67 / 1.33):.0f}; other side beta {1.33 / .67:.3f}, Q0 {180 * (1 + 1.33 / .67):.0f}",
              f"exercise 6: NF 18 dB, line -100 dBm, noise 10 dB below: RBW {10**((-110 + 174 - 18) / 10) / 1e3:.0f} kHz; log error exercise",
              f"exercise 7: nickel at 64 mT T1 200 ms: {(5 - .4) / .59:.2f} mM",
              f"exercise 8: 1 pixel 3 %, 100 pixels 0.9 %: random part alone 0.30, common {math.sqrt(.9**2 - .3**2):.2f} % if one-pixel noise is {math.sqrt((9 - .81) / .99):.2f} %",
              f"exact split: common {math.sqrt((.81 * 100 - 9) / 99):.3f} %, own {math.sqrt((9 - .81) * 100 / 99):.3f} %",
              f"exercise 9: mean 980, s.d. of difference 19.4, 625 pixels: {math.sqrt(2) * 980 / 19.4:.1f}, doubt {100 / math.sqrt(2 * 624):.1f} %, accept at 80: {80 * (1 + 2 / math.sqrt(1248)):.1f}"]
    write_output(__file__, "m_examples", lines)


COMMON_PERCENT = 1.73


def constant_gamma():
    return read("ch11", "larmor_frequency_clinical") / 3.0


if __name__ == "__main__":
    main()
