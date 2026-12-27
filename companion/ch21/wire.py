"""Chapter 21: what a superconducting wire can carry, and what it loses.
Run it to write every number and every plot of the chapter:

    python companion/ch21/wire.py

Ask it about one wire (NbTi, Nb3Sn, REBCO, Bi-2212, Bi-2223, MgB2):

    python companion/ch21/wire.py NbTi --field 5.12 --temperature 4.2 --current 500
"""
from __future__ import annotations

import argparse
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import constant, publish, read, write_csv, write_output  # noqa: E402
from ch10.cold import C_FIT, L_HE, RHO_HE, fit, integral  # noqa: E402

MU0 = 4e-7 * math.pi
PHI0 = 2 * math.pi * constant("planck_reduced") / (2 * constant("elementary_charge"))
T_BATH = 4.2
YEAR = 365.25 * 86400

# the magnet of chapter 22
I0 = read("ch22", "clinical_current")
L_MAG = read("ch22", "clinical_inductance")
B_PEAK = read("ch22", "clinical_peak_field")
LENGTH = read("ch22", "clinical_conductor_length")
METAL = read("ch22", "clinical_conductor_metal_area")
RATIO = read("ch22", "clinical_copper_ratio")
A_SC, A_CU = METAL / (1 + RATIO), METAL * RATIO / (1 + RATIO)

# assumptions of this chapter
FILAMENT = 60e-6            # m      (A-420) inside the range 55-130 um of published MRI wires
PITCH = 0.050               # m      (A-420) inside the limit of 100 mm (Parizh 2017)
N_INDEX = 40                #        (A-420) "typically above 40" for NbTi below 7 T (Parizh 2017)
E_C = 1e-5                  # V/m    0.1 uV/cm, usual criterion for NbTi
RHO_5T = 3.4e-10            # ohm m  copper at 4.2 K and 5 T (Bottura 2014)
H_FILM = 600.0              # W/(m2 K) lowest value for boiling helium (Bottura 2014)
RAMP = 3600.0               # s      (A-421)
DRIFT = 0.1e-6 / 3600       # 1/s    limit of chapter 20

# whole-wire critical current density at 4.2 K, A/mm2: National High Magnetic Field Laboratory,
# plot data of 2018; for a tape the field is perpendicular to it, except the row "parallel"
JE_42K = {
    "NbTi 4.2 K": {0.61: 5107, 0.95: 4054, 1.34: 3181, 1.68: 2710, 2.23: 2217, 3.18: 1725, 4.15: 1411, 5.12: 1187, 6.1: 918},
    "NbTi 1.9 K": {7: 1430, 8: 1196, 9: 951, 10: 703, 11: 476},
    "NbTi MRI": {8.5: 393, 9: 291, 9.5: 194, 10: 104},
    "Nb3Sn": {12: 1755, 13: 1455, 14: 1191, 15: 958, 16: 758, 20: 268, 22: 119, 24: 28},
    "MgB2": {5: 569, 6: 389, 7: 275, 8: 194, 9: 137, 10: 92, 12: 43, 13.5: 23},
    "Bi-2212": {3: 2188, 5: 1897, 8: 1667, 10: 1559, 12: 1473, 15: 1365},
    "Bi-2223": {3: 555, 4: 536, 5: 519, 6: 509, 8: 491, 10: 477, 13: 455},
    "REBCO": {1: 3665, 1.5: 2920, 2: 2380, 3: 1796, 4: 1448, 5: 1188, 6: 1034, 7: 957, 8: 852, 9: 781, 10: 720,
              12: 626, 14: 563, 16: 517, 18: 470, 20: 433, 24: 391, 28: 344, 31: 322},
    "REBCO parallel": {5: 4600, 10: 4264, 15: 3417, 20: 3086},
}
PRICE = {"NbTi": 1.7, "Nb3Sn": 8.0, "REBCO": 80.0}   # US dollars per kA m at 6 T and 4.2 K, 2021


# [start: critical]
def jc_nbti(b, temp, jc_ref=3.0e9):
    """Critical current density of NbTi (A/m2); jc_ref is its value at 5 T, 4.2 K."""
    t = temp / 9.2
    if t >= 1:
        return 0.0
    bc2 = 14.5 * (1 - t**1.7)
    x = b / bc2
    if x >= 1:
        return 0.0
    return jc_ref * 27.04 / b * x**0.57 * (1 - x)**0.90 * (1 - t**1.7)**2.32
# [end: critical]


