"""Chapter 6: random readings, thermal noise, magnitude images, estimation and decision.
Run it to write every number and every plot of the chapter:

    python companion/ch06/noise.py

Units of the picture: receiver units, 5 units for 1 microlitre of water. sigma is the standard deviation of ONE
component (real or imaginary). Every simulation has a fixed seed; the uncertainty of its results is printed beside them.
"""
from __future__ import annotations

import math
import os
import sys

import numpy as np
from scipy import integrate, optimize, special, stats

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import constant, write_csv, write_output  # noqa: E402

KB = constant("boltzmann")
ROOM = constant("room_temperature")

SIGMA = 10.0                 # one image, one component (A-120)
WATER = 20.0                 # signal of 4 microlitres, the smallest crack that matters (A-120)
PIXELS = 100
PRIOR = 10 / 200             # sawn blocks that held water (A-121)
COV = np.array([[100.0, 60.0], [60.0, 100.0]])      # two receive channels (A-122)
SHARED = 4.0                 # variance that is the same in every repetition, out of 100 (A-123)
COIL_R, BAND = 1.0, 10e3     # ohm, Hz (A-124)
V_TOTAL, V_BOX = 17.4, 13.5  # nV r.m.s. at the input (A-124)
ECHOES = (10.0, 50.0)       # ms (A-125)
T2_WATER, T2_RESIN = 100.0, 20.0   # ms (A-125)
TEN = [103, 88, 112, 96, 94, 108, 99, 85, 111, 104]
ARCHIVE = [14, 24, 9, 21]    # four magnitudes of one pixel (A-126)


# ---------------------------------------------------------------- lessons a to c
def spread(x, bessel=True):
    m = sum(x) / len(x)
    return m, math.sqrt(sum((v - m) ** 2 for v in x) / (len(x) - (1 if bessel else 0)))


def outside(k):
    """Share of a Gaussian farther than k standard deviations from its mean (both sides)."""
    return math.erfc(k / math.sqrt(2))


def mean_spread(n, shared=SHARED, total=SIGMA ** 2):
    """Standard deviation of the mean of n readings that share a part of their error."""
    return math.sqrt(shared + (total - shared) / n)


# ---------------------------------------------------------------- lesson d
def thermal(r=COIL_R, t=ROOM, b=BAND):
    return math.sqrt(4 * KB * t * r * b)


# ---------------------------------------------------------------- lesson e
def rice_pdf(m, a, s=1.0):
    return m / s ** 2 * np.exp(-(m - a) ** 2 / (2 * s ** 2)) * special.i0e(m * a / s ** 2)


def rice_mean(a, s=1.0):
    """Mean of the magnitude |a + noise|, noise with standard deviation s in each component."""
    x = a ** 2 / (4 * s ** 2)
    return s * math.sqrt(math.pi / 2) * ((1 + 2 * x) * special.i0e(x) + 2 * x * special.i1e(x))


# [start: alarm]
def false_alarm(t, s, pixels=1):
    """Chance that at least one of the pixels without signal has a magnitude above t."""
    one = math.exp(-t ** 2 / (2 * s ** 2))
    return 1 - (1 - one) ** pixels
# [end: alarm]


def rice_std(a, s=1.0):
    return math.sqrt(a ** 2 + 2 * s ** 2 - rice_mean(a, s) ** 2)


def cdf0(m, s=SIGMA):
    """Chance that the magnitude of an empty pixel is below m."""
    return 1 - math.exp(-m ** 2 / (2 * s ** 2))


def rice_tail(t, a, s):
    """Chance that the magnitude of signal a exceeds t."""
    return float(stats.rice.sf(t / s, a / s))


# ---------------------------------------------------------------- lesson j
def quality(t, s, a=WATER, pixels=PIXELS, prior=PRIOR):
    fa = false_alarm(t, s, pixels)
    sens = 1 - (1 - rice_tail(t, a, s)) * (1 - false_alarm(t, s, pixels - 1))
    ppv = prior * sens / (prior * sens + (1 - prior) * fa)
    quiet = (1 - prior) * (1 - fa) + prior * (1 - sens)
    npv = (1 - prior) * (1 - fa) / quiet if quiet else float("nan")
    return sens, 1 - fa, ppv, npv


# ---------------------------------------------------------------- lesson g
def best_weights(cov, s):
    """Weights with gain 1 for the signal pattern s and the smallest noise."""
    w = np.linalg.solve(cov, s)
    return w / (s @ w)


# ---------------------------------------------------------------- lesson h
def loglik_rice(a, data, s=SIGMA):
    m = np.asarray(data, float)
    return float(np.sum(np.log(m / s ** 2) - (m - a) ** 2 / (2 * s ** 2) + np.log(special.i0e(m * a / s ** 2))))


def ml_rice(data, s=SIGMA):
    r = optimize.minimize_scalar(lambda a: -loglik_rice(a, data, s), bounds=(0, max(data) + 3 * s), method="bounded",
                                 options={"xatol": 1e-6})
    return 0.0 if loglik_rice(0.0, data, s) >= -r.fun else float(r.x)


# ---------------------------------------------------------------- lesson i
def best_spacing(t1=T2_WATER, t2=T2_RESIN):
    """Spacing of the echoes at which the signals of two liquids differ most."""
    return math.log(t1 / t2) / (1 / t2 - 1 / t1)


