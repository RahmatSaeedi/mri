"""Gel object of chapter 49: simulated bench pictures, noise reduction, outlining by a small network, volume.

    python companion/ch49/outline.py        (about three minutes)
"""
import math
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from scipy.ndimage import distance_transform_edt, gaussian_filter1d
from scipy.special import j1
from scipy.stats import chi2, norm

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bookdata import publish, write_csv, write_output  # noqa: E402

N, PIXEL = 64, 2.0                                           # pixels, mm
SLICES, THICK, FINE_Z = 10, 5.0, 5                           # slices, mm, layers in one slice
BOTTLE = 50.0                                                # mm, radius of the water bottle
GEL, WATER, NOISE = 0.55, 1.0, 0.06                          # assumed brightness; noise of one part of a pixel
AXES = np.array([20.0, 15.0, 18.0])                          # mm, half axes of the gel object
SMOOTH = 1.3                                                 # pixels, width of the noise-reducing average
SHRINK = 0.99                                                # hidden truth: volume after one year / before
HALF = 3                                                     # the network sees 7 x 7 pixels
VOXEL = PIXEL * PIXEL * THICK / 1000                         # mL

axis = (np.arange(N) - N // 2) * PIXEL
X, Y = np.meshgrid(axis, axis)
KX, KY = np.meshgrid(*[(np.arange(N) - N // 2) / (N * PIXEL)] * 2)
INSIDE = np.hypot(X, Y) < 40                                 # the program looks only inside the bottle


def levels(shift_z):
    """Height of every thin layer above the middle of the object, mm; one row for each slice."""
    s = np.arange(SLICES)[:, None] - SLICES / 2 + (np.arange(FINE_Z) + .5) / FINE_Z
    return s * THICK - shift_z


def ellipse(a, b, x=0.0, y=0.0):
    """64 x 64 values of k-space of an ellipse with brightness 1 (exact formula); half axes and place in mm."""
    q = np.hypot(a * KX, b * KY)
    disc = np.where(q > 0, j1(2 * math.pi * q) / np.where(q > 0, q, 1), math.pi)
    return a * b * disc * np.exp(-2j * math.pi * (KX * x + KY * y)) / PIXEL ** 2


def to_picture(k):
    return np.fft.fftshift(np.fft.ifft2(np.fft.ifftshift(k, (-2, -1))), (-2, -1))


BOTTLE_K = ellipse(BOTTLE, BOTTLE)


def scan(axes=AXES, shift=(0, 0, 0), gel=GEL, water=WATER):
    """Noise-free complex picture and the share of gel in every pixel."""
    k = np.zeros((SLICES, N, N), complex)
    for s, heights in enumerate(levels(shift[2])):
        for z in heights:
            rest = 1 - (z / axes[2]) ** 2
            if rest > 0:
                k[s] += ellipse(axes[0] * math.sqrt(rest), axes[1] * math.sqrt(rest), *shift[:2]) / FINE_Z
    return to_picture(water * BOTTLE_K + (gel - water) * k), to_picture(k).real


def picture(clean, rng, noise=NOISE):
    e = rng.normal(0, noise, (2,) + clean.shape)
    return abs(clean + e[0] + 1j * e[1])


# [start: smooth]
def less_noise(images, width=SMOOTH):
    """Every pixel becomes the weighted mean of its neighbours (bell-shaped weights)."""
    out = gaussian_filter1d(images, width, axis=-1, mode="nearest")
    return gaussian_filter1d(out, width, axis=-2, mode="nearest")
# [end: smooth]


# ---- a small network that decides pixel by pixel
def patches(images):
    p = np.pad(images, ((0, 0), (HALF, HALF), (HALF, HALF)), mode="edge")
    w = sliding_window_view(p, (2 * HALF + 1,) * 2, axis=(1, 2))
    return w.reshape(len(images), N, N, -1)


def forward(net, x, chance=True):
    """Values of the hidden layer and, for each patch, the probability "gel" (or a brightness)."""
    h = np.maximum(x @ net[0] + net[1], 0)
    out = h @ net[2] + net[3]
    return h, 1 / (1 + np.exp(-out)) if chance else out


# [start: train]
def train(x, target, rng, chance=True, hidden=16, steps=3000, batch=512, rate=3e-3):
    """x: patches minus 0.8. chance=True: target 1 for gel, 0 for water, smallest mean cross entropy.
    chance=False: target is a brightness, smallest mean square error. Both with Adam."""
    net = [rng.normal(0, .15, (x.shape[1], hidden)), np.zeros(hidden),
           rng.normal(0, .3, hidden), np.zeros(1)]
    mean, square = [0 * w for w in net], [0 * w for w in net]
    for step in range(1, steps + 1):
        i = rng.integers(0, len(x), batch)
        h, p = forward(net, x[i], chance)
        wrong = (p - target[i]) / batch                      # the same slope for both losses
        back = np.outer(wrong, net[2]) * (h > 0)
        slope = [x[i].T @ back, back.sum(0), h.T @ wrong, np.array([wrong.sum()])]
        now = rate * (.1 if step > .7 * steps else 1)
        for j, g in enumerate(slope):
            mean[j] = .9 * mean[j] + .1 * g
            square[j] = .999 * square[j] + .001 * g * g
            net[j] = net[j] - now * (mean[j] / (1 - .9 ** step)) / (
                np.sqrt(square[j] / (1 - .999 ** step)) + 1e-8)
    return net
# [end: train]


def examples(rng, count, change=None, sizes=(8, 26), clean_target=False):
    """Patches of `count` simulated objects of random size and place, with the right answer for each pixel."""
    xs, ts = [], []
    for _ in range(count):
        clean, share = scan(rng.uniform(*sizes, 3), np.append(rng.uniform(-8, 8, 2), rng.uniform(-3, 3)))
        image = picture(clean, rng) if change is None else change(clean, rng)
        near = np.array([distance_transform_edt(~(s > .5)) < 6 if (s > .5).any() else INSIDE for s in share])
        use = near & INSIDE & (rng.random(near.shape) < .5)
        xs.append(patches(image)[use])
        ts.append(clean.real[use] - .8 if clean_target else (share > .5)[use] * 1.0)
    return np.concatenate(xs) - .8, np.concatenate(ts)


def varied(clean, rng):
    """Training pictures with random brightness, contrast, noise and smoothing."""
    contrast = rng.uniform(.6, 1.2)
    bottle = to_picture(BOTTLE_K)
    image = picture(bottle + contrast * (clean - bottle), rng, rng.uniform(.03, .12))
    if rng.random() < .5:
        image = less_noise(image, rng.uniform(.5, 1.6))
    return image * rng.uniform(.8, 1.2)


def learned_less_noise(net, images):
    """The trained noise-reducing step: patch in, one brightness out."""
    return forward(net, patches(images) - .8, chance=False)[1] + .8


def outline(net, images):
    """Pixels called gel."""
    return (forward(net, patches(images) - .8)[1] > .5) & INSIDE


# ---- numbers that describe an outline
# [start: measures]
def volume(mask):
    return mask.sum() * VOXEL                                # mL


def overlap(a, b):
    return 2 * (a & b).sum() / (a.sum() + b.sum())
# [end: measures]


def edge(mask):
    """Pixels of the mask that touch a pixel outside it in their slice."""
    p = np.pad(mask, ((0, 0), (1, 1), (1, 1)))
    inner = p[:, 2:, 1:-1] & p[:, :-2, 1:-1] & p[:, 1:-1, 2:] & p[:, 1:-1, :-2]
    return mask & ~inner


def edge_distance(a, b, share=.95):
    """Distance in mm that 95 % of the edge pixels do not exceed; the larger of the two directions."""
    ea, eb, step = edge(a), edge(b), (THICK, PIXEL, PIXEL)
    to_b, to_a = distance_transform_edt(~eb, step)[ea], distance_transform_edt(~ea, step)[eb]
    return max(np.quantile(to_b, share), np.quantile(to_a, share))


def by_hand(axes, shift, rng, spread=0.75):
    """Outline drawn slice by slice: the true edge plus a smooth random error (s.d. spread * sqrt(5) / 3 pixels)."""
    out = np.zeros((SLICES, N, N), bool)
    angle = np.arctan2(Y - shift[1], X - shift[0])
    for s, heights in enumerate(levels(shift[2])):
        rest = 1 - (heights.mean() / axes[2]) ** 2
        if rest <= .03:
            continue
        a, b = axes[0] * math.sqrt(rest), axes[1] * math.sqrt(rest)
        radius = 1 / np.hypot(np.cos(angle) / a, np.sin(angle) / b)
        wave = rng.normal(0, 1) * np.ones_like(angle)
        for m in range(1, 5):
            wave += rng.normal(0, 1) * np.cos(m * angle) + rng.normal(0, 1) * np.sin(m * angle)
        wave *= spread * PIXEL / 3
        out[s] = np.hypot(X - shift[0], Y - shift[1]) < radius + wave
    return out


def place(rng):
    """The object never lies exactly where it lay before."""
    return np.append(rng.uniform(-1, 1, 2), rng.uniform(-2.5, 2.5))


# ---- experiments
def gel_volume(axes):
    return 4 / 3 * math.pi * np.prod(axes) / 1000            # mL


def many(steps, rng, count, axes=AXES, **scene):
    """`count` scans, each with a new place. For every step (picture -> mask): volume, overlap, edge distance."""
    out = {name: [] for name in steps}
    for _ in range(count):
        clean, share = scan(axes, place(rng), **scene)
        image, right = picture(clean, rng), share > .5
        for name, step in steps.items():
            m = step(image)
            out[name].append((volume(m), overlap(m, right), edge_distance(m, right) if m.any() else np.nan))
    return {name: np.array(v) for name, v in out.items()}


def error(v, axes=AXES):
    """Mean error and standard deviation of the volume, percent of the true volume."""
    t = gel_volume(axes)
    return 100 * (v[:, 0].mean() / t - 1), 100 * v[:, 0].std(ddof=1) / t


def learn():
    rng = np.random.default_rng(49)
    net = train(*examples(rng, 60), rng)
    wide = train(*examples(rng, 120, varied), rng, steps=6000)
    quiet = train(*examples(rng, 60, sizes=(14, 26), clean_target=True), rng, chance=False)
    equal = []                                               # varied pictures, as many scans and steps as `net`
    for seed in (50, 51, 52):
        rng = np.random.default_rng(seed)
        equal.append(train(*examples(rng, 60, varied), rng))
    return net, wide, quiet, equal


def report_noise(net, quiet, rng):
    steps = {"none": lambda i: i, "smooth 0.7": lambda i: less_noise(i, .7), "smooth 1.0": lambda i: less_noise(i, 1.),
             "smooth 1.3": less_noise, "trained": lambda i: learned_less_noise(quiet, i)}
    water, _ = scan((.1, .1, .1))
    flat = [picture(water, rng)[2:8] for _ in range(6)]
    centre = np.hypot(X, Y) < 30
    left = {k: np.std([f(i)[:, centre] - 1 for i in flat]) for k, f in steps.items()}
    masks = {k: (lambda i, f=f: outline(net, f(i))) for k, f in steps.items()}
    big, small = many(masks, rng, 30), many(masks, rng, 30, AXES / 2)
    lines = ["              noise      gel 22.6 mL              gel 2.8 mL",
             "step                  error  s.d. overlap      error  s.d. overlap"]
    rows = {}
    for k in steps:
        a, b = error(big[k]), error(small[k], AXES / 2)
        rows[k] = (left[k], *a, big[k][:, 1].mean(), *b, small[k][:, 1].mean())
        lines.append(f"{k:12s} {left[k]:.4f} {a[0]:+7.2f} {a[1]:5.2f} {big[k][:, 1].mean():7.3f} "
                     f"{b[0]:+10.2f} {b[1]:5.2f} {small[k][:, 1].mean():7.3f}")
    write_output(__file__, "noise_steps", lines)
    return rows


def report_machines(net, equal, wide, rng):
    """Columns: the first network; the second one (same effort); the same trained twice more; twice the effort."""
    changes = {"as trained": {}, "10 % darker": dict(gain=.9), "10 % brighter": dict(gain=1.1),
               "noise doubled": dict(noise=2 * NOISE), "gel 0.70": dict(gel=.7), "smoothed 1.3": dict(smooth=1)}
    nets = [net, *equal, wide]
    lines, rows = ["30 scans per row; error and s.d. of the volume in percent, overlap",
                   "one: one brightness; varied: same effort; again: same, two other starts;",
                   "more: varied, 120 scans and 6000 steps",
                   "                one               varied             again       more"], {}
    for name, c in changes.items():
        got = [[] for _ in nets]
        for _ in range(30):
            clean, share = scan(AXES, place(rng), gel=c.get("gel", GEL))
            image = picture(clean, rng, c.get("noise", NOISE)) * c.get("gain", 1)
            image = less_noise(image) if "smooth" in c else image
            for g, n in zip(got, nets):
                m = outline(n, image)
                g.append((volume(m), overlap(m, share > .5)))
        a, b, b2, b3, w = (np.array(g) for g in got)
        rows[name] = (*error(a), a[:, 1].mean(), *error(b), b[:, 1].mean())
        r = rows[name]
        lines.append(f"{name:14s}{r[0]:+6.1f} {r[1]:.2f} {r[2]:.3f} {r[3]:+6.1f} {r[4]:.2f} {r[5]:.3f} "
                     f"{error(b2)[0]:+6.1f} {error(b3)[0]:+6.1f} {error(w)[0]:+6.1f} {w[:, 1].mean():.3f}")
    write_output(__file__, "machines", lines)
    return rows


def report_overlap():
    """Five outlines of one object with nearly the same overlap."""
    rng = np.random.default_rng(7)
    _, share = scan()
    right = share > .5
    grid = [levels(0).mean(1)[:, None, None], Y[None], X[None]]
    rho = np.sqrt((grid[2] / AXES[0]) ** 2 + (grid[1] / AXES[1]) ** 2 + (grid[0] / AXES[2]) ** 2)
    order = np.argsort(rho, axis=None)
    def largest(count):
        m = np.zeros(right.size, bool)
        m[order[:count]] = True
        return m.reshape(right.shape)
    right = largest(right.sum())
    n = right.sum()
    cases = {"smaller": largest(round(n * .93 / 1.07)), "larger": largest(round(n * 1.07 / .93)),
             "moved": np.roll(right, 1, axis=2), "by hand": by_hand(AXES, (0, 0, 0), rng)}
    island = right.copy()
    island[4:6, 6:22, 6:18] |= np.hypot(X[6:22, 6:18] + 40, Y[6:22, 6:18] + 36) < 7.8
    cases["island"] = island
    lines, rows = ["outline     volume error %   overlap   edge distance mm (95 %)   largest"], {}
    for k, m in cases.items():
        rows[k] = (100 * (m.sum() / n - 1), overlap(m, right), edge_distance(m, right), edge_distance(m, right, 1))
        lines.append(f"{k:10s} {rows[k][0]:+10.1f} {rows[k][1]:14.3f} {rows[k][2]:12.1f} {rows[k][3]:20.1f}")
    spot = right.copy()                                      # small false spot: 4 x 4 pixels in one slice
    spot[4, 14:18, 14:18] = True
    lines += ["", f"false spot of 16 pixels: volume {100 * 16 / n:+.1f} %, overlap {overlap(spot, right):.3f}",
              f"edge distance {edge_distance(spot, right):.1f} mm (95 %), {edge_distance(spot, right, 1):.1f} mm (largest)"]
    write_output(__file__, "same_overlap", lines)
    return rows, right, cases


def interval(value, freedom):
    """95 % interval of a standard deviation (or a limit made from it) with `freedom` degrees of freedom."""
    return [value * math.sqrt(freedom / chi2.ppf(q, freedom)) for q in (.975, .025)]


def report_year(net):
    """Same-day pairs, then pairs one year apart with the old, the changed and the same new step."""
    rng = np.random.default_rng(2026)
    old, new = (lambda i: outline(net, i)), (lambda i: outline(net, less_noise(i)))
    today = [np.array([[volume(f(p)) for f in (old, new)] for p in
                       (picture(scan(AXES, place(rng))[0], rng) for _ in range(2))]) for _ in range(20)]
    d = np.array([100 * (b - a) / a.mean(0) for a, b in today])        # 20 pairs x 2 steps, percent
    within = np.sqrt((d ** 2).mean(0) / 2)
    repeats = np.array([a for a, _ in today] + [b for _, b in today])
    after = AXES * SHRINK ** (1 / 3)
    pairs = []
    for i in range(200):
        pa, pb = place(rng), place(rng)
        (ca, sa), (cb, sb) = scan(AXES, pa), scan(after, pb)
        ia, ib = picture(ca, rng), picture(cb, rng)
        masks = old(ia), new(ia), old(ib), new(ib)
        pairs.append([volume(m) for m in masks])
        if i == 0:
            hands = by_hand(AXES, pa, rng), by_hand(after, pb, rng)
            first = dict(images=(ia, ib), masks=masks, hands=hands, right=(sa > .5, sb > .5))
    v = np.array(pairs)
    change = 100 * np.array([v[:, 3] - v[:, 0], v[:, 2] - v[:, 0], v[:, 3] - v[:, 1]]).T / v[:, [0, 0, 1]]
    m, h = first["masks"], first["hands"]
    out = dict(repeats=repeats, within=within, rc=2.77 * within, volumes=v[0], change=change, first=first,
               hand=[overlap(m[0], h[0]), overlap(m[3], h[1])], hand_volume=[volume(x) for x in h],
               right=[overlap(m[0], first["right"][0]), overlap(m[3], first["right"][1])])
    lines = ["20 same-day pairs, no change of the gel", "step   within-subject s.d. %   repeat limit % (95 % interval)"]
    lines += [f"{k:5s} {w:12.2f} {2.77 * w:22.2f}   ({interval(2.77 * w, 20)[0]:.2f} to {interval(2.77 * w, 20)[1]:.2f})" for k, w in zip(("old", "new"), within)]
    lines += ["", f"first pair one year apart, mL",
              f"old step {v[0, 0]:.2f} -> {v[0, 2]:.2f}, new step {v[0, 1]:.2f} -> {v[0, 3]:.2f}",
              f"overlap with the outline by hand: {out['hand'][0]:.3f} (first), {out['hand'][1]:.3f} (second)",
              f"volume by hand, mL: {out['hand_volume'][0]:.2f} -> {out['hand_volume'][1]:.2f}",
              f"overlap with the true outline: {out['right'][0]:.3f}, {out['right'][1]:.3f}", "",
              f"true change {100 * (SHRINK - 1):.1f} %", "steps            first pair   mean of 200   s.d.  beyond the coefficient"]
    for j, k in enumerate(("old, then new", "old, old", "new, new")):
        c = change[:, j]
        lines.append(f"{k:14s} {c[0]:+10.2f} {c.mean():+12.2f} {c.std(ddof=1):8.2f} "
                     f"{100 * np.mean(abs(c) > out['rc'][min(j, 1) if j != 1 else 0]):10.0f} %")
    spread = change[:, 1:].std(0, ddof=1)
    lines += ["", f"limits from the scatter of these 200 pairs: {1.96 * spread[0]:.1f} % (old), {1.96 * spread[1]:.1f} % (new)"]
    for n in (6, 11):
        limit = out["rc"][0] / math.sqrt(n)
        lines.append(f"{n} scans per date: limit {limit:.2f} %; a change of 1 % exceeds it: "
                     f"{100 * norm.sf(1.96 * (1 - 1 / limit)):.0f} %")
    write_output(__file__, "one_year", lines)
    return out


def report_causes(net):
    """Scatter of the volume from noise alone and from the place alone; probabilities of wrong gel pixels."""
    rng = np.random.default_rng(8)
    clean, share = scan(AXES, place(rng))
    noise = [volume(outline(net, picture(clean, rng))) for _ in range(40)]
    places = [volume(outline(net, abs(scan(AXES, place(rng))[0]))) for _ in range(40)]
    p = forward(net, patches(.9 * picture(clean, rng)) - .8)[1]
    wrong = p[(p > .5) & (share < .5) & INSIDE]
    t = gel_volume(AXES) / 100
    write_output(__file__, "causes", [
        f"s.d. of the volume, noise alone {np.std(noise, ddof=1) / t:.2f} %, place alone {np.std(places, ddof=1) / t:.2f} %",
        f"10 % darker: {len(wrong)} wrong gel pixels, {100 * np.mean(wrong > .9):.0f} % with probability above 0.9"])


def report_slices(net):
    """Where the smoothing step takes pixels away: by position of the slice in the large gel. Then slow changes."""
    rng = np.random.default_rng(9)
    kinds = ("holds an end of the gel", "next to it", "central")
    lost, seen, simple, ends = {k: 0 for k in kinds}, {k: 0 for k in kinds}, {k: 0 for k in kinds}, []
    gains, drift = (.99, .98), []
    for _ in range(100):
        shift = place(rng)
        clean, share = scan(AXES, shift)
        image = picture(clean, rng)
        a, b = outline(net, image), outline(net, less_noise(image))
        middle = (WATER + GEL) / 2
        t = (abs(clean) < middle) & INSIDE, (less_noise(abs(clean)) < middle) & INSIDE
        drift.append([volume(outline(net, g * image)) / volume(a) - 1 for g in gains])
        z = (np.arange(SLICES + 1) - SLICES / 2) * THICK - shift[2]        # faces of the slices
        inside = [s for s in range(SLICES) if z[s] >= -AXES[2] and z[s + 1] <= AXES[2]]
        for s in range(SLICES):
            if z[s + 1] <= -AXES[2] or z[s] >= AXES[2]:
                continue
            k = kinds[0] if s not in inside else kinds[1] if s in (inside[0], inside[-1]) else kinds[2]
            seen[k] += 1
            lost[k] += int(a[s].sum()) - int(b[s].sum())
            simple[k] += int(t[0][s].sum()) - int(t[1][s].sum())
            if k == kinds[0]:
                ends.append((a[s].any(), b[s].any()))
    total, plain = sum(lost.values()), sum(simple.values())
    lines = ["100 scans of the large gel: pixels lost by the smoothing step, per slice",
             "(share of the loss of a whole scan); simple: threshold halfway, no noise",
             "slice                     per scan       network         simple"]
    lines += [f"{k:26s} {seen[k] / 100:5.1f} {lost[k] / seen[k]:9.1f} ({100 * lost[k] / total:.0f} %) "
              f"{simple[k] / seen[k]:9.1f} ({100 * simple[k] / plain:.0f} %)" for k in kinds]
    lines += [f"all: network {total / 100:.1f} pixels per scan, threshold {plain / 100:.1f}",
              f"end slices with a gel pixel: {100 * np.mean(ends, 0)[0]:.0f} % without, {100 * np.mean(ends, 0)[1]:.0f} % with smoothing", ""]
    lines += [f"pictures {100 * (1 - g):.0f} % darker: volume {100 * d:+.1f} %" for g, d in zip(gains, np.mean(drift, 0))]
    write_output(__file__, "slices", lines)


def picture_rows(image):
    """Values of the middle 48 x 48 pixels, in units of pixels from the middle."""
    return [(j - 24, i - 24, image[i + 8, j + 8]) for i in range(48) for j in range(48)]


def border(mask):
    """Straight pieces (x, y, dx, dy) around the pixels of one slice, in the same units."""
    out = []
    m = np.pad(mask, 1)
    for i, j in np.argwhere(mask):
        x, y = j - N // 2, i - N // 2
        a, b = i + 1, j + 1
        out += [(x - .5, y - .5, 1, 0)] * (not m[a - 1, b]) + [(x - .5, y + .5, 1, 0)] * (not m[a + 1, b])
        out += [(x - .5, y - .5, 0, 1)] * (not m[a, b - 1]) + [(x + .5, y - .5, 0, 1)] * (not m[a, b + 1])
    return out


def figures(net, quiet, noise, machines, year):
    s = SLICES // 2
    first = year["first"]
    seen = first["images"][0][s], less_noise(first["images"][1])[s]
    for k, name in enumerate(("first", "second")):
        write_csv(f"ch49-{name}.csv", ["x", "y", "v"], picture_rows(seen[k]))
        write_csv(f"ch49-{name}-program.csv", ["x", "y", "u", "w"], border(first["masks"][3 * k][s]))
        write_csv(f"ch49-{name}-hand.csv", ["x", "y", "u", "w"], border(first["hands"][k][s]))
    image = first["images"][0]
    write_csv("ch49-chance.csv", ["x", "y", "v"], picture_rows(forward(net, patches(image) - .8)[1][s] * INSIDE))
    rng = np.random.default_rng(12)                          # small gel for the picture of the two steps
    clean, share = scan(AXES / 2)
    small, s = picture(clean, rng), 3                        # slice 3: near the end of the gel
    lines = ["pixels called gel, slices 3 to 6 of one small gel",
             "true      " + " ".join(f"{c:4d}" for c in (share > .5).sum((1, 2))[3:7])]
    for name, im in (("raw", small), ("smooth", less_noise(small)), ("trained", learned_less_noise(quiet, small))):
        write_csv(f"ch49-small-{name}.csv", ["x", "y", "v"], picture_rows(im[s]))
        mask = outline(net, im)
        lines.append(f"{name:10s}" + " ".join(f"{c:4d}" for c in mask.sum((1, 2))[3:7]))
        write_csv(f"ch49-small-{name}-line.csv", ["x", "y", "u", "w"], border(mask[s]))
    write_output(__file__, "small_gel", lines)
    write_csv("ch49-small-true.csv", ["x", "y", "u", "w"], border((share > .5)[s]))
    write_csv("ch49-steps.csv", ["i", "noise", "big", "small"],
              [(i, r[0], r[1], r[4]) for i, r in enumerate(noise.values())])
    write_csv("ch49-machines.csv", ["i", "one", "varied"], [(i, r[0], r[3]) for i, r in enumerate(machines.values())])
    write_csv("ch49-repeats.csv", ["i", "old", "new"], [(i, *v) for i, v in enumerate(year["repeats"][:12])])


def main():
    net, wide, quiet, equal = learn()
    rng = np.random.default_rng(4)
    noise, machines = report_noise(net, quiet, rng), report_machines(net, equal, wide, rng)
    same, _, _ = report_overlap()
    year = report_year(net)
    report_causes(net)
    report_slices(net)
    figures(net, quiet, noise, machines, year)

    def r(value, unit, note):
        return dict(value=value, unit=unit, note=note, tag="computed", source="companion/ch49/outline.py", retrieved="2026-12-24")

    v, c = year["volumes"], year["change"][0]
    publish("ch49", {
        "gel_volume_first": r(round(v[0], 2), "mL", "simulated gel, first date, old processing"),
        "gel_volume_second": r(round(v[3], 2), "mL", "one year later, processing with smoothing"),
        "gel_change_mixed": r(round(c[0], 1), "%", "old processing, then new"),
        "gel_change_old": r(round(c[1], 1), "%", "old processing at both dates"),
        "gel_change_new": r(round(c[2], 1), "%", "new processing at both dates"),
        "gel_change_true": r(round(100 * (SHRINK - 1), 1), "%", "built into the simulation"),
        "repeatability_old": r(round(year["rc"][0], 1), "%", "repeat limit, 20 same-day pairs; 95 % interval 1.8 to 3.3"),
        "repeatability_new": r(round(year["rc"][1], 1), "%", "the same with the new processing"),
        "smoothing_error_gel": r(round(noise["smooth 1.3"][1], 1), "%", "mean volume error, gel of 22.6 mL"),
        "smoothing_error_small": r(round(noise["smooth 1.3"][4], 1), "%", "mean volume error, gel of 2.8 mL"),
        "darker_error": r(round(machines["10 % darker"][0], 1), "%", "volume error, pictures 10 % darker than in training"),
        "darker_overlap": r(round(machines["10 % darker"][2], 2), "", "overlap for the same pictures"),
    })


if __name__ == "__main__":
    main()
