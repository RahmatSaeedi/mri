"""Chapter 74: from a clinical question to a set of images, and from there to demands on the machine.

    python companion/ch74/clinic.py          all numbers and all data of the figures
Every picture is calculated. No number here is a limit for a person.
"""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import itertools
import math
import sys
from functools import lru_cache

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bookdata import publish, read, write_csv, write_output  # noqa: E402
from ch16 import contrast as C                               # noqa: E402

HZ_PER_PPM = 127.7                  # 3 T
# T1, T2 (ms), water, D (um2/ms), T2* (ms)
WHITE = (840, 70, .70, .70, 46)
FLUID = (4300, 2000, 1.0, 3.0, 1000)
EXAMPLE = {"F": (900, 80, .72, .45, 48),        # fresh lack of blood: less diffusion
           "W": (1300, 180, .84, 1.20, 75),     # more water between the cells
           "B": (1000, 80, .75, .45, 10)}       # early blood, worst case: like F in all but T2*
RANGE = {"F": ((840, 1100), (70, 100), (.70, .76), (.35, .55), (46, 60)),
         "W": ((1100, 1700), (110, 200), (.78, .88), (1.1, 1.8), (55, 90)),
         "B": ((840, 1300), (40, 100), (.70, .82), (.35, .70), (5, 15))}
SCATTER = ((800, 880), (66, 74), (.68, .72), (.65, .75), (42, 50))       # ordinary scatter of healthy white matter
FILL = (.15, .80)                               # P: share of the voxel filled by fluid
TIME = {"T2": 56.0, "FLAIR": 126.0, "GRE": 134.4, "DWI": 56.0}      # s
LIMIT = 330.0                                   # s, the person of the exercise can lie still
DW = {"te": 90.0, "tr": 4000.0, "b": 1.0, "volume": 20.0, "lines": 56, "read": .391e-3, "shots": 12, "pixel": 2.0}
CHANNEL = ("T2", "FLAIR", "b0", "b1000", "GRE", "D")
SERIES = {"T2": (0,), "FLAIR": (1,), "GRE": (4,), "DWI": (2, 3, 5)}
PAIRS = ["".join(p) for p in itertools.combinations("HFWBP", 2)]


@lru_cache(None)
def echo(t1, t2):
    return C.echo_part((t1, t2, 1.0), 120, 10)


def signals(p):
    """T2, FLAIR, b = 0, b = 1000, GRE signal of one tissue, in units of pure water."""
    t1, t2, w, d, star = p
    e = echo(int(round(t1, -1)), int(round(t2)))
    b0 = w * (1 - math.exp(-DW["tr"] / t1)) * math.exp(-DW["te"] / t2)
    return np.array([w * (1 - math.exp(-(4000 - C.TRAIN) / t1)) * e,
                     abs(float(C.inversion((t1, t2, w), 9000, C.TI_FLAIR, 0, C.TRAIN, C.GOOD_INVERSION))) * e,
                     b0, b0 * math.exp(-DW["b"] * d),
                     float(C.spoiled((t1, t2, w), 600, 60, 20, star))])


def filled(f):
    """Fluid fills the share f of the voxel, healthy white matter the rest."""
    return f * signals(FLUID) + (1 - f) * signals(WHITE)


def ratios(unit=C.VOXEL_SNR):
    """Signal-to-noise ratio of pure water in the five pictures."""
    thin = unit * 5
    shot = unit * DW["volume"] * math.sqrt(DW["lines"] * DW["read"])
    return np.array([thin * math.sqrt(224 * .004)] * 2 + [shot, shot * math.sqrt(DW["shots"]), thin * math.sqrt(224 * .008)])


# [start: judge]
def with_map(s, snr):
    """Add the diffusion coefficient; return values and their standard deviations."""
    s = np.atleast_2d(s)
    d = np.log(s[:, 2] / s[:, 3]) / DW["b"]
    sd = np.hypot(1 / (s[:, 2] * snr[2]), 1 / (s[:, 3] * snr[3])) / DW["b"]
    return np.c_[s, d], np.c_[np.tile(1 / snr, (len(s), 1)), sd]


