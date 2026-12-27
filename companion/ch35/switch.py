"""Chapter 35, first part: the switch between amplifier, coil and preamplifier. Run it to write its numbers:

    python companion/ch35/switch.py

Phasors are peak values. Every line is matched to Z0 = 50 ohm. Power in watts, level in dBm (0 dBm = 1 mW).
"""
from __future__ import annotations

import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import publish, read, write_csv, write_output  # noqa: E402
from ch14 import pulses  # noqa: E402

Z0 = 50.0
F3 = 127.7e6
FB = read("ch11", "larmor_frequency_bench")
P_PORT = read("ch33", "power_per_port_15uT_amplifier")
DIODE = {"r": 0.30, "l": 1e-9, "c": 3.0e-12, "rp": 4e3, "life": 14e-6, "life_min": 10e-6, "bias": 0.1,
         "rth": 5.0}                       # macom_ma4p7435nm; l: A-601
P_FINAL = 11976.0                          # W per port: amplifier.py, six modules (checked there)
MAX_IN = 79e-3                             # W, 19 dBm: macom_maal011228
R_IN = 2.7                                 # ohm, input of the same preamplifier
KNEE = 0.7                                 # V, A-604
GATE = (0.8e-6, 25e-6)                     # s: myer2011amplifier, us5477188 (rise or fall, 10 to 90 %)
NOISE_FIGURE = 10.0                        # dB of the amplifier chain, A-613


def dbm(p):
    return 10 * math.log10(p / 1e-3)


def watt(level):
    return 1e-3 * 10 ** (level / 10)


def par(*z):
    return 1 / sum(1 / x for x in z)


# [start: chain]
def quarter(z):
    """Impedance seen through a quarter-wave line."""
    return Z0**2 / z


def protect(p, zd, stages=1):
    """Transmit state. p: power sent towards the coil (W).
    Returns the power reaching the preamplifier (W), the peak
    current in each diode (A) and the impedance the line shows
    to the coil."""
    v, currents = math.sqrt(2 * Z0 * p), []
    end = par(zd, Z0)                      # last diode, beside the preamplifier
    loads = [end]
    for _ in range(stages - 1):
        loads.insert(0, par(zd, quarter(loads[0])))
    for z in loads:                        # V and I change places
        v = abs(v / Z0 * z)
        currents.append(v / abs(zd))
    return v**2 / (2 * Z0), currents, quarter(loads[0])
# [end: chain]


def abcd_isolation(zd, stages, f, f0):
    """The same by multiplying two-port matrices, at any frequency: power at the preamplifier over incident power."""
    th = math.pi / 2 * f / f0
    line = np.array([[math.cos(th), 1j * Z0 * math.sin(th)], [1j * math.sin(th) / Z0, math.cos(th)]])
    m = np.eye(2, dtype=complex)
    for _ in range(stages):
        m = m @ line @ np.array([[1, 0], [1 / zd, 1]])
    # source with EMF 2 and resistance Z0; coil Z0 across the input
    zin = (m[0, 0] * Z0 + m[0, 1]) / (m[1, 0] * Z0 + m[1, 1])
    zl = par(zin, Z0)
    vin = 2 * zl / (zl + Z0)
    vout = vin / (m[0, 0] + m[0, 1] / Z0)
    return abs(vout) ** 2


OPEN = 1e9                                 # ohm, a diode without current


def fault(p, z1, z2, zin=Z0):
    """Transmit state with any two diode impedances, amplifier matched to Z0, coil Z0: power in zin, V at the second node, I in both diodes."""
    line = np.array([[0, 1j * Z0], [1j / Z0, 0]])
    end = par(z2, zin)
    m = line @ np.array([[1, 0], [1 / z1, 1]]) @ line      # from the coil to the second node
    seen = (m[0, 0] * end + m[0, 1]) / (m[1, 0] * end + m[1, 1])
    zl = par(seen, Z0)
    v = math.sqrt(2 * Z0 * p) * 2 * zl / (zl + Z0)
    v2 = v / (m[0, 0] + m[0, 1] / end)
    i_in = v / seen
    v1 = v2 * line[0, 0] + v2 / end * line[0, 1]
    back = abs((zl - Z0) / (zl + Z0)) ** 2
    return abs(v2) ** 2 / (2 * zin), abs(v2), abs(v1 / z1), abs(v2 / z2), back


