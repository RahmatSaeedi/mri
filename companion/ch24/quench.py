"""Chapter 24: quench of the 3 T magnet and its protection. Run it to write every number and plot:

    python companion/ch24/quench.py            (about three minutes)

materials.py  heat capacities, resistivity, hot-spot integral
circuit.py    eight coupled coils: normal zones, temperatures, currents, voltages
"""
from __future__ import annotations

import math
import os
import sys
from concurrent.futures import ProcessPoolExecutor

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import publish, read, write_csv, write_output  # noqa: E402
from ch10 import cold as C  # noqa: E402
from ch22 import design as D  # noqa: E402
from ch22 import field as F  # noqa: E402
from ch24 import circuit as Q  # noqa: E402
from ch24 import materials as M  # noqa: E402

D_CU = M.D_CU
I0, L0, W0 = Q.I0, read("ch22", "clinical_inductance"), read("ch22", "clinical_energy")
B_PEAK = read("ch22", "clinical_peak_field")
LITRES, LATENT = 1500.0, C.L_HE * C.RHO_HE / 1e3            # L; J/L
PAIRS = ((0, 4), (1, 5), (2, 6), (3, 7))
SHUNT = 100.0                                               # ohm across one pair of coils: two heater circuits of 200 ohm
LOWER_DEAD = (0, 1, 2, 3)                                   # one circuit only, its strips on the lower coils broken
ONE = lambda f, *a: float(f(*[np.array([float(x)]) for x in a])[0])  # noqa: E731


# [start: front]
def front(current=I0, b=B_PEAK, dx=2e-3, length=1.6, end=0.12):
    """Second route to the speed: heat equation along one insulated turn, small steps."""
    ts, tc = ONE(Q.sharing, b, current), float(Q.critical_temperature(b))
    x = np.arange(0, length, dx)
    T = np.where(x < 0.06, 12.0, Q.T0)
    k = M.LORENZ / ONE(M.rho, 6.0, b) * M.A_CU              # k A = k T-coefficient times T
    dt, t, seen = 0.2 * dx**2 * M.line_capacity(Q.T0) / (k * 7), 0.0, []
    while t < end:
        share = np.clip((T - ts) / (tc - ts), 0, 1)         # part of the current in the copper
        heat = share * current**2 * M.rho(T, b) / M.A_CU
        mid = k * (T[1:] + T[:-1]) / 2 * np.diff(T) / dx
        flow = np.concatenate([[0], mid]) - np.concatenate([mid, [0]])
        T = T + dt * (heat - flow / dx) / M.line_capacity(T)
        t += dt
        seen.append((t, dx * np.count_nonzero(T > (ts + tc) / 2)))
    s = np.array(seen)
    late = s[:, 0] > 0.6 * end
    return float(np.polyfit(s[late, 0], s[late, 1], 1)[0]), T, x
# [end: front]


# [start: helium]
def boil(r, g, litres=LITRES, factor=1.0):
    """Helium evaporated by the coils. Heat leaves a coil through the vapour film on its
    surface, h = 592 dT^-0.077 (Bottura 2014), and through the winding below that surface,
    sqrt(k C / (pi t)) per m^2 and kelvin (thick body). Latent heat only."""
    area = np.array([2 * math.pi * (a1 + a2) * ((z2 - z1) + (a2 - a1)) for a1, a2, z1, z2, _ in g.eight])
    dt = float(r["t"][1] - r["t"][0])
    mean = np.vstack([r["mean"], np.repeat(r["mean"][-1:], round(120 / dt), axis=0)])
    left, since, taken, out = litres * LATENT, np.zeros(8), np.zeros(8), []
    mass = area * 0 + np.array([np.sum(2 * np.pi * g.r[g.own == k] * g.n[g.own == k]) for k in range(8)])
    for n, Tm in enumerate(mean):
        cool = np.interp(np.maximum(np.interp(Tm, M.T, M.HEAT) - taken / mass, 0), M.HEAT, M.T)
        hot = np.maximum(cool - 4.22, 0)
        since = np.where(hot > 1, since + dt, 0)
        inner = np.sqrt(k_across(cool) * M.line_capacity(cool) / M.CELL / (math.pi * np.maximum(since, dt)))
        wall = hot / 2
        for _ in range(8):
            h = 592 * np.maximum(wall, 0.5) ** -0.077
            wall = hot * inner / (inner + h)
        q = factor * area * h * wall * (left > 0)           # W
        taken += q * dt
        left -= q.sum() * dt
        out.append((n * dt, q.sum(), litres - max(left, 0) / LATENT))
    return np.array(out), area
# [end: helium]


def k_across(t):
    """W/(m K) through layers: 1.65 mm of metal and 0.10 mm of resin in series (metal left out)."""
    return np.array([C.fit(C.K_FIT["epoxy"], max(float(x), 10.0)) for x in t]) * 1.75 / 0.10


def pipe(flow, t_gas, bore=0.20, length=20.0, bends=4, rough=0.02):
    """Pressure drop (Pa), speed and density of helium gas in a vent pipe, constant density."""
    rho = 101325 * 4.0026e-3 / (8.314 * t_gas)
    v = flow / (rho * math.pi * bore**2 / 4)
    return rho * v**2 / 2 * (1.5 + rough * length / bore + 0.3 * bends), v, rho


