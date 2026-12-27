"""Chapter 31: the gradient power amplifier. Energy, switching, ripple, current loop, pre-emphasis, losses, faults, choice:

    python companion/ch31/amplifier.py

Coil values come by name from chapter 29. Switch values are read from two data sheets (wolfspeed2025cas380, infineon2013fd1000).
"""
from __future__ import annotations

import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import publish, read, write_csv, write_output  # noqa: E402

GBAR = 42.577e6                                                       # Hz/T
G, S = read("ch29", "clinical_gradient"), read("ch29", "clinical_slew")
AX = {n: {"eta": read("ch29", f"clinical_{n}_efficiency"), "L": read("ch29", f"clinical_{n}_inductance"),
          "R": read("ch29", f"clinical_{n}_resistance"), "hot": read("ch29", f"clinical_{n}_resistance_hot"),
          "I": read("ch29", f"clinical_{n}_current"),
          "built": read("ch29", f"clinical_{n}_resistance_built"), "built_hot": read("ch29", f"clinical_{n}_resistance_built_hot")} for n in "xyz"}
Y = AX["y"]
ETA, L, R, IM = Y["eta"], Y["L"], Y["R"], Y["I"]
RAMP, FLAT, GAP = G / S, 20e-3, 10e-3                                 # the pair of the scene
V0, CAP, SUPPLY = read("ch29", "clinical_voltage_max"), 3.5e-3, 20e3   # A-900: two banks of 7 mF in series, 20 kW
FSW, T = 31250.0, 8e-6                                                # wang2016sic: 31.25 kHz, 125 kHz at the output
BUS = 2600.0                                                          # full bank of the design, two bridges in series, A-903
GAIN = 0.35                                                           # share of the error corrected in one step, A-901
STOP = ()                                                             # filled by faults(): rates and times of the hard and the soft stop
LEAD_L, LEAD_R = 10e-6, 5e-3                                          # A-902
RMS = 0.0                                                             # filled by answer()
CYC = GBAR * ETA                                                      # cycles per metre for one ampere-second


# ---------------------------------------------------------------- energy
def need(ax, slew=S, hot=True, grad=G):
    a = AX[ax]
    return a["L"] * slew / a["eta"], (a["hot"] if hot else a["R"]) * grad / a["eta"]


def energy():
    didt, e = S / ETA, L * IM**2 / 2
    vl = L * didt
    lines = [f"y coil: dI/dt {didt / 1e6:.3f} A/us, L dI/dt {vl:.0f} V, RI cold {R * IM:.0f} V, top of the ramp {vl + R * IM:.0f} V, "
             f"power there {(vl + R * IM) * IM / 1e6:.2f} MW, flat {R * IM**2 / 1e3:.0f} kW, down, first moment {(-vl + R * IM) * IM / 1e6:.2f} MW",
             f"energy in the coil {e:.0f} J; mean power of the ramp {e / RAMP / 1e6:.2f} MW; heat in one ramp {R * IM**2 * RAMP / 3:.1f} J",
             f"capacitor {CAP * 1e3:.1f} mF at {V0:.0f} V: {CAP * V0**2 / 2:.0f} J; after giving {e:.0f} J: {math.sqrt(V0**2 - 2 * e / CAP):.0f} V",
             f"230 V outlet, 3.7 kW, with the same coil: {e / 3700 * 1e3:.0f} ms for {e:.0f} J"]
    lines += [f"{n}: needs {sum(need(n, hot=False)):.0f} V cold, {sum(need(n)):.0f} V hot" for n in "xyz"]
    # echo-planar train of chapter 15 read along y
    rms = read("ch15", "head_epi_rms_gradient") / ETA
    top = read("ch15", "head_epi_peak_gradient") / ETA
    sl = read("ch15", "head_epi_slew") / ETA
    lines.append(f"head EPI on y: top {top:.0f} A, rms {rms:.0f} A, volts {L * sl + Y['hot'] * top:.0f}, peak {(L * sl + Y['hot'] * top) * top / 1e3:.0f} kW, "
                 f"heat hot {Y['hot'] * rms**2 / 1e3:.1f} kW, energy {L * top**2 / 2:.0f} J, ratio {(L * sl + Y['hot'] * top) * top / (Y['hot'] * rms**2):.0f}")
    write_output(__file__, "a_energy", lines)
    rows = []
    for x in np.linspace(0, 1.4e-3, 1401):
        up = x < RAMP
        down = 1e-3 <= x < 1e-3 + RAMP
        i = IM * (x / RAMP if up else 1 if x < 1e-3 else max(0, 1 - (x - 1e-3) / RAMP))
        v = R * i + (vl if up else -vl if down else 0)
        rows.append((x * 1e3, i, v, v * i / 1e6))
    write_csv("ch31-energy.csv", ("t", "i", "v", "p"), rows)


# ---------------------------------------------------------------- switches: ripple
def ripple(step, freq, ind=L):
    """largest peak-to-peak ripple: a step of voltage switched at `freq`, half the time on"""
    return step / (4 * ind * freq)


def bridge_wave(kind, m, n=4000):
    """output of the switches over one switching period (in units of the total voltage), command m = mean / total"""
    x = (np.arange(n) + 0.5) / n
    tri = lambda shift: 4 * np.abs((x + shift) % 1 - 0.5) - 1  # noqa: E731
    if kind == "two":
        return np.where(m > tri(0), 1.0, -1.0)
    one = lambda s: ((m > tri(s)).astype(float) - (-m > tri(s)).astype(float))  # noqa: E731
    return one(0) if kind == "halves" else (one(0) + one(0.25)) / 2


def ripple_of(v, total, freq, ind=L):
    i = np.cumsum(v - v.mean()) * total / (ind * freq * len(v))
    return i.max() - i.min(), i - i.mean()


