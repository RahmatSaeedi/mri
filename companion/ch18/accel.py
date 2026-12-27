"""Chapter 18: acceleration. Every number and every picture of the chapter.

    python companion/ch18/accel.py                         # everything, about a minute
    python companion/ch18/accel.py --loops 32 --r 1 4      # g of your array: factors left-right and front-back

coils.py holds the arrays and the geometry factor; signals and times come from chapter 16 by name.
"""
from __future__ import annotations

import os


os.environ.setdefault("OPENBLAS_NUM_THREADS", "4")
import argparse
import json
import math
import struct
import sys
import zlib
from concurrent.futures import ThreadPoolExecutor

import numpy as np
import scipy.fft as sf

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import publish, read, write_csv, write_output  # noqa: E402
from ch16 import contrast as c16  # noqa: E402
from ch18 import coils as co  # noqa: E402

DATA = os.path.join(os.path.dirname(os.path.dirname(HERE)), "diagrams", "data")
KAPPA = 65.0          # centre of the head, 64 loops: signal over noise of pure water, 1 mm3, 1 s of reading (A-361)
KAPPA_RANGE = (55.0, 100.0)   # what is honest to say about it: other rows of the measurement; thermal limit of the ball
KAPPA32 = 227.0       # cortex, 32 channels, from the measurement quoted in chapter 16
CAL_TIME = 4.1        # s, calibration scan: 32 x 32 lines, TR 4 ms (A-363)
STILL = 180.0         # s, the time the patient keeps still in the scene
WIDE = 0.168          # m, field of view left-right of the chosen MPRAGE: 84 values of k, voxel 2 mm (A-365)
NOISE = np.random.default_rng


# ---------------------------------------------------------------- a small linear algebra kit
# [start: sense]
def unfold(C, a, psi=None):
    """Weighted least squares: pixels, matrix from readings to pixels, g."""
    C, a = np.asarray(C, complex), np.asarray(a, complex)
    if psi is not None:                     # whitening
        low = np.linalg.cholesky(np.asarray(psi, complex))
        C, a = np.linalg.solve(low, C), np.linalg.solve(low, a)
    A = C.conj().T @ C
    U = np.linalg.solve(A, C.conj().T)
    g = np.sqrt((np.diag(np.linalg.inv(A)) * np.diag(A)).real)
    return U @ a, U, g
# [end: sense]


def hand():
    lines = []
    two = np.array([[1.0, .5], [.5, 1.0]])
    x, U, g = unfold(two, two @ [4, 2])
    lines.append(f"two pixels: readings {two @ [4, 2]}, x {x.real}, U {U.real.round(4).tolist()}, noise {np.linalg.norm(U, axis=1).round(3)}, g {g.round(3)}")
    near = np.array([[1.0, .9], [.9, 1.0]])
    x, U, g = unfold(near, near @ [4, 2])
    lines.append(f"alike: readings {near @ [4, 2]}, noise {np.linalg.norm(U, axis=1).round(2)}, g {g.round(2)}; reading 1 wrong by 0.1: {unfold(near, near @ [4, 2] + [.1, 0])[0].real.round(3)}; two: {unfold(two, two @ [4, 2] + [.1, 0])[0].real.round(3)}")
    three = np.array([[1, .5, 0], [.5, 1, .5], [0, .5, 1.0]])
    x, U, g = unfold(three, three @ [4, 2, 6])
    lines.append(f"three pixels: readings {three @ [4, 2, 6]}, x {x.real.round(6)}, U {U.real.round(3).tolist()}, noise {np.linalg.norm(U, axis=1).round(3)}, column lengths {np.linalg.norm(three, axis=0).round(4)}, g {g.round(3)}")
    psi = np.array([[1, .28], [.28, 1]])
    for name, C in (("two", two), ("alike", near)):
        _, U, gw = unfold(C, [0, 0], psi)
        lines.append(f"{name} with noise correlation 0.28: g {gw.round(3)}, noise of the pixels {np.sqrt(np.diag(np.linalg.inv(C.T @ np.linalg.solve(psi, C)))).round(3)}, without whitening {np.sqrt(np.diag(np.linalg.pinv(C) @ psi @ np.linalg.pinv(C).T)).round(3)}")
    more, var = np.array([[1.0, .5], [.5, 1.0], [1.0, 1.0]]), np.diag([1.0, 1, 4])
    best = np.sqrt(np.diag(np.linalg.inv(more.T @ np.linalg.solve(var, more))))
    P0 = np.linalg.pinv(more)
    lines.append(f"third loop (1, 1) with twice the noise: weighted {best.round(3)}, unweighted {np.sqrt(np.diag(P0 @ var @ P0.T)).round(3)}")
    uni = np.array([[1.0, 1.0], [1j, 1j]])
    lines.append(f"two crossed uniform coils: singular values {np.linalg.svd(uni, compute_uv=False).round(3)}")
    write_output(__file__, "a_hand", lines)


# ---------------------------------------------------------------- pictures
def png(name, v, rgb=None, zoom=3):
    """v (x, y), 0 to 1, front of the head up -> diagrams/data; rgb: three colours for 0, 1/2, 1, nan is white."""
    v = np.asarray(v, float).T[::-1]
    if rgb is None:
        g = np.clip(np.round(np.nan_to_num(v) * 244 + 11), 11, 255).astype(np.uint8)
        px, kind = g.repeat(zoom, 0).repeat(zoom, 1)[..., None], 0
    else:
        q, stops = np.clip(np.nan_to_num(v), 0, 1)[..., None], np.array(rgb, float)
        c = np.where(q < .5, stops[0] + (stops[1] - stops[0]) * 2 * q, stops[1] + (stops[2] - stops[1]) * (2 * q - 1))
        c[np.isnan(v)] = 255
        px, kind = np.round(c).astype(np.uint8).repeat(zoom, 0).repeat(zoom, 1), 2
    raw = b"".join(b"\0" + r.tobytes() for r in px)
    part = lambda tag, d: struct.pack(">I", len(d)) + tag + d + struct.pack(">I", zlib.crc32(tag + d))  # noqa: E731
    data = (b"\x89PNG\r\n\x1a\n" + part(b"IHDR", struct.pack(">IIBBBBB", px.shape[1], px.shape[0], 8, kind, 0, 0, 0))
            + part(b"IDAT", zlib.compress(raw, 9)) + part(b"IEND", b""))
    path = os.path.join(DATA, name)
    if not os.path.exists(path) or open(path, "rb").read() != data:
        with open(path, "wb") as f:
            f.write(data)


HEAT = [(247, 247, 247), (240, 160, 90), (130, 20, 30)]
PX = 0.150 / 0.80 / 128                 # pixel of the drawn head, m: its width is 15 cm
NX, NY = 104, 152


def drawn():
    """The head of chapter 16, 104 x 152 pixels of 1.46 mm (x left-right, y front-back), and its points in space."""
    h = c16.head(128).transpose(0, 2, 1)[:, 12:116]
    lab = np.pad(h, ((0, 0), (0, 0), (12, 12)))
    x, y = (np.arange(NX) - NX / 2 + .5) * PX, (np.arange(NY) - NY / 2 + .5) * PX
    p = np.stack([*np.meshgrid(x, y, indexing="ij"), np.zeros((NX, NY))], -1)
    return lab, p


