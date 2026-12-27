"""Chapter 29, part 2: the coil with the least field energy that keeps every limit; its wires; what the metal does to the field."""
from __future__ import annotations

import math

import contourpy
import numpy as np
from scipy.linalg import eigh
from scipy.optimize import minimize

from ch29.sheet import MU0, RHO20, Layer, energy, mutual, stack

STEEL = 1 / 7.17e-7                                               # S/m, type 304 at 20 C (chapter 8)
SHELLS = ((0.4515, 3e-3, STEEL, 1.8), (0.4815, 3e-3, 2.5e8, 1.7))  # bore wall and cold shield of chapter 8: radius, wall, S/m, length
RAMP = 45e-3 / 200


def least_energy(h, a_eq, b_eq, a, b):
    """min x.h.x with a_eq x = b_eq and a x <= b, in coordinates where the energy is the square of a length."""
    t = np.linalg.inv(np.linalg.cholesky(h)).T
    keep = np.linalg.norm(a, axis=1) > 1e-12
    e, a, b = a_eq @ t, a[keep] @ t, b[keep]
    size = np.linalg.norm(a, axis=1)
    a, b = a / size[:, None], b / size
    y0 = e.T @ np.linalg.solve(e @ e.T, b_eq)
    s = np.linalg.norm(y0)
    r = minimize(lambda y: y @ y / 2, y0 / s, jac=lambda y: y, method="SLSQP", options={"maxiter": 500, "ftol": 1e-10},
                 constraints=[{"type": "eq", "fun": lambda y: e @ y - b_eq / s, "jac": lambda y: e},
                              {"type": "ineq", "fun": lambda y: b / s - a @ y, "jac": lambda y: -a}])
    if not r.success:
        raise RuntimeError("no coil keeps all these limits: " + r.message)
    return t @ (r.x * s)


class Coil:
    """Coefficients for a gradient of 1 T/m; psi in amperes per (T/m)."""

    def __init__(self, m, a, ha, b=None, hb=None, sphere=0.20, eps=0.05, stray=None, eddy=None, spacing=None, n=10, cold=0.48):
        """m = 1: x coil, m = 0: z coil. eps: largest error of Bz in the sphere over G*radius. stray: Br at the cold shield over G, m.
        eddy: field of the eddy currents just after a step, in the sphere, over G*radius. spacing: least ampere-free pitch, A/m per T/m."""
        par = "odd" if m else "even"
        self.m, self.radius = m, sphere
        self.layers = [Layer(a, ha, m, n, par)] + ([Layer(b, hb, m, n, par)] if b else [])
        self.M = energy(self.layers)
        t = (np.arange(16) + 0.5) * math.pi / 32
        self.r, self.z = sphere * np.sin(t), sphere * np.cos(t)
        self.F = stack(self.layers, "bz", self.r, self.z)
        self.goal = self.r if m else self.z
        self.zc = np.linspace(0, 0.85, 40)
        self.S = stack(self.layers, "br", np.full(40, cold), self.zc)
        c = [self.F, -self.F]
        d = [self.goal + eps * sphere, eps * sphere - self.goal]
        if stray:
            c += [self.S, -self.S]
            d += [np.full(80, stray)]
        if eddy:
            e = self.eddy_matrix()
            c += [e, -e]
            d += [np.full(32, eddy * sphere)]
        if spacing:
            for i, x in enumerate(self.layers):
                zz = np.linspace(0, x.h, 60)
                for q in [x.dp(zz).T] + ([x.p(zz).T / x.a] if m else []):
                    row = np.zeros((60, len(self.M)))
                    row[:, i * n:(i + 1) * n] = q
                    c += [row, -row]
                    d += [np.full(120, spacing)]
        self.c = least_energy(self.M, self.centre(self.layers), np.array([1.0]), np.vstack(c), np.concatenate(d))

    def centre(self, layers):
        """dBz/dx (or /dz) at the centre"""
        d, o = np.array([1e-3]), np.array([1e-6])
        return stack(layers, "bz", d if self.m else o, o if self.m else d) / 1e-3

    # ---- the metal behind the coil
    def shells(self, n=16):
        par = "odd" if self.m else "even"
        return [Layer(r, le / 2, self.m, n, par) for r, _, _, le in SHELLS]

    def eddy_matrix(self):
        s = self.shells()
        return -stack(s, "bz", self.r, self.z) @ np.linalg.solve(energy(s), self.coupling(s))

    def coupling(self, s):
        return np.block([[mutual(u, v) for v in self.layers] for u in s])

    def modes(self, shells=SHELLS, n=24):
        """Shares alpha_k of the missing gradient after a step, and their time constants."""
        par = "odd" if self.m else "even"
        s = [Layer(r, le / 2, self.m, n, par) for r, _, _, le in shells]
        big = np.zeros((n * len(s),) * 2)
        for i, (x, (_, wall, sigma, _)) in enumerate(zip(s, shells)):
            big[i * n:(i + 1) * n, i * n:(i + 1) * n] = x.resistance(1 / (sigma * wall))
        lam, v = eigh(big, energy(s))
        return (self.centre(s)[0] @ v) * (v.T @ (self.coupling(s) @ self.c)), 1 / lam

    def missing(self, t, ramp=RAMP, shells=SHELLS):
        """Missing part of the gradient, t seconds after the end of a ramp."""
        al, tau = self.modes(shells)
        return float(np.sum(al * tau / ramp * (1 - np.exp(-ramp / tau)) * np.exp(-t / tau)))

    # ---- numbers of the sheet, for 1 T/m
    @property
    def error(self):
        return float(np.max(np.abs(self.F @ self.c - self.goal)) / self.radius)

    @property
    def stray(self):
        return float(np.max(np.abs(self.S @ self.c)))

    @property
    def energy2(self):
        """twice the energy for 1 T/m, that is L/eta^2: volt-amperes per (T/m)(T/m/s)"""
        return float(self.c @ self.M @ self.c)

    def psi(self, layer, z):
        n = self.layers[0].n
        return self.c[layer * n:(layer + 1) * n] @ self.layers[layer].p(z)

    def dpsi(self, layer, z):
        n = self.layers[0].n
        return self.c[layer * n:(layer + 1) * n] @ self.layers[layer].dp(z)

    def dense(self, layer):
        z = np.linspace(0, self.layers[layer].h, 3001)
        return max(np.abs(self.dpsi(layer, z)).max(), np.abs(self.psi(layer, z)).max() / self.layers[layer].a if self.m else 0)

    # ---- wires: contours of psi, each carrying the current of one step
    def wires(self, gradient, current):
        """Closed loops (points x, y, z) for every contour at (i - 1/2) current. The sense of each loop follows from J = n x grad psi."""
        out = []
        for i, x in enumerate(self.layers):
            z = np.linspace(-x.h, x.h, 1201)
            p = self.psi(i, z) * gradient
            if not self.m:                                       # rings: one where psi crosses a level
                top = np.abs(p).max()
                for lev in np.arange(math.floor(p.min() / current) + 0.5, p.max() / current) * current:
                    k = np.nonzero((p[:-1] - lev) * (p[1:] - lev) < 0)[0]
                    for j in k:
                        z0 = z[j] + (lev - p[j]) / (p[j + 1] - p[j]) * (z[1] - z[0])
                        f = np.linspace(0, 2 * math.pi, 361)
                        s = 1 if p[j + 1] < p[j] else -1         # J_phi = -dpsi/dz
                        out.append((i, np.stack([x.a * np.cos(f), s * x.a * np.sin(f), np.full(361, z0)], 1)))
                assert top > current
                continue
            f = np.linspace(-math.pi / 2, 3 * math.pi / 2, 721)
            g = contourpy.contour_generator(f, z, np.outer(p, np.cos(f)))
            for lev in np.arange(math.floor(p.min() / current) + 0.5, np.abs(p).max() / current) * current:
                for line in g.lines(lev):
                    if len(line) > 8:
                        ff, zz = line[:, 0], line[:, 1]
                        area = np.sum(ff[:-1] * zz[1:] - ff[1:] * zz[:-1])
                        # J_phi = -dpsi/dz, J_z = dpsi/dphi/a: with psi > 0 inside the loop the sense is negative in (phi, z)
                        if area * lev > 0:
                            ff, zz = ff[::-1], zz[::-1]
                        out.append((i, resample(np.stack([x.a * np.cos(ff), x.a * np.sin(ff), zz], 1))))
        return out


