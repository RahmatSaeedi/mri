"""Real solid harmonics of a field component along B0, for a map on a sphere.

Axes of the bench magnet: x along the bore (polar axis here), y up, z along B0.
"""
import math

import numpy as np
from scipy.special import sph_harm_y


def sphere_points(radius, n):
    """n points spread evenly over a sphere (a spiral with the golden ratio)."""
    k = np.arange(n) + 0.5
    t, f = np.arccos(1 - 2 * k / n), math.pi * (1 + 5**0.5) * k
    return radius * np.stack([np.cos(t), np.sin(t) * np.sin(f), np.sin(t) * np.cos(f)], axis=-1)


# [start: basis]
def basis(points, top, radius=0.1):
    """Columns r^n Y_nm up to order top, and the order of each column."""
    r = np.linalg.norm(points, axis=1)
    theta = np.arccos(points[:, 0] / np.maximum(r, 1e-12))
    phi = np.arctan2(points[:, 1], points[:, 2])
    columns, order = [], []
    for n in range(top + 1):
        for m in range(n + 1):
            y = (r / radius)**n * sph_harm_y(n, m, theta, phi)
            for part in ((y.real, y.imag) if m else (y.real,)):
                columns.append(part)
                order.append(n)
    return np.stack(columns, axis=1), np.array(order)
# [end: basis]


def fit(points, field, top, radius=0.1):
    """Least-squares coefficients of the field up to order top."""
    return np.linalg.lstsq(basis(points, top, radius)[0], field, rcond=None)[0]


NAMES = ("x", "y", "z", "x2-(y2+z2)/2", "z2-y2", "xy", "xz", "yz")


def low_orders(points, radius=0.1):
    """The eight fields of order 1 and 2 as polynomials; each is 1 at its own largest place on an axis or diagonal."""
    x, y, z = points.T / radius
    return np.stack([x, y, z, x * x - (y * y + z * z) / 2, z * z - y * y, 2 * x * y, 2 * x * z, 2 * y * z], axis=1)


def named(points, field, top=10):
    """Coefficients (in units of the field) of the eight low fields, from a full fit up to order top."""
    a, order = basis(points, top)
    c = np.linalg.lstsq(a, field, rcond=None)[0]
    low = a[:, (order == 1) | (order == 2)] @ c[(order == 1) | (order == 2)]
    return dict(zip(NAMES, np.linalg.lstsq(low_orders(points), low, rcond=None)[0]))


def pp(v):
    return float(np.ptp(v))
