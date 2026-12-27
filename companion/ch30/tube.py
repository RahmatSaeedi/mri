"""Chapter 30: vibration of the gradient coil as one thin tube, free at both ends.

Displacement: u = U(z) cos(n phi) along the tube, v = V(z) sin(n phi) round it, w = W(z) cos(n phi) outwards.
U, V, W are sums of Legendre polynomials (Ritz method); strains after Love. The current of an x coil pushes with cos(phi): n = 1.
"""
from __future__ import annotations

import math

import numpy as np
from numpy.polynomial import legendre as P
from scipy.linalg import eigh


class Tube:
    def __init__(self, length, radius, wall, young, poisson, density, n=1, terms=14, ends="free"):
        self.L, self.R, self.t, self.E, self.nu, self.rho, self.n = length, radius, wall, young, poisson, density, n
        s, w = P.leggauss(60)
        h = length / 2
        self.z, self.w = s * h, w * h
        eye = np.eye(terms)
        val = lambda d: np.array([P.legval(s, P.legder(c, d) if d else c) for c in eye]) / h**d  # noqa: E731
        p, p1, p2 = val(0), val(1), val(2)
        if ends == "held":                                  # round ends kept round and in place, free along the tube
            b, b1, b2 = 1 - s**2, -2 * s, -2.0
            q, q1, q2 = p * b, p1 * b + p * b1 / h, p2 * b + 2 * p1 * b1 / h + p * b2 / h**2
        else:
            q, q1, q2 = p, p1, p2
        o = np.zeros_like(p)
        R, m = radius, n
        row = lambda u, v, w: np.vstack([u, v, w])  # noqa: E731
        ez, ef, g = row(p1, o, o), row(o, m * q, q) / R, row(-m / R * p, q1, o)
        kz, kf, tw = row(o, o, -q2), row(o, m * q, m * m * q) / R**2, row(o, q1, m * q1) * 2 / R
        dot = lambda a, b: (a * self.w) @ b.T  # noqa: E731
        c, d = young * wall / (1 - poisson**2), young * wall**3 / 12 / (1 - poisson**2)

        def part(k, x, y, s_):
            return k * (dot(x, x) + dot(y, y) + poisson * (dot(x, y) + dot(y, x)) + (1 - poisson) / 2 * dot(s_, s_))
        area = R * (math.pi if n else 2 * math.pi)
        self.K = area * (part(c, ez, ef, g) + part(d, kz, kf, tw))
        self.radial = row(o, o, q)
        self.M = area * density * wall * (dot(row(p, o, o), row(p, o, o)) + dot(row(o, q, o), row(o, q, o)) + dot(self.radial, self.radial))
        self.area = area
        lam, self.v = eigh(self.K, self.M)
        self.f = np.sqrt(np.maximum(lam, 0)) / 2 / math.pi

    def elastic(self, floor=5.0):
        """natural frequencies without the motions of the tube as a rigid body"""
        return self.f[self.f > floor]

    def push(self, pressure):
        """force of each mode for a radial pressure p(z) cos(n phi)"""
        return self.v.T @ (self.area * (self.radial * self.w) @ pressure)

    def motion(self, pressure, freq, zeta, keep=None):
        """complex amplitude of the outward displacement W(z), for each frequency; rigid motions carry no damping"""
        q, om, o0 = self.push(pressure), 2 * math.pi * np.atleast_1d(freq)[:, None], 2 * math.pi * self.f
        use = np.arange(len(self.f)) if keep is None else keep
        amp = q[use] / (o0[use]**2 - om**2 + 2j * zeta * o0[use] * om)
        return amp @ (self.v[:, use].T @ self.radial)
