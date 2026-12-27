"""Chapter 46: pictures from too few or noisy samples, calculated in steps. Run it to write every number and plot:

    python companion/ch46/iterate.py

d = A x + noise. A is scaled so that its largest singular value is 1, so a gradient step may have the length 1.
Objective of the chapter: |A x - d|^2 / 2 + beta P(x). The data are the exact transform of polygons, not of pixels.
A picture array has y as its first index. A batch of pictures is one matrix: real parts first, imaginary parts below.
"""
from __future__ import annotations

import math
import os
import sys

for _name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_name, "4")
import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import publish, read, write_csv, write_output  # noqa: E402
from ch44.recon import DK, centred, picture_from_lines, spokes  # noqa: E402

N, PIXEL = 48, .002                               # picture 96 mm wide, pixel of the bench machine
LINES, FULL = 24, 101                             # recorded spokes; spokes of a full recording (chapter 13)
SIGMA = read("ch44", "bench_noise_per_sample")    # noise of one part of one sample, pulp = water = 1
SEG, TURN = 10, .2                                # segments of the orange; angle of the first membrane
STEP = 2 * math.pi / SEG
SPOT_R, SPOT_DEPTH = .0025, .13                   # radius (m) and depth of the spot below the pulp
RHO = .05                                         # splitting constant: changes the speed, not the answer
X, Y = np.meshgrid(centred(N) * PIXEL, centred(N) * PIXEL)
RADIUS, ANGLE = np.hypot(X, Y), np.arctan2(Y, X)


# ---------------------------------------------------------------- the object
def polygon(kx, ky, p):
    """Exact transform of a flat polygon, from its edges."""
    q = np.roll(p, -1, 0)
    k2, out = kx ** 2 + ky ** 2, np.zeros(np.shape(kx), complex)
    for (x0, y0), (x1, y1) in zip(p, q):
        a, b = x1 - x0, y1 - y0
        out += (kx * b - ky * a) * np.exp(-1j * np.pi * (kx * (x0 + x1) + ky * (y0 + y1))) * np.sinc(kx * a + ky * b)
    area = .5 * np.sum(p[:, 0] * q[:, 1] - q[:, 0] * p[:, 1])
    return np.where(k2 > 1e-9, 1j * out / (2 * np.pi * np.maximum(k2, 1e-12)), area)


def disc_corners(x, y, r, n=60):
    t = np.arange(n) * 2 * np.pi / n
    r = r * math.sqrt(2 * np.pi / (n * math.sin(2 * np.pi / n)))        # same area as the disc
    return np.c_[x + r * np.cos(t), y + r * np.sin(t)]


def segment(i, inner=.004, outer=.036, gap=.0016):
    a, b = TURN + i * STEP, TURN + (i + 1) * STEP
    s = lambda r: math.asin(gap / 2 / r)
    p = [(outer * math.cos(t), outer * math.sin(t)) for t in np.linspace(a + s(outer), b - s(outer), 9)]
    p += [(inner * math.cos(t), inner * math.sin(t)) for t in np.linspace(b - s(inner), a + s(inner), 3)]
    return np.array(p)


def place(i, r=.021):
    t = TURN + (i + .5) * STEP
    return r * math.cos(t), r * math.sin(t)


SPOT = place(3)


def orange(level=None):
    """Polygons and what each adds: peel and membranes 0.55, pulp 1."""
    level = np.ones(SEG) if level is None else level
    return [(disc_corners(0, 0, .042, 96), .55)] + [(segment(i), level[i] - .55) for i in range(SEG)]


def spot(centre=SPOT, depth=SPOT_DEPTH):
    return [(disc_corners(*centre, SPOT_R), -depth)]


def signal(shapes, kx, ky):
    return sum(a * polygon(kx, ky, p) for p, a in shapes)


def reference(shapes):
    """All 64 lines, no noise: what the bench machine could show at best."""
    kx, ky = np.meshgrid(centred(64) * DK, centred(64) * DK)
    im = picture_from_lines(signal(shapes, kx, ky), DK, DK)
    return im[8:56, 8:56]


# ---------------------------------------------------------------- the machine
_dtd = None


def differences():
    """D^T D of the differences to the next pixel, right and up."""
    global _dtd
    if _dtd is None:
        i, d = np.arange(N * N).reshape(N, N), np.zeros((N * N, N * N), "f4")
        for ax in (0, 1):
            j = np.roll(i, -1, ax)
            for p, q, v in ((i, i, 1), (j, j, 1), (i, j, -1), (j, i, -1)):
                np.add.at(d, (p.ravel(), q.ravel()), v)
        _dtd = d
    return _dtd


