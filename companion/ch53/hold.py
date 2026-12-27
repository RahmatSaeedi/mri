"""The board on rubber strips inside the liner: every direction, not only up and down.

Cross-section: one rigid slice of board and person, one metre long, with three motions: sideways x,
up z, and roll r about the axis of the tunnel. Lengthwise: the board as a rod, locked at one end.
"""
from __future__ import annotations

import math

import numpy as np
from scipy.linalg import eigh

R = 0.35 - 0.0125               # m, middle of a strip 25 mm thick inside the liner of radius 0.35
TOP, MIDDLE = -0.155, -0.180    # m, height of the upper face and of the middle of the board against the axis
HEAD_HEIGHT = TOP + 0.10        # middle of the head
TRUNK = 0.407 / 0.70 + 2 * 0.037 / 0.50     # 1/m: mass per metre at the trunk over the mass of the person
SHEAR = 35e6 / 18               # Pa: shear modulus that gives two strips 50 x 25 mm at 45 degrees 35 MN/m2 upward
STRIPS = ((45.0, 0.05, 0.025), (-45.0, 0.05, 0.025))


# [start: strip]
def rubber(shear, width, thick):
    """Stiffness per metre of a long strip bonded on both faces: pressed and sheared (N/m2)."""
    s = width / 2 / thick                       # loaded face over free face
    return 4 * shear * (1 + s * s) * width / thick, shear * width / thick
# [end: strip]


def slice_of(kg, own):
    """(mass per metre, height, inertia per metre about its own centre) of board and trunk."""
    m = TRUNK * kg
    k = math.sqrt(m / 1000 / (math.pi / 4 * 0.36 * 0.20))    # ellipse 36 x 20 cm that keeps its shape
    w, d = 0.36 * k, 0.20 * k
    return [(own, MIDDLE, own * 0.45**2 / 12), (m, TOP + d / 2, m * (w * w + d * d) / 16)]


def matrices(kg, own, shear=SHEAR, strips=STRIPS, side=0.0, factor=1.0):
    """side: width (m) of two extra strips, 25 mm thick, that press on the edges of the board; factor: rubber stiffer."""
    k, m = np.zeros((3, 3)), np.zeros((3, 3))

    def add(p, n, normal, tangent, width):
        t = np.array([-n[1], n[0]])
        for stiff, d in ((normal, n), (tangent, t)):
            b = np.array([d[0], d[1], p[0] * d[1] - p[1] * d[0]])
            k[:] += stiff * np.outer(b, b)
        k[2, 2] += normal * width**2 / 12
    for angle, width, thick in strips:
        a = math.radians(angle)
        n = np.array([-math.sin(a), math.cos(a)])
        add(-R * n, n, *(factor * v for v in rubber(shear, width, thick)), width)
    if side:
        for s in (1, -1):
            add(np.array([s * 0.225, MIDDLE]), np.array([-s, 0.0]), *(factor * v for v in rubber(shear, side, 0.025)), side)
    for mass, h, inertia in slice_of(kg, own):
        j = np.array([[1, 0, -h], [0, 1, 0]])
        m += mass * j.T @ j
        m[2, 2] += inertia
    return k, m


def modes(kg, own, **how):
    k, m = matrices(kg, own, **how)
    w2, v = eigh(k, m)
    return np.sqrt(w2) / 2 / math.pi, v, m


def head(kg, own, direction, **how):
    """(frequencies, weights): motion of the head in `direction` (0 sideways, 1 up) when the liner moves that way."""
    f, v, m = modes(kg, own, **how)
    base = np.eye(3)[direction]
    see = np.array([1, 0, -HEAD_HEIGHT]) if direction == 0 else base
    return f, (see @ v) * (base @ m @ v)


def swing_by_hand(kg, own, shear=SHEAR):
    """Pure turning about the axis of the tunnel: only the shear of the two strips resists."""
    inertia = sum(m * h * h + own_ for m, h, own_ in slice_of(kg, own))
    k = sum(rubber(shear, b, t)[1] for _, b, t in STRIPS)
    return math.sqrt(k * R * R / inertia) / 2 / math.pi


def along(kg, own, length, stretch, lock, shear=SHEAR, n=60):
    """Lowest lengthwise frequency: rod (stretch = E A) on strips in shear, one end tied by a lock (N/m)."""
    h, m = length / n, own + kg / length
    k = sum(rubber(shear, b, t)[1] for _, b, t in STRIPS)
    a, c = np.zeros((n + 1,) * 2), np.zeros((n + 1,) * 2)
    for i in range(n):
        j = np.ix_((i, i + 1), (i, i + 1))
        spread = h / 6 * np.array([[2, 1], [1, 2]])
        a[j] += stretch / h * np.array([[1, -1], [-1, 1]]) + k * spread
        c[j] += m * spread
    a[0, 0] += lock
    return math.sqrt(eigh(a, c, eigvals_only=True)[0]) / 2 / math.pi
