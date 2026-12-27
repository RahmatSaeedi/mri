"""Second route: the steel plate as a network of magnetic charges. No mesh in the air, no far boundary,
any outline. The plate is thin, so its magnetization along the plate is one value through the thickness.

Every cell of the plate is a node, every pair of neighbouring cells a branch. The magnetization that flows
through a branch leaves a charge in both cells; the charges make a field that weakens the magnetization."""
from __future__ import annotations

import numpy as np
from scipy.sparse import coo_matrix

from ch22 import field as F
from ch28.room import B0, COILS, FLOOR, MU0, WALL
from ch28.steel import chi_of_h


def cells(x1, x2, y1, y2, d):
    nx, ny = round((x2 - x1) / d), round((y2 - y1) / d)
    hx, hy = (x2 - x1) / nx, (y2 - y1) / ny
    x, y = np.meshgrid(x1 + (np.arange(nx) + 0.5) * hx, y1 + (np.arange(ny) + 0.5) * hy, indexing="ij")
    return x, y, np.ones_like(x, bool), hx, hy


def wall_cells(d=0.1):
    return cells(-WALL[0] / 2, WALL[0] / 2, FLOOR, FLOOR + WALL[1], d)


def disc_cells(radius, d=0.1):
    """Square cells; as many as give the area of the disc."""
    x, y, _, hx, hy = cells(-radius - d, radius + d, -radius - d, radius + d, d)
    r = np.hypot(x, y)
    return x, y, r <= np.sort(r.ravel())[round(np.pi * radius**2 / (hx * hy)) - 1] + 1e-9, hx, hy


def self_potential(x, y, hx, hy):
    """Integral of 1/distance over a rectangle, seen from a point of its plane."""
    out = 0
    for sx in (1, -1):
        for sy in (1, -1):
            a, b = x + sx * hx / 2, y + sy * hy / 2
            r = np.hypot(a, b)
            out = out + sx * sy * (a * np.log(b + r) + b * np.log(a + r))
    return out


def magnetize(grid, z0, t, scale=1.0, stop=1e-5, coils=COILS):
    """Charges of a plate of thickness t in the plane z0."""
    X, Y, keep, hx, hy = grid
    number = -np.ones(X.shape, int)
    number[keep] = np.arange(keep.sum())
    x, y, n = X[keep], Y[keep], int(keep.sum())
    G = self_potential(x[:, None] - x, y[:, None] - y, hx, hy) / (4 * np.pi * hx * hy)
    along_x, along_y = keep[:-1] & keep[1:], keep[:, :-1] & keep[:, 1:]
    a = np.r_[number[:-1][along_x], number[:, :-1][along_y]]
    b = np.r_[number[1:][along_x], number[:, 1:][along_y]]
    nx = int(along_x.sum())
    xb, yb, is_x = (x[a] + x[b]) / 2, (y[a] + y[b]) / 2, np.arange(len(a)) < nx
    length, width = np.where(is_x, hx, hy), np.where(is_x, hy, hx)
    r = np.maximum(np.hypot(xb, yb), 1e-9)
    applied = F.field(coils, r, np.full_like(r, z0))[1] / MU0 * np.where(is_x, xb, yb) / r
    N = len(a)
    D = coo_matrix((np.r_[np.ones(N), -np.ones(N)], (np.r_[np.arange(N), np.arange(N)], np.r_[a, b])), (N, n)).tocsr()
    chi = np.full(N, 500.0)
    for _ in range(80):
        w = chi * t * width / length
        q = np.linalg.solve(np.eye(n) + (D.T @ D.multiply(w[:, None]).tocsr()) @ G, -(D.T @ (w * applied * length)))
        h = applied + D @ (G @ q) / length
        part = [np.zeros(n), np.zeros(n)]
        for c, s in zip(part, (is_x, ~is_x)):
            total, count = np.zeros(n), np.zeros(n)
            for e in (a, b):
                np.add.at(total, e[s], h[s])
                np.add.at(count, e[s], 1)
            c += total / np.maximum(count, 1)
        cell = np.hypot(*part)
        wanted = chi_of_h(np.maximum((cell[a] + cell[b]) / 2, np.abs(h)), scale)
        change = np.abs(wanted / chi - 1).max()
        chi *= (wanted / chi) ** 0.6
        if change < stop:
            break
    bz0 = F.field(coils, np.hypot(x, y), np.full_like(x, z0))[0]
    chi_n = chi_of_h(cell, scale)                                      # across the plate: M = B/mu0 (1 - 1/mu_r)
    return {"x": x, "y": y, "z": z0, "q": q, "m": bz0 / MU0 * chi_n / (1 + chi_n) * t * hx * hy, "b": MU0 * (chi_of_h(cell, scale) + 1) * cell}


def plate_field(s, points):
    """(Bx, By, Bz) of the magnetized plate at points (n x 3)."""
    d = points[:, None, :] - np.stack([s["x"], s["y"], np.full_like(s["x"], s["z"])], 1)
    r = np.sqrt((d**2).sum(2))
    out = (d * (s["q"] / r**3)[..., None]).sum(1)
    out += (3 * d * (d[..., 2] * s["m"] / r**5)[..., None]).sum(1)      # magnetization across the plate
    out[:, 2] -= (s["m"] / r**3).sum(1)
    return 1e-7 * out


def coil_field(points, coils=COILS):
    r = np.maximum(np.hypot(points[:, 0], points[:, 1]), 1e-9)
    bz, br = F.field(coils, r, points[:, 2])
    return np.stack([br * points[:, 0] / r, br * points[:, 1] / r, bz], 1)


def sphere_points(radius, n=1200):
    k = np.arange(n) + 0.5
    c, phi = 1 - 2 * k / n, np.pi * (1 + 5**0.5) * k
    s = np.sqrt(1 - c * c)
    return radius * np.stack([s * np.cos(phi), s * np.sin(phi), c], 1)


def ppm(b):
    return 1e6 * float(np.ptp(b)) / B0


def force(s):
    """Axial force of the magnet on the plate (N); negative = towards the magnet."""
    r, e = np.hypot(s["x"], s["y"]), 1e-3
    up, down = (F.field(COILS, r, np.full_like(r, s["z"] + v))[0] for v in (e, -e))
    return float(np.sum(s["q"] * (up + down) / 2 + s["m"] * (up - down) / (2 * e)))
