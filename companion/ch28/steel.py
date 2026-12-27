"""Magnetization curve of the steel of TEAM problem 13 (Compumag): B in tesla, H in A/m."""
from __future__ import annotations

import numpy as np
from scipy.interpolate import PchipInterpolator

from bookdata import constant

MU0 = constant("vacuum_permeability")
B_TABLE = np.array([0, .0025, .005, .0125, .025, .05, .1, .2, .3, .4, .5, .6, .7, .8, .9, 1, 1.1, 1.2, 1.3, 1.4,
                    1.5, 1.55, 1.6, 1.65, 1.7, 1.75, 1.8])
H_TABLE = np.array([0, 16, 30, 54, 93, 143, 191, 210, 222, 233, 247, 258, 272, 289, 313, 342, 377, 433, 509, 648,
                    933, 1228, 1934, 2913, 4993, 7189, 9423.0])
_h, _b = PchipInterpolator(B_TABLE, H_TABLE), PchipInterpolator(H_TABLE, B_TABLE)


def h_of_b(b, scale=1.0):
    """H for a given B; above 1.8 T the curve goes on with the slope of vacuum.
    scale = 2 is a steel that needs twice the H for the same B."""
    b = np.asarray(b, float)
    return scale * np.where(b < 1.8, _h(np.minimum(b, 1.8)), H_TABLE[-1] + (b - 1.8) / MU0)


def mu_r(b, scale=1.0):
    b = np.maximum(np.asarray(b, float), 1e-5)
    return b / (MU0 * h_of_b(b, scale))


def chi_of_h(h, scale=1.0):
    """M/H for a given H (below 1.8 T)."""
    h = np.maximum(np.asarray(h, float), 1e-3) / scale
    return _b(np.minimum(h, H_TABLE[-1])) / (MU0 * h * scale) - 1
