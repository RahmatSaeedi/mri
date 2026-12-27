"""Chapter 37, part 3: from local matrices to averages, virtual observation points and degrees."""
from __future__ import annotations

import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from ch37.body3d import DENSITY, grid, path  # noqa: E402

PI = math.pi
QUAD = np.array([1, 1j]) / math.sqrt(2)                            # the two ports with equal power, 90 degrees apart


def places(inside, h):
    """Position of every cell with tissue, m."""
    x, z = grid(h)
    i = np.argwhere(inside)
    return np.stack([x[i[:, 0]], x[i[:, 1]], z[i[:, 2]]], 1)


def near_middle(where, middle=0.0):
    """Trunk within 6 cm of the middle of the coil: there the mean of B1+ is taken."""
    return (abs(where[:, 0]) < 0.17) & (abs(where[:, 1]) < 0.11) & (abs(where[:, 2] - middle) < 0.06)


def pack(q):
    """Four real numbers per matrix, in two bytes each, over the largest one."""
    a = np.stack([q[:, 0, 0].real, q[:, 1, 1].real, q[:, 0, 1].real, q[:, 0, 1].imag], 1)
    return (a / np.abs(a).max()).astype(np.float16), np.abs(a).max()


def unpack(a, top):
    a = a.astype(float) * float(top)
    c = a[:, 2] + 1j * a[:, 3]
    return np.stack([a[:, 0] + 0j, c, c.conj(), a[:, 1] + 0j], 1).reshape(-1, 2, 2)


def least_top(q):
    """Smallest hottest value of any drive of unit length: a cell whose largest eigenvalue is lower never decides."""
    return min(watts(q, np.array([math.cos(a), math.sin(a) * np.exp(1j * p)])).max()
               for a in np.linspace(0, PI / 2, 46) for p in np.linspace(0, 2 * PI, 36, endpoint=False))


def shorten(d, whole_map, middle=0.0):
    """What is stored: every cell for a map; otherwise the ten-gram matrices that can hold the maximum of a drive."""
    where = places(d["inside"], d["h"])
    belly = near_middle(where, middle)
    out = dict(mass=len(where) * d["h"]**3 * DENSITY, h=d["h"], supplied=d["supplied"], whole=d["q"].astype(complex).mean(0),
               plus=d["plus"][belly].astype(np.complex64))
    q = d["q"]
    if whole_map:
        out.update(inside=np.packbits(d["inside"]), shape=d["inside"].shape)
    else:
        q = cube(d)
        keep = np.linalg.eigvalsh(q)[:, -1] > 0.98 * least_top(q)
        q = q[keep]
        out.update(where=where[keep].astype(np.float32))
    out["q"], out["top"] = pack(q)
    return out


def load(name):
    """`q10` (ten grams) always; `q` (cells) and `inside` only for the two stored maps."""
    f = np.load(path(name))
    d = dict(whole=f["whole"], mass=float(f["mass"]), h=float(f["h"]), supplied=f["supplied"], plus=f["plus"].astype(complex))
    q = unpack(f["q"], f["top"])
    if "inside" in f:
        n = int(np.prod(f["shape"]))
        d["inside"] = np.unpackbits(f["inside"])[:n].reshape(f["shape"]).astype(bool)
        d["where"], d["q"] = places(d["inside"], d["h"]), q
        d["q10"] = cube(d)
    else:
        d["where"], d["q10"] = f["where"].astype(float), q
    return d


def watts(q, w):
    """w* Q w for every matrix."""
    return np.einsum("i,nij,j->n", np.conj(w), q, w).real


def boxed(a, side):
    """Sum of `a` over a cube of `side` cells round every cell; the outer cells count in part."""
    reach = (side - 1) / 2
    full = int(math.floor(reach + 1e-9))
    part = reach - full
    for ax in range(3):
        s = a.copy()
        for k in range(1, full + 2):
            w = 1.0 if k <= full else part
            if w > 1e-9:
                s += w * (np.roll(a, k, ax) + np.roll(a, -k, ax))
        a = s
    return a


def cube(d, grams=10.0):
    """Mean matrix over the cube round each cell that has grown until it holds `grams` of tissue."""
    cell = DENSITY * d["h"]**3 * 1000
    inside = d["inside"]
    need = grams / cell
    parts = [d["q"][:, 0, 0].real, d["q"][:, 1, 1].real, d["q"][:, 0, 1].real, d["q"][:, 0, 1].imag]
    full = [np.zeros(inside.shape) for _ in parts]
    for f, p in zip(full, parts):
        f[inside] = p
    out, done = np.zeros((4, inside.sum())), np.zeros(inside.sum(), bool)
    m0, s0 = np.ones(inside.sum()), np.array(parts)
    for side in np.arange(1.25, 9.01, 0.25):
        m1 = boxed(inside.astype(float), side)[inside]
        s1 = np.array([boxed(f, side)[inside] for f in full])
        now = ~done & (m1 >= need)
        t = (need - m0[now]) / (m1[now] - m0[now])
        out[:, now] = (s0[:, now] + t * (s1[:, now] - s0[:, now])) / need
        done |= now
        if done.all():
            break
        m0, s0 = m1, s1
    assert done.all()
    q = np.zeros_like(d["q"])
    q[:, 0, 0], q[:, 1, 1], q[:, 0, 1] = out[0], out[1], out[2] + 1j * out[3]
    q[:, 1, 0] = q[:, 0, 1].conj()
    return q


def points(q, margin):
    """Virtual observation points: few matrices that lie above all others, never more than `margin` too high."""
    top = np.linalg.eigvalsh(q)[:, -1]
    eps = margin * top.max()
    left, out = q.copy(), []
    while len(left):
        e = np.linalg.eigvalsh(left)[:, -1]
        a = left[e.argmax()]
        low, vec = np.linalg.eigh(a[None] - left)                  # what is missing for a to lie above each other matrix
        miss = np.maximum(-low, 0)
        lift = np.einsum("nik,nk,njk->nij", vec, miss, vec.conj())
        size = miss.max(1)
        keep = size > eps
        order = np.argsort(size)
        z = np.zeros((2, 2), complex)
        taken = np.zeros(len(left), bool)
        for i in order:                                             # lift the head of the cluster while eps allows it
            if keep[i]:
                break
            y = z
            if np.linalg.eigvalsh(a + z - left[i])[0] < 0:
                y = z + lift[i]
            if np.linalg.eigvalsh(y)[-1] > eps:
                continue
            z, taken[i] = y, True
        out.append(a + z)
        left = left[~taken]
    return np.array(out)


if __name__ == "__main__":
    for n in sys.argv[1:]:
        d = load(n); q10, whole = d["q10"], d["whole"]
        k = 2 / watts(whole[None], QUAD)[0]
        s = watts(q10, QUAD) * k; p = watts(d.get("q", q10), QUAD) * k
        o = np.argsort(-s)
        print(n, "mass", round(d["mass"], 1), "max point %.1f, max 10 g %.1f" % (p.max(), s.max()), "median", np.median(p))
        last = []
        for j in o:
            if all(np.linalg.norm(d["where"][j] - w) > .08 for w in last):
                last.append(d["where"][j]); print("   ", round(s[j], 1), d["where"][j].round(3))
            if len(last) > 7: break
