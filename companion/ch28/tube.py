"""Eddy currents in the wall of the magnet bore: finite elements with the thickness resolved, against the
ring model of chapter 8, which has one current through the thickness."""
from __future__ import annotations

import numpy as np
from scipy.sparse.linalg import splu

from ch08 import matter as C8
from ch28.fem import Mesh, lines
from ch28.room import MU0


def mesh(d, parts, step=0.02, far=4.0):
    r = lines([C8.COIL_R, C8.BORE, C8.BORE + d], step, 0.55, far)
    a, b = C8.BORE, C8.BORE + d
    beside = [a - s for s in (0.0015, 0.004, 0.009)] + [b + s for s in (0.0015, 0.004, 0.009)]
    r = np.array(sorted({*r[(r < a - 0.012) | (r > b + 0.012)], *np.linspace(a, b, parts + 1), *beside}))
    return Mesh(r, lines([C8.COIL_H, C8.LENGTH / 2], step, 1.1, far))


def response(d, sigma, parts=4, step=0.02, dt=2.5e-5, after=1e-3, history=False):
    """Gradient at the centre over its final value, `after` seconds after the ramp of chapter 8.
    Only z > 0 is meshed: the two loops carry opposite currents, so psi = 0 at z = 0."""
    m = mesh(d, parts, step)
    r = m.mid[:, 0]
    K = m.matrix(1 / (MU0 * r))
    metal = m.inside(C8.BORE, C8.BORE + d, 0, C8.LENGTH / 2)
    S = m.content(np.where(metal, sigma / r, 0.0))
    fixed = (m.p[:, 0] == 0) | (m.p[:, 0] == m.x[-1]) | (m.p[:, 1] == 0) | (m.p[:, 1] == m.y[-1])
    free = np.flatnonzero(~fixed)
    f = np.zeros(len(m.p))
    f[np.argmin(np.hypot(m.p[:, 0] - C8.COIL_R, m.p[:, 1] - C8.COIL_H))] = 1.0      # 1 A
    probe = np.flatnonzero((m.p[:, 0] == m.x[1]) & (m.p[:, 1] == m.y[1]))[0]         # psi = g r^2 z / 2
    K, S, f = K[free][:, free], S[free][:, free], f[free]
    at = np.flatnonzero(free == probe)[0]
    final = splu(K).solve(f)[at]
    lu, u, out = splu((S / dt + K).tocsc()), np.zeros(len(free)), []
    for n in range(1, round((C8.RAMP + after) / dt) + 1):
        u = lu.solve(S @ u / dt + f * min(1.0, n * dt / C8.RAMP))
        out.append((n * dt - C8.RAMP, u[at] / final))
    return np.array(out) if history else out[-1][1]
