"""Fields, forces and torques of uniformly magnetized cubes.

Axes of the whole chapter: x along the bore, y up, z along B0. All lengths in metres, fields in tesla.
A cube is (centre, angle beta of its magnetization in the zy plane measured from z, remanence); its faces turn with beta.
"""
import math

import numpy as np

MU0 = 4e-7 * math.pi


# [start: dipole]
def dipole_field(points, centres, moments):
    """B at points (P, 3) of point dipoles: moments (N, 3) in A m2 at centres (N, 3)."""
    total = np.zeros_like(points)
    for s in range(0, len(centres), 256):
        m = moments[s:s + 256]
        r = points[:, None] - centres[None, s:s + 256]
        d2 = np.einsum("pnk,pnk->pn", r, r)
        along = np.einsum("pnk,nk->pn", r, m) / d2
        total += 1e-7 * (3 * np.einsum("pn,pnk->pk", along / d2**1.5, r) - d2**-1.5 @ m)
    return total
# [end: dipole]


def directions(beta):
    """Unit vectors (0, sin beta, cos beta)."""
    beta = np.asarray(beta, float)
    return np.stack([np.zeros_like(beta), np.sin(beta), np.cos(beta)], axis=-1)


def cube_kernel(r, side):
    """B/Br of cubes magnetized along their own w axis, at r = (..., 3) = (u, v, w) from the centre.

    Outside the magnet B; inside it returns mu0 H (the field of the two charged faces)."""
    a = side / 2
    u, v, w = r[..., 0], r[..., 1], r[..., 2]
    bu = bv = bw = 0.0
    for i in (1, -1):
        for j in (1, -1):
            for k in (1, -1):
                p, q, s = u + i * a, v + j * a, w + k * a
                dist = np.sqrt(p * p + q * q + s * s)
                sign = -i * j * k                    # the face w = +a carries the positive charge
                with np.errstate(divide="ignore", invalid="ignore"):
                    bw = bw + sign * np.nan_to_num(np.arctan(p * q / (s * dist)))
                bu = bu - sign * np.log(np.maximum(dist + q, 1e-300))
                bv = bv - sign * np.log(np.maximum(dist + p, 1e-300))
    return np.stack([bu, bv, bw], axis=-1) / (4 * math.pi)


def cube_field(points, centres, beta, side, br, chunk=400, near=8.0):
    """B (outside) or mu0 H (inside) at points (P, 3) of N cubes; a cube more than `near` sides away is a dipole."""
    points = np.atleast_2d(points)
    br = np.broadcast_to(br, len(centres))
    total = np.zeros_like(points)
    for s in range(0, len(centres), chunk):
        c, b, m = centres[s:s + chunk], np.asarray(beta[s:s + chunk]), br[s:s + chunk]
        r = points[:, None, :] - c[None]
        cb, sb = np.cos(b), np.sin(b)
        w = r[..., 2] * cb + r[..., 1] * sb           # along the magnetization
        v = r[..., 1] * cb - r[..., 2] * sb
        d2 = (r**2).sum(-1)
        close = d2 < (near * side)**2
        far = np.where(close, np.inf, d2)
        k = side**3 / (4 * math.pi) / far**1.5
        fu, fv, fw = 3 * r[..., 0] * w / far * k, 3 * v * w / far * k, (3 * w * w / far - 1) * k
        if close.any():
            f = cube_kernel(np.stack([r[..., 0][close], v[close], w[close]], axis=-1), side)
            fu[close], fv[close], fw[close] = f[:, 0], f[:, 1], f[:, 2]
        fu, fv, fw = fu * m, fv * m, fw * m
        total[:, 0] += fu.sum(axis=1)
        total[:, 1] += (fv * cb + fw * sb).sum(axis=1)
        total[:, 2] += (fw * cb - fv * sb).sum(axis=1)
    return total


def cube_on_axis(distance, side, br):
    """B on the axis of a cube at a distance from its centre, along the magnetization (outside)."""
    a = side / 2
    f = lambda g: math.atan(a * a / (g * math.sqrt(2 * a * a + g * g)))  # noqa: E731
    return br / math.pi * (f(distance - a) - f(distance + a))


def face_charges(centre, beta, side, br, n=12):
    """Gauss points on the two pole faces with their pole strength (A m)."""
    x, wt = np.polynomial.legendre.leggauss(n)
    x, wt = x * side / 2, wt * side / 2
    u, v = [g.ravel() for g in np.meshgrid(x, x)]
    ww = np.outer(wt, wt).ravel() * br / MU0
    n_dir, t_dir = directions(beta), np.array([0.0, math.cos(beta), -math.sin(beta)])
    points, charge = [], []
    for s in (1, -1):
        points.append(centre + u[:, None] * np.array([1.0, 0, 0]) + v[:, None] * t_dir + s * side / 2 * n_dir)
        charge.append(s * ww)
    return np.concatenate(points), np.concatenate(charge)


def force_torque(centre, beta, side, br, others, n=12):
    """Force (N) and torque (N m) about its centre on one cube in the field of others = (centres, betas, br)."""
    p, q = face_charges(np.asarray(centre, float), beta, side, br, n)
    b = cube_field(p, np.atleast_2d(others[0]), np.atleast_1d(others[1]), side, others[2])
    f = q[:, None] * b
    return f.sum(axis=0), np.cross(p - centre, f).sum(axis=0)