def rho_aluminium(t, cold=4.0e-9, at=50.0):
    """Aluminium: lattice part of Bloch and Grueneisen (2.65e-8 ohm m at 293 K, 395 K) plus a
    constant part chosen so that the sheet has 250 MS/m at 50 K, the value of chapters 8 and 25."""
    x = np.linspace(1e-4, 1, 400)
    def lattice(u):
        y = x * 395.0 / u
        return (u / 395.0) ** 5 * np.trapezoid(y**5 / ((np.exp(y) - 1) * (1 - np.exp(-y))), y)
    scale = 2.65e-8 / lattice(293.0)
    return cold + scale * (lattice(t) - lattice(at))


# [start: shield]
def shield_load(r, g, radius=0.48, wall=3e-3, start=50.0):
    """Eddy current in a long, uncut aluminium tube around the bore, with its own heating.
    Returns the instant (s), pressure outwards (Pa), current (A/m), field (T), temperature (K)
    at the largest pressure. The real shield is shorter: an upper estimate."""
    grid = np.arange(20.0, 300.0, 2.0)
    table = np.array([rho_aluminium(q) for q in grid])
    b = np.array([g.field_centre(i) for i in r["i"][::5]])
    t, temp, extra, best = r["t"][::5], start, 0.0, (0.0,) * 5
    for n in range(1, t.size):
        dt = t[n] - t[n - 1]
        tau = F.MU0 * radius * wall / 2 / np.interp(temp, grid, table)
        goal = -(b[n] - b[n - 1]) / dt * tau
        extra = goal + (extra - goal) * math.exp(-dt / tau)         # T added inside the tube
        k = extra / F.MU0                                           # A per metre of length
        temp += k**2 * np.interp(temp, grid, table) / wall**2 / (2700 * C.fit(C.C_FIT["aluminium"], temp)) * dt
        p = k * (b[n] + extra / 2)
        if p > best[1]:
            best = (float(t[n]), p, k, float(b[n]), temp)
    return best
# [end: shield]


def job(a):
    name, case, mag = a
    r = Q.run(case, mag)
    s = Q.summary(r, mag)
    f = np.array([mag.axial_force(i) for i in r["i"][::20]])
    s["force"] = float(np.abs(f).max()); s["force_shield"] = float(np.abs(f[:, [3, 7]]).max())
    s["net"] = float(np.abs(f.sum(axis=1)).max())
    s["stray"], s["stray_z"], s["above"] = stray(r, mag)
    s["stray9"], s["stray9_z"], _ = stray(r, mag, 0.9e-3)
    return name, r, s


def stray(r, g, level=0.5e-3):
    """Largest distance of the 0.5 mT line (or another level) during the event: in the mid-plane, on the axis."""
    q = np.linspace(2.0, 10.0, 801)
    amp = g.n * g.sign[g.own]
    bz = F.loop_field(g.r[None], g.z[None], q[:, None], 0.0)[0]
    axis = F.loop_field(g.r[None], g.z[None], 1e-9, q[:, None])[0]
    best = [0.0, 0.0, 0.0]
    step = 20 * float(r["t"][1] - r["t"][0])
    for i in r["i"][::20]:
        cur = amp * i[g.own]
        for n, m in enumerate((bz, axis)):
            k = np.flatnonzero(np.abs(m @ cur) > level)
            if k.size:
                far = float(q[min(k[-1] + 1, q.size - 1)])
                best[n] = max(best[n], far)
                best[2] += step * (n == 0 and far > 3.0)
    return tuple(best)


