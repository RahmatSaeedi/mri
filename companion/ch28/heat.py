"""Heat in the body of the bench magnet: half of the cross section, for one metre of length and in time.

The gradient coil gives its heat to the air of the bore; warm air collects at the top, so (assumed) all of it
enters through the upper part of the inner surface. The outer surface loses heat to the room."""
from __future__ import annotations

import numpy as np
from scipy.interpolate import RegularGridInterpolator
from scipy.sparse import coo_matrix
from scipy.sparse.linalg import splu

from bookdata import read
from ch26 import magnet as bench
from ch28.fem import Mesh

LENGTH = read("ch26", "bench_magnet_length")
R1, R2 = 0.150, 0.230                            # m: bore and outer face of holder and cubes
POWER = read("ch29", "bench_mean_power_limit")   # W
LOSS = 12.0                                      # W/K, whole magnet to the air (chapter 26)
CAPACITY = 35e3                                  # J/K, whole magnet (chapter 26)
FACE = 8.0                                       # W/(m2 K), the coefficient behind those 12 W/K (chapter 26)
K_BODY = 0.5                                     # W/(m K), plastic holder with cubes in it, assumed
K_ALU = 160.0                                    # W/(m K), aluminium alloy, assumed
ENTRY = 60.0                                     # degrees on each side of the top, assumed
PPM_PER_KELVIN = read("ch26", "bench_magnet_extra_ppm_per_kelvin_vertical")


def edge_terms(m, pairs, h):
    """Boundary with heat loss h (T - T_room): matrix and load per edge."""
    a, b = m.p[pairs[:, 0]], m.p[pairs[:, 1]]
    s = np.hypot(*(b - a).T)
    n = len(m.p)
    i, j = pairs.T
    K = coo_matrix((np.r_[h * s / 3, h * s / 3, h * s / 6, h * s / 6], (np.r_[i, j, i, j], np.r_[i, j, j, i])), (n, n)).tocsc()
    return K, s


class Body:
    """Half ring, angle from -90 (bottom) to +90 degrees (top). sleeve: thickness of an aluminium
    sleeve (m), inside the bore face or around the cubes; power: heat of the WHOLE magnet (W)."""

    def __init__(self, sleeve=0.0, inside=False, k_body=K_BODY, power=POWER, entry=ENTRY, nr=24, na=72, whole_power_in_half=False, h=None):
        edge = (R1, R1 + sleeve) if inside else (R2, R2 + sleeve)
        extra = np.linspace(*edge, 5) if sleeve else [R1]
        r = np.unique(np.round(np.r_[np.linspace(R1 + sleeve * inside, R2, nr + 1), extra], 9))
        m = Mesh(r, np.radians(np.linspace(-90, 90, na + 1)), lambda a, b: (a * np.cos(b), a * np.sin(b)))
        # (r, angle) -> (x, y) keeps the sense of rotation, so all areas are positive
        k = np.where((m.mid[:, 0] > edge[0]) & (m.mid[:, 0] < edge[1]), K_ALU, k_body)
        self.m, node = m, np.arange(len(m.p)).reshape(m.nx, m.ny)
        inner, outer = node[0], node[-1]
        self.h = h or LOSS / (2 * np.pi * r[-1] * LENGTH)             # all 12 W/K through the outer face
        K_out, _ = edge_terms(m, np.stack([outer[:-1], outer[1:]], 1), self.h)
        pairs = np.stack([inner[:-1], inner[1:]], 1)
        mid = (m.y[1:] + m.y[:-1]) / 2
        s = np.hypot(*(m.p[pairs[:, 1]] - m.p[pairs[:, 0]]).T) * (mid > np.radians(90 - entry))
        half = power / LENGTH / (1 if whole_power_in_half else 2)          # W per metre of the half ring
        self.f = np.bincount(pairs.ravel(), np.repeat(half * s / s.sum() / 2, 2), len(m.p))
        self.K, self.K_out = m.matrix(k) + K_out, K_out
        area = m.area.sum()
        self.C = m.content(np.full(len(m.t), CAPACITY / 2 / LENGTH / area))
        self.inner, self.outer = inner, outer

    def steady(self):
        return splu(self.K).solve(self.f)

    def lost(self, u):
        """Heat given to the air by the whole magnet (W)."""
        return 2 * LENGTH * float((self.K_out @ u).sum())

    def top_minus_bottom(self, u):
        """Mean of the cubes in the top quarter less that in the bottom quarter."""
        m, v = self.m, u[self.m.t].mean(1)
        top, bottom = (m.inside(R1, R2, *np.radians(a)) for a in ((45, 90), (-90, -45)))
        return float(np.average(v[top], weights=m.area[top]) - np.average(v[bottom], weights=m.area[bottom]))

    def mean(self, u):
        return float(np.average(u[self.m.t].mean(1), weights=self.m.area))

    # [start: time]
    def run(self, seconds, step, on=np.inf):
        """Implicit steps: what is stored grows by what enters less what leaves."""
        lu, u = splu((self.C / step + self.K).tocsc()), np.zeros(len(self.f))
        out, entered, left = [(0.0, 0.0, 0.0)], 0.0, 0.0
        for n in range(1, round(seconds / step) + 1):
            f = self.f if n * step <= on + 1e-9 else 0 * self.f
            u = lu.solve(self.C @ u / step + f)
            entered += 2 * LENGTH * step * f.sum()
            left += step * self.lost(u)
            out.append((n * step, self.mean(u), self.top_minus_bottom(u)))
        stored = 2 * LENGTH * float((self.C @ u).sum())
        return np.array(out), entered, left, stored
    # [end: time]


