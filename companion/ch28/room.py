"""The 3 T magnet of chapter 22 and a steel plate at the end of its room, by finite elements."""
from __future__ import annotations

from dataclasses import dataclass

import numpy as np

from ch22 import field as F
from ch28.fem import Mesh, lines, refine_at, solve
from ch28.steel import MU0, h_of_b, mu_r

J = 500 / (3.0e-3 * 1.75e-3)                         # A/m^2, 500 A in one insulated cell
# inner radius, outer radius, lower and upper end (m), current density: upper half of chapter 22
COILS = [(0.500839, 0.542839, 0.017109, 0.149109, J), (0.5, 0.5525, 0.202757, 0.361757, J),
         (0.500456, 0.584456, 0.508866, 0.793866, J), (0.9185, 0.95, 0.41, 0.8, -J)]
R_SPHERE, B0 = 0.225, 3.0
WALL = (7.0, 2.9)                                    # m, width and height of the end wall
FLOOR = -1.0                                         # m, floor below the axis
PLATE = (3.50, 3.51, round(float(np.sqrt(WALL[0] * WALL[1] / np.pi)), 2))    # faces, radius of the disc of equal area
CORRIDOR = 3.60                                      # m, the corridor begins behind the wall
FAR = 15.0


@dataclass
class Result:
    mesh: Mesh
    psi: np.ndarray
    nu: np.ndarray
    load: np.ndarray
    iterations: int
    history: list


def mesh(step, plate=None, mirror=True, far=FAR, parts=3):
    inner_r = max(1.0, plate[2] + 0.1) if plate else 1.0
    r = lines([v for c in COILS for v in c[:2]] + ([plate[2]] if plate else []), step, inner_r, far)
    z = lines([v for c in COILS for v in c[2:4]], step, 0.9, far)
    if not mirror:
        z = np.concatenate([-z[:0:-1], z])
    if plate:
        z = refine_at(z, plate[0], plate[1], parts)
    return Mesh(r, z)


def current(m, coils):
    """Current density of every triangle; coils and their mirror images."""
    q = np.zeros(len(m.t))
    for a1, a2, z1, z2, j in coils:
        q[m.inside(a1, a2, z1, z2) | m.inside(a1, a2, -z2, -z1)] = j
    return q


# [start: magnet]
def magnet(m, plate=None, coils=COILS, scale=1.0, linear=None, stop=1e-4, limit=60, flat=False):
    """psi = r A for the coils, with a steel plate or without."""
    r = np.ones(len(m.t)) if flat else m.mid[:, 0]       # flat=True is the MISTAKE of lesson 3
    nu = np.full(len(m.t), 1 / MU0)
    load = m.load(current(m, coils))
    edge = (m.p[:, 0] == 0) | (m.p[:, 0] == m.x[-1]) | (m.p[:, 1] == m.y[-1])
    if m.y[0] < 0:
        edge |= m.p[:, 1] == m.y[0]                      # else z = 0 is a mirror
    fixed, history = np.flatnonzero(edge), []
    steel = m.inside(0, plate[2], *plate[:2]) if plate else np.zeros(len(m.t), bool)
    nu[steel] = 1 / (MU0 * (linear or 1000))             # first guess
    for k in range(1, limit + 1):
        psi = solve(m.matrix(nu / r), load, fixed)
        if not plate or linear:
            break
        b = size(m, psi)[steel]
        wanted = h_of_b(b, scale) / b                    # the curve
        change = np.abs(nu[steel] / wanted - 1).max()
        history.append((k, float(change), *balance(m, psi, steel, wanted, load)))
        if change < stop:
            break
        nu[steel] *= (wanted / nu[steel]) ** 0.6         # go 60 % of the way
    return Result(m, psi, nu, load, k, history)
# [end: magnet]


def field(m, psi):
    """(Br, Bz) in every triangle."""
    dr, dz = m.slope(psi)
    return -dz / m.mid[:, 0], dr / m.mid[:, 0]


def size(m, psi):
    return np.hypot(*field(m, psi))


def balance(m, psi, steel, wanted, load):
    """Work of the currents, 2 pi f.psi, against the integral of H.B with H from the curve;
    returns (their difference, integral of H.B in the steel), joules."""
    b2, vol = size(m, psi) ** 2, 2 * np.pi * m.mid[:, 0] * m.area
    nu = np.full(len(vol), 1 / MU0)
    nu[steel] = wanted
    return float(np.sum(nu * b2 * vol) - 2 * np.pi * load @ psi), float(np.sum((nu * b2 * vol)[steel]))


# ------------------------------------------------------------------ what we read from a result
ANGLES = np.linspace(0, np.pi, 181)


def on_sphere(m, psi, radius=R_SPHERE):
    """Bz on the surface of the imaging sphere, from the +z pole to the -z pole."""
    r, z = radius * np.sin(ANGLES), radius * np.cos(ANGLES)
    return m.read(field(m, psi)[1], r, np.abs(z) if m.y[0] == 0 else z)


def spread(b, mean=None):
    """Peak to peak in ppm."""
    return 1e6 * float(np.ptp(b)) / (mean or float(np.mean(b)))


def exact_sphere(radius=R_SPHERE, coils=COILS):
    return F.field(coils, radius * np.sin(ANGLES), radius * np.cos(ANGLES), 10)[0]


def orders(b, top=4):
    """Values at the +z pole of the terms of order 1..top (ppm of 3 T)."""
    from scipy.special import eval_legendre
    x = np.cos(ANGLES)
    return [1e6 / B0 * (2 * n + 1) / 2 * float(np.trapezoid(b * eval_legendre(n, x) * np.sin(ANGLES), ANGLES))
            for n in range(top + 1)]


def end_coil_force(m, psi):
    """Axial force on the upper end coil (N): integral of -J Br."""
    a1, a2, z1, z2, j = COILS[2]
    s = m.inside(a1, a2, z1, z2)
    return float(np.sum(-j * field(m, psi)[0][s] * 2 * np.pi * m.mid[s, 0] * m.area[s]))


def energy(res):
    """Half of 2 pi f.psi; twice that for a mirror model."""
    return np.pi * float(res.load @ res.psi) * (2 if res.mesh.y[0] == 0 else 1)


def corridor(m, psi, z=CORRIDOR):
    """Largest |B| in the plane z (T) and its distance from the axis (m)."""
    r = np.linspace(0, 5, 251)
    br, bz = field(m, psi)
    b = np.hypot(m.read(br, r, np.full_like(r, z)), m.read(bz, r, np.full_like(r, z)))
    k = int(np.argmax(b))
    return float(b[k]), float(r[k])
