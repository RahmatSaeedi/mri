"""Chapter 10: heat, cold and the Boltzmann factor. Run it to write every number and plot:

    python companion/ch10/cold.py

Property data: NIST cryogenic material properties (fits), NIST WebBook (gases, data/*.csv),
NSRDS-NBS 18 (copper, second route), NIST Monograph 177 (resistivity of copper).
"""
from __future__ import annotations

import bisect
import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import constant, publish, read, write_csv, write_output  # noqa: E402

K, NA = constant("boltzmann"), constant("avogadro")
R = K * NA
HBAR, C0 = constant("planck_reduced"), constant("speed_of_light")
SIGMA = math.pi ** 2 * K ** 4 / (60 * HBAR ** 3 * C0 ** 2)
T_ROOM, T_HE, T_N2 = constant("room_temperature"), 4.22381, 77.355
RHO_HE, RHO_N2 = 124.669, 806.084                  # kg/m3, boiling liquids at 101.325 kPa
M_CU = 0.063546                                    # kg/mol
CONDUCTOR = read("ch22", "clinical_conductor_mass")
OTHER = read("ch22", "clinical_cold_mass_estimate") - CONDUCTOR
ENERGY = read("ch22", "clinical_energy")
FILL = 1500.0                                      # L, story.md
# cryostat of the exercise (A-203): surfaces and supports
A_SHIELD, A_COLD, T_SHIELD = 21.0, 19.0, 50.0      # m2, m2, K
SUPPORT, SUPPORT_LEN = 14e-4, 0.20                 # m2, m: glass-epoxy, both spans
NECK, NECK_LEN = math.pi * 0.10 * 0.5e-3, 0.30     # m2, m: steel tube 100 mm x 0.5 mm, both spans
FLUX_MLI, P_GAS = 1.0, 1e-4                        # W/m2 (LHC blanket), Pa helium

C_FIT = {
    "copper": [-1.91844, -0.15973, 8.61013, -18.996, 21.9661, -12.7328, 3.54322, -0.3797],
    "steel": [22.0061, -127.5528, 303.647, -381.0098, 274.0328, -112.9212, 24.7593, -2.239153],
    "aluminium": [46.6467, -314.292, 866.662, -1298.3, 1162.27, -637.795, 210.351, -38.3094, 2.96344]}
K_FIT = {
    "steel": [-1.4087, 1.3982, 0.2543, -0.6260, 0.2334, 0.4256, -0.4658, 0.1650, -0.0199],
    "epoxy": [-2.64827, 8.80228, -24.8998, 41.1625, -39.8754, 23.1778, -7.95635, 1.48806, -0.11701],
    "aluminium": [0.07918, 1.0957, -0.07277, 0.08084, 0.02803, -0.09464, 0.04179, -0.00571]}
K_CU = {50: (1.8743, -.41538, -.6018, .13294, .26426, -.0219, -.051276, .0014871, .003723),
        100: (2.2154, -.47461, -.88068, .13871, .29505, -.02043, -.04831, .001281, .003207),
        300: (1.357, .3981, 2.669, -.1346, -.6683, .01342, .05773, .0002147, 0.0)}
CONTRACTION = {"steel": 300.04e-5, "aluminium": 415.45e-5, "epoxy": 246.9e-5 - (.2064 * 4.2 + .003072 * 4.2 ** 2) * 1e-5}
CU_EXPANSION = [-17.9081289, 67.131914, -118.809316, 109.9845997, -53.8696089, 13.30247491, -1.30843441]


def fit(coefficients, T):
    """NIST fit: log10(y) is a polynomial of log10(T)."""
    x = math.log10(T)
    return 10 ** sum(a * x ** n for n, a in enumerate(coefficients))


def integral(f, a, b, n=4000):
    """Trapezoid rule on points with a constant ratio (fine steps where T is small)."""
    q = (b / a) ** (1 / n)
    t = [a * q ** k for k in range(n + 1)]
    return sum((f(u) + f(v)) / 2 * (v - u) for u, v in zip(t, t[1:]))


# [start: cooling]
def coolant_mass(heat_capacity, gas, latent, T_hot, T_cold, share=1.0):
    """kg of liquid for a body (J/K) of one temperature; the gas takes up
    `share` of the heat it would need to reach the metal's temperature."""
    def per_kelvin(T):
        return heat_capacity(T) / (latent + share * gas(T))
    return integral(per_kelvin, T_cold, T_hot)
# [end: cooling]


def ideal_mass(heat_capacity, gas, latent, T_hot, T_cold):
    """Lower limit: all gas leaves at the starting temperature of the metal."""
    return integral(heat_capacity, T_cold, T_hot) / (latent + gas(T_hot))


def block_mass(n, T_hot, dm=0.02, done=0.99):
    """Cold mass cut into n equal blocks in series: the coolant enters at block 1 and
    leaves each block at the temperature of that block. kg until `done` of the heat is out."""
    cap = [capacity(T_HE + .05 * k) / n for k in range(int((T_hot - T_HE) / .05) + 2)]
    temps, m, heat_out = [T_hot] * n, 0.0, 0.0
    goal = done * stored(T_HE, T_hot)
    while heat_out < goal:
        h = -L_HE
        for i in range(n):
            q = dm * (gas_he(temps[i]) - h)
            c = cap[int((temps[i] - T_HE) / .05)]
            q = max(0.0, min(q, c * (temps[i] - T_HE - 1e-3)))
            h += q / dm
            temps[i] -= q / c
            heat_out += q
        m += dm
    return m