def switching():
    lines = ["hand example 100 V, 1 mH, period 100 us, on 60 us: up "
             f"{(100 - 60) * 60e-6 / 1e-3:.1f} A, down {60 * 40e-6 / 1e-3:.1f} A (load voltage 60 V)"]
    v = BUS
    for kind, st, fr in (("two", 2 * v, FSW), ("halves", v, 2 * FSW), ("four", v / 2, 4 * FSW)):
        sim = max(ripple_of(bridge_wave(kind, m), v, FSW)[0] for m in np.linspace(-.99, .99, 199))
        flat = ripple_of(bridge_wave(kind, R * IM / v), v, FSW)[0]
        lines.append(f"{kind}: step {st:.0f} V at {fr / 1e3:.1f} kHz: worst {ripple(st, fr):.2f} A by formula, {sim:.2f} A by waveform; at the flat top ({R * IM:.0f} V) {flat:.2f} A")
    d = R * IM / (BUS / 2)
    lines.append(f"flat top: share of time on {d:.3f}, ripple {BUS / 2 * d * (1 - d) / (L * 125e3):.2f} A")
    lines.append(f"0.1 A with one bridge, two halves: {v / (8 * L * 0.1) / 1e6:.1f} MHz")
    for td in (.5e-6, 1e-6):
        lines.append(f"switching blanking time {td * 1e6:.1f} us: 4 x {BUS / 2:.0f} V x {td * FSW:.4f} = {2 * BUS * td * FSW:.0f} V; current error until the integral acts {2 * BUS * td * FSW / (GAIN * L / T):.1f} A")
    write_output(__file__, "b_ripple", lines)
    rows, m = [], 0.25
    waves = [bridge_wave(k, m, 800) for k in ("two", "halves", "four")]
    cur = [ripple_of(w, v, FSW)[1] for w in waves]
    for j in range(1600):
        k = j % 800
        rows.append((j / 800 * 32, *[w[k] * v / 1e3 for w in waves], *[c[k] for c in cur]))
    write_csv("ch31-ripple.csv", ("t", "v2", "vh", "v4", "i2", "ih", "i4"), rows)


# ---------------------------------------------------------------- what the image tolerates
def tolerance():
    x = 0.085                                                         # edge of the head, chapter 15
    dk = math.asin(0.05) / (2 * math.pi * x)

    def tri_pp(pp, f):                                                # ampere-seconds, peak to peak, half the time on
        return pp / (8 * f)

    lines = [f"one ampere-second moves k by {CYC:.0f} cycles/m; ghost below 5 % at x = 85 mm: {dk:.4f} cycles/m = {dk / CYC * 1e6:.1f} uA s",
             f"one row of 224 mm: {1 / .224:.2f} cycles/m = {1 / .224 / CYC * 1e3:.2f} mA s"]
    cases = [("two half-bridges together", tri_pp(ripple(2 * BUS, FSW), FSW) / 2), ("two half-bridges in turn", tri_pp(ripple(BUS, 2 * FSW), 2 * FSW) / 2),
             ("two bridges in turn", tri_pp(ripple(BUS / 2, 4 * FSW), 4 * FSW) / 2),
             ("0.3 A for 0.2 ms", .3 * .2e-3), ("0.3 A for 20 ms", .3 * 20e-3)]
    for n, a in cases:
        lines.append(f"{n}: area {a * 1e6:.2f} uA s, k {a * CYC:.4f} cycles/m, phase at 85 mm {2 * math.pi * a * CYC * x:.4f} rad, share of limit {a * CYC / dk:.3f}")
    # direct check: triangular ripple integrated
    v = bridge_wave("four", .25, 4000)
    pp, i = ripple_of(v, BUS, FSW)
    q = np.cumsum(i) / (FSW * 4000)
    lines.append(f"check: ripple {pp:.2f} A pp integrated: {1e6 * (q.max() - q.min()):.3f} uA s pp, formula {1e6 * tri_pp(pp, 125e3):.3f}")
    # frequency limit for 1 A sine
    lines.append(f"amplitude A at frequency f gives A/(2 pi f): 1 A at 1 kHz {1 / (2 * math.pi * 1e3) * 1e6:.0f} uA s, at 125 kHz {1 / (2 * math.pi * 125e3) * 1e6:.2f} uA s")
    write_output(__file__, "d_tolerance", lines)


# ---------------------------------------------------------------- the loop by hand and by theory
# [start: loop]
def hand_loop(g, n=14, e0=10.0):
    """error step by step; the correction is one step late"""
    e = [e0, e0]
    while len(e) < n + 1:
        e.append(e[-1] - g * e[-2])
    return e[:n + 1]
# [end: loop]


def margin(g):
    """phase margin in degrees of e[n+1] = e[n] - g e[n-1]: open loop g z^-1/(z - 1)"""
    w = np.linspace(1e-3, math.pi, 200001)
    z = np.exp(1j * w)
    h = g / z / (z - 1)
    k = np.argmin(np.abs(np.abs(h) - 1))
    return 180 + math.degrees(np.unwrap(np.angle(h))[k]) if np.angle(h[k]) < 0 else math.degrees(np.angle(h[k])) - 180, w[k]


def loop():
    lines = []
    for g in (.1, .25, .35, .5, 1.0, 1.2):
        e = hand_loop(g, 24)
        pm, w = margin(g)
        wc = g / T
        lines.append(f"g = {g}: " + " ".join(f"{v:.1f}" for v in e[:13]) + f" | margin exact {pm:.0f} deg, with delay 1.5 T {90 - math.degrees(wc * 1.5 * T):.0f} deg, crossover {wc / 2 / math.pi / 1e3:.1f} kHz")
    lines.append(f"50 V for 8 us on 400 uH: {50 * 8e-6 / 400e-6:.1f} A; period of the oscillation at g = 1: 6 steps = 48 us = {1 / 48e-6 / 1e3:.1f} kHz")
    kp = GAIN * L / T
    wc = kp / L
    lines += [f"design: K = {kp:.1f} V/A, crossover {wc / 2 / math.pi / 1e3:.2f} kHz, 1/wc {1e6 / wc:.0f} us",
              f"feedback alone on a ramp of {S / ETA / 1e6:.2f} A/us: error {S / ETA / wc:.0f} A; on the flat top without integral {R * IM / kp:.1f} A",
              f"model 1 % wrong in L: {0.01 * S / ETA * L:.0f} V missing, error {0.01 * S / ETA / wc:.1f} A",
              f"bus 10 % lower and not measured: {0.1 * (L * S / ETA):.0f} V missing, error {0.1 * S / ETA / wc:.0f} A",
              f"late by 1.5 steps: {1.5 * T * 1e6:.0f} us, that is {1.5 * T * S / ETA:.0f} A on a ramp"]
    lines.append(f"integral time 200 us takes {math.degrees(math.atan(1 / (wc * 200e-6))):.1f} deg from the margin of {90 - math.degrees(wc * 1.5 * T):.0f} deg")
    write_output(__file__, "e_loop", lines)
    write_csv("ch31-loop.csv", ("n", "slow", "good", "swing", "worse"), list(zip(range(15), *[hand_loop(g) for g in (.1, .25, 1.0, 1.2)])))