def liquid_ratio(first, second, dt=ECHOES[1] - ECHOES[0], s=2.0):
    """Likelihood ratio water : resin of two echo magnitudes; every first-echo signal is taken as equally likely before."""
    a = np.linspace(0, 80, 8001)
    out = [np.trapezoid(rice_pdf(first, a, s) * rice_pdf(second, a * math.exp(-dt / t), s), a) for t in (T2_WATER, T2_RESIN)]
    return float(out[0] / out[1])


# ---------------------------------------------------------------- lesson k
def t2_error(dt, t2=1.0, snr=1.0, share=0.5):
    """Bound on the relative error of T2 from two echoes; snr belongs to the first echo with HALF of the repeats.
    share = part of all repeats spent on the first echo."""
    x = dt / t2
    return math.sqrt(0.5 / share + 0.5 / (1 - share) * math.exp(2 * x)) / x / snr


def fisher_t2(times, t2, s0=1.0, sigma=1.0):
    """Bound on the standard deviation of T2 with unknown amplitude, any echo times (matrix route)."""
    t = np.asarray(times, float)
    u = np.exp(-t / t2)
    j = np.stack([u, s0 * t / t2 ** 2 * u], axis=1)
    return math.sqrt(np.linalg.inv(j.T @ j / sigma ** 2)[1, 1])


# ---------------------------------------------------------------- the scene
def scene(seed, spot):
    """Image 1 (channel 1 only), then the means of 16 OTHER images (two channels) at two echoes; image 1 is not used again."""
    rng = np.random.default_rng(seed)
    chol = np.linalg.cholesky(COV)
    signal = np.zeros(PIXELS, complex)
    signal[spot] = WATER * np.exp(1j * 0.7)

    def images(n, te):
        z = rng.standard_normal((n, PIXELS, 2)) + 1j * rng.standard_normal((n, PIXELS, 2))
        x = z @ chol.T
        x[:, :, 0] += signal * math.exp(-(te - ECHOES[0]) / T2_WATER)
        return x

    first = np.abs(images(1, ECHOES[0])[0, :, 0])
    mean = [np.abs((x[:, :, 0] - 0.6 * x[:, :, 1]).mean(axis=0)) for x in (images(16, te) for te in ECHOES)]
    return first, mean[0], mean[1]


SPOT = 27                    # row 2, column 7 (from 0)


def good_first(f):
    """Conditions on the first picture: brightest pixel 32 (rounded), all others below 28, water pixel hidden (14 to 23)."""
    top = int(np.argmax(f))
    return round(f[top]) == 32 and top != SPOT and np.delete(f, top).max() < 28 and 14 < f[SPOT] < 23


def good_second(m, e):
    """Conditions on the new images: both echoes of the water pixel within one sigma (2 units) of their expected signals."""
    late = WATER * math.exp(-(ECHOES[1] - ECHOES[0]) / T2_WATER)
    return abs(m[SPOT] - WATER) < 2 and abs(e[SPOT] - late) < 2


def good(seed):
    f, m, e = scene(seed, SPOT)
    return good_first(f) and good_second(m, e)


def find_seed():
    return next(s for s in range(200000) if good(s))


SEED = 129                   # first seed that passes good(): the pictures are a chosen case, see the data section


# ---------------------------------------------------------------- output
def lesson_a():
    m, s = spread(TEN)
    _, s0 = spread(TEN, False)
    rng = np.random.default_rng(61)
    big = 100 + SIGMA * rng.standard_normal(2000)
    h, edges = np.histogram(big, bins=np.arange(65, 136, 5))
    write_csv("ch06-histogram.csv", ("x", "n"), [(e + 2.5, n / 2000 / 5) for e, n in zip(edges, h)])
    write_csv("ch06-density.csv", ("x", "p"), [(x, stats.norm.pdf(x, 100, 10)) for x in np.arange(65, 135.5, 1)])
    b = big[:]
    write_output(__file__, "a_readings", [
        f"ten readings: mean {m:.1f}, sum of squares {sum((v - m) ** 2 for v in TEN):.0f}, s = {s:.2f} (N-1), {s0:.2f} (N)",
        f"2000 readings: mean {b.mean():.2f}, s {b.std(ddof=1):.2f}",
        f"usual relative error of s: 10 readings {1 / math.sqrt(18):.2f}, 2000 readings {1 / math.sqrt(2 * 1999):.3f}",
        f"share between 90 and 110: Gaussian {1 - outside(1):.3f}, counted {np.mean(abs(b - 100) < 10):.3f}"])


TAIL12 = 2 * (2 ** 12 - 12) / math.factorial(12)      # sum of 12 uniform numbers farther than 4 sigma (= 4) from its mean


