"""Chapter 16: signal and contrast of the basic sequences. Run it to write every number of the chapter:

    python companion/ch16/contrast.py                  # all numbers and plots
    python companion/ch16/contrast.py se 800 23        # your spin echo at 3 T: TR and TE in ms
    python companion/ch16/contrast.py ir 9000 2380 100 # your inversion recovery: TR, TI, TE in ms
    python companion/ch16/contrast.py gre 30 20 5      # your spoiled gradient echo: TR in ms, angle in degrees, TE in ms

Times in ms, angles in degrees at the outside and radians inside. A signal is a fraction of the
transverse magnetization of pure water just after a 90 degree pulse.
"""
from __future__ import annotations

import math
import os
import struct
import sys
import zlib

import numpy as np
from scipy.optimize import brentq, minimize_scalar

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import publish, read, write_csv, write_output  # noqa: E402
from ch14 import pulses  # noqa: E402

# Tissues: (T1, T2, water content); T1 and T2 of chapter 12
T3 = {"W": (840, 70, .70), "G": (1330, 90, .82), "C": (4300, 2000, 1.0), "F": (380, 68, .90),
      "L": (1300, 120, .82)}                                       # the lesson's lesion and fat: A-320, A-321
LOW = {"W": (290, 100, .70), "G": (330, 100, .82), "C": (3700, 1600, 1.0), "F": (130, 90, .90),
       "L": (500, 140, .85)}                                       # tubes of the bench; L is a choice, A-322
T15 = {"W": (650, 80, .70), "G": (1100, 95, .82), "C": (4300, 2000, 1.0), "F": (290, 70, .90)}
NAME = {"W": "white", "G": "grey", "C": "CSF", "F": "fat", "L": "lesion"}
PAIRS = ("WG", "LW", "LC", "LF")
E = lambda t, T: np.exp(-np.asarray(t, float) / T)
rad = math.radians


# ---------------------------------------------------------------- signals
# [start: signals]
def spin_echo(tissue, tr, te):
    """90-180-echo, repeated: Bloch's equation with both pulses perfect."""
    t1, t2, water = tissue
    return water * (1 - 2 * E(tr - te / 2, t1) + E(tr, t1)) * E(te, t2)


def inversion(tissue, tr, ti, te, train=0.0, q=1.0):
    """Signed signal; after a train of length `train` recovery starts from zero; q = 1 for a perfect inversion."""
    t1, t2, water = tissue
    before = 1 - E(tr - ti - train, t1)
    return water * (1 - (1 + q * before) * E(ti, t1)) * E(te, t2)


def spoiled(tissue, tr, angle, te=0.0, t2star=math.inf):
    t1, _, water = tissue
    a, e1 = np.radians(angle), E(tr, t1)
    return water * np.sin(a) * (1 - e1) / (1 - e1 * np.cos(a)) * E(te, t2star)
# [end: signals]


def null_time(t1, tr, train=0.0, q=1.0):
    return brentq(lambda ti: inversion((t1, 1e9, 1), tr, ti, 0, train, q), 1, tr - train - 1)


# [start: mprage]
def prepared(tissue, tr, start, lines=224, spacing=7.0, angle=9.0, q=1.0, te=3.0, t2star=50.0):
    """Inversion, wait `start`, `lines` small pulses, free recovery to `tr`; signed signal of every line, steady state."""
    t1, _, water = tissue
    c, s, e1 = math.cos(rad(angle)), math.sin(rad(angle)), E(spacing, t1)
    m = 1.0
    for _ in range(40):
        z = 1 - (1 + q * m) * E(start, t1)
        out = np.empty(lines)
        for n in range(lines):
            out[n] = z * s
            z = 1 - (1 - z * c) * e1
        m = 1 - (1 - z) * E(tr - start - lines * spacing, t1)
    return water * out * E(te, t2star)
# [end: mprage]


# ------------------------------------------------ extended phase graph
# [start: epg]
def pulse_matrix(angle, phase):
    """Mixing of (F+, F-, Z) by one pulse; radians."""
    c, s, h = math.cos(angle), math.sin(angle), math.cos(angle / 2) ** 2
    u = np.exp(1j * phase)
    return np.array([[h, u * u * (1 - h), -1j * u * s],
                     [np.conj(u * u) * (1 - h), h, 1j * np.conj(u) * s],
                     [-.5j * np.conj(u) * s, .5j * u * s, c]])


def relax(state, t, t1, t2):
    state = state * np.array([[E(t, t2)], [E(t, t2)], [E(t, t1)]])
    state[2, 0] += 1 - E(t, t1)
    return state


def dephase(state):
    """One more gradient area: every F moves to the next order."""
    f = state.copy()
    f[0, 1:] = state[0, :-1]
    f[1, :-1] = state[1, 1:]
    f[1, -1] = 0
    f[0, 0] = np.conj(f[1, 0])
    return f
# [end: epg]


def train(t1, t2, angles, spacing, kmax=None):
    """Echo amplitudes after a 90 degree pulse and refocusing pulses of the given angles (degrees)."""
    k = kmax or len(angles) + 2
    s = np.zeros((3, k), complex)
    s[2, 0] = 1
    s = pulse_matrix(math.pi / 2, math.pi / 2) @ s
    out = []
    for a in angles:
        s = dephase(relax(s, spacing / 2, t1, t2))
        s = pulse_matrix(rad(a), 0) @ s
        s = dephase(relax(s, spacing / 2, t1, t2))
        out.append(s[0, 0])
    return np.abs(np.array(out))


# [start: rfspoil]
def rf_spoiled(t1, t2, tr, angle, increment, pulses=None, kmax=None):
    """Signal just after the last pulse; the phase of pulse n is increment * n (n + 1) / 2, in degrees."""
    n = pulses or int(5 * t1 / tr) + 50
    k = kmax or min(n + 2, int(6 * t2 / tr) + 20)
    s = np.zeros((3, k), complex)
    s[2, 0] = 1
    out = np.empty(n, complex)
    for i in range(n):
        phase = rad((increment * i * (i + 1) / 2) % 360)
        s = pulse_matrix(rad(angle), phase) @ s
        out[i] = s[0, 0] * np.exp(-1j * phase)
        s = dephase(relax(s, tr, t1, t2))
    return np.abs(out)
# [end: rfspoil]


