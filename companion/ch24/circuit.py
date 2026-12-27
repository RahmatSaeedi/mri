"""Chapter 24: the eight coils of the 3 T magnet during a quench.

Every coil is cut into cells: bundles of turns in the cross section, and sectors around the
circumference. A normal zone starts at one point (or below a heater), spreads as an ellipsoid,
and each normal cell is heated by its own current (enthalpy as the variable). The currents follow from the inductance
matrix. No heat leaves a cell: the hottest temperature is an upper estimate for the model.
"""
from __future__ import annotations

import functools
import math
import os
import sys
from dataclasses import dataclass, field as dfield

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import read  # noqa: E402
from ch22 import design as D  # noqa: E402
from ch22 import field as F  # noqa: E402
from ch22.magnet import design, jc_nbti  # noqa: E402
from ch24 import materials as M  # noqa: E402

I0 = read("ch22", "clinical_current")
T0 = 4.2
SECTORS = 8                                   # half of the circumference; the other half is equal
NAMES = ("main 1", "main 2", "end", "shield")


@functools.lru_cache(None)
def sharing_table():
    """Critical field-temperature map: sharing temperature for a field and a current."""
    b, i = np.linspace(0.05, 8, 60), np.linspace(1, 1100, 56)
    t = np.linspace(4.2, 9.2, 251)
    jc = np.array([[jc_nbti(x, y) for y in t] for x in b]) * M.A_SC          # falls with t
    out = np.array([[np.interp(-c, -row, t) if c < row[0] else T0 for c in i] for row in jc])
    return b, i, out


def sharing(b, i):
    """Sharing temperature (K); 4.2 where the current exceeds the critical current."""
    gb, gi, tab = sharing_table()
    b, i = np.clip(b, gb[0], gb[-1]), np.clip(np.abs(i), gi[0], gi[-1])
    x, y = (b - gb[0]) / (gb[1] - gb[0]), (i - gi[0]) / (gi[1] - gi[0])
    p, q = np.minimum(x.astype(int), len(gb) - 2), np.minimum(np.asarray(y).astype(int), len(gi) - 2)
    u, v = x - p, y - q
    return ((1 - u) * (1 - v) * tab[p, q] + u * (1 - v) * tab[p + 1, q]
            + (1 - u) * v * tab[p, q + 1] + u * v * tab[p + 1, q + 1])


def critical_temperature(b):
    return 9.2 * np.clip(1 - np.asarray(b) / 14.5, 0.01, 1) ** (1 / 1.7)


# [start: speed]
def speed(i, b):
    """Speed (m/s) of the end of a normal zone along the wire, without cooling. The
    resistivity cancels: k rho = L T (Wiedemann and Franz)."""
    ts = (sharing(b, i) + critical_temperature(b)) / 2             # mean of sharing and critical
    c = np.sqrt(M.line_capacity(T0) * M.line_capacity(ts))         # J/(m K), one turn
    return np.abs(i) / c * np.sqrt(M.LORENZ * ts / np.maximum(ts - T0, 0.05))
# [end: speed]


def one_sided(coil, r, z, n=10):
    """(Bz, Br) of ONE coil without its mirror image, anywhere."""
    a1, a2, z1, z2, j = coil
    x, w = np.polynomial.legendre.leggauss(n)
    cut = np.clip(r, a1, a2)
    bz, br = np.zeros_like(r), np.zeros_like(r)
    for lo, hi in ((np.full_like(r, a1), cut), (cut, np.full_like(r, a2))):
        half = (hi - lo)[:, None] / 2
        a = np.where(half > 1e-10, (lo + hi)[:, None] / 2 + half * x, a1 - 0.01)
        u, v = F.sheet_field(a, z1, z2, r[:, None], z[:, None])
        bz += j * np.sum(np.where(half > 1e-10, half * w * u, 0), axis=1)
        br += j * np.sum(np.where(half > 1e-10, half * w * v, 0), axis=1)
    return bz, br