def jc_nb3sn(b, temp, strain=0.0):
    """Nb3Sn layer (A/m2), Godeke 2006, one bronze-route wire; strain from its best point."""
    ca1, ca2, e0 = 47.6, 6.4, 0.00273
    esh = ca2 * e0 / math.sqrt(ca1**2 - ca2**2)
    s = (ca1 * (math.hypot(esh, e0) - math.hypot(strain - esh, e0)) - ca2 * strain) / (1 - ca1 * e0) + 1
    t = temp / (16.8 * s ** (1 / 3))
    if t >= 1:
        return 0.0
    h = b / (30.7 * s * (1 - t**1.52))
    if h >= 1:
        return 0.0
    return 46.3e9 / b * s * (1 - t**1.52) * (1 - t**2) * math.sqrt(h) * (1 - h) ** 2


def je_table(name, b):
    """Whole-wire Je (A/m2) from the measured points, straight lines on a log-log plot."""
    pts = sorted(JE_42K[name].items())
    if not pts[0][0] <= b <= pts[-1][0]:
        return None
    for (b1, j1), (b2, j2) in zip(pts, pts[1:]):
        if b <= b2:
            w = math.log(b / b1) / math.log(b2 / b1)
            return 1e6 * j1 * (j2 / j1) ** w


def bisect(f, a, b, n=80):
    fa = f(a)
    for _ in range(n):
        m = (a + b) / 2
        if (f(m) > 0) == (fa > 0):
            a = m
        else:
            b = m
    return (a + b) / 2


# [start: margins]
def operating(current, field, temp, area, jc=jc_nbti):
    """Critical current, fraction on the load line, current-sharing temperature."""
    ic = area * jc(field, temp)
    s = bisect(lambda s: area * jc(s * field, temp) - s * current, 0.01, 50)
    if current >= ic:
        return ic, 1 / s, None
    t_share = bisect(lambda t: area * jc(field, t) - current, temp, 18.0)
    return ic, 1 / s, t_share
# [end: margins]


def tc_nbti(b):
    return 9.2 * (1 - b / 14.5) ** (1 / 1.7)


# ---- heat ---------------------------------------------------------------------
def heat_nbti(a, b):
    """J/m3, scaled with T^4 through 46.7 mJ/cm3 from 4.2 to 7.5 K (chapter 10)."""
    return 46.7e3 * (b**4 - a**4) / (7.5**4 - 4.2**4)


def capacity_nbti(t):
    return 46.7e3 * 4 * t**3 / (7.5**4 - 4.2**4)


def heat_copper(a, b):
    return 8960 * integral(lambda t: fit(C_FIT["copper"], t), a, b)


def heat_wire(a, b):
    return (RATIO * heat_copper(a, b) + heat_nbti(a, b)) / (1 + RATIO)


# [start: jump]
def largest_filament(b, temp):
    """Largest NbTi thickness (m) for which no flux jump can grow without cooling."""
    jc = jc_nbti(b, temp)
    return 2 * math.sqrt(3 * capacity_nbti(temp) * (tc_nbti(b) - temp) / (MU0 * jc**2))
# [end: jump]


def round_factor():
    """Limit of a round filament across the field over the limit of a slab of the same thickness.
    The current density J*sign(x) in the circle is a sum of harmonics 4J/(pi m), m odd. The heat
    released is (dJ/J) times the mean of A*J: mu0 J^2 d^2/pi^2 times the sum of 1/(m^3 (m+2)),
    against mu0 J^2 d^2/12 for the slab."""
    disc = sum(1 / (m**3 * (m + 2)) for m in range(1, 200, 2)) / math.pi**2
    return math.sqrt((1 / 12) / disc)


def stekly(rho, current, copper, wetted, dt, h=H_FILM):
    return rho * current**2 / (copper * wetted * h * dt)


# [start: losses]
def hysteresis(b_end, d, temp, n=4000):
    """Heat (J per m3 of NbTi) in round filaments while the field rises from 0 to b_end."""
    db = b_end / n
    return 2 / (3 * math.pi) * d * sum(jc_nbti((k + 0.5) * db, temp) for k in range(n)) * db


def coupling(rate, pitch, rho_t):
    """Time constant (s) and heating (W per m3 of wire) of the currents between filaments."""
    tau = MU0 / (2 * rho_t) * (pitch / (2 * math.pi)) ** 2
    return tau, 2 * rate**2 * tau / MU0
# [end: losses]


def sheet_magnetization(d, jc, n=400):
    """Second route for the round filament: sum of -x*J over the cross-section (A/m)."""
    r, m = d / 2, 0.0
    h = 2 * r / n
    for i in range(n):
        for k in range(n):
            x, y = -r + (i + .5) * h, -r + (k + .5) * h
            if x * x + y * y < r * r:
                m += abs(x) * jc * h * h
    return m / (math.pi * r * r)