def table(name):
    with open(os.path.join(HERE, "data", name), encoding="utf-8") as fh:
        return [[float(x) for x in row] for row in list(csv.reader(fh))[1:]]


def interpolator(rows, col, scale=1.0, zero=0.0):
    xs, ys = [r[0] for r in rows], [(r[col] - zero) * scale for r in rows]

    def f(T):
        i = min(max(bisect.bisect(xs, T), 1), len(xs) - 1)
        return ys[i - 1] + (ys[i] - ys[i - 1]) * (T - xs[i - 1]) / (xs[i] - xs[i - 1])
    return f


HE_ROWS, N2_ROWS, CU_ROWS = table("helium_vapour.csv"), table("nitrogen_vapour.csv"), table("copper_nsrds18.csv")
L_HE = HE_ROWS[0][1] * 1e3                         # liquid enthalpy is 0 at the boiling point
L_N2 = (N2_ROWS[0][1] + 122.018) * 1e3
gas_he = interpolator(HE_ROWS, 1, 1e3, HE_ROWS[0][1])
gas_n2 = interpolator(N2_ROWS, 1, 1e3, N2_ROWS[0][1])


def heat(metal, a, b):
    return integral(lambda T: fit(C_FIT[metal], T), a, b)


def capacity(T):
    """J/K of the cold mass: conductor taken as copper, the rest as stainless steel."""
    return CONDUCTOR * fit(C_FIT["copper"], T) + OTHER * fit(C_FIT["steel"], T)


def stored(a, b):
    return integral(capacity, a, b)


def end_temperature(energy, start=T_HE):
    a, b = start, 300.0
    for _ in range(50):
        m = (a + b) / 2
        a, b = (m, b) if stored(start, m) < energy else (a, m)
    return a


def k_copper(rrr, T):
    a, b, c, d, e, f, g, h, i = K_CU[rrr]
    s = math.sqrt(T)
    return 10 ** ((a + c * s + e * T + g * s ** 3 + i * T * T) / (1 + b * s + d * T + f * s ** 3 + h * T * T))


def resistivity(T, rrr):
    """Copper, NIST Monograph 177, equation 8-1; rrr = rho(273 K)/rho(4 K)."""
    r0 = 15.53e-9 / rrr
    ri = 1.171e-17 * T ** 4.49 / (1 + 1.171e-17 * 3.841e10 * T ** (4.49 - 1.14) * math.exp(-(50 / T) ** 6.428))
    return r0 + ri + 0.4531 * ri * r0 / (ri + r0)


def contraction_copper(T=4.2):
    return integral(lambda t: fit(CU_EXPANSION, t) * 1e-6, T, 293.0)


def einstein(x):
    """Heat capacity of an oscillator in units of k; x = h f / (k T)."""
    return x * x * math.exp(-x) / (1 - math.exp(-x)) ** 2 if x < 500 else 0.0


def debye(t, n=2000):
    """Heat capacity per atom in units of 3k; t = T / Debye temperature."""
    top = 1 / t
    h = top / n
    g = lambda x: 0.0 if x == 0 else x ** 2 * einstein(x)  # noqa: E731
    s = sum(g(k * h) + 4 * g((k + .5) * h) + g((k + 1) * h) for k in range(n)) * h / 6
    return 3 * t ** 3 * s


def carnot(T, T0=T_ROOM):
    return (T0 - T) / T


def effective(e1, e2):
    return 1 / (1 / e1 + 1 / e2 - 1)


def radiation(area, e, hot, cold):
    return SIGMA * area * e * (hot ** 4 - cold ** 4)


def solve(f, a, b):
    for _ in range(80):
        m = (a + b) / 2
        a, b = (m, b) if f(a) * f(m) > 0 else (a, m)
    return a


def budget():
    """W at the shield and at the cold mass."""
    ik = lambda m, a, b: integral(lambda T: fit(K_FIT[m], T), a, b)  # noqa: E731
    alpha = 1 / (1 / 0.45 + 1 / 1.0 - 1)            # helium, about 50 K and 4 K, equal areas
    return {"radiation": (FLUX_MLI * A_SHIELD, radiation(A_COLD, effective(0.10, 0.06), T_SHIELD, 4.2)),
            "supports": (SUPPORT / SUPPORT_LEN * ik("epoxy", T_SHIELD, 293), SUPPORT / SUPPORT_LEN * ik("epoxy", 4.2, T_SHIELD)),
            "neck": (NECK / NECK_LEN * ik("steel", T_SHIELD, 293), NECK / NECK_LEN * ik("steel", 4.2, T_SHIELD)),
            "gas": (0.0, alpha * 2.13 * P_GAS * (T_SHIELD - 4.2) * A_COLD)}


def litres_he(kg):
    return kg / RHO_HE * 1e3


# ---- studio: receive coil of the bench scanner, warm or cold --------------------------------
F_BENCH = constant("proton_gyromagnetic_ratio") / (2 * math.pi) * constant("bench_field")
MU0 = constant("vacuum_permeability")