@dataclass
class Magnet:
    """Geometry and the matrices that do not change with time. Coils 0-3 above z = 0, 4-7 below."""
    coils: list
    turns: list
    size: float = 0.012
    cells: list = dfield(default_factory=list)

    def __post_init__(self):
        both = [(k, s) for s in (1, -1) for k in range(4)]
        self.eight = [(c[0], c[1], *(sorted((s * c[2], s * c[3]))), c[4]) for k, s in both for c in [self.coils[k]]]
        self.n_turns = np.array([a * b for a, b in self.turns] * 2, float)
        own, r, z, dr, dz, n, layer = [], [], [], [], [], [], []
        for k, (a1, a2, z1, z2, _) in enumerate(self.eight):
            nr, nz = max(4, round((a2 - a1) / self.size)), max(4, round((z2 - z1) / (1.5 * self.size)))
            hr, hz = (a2 - a1) / nr, (z2 - z1) / nz
            u, v = np.meshgrid(a1 + (np.arange(nr) + .5) * hr, z1 + (np.arange(nz) + .5) * hz, indexing="ij")
            m = u.size
            own += [k] * m; r += list(u.ravel()); z += list(v.ravel()); dr += [hr] * m; dz += [hz] * m
            n += [self.n_turns[k] / m] * m; layer += list(np.repeat(np.arange(nr), nz))
        self.own, self.r, self.z = np.array(own), np.array(r), np.array(z)
        self.dr, self.dz, self.n, self.layer = map(np.array, (dr, dz, n, layer))
        self.sign = np.array([1, 1, 1, -1] * 2, float)
        with np.errstate(all="ignore"):
            m = F.mutual(self.r[:, None], self.r[None], self.z[:, None] - self.z[None])
        gmd = 0.2235 * (self.dr + self.dz)
        np.fill_diagonal(m, F.MU0 * self.r * (np.log(8 * self.r / gmd) - 2))
        amp = np.zeros((self.r.size, 8))
        amp[np.arange(self.r.size), self.own] = self.n * self.sign[self.own]
        self.flux = m @ amp * self.sign[self.own][:, None]       # Wb per A linked by one turn of a cell
        self.L = np.array([(self.flux * self.n[:, None])[self.own == k].sum(axis=0) for k in range(8)])
        self.L = (self.L + self.L.T) / 2
        b = [one_sided(c, self.r, self.z) for c in self.eight]
        self.bz, self.br = (np.array([q[i] for q in b]).T / I0 for i in (0, 1))    # T per A, sign inside

    def field_centre(self, i):
        return float(sum(F.loop_zonal(self.r, self.z, 0) * self.n * self.sign[self.own] * i[self.own]))

    def axial_force(self, i):
        """Axial force (N) on each coil, from the radial field at its cells."""
        br = self.br @ i
        f = -2 * np.pi * self.r * self.n * self.sign[self.own] * i[self.own] * br
        return np.bincount(self.own, f, 8)


@functools.lru_cache(None)
def book_magnet(size=0.012):
    _, _, turns, coils = design()
    return Magnet(coils, turns, size)


@dataclass
class Case:
    """One way to protect the magnet."""
    sections: tuple = ((0, 1, 2, 3, 4, 5, 6, 7),)      # coils in series inside each section
    shunt: float | None = None                         # ohm across each section, behind diodes
    diode: float = 1.0                                 # V, forward voltage while conducting
    heaters: bool = False
    heater_power: float = 200.0                        # W in all shunts together that starts them
    delay: float = 0.10                                # s from the current in the heater to the wire
    fire_at: float | None = None                       # s, heaters switched on from outside
    heater_coils: tuple = tuple(range(8))
    heater_sectors: tuple = tuple(range(SECTORS))      # sectors of the circumference below a heater
    dump: float = 0.0                                  # ohm in the main circuit
    dump_at: float = 0.0                               # s, instant at which the dump resistor is in
    start: int | None = 2                              # coil in which the quench begins
    current: float = I0
    slow: float = 0.7                                  # speed over the formula; heat equation: 0.60 to 0.73
    across: tuple = (0.019, 0.024)                     # speed across / along: radial, axial
    twist_loss: float = 0.0                            # s, time constant of the coupling currents
    dt: float = 0.01
    end: float = 60.0