def margin(first, second, channels):
    """Smallest margin between two groups; 1 is the limit (5 sd and 10 %)."""
    (a, sa), (b, sb) = first, second
    best = np.zeros((len(a), len(b)))
    for i in channels:
        gap = np.abs(a[:, None, i] - b[None, :, i])
        noise = np.maximum(sa[:, None, i], sb[None, :, i])
        size = np.maximum(a[:, None, i], b[None, :, i])
        best = np.maximum(best, np.minimum(gap / noise / 5, gap / size / .10))
    return best.min()
# [end: judge]


def groups(unit=C.VOXEL_SNR, count=1200, ranges=None, healthy=None, fill=FILL):
    rng = np.random.default_rng(74)
    snr = ratios(unit)
    out = {"H": with_map(signals(WHITE), snr)}
    ranges = dict(ranges or RANGE)
    if healthy:
        ranges["H"] = healthy
    for k, r in ranges.items():
        pts = list(itertools.product(*r)) + [tuple(rng.uniform(*q) for q in r) for _ in range(count)]
        out[k] = with_map(np.array([signals(p) for p in pts]), snr)
    out["P"] = with_map(np.array([filled(f) for f in np.linspace(*fill, 150)]), snr)
    return out


def table(gr, keep):
    """Margin of every pair over the drawn members of the groups (from above: a finer search can only lower it)."""
    ch = [c for k in keep for c in SERIES[k]]
    return {p: margin(gr[p[0]], gr[p[1]], ch) for p in PAIRS}


def refined(keep, unit=C.VOXEL_SNR, ranges=None, healthy=None, fill=FILL, count=300, below=2.6, tries=20):
    """As table(), but pairs near the limit are searched further around their closest members."""
    ranges = dict(ranges or RANGE)
    gr = groups(unit, count, ranges, healthy, fill)
    ch, snr, rng = [c for k in keep for c in SERIES[k]], ratios(unit), np.random.default_rng(7)
    ranges["H"] = healthy or tuple((v, v) for v in WHITE)
    ranges["P"] = (fill,)
    t = table(gr, keep)

    def search(pair):
        lim = [np.array(ranges[k], float) for k in pair]
        make = lambda k, u: filled(u[0]) if k == "P" else signals(u)
        best, at = np.inf, None
        for step in np.r_[np.ones(3), np.geomspace(.6, .02, 15)]:
            found = []
            for _ in range(tries):
                u = [np.clip((m if at is None else a) + step * (l[:, 1] - l[:, 0]) * rng.uniform(-1, 1, len(l)), l[:, 0], l[:, 1])
                     for l, m, a in zip(lim, [l.mean(1) for l in lim], at or lim)]
                found.append((margin(*(with_map(make(k, v), snr) for k, v in zip(pair, u)), ch), u))
            m, u = min(found, key=lambda q: q[0])
            if m < best:
                best, at = m, u
        return best
    return {p: min(v, search(p)) if 0.02 < v < below else v for p, v in t.items()}


# ------------------------------------------------------------- small spots
def tail(z):
    return .5 * math.erfc(z / math.sqrt(2))


def quantile(p):
    lo, hi = 0.0, 12.0
    for _ in range(80):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if tail(mid) > p else (lo, mid)
    return lo


# [start: ball]
def shares(diameter, pixel, thick, shift=(0, 0, 0), fine=24):
    """Share of every voxel that a ball fills: exact chord along the slice axis, summed over the pixel."""
    n = int(diameter / pixel / 2 + 2)
    k = int(diameter / thick / 2 + 2)
    g = (np.arange(fine) + .5) / fine - .5
    x = (np.arange(-n, n + 1)[:, None] + g).ravel() * pixel
    r2 = (x[:, None] - shift[0]) ** 2 + (x[None, :] - shift[1]) ** 2
    half = np.sqrt(np.maximum(diameter ** 2 / 4 - r2, 0))
    a = 2 * n + 1
    out = []
    for m in range(-k, k + 1):
        low, high = (m - .5) * thick - shift[2], (m + .5) * thick - shift[2]
        inside = np.maximum(np.minimum(half, high) - np.maximum(-half, low), 0) / thick
        out.append(inside.reshape(a, fine, a, fine).mean((1, 3)))
    return np.stack(out, 2)
# [end: ball]