# [start: balanced]
def balanced(tissue, tr, angle, offset=0.0, alternate=True):
    """Steady state just after the pulse for one offset (Hz); all gradients balanced; echo at tr/2."""
    t1, t2, water = tissue
    a, turn = rad(angle), -2 * math.pi * offset * tr / 1e3 + (math.pi if alternate else 0)
    e1, e2 = E(tr, t1), E(tr, t2)
    rx = np.array([[1, 0, 0], [0, math.cos(a), math.sin(a)], [0, -math.sin(a), math.cos(a)]])
    rz = np.array([[math.cos(turn), -math.sin(turn), 0], [math.sin(turn), math.cos(turn), 0], [0, 0, 1]])
    m = np.linalg.solve(np.eye(3) - rx @ np.diag([e2, e2, e1]) @ rz, rx @ np.array([0, 0, 1 - e1]))
    return water * math.hypot(m[0], m[1]) * math.exp(-tr / 2 / t2)
# [end: balanced]


# ----------------------------------------------- noise, protocols, criterion
VOXEL_SNR = 65.0        # clinical: signal over noise of pure water, 1 mm3, 1 s of reading, 3 T, 12 channels (A-323)
BENCH_SNR = 0.58        # the same for a 15 cm solenoid at 50 mT, thermal noise only (A-324)
ENOUGH, SEEN = 5.0, 0.10   # our criterion: 5 noise deviations, 10 % of the brighter one, no mixture (A-325)
SHIFT = 3.4e-6
GBAR = 42.577e6
FAT3, FATLOW = SHIFT * GBAR * 3, SHIFT * GBAR * .05
FAT_LEFT = 0.086        # share of the fat signal that lies under the water peak

# [start: judge]
def judge(signals, volume, reading, unit):
    """For every pair: difference over noise, and difference over the brighter signal."""
    snr = unit * volume * math.sqrt(reading)            # mm3, s; for a signal of 1
    out = {}
    for a, b in PAIRS:
        d = abs(signals[a] - signals[b])
        out[a + b] = (d * snr, d / max(abs(signals[a]), abs(signals[b]), 1e-12))
    return out


def separated(result, signals):
    """Pairs that pass; at the ventricle no mixture of white matter and CSF may look like the lesion."""
    low, high = sorted((abs(signals["W"]), abs(signals["C"])))
    mixed = low <= abs(signals["L"]) <= high
    return [p for p, (cnr, part) in result.items() if cnr >= ENOUGH and part >= SEEN and not (p == "LC" and mixed)]
# [end: judge]


HEAD = {"slices": 20, "etl": 16, "spacing": 10.0, "lines": 224, "shots": 14, "volume": 5.0}
TRAIN = 170.0           # ms, excitation to end of the 16 echoes
TE_LONG = 100
TI_FLAIR = 2380.0       # set by lesson c for an inversion that reaches 95 % (A-326)
GOOD_INVERSION = 0.95


def echo_part(tissue, angle, number, spacing=10.0, count=16):
    return float(train(tissue[0], tissue[1], [angle] * count, spacing)[number - 1])


def turbo(tissue, tr, te=TE_LONG, angle=120):
    return tissue[2] * (1 - E(tr - TRAIN, tissue[0])) * echo_part(tissue, angle, round(te / 10))


def flair(tissue, tr=9000, ti=TI_FLAIR, te=TE_LONG, q=GOOD_INVERSION, angle=120):
    return abs(inversion(tissue, tr, ti, 0, TRAIN, q)) * echo_part(tissue, angle, round(te / 10))


MP = {"tr": 2300.0, "start": 116.0, "lines": 224, "spacing": 7.0, "angle": 8.0, "partitions": 120, "volume": 1.25}
GRE = {"tr": 600.0, "te": 20.0, "angle": 60.0, "volume": 5.0}
STAR3 = {"W": 46, "G": 47, "C": 1000, "F": 40, "L": 64}         # ms; C, F, L: A-327
BENCH = {"tr": 1200.0, "ti": 90.0, "etl": 16, "spacing": 10.0, "lines": 64 * 20, "volume": 2.5 * 2.5 * 7.5,
         "averages": 6, "gradient": 10e-3, "pixel": 2.5e-3}


def clinic_protocol():
    """Name -> (signals, volume, reading time in s, scan time in s)."""
    mp = {k: abs(prepared(v, MP["tr"], MP["start"], MP["lines"], MP["spacing"], MP["angle"], t2star=STAR3[k],
                          q=GOOD_INVERSION)[112]) for k, v in T3.items()}
    fl = {k: flair(v) for k, v in T3.items()}
    fl["F"] *= FAT_LEFT
    t2 = {k: turbo(v, 4000) for k, v in T3.items()}
    ge = {k: float(spoiled(v, GRE["tr"], GRE["angle"], GRE["te"], STAR3[k])) for k, v in T3.items()}
    return {"mprage": (mp, 1.25, 224 * 120 * 4e-3, 120 * MP["tr"] / 1e3),
            "flair": (fl, 5.0, 224 * 4e-3, 14 * 9.0),
            "t2": (t2, 5.0, 224 * 4e-3, 14 * 4.0),
            "gre": (ge, 5.0, 224 * 8e-3, 224 * GRE["tr"] / 1e3)}


BENCH_READ = 1 / (GBAR * BENCH["gradient"] * BENCH["pixel"])        # s; the gradient is the condition of chapter 20


def bench_stir(tr=BENCH["tr"], ti=BENCH["ti"], averages=BENCH["averages"], tubes=LOW, q=1.0):
    n = BENCH["etl"] * BENCH["spacing"] + 5
    s = {k: abs(float(inversion(v, tr, ti, 10, n, q))) for k, v in tubes.items()}
    return s, BENCH["volume"], BENCH["lines"] * BENCH_READ * averages, BENCH["lines"] / BENCH["etl"] * tr / 1e3 * averages


def bench_plain(averages=BENCH["averages"]):
    """The same train without the inversion."""
    n = BENCH["etl"] * BENCH["spacing"] + 5
    s = {k: float(v[2] * (1 - E(BENCH["tr"] - n, v[0])) * E(10, v[1])) for k, v in LOW.items()}
    return (s, *bench_stir(averages=averages)[1:])


def row(s, form="{:.3f}"):
    return "  ".join(f"{NAME[k]} " + form.format(float(v)) for k, v in s.items())


def verdict(p, unit):
    s, vol, reading, _ = p
    r = judge(s, vol, reading, unit)
    return "; ".join(f"{k} {c:.1f} sd {100 * q:.0f} %" for k, (c, q) in r.items()) + "\n    separated: " + (" ".join(separated(r, s)) or "none")


SCENE = {"t1": (800, 23)}