def input_current(p):
    """Peak current in the preamplifier when a 50 ohm source offers p."""
    return 2 * math.sqrt(2 * Z0 * p) / (Z0 + R_IN)


def receive(f=F3, stages=2):
    """Loss from the coil to the preamplifier with every diode off (its capacitance and parallel resistance remain)."""
    w = 2 * math.pi * f
    off = par(DIODE["rp"], 1 / (1j * w * DIODE["c"]))
    tx = off + Z0
    line = np.array([[0, 1j * Z0], [1j / Z0, 0]])
    m = np.array([[1, 0], [1 / tx, 1]], complex)
    for _ in range(stages):
        m = m @ line @ np.array([[1, 0], [1 / off, 1]])
    vout = 2 / (m[0, 0] + m[0, 1] / Z0 + m[1, 0] * Z0 + m[1, 1])
    series = 2 * Z0 / (2 * Z0 + off)
    return -20 * math.log10(abs(vout)), -20 * math.log10(abs(series))


def a_switch():
    v, i = math.sqrt(2 * Z0 * P_PORT), math.sqrt(2 * P_PORT / Z0)
    w = 2 * math.pi * F3
    ideal, real = DIODE["r"], DIODE["r"] + 1j * w * DIODE["l"]
    lines = [f"port {P_PORT:.0f} W: {v:.0f} V, {i:.2f} A peak in {Z0:.0f} ohm",
             f"no switch: preamplifier limit {MAX_IN * 1e3:.0f} mW, exceeded {P_PORT / MAX_IN:.0f} times ({dbm(P_PORT) - dbm(MAX_IN):.1f} dB)",
             f"wavelength in air {299792458 / F3:.3f} m, quarter in cable (0.66): {299792458 / F3 / 4 * .66:.3f} m"]
    for name, zd in (("0.30 ohm", ideal), ("0.30 ohm + 1 nH", real), ("0.30 ohm + 3 nH", DIODE["r"] + 3j * w * 1e-9)):
        for n in (1, 2):
            p, cur, zin = protect(P_PORT, zd, n)
            lines.append(f"{name}, {n} stage: |Zd| {abs(zd):.2f} ohm, seen from the coil {abs(zin):.0f} ohm, diode currents "
                         + ", ".join(f"{c:.3f}" for c in cur) + f" A, heat in the first {cur[0]**2 * DIODE['r'] / 2:.1f} W, "
                         f"preamplifier {p:.3g} W = {dbm(p):.1f} dBm, isolation {10 * math.log10(P_PORT / p):.1f} dB")
    p1, cur, zin = protect(P_PORT, real, 1)
    lines.append(f"one stage: diode voltage {cur[0] * abs(real):.1f} V; times the limit {p1 / MAX_IN:.0f}; current drawn from the coil side {v / abs(zin):.2f} A")
    mean = read("ch33", "average_power_amplifier") / 2 / P_PORT
    heat = cur[0]**2 * DIODE["r"] / 2
    lines.append(f"first diode at 5 K/W: {heat * DIODE['rth']:.0f} K if the pulse never ended; mean over the protocol {heat * mean:.2f} W, {heat * mean * DIODE['rth']:.1f} K")
    lines.append(f"full reflection: up to {2 * v:.0f} V or {2 * i:.0f} A")
    loss, ser = receive()
    lines.append(f"receive: loss {loss:.2f} dB with 3 pF at each diode; one series diode off isolates {ser:.1f} dB")
    write_output(__file__, "a_switch", lines)
    return p1


