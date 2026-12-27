"""Chapter 24: properties of the winding between 4.2 K and room temperature.

copper   heat capacity: NIST fit; resistivity: NIST Monograph 177, equations 8-1 and 8-7
resin    glass-epoxy G-10 CR, NIST fit (heat capacity)
NbTi     electrons + Debye lattice; the two constants are fitted to the measured heat
         capacity of a NbTi/copper/epoxy winding (NBSIR 76-837, table 3-3, 10 to 27 K) and
         of the alloy from 4.2 to 7.5 K (chapter 10)
"""
from __future__ import annotations

import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import constant, read  # noqa: E402
from ch10.cold import C_FIT, debye, fit, resistivity  # noqa: E402

LORENZ = math.pi**2 / 3 * (constant("boltzmann") / constant("elementary_charge")) ** 2
RRR = 100
CELL = 3.00e-3 * 1.75e-3                                  # m^2, one insulated turn
METAL = read("ch22", "clinical_conductor_metal_area")
A_CU, A_SC = METAL * 8 / 9, METAL / 9
A_RESIN = CELL - METAL
D_CU, D_SC, D_RESIN = 8960.0, 6100.0, 1900.0              # kg/m^3
G10 = (-2.4083, 7.6006, -8.2982, 7.3301, -4.2386, 1.4294, -0.24396, 0.015236)
MOL = 1 / (0.53 / 0.092906 + 0.47 / 0.047867)             # kg/mol of Nb-47 % Ti
GAMMA, THETA = 0.28, 212.0                               # J/(kg K^2), K; see fit_alloy()
# T (K), c (J/(kg K)) of the winding: copper 0.47, NbTi 0.26, resin 0.27 by volume
COIL = ((10.0, 3.775), (11.6, 4.875), (12.7, 5.709), (13.6, 6.715), (15.3, 9.348),
        (17.0, 12.12), (19.2, 15.013), (21.0, 18.139), (23.2, 23.058), (25.6, 27.389))
_x = np.linspace(0.005, 3.0, 600)
_debye = np.array([debye(float(x), 200) for x in _x])


def c_alloy(t, gamma=GAMMA, theta=THETA):
    """J/(kg K) of the alloy in the normal state."""
    return gamma * t + 3 * 8.314 / MOL * np.interp(np.asarray(t) / theta, _x, _debye)


def c_winding_nbs(t, gamma=GAMMA, theta=THETA):
    """Heat capacity (J/(kg K)) of the measured winding, from its three parts."""
    m = np.array([0.47 * D_CU, 0.26 * D_SC, 0.27 * D_RESIN])
    c = np.array([fit(C_FIT["copper"], t), float(c_alloy(t, gamma, theta)), fit(G10, t)])
    return float(m @ c / m.sum())


def fit_alloy():
    """The pair (gamma, theta) with the least square relative deviations from the ten points of
    COIL and, with equal weight, from the measured 46.7 mJ/cm3 from 4.2 to 7.5 K (chapter 10)."""
    x = np.linspace(4.2, 7.5, 60)
    low = lambda g, d: np.trapezoid(c_alloy(x, g, d) * D_SC, x) / 46.7e3 - 1  # noqa: E731
    grid = [(sum((c_winding_nbs(t, g, d) / c - 1) ** 2 for t, c in COIL) + 10 * low(g, d) ** 2, g, d)
            for g in np.arange(0.0, 0.60, 0.01) for d in np.arange(180, 300, 2.0)]
    return min(grid)


T = np.concatenate([np.arange(4.2, 20, 0.05), np.arange(20, 1000, 0.5)])
_cap = lambda c, d, a: np.array([fit(c, min(t, 300.0)) for t in T]) * d * a  # noqa: E731
CU_LINE, RESIN_LINE = _cap(C_FIT["copper"], D_CU, A_CU), _cap(G10, D_RESIN, A_RESIN)
SC_LINE = c_alloy(np.minimum(T, 300.0)) * D_SC * A_SC
LINE = CU_LINE + RESIN_LINE + SC_LINE                      # J/(m K), one turn of the winding
LINE_METAL = CU_LINE + SC_LINE
_rho0 = np.array([resistivity(float(t), RRR) for t in T])
_rho273 = resistivity(273.0, RRR)
HEAT = np.concatenate([[0], np.cumsum((LINE[1:] + LINE[:-1]) / 2 * np.diff(T))])   # J/m from 4.2 K


def line_capacity(t):
    return np.interp(t, T, LINE)


# [start: resistivity]
def rho(t, b):
    """Resistivity of copper (ohm m) at temperature t in a field b across the current."""
    r = np.interp(t, T, _rho0)
    a = np.maximum(np.log10(np.maximum(b, 0.01) * _rho273 / r), 0.0)
    extra = 10 ** (-2.662 + a * (0.3168 + a * (0.6229 + a * (-0.1839 + a * 0.01827))))
    return r * (1 + extra)
# [end: resistivity]


def k_copper(t, b=0.0):
    """Thermal conductivity from the resistivity, with the constant of Wiedemann and Franz."""
    return LORENZ * t / rho(t, b)


# [start: miits]
def current_integral(b):
    """Integral of I^2 dt (A^2 s) that takes one turn from 4.2 K to each temperature of T."""
    y = LINE * A_CU / rho(T, b)
    return np.concatenate([[0], np.cumsum((y[1:] + y[:-1]) / 2 * np.diff(T))])


def hot_spot(i2t, b):
    """Temperature after the integral i2t (A^2 s); no heat leaves the turn."""
    return float(np.interp(i2t, current_integral(b), T))
# [end: miits]
