"""Chapter 23: what a turn, a layer or a coil in the wrong place does to the field and to
the forces of the 3 T magnet of chapter 22."""
from __future__ import annotations

import math
import os
import sys

import numpy as np
from numpy.polynomial import legendre

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import constant  # noqa: E402
from ch22 import design as D  # noqa: E402
from ch22 import field as F  # noqa: E402

B0 = constant("clinical_field")
NAMES = ("main 1", "main 2", "main 3", "shield")
T = np.linspace(0, np.pi, 181)
R, Z = D.R_DSV * np.sin(T), D.R_DSV * np.cos(T)


# [start: change]
def one(coil):
    """Field (T) of ONE winding, without its mirror image, on the 45 cm sphere."""
    f = F.filaments([coil], 8)
    f = f[:, : f.shape[1] // 2]
    return F.loop_field(f[0], f[1], R[:, None], Z[:, None])[0] @ f[2]


def change(coil, other):
    """Change of the field (ppm of 3 T) when one winding is replaced by another one with
    the same ampere-turns."""
    a1, a2, z1, z2, j = coil
    b1, b2, y1, y2 = other
    k = j * (a2 - a1) * (z2 - z1) / ((b2 - b1) * (y2 - y1))
    return 1e6 * (one((b1, b2, y1, y2, k)) - one(coil)) / B0
# [end: change]


def pp(q):
    return float(np.ptp(q))


def orders(q, nmax=12):
    """Coefficients (ppm) of the zonal harmonics on the sphere, orders 0, 1, 2, ..."""
    return legendre.legfit(np.cos(T), q, nmax)


def rest(q, corrected):
    """Peak-to-peak of what stays when the listed orders are removed exactly."""
    c = orders(q)
    keep = c.copy()
    keep[list(corrected)] = 0
    return pp(q - legendre.legval(np.cos(T), c - keep))


def moved(coil, dz=0.0, dr=0.0):
    a1, a2, z1, z2, _ = coil
    return a1 + dr, a2 + dr, z1 + dz, z2 + dz


def both_ends(q):
    """The same change made also at the mirror image."""
    return q + q[::-1]


def force_between(shield, mains, dz):
    """Axial force (N) on the pair of shielding coils, moved by dz, in the field of the main coils."""
    a, z, cur = F.filaments(shield, 12)
    br = F.field(mains, a, z + dz, n=12)[1]
    return float(np.sum(-2 * math.pi * a * cur * br))


def self_inductance(coil, turns, cell=0.006):
    """Inductance (H) of one winding alone."""
    a1, a2, z1, z2, _ = coil
    nr, nz = round((a2 - a1) / cell), round((z2 - z1) / cell)
    dr, dz = (a2 - a1) / nr, (z2 - z1) / nz
    a, z = (x.ravel() for x in np.meshgrid(a1 + (np.arange(nr) + .5) * dr, z1 + (np.arange(nz) + .5) * dz))
    with np.errstate(all="ignore"):
        m = F.mutual(a[:, None], a[None], z[:, None] - z[None])
    np.fill_diagonal(m, F.MU0 * a * (np.log(8 * a / (0.2235 * (dr + dz))) - 2))
    per = turns / a.size
    return float(m.sum()) * per**2, a, z, per
