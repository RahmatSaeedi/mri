"""Chapter 23: mechanics, heat and electrical values of one winding."""
from __future__ import annotations

import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import read  # noqa: E402
from ch21 import wire as W  # noqa: E402
from ch22 import design as D  # noqa: E402
from ch22 import magnet as M  # noqa: E402

I0 = read("ch22", "clinical_current")
L0 = read("ch22", "clinical_inductance")
B_PEAK = read("ch22", "clinical_peak_field")
METAL = read("ch22", "clinical_conductor_metal_area")
LENGTH = read("ch22", "clinical_conductor_length")
PITCH_Z = 3.00e-3                                  # m, one turn along the axis, with insulation
T_LAYER = METAL / PITCH_Z                          # m, metal of one layer spread over its width

# materials at 4.2 K: Toral 2015, tables 1 and 2; formers: chapter 10 (NIST),
# glass-epoxy along the fibres; stiffness rounded (A-461)
E_WIRE, ALPHA_WIND = 125e9, 2.99e-3
FORMER = {"steel": (200e9, 3.00e-3), "aluminium": (75e9, 4.15e-3), "glass-epoxy": (25e9, 2.46e-3)}
T_FORMER = 0.020                                   # m (A-461)
TENSION = 60e6                                     # Pa on the metal (A-460)

RHO_20 = 1.72e-8                                   # ohm m, copper at 20 C (A-466)
A_CU = METAL * 8 / 9


# ---- tension of winding -----------------------------------------------------------
# [start: layers]
def layers(n, stiff, sigma):
    """Hoop stress left in n layers wound with the stress sigma, and the
    strain of the former. stiff = E t of the former / E t of one layer.
    Layers and former take the same extra strain."""
    stress, squeeze = [], 0.0          # squeeze in units of sigma/E
    for k in range(1, n + 1):
        step = 1 / (stiff + k - 1)     # shared by all below layer k
        stress = [s - sigma * step for s in stress] + [sigma]
        squeeze += step
    return stress, squeeze * sigma / E_WIRE
# [end: layers]


def grip(n, stiff, sigma):
    """Interference strain between the released winding and the released former."""
    return layers(n, stiff, sigma)[1] * (1 + stiff / n)


def stiffness(e_former, t_former=T_FORMER):
    return e_former * t_former / (E_WIRE * T_LAYER)


def balance(n, load, e_former, alpha_former, sigma=TENSION, band=0.0):
    """Strains: grip after winding, loss on cooling, loss at full current, what remains;
    and the stress of the outermost layer at full current (Pa). band = E t of an outer
    band divided by E t of one layer; the band is slack until the coil grows."""
    s, squeeze = stiffness(e_former), layers(n, stiffness(e_former), sigma)[1]
    g, cool = squeeze * (1 + s / n), alpha_former - ALPHA_WIND
    charge = load / E_WIRE * n / (n + band)
    left = g - cool - charge
    if left > 0:                                   # one ring of winding, former and band
        extra = (n * load / E_WIRE - s * cool) / (n + s + band)
    else:                                          # the winding stands alone
        extra = charge - squeeze * s / n
    return g, cool, charge, left, sigma + E_WIRE * extra


# ---- slip and crack ----------------------------------------------------------------
def sharing(current):
    """Current-sharing temperature (K) at the peak field that belongs to this current."""
    b = B_PEAK * current / I0
    return W.bisect(lambda t: M.jc_nbti(b, t) * M.A_SC - current, 4.2, 9.1)


def heat_needed(current):
    """Heat (J/m) that takes one metre of wire from 4.2 K to the sharing temperature."""
    return METAL * W.heat_wire(4.2, sharing(current))


def slip_limit(current, share=1.0):
    """Sudden slip (m) whose work, times the share that heats the wire, equals heat_needed."""
    return heat_needed(current) / (share * current * B_PEAK * current / I0)


def crack(e, eps, nu=0.3):
    """Stress and elastic energy density of resin held in one and in two directions."""
    return e * eps, e * eps**2 / 2, e * eps / (1 - nu), e * eps**2 / (1 - nu)


def buckling(e, t, r, nu=0.3):
    """Fluid pressure (Pa) that folds a long thin tube."""
    return e / (4 * (1 - nu**2)) * (t / r) ** 3


# ---- electrical values ---------------------------------------------------------------
def dc_resistance(length):
    return RHO_20 * length / A_CU


def layer_capacitance(n, area, gap, eps_r):
    """Capacitance (F) seen between the ends of n layers wound to and fro. Two neighbours
    differ by 0 at one end and by 2/n of the voltage at the other."""
    one = 8.854e-12 * eps_r * area / gap
    return one * (n - 1) * (2 / n) ** 2 / 3


def shorted(k2, x):
    """One shorted turn at x times its corner frequency: share of the inductance that is
    lost, and the number of cycles after which the swing has fallen to 1/e."""
    drop, loss = k2 * x**2 / (1 + x**2), k2 * x / (1 + x**2)
    return drop, (1 - drop) / loss / math.pi


def loop_inductance(a, wire):
    return 4e-7 * math.pi * a * (math.log(8 * a / wire) - 2)

