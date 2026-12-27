"""Chapter 37, part 2: a simple whole body in a body coil, finite differences in time, three dimensions.

The currents in the coil are prescribed (rungs and rings), so no capacitor and no resonance is needed. The metal tube
around the coil is a perfect conductor. Two runs give the two ports; every drive is a weighted sum of the two.
"""
from __future__ import annotations

import math
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import constant  # noqa: E402

PI = math.pi
MU0, C0 = constant("vacuum_permeability"), constant("speed_of_light")
EPS0 = 1 / (MU0 * C0**2)
FREQ = constant("proton_gyromagnetic_ratio") / (2 * PI) * constant("clinical_field")
COIL, SHIELD, LENGTH, RUNGS = 0.36, 0.38, 0.49, 16               # the body coil of chapter 33
DENSITY = 1090.0                                                  # kg/m3, muscle (IT'IS 5.0)
SOFT, MUSCLE = (0.5, 50.0), (0.719, 63.5)                         # S/m and eps_r
LOW, HIGH = -1.0, 0.80                                            # ends of the metal tube, m; z = 0 is the middle of the coil


def tube(p, q, r0, r1, X, Y, Z):
    """Round limb from p to q whose radius goes from r0 to r1."""
    p, q = np.array(p), np.array(q)
    d = q - p
    t = np.clip(((X - p[0]) * d[0] + (Y - p[1]) * d[1] + (Z - p[2]) * d[2]) / (d @ d), 0, 1)
    dist = np.sqrt((X - p[0] - t * d[0])**2 + (Y - p[1] - t * d[1])**2 + (Z - p[2] - t * d[2])**2)
    return dist <= r0 + t * (r1 - r0)


def grid(h):
    n = int(round(SHIELD / h)) + 2
    x = (np.arange(-n, n) + 0.5) * h                              # middles of the cells
    z = np.arange(int(round((HIGH - LOW) / h))) * h + LOW + h / 2
    return x, z


def body(h, touch, size=1.0):
    """True where there is tissue. `touch`: half width (m) of a square bridge between right hand and thigh, 0 = no contact.
    `size` widens the body across, not along."""
    x, z = grid(h)
    X, Y, Z = np.meshgrid(x, x, z, indexing="ij")
    X0, Y0, X, Y = X, Y, X / size, Y / size
    b = ((X / 0.17)**2 + (Y / 0.11)**2 <= 1) & (Z >= -0.15) & (Z <= 0.42)
    b |= tube((0, 0, 0.40), (0, 0, 0.58), 0.055, 0.055, X, Y, Z)
    b |= (X / 0.075)**2 + (Y / 0.095)**2 + ((Z - 0.64) / 0.12)**2 <= 1
    for s in (-1, 1):
        b |= tube((s * 0.09, 0, -0.14), (s * 0.10, 0, -0.90), 0.075, 0.045, X, Y, Z)
        b |= tube((s * 0.16, 0, 0.37), (s * 0.275, 0, 0.08), 0.05, 0.04, X, Y, Z)
        b |= tube((s * 0.275, 0, 0.08), (s * 0.215, 0, -0.20), 0.04, 0.03, X, Y, Z)
    if touch:
        b |= (X0 > 0.15) & (X0 < 0.20) & (np.abs(Y0) < touch) & (np.abs(Z + 0.19) < touch)
    return b


def edges(cell, axis):
    """Mean of the four cells around each edge along `axis` (same shape, first edge at index 0 dropped to zero)."""
    a = cell
    for ax in range(3):
        if ax != axis:
            a = 0.5 * (a + np.roll(a, 1, ax))
    return a


