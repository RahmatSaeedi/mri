"""Beam elements for a table board: bending and shear, elastic strip underneath, mass of a person.

Unknowns: deflection w and slope t at every node. Stiffness and mass matrices are those of a
straight beam of constant section with shear flexibility (Timoshenko); no foreign package.
"""
from __future__ import annotations

import numpy as np
from scipy.linalg import eigh, solve

G = 9.80665

# body as an example in IEC 60601-1:2005, figure A.19: start (m from the crown), length (m), share of the mass
BODY = ((0.00, 0.18, 0.074), (0.20, 0.70, 0.407), (0.20, 0.50, 0.074), (0.72, 0.18, 0.074),
        (0.90, 0.55, 0.222), (1.45, 0.45, 0.148))


# [start: element]
def element(ei, s, h):
    """Stiffness of one element: ei bending stiffness (N m2), s shear stiffness (N), h length (m)."""
    p = 12 * ei / (s * h * h)
    a, b = 6 * h, h * h
    k = np.array([[12, a, -12, a],
                  [a, (4 + p) * b, -a, (2 - p) * b],
                  [-12, -a, 12, -a],
                  [a, (2 - p) * b, -a, (4 + p) * b]])
    return ei / (h**3 * (1 + p)) * k


def carried(h, q=1.0):
    """The matrix of anything spread along the element, per metre: a mass, or a strip's stiffness."""
    m = np.array([[156, 22 * h, 54, -13 * h],
                  [22 * h, 4 * h * h, 13 * h, -3 * h * h],
                  [54, 13 * h, 156, -22 * h],
                  [-13 * h, -3 * h * h, -22 * h, 4 * h * h]])
    return q * h / 420 * m
# [end: element]


class Beam:
    def __init__(self, length, ei, s, own, n=60, strip=0.0, supports=True, clamped=False):
        """own: mass per metre; strip: stiffness per metre of an elastic strip (N/m2)."""
        self.length, self.n, self.h = length, n, length / n
        self.x = np.linspace(0, length, n + 1)
        self.k = np.zeros((2 * n + 2,) * 2)
        self.m = np.zeros_like(self.k)
        for i in range(n):
            j = slice(2 * i, 2 * i + 4)
            self.k[j, j] += element(ei, s, self.h) + carried(self.h, strip)
            self.m[j, j] += carried(self.h, own)
        self.held = [0, 1] if clamped else ([0, 2 * n] if supports else [])
        self.free = np.setdiff1d(np.arange(2 * n + 2), self.held)
        self.own = own

    def spread(self, start, length, mass):
        """Add a mass spread evenly between start and start + length; only the part on the board counts."""
        for i in range(self.n):
            a, b = self.x[i], self.x[i + 1]
            part = max(0.0, min(b, start + length) - max(a, start)) / self.h
            j = slice(2 * i, 2 * i + 4)
            self.m[j, j] += carried(self.h, mass / length * part)
        return self

    def person(self, mass, crown):
        """A person with the crown of the head at `crown`, feet towards larger x."""
        for start, length, share in BODY:
            self.spread(crown + start, length, share * mass)
        return self

    def solve(self, force):
        u = np.zeros(len(self.k))
        f = self.free
        u[f] = solve(self.k[np.ix_(f, f)], force[f], assume_a="pos")
        return u

    def sag(self):
        """Deflection (m) under the weight of everything on the board."""
        up = np.zeros(len(self.k))
        up[::2] = G
        return self.solve(self.m @ up)[::2]

    def point(self, node, force):
        f = np.zeros(len(self.k))
        f[2 * node] = force
        return self.solve(f)[::2]

    def modes(self):
        """Natural frequencies (Hz), shapes with unit modal mass, and the share each takes of a shaken base."""
        f = self.free
        w2, v = eigh(self.k[np.ix_(f, f)], self.m[np.ix_(f, f)])
        shape = np.zeros((len(self.k), len(w2)))
        shape[f] = v
        rigid = np.zeros(len(self.k))
        rigid[::2] = 1
        return np.sqrt(np.maximum(w2, 0)) / 2 / np.pi, shape, shape.T @ self.m @ rigid