def a_weight():
    lines = []
    for tr, te in (SCENE["t1"], (400, 15), (4000, 100), (4000, 15)):
        s = {k: spin_echo(v, tr, te) for k, v in T3.items()}
        lines.append(f"SE {tr}/{te}: " + row(s) + f"; lesion/white {float(s['L'] / s['W']):.3f}")
    s = {k: float(spin_echo(v, *SCENE["t1"])) for k, v in T3.items()}
    lines.append("one line per TR, 1 x 1 x 5 mm, 4 ms: " + verdict((s, 5, 224 * 4e-3, 0), VOXEL_SNR))
    w, l = T3["W"], T3["L"]
    f = lambda tr, te: float(spin_echo(l, tr, te) - spin_echo(w, tr, te))
    pts = []
    for te in np.arange(0, 121, 2.0):
        if f(te + 20, te) < 0 < f(6000, te):
            tr = brentq(lambda x: f(x, te), te + 20, 6000)
            pts.append((te, tr))
    write_csv("ch16-zero.csv", ("te", "tr"), pts)
    d = dict(pts)
    lines.append("no contrast lesion/white: " + ", ".join(f"TE {t:.0f} TR {d[t]:.0f}" for t in (0, 20, 24, 30, 40, 60) if t in d))
    parts = [(1 - 2 * E(tr - te / 2, t[0]) + E(tr, t[0]), E(te, t[1]), t[2]) for t in (w, l) for tr, te in (SCENE["t1"],)]
    lines.append("factors recovery, decay, water: white {:.3f} {:.3f} {:.2f}; lesion {:.3f} {:.3f} {:.2f}".format(*parts[0], *parts[1]))
    lines.append("only one time changed: " + ", ".join(f"{a}/{b} {float(spin_echo(l, a, b) / spin_echo(w, a, b)):.2f}" for a, b in ((400, 23), (800, 60), (800, 100))))
    write_output(__file__, "a_weight", lines)


def b_time():
    lines = []
    for a, b in ("WG", "LW"):
        x, y = T3[a], T3[b]
        te = math.log(x[1] / y[1]) / (1 / y[1] - 1 / x[1])
        te2 = minimize_scalar(lambda t: -abs(x[2] * E(t, x[1]) - y[2] * E(t, y[1])), bounds=(1, 400), method="bounded").x
        lines.append(f"{a}: best TE equal water {te:.1f}, with water {te2:.1f} ms")
    trs = np.arange(60, 6001, 10.0)
    d = {k: np.array([spin_echo(v, tr, 10) for tr in trs]) for k, v in T3.items()}
    c = np.abs(d["W"] - d["G"]) / np.sqrt(trs / 1e3)
    one = abs(d["W"] - d["G"])
    early = trs < 1200
    lines.append(f"white-grey, TE 10: largest difference at TR {trs[early][one[early].argmax()]:.0f} ({one[early].max():.4f}); per root time at TR "
                 f"{trs[early][c[early].argmax()]:.0f} ({c[early].max():.4f}); sign changes at "
                 f"{trs[1:][np.diff(np.sign(d['W'] - d['G'])) != 0]}")
    write_csv("ch16-time.csv", ("tr", "d", "c"), [(t, q * 100, r * 100) for t, q, r in zip(trs, d["W"] - d["G"], np.sign(d["W"] - d["G"]) * c) if t <= 3000])
    w, g = T3["W"], T3["G"]
    eq = [(1 - E(t, w[0])) - (1 - E(t, g[0])) for t in trs]
    lines.append(f"equal water: best TR {trs[int(np.argmax(eq))]:.0f}, formula {math.log(g[0] / w[0]) / (1 / w[0] - 1 / g[0]):.0f}; per root time "
                 f"{trs[int(np.argmax(np.array(eq) / np.sqrt(trs)))]:.0f}")
    lines.append(f"slices in TR 4000 with a train of {TRAIN:.0f} ms and 30 ms rest: {int(4000 // 200)}; one slice only: share of time used {TRAIN / 4000:.3f}")
    t = 224 * 4e-3
    lines.append(f"noise unit: signal 1 has SNR {VOXEL_SNR * 5 * math.sqrt(t):.0f} for 5 mm3 and {t:.3f} s")
    write_output(__file__, "b_time", lines)


def c_invert():
    lines = [f"CSF 3 T: null at TR infinite {4300 * math.log(2):.0f}, TR 9000 {null_time(4300, 9000):.0f}, with train {null_time(4300, 9000, TRAIN):.0f}, "
             f"inversion 95 % {null_time(4300, 9000, TRAIN, .95):.0f} ms",
             f"fat 3 T: {380 * math.log(2):.0f}, 1.5 T {290 * math.log(2):.0f}, 0.55 T {190 * math.log(2):.0f}, 50 mT {130 * math.log(2):.0f} ms",
             f"CSF at 50 mT: TR 9000 {null_time(3700, 9000):.0f}, TR 6000 {null_time(3700, 6000):.0f} ms",
             "FLAIR (120 degree train, inversion 95 %): " + row({k: flair(v) for k, v in T3.items()}),
             "same without preparation, TR 9000: " + row({k: turbo(v, 9000) for k, v in T3.items()}),
             f"CSF left if the inversion is perfect but TI stays: {flair(T3['C'], q=1.0):.4f}; if 90 %: {flair(T3['C'], q=.9):.4f}",
             "STIR 3 T TR 4000 TI 263 TE 50: " + row({k: float(inversion(v, 4000, null_time(380, 4000, TRAIN), 50, TRAIN)) for k, v in T3.items()})]
    t = np.linspace(0, 4500, 226)
    write_csv("ch16-invert.csv", ("t", "W", "G", "C", "F"), [(x, *(1 - (1 + 1 - E(9000 - 2461 - TRAIN, T3[k][0])) * E(x, T3[k][0]) for k in "WGCF")) for x in t])
    write_output(__file__, "c_invert", lines)