def cases():
    P = dict(sections=PAIRS, shunt=SHUNT)
    c = {f"closed {k}": Q.Case(start=k, end=90) for k in range(4)}
    c |= {f"passive {k}": Q.Case(start=k, end=90, heaters=True, **P) for k in range(4)}
    c |= {f"active {k}": Q.Case(start=k, fire_at=0.5) for k in range(4)}
    c |= {"split only": Q.Case(end=60, sections=PAIRS, shunt=1.0), "dump 1": Q.Case(dump=1.0, dump_at=0.5, start=0, end=90),
          "dump 10": Q.Case(dump=10.0, dump_at=0.5, start=0, end=60),
          "button": Q.Case(start=None, fire_at=0.0), "button end coils": Q.Case(start=None, fire_at=0.0, heater_coils=(2, 6)),
          "slow closed 0": Q.Case(start=0, slow=0.35, end=90),
          "fast across 0": Q.Case(start=0, across=(0.038, 0.048), end=90),
          "loss closed 0": Q.Case(start=0, twist_loss=0.32, end=90),
          "loss passive 2": Q.Case(start=2, twist_loss=0.32, heaters=True, end=90, **P),
          "weak passive 2": Q.Case(start=2, current=250.0, heaters=True, end=120, **P)}
    c |= {f"shunt {x}": Q.Case(sections=PAIRS, shunt=x, heaters=True, end=90) for x in (1.0, 5.0, 20.0, 300.0)}
    H = dict(sections=PAIRS, heaters=True, end=90)
    for k in range(4):
        c |= {f"one dead {k}": Q.Case(start=k, shunt=2 * SHUNT, **H),                      # the other circuit works
              f"lower dead {k}": Q.Case(start=k, shunt=SHUNT, heater_coils=LOWER_DEAD, **H),
              f"half round near {k}": Q.Case(start=k, shunt=2 * SHUNT, heater_sectors=(0, 1, 2, 3), **H),
              f"half round far {k}": Q.Case(start=k, shunt=2 * SHUNT, heater_sectors=(4, 5, 6, 7), **H),
              f"slow {k}": Q.Case(start=k, shunt=SHUNT, slow=0.35, **H),
              f"late {k}": Q.Case(start=k, shunt=SHUNT, delay=1.0, **H),
              f"2 kW {k}": Q.Case(start=k, shunt=SHUNT, heater_power=2000.0, **H),
              f"one dead, slow {k}": Q.Case(start=k, shunt=2 * SHUNT, slow=0.35, **H),
              f"one dead, late {k}": Q.Case(start=k, shunt=2 * SHUNT, delay=1.0, **H),
              f"300 ohm {k}": Q.Case(start=k, shunt=300.0, **H),
              f"300 ohm, one dead {k}": Q.Case(start=k, shunt=600.0, **H),
              f"300 ohm, one dead, late {k}": Q.Case(start=k, shunt=600.0, delay=1.0, **H)}
    c["heaters on end coils only"] = Q.Case(start=1, shunt=SHUNT, heater_coils=(2, 6), **H)
    c |= {f"active {t} s": Q.Case(start=2, fire_at=t) for t in (0.0, 1.0, 2.0, 4.0, 8.0)}
    return c


