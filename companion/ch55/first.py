"""Chapter 55: the first signal of the bench machine. Every number, table and plot of the chapter.

    python companion/ch55/first.py                                  # everything, a few seconds
    python companion/ch55/first.py --span 40 --volume 0.010         # search for your own case:
                                                                    # half span (kHz), water (litre)

Nothing here talks to hardware. All "measurements" are simulated.
"""
from __future__ import annotations

import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import argparse
import heapq
import math
import sys

import numpy as np
from scipy.special import ellipe, ellipk

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import publish, read, write_csv, write_output  # noqa: E402
from ch36.receiver import cic_response, fir_taps              # noqa: E402  the bench filters of chapter 36

PI = math.pi
F_NOM = read("ch11", "larmor_frequency_bench")               # Hz, 50 mT exactly
GBAR = F_NOM / 0.05
S_LITRE, NOISE = read("ch36", "bench_largest_signal"), read("ch36", "bench_noise")      # dBm at the preamplifier
BAND, RATE, GAIN = read("ch36", "bench_image_bandwidth"), read("ch36", "bench_output_rate"), read("ch36", "bench_gain_total")
FIRST = read("ch35", "first_clean_sample_bench")             # s after the pulse
B1, T90 = read("ch19", "bench_se_b1") * 1e-6, read("ch19", "bench_se_pulse_90")
SENS = read("ch33", "bench_b1_per_root_watt")
ALPHA, TAU = read("ch26", "bench_magnet_temperature_coefficient"), read("ch26", "bench_magnet_time_constant")
B_LOW, B_HIGH = read("ch26", "bench_magnet_field_centre_least"), read("ch26", "bench_magnet_field_centre_largest")
SPREAD = read("ch27", "bench_shimmed_rms_inside") * 1e-6 * F_NOM                        # Hz, standard deviation
F_LINE = read("ch52", "board_line_frequency")                # fifth harmonic of the converter
AMP = 37.0                                                   # dB, bench amplifier (chapters 35 and 40, assumed)
PRE = 25.0                                                   # dB, preamplifier and cable (chapter 36)
STEP = 2.0 / 2**14                                           # V, one step of the 14-bit converter
Q = 47.0                                                     # coil of chapter 33
NF = 1.3                                                     # dB, preamplifier (chapter 36)
T1, T2 = 0.25, 0.20                                          # s, doped water, assumed as in chapters 41 and 42
VOLUME = 0.25                                                # litre
BOTTLE_D, BOTTLE_L = 0.056, 0.100                            # m
N, DT = 320, 1 / RATE                                        # one record: 8 ms

# the evening of the story: assumed
B_BUILT = 49.30e-3                                           # T, mean field at 20 C; the sheet does not print it
AIR_RISE, AIR_TIME = 1.0, 1800.0                             # K, s: the air became warmer half an hour ago
SPAN_K = 2.0                                                 # K, temperature allowed in the search


# ---------------------------------------------------------------- levels
def volts(dbm):
    """Peak voltage of a sine of this power in 50 ohm."""
    return math.sqrt(2 * 50 * 1e-3 * 10 ** (dbm / 10))


# [start: expect]
def expected(volume, signal=S_LITRE, noise=NOISE):
    """Signal of a bottle (dBm) and signal over noise (voltage)."""
    level = signal + 20 * math.log10(volume)      # signal of 1 litre
    return level, 10 ** ((level - noise) / 20)
# [end: expect]


def pulse_levels():
    p = (B1 / SENS) ** 2                                      # W in the coil
    coil = 10 * math.log10(p / 1e-3)
    return p, coil, coil - AMP


# ---------------------------------------------------------------- the coil and the bottle
def coil_field(rho, z, radius=0.075, length=0.15, turns=57):
    """Axial field of the solenoid of chapter 33, over its value in the centre."""
    zs = (np.arange(turns) - (turns - 1) / 2) * length / turns
    def bz(r, h):
        m = 4 * radius * r / ((radius + r) ** 2 + h**2)
        return (ellipk(m) + (radius**2 - r**2 - h**2) / ((radius - r) ** 2 + h**2) * ellipe(m)) / np.sqrt((radius + r) ** 2 + h**2)
    centre = sum(bz(1e-9, h) for h in zs)
    return sum(bz(np.maximum(rho, 1e-9), z - h) for h in zs) / centre


def bottle_points(nr=12, nz=24):
    r = (np.arange(nr) + .5) / nr * BOTTLE_D / 2
    z = ((np.arange(nz) + .5) / nz - .5) * BOTTLE_L
    rr, zz = np.meshgrid(r, z, indexing="ij")
    return coil_field(rr, zz).ravel(), (rr / rr.sum()).ravel()


FIELD, WEIGHT = bottle_points()


# ---------------------------------------------------------------- one pulse, any offset
# [start: pulse]
def after_pulse(b1, duration, offset):
    """Transverse magnetization after a block pulse, started from equilibrium.
    b1 and offset in Hz, duration in s."""
    total = np.sqrt(b1**2 + offset**2) + 1e-12
    n1, nz = b1 / total, offset / total
    angle = 2 * np.pi * total * duration
    return n1 * np.sin(angle) + 1j * n1 * nz * (1 - np.cos(angle))
# [end: pulse]