def lesson_b():
    rng = np.random.default_rng(62)
    rows = [f"outside {k} sigma: {outside(k):.3g};  above +{k} sigma: {outside(k) / 2:.3g}" for k in (1, 2, 3, 4, 5)]
    rows.append(f"at least one of 100 outside 3 sigma: {1 - (1 - outside(3)) ** 100:.3f}")
    grid = np.linspace(-4, 4, 161)
    cols = [grid]
    for n in (1, 2, 12):
        half = n / 2                                     # sum of n uniform numbers, scaled to variance 1 (Irwin-Hall)
        width = math.sqrt(n / 12)
        y = grid * width + half
        dens = sum((-1) ** k * special.comb(n, k) * np.where(y > k, np.clip(y - k, 0, None) ** (n - 1) if n > 1 else 1.0, 0)
                   for k in range(n + 1)) / math.factorial(n - 1)
        cols.append(np.clip(dens * width, 0, None) * ((y >= 0) & (y <= n)))
    cols.append(stats.norm.pdf(grid))
    write_csv("ch06-bell.csv", ("x", "one", "two", "twelve", "gauss"), list(zip(*cols)))
    s12 = rng.uniform(-0.5, 0.5, (1_000_000, 12)).sum(axis=1)
    p2, p4 = np.mean(abs(s12) > 2), np.mean(abs(s12) > 4)
    rows += [f"sum of 12 uniform numbers (10^6 trials): beyond 2 sigma {p2:.4f} +- {math.sqrt(p2 / 1e6):.4f}; "
             f"beyond 4 sigma {p4:.2e} +- {math.sqrt(p4 / 1e6):.1e} (Gauss {outside(4):.2e})",
             f"exact beyond 4 sigma: {TAIL12:.3e}, {TAIL12 / outside(4):.2f} of the Gaussian value",
             f"rounding step 1: standard deviation {1 / math.sqrt(12):.3f}"]
    write_output(__file__, "b_gauss", rows)


def lesson_c():
    rng = np.random.default_rng(63)
    ns = [1, 4, 16, 64, 256]
    fixed = math.sqrt(SHARED) * rng.standard_normal(200)          # 100 pixels, two components
    reads = math.sqrt(100 - SHARED) * rng.standard_normal((512, 200))
    sign = np.where(np.arange(512) % 2 == 0, 1.0, -1.0)[:, None]
    rows, table = [], []
    for n in ns:
        plain = (reads[:n] + fixed).mean(axis=0)
        r = math.sqrt(np.mean(plain ** 2))
        k = n if n > 1 else 2                                      # alternation needs pairs
        alt = (sign[:k] * (reads[:k] + fixed)).mean(axis=0)
        q = math.sqrt(np.mean(alt ** 2))
        table.append((n, r))
        rows.append(f"N {n:3d}: ideal {10 / math.sqrt(n):5.2f}  model {mean_spread(n):5.2f}  measured {r:5.2f} +- {r / 20:4.2f}"
                    f"   alternated ({k}) {q:5.2f}, expected {math.sqrt(96 / k):5.2f}")
    a, b = (reads[:128] + fixed).mean(axis=0), (reads[128:256] + fixed).mean(axis=0)
    d = math.sqrt(np.mean((a - b) ** 2))
    rows.append(f"difference of two halves of 256: {d:.2f}, expected {math.sqrt(2 * 96 / 128):.2f} if only the independent part differs")
    rows.append(f"correlation of two repetitions {SHARED / 100:.2f}; two readings +-10: sum {math.sqrt(200):.1f}, same error {20}")
    write_csv("ch06-floor-points.csv", ("n", "r"), table)
    write_csv("ch06-floor.csv", ("n", "ideal", "model"),
              [(n, 10 / math.sqrt(n), mean_spread(n)) for n in np.logspace(0, 3, 61)])
    write_output(__file__, "c_average", rows)


def lesson_d():
    v = thermal() * 1e9
    out2, amp2 = V_TOTAL ** 2 - V_BOX ** 2, V_BOX ** 2 - v ** 2
    f = V_BOX ** 2 / v ** 2
    f290 = 1 + amp2 / (v ** 2 * 290 / ROOM)
    rows = [f"4kTRB: {(v * 1e-9) ** 2:.4g} V^2, r.m.s. {v:.2f} nV; density {thermal(b=1) * 1e9:.4f} nV/sqrt(Hz)",
            f"available power k T: {10 * math.log10(KB * 290 * 1e3):.2f} dBm/Hz at 290 K",
            f"variances nV^2: total {V_TOTAL ** 2:.1f}, coil {v ** 2:.1f}, amplifier {amp2:.1f}, outside {out2:.1f}",
            f"shares: coil {v ** 2 / V_TOTAL ** 2:.3f}, amplifier {amp2 / V_TOTAL ** 2:.3f}, outside {out2 / V_TOTAL ** 2:.3f}",
            f"r.m.s.: amplifier {math.sqrt(amp2):.2f}, outside {math.sqrt(out2):.2f} nV",
            f"noise-free amplifier: {math.sqrt(V_TOTAL ** 2 - amp2):.2f} nV ({1 - math.sqrt(1 - amp2 / V_TOTAL ** 2):.3f} less); "
            f"without outside part: {V_BOX / V_TOTAL:.3f} of the total",
            f"noise factor {f:.3f} = {10 * math.log10(f):.2f} dB with the source at 293 K; {f290:.3f} at 290 K",
            f"h f / k T at 127.7 MHz, 293 K: {6.62607015e-34 * 127.7e6 / KB / ROOM:.2e}",
            f"coil 77 K: {thermal(t=77) * 1e9:.2f} nV"]
    write_output(__file__, "d_thermal", rows)


