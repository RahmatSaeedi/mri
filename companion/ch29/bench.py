"""Chapter 29, part 4: gradient coils of the bench magnet, whose B0 stands ACROSS the bore.

Cylinder axis s along the bore. phi is measured from B0. Only the component along B0 counts:
B_b = B_r cos(phi) - B_phi sin(phi). Gradient along B0: m = 2, Phi ~ r^2 cos(2 phi). Gradient along the bore: m = 1, Phi ~ r s cos(phi).
The third coil (up) is the first one turned by 45 degrees. No heavy metal stands behind the coils, so the lost power is made least, not the energy.
"""
from __future__ import annotations

import math

import contourpy
import numpy as np

from ch29.design import biot_savart, least_energy, resample, wire_length
from ch29.sheet import RHO20, Layer, mutual


class BenchCoil:
    def __init__(self, m, a, h, sphere=0.10, eps=0.05, dense=None, n=8):
        self.m, self.a, self.sphere = m, a, sphere
        self.layer = la = Layer(a, h, m, n, "even" if m == 2 else "odd")
        t, f = np.meshgrid((np.arange(7) + 0.5) * math.pi / 14, np.arange(0, 181, 15) * math.pi / 180)
        self.pts = np.stack([np.sin(t) * np.cos(f), np.sin(t) * np.sin(f), np.cos(t)], -1).reshape(-1, 3) * sphere
        self.F = self.along(self.pts)
        self.goal = self.pts[:, 0] if m == 2 else self.pts[:, 2]
        d = 1e-3
        one = self.along(np.array([[d, 0, 0], [1e-7, 0, d]]))[0 if m == 2 else 1] / d
        c, b = [self.F, -self.F], [self.goal + eps * sphere, eps * sphere - self.goal]
        if dense:
            zz = np.linspace(0, h, 60)
            for q in (la.dp(zz).T, la.p(zz).T * m / a):
                c += [q, -q]
                b += [np.full(120, dense)]
        self.R, self.M = la.resistance(1.0), mutual(la, la)
        self.c = least_energy(self.R, one[None], np.array([1.0]), np.vstack(c), np.concatenate(b))

    def along(self, p):
        """field along B0 at points (along B0, up, along the bore), per unit coefficient"""
        r, f, m = np.hypot(p[:, 0], p[:, 1]), np.arctan2(p[:, 1], p[:, 0]), self.m
        g, gr, _ = self.layer.potential(np.maximum(r, 1e-9), p[:, 2])
        return (-gr.T * np.cos(m * f) * np.cos(f) - m / np.maximum(r, 1e-9) * g.T * np.sin(m * f) * np.sin(f)).T

    def psi(self, z):
        return self.c @ self.layer.p(z)

    def dense(self):
        z = np.linspace(0, self.layer.h, 2001)
        return max(np.abs(self.c @ self.layer.dp(z)).max(), self.m / self.a * np.abs(self.psi(z)).max())

    def wires(self, gradient, turns):
        """turns contours per eye; returns loops and their current"""
        z, m = np.linspace(-self.layer.h, self.layer.h, 801), self.m
        p = self.psi(z) * gradient
        current = np.abs(p).max() / turns
        f = np.linspace(-math.pi / m / 2, 2 * math.pi - math.pi / m / 2, 721)
        g = contourpy.contour_generator(f, z, np.outer(p, np.cos(m * f)))
        out = []
        for lev in (np.arange(-turns, turns) + 0.5) * current:
            for line in g.lines(lev):
                if len(line) > 8:
                    ff, zz = line[:, 0], line[:, 1]
                    if np.sum(ff[:-1] * zz[1:] - ff[1:] * zz[:-1]) * lev > 0:
                        ff, zz = ff[::-1], zz[::-1]
                    out.append((0, resample(np.stack([self.a * np.cos(ff), self.a * np.sin(ff), zz], 1), 0.004)))
        return out, current


def turned(loops):
    """45 degrees about the bore: the gradient along B0 becomes the gradient upwards"""
    c = math.sqrt(0.5)
    rot = np.array([[c, -c, 0], [c, c, 0], [0, 0, 1]])
    return [(i, w @ rot.T) for i, w in loops]


def summary(coil, gradient, turns, wire, slew=30.0):
    loops, current = coil.wires(gradient, turns)
    d = 1e-3
    p = np.array([[d, 0, 0]]) if coil.m == 2 else np.array([[0, 0, d]])
    g = biot_savart(loops, p, current)[0, 0] / d
    b = biot_savart(loops, coil.pts, current)[:, 0]
    r = RHO20 * wire_length(loops) / (math.pi * wire**2 / 4)
    eta = g / current
    ind = float(coil.c @ coil.M @ coil.c) * eta**2
    i = gradient / eta
    return {"eta": eta, "error": float(np.max(np.abs(b / g - coil.goal)) / coil.sphere), "length": wire_length(loops), "R": r, "L": ind,
            "I": i, "P": r * i * i, "V": r * i + ind * slew / eta, "pitch": 1 / (coil.dense() * gradient) * current, "loops": len(loops)}
