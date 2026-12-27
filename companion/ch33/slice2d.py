"""Chapter 33, part 2: the middle slice of a long body, field E along the axis, metal shield around everything.

Finite differences on a square grid, time factor exp(+i w t). One right-hand side per rung.
"""
from __future__ import annotations

import math
import os
import sys

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import constant  # noqa: E402

PI = math.pi
MU0, C0 = constant("vacuum_permeability"), constant("speed_of_light")
EPS0 = 1 / (MU0 * C0**2)


class Slice:
    """`tissue(x, y)` returns (sigma, eps_r) on the grid."""

    def __init__(self, freq, coil, shield, rungs, tissue, h=0.005):
        self.w, self.h = 2 * PI * freq, h
        n = int(math.floor(shield / h))
        g = np.arange(-n, n + 1) * h
        self.g = g
        self.X, self.Y = np.meshgrid(g, g, indexing="ij")
        self.sig, self.er = tissue(self.X, self.Y)
        inside = np.hypot(self.X, self.Y) < shield - 0.25 * h
        idx = -np.ones(inside.shape, int)
        idx[inside] = np.arange(inside.sum())
        eps = EPS0 * self.er - 1j * self.sig / self.w
        row, col, val = [idx[inside]], [idx[inside]], [(-4 / h**2 + self.w**2 * MU0 * eps)[inside]]
        for ax, st in ((0, 1), (0, -1), (1, 1), (1, -1)):
            nb = np.roll(idx, -st, axis=ax)
            ok = inside & (nb >= 0)
            row.append(idx[ok]); col.append(nb[ok]); val.append(np.full(ok.sum(), 1 / h**2, complex))
        size = inside.sum()
        lu = splu(coo_matrix((np.concatenate(val), (np.concatenate(row), np.concatenate(col))), (size, size)).tocsc())
        rhs = np.zeros((size, rungs), complex)
        self.phi = 2 * PI * np.arange(rungs) / rungs
        for k, p in enumerate(self.phi):
            u, v = (coil * math.cos(p) - g[0]) / h, (coil * math.sin(p) - g[0]) / h
            i, j = int(u), int(v)
            for di, dj, wt in ((0, 0, (1-u+i)*(1-v+j)), (1, 0, (u-i)*(1-v+j)), (0, 1, (1-u+i)*(v-j)), (1, 1, (u-i)*(v-j))):
                rhs[idx[i + di, j + dj], k] += 1j * self.w * MU0 * wt / h**2
        sol = lu.solve(rhs)
        self.E = np.zeros((rungs,) + inside.shape, complex)
        self.E[:, inside] = sol.T
        dx, dy = np.gradient(self.E, h, axis=(1, 2))
        bx, by = 1j * dy / self.w, -1j * dx / self.w           # curl E = -i w B
        self.Bp, self.Bm = (bx - 1j * by) / 2, (bx + 1j * by) / 2

    def drive(self, currents):
        c = np.asarray(currents, complex)
        return tuple(np.tensordot(c, f, 1) for f in (self.Bp, self.Bm, self.E))

    def turning(self, sense=1):
        """Quadrature drive: rung n carries exp(-/+ i phi_n); the sign that turns with the spins gives large Bp."""
        return np.exp(1j * sense * self.phi)

    def loss(self, E):
        """Watt per metre of length for peak field E."""
        return 0.5 * float(np.sum(self.sig * np.abs(E)**2)) * self.h**2


def ellipse(ax, ay, sigma, eps, pads=None):
    """Homogeneous elliptic body; pads = (thickness, half width, sigma, eps_r, gap) in front and behind."""
    def f(x, y):
        s, e = np.zeros_like(x), np.ones_like(x)
        body = (x / ax)**2 + (y / ay)**2 <= 1
        s[body], e[body] = sigma, eps
        if pads:
            t, half, sp, ep, gap = pads
            edge = ay * np.sqrt(np.clip(1 - (x / ax)**2, 0, 1))
            p = (np.abs(x) <= half) & (np.abs(y) > edge + gap) & (np.abs(y) <= edge + gap + t) & ~body
            s[p], e[p] = sp, ep
        return s, e
    return f


def magnitude_fit(A, target, reg, start, turns=400):
    """min | |A x| - target |^2 + reg |x|^2 by exchanging the phase of the target (Setsompop 2008)."""
    x = start.astype(complex)
    H = np.linalg.solve(A.conj().T @ A + reg * np.eye(A.shape[1]), A.conj().T)
    for _ in range(turns):
        x = H @ (target * np.exp(1j * np.angle(A @ x)))
    return x