def cube_ppm(body, u):
    """Field change on the 20 cm sphere when every cube of chapter 26 has the temperature of its own place:
    (peak to peak ppm, the same without the linear part, largest slope in T/m)."""
    c, angle, _ = bench.rings_to_cubes(bench.X, bench.R, bench.N)
    points = bench.sphere_points(0.1)

    class Sphere:
        sphere = points
    b = bench.Magnet.unit(Sphere, c, angle)                       # rows points, columns cubes
    r, a = np.hypot(c[:, 1], c[:, 2]), np.arcsin(c[:, 1] / np.hypot(c[:, 1], c[:, 2]))
    warm = RegularGridInterpolator((body.m.x, body.m.y), u.reshape(body.m.nx, body.m.ny))(np.stack([r, a], 1))
    f, mean = b @ (bench.ALPHA * warm), b.sum(1).mean()
    A = np.c_[np.ones(len(points)), points]
    k = np.linalg.lstsq(A, f, rcond=None)[0]
    return 1e6 * float(np.ptp(f)) / mean, 1e6 * float(np.ptp(f - A @ k)) / mean, float(np.abs(k[1:]).max())


def ring_model(sleeve, k_body=K_BODY, power=POWER, entry=ENTRY, n=4000):
    """Second route: one temperature through the thickness, heat flows only around the ring.
    Top-bottom difference by a cosine series; good only if the thickness hardly matters."""
    a = (R1 + R2 + sleeve) / 2
    kd = k_body * (R2 - R1) + K_ALU * sleeve                     # W/K for one metre of length
    g = LOSS / (2 * np.pi * LENGTH)                              # W/K per metre of length and radian
    phi = (np.arange(n) + 0.5) * np.pi / n                       # angle from the top
    e, total = np.radians(entry), np.zeros(n)
    for k in range(0, 60):
        q = power / LENGTH / (2 * np.pi) if k == 0 else power / LENGTH / np.pi * np.sin(k * e) / (k * e)
        total += q * np.cos(k * phi) / (g + kd / a * k * k)
    return float(total[phi < np.pi / 4].mean() - total[phi > 3 * np.pi / 4].mean())