def detect(diameter, cnr, pixel, thick):
    """Ideal ratio of a ball of known place, centred on a pixel: worst of mid-slice and slice border."""
    return cnr * min(energy(diameter, pixel, thick, (0, 0, s)) for s in (0, thick / 2))


def energy(diameter, pixel, thick, shift):
    return math.sqrt((shares(diameter, pixel, thick, shift) ** 2).sum())


def smallest(cnr, pixel, thick, need=5.0, corner=0.0):
    lo, hi = .2, 30.0
    for _ in range(16):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if cnr * min(energy(mid, pixel, thick, (corner * pixel, corner * pixel, s))
                                         for s in (0, thick / 2)) < need else (lo, mid)
    return hi


# ------------------------------------------------------------- counting people
def after(prior, sens, spec):
    """Probability of disease after a positive and after a negative result."""
    return (prior * sens / (prior * sens + (1 - prior) * (1 - spec)),
            prior * (1 - sens) / (prior * (1 - sens) + (1 - prior) * spec))


# ------------------------------------------------------------- pictures
def head_picture(channel, spot, n=224, seed=1, bend=0.0):
    """One picture of the drawn head; spot = signals of the lesion."""
    h = C.head(n, 4)
    tis = {"W": WHITE, "G": (1330, 90, .82, .80, 47), "C": FLUID, "F": (380, 68, .90, .1, 40)}
    v = np.array([signals(tis[k])[channel] for k in "WGCF"] + [spot[channel]])
    if channel in (2, 3):
        v[3] *= C.FAT_LEFT
    s = np.tensordot(v, h, 1)
    if bend:                                    # shift along the vertical direction, strongest near the front
        fine = 16
        y = (np.arange(n * fine) + .5) / fine - .5
        x = np.linspace(-1, 1, n)
        out = np.zeros_like(s)
        s = np.stack([np.interp(y, np.arange(n), c) for c in s.T], 1) / fine
        for j in range(n):
            move = bend * np.exp(-((x[j] - .05) / .40) ** 2) * np.exp(-((y / n - .93) / .14) ** 2)
            to = y + move
            lo = np.floor(to).astype(int)
            w = to - lo
            for q, a in ((lo, 1 - w), (lo + 1, w)):
                ok = (q >= 0) & (q < n)
                np.add.at(out[:, j], q[ok], (a * s[:, j])[ok])
        s = out
    rng = np.random.default_rng(seed)
    sd = 1 / ratios()[channel]
    return np.abs(s + sd * (rng.normal(size=s.shape) + 1j * rng.normal(size=s.shape)))


def show(name, v, top, zoom):
    C.write_png(name, np.clip(v / top, 0, 1), zoom)


def scene():
    s = signals(EXAMPLE["W"])
    for ch, name, top in ((0, "t2", .52), (1, "flair", .34), (4, "gre", .36)):
        show(f"ch74-head-{name}.png", head_picture(ch, s, seed=ch + 1), top, 2)
    bend = 150 / phase_bandwidth()
    b0 = head_picture(2, s, 112, 11, bend)
    b1 = head_picture(3, s, 112, 12, bend)
    show("ch74-head-dwi.png", b1, .20, 4)
    d = np.where(b0 > .06, np.log(b0 / np.maximum(b1, 1e-6)), 0)
    show("ch74-head-map.png", np.clip(d, 0, 3), 2.0, 4)


def patches():
    """The same spot, three causes, three pictures; 40 mm of white matter around it."""
    n = 40
    x = np.arange(n) - n / 2 + .5
    inside = np.hypot(*np.meshgrid(x, x)) < 8
    rng = np.random.default_rng(3)
    snr = ratios()
    sd = {3: 1 / snr[3], 4: 1 / snr[4]}
    w = with_map(signals(WHITE), snr)[0][0]
    for k in "FWB":
        v = with_map(signals(EXAMPLE[k]), snr)[0][0]
        for ch, name, top in ((3, "dwi", .19), (5, "map", 1.6), (4, "gre", .36)):
            im = np.where(inside, v[ch], w[ch]) + rng.normal(size=(n, n)) * sd.get(ch, .025)
            show(f"ch74-spot-{k}-{name}.png", im, top, 6)


def phase_bandwidth():
    ramp = 2 * .15e-3
    return 1 / (DW["lines"] * (DW["read"] + ramp))