def bottle_signal(voltage=1.0, duration=T90, offset=0.0):
    """Signal of the bottle over that of the same water in the centre of the coil after 90 degrees."""
    m = after_pulse(voltage * B1 * GBAR * FIELD, duration, offset)
    return complex(np.sum(WEIGHT * FIELD * m))


def coil_response(offset, tuned=0.0):
    """Amplitude left by the resonance of the coil, once (sending or receiving)."""
    return 1 / math.sqrt(1 + (2 * Q * (offset - tuned) / F_NOM) ** 2)


TAPS = fir_taps(625)


def filter_response(f):
    x = np.atleast_1d(np.asarray(f, float)) / 200e3
    h = np.exp(-2j * PI * np.outer(x, np.arange(len(TAPS)))) @ TAPS
    return np.abs(h) * cic_response(x)


def seen(offset, duration=T90, voltage=1.0, centre=0.0):
    """Share of the healthy signal that reaches the record when the water stands `offset` Hz from the reference."""
    d = offset - centre
    c = coil_response(offset)
    m = abs(bottle_signal(voltage * c, duration, d)) / abs(bottle_signal())
    return m * c, m * c * float(filter_response(d)[0])


# ---------------------------------------------------------------- records and spectra
TIMES = FIRST + np.arange(N) * DT


def fid(offset, spread=SPREAD, t=None, t2=T2):
    t = TIMES if t is None else t
    return np.exp(-1j * 2 * PI * offset * t - t / t2 - (2 * PI * spread * t) ** 2 / 2)


def spectrum(x):
    """Unitary transform; a line with positive offset f0 - fref stands at +offset on the printed axis."""
    return np.fft.fftshift(np.fft.fft(np.conj(x))) / math.sqrt(len(x))


AXIS = np.fft.fftshift(np.fft.fftfreq(N, DT))
SAMPLE_NOISE = math.sqrt(RATE / BAND)                         # rms of one complex sample; noise in the image band = 1


def noise(rng, n=N):
    return SAMPLE_NOISE * (rng.normal(size=n) + 1j * rng.normal(size=n)) / math.sqrt(2)


HEALTHY = expected(VOLUME)[1] * abs(bottle_signal())           # first sample over the noise in 20 kHz
PEAK = float(np.abs(spectrum(HEALTHY * fid(0.0))).max()) / SAMPLE_NOISE      # height of the healthy line over the noise of the spectrum
LINE_HEIGHT = 25.0                                            # the unwanted peak of the story, same unit, assumed
LINE = LINE_HEIGHT * SAMPLE_NOISE / math.sqrt(N)

TRUE = B_BUILT * GBAR * (1 + ALPHA * AIR_RISE * (1 - math.exp(-AIR_TIME / TAU)))     # Hz, water on the evening
OFFSET = TRUE - F_NOM


LINE_LEFT = float(filter_response(F_LINE - F_NOM)[0])


ORDER = np.array([0, 270, 0, 90, 270, 180, 90, 180])          # degrees: irregular, so that no steady wave can imitate it
TURNS = np.radians(ORDER)


# [start: follows]
def follows(z, turns):
    """1: the phases of the complex peaks z follow the phases of the pulse."""
    return abs(np.sum(z * np.exp(-1j * turns))) / np.sum(np.abs(z))
# [end: follows]


def steady_pass(turns, limit=0.8, n=20001):
    """A steady wave gains the same phase from record to record. Share of all gains that pass, and the best one."""
    x = np.array([follows(np.exp(1j * g * np.arange(len(turns))), turns) for g in np.linspace(-PI, PI, n)[:-1]])
    return float((x > limit).mean()), float(x.max())


def evening(rng, reference=F_NOM, duration=T90, voltage=1.0, bottle=True, cable=True, turn=0.0, line=F_LINE):
    """One record of the machine of the story."""
    x = noise(rng)
    if cable:
        x = x + LINE * float(filter_response(line - reference)[0]) / LINE_LEFT * np.exp(-2j * PI * (line - reference) * TIMES + 2j * PI * rng.random())
    if bottle:
        d = TRUE - reference
        a = seen(TRUE - F_NOM, duration, voltage, reference - F_NOM)[1] * HEALTHY
        folded = (d + RATE / 2) % RATE - RATE / 2
        x = x + a * np.exp(1j * turn) * fid(folded)
    return x


# ---------------------------------------------------------------- where can a peak come from
SOURCES = ("water", "holder", "ringing", "carrier", "cable", "station")
TESTS = ("phase", "zero", "reference", "both", "bottle", "warm", "wait")


def source_record(name, rng, start=FIRST, turn=0.0, pulse=1.0, shift=0.0, bottle=True, cable=True, warm=0.0, wait=1.5, gain=None):
    """One record with one source alone, in a machine whose water would stand at -2.5 kHz. Heights of the order of 100."""
    t = start + np.arange(N) * DT
    d = F_LINE - F_NOM - shift
    rot = np.exp(1j * turn)
    grown = lambda t1: 1 - math.exp(-wait / t1)
    f = d + F_NOM * ALPHA * warm
    a = 400 * SAMPLE_NOISE / math.sqrt(N)
    x = noise(rng)
    if name == "water" and bottle:
        x = x + 4 * a * rot * pulse * grown(T1) * fid(f, t=t)
    if name == "holder":
        x = x + 8 * a * rot * pulse * grown(0.08) * fid(f, spread=2 * SPREAD, t=t)
    if name == "ringing":
        x = x + 6e5 * a * rot * pulse * np.exp(-t / 7.03e-6)
    if name == "carrier":
        x = x + a * np.ones(N)
    if name == "cable" and cable:
        x = x + a * np.exp(-2j * PI * d * t + 2j * PI * rng.random())
    if name == "station":
        x = x + a * np.exp(-2j * PI * (d + 1200) * t + 1j * (2 * PI * rng.random() if gain is None else gain))
    return x


