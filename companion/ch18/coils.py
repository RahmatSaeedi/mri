"""Chapter 18: sensitivities of the arrays of chapter 34 inside a head, unfolding and geometry factor.

The head is an ellipsoid (half axes 7.5 cm left-right, 9 cm front-back, 9 cm head-foot) inside the ball of salt water
of chapter 34; field and noise are those of the ball. x: left-right, y: front-back, z: head-foot, along B0. SI units.
"""
from __future__ import annotations

import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ch34 import array as ar  # noqa: E402
from ch34 import sphere as sp  # noqa: E402

FOV = (0.150, 0.224)                 # left-right and front-back, m (MPRAGE of chapter 16)
HALF = (0.075, 0.090, 0.090)
_BALL = {}


def ball():
    if "b" not in _BALL:
        _BALL["b"] = sp.Ball(ar.F_CLIN)
    return _BALL["b"]


def receive(b, alpha, axes, points, chunk=1500):
    """Same as sphere.receive, for many points at once."""
    out = []
    for i in range(0, len(points), chunk):
        p3 = np.asarray(points[i:i + chunk], float)
        r = np.maximum(np.linalg.norm(p3, axis=1), 1e-6)
        u = p3 / r[:, None]
        ct = np.clip(u @ axes.T, -1, 1)
        p, d = sp.legendre(b.lmax, ct)
        z = b.k1 * r
        both = [sp.jl(l, z) for l in b.l]
        j, dj = np.array([q[0] for q in both]), np.array([q[1] for q in both])
        c = (b.source(alpha) * b.T)[:, None]
        br = np.einsum("lp,lpc->pc", c * (b.l * (b.l + 1))[:, None] * j, p[1:], optimize=True) / r[:, None]
        bt = -np.einsum("lp,lpc->pc", c * (j + z * dj), d[1:], optimize=True) / r[:, None]
        uu, xx = u[:, 0] + 1j * u[:, 1], axes[:, 0] + 1j * axes[:, 1]
        out.append((br * uu[:, None] - bt * (xx[None] - ct * uu[:, None])) / 2)
    return np.concatenate(out)


def array(n, keep=None):
    """Axes, half-angle and Cholesky factor of the noise covariance of n loops round the whole ball."""
    b, axes, al = ball(), ar.directions(n), sp.loop_angle(n)
    if keep is not None:
        axes = axes[keep(axes)]
    rb = b.resistance(al, np.clip(axes @ axes.T, -1, 1))
    rc = sp.own_resistance(al, b.shell, ar.F_CLIN, ar.WIRE, ar.REAL)
    cov = rb + np.eye(len(axes)) * (rc + (ar.lin(ar.NF) - 1) * (rb[0, 0] + rc))
    return axes, al, np.linalg.cholesky(cov)


def white(n, points, keep=None, move=(0, 0, 0)):
    """Whitened sensitivities, one row per point: the length of a row is the SNR of the full scan."""
    axes, al, low = array(n, keep)
    return np.linalg.solve(low, receive(ball(), al, axes, np.asarray(points) - np.array(move)).T).T


def grid(nx=36, ny=36, zs=(0.0,), fov=FOV, half=HALF):
    x = (np.arange(nx) - nx / 2 + .5) * fov[0] / nx
    y = (np.arange(ny) - ny / 2 + .5) * fov[1] / ny
    p = np.stack(np.meshgrid(x, y, np.asarray(zs, float), indexing="ij"), -1)
    return p, sum((p[..., i] / half[i]) ** 2 for i in range(3)) < 1


def maps(n, p, mask, **kw):
    first = white(n, p[mask][:1], **kw)
    c = np.zeros(mask.shape + (first.shape[1],), complex)
    c[mask] = white(n, p[mask], **kw)
    return c


def lattice(rx, ry, shift=0, along="x"):
    """Displacements, as parts of the field of view, of the points that fold together.
    shift: the line of the second direction moves by `shift` steps from one kept line to the next."""
    if along == "x":
        return [((a - b * shift / ry) / rx, b / ry) for a in range(rx) for b in range(ry)]
    return [(a / rx, (b - a * shift / rx) / ry) for a in range(rx) for b in range(ry)]


# [start: gmap]
def geometry(c, mask, moves):
    """g at every point; c: whitened sensitivities (x, y, z, channel); moves: list of (dx, dy) in parts of the field of view."""
    nx, ny = mask.shape[:2]
    cols, there = [], []
    for dx, dy in moves:
        sx, sy = round(dx * nx), round(dy * ny)
        assert abs(sx - dx * nx) + abs(sy - dy * ny) < 1e-6, "grid does not fit the folding"
        cols.append(np.roll(c, (-sx, -sy), (0, 1))[mask])
        there.append(np.roll(mask, (-sx, -sy), (0, 1))[mask])
    C, t = np.stack(cols, -1), np.stack(there, -1)          # point, channel, folded pixel
    A = np.einsum("pcr,pcs->prs", C.conj(), C)
    n = len(moves)
    size = A[:, 0, 0].real[:, None]
    A[:, range(n), range(n)] += np.where(t, 0, size)        # an empty place takes no part
    out = np.full(mask.shape, np.nan)
    out[mask] = np.sqrt((np.linalg.inv(A)[:, 0, 0] * A[:, 0, 0]).real)
    return out
# [end: gmap]


def slices(c, mask, layers, shift, ry=1):
    """g for slices excited together; c, mask have the slices as third axis; layers: lists of slice numbers.
    slice number j of a set is moved by j * shift of the front-back field of view."""
    ny = mask.shape[1]
    out = np.full(mask.shape, np.nan)
    for group in layers:
        for a, ka in enumerate(group):
            m0 = mask[:, :, ka]
            cols, there = [c[:, :, ka][m0]], [np.ones(m0.sum(), bool)]
            for b, kb in enumerate(group):
                for q in range(ry):
                    if a == b and q == 0:
                        continue
                    s = ((a - b) * shift + q / ry) * ny
                    assert abs(s - round(s)) < 1e-6
                    s = round(s)
                    cols.append(np.roll(c[:, :, kb], -s, 1)[m0])
                    there.append(np.roll(mask[:, :, kb], -s, 1)[m0])
            C, t = np.stack(cols, -1), np.stack(there, -1)
            A = np.einsum("pcr,pcs->prs", C.conj(), C)
            n = A.shape[1]
            A[:, range(n), range(n)] += np.where(t, 0, A[:, 0, 0].real[:, None])
            f = np.full(m0.shape, np.nan)
            f[m0] = np.sqrt((np.linalg.inv(A)[:, 0, 0] * A[:, 0, 0]).real)
            out[:, :, ka] = f
    return out