class Machine:
    """A for `count` full spokes of 127 samples. H = A^H A is real here, because every sample has its mirror image."""

    def __init__(self, count=LINES, noise=1.0):
        kx, ky, _ = spokes(count)
        self.kx, self.ky, self.count = kx[:, 1:].ravel(), ky[:, 1:].ravel(), count
        x = centred(N) * PIXEL
        self.ex, self.ey = [np.exp(-2j * np.pi * np.outer(k, x)) for k in (self.kx, self.ky)]
        wide = centred(2 * N) * PIXEL
        psf = (np.cos(2 * np.pi * np.outer(wide, self.ky)) @ np.cos(2 * np.pi * np.outer(self.kx, wide))
               - np.sin(2 * np.pi * np.outer(wide, self.ky)) @ np.sin(2 * np.pi * np.outer(self.kx, wide)))
        r, c = np.divmod(np.arange(N * N), N)
        h = psf[(r[:, None] - r) + N, (c[:, None] - c) + N]
        v = np.ones(N * N)
        for _ in range(100):
            v = h @ v
            top = np.linalg.norm(v)
            v /= top
        self.scale = 1 / math.sqrt(top)
        self.H = (h / top).astype("f4")
        self.sigma = noise * SIGMA / PIXEL ** 2 * self.scale
        self.size = self.kx.size
        self.expected = 2 * self.size * self.sigma ** 2                  # |noise|^2 on average
        back = (self.ey.conj()[:, :, None] * self.ex.conj()[:, None, :]).reshape(self.size, -1) * self.scale
        self.re, self.im = back.real.astype("f4"), back.imag.astype("f4")
        self.inverse = None

    def data(self, shapes, shift=0.0):
        """`shift`: every spoke is recorded this many samples further along itself, and the program does not know it."""
        t = np.repeat(np.pi * np.arange(self.count) / self.count, 127)
        h = np.hypot(self.kx[1] - self.kx[0], self.ky[1] - self.ky[0])
        return signal(shapes, self.kx + shift * h * np.cos(t), self.ky + shift * h * np.sin(t)) / PIXEL ** 2 * self.scale

    def grain(self, size, rng):
        """Samples of a pulp whose signal varies from grain to grain (1 mm) with the scatter `size`."""
        g = (np.arange(80) - 39.5) * .001
        gx, gy = np.meshgrid(g, g)
        rad, a = np.hypot(gx, gy), (np.arctan2(gy, gx) - TURN) % STEP
        inside = (rad > .004) & (rad < .036) & (rad * np.sin(np.minimum(a, STEP - a)) > .0008)
        v = size * rng.normal(size=gx.shape) * inside
        f = np.einsum("jy,yx,jx->j", np.exp(-2j * np.pi * np.outer(self.ky, g)), v, np.exp(-2j * np.pi * np.outer(self.kx, g)), optimize=True)
        return f * 1e-6 * np.sinc(self.kx * .001) * np.sinc(self.ky * .001) / PIXEL ** 2 * self.scale

    def forward(self, im):
        return np.einsum("jy,yx,jx->j", self.ey, im, self.ex, optimize=True) * self.scale

    def noise(self, rng, n):
        return self.sigma * (rng.normal(size=(n, self.size)) + 1j * rng.normal(size=(n, self.size)))

    def back(self, d):
        d = np.atleast_2d(d)
        a, b = d.real.astype("f4"), d.imag.astype("f4")
        return np.concatenate([a @ self.re - b @ self.im, a @ self.im + b @ self.re])

    def misfit(self, x, b, d):
        """|A x - d|^2 over its value for the true object."""
        q = np.sum(x * (x @ self.H), 1) - 2 * np.sum(x * b, 1)
        n = len(q) // 2
        return (q[:n] + q[n:] + np.sum(abs(np.atleast_2d(d)) ** 2, 1)) / self.expected


def pictures(x):
    n = len(x) // 2
    return (x[:n] + 1j * x[n:]).reshape(n, N, N)


def both(v):
    """One number per picture, given to its two parts."""
    n = len(v) // 2
    return np.tile(v[:n] + v[n:], 2)[:, None]


# [start: cg]
def conjugate(H, b, rounds, watch=None):
    """Conjugate gradients for H x = b, from x = 0."""
    x = np.zeros_like(b)
    r = b.copy()                      # remainder, brought back
    p = r.copy()                      # direction of the step
    size = both(np.sum(r * r, 1))
    for k in range(rounds):
        q = p @ H                     # one trip to the data and back
        a = size / both(np.sum(p * q, 1))
        x, r = x + a * p, r - a * q
        new = both(np.sum(r * r, 1))
        p, size = r + new / size * p, new
        if watch and watch(k + 1, x) is True:
            break
    return x
# [end: cg]


def gradient(H, b, rounds, watch):
    x = np.zeros_like(b)
    for k in range(rounds):
        x = x + b - x @ H
        watch(k + 1, x)


def first_enough(m, d, most=12, fixed=0):
    """Program A: stop as soon as the misfit is not larger than the noise; after `most` rounds in any case.
    With `fixed`, that number of rounds and no rule. Rounds `most` + 1 mean: the noise was not reached."""
    b, done = m.back(d), {}

    def watch(k, x):
        for i, v in enumerate(m.misfit(x, b, d)):
            if i not in done and (k == fixed or not fixed and (v <= 1 or k == most)):
                done[i] = (k if fixed or v <= 1 else most + 1, pictures(x)[i])
        return len(done) == len(b) // 2
    conjugate(m.H, b, fixed or most, watch)
    return np.array([done[i][1] for i in range(len(done))]), [done[i][0] for i in range(len(done))]