def peak(x):
    s = spectrum(x)
    k = int(np.abs(s).argmax())
    return AXIS[k], abs(s[k]) / SAMPLE_NOISE, s[k]


def shape(x):
    """Power over the noise and centre of gravity of a spectrum, inside +-15 kHz."""
    inside = np.abs(AXIS) <= 15e3
    p = np.abs(spectrum(x)[inside]) ** 2 - SAMPLE_NOISE**2
    return p.sum(), float((AXIS[inside] * p).sum() / p.sum())


def changed(name, test, rng):
    """Does the peak of this source answer to the test? (phase: does it turn with the pulse)"""
    kw = dict(start=0.6e-4 if name == "ringing" else FIRST)    # ringing is only seen by a record that starts too early
    if test == "phase":
        step = 2 * PI * rng.random()                          # the station is steady: same gain of phase per record
        x = [source_record(name, rng, turn=p, gain=k * step, **kw) for k, p in enumerate(TURNS)]
        k = int(np.abs(spectrum(x[0])).argmax())
        return follows(np.array([np.conj(spectrum(v)[k]) for v in x]), TURNS) > .8
    p0, f0 = shape(source_record(name, rng, **kw))
    change = {"zero": dict(pulse=0.0), "reference": dict(shift=500.0), "both": dict(bottle=False, cable=False),
              "bottle": dict(bottle=False), "warm": dict(warm=1.0), "wait": dict(wait=0.1)}[test]
    p1, f1 = shape(source_record(name, rng, **change, **kw))
    return bool(p1 < .7 * p0 or abs(f1 - f0) > 250)


def matrix(seed=55):
    rng = np.random.default_rng(seed)
    return {t: {s: bool(changed(s, t, rng)) for s in SOURCES} for t in TESTS}


def information(share):
    """Bits of a yes-no test that is 'yes' for this share of equally likely suspects."""
    return 0.0 if share in (0, 1) else -share * math.log2(share) - (1 - share) * math.log2(1 - share)


# ---------------------------------------------------------------- what one fault leaves
def noise_level(kind):
    """Noise at the converter over the healthy one (voltage). Ideal: matched coil = 50 ohm at room temperature."""
    f = 10 ** (NF / 10)
    conv = 10 ** ((10 - 63 - 10 * math.log10(62.5e6 / BAND) - (NOISE + GAIN)) / 10)       # converter over chain
    if kind == "healthy":
        return math.sqrt(1 + conv)
    if kind == "open":
        return math.sqrt((f - 1) / f + conv)
    if kind == "preamplifier off":
        return math.sqrt(conv)
    if kind == "gain on":                                     # amplifier noise figure 10 dB, diodes leave 43 dB
        return math.sqrt(1 + 10 ** ((-174 + 10 + AMP - 43 - (-174 + NF)) / 10) + conv)
    if kind == "city":
        return math.sqrt(1 + (2.7**2) / f + conv)
    raise KeyError(kind)


def faults():
    """name -> (share of the healthy line that is left, noise over the healthy noise)."""
    full = abs(bottle_signal())
    line = lambda spread, start: float(np.abs(spectrum(fid(0.0, spread, start + np.arange(N) * DT))).max())
    base = line(SPREAD, FIRST)
    c = coil_response(0.05 * F_NOM)
    f = 10 ** (NF / 10)
    raw = SPREAD * read("ch26", "bench_magnet_built_homogeneity_20cm") / read("ch27", "bench_shimmed_homogeneity_20cm")
    return {
        "half voltage": (abs(bottle_signal(.5)) / full, 1.0),
        "double voltage": (abs(bottle_signal(2.0)) / full, 1.0),
        "coil 5 % off": (abs(bottle_signal(c)) / full * c, math.sqrt((c**2 + f - 1) / f)),
        "no shimming": (line(raw, FIRST) / base, 1.0),
        "receiver 2 ms late": (line(SPREAD, FIRST + 2e-3) / base, 1.0),
        "gain on": (1.0, noise_level("gain on")),
        "field 2 % off": (seen(-0.02 * F_NOM)[1], 1.0),
        "no pulse": (0.0, 1.0),
        "cable to preamplifier open": (0.0, noise_level("open")),
        "preamplifier off": (0.0, noise_level("preamplifier off")),
    }


# ---------------------------------------------------------------- halving
# [start: tests]
def one_by_one(n):
    """Mean number of tests, n equally likely places, one after the other."""
    return (n - 1) * (n + 2) / (2 * n)


def halving(chances):
    """Mean number of yes-no tests if every grouping is possible (Huffman)."""
    heap = [(p, i) for i, p in enumerate(chances)]
    heapq.heapify(heap)
    mean, i = 0.0, len(heap)
    while len(heap) > 1:
        p = heapq.heappop(heap)[0] + heapq.heappop(heap)[0]
        mean, i = mean + p, i + 1
        heapq.heappush(heap, (p, i))
    return mean


