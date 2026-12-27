"""Chapter 36: the digital receiver chain. Every number and every plot of the chapter.

    python companion/ch36/receiver.py                              # all tables and plots, under a minute
    python companion/ch36/receiver.py --largest -50 --band 50e3 --snr 73.1 --rate 100e6 --full-scale 10

The second line gives the lowest and the highest gain between the coil and the converter for your own case.
The transverse magnetization turns as exp(-i w t), as in the whole book. dB of a power ratio everywhere.
"""
from __future__ import annotations

import argparse
import math
import os
import sys

import numpy as np
from scipy.fft import fftn
from scipy.signal import firwin2
from scipy.special import ellipe, ellipk

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import ROOT, constant, publish, read, write_csv, write_output  # noqa: E402

PI, KB = math.pi, constant("boltzmann")
F_BENCH, F_CLIN = read("ch11", "larmor_frequency_bench"), read("ch11", "larmor_frequency_clinical")
T0, ROHM = 290.0, 50.0

# ---- levels from other chapters
S_CLIN, N_CLIN = read("ch34", "signal_power_max"), read("ch34", "noise_power_200khz")   # dBm at the preamplifier input
PRE_GAIN, PRE_NF = read("ch34", "preamp_gain"), read("ch34", "preamp_noise_figure")
CABLE = 3.0                          # dB, as in chapter 34
NF_BENCH = 1.3                       # dB, measured at 3 MHz, chapter 34
B_CLIN, B_BENCH = 200e3, 20e3        # image bandwidth
HUMAN = 80.0                         # dB, design value; largest measured in human images at 3 T: 87.6 dB as 2 S0 / sigma (Gabr 2009)
CHAIN_NF = read("ch34", "chain_noise_figure")      # preamplifier, cable and later amplifiers, without the converter
CHANNELS = 64
BOTTLE = 1e-3                        # m^3 of water in the bench coil

# ---- converters: opened data sheets (typical values), and one measured board
LTC2145 = dict(bits=14, snr=73.1, snr_hf=72.6, sigma=1.25, fs_dbm=10.0, jitter=0.10e-12, bandwidth=750e6)
AD9656 = dict(bits=16, snr=80.1, snr_hf=75.0, fs_dbm=12.9, jitter=0.135e-12, bandwidth=650e6)
BOARD = dict(bits=14, snr=63.0, fs_dbm=10.0)            # Red Pitaya with the LTC2145-14, as measured (Tourigny-Plante 2018)

HEAD = 3.0                           # dB kept free above the largest signal
LOSS = 0.05                          # the group's limit: the noise of the converter may cost 5 % of the SNR
R_BENCH, R_CLIN = 125e6, 100e6       # sampling rates
CIC_N, TAPS, R2 = 4, 61, 5
R1_BENCH, R1_CLIN = 625, 50


def db(x):
    return 10 * math.log10(x)


def lin(x):
    return 10 ** (x / 10)


def volts(dbm):
    """RMS voltage on 50 ohm."""
    return math.sqrt(1e-3 * lin(dbm) * ROHM)


def thermal(band, nf=0.0):
    """Noise power (dBm) of a 290 K source and an amplifier of that noise figure."""
    return db(KB * T0 * band / 1e-3) + nf


def snr_ideal(n):
    return 20 * n * math.log10(2) + db(1.5)


def enob(snr):
    return (snr - db(1.5)) / (20 * math.log10(2))


def process_gain(rate, band):
    return db(rate / 2 / band)


def margin(loss=LOSS):
    """How far (dB) the added noise must lie below the coil noise so that the SNR falls by `loss`."""
    return -db(1 / (1 - loss) ** 2 - 1)


def range_from_paper(dr):
    """Gabr 2009 prints 20 log10(2 S0 / sigma), sigma of ONE of the two channels; here D is a ratio of powers, S0^2 / (2 sigma^2)."""
    return dr - 20 * math.log10(2) - db(2)


def margin_with_chain(loss=LOSS):
    """As margin(), if the cable and the amplifiers before the converter take their share of the loss first."""
    other = lin(CHAIN_NF - PRE_NF) - 1
    return -db(1 / (1 - loss) ** 2 - 1 - other)


def fewer_nominal_bits(adc, fewer):
    """SNR (dB) of the same converter if only its rounding gets coarser and all its other noise stays."""
    step = lin(-snr_ideal(adc["bits"]))
    return -db(lin(-adc["snr"]) - step + step * 4**fewer)


def bench_signal(volume=BOTTLE):
    """Available power (dBm) of a water sample in the bench coil, by reciprocity from its B1 per root watt."""
    eta = read("ch33", "bench_b1_per_root_watt")
    m = read("ch11", "magnetization_water_bench_room")
    return db((2 * PI * F_BENCH * m * volume * eta) ** 2 / 4 / 1e-3)


# [start: budget]
def snr_kept(gain, noise_in, adc, rate, band):
    """Share of the SNR that is left; gain in dB, noise_in in dBm."""
    converter = adc["fs_dbm"] - adc["snr"] - process_gain(rate, band)
    return 1 / math.sqrt(1 + lin(converter - (noise_in + gain)))


def gain_window(largest, noise_in, adc, rate, band, loss=LOSS):
    """Lowest and highest total gain (dB)."""
    converter = adc["fs_dbm"] - adc["snr"] - process_gain(rate, band)
    return converter + margin(loss) - noise_in, adc["fs_dbm"] - HEAD - largest
# [end: budget]


# ---------------------------------------------------------------- quantization
def quantize(x):
    return np.round(x)


def mean_reading(x, sigma, terms=6):
    """Mean output of a rounding converter (steps) for the input x with Gaussian noise sigma."""
    k = np.arange(1, terms + 1)
    return x + np.sum((-1) ** k / (PI * k) * np.exp(-2 * (PI * k * sigma) ** 2) * np.sin(2 * PI * k * x)) if sigma else float(np.round(x))


