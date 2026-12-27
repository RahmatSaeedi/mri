"""Return current in a ground plane, and the coupling of two circuits that share the plane.

The plane is a thin copper sheet cut into square cells (partial inductances, uniform current in each square).
A trace is a row of the same squares at the height of the board. Vias are not in the model.
Thin sheet: 35 um of copper is less than one skin depth up to about 3 MHz. No capacitance: valid while the
board is short against the wavelength.
"""
from __future__ import annotations

import os
from collections import deque

os.environ.setdefault("OPENBLAS_NUM_THREADS", "4")      # more threads are slower on a busy computer
import numpy as np
from scipy.linalg import cho_factor, cho_solve, lu_factor, lu_solve
from scipy.sparse import coo_matrix

MU0 = 4e-7 * np.pi
RHO_CU = 1.724e-8                       # ohm m, 20 C, as in the whole book
THICK = 35e-6


def _log(a, r, rest):
    """ln(a + r) without loss of digits for negative a; `rest` is r^2 - a^2 (0 only where the factor in front is 0)."""
    with np.errstate(divide="ignore", invalid="ignore"):
        return np.where(rest <= 0, 0.0, np.where(a >= 0, np.log(np.abs(a) + r), np.log(rest) - np.log(np.abs(a) + r)))


def _f(x, y, z):
    """Fourth antiderivative of 1/r for parallel rectangles (Hoer and Love 1965), symmetric in x and y."""
    r = np.sqrt(x * x + y * y + z * z)
    out = (x * x - z * z) / 2 * y * _log(y, r, x * x + z * z) + (y * y - z * z) / 2 * x * _log(x, r, y * y + z * z)
    out -= (x * x + y * y - 2 * z * z) * r / 6
    return out - (z * x * y * np.arctan(x * y / (z * r)) if z > 0 else 0)


def kernel(nx, ny, p, z):
    """Partial mutual inductance (H) of two p x p squares, offset (i, j) cells and height z; table [0..nx, 0..ny]."""
    i, j = np.meshgrid(np.arange(nx + 1), np.arange(ny + 1), indexing="ij")
    w = {-1: 1, 0: -2, 1: 1}
    s = sum(w[a] * w[b] * _f((i + a) * 1.0, (j + b) * 1.0, z / p) for a in w for b in w)
    return MU0 / (4 * np.pi) * p * s


