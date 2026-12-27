"""Chapter 25: heat budget of the 3 T cryostat, choice of the cooler, hold time.

    python companion/ch25/cryostat.py

Change DESIGN (supports, shield, layers, leads) and read budget, operating point and
boil-off again. Properties of steel, copper and helium come from companion/ch10/cold.py
(NIST), the glass-epoxy bands from the measurement of NBSIR 84-3003.
"""
from __future__ import annotations

import functools
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import publish, read, write_csv, write_output  # noqa: E402
from ch10 import cold as C  # noqa: E402

G, MU0 = 9.80665, 4e-7 * math.pi
DAY = 86400.0
CURRENT = read("ch22", "clinical_current")
COLD_MASS = read("ch22", "clinical_cold_mass_estimate")
SHARING = read("ch22", "clinical_sharing_temperature")
ACCOMMODATION = 0.45                                # helium on warm and cold metal, as in chapter 10
LORENZ = 2.44e-8                                    # W ohm/K2
FILL, USABLE = 1500.0, 1000.0                       # L

# conductivity of two glass-epoxy support bands, NBSIR 84-3003, table 2 (K, W/m/K)
BAND = [(4, .0584), (5, .0814), (6, .0990), (8, .124), (10, .140), (15, .165), (20, .183), (30, .215), (40, .248),
        (50, .285), (60, .318), (80, .388), (100, .454), (150, .600), (200, .719), (300, .890)]
# helium gas at 101 kPa, NIST WebBook (K, W/m/K)
GAS_K = [(4.3, .00915), (9.3, .01609), (19.3, .02563), (49.3, .04626), (99.3, .07337), (149.3, .09663), (199.3, .1177),
         (249.3, .13727), (299.3, .15572)]
# capacity maps at 50 Hz, read from the lines of the maker's drawings:
# rows = heat on stage 2, columns = heat on stage 1, entries (T1, T2) in kelvin
MAPS = {
    "1.5 W": {"q1": (0, 20, 40, 60, 80), "q2": (0, 1.5, 5), "T": (
        ((29.65, 2.52), (38.01, 2.48), (51.02, 2.48), (74.55, 2.50), (111.27, 4.23)),
        ((30.84, 4.38), (39.47, 4.31), (54.38, 4.20), (77.48, 4.14), (111.43, 5.31)),
        ((33.67, 6.61), (42.94, 6.48), (61.11, 6.35), (84.91, 6.33), (114.47, 7.90)))},
    "1.8 W": {"q1": (0, 20, 40, 60, 80), "q2": (0, 1.8, 5), "T": (
        ((32.57, 2.21), (37.47, 2.30), (44.93, 2.30), (57.48, 2.38), (81.60, 2.43)),
        ((33.63, 4.35), (38.96, 4.27), (47.83, 4.35), (61.52, 4.06), (84.26, 4.06)),
        ((34.29, 6.83), (41.33, 6.83), (51.29, 6.27), (67.76, 5.99), (96.22, 6.10)))}}

DESIGN = dict(
    shield=50.0,                  # K
    area_shield=21.0, area_cold=19.0,
    flux_shield=1.0, flux_cold=0.050,               # W/m2, installed blankets of the LHC
    foil=False,                                     # True: clean bare foil on the cold mass, no blanket
    radial_straps=(8, 2.6e-4), axial_straps=(4, 3.7e-4),   # number, m2 each
    warm_span=0.25, cold_span=0.35,                 # m
    neck_area=math.pi * 0.10 * 0.5e-3, neck_bore=math.pi * 0.05 ** 2, neck_span=0.30,
    pressure=1e-4,                                  # Pa, helium
    seam=1e-4,                                      # m2 open to the shield, seen black at 293 K
    wires=(1.0, 0.02),                              # W, assumed
    lead_heat=(0.0, 0.0))                           # W, current leads (removed)


def table_integral(rows, a, b, n=400):
    f = C.interpolator(rows, 1)
    return C.integral(f, a, b, n)


@functools.lru_cache(None)
def band(a, b):
    """Integral of the conductivity of a glass-epoxy band, W/m."""
    return table_integral(BAND, a, b)


