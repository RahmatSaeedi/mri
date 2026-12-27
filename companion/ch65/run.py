"""Chapter 65: every printed number. python companion/ch65/run.py  (about one minute)
    python companion/ch65/run.py --hole 5 --free 0.5 --mixing 0.1      # your own case

Reads the helium flow of chapter 24; writes expected/*.txt, handover.json and the curves of the figures.
"""
import math
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "4")
import numpy as np  # noqa: E402

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import air as A  # noqa: E402
import vent as V  # noqa: E402
from bookdata import publish, read, write_csv, write_output  # noqa: E402

HOLE, FREE, NOSE, SENSOR, TAU, K0 = 1e-3, 0.7, 1.5, 1.5, 15.0, 0.1       # story: m2, open part, m, m, s, m2/s
FLOW = read("ch24", "gas_flow")
GE_10IN = [(0, 6.1, 0.719), (6.1, 12.19, 1.401), (12.19, 18.29, 1.948)]    # kPa/m, straight pipe of 250 mm
GE_LONG90 = [2.563, 4.345, 5.892]                                           # kPa per long 90 degree bend, same zones


def save(name, lines):
    write_output(os.path.join(HERE, "run.py"), name, lines)


def leak_of(q, col=7):
    dt = q[1, 0] - q[0, 0]
    T = np.where(np.isnan(q[:, 4]), 293.0, q[:, 4])
    return (lambda t: float(np.interp(t, q[:, 0], q[:, col])), lambda t: float(np.interp(t, q[:, 0], T)),
            float(q[:, col].sum() * dt))


def room(q, K=K0, col=7, **kw):
    f, T, kg = leak_of(q, col)
    t, z, o, temp = A.layers(f, T, K, dt=min(0.01, 0.0045 / K), **kw)
    at = {h: o[:, int(np.argmin(abs(z - h)))] for h in (0.5, 1.5, 2.6)}
    seen = A.lagged(t, at[1.5], TAU)
    return dict(t=t, z=z, o=o, T=temp, at=at, seen=seen, kg=kg, m3=kg / A.WARM, mean=float(A.mean_oxygen(kg / A.WARM)),
                low={h: A.first_below(t, at[h], 18.0) for h in at}, alarm=A.first_below(t, seen, 19.5))


def rec(value, unit, note, tag="computed"):
    return {"value": value, "unit": unit, "note": note, "tag": tag, "source": "companion/ch65/run.py", "retrieved": "2026-12-24"}


