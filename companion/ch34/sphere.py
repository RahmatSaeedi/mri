"""Chapter 34: round receive loops on a sphere around a conducting ball, Maxwell's equations complete.

Phasors exp(+i w t). The loops have the same current all around. B0 along z. SI units.
SNR is per unit of transverse magnetization: |b| / sqrt(R), b = (Bx + i By)/2 per ampere (part that receives, chapter 32).
"""
from __future__ import annotations

import math
import os
import sys

import numpy as np
from scipy.special import spherical_jn, spherical_yn, sph_harm_y

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import ch32.coil as c32  # noqa: E402

PI, MU0, EPS0, C0 = math.pi, c32.MU0, c32.EPS0, c32.C0
BALL, SHELL = 0.09, 0.105                    # radius of the ball (chapter 20), of the sphere that carries the wires
SIGMA, EPS_R = c32.SIGMA, c32.EPS_R


def jl(n, z):
    return spherical_jn(n, z), spherical_jn(n, z, derivative=True)


def h2(n, x):
    """Outgoing wave for exp(+iwt) and its derivative; x real."""
    return (spherical_jn(n, x) - 1j * spherical_yn(n, x),
            spherical_jn(n, x, derivative=True) - 1j * spherical_yn(n, x, derivative=True))


def legendre(lmax, x):
    """P_l(x) and dP_l/dx for l = 0..lmax."""
    x = np.asarray(x, float)
    p, d = [np.ones_like(x), x], [np.zeros_like(x), np.ones_like(x)]
    for l in range(1, lmax):
        p.append(((2 * l + 1) * x * p[l] - l * p[l - 1]) / (l + 1))
        d.append(d[l - 1] + (2 * l + 1) * p[l])
    return np.array(p), np.array(d)


class Ball:
    """Response of the ball for all orders l at one frequency."""

    def __init__(self, f, sigma=SIGMA, eps=EPS_R, ball=BALL, shell=SHELL, lmax=45):
        self.w, self.k0, self.ball, self.shell, self.sigma = 2 * PI * f, 2 * PI * f / C0, ball, shell, sigma
        self.l = np.arange(1, lmax + 1)
        self.lmax = lmax
        self.k1 = np.sqrt((self.w / C0) ** 2 * eps - 1j * self.w * MU0 * sigma)
        if self.k1.imag > 0:
            self.k1 = -self.k1
        x0, x1 = self.k0 * ball, self.k1 * ball
        j0, dj0 = jl(self.l, x0)
        h0, dh0 = h2(self.l, x0)
        j1, dj1 = jl(self.l, x1)
        # E and d(rE)/dr continuous: j0 + G h0 = T j1;  (x0 j0)' + G (x0 h0)' = T (x1 j1)'
        a, b, c = j0 + x0 * dj0, h0 + x0 * dh0, j1 + x1 * dj1
        self.G = (a * j1 - c * j0) / (c * h0 - b * j1)
        self.T = (j0 + self.G * h0) / j1

    def source(self, alpha):
        """Coefficient of f_l(r) P_l^1 in A_phi for 1 A in a loop of half-angle alpha."""
        l, dp = self.l, legendre(self.lmax, math.cos(alpha))[1][1:]
        s = math.sin(alpha)
        return -0.5j * self.k0 * MU0 * self.shell * s * (2 * l + 1) / (l * (l + 1)) * h2(l, self.k0 * self.shell)[0] * s * dp

    def resistance(self, alpha, cosg):
        """Resistance shared by two loops of half-angle alpha whose axes have the angle g (g = 0: own resistance)."""
        l, x = self.l, self.k0 * self.shell
        f = jl(l, x)[0] + self.G * h2(l, x)[0]
        dp = legendre(self.lmax, math.cos(alpha))[1][1:]
        term = 1j * self.w * self.shell * self.source(alpha) * f * 2 * PI * math.sin(alpha) ** 2 * dp
        return np.tensordot(term.real, legendre(self.lmax, cosg)[0][1:], 1)

    def fields(self, alpha, axes, point):
        """Complex B (x, y, z) per ampere at a point inside the ball, one row per loop."""
        r = max(np.linalg.norm(point), 1e-6)
        u = point / r
        ct = np.clip(axes @ u, -1, 1)
        perp = axes - ct[:, None] * u            # minus the unit vector of growing angle, times its sine
        p, d = legendre(self.lmax, ct)
        z = self.k1 * r
        j, dj = jl(self.l, z)
        coef = self.source(alpha) * self.T
        br = (coef * self.l * (self.l + 1) * j) @ p[1:] / r
        bt = -(coef * (j + z * dj)) @ d[1:] / r   # without the sine
        return br[:, None] * u - bt[:, None] * perp

    def ultimate(self, point, lmax=40):
        """Best |b|/sqrt(R) of any currents outside: both families of waves in the ball."""
        r, th, ph = np.linalg.norm(point), math.acos(point[2] / np.linalg.norm(point)), math.atan2(point[1], point[0])
        er = np.array([math.sin(th) * math.cos(ph), math.sin(th) * math.sin(ph), math.cos(th)])
        et = np.array([math.cos(th) * math.cos(ph), math.cos(th) * math.sin(ph), -math.sin(th)])
        ep = np.array([-math.sin(ph), math.cos(ph), 0.0])
        gx, gw = np.polynomial.legendre.leggauss(80)
        rr, wr = self.ball * (gx + 1) / 2, self.ball * gw / 2
        total = 0.0
        for l in range(1, lmax + 1):
            j, dj = jl(l, self.k1 * rr)
            loss_m = self.sigma * np.sum(wr * rr**2 * abs(j) ** 2)
            loss_e = self.sigma / abs(self.k1) ** 2 * np.sum(wr * (l * (l + 1) * abs(j) ** 2 + abs(j + self.k1 * rr * dj) ** 2))
            jp, djp = jl(l, self.k1 * r)
            n = math.sqrt(l * (l + 1))
            for m in range(-l, l + 1):
                y = sph_harm_y(l, m, th, ph)
                e = 1e-5
                dy = (sph_harm_y(l, m, th + e, ph) - sph_harm_y(l, m, th - e, ph)) / (2 * e)
                xt, xp = -m / math.sin(th) * y / n, -1j * dy / n
                x_vec = xt * et + xp * ep
                curl = 1j * n / r * jp * y * er + (jp + self.k1 * r * djp) / r * (-xp * et + xt * ep)
                for b, loss in ((1j / self.w * curl, loss_m), (1j / self.w * self.k1 * jp * x_vec, loss_e)):
                    total += abs((b[0] + 1j * b[1]) / 2) ** 2 / loss
        return math.sqrt(total)