@functools.lru_cache(None)
def steel(a, b):
    return C.integral(lambda T: C.fit(C.K_FIT["steel"], T), a, b, 400)


def blanket(layers, hot, cold):
    """W/m2, equation of the LHC shield blanket without seams (Parma 2015)."""
    return (3.741e-9 * (hot ** 4 - cold ** 4) + 1.401e-4 * (hot + cold) / 2 * (hot - cold)) / (layers + 1)


def strap_section(d):
    """Section of all straps, m2."""
    return sum(n * a for n, a in (d["radial_straps"], d["axial_straps"]))


# [start: budget]
def budget(d, off=False, cylinders=1.0):
    """Heat (W) that reaches the shield and the cold mass. off=True: the cooler
    stands still and its two steel cylinders conduct as well."""
    s, h, c = d["shield"], 293.0, 4.2
    warm = strap_section(d) / d["warm_span"]
    cold = strap_section(d) / d["cold_span"]
    # a blanket follows its own equation, a bare foil the fourth power
    flux = C.radiation(1, C.effective(.1, .06), s, c) if d["foil"] else d["flux_cold"] * blanket(10, s, c) / blanket(10, 50, c)
    neck, gas = d["neck_area"] / d["neck_span"], d["neck_bore"] / d["neck_span"]
    rows = {
        "blankets": (d["area_shield"] * d["flux_shield"] * blanket(30, h, s) / blanket(30, h, 50),
                     d["area_cold"] * flux),
        "supports": (warm * band(s, h), cold * band(c, s)),
        "neck tube": (neck * steel(s, h), neck * steel(c, s)),
        "gas in neck": (gas * table_integral(GAS_K, s, h), gas * table_integral(GAS_K, c + .1, s)),
        "residual gas": (0.0, ACCOMMODATION * 2.13 * d["pressure"] * (s - c) * d["area_cold"]),
        "seams": (0.0, d["seam"] * C.SIGMA * h ** 4),
        "wires": d["wires"],
        "leads": d["lead_heat"]}
    if off:
        rows["stopped cooler"] = (cylinders * 2.51e-4 / 0.20 * steel(s, h), cylinders * 1.10e-4 / 0.16 * steel(c, s))
    return rows


def total(rows):
    return tuple(sum(r[k] for r in rows.values()) for k in (0, 1))
# [end: budget]


# [start: cooler]
def stages(name, q1, q2):
    """Temperatures (K) of both stages for the two heat loads (W): bilinear between
    the nodes of the maker's capacity map."""
    m = MAPS[name]
    i = min(max(sum(q1 > v for v in m["q1"]) - 1, 0), len(m["q1"]) - 2)
    j = min(max(sum(q2 > v for v in m["q2"]) - 1, 0), len(m["q2"]) - 2)
    u = (q1 - m["q1"][i]) / (m["q1"][i + 1] - m["q1"][i])
    v = (q2 - m["q2"][j]) / (m["q2"][j + 1] - m["q2"][j])
    return tuple((1 - u) * (1 - v) * m["T"][j][i][k] + u * (1 - v) * m["T"][j][i + 1][k]
                 + (1 - u) * v * m["T"][j + 1][i][k] + u * v * m["T"][j + 1][i + 1][k] for k in (0, 1))


def capacity_at(name, q1, bath=4.2, state=1.0):
    """W that stage 2 takes at `bath`; state = share of the new capacity left."""
    return state * C.solve(lambda q: stages(name, q1 / state, q)[1] - bath, 0.0, 5.0)


def operate(name, d, state=1.0, extra=(0.0, 0.0), link=2.0):
    """Shield temperature at which budget and cooler agree (shield = stage 1 + link)."""
    def gap(s):
        q = total(budget(dict(d, shield=s)))
        return stages(name, (q[0] + extra[0]) / state, (q[1] + extra[1]) / state)[0] + link - s
    s = C.solve(gap, 30.0, 110.0)
    q = total(budget(dict(d, shield=s)))
    q = q[0] + extra[0], q[1] + extra[1]
    return s, q, stages(name, q[0] / state, q[1] / state)[1], capacity_at(name, q[0], 4.2, state)
# [end: cooler]