def coil_path(h, port, middle=0.0):
    """Current of the coil on the edges of the grid: rungs along z, rings as stairs. Peak 1 A in the strongest rung.
    `middle`: height of the middle of the coil beside the body, m; 0 = belly."""
    x, z = grid(h)
    n, m = len(x), len(z)
    J = [np.zeros((n, n, m), np.float32) for _ in range(3)]
    node = lambda v: int(round((v + n / 2 * h) / h))              # noqa: E731  grid point nearest to v
    k0, k1 = (int(round((middle + s * LENGTH / 2 - LOW) / h)) for s in (-1, 1))
    phi = 2 * PI * np.arange(RUNGS) / RUNGS
    rung = np.cos(phi) if port == 0 else np.sin(phi)
    ring = np.cumsum(rung)                                         # current of the ring behind rung k
    ring = ring - ring.mean()
    pts = [(node(COIL * math.cos(p)), node(COIL * math.sin(p))) for p in phi]
    for k, (i, j) in enumerate(pts):
        J[2][i, j, k0:k1] += rung[k]
        a, b = pts[k], pts[(k + 1) % RUNGS]
        p, q = a
        steps = 4 * (abs(b[0] - a[0]) + abs(b[1] - a[1])) + 1
        for t in np.linspace(0, 1, steps)[1:]:                     # stairs from rung k to rung k + 1
            u, v = round(a[0] + t * (b[0] - a[0])), round(a[1] + t * (b[1] - a[1]))
            while p != u:
                s = 1 if u > p else -1
                e = p if s > 0 else p - 1
                J[0][e, q, k1] += s * ring[k]; J[0][e, q, k0] -= s * ring[k]
                p += s
            while q != v:
                s = 1 if v > q else -1
                e = q if s > 0 else q - 1
                J[1][p, e, k1] += s * ring[k]; J[1][p, e, k0] -= s * ring[k]
                q += s
    return J