# ------------------------------------------------------------- output
def a_tissue():
    snr = ratios()
    L = ["SNR of pure water: " + ", ".join(f"{n} {v:.0f}" for n, v in zip(CHANNEL, snr))]
    rows = {"H": signals(WHITE), **{k: signals(p) for k, p in EXAMPLE.items()}, "C": signals(FLUID)}
    f = twin_fill()
    rows["P"] = filled(f)
    w = with_map(rows["H"], snr)[0][0]
    for k, s in rows.items():
        v, sd = (q[0] for q in with_map(s, snr))
        L.append(f"{k}: " + ", ".join(f"{n} {a:.3f} ({a / b:.2f})" for n, a, b in zip(CHANNEL, v, w)) + f"; sd of D {sd[5]:.3f}")
    L.append(f"P: fluid share with the same b = 0 signal as W: {f:.2f}")
    t2f, t2w = EXAMPLE["F"][1], EXAMPLE["W"][1]
    L.append(f"b = 0: W/F {rows['W'][2] / rows['F'][2]:.2f}; diffusion alone W/F {math.exp(EXAMPLE['F'][3] - EXAMPLE['W'][3]):.2f}; "
             f"T2 part alone {math.exp(DW['te'] / t2f - DW['te'] / t2w):.2f}")
    sd = with_map(rows["W"], snr)[1][0, 5] / EXAMPLE["W"][3]
    L.append(f"map in W: noise {100 * sd:.1f} % per pixel")
    t2 = np.arange(60, 251, 2.0)
    q = rows["F"][3]
    line = lambda w_, t1: [math.log(w_ * (1 - math.exp(-4000 / t1)) * math.exp(-90 / t) / q) for t in t2]
    write_csv("ch74-shine.csv", ["t2", "low", "high"], zip(t2, line(.72, 900), line(.84, 1300)))
    write_output(__file__, "a_tissue", L)


def twin_fill():
    w, c, target = signals(WHITE)[2], signals(FLUID)[2], signals(EXAMPLE["W"])[2]
    return (target - w) / (c - w)