F = lambda x: sf.fft2(x, axes=(-2, -1), norm="ortho", workers=8)  # noqa: E731
FI = lambda x: sf.ifft2(x, axes=(-2, -1), norm="ortho", workers=8)  # noqa: E731


class Head:
    """Slice of the drawn head with the sensitivities of n loops, reduced to v virtual channels with white noise."""

    def __init__(self, n=64, v=16):
        self.lab, p = drawn()
        r = np.linalg.norm(p, axis=-1)
        self.p, self.mask = p, (p[..., 0] / .078) ** 2 + (p[..., 1] / .0995) ** 2 < 1
        inside = p[self.mask].copy()
        ri = np.linalg.norm(inside, axis=1)
        inside *= np.minimum(1, .0895 / ri)[:, None]     # the drawn head is a little longer than the ball
        self.inside, self.n = inside, n
        c = co.white(n, inside)
        _, s, vh = np.linalg.svd(c, full_matrices=False)
        self.vh, self.kept = vh[:v], float((s[:v] ** 2).sum() / (s ** 2).sum())
        self.c, self.all = self.put(c @ self.vh.conj().T), self.put(c)
        self.size = np.linalg.norm(self.c, axis=0)
        self.centre = r < .02
        self.scale = self.size[self.centre].mean()
        self.c, self.size = self.c / self.scale, self.size / self.scale     # length 1 at the centre

    def put(self, rows):
        out = np.zeros((rows.shape[1], NX, NY), complex)
        out[:, self.mask] = rows.T
        return out

    def moved(self, shift):
        """Sensitivities if the array stands `shift` metres farther along x."""
        c = co.white(self.n, self.inside, move=(shift, 0, 0))
        return self.put(c @ self.vh.conj().T) / self.scale

    def image(self, signals, extra=None):
        m = np.tensordot(np.array([float(signals[k]) for k in "WGCFL"]), self.lab, 1)
        return m if extra is None else m + extra

    def noise(self, seed, sigma):
        q = NOISE(seed)
        return sigma * (q.standard_normal(self.c.shape) + 1j * q.standard_normal(self.c.shape))


def sense(c, mask, data, sampled, rx, ry, shift=0, along="x"):
    """data: k-space of the channels with zeros in the lines that were skipped (regular pattern)."""
    a = FI(data * sampled) * rx * ry
    moves = co.lattice(rx, ry, shift, along)
    C, t = [], []
    for dx, dy in moves:
        s = (-round(dx * NX), -round(dy * NY))
        C.append(np.roll(c, s, (1, 2))[:, mask])
        t.append(np.roll(mask, s, (0, 1))[mask])
    C, t = np.stack(C, -1).transpose(1, 0, 2), np.stack(t, -1)
    A = np.einsum("pcr,pcs->prs", C.conj(), C)
    n = len(moves)
    A[:, range(n), range(n)] += np.where(t, 0, A[:, 0, 0].real[:, None])
    b = np.einsum("pcr,cp->pr", C.conj(), a[:, mask])
    out = np.zeros(mask.shape, complex)
    out[mask] = np.linalg.solve(A, b[..., None])[:, 0, 0]
    return out