def mean_time(order):
    """order: (chance, minutes) of single checks; stops at the fault.
    The last suspect needs no check."""
    time, total = 0.0, 0.0
    for k, (chance, minutes) in enumerate(order):
        if k < len(order) - 1:
            time += minutes
        total += chance * time
    return total


def best_order(suspects):
    """All orders, last suspect without a test: (minutes, order), best first."""
    from itertools import permutations
    return sorted((mean_time([suspects[s] for s in o]), o) for o in permutations(suspects))
# [end: tests]


SUSPECTS = {"frequency": (.35, 1.0), "pulse": (.35, 10.0), "cable": (.20, 1.0), "preamplifier": (.10, 5.0)}      # chance, minutes; assumed


# ---------------------------------------------------------------- search
def span():
    """Half width (Hz) that the search has to cover: batch of the magnet cubes and 2 K."""
    batch = max(F_NOM - B_LOW * GBAR, B_HIGH * GBAR - F_NOM)
    return batch, SPAN_K * abs(ALPHA) * F_NOM


# [start: search]
def visible_range(peak_height, duration=T90, voltage=1.0, least=5.0):
    """Offsets (Hz) from the reference at which the line is higher than
    `least` times the noise."""
    d = np.arange(-60e3, 60.1e3, 250.0)
    h = np.array([seen(x, duration, voltage)[1] for x in d]) * peak_height
    return d[h >= least]
# [end: search]


def records_needed(half_span, height, duration, wait, least=5.0, window=14e3):
    """Best choice of the step: (step, records, averages, seconds). Coil retuned at each step."""
    best = None
    for half in np.arange(500, window + 1, 250.0):
        d = np.linspace(-half, half, 41)
        share = min(abs(bottle_signal(1.0, duration, x)) for x in d) / abs(bottle_signal())
        if share <= 0:
            continue
        averages = max(1, math.ceil((least / (height * share)) ** 2))
        n = math.ceil(half_span / half - 1e-9)
        cost = n * averages * wait
        if best is None or cost < best[3] - 1e-9:
            best = (2 * half, n, averages, cost)
    return best


# ---------------------------------------------------------------- from the FID to the picture
def flip_curve(u):
    return np.array([bottle_signal(v).real for v in np.atleast_1d(u)])


def echo_record(te, delay, dt=1e-6, t_end=0.02):
    """Echo of a 90-180 pair, both imperfect in the bottle; `delay` is not corrected. Returns time label and signal."""
    t = np.arange(0, t_end, dt)
    a90, a180 = PI / 2 * FIELD, PI * FIELD
    part = float(np.sum(WEIGHT * FIELD * np.sin(a90) * np.sin(a180 / 2) ** 2))
    s = part * np.exp(-t / T2 - (2 * PI * SPREAD * (t - te)) ** 2 / 2) * (t > te / 2)
    return t + delay, s / abs(bottle_signal())


def bottle_image(n=64, fov=0.128, over=8):
    """Water per pixel (projection from above), with an empty tube near one end that breaks the symmetry."""
    x = (np.arange(n * over) + .5) / over * fov / n - fov / 2                    # along the bore
    xx, yy = np.meshgrid(x, x, indexing="xy")
    depth = 2 * np.sqrt(np.maximum((BOTTLE_D / 2) ** 2 - yy**2, 0)) * (np.abs(xx) < BOTTLE_L / 2)
    tube = np.where((xx - 0.030) ** 2 + (yy - 0.010) ** 2 < 0.009**2, 1.0, 0.0)     # an upright empty tube, 18 mm wide
    depth = depth * (1 - tube)
    b = np.interp(np.abs(xx), np.linspace(0, .07, 40), coil_field(np.zeros(40), np.linspace(0, .07, 40)))
    w = depth * b * np.sin(PI / 2 * b) * np.sin(PI * b / 2) ** 2
    return w.reshape(n, over, n, over).mean((1, 3))


def first_image(seed=5):
    """Spin echo of chapter 19: 64 lines, TE 10 ms, TR 0.3 s; k-space with noise -> picture."""
    n, te, tr = 64, read("ch19", "bench_se_te"), read("ch19", "bench_se_tr")
    w = bottle_image()
    sat = (1 - math.exp(-tr / T1)) * math.exp(-te / T2)
    centre = expected(VOLUME)[1] * sat * w.sum() / plain_sum()                # largest sample, noise in 20 kHz = 1
    k = np.fft.fft2(np.fft.ifftshift(w)) / w.sum() * centre
    rng = np.random.default_rng(seed)
    sd = math.sqrt(1 / read("ch19", "bench_se_dwell") / BAND)
    k = k + sd * (rng.normal(size=k.shape) + 1j * rng.normal(size=k.shape)) / math.sqrt(2)
    im = np.fft.fftshift(np.fft.ifft2(k))
    pixel_noise = sd / n / math.sqrt(2)
    return np.abs(im), pixel_noise, k


def plain_sum(n=64, fov=0.128, over=8):
    """The same bottle full of water, uniform coil, 90 degrees: the calculated signal belongs to it."""
    y = (np.arange(n * over) + .5) / over * fov / n - fov / 2
    d = 2 * np.sqrt(np.maximum((BOTTLE_D / 2) ** 2 - y**2, 0))
    return float(d.sum() / over * (BOTTLE_L / (fov / n)))