# ---------------------------------------------------------------- simulation of the pair of pulses
def trapezoids(slew=S, pulses=2, grad=G, flat=None):
    flat = FLAT if flat is None else flat
    ramp, i = grad / slew, grad / ETA
    pts, t = [(0.0, 0.0)], 0.0
    for _ in range(pulses):
        pts += [(t, 0), (t + ramp, i), (t + ramp + flat, i), (t + 2 * ramp + flat, 0)]
        t += 2 * ramp + flat + GAP
    return np.array(pts), t


def simulate(vbus=V0, cap=CAP, supply=SUPPLY, gain=GAIN, r=R, ind=L, slew=S, forward=True, pulses=2, dt=1e-6, measure_bus=True, drop=None, lerr=0.0, flat=None):
    """averaged model: step T, one step of delay, feed-forward with the coil's values, PI correction, capacitor bank and supply"""
    pts, end = trapezoids(slew, pulses, flat=flat)
    n = int(round((end) / dt))
    per = int(round(T / dt))
    t = np.arange(n) * dt
    ref = np.interp(t, pts[:, 0], pts[:, 1])
    drop = SIC_R if drop is None else drop
    i, vc, acc, cmd, now = 0.0, vbus, 0.0, 0.0, 0.0
    out = np.zeros((n, 4))                                             # current, bank, reference, share of the bank voltage used
    late = np.interp(t - 2 * T, pts[:, 0], pts[:, 1])                  # the current can follow two steps after the command
    kp, full = gain * ind / T, vbus
    old = [0.0, 0.0]
    for k in range(n):
        if k % per == 0:
            now = cmd
            a, b = np.interp([t[k] - T, t[k]], pts[:, 0], pts[:, 1])   # command valid one step later, reference late by 2 T
            err = late[k] - i
            ff = (ind * (1 + lerr) * (b - a) / T + (r + drop) * (a + b) / 2) if forward else 0.0
            want = ff + kp * err + acc
            top = vc if measure_bus else full
            cmd = max(-top, min(top, want))
            if cmd == want:                                            # no integration while the voltage is at its end
                acc += kp * T / 200e-6 * err
            if not measure_bus:
                cmd *= vc / full                                       # the switches give a share of the real bus
        v = max(-vc, min(vc, now))
        i += dt * (v - (r + drop) * i) / ind
        load = v * i + switch_power(abs(i), vc / 2)
        charge = supply if vc < vbus else 0.0
        vc = math.sqrt(max(vc * vc + 2 * dt * (charge - load) / cap, 0))
        out[k] = i, vc, late[k], v / vc
    return t, out


def pair_hand(vbus=V0, cap=CAP, supply=SUPPLY, r=R, loss=None, ind=L):
    """energy ledger of the pair with a pencil: voltages after the first ramp, after the flat top, before the second ramp, after it"""
    e = ind * IM**2 / 2
    w = 0.0 if loss is None else loss
    q = vbus**2
    step = lambda q, joule: q - 2 * joule / cap  # noqa: E731
    a = step(q, e + r * IM**2 * RAMP / 3)
    b = step(a, (r * IM**2 + w - supply) * FLAT)
    c = min(q, step(b, -e + r * IM**2 * RAMP / 3))
    d = min(q, step(c, -supply * GAP))
    f = step(d, e + r * IM**2 * RAMP / 3)
    return [math.sqrt(max(x, 0)) for x in (a, b, c, d, f)]


def pair_numbers(t, o, flat=None):
    period = 2 * RAMP + (FLAT if flat is None else flat) + GAP
    n = int(round(period / (t[1] - t[0])))
    out = []
    for p in (0, 1):
        s = slice(p * n, (p + 1) * n)
        d = o[s, 2] - o[s, 0]
        area = d.sum() * (t[1] - t[0])
        out.append((d[:int(1.5e-3 / 1e-6)].max(), area, o[s, 1].min()))
    return out


def scene():
    t, o = simulate()
    (e1, a1, _), (e2, a2, _) = pair_numbers(t, o)
    h = pair_hand(loss=switch_power(IM, V0 / 2) + SIC_R * IM**2)
    lines = [f"pair on y, cold copper: need {L * S / ETA + (R + SIC_R) * IM:.0f} V of {V0:.0f} V",
             f"first pulse: largest lag {e1:.1f} A, missing area {a1 * 1e3:.3f} mA s; second: {e2:.0f} A, {a2 * 1e3:.2f} mA s = {a2 * CYC:.1f} cycles/m = {a2 * CYC * .224:.1f} rows of 224 mm",
             "by hand, V after first ramp, flat top, down, pause, second ramp: " + ", ".join(f"{v:.0f}" for v in h),
             "simulated at the same moments: " + ", ".join(f"{o[int(x / 1e-6) + 16, 1]:.0f}" for x in (RAMP, RAMP + FLAT, 2 * RAMP + FLAT, 2 * RAMP + FLAT + GAP - 2e-5, 3 * RAMP + FLAT + GAP + 6e-5))]
    lines.append("energy of the bank at these moments: " + ", ".join(f"{CAP * v**2 / 2:.0f}" for v in [V0, *h]))
    lines.append("share of the bank voltage: first flat top at its start %.3f and end %.3f; largest in the second rise %.3f" % (
        o[1300, 3], o[20200, 3], o[30500:30800, 3].max()))
    for w in (20e3, 50e3, 100e3, 115e3):
        lines.append(f"supply {w / 1e3:.0f} kW: second pulse lag {pair_numbers(*simulate(supply=w))[1][0]:.1f} A")
    for f_ in (2e-3, 5e-3, 10e-3, 20e-3, 30e-3):
        lines.append(f"flat top {f_ * 1e3:.0f} ms: second pulse lag {pair_numbers(*simulate(flat=f_), flat=f_)[1][0]:.1f} A")
    k0 = int(round((2 * RAMP + FLAT + GAP) / 1e-6))
    reach = [np.argmax(o[s:, 0] > .995 * IM) for s in (0, k0)]
    lines.append(f"99.5 % of the current after {reach[0]} us and {reach[1]} us")
    for g in (.2, .5, .7):
        tt, oo = simulate(gain=g)
        q = pair_numbers(tt, oo)
        lines.append(f"gain {g}: second pulse lag {q[1][0]:.0f} A, area {q[1][1] * 1e3:.2f} mA s; first {q[0][0]:.1f} A, {q[0][1] * 1e3:.3f} mA s")
    f = slice(int((RAMP + FLAT) / 1e-6), int((2 * RAMP + FLAT + .5e-3) / 1e-6))
    lines.append(f"fall of the first pulse: largest excess {(o[f, 0] - o[f, 2]).max():.0f} A; largest error in the first flat top after 1 ms {np.abs(o[1300:20200, 0] - o[1300:20200, 2]).max():.2f} A")
    mean = (R * IM**2 * (FLAT + 2 * RAMP / 3))
    lines.append(f"heat of one pulse in the coil {mean:.0f} J; copper {read('ch29', 'clinical_y_copper_mass'):.0f} kg warms by {mean / read('ch29', 'clinical_y_copper_mass') / 385:.2f} K")
    # ringing test: feedback only, no bus reading
    write_output(__file__, "scene", lines)
    keep = range(0, 460, 4)
    write_csv("ch31-scene.csv", ("t", "ref", "one", "two"), [((k - 16) * 1e-3, o[k, 2], o[k, 0], o[k0 + k, 0]) for k in keep if k >= 16])
    write_csv("ch31-bus.csv", ("t", "v"), [(k * 1e-3, o[k, 1]) for k in range(0, len(t), 100)])
    write_csv("ch31-share.csv", ("t", "one", "two"), [((k - 16) * 1e-3, 100 * o[k, 3], 100 * o[k0 + k, 3]) for k in range(16, 420, 2)])
    return h