def resample(p, step=0.01):
    d = np.concatenate([[0], np.cumsum(np.linalg.norm(np.diff(p, axis=0), axis=1))])
    s = np.linspace(0, d[-1], max(12, int(d[-1] / step)) + 1)
    return np.stack([np.interp(s, d, p[:, k]) for k in range(3)], 1)


def biot_savart(loops, points, current):
    """Field of the closed loops at the points (straight pieces, exact formula)."""
    b = np.zeros((len(points), 3))
    for _, w in loops:
        a, c = w[:-1][None] - points[:, None], w[1:][None] - points[:, None]
        la, lc = np.linalg.norm(a, axis=2), np.linalg.norm(c, axis=2)
        k = (la + lc) / (la * lc * (la * lc + np.sum(a * c, axis=2)))
        b += 1e-7 * current * np.sum(np.cross(a, c) * k[..., None], axis=1)
    return b


def wire_length(loops):
    return sum(float(np.sum(np.linalg.norm(np.diff(w, axis=0), axis=1))) for _, w in loops)


def neumann(loops, width, thick, step=0.02):
    """Self-inductance of all loops in series, for a pattern with mirror planes z = 0 and x = 0 (x coil) or z = 0 (z coil); a strip acts like a thin wire at the distance 0.2235 (w + t) from itself."""
    d2 = (0.2235 * (width + thick))**2
    loops = [resample(w, step) for _, w in loops]
    mid = np.vstack([(w[1:] + w[:-1]) / 2 for w in loops])
    dl = np.vstack([np.diff(w, axis=0) for w in loops])
    part = mid[:, 2] > 0                                         # one half of the pieces against all of them, then twice
    total, one, pts = 0.0, dl[part], mid[part]
    for i in range(0, len(pts), 500):
        r2 = np.sum((pts[i:i + 500, None] - mid[None])**2, axis=2)
        total += 2 * np.sum((one[i:i + 500] @ dl.T) / np.sqrt(r2 + d2))
    # a piece of length s with itself: exact integral instead of the midpoint value
    s, d = np.linalg.norm(dl, axis=1), math.sqrt(d2)
    exact = 2 * (s * np.arcsinh(s / d) - np.sqrt(s**2 + d2) + d)
    return 1e-7 * (total + np.sum(exact - s**2 / d))


def resistance(loops, width, thick, rho=RHO20):
    return rho * wire_length(loops) / (width * thick)