def f_final():
    """The switch once more for the amplifier that is ordered, the real preamplifier, and the faults."""
    zd = DIODE["r"] + 2j * math.pi * F3 * DIODE["l"]
    top = input_current(MAX_IN)
    lines = [f"19 dBm from a 50 ohm source drive {top * 1e3:.0f} mA through {R_IN} ohm"]
    for p in (P_PORT, P_FINAL):
        v, i = math.sqrt(2 * Z0 * p), math.sqrt(2 * p / Z0)
        need = 10 * math.log10(p / MAX_IN)
        lines.append(f"{p:.0f} W: {v:.0f} V, {i:.1f} A; needed isolation {need:.1f} dB, with total reflection {need + 6.02:.1f} dB; half period {charge(i, F3) * 1e9:.0f} nC, ratio {1000 / charge(i, F3) / 1e9:.0f}; total reflection {2 * v:.0f} V, {2 * i:.0f} A")
        for n in (1, 2):
            q, cur, _ = protect(p, zd, n)
            node = cur[-1] * abs(zd)
            straight = node / abs(par(zd, 1e9)) * abs(par(zd, R_IN)) / R_IN
            lines.append(f"  {n} stage: node {node:.2f} V, 50 ohm load {q * 1e3:.3g} mW, isolation {10 * math.log10(p / q):.1f} dB; preamplifier directly at the node {straight * 1e3:.0f} mA, behind one more quarter wave {node / Z0 * 1e3:.1f} mA; first diode {cur[0]:.1f} A, {cur[0]**2 * DIODE['r'] / 2:.0f} W")
        lines.append(f"  total reflection, first diode {(2 * i)**2 * DIODE['r'] / 2:.0f} W")
        for name, z1, z2 in (("none", zd, zd), ("last diode dead", zd, OPEN), ("first diode dead", OPEN, zd), ("both dead", OPEN, OPEN)):
            q, v2, i1, i2, back = fault(p, z1, z2)
            lines.append(f"  fault {name}: 50 ohm load {q:.3g} W, node {v2:.2f} V, diodes {i1:.1f} and {i2:.1f} A, sent back {back:.0%}")
        lines.append(f"  39 dB leaves {p * 10**-3.9:.2f} W; 60 dB {p * 1e-3:.1f} mW")
    lines.append(f"limiter at the input itself: {KNEE} V over {R_IN} ohm = {KNEE / R_IN * 1e3:.0f} mA; one quarter wave before it: {KNEE / Z0 * 1e3:.0f} mA")
    write_output(__file__, "f_final", lines)


def charge(i, f):
    """Charge moved in one half period by a current of peak i."""
    return i / (math.pi * f)


# [start: diode]
def turn_off(life, forward, reverse):
    """Time to pull the stored charge out, reverse current constant."""
    return life * math.log(1 + forward / reverse)


def turn_on(life, share):
    """Time until this share of the final charge is stored."""
    return -life * math.log(1 - share)
# [end: diode]


def b_diode():
    i = math.sqrt(2 * P_PORT / Z0)
    q = DIODE["bias"] * DIODE["life_min"]
    trap_i = 95 / 26.5                    # A: chapter 34, 95 V induced, 47 pF
    lines = [f"stored charge at 100 mA and 10 us: {q * 1e9:.0f} nC; with 14 us {DIODE['bias'] * DIODE['life'] * 1e9:.0f} nC",
             f"half period at {i:.1f} A, 127.7 MHz: {charge(i, F3) * 1e9:.1f} nC, ratio {q / charge(i, F3):.0f}",
             f"trap: 95 V across 26.5 ohm {trap_i:.2f} A, {charge(trap_i, F3) * 1e9:.1f} nC, ratio {q / charge(trap_i, F3):.0f}",
             f"same charge rule at 2.129 MHz, 0.16 A: {charge(math.sqrt(2 * .66 / Z0), FB) * 1e9:.0f} nC; at {i:.1f} A {charge(i, FB) * 1e9:.0f} nC",
             f"on: half the charge {turn_on(DIODE['life'], .5) * 1e6:.1f} us, 90 % {turn_on(DIODE['life'], .9) * 1e6:.1f} us"]
    for rev in (.02, .1, 1.0):
        lines.append(f"off with {rev * 1e3:.0f} mA backwards: {turn_off(DIODE['life'], .1, rev) * 1e6:.1f} us")
    mu = 0.122                             # m2/Vs, electrons and holes together: skyworks2012pin
    width = math.sqrt(DIODE["r"] * mu * DIODE["bias"] * DIODE["life"])
    lines.append(f"width of the middle layer from R = W^2/(mu Q): {width * 1e6:.0f} um; frequency from 1300/W^2: {1300 / (width * 1e6)**2:.3f} MHz")
    lines.append(f"layer whose 1300/W^2 is 2.129 MHz: {math.sqrt(1300 / 2.129):.0f} um")
    write_output(__file__, "b_diode", lines)
    return width


