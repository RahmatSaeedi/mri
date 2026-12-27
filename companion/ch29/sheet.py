"""Chapter 29, part 1: currents on cylinders. A stream function psi(phi, z) = p(z) cos(m phi), in amperes, on each cylinder;
J_phi = -dpsi/dz, J_z = (1/a) dpsi/dphi. Every quantity of a coil is linear or quadratic in the coefficients of p.

Outside the currents B = -grad(Phi) and Phi obeys Laplace's equation, so one Fourier component e^(ikz) cos(m phi) is
I_m(|k| r) inside and K_m(|k| r) outside the cylinder (derivation in the chapter).
"""
from __future__ import annotations

import math

import numpy as np
from scipy.special import iv, ivp, kv, kvp

MU0 = 4e-7 * math.pi
RHO20 = 1.724e-8                                    # ohm m, copper at 20 C
K = np.arange(0.2, 300.0, 0.4)                     # 1/m, midpoints
DK = 0.4


def _sinc(x, h):
    """sin(x h)/x"""
    return h * np.sinc(x * h / math.pi)


class Layer:
    """One cylinder of radius a and half length h with n functions sin or cos that vanish at both ends."""

    def __init__(self, a, h, m, n, parity="odd"):
        self.a, self.h, self.m, self.n, self.parity = a, h, m, n, parity
        k = np.arange(1, n + 1)
        self.q = k * math.pi / h if parity == "odd" else (k - 0.5) * math.pi / h
        s = 1 if parity == "even" else -1
        # transform of p: real for even functions; for odd ones the factor -i is left out and put back in `field`
        self.P = np.array([_sinc(q - K, h) + s * _sinc(q + K, h) for q in self.q])

    def p(self, z):
        z = np.atleast_1d(z)
        f = np.sin if self.parity == "odd" else np.cos
        return np.where(np.abs(z) <= self.h, f(np.outer(self.q, z)), 0.0)

    def dp(self, z):
        z = np.atleast_1d(z)
        d = np.cos(np.outer(self.q, z)) if self.parity == "odd" else -np.sin(np.outer(self.q, z))
        return np.where(np.abs(z) <= self.h, self.q[:, None] * d, 0.0)

    # ---- potential Phi = g(r, z) cos(m phi), as rows (points) x columns (functions)
    def _radial(self, r, kind):
        """radial factor of Phi/(i sgn k) per unit J_phi(k): value or derivative with respect to r"""
        a, m = self.a, self.m
        r = np.asarray(r, float)[:, None]
        if np.all(r < a):
            outer, f, fp = kvp(m, K * a), iv(m, K * r), ivp(m, K * r)
        else:
            outer, f, fp = ivp(m, K * a), kv(m, K * r), kvp(m, K * r)
        return MU0 * a * outer * (f if kind == "g" else K * fp)

    def potential(self, r, z):
        """g, dg/dr, dg/dz of Phi = g cos(m phi), per unit coefficient."""
        z = np.asarray(z, float)[:, None]
        s, c = np.sin(K * z), np.cos(K * z)
        # Phi(k) = -i sgn(k) mu0 a K'(ka) I(kr) J_phi(k),  J_phi(k) = -i k P(k)   ->  Phi(k) = -|k| mu0 a K' I P(k)
        if self.parity == "even":
            e, ez = c, -K * s
        else:                                       # P(k) = -i * self.P
            e, ez = s, K * c
        w = DK / math.pi
        g = -(self._radial(r, "g") * K * e * w) @ self.P.T
        gr = -(self._radial(r, "d") * K * e * w) @ self.P.T
        gz = -(self._radial(r, "g") * K * ez * w) @ self.P.T
        return g, gr, gz

    def bz(self, r, z):
        return -self.potential(r, z)[2]

    def br(self, r, z):
        return -self.potential(r, z)[1]

    def resistance(self, sheet=1.0):
        """integral of |J|^2 over the cylinder, times the sheet resistance"""
        e = math.pi if self.m else 2 * math.pi
        z = (np.arange(4000) + 0.5) * 2 * self.h / 4000 - self.h
        p, d = self.p(z), self.dp(z)
        return sheet * e * self.a * (d @ d.T + (self.m / self.a)**2 * p @ p.T) * (z[1] - z[0])


def mutual(u, v):
    """Energy matrix: W = 1/2 c M c, with c in amperes."""
    a, b = min(u.a, v.a), max(u.a, v.a)
    e = math.pi if u.m else 2 * math.pi
    f = -MU0 * u.a * v.a * K**2 * ivp(u.m, K * a) * kvp(u.m, K * b) * DK / math.pi
    return e * (u.P * f) @ v.P.T


def stack(layers, name, *args):
    return np.hstack([getattr(x, name)(*args) for x in layers])


def energy(layers):
    return np.block([[mutual(u, v) for v in layers] for u in layers])


def half_plane(radius, n=20):
    """Points of the half plane phi = 0 on the sphere and inside it (r, z >= 0)."""
    t = (np.arange(n) + 0.5) * math.pi / 2 / n
    s = np.concatenate([np.full(n, radius), np.full(n, 0.6 * radius)])
    t = np.tile(t, 2)
    return s * np.sin(t), s * np.cos(t)
