"""Chapter 37, part 4: from watts per kilogram to a rise of temperature (heat balance with blood flow, Pennes)."""
from __future__ import annotations

import numpy as np

# IT'IS 5.0: density, heat capacity, conductivity, perfusion (ml/min/kg)
TISSUE = {"muscle": (1090.4, 3421.2, 0.495, 36.7), "skin": (1109.0, 3390.5, 0.372, 106.4), "fat": (911.0, 2348.3, 0.211, 32.7)}
BLOOD_DENSITY, BLOOD_HEAT = 1049.75, 3617.0
SURFACE = 5.0                                                      # W/m2/K to the air, as Tang 2021


def sink(name, factor=1.0):
    """W per kilogram of tissue and per kelvin that the blood carries away."""
    return factor * TISSUE[name][3] * 1e-6 / 60 * BLOOD_DENSITY * BLOOD_HEAT


def time_constant(name):
    return TISSUE[name][1] / sink(name)


def length(name):
    r, _, k, _ = TISSUE[name]
    return (k / (r * sink(name)))**0.5


# [start: heat]
def warm(sar, inside, h, minutes, flow=1.0, dt=5.0, name="muscle"):
    """Rise of temperature in every cell after each of `minutes`; sar in W/kg, h in m."""
    rho, c, k, _ = TISSUE[name]
    T = np.zeros(sar.shape)
    out, step = [], 0
    for end in minutes:
        while step * dt < 60 * end - 1e-9:
            gain = sar - sink(name, flow) * T                      # pulses heat, blood cools
            for ax in range(3):
                for side in (1, -1):
                    near, there = np.roll(T, side, ax), np.roll(inside, side, ax)
                    gain += np.where(there, k * (near - T) / h, -SURFACE * T) / (rho * h)
            T += np.where(inside, dt * gain / c, 0.0)
            step += 1
        out.append(T.copy())
    return out
# [end: heat]


def crop(d, sar, centre, half=0.09, split=2):
    """Box round a point, every cell split into smaller ones with the same watts per kilogram."""
    full = np.zeros(d["inside"].shape)
    full[d["inside"]] = sar
    lo = d["inside"].shape
    from ch37.body3d import grid
    x, z = grid(d["h"])
    s = tuple(slice(max(np.searchsorted(g, c - half), 0), min(np.searchsorted(g, c + half), n)) for g, c, n in zip((x, x, z), centre, lo))
    a, b = full[s], d["inside"][s]
    for ax in range(3):
        a, b = np.repeat(a, split, ax), np.repeat(b, split, ax)
    return a, b, d["h"] / split