# ---------------------------------------------------------------- pre-emphasis with the terms of chapter 29
def eddy_modes(ax):
    from ch29.coils import coil
    al, tau = coil(ax).modes()
    k = np.abs(al) > 1e-4
    return al[k], tau[k]


def emphasise(ax, pts, end, dt=1e-6):
    """current that keeps the gradient right: I = I_ref + sum e, each e one eddy term"""
    al, tau = eddy_modes(ax)
    t = np.arange(int(end / dt)) * dt
    ref = np.interp(t, pts[:, 0], pts[:, 1])
    d = np.gradient(ref, dt)
    e, cur, der, plain, p = np.zeros(len(al)), np.zeros(len(t)), np.zeros(len(t)), np.zeros(len(t)), np.zeros(len(al))
    for k in range(len(t)):
        cur[k], plain[k] = ref[k] + e.sum(), p.sum()
        der[k] = (d[k] - (e / tau).sum()) / (1 - al.sum())
        e = e + dt * (al * der[k] - e / tau)
        p = p + dt * (al * d[k] - p / tau)
    return t, ref, cur, der, plain


def field():
    lines, extra = [], {}
    pts, end = trapezoids()
    for ax in "xyz":
        a = AX[ax]
        q = pts * np.array([1, (G / a["eta"]) / IM])
        t, ref, cur, der, plain = emphasise(ax, q, end)
        i0 = a["I"]
        k = lambda s: int(s / 1e-6)  # noqa: E731
        more = np.max(np.abs(a["L"] * (der - np.gradient(ref, 1e-6)) + a["built_hot"] * (cur - ref)))
        vmax = np.max(a["L"] * der + a["built_hot"] * cur)
        extra[ax] = (vmax - need(ax)[0] - a["built_hot"] * a["I"], cur.max() - i0)
        lines.append(f"{ax}: without pre-emphasis missing after the ramp {100 * plain[k(RAMP)] / i0:.2f} %, 1 ms later {100 * plain[k(RAMP + 1e-3)] / i0:.2f} %, 20 ms {100 * plain[k(RAMP + .0195)] / i0:.2f} %; "
                     f"left over 1 ms after the pulse {-1 * 100 * plain[k(2 * RAMP + FLAT + 1e-3)] / i0:.2f} %; area missing in the flat top {plain[k(RAMP):k(RAMP + FLAT)].sum() * 1e-6 * 1e3:.0f} mA s; "
                     f"extra current {cur.max() - i0:.0f} A, extra voltage at the worst moment {vmax - need(ax)[0] - a['built_hot'] * a['I']:.0f} V (largest anywhere {more:.0f} V)")
        if ax == "y":
            write_csv("ch31-field.csv", ("t", "missing", "extra"), [(t[j] * 1e3, 100 * (1 - plain[j] / i0), 100 * cur[j] / i0) for j in range(k(RAMP), k(RAMP + FLAT), 100)])
    write_output(__file__, "g_field", lines)
    return extra


# ---------------------------------------------------------------- losses of the switches
# wolfspeed2025cas380, figure 12: E_on + E_off at 1200 V, 25 C, no external gate resistor; E_rr 2.4 mJ; table: 2.86 mohm at 25 C, 6.33 at 175 C
SIC_E = np.array([(20, 7.0), (100, 9.2), (200, 12.0), (300, 15.7), (400, 20.0), (500, 25.4), (600, 31.5), (720, 39.0)])
SIC_ERR, SIC_VREF, SIC_PAR = 2.4, 1200.0, 3
SIC_RON = 2.86e-3 * 1.63                                              # at 125 C, figure 2
SIC_R = 4 * SIC_RON / SIC_PAR                                         # four switches in the path, three modules in parallel
SIC_RTH = 0.079
SIC_GATE = (13.0, 21.0, 29.0, 50.0)                                   # mJ, figure 15, 0, 1, 2, 5 ohm outside
SIC_GATE_ERR = 0.8                                                    # mJ, figure 16, 2 ohm, 1200 V
# infineon2013fd1000, figures of page 5 and table: 900 V, 125 C
IGBT_E = np.array([(230, 90 + 80), (400, 150 + 128), (600, 215 + 180), (800, 292 + 238), (1000, 390 + 295), (1200, 505 + 345), (1400, 640 + 400)])
IGBT_ERR, IGBT_VREF = 205.0, 900.0
IGBT_V = np.array([(0, .75), (200, 1.25), (400, 1.57), (600, 1.85), (800, 2.10), (1000, 2.35), (1200, 2.62), (1400, 2.87)])


