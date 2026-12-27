"""Lessons of chapter 59: what one number of an image test can hide.

    python companion/ch59/measures.py
"""
import math
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np
from scipy.ndimage import convolve
from scipy.special import ive

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bookdata import read, write_csv, write_output  # noqa: E402
from ch59 import machine as m  # noqa: E402

READ = read("ch13", "bench_readout_gradient")                # T/m


# [start: chance]
def at_least(k, n, p):
    """Chance of k or more successes in n independent trials, each with chance p."""
    return sum(math.comb(n, j) * p ** j * (1 - p) ** (n - j) for j in range(k, n + 1))


def any_false_rejection(tests, share):
    """Chance that a good machine fails at least one of several independent tests."""
    return 1 - (1 - share) ** tests
# [end: chance]


def fair(ratio, voxel, minutes, voxel0, minutes0):
    """Ratio that the same machine would give with another voxel and another time."""
    return ratio * voxel0 / voxel * math.sqrt(minutes0 / minutes)


# ---- two pictures with one printed ratio
SMOOTH = np.outer((1, 2, 1), (1, 2, 1)) / 16.0


def flat(contrast=0.0):
    water = m.bottle(contrast)
    k = np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(water)))
    c = m.N * m.FINE // 2
    k = k[c - 32:c + 32, c - 32:c + 32] / m.FINE ** 2
    return np.fft.fftshift(np.fft.ifft2(np.fft.ifftshift(k)))


def fine_noise(clean, rng):
    return m.package_a(clean, rng)


def coarse_noise(clean, rng):
    """2.67 times the noise, then the weighted mean of 3 x 3 pixels: the same scatter in one pixel."""
    s = m.NOISE / math.sqrt((SMOOTH ** 2).sum())
    n = rng.normal(0, s, (2, m.N, m.N))
    return convolve(abs(clean + n[0] + 1j * n[1]), SMOOTH, mode="nearest")


def texture(seed=61, n=200):
    rng = np.random.default_rng(seed)
    out = {}
    none, disc = flat(), flat(m.CONTRAST)
    for name, p in {"P": fine_noise, "Q": coarse_noise}.items():
        stack = np.array([p(none, rng) for _ in range(n)])
        region = [float(np.mean([convolve(i, np.full((w, w), 1 / w ** 2))[m.CENTRE].std() for i in stack[:40]])) for w in (1, 3, 5, 7)]
        ratio = float(np.mean([m.two_image_ratio(a, b) for a, b in zip(stack[:40:2], stack[1:40:2])]))
        lim = float(np.quantile([m.depth_map(i)[m.R < 38].max() for i in stack], .95))
        hit = []
        for _ in range(100):
            d = m.depth_map(p(disc, rng))
            hit += [d[np.hypot(m.X - x, m.Y - y) < 3].max() > lim for x, y in m.PLACES]
        out[name] = {"ratio": ratio, "region": region, "found": float(np.mean(hit))}
    return out


# ---- sharpness
def bars(width, shift, count=4):
    """Lines of `width` mm, as far apart as they are wide, sampled with pixels of 2 mm: brightest minus darkest."""
    x = (np.arange(m.N * 64) - m.N * 32) * m.PIXEL / 64
    s = (x - shift) + count * width
    water = ((s >= 0) & (s < 2 * count * width - width) & (np.floor(s / width) % 2 == 0)) * 1.0
    k = np.fft.fftshift(np.fft.fft(np.fft.ifftshift(water)))[m.N * 32 - 32:m.N * 32 + 32] / 64
    line = np.fft.fftshift(np.fft.ifft(np.fft.ifftshift(k))).real
    inside = (m.axis > shift - (count - 1) * width) & (m.axis < shift + (count - 2) * width)
    return line, float(line[inside].max() - line[inside].min())


