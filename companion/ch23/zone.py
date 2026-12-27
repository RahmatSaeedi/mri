"""Chapter 23: least slip after which a normal zone keeps growing. One wire, no cooling,
heat conduction along the copper; the loose piece is heated evenly for 0.1 ms."""
from __future__ import annotations

import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from ch21 import wire as W  # noqa: E402
from ch23 import coil as C  # noqa: E402

LORENZ = 2.44e-8                                   # W ohm / K2
A_CU, A_SC = C.METAL * 8 / 9, C.METAL / 9
GRID = np.linspace(4.2, 20, 400)
CAP = np.gradient([W.heat_wire(4.2, t) for t in GRID], GRID)      # J/(m3 K), chapter 21


def resistivity(b):
    """Copper at 4.2 K: 3.4e-10 ohm m at 5 T (chapter 21), rising linearly with the field."""
    return 1.55e-10 + 0.37e-10 * b


# [start: grows]
def grows(current, slips, length, share=1.0, dx=2.5e-3, pulse=1e-4, end=0.05):
    """For each slip (m): does a piece of this length (m) start a growing normal zone?"""
    b = C.B_PEAK * current / C.I0
    rho, t_share = resistivity(b), C.sharing(current)
    table = np.array([min(A_SC * W.jc_nbti(b, t), 9 * current) for t in GRID])
    x = (np.arange(int(0.12 / dx)) + 0.5) * dx     # half of the wire; symmetric about x = 0
    heat = share * current * b * np.asarray(slips)[:, None]                  # J/m
    heat = heat * np.clip((length / 2 - x) / dx + 0.5, 0, 1)
    temp = np.full(heat.shape, 4.2)
    state, now = np.zeros(len(slips), int), 0.0
    while now < end and (state == 0).any():
        cap, k = np.interp(temp, GRID, CAP) * C.METAL, LORENZ * temp / rho * A_CU
        dt = min(0.35 * dx**2 * (cap / k).min(), pulse / 40 if now < pulse else 1)
        ohmic = rho / A_CU * current * np.clip(current - np.interp(temp, GRID, table), 0, None)
        flow = (k[:, 1:] + k[:, :-1]) / 2 * np.diff(temp, axis=1) / dx       # W along the wire
        gain = ohmic + (heat / pulse if now < pulse else 0)
        gain[:, :-1] += flow / dx
        gain[:, 1:] -= flow / dx
        temp = np.minimum(temp + dt * gain / cap, 20)
        now += dt
        top, normal = temp.max(axis=1), (temp > t_share).sum(axis=1) * 2 * dx
        state[(state == 0) & (now > pulse) & (top < t_share)] = -1
        state[(state == 0) & (top > 12) & (normal > max(1.5 * length, 0.04))] = 1
    return state == 1
# [end: grows]


def least_slip(current, length, share=1.0, rounds=3, **kw):
    """Least slip (m) that quenches, by narrowing a range of trial slips."""
    low, high = 2e-6, 3e-3
    for _ in range(rounds):
        trial = np.geomspace(low, high, 14)
        ok = grows(current, trial, length, share, **kw)
        if not ok.any():
            return float("inf")
        i = int(np.argmax(ok))
        low, high = trial[max(i - 1, 0)], trial[i]
    return float(high)