# [start: knee]
def through_diodes(a, knee=KNEE):
    """Fundamental of a sine of peak a after a pair of crossed
    diodes in series: nothing passes below the knee voltage."""
    x = np.clip(knee / np.maximum(a, 1e-12), 0, 1)
    return a * (1 - 2 / math.pi * (np.arcsin(x) + x * np.sqrt(1 - x**2)))
# [end: knee]


def undo(table_in, table_out, wanted):
    """Drive that gives the wanted output, read backwards from a measured table."""
    return np.interp(wanted, table_out, table_in)


def slice_of(b1, dt, g, z):
    m, _ = pulses.bloch(b1, np.full(len(b1), g), dt, z)
    return pulses.rephase(m, z, -0.52 * g * len(b1) * dt)


def outside(z, m, half):
    """Sum of the arrow lengths farther than `half` from the centre, over the sum inside."""
    a = np.abs(m)
    return float(a[np.abs(z) > half].sum() / a[np.abs(z) <= half].sum())


def bench_pulse():
    b, dt = pulses.slr("excitation", math.pi / 2, 4, read("ch14", "bench_slice_pulse_duration"))
    vpk = math.sqrt(2 * Z0 * read("ch33", "bench_peak_power_slice"))
    return b, dt, vpk


def c_bench():
    w = 2 * math.pi * FB
    ell, cap = Z0 / w, 1 / (w * Z0)
    b, dt, vpk = bench_pulse()
    a = np.abs(b) / np.abs(b).max()
    v20 = math.sqrt(2 * Z0 * read("ch33", "bench_peak_power_20uT"))
    grid = np.linspace(0, 40, 40001)
    top = undo(grid, through_diodes(grid), vpk)
    out = np.where(np.real(b) < 0, -1, 1) * through_diodes(top * a) / vpk * np.abs(b).max()
    z = np.linspace(-.015, .015, 1201)
    g = pulses.G_B
    wrong = undo(grid, through_diodes(grid, KNEE * .9), vpk * a)
    fixed = np.where(np.real(b) < 0, -1, 1) * through_diodes(wrong) / vpk * np.abs(b).max()
    m = [slice_of(x + 0j, dt, g, z) for x in (b, out, fixed)]
    side = float(-np.real(b).min() / np.abs(b).max())
    lines = [f"quarter wave in cable at 2.129 MHz: {299792458 / FB / 4 * .66:.1f} m; lumped: {ell * 1e6:.2f} uH, {cap * 1e9:.2f} nF",
             f"slice pulse {read('ch33', 'bench_peak_power_slice'):.2f} W: {vpk:.1f} V, {vpk / Z0 * 1e3:.0f} mA; 20 uT: {v20:.1f} V",
             f"clamped at {KNEE} V the preamplifier gets at most {dbm(KNEE**2 / 2 / Z0):.1f} dBm ({KNEE**2 / 2 / Z0 * 1e3:.1f} mW)",
             f"side lobes of the pulse: {side:.1%} of the peak = {side * vpk:.2f} V",
             f"drive for the right peak {top:.2f} V; share of the pulse time with no output {np.mean(top * a < KNEE):.0%}",
             f"signal outside 4 mm over inside: wanted {outside(z, m[0], 4e-3):.3f}, through the diodes {outside(z, m[1], 4e-3):.3f}, corrected with the knee 10 % wrong {outside(z, m[2], 4e-3):.3f}",
             f"turn at the centre: wanted {math.degrees(math.asin(min(1, abs(m[0][600])))):.0f}, Mxy {abs(m[1][600]):.3f}, corrected {abs(m[2][600]):.3f}",
             f"width {pulses.width(z, m[0]) * 1e3:.2f}, {pulses.width(z, m[1]) * 1e3:.2f}, {pulses.width(z, m[2]) * 1e3:.2f} mm"]
    write_csv("ch35-knee.csv", ("t", "want", "got"), [((k + .5) * dt * 1e3, np.real(b[k]) / np.abs(b).max() * vpk, np.real(out[k]) / np.abs(b).max() * vpk) for k in range(0, len(b), 3)])
    write_csv("ch35-knee-slice.csv", ("z", "want", "got"), [(z[k] * 1e3, abs(m[0][k]), abs(m[1][k])) for k in range(0, len(z), 4)])
    write_output(__file__, "c_bench", lines)
    return ell, cap