# [start: hold]
def hold(d, usable, use_of_gas=1.0, shield_mass=170.0, dt=600.0, scan=0.0, cylinders=1.0):
    """Cooler stopped. Heat on the bath makes vapour; the vapour cools the shield on
    its way out. Returns days until `usable` litres are gone and rows (day, shield K,
    W on the bath, litres left). scan: heat of the gradients on the bath, W."""
    s, left, t, rows = d["shield"], usable, 0.0, []
    grid = [40 + 2 * k for k in range(86)]
    loads = [total(budget(dict(d, shield=float(g)), off=True, cylinders=cylinders)) for g in grid]
    curves = [C.interpolator([(g, q[k]) for g, q in zip(grid, loads)], 1) for k in (0, 1)]
    while left > 0:
        warm, cold = curves[0](s), curves[1](s) + scan
        vapour = cold / C.L_HE                                      # kg/s
        rows.append((t / DAY, s, cold, left))
        s += (warm - cold + scan - use_of_gas * vapour * C.gas_he(s)) * dt / (shield_mass * C.fit(C.C_FIT["aluminium"], s))
        left -= vapour / C.RHO_HE * 1e3 * dt
        t += dt
    return t / DAY, rows
# [end: hold]


def lead_curve(current=CURRENT):
    """(length/area in 1/m, W) of one lead, from Q^2 = Qh^2 + 2 I^2 int(k rho dT)."""
    n = 4000
    grid = [4.2 * (700 / 4.2) ** (i / n) for i in range(n + 1)]
    k = [C.k_copper(100, min(T, 300.0)) for T in grid]
    kr = [a * C.resistivity(T, 100) for a, T in zip(k, grid)]
    cum = [0.0]
    for i in range(n):
        cum.append(cum[-1] + (kr[i] + kr[i + 1]) / 2 * (grid[i + 1] - grid[i]))
    top = min(range(n + 1), key=lambda i: abs(grid[i] - 293.0))
    out = []
    for qh in (150, 100, 70, 60, 50, 42, 35, 30, 25, 20, 15, 11, 8, 5, 3, 0.5):            # heat still enters at the warm end
        s = 0.0
        for i in range(top):
            tm, km = (grid[i] + grid[i + 1]) / 2, (k[i] + k[i + 1]) / 2
            c = (cum[i] + cum[i + 1]) / 2
            s += km * (grid[i + 1] - grid[i]) / math.sqrt(qh ** 2 + 2 * current ** 2 * (cum[top] - c))
            del tm
        out.append((s, math.sqrt(qh ** 2 + 2 * current ** 2 * cum[top])))
    for hot in (294, 296, 299, 302, 307, 312, 318, 325, 335, 345, 357, 370, 385, 400):                 # the middle is hotter than the room
        m = min(range(n + 1), key=lambda i: abs(grid[i] - hot))
        s = 0.0
        for i in range(m):
            f = 1 if i < top else 2
            a, b = cum[m] - cum[i], cum[m] - cum[i + 1]
            # integral of dT/sqrt(linear) is exact inside a step
            s += f * (k[i] + k[i + 1]) / 2 * (grid[i + 1] - grid[i]) * 2 / (math.sqrt(a) + math.sqrt(b)) / math.sqrt(2) / current
        out.append((s, current * math.sqrt(2 * cum[m])))
    return out


def lead_minimum(hot, cold):
    return math.sqrt(LORENZ * (hot ** 2 - cold ** 2))               # W/A


def gas_cooled(k_integrand, hot, cold=C.T_HE):
    """W/m of a tube whose own vapour cools it (all evaporation is due to the tube)."""
    return C.integral(lambda T: k_integrand(T) / (1 + C.gas_he(max(T, C.T_HE)) / C.L_HE), cold, hot, 1000)


def straps(g=3.0, allowable=200e6, helium=187.0, per_side=4):
    """Section (m2) of one radial strap at 45 degrees when the four straps of the
    loaded side carry everything."""
    load = g * G * (COLD_MASS + helium)
    pull = load / (per_side * math.cos(math.pi / 4))
    return load, pull, pull / allowable