def d_angle():
    tr = 10
    a = np.arange(.5, 60.1, .5)
    s = {k: spoiled(v, tr, a) for k, v in T3.items()}
    write_csv("ch16-angle.csv", ("a", "W", "G", "D"), [(x, *(1e2 * q for q in r)) for x, *r in zip(a, s["W"], s["G"], s["W"] - s["G"])])
    best = lambda f: minimize_scalar(lambda x: -f(x), bounds=(1, 60), method="bounded")
    diff = lambda x: float(spoiled(T3["W"], tr, x) - spoiled(T3["G"], tr, x))
    ew, eg = (math.degrees(math.acos(E(tr, T3[k][0]))) for k in "WG")
    b = best(diff)
    zero = brentq(diff, .5, b.x)
    same = {k: (T3[k][0], 1, 1.0) for k in "WG"}
    b1 = best(lambda x: float(spoiled(same["W"], tr, x) - spoiled(same["G"], tr, x)))
    lines = [f"TR 10: Ernst white {ew:.1f}, grey {eg:.1f}; best contrast {b.x:.1f} (equal water {b1.x:.1f}); zero at {zero:.1f}",
             f"signals at 4 deg: {spoiled(T3['W'], tr, 4):.4f} {spoiled(T3['G'], tr, 4):.4f}; at {ew:.1f}: {spoiled(T3['W'], tr, ew):.4f} {spoiled(T3['G'], tr, ew):.4f}; "
             f"at {b.x:.1f}: {spoiled(T3['W'], tr, b.x):.4f} {spoiled(T3['G'], tr, b.x):.4f}",
             f"contrast at Ernst / best: {diff(ew) / diff(b.x):.3f}; at 30 deg / best {diff(30) / diff(b.x):.3f}",
             f"small-angle rule: contrast 0 at half-angles tan2 -> formula {math.degrees(zero_angle(T3['W'], T3['G'], tr)):.1f}",
             f"50 mT, TR 20: best {best(lambda x: float(abs(spoiled(LOW['W'], 20, x) - spoiled(LOW['G'], 20, x)))).x:.1f}, "
             + row({k: spoiled(LOW[k], 20, 20) for k in "WG"}, "{:.4f}")]
    n = np.arange(0, 400)
    m = E(tr, 840) * math.cos(rad(b.x))
    lines.append(f"approach to steady state: factor {m:.4f} per pulse, {math.log(.01) / math.log(m):.0f} pulses to 1 %")
    write_output(__file__, "d_angle", lines)


def zero_angle(x, y, tr):
    """Angle at which two tissues are equal: the one with less water but shorter T1 wins above it."""
    ex, ey = E(tr, x[0]), E(tr, y[0])
    a, b = x[2] * (1 - ex), y[2] * (1 - ey)
    return math.acos((a - b) / (a * ey - b * ex))


def e_prepare():
    s = {k: prepared(v, MP["tr"], MP["start"], angle=MP["angle"], q=GOOD_INVERSION, te=0) for k, v in T3.items()}
    write_csv("ch16-prepared.csv", ("n", *"WGCF"), [(i + 1, *(100 * s[k][i] for k in "WGCF")) for i in range(0, 224, 3)])
    st = {k: float(spoiled(v, 7, MP["angle"])) for k, v in T3.items()}
    lines = [f"centre of k at {MP['start'] + 112 * 7:.0f} ms after inversion"]
    for i in (0, 112, 223):
        lines.append(f"line {i + 1}: " + row({k: v[i] for k, v in s.items()}, "{:.4f}"))
    lines.append("without preparation, steady state: " + row(st, "{:.4f}"))
    m = s["W"][112] - s["G"][112]
    lines.append(f"white-grey with {m:.4f}, without {st['W'] - st['G']:.4f}; best angle at TR 7 without: "
                 f"{max((float(spoiled(T3['W'], 7, x) - spoiled(T3['G'], 7, x)), x) for x in np.arange(2, 40, .5))}")
    for start in (16, 116, 316, 616):
        v = {k: float(prepared(t, 2300, start, angle=8, q=GOOD_INVERSION, te=0)[112]) for k, t in T3.items()}
        lines.append(f"centre at {start + 784} ms: " + row(v, "{:.4f}") + f"; W-G {v['W'] - v['G']:.4f}, part {(v['W'] - v['G']) / abs(v['W']):.2f}")
    c = {k: float(prepared(t, 2300, 900, angle=8, q=GOOD_INVERSION, te=0, lines=196)[0]) for k, t in T3.items()}
    lines.append("centre read first at 900 ms: " + row(c, "{:.4f}"))
    lines.append(f"decay constant of the train, white: {-7 / math.log(E(7, 840) * math.cos(rad(8))):.0f} ms; grey {-7 / math.log(E(7, 1330) * math.cos(rad(8))):.0f}")
    write_output(__file__, "e_prepare", lines)


def f_spoil():
    tr, a = 10, 20
    lines, rows = [], []
    ideal = {k: float(spoiled((T3[k][0], 1, 1), tr, a)) for k in "WGL"}
    real = lambda k, inc: rf_spoiled(T3[k][0], T3[k][1], tr, a, inc)[-1]
    for inc in (0, 50, 90, 117, 120, 150):
        lines.append(f"increment {inc}: " + "  ".join(f"{NAME[k]} {real(k, inc) / ideal[k]:.3f}" for k in "WGL"))
    s = {k: T3[k][2] * real(k, 0) for k in "WG"}
    s1 = {k: T3[k][2] * real(k, 117) for k in "WG"}
    s0 = {k: T3[k][2] * ideal[k] for k in "WG"}
    lines += [f"white {q['W']:.4f} grey {q['G']:.4f} difference {q['W'] - q['G']:+.4f} ({t})" for q, t in
              ((s0, "no transverse left"), (s, "gradient only"), (s1, "117"))]
    for inc in np.arange(0, 181, 1.5):
        rows.append((inc, *(real(k, inc) / ideal[k] for k in "WL")))
    write_csv("ch16-spoil.csv", ("p", "W", "L"), rows)
    for f in (117, 120, 60):
        lines.append(f"phase of paths with 1, 2, 3, 4 periods out and back, {f}: " + " ".join(str(-f * p * p % 360) for p in (1, 2, 3, 4)))
    lines.append("phases of the first pulses, 117: " + " ".join(f"{(117 * n * (n + 1) // 2) % 360}" for n in range(6)))
    write_output(__file__, "f_spoil", lines)


def spread(weights, n=64):
    """Half-height width, in pixels, of a point whose k lines (from -kmax to kmax) carry these weights."""
    k = (np.arange(len(weights)) + .5) / len(weights) - .5
    x = np.linspace(0, 4, 8001)
    p = np.abs(np.exp(2j * np.pi * np.outer(x, k)) @ weights)
    p /= p[0]
    return 2 * x[np.argmax(p < .5)]