def coil(a, T, sample=0.0, t_amp=30.0, rw=1e-3, sigma=0.5):
    """One-turn copper loop: resistance, noise, relative SNR at its centre, Q, bandwidth."""
    w = 2 * math.pi * F_BENCH
    rho = resistivity(T, 100)
    r = a / rw * math.sqrt(w * MU0 * rho / 2)
    b = MU0 / (2 * a)
    rs = 2 * math.pi * sigma * (w * b) ** 2 * sample ** 5 / 15
    noise = r * (T + t_amp) + rs * (T_ROOM + t_amp)
    ind = MU0 * a * (math.log(8 * a / rw) - 2)
    return {"R": r, "Rs": rs, "noise": noise, "snr": b / math.sqrt(noise), "Q": w * ind / (r + rs),
            "width": F_BENCH / (w * ind / (r + rs)), "delta": math.sqrt(2 * rho / (w * MU0)), "rho": rho}


def main() -> None:
    save = lambda name, lines: write_output(__file__, name, lines)  # noqa: E731
    cu, st = (lambda T: fit(C_FIT["copper"], T)), (lambda T: fit(C_FIT["steel"], T))
    room = (CONDUCTOR * cu(T_ROOM) + OTHER * st(T_ROOM)) * (T_ROOM - T_HE)
    latent_l = L_HE * RHO_HE / 1e3
    total, low = stored(T_HE, T_ROOM), stored(T_HE, T_N2)

    save("a_heat", [
        f"conductor {CONDUCTOR:.0f} kg, other {OTHER:.0f} kg; c at 293 K: copper {cu(T_ROOM):.1f}, steel {st(T_ROOM):.1f} J/(kg K)",
        f"constant heat capacity: {room / 1e6:.1f} MJ; latent {latent_l:.1f} J/L; {room / latent_l:.0f} L",
        f"  copper part {CONDUCTOR * cu(T_ROOM) * (T_ROOM - T_HE) / 1e6:.1f}, steel part {OTHER * st(T_ROOM) * (T_ROOM - T_HE) / 1e6:.1f} MJ",
        f"stored magnetic energy {ENERGY / 1e6:.2f} MJ, share {ENERGY / total:.4f} of the true heat"])

    n2 = L_N2 * 0.0280134 / R
    lines = [f"evaporation of nitrogen: {L_N2 / 1e3:.2f} kJ/kg, energy per molecule / k = {n2:.0f} K"]
    for T in (70.0, 63.15, 50, 20, 4.2):
        x = n2 * (1 / T - 1 / T_N2)
        lines.append(f"  {T:6.2f} K: exponent {x:8.2f}, pressure {101.325 * math.exp(-x):.3e} kPa")
    lines.append("two levels: gap/kT, ratio of populations, share in the upper level")
    lines += [f"  {x:5.1f} {math.exp(-x):.4e} {1 / (1 + math.exp(x)):.4e}" for x in (0.1, 1, 2, 5, 10)]
    lines.append("oscillator: x = hf/kT, mean energy/kT, heat capacity/k")
    lines += [f"  {x:5.1f} {x / math.expm1(x):.4f} {einstein(x):.4f}" for x in (0.1, 0.5, 1, 2, 5, 10)]
    lines.append(f"proton at 3 T, 310 K: hf/kT = {HBAR * constant('proton_gyromagnetic_ratio') * 3 / K / 310:.2e}")
    save("b_boltzmann", lines)

    lines = [f"3R = {3 * R:.2f} J/(mol K) = {3 * R / M_CU:.1f} J/(kg K) for copper",
             "T (K)  c copper   c steel   c aluminium   heat from 4.2 K: copper  steel (J/kg)"]
    for T in (4.2, 6, 8, 10, 20, 40, T_N2, 150, T_ROOM):
        lines.append(f"{T:6.1f} {cu(T):9.4f} {st(T):9.3f} {fit(C_FIT['aluminium'], T):9.3f} {heat('copper', T_HE - .0238, T) if T > 4.3 else 0:12.2f} {heat('steel', T_HE - .0238, T) if T > 4.3 else 0:12.1f}")
    lines.append(f"cold mass {T_HE:.2f} to 293 K: {total / 1e6:.1f} MJ; below 77.36 K {low / 1e6:.2f} MJ = {low / total:.4f}; latent only {total / latent_l:.0f} L")
    lines.append(f"stored energy spread over the whole cold mass: {end_temperature(ENERGY):.1f} K; after boiling 1500 L: {end_temperature(ENERGY - FILL * latent_l):.1f} K")
    ge, th = 0.695e-3, 344.5
    for T in (1, 4, 4.2, 10):
        e, d = ge * T / M_CU, 12 * math.pi ** 4 / 5 * R * (T / th) ** 3 / M_CU
        lines.append(f"  electrons {e:.4f} + lattice {d:.4f} = {e + d:.4f} J/(kg K) at {T} K")
    lines.append(f"  equal at {math.sqrt(ge / (12 * math.pi ** 4 / 5 * R / th ** 3)):.2f} K")
    h18 = interpolator(CU_ROWS, 2, 1 / M_CU)
    lines.append(f"second route NSRDS 18: copper 77.36 to 293 K {(h18(T_ROOM) - h18(T_N2)) / 1e3:.2f} (fit {heat('copper', T_N2, T_ROOM) / 1e3:.2f}); below {h18(T_N2) / 1e3:.3f} (fit {heat('copper', 4.2, T_N2) / 1e3:.3f}) kJ/kg")
    lines.append(f"1 J/kg from 4.2 K: copper reaches {solve(lambda T: heat('copper', 4.2, T) - 1.0, 4.3, 30):.2f} K (fit), {solve(lambda T: h18(T) - h18(4.2) - 1.0, 4.3, 30):.2f} K (NSRDS)")
    wire = (8 * 6.14 + 46.7) / 9
    lines.append(f"wire 8:1, 4.2 to 7.5 K: {wire:.1f} mJ/cm3; 1 cm of our wire {wire * 4.785e-2:.3f} mJ; copper at 293 K, 3.3 K: {8.96 * cu(T_ROOM) / 1e3 * 3.3:.1f} J/cm3; same energy gives {wire / 1e3 / (8.96 * cu(T_ROOM) / 1e3) * 1e3:.2f} mK")
    ts = read("ch22", "clinical_sharing_temperature")
    wire2 = (8 * 8.96e3 * heat("copper", 4.2, ts) * 1e-3 + 46.7 * (ts ** 4 - 4.2 ** 4) / (7.5 ** 4 - 4.2 ** 4)) / 9
    lines.append(f"to {ts:.2f} K (sharing temperature of ch 22), alloy scaled with T^4: {wire2:.1f} mJ/cm3, 1 cm of our wire {wire2 * 4.785e-2:.2f} mJ")
    save("c_capacity", lines)
    write_csv("ch10-capacity.csv", ("t", "cu", "ss", "d", "e"),
              [(T, cu(T), st(T), 3 * R / M_CU * debye(T / th), 3 * R / M_CU * einstein(0.7 * th / T)) for T in (4 * (300 / 4) ** (k / 80) for k in range(81))])
    top = 300.0

    def rho_gas(rows, T):
        return interpolator(rows, 2)(T)
    save("d_helium", [
        f"latent {L_HE / 1e3:.2f} kJ/kg, {latent_l:.0f} J/L; 1 W boils {3600 / latent_l:.3f} L/h, {86400 / latent_l:.1f} L/day",
        f"gas 4.22 to 77.36 K: {gas_he(T_N2) / 1e3:.1f} kJ/kg; to 293 K: {gas_he(T_ROOM) / 1e3:.1f} kJ/kg, {gas_he(T_ROOM) / L_HE:.1f} times the latent heat, {(gas_he(T_ROOM) + L_HE) * RHO_HE / 1e6:.1f} kJ/L in all",
        f"density at 293 K {rho_gas(HE_ROWS, 293):.4f}, 77 K {rho_gas(HE_ROWS, 77.36):.4f} kg/m3: 1 L gives {RHO_HE / rho_gas(HE_ROWS, 293):.0f} L at 293 K, {RHO_HE / rho_gas(HE_ROWS, 77.36):.0f} L at 77 K, {RHO_HE / HE_ROWS[0][2]:.2f} L as cold vapour (101.325 kPa)",
        f"1500 L: {1.5 * RHO_HE / rho_gas(HE_ROWS, 293):.0f} m3 at 293 K; {FILL * RHO_HE / 1e3:.0f} kg",
        f"nitrogen: latent {L_N2 / 1e3:.1f} kJ/kg, {L_N2 * RHO_N2 / 1e6:.1f} kJ/L; gas to 293 K {gas_n2(T_ROOM) / 1e3:.1f} kJ/kg",
        f"1 kg copper, small step at 293 K: latent alone {cu(293) / latent_l * 1e3:.1f} mL/K; all of the gas {cu(293) / ((L_HE + gas_he(293)) * RHO_HE / 1e3) * 1e3:.3f} mL/K; ratio {1 + gas_he(293) / L_HE:.1f}",
        *[f"  gas at {T} K takes up {gas_he(T) / L_HE:.1f} times the latent heat" for T in (10, 20, 50, 77.36, 150, 293)]])

    s18 = interpolator(CU_ROWS, 3, 1 / M_CU)
    ideal = lambda a, b: integral(lambda T: capacity(T) * carnot(T), a, b)  # noqa: E731
    lines = ["least work for 1 J taken up at T and given off at 293 K"]
    lines += [f"  {T:6.1f} K: {carnot(T):.3f}" for T in (4.2, 20, 50, T_N2, 150)]
    w4, w50 = 1.5 * carnot(4.2), 35 * carnot(50)
    lines += [f"cooler 1.5 W at 4.2 K: {w4:.1f} W; 35 W at 50 K: {w50:.1f} W; sum {w4 + w50:.1f} W of 6500 to 7200 W: {(w4 + w50) / 6500:.4f} to {(w4 + w50) / 7200:.4f}",
              f"1 W at 4.2 K at that share: {carnot(4.2) / ((w4 + w50) / 6500):.0f} to {carnot(4.2) / ((w4 + w50) / 7200):.0f} W; if the whole input is charged to the second stage: {6500 / 1.5:.0f} to {7200 / 1.5:.0f} W",
              f"entropy: 1 J from 293 to 4.2 K: {1 / 4.2:.4f} - {1 / 293:.5f} = {1 / 4.2 - 1 / 293:.4f} J/K; times 293 K = {293 * (1 / 4.2 - 1 / 293):.1f} J",
              f"cold mass, ideal work: above 77.36 K {ideal(T_N2, T_ROOM) / 1e6:.1f} MJ, below {ideal(T_HE, T_N2) / 1e6:.1f} MJ ({ideal(T_HE, T_N2) / ideal(T_HE, T_ROOM):.3f}); all heat taken at 4.2 K: {total * carnot(4.2) / 1e6:.0f} MJ, {total * carnot(4.2) / ideal(T_HE, T_ROOM):.1f} times",
              f"copper, second route: T0 dS - dH = {(T_ROOM * (s18(293) - s18(4.22381)) - (interpolator(CU_ROWS, 2, 1 / M_CU)(293) - interpolator(CU_ROWS, 2, 1 / M_CU)(4.22381))) / 1e3:.2f} kJ/kg; integral {integral(lambda T: cu(T) * carnot(T), T_HE, T_ROOM) / 1e3:.2f}"]
    save("e_second_law", lines)
    write_csv("ch10-carnot.csv", ("t", "w"), [(T, carnot(T)) for T in (4.2 * (290 / 4.2) ** (k / 60) for k in range(61))])

    lines = ["k (W/m/K)   steel  epoxy-glass  aluminium  copper RRR 50, 100, 300"]
    for T in (4.2, 20, 50, T_N2, T_ROOM):
        lines.append(f"{T:7.1f} {fit(K_FIT['steel'], T):9.3f} {fit(K_FIT['epoxy'], T):9.3f} {fit(K_FIT['aluminium'], T):9.2f} " + " ".join(f"{k_copper(r, T):7.0f}" for r in (50, 100, 300)))
    for m in ("steel", "epoxy", "aluminium"):
        lines.append(f"integral of k, {m}: " + ", ".join(f"{a}-{b} K {integral(lambda T: fit(K_FIT[m], T), a, b):.1f}" for a, b in ((4.2, 40), (4.2, 50), (50, 293), (4.2, 293))) + " W/m")
    lines.append(f"copper RRR 100: 4.2-50 K {integral(lambda T: k_copper(100, T), 4.2, 50):.0f}, 4.2-293 K {integral(lambda T: k_copper(100, T), 4.2, 293):.0f} W/m")
    lines.append("resistivity of copper (nano-ohm m): " + "; ".join(f"RRR {r}: " + ", ".join(f"{T} K {resistivity(T, r) * 1e9:.3f}" for T in (4.2, 77.36, 273, 293)) for r in (50, 100, 300)))
    lz = resistivity(4.2, 100) * k_copper(100, 4.2) / 4.2
    lines.append(f"Wiedemann-Franz at 4.2 K, RRR 100: L = {lz:.3e}; theory {math.pi ** 2 / 3 * (K / constant('elementary_charge')) ** 2:.3e} W ohm/K2; best lead 293 to 4.2 K {math.sqrt(math.pi ** 2 / 3 * (K / constant('elementary_charge')) ** 2 * (293 ** 2 - 4.2 ** 2)) * 1e3:.1f} mW/A, 50 to 4.2 K {math.sqrt(math.pi ** 2 / 3 * (K / constant('elementary_charge')) ** 2 * (50 ** 2 - 4.2 ** 2)) * 1e3:.2f} mW/A")
    lines.append("contraction 293 to 4.2 K (percent): copper " + f"{contraction_copper() * 100:.3f}, " + ", ".join(f"{m} {v * 100:.3f}" for m, v in CONTRACTION.items()) + f"; winding 1.6 m: {contraction_copper() * 1600:.2f} mm, aluminium shield 1.72 m: {CONTRACTION['aluminium'] * 1720:.2f} mm")
    lines.append(f"supports straight from 293 K: epoxy {SUPPORT / SUPPORT_LEN * integral(lambda T: fit(K_FIT['epoxy'], T), 4.2, 293):.2f} W, steel same section {SUPPORT / SUPPORT_LEN * integral(lambda T: fit(K_FIT['steel'], T), 4.2, 293):.1f} W")
    lines.append(f"section: {CONDUCTOR + OTHER:.0f} kg x 9.81 x 3 / 100 MPa = {(CONDUCTOR + OTHER) * 9.81 * 3 / 100e6 * 1e4:.1f} cm2")
    save("f_conduction", lines)
    write_csv("ch10-conductivity.csv", ("t", "cu50", "cu300", "al", "ss", "ge"),
              [(T, k_copper(50, T), k_copper(300, T), fit(K_FIT["aluminium"], T), fit(K_FIT["steel"], T), fit(K_FIT["epoxy"], T)) for T in (4.2 * (293 / 4.2) ** (k / 60) for k in range(61))])

    b = budget()
    s50, s4 = sum(v[0] for v in b.values()), sum(v[1] for v in b.values())
    lines = [f"sigma {SIGMA:.5e}; black surface at 293 K {SIGMA * 293 ** 4:.1f}, 50 K {SIGMA * 50 ** 4:.4f} W/m2; ratio {(293 / 50) ** 4:.0f}",
             f"effective emissivity 0.10, 0.06: {effective(.1, .06):.4f}; 293 K, bare polished: {radiation(1, effective(.2, .06), 293, 4.2):.1f} W/m2, x {A_COLD:.0f} m2 = {radiation(A_COLD, effective(.2, .06), 293, 4.2):.0f} W = {radiation(A_COLD, effective(.2, .06), 293, 4.2) * 3600 / latent_l:.0f} L/h",
             f"bare shield, no blanket: {radiation(A_SHIELD, effective(.2, .1), 293, 50):.0f} W; 30 floating shields, all emissivity 0.05: {radiation(1, effective(.05, .05), 293, 50) / 31:.3f} W/m2"]
    lines += [f"  {n:10s} shield {v[0]:7.3f} W   cold mass {v[1]:7.4f} W" for n, v in b.items()]
    lines += [f"  sum        shield {s50:7.2f} W   cold mass {s4:7.4f} W", f"cooler off, shield still at 50 K: {s4 * 3600 / latent_l:.2f} L/h, {s4 * 86400 / latent_l:.1f} L/day, {s4 * 86400 / latent_l / FILL * 100:.2f} percent/day, 1500 L last {FILL / (s4 * 86400 / latent_l):.0f} days",
              f"with 50 mW/m2 (LHC, measured) for radiation: {s4 - b['radiation'][1] + .05 * A_COLD:.2f} W",
              f"3 percent a day of 1500 L: {.03 * FILL * latent_l / 86400:.2f} W",
              f"residual helium at 1e-3 Pa: {b['gas'][1] * 10:.2f} W; vacuum lost, 6 kW/m2: {6e3 * A_COLD / 1e3:.0f} kW = {6e3 * A_COLD / latent_l:.0f} L/s"]
    save("g_budget", lines)

    m = {}
    for name, a in (("293", T_ROOM), ("77", T_N2), ("25", 25.0)):
        for eta in (0, .25, .5, .75, 1):
            m[name, eta] = litres_he(coolant_mass(capacity, gas_he, L_HE, a, T_HE, eta))
    lines = ["litres of helium to 4.22 K; share of the gas heat used 0, 0.25, 0.5, 0.75, 1"]
    lines += [f"  from {n} K: " + "  ".join(f"{m[n, e]:9.0f}" for e in (0, .25, .5, .75, 1)) for n in ("293", "77", "25")]
    n2l = [coolant_mass(capacity, gas_n2, L_N2, T_ROOM, T_N2 + 1e-6, e) / RHO_N2 * 1e3 for e in (0, .5, 1)]
    order = (m["77", .5] + FILL) / 0.8
    lines += [f"nitrogen 293 to 77 K: {n2l[0]:.0f}, {n2l[1]:.0f}, {n2l[2]:.0f} L (share 0, 0.5, 1)",
              f"order: ({m['77', .5]:.0f} + 1500) / 0.8 = {order:.0f} L; limits {(m['77', 1] + FILL) / .8:.0f} to {(m['77', 0] + FILL) / .8:.0f} L; from 25 K {(m['25', .5] + FILL) / .8:.0f} L",
              f"leak during two days at 1.3 W: {1.3 * 2 * 86400 / 1e6:.2f} MJ, {1.3 * 2 * 86400 / low * 100:.2f} percent of {low / 1e6:.1f} MJ",
              f"gas circuit: {stored(25, T_ROOM) / 1e6:.0f} MJ in 7 days = {stored(25, T_ROOM) / 7 / 86400:.0f} W; from 25 K {stored(T_HE, 25) / 1e6:.3f} MJ",
              f"small cooler alone, 50 W mean: {total / 50 / 86400:.0f} days",
              f"half of all helium (full use, from 77 K) is spent below {solve(lambda T: litres_he(coolant_mass(capacity, gas_he, L_HE, T, T_HE, 1)) - m['77', 1] / 2, 6, 77):.0f} K",
              f"copper only, L per kg: 293 K {litres_he(coolant_mass(cu, gas_he, L_HE, 293, T_HE, 0)):.2f} / {litres_he(coolant_mass(cu, gas_he, L_HE, 293, T_HE, 1)):.3f}; 77 K {litres_he(coolant_mass(cu, gas_he, L_HE, T_N2, T_HE, 0)):.2f} / {litres_he(coolant_mass(cu, gas_he, L_HE, T_N2, T_HE, 1)):.3f}"]
    c18 = interpolator(CU_ROWS, 1, 1 / M_CU)
    lines.append(f"second route, copper from NSRDS 18: 77 K {litres_he(coolant_mass(c18, gas_he, L_HE, T_N2, T_HE, 0)):.2f} / {litres_he(coolant_mass(c18, gas_he, L_HE, T_N2, T_HE, 1)):.3f}")
    ideal_l = {n: litres_he(ideal_mass(capacity, gas_he, L_HE, a, T_HE)) for n, a in (("293", T_ROOM), ("77", T_N2), ("25", 25.0))}
    lines.append("lower limit, all gas leaves at the starting temperature: " + ", ".join(f"{n} K {v:.0f} L" for n, v in ideal_l.items()))
    lines.append(f"  copper only: 293 K {litres_he(ideal_mass(cu, gas_he, L_HE, 293, T_HE)):.2f}, 77 K {litres_he(ideal_mass(cu, gas_he, L_HE, T_N2, T_HE)):.2f} L/kg; aluminium 1000 kg from 77 K {litres_he(ideal_mass(lambda T: 1000 * fit(C_FIT['aluminium'], T), gas_he, L_HE, T_N2, T_HE)):.0f} L")
    lines.append("blocks in series from 77 K, litres until 99 percent of the heat is out: " + ", ".join(f"{n}: {litres_he(block_mass(n, T_N2)):.0f}" for n in (1, 3, 10, 40)))
    lines.append(f"share of the ideal gas heat used by {m['77', .5]:.0f} L: {(low / (m['77', .5] * RHO_HE / 1e3) - L_HE) / gas_he(T_N2):.2f}; mass +20 percent: {1.2 * m['77', .5]:.0f} L; {m['77', .5] / (CONDUCTOR + OTHER):.2f} L/kg")
    lines.append(f"laboratories: 170/850 = {170 / 850:.2f} L/kg from about 100 K, 300/907 = {300 / 907.2:.2f} L/kg; model at 850 kg from 100 K, share 1: {850 / (CONDUCTOR + OTHER) * litres_he(coolant_mass(capacity, gas_he, L_HE, 100, T_HE, 1)):.0f} L, ideal {850 / (CONDUCTOR + OTHER) * litres_he(ideal_mass(capacity, gas_he, L_HE, 100, T_HE)):.0f} L")
    ladder = [room / latent_l, m["293", 0], m["77", 0], m["77", .5]]
    lines.append("ladder: " + ", ".join(f"{v:.0f}" for v in ladder) + "; factors " + ", ".join(f"{a / b:.2f}" for a, b in zip(ladder, ladder[1:])))
    lines.append(f"leak of two days, evaporation only: {1.3 * 2 * 86400 / latent_l:.0f} L")
    save("h_cooldown", lines)
    write_csv("ch10-litres.csv", ("s", "warm", "cold"), [(e, litres_he(coolant_mass(capacity, gas_he, L_HE, T_ROOM, T_HE, e)), litres_he(coolant_mass(capacity, gas_he, L_HE, T_N2, T_HE, e))) for e in (k / 40 for k in range(41))])

    save("i_statistics", [f"six coins: {[math.comb(6, k) for k in range(7)]}; ln 20 = {math.log(20):.3f}"])

    v = math.sqrt(4 * K * 293 * 50 * 250e3)
    save("j_noise", [f"100 pF at 293 K: {math.sqrt(K * 293 / 100e-12) * 1e6:.2f} uV",
                     f"50 ohm, 293 K, 250 kHz: {v * 1e9:.0f} nV; density {math.sqrt(4 * K * 293 * 50) * 1e9:.3f} nV/sqrt(Hz); at 4 K same R: factor {math.sqrt(293 / 4):.2f}",
                     f"noise factor 0.5 dB: {(10 ** .05 - 1) * 290:.1f} K",
                     f"hf/kT at 127.7 MHz, 293 K: {2 * math.pi * HBAR * 127.7e6 / K / 293:.2e}; at 4 K {2 * math.pi * HBAR * 127.7e6 / K / 4:.2e}",
                     f"coil 0.5 ohm 293 K + body 5 ohm 310 K: {.5 * 293:.0f}, {5 * 310} ; cold 0.2 ohm 77 K: noise ratio {math.sqrt((5 * 310 + .2 * 77) / (5 * 310 + .5 * 293)):.3f}"])

    save("k_below", [f"magnetic cooling, spins only: 4.2 K, 5 T to 0.5 T: {4.2 * 0.1:.2f} K; mu_B 5 T/(k 4.2 K) = {constant('bohr_magneton') * 5 / K / 4.2:.2f}",
                     f"Bose-Einstein temperature of an ideal gas of helium density (146 kg/m3): {2 * math.pi * HBAR ** 2 / (6.6464731e-27 * K) * (146 / 6.6464731e-27 / 2.612375) ** (2 / 3):.2f} K",
                     f"Fermi energy of copper, 8.49e28 m^-3: {HBAR ** 2 / 2 / constant('electron_mass') * (3 * math.pi ** 2 * 8.49e28) ** (2 / 3) / constant('elementary_charge'):.2f} eV, {HBAR ** 2 / 2 / constant('electron_mass') * (3 * math.pi ** 2 * 8.49e28) ** (2 / 3) / K:.0f} K; pi2/2 R/T_F = {math.pi ** 2 / 2 * R / (HBAR ** 2 / 2 / constant('electron_mass') * (3 * math.pi ** 2 * 8.49e28) ** (2 / 3) / K) * 1e3:.3f} mJ/(mol K2)"])

    lines = [f"f {F_BENCH / 1e6:.4f} MHz; rho 293 {resistivity(293, 100) * 1e9:.2f}, 77 {resistivity(T_N2, 100) * 1e9:.3f} nohm m"]
    res = {}
    for name, a, T, s in (("small warm", .012, 293, .010), ("small cold", .020, T_N2, .010), ("large warm", .060, 293, .050), ("large cold", .068, T_N2, .050)):
        c = res[name] = coil(a, T, s)
        lines.append(f"{name}: R {c['R'] * 1e3:.3f} mohm, sample {c['Rs'] * 1e3:.5f} mohm, R(T+30) {c['R'] * (T + 30):.3f}, sample part {c['Rs'] * 323:.4f} ohm K, delta {c['delta'] * 1e6:.1f} um, Q {c['Q']:.0f}, width {c['width'] / 1e3:.2f} kHz")
    for s in ("small", "large"):
        w, c = res[s + " warm"], res[s + " cold"]
        nos = (c["snr"] * math.sqrt(c["noise"])) / (w["snr"] * math.sqrt(w["noise"])) * math.sqrt(w["R"] * 323 / (c["R"] * (T_N2 + 30)))
        lines.append(f"{s}: gain without the sample {nos:.3f}, with it {c['snr'] / w['snr']:.3f}; time factor {(c['snr'] / w['snr']) ** 2:.2f}")
    q = radiation(0.05, 0.8, 293, T_N2)
    lines.append(f"nitrogen: 0.05 m2, emissivity 0.8: {q:.2f} W; with 3 W of supports and leads {q + 3:.2f} W = {(q + 3) * 3600 / (L_N2 * RHO_N2 / 1e3):.3f} L/h; 8 h {(q + 3) * 8 * 3600 / (L_N2 * RHO_N2 / 1e3):.2f} L; gas at 293 K {RHO_N2 / rho_gas(N2_ROWS, 293):.0f} times")
    lines.append(f"large cold, gap 8, 20, 30 mm: " + ", ".join(f"{coil(.060 + g, T_N2, .05)['snr'] / res['large warm']['snr']:.2f}" for g in (.008, .02, .03)))
    warm = res["large warm"]
    gap = solve(lambda g: coil(.060 + g, T_N2, .05)["snr"] / warm["snr"] - 2, .001, .05)
    c = res["large cold"]
    limit = warm["noise"] * (60 / 68) ** 2 / 4
    r_max = (limit - c["Rs"] * 323) / (T_N2 + 30)
    lines.append(f"gain 2: gap {gap * 1e3:.1f} mm; noise limit {limit:.3f}, R {r_max * 1e3:.2f} mohm, lowest Q with the sample {c['Q'] * (c['R'] + c['Rs']) / (r_max + c['Rs']):.1f}, empty {c['Q'] * (c['R'] + c['Rs']) / r_max:.1f}")
    save("s_studio", lines)

    save("x_examples", [
        f"hold time: 1500 L to 500 L at 0.5 W: {1000 * latent_l / .5 / 86400:.0f} days; at 1.3 W {1000 * latent_l / 1.3 / 86400:.0f} days",
        f"1 L helium against 1 L nitrogen, latent: {L_N2 * RHO_N2 / L_HE / RHO_HE:.1f}",
        f"stored energy: {ENERGY / latent_l:.0f} L; 1500 L take {FILL * latent_l / 1e6:.2f} MJ",
        f"HTS stage at 20 K: 5 W ideal {5 * carnot(20):.0f} W, at 4 percent {5 * carnot(20) / .04:.0f} W; 1 W at 4.2, 20, 77 K at 4 percent: {carnot(4.2) / .04:.0f}, {carnot(20) / .04:.0f}, {carnot(T_N2) / .04:.0f} W",
        f"water: 2 kW, 10 K: {2000 / 4180 / 10 * 60:.2f} L/min",
        f"steel support for 4714 kg at 3 g and 150 MPa: {4714 * 9.81 * 3 / 150e6 * 1e4:.2f} cm2, 0.2 m from 50 K: {4714 * 9.81 * 3 / 150e6 / .2 * integral(lambda T: fit(K_FIT['steel'], T), 4.2, 50):.3f} W; epoxy at 100 MPa {4714 * 9.81 * 3 / 100e6 / .2 * integral(lambda T: fit(K_FIT['epoxy'], T), 4.2, 50):.3f} W",
        f"aluminium cold mass 1000 kg: {integral(lambda T: 1000 * fit(C_FIT['aluminium'], T), T_HE, 293) / 1e6:.1f} MJ; from 77: {integral(lambda T: 1000 * fit(C_FIT['aluminium'], T), T_HE, T_N2) / 1e6:.2f} MJ; helium from 77 K: {litres_he(coolant_mass(lambda T: 1000 * fit(C_FIT['aluminium'], T), gas_he, L_HE, T_N2, T_HE, 0)):.0f} / {litres_he(coolant_mass(lambda T: 1000 * fit(C_FIT['aluminium'], T), gas_he, L_HE, T_N2, T_HE, 1)):.0f} L"])

    today = "2026-12-24"
    note = lambda v, u, n: {"value": float(f"{v:.4g}"), "unit": u, "note": n, "tag": "computed", "source": "companion/ch10/cold.py", "retrieved": today}  # noqa: E731
    publish("ch10", {
        "cold_mass_heat_293_to_4K": note(total, "J", "heat removed from the clinical cold mass (rough 4714 kg), 293 to 4.22 K, NIST fits"),
        "cold_mass_heat_below_77K": note(low, "J", "part of it below 77.36 K"),
        "cooldown_helium_from_77K_half_gas": note(m["77", .5], "L", "liquid helium, half of the heat of the cold gas used (assumed)"),
        "cooldown_helium_from_77K_lower_limit": note(ideal_l["77"], "L", "all gas leaves at 77 K to the end; not reachable in practice"),
        "cooldown_helium_from_77K_upper_limit": note(m["77", 0], "L", "evaporation only"),
        "boil_off_without_cooler": note(.03 * FILL, "L/day", "3 percent of 1500 L a day, maker's article (gratz2021helium)"),
        "vacuum_loss_heat_flux": {"value": 6000.0, "unit": "W/m2", "note": "air into the vacuum, ten layers of insulation", "tag": "document", "source": "parma2015cryostat", "retrieved": today},
        "cryostat_load_4K": note(s4, "W", "simple budget at 4.2 K, assumed surfaces and supports, shield at 50 K"),
        "cryostat_load_shield": note(s50, "W", "simple budget of the shield at 50 K, LHC blanket value 1 W/m2")})


if __name__ == "__main__":
    main()