# [start: step]
def run(case: Case, mag: Magnet | None = None):
    """Step by step: where is the wire normal, how hot, which resistance, which currents?"""
    g = mag or book_magnet()
    own, nc, sec = g.own, g.r.size, len(case.sections)
    phi = (np.arange(SECTORS) + 0.5) / SECTORS * math.pi - 0.5 / SECTORS * math.pi
    where = np.zeros(8, int)
    for s, members in enumerate(case.sections):
        where[list(members)] = s
    P = (where[:, None] == np.arange(sec)[None]).astype(float)       # coil current = P @ section current
    L = P.T @ g.L @ P
    far = np.full((nc, SECTORS), np.inf)                              # m along the wire to the start
    B0 = np.hypot(g.bz @ np.full(8, case.current), g.br @ np.full(8, case.current))
    if case.start is not None:
        mine = np.flatnonzero(own == case.start)
        o = mine[np.argmin(sharing(B0[mine], np.full(mine.size, case.current)))]
        d2 = ((g.r - g.r[o]) / case.across[0]) ** 2 + ((g.z - g.z[o]) / case.across[1]) ** 2
        far[mine] = np.sqrt(d2[mine, None] + (g.r[mine, None] * phi[None]) ** 2)
    outer = np.array([g.eight[k][1] for k in own])
    below = (outer - g.r - g.dr / 2) / case.across[0]                 # m, from a heater on the outside
    gap = np.min(np.abs(phi[:, None] - phi[None, list(case.heater_sectors)]), axis=1)   # rad to the next heater
    lit = np.hypot(below[:, None], g.r[:, None] * gap[None])
    way, way_h = np.zeros(nc), np.zeros(nc)                           # m travelled by the fronts
    T, H, normal = np.full((nc, SECTORS), T0), np.zeros((nc, SECTORS)), np.zeros((nc, SECTORS), bool)
    warm = np.full(nc, T0)                                            # wire heated by coupling currents
    I, loop, fired = np.full(sec, case.current), case.current, math.inf
    b_old, t, log, q_shunt, q_dump = None, 0.0, [], 0.0, 0.0
    length = 2 * np.pi * g.r * g.n / SECTORS                          # m of wire in each cell
    first = np.full(8, np.nan)
    while t < case.end:
        ic = P @ I
        bz, br = g.bz @ ic, g.br @ ic
        b, i_cell = np.hypot(bz, br), np.abs(ic[own])
        v = case.slow * speed(i_cell, b)
        way += v * case.dt
        if t >= fired + case.delay:
            way_h += v * case.dt
            normal |= np.isin(own, case.heater_coils)[:, None] & (lit <= way_h[:, None])
        ts = sharing(b, i_cell)
        if case.twist_loss and b_old is not None:
            rate2 = ((bz - b_old[0]) ** 2 + (br - b_old[1]) ** 2) / case.dt ** 2
            warm += 2 * rate2 * case.twist_loss / F.MU0 * M.METAL / M.line_capacity(warm) * case.dt
        b_old = bz, br
        normal |= ((ts <= warm) & (i_cell > 1))[:, None] | (far <= way[:, None])
        at, sector = np.nonzero(normal)
        hot = T[at, sector]
        rho = M.rho(hot, b[at]) / M.A_CU                              # ohm/m
        H[at, sector] += rho * i_cell[at] ** 2 * case.dt              # J/m
        T[at, sector] = np.interp(H[at, sector], M.HEAT, M.T)
        r_cell = np.bincount(at, rho, nc) * length                    # ohm
        R = np.bincount(own, r_cell, 8)
        first = np.where(np.isnan(first) & (R > 0), t, first)
        dump = case.dump if t >= case.dump_at else 0.0
        # unknowns: section currents and loop current at the new instant
        if case.shunt is None:
            Ls, Rs = L.sum(), R.sum() + dump
            new = np.full(sec, loop * Ls / (Ls + case.dt * Rs)); loop_new = new[0]
            shunt_i = np.zeros(sec)
        else:
            shunt_i = loop - I
            rs = case.shunt + case.diode / (np.abs(shunt_i) + 0.1)
            A = np.zeros((sec + 1, sec + 1)); rhs = np.zeros(sec + 1)
            A[:sec, :sec] = L / case.dt + np.diag(P.T @ R + rs); A[:sec, sec] = -rs
            rhs[:sec] = L @ I / case.dt
            A[sec, :sec] = -rs; A[sec, sec] = rs.sum() + dump
            sol = np.linalg.solve(A, rhs); new, loop_new = sol[:sec], sol[sec]
            shunt_i = loop_new - new
            power = np.sum(rs * shunt_i ** 2)
            q_shunt += power * case.dt
            if case.heaters and power > case.heater_power and t < fired:
                fired = t
        if case.fire_at is not None and t >= case.fire_at and t < fired:
            fired = case.fire_at
        q_dump += dump * loop_new ** 2 * case.dt
        slope = P @ (new - I) / case.dt
        log.append(voltages(g, r_cell, ic, slope, t, R, T, b, normal))
        I, loop, t = new, loop_new, t + case.dt
        if np.max(np.abs(I)) < 0.005 * case.current:
            break
    out = {k: np.array([row[k] for row in log]) for k in log[0]}
    out.update(T_end=T, normal=normal, shunt_energy=q_shunt, dump_energy=q_dump, first=first, fired=fired,
               heat=float(np.sum(H * length[:, None])))
    return out