def g_train():
    ideal = train(1e9, 1e9, [120] * 16, 10)
    lines = ["120 degrees, no decay: " + " ".join(f"{x:.3f}" for x in ideal[:8])]
    rows = []
    t80 = train(840, 70, [120] * 16, 10)
    p80 = train(840, 70, [180] * 16, 10)
    for i in range(16):
        rows.append((10 * (i + 1), p80[i], t80[i]))
    write_csv("ch16-train.csv", ("t", "p", "q"), rows)
    for k, v in T3.items():
        e = train(v[0], v[1], [120] * 16, 10)
        lines.append(f"{NAME[k]}: echo 10 with 180 {E(100, v[1]):.3f}, with 120 {e[9]:.3f}; apparent T2 echoes 4 to 16 {-120 / math.log(e[15] / e[3]):.0f} ms")
    lines.append(f"pulse energy 120 against 180: {(120 / 180) ** 2:.3f}")
    one, turbo_ = 224 * 4.0, 14 * 4.0
    lines.append(f"T2 image one line per TR {one / 60:.1f} min, train of 16 {turbo_ / 60:.2f} min")
    x = np.abs(np.linspace(-1, 1, 512))
    for t2 in (40, 70, 120):
        lines.append(f"centre first, 16 echoes of 10 ms, T2 {t2}: point width {spread(E(10 + 150 * x, t2)):.2f} px (constant weights {spread(np.ones(512)):.2f})")
    y = np.linspace(-1, 1, 512)
    lines.append(f"lines in order, 16 echoes, T2 70: {spread(E(80 * (1 + y), 70)):.2f} px; 32 echoes centre first T2 70: {spread(E(10 + 310 * x, 70)):.2f}")
    write_output(__file__, "g_train", lines)


def h_fat():
    lines = [f"shift 3 T {FAT3:.0f} Hz, 1.5 T {FAT3 / 2:.0f}, 50 mT {FATLOW:.2f} Hz",
             f"opposed and in phase: 3 T {500 / FAT3:.2f} {1000 / FAT3:.2f} ms; 1.5 T {1000 / FAT3:.2f} {2000 / FAT3:.2f}; 50 mT {500 / FATLOW:.0f} {1000 / FATLOW:.0f} ms",
             f"water pulse pair 3 T, gap {500 / FAT3:.2f} ms; 50 mT {500 / FATLOW:.0f} ms",
             f"allowed deviation of the bench magnet {read('ch20', 'bench_required_deviation'):.0f} ppm = "
             f"{read('ch20', 'bench_required_deviation') * GBAR * .05 * 1e-6:.0f} Hz = {read('ch20', 'bench_required_deviation') / 3.4:.0f} shifts",
             f"clinical {read('ch20', 'clinical_required_deviation_40cm')} ppm in 40 cm: as large as the shift itself",
             f"fat 3 T after a perfect saturation of the main peaks: {FAT_LEFT:.3f} of its signal; pulse 90 +- 10 % leaves cos {math.cos(rad(81)):.3f}",
             f"lesion with contrast agent has the T1 of fat at {(1 / .380 - 1 / 1.3) / 4.97:.2f} mM (3 T)"]
    f = np.linspace(-700, 300, 501)
    g = lambda c, w: np.exp(-((f - c) / w) ** 2 / 2)
    write_csv("ch16-fat.csv", ("f", "w", "l"), [(x, a, b) for x, a, b in zip(f, g(0, 25), .75 * g(-FAT3, 30) + .08 * g(75, 30))])
    # two-echo separation of a pixel, by hand
    w, q = .6, .3
    lines.append(f"pixel water {w}, fat {q}: in phase {w + q:.1f}, opposed {w - q:.1f}")
    write_output(__file__, "h_fat", lines)


def bleed(te, b0=3.0, radius=1.0, chi=2e-6, spin=False, step=.1, half=8.0, thick=5.0):
    """Relative signal of 1 mm pixels around a small sphere; slice along z = B0."""
    x = np.arange(-half, half, step) + step / 2
    z = np.arange(-thick / 2, thick / 2, step) + step / 2
    r2 = np.add.outer(x ** 2, x ** 2)
    img = np.zeros(r2.shape, complex)
    for h in z:
        r = np.sqrt(r2 + h * h)
        df = GBAR * b0 * chi / 3 * (radius / np.maximum(r, radius)) ** 3 * (3 * (h / np.maximum(r, 1e-9)) ** 2 - 1)
        img += np.where(r < radius, 0, np.exp(-2j * np.pi * df * (0 if spin else te) / 1e3))
    n = round(1 / step)
    m = len(x) // n
    return np.abs(img.reshape(m, n, m, n).mean((1, 3)) / len(z))


def i_star():
    lines = []
    for b0, te, spin in ((3, 5, 0), (3, 10, 0), (3, 20, 0), (3, 40, 0), (3, 20, 1), (.05, 20, 0), (1.5, 20, 0), (1.5, 40, 0)):
        s = bleed(te, b0, spin=bool(spin))
        lines.append(f"B0 {b0} TE {te} {'spin' if spin else 'gradient'} echo: pixels below 80 %: {int((s < .8).sum())}, smallest {s.min():.2f}")
    for name, a in (("ge5", (5,)), ("ge20", (20,)), ("ge40", (40,)), ("se", (20, 3.0, 1.0, 2e-6, True))):
        write_png(f"ch16-im-bleed-{name}.png", bleed(*a), 12)
    lines.append(f"edge of the sphere at the pole: {GBAR * 3 * 2e-6 / 3 * 2:.0f} Hz at 3 T, {GBAR * .05 * 2e-6 / 3 * 2:.1f} Hz at 50 mT")
    for te in (20, 30, 46, 70):
        lines.append(f"change of 1 /s in 1/T2*, TE {te}: {100 * te / 1e3 * E(te, 46):.2f} % of the starting signal")
    lines.append(f"EPI: half of the reading {read('ch15', 'head_epi_readout_time') * 5e2:.1f} ms")
    lines.append(f"T2* 46 with T2 70: extra rate {1e3 / 46 - 1e3 / 70:.1f} /s")
    write_output(__file__, "i_star", lines)


# ------------------------------------------------------------ pictures
def head(n=112, fine=4):
    """Shares of W, G, C, F, L in every pixel of a drawn head, 2 mm pixels; row 0 at the bottom."""
    m = n * fine
    x = (np.arange(m) + .5) / m * 2 - 1
    x, y = np.meshgrid(x, x)
    r = np.hypot(x / .80, y / .94)
    p = np.arctan2(y, x)
    lab = np.full(x.shape, -1)
    lab[r < 1] = 3
    lab[r < .93] = -1                                   # skull: no signal
    lab[r < .86] = 2
    fold = .74 + .055 * np.sin(17 * p) + .02 * np.sin(29 * p + 1)
    lab[r < fold + .075] = 1
    lab[(r < fold - .06)] = 0
    for s in (-1, 1):
        u, v = x * s, y
        lab[np.hypot((u - .30) / .11, (v + .02) / .16) < 1] = 1
        lab[np.hypot((u - .11 - .10 * (v - .1) ** 2) / .065, (v - .12) / .33) < 1] = 2
    lab[np.hypot((x - .335) / .13, (y - .32) / .15) < 1] = 4
    return np.stack([(lab == i).reshape(n, fine, n, fine).mean((1, 3)) for i in range(5)])