# [start: tv]
def edges(m, d, beta, rounds=60, watch=None):
    """Program B: |Ax-d|^2/2 + beta * (sum of sizes of differences), split."""
    b = m.back(d)
    n = len(b)
    if m.inverse is None:
        both_terms = m.H.astype(float) + RHO * differences()
        m.inverse = np.linalg.inv(both_terms).astype("f4")
    z = u = np.zeros((2, n, N, N), "f4")
    for k in range(rounds):
        t = z - u
        t = np.roll(t[0], 1, 1) - t[0] + np.roll(t[1], 1, 2) - t[1]
        x = (b + RHO * t.reshape(n, -1)) @ m.inverse       # picture
        im = x.reshape(n, N, N)
        v = u + [np.roll(im, -1, 1) - im, np.roll(im, -1, 2) - im]
        size = np.sum(v ** 2, 0)                           # differences
        size = np.sqrt(np.tile(size[:n // 2] + size[n // 2:], (2, 1, 1)))
        z = v * np.maximum(1 - beta / RHO / np.maximum(size, 1e-9), 0)
        u = v - z                                          # memory
        if watch:
            watch(k + 1, x)
    return x
# [end: tv]


def variation(x):
    im = x.reshape(-1, N, N)
    s = (np.roll(im, -1, 1) - im) ** 2 + (np.roll(im, -1, 2) - im) ** 2
    n = len(s) // 2
    return np.sqrt(s[:n] + s[n:]).sum((1, 2))


def fitting_beta(m, d, low=3e-4, high=1e-2, turns=8):
    """The beta whose picture differs from the data as much as the noise does (one file or the mean of a few)."""
    b = m.back(d)
    for _ in range(turns):
        mid = math.sqrt(low * high)
        low, high = (mid, high) if m.misfit(edges(m, d, mid, 40), b, d).mean() < 1 else (low, mid)
    return float(f"{math.sqrt(low * high):.2g}")


def error(im, ref):
    """Relative root mean square difference, in per cent."""
    return 100 * np.linalg.norm(np.atleast_3d(im - ref).reshape(-1, N * N), axis=1) / np.linalg.norm(ref)


# ---------------------------------------------------------------- the depth of a spot
def from_membrane():
    a = (ANGLE - TURN) % STEP
    return RADIUS * np.minimum(np.sin(a), np.sin(STEP - a))


WHICH = np.floor((ANGLE - TURN) % (2 * np.pi) / STEP).astype(int)
GAP = from_membrane()


def template(c, radius=SPOT_R):
    """Mean of the pulp around minus mean of the pixels in the spot: a row of weights."""
    d = np.hypot(X - c[0], Y - c[1])
    i = int(((math.atan2(c[1], c[0]) - TURN) % (2 * math.pi)) // STEP)
    ring = (d > radius + .002) & (d < radius + .006) & (WHICH == i) & (GAP > .0022) & (RADIUS > .012) & (RADIUS < .0335)
    s = d < radius
    return (ring / ring.sum() - s / s.sum()).ravel()


def erased(im, c):
    """The picture without any trace of a spot at c: that circle gets the mean of the pulp around it."""
    d, i = np.hypot(X - c[0], Y - c[1]), int(((math.atan2(c[1], c[0]) - TURN) % (2 * math.pi)) // STEP)
    pulp = (WHICH == i) & (GAP > .0022) & (RADIUS > .012) & (RADIUS < .0335)
    out = im.copy()
    out[(d < .0055) & pulp] = np.mean(im[(d >= .0055) & (d < .0095) & pulp])
    return out


PLACES = [(X[j, i], Y[j, i]) for j, i in np.ndindex(N, N) if .014 <= RADIUS[j, i] <= .031 and GAP[j, i] >= .0045]
EVERYWHERE = np.array([template(c) for c in PLACES])
HERE_K = int(np.argmin([np.hypot(a - SPOT[0], b - SPOT[1]) for a, b in PLACES]))


def depths(im):
    """Depth at every place where a spot could be, one row per picture."""
    return abs(im).reshape(len(im), -1) @ EVERYWHERE.T


def write_image(name, im):
    write_csv(name, ("x", "y", "v"), [(i, j, abs(im[j, i])) for j in range(N) for i in range(N)])


def ms(v):
    return f"{np.mean(v):.3f} +- {np.std(v):.3f}"


# ---------------------------------------------------------------- the story file
def story(m):
    """Hadi's file: the most ordinary of 40 noise draws. Rule, written down before looking: of the draws with seeds 1 to 40
    take the one whose depths in A and in B lie nearest to their means, each distance counted in its own scatter.
    Means and scatter come from 400 other draws."""
    clean = m.data(orange() + spot())

    def both_depths(d, beta):
        a, k = first_enough(m, d)
        return a, k, depths(a)[:, HERE_K], depths(pictures(edges(m, d, beta)))[:, HERE_K]
    beta = fitting_beta(m, clean + m.noise(np.random.default_rng(1000), 8))
    da, db = both_depths(clean + m.noise(np.random.default_rng(1001), 400), beta)[2:]
    files = np.concatenate([clean + m.noise(np.random.default_rng(seed), 1) for seed in range(1, 41)])
    a, k, fa, fb = both_depths(files, beta)
    far = ((fa - da.mean()) / da.std()) ** 2 + ((fb - db.mean()) / db.std()) ** 2
    i = int(far.argmin())
    own = fitting_beta(m, files[i:i + 1])
    note = [f"400 draws of the drawing with spot, weight {beta}: depth A {ms(da)}, B {ms(db)}, correlation {np.corrcoef(da, db)[0, 1]:.2f}",
            f"nearest of 40 to both means: seed {i + 1}, {math.sqrt(far[i]):.2f} scatters away: A {fa[i]:.3f}, B {fb[i]:.3f}",
            f"share of the 400 at least as far from the middle: {np.mean(((da - da.mean()) / da.std()) ** 2 + ((db - db.mean()) / db.std()) ** 2 >= far[i]):.2f}"]
    return i + 1, files[i:i + 1], a[i], k[i], own, note


# ---------------------------------------------------------------- lessons
def a_hand():
    out = ["one measurement: 2 x1 + x2 = 4"]
    t = np.linspace(-1, 3, 400001)
    x1, x2 = t, 4 - 2 * t
    for name, p in (("sum of squares", x1 ** 2 + x2 ** 2), ("sum of sizes", abs(x1) + abs(x2)), ("size of the difference", abs(x1 - x2))):
        i = p.argmin()
        out.append(f"{name}: x1 {x1[i]:.3f}, x2 {x2[i]:.3f}, penalty {p[i]:.3f}, measured again {2 * x1[i] + x2[i]:.2f}")
    b = np.array([.25, .5, 1, 2, 4])
    for v in b:                                     # squares: x = 4 a/(5+beta); sizes: x1 = (8-beta)/4 while x2 = 0
        out.append(f"weight {v}: squares {8 / (5 + v):.3f}, {4 / (5 + v):.3f} -> {20 / (5 + v):.2f}; sizes {(8 - v) / 4:.3f}, 0 -> {(8 - v) / 2:.3f}")
    write_output(__file__, "a_hand", out)


def b_step():
    out, x, a = ["2 x1 + x2 = 4, step 0.1, from (0, 0) and from (0, 3)"], np.zeros(2), np.array([2., 1.])
    y = np.array([0., 3.])
    for k in range(7):
        out.append(f"round {k}: ({x[0]:.3f}, {x[1]:.3f}) misses {4 - a @ x:.4f}; ({y[0]:.3f}, {y[1]:.3f}) misses {4 - a @ y:.4f}")
        x, y = x + .1 * a * (4 - a @ x), y + .1 * a * (4 - a @ y)
    write_output(__file__, "b_step", out)


def c_turn(m, d, ref):
    out = ["strong and weak: factors 1 and 0.2, true (1, 1), data 1 and 0.4 (noise 0 and +0.2)"]
    for k in (0, 1, 5, 10, 17, 30, 60, 100, 200):
        x2 = 2 * (1 - .96 ** k)
        out.append(f"  round {k}: x2 {x2:.2f}, error {abs(x2 - 1):.2f}, misses the data by {.4 - .2 * x2:.3f}")
    b, rows, keep = m.back(d), {}, {}
    for name, f, n in (("gradient", gradient, 400), ("conjugate", conjugate, 60)):
        rows[name] = []
        f(m.H, b, n, lambda k, x: (rows[name].append((k, error(pictures(x)[0], ref)[0], m.misfit(x, b, d)[0])),
                                   keep.__setitem__((name, k), pictures(x)[0])))
        r = np.array(rows[name])
        best, stop = r[r[:, 1].argmin()], r[np.argmax(r[:, 2] <= 1)]
        out.append(f"{name}: smallest error {best[1]:.1f} % at round {best[0]:.0f}; misfit reaches the noise at round {stop[0]:.0f} "
                   f"(error {stop[1]:.1f} %, misfit {stop[2]:.2f})")
        for k in (1, 2, 3, 4, 5, 6, 8, 10, 20, 40, 60, 100, 200, 400):
            if k <= n:
                out.append(f"  round {k}: error {r[k - 1, 1]:.1f} %, misfit {r[k - 1, 2]:.3f}")
    w = np.linalg.eigvalsh(m.H.astype(float))
    out.append(f"{m.size} samples, {w.size} pixels; squared singular values: middle {np.median(w):.1e}, "
               f"over 0.01 {np.sum(w > .01)}, over 0.001 {np.sum(w > .001)}, over 0.1 {np.sum(w > .1)}")
    write_csv("ch46-turn.csv", ("k", "e", "m"), rows["conjugate"])
    write_csv("ch46-turn-gradient.csv", ("k", "e", "m"), rows["gradient"])
    for k in (2, 5, 40):
        write_image(f"ch46-round{k}.csv", keep["conjugate", k])
    write_output(__file__, "c_turn", out)
    return rows


def d_cg():
    H, b = np.array([[2., 1.], [1., 1.]]), np.array([4., 3.])
    out, x, r = ["H = (2 1; 1 1), b = (4, 3), answer (1, 2)"], np.zeros(2), b.copy()
    p = r.copy()
    for k in (1, 2):
        q = H @ p
        a = r @ r / (p @ q)
        new = r - a * q
        x = x + a * p
        g = new @ new / (r @ r)
        out.append(f"round {k}: p ({p[0]:.4f}, {p[1]:.4f}), Hp ({q[0]:.4f}, {q[1]:.4f}), length {a:.4f}, x ({x[0]:.4f}, {x[1]:.4f}), "
                   f"missing ({new[0]:.4f}, {new[1]:.4f}), share of the old direction {g:.5f}")
        p, r = new + g * p, new
    x = np.zeros(2)
    for k in range(1, 11):                          # steepest descent with the best length of every step
        r = b - H @ x
        x = x + r @ r / (r @ H @ r) * r
        if k in (1, 2, 3, 5, 10):
            out.append(f"plain gradient, best step length, round {k}: ({x[0]:.4f}, {x[1]:.4f}), distance {np.hypot(x[0] - 1, x[1] - 2):.4f}")
    n, ch = 256, 32
    rows = ch * n * n / 4
    out.append(f"A written out, {n} x {n}, {ch} channels, R = 4: {rows:.0f} x {n * n}, {rows * n * n:.2e} numbers, {rows * n * n * 8 / 1e9:.0f} GB; "
               f"data {rows * 8 / 1e6:.1f} MB")
    write_output(__file__, "d_cg", out)


def soft(v, t):
    return np.sign(v) * np.maximum(abs(v) - t, 0)


def few_waves(n, ks):
    return np.exp(-2j * np.pi * np.outer(ks, np.arange(n)) / n) / math.sqrt(n)


def e_soft():
    F = few_waves(5, [-1, 0, 1])
    H, true = np.real(F.conj().T @ F), np.array([0, 5., 0, 0, 0])
    b, x = H @ true, np.zeros(5)
    out = [f"five pixels, three samples; leak factors {np.round(H[0], 3)}", f"picture from the samples: {np.round(b, 2)}"]
    rows = [[*b]]
    for k in range(1, 41):
        v = x + b - H @ x
        x = soft(v, 1.0)
        if k <= 4 or k in (10, 40):
            out.append(f"round {k}: after the data step {np.round(v, 2)}, after the threshold {np.round(x, 2)}, misfit {np.sqrt((x - true) @ H @ (x - true)):.2f}")
            rows += [[*v], [*x]]
    write_csv("ch46-soft.csv", ("n", *"abcdefg"), [(i, *[r[i] for r in rows[:7]]) for i in range(5)])
    # plain and accelerated on a line of 64 pixels
    rng = np.random.default_rng(1)
    F = few_waves(64, np.sort(rng.permutation(64)[:24]))
    H, true = F.conj().T @ F, np.zeros(64)
    true[rng.permutation(64)[:4]] = 5, -4, 3, 2
    b, beta = H @ true, .05
    cs = lambda v, t: v / np.maximum(abs(v), 1e-30) * np.maximum(abs(v) - t, 0)
    cost = lambda x: .5 * np.real(np.vdot(x - true, H @ (x - true))) + beta * abs(x).sum()

    def run(fast, n):
        x = z = np.zeros(64, complex)
        t, c = 1.0, []
        for _ in range(n):
            new = cs(z + b - H @ z, beta)
            s = (1 + math.sqrt(1 + 4 * t * t)) / 2 if fast else 1.0
            z = new + (t - 1) / s * (new - x)
            x, t = new, s
            c.append(cost(x))
        return np.array(c), x
    slow, x = run(False, 6000)
    quick, _ = run(True, 1000)
    low = min(slow.min(), quick.min())
    for part in (.01, .001):
        out.append(f"64 pixels, 24 samples, 4 values: cost within {part} of the lowest: plain {np.argmax(slow < low * (1 + part)) + 1} rounds, "
                   f"with momentum {np.argmax(quick < low * (1 + part)) + 1}")
    keep, counts, rise = (b, H, true, beta, low), [], 0
    for seed in range(20):
        rng = np.random.default_rng(100 + seed)
        F = few_waves(64, np.sort(rng.permutation(64)[:24]))
        H, true = F.conj().T @ F, np.zeros(64)
        true[rng.permutation(64)[:4]] = 5, -4, 3, 2
        b = H @ true
        p, q = run(False, 3000)[0], run(True, 1000)[0]
        low = min(p.min(), q.min())
        counts.append((np.argmax(p < low * 1.01) + 1, np.argmax(q < low * 1.01) + 1))
        rise += np.any(np.diff(q[:200]) > 1e-9 * low)
    c = np.array(counts)
    out.append(f"20 such problems, within 0.01: plain median {np.median(c[:, 0]):.0f} ({c[:, 0].min()} to {c[:, 0].max()}), "
               f"with momentum {np.median(c[:, 1]):.0f} ({c[:, 1].min()} to {c[:, 1].max()}); momentum raises the cost for some rounds in {rise} of 20")
    b, H, true, beta, low = keep
    out.append(f"largest wrong pixel {abs(x[true == 0]).max():.4f}; values {np.round(np.real(x[true != 0]), 2)} for {true[true != 0]}")
    write_output(__file__, "e_soft", out)


def f_split():
    out = ["ten steps of 0.1 or one step of 1: sizes 1.0 and 1.0; squares %.2f and %.2f" % (10 * .1 ** 2, 1.0),
           "two pixels measured as 4 and 1, weight 1 on the size of their difference -> (3, 2)"]
    z = u = 0.0
    for k in range(1, 13):
        w = 1.5 + .5 * (z - u)                     # minimum of (w-3)^2/4 + 0.25 (w - z + u)^2
        z = float(soft(w + u, 2.0))
        u = u + w - z
        out.append(f"round {k}: difference {w:.4f}, copy {z:.4f}, memory {u:.4f}, pixels ({2.5 + w / 2:.3f}, {2.5 - w / 2:.3f})")
    out.append(f"spot of radius r pixels: loses 2 beta / r of its depth when all samples are there; r = {SPOT_R / PIXEL} and r = 5: ratio {5 / (SPOT_R / PIXEL):.0f}")
    n, a = N, centred(N)
    sub = (np.arange(8) + .5) / 8 - .5
    f = np.mean([[np.hypot(a[None, :] + u, a[:, None] + v) < 10 for u in sub] for v in sub], axis=(0, 1))

    class Plain:                                    # all samples there: A^H A = 1
        H, inverse = np.eye(n * n, dtype="f4"), None
        back = staticmethod(lambda d: d)
    x = edges(Plain, np.concatenate([f.reshape(1, -1), 0 * f.reshape(1, -1)]).astype("f4"), .5, 1500).reshape(2, n, n)[0]
    lost, up = 1 - x[22:27, 22:27].mean(), x[:3].mean()
    out.append(f"disc of radius 10, depth 1, weight 0.5, 48 x 48: inside loses {lost:.4f} (2 beta / r = 0.1000), "
               f"surroundings rise {up:.4f} (2 pi r beta / their area = {math.pi * 10 / (n * n - math.pi * 100):.4f}); depth loses {lost + up:.4f}")
    write_output(__file__, "f_split", out)


def g_count(tries=100):
    """How often the smallest sum of sizes IS the object, 64 pixels, no noise."""
    n, rng = 64, np.random.default_rng(46)
    out, table = ["share of 100 objects found again (error under 1 %), 64 pixels"], {}

    def found(s, pick):
        true = np.zeros((tries, n))
        mask = np.zeros((tries, n))
        for i in range(tries):
            true[i, rng.permutation(n)[:s]] = rng.normal(size=s)
            mask[i, pick()] = 1
        f = np.fft.fft(true)
        z = u = np.zeros((tries, n), complex)
        for _ in range(700):
            v = np.fft.fft(z - u)
            x = np.fft.ifft(np.where(mask > 0, f, v))
            w = x + u
            z = w / np.maximum(abs(w), 1e-30) * np.maximum(abs(w) - .1, 0)
            u = w - z
        return np.mean(np.linalg.norm(x - true, axis=1) < .01 * np.linalg.norm(true, axis=1))
    counts = (8, 12, 16, 24, 32, 40, 48)
    for s in (2, 4, 8, 16):
        table[s] = [found(s, lambda: rng.permutation(n)[:c]) for c in counts]
        out.append(f"{s} pixels not zero: " + ", ".join(f"{c} samples {100 * v:.0f}" for c, v in zip(counts, table[s])))
    for s in (1, 2, 4):
        out.append(f"every second sample (32), {s} pixels not zero: {100 * found(s, lambda: np.arange(0, n, 2)):.0f}")
    from scipy.optimize import linprog
    good = 0
    for _ in range(100):
        true = np.zeros(n)
        true[rng.permutation(n)[:8]] = rng.normal(size=8)
        F = few_waves(n, rng.permutation(n)[:16])
        A = np.vstack([F.real, F.imag])
        x = linprog(np.ones(2 * n), A_eq=np.hstack([A, -A]), b_eq=A @ true, bounds=(0, None), method="highs").x
        good += np.linalg.norm(x[:n] - x[n:] - true) < .01 * np.linalg.norm(true)
    out.append(f"8 pixels not zero, 16 samples, program told that the object is real: {good}")
    write_csv("ch46-count.csv", ("m", "a", "b", "c", "d"), [(c, *[100 * table[s][i] for s in table]) for i, c in enumerate(counts)])
    write_output(__file__, "g_count", out)


def h_weight(m, d, beta, ref, n=40):
    out = [f"beta from the noise rule: {beta}"]
    rng = np.random.default_rng(8)
    own = place(8)
    at = int(np.argmin([np.hypot(a - own[0], c - own[1]) for a, c in PLACES]))
    with_, empty = m.data(orange() + spot(own, .20)), m.data(orange())      # Maryam's own drawing: spot 0.20 in segment 9
    e = m.noise(rng, n)
    b1 = m.back(d)
    rows = []
    for f in (0.125, .25, .5, 1, 2, 4):
        x = edges(m, d, f * beta, 1000)
        im = pictures(x)[0]
        more = 300 if f < .5 else 60
        s = depths(pictures(edges(m, with_ + e, f * beta, more)))
        t = depths(pictures(edges(m, empty + e, f * beta, more)))
        rows.append((f, m.misfit(x, b1, d)[0], error(im, ref)[0], depths(im[None])[0][HERE_K], s[:, at].mean(), t[:, at].mean(),
                     s[:, at].std(), np.quantile(t.max(1), .95), np.sum(s[:, at] > np.quantile(t.max(1), .95))))
        out.append("weight x%.3f: misfit %.2f, error %.1f %%, depth in the file %.3f; %d files: with spot %.3f +- %.3f, without %.3f, "
                   "deepest anywhere without (95 %%) %.3f, spot over it in %d" % (*rows[-1][:4], n, rows[-1][4], rows[-1][6], rows[-1][5], rows[-1][7], rows[-1][8]))
        if f in (.25, 1, 4):
            write_image(f"ch46-weight{f}.csv", im)
    write_csv("ch46-weight.csv", ("f", "m", "e", "own", "s", "t", "sd", "q", "c"), rows)
    # leave out every sixth spoke and predict it
    spoke = np.arange(m.size) // 127
    out.append("samples left out (4 of 24 spokes at a time), misfit per sample over the noise:")
    score = {f: 0.0 for f in (.125, .25, .5, 1, 2, 4)}
    for g in range(6):
        keep = spoke % 6 != g
        part = Machine.__new__(Machine)
        part.__dict__.update(m.__dict__)
        part.re, part.im = m.re * keep[:, None], m.im * keep[:, None]
        part.H = part.re.T @ part.re + part.im.T @ part.im
        part.inverse = None
        for f in score:
            im = pictures(edges(part, d * keep, f * beta, 300))[0]
            score[f] += np.sum(abs(m.forward(im) - d[0])[~keep] ** 2) / m.expected
    out.append("  " + ", ".join(f"x{f}: {v:.3f}" for f, v in score.items()))
    write_output(__file__, "h_weight", out)
    return rows, score


def spotless(m, im_b, beta, n=400):
    """Both programs on n files made from one picture alone: the limits and the values at the ring."""
    base, rng, a, b = m.forward(im_b), np.random.default_rng(10), [], []
    for _ in range(n // 100):
        y = base + m.noise(rng, 100)
        a.append(depths(first_enough(m, y)[0]))
        b.append(depths(pictures(edges(m, y, beta))))
    a, b = np.concatenate(a), np.concatenate(b)
    return dict(a=a, b=b, la=np.quantile(a.max(1), .95), lb=np.quantile(b.max(1), .95))


def i_insert(m, im_b, beta, null, n=100):
    """Spots of known depth at one place in every segment, added to the samples of picture B. File j: segment j mod 10."""
    la, lb = null["la"], null["lb"]
    out, rng = [f"object = picture B, circle erased, {n} files each; limits from 400 spotless files: A {la:.3f}, B {lb:.3f}"], np.random.default_rng(9)
    base, e = m.forward(im_b), m.noise(rng, n)
    where = np.array([int(np.argmin([np.hypot(a - x, b - y) for a, b in PLACES])) for x, y in (place(i) for i in range(SEG))])
    at, kept, rows = where[np.arange(n) % SEG], {}, []
    for depth in (0, .07, .13, .20, .30):
        s = np.array([m.data(spot(place(i), depth)) if depth else 0 * base for i in range(SEG)])
        d = base + e + s[np.arange(n) % SEG]
        a, b = [depths(v)[np.arange(n), at] for v in (first_enough(m, d)[0], pictures(edges(m, d, beta)))]
        kept[depth] = a, b
        ra, rb = [(v - v0).mean() / depth if depth else 0 for v, v0 in ((a, kept[0][0]), (b, kept[0][1]))]
        rows.append((depth, a.mean(), a.std(), ra, np.sum(a > la), b.mean(), b.std(), rb, np.sum(b > lb)))
        out.append(f"depth {depth}: A {ms(a)}, share {ra:.2f}, found {rows[-1][4]}; B {ms(b)}, share {rb:.2f}, found {rows[-1][8]}")
    found = []
    for i in range(SEG):                            # 100 files at every place
        y = base + m.data(spot(place(i), .13)) + m.noise(rng, 100)
        found.append(int(np.sum(depths(first_enough(m, y)[0])[:, where[i]] > la)))
    out.append(f"depth 0.13, 100 files at each of the ten places, found by A: {found}")
    write_output(__file__, "i_insert", out)
    return rows


def j_answer(m, d, im_a, im_b, beta, ref, k, seed, note, null, share, n=400):
    out = note + [f"story file: noise seed {seed}, program A stops after {k} rounds, beta {beta}"]
    b, la, lb = m.back(d), null["la"], null["lb"]
    flat = lambda im: np.concatenate([im.real.reshape(1, -1), im.imag.reshape(1, -1)]).astype("f4")
    da, db = depths(im_a[None])[0], depths(im_b[None])[0]
    out.append(f"misfit A {m.misfit(flat(im_a), b, d)[0]:.2f}, B {m.misfit(flat(im_b), b, d)[0]:.2f} of the noise")
    out.append(f"total error: A {error(im_a, ref)[0]:.1f} %, B {error(im_b, ref)[0]:.1f} %")
    seen, top = da[HERE_K], int(da.argmax())
    out.append(f"depth at the ring: A {seen:.3f}, B {db[HERE_K]:.3f}; deepest of {len(PLACES)} places in A {da.max():.3f}, "
               f"{1000 * np.hypot(PLACES[top][0] - SPOT[0], PLACES[top][1] - SPOT[1]):.1f} mm from the spot")
    q = np.array([np.hypot(a - SPOT[0], c - SPOT[1]) > .006 for a, c in PLACES])
    out.append(f"deepest place farther than 6 mm from it: A {da[q].max():.3f}, B {db[q].max():.3f}")
    raw = spotless(m, im_b, beta)["a"]
    out.append(f"object B as it is, {n} files: limit A {np.quantile(raw.max(1), .95):.3f}; {seen:.3f} or deeper somewhere in {np.sum(raw.max(1) >= seen)}, "
               f"farther than 6 mm from the ring in {np.sum(raw[:, q].max(1) >= seen)}; at the ring {ms(raw[:, HERE_K])}")
    a0, b0 = null["a"], null["b"]
    out.append(f"object B, circle erased, {n} files: A here {ms(a0[:, HERE_K])}, deepest anywhere {ms(a0.max(1))}, limit {la:.3f}; B here {ms(b0[:, HERE_K])}, limit {lb:.3f}")
    out.append(f"  A at least {seen:.3f} deep somewhere in {np.sum(a0.max(1) >= seen)} of {n}, at the ring in {np.sum(a0[:, HERE_K] >= seen)}")
    off = a0[:, HERE_K].mean()
    added = round((seen - off) / share, 2)
    out.append(f"  first estimate of the depth ({seen:.3f} - {off:.3f}) / {share:.2f} = {(seen - off) / share:.3f}; added {added}")
    empty = erased(im_b, PLACES[HERE_K])
    rng, base, pa, pb = np.random.default_rng(14), m.forward(empty), [], []
    for _ in range(n // 100):
        y = base + m.data(spot(depth=added)) + m.noise(rng, 100)
        pa.append(depths(first_enough(m, y)[0])[:, HERE_K])
        pb.append(depths(pictures(edges(m, y, beta)))[:, HERE_K])
    pa, pb = np.concatenate(pa), np.concatenate(pb)
    out.append(f"object with this spot added, {n} files: A here {ms(pa)}, found {np.sum(pa > la)}; B here {ms(pb)}, found {np.sum(pb > lb)}")
    back = (pa.mean() - off) / added
    est, sd = (seen - off) / back, pa.std() / back
    out.append(f"share at this place {back:.3f}: depth {est:.3f}; scatter of A {pa.std():.3f} / share = {sd:.3f}; drawn {SPOT_DEPTH}")
    # one assumption changed at a time, on Hadi's drawing
    rng, rows = np.random.default_rng(11), []

    def row(name, noise=1, level=None, grain=None, shift=0, fixed=0, radius=SPOT_R):
        keep = m.sigma, m.expected
        m.sigma, m.expected = keep[0] * noise, keep[1] * noise ** 2
        y = m.noise(rng, 200) + (0 if grain is None else grain)
        t = EVERYWHERE if radius == SPOT_R else np.array([template(c, radius) for c in PLACES])
        shapes = [(disc_corners(*SPOT, radius), -SPOT_DEPTH)]
        v = [first_enough(m, m.data(orange(level) + s, shift) + y, fixed=fixed) for s in ([], shapes)]
        w = [edges(m, m.data(orange(level) + s, shift) + y, beta * noise) for s in ([], shapes)] if name in ("nothing", "6 mm") else None
        m.sigma, m.expected = keep
        a, c = [abs(q[0]).reshape(200, -1) @ t.T for q in v]
        lim = np.quantile(a.max(1), .95)
        text = (f"{name}: limit A {lim:.3f}, spot shown {c[:, HERE_K].mean():.3f}, found {np.sum(c[:, HERE_K] > lim)} of 200; "
                f"{seen:.3f} or deeper without spot {np.sum(a.max(1) >= seen)} of 200; rounds {np.median(v[0][1]):.0f}, noise never reached in {np.sum(np.array(v[0][1]) > 12)}")
        if w:
            f, g = [abs(pictures(q)).reshape(200, -1) @ t.T for q in w]
            text += f"; B limit {np.quantile(f.max(1), .95):.3f}, found {np.sum(g[:, HERE_K] > np.quantile(f.max(1), .95))}"
        out.append(text)
    row("nothing")
    row("segments differ by 5 %", level=1 + .05 * np.random.default_rng(3).normal(size=SEG))
    grains = np.concatenate([np.repeat(m.grain(.10, np.random.default_rng(40 + i))[None], 10, 0) for i in range(20)])
    row("pulp varies by 10 %, grains of 1 mm, 20 patterns", grain=grains)
    row("spokes shifted by 0.1 sample", shift=.1)
    row("spokes shifted by half a sample", shift=.5)
    row("noise 1.5 times", noise=1.5)
    row("noise 1.5 times, always 5 rounds", noise=1.5, fixed=5)
    row("4 mm", radius=.002)
    row("6 mm", radius=.003)
    write_output(__file__, "j_answer", out)
    bins = np.arange(0, .1501, .01)
    h = [np.histogram(v, bins)[0] * 100 / n for v in (a0.max(1), pa, pb)]
    write_csv("ch46-answer.csv", ("x", "a", "b", "c"), [(bins[i] + .005, *[v[i] for v in h]) for i in range(len(bins) - 1)])
    return seen


def k_time(n=24):
    """The same 96 seconds: many spokes once, or fewer spokes more often."""
    out, rng = [f"96 s, one spoke per second, {n} files each"], np.random.default_rng(12)
    ref = reference(orange() + spot())
    for count, times in ((96, 1), (48, 2), (24, 4), (12, 8)):
        m = Machine(count, 1 / math.sqrt(times))
        e, w, o = m.noise(rng, n), m.data(orange() + spot()), m.data(orange())
        line = f"{count} spokes x {times}: "
        beta = fitting_beta(m, w + e[:8])
        for name, f in (("least squares, stopped", lambda y: first_enough(m, y, 25)[0]), (f"edge penalty {beta}", lambda y: pictures(edges(m, y, beta)))):
            p, q = f(w + e), f(o + e)
            s, t = depths(p)[:, HERE_K], depths(q)[:, HERE_K]
            line += f"{name}: error {error(p, ref).mean():.1f} %, depth {s.mean() - t.mean():.3f}, over its scatter {(s.mean() - t.mean()) / s.std():.1f}; "
        out.append(line)
    for loud in (2, 4):
        for count, times in ((96, 1), (24, 4)):
            m = Machine(count, loud / math.sqrt(times))
            y = m.data(orange() + spot()) + m.noise(rng, n)
            out.append(f"noise {loud} times, {count} spokes x {times}: edge penalty, error {error(pictures(edges(m, y, fitting_beta(m, y[:8], high=.1))), ref).mean():.1f} %")
    write_output(__file__, "k_time", out)


def l_rank():
    out = ["2 4 / 3 ?: one row a multiple of the other -> 6"]
    te = np.arange(1, 33) * .01
    book = np.array([np.exp(-te / t) for t in np.geomspace(.02, .4, 200)])
    book /= np.linalg.norm(book, axis=1)[:, None]
    s, V = np.linalg.svd(book, full_matrices=False)[1:]
    out.append("200 decays, T2 20 to 400 ms, 32 times: share of the energy in 1, 2, 3, 4 vectors " +
               ", ".join(f"{v:.5f}" for v in np.cumsum(s ** 2)[:4] / np.sum(s ** 2)))
    out.append(f"chapter 17: 5 vectors of the fingerprints {read('ch17', 'fingerprint_share_5_vectors')}")
    T, L = len(te), 8
    t2 = np.array([80, 90, 100, 110, 120, 80, 95, 105, 115, 125]) / 1e3
    shapes = [orange()[0]] + orange()[1:]
    amp = [[.55 * math.exp(-t / .04) if i == 0 else math.exp(-t / t2[i - 1]) - .55 * math.exp(-t / .04) for t in te] for i in range(SEG + 1)]
    amp = np.array(amp)
    kx1, _, _ = spokes(1)
    k = kx1[0, 1:]
    golden = np.deg2rad(111.246)
    x = centred(N) * PIXEL
    rng, frames = np.random.default_rng(13), []
    sig = SIGMA / PIXEL ** 2
    lone = (disc_corners(*place(6), .004), -.3)     # a dark place in frame 12 only
    for i in range(T):
        a = golden * (np.arange(L) + i * L)
        kx, ky = np.outer(np.cos(a), k).ravel(), np.outer(np.sin(a), k).ravel()
        E = (np.exp(-2j * np.pi * np.outer(kx, x)), np.exp(-2j * np.pi * np.outer(ky, x)))
        d = sum(amp[j, i] * polygon(kx, ky, p) for j, (p, _) in enumerate(shapes)) / PIXEL ** 2
        d = d + sig * (rng.normal(size=d.size) + 1j * rng.normal(size=d.size))
        frames.append((E, d, polygon(kx, ky, lone[0]) * lone[1] / PIXEL ** 2))
    fwd = lambda E, im: np.einsum("jy,yx,jx->j", E[1], im, E[0], optimize=True)
    adj = lambda E, d: (E[1].conj().T * d) @ E[0].conj()
    parts = [reference([(p, 1.0)]) for p, _ in shapes]
    truth = np.array([sum(amp[j, i] * parts[j] for j in range(SEG + 1)) for i in range(T)])

    def solve(basis, which, extra=False, most=30):
        """basis[k, i]: coefficient pictures k, frames `which`; stop at the noise."""
        K = len(basis)
        dd = {i: frames[i][1] + (frames[i][2] if extra and i == 11 else 0) for i in which}
        b = sum(np.array([basis[c, i] * adj(frames[i][0], dd[i]) for c in range(K)]) for i in which)
        want = sum(2 * dd[i].size * sig ** 2 for i in which)

        def H(q):
            o = np.zeros_like(q)
            for i in which:
                g = adj(frames[i][0], fwd(frames[i][0], np.tensordot(basis[:, i], q, 1)))
                o += basis[:, i][:, None, None] * g
            return o
        q, r = np.zeros_like(b), b.copy()
        p, rr, miss = r.copy(), np.vdot(b, b).real, sum(np.vdot(v, v).real for v in dd.values())
        for n in range(most):
            h = H(p)
            a = rr / np.vdot(p, h).real
            miss -= a * rr
            q, r = q + a * p, r - a * h
            new = np.vdot(r, r).real
            p, rr = r + new / rr * p, new
            if miss <= want:
                break
        return q, n + 1
    ident = np.eye(T)
    single = np.array([solve(ident[i:i + 1], [i])[0][0] for i in (0, 11, 23)])
    pick = [0, 11, 23]
    rel = lambda a, b: 100 * np.linalg.norm(a - b) / np.linalg.norm(b)
    out.append("frames 1, 12, 24, 8 spokes each, alone: error " + ", ".join(f"{rel(single[j], truth[i]):.0f} %" for j, i in enumerate(pick)))
    for K in (3,):
        q, n = solve(V[:K], range(T))
        im = np.tensordot(V[:K].T, q, 1)
        out.append(f"{K} vectors, all 32 frames together ({n} rounds): error " + ", ".join(f"{rel(im[i], truth[i]):.0f} %" for i in pick))
        write_image("ch46-rank-together.csv", im[11])
        q2, _ = solve(V[:K], range(T), True)
        im2 = np.tensordot(V[:K].T, q2, 1)
        lost = depths(im2) - depths(im)
        at = int(np.argmin([np.hypot(a - place(6)[0], b - place(6)[1]) for a, b in PLACES]))
        out.append(f"dark place 0.3 deep in frame 12 only: shown {lost[11, at]:.3f} deep in frame 12, {lost[10, at]:.3f} in frame 11, {lost[23, at]:.3f} in frame 24")
    write_image("ch46-rank-alone.csv", single[1])
    write_image("ch46-rank-true.csv", truth[11])
    write_output(__file__, "l_rank", out)


def main():
    m = Machine()
    ref = reference(orange() + spot())
    seed, d, im_a, k, beta, note = story(m)
    im_b = pictures(edges(m, d, beta))[0]
    write_image("ch46-scene-a.csv", im_a)
    write_image("ch46-scene-b.csv", im_b)
    write_image("ch46-reference.csv", ref)
    a_hand()
    b_step()
    turn = c_turn(m, d, ref)
    d_cg()
    e_soft()
    f_split()
    g_count()
    rows, score = h_weight(m, d, beta, ref)
    empty = erased(im_b, PLACES[HERE_K])
    null = spotless(m, empty, beta)
    ins = i_insert(m, empty, beta, null)
    seen = j_answer(m, d, im_a, im_b, beta, ref, k, seed, note, null, ins[2][3])
    k_time()
    l_rank()
    src = dict(tag="computed", source="companion/ch46/iterate.py", retrieved="2026-12-24")
    best = min(turn["conjugate"], key=lambda v: v[1])
    vals = {
        "orange_spokes": (LINES, "", "spokes of the story file, 127 samples each; full recording 101"),
        "orange_spot_depth": (SPOT_DEPTH, "", "spot of 5 mm, signal 0.13 below the pulp (pulp 1)"),
        "orange_beta": (beta, "", "weight of the total variation at which the misfit equals the noise; A scaled to largest singular value 1"),
        "orange_error_stopped": (round(float(error(im_a, ref)[0]), 1), "%", "story file, conjugate gradients stopped at the noise, against all 64 lines without noise"),
        "orange_error_tv": (round(float(error(im_b, ref)[0]), 1), "%", "story file, total variation, same reference"),
        "orange_best_round": (int(best[0]), "", "round of conjugate gradients with the smallest error, story file"),
        "orange_limit": (round(float(null["la"]), 3), "", "95 of 100 pictures of a spotless orange show no place deeper than this, stopped conjugate gradients, 400 files"),
        "orange_seen": (round(float(seen), 3), "", "depth of the spot in the stopped picture of the story file"),
        "orange_returned_stopped": (round(float(ins[2][3]), 2), "", "share of the depth 0.13 that returns, stopped conjugate gradients, mean of ten places"),
        "orange_returned_tv": (round(float(ins[2][7]), 2), "", "the same with total variation at the noise weight; a later method should be compared with this and with the detection rate"),
    }
    publish("ch46", {a: dict(value=v, unit=u, note=t, **src) for a, (v, u, t) in vals.items()})


if __name__ == "__main__":
    main()