# [end: step]


def voltages(g, r_cell, i, slope, t, R, T, b, normal):
    """Resistive minus induced voltage along the wire: summed layer by layer through each coil."""
    drop = r_cell * i[g.own] + g.n * (g.flux @ slope)                # V over the turns of each cell
    span, layer, node, low, high = 0.0, 0.0, 0.0, 0.0, 0.0
    for k in range(8):
        m = g.own == k
        per = np.bincount(g.layer[m], drop[m])                       # V over each group of layers
        inside = np.concatenate([[0], np.cumsum(per)])
        span = max(span, inside.max() - inside.min())
        wires = g.dr[m][0] / D.CELL_R
        layer = max(layer, 2 * np.abs(per).max() / wires)            # two neighbouring layers
        low, high = min(low, node + inside.min()), max(high, node + inside.max())
        node += inside[-1]
    return {"t": t, "i": i.copy(), "R": R.copy(), "hot": T.max(), "span": span, "layer": layer,
            "ends": high - low, "resistive": float(np.max(R * np.abs(i))), "share": float(normal.mean()),
            "mean": np.array([T[g.own == k].mean() for k in range(8)]), "bmax": float(b.max())}


def summary(r, g=None):
    g = g or book_magnet()
    b0 = np.array([g.field_centre(i) for i in r["i"]])
    k = np.flatnonzero(np.abs(b0) > 0.020)[-1]
    h = r["i"].max(axis=1)
    return {"T_hot": float(r["hot"].max()), "V_ends": float(r["ends"].max()), "V_layer": float(r["layer"].max()),
            "V_res": float(r["resistive"].max()), "V_span": float(r["span"].max()),
            "t_half": float(r["t"][np.flatnonzero(b0 < b0[0] / 2)[0]]) if b0.min() < b0[0] / 2 else math.nan,
            "t_20mT": float(r["t"][k]), "I_max": float(h.max()), "T_mean": r["mean"][-1],
            "miits": float(np.trapezoid(h**2, r["t"])), "rate": float(np.max(np.abs(np.gradient(b0, r["t"]))))}