def picture(signals, snr, seed, top=None):
    s = np.tensordot(np.array([float(signals[k]) for k in "WGCFL"]), head(), 1)
    rng = np.random.default_rng(seed)
    v = np.abs(s + (rng.normal(size=s.shape) + 1j * rng.normal(size=s.shape)) / snr)
    return np.clip(v / (top or 1.05 * max(signals[k] for k in "WGL")), 0, 1)


def write_png(name, v, zoom=4):
    """Grey picture for a figure -> diagrams/data/<name>; row 0 of v is the bottom, v from 0 to 1."""
    g = np.clip(np.round(v[::-1] * 244 + 11), 11, 255).astype(np.uint8).repeat(zoom, 0).repeat(zoom, 1)
    raw = b"".join(b"\0" + r.tobytes() for r in g)
    part = lambda tag, d: struct.pack(">I", len(d)) + tag + d + struct.pack(">I", zlib.crc32(tag + d))
    data = (b"\x89PNG\r\n\x1a\n" + part(b"IHDR", struct.pack(">IIBBBBB", g.shape[1], g.shape[0], 8, 0, 0, 0, 0))
            + part(b"IDAT", zlib.compress(raw, 9)) + part(b"IEND", b""))
    path = os.path.join(os.path.dirname(os.path.dirname(HERE)), "diagrams", "data", name)
    if not os.path.exists(path) or open(path, "rb").read() != data:
        with open(path, "wb") as f:
            f.write(data)


def tubes(signals, snr, seed, n=64):
    x = (np.arange(n * 4) + .5) / n / 4 * 2 - 1
    x, y = np.meshgrid(x, x)
    s = np.zeros(x.shape)
    for k, (cx, cy) in zip("WGLCF", ((.55, .5), (0, .5), (-.55, .5), (.28, -.4), (-.28, -.4))):
        s[np.hypot(x - cx, y - cy) < .22] = signals[k]
    s = s.reshape(n, 4, n, 4).mean((1, 3))
    rng = np.random.default_rng(seed)
    v = np.abs(s + (rng.normal(size=s.shape) + 1j * rng.normal(size=s.shape)) / snr)
    return np.clip(v / 1.05 / max(signals.values()), 0, 1)


# ------------------------------------------------------------ the answer
def b1rms():
    ex, re = read("ch14", "clinic_excitation_energy"), read("ch14", "clinic_refocusing_energy_verse")
    inv = pulses.energy(*pulses.slr("inversion", math.pi, 4, 4e-3))    # the SLR inversion of chapter 14
    return {"t2": math.sqrt(20 * (ex + 16 * re) / 4000), "flair": math.sqrt(20 * (ex + 16 * re + inv + ex * 2 / 10) / 9000)}


def sensitivity():
    """What the answer at 3 T rests on: white-grey in the first sequence, lesion-white in the second."""
    out = []
    keep = dict(T3)
    for name, change, unit in (("base", {}, 65), ("unit 45", {}, 45), ("unit 40", {}, 40), ("white T1 1000", {"W": (1000, 70, .70)}, 65),
                               ("white T2 110", {"W": (840, 110, .70)}, 65), ("lesion T2 90 water .75", {"L": (1300, 90, .75)}, 65)):
        T3.update(change)
        p = clinic_protocol()
        a, b = (judge(*p[n][:3], unit) for n in ("mprage", "flair"))
        out.append(f"{name}: MPRAGE white-grey {a['WG'][0]:.1f} sd {100 * a['WG'][1]:.0f} %; FLAIR lesion-white {b['LW'][0]:.1f} sd {100 * b['LW'][1]:.0f} %")
        T3.clear()
        T3.update(keep)
    return out


def j_answer():
    p = clinic_protocol()
    lines = []
    for name, q in p.items():
        lines.append(f"{name}, {q[3]:.0f} s: " + row(q[0], "{:.4f}"))
        lines.append("  " + verdict(q, VOXEL_SNR))
    total = sum(q[3] for q in p.values())
    for n in ("t2", "se"):
        z = p[n][0] if n in p else {k: float(spin_echo(v, *SCENE["t1"])) for k, v in T3.items()}
        lines.append(f"{n}: mixture of CSF and white that equals the lesion: {(z['L'] - z['W']) / (z['C'] - z['W']):.2f} CSF")
    lines.append(f"total {total:.0f} s = {total / 60:.2f} min")
    for unit in (28, 227):
        lines.append(f"unit {unit}: " + ", ".join(f"{n} {' '.join(separated(judge(*q[:3], unit), q[0])) or 'none'}" for n, q in p.items()))
    lines.append("B1rms: " + ", ".join(f"{k} {v:.2f} uT" for k, v in b1rms().items()) + f"; criterion {read('ch14', 'clinic_b1rms_criterion') * 1e6:.1f}")
    w = flair(T3["W"])
    lines.append("other lesions in FLAIR, over white: " + ", ".join(f"T1 {a} T2 {b}: {flair((a, b, .82)) / w:.2f}" for a, b in ((1066, 105), (1300, 120), (1578, 170), (2500, 400), (4000, 1500))))
    s, vol, reading, t = b = bench_stir()
    lines.append(f"bench STIR, {t:.0f} s, reading {reading:.1f} s, null of fat {null_time(130, 1200, 165):.1f}: " + row(s))
    lines.append("  " + verdict(b, BENCH_SNR))
    lines.append("  without inversion: " + row(bench_plain()[0]) + "\n  " + verdict(bench_plain(), BENCH_SNR))
    for name, v in (("with inversion", b), ("without", bench_plain())):
        lines.append(f"  lesson pair not asked, lesion-grey {name}: {abs(v[0]['L'] - v[0]['G']) * BENCH_SNR * v[1] * math.sqrt(v[2]):.1f} sd")
    for q in (.9, .78):
        lines.append(f"  inversion {q}: " + row(bench_stir(q=q)[0]) + verdict(bench_stir(q=q), BENCH_SNR).replace("\n   ", ""))
    lines += sensitivity()
    for unit in (.4, .5, .7):
        lines.append(f"  unit {unit}: " + verdict(b, unit).replace("\n   ", ""))
    copy = {k: abs(float(inversion(v, 9000, TI_FLAIR, 100, TRAIN, .95))) for k, v in LOW.items()}
    lines.append("clinical FLAIR times on the bench: " + row(copy))
    mp = {k: abs(prepared(v, 2300, 116, angle=8, t2star=7.1)[112]) for k, v in LOW.items()}
    lines.append("clinical MPRAGE times on the bench: " + row(mp, "{:.4f}"))
    copy2 = {k: float(spin_echo(v, 4000, 100)) for k, v in LOW.items()}
    lines.append("clinical T2 times on the bench: " + row(copy2) + f"; W/G {copy2['W'] / copy2['G']:.2f} = water ratio {.7 / .82:.2f}")
    v = {k: float(inversion(t, 9000, 2380, 100, TRAIN, .95)) for k, t in T15.items()}
    lines.append("clinical FLAIR times at 1.5 T: " + row(v) + f"; null there {null_time(4300, 9000, TRAIN, .95):.0f}")
    se = {k: spin_echo(t, 800, 23) for k, t in T15.items()}
    lines.append("SE 800/23 at 1.5 T: " + row(se))
    write_output(__file__, "j_answer", lines)
    snr = lambda q, u: u * q[1] * math.sqrt(q[2])
    for i, (n, q) in enumerate(p.items()):
        write_png(f"ch16-im-{n}.png", picture(q[0], snr(q, VOXEL_SNR), i, top=.45 if n == "t2" else None))
    s1 = {k: float(spin_echo(v, *SCENE["t1"])) for k, v in T3.items()}
    write_png("ch16-im-se.png", picture(s1, VOXEL_SNR * 5 * math.sqrt(.9), 9))
    write_png("ch16-im-bench.png", tubes(s, snr(b, BENCH_SNR), 11), 6)
    write_png("ch16-im-bench-t2.png", tubes(copy2, snr(b, BENCH_SNR), 12), 6)
    return p, b


