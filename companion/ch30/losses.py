"""Chapter 30: heat of an alternating current in ALL copper layers, not only in the coil that carries it.

Fields from the current sheets of chapter 29 (Bessel functions). In each layer: strips of the coil's width,
  own current: foil with the current spread by the skin effect on both faces;
  field along the layer: foil in a field that is equal on both faces;
  field across the layer: thin strip, no screening (upper estimate).
"""
from __future__ import annotations

import math

import numpy as np

from bookdata import read
from ch29 import coils as C

RHO, MU = 1.724e-8, 4e-7 * math.pi
THICK = (4e-3, 3.5e-3)
RADII = {"x": (0.3875, 0.4375), "y": (0.3935, 0.443), "z": (0.3995, 0.432)}
Z = np.linspace(-0.75, 0.75, 101)
PHI = np.linspace(0, 2 * math.pi, 73)[:-1]


def depth(f, rho=RHO):
    return math.sqrt(rho / (math.pi * f * MU))


def own(h, d):
    """loss over direct current: current of the foil itself, field equal and opposite on the faces"""
    x = h / d
    return x / 2 * (math.sinh(x) + math.sin(x)) / (math.cosh(x) - math.cos(x))


def along(h, d, rho=RHO):
    """W/m2 per (A/m)^2 rms: foil in a field that is the same on both faces"""
    x = h / d
    return 2 * rho / d * (math.sinh(x) - math.sin(x)) / (math.cosh(x) + math.cos(x))


def angle(n):
    return PHI - (math.pi / 2 if n == "y" else 0)


def density(n, i):
    """surface current in A/m at 45 mT/m"""
    c = C.coil(n)
    la, m = c.layers[i], c.m
    on = np.abs(Z) <= la.h
    return C.G * np.hypot(np.outer(c.dpsi(i, Z) * on, np.cos(m * angle(n))), np.outer(m * c.psi(i, Z) * on / la.a, np.sin(m * angle(n))))


def field(n, r):
    c = C.coil(n)
    k, m, o = c.layers[0].n, c.m, np.zeros((3, Z.size))
    for i, la in enumerate(c.layers):
        o += np.array([t @ c.c[i * k:(i + 1) * k] for t in la.potential(np.full(Z.size, r), Z)])
    co, si = np.cos(m * angle(n)), np.sin(m * angle(n))
    return C.G * np.array([np.outer(o[1], co), np.outer(o[2], co), np.outer(m * o[0] / r, si)])


def factors(n="x", f=962, solid=False, rho=RHO):
    """total heat of all layers over the direct-current heat of coil n, and the same heat per layer at the densest place.
    solid: the copper of the other coils is left standing between the turns (86 % copper), otherwise strips of one width"""
    d, dense = depth(f, rho), {m: [density(m, i) for i in (0, 1)] for m in "xyz"}
    width = {m: read("ch29", f"clinical_{m}_strip_width") for m in "xyz"}
    base = lambda i: C.AMP * rho / width[n] / THICK[i]  # noqa: E731
    dc = sum((dense[n][i] * base(i)).sum() * RADII[n][i] for i in (0, 1))
    spot = np.unravel_index(dense[n][0].argmax(), dense[n][0].shape)
    ref, total, local = dense[n][0][spot] * base(0), 0.0, {}
    for m in "xyz":
        for i in (0, 1):
            r, h = RADII[m][i], THICK[i]
            if m == n:
                b = (field(n, r * (1 - 1e-7)) + field(n, r * (1 + 1e-7))) / 2
            else:
                b = field(n, r)
            fill = dense[m][i] * width[m] / C.AMP
            if solid and m != n:
                fill = 0.86 * np.outer(np.abs(Z) <= C.coil(m).layers[i].h, np.ones(PHI.size))
            w = ((b[1]**2 + b[2]**2) / MU**2 * along(h, d, rho) + b[0]**2 * (2 * math.pi * f * width[m])**2 / 12 * h / rho) * fill
            if m == n:
                w = w + own(h, d) * dense[n][i] * base(i)
            total += w.sum() * r
            if i == 0:
                local[m] = float((w[spot] if m == n else w[spot] / max(fill[spot], 1e-9) * 0.86) / ref)
    return total / dc, local
