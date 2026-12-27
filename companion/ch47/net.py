"""Chapter 47: a small trained network, written out in NumPy: fruit, data step, convolutions, gradients, training.

    python companion/ch47/net.py C      # train one network again (about half an hour; weights go to companion/ch47/weights)

Names: C learned from oranges with a pip in every segment, D from seedless oranges, M from both kinds (half of the
segments have a pip), F the same as D but from eight oranges only, S from files without any reference picture
(hidden samples weighted with their distance from the centre of k-space), U the same without these weights, H as S but
with reference pictures, V as S but with the 4 hidden spokes of every file at random angles, E as D but from files with less noise and another contrast, G is a denoiser without data
(for the lesson on several pictures), oranges as M.
The object is real, so every calculation uses the real part of the picture.
"""
from __future__ import annotations

import math
import os
import sys
import time

for _name in ("OPENBLAS_NUM_THREADS", "OMP_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ.setdefault(_name, "4")
import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from ch13.kspace import disc  # noqa: E402
from ch44.recon import DK, centred, picture_from_lines  # noqa: E402
from ch46 import iterate as it  # noqa: E402

N, PIXEL, STEP = it.N, it.PIXEL, it.STEP
COUNT = 12                                        # recorded spokes of the story file
PIP_R, PIP_AT, PIP_DEPTH = .002, .024, .20        # radius of a pip, its distance from the centre, its depth (m, m, pulp = 1)
SCATTER = 0                                       # 1: pips up to about 1 mm away from the middle of the segment
WEIGHTS = os.path.join(HERE, "weights")
CACHE = os.path.join(os.path.dirname(os.path.dirname(HERE)), "_render", "scratch-ch47")


# ---------------------------------------------------------------- fruit
class Fruit:
    """One orange: angle, centre, signal of every segment, and which segments have a pip."""

    def __init__(self, rng, chance=1.0, rind=.55):
        self.angle = rng.uniform(0, STEP)
        self.centre = rng.uniform(-.003, .003, 2)
        self.level = 1 + .04 * rng.normal(size=10)
        self.rind = rind
        self.pips = rng.random(10) < chance
        self.turn = SCATTER * .05 * rng.normal(size=10)
        self.out = PIP_AT + SCATTER * .001 * rng.normal(size=10)

    def pip(self, i):
        t = self.angle + (i + .5) * STEP + self.turn[i]
        return self.centre[0] + self.out[i] * math.cos(t), self.centre[1] + self.out[i] * math.sin(t)

    def signal(self, kx, ky):
        c, s = math.cos(self.angle - it.TURN), math.sin(self.angle - it.TURN)
        u, v = c * kx + s * ky, c * ky - s * kx            # turn the drawing of chapter 46
        out = self.rind * math.pi * .042 ** 2 * disc(u, v, 0, 0, .042)
        for i in range(10):
            out = out + (self.level[i] - self.rind) * it.polygon(u, v, it.segment(i))
        out = out * np.exp(-2j * np.pi * (kx * self.centre[0] + ky * self.centre[1]))
        for i in np.flatnonzero(self.pips):
            out = out + self.one(kx, ky, *self.pip(i))
        return out

    def one(self, kx, ky, x, y, r=PIP_R, depth=PIP_DEPTH):
        return -depth * math.pi * r * r * disc(kx, ky, x, y, r)


def full_picture(signal):
    """All 64 lines without noise: the most that the bench machine could show."""
    kx, ky = np.meshgrid(centred(64) * DK, centred(64) * DK)
    return picture_from_lines(signal(kx, ky), DK, DK).real[8:56, 8:56]


class Machine(it.Machine):
    """The machine of chapter 46; the spokes may be turned by a part of their step."""

    def __init__(self, count=COUNT, turn=0.0, noise=1.0, pick=None, scale=None):
        kx, ky, _ = it.spokes(count)
        a = turn * np.pi / count
        kx, ky = [v[:, 1:] for v in (kx * np.cos(a) - ky * np.sin(a), kx * np.sin(a) + ky * np.cos(a))]
        if pick is not None:
            kx, ky = kx[pick], ky[pick]
        self.kx, self.ky, self.count = kx.ravel(), ky.ravel(), count
        x = centred(N) * PIXEL
        self.ex, self.ey = [np.exp(-2j * np.pi * np.outer(k, x)) for k in (self.kx, self.ky)]
        back = (self.ey.conj()[:, :, None] * self.ex.conj()[:, None, :]).reshape(self.kx.size, -1)
        re, im = back.real, back.imag
        h = re.T @ re + im.T @ im
        if scale is None:
            v = np.ones(N * N)
            for _ in range(60):
                v = h @ v
                top = np.linalg.norm(v)
                v /= top
            scale = 1 / math.sqrt(top)
        self.scale = scale
        self.H = (h * scale ** 2).astype("f4")
        self.re, self.im = (re * scale).astype("f4"), (im * scale).astype("f4")
        self.sigma = noise * it.SIGMA / PIXEL ** 2 * scale
        self.size = self.kx.size
        self.expected = 2 * self.size * self.sigma ** 2
        self.inverse = None

    def data(self, fruit):
        return fruit.signal(self.kx, self.ky) / PIXEL ** 2 * self.scale

    def real_back(self, d):
        d = np.atleast_2d(d)
        return d.real.astype("f4") @ self.re - d.imag.astype("f4") @ self.im

    def rest(self, x, d):
        """|A x - d|^2 over the value that the noise alone gives, x real."""
        x, d = x.reshape(len(x), -1), np.atleast_2d(d)
        q = np.sum(x * (x @ self.H), 1) - 2 * np.sum(x * self.real_back(d), 1)
        return (q + np.sum(abs(d) ** 2, 1)) / self.expected


# ---------------------------------------------------------------- layers
SPACING, WIDTH = (1, 2, 2, 1), 16                 # four layers of 3 x 3 weights; distance of the neighbours in pixels
SIDE = N + 4                                      # a picture with a border of two zeros on every side
EDGE = 2 * SIDE + 2
INSIDE = np.zeros((SIDE, SIDE), "f4")
INSIDE[2:-2, 2:-2] = 1


def neighbours(gap):
    return [EDGE + i * gap * SIDE + j * gap for i in (-1, 0, 1) for j in (-1, 0, 1)]


def pack(x):
    """(B, C, N, N) -> one row per channel, all pictures behind each other, zeros between them."""
    b, c = x.shape[:2]
    big = np.zeros((b, c, SIDE, SIDE), x.dtype)
    big[:, :, 2:-2, 2:-2] = x
    out = np.zeros((c, b * SIDE * SIDE + 2 * EDGE), x.dtype)
    out[:, EDGE:-EDGE] = big.transpose(1, 0, 2, 3).reshape(c, -1)
    return out


def unpack(row):
    return row[0, EDGE:-EDGE].reshape(-1, SIDE, SIDE)[:, 2:-2, 2:-2]


def new_weights(rng, inputs=1):
    size, p = [inputs, WIDTH, WIDTH, WIDTH, 1], []
    for a, b in zip(size, size[1:]):
        p += [(rng.normal(size=(9 * a, b)) * math.sqrt(2 / (9 * a))).astype("f4"), np.zeros(b, "f4")]
    p[-2] *= .1
    return p


_room = {}


def room(name, shape, kind):
    """Memory that is used again: asking the system for it at every step took longer than the calculation."""
    if (name, shape, kind) not in _room:
        _room[name, shape, kind] = np.empty(shape, kind)
    return _room[name, shape, kind]


def gather(x, gap):
    """The nine neighbours of every pixel below each other: 9 rows per channel."""
    c, size = len(x), x.shape[1] - 2 * EDGE
    near = room("near", (9 * c, size), x.dtype)
    for n, s in enumerate(neighbours(gap)):
        near[n * c:(n + 1) * c] = x[:, s:s + size]
    return near


# [start: conv]
def forward(p, x):
    """Four layers. A layer: weighted sums over nine neighbours plus a
    constant; negative sums become zero, except in the last layer."""
    memory, size = [], x.shape[1] - 2 * EDGE
    inside = np.tile(INSIDE.ravel(), size // SIDE ** 2)
    for n in range(4):
        total = p[2 * n].T @ gather(x, SPACING[n]) + p[2 * n + 1][:, None]
        passed = (total > 0 if n < 3 else 1) * inside
        memory.append((x, passed))
        x = np.zeros((len(total), size + 2 * EDGE), x.dtype)
        x[:, EDGE:-EDGE] = total * passed
    return x, memory
# [end: conv]


def backward(p, memory, g):
    """g[channel, pixel]: change of the loss per change of the output.
    Returns the same for every weight and for the input."""
    out, size = [None] * 8, g.shape[1] - 2 * EDGE
    for n in (3, 2, 1, 0):
        x, passed = memory[n]
        g = g[:, EDGE:-EDGE] * passed
        out[2 * n] = gather(x, SPACING[n]) @ g.T
        out[2 * n + 1] = g.sum(1)
        parts = room("parts", (len(p[2 * n]), size), g.dtype)
        np.matmul(p[2 * n], g, out=parts)
        g = np.zeros_like(x)
        for k, s in enumerate(neighbours(SPACING[n])):
            g[:, s:s + size] += parts[k * len(x):(k + 1) * len(x)]
    return out, g


# ---------------------------------------------------------------- the unrolled network
class Unrolled:
    """x = data step; then ROUNDS times: x + network(x), data step. All rounds share the weights of the network.
    Data step: the minimum of |A x - d|^2 + m |x - z|^2, that is (H + m)^-1 (b + m z)."""
    ROUNDS = 4

    def __init__(self, machines, rng=None, load=None):
        self.eig = []
        for m in machines:
            w, V = np.linalg.eigh(m.H.astype(float))
            k = w > 1e-4                               # weaker directions count as not measured
            self.eig.append((w[k].astype("f4"), V[:, k].astype("f4")))
        if load:
            f = np.load(os.path.join(WEIGHTS, load + ".npz"))
            self.p, self.logm = [f[f"p{i}"] for i in range(8)], f["logm"]
        else:
            self.p, self.logm = new_weights(rng), np.full(self.ROUNDS + 1, math.log(.03), "f4")

    def solve(self, which, v, m):
        w, V = self.eig[which]
        return v / m - ((v @ V) * (w / (m * (w + m)))) @ V.T

    def draw(self, which, v, m, noise):
        """A random picture instead of the best one: solve(...) plus noise with the matrix (H + m)^-1."""
        w, V = self.eig[which]
        return self.solve(which, v, m) + noise / m ** .5 + ((noise @ V) * ((w + m) ** -.5 - m ** -.5)) @ V.T

    def run(self, b, which=0, keep=False):
        n, mu = len(b), np.exp(self.logm)
        x, tape = self.solve(which, b, mu[0]), []
        tape.append((x, 0 * x, None))
        for k in range(1, self.ROUNDS + 1):
            r, mem = forward(self.p, pack(x.reshape(n, 1, N, N)))
            z = x + unpack(r).reshape(n, -1)
            x = self.solve(which, b + mu[k] * z, mu[k])
            tape.append((x, z, mem if keep else None))
        return x, tape

    def grad(self, tape, g, which=0):
        mu, n = np.exp(self.logm), len(g)
        dp, dm = [0] * 8, np.zeros(self.ROUNDS + 1, "f4")
        for k in range(self.ROUNDS, -1, -1):
            x, z, mem = tape[k]
            y = self.solve(which, g, mu[k])
            dm[k] = mu[k] * np.sum(y * (z - x))
            if k == 0:
                break
            g = mu[k] * y
            q, back = backward(self.p, mem, pack(g.reshape(n, 1, N, N)))
            dp = [a + c for a, c in zip(dp, q)]
            g = g + unpack(back).reshape(n, -1)
        return dp + [dm]


class Adam:
    def __init__(self, p):
        self.m, self.v, self.t = [0 * a for a in p], [0 * a for a in p], 0

    def step(self, p, g, rate):
        self.t += 1
        size = math.sqrt(sum(float(np.sum(a * a)) for a in g))
        g = [a * min(1, 1 / max(size, 1e-12)) for a in g]          # a rare large step is shortened
        for i in range(len(p)):
            self.m[i] = .9 * self.m[i] + .1 * g[i]
            self.v[i] = .999 * self.v[i] + .001 * g[i] ** 2
            p[i] -= (rate * (self.m[i] / (1 - .9 ** self.t)) / (np.sqrt(self.v[i] / (1 - .999 ** self.t)) + 1e-8)).astype("f4")


# ---------------------------------------------------------------- training
CHANCE = {"C": 1.0, "M": .5, "G": .5}              # of a pip in a segment; the other kinds are seedless


def fruits(kind, n, seed):
    rng = np.random.default_rng(seed)
    return [Fruit(rng, CHANCE.get(kind, 0.0), .75 if kind == "E" else .55) for _ in range(n)]


def stored(kind, n, seed, machine=None, tag=""):
    """Pictures (and clean samples) of n oranges, kept on disk because polygons are slow."""
    os.makedirs(CACHE, exist_ok=True)
    name = os.path.join(CACHE, f"set-{ {'G': 'M', 'F': 'D', 'S': 'D', 'U': 'D', 'H': 'D', 'V': 'D'}.get(kind, kind)}-{n}-{seed}{tag}.npz")
    if not os.path.exists(name):
        f = fruits(kind, n, seed)
        ref = np.array([full_picture(v.signal) for v in f]).astype("f4").reshape(n, -1)
        d = np.array([machine.data(v) for v in f]).astype("c8")
        np.savez(name + f".{os.getpid()}.npz", ref=ref, d=d)
        os.replace(name + f".{os.getpid()}.npz", name)
    f = np.load(name)
    return f["ref"], f["d"]


def schedule(t, steps, top=1.5e-3):
    return top * min(1, t / 200) * (.02 + .98 * .5 * (1 + math.cos(math.pi * t / steps)))


def hidden_spokes(f, m, rng, count=4):
    """Four spokes at random angles through one orange, recorded once with noise."""
    angle, k = rng.uniform(0, np.pi, (count, 1)), np.sign(centred(128)[1:]) * np.hypot(m.kx, m.ky)[:127]
    kx, ky = (k * np.cos(angle)).ravel(), (k * np.sin(angle)).ravel()
    d = f.signal(kx, ky) / PIXEL ** 2 * m.scale + m.sigma * (rng.normal(size=kx.size) + 1j * rng.normal(size=kx.size))
    return kx.astype("f4"), ky.astype("f4"), d.astype("c8")


def hidden_gradient(x, kx, ky, d, m):
    """Gradient of the sum of w |A x - d|^2 / 2 over the hidden spokes of one file, and their residual over noise."""
    at = centred(N) * PIXEL
    ex, ey = [np.exp(-2j * np.pi * np.outer(k, at)).astype("c8") * math.sqrt(m.scale) for k in (kx, ky)]
    miss = np.sum((ey @ x.reshape(N, N)) * ex, 1) - d
    w = np.hypot(kx, ky)
    g = np.real((ey.conj() * (miss * w / w.mean())[:, None]).T @ ex.conj())
    return 40 * g.ravel(), float(np.sum(abs(miss) ** 2) / (2 * d.size * m.sigma ** 2))


def train(kind, steps=8000, batch=4, n=3000):
    rng = np.random.default_rng(470 + ord({"U": "S", "H": "S", "V": "S"}.get(kind, kind)))       # S, U and H: the same noise
    m = Machine(noise=.2 if kind == "E" else 1.0)
    t0, log = time.time(), []
    if kind in "CDEFM":
        ref, d = stored(kind, n, 1, m)
        if kind == "F":
            n, ref, d = 8, ref[:8], d[:8]
        b = m.real_back(d)
        net = Unrolled([m], rng)
        root = m.sigma * np.sqrt(net.eig[0][0])
        p = net.p + [net.logm]
        opt = Adam(p)
        for t in range(1, steps + 1):
            i = rng.integers(0, n, batch)
            noisy = b[i] + (rng.normal(size=(batch, len(root))).astype("f4") * root) @ net.eig[0][1].T
            x, tape = net.run(noisy, keep=True)
            g = x - ref[i]
            log.append(float(np.mean(g ** 2)))
            opt.step(p, net.grad(tape, g / batch), schedule(t, steps))
            if t % 250 == 0:
                print(kind, t, f"{math.sqrt(np.mean(log[-250:])):.4f}", np.round(np.exp(net.logm), 4), f"{time.time() - t0:.0f} s", flush=True)
    elif kind in "SUHV":
        # 8 of 12 spokes go in; S and U predict the 4 others, H is compared with the reference; four sets of spoke angles
        # V: the 4 hidden spokes of a file stand at random angles, its 8 others where those of S stand
        turns = (0, .25, .5, .75)
        per, sets, parts, refs, free = n // len(turns), [], [], [], []
        for q, turn in enumerate(turns):
            mm = Machine(turn=turn, scale=m.scale)
            ref, clean = stored(kind, per, 10 + q, mm, f"-{turn}")
            noisy = clean + (mm.sigma * (rng.normal(size=clean.shape) + 1j * rng.normal(size=clean.shape))).astype("c8")   # recorded once
            for off in range(3):
                keep = np.arange(COUNT) % 3 != off
                a, c = [Machine(turn=turn, pick=v, scale=m.scale) for v in (keep, ~keep)]
                w = np.hypot(c.kx, c.ky)
                w = (w / w.mean()).astype("f4") if kind == "S" else np.ones(c.size, "f4")
                parts.append((a, c, np.repeat(keep, 127), w, (c.re.T * w) @ c.re + (c.im.T * w) @ c.im))
            sets.append(noisy)
            refs.append(ref)
            if kind == "V":
                free.append([hidden_spokes(f, m, rng) for f in fruits("D", per, 10 + q)])
        net = Unrolled([v[0] for v in parts], rng)
        p = net.p + [net.logm]
        opt = Adam(p)
        for t in range(1, steps + 1):
            q, off = rng.integers(0, len(turns)), rng.integers(0, 3)
            a, c, keep, w, H = parts[3 * q + off]
            i = rng.integers(0, per, batch)
            d = sets[q][i]
            x, tape = net.run(a.real_back(d[:, keep]), 3 * q + off, keep=True)
            if kind == "H":
                g = x - refs[q][i]
                log.append(float(np.mean(g ** 2)))
            elif kind == "V":
                g, miss = np.empty_like(x), []
                for j, v in enumerate(i):
                    kx, ky, hidden = free[q][v]
                    g[j], u = hidden_gradient(x[j], kx, ky, hidden, m)
                    miss.append(u)
                log.append(float(np.mean(miss)))
            else:
                g = 40 * (x @ H - c.real_back(d[:, ~keep] * w))      # gradient of the sum of w |A x - d|^2 / 2, hidden spokes
                log.append(float(np.mean(c.rest(x, d[:, ~keep]))))
            opt.step(p, net.grad(tape, g / batch, 3 * q + off), schedule(t, steps))
            if t % 250 == 0:
                print(kind, t, f"{np.mean(log[-250:]):.4f}", np.round(np.exp(net.logm), 4), f"{time.time() - t0:.0f} s", flush=True)
    else:
        ref, _ = stored(kind, n, 1, m)
        p = new_weights(rng, 2)
        opt = Adam(p)
        for t in range(1, steps + 1):
            i = rng.integers(0, n, 2 * batch)
            s = np.exp(rng.uniform(math.log(.01), math.log(1.5), (2 * batch, 1))).astype("f4")
            e = rng.normal(size=(2 * batch, N * N)).astype("f4")
            y = ref[i] + s * e
            r, mem = forward(p, denoiser_input(y, s))
            g = unpack(r).reshape(len(i), -1) + e                          # the network should return minus the noise
            log.append(float(np.mean(g ** 2)))
            q, _ = backward(p, mem, pack((g / len(i)).reshape(-1, 1, N, N) * .1))
            opt.step(p, q, schedule(t, steps, 2e-3))
            if t % 250 == 0:
                print(kind, t, f"{math.sqrt(np.mean(log[-250:])):.4f}", f"{time.time() - t0:.0f} s", flush=True)
        p = p + [np.zeros(1, "f4")]
    os.makedirs(WEIGHTS, exist_ok=True)
    np.savez(os.path.join(WEIGHTS, kind + ".npz"), **{f"p{i}": p[i] for i in range(8)}, logm=p[8],
             log=np.array(log, "f4").reshape(-1, 50).mean(1), seconds=time.time() - t0, steps=steps, batch=batch, fruit=n)


def denoiser_input(y, s):
    n = len(y)
    x = np.empty((n, 2, N, N), "f4")
    x[:, 0] = (y / np.sqrt(s ** 2 + .5 ** 2)).reshape(n, N, N)
    x[:, 1] = np.log(s).reshape(n, 1, 1) / 2
    return pack(x)


def denoise(p, y, s):
    s = np.full((len(y), 1), s, "f4")
    return y + s * unpack(forward(p, denoiser_input(y, s))[0]).reshape(len(y), -1)


if __name__ == "__main__":
    for kind in sys.argv[1]:
        train(kind, *[int(v) for v in sys.argv[2:]])
