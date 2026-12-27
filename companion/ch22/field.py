"""Field, energy and forces of coaxial coils with rectangular cross sections.

A coil is a row (a1, a2, z1, z2, J): inner and outer radius, lower and upper end (m), and
the current density averaged over the winding (A/m^2), positive or negative. All functions
add the mirror image of every coil in the plane z = 0.
"""
from __future__ import annotations

import numpy as np
from scipy.special import ellipe, ellipk, elliprf, elliprj, eval_gegenbauer

from bookdata import constant

MU0 = constant("vacuum_permeability")
TWO_PI = 2 * np.pi


# [start: loop]
def loop_field(a, z0, r, z):
    """(Bz, Br) per ampere of a thin circular loop of radius a in the plane z0."""
    r, d = np.maximum(r, 1e-9), z - z0
    q, s = (a + r) ** 2 + d**2, (a - r) ** 2 + d**2
    k2 = 4 * a * r / q
    K, E = ellipk(k2), ellipe(k2)
    c = MU0 / (TWO_PI * np.sqrt(q))
    return (c * (K + (a**2 - r**2 - d**2) / s * E),
            c * d / r * (-K + (a**2 + r**2 + d**2) / s * E))
# [end: loop]


def loop_zonal(a, z0, n):
    """Coefficient of z^n on the axis (T/m^n per ampere): Gegenbauer polynomial."""
    s = np.hypot(a, z0)
    return MU0 * a**2 / (2 * s ** (n + 3)) * eval_gegenbauer(n, 1.5, z0 / s)


def filaments(coils, n=6):
    """Gauss points of every coil and its mirror image: radius, height, ampere-turns."""
    x, w = np.polynomial.legendre.leggauss(n)
    out = []
    for a1, a2, z1, z2, j in coils:
        a, z = np.meshgrid((a1 + a2 + (a2 - a1) * x) / 2, (z1 + z2 + (z2 - z1) * x) / 2, indexing="ij")
        cur = np.outer(w, w).ravel() * (a2 - a1) * (z2 - z1) / 4 * j
        out += [np.stack([a.ravel(), s * z.ravel(), cur]) for s in (1, -1)]
    return np.hstack(out)


def field(coils, r, z, n=6):
    """(Bz, Br) at points outside the windings."""
    f = filaments(coils, n)
    bz, br = loop_field(f[0], f[1], np.asarray(r, float)[:, None], np.asarray(z, float)[:, None])
    return bz @ f[2], br @ f[2]


def zonal(coils, n, gauss=10):
    f = filaments(coils, gauss)
    return float(np.sum(f[2] * loop_zonal(f[0], f[1], n)))


def _cel(k, p, c, s):
    """Generalized complete elliptic integral C(k, p, c, s) of Derby and Olbert."""
    return c * elliprf(0.0, k**2, 1.0) + (s - p * c) / 3 * elliprj(0.0, k**2, 1.0, p)


def sheet_field(a, z1, z2, r, z):
    """(Bz, Br) per (A/m) of a thin cylinder of current: exact, any point off the sheet."""
    g = (a - r) / (a + r)
    g = np.where(np.abs(g) < 1e-9, 1e-9, g)
    bz = br = 0.0
    for sign, d in ((1, z - z1), (-1, z - z2)):
        q = np.sqrt(d**2 + (r + a) ** 2)
        k = np.sqrt(d**2 + (a - r) ** 2) / q
        bz = bz + sign * d / q * _cel(k, g**2, 1.0, g)
        br = br + sign * a / q * _cel(k, 1.0, 1.0, -1.0)
    return MU0 / np.pi * a / (a + r) * bz, MU0 / np.pi * br