def pattern(rx, ry, shift=0):
    s = np.zeros((NX, NY))
    for i in range(0, NX, rx):
        s[i, (i // rx * shift) % ry::ry] = 1
    return s


# ---------------------------------------------------------------- GRAPPA
# [start: grappa]
def tiny():
    """Two channels: M(k) + 0.5 M(k-1) and M(k) - 0.5 M(k-1)."""
    M = np.array([0, 1, 2, 4, 10, 6, 3, 2, 1, 1], float) # k = -4 ... 5
    d1, d2 = M[1:] + .5 * M[:-1], M[1:] - .5 * M[:-1]    # k = -3 ... 5

    def source(i):
        return [d1[i - 1], d2[i - 1], d1[i + 1], d2[i + 1]]
    fit = [1, 2, 3, 4]                                   # targets k = -2 ... 1
    w = np.linalg.solve(np.array([source(i) for i in fit]), d1[fit])
    return M, d1, d2, w, np.dot(source(6), w), d1[6]     # k = 3, never used above
# [end: grappa]


def grappa_weights(cal, r, near=4, wide=5, beta2=1e-6):
    """cal: channels x lines x columns, fully sampled. Returns weights for the r - 1 missing lines."""
    nc, nl, nw = cal.shape
    lo = (near // 2 - 1) * r
    lines = np.arange(near) * r - lo
    rows, goal = [], [[] for _ in range(r - 1)]
    for i in range(lo, nl - (near - near // 2) * r):
        block = np.stack([cal[:, i + lines, j:nw - wide + 1 + j] for j in range(wide)], 2)
        rows.append(block.reshape(nc * near * wide, -1).T)
        for q in range(1, r):
            goal[q - 1].append(cal[:, i + q, wide // 2:nw - wide // 2].T)
    S = np.concatenate(rows)
    A = S.conj().T @ S
    A += beta2 * np.trace(A).real / len(A) * np.eye(len(A))
    return [np.linalg.solve(A, S.conj().T @ np.concatenate(g)) for g in goal], len(S), S.shape[1]


def grappa_fill(data, weights, r, near=4, wide=5):
    """data: centred k-space, lines (first axis) 0, r, 2r, ... sampled."""
    nc, nl, nw = data.shape
    lo = (near // 2 - 1) * r
    out = data.copy()
    for i in range(0, nl, r):
        ln = (i - lo + np.arange(near) * r) % nl
        block = np.stack([np.roll(data[:, ln], wide // 2 - j, 2) for j in range(wide)], 2).reshape(nc * near * wide, -1).T
        for q in range(1, r):
            out[:, (i + q) % nl] = (block @ weights[q - 1]).T
    return out


def combine(c, imgs):
    return np.sum(c.conj() * imgs, 0) / np.maximum(np.sum(abs(c) ** 2, 0), 1e-9)


# ---------------------------------------------------------------- ESPIRiT
def espirit(cal, k=6, keep=1e-3):
    """cal: channels x n x n centred calibration data. Returns eigenvalues (two largest) and first eigenvector at every pixel."""
    nc, n, _ = cal.shape
    rows = np.array([cal[:, i:i + k, j:j + k].ravel() for i in range(n - k + 1) for j in range(n - k + 1)])
    _, s, vh = np.linalg.svd(rows, full_matrices=False)
    m = int((s ** 2 > keep * s[0] ** 2).sum())
    ker = vh[:m].reshape(m, nc, k, k)                             # rows of the matrix = combinations of these windows
    pad = np.zeros((m, nc, NX, NY), complex)
    pad[:, :, :k, :k] = ker
    img = np.fft.ifft2(pad) * NX * NY                             # displacement q of the window <-> exp(i 2 pi q r)
    G = np.einsum("mcxy,mdxy->xycd", img, img.conj(), optimize=True) / k ** 2
    w, v = np.linalg.eigh(G)
    return w[..., -1], w[..., -2], v[..., -1].transpose(2, 0, 1), s, m


# ---------------------------------------------------------------- compressed sensing
def soft(v, t):
    a = abs(v)
    return v * np.maximum(1 - t / np.maximum(a, 1e-12), 0)


def haar(x, inverse=False, levels=3):
    x = x.copy()
    sizes = [(x.shape[0] >> i, x.shape[1] >> i) for i in range(levels)]
    h = math.sqrt(.5)
    for a, b in (sizes[::-1] if inverse else sizes):
        p = x[:a, :b]
        if inverse:
            q = np.empty_like(p); q[:, ::2] = h * (p[:, :b // 2] + p[:, b // 2:]); q[:, 1::2] = h * (p[:, :b // 2] - p[:, b // 2:])
            p = np.empty_like(q); p[::2] = h * (q[:a // 2] + q[a // 2:]); p[1::2] = h * (q[:a // 2] - q[a // 2:])
            x[:a, :b] = p
        else:
            q = np.concatenate([h * (p[::2] + p[1::2]), h * (p[::2] - p[1::2])])
            x[:a, :b] = np.concatenate([h * (q[:, ::2] + q[:, 1::2]), h * (q[:, ::2] - q[:, 1::2])], 1)
    return x


# [start: cs]
def sparse(data, sampled, chat, tau, steps=60, seed=1):
    """Step to the data, then threshold tau on the wavelet coefficients.
    chat: sensitivities divided by their length (equal noise)."""
    rng, x = NOISE(seed), np.zeros(chat.shape[1:], np.complex64)
    data, chat = data.astype(np.complex64), chat.astype(np.complex64)
    sampled = sampled.astype(np.float32)
    old, z, t = x, x, 1.0
    for _ in range(steps):
        r = sampled * (data - F(chat * z))
        z = z + np.sum(chat.conj() * FI(r), 0)
        i, j = rng.integers(0, 8, 2)        # random shift of the blocks
        w = haar(np.roll(z, (i, j), (0, 1)))
        low = w[:NX // 8, :NY // 8].copy()
        w = soft(w, tau)
        w[:NX // 8, :NY // 8] = low
        x = np.roll(haar(w, True), (-i, -j), (0, 1))
        u = (1 + math.sqrt(1 + 4 * t * t)) / 2
        z, old, t = x + (t - 1) / u * (x - old), x, u
    return x
# [end: cs]


def random_pattern(r, seed=3, core=12, power=2.2):
    """Random points, denser at the centre, fully sampled core; the mean factor is r (k = 0 at index 0)."""
    kx, ky = np.fft.fftfreq(NX) * 2, np.fft.fftfreq(NY) * 2
    d = np.sqrt(kx[:, None] ** 2 + ky[None] ** 2) / math.sqrt(2)
    full = (abs(kx[:, None]) < core / NX) & (abs(ky[None]) < core / NY)
    u, goal = NOISE(seed).random(d.shape), NX * NY / r
    lo, hi = 0.0, 50.0
    for _ in range(50):
        mid = (lo + hi) / 2
        n = (full | (u < mid * (1 - d) ** power * .2)).sum()
        lo, hi = (mid, hi) if n < goal else (lo, mid)
    return (full | (u < hi * (1 - d) ** power * .2)).astype(float)


def spikes():
    """Fifteen pixels, two of them not zero; five or seven of the fifteen k values."""
    n, truth = 15, np.zeros(15)
    truth[4], truth[11] = 10, 6
    k7, k5 = [0, 1, 2, 4, 5, 8, 10], [0, 3, 6, 9, 12]
    full, lines = np.fft.fft(truth), []

    def zero(ks, d):
        z = np.zeros(n, complex); z[ks] = d[ks]
        return np.fft.ifft(z) * n / len(ks)
    psf5, psf7 = (abs(zero(ks, np.ones(n, complex))) for ks in (k5, k7))
    a, b = zero(k5, full), zero(k7, full)
    lines += [f"point spread, every third: {psf5.round(3)}", f"point spread, seven: {psf7.round(4)}",
              f"every third: {abs(a).round(2)}", f"seven: {abs(b).round(2)}"]
    x, e = np.zeros(n, complex), []
    for tau in (5, 3, 2, 1, .5, .25):
        for _ in range(5000):                                   # until nothing changes any more
            r = full - np.fft.fft(x)
            new = soft(x + zero(k7, r) * len(k7) / n, tau * len(k7) / n)
            done, x = abs(new - x).max() < 1e-10, new
            if done:
                break
        e.append((tau, abs(x[4]), abs(x[11]), np.delete(abs(x), [4, 11]).max()))
    p1 = b.copy(); j = int(abs(p1).argmax())
    first = p1[j]
    after = zero(k7, full - np.fft.fft(np.eye(n)[j] * first))
    lines.append(f"largest at {j}: {first:.3f}, size {abs(first):.2f}; after taking it out: {abs(after).round(2)}")
    q = after[11]
    third = zero(k7, full - np.fft.fft(np.eye(n)[j] * first) - np.fft.fft(np.eye(n)[11] * q))
    lines.append(f"  second {abs(q):.2f}; left {abs(third).round(2)}")
    lines += [f"  threshold {t}: pixel 4 {p:.3f}, pixel 11 {q:.3f}, largest other {o:.3f}" for t, p, q, o in e]
    # exact least squares on the two found places
    ks = np.array(k7)
    E = np.exp(-2j * np.pi * ks[:, None] * np.array([4, 11]) / n)
    lines.append(f"least squares on the two places: {np.linalg.lstsq(E, full[ks], rcond=None)[0].real.round(6)}")
    write_output(__file__, "g_spikes", lines)
    write_csv("ch18-spikes.csv", ("n", "third", "seven", "after", "truth"), [(i, abs(a[i]), abs(b[i]), abs(after[i]), truth[i]) for i in range(n)])


# ---------------------------------------------------------------- the lessons
def rows_of(c, p, mask):
    r = np.linalg.norm(p, axis=-1)
    s = np.linalg.norm(c, axis=-1)
    where = {"centre": (r < .025) & mask, "4 cm": (abs(r - .05) < .004) & mask, "2 cm": (abs(r - .07) < .004) & mask}
    return s, where


HALF_X = co.HALF[0]


def thermal(amplitude):
    """Signal over noise of 1 mm3 of pure water read for 1 s; amplitude: receive field over the root of the body resistance."""
    kb, hbar, gamma, temp = 1.380649e-23, 1.054571817e-34, 2.6752218744e8, 310.15
    omega, protons = 2 * math.pi * co.ar.F_CLIN, 2 * 6.02214076e23 * .9933 / 18.0153e-6
    m0 = protons * (gamma * hbar) ** 2 * (omega / gamma) / (4 * kb * temp)
    return omega * m0 * 1e-9 * 2 * amplitude / math.sqrt(4 * kb * temp)


def outside():
    """Tissue beyond the field of view, every second line left out, one set of maps: where does its signal go?"""
    lines, half = [], co.FOV[0] / 2
    for n in (32, 64):
        for d in (.003, .005, .008):
            c = co.white(n, np.array([(half + d, 0, 1e-4), (d, 0, 1e-4), (d - half, 0, 1e-4)]))
            x = unfold(c[1:].T, c[0])[0]
            lines.append(f"tissue {1000 * d:.0f} mm outside a field of view of 150 mm, R 2, {n} loops: {abs(x[0]):.2f} of its signal {1000 * d:.0f} mm from the middle, {abs(x[1]):.2f} near the other edge")
    return lines


def factors(hand_over):
    """g of 32 and 64 loops for the patterns of the chapter."""
    p, m = co.grid(zs=np.arange(-8, 8.1, 2) * .01)
    lines, table = [], {}
    cases = {"LR2": (2, 1), "LR3": (3, 1), "LR4": (4, 1), "AP2": (1, 2), "AP3": (1, 3), "AP4": (1, 4), "2x2": (2, 2),
             "2x2 shifted": (2, 2, 1, "y"), "2x2 other way": (2, 2, 1, "x"), "3x3": (3, 3), "3x3 shifted": (3, 3, 1, "y")}
    for n, keep in ((8, None), (16, None), (32, None), (64, None), (64, "open")):
        c = co.maps(n, p, m, keep=(lambda a: a[:, 2] > -.65) if keep else None)
        s, where = rows_of(c, p, m)
        name = f"{n}{' open below' if keep else ''}"
        rel = {k: s[w].mean() / s[where["centre"]].mean() for k, w in where.items()}
        table[name, "snr"] = {k: s[w].mean() for k, w in where.items()}
        lines.append(f"{name}: {c.shape[-1]} loops, SNR over the centre: 4 cm {rel['4 cm']:.2f}, 2 cm {rel['2 cm']:.2f}")
        for k, a in cases.items():
            if (n == 8 and k not in ("LR2", "AP2")) or ((n == 16 or keep) and k not in ("LR2", "LR4")):
                continue
            g = co.geometry(c, m, co.lattice(*a))
            table[name, k] = {q: float(np.nanmean(g[w])) for q, w in where.items()} | {"mean": float(np.nanmean(g)), "max": float(np.nanmax(g))}
            t = table[name, k]
            lines.append(f"   {k:12s} mean {t['mean']:.3f} max {t['max']:.2f} centre {t['centre']:.2f} 4 cm {t['4 cm']:.2f} 2 cm {t['2 cm']:.2f}")
    for k, note in (("LR4", ""), ("AP4", " (measured in the brain of a volunteer, front-back: 1.2)")):
        a, b = table["64", k]["centre"], table["32", k]["centre"]
        lines.append(f"64 over 32 loops at the centre, {k}: {b / a * table['64', 'snr']['centre'] / table['32', 'snr']['centre']:.2f}{note}")
    # the wider field of view of the chosen MPRAGE, for the head of 15 cm and for one that fills it
    for half in (HALF_X, WIDE / 2):
        q, mq = co.grid(zs=np.arange(-8, 8.1, 2) * .01, fov=(WIDE, co.FOV[1]), half=(half, *co.HALF[1:]))
        for n in (32, 64):
            c = co.maps(n, q, mq)
            g = co.geometry(c, mq, co.lattice(2, 1))
            _, where = rows_of(c, q, mq)
            t = {k: float(np.nanmean(g[w])) for k, w in where.items()} | {"max": float(np.nanmax(g))}
            if half == HALF_X:
                table[str(n), "LR2 wide"] = t
            lines.append(f"field of view {1000 * WIDE:.0f} mm, head {2000 * half:.0f} mm wide, {n} loops, LR2: centre {t['centre']:.3f}, max {t['max']:.2f}")
    lines += outside()
    k2 = table["32", "snr"]
    ring = co.sp.ring
    one = lambda r, q: np.linalg.norm(co.white(q, ring(r)), axis=1).mean()  # noqa: E731
    b, axes, al = co.ball(), co.ar.directions(32), co.sp.loop_angle(32)
    low = np.linalg.cholesky(b.resistance(al, np.clip(axes @ axes.T, -1, 1)))
    amp = np.linalg.norm(np.linalg.solve(low, co.receive(b, al, axes, ring(1e-3)).T), axis=0).mean()
    lines.append(f"kappa: thermal limit at the centre of the ball, 32 loops without noise of their own, 3 T, 310 K: {thermal(amp):.0f}")
    lines.append(f"kappa: 32 loops, 2 cm over centre {one(.07, 32) / one(1e-3, 32):.2f} in the ball, {k2['2 cm'] / k2['centre']:.2f} in the head: centre {KAPPA32 / (one(.07, 32) / one(1e-3, 32)):.0f} to {KAPPA32 * k2['centre'] / k2['2 cm']:.0f}; used {KAPPA:.0f}")
    write_output(__file__, "b_factors", lines)
    for k, key in (("LR2", "lr2"), ("LR3", "lr3"), ("LR4", "lr4"), ("AP3", "ap3"), ("AP4", "ap4"), ("2x2", "2x2"), ("3x3 shifted", "3x3_shifted")):
        for w in ("centre", "max", "mean"):
            hand_over[f"g_64_{key}_{w}"] = rec(round(table["64", k][w], 3), "", f"geometry factor, 64 loops round the ball of chapter 34, head 15 x 18 x 18 cm, field of view 150 x 224 mm, pattern {k} (LR left-right, AP front-back), {w} of the head")
    return table


def distance(hand_over):
    """Centre of the ball: g against the distance between points that fold together, one direction."""
    def g0(n, d, plane=False):
        far = [(a * d, b * d, 1e-4) for a in range(-6, 7) for b in (range(-6, 7) if plane else (0,)) if math.hypot(a, b) * d < .0895]
        c = co.white(n, np.array(sorted(far, key=lambda q: math.hypot(q[0], q[1]))))
        A = c.conj() @ c.T
        return math.sqrt((np.linalg.inv(A)[0, 0] * A[0, 0]).real)
    ds = np.arange(26, 91, 2)
    write_csv("ch18-distance.csv", ("d", "g8", "g16", "g32", "g64"), [(d, *(min(g0(n, d / 1000), 99) for n in (8, 16, 32, 64))) for d in ds])
    lines = [f"distance {d} mm: " + ", ".join(f"{n} loops {g0(n, d / 1000):.2f}" for n in (8, 16, 32, 64)) for d in (90, 75, 60, 56, 50, 45, 40, 37.5, 36, 30)]
    for r in (3, 4, 5):
        lines.append(f"field of view 180 mm, factor {r}: 64 better than 32 by {g0(32, .18 / r) / g0(64, .18 / r):.2f}")
    lines.append(f"  3 x 3: {g0(32, .06, True) / g0(64, .06, True):.2f}")
    lines.append(f"field of view 190 mm, factor 5: {g0(32, .038) / g0(64, .038):.2f}  (independent models: 180 mm 1.03, 1.04, 1.37; 190 mm 1.03, 1.04, 1.32 and 3 x 3 1.09)")
    write_output(__file__, "c_distance", lines)
    for n in (32, 64):
        for d in (75, 50, 37.5):
            hand_over[f"g_{n}_centre_distance_{str(d).replace('.', '_')}mm"] = rec(round(g0(n, d / 1000), 3), "", f"centre of the ball of 9 cm at 3 T, {n} loops, folded points {d} mm apart in one direction")


def many_slices(hand_over):
    """Slices excited together: 24 slices of 5 mm, sets of 2, 3, 4."""
    zs = (np.arange(24) - 11.5) * .005
    p, m = co.grid(24, 36, zs, (.224, .224))
    lines, out = [], {}
    for n in (32, 64):
        c = co.maps(n, p, m)
        r = np.linalg.norm(p, axis=-1) < .025
        for mb, sh, ry in ((2, 0, 1), (2, 1 / 2, 1), (3, 0, 1), (3, 1 / 3, 1), (4, 0, 1), (4, 1 / 3, 1), (3, 0, 2), (3, 1 / 3, 2), (3, 1 / 4, 2)):
            g = co.slices(c, m, [[i + j * 24 // mb for j in range(mb)] for i in range(24 // mb)], sh, ry)
            out[n, mb, round(sh, 2), ry] = float(np.nanmean(g))
            lines.append(f"{n} loops, {mb} slices {120 / mb:.0f} mm apart, shift {sh:.2f} FOV, in-plane {ry}: mean {np.nanmean(g):.3f}, max {np.nanmax(g):.2f}, centre {np.nanmean(g[r]):.2f}")
    # repeated series: 60 slices
    slot = read("ch15", "head_epi_readout_time") + .0267          # s: train of chapter 15 and what comes before and after (A-366)
    t1 = 1.33
    for mb in (1, 2, 3, 4):
        tr = 60 / mb * slot
        a = math.acos(math.exp(-tr / t1))
        s = math.sin(a) * (1 - math.exp(-tr / t1)) / (1 - math.cos(a) * math.exp(-tr / t1))
        lines.append(f"60 slices, {mb} together: TR {tr:.2f} s, best angle {math.degrees(a):.0f}, signal {s:.3f}, per root time {s / math.sqrt(tr):.3f}")
    ex, re = read("ch14", "clinic_excitation_energy"), read("ch14", "clinic_refocusing_energy_verse")
    base = math.sqrt(20 * (ex + 16 * re) / 4000)
    lines.append(f"T2 train: B1rms {base:.2f} uT with 20 slices in 4 s; 40 slices in pairs {base * math.sqrt(2):.2f}; peak of the excitation in pairs {2e6 * read('ch14', 'clinic_excitation_peak'):.1f} uT; criterion {1e6 * read('ch14', 'clinic_b1rms_criterion'):.1f}")
    fl = c16.b1rms()["flair"]
    lines.append(f"FLAIR: B1rms {fl:.2f} uT; 40 slices in pairs {fl * math.sqrt(2):.2f}")
    write_output(__file__, "f_slices", lines)
    hand_over["g_32_mb3_mean"] = rec(round(out[32, 3, 0, 1], 3), "", "three slices 40 mm apart, no shift, 32 loops, mean of the head")
    hand_over["g_32_mb3_shifted_mean"] = rec(round(out[32, 3, .33, 1], 3), "", "the same with shifts of a third of the field of view")
    return out


def chapter16():
    """Signals, voxel (mm3), reading time of one image (s) and scan time (s) of chapter 16, by name."""
    v = lambda n: read("ch16", n)  # noqa: E731
    out = {}
    for n, key in (("mprage", "clinic_mprage"), ("flair", "clinic_flair"), ("t2", "clinic_t2"), ("gre", "clinic_gre"), ("bench", "bench_stir")):
        sig = {k: v(f"{key}_signal_{t}") for k, t in zip("WGCFL", ("white", "grey", "csf", "fat", "lesion"))}
        lines = (v("clinic_mprage_lines_per_inversion") * v("clinic_mprage_partitions") if n == "mprage"
                 else v(f"{key}_lines") * (v("bench_stir_averages") if n == "bench" else 1))
        out[n] = sig, v(f"{key}_voxel"), v(f"{key}_readout") * lines, v(f"{key}_scan_time")
    return out


def protocol(table, hand_over):
    p = chapter16()
    g = table
    lines = []
    lr = read("ch16", "clinic_mprage_partitions")
    tr = read("ch16", "clinic_mprage_tr")
    mp, vol, reading, _ = p["mprage"]
    white_grey = lambda kap, v, t: c16.judge(mp, v, t, kap)["WG"][0]  # noqa: E731
    depth = {k: g["64", "snr"][k] / g["64", "snr"]["centre"] for k in ("centre", "4 cm", "2 cm")}
    lines.append("kappa of 64 loops: " + ", ".join(f"{k} {KAPPA * v:.0f}" for k, v in depth.items()))
    rows = [("full", 120, 1.25, 1, None), ("half", 120, 1.25, 2, "LR2"), ("half, 1.5 mm", 100, 1.5, 2, "LR2"),
            ("half, 1.5 mm, 168 mm", 112, 1.5, 2, "LR2 wide"), ("half, 2 mm, 168 mm", 84, 2.0, 2, "LR2 wide"),
            ("quarter LR", 120, 1.25, 4, "LR4"), ("quarter 2x2", 120, 1.25, 4, "2x2")]
    for name, parts, v, r, key in rows:
        t = parts / r * tr
        cn = {k: white_grey(KAPPA * depth[k], v, reading * parts / lr / r) / (g["64", key][k] if key else 1) for k in depth}
        need = KAPPA * 5 / cn["centre"]
        lesion = c16.judge(mp, v, reading * parts / lr / r, KAPPA)["LW"][0] / (g["64", key]["centre"] if key else 1)
        lines.append(f"MPRAGE {name}: {parts}/{r} inversions {parts / r:.0f}, {t:.1f} s; white-grey " + ", ".join(f"{k} {x:.2f}" for k, x in cn.items()) + f"; lesion-white centre {lesion:.1f}; kappa needed {need:.1f}")
        if name == "half, 2 mm, 168 mm":
            chosen = (t, cn, need, lesion, reading * parts / lr / r)
    lines.append(f"largest factor with g = 1 at the centre, 1.25 mm3: {(white_grey(KAPPA, 1.25, reading) / 5) ** 2:.2f}; at kappa {KAPPA_RANGE[0]:.0f} {(white_grey(KAPPA_RANGE[0], 1.25, reading) / 5) ** 2:.2f}")
    ln, ec = read("ch16", "clinic_flair_lines"), read("ch16", "clinic_flair_echoes")
    shots = lambda r: math.ceil(ln / r / ec)  # noqa: E731
    flr = p["flair"]
    out = {}
    for r, key in ((1, None), (2, "AP2"), (3, "AP3"), (4, "AP4")):
        gg = g["64", key]["centre"] if key else 1
        f = {k: x[0] / math.sqrt(r) / gg for k, x in c16.judge(flr[0], flr[1], flr[2], KAPPA).items()}
        tt = {k: x[0] / math.sqrt(r) / gg for k, x in c16.judge(p["t2"][0], p["t2"][1], p["t2"][2], KAPPA).items()}
        ge = {k: x[0] / math.sqrt(r) / gg for k, x in c16.judge(p["gre"][0], p["gre"][1], p["gre"][2], KAPPA).items()}
        out[r] = dict(flair=shots(r) * read("ch16", "clinic_flair_tr"), t2=shots(r) * read("ch16", "clinic_t2_tr"), gre=math.ceil(ln / r) * read("ch16", "clinic_gre_tr"), f=f, tt=tt, ge=ge)
        lines.append(f"front-back {r}: lines {math.ceil(ln / r)}, shots {shots(r)}: FLAIR {out[r]['flair']:.0f} s, T2 {out[r]['t2']:.0f} s, GRE {out[r]['gre']:.1f} s; centre: FLAIR " + " ".join(f"{k} {x:.1f}" for k, x in f.items()) + "; T2 " + " ".join(f"{k} {x:.1f}" for k, x in tt.items()) + "; GRE " + " ".join(f"{k} {x:.1f}" for k, x in ge.items()))
    old = sum(q[3] for k, q in p.items() if k != "bench")
    first = CAL_TIME + chosen[0] + out[3]["flair"]
    total = first + out[3]["t2"] + out[3]["gre"]
    lines.append(f"old: MPRAGE {p['mprage'][3]:.0f}, FLAIR {p['flair'][3]:.0f}, T2 {p['t2'][3]:.0f}, GRE {p['gre'][3]:.0f}, sum {old:.0f} s; first two {p['mprage'][3] + p['flair'][3]:.0f}")
    idle = tr + read("ch16", "clinic_flair_tr")                    # one repetition of each without reading
    lines.append(f"new: calibration {CAL_TIME}, MPRAGE {chosen[0]:.1f}, FLAIR {out[3]['flair']:.0f}: {first:.1f} s before {STILL:.0f}; with one idle repetition each ({idle:.1f} s) {first + idle:.1f} s; all {total:.1f} s = {total / 60:.1f} min")
    for name, sec in (("1.25 mm", 138.0), ("1.5 mm, 150 mm", 115.0), ("1.5 mm, 168 mm", 128.8)):
        q = CAL_TIME + sec + out[3]["flair"]
        lines.append(f"  MPRAGE of {name} instead: {q:.0f} s, with the idle repetitions {q + idle:.0f} s")
    # calibration lines inside the scan
    for r, n, tot in ((2, 24, 120), (2, 24, 224), (3, 24, 224), (4, 24, 224), (4, 32, 256), (2, 24, 84)):
        read_ = tot / r + n * (1 - 1 / r)
        lines.append(f"calibration inside: {tot} lines, R {r}, {n} centre lines: {read_:.0f} read, real factor {tot / read_:.2f}")
    for parts in (84,):
        inside = parts / 2 + 12
        lines.append(f"MPRAGE {parts} partitions with 24 centre lines inside: {inside:.0f} inversions {inside * tr:.0f} s; FLAIR R 3 {math.ceil((224 / 3 + 16) / 16)} shots; together {inside * tr + 9 * math.ceil((224 / 3 + 16) / 16):.0f} s")
    fl65 = {k: x / KAPPA for k, x in out[3]["f"].items()}
    lines.append("FLAIR R 3, lesion-white at the centre: " + ", ".join(f"kappa {k:.0f} {k * fl65['LW']:.1f}" for k in (45, *KAPPA_RANGE)))
    for kap in (45, 48, 55, 65, 80, 100):
        a = {q: white_grey(kap, v, reading * parts / lr / r) / (g["64", key]["centre"] if key else 1) for q, parts, v, r, key in rows}
        lines.append(f"kappa {kap}: " + ", ".join(f"{q} {x:.1f}" for q, x in a.items()))
    # bench: fewer lines and more averages
    b, unit = p["bench"], read("ch16", "bench_snr_unit")
    wg = c16.judge(b[0], b[1], b[2], unit)["WG"][0]
    lines.append(f"bench: {b[3]:.0f} s, white-grey {wg:.1f} (kappa {unit}); half of the lines once {wg / math.sqrt(2):.1f}; half Fourier 40/64: time {40 / 64:.3f}, SNR {math.sqrt(64 / 112):.3f}, per root time {math.sqrt(64 / 112) / math.sqrt(40 / 64):.3f}")
    write_output(__file__, "i_protocol", lines)
    f3 = out[3]
    for k, v, u, note in (("clinic_fast_calibration_time", CAL_TIME, "s", "32 x 32 lines, TR 4 ms, assumed"),
                          ("clinic_fast_mprage_scan_time", round(chosen[0], 1), "s", "1 x 1 x 2 mm, field of view 168 mm left-right, 84 values of k, every second one, 42 inversions; without the first idle repetition"),
                          ("clinic_fast_mprage_factor", 2, "", "left-right"), ("clinic_fast_mprage_partitions", 84, "", "values of k left-right of the full image, voxel 2 mm"),
                          ("clinic_fast_mprage_voxel", 2.0, "mm^3", "1 x 1 x 2 mm, the long side left-right"),
                          ("clinic_fast_mprage_inversions", 42, "", "with R = 2"),
                          ("clinic_fast_mprage_field_of_view_lr", WIDE, "m", "left-right; front-back as in chapter 16"),
                          ("clinic_fast_mprage_readout_total", round(chosen[4], 2), "s", "time during which data are read, whole image"),
                          ("clinic_fast_mprage_wg_centre", round(chosen[1]["centre"], 2), "", "white-grey difference over noise at the centre of the head, 64 loops, kappa 65"),
                          ("clinic_fast_mprage_lw_centre", round(chosen[3], 2), "", "lesion-white difference over noise, same place and kappa"),
                          ("clinic_snr_unit_needed", round(chosen[2], 1), "", "smallest kappa at the centre with which white-grey reaches 5 in the fast MPRAGE"),
                          ("clinic_fast_first_two_time", round(first, 1), "s", "calibration, MPRAGE and FLAIR without idle repetitions"),
                          ("clinic_fast_first_two_time_idle", round(first + idle, 1), "s", "the same with one idle repetition of each"),
                          ("clinic_fast_calibration_lines", [32, 32], "", "separate low-resolution scan"),
                          ("grappa_calibration_lines", 24, "", "fully recorded lines in the middle of k-space, examples of lesson f"),
                          ("clinic_fast_flair_scan_time", f3["flair"], "s", "every third line front-back, 5 trains"), ("clinic_fast_flair_factor", 3, "", "front-back"),
                          ("clinic_fast_t2_scan_time", f3["t2"], "s", "every third line front-back, 5 trains"),
                          ("clinic_fast_gre_scan_time", round(f3["gre"], 1), "s", "every third line front-back"),
                          ("clinic_fast_total_time", round(total, 1), "s", "all four with calibration"),
                          ("clinic_snr_unit_centre", KAPPA, "", "signal over noise of pure water, 1 mm3, 1 s of reading, centre of the head, 64 loops; estimated, honest range 55 to 100")):
        hand_over[k] = rec(v, u, note)
    return p, chosen


def pictures(p, hand_over):
    """Images of the MPRAGE with fewer partitions; wrong calibration; GRAPPA; ESPIRiT; compressed sensing."""
    h = Head()
    mp, vol, reading, _ = p["mprage"]
    m = h.image(mp)
    unit = KAPPA * vol * math.sqrt(reading)                       # SNR of signal 1 at the centre, full scan
    sigma = 1 / unit                                              # per real part, k-space with orthonormal transform
    lines = [f"virtual channels 16 of 64 keep {100 * h.kept:.3f} per cent of the energy; signal 1 has SNR {unit:.0f} at the centre"]
    top = 1.05 * mp["W"]
    d = F(h.c * m)
    err = lambda a, b=m: 100 * np.linalg.norm((abs(a) - b)[h.mask]) / np.linalg.norm(b[h.mask])  # noqa: E731
    lin = {}
    for name, a in {"r1": (1, 1), "r2": (2, 1), "r4": (4, 1), "r22": (2, 2)}.items():
        rec_ = sense(h.c, h.mask, d + h.noise(5, sigma), pattern(*a), *a)
        lin[name] = rec_
        png(f"ch18-im-{name}.png", np.clip(abs(rec_) / top, 0, 1))
        lines.append(f"image {name}: error {err(rec_):.1f} per cent of the image")
    fold = abs(np.sum(FI(d * pattern(2, 1)) * h.c.conj(), 0)) * 2 / np.maximum(h.size ** 2, 1e-9)
    one = abs(FI(d * pattern(2, 1))[0]) * 2
    png("ch18-im-folded.png", np.clip(one / np.quantile(one, .995), 0, 1))
    # ---- the array has moved between calibration and scan; reference: the full scan put together with the same old maps
    shift = lambda a: np.fft.fftshift(a, axes=(1, 2))  # noqa: E731
    back = lambda a: np.fft.ifftshift(a, axes=(1, 2))  # noqa: E731
    middle = lambda k, n: k[:, NX // 2 - n // 2:NX // 2 + n // 2, NY // 2 - 32:NY // 2 + 32]  # noqa: E731
    for mm in (0, 2, 5, 10):
        cm = h.moved(mm * 1e-3) if mm else h.c
        dm = F(cm * m)
        base = abs(sense(h.c, h.mask, dm, pattern(1, 1), 1, 1))
        lines.append(f"array moved {mm} mm after calibration, no noise: full scan with old maps {err(base):.1f}")
        for r in (2, 4):
            x = sense(h.c, h.mask, dm, pattern(r, 1), r, 1)
            s = np.zeros((1, NX, 1)); s[:, ::r] = 1
            old, new = (combine(h.c, FI(back(grappa_fill(shift(dm) * s, grappa_weights(middle(shift(q), 48), r, 2)[0], r, 2)))) for q in (d, dm))
            lines.append(f"   R {r}: SENSE with old maps {err(x, base):.1f}; GRAPPA with old calibration {err(old, base):.1f}, with lines of the scan itself {err(new, base):.1f}")
            if mm == 5 and r == 4:
                png("ch18-im-moved.png", np.clip(abs(x) / top, 0, 1))
                png("ch18-im-ghost.png", np.clip(abs(old) / top, 0, 1))
                png("ch18-im-own.png", np.clip(abs(new) / top, 0, 1))
    # ---- GRAPPA, calibration inside the scan
    for r in (2, 4):
        for n_cal, near in ((24, 4), (24, 2), (16, 2), (48, 4)):
            if (near - 1) * r + 2 > n_cal:
                continue
            clean, noisy = [], []
            for noise in (0, 1):
                k = shift(d + (h.noise(6, sigma) if noise else 0))
                cal = middle(k, n_cal)
                w, eq, un = grappa_weights(cal, r, near)
                s = np.zeros((1, NX, 1)); s[:, ::r] = 1
                f = grappa_fill(k * s, w, r, near)
                img = combine(h.c, FI(back(f)))
                (noisy if noise else clean).append(err(img))
            lines.append(f"GRAPPA R {r}, {n_cal} calibration lines, {near} x 5 kernel ({eq} equations, {un} unknowns each): error {clean[0]:.2f} without, {noisy[0]:.1f} with noise")
    # ---- ESPIRiT with eight virtual channels
    h8 = Head(64, 8)
    k = shift(F(h8.c * m) + h8.noise(7, sigma))
    n = 24
    cal = k[:, NX // 2 - n // 2:NX // 2 + n // 2, NY // 2 - n // 2:NY // 2 + n // 2]
    l1, l2, v1, s, kept = espirit(cal)
    core = m > .015
    unit_c = h8.c / np.maximum(h8.size, 1e-9)
    match = abs(np.sum(v1.conj() * unit_c, 0))
    out_ = ~(np.hypot(h8.p[..., 0] / .083, h8.p[..., 1] / .105) < 1)
    lines.append(f"ESPIRiT: matrix {19 * 19} x {8 * 36}, {kept} of {len(s)} singular values kept; largest eigenvalue in tissue: median {np.median(l1[core]):.4f}, 5 per cent {np.quantile(l1[core], .05):.4f}; outside median {np.median(l1[out_]):.3f}; second in tissue median {np.median(l2[core]):.3f}, 95 per cent {np.quantile(l2[core], .95):.3f}")
    lines.append(f"  agreement of the vector with the true sensitivities in tissue: median {np.median(match[core]):.5f}, 5 per cent {np.quantile(match[core], .05):.5f}")
    for cut in (1e-2, 1e-4, 1e-5):                                # why the eigenvalue falls below 1 in the middle
        w1, _, _, _, m1 = espirit(cal, keep=cut)
        lines.append(f"  singular values down to {100 * math.sqrt(cut):.1f} per cent of the largest: {m1} kept, eigenvalue at the centre {w1[h8.centre].mean():.3f}")
    lines.append(f"  used: {100 * math.sqrt(1e-3):.1f} per cent, eigenvalue at the centre {l1[h8.centre].mean():.3f}, agreement there {match[h8.centre].mean():.4f}; length of the sensitivities at the centre over that near the edge {1 / np.quantile(h8.size[h8.mask], .9):.3f}")
    png("ch18-im-eig1.png", np.clip(l1, 0, 1)); png("ch18-im-eig2.png", np.clip(l2, 0, 1))
    row = NY // 2 + 4
    write_csv("ch18-eigen.csv", ("x", "first", "second"), [((i - NX / 2 + .5) * PX * 100, l1[i, row], l2[i, row]) for i in range(NX)])
    s0 = s / s[0]
    write_csv("ch18-singular.csv", ("n", "s"), [(i + 1, max(s0[i], 1e-6)) for i in range(0, len(s), 3)])
    # ---- maps of g
    gs = {}
    P, M = h.p, h.mask
    for name, a in {"r2": (2, 1), "r4": (4, 1), "ap4": (1, 4), "r22": (2, 2)}.items():
        gs[name], gm = (co.geometry(q.transpose(1, 2, 0)[:, :, None, :], M[:, :, None], co.lattice(*a))[:, :, 0] for q in (h.c, h.all))
        png(f"ch18-g-{name}.png", (gm - 1) / 1.0, HEAT)
        lines.append(f"g in the drawn slice, {name}: mean {np.nanmean(gm):.2f}, max {np.nanmax(gm):.2f}, centre {np.nanmean(gm[h.centre]):.2f} (16 virtual channels: {np.nanmean(gs[name][h.centre]):.2f})")
    # ---- repeated noise against the formula, 100 repeats of R 4
    stack = np.array([sense(h.c, h.mask, h.noise(100 + i, 1.0), pattern(4, 1), 4, 1) for i in range(60)])
    ref = 1 / np.maximum(h.size, 1e-9)
    est = np.sqrt((abs(stack) ** 2).mean(0) / 2)  / ref / 2
    ok = h.mask
    lines.append(f"60 repeats of noise, R 4: g from the scatter over g from the formula: mean {np.nanmean((est / gs['r4'])[ok]):.3f}, scatter {np.nanstd((est / gs['r4'])[ok]):.3f} (expected {1 / math.sqrt(4 * 60):.3f})")
    # ---- compressed sensing
    chat = h8.c / np.maximum(h8.size, 1e-9)
    size = np.maximum(h8.size, .3)
    far = np.hypot(h.p[..., 0] + .020, h.p[..., 1] + .031)
    spots = {6: far < .003, 3: np.zeros(h.mask.shape, bool)}
    i0, j0 = np.unravel_index(far.argmin(), far.shape)
    spots[3][i0:i0 + 2, j0:j0 + 2] = True
    lines += [f"spot {k} mm: {v.sum()} pixels, white matter share {h.lab[0][v].mean():.2f}, length of c {h8.size[v].mean():.2f}" for k, v in spots.items()]
    pats = {4: random_pattern(4), 6: random_pattern(6)}
    lines += [f"random pattern {r}: real factor {NX * NY / q.sum():.2f}" for r, q in pats.items()]
    png("ch18-im-pattern.png", np.fft.fftshift(pats[4]))
    psf = abs(FI(pats[4])); psf /= psf.max(); flat = np.sort(psf.ravel())
    lines.append(f"point spread of the random pattern: largest beside the peak {flat[-2]:.2f} next to it, rms {math.sqrt((flat[:-1] ** 2).mean()):.3f}")
    W, curve, parts = mp["W"], [], (.1, .2, .3, .5, 1.0)
    flatw = (h.lab[0] > .99) & (h8.size < 1.6)
    deep = lambda q: q[flatw].real.std() / math.sqrt(2) / W * 100  # noqa: E731
    for factor, r, mm in ((3, 4, 6), (3, 4, 3), (3, 6, 3)):
        spot, seeds = spots[mm], range(4)
        job = lambda j: sparse(F(h8.c * (m - j[1] * W * spot)) + h8.noise(200 + j[0], sigma), pats[r], chat, factor * sigma, 40) / size  # noqa: E731,B023
        with ThreadPoolExecutor(8) as pool:
            x = list(pool.map(job, [(q, k) for k in (0, *parts) for q in seeds]))
        got = [np.mean([(x[q] - x[len(seeds) * (k + 1) + q])[spot].real.mean() for q in seeds]) / part / W for k, part in enumerate(parts)]
        curve.append(got)
        lines.append(f"compressed sensing R {r}, threshold {factor} sigma, spot {mm} mm: part of the difference that returns, for "
                     + " ".join(f"{100 * q:.0f}" for q in parts) + " per cent of white: " + " ".join(f"{100 * q:.0f}" for q in got)
                     + f"; noise in deep white matter {deep(x[0] - x[1]):.2f} per cent of white")
    write_csv("ch18-lost.csv", ("part", "a", "b", "c"), [(100 * q, *(100 * c[i] for c in curve)) for i, q in enumerate(parts)])
    share = round(1 - mp["L"] / W, 3)
    spot = spots[3]
    ring = (far > .005) & (far < .0085) & (h.lab[0] > .99)
    truth = m - share * W * spot
    below = lambda y: 100 * (1 - abs(y)[spot].mean() / abs(y)[ring].mean())  # noqa: E731
    dn, d0, dn2 = F(h8.c * truth) + h8.noise(5, sigma), F(h8.c * m) + h8.noise(5, sigma), F(h8.c * truth) + h8.noise(6, sigma)
    full, full2 = (sense(h8.c, h8.mask, q, pattern(1, 1), 1, 1) for q in (dn, dn2))
    lines.append(f"lesion against white: {100 * share:.1f} per cent; full scan: error {err(full, truth):.1f}, spot below its surroundings {below(full):.1f} per cent (exact {below(truth):.1f}), noise in deep white matter {deep(full - full2):.2f}")
    keepx = {}
    for f in (.001, 1, 2, 3, 5):
        y, y2, y0 = (sparse(q, pats[4], chat, f * sigma, 60) / size for q in (dn, dn2, d0))
        keepx[f] = y
        lines.append(f"  R 4, threshold {f} sigma: error {err(y, truth):.2f}, spot {below(y):.1f} per cent, noise {deep(y - y2):.2f}; without the spot in the data, error against the truth with it {err(y0, truth):.2f}")
    hand_over["cs_spot_3mm_threshold"] = rec(3, "", "threshold over the standard deviation (per real part) of the noise of one data value; R 4, random pattern, Haar wavelet")
    hand_over["cs_spot_3mm_returned"] = rec(round(below(keepx[3]) / below(truth), 3), "", "share of the contrast of the spot of 3 mm, 24.5 per cent below white matter, that is left at that threshold; a later method should do better")
    hand_over["cs_spot_3mm_error"] = rec(round(err(keepx[3], truth), 2), "%", "error of the whole image at that threshold; without the spot in the data the same within 0.1")
    box = (slice(NX // 2 - 34, NX // 2 + 6), slice(NY // 2 - 41, NY // 2 - 1))
    for name, y in (("full", full), ("cs", keepx[3]), ("true", truth.astype(complex))):
        png(f"ch18-im-{name}.png", np.clip(abs(y) / top, 0, 1)); png(f"ch18-zoom-{name}.png", np.clip(abs(y[box]) / top, 0, 1), zoom=6)
    write_output(__file__, "h_pictures", lines)
    return h


def rec(value, unit, note, tag="computed", source="companion/ch18/accel.py"):
    return {"value": value, "unit": unit, "note": note, "tag": tag, "source": source, "retrieved": "2026-12-24"}


def kernels():
    M, d1, d2, w, guess, true = tiny()
    lines = [f"M {M}", f"d1 {d1}", f"d2 {d2}", f"weights {w.round(6)}, missing at k = 3: {guess:.3f}, true {true}; noise of the filled line {np.linalg.norm(w):.3f} readings"]
    C = np.array([[1 + .5, 1 - .5], [1 - .5, 1 + .5]])
    lines.append(f"g of these two sensitivities at y = 0 {unfold(C, [0, 0])[2].round(3)}, at a quarter {unfold([[1 + .5j, 1 - .5j], [1 - .5j, 1 + .5j]], [0, 0])[2].round(3)}")
    v = np.array([.6, .8j])
    lines.append(f"projection on (0.6, 0.8i): {np.outer(v, v.conj()).round(3).tolist()}")
    write_output(__file__, "d_kernel", lines)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--loops", type=int)
    ap.add_argument("--r", type=int, nargs=2, default=(4, 1), help="factors left-right and front-back")
    a = ap.parse_args()
    if a.loops:
        p, m = co.grid(zs=np.arange(-8, 8.1, 2) * .01)
        g = co.geometry(co.maps(a.loops, p, m), m, co.lattice(*a.r))
        print(f"{a.loops} loops, factors {a.r}: mean {np.nanmean(g):.2f}, max {np.nanmax(g):.2f}, centre {np.nanmean(g[np.linalg.norm(p, axis=-1) < .025]):.2f}")
        return
    hand_over = {}
    hand(); kernels(); spikes()
    table = factors(hand_over)
    distance(hand_over)
    many_slices(hand_over)
    p, _ = protocol(table, hand_over)
    pictures(p, hand_over)
    publish("ch18", hand_over)


if __name__ == "__main__":
    main()