# ---------------------------------------------------------------- zones, jitter
def alias(f, fs):
    """(frequency seen in 0..fs/2, zone counted from 1, reversed?)"""
    zone = int(f // (fs / 2)) + 1
    return abs(f - fs * round(f / fs)), zone, zone % 2 == 0


def neighbours(f, fs):
    """The two nearest frequencies outside that fall on the same place."""
    a = alias(f, fs)[0]
    other = sorted({abs(s * a + k * fs) for k in range(8) for s in (1, -1)} - {f}, key=lambda g: abs(g - f))
    other = [g for g in other if abs(g - f) > 1]
    return [max((g for g in other if g < f), default=None), min(g for g in other if g > f)]


def resonator(f, f0, q, n=1):
    """Attenuation (dB) of n resonators."""
    return n * db(1 + (q * (f / f0 - f0 / f)) ** 2)


def jitter_snr(f, sigma):
    return -20 * math.log10(2 * PI * f * sigma)


# ---------------------------------------------------------------- the down-converter
def tuning_word(f, fs, bits=32):
    return round(f / fs * 2**bits)


def cic_response(f, n=CIC_N, r=R1_BENCH):
    """|H|; f in units of the rate after the CIC filter."""
    f = np.asarray(f, float)
    with np.errstate(divide="ignore", invalid="ignore"):
        h = np.sin(PI * f) / (r * np.sin(PI * f / r))
    return np.abs(np.where(f == 0, 1.0, h)) ** n


def fir_taps(r1, pass_=0.07, stop=0.13, taps=TAPS, correct=True):
    """Low-pass filter for the second stage; frequencies in units of the rate after the CIC filter."""
    f = np.linspace(0, .5, 501)
    want = np.where(f <= pass_, 1.0, np.clip((stop - f) / (stop - pass_), 0, 1))
    if correct:
        want = want / np.maximum(cic_response(f, r=r1), .2)
    h = firwin2(taps, f, want, fs=1.0, window=("kaiser", 5.65))
    return h / h.sum()


# [start: ddc]
def down_convert(codes, word, r1, fir, r2=5, n=4):
    """Real converter codes -> complex samples (n: stages of the CIC filter)."""
    # oscillator: a 32-bit phase counter
    phase = (np.arange(len(codes), dtype=np.uint64) * np.uint64(word)) % 2**32
    x = 2 * codes * np.exp(2j * np.pi * phase / 2**32)
    # integers: overflow wraps round
    y = np.round(np.array([x.real, x.imag]) * 2**10).astype(np.int64)
    for _ in range(n):
        y = np.cumsum(y, axis=1)          # high rate
    y = y[:, r1 - 1::r1]                  # keep one of r1
    for _ in range(n):
        y = np.diff(y, axis=1, prepend=0) # low rate
    z = (y[0] + 1j * y[1]) / (2.0**10 * float(r1) ** n)
    return np.convolve(z, fir)[:len(z)][::r2]
# [end: ddc]


def delay_seconds(fs, r1, taps=TAPS, n=CIC_N):
    """(CIC, FIR) group delay. The CIC output number m is taken at the clock r1 (m + 1) - 1."""
    return n * (r1 - 1) / 2 / fs, (taps - 1) / 2 * r1 / fs


def word_length(bits, r1, n=CIC_N):
    return bits + math.ceil(n * math.log2(r1))


# an object on the bench: two blocks and a thin gap, 128 mm field of view
BLOCKS = ((-40e-3, -4e-3, 1.0), (2e-3, 40e-3, 0.7))
G_BENCH = read("ch13", "bench_readout_gradient")
GBAR = F_BENCH / 0.05


def profile_signal(t):
    """Complex signal of the blocks, echo at t = 0, in the frame of the reference; exp(-i 2 pi gbar G x t)."""
    w = 2 * PI * GBAR * G_BENCH
    s = np.zeros(len(t), complex)
    for a, b, d in BLOCKS:
        s += d * (b - a) * np.sinc(w * t * (b - a) / 2 / PI) * np.exp(-1j * w * t * (a + b) / 2)
    return s / sum(d * (b - a) for a, b, d in BLOCKS)


def simulate(noise_steps=1.25, amplitude=5000.0, bits=14, r1=R1_BENCH, correct=True, seed=36, noise_on=True):
    """The bench echo through noise, 14-bit converter and down-converter -> times, samples, truth at the same times."""
    fs = R_BENCH
    half = 2.2e-3
    n = int(round(2 * half * fs / (r1 * R2))) * r1 * R2
    t = np.arange(n) / fs - half
    s = profile_signal(t) * np.exp(-2j * PI * F_BENCH * (t + half))
    rng = np.random.default_rng(seed)
    v = amplitude * s.real + (rng.normal(0, noise_steps, n) if noise_on else 0)
    codes = np.clip(np.round(v), -(2 ** (bits - 1)), 2 ** (bits - 1) - 1)
    word = tuning_word(F_BENCH, fs)
    out = down_convert(codes, word, r1, fir_taps(r1, correct=correct))
    clock = (r1 - 1 + r1 * R2 * np.arange(len(out))) / fs - half               # time at which each output appears
    return clock, out / amplitude, sum(delay_seconds(fs, r1))


# ---------------------------------------------------------------- 3-D ball and the gain steps
FOV, RADIUS, LINES = 0.224, 0.09, 256
NEAR, STEP14, STEP16 = 12, 22.0, 14.0          # lines nearer than 12 get the low gain; second gain with 14 and 16 bits (dB)


def ball(k):
    """Signal of a ball at the distance k (1/m) from the centre of k-space, over its value at the centre."""
    x = 2 * PI * RADIUS * np.maximum(np.abs(k), 1e-9)
    return np.where(x < 1e-3, 1.0, 3 * (np.sin(x) - x * np.cos(x)) / x**3)


def uniform_echo(n, points=4000):
    """Largest echo of the lines at the distance n (lines) or more, coil that sees the whole ball alike; over the centre."""
    return float(np.abs(ball(np.linspace(n, n + 8, points) / FOV)).max())


# one of the 32 loops of chapter 34: radius, distance of its plane from the centre of the ball
LOOP = 0.0471
HEIGHT = math.sqrt(0.105**2 - LOOP**2)


def loop_field(x, y, z):
    """Receive sensitivity Bx - i By (free scale) of a loop with its axis along x; static field, no waves. B0 is along z."""
    rho, h = np.hypot(y, z) + 1e-12, x - HEIGHT
    near, far = (LOOP - rho) ** 2 + h**2, (LOOP + rho) ** 2 + h**2
    k, e = ellipk(1 - near / far), ellipe(1 - near / far)
    along = (k + (LOOP**2 - rho**2 - h**2) / near * e) / np.sqrt(far)
    across = h / (rho * np.sqrt(far)) * (-k + (LOOP**2 + rho**2 + h**2) / near * e)
    return along - 1j * across * y / rho


def loop_kspace(n):
    """|k-space| of the ball seen by one loop, over the centre, n^3 points; and the mean of |k-space|^2 on the grid of the image."""
    x = (np.arange(n) - n // 2) / n * FOV
    r = np.sqrt(sum(a**2 for a in np.meshgrid(x, x, x, indexing="ij", sparse=True)))
    w = np.clip((RADIUS - r) / (FOV / n) + .5, 0, 1)                    # share of the voxel inside the ball
    i = np.nonzero(w)
    v = loop_field(x[i[0]], x[i[1]], x[i[2]]) * w[i]
    o = np.zeros((n, n, n), np.complex64)
    o[i] = v
    f = np.abs(fftn(o, workers=-1, overwrite_x=True))
    return f / f[0, 0, 0], float(np.sum(np.abs(v) ** 2) / np.abs(v.sum()) ** 2 * (n / LINES) ** 3)


def loop_lines(f):
    """For each readout direction (x: along the axis of the loop): distances of all lines and the largest echo of each."""
    n = len(f)
    k = np.abs(np.fft.fftfreq(n) * n)
    g = np.nonzero(k <= LINES // 2)[0]
    rad = np.hypot(*np.meshgrid(k[g], k[g], indexing="ij"))
    f = f[np.ix_(g, g, g)]
    return rad, [f.max(axis=a) for a in range(3)]


def loop_echo(rad, peaks, n):
    """Largest echo of all lines at the distance n or more, worst readout direction."""
    return max(float(p[rad >= n - 1e-9].max()) for p in peaks)


def lines_inside(n):
    """Lines nearer to the centre than n."""
    i = np.arange(-LINES // 2, LINES // 2)
    return int(np.count_nonzero(np.hypot(*np.meshgrid(i, i)) < n))


def two_gain_loss(step, radius, adc):
    """SNR left in the image if the lines nearer than `radius` are read with the low gain and the others `step` dB higher."""
    low = adc["fs_dbm"] - HEAD - S_CLIN
    v = [1 / snr_kept(g, N_CLIN, adc, R_CLIN, B_CLIN) ** 2 for g in (low, low + step)]
    share = lines_inside(radius) / LINES**2
    return 1 / math.sqrt(share * v[0] + (1 - share) * v[1])


# ---------------------------------------------------------------- overload in the image
def clipped(r):
    """Amplitude of the fundamental of a sine cut at +-1, over 1, when its own amplitude is r."""
    r = np.asarray(r, float)
    q = np.minimum(1, 1 / np.maximum(r, 1e-12))
    return np.where(r <= 1, r, 2 / PI * r * (np.arcsin(q) + q * np.sqrt(1 - q**2)))


def head_image(n=256, over=4):
    m = n * over
    y, x = np.mgrid[0:m, 0:m] / m * 2 - 1
    im = np.zeros((m, m))
    for cx, cy, a, b, v in ((0, 0, .72, .88, 1.0), (0, 0, .66, .82, -.35), (-.24, .05, .1, .3, .3), (.24, .05, .1, .3, .3),
                            (0, -.45, .2, .12, -.25), (.1, .5, .05, .05, -.3), (-.25, .52, .03, .03, -.3)):
        im[((x - cx) / a) ** 2 + ((y - cy) / b) ** 2 < 1] += v
    k = np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(im)))
    c = m // 2
    return k[c - n // 2:c + n // 2, c - n // 2:c + n // 2] / m**2 * n


def to_image(k):
    return np.abs(np.fft.fftshift(np.fft.ifft2(np.fft.ifftshift(k)))) * k.shape[0]


def overload_images():
    k = head_image()
    top = np.abs(k).max()
    ph = np.exp(1j * np.angle(k))
    out = {"good": to_image(k)}
    for name, dbs in (("over6", 6), ("over1", 1)):
        fs = top / 10 ** (dbs / 20)
        out[name] = to_image(clipped(np.abs(k) / fs) * fs * ph)
    i = np.arange(-128, 128)
    inner = np.abs(i)[:, None] < NEAR
    bad = np.where(inner, 10 ** (0.5 / 20) * np.exp(1j * math.radians(5)), 1.0)
    out["step"] = to_image(k * bad)
    return out


def save_png(name, im, top):
    from PIL import Image
    path = os.path.join(ROOT, "diagrams", "data", name)
    new = np.clip(im / top * 255, 0, 255).astype(np.uint8)
    if os.path.exists(path) and np.array_equal(np.asarray(Image.open(path)), new):
        return
    Image.fromarray(new).save(path)


# ---------------------------------------------------------------- phase and clocks
def ghost_energy(sigma, n=256, trials=200, seed=3):
    """Share of the image energy moved out of its place by an independent phase error per line, and the mean amplitude left."""
    rng = np.random.default_rng(seed)
    p = np.exp(1j * rng.normal(0, sigma, (trials, n)))
    main = abs(p.mean(1)) ** 2
    return float(1 - main.mean()), float(np.sqrt(main).mean())


# ---------------------------------------------------------------- program
def main():
    hand = {}

    def keep(name, value, unit, note, tag="computed"):
        hand[name] = dict(value=value, unit=unit, note=note, tag=tag, source="companion/ch36/receiver.py", retrieved="2026-12-24")

    s_bench, n_bench = bench_signal(), thermal(B_BENCH, NF_BENCH)
    out = [f"{'':28s}{'3 T':>12s}{'50 mT':>12s}"]
    ratio = [10 ** ((a - b) / 20) for a, b in ((S_CLIN, N_CLIN), (s_bench, n_bench))]
    out += [f"{'largest signal, dBm':28s}{S_CLIN:12.1f}{s_bench:12.1f}", f"{'noise in the band, dBm':28s}{N_CLIN:12.1f}{n_bench:12.1f}",
            f"{'range, dB':28s}{S_CLIN - N_CLIN:12.1f}{s_bench - n_bench:12.1f}", f"{'voltage ratio':28s}{ratio[0]:12.0f}{ratio[1]:12.0f}"]
    for v in (.25e-3, .5e-3, 2e-3):
        out.append(f"bench, {v * 1e3:.2f} litre: {bench_signal(v):.1f} dBm, range {bench_signal(v) - n_bench:.1f} dB")
    step = 2 / 2**14
    g = PRE_GAIN
    for name, p in (("coil", 0), ("after preamplifier", g), ("after cable", g - CABLE)):
        out.append(f"{name:20s} peak {volts(S_CLIN + p) * math.sqrt(2) * 1e3:9.2f} mV   noise {volts(N_CLIN + p) * 1e6:7.3f} uV")
    p = g - CABLE
    out.append(f"step of 14 bits at 2 Vpp {step * 1e6:.1f} uV: peak {volts(S_CLIN + p) * math.sqrt(2) / step:.0f} steps, "
               f"noise in 200 kHz {volts(N_CLIN + p) / step:.4f} steps, in 50 MHz {volts(N_CLIN + p + db(50e6 / B_CLIN)) / step:.3f} steps")
    nball = 4 / 3 * PI * (RADIUS / FOV) ** 3 * LINES**3
    out.append(f"voxels in the ball {nball:.3g} of {LINES**3}; SNR of a voxel, noise per component: "
               f"{ratio[0] * math.sqrt(2) * math.sqrt(LINES**3) / nball:.0f}")
    write_output(__file__, "a_levels", out)

    # quantization
    out = [f"{'noise/step':>10s}" + "".join(f"  x={x:.1f}" for x in (0, .1, .2, .3, .4))]
    for s in (0, .1, .2, .3, .5):
        out.append(f"{s:10.1f}" + "".join(f"{mean_reading(x, s):7.3f}" for x in (0, .1, .2, .3, .4)))
    rng = np.random.default_rng(1)
    r = np.round(.3 + .5 * rng.normal(size=1_000_000))
    out.append(f"simulated, x = 0.3, noise 0.5: mean {r.mean():.4f}, variance {r.var():.4f} (0.25 + 1/12 = {.25 + 1 / 12:.4f})")
    out.append(f"noise 1.25 steps: rounding adds {100 * (math.sqrt(1 + 1 / 12 / 1.25**2) - 1):.1f} %; SNR 14 bits ideal {snr_ideal(14):.1f}, 16 {snr_ideal(16):.1f} dB")
    out.append(f"SNR of the chip from its 1.25 steps: {20 * math.log10(2**13 / math.sqrt(2) / 1.25):.1f} dB")
    write_output(__file__, "b_step", out)
    x = np.linspace(-1.2, 1.2, 482)
    write_csv("ch36-dither.csv", ("x", "s0", "s2", "s5"), [(v, mean_reading(v, 0), *(mean_reading(v, s, 40) for s in (.2, .5))) for v in x])

    # effective bits
    out = [f"{'':26s}{'bits':>5s}{'SNR':>7s}{'ENOB':>7s}{'3T band':>9s}{'bench band':>11s}"]
    for name, a in (("ideal 14", dict(bits=14, snr=snr_ideal(14))), ("LTC2145-14, sheet", LTC2145), ("board, measured", BOARD),
                    ("ideal 16", dict(bits=16, snr=snr_ideal(16))), ("AD9656, sheet", AD9656), ("LTC2185, sheet", dict(bits=16, snr=76.8))):
        out.append(f"{name:26s}{a['bits']:5d}{a['snr']:7.1f}{enob(a['snr']):7.2f}{a['snr'] + process_gain(R_CLIN, B_CLIN):9.1f}"
                   f"{a['snr'] + process_gain(R_BENCH, B_BENCH):11.1f}")
    out.append(f"process gain: 100 MS/s to 200 kHz {process_gain(R_CLIN, B_CLIN):.2f} dB, 125 MS/s to 20 kHz {process_gain(R_BENCH, B_BENCH):.2f} dB, "
               f"125 MS/s to 200 kHz {process_gain(125e6, B_CLIN):.2f} dB")
    out.append(f"noise figure of the converters: chip {LTC2145['fs_dbm'] - 73.1 - db(50e6) - thermal(1):.1f} dB (100 MS/s), "
               f"board {10 - 63 - db(62.5e6) - thermal(1):.1f} dB (125 MS/s)")
    write_output(__file__, "c_bits", out)

    # gain
    out = [f"margin for 5 % loss: {margin():.2f} dB; for 1 %: {margin(.01):.2f}; for 10 %: {margin(.1):.2f}"]
    cases = (("bench, board", s_bench, n_bench, BOARD, R_BENCH, B_BENCH), ("3 T ball, chip 14", S_CLIN, N_CLIN, LTC2145, R_CLIN, B_CLIN),
             ("3 T ball, 16 bits", S_CLIN, N_CLIN, AD9656, R_CLIN, B_CLIN), ("3 T human, board", N_CLIN + HUMAN, N_CLIN, BOARD, R_CLIN, B_CLIN),
             ("3 T human, chip 14", N_CLIN + HUMAN, N_CLIN, LTC2145, R_CLIN, B_CLIN), ("3 T human, 16 bits", N_CLIN + HUMAN, N_CLIN, AD9656, R_CLIN, B_CLIN))
    for name, s, n, a, fs, b in cases:
        lo, hi = gain_window(s, n, a, fs, b)
        out.append(f"{name:20s} gain {lo:6.1f} to {hi:6.1f} dB, width {hi - lo:6.1f}; SNR left at the highest gain {snr_kept(hi, n, a, fs, b):.3f}; "
                   f"needed effective bits {enob(a['snr'] - (hi - lo)):.1f}")
    out.append("bench, board, in steps of 122 uV:   gain   echo amplitude   coil noise in the band   converter noise in the band   SNR left")
    for g in (40, 60, 80):
        out.append(f"{g:40d}{volts(s_bench + g) * math.sqrt(2) / step:17.0f}{volts(n_bench + g) / step:25.3f}"
                   f"{volts(10 - 63 - process_gain(R_BENCH, B_BENCH)) / step:30.3f}{snr_kept(g, n_bench, BOARD, R_BENCH, B_BENCH):11.3f}")
    extra = 1 - math.sqrt(lin(PRE_NF - CHAIN_NF))
    out.append(f"cable and amplifiers of chapter 34 alone: {100 * extra:.2f} %; margin then {margin_with_chain():.2f} dB instead of {margin():.2f}")
    for name, a in (("board", BOARD), ("chip", LTC2145)):
        out.append(f"{name}: nominal bits fewer, all other noise the same: " + ", ".join(f"{n}: {a['snr'] - fewer_nominal_bits(a, n):.2f} dB" for n in (1, 2, 3)))
    lo, hi = gain_window(s_bench, n_bench, BOARD, R_BENCH, B_BENCH)
    out.append("bench, board: " + ", ".join(f"{g:.0f} dB: {snr_kept(g, n_bench, BOARD, R_BENCH, B_BENCH):.3f}" for g in (30, 40, 48, 54, 60, 66)))
    hi = LTC2145["fs_dbm"] - HEAD - S_CLIN
    n0 = LTC2145["fs_dbm"] - LTC2145["snr"] - process_gain(R_CLIN, B_CLIN)
    out.append(f"3 T ball, chip: converter noise {n0:.1f} dBm in the band, coil noise {N_CLIN + hi:.1f} dBm at the highest gain")
    for d in (1, 2, 3):
        out.append(f"  {d} effective bit(s) fewer: human chip {snr_kept(N_CLIN * 0 + LTC2145['fs_dbm'] - HEAD - N_CLIN - HUMAN, N_CLIN, dict(LTC2145, snr=73.1 - 6.02 * d), R_CLIN, B_CLIN):.3f}, "
                   f"ball {snr_kept(hi, N_CLIN, dict(LTC2145, snr=73.1 - 6.02 * d), R_CLIN, B_CLIN):.3f}, "
                   f"bench at 60 dB {snr_kept(60, n_bench, dict(BOARD, snr=63 - 6.02 * d), R_BENCH, B_BENCH):.3f}")
    write_output(__file__, "d_gain", out)
    rows = []
    for g in np.linspace(0, 80, 161):
        rows.append((g, 100 * snr_kept(g, n_bench, BOARD, R_BENCH, B_BENCH), 100 * snr_kept(g, N_CLIN, LTC2145, R_CLIN, B_CLIN)))
    write_csv("ch36-gain.csv", ("gain", "bench", "clinic"), rows)

    # gain steps
    f_loop, power_loop = loop_kspace(384)
    rad, peaks = loop_lines(f_loop)
    del f_loop
    top = N_CLIN - S_CLIN
    out = [f"{'distance or more':>17s}{'one loop, dB':>14s}{'uniform, dB':>13s}   (0 = echo at the centre of k-space)"]
    for n in (0, 1, 2, 3, 4, 8, 12, 16, 32, 64, 126):
        out.append(f"{n:17d}{20 * math.log10(loop_echo(rad, peaks, n)):14.1f}{20 * math.log10(uniform_echo(n)):13.1f}")
    for name, q in zip(("along the axis", "across, 1", "across, 2"), peaks):
        out.append(f"readout {name:15s}: " + ", ".join(f"{n}: {20 * math.log10(q[rad >= n].max()):.1f}" for n in (1, 2, 4, 8, 12, 16, 32)))
    peak = volts(S_CLIN + PRE_GAIN - CABLE) * math.sqrt(2) / step
    edge = (rad >= 124) & (rad < 128)
    out.append("edge of k-space, distance 124 to 128, in steps (echo of the centre "
               f"{peak:.0f}): largest {max(q[edge].max() for q in peaks) * peak:.2f}, median {', '.join(f'{np.median(q[edge]) * peak:.2f}' for q in peaks)}; "
               f"lines below one step {', '.join(f'{100 * np.mean(q[edge] * peak < 1):.0f}' for q in peaks)} %; coil noise {peak * 10 ** (top / 20) / math.sqrt(2):.3f}")
    for n in (8, 10, 12):
        out.append(f"nearer than {n}: {lines_inside(n)} of {LINES**2} lines = {100 * lines_inside(n) / LINES**2:.2f} %; largest echo outside "
                   f"{20 * math.log10(loop_echo(rad, peaks, n)):.1f} dB; " + ", ".join(f"{b} bits + {t} dB: {two_gain_loss(t, n, a_):.3f}"
                   for b, a_, t in ((14, LTC2145, 20), (14, LTC2145, 22), (16, AD9656, 12), (16, AD9656, 14))))
    for name, a in (("14 bits", LTC2145), ("16 bits", AD9656)):
        out.append(f"{name}: " + ", ".join(f"step {s} dB: {two_gain_loss(s, NEAR, a):.3f}" for s in (0, 6, 12, 14, 20, 22, 26)))
        low = a["fs_dbm"] - HEAD - S_CLIN
        out.append(f"   low gain {low:.1f} dB; single gain leaves {snr_kept(low, N_CLIN, a, R_CLIN, B_CLIN):.3f}")
    out.append("overload of a sine: " + ", ".join(f"{d} dB: {float(clipped(10 ** (d / 20)) / 10 ** (d / 20)):.3f}" for d in (1, 3, 6, 12)))
    ims = overload_images()
    ref = ims["good"]
    c = slice(112, 144)
    for name, im in ims.items():
        out.append(f"image {name:6s}: centre {im[c, c].mean() / ref[c, c].mean():.3f}, rim (row 128, col 38) {im[126:131, 38].mean() / ref[126:131, 38].mean():.3f}, "
                   f"outside {im[:20, :20].mean() / ref[c, c].mean():.3f}")
        save_png(f"ch36-im-{name}.png", im, 1.15 * ref.max())
        if name != "good":
            save_png(f"ch36-err-{name}.png", np.abs(im - ref), .115 * ref.max())
            out.append(f"   largest error {np.abs(im - ref).max() / ref.max():.3f} of the brightest pixel")
    write_output(__file__, "e_steps", out)
    ks = np.concatenate([np.arange(0, 20, .25), np.arange(20, 127, 1)])
    lo_db = [N_CLIN - S_CLIN, LTC2145["snr"] + process_gain(R_CLIN, B_CLIN) - HEAD]
    write_csv("ch36-kspace.csv", ("n", "loop", "uniform"), [(n, 20 * math.log10(loop_echo(rad, peaks, n)), 20 * math.log10(uniform_echo(n))) for n in ks])
    out = [f"coil noise {lo_db[0]:.1f} dB, converter noise with the low gain {-lo_db[1]:.1f} dB, with {STEP14:.0f} dB more {-lo_db[1] - STEP14:.1f} dB (0 = echo at the centre)"]
    write_output(__file__, "e_floors", out)

    # zones
    out = []
    for f, fs in ((F_CLIN, 100e6), (F_CLIN, 125e6), (F_CLIN, 122.88e6), (F_CLIN, 50e6), (F_CLIN, 85e6), (F_BENCH, 125e6)):
        a = alias(f, fs)
        nb = neighbours(f, fs)
        if nb[0] is None:
            out.append(f"{f / 1e6:8.3f} MHz at {fs / 1e6:6.2f} MS/s: seen in its own place, zone 1; the next frequency on the same place is {nb[1] / 1e6:.3f} MHz")
            continue
        q = [resonator(x, f, 10, 2) for x in nb]
        out.append(f"{f / 1e6:8.3f} MHz at {fs / 1e6:6.2f} MS/s: seen at {a[0] / 1e6:7.3f}, zone {a[1]}{' reversed' if a[2] else ''}; "
                   f"same place: {nb[0] / 1e6:.3f}, {nb[1] / 1e6:.3f} MHz; two resonators of Q 10: {q[0]:.1f}, {q[1]:.1f} dB")
    for a, n in ((LTC2145, "LTC2145"), (AD9656, "AD9656")):
        z = a["bandwidth"] / 50e6
        out.append(f"{n}: {z:.0f} zones of 50 MHz pass its input: noise {db(z):.1f} dB higher without a filter, SNR {1 / math.sqrt(z):.2f}")
    out.append(f"centre field 0.8 % off: {F_CLIN * .008 / 1e6:.2f} MHz, two resonators {resonator(F_CLIN * 1.008, F_CLIN, 10, 2):.2f} dB weaker")
    out.append(f"phase over the band of two resonators of Q 10: {2 * math.degrees(math.atan(10 * 2 * .1 / 127.7)):.1f} degree at the edge")
    write_output(__file__, "f_zones", out)

    # clock
    out = [f"{'jitter, ps':>10s}{'2.13 MHz, dB':>14s}{'127.7 MHz, dB':>15s}"]
    for j in (.1, .3, 1, 10, 100):
        out.append(f"{j:10.1f}{jitter_snr(F_BENCH, j * 1e-12):14.1f}{jitter_snr(F_CLIN, j * 1e-12):15.1f}")
    out.append(f"jitter for 80 dB at 127.7 MHz: {1e-4 / (2 * PI * F_CLIN) * 1e15:.0f} fs; at 2.13 MHz {1e-4 / (2 * PI * F_BENCH) * 1e12:.1f} ps")
    out.append(f"AD9656: 80.1 dB and 135 fs give {-db(lin(-80.1) + lin(-jitter_snr(F_CLIN, .135e-12))):.1f} dB; the sheet prints 75")
    for j in (.3, 1.0):
        near = -jitter_snr(F_CLIN, j * 1e-12) - process_gain(R_CLIN, B_CLIN)
        out.append(f"jitter {j} ps in the band: {near:.1f} dB below the present signal; averaged over k-space {near + db(power_loop):.1f} dB (one loop), {near + db(1 / nball):.1f} (uniform) from the "
                   f"centre echo; coil noise {N_CLIN - S_CLIN:.1f}")
    for name, f in (("bench", F_BENCH), ("3 T", F_CLIN)):
        t_s = 1 / (R_BENCH if name == "bench" else R_CLIN)
        out.append(f"{name}: 1 ppm between two clocks {f * 1e-6:.2f} Hz = {360 * f * 1e-6 * .01:.0f} degree in 10 ms; one sample {t_s * 1e9:.0f} ns {360 * f * t_s:.1f} degree, "
                   f"without whole turns {360 * f * t_s % 360:.1f}; 1 ns {360 * f * 1e-9:.2f} degree")
    for s in (.06, .18, .5):
        e = ghost_energy(s)
        out.append(f"phase error {s} rad per line: energy out of place {100 * e[0]:.1f} %, amplitude left {e[1]:.3f}")
    out.append(f"bench drift: 0.1 K = {F_BENCH * 1.2e-3 * .1:.0f} Hz = {F_BENCH * 1.2e-3 * .1 / (B_BENCH / 64):.2f} pixels")
    write_output(__file__, "g_clock", out)

    # down-converter
    out = []
    for name, f, fs, r1, b in (("bench", F_BENCH, R_BENCH, R1_BENCH, B_BENCH), ("3 T", F_CLIN, R_CLIN, R1_CLIN, B_CLIN)):
        a = alias(f, fs)[0]
        mid = fs / r1
        d = delay_seconds(fs, r1)
        out.append(f"{name}: oscillator {a:.0f} Hz, word {tuning_word(a, fs)}, step {fs / 2**32:.4f} Hz; {fs / 1e6:.0f} MS/s /{r1} = {mid / 1e3:.0f} kS/s /5 = {mid / 5e3:.0f} kS/s")
        out.append(f"   registers {word_length(14, r1)} bits (14 in), {word_length(16, r1)} (16 in); droop at the image edge {db(cic_response(b / 2 / mid, r=r1)) * 2:.2f} dB "
                   f"= {cic_response(b / 2 / mid, r=r1):.4f}, at the output edge {cic_response(.1, r=r1):.4f}; nearest folded band {2 * db(cic_response(.95, r=r1)):.0f} dB, "
                   f"3 stages {2 * db(cic_response(.95, n=3, r=r1)):.0f} dB")
        out.append(f"   delay {d[0] * 1e6:.2f} + {d[1] * 1e6:.2f} = {sum(d) * 1e6:.2f} us = {sum(d) * mid / 5:.2f} output samples")
    h = fir_taps(R1_BENCH)
    f = np.linspace(0, .5, 2001)
    resp = np.abs(np.exp(-2j * PI * np.outer(f, np.arange(TAPS))) @ h)
    total = resp * cic_response(f)
    out.append(f"corrected: ripple up to 0.05 {np.ptp(total[f <= .05]) * 100:.2f} %; largest beyond 0.15 {20 * math.log10(total[f >= .15].max()):.0f} dB; at 0.1 {total[f.searchsorted(.1)]:.2f}")
    write_csv("ch36-filter.csv", ("f", "cic", "all"), [(a, max(-120, 20 * math.log10(max(b, 1e-9))), max(-120, 20 * math.log10(max(c_, 1e-9)))) for a, b, c_ in
              zip(np.linspace(0, 2.5, 1001), cic_response(np.linspace(0, 2.5, 1001)),
                  cic_response(np.linspace(0, 2.5, 1001)) * np.abs(np.exp(-2j * PI * np.outer(np.linspace(0, 2.5, 1001), np.arange(TAPS))) @ h))])
    write_csv("ch36-droop.csv", ("f", "cic", "all"), [(100 * a / .1, 100 * b, 100 * c_) for a, b, c_ in zip(f[f <= .1], cic_response(f[f <= .1]), total[f <= .1])])
    clock, z, delay = simulate()
    truth = profile_signal(clock - delay)
    use = np.abs(clock - delay) <= 1.6e-3
    e = z[use] - truth[use]
    clean = simulate(noise_on=False, noise_steps=0)
    e0 = (clean[1] - truth)[use]
    out.append(f"simulated echo: error {np.abs(e).max():.1e} at most, rms {np.sqrt(np.mean(abs(e) ** 2)):.1e} of the peak with noise 1.25 steps; without noise {np.abs(e0).max():.1e}")
    expect = 1.25 * math.sqrt(2) * math.sqrt(2) / 5000 * math.sqrt(1 / (R1_BENCH * R2))
    out.append(f"   rms of white noise through a filter as wide as the output band {expect:.1e}; output samples {len(z)}, clocks {len(z) * R1_BENCH * R2}")
    raw = profile_signal(clock)
    out.append(f"   if the delay is forgotten: error {np.abs(z[use] - raw[use]).max():.2f} of the peak")
    write_output(__file__, "h_ddc", out)
    write_csv("ch36-echo.csv", ("t", "coil"), [(1e3 * a, abs(b)) for a, b in zip(np.linspace(-.6e-3, .8e-3, 561), profile_signal(np.linspace(-.6e-3, .8e-3, 561)))])
    write_csv("ch36-echo-out.csv", ("t", "out"), [(1e3 * a, abs(b)) for a, b in zip(clock, z) if -.6e-3 <= a <= .8e-3])

    # delay in the image
    out = []
    for late in (delay, delay + 25e-6):
        out.append(f"profile, {late * 1e6:.1f} us allowed for: " + image_of(late))
    out.append(f"EPI at 3 T: a forgotten {sum(delay_seconds(R_CLIN, R1_CLIN)) * 1e6:.1f} us moves odd and even lines apart by {2 * sum(delay_seconds(R_CLIN, R1_CLIN)) * R_CLIN / R1_CLIN / R2:.1f} output samples")
    write_output(__file__, "i_delay", out)

    # spurious lines
    out = [f"phase cut to P bits: worst line {-(20 * math.log10(2**p * 2 / PI)):.1f} dB (P = {p})" for p in (10, 12, 14, 16)]
    out += [f"   counted by a spectrum, P = 10: {worst_line(10):.1f} dB"]
    fsw = 304.9e3
    k = round(F_BENCH / fsw)
    out.append(f"supply at 304.9 kHz: harmonic {k} at {k * fsw / 1e3:.1f} kHz, {k * fsw - F_BENCH:.0f} Hz from the reference; pixel {B_BENCH / 64:.0f} Hz: column {(k * fsw - F_BENCH) / (B_BENCH / 64):.1f}")
    write_output(__file__, "k_lines", out)

    # data rate
    out = []
    for name, ch, b in (("3 T, 32", 32, B_CLIN), ("3 T, 64", 64, B_CLIN), ("3 T, 128, 1 MHz", 128, 1e6), ("bench, 1", 1, B_BENCH)):
        out.append(f"{name:18s} out {2 * b / 1e3:.0f} kS/s: {ch * 2 * b * 8 / 1e6:.2f} MB/s = {ch * 2 * b * 64 / 1e9:.3f} Gbit/s")
    out.append(f"raw at 100 MS/s, 16 bits: {100e6 * 16 / 1e9:.1f} Gbit/s per channel, 32: {3.2 * 16:.1f}; factor {100e6 * 16 / (400e3 * 64):.1f}")
    out.append(f"range that the output number must hold, 3 T ball: {S_CLIN - N_CLIN + margin() + HEAD:.0f} dB = {(S_CLIN - N_CLIN + margin() + HEAD) / 6.02:.1f} bits")
    write_output(__file__, "l_rate", out)

    # answer and one step wrong
    a = LTC2145
    hu = a["fs_dbm"] - HEAD - (N_CLIN + HUMAN)
    out = [f"3 T: low gain {a['fs_dbm'] - HEAD - S_CLIN:.1f} dB, human {hu:.1f} dB (total); after preamplifier and cable {a['fs_dbm'] - HEAD - S_CLIN - 25:.1f} and {hu - 25:.1f}"]
    for name, adc in (("14 bits", LTC2145), ("16 bits", AD9656)):
        hu = adc["fs_dbm"] - HEAD - (N_CLIN + HUMAN)
        out.append(f"{name} human: right {snr_kept(hu, N_CLIN, adc, R_CLIN, B_CLIN):.3f}; gain 6 dB low {snr_kept(hu - 6, N_CLIN, adc, R_CLIN, B_CLIN):.3f}; 12 dB low {snr_kept(hu - 12, N_CLIN, adc, R_CLIN, B_CLIN):.3f}; "
                   f"without filter {1 / math.sqrt(adc['bandwidth'] / 50e6):.2f}")
    out.append(f"bench at 60 dB: largest {s_bench + 60:.1f} dBm = {s_bench + 60 - 10:.1f} dB of full scale; +6 dB {s_bench + 56:.1f}; SNR {snr_kept(60, n_bench, BOARD, R_BENCH, B_BENCH):.3f}, "
               f"54 dB {snr_kept(54, n_bench, BOARD, R_BENCH, B_BENCH):.3f}, 48 dB {snr_kept(48, n_bench, BOARD, R_BENCH, B_BENCH):.3f}")
    for name, d, fs, b in (("bench", s_bench - n_bench, R_BENCH, B_BENCH), ("human 2-D", 73, R_CLIN, B_CLIN), ("human", HUMAN, R_CLIN, B_CLIN),
                           ("+10 dB", range_from_paper(87.6) + 10, R_CLIN, B_CLIN), ("ball", S_CLIN - N_CLIN, R_CLIN, B_CLIN), ("heart", range_from_paper(72.4), R_CLIN, B_CLIN)):
        out.append(f"window {name:10s} D {d:6.1f}" + "".join(f"{q + process_gain(fs, b) - d - HEAD - margin():8.1f}" for q in (63.0, 73.1, 80.1, 75.0))
                   + "   with cable and amplifiers" + "".join(f"{q + process_gain(fs, b) - d - HEAD - margin_with_chain():8.1f}" for q in (63.0, 73.1, 80.1, 75.0)))
    out.append("Gabr 2009, 2 S0 / sigma -> D: " + ", ".join(f"{n} {v} -> {range_from_paper(v):.1f}" for n, v in (("head array", 87.6), ("birdcage", 83.0), ("2-D", 82), ("spine", 74.5), ("heart", 72.4))))
    out.append(f"largest D with one gain, 14 bits: {73.1 + process_gain(R_CLIN, B_CLIN) - HEAD - margin():.1f}; 16 bits {80.1 + process_gain(R_CLIN, B_CLIN) - HEAD - margin():.1f} or {75 + process_gain(R_CLIN, B_CLIN) - HEAD - margin():.1f}")
    v = volts(s_bench) * math.sqrt(2)
    out.append(f"one echo on the bench: coil {v * 1e3:.3f} mV, after preamplifier and cable {v * 10**1.25 * 1e3:.2f} mV, at the converter {v * 1e3:.3f} V, {v * 1e3 / step:.0f} steps, complex number of size {v * 1e3 / step:.0f}")
    out.append(f"bench noise at the converter in 62.5 MHz, wide open: {volts(n_bench + 60 + process_gain(R_BENCH, B_BENCH)) / step:.0f} steps; in 1 MHz {volts(n_bench + 60 + db(50)) / step:.1f} steps")
    write_output(__file__, "j_answer", out)

    for m, vals in dict(bench=(s_bench, n_bench, R_BENCH, B_BENCH, R1_BENCH, 14, 60.0), clinical=(S_CLIN, N_CLIN, R_CLIN, B_CLIN, R1_CLIN, 16, AD9656["fs_dbm"] - HEAD - S_CLIN)).items():
        s, n, fs, b, r1, bits, gain = vals
        d = sum(delay_seconds(fs, r1))
        adc = BOARD if m == "bench" else AD9656
        seen = alias(F_BENCH if m == "bench" else F_CLIN, fs)
        ball_ = m == "clinical"
        keep(f"{m}_converter_bits", bits, "bit", "nominal; " + ("chosen on paper" if ball_ else "the board that exists, Red Pitaya with LTC2145-14"), "assumed" if ball_ else "document")
        keep(f"{m}_converter_full_scale", adc["fs_dbm"], "dBm", "largest sine at the converter, on 50 ohm")
        keep(f"{m}_converter_snr", adc["snr"], "dB", "full scale over the converter noise from 0 to half the sampling rate; " + ("data sheet at 9.7 MHz; near 128 MHz it prints 75.0" if ball_ else "measured on such a board"), "document")
        keep(f"{m}_seen_frequency", round(seen[0]), "Hz", f"where the samples show the Larmor frequency: Nyquist zone {seen[1]}, not reversed")
        keep(f"{m}_register_bits", word_length(bits, r1), "bit", "CIC registers, four stages, rounded up")
        keep(f"{m}_fir_taps", TAPS, "", "second filter, symmetric", "assumed")
        keep(f"{m}_filter_fill_time", round(2 * d, 9), "s", "length of both filters together, twice the delay: earlier outputs after a start are not valid")
        keep(f"{m}_sampling_rate", fs, "1/s", "real samples per second of the converter", "assumed")
        keep(f"{m}_image_bandwidth", b, "Hz", "whole readout bandwidth", "assumed")
        keep(f"{m}_decimation_cic", r1, "", "four stages, differential delay 1", "assumed")
        keep(f"{m}_decimation_fir", R2, "", "61 taps, corrects the droop of the CIC filter", "assumed")
        keep(f"{m}_output_rate", fs / r1 / R2, "1/s", "complex samples per second and channel, twice the image bandwidth")
        keep(f"{m}_filter_delay", round(d, 9), "s", "CIC and FIR together; the same for all frequencies")
        keep("clinical_gain_ball_centre" if ball_ else "bench_gain_total", round(gain, 1), "dB", "from the preamplifier input to the converter, includes +25 dB of preamplifier and cable; "
             + (f"ONLY for the ball of 9 cm and its lines nearer than {NEAR}; the others have {STEP16:.0f} dB more; human scans: clinical_gain_human" if ball_ else "largest signal"))
        keep(f"{m}_largest_signal", round(s, 1), "dBm", "1 litre of water, 90 degrees" if m == "bench" else "chapter 34, one of 32 loops, ball of 9 cm, 90 degrees")
        keep(f"{m}_noise", round(n, 1), "dBm", "with preamplifier, referred to its input, in the image bandwidth")
        keep(f"{m}_data_rate_per_channel", fs / r1 / R2 * 8, "byte/s", "during the readout; complex number of 2 x 32 bits")
    keep("human_range_3t", HUMAN, "dB", "design value, ratio of powers in the image band, one channel; largest measured 87.6 dB as 2 S0/sigma of one channel = 78.6 dB here (Gabr 2009)", "assumed")
    human = AD9656["fs_dbm"] - HEAD - N_CLIN - HUMAN
    keep("clinical_gain_human", round(human, 1), "dB", "highest total gain for D = 80 dB, 16 bits; includes +25 dB of preamplifier and cable")
    keep("clinical_variable_gain_min", round(AD9656["fs_dbm"] - HEAD - S_CLIN - PRE_GAIN + CABLE, 1), "dB", "variable stage alone, ball; preamplifier and cable (+25 dB) not included")
    keep("clinical_variable_gain_max", round(human - PRE_GAIN + CABLE, 1), "dB", "variable stage alone, human; preamplifier and cable (+25 dB) not included")
    keep("clinical_channels", CHANNELS, "channels", "head array of chapter 34, one converter each")
    keep("clinical_gain_step", STEP16, "dB", "second gain for 3-D scans of large signal; must be calibrated in gain and phase", "assumed")
    keep("clinical_low_gain_radius", NEAR, "lines", "phase-encoding lines nearer than this to the centre get the low gain", "assumed")
    keep("receiver_snr_loss_limit", LOSS, "", "the group's own criterion for the loss through the noise of the converter", "assumed")
    publish("ch36", hand)


def image_of(late):
    """Profile of the simulated echo if `late` seconds are taken off the clock: where the edges fall and what the phase does."""
    clock, z, _ = simulate()
    dt = clock[1] - clock[0]
    t = clock - late
    x = np.linspace(-.064, .064, 257)
    keep = np.abs(t) <= 1.6e-3
    rho = np.exp(2j * PI * GBAR * G_BENCH * np.outer(x, t[keep])) @ z[keep] * dt
    i, j = np.argmin(abs(x + .03)), np.argmin(abs(x - .03))
    return (f"|value| at -30, 0, +30 mm: {abs(rho[i]) / abs(rho[i]):.2f} {abs(rho[128]) / abs(rho[i]):.2f} {abs(rho[j]) / abs(rho[i]):.2f}; "
            f"phase between them {math.degrees(np.angle(rho[j] / rho[i])):.0f} degree")


def worst_line(p, bits=16):
    """Largest unwanted line (dB) of an oscillator whose phase is cut from `bits` to p bits; worst word."""
    n = 2**bits
    word = 2 ** (bits - p - 1) * 7                       # only one lost bit is ever set
    ph = (np.arange(n) * word) % n
    s = np.abs(np.fft.fft(np.exp(2j * PI * (ph >> (bits - p)) / 2**p))) / n
    s.sort()
    return 20 * math.log10(s[-2] / s[-1])


if __name__ == "__main__":
    if len(sys.argv) > 1:
        p = argparse.ArgumentParser()
        for name, d in (("largest", S_CLIN), ("band", B_CLIN), ("snr", 73.1), ("rate", R_CLIN), ("full-scale", 10.0), ("nf", .5)):
            p.add_argument("--" + name, type=float, default=d)
        q = p.parse_args()
        lo, hi = gain_window(q.largest, thermal(q.band, q.nf), dict(fs_dbm=q.full_scale, snr=q.snr), q.rate, q.band)
        print(f"gain from {lo:.1f} dB (5 % loss) to {hi:.1f} dB (3 dB below full scale): " + ("one gain is enough" if hi >= lo else f"{lo - hi:.1f} dB missing"))
    else:
        main()