def switch_power(i, vb, kind="sic", f=FSW):
    """switching loss of the whole amplifier (four half-bridges), W, at current i and voltage vb of one bridge"""
    if i < 1:
        return 0.0
    if kind == "sic":
        e = SIC_PAR * (np.interp(i / SIC_PAR, *SIC_E.T) + SIC_ERR) * vb / SIC_VREF
    else:
        e = (np.interp(i, *IGBT_E.T) + IGBT_ERR * min(1, i / 1000)) * vb / IGBT_VREF
    return 4 * f * e * 1e-3


def conduct(i, kind="sic"):
    return SIC_R * i * i if kind == "sic" else 4 * np.interp(i, *IGBT_V.T) * i


def losses():
    vb, lines = BUS / 2, []
    rms, epi = read("ch15", "head_epi_rms_gradient") / ETA, read("ch15", "head_epi_peak_gradient") / ETA
    for i, n in ((IM, "full current"), (rms, "current equal to the rms of the head EPI")):
        for kind, name in (("sic", "SiC"), ("igbt", "IGBT")):
            lines.append(f"{n} {i:.0f} A, {name}: conduction {conduct(i, kind) / 1e3:.2f} kW ({conduct(i, kind) / i:.1f} V), switching at 31.25 kHz {switch_power(i, vb, kind) / 1e3:.1f} kW, "
                         f"per turn on and off of one half-bridge {switch_power(i, vb, kind) / 4 / FSW * 1e3:.0f} mJ")
    for kind in ("sic", "igbt"):
        f = conduct(IM, kind) / (switch_power(IM, vb, kind) / FSW)
        lines.append(f"{kind}: switching equals conduction at {f / 1e3:.1f} kHz")
    a = conduct(IM, "sic") + switch_power(IM, vb)
    per = SIC_RON * (IM / 3)**2 / 2 + switch_power(IM, vb) / 24 * 1.0
    lines += [f"linear stage at {BUS:.0f} V and flat top: {(BUS - R * IM) * IM / 1e6:.2f} MW lost, {R * IM**2 / 1e3:.0f} kW in the coil",
              f"SiC total at full current {a / 1e3:.1f} kW; efficiency at the flat top {R * IM**2 / (R * IM**2 + a):.3f}; at the end of the ramp {1 - a / ((L * S / ETA + R * IM) * IM):.4f}",
              f"heat of one switch position of one module at full current without end {per:.0f} W, {per * SIC_RTH:.0f} K above the case",
              f"per position if the current stays in one direction (all switching loss in one half): conduction {SIC_RON * (IM / 3)**2 / 2:.0f} W, switching up to {switch_power(IM, vb) / 12:.0f} W, {(SIC_RON * (IM / 3)**2 / 2 + switch_power(IM, vb) / 12) * SIC_RTH:.0f} K"]
    gate = (SIC_GATE[2] / SIC_GATE[0] * np.interp(IM / 3, *SIC_E.T) + SIC_GATE_ERR) / (np.interp(IM / 3, *SIC_E.T) + SIC_ERR)
    sw = switch_power(IM, vb) * gate
    one = SIC_RON * (IM / 3)**2 / 2 + sw / 12
    lines += [f"SiC with 2 ohm outside the gate: energy x {gate:.2f}, switching {sw / 1e3:.1f} kW, silicon / SiC {switch_power(IM, vb, 'igbt') / sw:.0f} instead of {switch_power(IM, vb, 'igbt') / switch_power(IM, vb):.0f}",
              f"hottest position then {one:.0f} W, {one * SIC_RTH:.0f} K above the case"]
    for kind in ("sic", "igbt"):
        lines.append(f"{kind} at {rms:.0f} A: switching equals conduction at {conduct(rms, kind) / (switch_power(rms, vb, kind) / FSW) / 1e3:.1f} kHz")
    write_output(__file__, "h_losses", lines)
    fs = np.geomspace(1, 100, 60)
    write_csv("ch31-loss.csv", ("f", "sic", "igbt"), [(f, (conduct(rms) + switch_power(rms, vb, "sic", f * 1e3)) / 1e3, (conduct(rms, "igbt") + switch_power(rms, vb, "igbt", f * 1e3)) / 1e3) for f in fs])


# ---------------------------------------------------------------- faults
def faults():
    v, e, R = BUS, L * IM**2 / 2, Y["built"]
    t_open = L / R * math.log(1 + R * IM / v)
    lines = [f"all switches off: coil against {v:.0f} V, zero after {t_open * 1e6:.0f} us, first slew {(v + R * IM) * ETA / L:.0f} T/m/s, mean {G / t_open:.0f}",
             f"short across the coil by two switches: time constant {L / (R + SIC_R) * 1e3:.1f} ms, first slew {(R + SIC_R) * IM * ETA / L:.1f} T/m/s; 1 % left after {L / (R + SIC_R) * math.log(100) * 1e3:.0f} ms",
             f"command stuck at full voltage: {v / L / 1e6:.2f} A/us; from 0 to 1300 A in {1300 * L / v * 1e6:.0f} us; from 1200 to 1300 A in {99 * L / (v - R * 1250) * 1e6:.0f} us",
             f"bank separated, 10 uF left: {math.sqrt(v**2 + 2 * e / 10e-6) / 1e3:.1f} kV",
             f"short in one half-bridge: {BUS / 2:.0f} V over 50 nH: {BUS / 2 / 50e-9 / 1e9:.0f} A/ns without limit; IGBT sheet: 4000 A, at most 10 us; energy 1000 V x 4000 A x 10 us = {1000 * 4000 * 10e-6:.0f} J"]
    e_y, thr = read("ch29", "clinical_y_body_e_field"), lambda ts: 2.2 * (1 + .36e-3 / ts)
    lines.append(f"field in the model body of chapter 29, y, over the mean threshold: all off {e_y * G / t_open / thr(t_open):.2f}; short {e_y * (R + SIC_R) * IM * ETA / L / 2.2:.2f} (threshold of a long ramp)")
    for s_, swing in ((59.0, G), (100.0, G), (140.0, G), (200.0, G), (59.0, 2 * G)):
        lines.append(f"swing {swing * 1e3:.0f} mT/m at {s_:.0f} T/m/s: {e_y * s_ / thr(swing / s_):.2f} of the mean threshold (not a permission)")
    lines.append(f"275 J returned to a full bank of 3.5 mF: {math.sqrt(v**2 + 2 * e / 3.5e-3):.0f} V")
    global STOP
    STOP = (G / t_open, t_open, (R + SIC_R) * IM * ETA / L, L / (R + SIC_R))
    for c, vv in ((CAP, V0), (12e-3, BUS)):
        lines.append(f"bank {c * 1e3:.1f} mF at {vv:.0f} V: {c * vv**2 / 2e3:.1f} kJ; through 5 kohm to 50 V: {5e3 * c * math.log(vv / 50):.0f} s, first power {vv**2 / 5e3:.0f} W")
    write_output(__file__, "i_faults", lines)