# [start: ring]
def ring_down(q, f, start_dbm, end_dbm):
    """Time for the voltage in a tuned coil to fall from one level
    to another; the amplitude has the time constant 2Q/omega."""
    tau = 2 * q / (2 * math.pi * f)
    return tau, tau * (start_dbm - end_dbm) / (20 * math.log10(math.e))
# [end: ring]


def d_ring():
    coil = P_PORT / 10 ** (read("ch33", "cable_loss_assumed") / 10)
    t3, d3 = ring_down(read("ch33", "loaded_q"), F3, dbm(coil), read("ch34", "noise_power_200khz"))
    te, de = ring_down(read("ch33", "loaded_q") * 243**2 / 154**2, F3, dbm(coil), read("ch34", "noise_power_200khz"))
    q = read("ch33", "bench_ring_down") * math.pi * FB
    tb, db = ring_down(q, FB, dbm(read("ch33", "bench_peak_power_20uT")), read("ch36", "bench_noise"))
    write_output(__file__, "d_ring", [
        f"3 T: from {dbm(coil):.1f} dBm to {read('ch34', 'noise_power_200khz'):.1f} dBm = {dbm(coil) - read('ch34', 'noise_power_200khz'):.0f} dB; tau {t3 * 1e6:.3f} us, {d3 * 1e6:.1f} us",
        f"3 T, coil empty: tau {te * 1e6:.2f} us, {de * 1e6:.1f} us",
        f"bench: Q {q:.0f}, from {dbm(read('ch33', 'bench_peak_power_20uT')):.1f} to {read('ch36', 'bench_noise'):.1f} dBm = {dbm(read('ch33', 'bench_peak_power_20uT')) - read('ch36', 'bench_noise'):.0f} dB; tau {tb * 1e6:.1f} us, {db * 1e6:.0f} us",
        f"3 T: down to the preamplifier's limit after {ring_down(read('ch33', 'loaded_q'), F3, dbm(coil), dbm(MAX_IN))[1] * 1e6:.1f} us; empty {ring_down(read('ch33', 'loaded_q') * 243**2 / 154**2, F3, dbm(coil), dbm(MAX_IN))[1] * 1e6:.1f} us",
        f"bench with a tenth of the Q during the wait: {db * 1e5:.0f} us"])
    return d3, db


NOISE_ON, NOISE_OFF = -80.0, -154.0        # dBm/Hz, upper limits of us5477188


