"""Chapter 65: helium in the vent pipe, and the gas that leaves it through an opening.

One-dimensional, quasi-steady flow of an ideal gas with friction, bends, heating by the wall and
the acceleration that heating causes; the wall has a heat capacity and cools. The flow into the
pipe comes from chapter 24 (diagrams/data/ch24-helium.csv).
"""
import csv
import math
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "4")
import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(os.path.dirname(HERE))
sys.path[:0] = [os.path.dirname(HERE), os.path.join(os.path.dirname(HERE), "ch10")]
import cold as C  # noqa: E402  (steel: heat capacity)

P0 = 101325.0
R, CP, GAMMA = 8.314463 / 4.0026e-3, 5193.0, 5 / 3        # J/(kg K); ideal gas
LATENT = 20.56e3                                           # J/kg, chapter 10
F, K_IN, K_BEND = 0.02, 0.5, 0.3                           # as in chapter 24
BORE, LENGTH, BENDS, WALL = 0.25, 20.0, 4, 1.5e-3          # pipe of the story
T_IN, T_ROOM, CD = 10.0, 293.15, 0.6
STEEL = 7900.0                                             # kg/m3
_T = np.linspace(4, 300, 600)
_C = np.array([C.fit(C.C_FIT["steel"], x) for x in _T])


def density(p, T):
    return p / (R * T)


def viscosity(T):
    return 1.99e-5 * (T / 300) ** 0.66


def conductivity(T):
    return 0.1557 * (T / 300) ** 0.69


def simple(flow, T, bore=BORE, length=LENGTH, bends=BENDS):
    """Formula of chapter 24: density constant at the pressure of the atmosphere."""
    q = flow**2 / (2 * density(P0, T) * (math.pi * bore**2 / 4) ** 2)
    return (K_IN + 1 + F * length / bore + K_BEND * bends) * q


def film(flow, T, bore=BORE):
    """Heat transfer coefficient, Dittus-Boelter for a heated gas."""
    re = 4 * flow / (math.pi * bore * viscosity(T))
    pr = CP * viscosity(T) / conductivity(T)
    return 0.023 * re**0.8 * pr**0.4 * conductivity(T) / bore


def nozzle(p, T, area, back=P0):
    """Mass flow (kg/s) through an opening from gas at rest at p, T; sonic limit included."""
    r = max(back / p, (2 / (GAMMA + 1)) ** (GAMMA / (GAMMA - 1)))
    if r >= 1:
        return 0.0
    return CD * area * p * math.sqrt(2 * GAMMA / ((GAMMA - 1) * R * T) * (r ** (2 / GAMMA) - r ** ((GAMMA + 1) / GAMMA)))


def static(p, T0, G):
    """Static temperature of a flow G (kg/s per m2) with total temperature T0 at pressure p."""
    c = (G * R / p) ** 2 / (2 * CP)
    return (math.sqrt(1 + 4 * c * T0) - 1) / (2 * c) if c > 1e-12 else T0


def outlet_pressure(flow, T, area, free):
    """Static pressure in the pipe just before its outlet. free: open part of the outlet
    (1 = clear). The jet behind a sharp edge contracts to 0.62 + 0.38 free^3 of the opening."""
    G = flow / area
    if free >= 1:
        return max(P0, G * math.sqrt(R * 0.75 * T / GAMMA))      # speed of sound at most
    a, b, open_ = P0, 40 * P0, free * area * (0.62 + 0.38 * free**3) / CD
    for _ in range(26):
        m = (a + b) / 2
        a, b = (m, b) if nozzle(m, T, open_) < flow else (a, m)
    p = a                                                        # at rest -> moving, no loss
    for _ in range(12):
        p = a * (static(p, T, G) / T) ** (GAMMA / (GAMMA - 1))
    return p