def lesson_e():
    rng = np.random.default_rng(65)
    n = 1_000_000
    rows = [f"no signal: mean {rice_mean(0):.4f} sigma, std {rice_std(0):.4f} sigma, ratio {rice_mean(0) / rice_std(0):.3f}"]
    for a in (0, 0.5, 1, 2, 3, 5):
        m = np.hypot(a + rng.standard_normal(n), rng.standard_normal(n))
        rows.append(f"A/sigma {a:3}: mean {rice_mean(a):.4f} (simulated {m.mean():.4f} +- {m.std() / 1000:.4f}), std {rice_std(a):.4f}, "
                    f"bias {rice_mean(a) - a:.4f}, first term 1/(2A) {1 / (2 * a) if a else float('nan'):.4f}, mean M^2 {np.mean(m ** 2):.3f}")
    one = math.exp(-3.2 ** 2 / 2)
    rows += [f"one empty pixel above 32: {one:.5f}; at least one of 100: {false_alarm(32, 10, 100):.3f}",
             f"water pixel (20) above 32: {rice_tail(32, 20, 10):.3f}"]
    top = np.hypot(rng.standard_normal((20000, 100)), rng.standard_normal((20000, 100))).max(axis=1) * 10
    p = np.mean(top >= 32)
    rows.append(f"simulated dry blocks with a pixel above 32: {p:.3f} +- {math.sqrt(p * (1 - p) / 20000):.3f}; median maximum {np.median(top):.1f}")
    rows.append(f"16 averages: magnitudes: empty {10 * rice_mean(0):.2f} +- {10 * rice_std(0) / 4:.2f}, water {rice_mean(20, 10):.2f}; "
                f"A=5: {rice_mean(5, 10):.2f}; complex then magnitude: empty {rice_mean(0, 2.5):.2f}, water {rice_mean(20, 2.5):.2f}, A=5 {rice_mean(5, 2.5):.2f}")
    g = np.linspace(0, 9, 181)
    write_csv("ch06-rice.csv", ("m", "a0", "a1", "a3", "a6"), list(zip(g, *[rice_pdf(g, a) for a in (0, 1, 3, 6)])))
    write_csv("ch06-rice-mean.csv", ("a", "m"), [(a, rice_mean(a)) for a in np.linspace(0, 5, 51)])
    c = rng.standard_normal((2, 90))
    write_csv("ch06-cloud-empty.csv", ("x", "y"), list(zip(10 * c[0], 10 * c[1])))
    c = rng.standard_normal((2, 90))
    write_csv("ch06-cloud-water.csv", ("x", "y"), list(zip(60 * math.cos(.6) + 10 * c[0], 60 * math.sin(.6) + 10 * c[1])))
    write_output(__file__, "e_magnitude", rows)


def snr_methods(case, rng, trials=400):
    """Measured / true SNR of four one- or two-image methods; ROI and background of 400 pixels each."""
    k, a, out = 400, 20.0, []
    channels = 8 if case == "sos" else 1
    shade = 1 + 0.1 * np.linspace(-1, 1, k) if case == "shade" else np.ones(k)
    inner = 1.5 if case == "map" else 1.0
    for _ in range(trials):
        def image(sig, s):
            z = s * (rng.standard_normal((channels, k)) + 1j * rng.standard_normal((channels, k)))
            return np.sqrt(np.sum(np.abs(sig / math.sqrt(channels) + z) ** 2, axis=0))
        one, two = image(a * shade, inner), image(a * shade, inner)
        empty = image(np.zeros(k), 1.0)
        mean = one.mean()
        out.append((mean / one.std(ddof=1), mean / (empty.std(ddof=1) / 0.65514), mean / (empty.mean() / 1.25331),
                    math.sqrt(2) * mean / (one - two).std(ddof=1)))
    true = a / inner
    o = np.array(out) / true
    return o.mean(axis=0), o.std(axis=0)


def lesson_f():
    rng = np.random.default_rng(66)
    rows = ["measured SNR / true SNR (mean of 400 trials; spread of one trial)",
            "case      ROI std        background std  background mean  difference"]
    for case in ("plain", "shade", "sos", "map"):
        m, s = snr_methods(case, rng)
        rows.append(f"{case:6s} " + "  ".join(f"{x:5.2f} +- {y:4.2f}" for x, y in zip(m, s)))
    nc = 8
    chi = math.sqrt(2) * math.exp(special.gammaln(nc + .5) - special.gammaln(nc))
    chi32 = math.sqrt(2) * math.exp(special.gammaln(32.5) - special.gammaln(32))
    rows += [f"uncorrected background std: factor {1 / rice_std(0):.3f}",
             f"8 channels: empty mean {chi:.3f} sigma, std {math.sqrt(16 - chi ** 2):.3f}; 32 channels: mean {chi32:.3f}",
             f"SNR per volume and time: voxel 1x1x3 -> 1 mm cube needs {3 ** 2} times the time",
             f"relative error of a standard deviation from 400 values {1 / math.sqrt(800):.3f}"]
    write_output(__file__, "f_snr", rows)


