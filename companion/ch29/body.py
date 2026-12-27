"""Chapter 29, part 3: electric field that a changing gradient makes in an elliptic cylinder (a uniform body, 40 x 20 cm).

curl E = -dB/dt fixes E up to a gradient. A_x = -dG/dy, A_y = dG/dx, A_z = 0 with dG/dz = Phi has the curl B. The missing gradient is a sum of
I_l(k r) cos or sin(l phi); its size follows from the rule that no current leaves the skin.
"""
from __future__ import annotations

import math

import numpy as np
from scipy.special import iv, ivp, kvp

from ch29.sheet import DK, K, MU0

KS = K[K < 45]


def surface_field(coil, turn=0.0, axes=(0.20, 0.10), orders=11, nt=96, z=None):
    """|E| on the skin per slew rate (V/m per T/m/s) as an array (z, theta). turn = 90 degrees makes the y coil out of the x coil."""
    z = np.linspace(-0.8, 0.8, 161) if z is None else z
    t = (np.arange(nt) + 0.5) * 2 * math.pi / nt
    x, y = axes[0] * np.cos(t), axes[1] * np.sin(t)
    nx, ny = np.cos(t) / axes[0], np.sin(t) / axes[1]
    nx, ny = nx / np.hypot(nx, ny), ny / np.hypot(nx, ny)
    r, f = np.hypot(x, y), np.arctan2(y, x)
    m, n = coil.m, coil.layers[0].n
    total = np.zeros((len(z), nt, 3))
    for k in KS:
        j = int(round((k - K[0]) / DK))
        q = 0.0                                                  # Phi = q I_m(k r) cos(m(phi - turn)) times sin(kz) (x coil) or cos(kz) (z coil)
        for i, la in enumerate(coil.layers):
            q -= MU0 * la.a * k * kvp(m, k * la.a) * (coil.c[i * n:(i + 1) * n] @ la.P[:, j]) * DK / math.pi
        g, gr = q * iv(m, k * r), q * k * ivp(m, k * r)
        c, s = np.cos(m * (f - turn)), np.sin(m * (f - turn))
        dx = gr * c * np.cos(f) + m * g / r * s * np.sin(f)      # dPhi/dx, dPhi/dy without the factor in z
        dy = gr * c * np.sin(f) - m * g / r * s * np.cos(f)
        # G = integral of Phi over z: sin -> -cos/k, cos -> sin/k
        sign = -1 if m else 1
        ax, ay = -sign * dy / k, sign * dx / k
        cols, grads = [], []
        for order in range(orders + 1):
            i0, i1 = iv(order, k * r), k * ivp(order, k * r)
            scale = iv(order, k * axes[0])
            for fun, dfun in ((np.cos, lambda u: -np.sin(u)), (np.sin, np.cos)):
                if order == 0 and fun is np.sin:
                    continue
                pr, pt, val = i1 * fun(order * f), order * i0 / r * dfun(order * f), i0 * fun(order * f)
                gx, gy = pr * np.cos(f) - pt * np.sin(f), pr * np.sin(f) + pt * np.cos(f)
                cols.append((gx * nx + gy * ny) / scale)
                grads.append((gx / scale, gy / scale, val / scale))
        w = np.linalg.lstsq(np.array(cols).T, ax * nx + ay * ny, rcond=1e-10)[0]
        ex = ax - sum(u * v[0] for u, v in zip(w, grads))
        ey = ay - sum(u * v[1] for u, v in zip(w, grads))
        pot = sum(u * v[2] for u, v in zip(w, grads))
        even, odd = (np.cos(k * z), -k * np.sin(k * z)) if m else (np.sin(k * z), k * np.cos(k * z))
        total[:, :, 0] += np.outer(even, ex)
        total[:, :, 1] += np.outer(even, ey)
        total[:, :, 2] -= np.outer(odd, pot)
    return z, t, np.linalg.norm(total, axis=2), total