# [start: warm]
def gas_temperature(flow, wall, dx, t_in=T_IN, bore=BORE, factor=1.0, power=0.0):
    """Gas temperature along the pipe; wall: temperature of each piece dx.
    power < 0: weaker heating where the wall is much hotter than the gas."""
    T = np.empty(len(wall) + 1)
    T[0] = t_in
    for i, w in enumerate(wall):
        h = factor * film(flow, T[i], bore) * (w / T[i]) ** power      # W/(m2 K)
        share = math.exp(-h * math.pi * bore * dx / (flow * CP))
        T[i + 1] = w - (w - T[i]) * share
    return T
# [end: warm]


def pressures(flow, T, dx, bore=BORE, bends_at=(), free=1.0, rough=F):
    """Static pressure at the cell borders and in the vessel, marching from the outlet.
    Momentum: dp = -(f dx/D + K) G^2/(2 rho) - G^2 d(1/rho). T: total temperatures."""
    area = math.pi * bore**2 / 4
    G = flow / area
    p = np.empty(len(T))
    p[-1] = outlet_pressure(flow, T[-1], area, free)
    u = R * static(p[-1], T[-1], G) / p[-1]                      # 1/rho
    for i in range(len(T) - 1, 0, -1):
        loss = rough * dx / bore + K_BEND * sum(1 for b in bends_at if (i - 1) * dx <= b < i * dx)
        x, w = p[i], u
        for _ in range(60):
            w = R * static(x, T[i - 1], G) / x
            new = p[i] + G**2 * (loss * (u + w) / 4 + u - w)
            if abs(new - x) < 0.5:                               # Pa
                break
            x = 0.5 * x + 0.5 * new
        p[i - 1], u = x, w
    return p, p[0] + (1 + K_IN) * G**2 * u / 2


def steady(flow, bore=BORE, length=LENGTH, bends=BENDS, t_in=T_IN, wall=T_ROOM, free=1.0, factor=1.0, dx=0.1, power=0.0):
    """Pipe with a wall of one temperature: (x, T, p, p_vessel)."""
    n = round(length / dx)
    T = gas_temperature(flow, np.full(n, float(wall)), dx, t_in, bore, factor, power)
    p, v = pressures(flow, T, dx, bore, bend_places(length, bends), free)
    return np.arange(n + 1) * dx, T, p, v


def bend_places(length, bends):
    return [length * (k + 0.5) / bends for k in range(bends)] if bends else []


def flow_of_chapter_24(scale=1.0):
    """kg/s at t (s); scale 0.5 or 2 stretches the same mass over the time."""
    with open(os.path.join(ROOT, "diagrams", "data", "ch24-helium.csv"), encoding="utf-8") as fh:
        rows = [(float(r["t"]), float(r["kw"]) * 1e3 / LATENT) for r in csv.DictReader(fh)]
    t, m = np.array(rows).T
    return lambda s: scale * np.interp(s * scale, t, m)


def quench(bore=BORE, length=LENGTH, bends=BENDS, free=1.0, wall=WALL, t_in=T_IN, factor=1.0, scale=1.0,
           openings=(0.0,), place=3.0, dx=0.5, dt=0.1, end=30.0, power=0.0):
    """The whole event. Rows t, flow, p_vessel, p and T at `place`, T at the outlet, leak of each opening (m2)."""
    n, supply = round(length / dx), flow_of_chapter_24(scale)
    w, mass = np.full(n, T_ROOM), STEEL * math.pi * bore * wall * dx
    at, j, rows = bend_places(length, bends), round(place / dx), []
    for k in range(round(end / dt)):
        t = k * dt
        m = float(supply(t))
        if m < 0.05:
            rows.append((t, m, 0, 0, np.nan, np.nan, w[j]) + (0.0,) * len(openings))
            continue
        T = gas_temperature(m, w, dx, t_in, bore, factor, power)
        w = np.maximum(w - m * CP * np.diff(T) * dt / (mass * np.interp(w, _T, _C)), T[:-1])
        p, v = pressures(m, T, dx, bore, at, free)
        rows.append((t, m, v - P0, p[j] - P0, T[j], T[-1], w[j]) + tuple(nozzle(p[j], T[j], a) for a in openings))
    return np.array(rows)
