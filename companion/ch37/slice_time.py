"""Chapter 37, part 1: finite differences in time on a slice, tested against the round body that has an exact answer."""
from __future__ import annotations

import math
import os
import sys

import numpy as np
from scipy.special import h1vp, hankel1, jv, jvp

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import constant  # noqa: E402

PI = math.pi
MU0, C0 = constant("vacuum_permeability"), constant("speed_of_light")
EPS0 = 1 / (MU0 * C0**2)
FREQ = constant("proton_gyromagnetic_ratio") / (2 * PI) * constant("clinical_field")
BODY, COIL, SHIELD, WIRES = 0.15, 0.36, 0.38, 16


def exact(tissue, freq=FREQ, body=BODY):
    """E(r) cos(phi) for a current sheet cos(phi) of 1 A per rung: Bessel functions, matched at body, coil and shield."""
    w = 2 * PI * freq
    k0, kb = w / C0, np.sqrt(w * w * MU0 * (EPS0 * tissue[1] + 1j * tissue[0] / w))   # time factor exp(-i w t)
    J, H, dJ, dH = (lambda r: jv(1, k0 * r)), (lambda r: hankel1(1, k0 * r)), (lambda r: k0 * jvp(1, k0 * r)), (lambda r: k0 * h1vp(1, k0 * r))
    K = WIRES / (2 * PI * COIL)                                    # A/m: 16 wires with cos(phi) spread over the circle
    a = np.array([[jv(1, kb * body), -J(body), -H(body), 0, 0],
                  [kb * jvp(1, kb * body), -dJ(body), -dH(body), 0, 0],
                  [0, J(COIL), H(COIL), -J(COIL), -H(COIL)],
                  [0, -dJ(COIL), -dH(COIL), dJ(COIL), dH(COIL)],
                  [0, 0, 0, J(SHIELD), H(SHIELD)]], complex)
    x = np.linalg.solve(a, np.array([0, 0, 0, -1j * w * MU0 * K, 0]))
    return lambda r: x[0] * jv(1, kb * r)


# [start: march]
def march(E, Hx, Hy, ca, cb, ch, source, steps, drive):
    """E at the grid points, H half a cell and half a step beside it."""
    for t in range(steps):
        # Faraday: differences of E change H
        Hx[:, :-1] -= ch * (E[:, 1:] - E[:, :-1])
        Hy[:-1, :] += ch * (E[1:, :] - E[:-1, :])
        # Ampere: differences of H change E
        curl = np.zeros_like(E)
        curl[1:, 1:] = Hy[1:, 1:] - Hy[:-1, 1:] - Hx[1:, 1:] + Hx[1:, :-1]
        # ca < 1 in tissue: the wave loses energy
        E[:] = ca * E + cb * (curl - source * drive(t))
    return E
# [end: march]


def simulate(h, tissue, periods=8, courant=0.99, freq=FREQ, body=BODY):
    """Peak field E on the grid points, complex, for 1 A cos(phi) in the wires."""
    n = int(round(SHIELD / h)) + 1
    g = np.arange(-n, n + 1) * h
    X, Y = np.meshgrid(g, g, indexing="ij")
    R = np.hypot(X, Y)
    sig, eps = np.where(R < body, tissue[0], 0.0), EPS0 * np.where(R < body, tissue[1], 1.0)
    N = int(math.ceil(C0 * math.sqrt(2) / (freq * courant * h)))
    N += (-N) % 4
    dt = 1 / freq / N
    d = eps / dt + sig / 2
    ca, cb = np.where(R < SHIELD, (eps / dt - sig / 2) / d, 0), np.where(R < SHIELD, 1 / (d * h), 0)
    src = np.zeros_like(R)
    for p in 2 * PI * np.arange(WIRES) / WIRES:
        u, v = COIL * math.cos(p) / h + n, COIL * math.sin(p) / h + n
        i, j = int(u), int(v)
        for a, b, wt in ((0, 0, (1-u+i)*(1-v+j)), (1, 0, (u-i)*(1-v+j)), (0, 1, (1-u+i)*(v-j)), (1, 1, (u-i)*(v-j))):
            src[i + a, j + b] += wt * math.cos(p) / h
    E, Hx, Hy = (np.zeros_like(R) for _ in range(3))
    def drive(t0):
        def f(t):
            u = (t0 + t + 0.5) / N
            return math.cos(2 * PI * u) * (0.5 - 0.5 * math.cos(PI * min(u / 2, 1)))
        return f
    march(E, Hx, Hy, ca, cb, dt / (MU0 * h), src, periods * N, drive(0))
    one = E.copy()
    march(E, Hx, Hy, ca, cb, dt / (MU0 * h), src, N // 4, drive(periods * N))
    return g, R, sig, one + 1j * E, N


def compare(h, tissue):
    """Ratios program / exact: watts per metre, field at the point 10 cm out."""
    g, R, sig, E, N = simulate(h, tissue)
    f = exact(tissue)
    watts = 0.5 * float((sig * np.abs(E)**2).sum()) * h * h
    r = (np.arange(4000) + 0.5) * BODY / 4000
    ref = 0.5 * tissue[0] * PI * float((np.abs(f(r))**2 * r).sum()) * BODY / 4000
    k = len(g) // 2
    at = np.interp(0.10, g[k:], np.abs(E[k:, k])) / abs(f(0.10))
    return watts / ref, float(at), N, g[k:], np.abs(E[k:, k])


def edge(kind, courant=0.5, cells=400):
    """One line of cells: a pulse runs to the edge of the grid. Largest value that comes back, share of the pulse."""
    e, hh = np.zeros(cells), np.zeros(cells - 1)
    top = back = 0.0
    for t in range(1700):
        hh = hh + courant * (e[1:] - e[:-1])
        old, old1 = e[-1], e[-2]
        e[1:-1] += courant * (hh[1:] - hh[:-1])
        e[0] = math.exp(-((t - 120) / 36)**2)
        if kind == "simple":                                      # the wave is assumed to walk straight out
            e[-1] = old1 + (courant - 1) / (courant + 1) * (e[-2] - old)
        if t < 700:
            top = max(top, abs(e[200]))
        elif t > 900:
            back = max(back, abs(e[200]))
    return back / top