def main() -> None:
    save = lambda name, lines: write_output(__file__, name, lines)  # noqa: E731
    g = Q.book_magnet()
    ts, tc = ONE(Q.sharing, B_PEAK, I0), float(Q.critical_temperature(B_PEAK))

    # ---- a: energy -------------------------------------------------------------------
    full = np.array([np.sum(2 * np.pi * g.r[g.own == k] * g.n[g.own == k]) for k in range(8)])
    lines = [f"energy {W0/1e6:.2f} MJ; conductor {full.sum()/1e3:.1f} km; per metre {W0/full.sum():.0f} J/m",
             f"all the wire, evenly: {np.interp(W0/full.sum(), M.HEAT, M.T):.1f} K"]
    for k in range(4):
        e = W0 / full[k]
        lines.append(f"  one coil {Q.NAMES[k]:7s} {full[k]/1e3:6.2f} km: {e:6.0f} J/m, mean {np.interp(e, M.HEAT, M.T):6.1f} K")
    one_cm = I0**2 * ONE(M.rho, 7.0, B_PEAK) / M.A_CU
    lines.append(f"heat in 1 m of normal wire at 7 K, {B_PEAK} T: {one_cm:.1f} W; copper {M.A_CU*1e6:.3f} mm2")
    save("a_energy", lines)

    # ---- b: normal zone and its speed ------------------------------------------------
    k7 = ONE(M.k_copper, (ts + tc) / 2, B_PEAK)
    lines = [f"sharing {ts:.2f} K, critical {tc:.2f} K, k {k7:.0f} W/mK, rho {ONE(M.rho, 6.6, B_PEAK)*1e10:.2f}e-10 ohm m",
             f"turn at 4.2 K and {(ts+tc)/2:.2f} K: {M.line_capacity(4.2)*1e3:.1f} and {M.line_capacity((ts+tc)/2)*1e3:.1f} mJ/(m K)"]
    v1, prof, x = front()
    v2 = ONE(Q.speed, I0, B_PEAK)
    lines.append(f"speed along, formula {v2:.2f} m/s; heat equation {v1:.2f} m/s, ratio {v2/v1:.2f}")
    for i, b in ((250, 5.12), (500, 3.0), (500, 1.0)):
        a, _, _ = front(i, b, end=0.12)
        lines.append(f"  {i} A, {b} T: formula {ONE(Q.speed, i, b):.2f}, heat equation {a:.2f} m/s")
    lines += [f"  field {b:4.2f} T: sharing {ONE(Q.sharing, b, I0):.2f} K, along {ONE(Q.speed, I0, b):.2f} m/s, radial {ONE(Q.speed, I0, b)*19:.0f} mm/s, axial {ONE(Q.speed, I0, b)*24:.0f} mm/s"
              for b in (0.5, 1, 2, 3, 4, 5.12)]
    bare = M.LINE_METAL
    c = math.sqrt(np.interp(4.2, M.T, bare) * np.interp((ts + tc) / 2, M.T, bare))
    lines.append(f"without resin: {I0/c*math.sqrt(M.LORENZ*(ts+tc)/2/((ts+tc)/2-4.2)):.2f} m/s")
    kr = 0.072 * 1.75 / 0.10
    lines.append(f"across, formula sqrt(k_r/k): resin 0.072 W/mK at 4-10 K gives k_r {kr:.2f}, ratio {math.sqrt(kr/k7):.3f}; measured windings 0.019 radial, 0.024 axial")
    turn = 2 * math.pi * 0.542
    lines.append(f"end coil: turn {turn:.2f} m closed after {turn/2/v2:.2f} s; layer of 1.75 mm after {1.75e-3/(0.019*v2)*1e3:.0f} ms; through 84 mm after {0.084/(0.019*v2):.2f} s")
    save("b_speed", lines)
    write_csv("ch24-speed.csv", ("b", "full", "half"), [(b, ONE(Q.speed, 500, b), ONE(Q.speed, 250, b)) for b in np.linspace(0.3, 6, 58)])
    write_csv("ch24-front.csv", ("x", "t"), list(zip(x[::4] * 100, prof[::4])))

    # ---- c: hot spot -----------------------------------------------------------------
    lines = ["integral of I^2 dt in 10^6 A^2 s from 4.2 K to T"]
    for b in (0, 3, 5.12):
        y = M.current_integral(b)
        lines.append(f"  {b:4.2f} T: " + "  ".join(f"{t} K {np.interp(t, M.T, y)/1e6:.2f}" for t in (50, 100, 150, 200, 300)))
    y = M.current_integral(B_PEAK)
    lines.append("T (K); resistivity of copper at 0 and 5.12 T (1e-10 ohm m); heat capacity of copper, NbTi, resin (MJ/(m3 K)); one turn (J/(m K)); integral at 5.12 T")
    for t in (20, 50, 100, 125, 150, 200, 300):
        lines.append(f"  {t:4d} {ONE(M.rho, t, 0.0)*1e10:7.2f} {ONE(M.rho, t, B_PEAK)*1e10:7.2f}  {np.interp(t, M.T, M.CU_LINE)/M.A_CU/1e6:.3f} {np.interp(t, M.T, M.SC_LINE)/M.A_SC/1e6:.3f} {np.interp(t, M.T, M.RESIN_LINE)/M.A_RESIN/1e6:.3f}  {float(M.line_capacity(t)):.2f}  {np.interp(t, M.T, y)/1e6:.2f}")
    piece = 50 * float(M.line_capacity(125)) * M.A_CU / ONE(M.rho, 125, B_PEAK)
    lines.append(f"  slice 100 to 150 K with the values at 125 K: {piece/1e6:.2f}; difference of the integral {(np.interp(150, M.T, y)-np.interp(100, M.T, y))/1e6:.2f}")
    cu4 = 0.8 * M.METAL                                       # same bare wire with copper : NbTi = 4
    other = (M.CU_LINE / M.A_CU * cu4 + M.SC_LINE / M.A_SC * (M.METAL - cu4) + M.RESIN_LINE) * cu4 / M.rho(M.T, B_PEAK)
    q4 = np.trapezoid(np.where(M.T <= 150, other, 0), M.T)
    lines.append(f"  same bare wire, copper : NbTi = 4 : 1: copper {cu4*1e6:.2f} mm2, 150 K after {q4/1e6:.2f}e6 A2 s, {q4/I0**2:.1f} s at 500 A")
    lines += [f"  seconds at 500 A, 5.12 T: 100 K {np.interp(100, M.T, y)/I0**2:.1f}, 300 K {np.interp(300, M.T, y)/I0**2:.1f}, 900 K {np.interp(900, M.T, y)/I0**2:.1f}"]
    for tau in (88.45, 20, 10, 5):
        q = I0**2 * tau / 2
        lines.append(f"  decay {tau:5.2f} s: {q/1e6:5.2f}, " + (f"{M.hot_spot(q, B_PEAK):.0f} K, dump {L0/tau:.1f} ohm, {I0*L0/tau:.0f} V" if q < y[-1] else "melts (beyond the table)"))
    q100 = np.interp(100, M.T, y)
    tau = 2 * q100 / I0**2
    lines.append(f"  100 K at the hot spot: decay {tau:.1f} s, {L0/tau:.1f} ohm, {I0*L0/tau/1e3:.2f} kV; with 1 s of delay {tau-2:.1f} s, {I0*L0/(tau-2)/1e3:.2f} kV")
    y50 = [float(np.interp(150, M.T, M.current_integral(b))) for b in (0, 5.12)]
    lines.append(f"  field left out at 150 K: {y50[0]/y50[1]:.2f} times the allowed integral")
    save("c_hot_spot", lines)
    write_csv("ch24-miits.csv", ("t", "b0", "b5"), [(t, np.interp(t, M.T, M.current_integral(0)) / 1e6, np.interp(t, M.T, y) / 1e6) for t in np.r_[4.2, np.arange(10, 401, 5)]])

    # ---- d: all cases ----------------------------------------------------------------
    todo = cases()
    with ProcessPoolExecutor(min(8, os.cpu_count() or 1)) as pool:
        done = list(pool.map(job, [(n, c, g) for n, c in todo.items()]))
    R, S = {n: r for n, r, _ in done}, {n: s for n, _, s in done}
    lines = ["case              T_hot  V span V layer half 20 mT  I max F max  0.5 mT",
             "                      K       V       V    s     s      A    MN   radial axial"]
    for n, s in S.items():
        lines.append(f"{n:16s} {s['T_hot']:6.0f} {s['V_ends']:7.0f} {s['V_layer']:7.0f} {s['t_half']:4.1f} {s['t_20mT']:5.1f} {s['I_max']:6.0f} {s['force']/1e6:5.2f} {s['stray']:6.2f} {s['stray_z']:5.2f}")
    lines += ["heat in the wire, in the shunts, in the dump (MJ); heaters on at (s); first normal zone per coil"]
    for n, r in R.items():
        lines.append(f"{n:17s} {r['heat']/1e6:5.2f} {r['shunt_energy']/1e6:5.2f} {r['dump_energy']/1e6:5.2f} {r['fired']:5.2f}  " + " ".join(f"{q:.1f}" for q in r["first"]))
    lines.append("mean temperature of the eight coils at the end (K)")
    lines += [f"{n:17s} " + " ".join(f"{q:.0f}" for q in s["T_mean"]) for n, s in S.items()]
    lines.append("0.5 mT line beyond 3 m in the mid-plane for (s): " + ", ".join(f"{n} {s['above']:.0f}" for n, s in S.items() if s["above"] > 0))
    lines.append("largest of the four starting coils:   K   inner V   layer V   net force on all coils (MN)")
    for n in ("closed", "passive", "one dead", "slow", "late", "2 kW", "one dead, slow", "one dead, late", "lower dead", "half round near",
              "half round far", "300 ohm", "300 ohm, one dead", "300 ohm, one dead, late"):
        four = [S[f"{n} {k}"] for k in range(4)]
        lines.append(f"  {n:26s} {min(q['T_hot'] for q in four):4.0f} to {max(q['T_hot'] for q in four):4.0f} {max(q['V_ends'] for q in four):6.0f} {max(q['V_layer'] for q in four):6.0f} {max(q['net'] for q in four)/1e6:7.3f}")
    lines.append("0.9 mT line, mid-plane and axis (m): " + "; ".join(f"{n} {S[n]['stray9']:.2f} {S[n]['stray9_z']:.2f}" for n in ("closed 0", "passive 0", "passive 1", "passive 2", "passive 3")))
    outer = sum(2 * math.pi * c[1] * (c[3] - c[2]) / D.CELL_Z for c in g.eight)
    lines.append(f"outer layer of all coils {outer/1e3:.2f} km: {outer*np.interp(tc, M.T, M.HEAT):.0f} J from 4.2 K to {tc:.2f} K")
    save("d_cases", lines)
    worst = max((S[f"passive {k}"]["T_hot"], k) for k in range(4))
    p2 = R["passive 2"]
    lines = [f"passive, start in the end coil: largest I R of one coil {S['passive 2']['V_res']:.0f} V, between two points of the winding {S['passive 2']['V_ends']:.0f} V"]
    cl = R["closed 2"]
    j = int(np.argmax(cl["span"]))
    lines.append(f"closed loop, start in the end coil, t = {cl['t'][j]:.1f} s: I {cl['i'][j].max():.0f} A, R {cl['R'][j].max():.2f} ohm, I R {cl['resistive'][j]:.0f} V, inside {cl['span'][j]:.0f} V; coil's share of the inductance {g.L[2].sum()/g.L.sum():.3f}: I R (1 - share) = {cl['resistive'][j]*(1-g.L[2].sum()/g.L.sum()):.0f} V")
    lines += [f"inductance: sum {g.L.sum():.2f} H, energy {g.L.sum()*I0**2/2e6:.2f} MJ; own values (H) " + " ".join(f"{q:.2f}" for q in np.diag(g.L)[:4]),
              f"charging at {read('ch23', 'clinical_charge_voltage'):.0f} V, voltage on each pair: " + " ".join(f"{read('ch23', 'clinical_charge_voltage')*2*g.L[k].sum()/g.L.sum():.2f}" for k in range(4)),
              "force on the coils of the upper half at 500 A (MN): " + " ".join(f"{q/1e6:.3f}" for q in g.axial_force(np.full(8, I0))[:4])]
    for n in ("passive 2", "split only"):
        f = np.array([g.axial_force(i) for i in R[n]["i"][::20]]) / 1e6
        lines.append(f"{n}: largest force on end coil {np.abs(f[:, 2]).max():.2f}, main 2 {np.abs(f[:, 1]).max():.2f}, shield {np.abs(f[:, 3]).max():.2f} MN; sum over all coils {np.abs(f.sum(axis=1)).max():.3f} MN")
    lopsided = np.full(8, 500.0); lopsided[2] = 400.0
    f = g.axial_force(lopsided) / 1e6
    lines.append(f"only the upper end coil at 400 A: net axial force on the main coils {f[[0,1,2,4,5,6]].sum():.3f}, on the shield coils {f[[3,7]].sum():.3f} MN")
    save("e_voltage_force", lines)
    for n, name in (("closed 0", "closed"), ("passive 0", "passive"), ("passive 2", "end")):
        r = R[n]; b0 = [g.field_centre(i) for i in r["i"][::25]]
        i = r["i"][::25]
        write_csv(f"ch24-run-{name}.csv", ("t", "hot", "b", "span", "i1", "i2", "i3", "i4", "ir"),
                  list(zip(r["t"][::25], r["hot"][::25], b0, r["ends"][::25], *i[:, :4].T, r["resistive"][::25])))
    r = R["split only"]
    write_csv("ch24-delay.csv", ("t", "hot"), [(x, S[f"active {x} s"]["T_hot"]) for x in (0.0, 1.0, 2.0, 4.0, 8.0)])
    write_csv("ch24-split.csv", ("t", "i1", "i2", "i3", "i4"), list(zip(r["t"][::50], *r["i"][::50, :4].T)))

    # ---- f: size of the numerical error ----------------------------------------------
    fine = Q.book_magnet(0.008)
    checks = {"book grid, 10 ms": (g, 0.01), "book grid, 5 ms": (g, 0.005), "cells of 8 mm, 10 ms": (fine, 0.01)}
    with ProcessPoolExecutor(3) as pool:
        got = list(pool.map(job, [(n, Q.Case(start=0, sections=PAIRS, shunt=SHUNT, heaters=True, dt=dt), m) for n, (m, dt) in checks.items()]))
    save("f_grid", [f"{n:22s} {s['T_hot']:.1f} K, {s['V_ends']:.0f} V, half at {s['t_half']:.2f} s, energy {(r['heat']+r['shunt_energy'])/1e6:.3f} MJ" for n, r, s in got])

    # ---- g: helium -------------------------------------------------------------------
    h, area = boil(p2, g)
    lines = [f"surface of the coils {area.sum():.1f} m2; latent {LATENT:.0f} J/L; 1500 L take {LITRES*LATENT/1e6:.2f} MJ = {LITRES*LATENT/W0:.3f} of the energy"]
    peak, gone = {}, {}
    for n in ("passive 2", "passive 0", "button", "one dead 2"):
        for f in (0.5, 1.0, 2.0):
            h, _ = boil(R[n], g, factor=f)
            q = h[:, 1].max()
            k = np.flatnonzero(h[:, 2] >= LITRES - 1e-6)
            end = f"all after {h[k[0], 0]:.0f} s" if k.size else f"{h[-1, 2]:.0f} L after {h[-1, 0]:.0f} s"
            half = h[np.searchsorted(h[:, 2], 750), 0]
            peak[n, f] = q / C.L_HE
            gone[n, f] = h[k[0], 0] if k.size else math.nan
            lines.append(f"  {n:10s} heat transfer x {f}: at most {q/1e3:.0f} kW, {q/C.L_HE:.1f} kg/s, {q/LATENT:.0f} L/s; 750 L after {half:.0f} s, {end}")
            if n == "passive 2" and f == 1.0:
                write_csv("ch24-helium.csv", ("t", "kw", "l"), h[::50] * np.array([1, 1e-3, 1]))
                keep = h
    flow = peak["passive 2", 1.0]
    lines += [f"  {flow:.1f} kg/s = {flow/C.RHO_HE*1e3*0.75:.0f} m3/s of gas at 20 C and 101 kPa; density at 4.2 K vapour 16.8 kg/m3"]
    for d in (0.15, 0.20, 0.25):
        lines.append(f"  pipe {d*1e3:.0f} mm, 20 m, 4 bends, {flow:.1f} kg/s: " + "; ".join(f"gas {t} K {pipe(flow, t, d)[0]/1e3:.0f} kPa, {pipe(flow, t, d)[1]:.0f} m/s" for t in (10, 20, 50)))
    after = C.end_temperature(W0 - LITRES * LATENT)
    again = [C.litres_he(C.coolant_mass(C.capacity, C.gas_he, C.L_HE, after, C.T_HE, x)) for x in (0.0, 0.25, 0.5, 1.0)]
    lines.append(f"  cooling the cold mass from {after:.0f} K again, share of the gas heat used 0, 0.25, 0.5, 1: " + ", ".join(f"{x:.0f}" for x in again) + f" L; with 1500 L to fill and 80 % arriving, share 0.5: {(again[2]+1500)/.8:.0f} L")
    room = 100.0
    lines.append(f"  liquid whose gas (20 C) takes oxygen in a closed {room:.0f} m3 room from 20.9 to 18 %, mixed: {room*math.log(20.9/18)/0.75:.0f} L; heated 100 m3, 1 m3 added warm: +{101325/100/1e3:.1f} kPa")
    lines.append(f"  door 2 m2, 0.2 kPa: {2*200:.0f} N in all, {200*2/2:.0f} N at the handle")
    vac = read("ch25", "vacuum_loss_mass_flow")
    lines.append(f"  vacuum loss {vac} kg/s (chapter 25); both at once at most {flow + vac:.1f} kg/s")
    lines.append("  least sparking voltage of helium at 101 kPa: gap 0.05 mm at 293 K, by density " + ", ".join(f"{0.05e3*q/293:.1f} um at {q} K" for q in (100, 20)))
    save("g_helium", lines)

    # ---- h: detection, switch, diodes, eddy currents, tape ------------------------------
    r7 = ONE(M.rho, 7.0, B_PEAK) / M.A_CU
    v = v1
    lines = [f"normal wire {r7*1e3*I0:.1f} mV/m; zone grows {2*v:.1f} m/s: {r7*I0*2*v*1e3:.0f} mV after 1 s per second, one turn wide only"]
    c2 = R["closed 2"]
    rise = c2["resistive"]
    # voltage of the first second from the model (cells count whole bundles): time to reach
    for lim in (10.0, 100.0):
        lines.append(f"  model: {lim} V after {c2['t'][np.flatnonzero(rise > lim)[0]]:.2f} s")
    lines.append(f"  one wire only: 0.1 V after {0.1/(r7*I0*2*v):.2f} s; ramp 10 V on the magnet, half on each side: imbalance 1 % = {0.01*5*1e3:.0f} mV")
    ohm, vol = read("ch23", "switch_open_resistance"), 62e-6
    warm = D_CU * C.integral(lambda q: C.fit(C.C_FIT["copper"], q), 4.2, 300.0)          # J/m3
    t_melt = warm * vol / (I0**2 * ohm)
    lines += [f"switch 20 ohm, 62 m of 1 mm2, 500 A: {I0*ohm/1e3:.0f} kV, {I0**2*ohm/1e6:.0f} MW, 4 to 300 K after about {t_melt*1e3:.0f} ms at {warm/1e6:.0f} MJ/m3 (copper)",
              f"  with diodes, 12 V across it: {12/ohm:.2f} A in the switch, {12**2/ohm:.1f} W; diodes {12*I0/1e3:.0f} kW at first",
              f"  diodes at 1 V each, 3 in series, decay of case passive 2: {3*np.trapezoid(p2['i'].max(axis=1), p2['t'])/1e3:.0f} kJ",
              f"  healthy coils, only the diodes: 3 V over L gives {3/L0:.3f} A/s, {I0*L0/3/3600:.1f} h, {3*I0/1e3:.1f} kW at first; switch at 3 V: {9/ohm:.2f} W"]
    rate = S["button"]["rate"]
    tau_st = read("ch08", "tube_time_steel")
    load = {n: shield_load(R[n], g) for n in ("passive 0", "passive 1", "passive 2", "passive 3", "one dead 2", "button", "closed 2")}
    p_shield = max(q[1] for q in load.values())
    lines += [f"largest dB/dt at the centre: button {rate:.2f} T/s, passive 2 {S['passive 2']['rate']:.2f} T/s",
              f"  field lag of the steel tube {tau_st*rate*1e3:.2f} mT",
              *[f"  aluminium tube 0.48 m, 3 mm, uncut, {n}: {q[1]/1e3:.0f} kPa outwards at {q[0]:.1f} s, {q[2]/1e3:.0f} kA/m, field {q[3]:.1f} T, {q[4]:.0f} K, hoop stress {q[1]*0.48/3e-3/1e6:.0f} MPa" for n, q in load.items()],
              f"  ring of 0.2 m radius: {math.pi*0.04*rate*1e3:.0f} mV; field in the body {0.1*rate*1e3:.0f} mV/m; share of 20 T/s: {rate/20:.3f}"]
    lines += tape(v)
    save("h_others", lines)

    rec = lambda value, unit, note, tag="computed": {"value": value, "unit": unit, "note": note, "tag": tag, "source": "companion/ch24/quench.py", "retrieved": "2026-12-24"}  # noqa: E731
    top = max(S[f"passive {k}"]["V_ends"] for k in range(4))
    publish("ch24", {
        "discharge_time": rec(round(S["passive 2"]["t_half"], 1), "s", "field at the centre halved, passive protection, start in an end coil; currents and field against time in diagrams/data/ch24-run-end.csv; start in an inner coil: ch24-run-passive.csv"),
        "time_to_20mT_button": rec(round(S["button"]["t_20mT"]), "s", "from the emergency button to 20 mT at the centre, heaters on all coils"),
        "time_to_20mT_passive": rec(round(max(S[f"passive {k}"]["t_20mT"] for k in range(4))), "s", "longest of four starting coils, passive protection"),
        "hot_spot_temperature": rec(round(worst[0]), "K", "highest of four starting coils, passive protection, no heat leaves the hottest turn"),
        "hot_spot_unprotected": rec(round(max(S[f"closed {k}"]["T_hot"] for k in range(4))), "K", "closed circuit without heaters, worst starting coil"),
        "highest_inner_voltage": rec(round(top, -1), "V", "between any two points of the winding, passive protection, worst of four starting coils"),
        "highest_inner_voltage_unprotected": rec(round(max(S[f"closed {k}"]["V_ends"] for k in range(4)), -1), "V", "closed circuit without heaters"),
        "helium_energy_share": rec(round(LITRES * LATENT / W0, 2), "", "latent heat of 1500 L over the stored energy: upper limit of what boiling can take"),
        "boiloff_rate": rec(round(flow / C.RHO_HE * 1e3), "L/s", "largest rate, liquid, latent heat only, passive protection"),
        "gas_flow": rec(round(flow, 1), "kg/s", "largest helium flow, same case (passive protection, start in an end coil; ch24-run-end.csv); half and double heat transfer: gas_flow_low, gas_flow_high"),
        "gas_flow_low": rec(round(peak["passive 2", 0.5], 1), "kg/s", "gas_flow with half the heat transfer"),
        "gas_flow_high": rec(round(peak["passive 2", 2.0], 1), "kg/s", "gas_flow with twice the heat transfer; not an upper bound: liquid carried out by the gas is not in the model"),
        "gas_flow_with_vacuum_loss": rec(round(flow + vac), "kg/s", "middle value plus vacuum loss of chapter 25: upper estimate for both at once, because part of the liquid is gone by then"),
        "liquid_gone_time": rec(round(gone["passive 2", 1.0]), "s", "1500 L evaporated, same case"),
        "liquid_gone_time_low": rec(round(gone["passive 2", 2.0]), "s", "the same with twice the heat transfer"),
        "liquid_gone_time_high": rec(round(gone["passive 2", 0.5]), "s", "the same with half the heat transfer"),
        "stray_05mT_quench_radial": rec(round(max(S[f"passive {k}"]["stray"] for k in range(4)), 2), "m", "farthest 0.5 mT line in the plane z = 0 during a quench, worst starting coil (shield), passive protection"),
        "stray_05mT_quench_axial": rec(round(max(S[f"passive {k}"]["stray_z"] for k in range(4)), 2), "m", "the same on the axis"),
        "stray_05mT_quench_seconds": rec(round(max(S[f"passive {k}"]["above"] for k in range(4))), "s", "time with the 0.5 mT line beyond 3 m in the plane z = 0"),
        "stray_09mT_quench_radial": rec(round(max(S[f"passive {k}"]["stray9"] for k in range(4)), 2), "m", "farthest 0.9 mT line in the plane z = 0 during a quench, worst starting coil"),
        "stray_09mT_quench_axial": rec(round(max(S[f"passive {k}"]["stray9_z"] for k in range(4)), 2), "m", "the same on the axis"),
        "hot_spot_one_circuit_dead": rec(round(max(S[f"one dead {k}"]["T_hot"] for k in range(4))), "K", "one of the two heater circuits does nothing, worst starting coil"),
        "inner_voltage_one_circuit_dead": rec(round(max(S[f"one dead {k}"]["V_ends"] for k in range(4)), -1), "V", "the same; between any two points of the winding"),
        "layer_voltage_one_circuit_dead": rec(round(max(S[f"one dead {k}"]["V_layer"] for k in range(4))), "V", "the same; between two neighbouring layers"),
        "heater_resistance": rec(2 * SHUNT, "ohm", "one heater circuit across one section; two circuits in parallel per section, each on all eight coils", "assumed"),
        "switch_diode_voltage": rec(12.0, "V", "three cold diodes in series across the persistent switch, each direction", "assumed"),
        "cold_mass_after_quench": rec(round(after), "K", "whole cold mass after all 1500 L have boiled, cold gas not counted"),
        "refill_litres": rec(round((again[2] + 1500) / .8, -2), "L", "cooling from there with half of the heat the gas can take, filling 1500 L, 80 % arriving"),
        "shield_quench_pressure": rec(round(p_shield, -4), "Pa", "outwards on a long uncut aluminium tube, 0.48 m, 3 mm, 250 MS/m at 50 K, with its heating; upper estimate; a cut shield has much less"),
        "largest_field_rate": rec(round(max(s["rate"] for s in S.values()), 2), "T/s", "at the centre, largest of all cases"),
        "charge_time": rec(round(L0 * I0 / read("ch23", "clinical_charge_voltage") / 60), "min", "L I / V at 10 V, without pauses"),
        "coil_surface": rec(round(float(area.sum()), 1), "m2", "surface of the eight coils that touches helium"),
        "passive_mean_temperature": rec(round(float(np.average(S["passive 2"]["T_mean"], weights=full))), "K", "wire, mean over the length, after a passive quench"),
    })


def tape(v_nbti, i=100.0, width=4e-3, copper=40e-6, metal=100e-6, v=0.03, limit=0.1):
    """REBCO tape: a normal zone that grows by 3 cm/s on each side (a few cm/s in insulated
    windings, CEA 2026). When does the voltage reach `limit`, and how hot is the middle by then?"""
    t, T, volt, dt, out = 0.0, 60.0, 0.0, 0.002, None
    while T < 300 and t < 60:
        rho = C.resistivity(T, 100)
        T += rho * i**2 / (width * copper) / (8960 * C.fit(C.C_FIT["copper"], T) * width * metal) * dt
        volt += 2 * v * i * rho / (width * copper) * dt
        t += dt
        if out is None and volt > limit:
            out = (t, T)
    return [f"REBCO tape {width*1e3:.0f} mm, {copper*1e6:.0f} um copper, {i:.0f} A, {v*1e2:.0f} cm/s: "
            + (f"{limit*1e3:.0f} mV after {out[0]:.1f} s, middle then {out[1]:.0f} K; " if out else f"{limit*1e3:.0f} mV not before 300 K; ")
            + f"300 K after {t:.1f} s; NbTi is {v_nbti/v:.0f} times faster"]


if __name__ == "__main__":
    main()