# ---------------------------------------------------------------- the choice
def budget(ax, extra):
    a = AX[ax]
    didt = S / a["eta"]
    return [a["L"] * didt, a["built_hot"] * a["I"], LEAD_L * didt + LEAD_R * a["I"], SIC_R * a["I"], extra[ax][0], 0.02 * a["L"] * didt]


def answer(extra):
    lines, sums = [], {}
    for ax in "xyz":
        b = budget(ax, extra)
        sums[ax] = sum(b)
        lines.append(f"{ax}: " + " + ".join(f"{v:.0f}" for v in b) + f" = {sum(b):.0f} V; current {AX[ax]['I'] + extra[ax][1]:.0f} A")
    rt = Y["built_hot"] + LEAD_R
    li = L + LEAD_L
    lines.append(f"slew that 2250 V gives y with this list and a full bank: {(2250 - Y['built_hot'] * IM - LEAD_R * IM - SIC_R * IM) / ((sums['y'] - (Y['built_hot'] + LEAD_R + SIC_R) * IM) / S):.0f} T/m/s")
    lines.append("pair by simulation, hot copper with leads; bank mF, volts: lowest voltage at the start of the second ramp, at its end, second pulse lag A, area mA s, rows")
    table = []
    for vb, c in ((2250, 3.5e-3), (BUS, 3.5e-3), (2250, 12e-3), (BUS, 8e-3), (BUS, 12e-3), (2500, 12e-3)):
        t, o = simulate(vbus=vb, cap=c, r=rt, ind=li)
        q = pair_numbers(t, o)
        k0 = int(round((2 * RAMP + FLAT + GAP) / 1e-6))
        table.append((vb, c, o[k0 + 16, 1], o[k0 + 16 + 230, 1], q[0][0], q[1][0], q[1][1] * 1e3))
        lines.append(f"{vb} V, {c * 1e3:.1f} mF ({c * vb**2 / 2e3:.1f} kJ): {table[-1][2]:.0f}, {table[-1][3]:.0f}; first lag {q[0][0]:.0f} A, second {q[1][0]:.0f} A, {q[1][1] * 1e3:.2f} mA s, {q[1][1] * CYC * .224:.1f} rows")
    loss = switch_power(IM, BUS / 2) + SIC_R * IM**2
    e = li * IM**2 / 2
    out = 2 * (e + rt * IM**2 * RAMP / 3) + (rt * IM**2 + loss - SUPPLY) * FLAT - (e - rt * IM**2 * RAMP / 3) - SUPPLY * GAP
    lines.append(f"energy drawn until the end of the second ramp, by hand: {out:.0f} J = 2 x {e:.0f} + {rt * IM**2 / 1e3:.0f} kW x 20 ms ...; loss of the switches {loss / 1e3:.1f} kW")
    lines.append(f"bank for {BUS:.0f} to {sums['y']:.0f} V: {2 * out / (BUS**2 - sums['y']**2) * 1e3:.1f} mF")
    lines.append(f"12 mF: at the end {math.sqrt(BUS**2 - 2 * out / 12e-3):.0f} V by hand")
    pair = 2 * (rt * IM**2 * (FLAT + 2 * RAMP / 3) + loss * FLAT)
    global PAIR
    PAIR = pair
    heat = lambda i: rt * i * i + conduct(i) + switch_power(i, BUS / 2)  # noqa: E731
    i = 100.0
    while heat(i) < SUPPLY:
        i += .5
    lines.append(f"steady rms current that 20 kW feeds, switches included: {i:.0f} A (switches {conduct(i) + switch_power(i, BUS / 2):.0f} W)")
    global RMS
    RMS = i
    for w in (100e3, 130e3, 140e3, 150e3):
        t, o = simulate(vbus=BUS, cap=3.5e-3, supply=w, r=rt, ind=li)
        k0 = int(round((2 * RAMP + FLAT + GAP) / 1e-6))
        lines.append(f"{BUS:.0f} V, 3.5 mF, {w / 1e3:.0f} kW: end of the second ramp {o[k0 + 246, 1]:.0f} V, lag {pair_numbers(t, o)[1][0]:.1f} A")
    # eddy currents in the copper strip, field of a current sheet on one side, full penetration
    w_, t_, rho = read("ch29", "clinical_y_strip_width"), 4e-3, 2.1e-8
    long = read("ch29", "clinical_y_wire_length")
    area = sum(2 * math.pi * a_ * b_ for a_, b_ in zip(read("ch29", "clinical_y_radii"), read("ch29", "clinical_y_lengths")))
    for name, pitch in (("mean pitch", area / long), ("closest pitch", read("ch29", "clinical_y_closest_pitch"))):
        bdot = 4e-7 * math.pi * S / ETA / pitch / 2
        lines.append(f"strip 4 mm thick, {name} {pitch * 1e3:.1f} mm: extra {bdot**2 * w_ * t_**3 / 12 / rho * long / IM:.0f} V at the end of the ramp (rough)")
    # the same extra voltage from a factor F of the resistance at 960 Hz (chapter 30 and its review: 1.5 to 3)
    for f_ in (1.5, 2.3, 3.0):
        x_ = (f_ - 1) * Y["built"] / (2 * math.pi * 960)**2 * (S / ETA)**2 / IM
        vn = sums["y"] + x_
        lines.append(f"factor {f_} at 960 Hz: extra {x_:.0f} V at the end of the ramp; need {vn:.0f} V; bank at {BUS:.0f} V {2 * out / (BUS**2 - vn**2) * 1e3:.0f} mF, or supply with 3.5 mF {(out + SUPPLY * (FLAT + GAP) - 3.5e-3 * (BUS**2 - vn**2) / 2) / (FLAT + GAP) / 1e3:.0f} kW")
    # exercise 9: x axis, flat top 10 ms
    a, lx = AX["x"], AX["x"]["L"] + LEAD_L
    rx, ex, fx = a["built_hot"] + LEAD_R, lx * a["I"]**2 / 2, 10e-3
    hx = rx * a["I"]**2 * RAMP / 3
    ox = 2 * (ex + hx) + (rx * a["I"]**2 + loss - SUPPLY) * fx - (ex - hx) - SUPPLY * GAP
    lines.append(f"exercise 9: field {ex:.0f} J, ramp heat {hx:.0f} J, flat {rx * a['I']**2 / 1e3:.0f} kW, drawn {ox:.0f} J, bank {2 * ox / (BUS**2 - 2300**2) * 1e3:.2f} mF")
    lines.append(f"what 2500 V full would need: {2 * out / (2500**2 - sums['y']**2) * 1e3:.1f} mF; same coil with the first drawing (hot {Y['hot']} ohm): need {sums['y'] - (Y['built_hot'] - Y['hot']) * IM:.0f} V")
    lines.append(f"sheet {BUS * 1300 / 1e6:.2f} MVA; coil {2170 * 1201 / 1e6:.1f} MVA; needs with leads {sums['y'] * 1216 / 1e6:.1f} MVA; 70 cm machine {900 * 2250 / 1e6:.1f} MVA")
    lines.append(f"energy of one pair {pair / 1e3:.1f} kJ: {pair / SUPPLY * 1e3:.0f} ms at 20 kW; rms current that 20 kW feeds, hot, with 10 % for the switches: {math.sqrt(SUPPLY / 1.1 / rt):.0f} A")
    # sensitivity
    for n, kw in (("flat top 10 ms", dict(flat=10e-3)), ("flat top 30 ms", dict(flat=30e-3)), ("supply 40 kW", dict(sup=40e3)), ("supply 0", dict(sup=0.0)), ("leads 20 uH", dict(li=L + 20e-6)), ("cold copper", dict(rt=Y["built"] + LEAD_R))):
        f, s_, l_, r_ = kw.get("flat", FLAT), kw.get("sup", SUPPLY), kw.get("li", li), kw.get("rt", rt)
        ee = l_ * IM**2 / 2
        o_ = 2 * (ee + r_ * IM**2 * RAMP / 3) + (r_ * IM**2 + loss - s_) * f - (ee - r_ * IM**2 * RAMP / 3) - s_ * GAP
        vn = (sums["y"] + (l_ - li) * S / ETA + (r_ - rt) * IM)
        lines.append(f"{n}: need {vn:.0f} V, energy {o_:.0f} J, bank {2 * o_ / (BUS**2 - vn**2) * 1e3:.1f} mF")
    # slower slew that a person could accept in the model of chapter 29
    e_y = read("ch29", "clinical_y_body_e_field")
    s80 = .8 * 2.2 / (e_y - .8 * 2.2 * .36e-3 / G)
    lines.append(f"0 to 45 mT/m on y at 80 % of the mean threshold of chapter 29: {s80:.0f} T/m/s, ramp {G / s80 * 1e3:.2f} ms, "
                 f"voltage {li * s80 / ETA + (rt + SIC_R) * IM:.0f} V; ratio at 200: {e_y * 200 / (2.2 * (1 + .36e-3 / RAMP)):.2f}")
    t, o = simulate(vbus=2250, cap=3.5e-3, r=rt, ind=li, slew=s80)
    q = pair_numbers(t, o)
    lines.append(f"at that slew with 2250 V and 3.5 mF: lowest bank {o[:, 1].min():.0f} V, largest lag of the pair {max(q[0][0], q[1][0]):.0f} A, area {q[1][1] * 1e3:.2f} mA s")
    for s1 in (100.0, 110.0, 120.0, 140.0):
        t, o = simulate(vbus=2250, cap=3.5e-3, r=rt, ind=li, slew=s1)
        j = int(round((3 * G / s1 + FLAT + GAP) / 1e-6)) + 16
        q = pair_numbers(t, o)
        lines.append(f"slew {s1:.0f} with 2250 V, 3.5 mF: need {li * s1 / ETA + (rt + SIC_R) * IM:.0f} V, bank at the end of the second ramp {o[j, 1]:.0f} V, lag {q[1][0]:.0f} A, ramp {G / s1 * 1e3:.2f} ms")
    for c in (3.5e-3, 6e-3, 8e-3, 12e-3):
        free = c * (BUS**2 - sums["y"]**2) / 2
        lines.append(f"supply for {c * 1e3:.1f} mF at full bank: {(out + SUPPLY * (FLAT + GAP) - free) / (FLAT + GAP) / 1e3:.0f} kW")
    write_output(__file__, "j_answer", lines)
    t, o = simulate(vbus=BUS, cap=12e-3, r=rt, ind=li)
    write_csv("ch31-busnew.csv", ("t", "v"), [(k * 1e-3, o[k, 1]) for k in range(0, len(t), 100)])
    return sums, table, out, s80