def run(job):
    """Complex amplitudes of E on the edges and of B on the faces, time factor exp(+i w t)."""
    h, touch, tissue, port, periods, size, middle = job
    x, z = grid(h)
    n, m = len(x), len(z)
    inside = body(h, touch, size)
    sig = np.where(inside, tissue[0], 0.0)
    eps = EPS0 * np.where(inside, tissue[1], 1.0)
    steps = int(math.ceil(1 / (FREQ * 0.99 * h / (C0 * math.sqrt(3)))))
    steps += (-steps) % 16
    dt = 1 / FREQ / steps
    g = (np.arange(-(n // 2), n - n // 2)) * h                     # grid points
    free = []
    for ax in range(3):                                            # edges inside the metal tube
        u = [g, g]
        if ax < 2:
            u[ax] = g + h / 2
        r = np.hypot(*np.meshgrid(*u, indexing="ij")) < SHIELD
        f = np.repeat(r[:, :, None], m, 2)
        if ax < 2:
            f[:, :, 0] = False
        free.append(f)
    J = coil_path(h, port, middle)
    ca, cb = [], []
    for ax in range(3):
        s, e = edges(sig, ax), edges(eps, ax)
        d = e / dt + s / 2
        ca.append(np.where(free[ax], (e / dt - s / 2) / d, 0).astype(np.float32))
        cb.append(np.where(free[ax], 1 / d / h, 0).astype(np.float32))
        J[ax] = (J[ax] / h).astype(np.float32)                     # A/m2 times the cell width
    hit = [np.nonzero(j) for j in J]
    val = [J[a][hit[a]] * cb[a][hit[a]] for a in range(3)]
    E = [np.zeros((n, n, m), np.float32) for _ in range(3)]
    H = [np.zeros((n, n, m), np.float32) for _ in range(3)]
    Es = [np.zeros((n, n, m), np.complex64) for _ in range(3)]
    Hs = [np.zeros((n, n, m), np.complex64) for _ in range(3)]
    ch = np.float32(dt / (MU0 * h))
    a, b, o = slice(1, None), slice(None, -1), slice(None)
    fwd = [(a, o, o), (o, a, o), (o, o, a)]
    bck = [(b, o, o), (o, b, o), (o, o, b)]
    total, every = periods * steps, steps // 16
    trace = []
    tmp = np.zeros((n, n, m), np.float32)

    def add(target, k, diff, d, first, second):
        """target += or -= k * (difference of `diff` along axis d); two sweeps without new memory."""
        w = tmp[first]
        np.subtract(diff[fwd[d]], diff[bck[d]], out=w)
        w *= k if np.isscalar(k) else k[first]
        second(target[first], w, out=target[first])

    for t in range(total):
        for i in range(3):                                         # curl E changes H
            j, k = (i + 1) % 3, (i + 2) % 3
            add(H[i], ch, E[k], j, bck[j], np.subtract)
            add(H[i], ch, E[j], k, bck[k], np.add)
        now = (t + 0.5) / steps
        drive = math.cos(2 * PI * now) * (0.5 - 0.5 * math.cos(PI * min(now / 2, 1)))
        for i in range(3):                                         # curl H and the current change E
            j, k = (i + 1) % 3, (i + 2) % 3
            E[i] *= ca[i]
            add(E[i], cb[i], H[k], j, fwd[j], np.add)
            add(E[i], cb[i], H[j], k, fwd[k], np.subtract)
            E[i][hit[i]] -= val[i] * drive
        if t >= total - steps and t % every == 0:
            we = 2 / 16 * np.exp(-2j * PI * (t + 1) / steps)
            wh = 2 / 16 * np.exp(-2j * PI * (t + 0.5) / steps)
            for i in range(3):
                Es[i] += (we * E[i]).astype(np.complex64)
                Hs[i] += (wh * H[i]).astype(np.complex64)
        if t % steps == 0:
            trace.append(float(max(np.abs(e).max() for e in E)))
    return Es, Hs, trace


def corners(Es):
    """The twelve edge values that belong to each cell; their mean square keeps the watts exact."""
    for ax in range(3):
        one, two = [o for o in range(3) if o != ax]
        for a in (0, 1):
            for b in (0, 1):
                yield np.roll(Es[ax], (-a, -b), (one, two))


def supplied(h, Es, J):
    """Mean power that the coil current gives to the field: the second way to the watts in the body."""
    return -0.5 * h * sum(float((e.real * j).sum()) for e, j in zip(Es, J))


def case(h, touch, tissue, size, middle, pool):
    """Local matrix of watts per kilogram, B1+ of each port, both for 1 A in the strongest rung."""
    fields = list(pool.map(run, [(h, touch, tissue, p, 6, size, middle) for p in (0, 1)]))
    inside = body(h, touch, size)
    q = np.zeros((inside.sum(), 2, 2), np.complex64)
    for pair in zip(corners(fields[0][0]), corners(fields[1][0])):
        v = np.stack([e[inside] for e in pair], 1)
        q += tissue[0] / (2 * DENSITY) / 4 * v.conj()[:, :, None] * v[:, None, :]
    plus = []
    for Es, Hs, _ in fields:
        bx = 0.5 * (Hs[0] + np.roll(Hs[0], -1, 0)) * MU0
        by = 0.5 * (Hs[1] + np.roll(Hs[1], -1, 1)) * MU0
        plus.append(((bx - 1j * by) / 2)[inside])
    balance = [supplied(h, f[0], coil_path(h, p, middle)) for p, f in enumerate(fields)]
    return dict(inside=inside, q=q, plus=np.stack(plus, 1), supplied=balance, h=h)


# cell, half width of the contact, tissue, width of the body, height of the middle of the coil
CASES = {"apart": (0.01, 0, SOFT, 1.0, 0.0), "touch": (0.01, 0.01, SOFT, 1.0, 0.0), "apart-muscle": (0.01, 0, MUSCLE, 1.0, 0.0),
         "touch-muscle": (0.01, 0.01, MUSCLE, 1.0, 0.0), "touch-wide": (0.01, 0.02, SOFT, 1.0, 0.0),
         "apart-stout": (0.01, 0, SOFT, 1.08, 0.0), "touch-middle": (0.01, 0.01, SOFT, 1.0, -0.19)}
MAPS = ("apart", "touch")                                          # stored for every cell; the others only where the maximum can be


def path(name):
    return os.path.join(HERE, "data", f"body-{name}.npz")


def main(names):
    from ch37.averages import shorten                              # noqa: E402  (needs this module)
    os.makedirs(os.path.join(HERE, "data"), exist_ok=True)
    with ProcessPoolExecutor(2) as pool:
        for name in names:
            np.savez_compressed(path(name), **shorten(case(*CASES[name], pool), name in MAPS, CASES[name][4]))
            print(name, "done")


if __name__ == "__main__":
    main(sys.argv[1:] or CASES)
