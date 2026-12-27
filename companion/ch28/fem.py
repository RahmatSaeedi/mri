"""Finite elements with everything visible: flat triangles, one unknown per node.

The program finds the node values u that make

    W(u) = sum over all triangles of  [ (c/2) |slope of u|^2 - q u ] * area

as small as possible.
    long straight wires     u = A                  c = 1/mu         q = J
    coils around an axis    u = psi = r A          c = 1/(mu r)     q = J
    heat in a long body     u = temperature rise   c = conductivity q = heat per volume
"""
from __future__ import annotations

import numpy as np
from scipy.sparse import coo_matrix, diags
from scipy.sparse.linalg import splu


# [start: triangle]
def triangle(p, c, q):
    """Matrix (3 x 3) and load (3) of one triangle with corners p."""
    (x1, y1), (x2, y2), (x3, y3) = p
    b = np.array([y2 - y3, y3 - y1, y1 - y2])
    d = np.array([x3 - x2, x1 - x3, x2 - x1])
    area = (b[0] * d[1] - b[1] * d[0]) / 2
    K = c * (np.outer(b, b) + np.outer(d, d)) / (4 * area)
    return K, np.full(3, q * area / 3)
# [end: triangle]


class Mesh:
    """Lines x[i] and y[j]; every rectangle between them is cut into two triangles.
    `shape` may move the nodes, for example (radius, angle) -> (x, y)."""

    def __init__(self, x, y, shape=None):
        self.x, self.y = np.asarray(x, float), np.asarray(y, float)
        self.nx, self.ny = len(self.x), len(self.y)
        i, j = np.meshgrid(np.arange(self.nx - 1), np.arange(self.ny - 1), indexing="ij")
        node = lambda a, b: (a * self.ny + b).ravel()                      # noqa: E731
        self.t = np.concatenate([np.stack([node(i, j), node(i + 1, j), node(i + 1, j + 1)], 1),
                                 np.stack([node(i, j), node(i + 1, j + 1), node(i, j + 1)], 1)])
        X, Y = np.meshgrid(self.x, self.y, indexing="ij")
        self.line = np.stack([X.ravel(), Y.ravel()], 1)                    # position on the mesh lines
        self.p = self.line if shape is None else np.stack(shape(X.ravel(), Y.ravel()), 1)
        px, py = self.p[self.t, 0], self.p[self.t, 1]
        self.b = np.stack([py[:, 1] - py[:, 2], py[:, 2] - py[:, 0], py[:, 0] - py[:, 1]], 1)
        self.d = np.stack([px[:, 2] - px[:, 1], px[:, 0] - px[:, 2], px[:, 1] - px[:, 0]], 1)
        self.area = (self.b[:, 0] * self.d[:, 1] - self.b[:, 1] * self.d[:, 0]) / 2
        cell = self.line[self.t]
        self.mid = (cell.max(1) + cell.min(1)) / 2                         # middle of the rectangle

    def inside(self, x1, x2, y1, y2):
        """The triangles of all rectangles whose middle lies in the given one."""
        m = self.mid
        return (m[:, 0] > x1) & (m[:, 0] < x2) & (m[:, 1] > y1) & (m[:, 1] < y2)

    # [start: assemble]
    def matrix(self, c):
        """The same 3 x 3 matrix for every triangle, added into the rows of its nodes."""
        K = self.b[:, :, None] * self.b[:, None, :] + self.d[:, :, None] * self.d[:, None, :]
        K = K * (c / (4 * self.area))[:, None, None]
        row, col = np.repeat(self.t, 3, 1), np.tile(self.t, (1, 3))
        n = len(self.p)
        return coo_matrix((K.ravel(), (row.ravel(), col.ravel())), (n, n)).tocsc()

    def load(self, q):
        """One third of the source of a triangle goes to each corner."""
        return np.bincount(self.t.ravel(), np.repeat(q * self.area / 3, 3), len(self.p))
    # [end: assemble]

    def content(self, m):
        """What is stored: one third of every triangle sits in each corner."""
        return diags(self.load(m)).tocsc()

    def slope(self, u):
        """(d/dx, d/dy) of u, one constant pair in every triangle."""
        v = u[self.t]
        return (self.b * v).sum(1) / (2 * self.area), (self.d * v).sum(1) / (2 * self.area)

    def read(self, values, x, y):
        """Value at points: the mean of the two triangles belongs to the middle of the
        rectangle; between the middles a straight line."""
        half = len(values) // 2
        g = ((values[:half] + values[half:]) / 2).reshape(self.nx - 1, self.ny - 1)
        parts = []
        for line, v in ((self.x, x), (self.y, y)):
            m = (line[1:] + line[:-1]) / 2
            k = np.clip(np.searchsorted(m, v) - 1, 0, len(m) - 2)
            parts.append((k, np.clip((v - m[k]) / (m[k + 1] - m[k]), 0, 1)))
        (i, s), (j, t) = parts
        return (1 - s) * (1 - t) * g[i, j] + s * (1 - t) * g[i + 1, j] + (1 - s) * t * g[i, j + 1] + s * t * g[i + 1, j + 1]


def solve(K, f, fixed):
    """Node values that satisfy K u = f, with u = 0 on the nodes `fixed`."""
    u = np.zeros(K.shape[0])
    free = np.setdiff1d(np.arange(K.shape[0]), fixed)
    u[free] = splu(K[free][:, free]).solve(f[free])
    return u


def lines(marks, step, inner, far, growth=1.15):
    """Mesh lines from 0 (or -far) through every mark: at most `step` apart up to `inner`, then growing."""
    marks = sorted({0.0, inner, *[abs(m) for m in marks if abs(m) < inner]})
    out = [0.0]
    for a, b in zip(marks[:-1], marks[1:]):
        if b - a > 1e-9:
            out += list(np.linspace(a, b, int(np.ceil((b - a) / step - 1e-9)) + 1)[1:])
    while out[-1] < far:
        step *= growth
        out.append(far if out[-1] + 1.6 * step > far else out[-1] + step)
    return np.array(out)


def refine_at(line, z1, z2, parts, reach=0.25, growth=1.4, widest=0.05):
    """Replace the lines near a thin layer z1..z2: `parts` steps inside it, growing steps beside it."""
    low, high, new = z1, z2, list(np.linspace(z1, z2, parts + 1))
    step = (z2 - z1) / parts
    while high < z2 + reach:
        step = min(step * growth, widest)
        low, high = low - step, high + step
        new += [low, high]
    keep = [v for v in line if v < low - widest / 2 or v > high + widest / 2]
    return np.array(sorted(keep + new))


# ------------------------------------------------------------------ the bar of lessons 1 and 2
def bar(n):
    """Square bar of half side 1 with mu0 J = 1 and u = 0 on its surface, one quarter, n x n squares.
    Returns (value at the centre, mean value over the bar, number of unknowns)."""
    line = np.linspace(0, 1, n + 1)
    m = Mesh(line, line)
    f = m.load(np.ones(len(m.t)))
    fixed = np.flatnonzero((m.p[:, 0] == 1) | (m.p[:, 1] == 1))
    u = solve(m.matrix(np.ones(len(m.t))), f, fixed)
    return u[0], float(f @ u), len(u) - len(fixed)


def bar_exact(terms=60):
    """(centre, mean) of the same bar from its series."""
    k = (np.arange(terms) + 0.5) * np.pi
    sign = (-1.0) ** np.arange(terms)
    return (0.5 - 2 * np.sum(sign / k**3 / np.cosh(k)), 1 / 3 - 2 * np.sum(np.tanh(k) / k**5))