# ---------------------------------------------------------------- bench
def bench():
    b = {n: {q: read("ch29", f"bench_{n}_{q}") for q in ("efficiency", "inductance", "resistance", "current", "voltage")} for n in ("bore", "b0", "up")}
    a, vs = b["bore"], 30.0
    i = a["current"]
    lines = [f"bore axis at 10 mT/m: {i} A, coil {a['resistance'] * i:.1f} V, transistor {(vs - a['resistance'] * i) * i:.0f} W while the coil takes {a['resistance'] * i * i:.0f} W"]
    i2 = read("ch13", "bench_readout_gradient") / a["efficiency"]
    lines.append(f"3.67 mT/m without pause: {i2:.2f} A, supply {vs * i2:.0f} W, coil {a['resistance'] * i2**2:.1f} W, transistor {vs * i2 - a['resistance'] * i2**2:.0f} W")
    on = 16 * (0.94e-3 + 10e-3 / 30) / 1.2
    pc = a["resistance"] * i * i * 16 * (0.94e-3 + 2 / 3 * 10e-3 / 30) / 1.2
    lines.append(f"STIR readouts: on {100 * on:.2f} % of the time, supply {vs * i * on:.1f} W, coil {pc:.2f} W, transistor {vs * i * on - pc:.1f} W")
    lines.append(f"energy in the coil {a['inductance'] * i * i / 2 * 1e3:.0f} mJ; ripple of a 30 V bridge, two halves, 100 kHz: {30 / (8 * a['inductance'] * 1e5) * 1e3:.0f} mA")
    f0, fs = 2.129e6, 100e3
    n = round(f0 / (2 * fs))
    amp = 4 * 30 / (math.pi * 2 * n) / 2 * 1.0
    noise = math.sqrt(10**(-129.7 / 10) * 1e-3 * 50)
    lines.append(f"harmonic {n} of 200 kHz near 2.129 MHz: {n * .2:.1f} MHz, voltage amplitude at most {2 * 30 / (math.pi * n):.2f} V; receiver noise at its input {noise * 1e9:.0f} nV rms; ratio {20 * math.log10(2 * 30 / (math.pi * n) / math.sqrt(2) / noise):.0f} dB")
    lines.append(f"heat limit of the magnet {read('ch29', 'bench_mean_power_limit')} W is reached with {math.sqrt(3.6 / a['resistance']):.2f} A rms on the bore axis; opa549: 10 A peak gives {10 * a['efficiency'] * 1e3:.1f} mT/m")
    lines.append(f"a stage that loses 4.3 V (opa549 at 8 A) leaves 25.7 V; need {a['voltage']} V, 40 K warmer {a['voltage'] + a['resistance'] * .00393 * 40 * i:.1f} V")
    lines.append(f"switching frequency that puts harmonic 11 of the doubled frequency on 2.129 MHz: {f0 / 22 / 1e3:.1f} kHz; at 100 kHz it lies {(2.2e6 - f0) / 1e3:.0f} kHz away; band of the image +-10 kHz")
    lines.append(f"linear stage, 30 nV/rtHz assumed at its output against 0.52: {20 * math.log10(30 / .52):.0f} dB")
    write_output(__file__, "k_bench", lines)
    return a, i