def spread(n):
    """n directions, nearly evenly spread over the whole sphere (charges that repel each other); always the same answer."""
    i = np.arange(n) + .5
    ph, z = PI * (1 + 5**.5) * i, 1 - 2 * i / n
    p = np.stack([np.sqrt(1 - z * z) * np.cos(ph), np.sqrt(1 - z * z) * np.sin(ph), z], 1)
    step, steps = 1.0 / n, 1500 if n < 100 else 700
    for _ in range(steps):
        d = p[:, None] - p[None]
        q = np.sum(d**2, 2) + np.eye(n)
        g = np.sum(d / q[..., None] ** 1.5, 1)
        g -= np.sum(g * p, 1)[:, None] * p
        p = p + step * g / (np.max(np.linalg.norm(g, axis=1)) + 1e-12) * .5
        p /= np.linalg.norm(p, axis=1)[:, None]
        step *= .995 if n >= 100 else .997
    return p


def loop_angle(n, shell=SHELL):
    """Half-angle of n equal loops in the hexagonal pattern with centres 1.5 radii apart: the area of the sphere fixes it."""
    a = shell * math.sqrt(4 * PI / (n * math.sqrt(3) / 2 * 1.5**2))
    return math.asin(min(a / shell, 1.0)) if a < shell else PI / 2


def receive(ball, alpha, axes, points):
    """(Bx + i By)/2 per ampere: one row per point, one column per loop."""
    return np.array([(lambda v: (v[:, 0] + 1j * v[:, 1]) / 2)(ball.fields(alpha, axes, p)) for p in points])


def own_resistance(alpha, shell, f, rw, coil=1.0):
    """Conductor and capacitors of one loop; radiation is already in the wave solution."""
    a = shell * math.sin(alpha)
    return coil * (c32.coil_resistance(a, rw, f) - 20 * PI**2 * (2 * PI * f * a / C0) ** 4)


def best_snr(b, cov):
    """Optimum combination, one value per row of b."""
    return np.sqrt(np.sum(b.conj() * np.linalg.solve(cov, b.T).T, 1).real)


def ring(r, n=8):
    """n points in the plane z = 0 at radius r."""
    t = (np.arange(n) + .3) * 2 * PI / n
    return np.stack([r * np.cos(t), r * np.sin(t), 0 * t], 1)