def e_noise():
    floor = read("ch34", "noise_power_200khz") - 10 * math.log10(200e3)
    # [start: isolation]
    def own_noise(p):
        """dBm/Hz at the output: thermal noise, noise figure, gain
        from 0 dBm to the peak power p of one port."""
        return -174 + NOISE_FIGURE + dbm(p)

    allowed = 10 * math.log10(1 / 0.99**2 - 1)   # 1 % of the SNR

    def needed(noise):
        return noise - (floor + allowed)
    # [end: isolation]

    def lost(noise, iso):
        return math.sqrt(1 + 10 ** ((noise - iso - floor) / 10))
    lines = [f"noise at the preamplifier {floor:.1f} dBm/Hz; allowed addition {allowed:.1f} dB below it"]
    for name, x in (("own, one port of 6 kW", own_noise(P_PORT)), ("own, one port of 12 kW", own_noise(P_FINAL)), ("patent, gate on", NOISE_ON), ("patent, gate off", NOISE_OFF)):
        lines.append(f"{name}: {x:.1f} dBm/Hz, {x - floor:.1f} dB = {10 ** ((x - floor) / 10):.2g} times; isolation needed {needed(x):.1f} dB; in 200 kHz {watt(x + 53.01):.2e} W, behind 40 dB {watt(x + 13.01):.2e} W, {10 ** ((x - 40 - floor) / 10):.3g} times, SNR divided by {lost(x, 40):.4g}")
    lines.append(f"in 200 kHz the receiver has {watt(floor + 53.01):.2e} W")
    floor_b = read("ch36", "bench_noise") - 10 * math.log10(read("ch36", "bench_image_bandwidth"))
    gain = 37.0
    for c in (2e-12, 5e-12):               # a pair of diodes that is off, A-614
        x = 1 / (2 * math.pi * FB * c)
        iso = 20 * math.log10(abs(1 + x / 1j / (2 * Z0)))
        level = -174 + NOISE_FIGURE + gain - iso
        lines.append(f"bench, 5 W, {gain:.0f} dB: diodes of {c * 1e12:.0f} pF = {x / 1e3:.0f} kohm isolate {iso:.1f} dB; noise {level:.1f} against {floor_b:.1f} dBm/Hz, SNR divided by {math.sqrt(1 + 10 ** ((level - floor_b) / 10)):.2f}")
    write_output(__file__, "e_noise", lines)
    return needed, own_noise, floor


def g_order():
    """Gain off first, diodes second; then the filters of chapter 36."""
    off = turn_off(DIODE["life"], .1, .1)
    coil = 10 ** (-read("ch33", "cable_loss_assumed") / 10)
    out, lines = {}, []
    for name, p in (("6 kW", P_PORT), ("12 kW", P_FINAL)):
        low = ring_down(read("ch33", "loaded_q"), F3, dbm(p * coil), dbm(MAX_IN))[1]
        end = ring_down(read("ch33", "loaded_q"), F3, dbm(p * coil), read("ch34", "noise_power_200khz"))[1]
        dead = [max(g, low) + off for g in GATE]
        first = [d + read("ch36", "clinical_filter_fill_time") / 2 for d in dead]
        lines.append(f"3 T, {name}: coil below the limit after {low * 1e6:.2f} us, below the noise after {end * 1e6:.2f}; diodes {off * 1e6:.1f}; dead {dead[0] * 1e6:.1f} to {dead[1] * 1e6:.1f} us; first clean sample {first[0] * 1e6:.0f} to {first[1] * 1e6:.0f} us")
        out = {"dead": dead, "first": first}
    db = ring_down(read("ch33", "bench_ring_down") * math.pi * FB, FB, dbm(read("ch33", "bench_peak_power_20uT")), read("ch36", "bench_noise"))[1]
    fb = db + read("ch36", "bench_filter_fill_time") / 2
    lines.append(f"bench: dead {db * 1e6:.0f} us, first clean sample {fb * 1e6:.0f} us")
    write_output(__file__, "g_order", lines)
    return out["dead"], out["first"], db, fb


def rec(value, unit, note, tag="computed", source="companion/ch35/switch.py"):
    return {"value": value, "unit": unit, "note": note, "tag": tag, "source": source, "retrieved": "2026-12-24"}