# ---------------------------------------------------------------- the chain, calculated and seen
LOOP_AREA = PI * 0.005**2                                     # m^2, pick-up coil of one turn, 1 cm wide


def chain(voltage=1.0, signal=1.0):
    """Peak voltages along the chain; `voltage`: what the console really gives over what it should;
    `signal`: share of the calculated signal."""
    p, coil, console = pulse_levels()
    s = volts(expected(VOLUME)[0]) * signal
    return {"console": volts(console) * voltage, "amplifier": volts(coil) * voltage, "b1": B1 * voltage,
            "pickup": 2 * PI * F_NOM * LOOP_AREA * 2 * B1 * voltage, "coil": s, "after preamplifier": s * 10 ** (PRE / 20),
            "converter": s * 10 ** (GAIN / 20), "steps": s * 10 ** (GAIN / 20) / STEP,
            "noise steps": volts(NOISE + GAIN) / math.sqrt(2) / STEP}


def search_table(seed=7, duration=60e-6, centres=(-39e3, -13e3, 13e3, 39e3)):
    """Eight records at each place, pulse turned by 90 degrees each time; coil stays tuned to 50 mT.
    -> centre, place of the highest peak, its height, and how well its phase follows the pulse (1: exactly)."""
    out = []
    for c in centres:
        rng = np.random.default_rng(seed + int(c / 1e3) + 100)
        turns = TURNS
        s = np.array([np.conj(spectrum(evening(rng, F_NOM + c, duration, turn=t))) for t in turns])
        power = np.sqrt((np.abs(s) ** 2).mean(0)) / SAMPLE_NOISE
        power[np.abs(AXIS) > 14e3] = 0
        k = int(power.argmax())
        out.append((c, AXIS[k] + c, power[k], follows(s[:, k], turns)))
    return out


def phases(seed=8):
    """Phase of the peak in eight records with the pulse phases of ORDER: the evening, and water."""
    rng = np.random.default_rng(seed)
    turns = TURNS
    a = [spectrum(evening(rng, turn=t)) for t in turns]
    k = int(np.abs(a[0]).argmax())
    b = [spectrum(evening(rng, TRUE, cable=False, turn=t)) for t in turns]
    j = int(np.abs(b[0]).argmax())
    deg = lambda z: [round(math.degrees(np.angle(np.conj(v)))) for v in z]
    line, water = deg([x[k] for x in a]), deg([x[j] for x in b])
    return [(v - line[0]) % 360 for v in line], [(v - water[0]) % 360 for v in water]