def hand_over(sums, table, out, s80, extra):
    r = lambda v, u, n, tag="computed": dict(value=v, unit=u, note=n, tag=tag, source="chapter 31, companion/ch31/amplifier.py", retrieved="2026-12-24")  # noqa: E731
    publish("ch31", {
        "clinical_amplifier_voltage": r(BUS, "V", "bus of one axis, two bridges of 1300 V in series, full bank; paper design", "assumed"),
        "clinical_amplifier_current": r(1300.0, "A", "peak of one axis; paper design", "assumed"),
        "clinical_amplifier_voltage_needed": r({k: round(v, -1) for k, v in sums.items()}, "V", "end of a ramp to 45 mT/m at 200 T/m/s: hot copper as built, leads 10 uH and 5 mohm, switches, pre-emphasis, 2 % for the loop"),
        "clinical_amplifier_bank": r(12e-3, "F", "seen at 2600 V; 24 mF at each bridge; for the pair 2 x 20 ms at 45 mT/m on y", "assumed"),
        "clinical_amplifier_bank_energy": r(12e-3 * BUS**2 / 2, "J", "one axis, full; stays after switching off"),
        "clinical_amplifier_supply": r(SUPPLY, "W", "mean power into the bank of one axis", "assumed"),
        "clinical_amplifier_pair_draw": r(round(out), "J", "net energy taken from the 12 mF bank of the y axis, from the start of the pair (2 x 45 mT/m, 200 T/m/s, 20 ms flat, 10 ms apart) to the END OF THE SECOND RAMP; coil as built, 80 C, leads, switches; 20 kW of supply already subtracted; not the total energy in the bank"),
        "clinical_amplifier_bank_usable": r(round(12e-3 * (BUS**2 - round(sums["y"], -1)**2) / 2, -1), "J", "usable part of the full 12 mF bank: from 2600 V down to the voltage needed on y; total energy is clinical_amplifier_bank_energy"),
        "clinical_amplifier_pair_heat": r(round(PAIR, -2), "J", "total heat of the same whole pair (four ramps, two flat tops) in coil, leads and switches on y; the supply must give it back on average"),
        "clinical_amplifier_rms_current": r(round(RMS, -1), "A", "steady current that 20 kW feeds on y: hot copper as built, leads, losses of the switches"),
        "clinical_hard_stop": r([round(STOP[0]), round(STOP[1], 6)], "T/m/s, s", "all switches off at 45 mT/m on y, 2600 V bank, copper as built: mean rate and time to zero; 1.7 times the mean nerve threshold of the model of chapter 29; cardiac limit not calculated"),
        "clinical_soft_stop": r([round(STOP[2], 1), round(STOP[3], 5)], "T/m/s, s", "zero voltage across the coil at 45 mT/m on y: first rate and time constant"),
        "clinical_amplifier_supply_small_bank": r([3.5e-3, 145e3], "F, W", "other choice: small bank and the power its supply must give during the 30 ms of the pair"),
        "clinical_amplifier_control_step": r(T, "s", "one step of the current control; output of the bridges 125 kHz, locked to the clock of the console"),
        "bench_amplifier_rms_limit": r(round(math.sqrt(read("ch29", "bench_mean_power_limit") / read("ch29", "bench_bore_resistance")), 1), "A", "bore axis, from the mean power that the magnet allows"),
        "clinical_amplifier_loss_full_current": r(round(conduct(IM) + switch_power(IM, BUS / 2), -2), "W", "one axis, three SiC modules of 380 A in parallel per position, 31.25 kHz, data-sheet values"),
        "clinical_amplifier_ripple": r(round(ripple(BUS / 2, 125e3), 1), "A", "largest, peak to peak, y coil, no filter, 125 kHz"),
        "clinical_amplifier_delay": r(16e-6, "s", "model: two steps of 8 us between command and current; constant"),
        "clinical_current_area_limit": r(round(math.asin(.05) / (2 * math.pi * .085) / CYC, 7), "A s", "area error of alternating rows that makes a 5 % ghost at 85 mm, y coil"),
        "clinical_preemphasis_extra": r({k: [round(v[0]), round(v[1])] for k, v in extra.items()}, "V, A", "extra at the worst moment, eddy terms of chapter 29"),
        "bench_amplifier_heat_peak": r(350.0, "W", "in the transistor of a linear stage at 30 V, bore axis, 10 mT/m, while the pulse is on"),
        "bench_amplifier_heat_stir": r(6.1, "W", "mean, readouts of the STIR sequence of chapter 16, bore axis"),
        "bench_amplifier_supply": r(30.0, "V", "each polarity, linear stage", "assumed")})


def main():
    energy(), switching(), tolerance(), loop(), scene()
    extra = field()
    losses(), faults()
    sums, table, out, s80 = answer(extra)
    bench()
    hand_over(sums, table, out, s80, extra)


if __name__ == "__main__":
    main()