def handover():
    real = DIODE["r"] + 2j * math.pi * F3 * DIODE["l"]
    d3, db = d_ring()
    needed, own, _ = e_noise()
    f_final()
    dead, first, _, first_b = g_order()
    iso = [10 * math.log10(P_PORT / protect(P_PORT, real, n)[0]) for n in (1, 2)]
    ell, cap = c_bench()
    return {
        "preamp_input_limit": rec(MAX_IN, "W", "absolute maximum CW input of one 3 T preamplifier, 19 dBm", "document", "macom_maal011228"),
        "switch_isolation_one_stage": rec(iso[0], "dB", "quarter-wave line and one PIN diode, 0.30 ohm and 1 nH, 127.7 MHz"),
        "switch_isolation_two_stages": rec(iso[1], "dB", "two such stages in a row, ideal lines; built switches reach less"),
        "diode_bias_current": rec(DIODE["bias"], "A", "at which the data sheet gives 0.30 ohm; chapter 34 assumed the same", "document", "macom_ma4p7435nm"),
        "diode_switch_off_time": rec([turn_off(DIODE["life"], .1, 1.0), turn_off(DIODE["life"], .1, .1)], "s", "trap and T/R diode, reverse current 1 A and 0.1 A"),
        "diode_switch_on_time": rec(turn_on(DIODE["life"], .9), "s", "constant 100 mA, 90 % of the stored charge"),
        "ring_down_clinic": rec(d3, "s", "3 T body coil loaded, 15 uT to the noise in 200 kHz"),
        "ring_down_bench": rec(db, "s", "bench coil, 20 uT to the noise in 20 kHz, no damping"),
        "switch_isolation_required": rec(60.0, "dB", "aim, measured, while sending: 52 dB for 12 kW per port, 58 dB with total reflection", "assumed"),
        "switch_power_rating": rec(P_FINAL, "W", "peak, one port of the amplifier that is ordered"),
        "limiter_place": rec(.25, "wavelength", "crossed diodes one quarter wave before the 2.7 ohm input; directly at the input they allow 2.4 times the limit current"),
        "diode_lead_time": rec(turn_on(DIODE["life"], .9), "s", "direct current on before the pulse, no boost"),
        "unblank_lead_time": rec(20e-6, "s", "bench machine of the source", "document", "devos2021portable"),
        "sequence_order": rec(["diodes on", "diode current checked", "gain on", "pulse", "gain off", "diodes off", "receive"], "", "protection order of one pulse"),
        "safe_state": rec("gain off", "", "also when the command, the link or the supply of the diodes is absent; diodes stay on while their supply lives"),
        "dead_time_clinic": rec(dead, "s", "analogue circuit, without filter and without recovery of the preamplifier: fast and slow gate"),
        "dead_time_bench": rec(db, "s", "analogue circuit, coil ringing, no damping, without filter"),
        "first_clean_sample_clinic": rec(first, "s", "after the end of the pulse, filters of chapter 36 full: middle of the filter"),
        "first_clean_sample_bench": rec(first_b, "s", "the same, bench"),
        "bench_blanking_needed": rec(True, "", "off diodes are a few pF: about 43 dB at 2.129 MHz with 5 pF (assumed)"),
        "bench_preamp_leak": rec(KNEE**2 / 2 / Z0, "W", "largest power at a 50 ohm input behind the crossed diodes, 0.7 V"),
        "amplifier_noise_on_calculated": rec(own(P_FINAL), "dBm/Hz", "one port of 12 kW, noise figure 10 dB assumed, drive 0 dBm"),
        "isolation_needed_on_patent": rec(needed(NOISE_ON), "dB", "amplifier to preamplifier while receiving, with the patent's noise limit"),
        "amplifier_noise_on": rec(NOISE_ON, "dBm/Hz", "requirement named in a 1995 patent for 5 to 25 MHz, transmit gate open; no measurement", "document", "us5477188"),
        "amplifier_noise_blanked": rec(NOISE_OFF, "dBm/Hz", "the same patent, 5 to 25 MHz, requirement, gate closed", "document", "us5477188"),
        "isolation_needed_on": rec(needed(own(P_FINAL)), "dB", "amplifier to preamplifier while receiving, 1 % of the SNR lost, gain left on, calculated noise of one 12 kW port"),
        "isolation_needed_blanked": rec(needed(NOISE_OFF), "dB", "the same with the gain off, noise limit of the patent"),
        "bench_line_inductance": rec(ell, "H", "lumped quarter-wave line, 50 ohm, 2.129 MHz"),
        "bench_line_capacitance": rec(cap, "F", "each of its two capacitors"),
        "bench_diode_knee": rec(KNEE, "V", "crossed diodes of the passive bench switch", "assumed", "A-604"),
    }


if __name__ == "__main__":
    a_switch()
    b_diode()
    handover()