def lesson_g():
    L = np.linalg.cholesky(COV)
    w = best_weights(COV, np.array([1.0, 0.0]))
    both = np.array([1.0, 1.0])
    s0 = 1 / math.sqrt(np.array([1., 0]) @ np.linalg.solve(COV, np.array([1., 0])))
    s1 = 1 / math.sqrt(both @ np.linalg.solve(COV, both))
    rng = np.random.default_rng(67)
    x = rng.standard_normal((400_000, 2)) @ L.T
    r = x[:, 0] - 0.6 * x[:, 1]
    c = rng.standard_normal((160, 2))
    write_csv("ch06-cloud-pair.csv", ("x", "y"), list(c @ L.T))
    write_csv("ch06-cloud-white.csv", ("x", "y"), list(c))
    est = np.cov(x[:200].T)
    write_output(__file__, "g_channels", [
        f"Cholesky factor {L.tolist()}", f"inverse of it {np.linalg.inv(L).round(4).tolist()}",
        f"weights {w.round(4).tolist()}, noise {s0:.3f}; plain difference {math.sqrt(80):.2f}",
        f"simulated noise of x1-0.6x2: {r.std():.3f} +- {8 / math.sqrt(8e5):.3f}; covariance with x2 {np.mean(r * x[:, 1]):.2f} +- {80 / math.sqrt(4e5):.2f}",
        f"signal in both: weights {best_weights(COV, both).round(3).tolist()}, noise {s1:.3f}, SNR {20 / s1:.3f}; independent {20 * math.sqrt(2) / 10:.3f}",
        f"covariance estimated from 200 readings: {est.round(0).tolist()}",
        f"SNR of 20 units: {20 / 10:.2f} -> {20 / 8:.2f}; time factor {(10 / 8) ** 2:.3f}"])


def lesson_h():
    m = np.array(ARCHIVE, float)
    a = ml_rice(ARCHIVE)
    second = math.sqrt(max(0, np.mean(m ** 2) - 200))
    rows = [f"weighted mean of 22 (8) and 14 (4): {(22 / 64 + 14 / 16) / (1 / 64 + 1 / 16):.2f} +- {1 / math.sqrt(1 / 64 + 1 / 16):.2f}; plain mean 18 +- {math.sqrt(64 + 16) / 2:.2f}",
            f"four magnitudes: mean {m.mean():.2f}, sum of squares {np.sum(m ** 2):.0f}, second moment estimate {second:.2f}, ML {a:.2f}",
            f"ln L relative to its maximum: A=0 {loglik_rice(0, m) - loglik_rice(a, m):.3f}, A=17 {loglik_rice(17, m) - loglik_rice(a, m):.3f}"]
    lo = 0.0
    hi = optimize.brentq(lambda q: loglik_rice(q, m) - loglik_rice(a, m) + 0.5, a, 60)
    rows.append(f"values with ln L within 0.5 of the maximum: {lo if loglik_rice(0, m) - loglik_rice(a, m) > -.5 else 'above 0'} to {hi:.1f}")
    grid = np.linspace(0, 32, 129)
    top = loglik_rice(a, m)
    write_csv("ch06-likelihood.csv", ("a", "rice", "gauss"),
              [(g, math.exp(loglik_rice(g, m) - top), math.exp(-4 * (g - m.mean()) ** 2 / 200)) for g in grid])
    rng = np.random.default_rng(68)
    rows.append("true A, 4 magnitudes, 4000 trials: average of the estimates (mean magnitude, second moment, ML), share of zeros of ML")
    for true in (0, 5, 10, 20, 30):
        d = np.hypot(true + 10 * rng.standard_normal((4000, 4)), 10 * rng.standard_normal((4000, 4)))
        e = np.array([ml_rice(q) for q in d])
        q = np.sqrt(np.clip(np.mean(d ** 2, axis=1) - 200, 0, None))
        rows.append(f"A {true:2d}: exact mean magnitude {rice_mean(true, 10):5.2f}, simulated {d.mean():5.2f}  {q.mean():5.2f}  {e.mean():5.2f}   zeros {np.mean(e < .01):.2f}   "
                    f"rms error {math.sqrt(np.mean((d.mean(axis=1) - true) ** 2)):.2f} {math.sqrt(np.mean((e - true) ** 2)):.2f}  (+- {e.std() / 63:.2f})")
    write_output(__file__, "h_likelihood", rows)


def lesson_i():
    best = best_spacing()
    late = lambda dt: (WATER * math.exp(-dt / T2_WATER), WATER * math.exp(-dt / T2_RESIN))
    rows = [f"largest difference at {best:.2f} ms (closed form)"]
    for dt in (10, 20, 40, 60, 110, 200):
        w, q = late(dt)
        mid = (w + q) / 2
        rows.append(f"spacing {dt:3d} ms: water {w:5.2f}, resin {q:5.2f}, difference {w - q:5.2f} = {(w - q) / 2:.2f} sigma; "
                    f"limit {mid:.2f}: water below it {1 - rice_tail(mid, w, 2):.4f}, resin above it {rice_tail(mid, q, 2):.4f}")
    write_csv("ch06-liquids.csv", ("dt", "water", "resin"), [(d, *late(d)) for d in np.linspace(0, 200, 101)])
    write_output(__file__, "i_echo", rows)


