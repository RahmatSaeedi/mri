"""Chapter 33, part 1: a birdcage of finite length around layered cylinders, with or without a shield.

The current pattern is given (one mode of the ladder). Maxwell's equations are then solved exactly by
cylindrical waves: exp(i m phi - i b z), time factor exp(+i w t), peak values, SI units.
Out come the impedance of the pattern (load resistance and reactance), the field, and the shield loss.
"""
from __future__ import annotations

import math
import os
import sys
from dataclasses import dataclass, field

import numpy as np
from scipy.special import ive, kve

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import constant  # noqa: E402

PI = math.pi
MU0, C0 = constant("vacuum_permeability"), constant("speed_of_light")
EPS0 = 1 / (MU0 * C0**2)
COPPER = 58.0e6                       # S/m


@dataclass
class Cage:
    """Ladder on a cylinder. `length` is the length of a rung between the centres of the two end rings."""
    a: float                          # radius of the coil
    length: float
    n: int                            # number of rungs
    rung: float                       # width of a rung
    ring: float                       # width of an end ring
    shield: float | None = None       # radius of the shield
    layers: list = field(default_factory=list)   # [(outer radius, sigma, eps_r)], from the axis outwards


def panels(k0, top, n=24, order=12):
    """Gauss points for the axial wave number b > 0; b = k0 sin, then k0 cosh (removes the root at b = k0)."""
    x, w = np.polynomial.legendre.leggauss(order)
    def cut(lo, hi, m):
        e = np.linspace(lo, hi, m + 1)
        u = ((e[1:] + e[:-1]) / 2)[:, None] + (hi - lo) / m / 2 * x
        return u.ravel(), np.tile(w * (hi - lo) / m / 2, m)
    t, wt = cut(0, PI / 2, 6)
    u, wu = cut(0, math.acosh(max(top / k0, 1.5)), n)
    return np.r_[k0 * np.sin(t), k0 * np.cosh(u)], np.r_[wt * k0 * np.cos(t), wu * k0 * np.sinh(u)]


def _bessel(kind, m, x):
    """Scaled value and derivative."""
    m = abs(m)
    f = ive if kind == "I" else kve
    lo, hi = f(m - 1 if m else 1, x), f(m + 1, x)
    return f(m, x), ((lo + hi) / 2 if kind == "I" else -(lo + hi) / 2)


class Waves:
    """Solution for one m and many b at once: column 0 for a surface current Kz = 1, column 1 for Kphi = 1."""

    def __init__(self, cage: Cage, freq, m, b):
        self.c, self.w, self.m, self.b = cage, 2 * PI * freq, m, b
        w = self.w
        radii = [r for r, _, _ in cage.layers] + [cage.a]
        eps = [EPS0 * e - 1j * s / w for _, s, e in cage.layers] + [EPS0 + 0j, EPS0 + 0j]
        self.radii, self.eps = radii, eps
        self.q = [self._root(b**2 - w**2 * MU0 * e) for e in eps]
        # unknowns per region: Ez(I), Ez(K), Hz(I), Hz(K); the axis has no K, open space no I
        reg = len(eps)
        self.inner = [0.0] + radii
        self.outer = radii + [cage.shield if cage.shield else math.inf]
        cols = [(j, p, k) for j in range(reg) for p in "EH" for k in "IK"
                if not (j == 0 and k == "K") and not (j == reg - 1 and k == "I" and cage.shield is None)]
        self.cols = cols
        n = len(cols)
        mat = np.zeros((len(b), n, n), complex)
        rhs = np.zeros((len(b), n, 2), complex)
        row = 0
        for i, r in enumerate(radii):
            for comp in ("Ez", "Hz", "Ep", "Hp"):
                for col, (j, p, k) in enumerate(cols):
                    if j == i:
                        mat[:, row, col] -= self.part(j, p, k, r)[comp]
                    elif j == i + 1:
                        mat[:, row, col] += self.part(j, p, k, r)[comp]
                if i == len(radii) - 1 and comp == "Hp":
                    rhs[:, row, 0] = 1.0                           # jump of H_phi = Kz
                if i == len(radii) - 1 and comp == "Hz":
                    rhs[:, row, 1] = -1.0                          # jump of H_z = -K_phi
                row += 1
        if cage.shield:
            for comp in ("Ez", "Ep"):
                for col, (j, p, k) in enumerate(cols):
                    if j == reg - 1:
                        mat[:, row, col] = self.part(j, p, k, cage.shield)[comp]
                row += 1
        scale = np.max(np.abs(mat), axis=2, keepdims=True)
        self.x = np.linalg.solve(mat / scale, rhs / scale)

    @staticmethod
    def _root(q2):
        q = np.sqrt(q2 + 0j)
        q = np.where(q.real < 0, -q, q)
        return np.where((np.abs(q.imag) > 0) & (q.real < 1e-12 * np.abs(q)), 1j * np.abs(q), q)

    def part(self, j, p, k, r):
        """All six components at radius r of one elementary wave, normalised at the edge of its region."""
        q, m, b, w, e = self.q[j], self.m, self.b, self.w, self.eps[j]
        r = max(r, 1e-6)
        ref = self.outer[j] if k == "I" else self.inner[j]
        if k == "I" and math.isinf(ref):
            ref = self.inner[j]
        val, der = _bessel(k, m, q * r)
        norm = _bessel(k, m, q * ref)[0]
        # ive carries exp(-|Re x|), kve carries exp(+x)
        s = np.exp(np.abs((q * r).real) - np.abs((q * ref).real)) if k == "I" else np.exp(-q * r + q * ref)
        f, d = val / norm * s, der / norm * s * q
        z = np.zeros_like(f)
        ez, hz, dez, dhz = (f, z, d, z) if p == "E" else (z, f, z, d)
        g = 1j / q**2
        return {"Ez": ez, "Hz": hz,
                "Er": g * (b * dez + 1j * m * w * MU0 / r * hz),
                "Ep": g * (1j * b * m / r * ez - w * MU0 * dhz),
                "Hr": -g * (1j * m * w * e / r * ez - b * dhz),
                "Hp": g * (w * e * dez + 1j * b * m / r * hz)}

    def at(self, r, j=None):
        if j is None:
            j = next(i for i, o in enumerate(self.outer) if r <= o)
        out = dict.fromkeys(("Ez", "Hz", "Er", "Ep", "Hr", "Hp"), 0)
        for col, (jj, p, k) in enumerate(self.cols):
            if jj == j:
                for name, v in self.part(j, p, k, r).items():
                    out[name] = out[name] + v[:, None] * self.x[:, col]
        return out