def halves(seed=4):
    """The same record cut in two: highest value of each half over its noise, for the peak of the evening and for
    water that would give a peak of the same height."""
    rng = np.random.default_rng(seed)
    def both(x):
        return [float(np.abs(np.fft.fft(part)).max()) / math.sqrt(len(part)) / SAMPLE_NOISE for part in (x[:N // 2], x[N // 2:])]
    wave = LINE * np.exp(-2j * PI * (F_LINE - F_NOM) * TIMES)
    water = LINE_HEIGHT / PEAK * HEALTHY * fid(F_LINE - F_NOM)
    clean = both(wave), both(water)
    seen_ = both(evening(rng)), both(water + noise(rng))
    return clean, seen_


def rms_with_line():
    """Noise of the first evening over the healthy one: in 20 kHz (the unit of chapter 36) and in the whole 40 kHz."""
    return math.sqrt(1 + LINE**2), math.sqrt(1 + LINE**2 / SAMPLE_NOISE**2)


def converter_test(seed=6):
    """The switching frequency raised by 100 Hz: place of the peak before and after."""
    rng = np.random.default_rng(seed)
    return peak(evening(rng))[0], peak(evening(rng, line=F_LINE + 5 * 100.0))[0]


def average(n=64, seed=9):
    """Height of noise and unwanted peak after n records, over the first record; and of a true signal."""
    rng = np.random.default_rng(seed)
    k = int(np.argmin(np.abs(AXIS - (F_LINE - F_NOM))))
    out = []
    for _ in range(200):
        z = [np.exp(2j * PI * rng.random(n)).mean()]
        out.append(abs(z[0]) ** 2)
    return 1 / math.sqrt(n), math.sqrt(np.mean(out)), k


def save_png(name, im, top):
    from PIL import Image
    path = os.path.join(os.path.dirname(os.path.dirname(HERE)), "diagrams", "data", name)
    new = np.repeat(np.repeat(np.uint8(np.clip(im / top, 0, 1) * 255), 8, 0), 8, 1)
    if not os.path.exists(path) or not np.array_equal(np.asarray(Image.open(path)), new):
        Image.fromarray(new).save(path)


def main():
    a = argparse.ArgumentParser()
    a.add_argument("--span", type=float, help="half span of the search, kHz")
    a.add_argument("--volume", type=float, default=VOLUME, help="water, litre")
    o = a.parse_args()
    if o.span:
        h = PEAK * o.volume / VOLUME
        print(f"height of the healthy line over the noise: {h:.1f}")
        for name, d, w in (("300 us, 90 degrees", T90, 1.5), ("60 us, 18 degrees", 60e-6, .25)):
            s, n, m, t = records_needed(o.span * 1e3, h, d, w)
            print(f"{name}: step {s / 1e3:.1f} kHz, {n} places, {m} records each, {t:.1f} s")
        return
    L = []
    say = L.append
    p, coil, console = pulse_levels()
    level, ratio = expected(VOLUME)
    say("EXPECTED")
    say(f"  pulse {B1 * 1e6:.2f} uT, {T90 * 1e6:.0f} us: {p:.3f} W = {coil:.1f} dBm in the coil, {console:.1f} dBm from the console")
    say(f"  bottle {VOLUME} L: {level:.1f} dBm, {ratio:.0f} times the noise in 20 kHz")
    say(f"  drop of 1 mL: {expected(.001)[1]:.1f}; field at the ends of the bottle {FIELD.min():.2f}; whole bottle {abs(bottle_signal()):.3f}")
    say(f"  line in the spectrum {PEAK:.0f} times the noise; first clean sample {FIRST * 1e6:.0f} us; spread {SPREAD:.0f} Hz")
    for name, c in (("calculated", chain()), ("evening", chain(.98, 0)), ("reference corrected", chain(.98, abs(bottle_signal(.98))))):
        say(f"  {name}: console {c['console'] * 1e3:.0f} mV, amplifier {c['amplifier']:.2f} V, B1 {c['b1'] * 1e6:.1f} uT, pick-up {c['pickup'] * 1e3:.1f} mV")
        say(f"     coil {c['coil'] * 1e6:.1f} uV, after preamplifier {c['after preamplifier'] * 1e3:.2f} mV, converter {c['converter'] * 1e3:.1f} mV = {c['steps']:.0f} steps, noise {c['noise steps']:.2f} steps")
    say("NOISE over the healthy noise")
    say("  " + "; ".join(f"{k}: {noise_level(k):.2f}" for k in ("healthy", "open", "preamplifier off", "gain on", "city")))
    a_, b_ = rms_with_line()
    say(f"  first evening with the cable: {a_:.2f} in 20 kHz = {a_ * chain()['noise steps']:.2f} steps; {b_:.2f} in 40 kHz")
    say("ONE FAULT: share of the line, noise, height over the noise")
    fl = faults()
    for k, (s, n) in fl.items():
        say(f"  {k:28s}{s:9.5f}{n:7.2f}{s / n * PEAK:8.0f}")
    say("SOURCES AGAINST TESTS  (" + ", ".join(SOURCES) + ")")
    m = matrix()
    for t in TESTS:
        yes = sum(m[t].values())
        say(f"  {t:10s}" + " ".join("X" if m[t][s] else "-" for s in SOURCES) + f"   {information(yes / 6):.2f} bit")
    clean, noisy = halves()
    say("  record cut in two, first and second 4 ms: wave " + "{:.1f} {:.1f}".format(*clean[0]) + ", water of the same height " + "{:.1f} {:.1f}".format(*clean[1]) + "; with noise " + "{:.1f} {:.1f}, {:.1f} {:.1f}".format(*noisy[0], *noisy[1]))
    reg, irr = steady_pass(np.arange(8) * PI / 2), steady_pass(TURNS)
    say(f"  steady wave that passes 0.8: steps of 90 degrees {reg[0]:.3f}, irregular order {irr[0]:.3f}, highest value there {irr[1]:.2f}")
    x_ = [follows(np.exp(2j * PI * np.random.default_rng(i).random(8)), TURNS) for i in range(5000)]
    say(f"  random phases that pass 0.8: {np.mean(np.array(x_) > .8):.4f}")
    say("  converter raised by 0.1 kHz: peak from {:.0f} to {:.0f} Hz".format(*converter_test()))
    say(f"  order of the pulse phases {ORDER.tolist()}")
    line, water = phases()
    say(f"  phases, peak of the evening {line}")
    say(f"  phases, water {water}")
    say(f"  64 records: noise {average()[0]:.3f}, unwanted peak {average()[1]:.3f}, signal 1")
    say("TEMPERATURE")
    warm = lambda t: AIR_RISE * (1 - math.exp(-t / TAU))
    say(f"  air 1 K: {F_NOM * ALPHA:.0f} Hz; peak at {F_LINE - F_NOM:.0f} Hz; magnet after 30 min {warm(1800):.2f} K = {F_NOM * ALPHA * warm(1800):.0f} Hz; next 30 min {TRUE * ALPHA * (warm(3600) - warm(1800)):.0f} Hz")
    say(f"  built field {B_BUILT * 1e3} mT: {B_BUILT * GBAR:.0f} Hz at 20 C; evening {TRUE:.0f} Hz, offset {OFFSET:.0f} Hz")
    say("HALVING")
    say("  n, one by one, halving: " + "; ".join(f"{n}: {one_by_one(n):.2f} {halving([1 / n] * n):.2f}" for n in (4, 8, 12, 16, 32)))
    say(f"  12 places, one with half of the chance: halving {halving([.5] + [.5 / 11] * 11):.2f}, most likely first {sum(.5 / 11 * min(k, 11) for k in range(2, 13)) + .5:.2f}")
    ranked = best_order(SUSPECTS)
    say("  best orders without a test of the last: " + "; ".join(f"{', '.join(o)}: {t:.2f}" for t, o in ranked[:3]))
    by = sorted(SUSPECTS, key=lambda s: -SUSPECTS[s][0] / SUSPECTS[s][1])
    likely = sorted(SUSPECTS, key=lambda s: -SUSPECTS[s][0])
    say(f"  chance over minutes {by}: {mean_time([SUSPECTS[s] for s in by]):.2f} min; pulse first {mean_time([SUSPECTS[s] for s in ('pulse', 'frequency', 'cable', 'preamplifier')]):.2f} min")
    say("  fault present in 30 % of the trials, missed after n good trials: " + ", ".join(f"{n}: {.7**n:.3f}" for n in (1, 3, 6, 9)))
    say("SEARCH")
    for name, d in (("2 % lower", -0.02 * F_NOM), ("evening", OFFSET)):
        h = seen(d)[1] * PEAK
        say(f"  {name}: line {h:.2g}, records to 5: {(5 / h) ** 2:.3g}, hours {(5 / h) ** 2 * 1.5 / 3600:.3g}")
    say(f"  line at +25 kHz: filter {filter_response(25e3)[0]:.3f}, printed at {25 - 40} kHz; at 22 kHz {filter_response(22e3)[0]:.3f}")
    rate = TRUE * ALPHA * AIR_RISE * math.exp(-AIR_TIME / TAU) / TAU
    say(f"  drift {rate:.2f} Hz/s, in 64 records of 1.5 s {rate * 96:.0f} Hz; width of the line {2.355 * SPREAD:.0f} Hz")
    batch, temp = span()
    say(f"  batch {batch:.0f} Hz, 2 K {temp:.0f} Hz, sum {batch + temp:.0f} Hz")
    v = visible_range(PEAK)
    say(f"  one record with 90 degrees shows water from {v.min():.0f} to {v.max():.0f} Hz, {len(v) * 250:.0f} Hz of {2 * batch:.0f}: {len(v) * 250 / 2 / batch:.2f}")
    say(f"  share at the offset of the evening: pulse and coil {seen(OFFSET)[0]:.6f}, with filter {seen(OFFSET)[1]:.8f}; filter at 14, 20, 26, 30 kHz: " + ", ".join(f"{filter_response(x)[0]:.4f}" for x in (14e3, 20e3, 26e3, 30.6e3)))
    say("  offsets without signal, 300 us: " + ", ".join(f"{math.sqrt((n / T90) ** 2 - (B1 * GBAR) ** 2):.0f}" for n in (1, 2, 3, 4)) + f"; 60 us: {math.sqrt((1 / 60e-6) ** 2 - (B1 * GBAR) ** 2):.0f}; share on resonance 60 us {abs(bottle_signal(1, 60e-6)) / abs(bottle_signal()):.3f}")
    table = {}
    for vol in (.25, .01, .001):
        h = PEAK * vol / VOLUME
        for name, d, w in (("300 us", T90, 1.5), ("60 us", 60e-6, .25)):
            table[vol, name] = records_needed(batch + temp, h, d, w)
            s, n, k, t = table[vol, name]
            say(f"  {vol * 1e3:.0f} mL, {name}: height {h:.0f}, step {s / 1e3:.1f} kHz, {n} places, {k} records each, {t:.1f} s")
    say("  centre, place and height of the highest peak, does its phase follow the pulse")
    found = search_table()
    for c, f, h, g in found:
        say(f"  {c / 1e3:+.0f} kHz: {f / 1e3:+.2f} kHz, height {h:.1f}, phase follows {g:.2f}")
    say("LADDER")
    u = np.arange(0, 4.2, .01)
    c = flip_curve(u)
    i, j = int(c.argmax()), int(c.argmin())
    say(f"  largest at {u[i]:.2f} (1 = 90 degrees in the centre), opposite at {u[j]:.2f} with {-c[j] / c[i]:.3f}; at a third: from first {flip_curve(u[i] / 3)[0] / c[i]:.2f}, from second {flip_curve(u[j] / 3)[0] / -c[j]:.2f}; half: {flip_curve(u[i] / 2)[0] / c[i]:.2f}, {flip_curve(u[j] / 2)[0] / -c[j]:.2f}")
    delay = read("ch38", "bench_receive_label_delay")
    say(f"  readout at 100 000 numbers per second: end of the profile at 19.5 kHz, filter of 40 000 per second leaves {filter_response(19.5e3)[0]:.2f}, of 100 000 {filter_response(19.5e3 * .4)[0]:.2f}; delay {read('ch42', 'teaching_interpreter_receive_delay'):.0f} us")
    echoes = {te: echo_record(te, delay) for te in (10e-3, 12e-3)}
    say("  echo at " + ", ".join(f"TE {te * 1e3:.0f} ms: {t[s.argmax()] * 1e3:.3f} ms, {s.max():.2f} of the first signal" for te, (t, s) in echoes.items()) + f"; delay {delay * 1e6:.0f} us")
    g = read("ch19", "bench_se_peak_gradient") * 1e-3
    say(f"  bottle of 100 mm at {g * 1e3:.2f} mT/m: {GBAR * g * BOTTLE_L:.0f} Hz")
    im, pn, k = first_image()
    w = bottle_image()
    prof = w.sum(0) / w.sum(0).max()
    wide = int((prof > .5).sum())
    say(f"  picture: water {np.median(im[w > .5 * w.max()]):.3f}, noise of a pixel {pn:.4f}, ratio {np.median(im[w > .5 * w.max()]) / pn:.0f}; bottle {wide} pixels long; scan {read('ch19', 'bench_se_scan_time'):.0f} s")
    write_output(__file__, "first", L)
    print("\n".join(L))
    # curves
    rng = np.random.default_rng(3)
    s = np.abs(spectrum(evening(rng))) / SAMPLE_NOISE
    write_csv("ch55-scene.csv", ("khz", "h"), [(f / 1e3, v) for f, v in zip(AXIS, s)])
    write_csv("ch55-flip.csv", ("u", "s", "a"), [(x, v / c.max(), abs(v) / c.max()) for x, v in zip(u[::2], c[::2])])
    for te, (t, e) in echoes.items():
        write_csv(f"ch55-echo{te * 1e3:.0f}.csv", ("ms", "s"), [(a_ * 1e3, b_) for a_, b_ in zip(t[::100], e[::100]) if a_ > te / 2])
    write_csv("ch55-fid.csv", ("ms", "re", "a"), [(t * 1e3, float((fid(400.0, t=np.array([t]))[0]).real), float(abs(fid(400.0, t=np.array([t]))[0]))) for t in np.arange(FIRST, 8e-3, 5e-5)])
    q = np.abs(np.fft.fftshift(np.fft.ifft(np.fft.fftshift(k[0]))))
    write_csv("ch55-line.csv", ("mm", "s"), [((i_ - 31.5) * 2, v) for i_, v in enumerate(q / q.max())])
    save_png("ch55-image.png", im, 1.05 * np.percentile(im, 99.5))
    d = np.arange(-40e3, 40.1e3, 200.0)
    floor = 1e-5
    write_csv("ch55-profile.csv", ("khz", "long", "short"), [(x / 1e3, max(floor, seen(x)[1]), max(floor, seen(x, 60e-6)[1])) for x in d])
    r2 = np.random.default_rng(11)
    s = np.abs(spectrum(evening(r2, F_NOM - 39e3, 60e-6))) / SAMPLE_NOISE
    s1 = np.abs(spectrum(evening(r2, F_NOM - 13e3, 60e-6))) / SAMPLE_NOISE
    write_csv("ch55-found.csv", ("khz", "h"), [((f - 39e3) / 1e3, max(v, .3)) for f, v in zip(AXIS, s) if abs(f) <= 13e3])
    write_csv("ch55-near.csv", ("khz", "h"), [((f - 13e3) / 1e3, max(v, .3)) for f, v in zip(AXIS, s1) if abs(f) <= 13e3])
    write_csv("ch55-halving.csv", ("n", "one", "half"), [(n, one_by_one(n), halving([1 / n] * n)) for n in range(2, 33)])

    def rec(value, unit, note, tag="computed"):
        return {"value": value, "unit": unit, "note": note, "tag": tag, "source": "companion/ch55/first.py", "retrieved": "2026-12-24"}
    publish("ch55", {
        "bench_bottle_signal": rec(round(level, 1), "dBm", "0.25 L of water, 90 degrees, at the preamplifier, uniform coil"),
        "bench_bottle_snr": rec(round(ratio), "", "the same over the noise in 20 kHz, voltage"),
        "bench_noise_ratios": rec({k: round(noise_level(k), 2) for k in ("open", "preamplifier off", "gain on", "city")}, "", "noise at the converter over the healthy noise, ideal circuits"),
        "bench_built_mean_field": rec(B_BUILT, "T", "story: mean field of the finished magnet at 20 C, inside the range of chapter 26", "assumed"),
        "bench_search_half_span": rec(round(batch + temp), "Hz", "batch of the magnet cubes and 2 K, around 2.1289 MHz"),
        "bench_window_share": rec(round(len(v) * 250 / 2 / batch, 2), "", "share of that batch range (without temperature) in which one record at 50 mT shows the bottle"),
        "bench_second_flip_height": rec(round(float(-c[j] / c[i]), 3), "", "signal near 270 degrees over that near 90 degrees, bottle in the solenoid"),
        "bringup_order": rec(["stop line", "supplies and earth", "console on the desk", "transmitter on the test resistor", "receiver noise with 50 ohm", "accepted magnet with its mean field", "coil: tuning, noise again, pickup loop", "record without a pulse, everything in place", "search", "flip angle", "echo", "one gradient, one line", "picture"], "", "each step uses only what was proved before; phantom only", "assumed"),
        "signal_tests": rec({"turns with the pulse": [s for s in SOURCES if m["phase"][s]], "falls without the bottle, cable in place": [s for s in SOURCES if m["bottle"][s]]}, "", "both together leave only the water among the six sources of the model"),
        "sheet_fields_magnet": rec(["mean field", "temperature of the magnet", "deviation in ppm", "sphere", "direction of the field"], "", "what the acceptance sheet of the magnet hands over; only the third stood on the sheet of the story", "assumed"),
        "steady_wave_share": rec(round(reg[0], 2), "", "share of steady waves that pass a test with pulse phases in steps of 90 degrees, 8 records, limit 0.8; irregular order: 0"),
        "pulse_phase_order": rec(ORDER.tolist(), "degree", "irregular order of the pulse phases", "assumed"),
        "bench_first_evening_noise": rec(round(a_ * chain()["noise steps"], 1), "step", "rms in 20 kHz with the thermometer cable in the bore; healthy 0.6"),
    })


if __name__ == "__main__":
    main()