def k_balanced():
    lines, tr = [], 5.0
    c = lambda t1, t2: math.degrees(math.acos((t1 / t2 - 1) / (t1 / t2 + 1)))
    for k, v in T3.items():
        lines.append(f"{NAME[k]}: T2/T1 {v[1] / v[0]:.3f}, best angle {c(v[0], v[1]):.0f}, signal at 45: {balanced(v, tr, 45):.3f}, top 0.5 sqrt(T2/T1) M0 {v[2] / 2 * math.sqrt(v[1] / v[0]):.3f}")
    lines.append("50 mT, TR 10, 60 deg: " + row({k: balanced(v, 10, 60) for k, v in LOW.items()}))
    lines.append(f"band spacing: TR 5 {1e3 / tr:.0f} Hz, TR 10 {100} Hz; white at the band {balanced(T3['W'], tr, 45, 100):.3f}, at 60 Hz {balanced(T3['W'], tr, 45, 60):.3f}")
    f = np.linspace(-250, 250, 251)
    rows = [(x, balanced(T3["W"], tr, 45, x), balanced(T3["W"], tr, 45, x, alternate=False)) for x in f]
    write_csv("ch16-balanced.csv", ("f", "a", "b"), rows)
    y = np.array(rows)
    m = np.maximum(y[:, 1], y[:, 2])
    lines.append(f"largest of two: lowest {m.min():.3f} against {y[:, 1].max():.3f}; one image lowest {y[:, 1].min():.3f}")
    lines.append(f"spoiled, same TR, best angle: white {max(float(spoiled(T3['W'], tr, a)) for a in range(1, 40)):.3f}; CSF {max(float(spoiled(T3['C'], tr, a)) for a in range(1, 40)):.3f}")
    write_output(__file__, "k_balanced", lines)


# [start: agent]
def with_agent(tissue, conc, r1, r2):
    """conc in mmol/L, relaxivities in L/(mmol s)."""
    t1, t2, water = tissue
    return 1e3 / (1e3 / t1 + r1 * conc), 1e3 / (1e3 / t2 + r2 * conc), water
# [end: agent]


R1, R2 = 4.97, 6.0      # gadobutrol, plasma, 37 C, 3 T [r1: Szomolanyi 2019]; r2: A-328


def l_agent():
    lines = []
    for c in (0, .1, .2, .5, 1, 5, 20):
        t = with_agent(T3["L"], c, R1, R2)
        s = spin_echo(t, 500, 10)
        m = prepared(t, 2300, 116, angle=8, q=GOOD_INVERSION, t2star=1e9)[112]
        lines.append(f"C {c}: T1 {t[0]:.0f}, T2 {t[1]:.0f}; SE 500/10 {float(s):.3f}; MPRAGE {m:.4f}")
    lines.append(f"white, SE 500/10 {float(spin_echo(T3['W'], 500, 10)):.3f}")
    c = np.concatenate([np.arange(0, 2, .05), np.arange(2, 40.1, .5)])
    g = np.array([float(spin_echo(with_agent(T3["L"], x, R1, R2), 500, 10)) for x in c])
    lines.append(f"largest signal SE 500/10 at {c[g.argmax()]:.1f} mM ({g.max():.3f}); at 20 mM {g[np.abs(c - 20).argmin()]:.3f}")
    low = LOW["L"]
    for x, r in ((.2, 5.2),):
        t = with_agent(low, x, r, 6)
        lines.append(f"50 mT with r1 {r} (value at 0.55 T), {x} mM: T1 {low[0]} to {t[0]:.0f} ms, rate x {low[0] / t[0]:.2f}; 3 T rate x {1300 / with_agent(T3['L'], x, R1, R2)[0]:.2f}")
    lines.append(f"C that doubles the rate: 3 T {1 / 1.3 / R1:.3f} mM, 50 mT {1 / .5 / 5.2:.3f} mM")
    lines.append(f"gadoquatrane: per molecule 41 over 4 = {41 / 4:.1f} per Gd; dose x relaxivity {.04 * 41 / 4:.3f}; gadobutrol {.1 * 4.97:.3f}; gadopiclenol {.05 * 11.6:.3f}")
    blood = 3.47
    lines.append(f"r1 in blood {blood}: factor {blood / R1:.2f}")
    write_csv("ch16-agent.csv", ("c", "s", "w"), [(x, a, float(spin_echo(T3["W"], 500, 10))) for x, a in zip(c, g) if x <= 20])
    write_output(__file__, "l_agent", lines)


def new_pair():
    trs = np.arange(20, 3000, 5.0)
    d = (1 - E(trs, 600)) - (1 - E(trs, 900))
    a = np.arange(1, 60, .1)
    e = spoiled((600, 1, 1), 10, a) - spoiled((900, 1, 1), 10, a)
    return f"TR per root time {trs[(d / np.sqrt(trs)).argmax()]:.0f}, angle {a[e.argmax()]:.1f}"