def sinc(x):
    return np.sinc(x / PI)


def solve(cage: Cage, freq, s=1, kind="high", aliases=2, charges=True, profile=sinc):
    """Mode s of the ladder, current of rung n = exp(i s phi_n) ampere.

    Unknowns: current of the rungs (uniform part and a part that falls to the ends) and each harmonic of the
    end-ring current. Where these do not match, charge sits on the conductors; `charges=False` forbids that.
    The capacitor follows from the condition that the pattern keeps itself going (sum of voltages zero).
    """
    k0, w, N, a = 2 * PI * freq / C0, 2 * PI * freq, cage.n, cage.a
    b, wb = panels(k0, 12 * PI / cage.ring + 40 / cage.length)
    box = cage.length * sinc(b * cage.length / 2) * profile(b * cage.ring / 2)
    tent = cage.length / 2 * sinc(b * cage.length / 4)**2
    ms = [s + p * N for p in range(-aliases, aliases + 1) if s + p * N != 0]
    size = 2 + len(ms)
    Z, g = np.zeros((size, size), complex), np.zeros(size)
    shapes, waves = [], []
    for i, m in enumerate(ms):
        wv = Waves(cage, freq, m, b)
        e = wv.at(a, len(cage.layers))
        amp = N / (2 * PI * a) * profile(m * cage.rung / 2 / a)
        kz, kp = np.zeros((size, len(b))), np.zeros((size, len(b)))
        kz[0], kz[1], kp[2 + i] = amp * box, amp * tent, amp * box * b * a / m
        g[2 + i] = N / (2 * PI * m) * profile(m * cage.rung / 2 / a) * (-1)**((m - s) // N)
        ez = e["Ez"][:, 0] * kz + e["Ez"][:, 1] * kp
        ep = e["Ep"][:, 0] * kz + e["Ep"][:, 1] * kp
        Z -= 2 * a * ((kz * wb) @ ez.T + (kp * wb) @ ep.T)
        shapes.append((kz, kp)); waves.append(wv)
    if not charges:
        t = np.ones(size); t[1] = 0
        T = t[:, None]
    else:
        T = np.eye(size)
    if kind == "low":
        g = np.zeros(size); g[0] = g[1] = 1.0
    if kind == "high" and not charges:
        g[2:] *= ring_factor(cage, s) / g[2:].sum()
    count = N if kind == "low" else 2 * N
    Zr, gr = T.T @ Z @ T, T.T @ g
    v = np.linalg.solve(Zr, gr)
    y = -1 / (gr @ v)                                   # = count / (i w C) + loss that the generator must cover
    x = T @ v
    x = x / (x[0] + x[1])
    cap = count / (w * -y.imag) if y.imag < 0 else math.nan
    load = float(np.real(np.conj(x) @ Z @ x))
    parts = [(m, wv, x @ kz, x @ kp) for m, wv, (kz, kp) in zip(ms, waves, shapes)]
    return {"cage": cage, "f": freq, "s": s, "b": b, "wb": wb, "parts": parts, "x": x, "R": load, "C": cap,
            "ring": abs(g @ x) if kind == "high" else abs(np.sum(x[2:]) / (size - 2)) * ring_factor(cage, s), "Z": Z}


def end_ring_capacitor(cage: Cage, freq, same):
    """Current of equal phase around both end rings, in the same or in opposite sense: 2N capacitors for resonance."""
    b, wb = panels(2 * PI * freq / C0, 12 * PI / cage.ring + 40 / cage.length)
    wv = Waves(cage, freq, 0, b)
    k = 2 * sinc(b * cage.ring / 2) * (np.cos if same else np.sin)(b * cage.length / 2)
    e = wv.at(cage.a, len(cage.layers))["Ep"][:, 1]
    z = -2 * cage.a * np.sum(wb * e * k * k)                      # integral over both signs of b
    return 2 * cage.n / (2 * PI * freq * z.imag)


def mode_frequency(cage: Cage, m, c, start, lo=2e7, hi=2.29e8):
    """Frequency at which mode m of the high-pass ladder resonates with ring capacitors c ("same"/"opposite": end rings)."""
    f = start
    need = (lambda x: end_ring_capacitor(cage, x, m == "same")) if isinstance(m, str) else (lambda x: solve(cage, x, m)["C"])
    for _ in range(12):                                          # C falls about as 1/f^2
        new = min(max(f * math.sqrt(need(f) / c), lo), hi)
        if abs(new / f - 1) < 1e-5:
            break
        f = new
    return new


def field_at(sol, r, phi, z=0.0):
    """Cartesian Bx, By, Bz (T) and E (V/m) for 1 A of rung current; arrays allowed for phi only."""
    b, wb = sol["b"], sol["wb"]
    phi = np.asarray(phi, float)
    tot = {}
    for m, wv, kz, kp in sol["parts"]:
        f = wv.at(r)
        for name, col in f.items():
            v = col[:, 0] * kz + col[:, 1] * kp
            odd = name in ("Hz", "Er", "Ep")
            # Ez, Hr, Hp even in b; Hz, Er, Ep odd in b
            kern = -1j * np.sin(b * z) if odd else np.cos(b * z)
            tot[name] = tot.get(name, 0) + np.sum(wb * v * kern) / PI * np.exp(1j * m * phi)
    br, bp = MU0 * tot["Hr"], MU0 * tot["Hp"]
    bx, by = br * np.cos(phi) - bp * np.sin(phi), br * np.sin(phi) + bp * np.cos(phi)
    ex, ey = tot["Er"] * np.cos(phi) - tot["Ep"] * np.sin(phi), tot["Er"] * np.sin(phi) + tot["Ep"] * np.cos(phi)
    return {"Bx": bx, "By": by, "Bz": MU0 * tot["Hz"], "Ex": ex, "Ey": ey, "Ez": tot["Ez"]}


def plus(f):
    """Part that turns with the spins (chapter 32)."""
    return np.abs(f["Bx"] - 1j * f["By"]) / 2


def minus(f):
    return np.abs(f["Bx"] + 1j * f["By"]) / 2


def ring_factor(cage, s=1):
    """Peak current of an end-ring segment for 1 A in the rungs."""
    return 1 / (2 * math.sin(PI * s / cage.n))


def skin_resistance(freq):
    return math.sqrt(PI * freq * MU0 / COPPER)


def copper(sol):
    """Resistance (referred to the rung current) of rungs, rings and shield; current on one face of the strips."""
    cage, rs, j = sol["cage"], skin_resistance(sol["f"]), sol["ring"]
    rungs = rs * cage.n * (cage.length - cage.ring) / cage.rung
    rings = rs * 2 * cage.n * j**2 * (2 * PI * cage.a / cage.n) / cage.ring
    sh = 0.0
    if cage.shield:
        for m, wv, kz, kp in sol["parts"]:
            f = wv.at(cage.shield, len(cage.layers) + 1)
            for name in ("Hz", "Hp"):
                sh += rs * 2 * cage.shield * float(np.sum(sol["wb"] * np.abs(f[name][:, 0] * kz + f[name][:, 1] * kp)**2))
    return rungs, rings, sh


def capacitor_loss(sol, q):
    """Loss of the 2N ring capacitors with quality factor q, referred to the rung current."""
    return 2 * sol["cage"].n * sol["ring"]**2 / (2 * PI * sol["f"] * sol["C"] * q)


def electric_energy(sol, order=14):
    """Time-average electric energy (J) of the fields inside the shield, empty coil, 1 A in the rungs."""
    a, b = sol["cage"].a, sol["cage"].shield
    x, w = np.polynomial.legendre.leggauss(order)
    edges = np.r_[0, .3, .6, .8, .92, .97, .99, 1.0] * a
    edges = np.r_[edges, a + (b - a) * np.array([.15, .5, 1.0])]
    total = 0.0
    for lo, hi in zip(edges[:-1], edges[1:]):
        for xi, wi in zip(x, w):
            r = (hi + lo) / 2 + (hi - lo) / 2 * xi
            for _, wv, kz, kp in sol["parts"]:
                f = wv.at(r)
                total += wi * (hi - lo) * r * sum(float(np.sum(sol["wb"] * np.abs(f[k][:, 0] * kz + f[k][:, 1] * kp)**2)) for k in ("Ez", "Er", "Ep"))
    return EPS0 / 4 * total