def strap_shrinkage(cold_span=0.35, warm_span=0.25):
    """m; own contraction of a strap with its intercept at 50 K, G-10 along the
    fibres (NIST fit), linear temperature profile in each span."""
    def dl(T):                                                       # (L_T - L_293)/L_293
        c = (-2.469e2, 2.064e-1, 3.072e-3, -3.226e-6)
        return 1e-5 * sum(k * T ** i for i, k in enumerate(c))
    n = 200
    mean = lambda a, b: sum(dl(a + (b - a) * (i + .5) / n) for i in range(n)) / n  # noqa: E731
    return -(cold_span * mean(4.2, 50) + warm_span * mean(50, 293))


def collapse_short(E, t, D, L):
    """Pa, Windenburg and Trilling 1934, equation 9, Poisson ratio 0.3."""
    return 2.42 * E * (t / D) ** 2.5 / (0.91 ** 0.75 * (L / D - 0.45 * math.sqrt(t / D)))


def collapse_long(E, t, R):
    return E / (4 * 0.91) * (t / R) ** 3


def fmt(rows):
    return [f"{k:15s}{a:9.2f}{b:9.3f}" for k, (a, b) in rows.items()]


def main():
    d = DESIGN
    # supports
    load, pull, area = straps()
    stiff = 8 * 61.7e9 * d["radial_straps"][1] * 0.5 / 0.6
    out = [f"downward load at 3 g {load/1e3:.1f} kN; pull of a strap {pull/1e3:.1f} kN; section {area*1e6:.0f} mm2",
           f"static strength 1333 MPa / 200 MPa = {1333/200:.1f}",
           f"stiffness {stiff/1e6:.0f} MN/m, frequency {math.sqrt(stiff/(COLD_MASS+187))/2/math.pi:.1f} Hz, "
           f"sag {G*(COLD_MASS+187)/stiff*1e3:.2f} mm",
           f"band integral 4.2-50 K {band(4.2,50):.2f}, 50-293 K {band(50,293):.1f}, 4.2-293 K {band(4.2,293):.1f} W/m",
           f"steel  4.2-50 K {steel(4.2,50):.1f}, 50-293 K {steel(50,293):.0f} W/m"]
    axial = load / 2                                                  # two of the four axial straps
    shrink = strap_shrinkage()
    out += [f"axial strap: pull {axial/1e3:.1f} kN, section {axial/200e6*1e6:.0f} mm2, chosen {d['axial_straps'][1]*1e6:.0f} mm2: "
            f"{axial/d['axial_straps'][1]/1e6:.0f} MPa; radial at chosen section {pull/d['radial_straps'][1]/1e6:.0f} MPa",
            f"own contraction of a strap {shrink*1e3:.2f} mm, between fixed ends {shrink/0.6*61.7e3:.0f} MPa; change of stress at 3 g "
            f"with preload {pull/d['radial_straps'][1]/2e6:.0f} MPa up and down"]
    a = a_strap = strap_section(d)
    out.append(f"12 straps, {a*1e4:.1f} cm2: with intercept {a/.25*band(50,293):.2f} W and {a/.35*band(4.2,50):.3f} W; "
               f"without {a/.6*band(4.2,293):.3f} W")
    sa = a * 200 / 150
    out.append(f"304L at 150 MPa: {sa/.25*steel(50,293):.1f} W and {sa/.35*steel(4.2,50):.2f} W")
    write_output(__file__, "a_supports", out)
    rows = []
    for x in [0.02 * k for k in range(1, 50)]:                       # place of the intercept, share of 0.6 m from cold
        rows.append((x, a / (.6 * x) * band(4.2, 50), a / (.6 * (1 - x)) * band(50, 293),
                     68.8 * a / (.6 * x) * band(4.2, 50) + 4.86 * a / (.6 * (1 - x)) * band(50, 293)))
    best = min(rows, key=lambda r: r[3])
    # vessels
    out = ["shell of radius 1.05 m, length 1.80 m, steel 200 GPa",
           "wall mm   long tube kPa   closed ends kPa   factor over 101 kPa"]
    vrows = []
    for t in (3, 4, 5, 6, 8, 10):
        s, l = collapse_short(200e9, t / 1e3, 2.1, 1.8), collapse_long(200e9, t / 1e3, 1.05)
        out.append(f"{t:5d}{l/1e3:15.1f}{s/1e3:17.0f}{s/101325:15.1f}")
    for t in [2 + .25 * k for k in range(41)]:
        vrows.append((t, collapse_long(200e9, t / 1e3, 1.05) / 101325, collapse_short(200e9, t / 1e3, 2.1, 1.8) / 101325))
    write_csv("ch25-buckling.csv", ("t", "long", "short"), vrows)
    ring = math.pi * (1.05 ** 2 - .45 ** 2)
    out += [f"end plate: {ring:.2f} m2, force {ring*101325/1e3:.0f} kN",
            f"bore tube 3 mm: hoop tension {101325*.45/.003/1e6:.1f} MPa; axial {ring*101325/(2*math.pi*.45*.003)/1e6:.1f} MPa if "
            "it carried the whole end force",
            f"classical axial limit {0.605*200e9*.003/.45/1e6:.0f} MPa",
            f"end plate, strip 0.6 m: {math.sqrt(101325*.36/2/150e6)*1e3:.1f} mm clamped, {math.sqrt(.75*101325*.36/150e6)*1e3:.1f} mm hinged",
            f"bore tube pressed inwards: collapse {collapse_short(200e9,.003,.9,1.8)/1e3:.0f} kPa, a third is {collapse_short(200e9,.003,.9,1.8)/3e3:.0f} kPa"]
    write_output(__file__, "b_vessel", out)
    # blankets
    out = [f"30 layers 293-50 K: equation {blanket(30,293,50):.2f}, installed about 1 W/m2",
           f"10 layers 50-4.2 K: equation {blanket(10,50,4.2):.3f}, installed about 0.050 W/m2",
           f"60 layers as bad as 30: contact {(blanket(30,293,50)*61-3.741e-9*(293**4-50**4)):.1f} instead of "
           f"{1.401e-4*343/2*243:.1f} W/m2 before division by the number of layers",
           f"bare pair 0.10/0.06 at 50 K: {C.radiation(1,C.effective(.1,.06),50,4.2)*1e3:.1f} mW/m2",
           f"black opening: {C.SIGMA*293**4:.0f} W/m2 = {C.SIGMA*293**4*.1:.0f} mW per cm2"]
    write_output(__file__, "c_blankets", out)
    write_csv("ch25-layers.csv", ("N", "model", "ideal"),
              [(n, blanket(n, 293, 50), C.SIGMA * .031 * (293 ** 4 - 50 ** 4) / (n + 1)) for n in range(0, 61, 2)])
    # vacuum
    vol = math.pi * ((1.05 ** 2 - .45 ** 2) * 1.8 - (.97 ** 2 - .49 ** 2) * 1.66)
    per = ACCOMMODATION * 2.13 * (50 - 4.2) * d["area_cold"]
    leak = 1e-10                                                    # Pa m3/s = 1e-9 mbar L/s
    out = [f"vacuum space {vol:.2f} m3; gas conduction {per*1e-4:.3f} W at 1e-4 Pa, {per*1e-3:.2f} W at 1e-3 Pa",
           f"leak 1e-10 Pa m3/s: rises by 1e-4 Pa in {vol*1e-4/leak/DAY:.0f} days (gas counted at 293 K), "
           f"{vol*1e-4/leak/DAY*math.sqrt(293/50):.0f} days for the same gauge reading when the gas is at 50 K",
           f"in ten years {leak*3.156e8:.4f} Pa m3 = {leak*3.156e8/(C.K*293):.2e} atoms",
           f"vacuum lost: {6000*d['area_cold']/1e3:.0f} kW, {6000*d['area_cold']/C.L_HE:.1f} kg/s"]
    write_output(__file__, "d_vacuum", out)
    write_csv("ch25-leak.csv", ("day", "p9", "p10", "p11"),
              [(t, *(q * t * DAY / vol for q in (1e-9, 1e-10, 1e-11))) for t in (1, 3, 10, 30, 100, 300, 1000, 3650)])
    # leads
    curve = lead_curve()
    low = min(curve, key=lambda r: r[1])
    out = [f"minimum 293-4.2 K {lead_minimum(293,4.2)*1e3:.1f} mW/A, 50-4.2 K {lead_minimum(50,4.2)*1e3:.2f}, "
           f"293-50 K {lead_minimum(293,50)*1e3:.1f}",
           f"copper RRR 100, 500 A: least {low[1]:.1f} W at length/area {low[0]:.0f} 1/m",
           f"no current, same lead: {C.integral(lambda T: C.k_copper(100,T),4.2,293)/low[0]:.1f} W",
           f"pair gas-cooled 1.1 W/kA each: {2*1.1*.5:.1f} W, {2*1.1*.5/C.L_HE/C.RHO_HE*1e3*3600:.2f} L/h"]
    write_output(__file__, "e_leads", out)
    base = low[0]
    write_csv("ch25-lead.csv", ("x", "on", "off"),
              [(x / base, q, C.integral(lambda T: C.k_copper(100, T), 4.2, 293) / x) for x, q in sorted(curve) if .3 < x / base < 3])
    gc = {"steel": (steel(C.T_HE, 293), gas_cooled(lambda T: C.fit(C.K_FIT["steel"], T), 293))}
    # budget and cooler
    out = ["W at           shield     cold"] + fmt(budget(d)) + [f"{'sum':15s}{total(budget(d))[0]:9.2f}{total(budget(d))[1]:9.3f}", ""]
    for name in MAPS:
        for state in (1.0, 0.855):
            s, q, t2, cap = operate(name, d, state)
            out.append(f"{name}, state {state}: shield {s:.1f} K, loads {q[0]:.1f} / {q[1]:.2f} W, stage 2 {t2:.2f} K, "
                       f"capacity at 4.2 K {cap:.2f} W, margin {cap-q[1]:+.2f}")
    out += ["", f"steel tube 293-4.2 K: {gc['steel'][0]:.0f} W/m, cooled by its own vapour {gc['steel'][1]:.0f} W/m"]
    nk = d["neck_area"] / .6
    out.append(f"neck tube 0.60 m without shield contact: {nk*gc['steel'][0]:.2f} W, with vapour {nk*gc['steel'][1]:.3f} W")
    write_output(__file__, "f_budget", out)
    for name, tag in (("1.5 W", "15"), ("1.8 W", "18")):
        T = MAPS[name]["T"]
        write_csv(f"ch25-map{tag}-cold.csv", [f"{v}{j}" for j in "abc" for v in "xy"],
                  [[T[j][i][k] for j in range(3) for k in (0, 1)] for i in range(5)])
        write_csv(f"ch25-map{tag}-warm.csv", [f"{v}{i}" for i in "abcde" for v in "xy"],
                  [[T[j][i][k] for i in range(5) for k in (0, 1)] for j in range(3)])
    op = operate("1.8 W", d, 0.855)
    new = operate("1.8 W", d, 1.0)
    # condensing and links
    slope = C.L_HE / (4.224 * (1 / 16.9 - 1 / 124.7))
    q = new[1][1]
    sect = q * 1.5 / (C.integral(lambda T: C.k_copper(100, T), 4.0, 4.2))
    out = [f"dp/dT = {slope/1e3:.1f} kPa/K; 4.8 kPa is {4.8e3/slope*1e3:.0f} mK",
           f"copper link 1.5 m, 0.2 K, {q:.2f} W: {sect*1e4:.0f} cm2, {sect*1.5*8960:.0f} kg",
           f"thermosiphon {q:.2f} W: {q/C.L_HE*1e3:.3f} g/s of vapour",
           f"7 L: latent {7*C.L_HE*C.RHO_HE/1e6:.1f} kJ; cold mass 4.2 to 4.5 K {C.stored(4.2239,4.5)/1e3:.2f} kJ, "
           f"to 5 K {C.stored(4.2239,5)/1e3:.2f} kJ, to 6 K {C.stored(4.2239,6)/1e3:.2f} kJ"]
    cold_off = total(budget(dict(d, shield=new[0]), off=True))[1]
    for lit in (0.7, 7):
        out.append(f"{lit} L, {cold_off:.2f} W: {lit*C.L_HE*C.RHO_HE/1e3/cold_off/3600:.2f} h")
    out.append(f"dry, metal only to 5 K: {C.stored(4.2,5)/cold_off/3600:.2f} h")
    write_output(__file__, "g_sealed", out)
    # gradient heat
    sig, thick, b, f = 2.5e8, 3e-3, 1e-3, 1000.0
    delta = 1 / math.sqrt(math.pi * f * MU0 * sig)
    k_rms = b / MU0 / math.sqrt(2)
    out = [f"skin depth {delta*1e3:.2f} mm; sheet current {k_rms:.0f} A/m rms; {k_rms**2/(sig*min(delta,thick)):.2f} W/m2; "
           f"steel 3 mm at 50 K, 1.7e6 S/m {k_rms**2/(1.7e6*3e-3):.0f} W/m2",
           f"3 W for 15 min: {3*900/1e3:.1f} kJ = {3*900/C.L_HE/C.RHO_HE*1e3:.2f} L"]
    # seven litres and a bath under scans of 15 min at 3 W, 15 min pause
    margin, used, trace = op[3] - op[1][1], 0.0, []
    store = 7 * C.L_HE * C.RHO_HE / 1e6
    for minute in range(0, 361):
        trace.append((minute / 60, used))
        used = max(0.0, used + 60 * ((3.0 if minute % 30 < 15 else 0.0) - margin) / 1e3)
    peak = next((t for t, u in trace if u > store), None)
    per_cycle = (3 * 900 - margin * 1800) / 1e3
    out += [f"margin {margin:.2f} W; one cycle adds {per_cycle:.2f} kJ, so {store / per_cycle:.1f} cycles = "
            f"{store / per_cycle / 2:.1f} h use up 7 L; trace passes the store at {peak} h",
            f"highest mean gradient heat without loss {margin:.2f} W, that is {margin / 3 * 100:.0f} percent duty at 3 W"]
    write_csv("ch25-scan.csv", ("h", "kJ"), [r for r in trace if r[1] < store + .5])
    write_output(__file__, "h_gradient", out)
    # hold
    start = dict(d, shield=new[0])
    out, keep = [], None
    for g in (1.0, 0.5, 0.0):
        days, rows = hold(start, USABLE, g)
        end = rows[-1]
        out.append(f"use of gas {g}: {days:.1f} days; shield {end[1]:.0f} K, bath {end[2]:.2f} W, "
                   f"{end[2]*DAY/C.L_HE/C.RHO_HE*1e3:.0f} L/day at the end; {USABLE/days:.0f} L/day mean")
        if g == 0.5:
            keep = rows, days
        write_csv(f"ch25-hold-{int(g*10):02d}.csv", ("day", "T", "W", "L"), [(r[0], r[1], r[2], r[3] + 500) for r in rows[::24] + rows[-1:]])
    foil = dict(start, foil=True)
    out.append("clean bare foil on the cold side, 1.0 and 0.5: " + ", ".join(f"{hold(foil, USABLE, g)[0]:.1f}" for g in (1.0, 0.5)) + " days")
    out.append(f"maker, 3 percent per day: {.03 * FILL:.0f} L/day, {USABLE / (.03 * FILL):.0f} days")
    full, _ = hold(start, 500.0, 0.5)
    out.append(f"starting with 1000 L in the vessel (500 usable), 0.5: {full:.1f} days")
    seven = hold(start, 7.0, 0.0, dt=60)[0] * 24
    out.append(f"7 L (heat below 4.5 K as latent heat), vapour stays inside: {seven:.1f} h")
    aged = op[1][1]
    out += [f"without a warm shield: 1500 L at 1.5 W {FILL/(1.5*DAY/C.L_HE/C.RHO_HE*1e3):.0f} days, 1000 L at {aged:.2f} W "
            f"{USABLE/(aged*DAY/C.L_HE/C.RHO_HE*1e3):.0f} days",
            "one assumption changed, days:"]
    cases = [(f"use of the vapour {g}", hold(start, USABLE, g)[0]) for g in (.25, .75, 1.0)]
    cases += [(f"usable {u} L", hold(start, float(u), .5)[0]) for u in (600, 700, 800, 1200)]
    cases += [(f"cold flux {f*1e3:.0f} mW/m2", hold(dict(start, flux_cold=f), USABLE, .5)[0]) for f in (.025, .035, .070)]
    cases += [("foil, use 0.5", hold(foil, USABLE, .5)[0]), ("foil, use 1", hold(foil, USABLE, 1.0)[0]),
              ("stopped cooler conducts twice", hold(start, USABLE, .5, cylinders=2.0)[0]),
              ("helium 1e-3 Pa", hold(dict(start, pressure=1e-3), USABLE, .5)[0]),
              ("scanning goes on, 1 W on the bath", hold(start, USABLE, .5, scan=1.0)[0])]
    out += [f"  {n:36s}{v:6.1f}" for n, v in cases]
    two = min(keep[0], key=lambda r: abs(r[0] - 2))
    out.append(f"after two days: shield {two[1]:.1f} K, {two[2]:.2f} W")
    write_output(__file__, "i_hold", out)
    out = ["same cooler (1.8 W, aged)          shield K  shield W  cold W  margin W"]
    copper = C.integral(lambda T: C.k_copper(100, T), 4.2, 293, 400) / low[0]
    extra = budget(d)["supports"]
    for name, ch, more in (
            ("as designed", {}, (0, 0)),
            ("steel supports, 150 MPa", {}, (sa / .25 * steel(50, 293) - extra[0], sa / .35 * steel(4.2, 50) - extra[1])),
            ("no intercept at the shield", {}, (-extra[0], a_strap / .6 * band(4.2, 293) - extra[1])),
            ("clean bare foil on the cold side", {"foil": True}, (0, 0)),
            ("10 cm2 of open seams", {"seam": 1e-3}, (0, 0)),
            ("1e-3 Pa of helium", {"pressure": 1e-3}, (0, 0)),
            ("gradient heat 1 W on the cold mass", {}, (0, 1.0)),
            ("copper leads left in, no current", {}, (0, 2 * copper))):
        s, q, _, cap = operate("1.8 W", dict(d, **ch), 0.855, more)
        out.append(f"{name:36s}{s:7.1f}{q[0]:9.1f}{q[1]:9.2f}{cap - q[1]:+9.2f}")
    write_output(__file__, "j_variants", out)
    print(best, keep[1], op)
    rec = lambda v, u, n: {"value": v, "unit": u, "note": n, "tag": "computed", "source": "companion/ch25/cryostat.py", "retrieved": "2026-12-24"}  # noqa: E731
    publish("ch25", {
        "load_shield": rec(round(new[1][0], 2), "W", "heat on the shield, new 1.8 W cooler"),
        "load_4K": rec(round(new[1][1], 3), "W", "heat on the cold mass with the cooler running, no scan"),
        "shield_temperature": rec(round(new[0], 1), "K", "shield with the new cooler"),
        "cooler_margin_aged": rec(round(op[3] - op[1][1], 2), "W", "capacity at 4.2 K minus load after ageing and at high ambient temperature"),
        "hold_days": rec(round(keep[1], 1), "day", "1000 usable litres, cooler stopped, half of the cold of the vapour reaches the shield"),
        "hold_hours_7L": rec(round(seven, 1), "h", "same magnet with 7 litres, latent heat only, vapour stays inside"),
        "hold_days_low": rec(6, "day", "only 600 litres usable; hold_days with one assumption changed"),
        "hold_days_high": rec(18, "day", "bare clean foil on the cold mass and all of the cold of the vapour used"),
        "minimum_level": rec(500, "L", "ASSUMED lowest level at field"),
        "boiloff_cooler_off": rec(round(USABLE / keep[1]), "L/day", "mean over the hold time, liquid; times 0.75 m3 of gas per litre"),
        "shield_temperature_cooler_off": rec(round(two[1]), "K", "two days after the cooler stopped"),
        "cooler_margin_new": rec(round(new[3] - new[1][1], 2), "W", "heater power expected with a new cooler and no scan"),
        "vacuum_loss_heat": rec(round(6000 * d["area_cold"] / 1e3), "kW", "air enters the vacuum space, 10 layers on the cold mass"),
        "vacuum_loss_mass_flow": rec(round(6000 * d["area_cold"] / C.L_HE, 1), "kg/s", "helium evaporated by that heat"),
        "bore_collapse_pressure": rec(round(collapse_short(200e9, .003, .9, 1.8) / 1e3), "kPa", "3 mm bore tube pressed inwards")})


if __name__ == "__main__":
    main()