# [start: index]
def allowed_fraction(e_mean, n, e_c=E_C):
    """Largest I/Ic for which the electric field E = Ec (I/Ic)^n stays below e_mean."""
    return (e_mean / e_c) ** (1 / n)
# [end: index]


def main() -> None:
    out = {}
    # ---- a
    r_cu = 1.553e-10 * LENGTH / METAL
    lines = [f"same coil of copper, RRR 100, 4 K: R {r_cu:.2f} ohm, L/R {L_MAG / r_cu:.0f} s, power at {I0:.0f} A {r_cu * I0**2 / 1e3:.0f} kW",
             f"limit of joints: {L_MAG * DRIFT * 1e9:.2f} nohm, L/R {1 / DRIFT / YEAR:.0f} years",
             f"decay time over 100000 years: relative change per hour below {3600 / (1e5 * YEAR):.1e}",
             f"loss per year at 0.1 ppm/h: {1e6 * DRIFT * YEAR:.0f} ppm"]
    write_output(__file__, "a_zero", lines)

    # ---- b
    lines = [f"flux quantum {PHI0:.4e} Wb"]
    for b in (0.05, 1, 3, 5.12):
        lines.append(f"B {b}: vortices per um2 {b / PHI0 * 1e-12:.0f}, spacing {math.sqrt(2 / math.sqrt(3) * PHI0 / b) * 1e9:.1f} nm")
    a5 = math.sqrt(2 / math.sqrt(3) * PHI0 / 5.12)
    lines.append(f"across a filament of 60 um: {FILAMENT / a5:.0f}; in its section {math.pi / 4 * FILAMENT**2 * 5.12 / PHI0:.2e}")
    j5 = jc_nbti(5.12, T_BATH)
    lines += [f"Jc(5.12 T, 4.2 K) {j5 / 1e6:.0f} A/mm2, pinning force {j5 * 5.12 / 1e9:.1f} GN/m3, over weight {j5 * 5.12 / 6100 / 9.81:.2e}",
              f"force on one vortex per metre {j5 * PHI0:.2e} N/m",
              f"vortices moving 1 mm/s at 5.12 T: E {5.12e-3 * 1e3:.2f} mV/m, magnet {5.12e-3 * LENGTH:.0f} V, heat {j5 * 5.12e-3 / 1e6:.1f} MW/m3",
              f"coherence length for 14.5 T: {math.sqrt(PHI0 / (2 * math.pi * 14.5)) * 1e9:.1f} nm"]
    grid = [k * 0.05 for k in range(1, 290)]
    fp = [(b, jc_nbti(b, 4.2) * b / 1e9, jc_nbti(b, 4.2) / 1e6) for b in grid if jc_nbti(b, 4.2) > 0]
    top = max(fp, key=lambda r: r[1])
    bc2 = 14.5 * (1 - (4.2 / 9.2) ** 1.7)
    lines.append(f"largest pinning force {top[1]:.1f} GN/m3 at {top[0]:.2f} T = {top[0] / bc2:.2f} Bc2 (alpha/(alpha+beta) = {0.57 / 1.47:.2f}); Bc2(4.2) {bc2:.2f} T")
    write_output(__file__, "b_vortex", lines)

    # ---- c
    ic, frac, ts = operating(I0, B_PEAK, T_BATH, A_SC)
    lines = [f"A_sc {A_SC * 1e6:.4f} mm2, A_cu {A_CU * 1e6:.3f} mm2, wire J {I0 / METAL / 1e6:.1f}, Je at Ic {ic / METAL / 1e6:.0f} A/mm2",
             f"Tc(5.12 T) {tc_nbti(B_PEAK):.2f} K",
             f"Ic {ic:.0f} A, I/Ic {I0 / ic:.3f}, load line {frac:.4f} meets {I0 / frac:.0f} A at {B_PEAK / frac:.2f} T, T_share {ts:.3f} K, margin {ts - T_BATH:.2f} K"]
    t = T_BATH / 9.2
    lines += [f"steps: t {t:.4f}, t^1.7 {t**1.7:.4f}, Bc2 {bc2:.3f}, x {B_PEAK / bc2:.4f}, x^.57 {(B_PEAK / bc2)**.57:.4f}, (1-x)^.9 {(1 - B_PEAK / bc2)**.9:.4f}, last {(1 - t**1.7)**2.32:.4f}, C0/B {27.04 / B_PEAK:.4f}"]
    for ref in (2500e6, 3000e6):
        r = operating(I0, B_PEAK, T_BATH, A_SC, lambda b, T, ref=ref: jc_nbti(b, T, ref))
        lines.append(f"Jc_ref {ref / 1e6:.0f}: Ic {r[0]:.0f}, load line {r[1]:.3f}, margin {r[2] - T_BATH:.2f} K")
    slope = B_PEAK / I0
    for amp in (700, 750):
        lines.append(f"load line by trial: {amp} A, {slope * amp:.2f} T, Ic {A_SC * jc_nbti(slope * amp, 4.2):.0f} A")
    for T in (4.2, 1.9):
        b = 14.5 * (1 - (T / 9.2) ** 1.7)
        lines.append(f"largest field at 70 % of the load line, {T} K: 0.7 x {b:.2f} = {0.7 * b:.2f} T")
    lines.append("T (K): Ic at 5.12 T, load line")
    for temp in (4.2, 4.5, 5.0, 5.5, 6.0, 6.5):
        r = operating(I0, B_PEAK, temp, A_SC)
        lines.append(f"  {temp}: {r[0]:.0f} A, {r[1]:.3f}")
    lines.append("Jc (A/mm2) rows T = 2, 4.2, 6, 8 K; columns B = 1, 3, 5, 7, 9, 11 T")
    for temp in (2, 4.2, 6, 8):
        lines.append(f"  {temp}: " + " ".join(f"{jc_nbti(b, temp) / 1e6:.0f}" for b in (1, 3, 5, 7, 9, 11)))
    lines.append("magnet of the same shape at another centre field (same turns and wire): load line, margin")
    for b0 in (1.5, 3.0, 4.0, 4.4, 4.5, 5.0, 7.0):
        r = operating(I0 * b0 / 3, B_PEAK * b0 / 3, 4.2, A_SC)
        lines.append(f"  {b0} T: peak {B_PEAK * b0 / 3:.2f} T, {r[1]:.3f}, " + (f"{r[2] - 4.2:.2f} K" if r[2] else "none"))
    write_output(__file__, "c_surface", lines)
    write_csv("ch21-surface.csv", ("b", "t2", "t4", "t6", "t8"),
              [(b, *(jc_nbti(b, T) / 1e6 for T in (2, 4.2, 6, 8))) for b in [k * 0.1 for k in range(5, 131)]])
    write_csv("ch21-loadline.csv", ("b", "ic"), [(k * 0.05, A_SC * jc_nbti(k * 0.05, 4.2)) for k in range(40, 214)])
    write_csv("ch21-tc.csv", ("t", "bc2"), [(k * 0.1, 14.5 * (1 - (k * 0.1 / 9.2) ** 1.7)) for k in range(0, 93)])

    # ---- d
    lines = ["B (T), Jc (A/mm2), Tc-T (K), limit of filament (um), shielded field at the limit (T)"]
    rows = []
    for b in (0.5, 1, 2, 3, 4, 5, 6, 7, 8):
        lim = largest_filament(b, 4.2)
        rows.append((b, lim * 1e6))
        lines.append(f"  {b}: {jc_nbti(b, 4.2) / 1e6:.0f} {tc_nbti(b) - 4.2:.2f} {lim * 1e6:.0f} {MU0 * jc_nbti(b, 4.2) * lim / 2:.2f}")
    lines.append(f"heat capacity of NbTi at 4.2 K {capacity_nbti(4.2) / 1e3:.2f} kJ/(m3 K) = mJ/(cm3 K)")
    core = math.sqrt(4 * A_SC / math.pi)
    lines.append(f"same area: one core {core * 1e6:.0f} um, or {A_SC / (math.pi / 4 * FILAMENT**2):.0f} filaments of 60 um")
    for b in (1.0, 3.0):                                # at 1 T the field has not reached the middle of the core
        jc, dT = jc_nbti(b, 4.2), 0.1
        for name, d in (("core", core), ("filament", FILAMENT)):
            if name == "core" and MU0 * jc * d / 2 > b:
                lines.append(f"  {b} T, core: field difference {MU0 * jc * d / 2:.2f} T, not fully penetrated")
                continue
            q = MU0 * jc**2 * d**2 / 12 / (tc_nbti(b) - 4.2) * dT
            full = MU0 * jc**2 * d**2 / 24
            end = (4.2**4 + full * (7.5**4 - 4.2**4) / 46.7e3) ** 0.25
            lines.append(f"  {b} T, {name}: Jc {jc / 1e6:.0f}, Tc {tc_nbti(b):.2f} K, field difference {MU0 * jc * d / 2:.2f} T, warm by 0.1 K "
                         f"releases {q:.0f} J/m3, ratio {q / capacity_nbti(4.2) / dT:.2f}; full jump {full / 1e3:.1f} mJ/cm3, ends at {end:.1f} K")
    fr = round_factor()
    lines.append(f"round filament across the field: limit {fr:.2f} times that of the slab: " + ", ".join(f"{b} T {fr * 1e6 * largest_filament(b, 4.2):.0f} um" for b in (0.5, 1, 3)))
    write_output(__file__, "d_jump", lines)
    write_csv("ch21-jump.csv", ("b", "d", "round"), [(k * 0.1, 1e6 * largest_filament(k * 0.1, 4.2), fr * 1e6 * largest_filament(k * 0.1, 4.2)) for k in range(5, 96)])

    # ---- e
    force = I0 * B_PEAK
    hs, tcb = heat_wire(4.2, ts), tc_nbti(B_PEAK)
    rho_wire = RHO_5T * I0**2 / A_CU
    lines = [f"force {force:.0f} N/m; 10 um over 1 cm: {force * 1e-5 * 1e-2 * 1e3:.3f} mJ = {force * 1e-5 / METAL / 1e3:.2f} mJ/cm3",
             f"wire 4.2 to T_share {ts:.2f}: {hs / 1e3:.2f} mJ/cm3, 1 cm {hs * METAL * 1e-2 * 1e3:.3f} mJ, movement {hs * METAL / force * 1e6:.1f} um",
             f"without copper: 4.2 to T_share {heat_nbti(4.2, ts) / 1e3:.1f} mJ/cm3",
             f"copper only {heat_copper(4.2, 7.5) / 1e3:.2f} mJ/cm3 to 7.5 K",
             f"copper: J {I0 / A_CU / 1e6:.1f} A/mm2, R {RHO_5T / A_CU * 1e3:.4f} mohm/m, {rho_wire:.1f} W/m",
             f"surface of the bare wire {2 * (2.90 + 1.65):.2f} mm; flux if all wetted {rho_wire / 9.1e-3:.0f} W/m2",
             f"cooling by film boiling to Tc({B_PEAK}) = {tcb:.2f}: {H_FILM * 9.1e-3 * (tcb - 4.2):.1f} W/m; alpha {stekly(RHO_5T, I0, A_CU, 9.1e-3, tcb - 4.2):.2f}",
             f"BEBC: alpha {stekly(RHO_5T, 5700, 176.5e-6, 0.061, 7.4 - 4.2):.2f}",
             f"copper for alpha 1 at the same wetted surface: {A_CU * 1e6 * stekly(RHO_5T, I0, A_CU, 9.1e-3, tcb - 4.2):.2f} mm2"]
    tm = (ts + tcb) / 2
    k_cu = 2.44e-8 * (4.2 + tm) / 2 / RHO_5T
    zone = math.sqrt(2 * k_cu * (tm - 4.2) * A_CU / (RHO_5T * I0**2 / A_CU))
    energy = zone * METAL * heat_wire(4.2, tm)
    lines += [f"smallest zone: T {tm:.2f} K, k {k_cu:.0f} W/mK, length {zone * 1e3:.1f} mm, energy {energy * 1e3:.2f} mJ, movement of the whole zone {energy / force / zone * 1e6:.0f} um"]
    balance = lambda T: RHO_5T * I0 * max(0.0, I0 - A_SC * jc_nbti(B_PEAK, T)) / A_CU - H_FILM * 9.1e-3 * (T - 4.2)
    lines.append(f"heat equals cooling at {bisect(balance, 6.2, 7.1):.2f} K and {bisect(balance, 7.2, 8.4):.2f} K")
    rows = []
    for k in range(0, 91):
        T = 4.2 + 0.05 * k
        icT = A_SC * jc_nbti(B_PEAK, T)
        cu = max(0.0, I0 - icT)
        rows.append((T, min(icT, 1600), I0 - cu, cu, RHO_5T * I0 * cu / A_CU, H_FILM * 9.1e-3 * (T - 4.2)))
    write_csv("ch21-sharing.csv", ("t", "ic", "isc", "icu", "heat", "cool"), rows)
    for T in (5.0, 6.5, 7.0):
        icT = A_SC * jc_nbti(B_PEAK, T)
        lines.append(f"T {T}: Ic {icT:.0f} A, copper {max(0, I0 - icT):.0f} A, heat {RHO_5T * I0 * max(0, I0 - icT) / A_CU:.1f} W/m")
    write_output(__file__, "e_copper", lines)

    # ---- f
    rate = B_PEAK / RAMP
    rho_t = 1.553e-10 * (1 - 1 / 9) / (1 + 1 / 9)
    tau, p = coupling(rate, PITCH, rho_t)
    q = hysteresis(B_PEAK, FILAMENT, 4.2)
    mean_j = q / (2 / (3 * math.pi) * FILAMENT * B_PEAK)
    vol_sc, vol = A_SC * LENGTH, METAL * LENGTH
    lhe = L_HE * RHO_HE / 1e3                       # J per litre of boiling helium
    lines = [f"mean Jc over the ramp {mean_j / 1e6:.0f} A/mm2; saturation magnetization at 1 T {2 / (3 * math.pi) * jc_nbti(1, 4.2) * FILAMENT / 1e3:.1f} kA/m",
             f"hysteresis: {q / 1e3:.0f} kJ/m3 NbTi, {q * A_SC:.3f} J/m, magnet at most {q * vol_sc / 1e3:.1f} kJ, mean {q * vol_sc / RAMP:.1f} W, helium {q * vol_sc / lhe:.1f} L",
             f"one solid core: {hysteresis(B_PEAK, math.sqrt(4 * A_SC / math.pi), 4.2) * vol_sc / 1e3:.0f} kJ",
             f"rate {rate * 1e3:.2f} mT/s, rho_t {rho_t:.2e}, tau {tau:.3f} s, coupling {p:.2f} W/m3, magnet {p * vol:.2f} W, {p * vol * RAMP / 1e3:.2f} kJ",
             f"stored energy {read('ch22', 'clinical_energy') / 1e6:.2f} MJ; share of all losses {(q * vol_sc + p * vol * RAMP) / read('ch22', 'clinical_energy') * 100:.2f} %"]
    heat = (q * vol_sc + p * vol * RAMP) / vol
    lines.append(f"whole heat per volume of wire {heat / 1e3:.1f} mJ/cm3 = {heat / heat_wire(4.2, ts):.1f} times the heat to the sharing temperature")
    lines.append(f"voltage L dI/dt: 1 h {L_MAG * I0 / 3600:.1f} V, 1 min {L_MAG * I0 / 60:.0f} V")
    for pitch in (0.02, 0.05, 0.1, 1.0, 10.0):
        tt, pp = coupling(rate, pitch, rho_t)
        lines.append(f"  pitch {pitch * 1e3:.0f} mm: tau {tt:.3g} s, coupling field {rate * tt * 1e3:.3g} mT")
    for r in (3600, 1800, 600, 60, 20):
        tt, pp = coupling(B_PEAK / r, PITCH, rho_t)
        lines.append(f"  ramp {r} s: hysteresis {q * vol_sc / 1e3:.1f} kJ, coupling {pp * vol * r / 1e3:.1f} kJ")
    wide = 4e-3
    for name, width in (("filament 60 um", FILAMENT), ("tape 4 mm (thin strip: Jc w/4)", 4e-3)):
        lines.append(f"  {name}: magnetization over Jc {width * (2 / (3 * math.pi) if width < 1e-3 else 0.25) * 1e6:.1f} um")
    lines.append(f"tape 4 mm wide in a perpendicular field against a filament of 60 um: {3 * math.pi / 8 * wide / FILAMENT:.0f}")
    write_output(__file__, "f_loss", lines)

    # ---- g
    r_max = 2.5e-9
    e_mean = r_max * I0 / LENGTH
    lines = [f"whole voltage {r_max * I0 * 1e6:.2f} uV, mean field {e_mean:.2e} V/m, below Ec by {E_C / e_mean:.2e}"]
    for n in (10, 15, 20, 30, 40, 60):
        lines.append(f"  n {n}: Ec 1e-5 {allowed_fraction(e_mean, n):.3f}, Ec 1e-4 {allowed_fraction(e_mean, n, 1e-4):.3f}")
    f0 = I0 / ic
    lines.append(f"index needed at our I/Ic: {math.log(E_C / e_mean) / math.log(1 / f0):.1f}")
    lines.append(f"our end coils: I/Ic {f0:.3f}, E {E_C * f0**N_INDEX:.1e} V/m")
    for n in (40, 15):
        lines.append(f"  I/Ic from 0.70 to 0.75, n {n}: voltage times {(0.75 / 0.70)**n:.1f}")
    j_nbti, r_nbti = math.ceil(LENGTH / 3000), 1e-11
    lap = 100e-9 * 1e-4 / (4e-3 * 0.1)
    j_tape = math.ceil(LENGTH / 300)
    for name, n, r in (("NbTi, 3 km", j_nbti, r_nbti), ("tape, 300 m, soldered 100 mm", j_tape, lap)):
        tot = n * r
        lines.append(f"{name}: {n} joints x {r:.1e} = {tot:.2e} ohm, drift {tot / L_MAG * 3600 * 1e6:.3g} ppm/h, heat {tot * I0**2:.3g} W, L/R {L_MAG / tot / 86400:.3g} days")
    write_output(__file__, "g_index", lines)
    write_csv("ch21-index.csv", ("x", "n15", "n40"), [(x / 100, *(E_C * (x / 100) ** n for n in (15, 40))) for x in range(30, 111)])

    # ---- h
    lines = ["Je of the whole wire (A/mm2) at 4.2 K"]
    names = list(JE_42K)
    for b in (3, 5.12, 6, 7, 8, 10, 12, 14, 16, 20):
        lines.append(f"  {b}: " + ", ".join(f"{n} {je_table(n, b) / 1e6:.0f}" for n in names if je_table(n, b)))
    lines.append(f"our wire, critical, whole metal at 5.12 T: {ic / METAL / 1e6:.0f}; with copper 1.65:1 {j5 / 2.65 / 1e6:.0f}")
    ours, low = jc_nbti(5, 4.2) / 9e6, jc_nbti(5, 4.2) / 2.65e6
    lines.append(f"factor of the sheets at 5 T, perpendicular: NbTi 8:1 {ours:.0f}, NbTi 1.65:1 {low:.0f} (x{low / ours:.2f}), tape 2011 1188 (x{1188 / low:.2f}), "
                 f"tape of the sheet 3400 (x{3400 / 1188:.2f}), whole x{3400 / ours:.1f}")
    with_cu = 0.24 + A_CU * 1e6
    lines.append(f"tape of 1360 A with {A_CU * 1e6:.2f} mm2 of copper: whole {with_cu:.2f} mm2, Je {1360 / with_cu:.0f} A/mm2")
    lines.append(f"bronze wire, copper 1:1, at 12 T: {jc_nb3sn(12, 4.2) / 2e6:.0f} A/mm2")
    lines.append("Nb3Sn (Godeke, bronze) at 4.2 K, layer: " + ", ".join(f"{b} T {jc_nb3sn(b, 4.2) / 1e6:.0f}" for b in (5, 7, 12)))
    for e in (-0.0025, 0.0025, 0.005):
        lines.append(f"  strain {e * 100:+.2f} %: at 12 T {jc_nb3sn(12, 4.2, e) / jc_nb3sn(12, 4.2):.2f}, at 5 T {jc_nb3sn(5, 4.2, e) / jc_nb3sn(5, 4.2):.2f}")
    for name, w, th in (("tape", 4.0, 0.1),):
        for T, lo, hi in ((4.2, 1700, 3400), (20, 1000, 1700)):
            lines.append(f"  {name} 4 mm at 5 T perpendicular, {T} K: {lo * .4:.0f} to {hi * .4:.0f} A, whole {lo * .4 / (w * th):.0f} to {hi * .4 / (w * th):.0f} A/mm2")
    lines.append(f"bending: strain of a filament core of 0.8 mm at radius 0.1 m {0.4 / 100 * 100:.2f} %; tape 50 um from the middle at 11 mm radius {0.05 / 11 * 100:.2f} %")
    write_output(__file__, "h_compare", lines)
    grid = [1 * 1.02**k for k in range(0, 174)]
    cols = ("NbTi 4.2 K", "NbTi 1.9 K", "Nb3Sn", "MgB2", "Bi-2212", "Bi-2223", "REBCO", "REBCO parallel")
    write_csv("ch21-je.csv", ("b", "nbti", "nbti2", "nb3sn", "mgb2", "bi2212", "bi2223", "rebco", "par"),
              [(b, *((je_table(c, b) or float("nan")) / 1e6 for c in cols)) for b in grid])

    # ---- i
    klm = LENGTH * I0 / 1e3
    lines = [f"operating {klm / 1e3:.1f} kA km; at 70 % of Ic: {klm / 0.7 / 1e3:.1f} kA km"]
    for m, p6 in PRICE.items():
        lines.append(f"  {m}: {p6 * klm / 0.7 / 1e6:.3f} M$ (70 % at 6 T)")
    lines.append(f"  NbTi, our wire: Ic(6 T) {A_SC * jc_nbti(6, 4.2):.0f} A, {A_SC * jc_nbti(6, 4.2) * LENGTH / 1e3 * 1.7 / 1e6:.3f} M$")
    lines.append(f"  REBCO at the 10 and 30 $/(kA m) targets: {10 * klm / .7 / 1e6:.2f}, {30 * klm / .7 / 1e6:.2f} M$")
    lines.append(f"  NbTi by the 2017 figure, 1 $/(kA m) at 4 T: {A_SC * jc_nbti(4, 4.2) * LENGTH / 1e3 / 1e6:.3f} M$ for our wire")
    lines.append("NbTi: largest field for J_sc = 940 A/mm2 at 70 % of Ic, and Bc2")
    for T in (4.2, 1.9):
        b7 = bisect(lambda b: 0.7 * jc_nbti(b, T) - I0 / A_SC, 1, 14.4 * (1 - (T / 9.2) ** 1.7))
        b3 = bisect(lambda b: 0.7 * jc_nbti(b, T) - 300e6, 1, 14.4 * (1 - (T / 9.2) ** 1.7))
        lines.append(f"  {T} K: {b7:.2f} T; with 300 A/mm2 {b3:.2f} T; Bc2 {14.5 * (1 - (T / 9.2)**1.7):.2f} T")
    cu = 2 * 20e-6 * 4e-3                               # copper of a tape 4 mm wide (A-423)
    lines.append(f"copper in the tape: {I0 / cu / 1e6:.0f} A/mm2, {RHO_5T * I0**2 / cu:.0f} W/m; our wire {RHO_5T * I0**2 / A_CU:.0f} W/m; ratio {A_CU / cu:.0f}")
    lines.append(f"Nb3Sn wire, copper 1:1, critical at 5 T: {jc_nb3sn(5, 4.2) / 2e6:.0f} A/mm2; NbTi 8:1 {jc_nbti(5, 4.2) / 9e6:.0f}, tape of the sheet 3400")
    write_output(__file__, "i_choice", lines)

    def rec(value, unit, note):
        return {"value": value, "unit": unit, "note": note, "tag": "computed", "source": "companion/ch21/wire.py", "retrieved": "2026-12-24"}
    publish("ch21", {
        "wire_filament_diameter": {**rec(FILAMENT, "m", "NbTi filament of the wire of the 3 T magnet"), "tag": "assumed", "source": "A-420"},
        "wire_twist_pitch": {**rec(PITCH, "m", "twist pitch of the wire of the 3 T magnet"), "tag": "assumed", "source": "A-420"},
        "wire_index": {**rec(N_INDEX, "", "index n of the wire of the 3 T magnet"), "tag": "assumed", "source": "A-420"},
        "wire_heat_to_sharing": rec(hs * METAL, "J/m", "heat that takes one metre of bare wire from 4.2 K to the sharing temperature"),
        "wire_smallest_zone_energy": rec(energy, "J", "estimate: energy of the smallest normal zone that grows, no cooling, end coils"),
        "ramp_loss": rec(q * vol_sc + p * vol * RAMP, "J", "upper estimate of hysteresis and coupling heat in one ramp of 1 h, all wire at the peak field"),
    })