def field_inside(coils, r, z, n=10):
    """(Bz, Br) anywhere, also in the windings: current sheets integrated over the radius.
    The radial integral is split at the point itself, where Bz of a sheet jumps."""
    r, z = np.asarray(r, float), np.asarray(z, float)
    x, w = np.polynomial.legendre.leggauss(n)
    bz, br = np.zeros_like(r), np.zeros_like(r)
    for a1, a2, z1, z2, j in coils:
        cut = np.clip(r, a1, a2)
        for lo, hi in ((np.full_like(r, a1), cut), (cut, np.full_like(r, a2))):
            half = (hi - lo)[:, None] / 2
            a = np.where(half > 1e-10, (lo + hi)[:, None] / 2 + half * x, a1 - 0.01)
            for lower, upper in ((z1, z2), (-z2, -z1)):
                u, v = sheet_field(a, lower, upper, r[:, None], z[:, None])
                bz += j * np.sum(np.where(half > 1e-10, half * w * u, 0), axis=1)
                br += j * np.sum(np.where(half > 1e-10, half * w * v, 0), axis=1)
    return bz, br


def peak_field(coils, points=21):
    """Largest field on the conductor of each coil: (|B|, Bz, Br, r, z). The largest value
    lies on the surface of the winding, so only the four sides are searched."""
    out = []
    for a1, a2, z1, z2, _ in coils:
        t, eps = np.linspace(0, 1, points), 1e-5
        a, z = a1 + eps + (a2 - a1 - 2 * eps) * t, z1 + eps + (z2 - z1 - 2 * eps) * t
        r = np.concatenate([np.full(points, a[0]), np.full(points, a[-1]), a, a])
        h = np.concatenate([z, z, np.full(points, z[0]), np.full(points, z[-1])])
        bz, br = field_inside(coils, r, h)
        i = int(np.argmax(np.hypot(bz, br)))
        out.append((float(np.hypot(bz[i], br[i])), float(bz[i]), float(br[i]), float(r[i]), float(h[i])))
    return out


def mutual(a, b, d):
    """Mutual inductance of two coaxial loops (Maxwell)."""
    k2 = 4 * a * b / ((a + b) ** 2 + d**2)
    k = np.sqrt(k2)
    return MU0 * np.sqrt(a * b) * ((2 / k - k) * ellipk(k2) - 2 / k * ellipe(k2))


def energy_from_inductance(coils, cell=0.012):
    """Route 1: the windings are cut into rings, W = (1/2) sum M_ij I_i I_j. A ring with
    itself: loop of the same mean distance 0.2235 (h + w) as its rectangular section."""
    a, z, cur, gmd = [], [], [], []
    for a1, a2, z1, z2, j in coils:
        nr, nz = max(2, round((a2 - a1) / cell)), max(2, round((z2 - z1) / cell))
        dr, dz = (a2 - a1) / nr, (z2 - z1) / nz
        u, v = np.meshgrid(a1 + (np.arange(nr) + 0.5) * dr, z1 + (np.arange(nz) + 0.5) * dz)
        for s in (1, -1):
            a.append(u.ravel()); z.append(s * v.ravel())
            cur.append(np.full(u.size, j * dr * dz)); gmd.append(np.full(u.size, 0.2235 * (dr + dz)))
    a, z, cur, gmd = map(np.concatenate, (a, z, cur, gmd))
    with np.errstate(all="ignore"):
        m = mutual(a[:, None], a[None], z[:, None] - z[None])
    np.fill_diagonal(m, MU0 * a * (np.log(8 * a / gmd) - 2))
    return float(cur @ m @ cur) / 2


def body_forces(coils, n=12):
    """For each coil (upper half): mean of J Bz r (hoop stress of a ring that carries its
    own load, Pa), axial force (N), and its share of the virial integral of r.(J x B) (J)."""
    x, w = np.polynomial.legendre.leggauss(n)
    out = []
    for a1, a2, z1, z2, j in coils:
        a, z = np.meshgrid((a1 + a2 + (a2 - a1) * x) / 2, (z1 + z2 + (z2 - z1) * x) / 2, indexing="ij")
        a, z = a.ravel(), z.ravel()
        da = np.outer(w, w).ravel() * (a2 - a1) * (z2 - z1) / 4
        bz, br = field_inside(coils, a, z)
        fr, fz = j * bz, -j * br                       # force density, N/m^3
        out.append((float(np.sum(da * fr * a) / np.sum(da)), float(np.sum(TWO_PI * a * da * fz)),
                    2 * float(np.sum(TWO_PI * a * da * (a * fr + z * fz)))))
    return out