def edge_numbers():
    clean = abs(m.image_of(m.slot(), ghost=0))
    k = np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(clean)))
    w = .5 + .5 * np.cos(2 * np.pi * (np.arange(m.N) - m.N // 2) / m.N)
    soft = np.fft.fftshift(np.fft.ifft2(np.fft.ifftshift(k * np.outer(w, w)))).real
    return m.edge_width(clean), m.edge_width(soft)


# ---- geometry
BEND = 2.5                                                   # mm at 50 mm from the centre (assumed)
SCALE = 1.02                                                 # read gradient 2 % too strong (assumed)


def seen(x, sign):
    """Place in the image of a point at x (mm) when the read gradient has the sign +1 or -1."""
    return SCALE * x + sign * BEND * (x / 50) ** 2


# ---- ghosts in the magnitude of noise
def rician_mean(true, sigma):
    a = true ** 2 / (4 * sigma ** 2)
    return sigma * math.sqrt(math.pi / 2) * ((1 + 2 * a) * ive(0, a) + 2 * a * ive(1, a))


# ---- evenness of an even picture
def even_reading(noise, seed=62, n=60):
    rng = np.random.default_rng(seed)
    use = m.R < 43
    one, area = [], []
    for _ in range(n):
        i = 1 + rng.normal(0, noise, (m.N, m.N))
        a = convolve(i, np.full((5, 5), 1 / 25))
        for v, out in ((i[use], one), (a[use], area)):
            out.append(100 * (1 - (v.max() - v.min()) / (v.max() + v.min())))
    return float(np.mean(one)), float(np.mean(area))


def main():
    lines = ["lesson a: ratio 40 with 20 mm3 in 4 min; ratio 66 with 45 mm3 in 5 min",
             f"  second machine at 20 mm3, 4 min: {fair(66, 45, 5, 20, 4):.1f}"]
    t = texture()
    lines += ["lesson b: noise of one pixel and of means over 3x3, 5x5, 7x7 pixels"]
    lines += [f"  {n}: ratio {s['ratio']:.1f}  " + "  ".join(f"{v:.4f}" for v in s["region"]) + f"  found {100 * s['found']:.0f} %" for n, s in t.items()]
    keep = flat(m.CONTRAST), flat()
    d = m.depth_map(abs(keep[0])) - m.depth_map(abs(keep[1]))
    kept = np.mean([d[np.hypot(m.X - x, m.Y - y) < 1.5].mean() for x, y in m.PLACES]) / m.CONTRAST
    coil = np.mean([m.coil(x, y) for x, y in m.PLACES])
    lines += [f"  depth ratio: spreading {kept:.2f}, coil at the place {coil:.2f}, product {kept * coil:.2f}"]
    e = edge_numbers()
    lines += [f"lesson c: edge 10 to 90 %: {e[0]:.2f} mm; after a Hann window {e[1]:.2f} mm; pixel 2 mm"]
    for w in (2, 3, 4):
        lines.append(f"  lines of {w} mm: contrast " + ", ".join(f"{bars(w, s)[1]:.2f} (shift {s} mm)" for s in (0, .5, 1, 1.5)))
    g = READ
    lines += [f"lesson d: field error for {BEND} mm: {BEND * 1e-3 * g * 1e6:.2f} uT = {BEND * 1e-3 * g / .05 * 1e6:.0f} ppm of 50 mT"]
    for x in (-50, -25, 0, 25, 50):
        a, b = seen(x, 1), seen(x, -1)
        lines.append(f"  {x:4d}  forward {a:7.2f}  reversed {b:7.2f}  mean {(a + b) / 2:7.2f}  half difference {(a - b) / 2:5.2f}")
    s = m.NOISE
    lines += ["lesson e: mean magnitude beside the phantom, noise 0.04"]
    for v in (0, .01, .015, .03, .10):
        r, r0 = rician_mean(v, s), rician_mean(0, s)
        lines.append(f"  ghost {100 * v:4.1f} %: mean {r:.5f}, minus floor {100 * (r - r0):.2f} %; from mean squares {100 * math.sqrt(v * v):.1f} %")
    lines += [f"  noise 0.01, ghost 3 %: difference of means {100 * (rician_mean(.03, .01) - rician_mean(0, .01)):.1f} %"]
    lines += ["lesson f: evenness read from a perfectly even picture (single pixels; 5 x 5 pixels)"]
    for q in (25, 50, 100):
        a, b = even_reading(1 / q)
        lines.append(f"  ratio {q:3d}: {a:.1f}   {b:.1f}")
    lines += ["lesson g: guessing among four places, 20 pictures"]
    lines += [f"  {k} or more right by chance: {at_least(k, 20, .25):.4f}" for k in (5, 8, 9, 10, 15)]
    lines += ["  95 or more found of 100, true share " + ", ".join(f"{p}: {at_least(95, 100, p):.3f}" for p in (.8, .9, .97, .98))]
    lines += ["lesson h: at least one false rejection"]
    lines += [f"  {n:3d} tests, 5 % each: {100 * any_false_rejection(n, .05):.1f} %;  0.5 % each: {100 * any_false_rejection(n, .005):.1f} %" for n in (1, 5, 10, 20)]
    lines += ["  bad part, 20 % chance to pass, tried 1, 3, 5 times: " + ", ".join(f"{100 * any_false_rejection(k, .2):.0f} %" for k in (1, 3, 5))]
    write_output(__file__, "d_lessons", lines)
    write_csv("ch59-many.csv", ("n", "five", "half"), [(n, 100 * any_false_rejection(n, .05), 100 * any_false_rejection(n, .005)) for n in range(1, 21)])
    write_csv("ch59-region.csv", ("w", "p", "q"), [(w, 1000 * a, 1000 * b) for w, a, b in zip((1, 3, 5, 7), t["P"]["region"], t["Q"]["region"])])
    disc = flat(m.CONTRAST)
    m.picture_file("ch59-texture-p.csv", fine_noise(disc, np.random.default_rng(11)))
    m.picture_file("ch59-texture-q.csv", coarse_noise(disc, np.random.default_rng(12)))
    for s_, name in ((0, "a"), (1, "b")):
        line, _ = bars(2, s_)
        write_csv(f"ch59-bars-{name}.csv", ("x", "v"), [(x, v) for x, v in zip(m.axis, line) if abs(x) <= 14])
    write_csv("ch59-chance.csv", ("k", "p"), [(k, 100 * (at_least(k, 20, .25) - at_least(k + 1, 20, .25))) for k in range(0, 14)])


if __name__ == "__main__":
    main()