def ask(argv) -> None:
    ap = argparse.ArgumentParser(description="critical current, margins and losses of one wire")
    ap.add_argument("wire", choices=["NbTi", "Nb3Sn", "REBCO", "Bi-2212", "Bi-2223", "MgB2"])
    ap.add_argument("--field", type=float, default=B_PEAK, help="T at the wire")
    ap.add_argument("--temperature", type=float, default=T_BATH, help="K")
    ap.add_argument("--current", type=float, default=I0, help="A")
    ap.add_argument("--area", type=float, default=METAL * 1e6, help="whole metal, mm2")
    ap.add_argument("--copper-ratio", type=float, default=RATIO, help="copper to the rest (NbTi, Nb3Sn)")
    ap.add_argument("--filament", type=float, default=FILAMENT * 1e6, help="um")
    ap.add_argument("--ramp", type=float, default=RAMP, help="s from zero to the field")
    a = ap.parse_args(argv)
    area = a.area * 1e-6
    if a.wire in ("NbTi", "Nb3Sn"):
        jc = jc_nbti if a.wire == "NbTi" else jc_nb3sn
        ic, frac, ts = operating(a.current, a.field, a.temperature, area / (1 + a.copper_ratio), jc)
        print(f"Ic {ic:.0f} A, I/Ic {a.current / ic:.2f}, load line {frac:.2f}" if ic else "normal: above the critical surface")
        print(f"temperature margin {ts - a.temperature:.2f} K" if ts else "no temperature margin")
    else:
        if abs(a.temperature - 4.2) > 0.1:
            sys.exit("the measured table holds only 4.2 K for this wire")
        je = je_table(a.wire, a.field)
        if je is None:
            sys.exit("field outside the measured table")
        print(f"Ic {je * area:.0f} A, I/Ic {a.current / je / area:.2f} (field perpendicular to a tape)")
    if a.wire == "NbTi" and ic:
        sc = area / (1 + a.copper_ratio)
        print(f"ramp {a.ramp:.0f} s: hysteresis {hysteresis(a.field, a.filament * 1e-6, a.temperature) * sc:.3f} J per metre of wire")
        tau, p = coupling(a.field / a.ramp, PITCH, 1.553e-10 * a.copper_ratio / (a.copper_ratio + 2))
        print(f"coupling (twist pitch {PITCH * 1e3:.0f} mm) {p * area * a.ramp:.4f} J per metre")


if __name__ == "__main__":
    ask(sys.argv[1:]) if len(sys.argv) > 1 else main()