def lesson_k():
    best = optimize.minimize_scalar(t2_error, bounds=(0.3, 3), method="bounded").x
    free = optimize.minimize_scalar(lambda x: (1 + math.exp(x)) / x, bounds=(0.3, 3), method="bounded").x
    rows = [f"equal repeats: best dt/T2 {best:.4f}, error*SNR {t2_error(best):.3f}; bound at SNR 10: {t2_error(best) / 10:.3f}",
            f"free repeats: best dt/T2 {free:.4f}, first echo gets {1 / (1 + math.exp(free)):.3f}, error*SNR {(1 + math.exp(free)) / free / math.sqrt(2):.3f}"]
    for dt in (20, 50, 110, 200, 300):
        rows.append(f"dt {dt} ms, T2 100, SNR 10: {t2_error(dt, 100, 10):.3f}")
    rows.append(f"SNR for 5 %: {t2_error(1.1) / .05:.1f}, repeats x {(t2_error(1.1) / .05 / 10) ** 2:.0f}")
    rows.append(f"dt 110, true T2 20: {t2_error(110, 20, 10):.1f};  T2 300: {t2_error(110, 300, 10):.3f}")
    rng = np.random.default_rng(69)
    pts, ratio = [], []
    for dt in (20, 35, 50, 80, 110, 150, 200, 250):
        n = 200_000
        a, b = 100 + rng.standard_normal(n), 100 * math.exp(-dt / 100) + rng.standard_normal(n)
        t = dt / np.log(a / b)
        pts.append((dt, t.std() / 100 * 10))
        ratio.append(f"{t.std() / 100 / t2_error(dt, 100, 100):.3f}")
    rows.append("simulation / bound at SNR 100, dt 20..250: " + " ".join(ratio))
    for snr in (5, 10, 20):
        a, b = snr + rng.standard_normal(400_000), snr * math.exp(-1.1) + rng.standard_normal(400_000)
        ok = (b > 0) & (a > b)
        t = np.where(ok, 110 / np.log(np.where(ok, a / b, 2)), np.inf)
        q = np.quantile(t, [.1587, .5, .8413])
        rows.append(f"SNR {snr}: no answer {1 - ok.mean():.4f}; median {q[1]:.0f}; middle 68 % from {q[0]:.0f} to {q[2]:.0f}; bound +- {100 * t2_error(1.1) / snr:.0f}")
    write_csv("ch06-echo.csv", ("dt", "e"), [(d, 100 * t2_error(d, 100, 10)) for d in np.linspace(15, 300, 96)])
    write_csv("ch06-echo-points.csv", ("dt", "e"), [(d, 100 * e) for d, e in pts])
    uni = np.linspace(10, 200, 8)
    two = np.array([10.0] * 4 + [10 + 1.109 * 60] * 4)
    free8 = np.array([10.0] * 2 + [10 + 1.278 * 60] * 6)
    rows.append(f"8 echoes, T2 60, first echo 10 ms: uniform 10..200 {fisher_t2(uni, 60) * 1:.1f}; uniform 10..140 {fisher_t2(np.linspace(10, 140, 8), 60):.1f}; "
                f"4+4 {fisher_t2(two, 60):.1f}; 2+6 {fisher_t2(free8, 60):.1f} (units sigma/S0 ms)")
    rows.append(f"0.8 times the mean, error^2 / sigma^2: A=0 {.64:.2f}, A=sigma {.64 + .04:.2f}, 2 sigma {.64 + .16:.2f}, 3 sigma {.64 + .36:.2f}")
    write_output(__file__, "k_bound", rows)