def b_needed():
    gr = groups()
    L = ["Margin of every pair, one series alone (1 is the limit)"]
    for k in SERIES:
        L.append(f"{k}: " + ", ".join(f"{p} {v:.2f}" for p, v in table(gr, [k]).items()))
    L.append("Margin of every pair, all four series and one missing")
    for miss in (None, *SERIES):
        t = refined([k for k in SERIES if k != miss], count=1200, tries=60)
        L.append(f"without {miss}: " + ", ".join(f"{p} {v:.2f}" for p, v in t.items())
                 + " | lost: " + (" ".join(p for p in t if t[p] < 1) or "none")
                 + f" | time {sum(v for k, v in TIME.items() if k != miss):.0f} s")
    three = ("FLAIR", "GRE", "DWI")
    lost = lambda t: ", ".join(f"{p} {v:.2f}" for p, v in t.items() if v < 1) or "none"
    slow = lambda k, i, r: dict(RANGE, **{k: RANGE[k][:i] + (r,) + RANGE[k][i + 1:]})
    cases = [(f"unit {u}", dict(unit=u)) for u in (30, 35, 45, 55, 100)]
    cases += [(f"D of F up to {d}", dict(ranges=slow("F", 3, (.35, d)))) for d in (.62,)]
    cases += [("healthy tissue with a scatter", dict(healthy=SCATTER)), ("fluid share 0.05-0.80", dict(fill=(.05, .80))),
              ("fluid share 0.30-0.95", dict(fill=(.30, .95))),
              ("T2* of blood up to 25 ms", dict(ranges=slow("B", 4, (5, 25)))), ("T2* of blood up to 35 ms", dict(ranges=slow("B", 4, (5, 35))))]
    for name, kw in cases:
        a, b, c = refined(three, **kw), refined(tuple(SERIES), **kw), refined(("GRE", "DWI"), **kw)
        L.append(f"{name}: lost with three {lost(a)}; with four {lost(b)}; smallest with three {min(a.values()):.2f}"
                 + (f"; without T2 and FLAIR {lost(c)}" if "fluid" in name else ""))
    p, snr = min(table(gr, three), key=table(gr, three).get), ratios()
    h = gr["H"][0][0]
    e = with_map(signals((1100, 70, .70, .55, 46)), snr)
    L.append(f"smallest margin: pair {p}; healthy b=1000 {h[3]:.4f}, F with D 0.55, T1 1100, T2 70, water 0.70 {e[0][0, 3]:.4f}, "
             f"difference {100 * (1 - h[3] / e[0][0, 3]):.1f} %, {(e[0][0, 3] - h[3]) * snr[3]:.1f} sd; "
             f"sd of one pixel, b=1000 {1 / snr[3]:.5f}, map {gr['H'][1][0, 5]:.4f}")
    e = with_map(signals((1100, 70, .70, .62, 46)), snr)
    L.append(f"D 0.62: map difference {.08 / .70 * 100:.0f} %, {.08 / gr['H'][1][0, 5]:.1f} sd; picture {100 * (1 - h[3] / e[0][0, 3]):.0f} %")
    t = table(groups(C.VOXEL_SNR * math.sqrt(LIMIT / sum(TIME.values())), 300), SERIES)
    L.append(f"all four series shortened to the limit: smallest {min(t.values()):.2f}")
    for order in (("T2", "FLAIR", "GRE", "DWI"), ("DWI", "GRE", "FLAIR", "T2")):
        done, clock = [], 0
        for k in order:
            done.append(k)
            clock += TIME[k]
            t = table(gr, done)
            L.append(f"order {' '.join(done)}: {clock:.0f} s, {sum(v >= 1 for v in t.values())} of 10 pairs")
    total = sum(TIME.values())
    L.append(f"total {total:.0f} s; all shortened to {LIMIT:.0f} s: factor {LIMIT / total:.3f}, SNR {100 * (1 - math.sqrt(LIMIT / total)):.1f} % lower")
    s = with_map(signals(EXAMPLE["W"]), snr)[0][0]
    L.append("spot of the scene against white, sd per pixel: " + ", ".join(
        f"{n} {abs(s[i] - h[i]) * snr[i]:.0f}" for i, n in enumerate(CHANNEL[:5])))
    L.append("signal-to-noise ratio of white: " + ", ".join(f"{n} {h[i] * snr[i]:.0f}" for i, n in enumerate(CHANNEL[:5])))
    for q in ("WP",):
        for f_ in (.15, .32, .76):
            v = with_map(filled(f_), snr)[0][0]
            L.append(f"P with fluid {f_}: D {v[5]:.2f}, b=1000 {v[3] / h[3]:.2f}, T2 {v[0] / h[0]:.2f}, FLAIR {v[1] / h[1]:.2f} of white")
    write_output(__file__, "b_needed", L)
    return gr


def c_budget():
    L = [f"half the pixel side, same slice, same SNR: {4 ** 2} times the time; half all three sides: {8 ** 2}"]
    L.append(f"one more minute on 126 s: SNR {100 * (math.sqrt(186 / 126) - 1):.0f} % higher")
    L.append(f"one minute more on T2 (56 s): {100 * (math.sqrt(116 / 56) - 1):.0f} % higher")
    L.append(f"signal lost by one third of the time: {100 * (1 - math.sqrt(2 / 3)):.0f} %")
    write_output(__file__, "c_budget", L)


SPOTS = {"FLAIR": ("W", 1, 1.0), "DWI": ("F", 3, 2.0), "GRE": ("B", 4, 1.0)}