class Plane:
    """nx x ny cells of side p (m). `holes`: boxes of cells (i0, i1, j0, j1), ends excluded, without copper."""

    def __init__(self, nx, ny, p=1e-3, holes=(), h=1.5e-3, thickness=THICK):
        self.nx, self.ny, self.p, self.h = nx, ny, p, h
        self.rs = RHO_CU / thickness
        self.cu = np.ones((nx, ny), bool)
        for i0, i1, j0, j1 in holes:
            self.cu[i0:i1, j0:j1] = False
        self.k0, self.kh = kernel(nx, ny, p, 0.0), kernel(nx, ny, p, h)
        bx = np.argwhere(self.cu[:-1] & self.cu[1:])                       # branch (i,j) -> (i+1,j)
        by = np.argwhere(self.cu[:, :-1] & self.cu[:, 1:])
        self.bx, self.by, self.n = bx, by, len(bx) + len(by)
        self.ix = -np.ones((nx, ny), int); self.ix[tuple(bx.T)] = np.arange(len(bx))
        self.iy = -np.ones((nx, ny), int); self.iy[tuple(by.T)] = len(bx) + np.arange(len(by))
        self._loops()
        self._keep = {}
        lx = self.k0[np.abs(bx[:, None, 0] - bx[None, :, 0]), np.abs(bx[:, None, 1] - bx[None, :, 1])]
        ly = self.k0[np.abs(by[:, None, 0] - by[None, :, 0]), np.abs(by[:, None, 1] - by[None, :, 1])]
        m = self.M
        mx, my = m[:len(bx)], m[len(bx):]
        self.lx, self.ly = lx, ly
        self.Lm = mx.T @ (mx.T @ lx).T + my.T @ (my.T @ ly).T
        self.Rm = self.rs * (m.T @ m).toarray()

    def _path_branches(self, nodes):
        out = []
        for (a, b), (c, d) in zip(nodes[:-1], nodes[1:]):
            if b == d:
                out.append((self.ix[min(a, c), b], 1 if c > a else -1))
            else:
                out.append((self.iy[a, min(b, d)], 1 if d > b else -1))
        return out

    def _loops(self):
        c = self.cu
        full = np.argwhere(c[:-1, :-1] & c[1:, :-1] & c[:-1, 1:] & c[1:, 1:])
        i, j = full.T
        n = np.arange(len(full))
        rows = np.concatenate([self.ix[i, j], self.iy[i + 1, j], self.ix[i, j + 1], self.iy[i, j]])
        cols = np.concatenate([n] * 4)
        vals = np.concatenate([np.full(len(n), s) for s in (1, 1, -1, -1)])
        extra = []
        seen = np.zeros_like(c)                                              # closed holes need one loop each
        for s in np.argwhere(~c):
            if seen[tuple(s)]:
                continue
            q, cells = deque([tuple(s)]), []
            seen[tuple(s)] = True
            while q:
                a = q.popleft(); cells.append(a)
                for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                    t = (a[0] + d[0], a[1] + d[1])
                    if 0 <= t[0] < self.nx and 0 <= t[1] < self.ny and not c[t] and not seen[t]:
                        seen[t] = True; q.append(t)
            a = np.array(cells); i0, j0 = a.min(0) - 1; i1, j1 = a.max(0) + 1
            if i0 < 0 or j0 < 0 or i1 >= self.nx or j1 >= self.ny:
                continue                                                     # a slot open at the edge is no hole
            ring = ([(k, j0) for k in range(i0, i1)] + [(i1, k) for k in range(j0, j1)]
                    + [(k, j1) for k in range(i1, i0, -1)] + [(i0, k) for k in range(j1, j0 - 1, -1)])
            extra.append(self._path_branches(ring))
        for k, e in enumerate(extra):
            rows = np.concatenate([rows, [b for b, _ in e]]); vals = np.concatenate([vals, [s for _, s in e]])
            cols = np.concatenate([cols, [len(full) + k] * len(e)])
        self.nl = len(full) + len(extra)
        self.M = coo_matrix((vals.astype(float), (rows, cols)), shape=(self.n, self.nl)).tocsr()
        self.full = full

    def route(self, a, b):
        """Shortest way in the copper from cell a to cell b."""
        prev, q = {a: None}, deque([a])
        while q:
            u = q.popleft()
            if u == b:
                break
            for d in ((1, 0), (-1, 0), (0, 1), (0, -1)):
                v = (u[0] + d[0], u[1] + d[1])
                if 0 <= v[0] < self.nx and 0 <= v[1] < self.ny and self.cu[v] and v not in prev:
                    prev[v] = u; q.append(v)
        out = [b]
        while prev[out[-1]] is not None:
            out.append(prev[out[-1]])
        return out[::-1]

    def trace(self, corners):
        """A trace of 1 A along the corners (cells); returns squares x (i, j, sign), y, and the closed loop vector."""
        nodes = [corners[0]]
        for c in corners[1:]:
            while nodes[-1] != c:
                a = nodes[-1]
                nodes.append((a[0] + int(np.sign(c[0] - a[0])), a[1]) if a[0] != c[0] else (a[0], a[1] + int(np.sign(c[1] - a[1]))))
        tx, ty = [], []
        for (a, b), (c, d) in zip(nodes[:-1], nodes[1:]):
            (tx if b == d else ty).append((min(a, c), min(b, d), 1 if (c > a or d > b) else -1))
        back = np.zeros(self.n)
        for k, s in self._path_branches(self.route(nodes[-1], nodes[0])):
            back[k] += s
        # flux of the trace in every plane branch
        def link(br, t):
            if not t or not len(br):
                return np.zeros(len(br))
            t = np.array(t)
            return (self.kh[np.abs(br[:, None, 0] - t[None, :, 0]), np.abs(br[:, None, 1] - t[None, :, 1])] * t[None, :, 2]).sum(1)
        flux = np.concatenate([link(self.bx, tx), link(self.by, ty)])
        return {"x": tx, "y": ty, "back": back, "flux": flux, "length": (len(nodes) - 1) * self.p}

    def _mutual(self, t1, t2):
        s = 0.0
        for a, b in ((t1["x"], t2["x"]), (t1["y"], t2["y"])):
            if a and b:
                a, b = np.array(a), np.array(b)
                s += (self.k0[np.abs(a[:, None, 0] - b[None, :, 0]), np.abs(a[:, None, 1] - b[None, :, 1])] * a[:, None, 2] * b[None, :, 2]).sum()
        return s

    def _lb(self, j):
        n = len(self.bx)
        return np.concatenate([self.lx @ j[:n], self.ly @ j[n:]])

    def _solver(self, f):
        """Factor the matrix once per frequency."""
        if f not in self._keep:
            if np.isinf(f):
                c = cho_factor(self.Lm)
                self._keep[f] = lambda b: cho_solve(c, b)
            else:
                lu = lu_factor(self.Rm + 2j * np.pi * f * self.Lm)
                self._keep[f] = lambda b: lu_solve(lu, b)
        return self._keep[f]

    def solve(self, t, f):
        """Current in every branch of the plane for 1 A in the trace at frequency f (f = inf: no resistance)."""
        rhs = self.M.T @ (self._lb(t["back"]) + t["flux"])
        if not np.isinf(f):
            rhs = self.rs * (self.M.T @ t["back"]) + 2j * np.pi * f * rhs
        return t["back"] - self.M @ self._solver(f)(rhs)

    def impedance(self, t1, t2, f, j1=None):
        """Voltage in the open loop of t2 (trace and plane) for 1 A in t1. t1 is t2: the plane and the loop
        inductance, without the resistance of the trace itself. f = inf: inductance (H) instead."""
        j1 = self.solve(t1, f) if j1 is None else j1
        flux = self._mutual(t1, t2) + t2["flux"] @ j1 + t2["back"] @ (self._lb(j1) + t1["flux"])
        if np.isinf(f):
            return flux
        return self.rs * (t2["back"] @ j1) + 2j * np.pi * f * flux

    def in_field(self, f):
        """Plane in a uniform alternating field of 1 T across it -> loss (W, for a peak value of 1 T), moment (A m^2)."""
        w = 2 * np.pi * f
        area = np.zeros(self.nl)
        area[:len(self.full)] = self.p ** 2
        x = self._solver(f)(-1j * w * area)
        j = self.M @ x
        return 0.5 * self.rs * np.sum(np.abs(j) ** 2), x @ area, j

    def density(self, j):
        """Magnitude of the sheet current (A/m) at the cell centres, and its two components."""
        n = len(self.bx)
        sx, sy = np.zeros((self.nx, self.ny), complex), np.zeros((self.nx, self.ny), complex)
        for (b, v, s, d) in ((self.bx, j[:n], sx, (1, 0)), (self.by, j[n:], sy, (0, 1))):
            s[b[:, 0], b[:, 1]] += v / 2
            s[b[:, 0] + d[0], b[:, 1] + d[1]] += v / 2
        return np.sqrt(np.abs(sx) ** 2 + np.abs(sy) ** 2) / self.p, sx / self.p, sy / self.p