def x_exercises():
    lines = [f"SE 600/15 at 3 T: " + row({k: spin_echo(v, 600, 15) for k, v in T3.items()}),
             f"best TE T2 60 and 100: {math.log(100 / 60) / (1 / 60 - 1 / 100):.1f}",
             f"CSF null TR 6000: {null_time(4300, 6000):.0f}; approximated {4300 * (math.log(2) - math.log(1 + E(6000, 4300))):.0f}",
             f"fat null 1.5 T: {290 * math.log(2):.0f}; 7 T {580 * math.log(2):.0f}",
             "CSF at TI 2380 in TR 9000 when the null is for TR infinite 2981: "
             f"{float(inversion((4300, 1e9, 1), 9000, 2981, 0)):.3f}",
             f"Ernst TR 5 T1 840: {math.degrees(math.acos(E(5, 840))):.1f}; TR 600: {math.degrees(math.acos(E(600, 840))):.1f}",
             "MPRAGE lesson: SNR unit " + f"{VOXEL_SNR * 1.25 * math.sqrt(224 * 120 * 4e-3):.0f}",
             f"bench: 3 averages, white-grey {judge(*bench_stir(averages=3)[:3], BENCH_SNR)['WG'][0]:.1f}; volume x1.25: "
             f"{1.25 * judge(*bench_stir(averages=3)[:3], BENCH_SNR)['WG'][0]:.1f}",
             "bench STIR TI 200: " + row(bench_stir(ti=200)[0]),
             f"new pair 600/50 and 900/70: TE {math.log(70 / 50) / (1 / 50 - 1 / 70):.1f}, TI {600 * math.log(2):.0f}, "
             f"Ernst TR 10 {math.degrees(math.acos(E(10, 600))):.1f} {math.degrees(math.acos(E(10, 900))):.1f}, "
             f"TR once {math.log(1.5) / (1 / 600 - 1 / 900):.0f}, " + new_pair(),
             "two lesions SE 4000/100, T2 120 and 105: " + f"{float(spin_echo((1300, 120, .82), 4000, 100)):.3f} {float(spin_echo((1070, 105, .82), 4000, 100)):.3f}"]
    for v, unit in (((T3["W"], T3["G"]), 0),):
        for tr in (2000, 4000):
            lines.append(f"TSE TR {tr}: CSF {turbo(T3['C'], tr):.3f} white {turbo(T3['W'], tr):.3f} lesion {turbo(T3['L'], tr):.3f}")
    for v in (0.9, .8):
        lines.append(f"B1 x{v}: FLAIR lesion/white {flair(T3['L'], angle=120 * v) / flair(T3['W'], angle=120 * v):.2f}; bench fat with inversion {v}: "
                     f"{abs(float(inversion(LOW['F'], 1200, 90, 10, 165, -math.cos(math.pi * v)))):.3f}")
    write_output(__file__, "x_exercises", lines)


def own(kind, *v):
    f = {"se": lambda t: spin_echo(t, *v), "ir": lambda t: inversion(t, *v, 170), "gre": lambda t: spoiled(t, v[0], v[1], v[2], 50)}[kind]
    print(row({k: f(t) for k, t in T3.items()}))


def main():
    if len(sys.argv) > 1:
        return own(sys.argv[1], *map(float, sys.argv[2:]))
    for f in (a_weight, b_time, c_invert, d_angle, e_prepare, f_spoil, g_train, h_fat, i_star, k_balanced, l_agent, x_exercises):
        f()
        print()
    p, b = j_answer()
    src = dict(tag="computed", source="companion/ch16/contrast.py", retrieved="2026-12-24")
    out = {}
    times = {"mprage": {"tr": 2.3, "te": .003, "ti_to_centre": .9, "angle": 8, "echo_spacing": .007, "lines_per_inversion": 224, "partitions": 120},
             "flair": {"tr": 9, "te": .1, "ti": TI_FLAIR / 1e3, "echo_spacing": .01, "echoes": 16, "angle": 120},
             "t2": {"tr": 4, "te": .1, "echo_spacing": .01, "echoes": 16, "angle": 120},
             "gre": {"tr": .6, "te": .02, "angle": 60}}
    bench = {"tr": 1.2, "te": .01, "ti": .09, "echo_spacing": .01, "echoes": 16, "averages": 6}
    times["mprage"].update(first_pulse=.116, readout=.004, voxel=1.25, field_of_view=.224)
    times["flair"].update(slices=20, shots=14, train_time=TRAIN / 1e3, readout=.004, voxel=5.0, lines=224)
    times["t2"].update(slices=20, shots=14, train_time=TRAIN / 1e3, readout=.004, voxel=5.0, lines=224)
    times["gre"].update(slices=20, readout=.008, voxel=5.0, lines=224)
    bench.update(readout=BENCH_READ, gradient=BENCH["gradient"], voxel=BENCH["volume"], lines=BENCH["lines"])
    units = {"angle": "degree", "voxel": "mm^3", "gradient": "T/m", "field_of_view": "m"}
    counts = ("echoes", "averages", "partitions", "lines_per_inversion", "slices", "shots", "lines")
    unit = lambda k: units.get(k, "" if k in counts else "s")
    for prefix, prot, q in [("clinic_" + n, times[n], p[n]) for n in p] + [("bench_stir", bench, b)]:
        for k, v in prot.items():
            out[f"{prefix}_{k}"] = dict(value=v, unit=unit(k), note="protocol of chapter 16", **src)
        out[f"{prefix}_scan_time"] = dict(value=round(q[3], 1), unit="s", note="measurement only, without setup", **src)
        for k, v in q[0].items():
            out[f"{prefix}_signal_{NAME[k].lower()}"] = dict(value=round(float(v), 5), unit="", note="share of pure water after 90 degrees", **src)
    out["clinic_snr_unit"] = dict(value=VOXEL_SNR, unit="", note="signal over noise of pure water, 1 mm3, 1 s of reading, 3 T, 12 channels, cortex (A-323)", **src)
    out["bench_snr_unit"] = dict(value=BENCH_SNR, unit="", note="the same, 50 mT, 15 cm solenoid, thermal limit (A-324)", **src)
    out["clinic_inversion_quality"] = dict(value=GOOD_INVERSION, unit="", note="size of Mz after the pulse over its size before (A-326)", **src)
    out["rf_spoil_increment"] = dict(value=117, unit="degree", note="phase of pulse n is increment n(n+1)/2", **src)
    publish("ch16", out)


if __name__ == "__main__":
    main()