def d_small():
    snr, w = ratios(), signals(WHITE)
    need = quantile(.01 / 1e4)
    L = [f"places 10000, 0.01 false spots per examination: threshold {need:.2f} sd; "
         f"5 sd: {1e4 * tail(5):.4f} false spots; 3 sd: {1e4 * tail(3):.0f}; 2 sd: {1e4 * tail(2):.0f}"]
    d = np.geomspace(1, 12, 40)
    cols = []
    for name, (k, ch, px) in SPOTS.items():
        gap = abs(signals(EXAMPLE[k])[ch] - w[ch])
        cnr = gap * snr[ch]
        L.append(f"{name}, {k} against white: difference {gap:.3f}, {cnr:.1f} sd per voxel, {100 * gap / w[ch]:.0f} % of white; "
                 f"smallest ball {smallest(cnr, px, 5):.2f} mm on a pixel, {smallest(cnr, px, 5, corner=.5):.2f} mm at a corner")
        for x in (2, 3, 4, 8):
            L.append(f"   ball {x} mm: ideal ratio {detect(x, cnr, px, 5):.1f}, largest share of a voxel "
                     f"{shares(x, px, 5, (0, 0, 2.5)).max():.2f} (between slices), {shares(x, px, 5).max():.2f} (centred), "
                     f"{shares(x, px, 5, (px / 2, px / 2, 2.5)).max():.3f} (corner, between slices); difference "
                     f"{100 * gap / w[ch] * shares(x, px, 5, (0, 0, 2.5)).max():.0f} %")
        cols.append([5 / detect(x, 1, px, 5) / snr[ch] / w[ch] * 100 for x in d])
    write_csv("ch74-detail.csv", ["d", "flair", "dwi", "gre"], zip(d, *cols))
    a, b = (detect(x, 1, 1.0, 5) for x in (1.0, .5))
    L.append(f"ball far smaller than the slice: 1 mm against 0.5 mm: ideal ratio {a / b:.1f} times, time {(a / b) ** 2:.0f} times")
    a, b = (detect(x, 1, 1.0, 5) for x in (4.0, 2.0))
    L.append(f"4 mm against 2 mm: ideal ratio {a / b:.1f} times, time {(a / b) ** 2:.0f} times")
    a, b = (detect(x, 1, 1.0, 5) for x in (20.0, 10.0))
    L.append(f"20 mm against 10 mm: ideal ratio {a / b:.1f} times")
    write_output(__file__, "d_small", L)


def e_people():
    n, ill, found, spec = 1444, 23, 22, .867
    fp = round((n - ill) * (1 - spec))
    L = [f"abbreviated breast MRI: {n} women, {ill} with cancer, {found} found, {fp} false positives; positive value {100 * found / (found + fp):.1f} %"]
    sens = found / ill
    for p in (.016, .05, .2, .5):
        a, b = after(p, sens, spec)
        L.append(f"prior {100 * p:.1f} %: after positive {100 * a:.0f} %, after negative {100 * b:.2f} %")
    for k in (1, 2, 4):
        L.append(f"{k} independent chances of 5 % for a false finding: {100 * (1 - .95 ** k):.1f} %")
    a, b = after(.30, .84, .95)
    L.append(f"prior 30 %, sensitivity 0.84, specificity 0.95: after positive {100 * a:.0f} %, after negative {100 * b:.1f} %")
    for s in (.76, .90):
        L.append(f"   sensitivity {s}: after negative {100 * after(.30, s, .95)[1]:.1f} %")
    L.append(f"0 of 4240: upper 95 % limit {100 * 3 / 4240:.2f} %")
    p = np.linspace(.002, .8, 120)
    v = [after(q, sens, spec) for q in p]
    write_csv("ch74-prior.csv", ["prior", "pos", "neg"], [(100 * q, 100 * a, 100 * b) for q, (a, b) in zip(p, v)])
    write_output(__file__, "e_people", L)


def f_machine():
    bw = phase_bandwidth()
    L = [f"diffusion EPI: {bw:.1f} Hz/pixel, 150 Hz -> {150 / bw:.1f} pixels, {150 / bw * 2:.1f} mm; "
         f"1 ppm at 3 T {HZ_PER_PPM / bw * 2:.1f} mm; 1 mm needs {bw / 2:.0f} Hz = {bw / 2 / HZ_PER_PPM:.2f} ppm"]
    L.append(f"spin-warp readout 1 mm, 250 Hz/pixel: 150 Hz -> {150 / 250:.1f} mm; fat {434 / 250:.1f} mm; 1 mm needs {250 / HZ_PER_PPM:.1f} ppm")
    r2 = 1 / 80
    prime = 1 / 10 - r2
    star15 = 1 / (r2 + prime / 2)
    ta, tb = (1000, 80, .75), (840, 70, .70)
    for te in (20, 40):
        s = [float(C.spoiled(ta, 600, 60, te, x)) for x in (10, star15)]
        w = [float(C.spoiled(tb, 600, 60, te, x)) for x in (46, 66)]
        L.append(f"blood, TE {te}: T2* 10 ms at 3 T, {star15:.1f} ms at 1.5 T; blood/white {s[0] / w[0]:.2f} at 3 T, {s[1] / w[1]:.2f} at 1.5 T")
    ti = C.null_time(380, 4000)
    left = lambda t1: 1 - 2 * math.exp(-ti / t1) + math.exp(-4000 / t1)
    L.append(f"fat null time {ti:.0f} ms at 3 T, {C.null_time(290, 4000):.0f} ms at 1.5 T; 3 T value used at 1.5 T leaves {100 * left(290):.0f} %")
    s15, s3 = (float(C.spin_echo(t["G"], 500, 10) / C.spin_echo(t["W"], 500, 10)) for t in (C.T15, C.T3))
    L.append(f"grey/white, TR 500, TE 10: {s15:.2f} at 1.5 T, {s3:.2f} at 3 T")
    L.append(f"SNR unit at 1.5 T about {C.VOXEL_SNR / 2:.0f}; the same SNR needs 4 times the time")
    L.append(f"gradient 1 % too strong: b {100 * (1.01 ** 2 - 1):.1f} %; 4 %: {100 * (1.04 ** 2 - 1):.1f} %")
    write_output(__file__, "f_machine", L)
    return bw


