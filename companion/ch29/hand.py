"""Chapter 29, part 1: what can be calculated with a pencil, and the small program printed in the chapter."""
from __future__ import annotations

import math

import numpy as np
from scipy.optimize import brentq
from scipy.special import ellipe, ellipk

MU0 = 4e-7 * math.pi


# ---- two loops with opposite currents (z gradient)
def loop_axis(a, s):
    return MU0 * a * a / 2 / (a * a + s * s)**1.5


def pair_efficiency(a, d):
    """T/m per ampere-turn in each loop; the loops stand at +d and -d"""
    return 3 * MU0 * a * a * d / (a * a + d * d)**2.5


def pair_error(a, d, z):
    """field on the axis over G z, minus 1"""
    return (loop_axis(a, z - d) - loop_axis(a, z + d)) / pair_efficiency(a, d) / z - 1


# ---- arcs (x gradient): a ring with the current I cos(phi) at the distance u a from the middle plane
def arc_shape(u):
    """dBz/dx at the axis, in units of mu0 I / (4 a^2)"""
    return (2 - u * u) / (1 + u * u)**2.5


def arc_third(u):
    """second derivative of arc_shape: it decides the third-order error"""
    e = 1e-3
    return (arc_shape(u + e) - 2 * arc_shape(u) + arc_shape(u - e)) / e**2


ARC = 4 / math.pi * math.sin(math.pi / 3)                      # cos(phi) part of a +I arc of 120 degrees and the -I arc opposite


def golay_places():
    return brentq(arc_third, 0.2, 0.6), brentq(arc_third, 2.0, 3.2)


def golay_efficiency(a, u1, u2):
    """T/m per ampere-turn: four saddles, arcs at u1 a and return arcs at u2 a"""
    return 2 * ARC * MU0 / (4 * a * a) * (arc_shape(u1) - arc_shape(u2))


# ---- rings on a cylinder: the small design program
def ring_bz(a, h, r, z):
    """Bz per ampere of a ring of radius a at height h"""
    q = (a + r)**2 + (z - h)**2
    m = 4 * a * r / q
    return 2e-7 / np.sqrt(q) * (ellipk(m) + (a * a - r * r - (z - h)**2) / ((a - r)**2 + (z - h)**2) * ellipe(m))


def ring_mutual(a, b, d):
    m = 4 * a * b / ((a + b)**2 + d * d)
    k = np.sqrt(m)
    return MU0 * np.sqrt(a * b) * ((2 / k - k) * ellipk(m) - 2 / k * ellipe(m))


def ring_problem(a=0.3995, pitch=0.05, pairs=14, sphere=0.20, wire=0.02):
    """F: field in the sphere from each pair of rings (+I at +h, -I at -h); M: their inductances; goal: field of 1 T/m"""
    h = pitch * (np.arange(pairs) + 0.5)
    t = (np.arange(12) + 0.5) * math.pi / 24
    r, z = sphere * np.sin(t), sphere * np.cos(t)
    F = ring_bz(a, h[None], r[:, None], z[:, None]) - ring_bz(a, -h[None], r[:, None], z[:, None])
    near = np.abs(h[:, None] - h[None])
    near = np.where(near == 0, 0.2235 * wire, near)
    M = 2 * (ring_mutual(a, a, near) - ring_mutual(a, a, h[:, None] + h[None]))
    return h, F, M, z


def design(F, goal, M, beta):
    return np.linalg.solve(F.T @ F + beta**2 * M, F.T @ goal)
