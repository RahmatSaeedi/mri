"""Second route: the axisymmetric field by finite elements, without the Biot-Savart law.

The unknown is psi = r A_phi (flux through the circle of radius r, divided by 2 pi). Ampere's law
becomes  -div( grad psi / (mu0 r) ) = J  in the (r, z) plane, solved with bilinear elements
on a graded mesh whose lines run along the edges of the coils. psi = 0 on the axis and on a
far boundary; the plane z = 0 is a mirror plane. Energy = pi * integral of J psi dr dz.
"""
from __future__ import annotations

import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu

from ch22.field import MU0

FAR = 25.0                                    # m, where psi is set to zero


def mesh_lines(marks, fine, inner, growth=1.12):
    """Lines through every mark, spacing <= fine up to `inner`, then growing to FAR."""
    marks = sorted({0.0, inner, *marks})
    lines = [0.0]
    for lo, hi in zip(marks[:-1], marks[1:]):
        if hi - lo > 1e-9:
            lines += list(np.linspace(lo, hi, max(1, int(np.ceil((hi - lo) / fine))) + 1)[1:])
    step = fine
    while lines[-1] < FAR:
        step *= growth
        lines.append(min(FAR, lines[-1] + step))
    return np.array(lines)


def solve(coils, fine=0.01):
    """Return (stored energy in J, mean field of the central disc of radius 0.2 m in T, largest |B| over element centres
    in each coil, number of unknowns)."""
    r = mesh_lines([v for c in coils for v in c[:2]], fine, 1.1)
    z = mesh_lines([v for c in coils for v in c[2:4]], fine, 1.0)
    nr, nz = len(r) - 1, len(z) - 1
    hr, hz = np.diff(r), np.diff(z)
    rc, zc = (r[:-1] + r[1:]) / 2, (z[:-1] + z[1:]) / 2
    J = np.zeros((nr, nz))
    for a1, a2, z1, z2, j in coils:
        J[np.ix_((rc > a1) & (rc < a2), (zc > z1) & (zc < z2))] = j
    i, k = np.meshgrid(np.arange(nr), np.arange(nz), indexing="ij")
    node = lambda p, q: p * (nz + 1) + q                                  # noqa: E731
    corners = [node(i, k), node(i + 1, k), node(i, k + 1), node(i + 1, k + 1)]
    g = np.array([-1.0, 1.0]) / np.sqrt(3)
    rows, cols, vals = [], [], []
    A = np.zeros((4, 4, nr, nz))
    for u in g:
        for v in g:
            radius = (rc + u * hr / 2)[:, None]
            dr = [s * (1 + t * v) / 2 / hr[:, None] * np.ones((1, nz)) for s, t in ((-1, -1), (1, -1), (-1, 1), (1, 1))]
            dz = [t * (1 + s * u) / 2 / hz[None, :] * np.ones((nr, 1)) for s, t in ((-1, -1), (1, -1), (-1, 1), (1, 1))]
            weight = hr[:, None] * hz[None, :] / 4 / (MU0 * radius)
            for p in range(4):
                for q in range(4):
                    A[p, q] += weight * (dr[p] * dr[q] + dz[p] * dz[q])
    load = np.zeros((nr + 1) * (nz + 1))
    for p in range(4):
        np.add.at(load, corners[p].ravel(), (J * np.outer(hr, hz) / 4).ravel())
        for q in range(4):
            rows.append(corners[p].ravel()); cols.append(corners[q].ravel()); vals.append(A[p, q].ravel())
    n = load.size
    K = coo_matrix((np.concatenate(vals), (np.concatenate(rows), np.concatenate(cols))), shape=(n, n)).tocsc()
    pr, pz = np.divmod(np.arange(n), nz + 1)
    free = np.flatnonzero((pr > 0) & (pr < nr) & (pz < nz))
    psi = np.zeros(n)
    psi[free] = splu(K[free][:, free]).solve(load[free])
    energy = 2 * np.pi * float(load @ psi)                 # both halves
    P = psi.reshape(nr + 1, nz + 1)
    bz = (P[1:, :-1] + P[1:, 1:] - P[:-1, :-1] - P[:-1, 1:]) / 2 / hr[:, None] / rc[:, None]
    br = -(P[:-1, 1:] + P[1:, 1:] - P[:-1, :-1] - P[1:, :-1]) / 2 / hz[None, :] / rc[:, None]
    peaks = []
    for a1, a2, z1, z2, _ in coils:
        box = np.ix_((rc > a1) & (rc < a2), (zc > z1) & (zc < z2))
        peaks.append(float(np.hypot(bz[box], br[box]).max()))
    disc = np.argmin(np.abs(r - 0.2))                      # mean field of a central disc
    centre = 2 * P[disc, 0] / r[disc] ** 2
    return energy, float(centre), peaks, len(free)