def x_exercises():
    L = []
    blood, base = .65, 1 - .43
    q = lambda a, b: 1 / a - 1 / b
    L.append(f"extracellular volume, T1 1200 -> 550 muscle, 1700 -> 420 blood, hematocrit 0.43: "
             f"{100 * base * q(550, 1200) / q(420, 1700):.1f} %")
    L.append(f"   hematocrit 0.38 instead: {100 * .62 * q(550, 1200) / q(420, 1700):.1f} %")
    L.append(f"both lesions equal at b = 1000: T2 80, D 0.45 and T2 120: D {.45 + 90 * (1 / 80 - 1 / 120):.2f}")
    L.append(f"echo 60 instead of 90: T2 part W/F {math.exp(60 / 80 - 60 / 180):.2f}, with diffusion {math.exp(60 / 80 - 60 / 180 - .75):.2f}, "
             f"with 90: {math.exp(90 / 80 - 90 / 180 - .75):.2f}")
    L.append(f"b = 2000: T2 and diffusion W/F {math.exp(90 / 80 - 90 / 180 - 1.5):.2f}, water and T1 included "
             f"{signals(EXAMPLE['W'])[2] / signals(EXAMPLE['F'])[2] * math.exp(-1.5):.2f}")
    L.append(f"prior 2 %, sens 0.9, spec 0.9: after positive {100 * after(.02, .9, .9)[0]:.0f} %")
    L.append(f"change of D 1.00 -> 1.06: {6.0:.0f} %; 1.00 -> 1.12: 12 %")
    L.append(f"0.55 T: field error 1 ppm {42.577 * .55:.0f} Hz")
    L.append(f"times: 372 s and 260 s: factor {260 / 372.4:.2f}, SNR {100 * (1 - math.sqrt(260 / 372.4)):.0f} % lower; "
             f"DWI, GRE {TIME['DWI'] + TIME['GRE']:.0f} s; DWI, FLAIR {TIME['DWI'] + TIME['FLAIR']:.0f} s")
    write_output(__file__, "x_exercises", L)


def main():
    a_tissue()
    gr = b_needed()
    c_budget()
    d_small()
    e_people()
    bw = f_machine()
    x_exercises()
    scene()
    patches()
    keep = table(gr, ("FLAIR", "GRE", "DWI"))
    rec = lambda v, u, n: dict(value=v, unit=u, note=n, tag="computed", source="companion/ch74/clinic.py", retrieved="2026-12-24")
    publish("ch74", {
        "protocol_four_time": rec(round(sum(TIME.values()), 1), "s", "T2, FLAIR, T2* and diffusion series of the exercise, 3 T"),
        "protocol_three_time": rec(round(sum(TIME.values()) - TIME["T2"], 1), "s", "the same without the T2 series"),
        "smallest_margin_without_t2": rec(round(float(min(keep.values())), 2), "", "1 is the limit: 5 sd and 10 %; ten pairs of tissue groups"),
        "diffusion_phase_bandwidth": rec(round(bw, 1), "Hz/pixel", "single-shot EPI, 56 lines in the train, 2 mm pixels"),
    })


if __name__ == "__main__":
    main()
