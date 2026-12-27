"""Bench machine of chapter 59: one phantom, two closed packages, six tests and the search for a weak disc.

    python companion/ch59/machine.py
"""
import functools
import math
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np
from numpy.lib.stride_tricks import sliding_window_view
from scipy.ndimage import convolve, uniform_filter

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bookdata import publish, read, write_csv, write_output  # noqa: E402

N, PIXEL, FINE = 64, 2.0, 16                                 # pixels, mm, fine points in one pixel
RADIUS = 50.0                                                # mm, phantom
NOISE = read("ch44", "bench_noise_pixel_lines")              # one part of a pixel, water = 1
FALL = 0.36                                                  # assumed: the coil sees the rim 36 % weaker
GHOST = 0.015                                                # assumed: every second row 1.5 % too large
CONTRAST, SIZE = 0.12, 6.0                                   # the weak disc of the demand
PLACES = ((-22, 12), (22, 12), (0, -25))                     # mm

axis = (np.arange(N) - N // 2) * PIXEL
X, Y = np.meshgrid(axis, axis)
R = np.hypot(X, Y)
fine = (np.arange(N * FINE) - N * FINE // 2) * PIXEL / FINE
FX, FY = np.meshgrid(fine, fine)
CENTRE = (abs(X) < 20) & (abs(Y) < 20)


def coil(x, y):
    return 1 - FALL * (np.hypot(x, y) / RADIUS) ** 2


@functools.lru_cache(maxsize=None)
def scene(contrast=0.0, size=SIZE):
    return image_of(bottle(contrast, size))


def image_of(water, ghost=GHOST):
    """Noise-free image: 64 x 64 values of k-space, every second row too large by the share `ghost`."""
    k = np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(water * coil(FX, FY))))
    m = N * FINE // 2
    k = k[m - N // 2:m + N // 2, m - N // 2:m + N // 2] / FINE ** 2
    k = k * (1 + ghost * (-1.0) ** np.arange(N))[:, None]
    return np.fft.fftshift(np.fft.ifft2(np.fft.ifftshift(k)))


def bottle(contrast=0.0, size=SIZE, places=PLACES):
    water = (np.hypot(FX, FY) < RADIUS) * 1.0
    for x, y in places:
        water[np.hypot(FX - x, FY - y) < size / 2] -= contrast
    return water


def slot(depth=1.0, degrees=5.0):
    """A slot 24 mm wide with straight walls, turned by a few degrees against the pixels."""
    a = math.radians(degrees)
    water = bottle()
    water[(abs(FX * math.cos(a) + FY * math.sin(a)) < 12) & (abs(FY) < 25)] -= depth
    return water


def package_a(clean, rng):
    """Measured data -> size of the complex image. Nothing else."""
    noise = rng.normal(0, NOISE, (2, N, N))
    return abs(clean + noise[0] + 1j * noise[1])


# [start: packages]
def alike(image, window, step):
    """Each pixel becomes the mean of the neighbours that differ by at most `step`."""
    h = window // 2
    near = sliding_window_view(np.pad(image, h, mode="edge"), (window, window))
    use = abs(near - image[..., None, None]) <= step
    return (near * use).sum((-1, -2)) / use.sum((-1, -2))


def package_b(clean, rng, window=9, step=0.25):
    """Same measurement, even brightness, mean of similar neighbours."""
    return alike(even(package_a(clean, rng)), window, step)
# [end: packages]


def least_variation(image, weight, rounds=100):
    """Total variation: the picture near to `image` whose neighbours differ least in sum (Chambolle's rule)."""
    px, py = np.zeros_like(image), np.zeros_like(image)
    for _ in range(rounds):
        d = np.diff(px, axis=1, prepend=0) + np.diff(py, axis=0, prepend=0) - image / weight
        gx = np.diff(d, axis=1, append=d[:, -1:])
        gy = np.diff(d, axis=0, append=d[-1:])
        size = 1 + .25 * np.hypot(gx, gy)
        px, py = (px + .25 * gx) / size, (py + .25 * gy) / size
    return image - weight * (np.diff(px, axis=1, prepend=0) + np.diff(py, axis=0, prepend=0))


def package_tv(clean, rng, weight=0.04):
    """The same measurement, even brightness, then total variation."""
    return least_variation(even(package_a(clean, rng)), weight)


def even(image):
    return np.where(R < 56, image / np.maximum(coil(X, Y), .5), image)


# ---- the six tests
def two_image_ratio(one, two, where=CENTRE):
    return math.sqrt(2) * one[where].mean() / (one - two)[where].std(ddof=1)


def edge_width(image, degrees=5.0):
    """Distance in mm between 10 % and 90 % of the step, over the tilted wall of the slot."""
    a = math.radians(degrees)
    s = X * math.cos(a) + Y * math.sin(a) - 12
    use = (abs(Y) < 18) & (abs(s) < 9)
    b = np.arange(-9, 9.01, .5)
    mid = (b[1:] + b[:-1]) / 2
    p = np.array([image[use][(s[use] >= q) & (s[use] < r)].mean() for q, r in zip(b[:-1], b[1:])])
    p = (p - p[:6].mean()) / (p[-6:].mean() - p[:6].mean())
    i, j = np.where(p < .1)[0][-1], np.where(p > .9)[0][0]
    return float(np.interp(.9, p[j - 1:j + 1], mid[j - 1:j + 1]) - np.interp(.1, p[i:i + 2], mid[i:i + 2]))


def uniformity(image):
    """100 (1 - (max - min)/(max + min)) of means over 5 x 5 pixels (1 cm2)."""
    s = uniform_filter(image, 5)[R < 43]
    return 100 * (1 - (s.max() - s.min()) / (s.max() + s.min()))


def diameters(image):
    """Width at half the local height along the read and the phase direction, mm."""
    out = []
    for line in (image[N // 2 - 1:N // 2 + 2].mean(0), image[:, N // 2 - 1:N // 2 + 2].mean(1)):
        half = np.median(line[(abs(axis) > 36) & (abs(axis) < 46)]) / 2
        i = np.where(line > half)[0]
        i, j = i[0], i[-1]
        left = np.interp(half, [line[i - 1], line[i]], [axis[i - 1], axis[i]])
        right = np.interp(-half, [-line[j], -line[j + 1]], [axis[j], axis[j + 1]])
        out.append(right - left)
    return out


def ghost_share(images):
    """Percent of the water signal, from mean squares beside the phantom (phase side minus read side)."""
    phase = (abs(Y) > 55) & (abs(X) < 20)
    read_side = (abs(X) > 55) & (abs(Y) < 20)
    d = np.mean([(i[phase] ** 2).mean() - (i[read_side] ** 2).mean() for i in images])
    s = np.mean([i[CENTRE].mean() for i in images])
    return 100 * math.sqrt(max(d, 0)) / s


# ---- search for the weak disc
def template(size=SIZE):
    g = np.arange(-6, 7) * PIXEL
    r = np.hypot(*np.meshgrid(g, g))
    disc, ring = (r <= size / 2) * 1.0, ((r >= size / 2 + 3) & (r < size / 2 + 8)) * 1.0
    return ring / ring.sum() - disc / disc.sum()


def depth_map(image, size=SIZE):
    """Ring minus disc, for a disc centred on every pixel."""
    return convolve(image, template(size), mode="nearest")


def alarm(package, rng, n=400, size=SIZE):
    """Depth that a picture WITHOUT a disc reaches somewhere in 5 % of the pictures."""
    clean = scene()
    return float(np.quantile([depth_map(package(clean, rng), size)[R < 38].max() for _ in range(n)], .95))


def found(package, limit, rng, contrast=CONTRAST, size=SIZE, n=100):
    """Share of the discs found, and mean depth at the known places."""
    clean = scene(contrast, size)
    hits, depth = [], []
    for _ in range(n):
        d = depth_map(package(clean, rng), size)
        for x, y in PLACES:
            near = np.hypot(X - x, Y - y)
            hits.append(d[near < 3].max() > limit)
            depth.append(d[near < 1.5].mean())
    return float(np.mean(hits)), float(np.mean(depth))


def measured_map(rng, n=16):
    """Brightness of the coil from n separate pictures of the even bottle: a smooth curve of second order."""
    mean = np.mean([package_a(scene(), rng) for _ in range(n)], 0)
    use = R < 44
    terms = np.array([X ** 0, X, Y, X * X, X * Y, Y * Y], float)
    c = np.linalg.lstsq(terms[:, use].T, mean[use], rcond=None)[0]
    return np.maximum(np.tensordot(c, terms, 1) / c[0], .3)


def with_map(gain):
    """Package A, divided by a map that was measured beforehand."""
    return lambda clean, rng: (lambda i: np.where(R < 56, i / gain, i))(package_a(clean, rng))


def sheet(package, rng, n=40):
    plain, step = scene(), image_of(slot())
    p = [package(plain, rng) for _ in range(n)]
    width = np.mean([diameters(i) for i in p], 0)
    return {"ratio": float(np.mean([two_image_ratio(a, b) for a, b in zip(p[::2], p[1::2])])),
            "edge": float(np.mean([edge_width(package(step, rng)) for _ in range(n // 2)])),
            "length": float(max(abs(width - 2 * RADIUS))),
            "uniformity": float(np.mean([uniformity(i) for i in p])),
            "ghost": ghost_share(p)}


def area_noise(package, rng, n=300):
    """Scatter of one pixel and of the mean over a disc of 6 mm and 14 mm, picture to picture, in the centre."""
    clean = scene()
    stack = np.array([package(clean, rng) for _ in range(n)])
    return [float(stack[:, R < r].mean(1).std(ddof=1)) if r > 1 else
            float(stack[:, CENTRE].std(0, ddof=1).mean()) for r in (1, 3.1, 7.1)]


def transfer(package, rng, contrasts, n=40):
    """Depth in the image divided by the true contrast, with the slowly varying coil removed by a disc-free series."""
    zero = np.mean([depth_map(package(scene(), rng))[32 + 6, 32 - 11] for _ in range(4 * n)])
    out = []
    for c in contrasts:
        clean = scene(c)
        d = np.mean([depth_map(package(clean, rng))[32 + 6, 32 - 11] for _ in range(n)])
        out.append((d - zero) / c)
    return out


CONTRASTS = (.05, .08, .10, .12, .16, .20, .30, .50, 1.0)
LIMITS = {"ratio": 20, "edge": 3.0, "length": 2.0, "uniformity": 87.5, "ghost": 3.0}


def picture_file(name, image):
    k = np.where(abs(axis) <= 58)[0]
    write_csv(name, ("x", "y", "v"), [(axis[i], axis[j], image[j, i]) for j in k for i in k])


def story(seed=59):
    """All numbers of the opening sheet and of the answer."""
    rng = np.random.default_rng(seed)
    out = {}
    for name, p in {"A": package_a, "B": package_b, "map": with_map(measured_map(rng))}.items():
        s = sheet(p, rng)
        s["limit"] = alarm(p, rng, 300)
        s["found"], s["depth"] = found(p, s["limit"], rng)
        s["noise"] = area_noise(p, rng)
        out[name] = s
    return out


def series(seed=60):
    """Weak discs of growing contrast: share of the contrast kept, share of the discs found."""
    rng = np.random.default_rng(seed)
    out = {}
    for name, p in {"A": package_a, "B": package_b}.items():
        lim = alarm(p, rng, 300)
        out[name] = (transfer(p, rng, CONTRASTS, 30), [found(p, lim, rng, c, n=40)[0] for c in CONTRASTS[:7]])
    return out


def new_rows(seed=66):
    """The five rows of the first sheet measured afresh for both packages; the map is made beforehand."""
    rng = np.random.default_rng(seed)
    packs = {"map": with_map(measured_map(rng)), "B": package_b}
    return {k: sheet(p, rng) for k, p in packs.items()}


def spread(limits, seed=67, n=150):
    """Mean depth and its scatter at the three places, and the signal-free depth there."""
    rng = np.random.default_rng(seed)
    out = {}
    for name, p in {"A": package_a, "B": package_b}.items():
        rows = []
        for clean in (scene(CONTRAST, SIZE), scene()):
            maps = np.array([depth_map(p(clean, rng)) for _ in range(n)])
            at = np.array([maps[:, np.hypot(X - x, Y - y) < 1.5].mean(1) for x, y in PLACES])
            rows += [float(at.mean()), float(at.std(1, ddof=1).mean())]
        out[name] = (limits[name], *rows)
    return out


def rim_noise(seed=68, n=150):
    """Scatter of one pixel in the centre and near the rim (43 to 48 mm)."""
    rng = np.random.default_rng(seed)
    rim = (R > 43) & (R < 48)
    out = {}
    for name, p in {"A even": lambda c, g: even(package_a(c, g)), "B": package_b}.items():
        stack = np.array([p(scene(), rng) for _ in range(n)]).std(0, ddof=1)
        out[name] = (float(stack[CENTRE].mean()), float(stack[rim].mean()))
    return out


def edge_without_noise():
    clean = even(abs(image_of(slot(), ghost=0)))
    after = alike(clean, 9, .25)
    return edge_width(clean), edge_width(after), clean[30, 36:42], after[30, 36:42]


def filters(seed=69, n=60):
    """Other programs on the same data: ratio, edge, evenness, discs found."""
    rng = np.random.default_rng(seed)
    packs = {"B, step 0.10": functools.partial(package_b, step=.10), "B, step 0.25": package_b,
             "variation 0.04": package_tv, "variation 0.12": functools.partial(package_tv, weight=.12)}
    out = {}
    for name, p in packs.items():
        r = sheet(p, rng, 20)
        out[name] = (r["ratio"], r["edge"], r["uniformity"], found(p, alarm(p, rng, 200), rng, n=n)[0])
    return out


def decision(seed=63, n=100):
    """New pictures, one disc in each, its place drawn by lot from three: discs found of n;
    and, in other pictures, the choice between two known places."""
    rng = np.random.default_rng(seed)
    out = {}
    for name, p in {"B": package_b, "map": with_map(measured_map(rng))}.items():
        lim, hits, right = alarm(p, rng, 300), 0, 0
        for _ in range(n):
            j = int(rng.integers(3))
            x, y = PLACES[j]
            hits += depth_map(p(one_disc(j), rng))[np.hypot(X - x, Y - y) < 3].max() > lim
            j = int(rng.integers(2))
            x, y = PLACES[j]
            d = depth_map(p(one_disc(j), rng))
            here, other = d[np.hypot(X - x, Y - y) < 1.5].mean(), d[np.hypot(X + x, Y - y) < 1.5].mean()
            right += here > other
        out[name] = (int(hits), int(right))
    return out


RIM = ((-36, 0), (0, 36), (26, -25))                         # mm, discs near the rim


def near_rim(seed=64, n=100):
    """Discs 36 mm from the centre: percent found at each of three places."""
    rng = np.random.default_rng(seed)
    clean = image_of(bottle(CONTRAST, SIZE, RIM))
    out = {}
    for name, p in {"A": package_a, "map": with_map(measured_map(rng))}.items():
        lim = alarm(p, rng, 300)
        maps = [depth_map(p(clean, rng)) for _ in range(n)]
        out[name] = [100 * float(np.mean([d[np.hypot(X - x, Y - y) < 3].max() > lim for d in maps])) for x, y in RIM]
    return out


def other_steps(seed=9):
    """Package B with a smaller step: printed ratio against discs found."""
    out = []
    for step in (.10, .15, .20):
        rng = np.random.default_rng(seed)
        p = functools.partial(package_b, step=step)
        out.append((step, sheet(p, rng, 20)["ratio"], found(p, alarm(p, rng, 300), rng)[0]))
    return out


def at_limit(ratio=20.0, seed=65):
    """Share found by package A when its two-image ratio stands exactly at the limit of the sheet."""
    global NOISE
    keep, NOISE = NOISE, coil(X, Y)[CENTRE].mean() / ratio
    try:
        rng = np.random.default_rng(seed)
        return found(package_a, alarm(package_a, rng, 300), rng)[0]
    finally:
        NOISE = keep


@functools.lru_cache(maxsize=None)
def one_disc(which):
    return image_of(bottle(CONTRAST, SIZE, PLACES[which:which + 1]))


def main():
    st, se, de = story(), series(), decision()
    write_output(__file__, "e_decision", ["100 new pictures with one disc", *(
        f"{k:4s} found {a}   right side chosen of two known places {b}" for k, (a, b) in de.items()),
        "discs 36 mm from the centre, percent found at three places",
        *(f"{k:4s} " + "  ".join(f"{v:.0f}" for v in r) for k, r in near_rim().items()),
        f"package A with the ratio exactly 20: found {100 * at_limit():.0f} %"])
    write_output(__file__, "f_steps", ["package B with a smaller step", *(
        f"step {a:.2f}: ratio {b:.0f}, found {100 * c:.0f} %" for a, b, c in other_steps())])
    lines = ["package     two-image  edge   length  uniformity  ghost   weak disc", "              ratio     mm     mm        %         %     found, %"]
    for n, s in st.items():
        lines.append(f"{n:10s} {s['ratio']:7.1f}  {s['edge']:5.2f}  {s['length']:5.2f}  {s['uniformity']:8.1f}  {s['ghost']:7.2f}  {100 * s['found']:8.0f}")
    write_output(__file__, "a_sheet", lines)
    lines = ["scatter from picture to picture (water = 1)", "package     one pixel   mean over 6 mm   mean over 14 mm"]
    lines += [f"{n:10s}  {s['noise'][0]:.4f}      {s['noise'][1]:.4f}           {s['noise'][2]:.4f}" for n, s in st.items()]
    lines += ["disc 6 mm, 12 %: mean depth, and depth that raises the alarm"]
    lines += [f"{n:10s}  {s['depth']:.4f}      {s['limit']:.4f}" for n, s in st.items()]
    lines += ["at the three places: limit, depth and scatter with disc, and without"]
    lines += [f"{n:10s}  " + "  ".join(f"{v:.4f}" for v in r) for n, r in spread({k: st[k]["limit"] for k in "AB"}).items()]
    lines += ["scatter of one pixel, centre and rim"]
    lines += [f"{n:10s}  {a:.4f}  {b:.4f}" for n, (a, b) in rim_noise().items()]
    a, b, c, d = edge_without_noise()
    lines += [f"edge without noise: {a:.2f} mm, after B {b:.2f} mm", "  before " + " ".join(f"{v:.2f}" for v in c),
              "  after  " + " ".join(f"{v:.2f}" for v in d)]
    write_output(__file__, "b_noise", lines)
    lines = ["program           ratio  edge mm  uniformity  found %"]
    lines += [f"{n:16s} {r[0]:6.0f}  {r[1]:6.2f}  {r[2]:8.1f}  {100 * r[3]:7.0f}" for n, r in filters().items()]
    write_output(__file__, "g_filters", lines)
    lines = ["new sheet   ratio  edge  length  uniformity  ghost"]
    lines += [f"{n:8s} {r['ratio']:7.1f}  {r['edge']:.2f}  {r['length']:.2f}  {r['uniformity']:.1f}  {r['ghost']:.2f}" for n, r in new_rows().items()]
    write_output(__file__, "h_new_rows", lines)
    lines = ["contrast   kept by A  kept by B   found by A  found by B"]
    for i, c in enumerate(CONTRASTS):
        f = f"{100 * se['A'][1][i]:8.0f} %  {100 * se['B'][1][i]:8.0f} %" if i < 7 else ""
        lines.append(f"{100 * c:6.0f} %   {se['A'][0][i]:8.2f}  {se['B'][0][i]:8.2f}   {f}")
    write_output(__file__, "c_series", lines)
    write_csv("ch59-found.csv", ("c", "a", "b"), [(100 * c, 100 * se["A"][1][i], 100 * se["B"][1][i]) for i, c in enumerate(CONTRASTS[:7])])
    write_csv("ch59-kept.csv", ("c", "a", "b"), [(100 * c, 100 * se["A"][0][i], 100 * se["B"][0][i]) for i, c in enumerate(CONTRASTS)])
    disc = image_of(bottle(CONTRAST, SIZE, PLACES[:1]))
    picture_file("ch59-scene-a.csv", package_a(disc, np.random.default_rng(3)))
    picture_file("ch59-scene-b.csv", package_b(disc, np.random.default_rng(4)))
    src = "companion/ch59/machine.py"
    rec = lambda v, u, n: {"value": round(float(v), 4), "unit": u, "note": n, "tag": "computed", "source": src, "retrieved": "2026-12-24"}  # noqa: E731
    publish("ch59", {
        "package_a_ratio": rec(st["A"]["ratio"], "", "two-image ratio, simulated package A"),
        "package_b_ratio": rec(st["B"]["ratio"], "", "two-image ratio, simulated package B (averages similar neighbours)"),
        "package_a_found": rec(st["A"]["found"], "", "share of discs 6 mm, 12 % weaker, found; 5 % of empty pictures give an alarm"),
        "package_b_found": rec(st["B"]["found"], "", "the same for package B"),
        "package_map_found": rec(st["map"]["found"], "", "the same for package A with a brightness map measured beforehand"),
        "package_map_uniformity": rec(st["map"]["uniformity"], "%", "uniformity of package A with the measured map"),
        "package_map_new_found": rec(de["map"][0] / 100, "", "new sheet: discs found of 100 new pictures, place drawn by lot from three, package A with map"),
        "package_b_new_found": rec(de["B"][0] / 100, "", "the same for package B"),
        "disc_contrast": {**rec(CONTRAST, "", "demand of the group: contrast of the weak disc"), "tag": "assumed"},
        "disc_diameter": {**rec(SIZE, "mm", "demand of the group: diameter of the weak disc"), "tag": "assumed"},
    })


if __name__ == "__main__":
    main()