def lesson_j():
    f, m, e = scene(SEED, SPOT)
    top = int(np.argmax(f))
    rows = [f"seed {SEED}; first image: mean of 100 pixels {f.mean():.2f}, std {f.std(ddof=1):.2f}, largest {f[top]:.1f} at {divmod(top, 10)}, second {np.sort(f)[-2]:.1f}, "
            f"water pixel {f[SPOT]:.1f}; pixels above 20: {np.sum(f > 20)}",
            f"mean of 16: water pixel {m[SPOT]:.2f}, old bright pixel {m[top]:.2f}, next largest {np.sort(m)[-2]:.2f}, mean of the other 99 {np.delete(m, SPOT).mean():.2f}",
            f"second echo of the water pixel {e[SPOT]:.2f}; T2 {40 / math.log(m[SPOT] / e[SPOT]):.0f} ms, bound of its relative error {t2_error(.4) / (m[SPOT] / 2):.2f}; largest other pixel {np.delete(e, SPOT).max():.1f}",
            f"pixels of the first image brighter than the water pixel: {np.sum(f > f[SPOT])}"]
    write_csv("ch06-first.csv", ("x", "y", "v"), [(i % 10, i // 10, round(float(f[i]))) for i in range(100)])
    write_csv("ch06-mean.csv", ("x", "y", "v"), [(i % 10, i // 10, round(float(m[i]))) for i in range(100)])
    rows.append("N, sigma of the mean, threshold: sensitivity, specificity, positive and negative predictive value")
    for n, s, t in ((1, 10, 32), (1, 8, 32), (4, 4, 16), (4, 4, 20), (16, 2, 8), (16, 2, 10), (16, 2, 12)):
        q = quality(t, s)
        rows.append(f"N {n:2d} s {s:4.1f} t {t:2d} ({t / s:.1f} s): sens {q[0]:.4f} spec {q[1]:.5f} ppv {q[2]:.4f} npv {q[3]:.5f}   per 1000: "
                    f"{50 * q[0]:.1f} true, {950 * (1 - q[1]):.2f} false")
    for a in (5, 7.5, 10, 12.5, 15):
        rows.append(f"16 images, threshold 10, signal {a}: found {rice_tail(10, a, 2):.3f}")
    for pr in (.02, .05, .1):
        rows.append(f"prior {pr}: ppv {quality(10, 2, prior=pr)[2]:.4f}; first image {quality(32, 10, prior=pr)[2]:.4f}")
    rng = np.random.default_rng(70)
    k = 40000
    wet = rng.random(k) < PRIOR
    z = 2 * (rng.standard_normal((k, 100)) + 1j * rng.standard_normal((k, 100)))
    z[wet, 3] += 20
    alarm = np.abs(z).max(axis=1) > 8
    p = wet[alarm].mean()
    rows.append(f"simulated {k} blocks, threshold 8: {alarm.sum()} alarms, with water {p:.3f} +- {math.sqrt(p * (1 - p) / alarm.sum()):.3f}")
    # the first image: the largest pixel is EXACTLY 32 (density), not "32 or more"
    dry = 100 * cdf0(32) ** 99 * float(rice_pdf(32, 0, 10))
    water = 99 * cdf0(32) ** 98 * float(rice_pdf(32, 0, 10)) * (1 - rice_tail(32, 20, 10)) + cdf0(32) ** 99 * float(rice_pdf(32, 20, 10))
    lr = water / dry
    rows.append(f"largest pixel exactly 32: density ratio water : dry {lr:.3f}, chance of water {lr * PRIOR / (lr * PRIOR + 1 - PRIOR):.4f}")
    rng = np.random.default_rng(74)
    k, tops = 200_000, []
    wet = rng.random(k) < PRIOR
    for part in np.array_split(np.arange(k), 20):
        z = 10 * (rng.standard_normal((len(part), 100)) + 1j * rng.standard_normal((len(part), 100)))
        z[wet[part], 3] += 20
        tops.append(np.abs(z).max(axis=1))
    top_all = np.concatenate(tops)
    for name, hit in (("32 or more", top_all >= 32), ("31 to 33", abs(top_all - 32) < 1)):
        p = wet[hit].mean()
        rows.append(f"simulated {k} blocks, largest pixel {name}: water in {p:.4f} +- {math.sqrt(p * (1 - p) / hit.sum()):.4f}")
    # the second echo: water or resin
    w, q = m[SPOT] * math.exp(-.4), m[SPOT] * math.exp(-2)
    pw, pq = float(rice_pdf(e[SPOT], w, 2)), float(rice_pdf(e[SPOT], q, 2))
    rows.append(f"second echo {e[SPOT]:.2f}: expected for water {w:.2f}, for resin {q:.2f}; densities {pw:.3g} and {pq:.3g}; ratio {pw / pq:.3g}; "
                f"with every first signal equally likely {liquid_ratio(m[SPOT], e[SPOT]):.3g}")
    typical = liquid_ratio(20, 20 * math.exp(-.4))
    rows.append(f"the same ratio for a crack with exactly the expected echoes: {typical:.3g}; one sigma lower second echo {liquid_ratio(20, 20 * math.exp(-.4) - 2):.3g}")
    # three cases for the whole block: water 5 %, resin 5 % / odds, dry; densities of (largest pixel, its second echo)
    first_dry = 100 * float(rice_pdf(m[SPOT], 0, 2)) * float(rice_pdf(e[SPOT], 0, 2))
    grid = np.linspace(0, 80, 8001)
    flat = [np.trapezoid(rice_pdf(m[SPOT], grid, 2) * rice_pdf(e[SPOT], grid * math.exp(-40 / t), 2), grid) / 20 for t in (T2_WATER, T2_RESIN)]
    for odds in (10, 3, 1):
        c = PRIOR * flat[0], PRIOR / odds * flat[1], (1 - PRIOR * (1 + 1 / odds)) * first_dry
        rows.append(f"prior odds water : resin {odds}:1 -> water {c[0] / sum(c):.9f}, resin {c[1] / sum(c):.2e}, dry {c[2] / sum(c):.2e}")
    # a third liquid is not excluded
    for t in (40, 60, 80):
        rows.append(f"a liquid with T2 {t} ms: density ratio water : liquid {pw / float(rice_pdf(e[SPOT], m[SPOT] * math.exp(-40 / t), 2)):.1f}; "
                    f"for a second echo exactly as expected for water {float(rice_pdf(13.41, 13.41, 2) / rice_pdf(13.41, 20 * math.exp(-40 / t), 2)):.1f}")
    a_, b_ = [], []
    for k in range(4000):
        f1, m1, e1 = scene(k, SPOT)
        a_.append(good_first(f1)); b_.append(good_second(m1, e1))
    rows.append(f"conditions of the search: first picture {np.mean(a_):.4f} of 4000 runs, new images {np.mean(b_):.3f} +- {math.sqrt(np.mean(b_) * (1 - np.mean(b_)) / 4000):.3f}")
    rows.append(f"crack shared by two pixels, 10 units each, threshold 10: found {1 - (1 - rice_tail(10, 10, 2)) ** 2:.3f}")
    rows.append(f"two steps: 4 images, threshold 14: sens {quality(14, 4)[0]:.3f}, dry blocks passing {1 - quality(14, 4)[1]:.3f}")
    rows.append(f"volume {m[SPOT] / 5:.2f} +- {2 / 5:.1f} microlitre")
    for n, s in ((1, 8), (4, 4), (16, 2)):
        ts = np.linspace(0.5, 9, 120) * s
        write_csv(f"ch06-roc-{n}.csv", ("fa", "sens"),
                  [(q, w) for w, q in ((quality(t, s)[0], 1 - quality(t, s)[1]) for t in ts) if 1e-4 <= q <= 1])
    write_output(__file__, "j_decision", rows)


def lesson_l():
    s, tau, m0, y = 10.0, 5.0, 12.0, 26.0
    w = tau ** 2 / (tau ** 2 + s ** 2)
    post = m0 + w * (y - m0)
    sp = math.sqrt(1 / (1 / s ** 2 + 1 / tau ** 2))
    rng = np.random.default_rng(72)
    a = m0 + tau * rng.standard_normal(400_000)
    r = a + s * rng.standard_normal(400_000)
    est = m0 + w * (r - m0)
    write_output(__file__, "l_prior", [
        f"posterior {post:.2f} +- {sp:.2f}; weight {w:.2f}; beta = sigma/tau = {s / tau:.1f}",
        f"r.m.s. error over volumes drawn from the prior: reading {np.sqrt(np.mean((r - a) ** 2)):.3f}, with prior {np.sqrt(np.mean((est - a) ** 2)):.3f} (+- 0.01)",
        f"block with true 40: average answer {m0 + w * 28:.1f}; r.m.s. error {math.sqrt((w * s) ** 2 + ((1 - w) * 28) ** 2):.1f}"])


def examples():
    sens, spec, prev = 0.957, 0.867, 0.01
    ppv = sens * prev / (sens * prev + (1 - spec) * (1 - prev))
    npv = spec * (1 - prev) / (spec * (1 - prev) + (1 - sens) * prev)
    rows = [f"screening: per 10000: {1e4 * prev * sens:.1f} true, {1e4 * (1 - prev) * (1 - spec):.1f} false, ppv {ppv:.4f}, 1-npv {1 - npv:.6f}"]
    s2 = sens * .05 / (sens * .05 + (1 - spec) * .95)
    rows.append(f"same test, prevalence 5 %: ppv {s2:.3f}")
    rng = np.random.default_rng(73)
    te = np.linspace(10, 200, 12)
    clean = 100 * np.exp(-te / 60)
    model = lambda t, a, b: a * np.exp(-t / b)
    res = {"magnitude": [], "second moment": [], "complex": [], "first six": []}
    for _ in range(3000):
        re, im = clean + 6 * rng.standard_normal(12), 6 * rng.standard_normal(12)
        m = np.hypot(re, im)
        fit = lambda t, y: optimize.curve_fit(model, t, y, p0=(100, 60))[0][1]
        res["magnitude"].append(fit(te, m))
        res["second moment"].append(fit(te, np.sqrt(np.clip(m ** 2 - 72, 0, None))))
        res["complex"].append(fit(te, re))
        res["first six"].append(fit(te[:6], m[:6]))
    for k, v in res.items():
        rows.append(f"T2 fit, true 60 ms, {k}: mean {np.mean(v):.1f} +- {np.std(v) / math.sqrt(3000):.1f}, spread {np.std(v):.1f}")
    rows.append(f"last echo: A {clean[-1]:.2f}, A/sigma {clean[-1] / 6:.2f}, mean magnitude {rice_mean(clean[-1], 6):.2f}; sixth echo {te[5]:.1f} ms A/sigma {clean[5] / 6:.2f}")
    rows.append(f"bound {fisher_t2(te, 60, 100, 6):.2f} ms")
    # exercises
    r75 = math.sqrt(4 * KB * 290 * 75 * 250e3)
    rows += [f"75 ohm, 290 K, 250 kHz: {r75 * 1e9:.0f} nV",
             f"rho between 25 repeats 0.1: {math.sqrt(1 / 25 + 24 / 25 * .1):.3f}; ideal 0.2",
             f"A/sigma 2: bias exact {rice_mean(2) - 2:.4f}, approx 0.25",
             f"ADC 14 bit, noise 3 steps: total {math.sqrt(9 + 1 / 12):.4f}; noise 0.2 steps rounding",
             f"thresholds for 1 %: 100 pixels {math.sqrt(2 * math.log(1e4)):.2f} sigma, 10000 pixels {math.sqrt(2 * math.log(1e6)):.2f}; ratio {math.sqrt(1.5):.4f}",
             f"median of the largest of 100: {10 * math.sqrt(-2 * math.log(1 - .5 ** .01)):.2f}",
             f"window 1/4 1/2 1/4: variance {3 / 8}, neighbours {.25 / .375:.3f}, second {.0625 / .375:.3f}",
             f"correlation 0.5: weight 0.5, noise {math.sqrt(75):.2f}"]
    write_output(__file__, "x_examples", rows)


def main():
    for f in (lesson_a, lesson_b, lesson_c, lesson_d, lesson_e, lesson_f, lesson_g, lesson_h, lesson_i, lesson_j, lesson_k,
              lesson_l, examples):
        print(f"--- {f.__name__}")
        f()


if __name__ == "__main__":
    if "--seed" in sys.argv:
        print(find_seed())
    else:
        main()