def main():
    # b: short pipe by hand
    S = math.pi * V.BORE**2 / 4
    out = [f"cross-section {S:.4f} m2, flow {FLOW} kg/s"]
    for T in (10, 20, 50):
        rho = V.density(V.P0, T)
        q = FLOW**2 / (2 * rho * S**2)
        out.append(f"{T} K: density {rho:.2f} kg/m3, speed {FLOW/rho/S:.0f} m/s, q {q/1e3:.2f} kPa, "
                   f"3 m and 1 bend {V.simple(FLOW, T, length=3, bends=1)/1e3:.1f} kPa, 20 m and 4 bends {V.simple(FLOW, T)/1e3:.1f} kPa")
    out.append(f"factor of 3 m, 1 bend: {1.5+.02*3/.25+.3:.2f}; of 20 m, 4 bends: {1.5+.02*20/.25+1.2:.2f}")
    out.append("bore 200 mm instead of 250 mm, factor 1/S^2: " + f"{(250/200)**4:.2f}")
    save("b_short", out)

    # c: the long pipe
    base = V.quench(openings=(HOLE,), dx=0.25, dt=0.05)
    i = int(base[:, 2].argmax())
    jm = int(base[:, 1].argmax())
    out = [f"largest pressure in the vessel {base[i,2]/1e3:.0f} kPa at {base[i,0]:.1f} s; largest flow {base[jm,1]:.1f} kg/s at {base[jm,0]:.1f} s, "
           f"pressure then {base[jm,2]/1e3:.0f} kPa",
           "t s, flow kg/s, vessel kPa, gas at 3 m K, gas at outlet K, wall at 3 m K"]
    for t in (2, 3, 4, 5.5, 7, 8.7, 10, 12, 15, 20):
        r = base[round(t / 0.05)]
        out.append(f"{t:5.1f} {r[1]:6.1f} {r[2]/1e3:6.0f} {r[4]:6.0f} {r[5]:6.0f} {r[6]:6.0f}")
    warm = V.steady(9.0, wall=293.15)[1]
    out.append(f"warm wall, 9 kg/s: gas after 1 m {warm[10]:.1f} K, 3 m {warm[30]:.0f} K, 10 m {warm[100]:.0f} K, 20 m {warm[200]:.0f} K; "
               f"film {V.film(9.0, 10.0):.0f} W/(m2 K)")
    kgm = V.STEEL * math.pi * V.BORE * V.WALL
    out.append(f"pipe {kgm:.1f} kg/m; heat of steel 293 to 10 K {np.trapezoid(V._C[V._T >= 10], V._T[V._T >= 10])/1e3:.0f} kJ/kg, "
               f"20 m {20*kgm*np.trapezoid(V._C[V._T >= 10], V._T[V._T >= 10])/1e6:.1f} MJ")
    cases = [("base", {}), ("length 10 m, 2 bends", dict(length=10, bends=2)), ("length 40 m, 4 bends", dict(length=40)),
             ("8 bends", dict(bends=8)), ("bore 200 mm", dict(bore=.2)), ("bore 300 mm", dict(bore=.3)), ("wall 3 mm", dict(wall=3e-3)),
             ("gas enters with 20 K", dict(t_in=20)), ("half heat transfer to the gas", dict(factor=.5)), ("double", dict(factor=2)),
             ("outlet 70 % open", dict(free=.7)), ("outlet 50 % open", dict(free=.5)),
             ("half flow", dict(scale=.5, end=45)), ("double flow", dict(scale=2))]
    peaks = {}
    for name, kw in cases:
        q = V.quench(**kw)
        peaks[name] = q[:, 2].max() / 1e3
        out.append(f"{name:32s} {peaks[name]:6.0f} kPa at {q[q[:,2].argmax(),0]:.1f} s")
    # weaker heating: the formula of the film is made for walls only a little hotter than the gas
    out.append("heating of the gas: vessel kPa at s, outlet clear | 70 % open, kg into the room")
    heat = {}
    for name, kw in (("formula", {}), ("x 0.65", dict(factor=.65)), ("ratio^-0.3", dict(power=-.3)), ("ratio^-0.5", dict(power=-.5))):
        a, b = V.quench(openings=(HOLE,), **kw), V.quench(openings=(HOLE,), free=FREE, **kw)
        heat[name] = (a[:, 2].max() / 1e3, a[a[:, 2].argmax(), 0], b[:, 2].max() / 1e3, leak_of(b)[2])
        out.append(f"  {name:12s} {heat[name][0]:.0f} at {heat[name][1]:.1f} | {heat[name][2]:.0f}, {heat[name][3]:.1f}")
    # maker's table: straight pipe, 250 mm
    x, T, p, v = V.steady(FLOW, wall=293.15)
    G2 = (FLOW / S) ** 2
    for (a, b, ge), bend in zip(GE_10IN, GE_LONG90):
        k = (x[1:] <= b + 1e-9) & (x[1:] > a)
        own = np.mean(0.02 / V.BORE * G2 / 2 / V.density(V.P0, (T[1:] + T[:-1])[k] / 2)) / 1e3
        out.append(f"maker {a:.1f}-{b:.1f} m: {ge} kPa/m, long bend {bend} kPa; own, warm wall, density at 1 atm: {own:.2f} kPa/m")
    total = sum((b - a) * g for a, b, g in GE_10IN) + 1.71 * 2.382 + 2.563 + 2 * 4.345 + 5.892
    out.append(f"maker's table for 20 m of 250 mm with bends at 2.5, 7.5, 12, 17.5 m: {total:.0f} kPa")
    save("c_long", out)
    weak = V.quench(dx=0.25, dt=0.05, power=-0.5)
    write_csv("ch65-pipe.csv", ("t", "flow", "kpa", "low", "tgas", "tout", "twall"),
              [(r[0], r[1], r[2] / 1e3, w[2] / 1e3, r[4], r[5], r[6]) for r, w in zip(base[40:411:2], weak[40:411:2])])

    # d: opening and blocked outlet
    q7 = V.quench(openings=(HOLE,), free=FREE, dx=0.25, dt=0.05)
    out, table = ["outlet, opening cm2: peak at 3 m kPa, leaked kg, m3 at 20 C, share of all helium %"], {}
    total = q7[:, 1].sum() * 0.05
    for free, q in ((1.0, base), (FREE, q7)):
        kg = q[:, 7].sum() * 0.05
        table[free] = kg
        out.append(f"{free:.1f} {HOLE*1e4:.0f}: {q[:,3].max()/1e3:.0f} kPa (vessel {q[:,2].max()/1e3:.0f}), {kg:.1f} kg, {kg/A.WARM:.0f} m3, {100*kg/total:.1f} %")
    areas = [1e-4, 2e-4, 5e-4, 1e-3, 2e-3]
    q5 = V.quench(openings=areas, free=FREE)
    for n, a in enumerate(areas):
        kg = q5[:, 7 + n].sum() * 0.1
        out.append(f"  {a*1e4:4.0f} cm2: {kg:5.2f} kg {kg/A.WARM:5.1f} m3, mean oxygen {A.mean_oxygen(kg/A.WARM):.1f} %")
    k = int(q7[:, 7].argmax())
    r = q7[k]
    rho = V.density(V.P0 + r[3], r[4])
    out.append(f"largest leak {r[7]:.2f} kg/s at {r[0]:.1f} s: {r[3]/1e3:.0f} kPa, {r[4]:.1f} K, density {rho:.1f}; "
               f"simple formula {0.6*HOLE*math.sqrt(2*rho*r[3]):.2f} kg/s; volume at 20 C {r[7]/A.WARM:.1f} m3/s")
    out.append(f"hand: 100 kPa, 15 K: density {V.density(V.P0+1e5,15):.2f}, simple {0.6*HOLE*math.sqrt(2e5*V.density(V.P0+1e5,15)):.2f} kg/s, with compressibility {V.nozzle(V.P0+1e5,15,HOLE):.2f}")
    out.append(f"mean temperature of the leaking gas {np.nansum(q7[:,7]*np.nan_to_num(q7[:,4]))/q7[:,7].sum():.0f} K")
    save("d_leak", out)
    write_csv("ch65-leak.csv", ("t", "clear", "blocked"), [(a[0], a[7], b[7]) for a, b in zip(base[40:411:2], q7[40:411:2])])

    # e: mixing
    eq = A.equal_density()
    out = [f"helium as heavy as air at {eq:.1f} K; density of air {A.AIR:.3f}, helium {A.WARM:.4f} kg/m3",
           f"1 kg at 15 K: {1/A.WARM:.2f} m3 when warm; adds {A.volume_added(15):.2f} m3 to a room before the walls heat it",
           "oxygen %: density over that of room air for helium at 10, 15, 50, 293 K; temperature at 15 K"]
    masses = np.geomspace(1e-4, 30, 120)
    for goal in (19.5, 18, 15, 12, 10, 5, 2):
        m = (20.9 / goal - 1) * A.MH / A.MA
        row = [A.mixture(m, T)[2] / A.AIR for T in (10, 15, 50, 293.15)]
        out.append(f"{goal:5.1f}: " + " ".join(f"{x:.2f}" for x in row) + f"   {A.mixture(m,15)[1]-273.15:.0f} C, {1e3*m:.0f} g per kg air")
    save("e_mix", out)
    write_csv("ch65-mix.csv", ("o", "a", "b", "c", "d"),
              [(A.mixture(m, 15)[0],) + tuple(A.mixture(m, T)[2] / A.AIR for T in (10, 15, 50, 293.15)) for m in masses])

    # f: jet, layers
    out = ["jet, opening 10 cm2, helium 15 K, slope 0.24 (nozzle) / 0.31 (opening in the wall of a pipe): oxygen on the centre line"]
    for x in (0.5, 1, 2, 3, 5, 7):
        out.append(f"{x:4.1f} m: " + " / ".join(f"{A.jet(x, HOLE, 15, s)[0]:.1f}" for s in (.24, .31)) + f" %, {A.jet(x, HOLE, 15)[1]-273.15:.0f} C")
    out.append("18 % reached at " + ", ".join(f"{A.reach(18, HOLE, 15, s):.1f}" for s in (.24, .31)) + " m; for 5 and 1 cm2 " + f"{A.reach(18, 5e-4, 15):.1f}, {A.reach(18, 1e-4, 15):.1f} m")
    d = math.sqrt(4 * HOLE / math.pi)
    out.append(f"diameter {100*d:.1f} cm, density of the gas {V.density(V.P0,15):.2f}, effective diameter {100*d*math.sqrt(V.density(V.P0,15)/A.AIR):.1f} cm")
    half = 49 * 1.4
    m3 = table[FREE] / A.WARM
    out.append(f"by hand: {m3:.0f} m3 in 142 m3: {A.mean_oxygen(m3):.1f} %; only in the upper 1.4 m ({half:.0f} m3): {A.mean_oxygen(m3, half):.1f} %")
    runs = {K: room(q7, K) for K in (0.003, 0.03, 0.1, 0.3, 1.0)}
    out.append("mixing m2/s: first time below 18 % at 0.5, 1.5, 2.6 m; alarm of the sensor (15 s, 19.5 %) at 1.5 m; oxygen there then; after 60 s at 0.5, 1.5, 2.6 m")
    for K, r in runs.items():
        n = int(np.argmin(abs(r["t"] - r["alarm"])))
        out.append(f"{K:6.3f}: " + " ".join(f"{r['low'][h]:5.1f}" for h in (0.5, 1.5, 2.6)) + f" | {r['alarm']:5.1f} s, {r['at'][1.5][n]:.1f} % | "
                   + " ".join(f"{r['at'][h][-1]:.1f}" for h in (0.5, 1.5, 2.6)) + f" | coldest layer {r['T'].min()-273.15:.0f} C")
    story = runs[K0]
    n = int(q7[:, 7].argmax())
    speed = math.sqrt(2 * V.CP * q7[n, 4] * (1 - (V.P0 / (V.P0 + q7[n, 3])) ** 0.4))
    thrust = q7[n, 7] * speed
    out.append(f"jet at the peak: {q7[n,7]:.2f} kg/s, {speed:.0f} m/s, {thrust:.0f} N; carries " + ", ".join(f"{A.entrained(z, thrust):.0f}" for z in (3, 5)) + f" kg/s of air at 3 and 5 m; room {A.AIR*A.VOLUME:.0f} kg")
    for K in (0.03, 0.1, 0.3, 1.0):
        d = room(q7, K, down=True)
        out.append(f"jet points down, {K}: " + " ".join(f"{d['low'][h]:5.1f}" for h in (0.5, 1.5, 2.6)) + f" | {d['alarm']:5.1f} s")
    flow = []
    room(q7, K0, out=flow)
    q = float(np.convolve(flow, np.ones(50) / 50, "valid").max())
    out.append(f"air pushed out of the room: up to {q:.1f} m3/s; " + "; ".join(f"openings {g} m2: {A.push(0.9, g):.0f} Pa, {2*A.push(0.9, g):.0f} N on 2 m2" for g in (0.05, 0.25)))
    save("f_room", out)
    pick = [int(np.argmin(abs(story["t"] - t))) for t in (4, 6, 10, 15, 20)]
    out = ["height m, oxygen % at 4, 6, 10, 15, 20 s (mixing 0.1 m2/s)"]
    for j in range(28, -1, -4):
        out.append(f"{story['z'][j]:.2f} " + " ".join(f"{story['o'][n, j]:5.1f}" for n in pick))
    save("f_map", out)
    for K, tag in ((0.003, "slow"), (0.1, "story"), (1.0, "fast")):
        r = runs[K]
        s = max(1, round(0.5 / (r["t"][1] - r["t"][0])))
        write_csv(f"ch65-room-{tag}.csv", ("t", "low", "nose", "high", "seen"),
                  [(r["t"][n], r["at"][0.5][n], r["at"][1.5][n], r["at"][2.6][n], r["seen"][n]) for n in range(0, len(r["t"]), s) if r["t"][n] <= 40.3])

    # range of the answer, one change at a time
    out = ["change: kg, m3, mean %, below 18 % at 2.6 and 1.5 m, alarm s"]
    changes = [("nothing", q7, {}), ("outlet clear", base, {}), ("opening 5 cm2", V.quench(openings=(5e-4,), free=FREE), {}),
               ("opening 20 cm2", V.quench(openings=(2e-3,), free=FREE), {}),
               ("half flow", V.quench(openings=(HOLE,), free=FREE, scale=.5, end=45), {}), ("double flow", V.quench(openings=(HOLE,), free=FREE, scale=2), {}),
               ("air leaves near the floor", q7, dict(outlet="bottom")), ("walls give twice the heat", q7, dict(film=10.0)),
               ("opening at 1.0 m", q7, dict(height=1.0)), ("jet points down", q7, dict(down=True)),
               ("weaker heating", V.quench(openings=(HOLE,), free=FREE, power=-.5), {}),
               ("joint at the magnet", V.quench(openings=(HOLE,), free=FREE, place=0.0), {})]
    for name, q, kw in changes:
        r = room(q, **kw)
        out.append(f"{name:28s} {r['kg']:.1f} {r['m3']:.0f} {r['mean']:.1f} | {r['low'][2.6]:.1f} {r['low'][1.5]:.1f} | {r['alarm']:.1f}")
        if name == "half flow":
            r = room(q, end=90.0); out.append(f"   the same to 90 s: {r['low'][2.6]:.1f} {r['low'][1.5]:.1f} | {r['alarm']:.1f}")
    save("j_answer", out)

    # g: sensor
    out = []
    for tau in (5.0, 10.0, 15.0, 20.0, 30.0):
        t = A.first_below(story["t"], A.lagged(story["t"], story["at"][1.5], tau), 19.5)
        out.append(f"time constant {tau:.0f} s: alarm {t:.1f} s, oxygen at the sensor then {story['at'][1.5][int(np.argmin(abs(story['t']-t)))]:.1f} %")
    out.append(f"without lag {A.first_below(story['t'], story['at'][1.5], 19.5):.1f} s; near the ceiling with 15 s: "
               f"{A.first_below(story['t'], A.lagged(story['t'], story['at'][2.6], 15.0), 19.5):.1f} s")
    out.append(f"step from 20.9 to 15 %, 15 s: 19.5 % after {15*math.log(5.9/4.5):.1f} s; to 10 %: {15*math.log(10.9/9.5):.1f} s; to 19.3 %: {15*math.log(1.6/.2):.0f} s")
    out.append("capillary sensor, true -> reading: " + ", ".join(f"{x} -> {float(A.capillary(x)):.1f}" for x in (19.5, 18, 16, 14, 12, 10)))
    out.append("the same with the measured exponent 0.65: " + ", ".join(f"{x} -> {float(A.capillary(x, .65)):.1f}" for x in (19.5, 18, 16, 14, 12, 10)))
    for n in (0.5, 0.65):
        for level in (19.5, 18.0):
            a, b = 5.0, 20.9
            for _ in range(60):
                m = (a + b) / 2
                a, b = (m, b) if A.capillary(m, n) < level else (a, m)
            out.append(f"exponent {n}: reads {level} when the true value is {a:.1f} %")
    day = read("ch25", "boiloff_cooler_off")
    gas = day * 1e-3 * V.density(V.P0, 293.15) ** -1 * 124.7
    out.append(f"cooler off: {day:.0f} L/day, {gas:.0f} m3/day, {gas/24:.1f} m3/h; into 142 m3 without ventilation 19.5 % after {A.VOLUME*math.log(20.9/19.5)/(gas/24):.1f} h, "
               f"18 % after {A.VOLUME*math.log(20.9/18)/(gas/24):.1f} h; with 12 air changes {20.9*(1-gas/24/(12*A.VOLUME+gas/24)):.2f} %")
    peak = q7[k, 7] / A.WARM
    out.append(f"exhaust 34 m3/min = {34/60:.2f} m3/s against {peak:.1f} m3/s: steady {20.9*max(0,1-peak/(34/60)):.1f} % (helium flow larger than the fan)"
               f" ; mean leak {m3/18:.1f} m3/s")
    save("g_sensor", out)

    # h: cold
    n80 = base[np.nonzero(base[:, 6] < 80)[0][0], 0]
    save("h_cold", [f"steel pipe 293 to 4 K: {V.C.CONTRACTION['steel']*1e3:.1f} mm per m; 5 m {5*V.C.CONTRACTION['steel']*1e3:.0f} mm, 20 m {20*V.C.CONTRACTION['steel']*1e3:.0f} mm; "
                    f"if held at both ends 200 GPa x strain = {200e3*V.C.CONTRACTION['steel']:.0f} MPa",
                    f"wall at 3 m below 80 K after {n80:.1f} s"])

    # k: small volumes
    out = ["litres: m3 at 20 C; mean oxygen in 142, 60, 30 m3"]
    for L in (0.7, 7, 20, 1500):
        g = L * 1e-3 * 124.7 / A.WARM
        out.append(f"{L:6.1f}: {g:7.2f} m3; " + " ".join(f"{A.mean_oxygen(g, v):.1f}" for v in (A.VOLUME, 60, 30)))
    out.append("litres that bring 60, 30, 10 m3 to 18 %: " + ", ".join(f"{v*math.log(20.9/18)*A.WARM/124.7*1e3:.1f}" for v in (60, 30, 10)))
    save("k_small", out)

    publish("ch65", {
        "story_leaked_mass": rec(round(table[FREE], 1), "kg", "helium into the room; opening 10 cm2 in the pipe 3 m from the magnet, outlet 70 % open, 250 mm, 20 m, flow of chapter 24"),
        "story_leaked_share": rec(round(table[FREE] / total, 3), "", "same case, share of the helium of the magnet"),
        "story_leaked_volume": rec(round(m3), "m3", "same case, at 20 degrees C"),
        "story_mean_oxygen": rec(round(float(A.mean_oxygen(m3)), 1), "%", "same case, fully mixed in 142 m3, gas at 20 degrees C"),
        "story_time_18_nose": rec(round(story["low"][1.5]), "s", "oxygen at 1.5 m below 18 %, mixing 0.1 m2/s; 11 to 18 s for 0.03 to 1 m2/s, never for 0.003; not a time to stay"),
        "story_time_alarm": rec(round(story["alarm"]), "s", "sensor at 1.5 m, time constant 15 s, level 19.5 %; not a time to stay"),
        "vent_peak_pressure": rec(round(base[i, 2] / 1e3), "kPa", "vessel over atmosphere, pipe 250 mm, 20 m, 4 bends, warm at the start; heating after Dittus and Boelter, upper end of the range 50 to 80; about 5.5 s"),
        "vent_peak_pressure_low": rec(round(heat["ratio^-0.5"][0]), "kPa", "same pipe, heat transfer weakened by (T_wall/T_gas)^-0.5; about 8 s, not after the largest flow"),
        "story_leaked_mass_high": rec(round(heat["ratio^-0.5"][3], 1), "kg", "as story_leaked_mass with this weaker heating"),
        "story_time_18_nose_down": rec(round(room(q7, down=True)["low"][1.5]), "s", "as story_time_18_nose, jet points to the floor; not a time to stay"),
        "jet_reach_18": rec(round(A.reach(18, HOLE, 15), 1), "m", "oxygen below 18 % on the centre line of the free jet; opening 10 cm2 in the wall of a pipe, helium 15 K; 11.2 m for a nozzle"),
        "sensor_reading_error_level_measured": rec(17.9, "%", "as sensor_reading_error_level with the exponent 0.65 measured at Jefferson Lab"),
        "vent_peak_pressure_blocked": rec(round(q7[:, 2].max() / 1e3), "kPa", "same pipe, 70 % of the outlet open"),
        "equal_density_temperature": rec(round(eq, 1), "K", "helium gas as dense as air at 20 degrees C"),
        "net_volume_cold_helium": rec(round(A.volume_added(15), 1), "m3/kg", "volume that 1 kg of helium at 15 K adds before walls give heat"),
        "sensor_reading_error_level": rec(18.5, "%", "true oxygen when a capillary sensor set in air reads 19.5 % in a mixture with helium"),
    })


def own_case(hole, free, mixing):
    """Your own case: opening in cm2, open part of the outlet, exchange between layers in m2/s."""
    q = V.quench(openings=(hole * 1e-4,), free=free)
    r = room(q, mixing)
    print(f"vessel {q[:,2].max()/1e3:.0f} kPa, leak {r['kg']:.1f} kg = {r['m3']:.0f} m3, mean oxygen {r['mean']:.1f} %")
    print(f"below 18 %: at 2.6 m after {r['low'][2.6]:.0f} s, at 1.5 m after {r['low'][1.5]:.0f} s; alarm after {r['alarm']:.0f} s (nan: not in 60 s)")


if __name__ == "__main__":
    if "--hole" in sys.argv:
        import argparse
        p = argparse.ArgumentParser()
        p.add_argument("--hole", type=float, default=10.0)
        p.add_argument("--free", type=float, default=FREE)
        p.add_argument("--mixing", type=float, default=K0)
        a = p.parse_args()
        own_case(a.hole, a.free, a.mixing)
    else:
        main()
