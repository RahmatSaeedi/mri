"""Chapter 35, second part: the transistor, its curve and its heat, the coupler, the size of the amplifier:

    python companion/ch35/amplifier.py

The curves of the transistor are read from the drawings of its data sheet (ampleon2022art2k0fe, figures 1 and 5:
108 MHz, 65 V, 100 us pulses, 10 % duty). The chapter uses them at 127.7 MHz (A-606).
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
from ch35.switch import outside, slice_of  # noqa: E402

GAIN = np.array([(100, 26.61), (123, 26.98), (174, 27.56), (240, 28.07), (324, 28.5), (424, 28.87), (542, 29.18),
                 (679, 29.44), (835, 29.64), (1010, 29.8), (1158, 29.88), (1317, 29.93), (1480, 29.93), (1632, 29.86),
                 (1771, 29.73), (1891, 29.53), (1992, 29.29), (2062, 29.06), (2124, 28.81), (2176, 28.53),
                 (2222, 28.25), (2261, 27.94), (2294, 27.64), (2323, 27.32), (2348, 27.01)])
EFF = np.array([(100, 16.9), (123, 18.7), (151, 20.7), (183, 22.8), (239, 26.0), (300, 29.1), (367, 32.2), (438, 35.1),
                (512, 38.0), (590, 40.7), (669, 43.4), (750, 45.9), (873, 49.5), (1010, 53.2), (1127, 56.2),
                (1248, 59.1), (1373, 61.9), (1500, 64.6), (1631, 67.1), (1763, 69.4), (1898, 71.5), (2035, 73.4),
                (2125, 74.5), (2216, 75.5), (2309, 76.4), (2354, 76.7)])
ZTH = np.array([(2e-07, .0014), (9e-07, .0025), (4.49e-06, .0051), (1e-05, .0065), (3e-05, .0086), (1e-4, .0128),
                (2.4e-4, .0175), (4.89e-4, .0222), (9.01e-4, .0272), (.002, .0347), (.004, .0431), (.006, .0492),
                (.008, .0532), (.01, .0566), (.03, .0677), (.05, .0708), (.09, .0735), (.2, .075), (.4, .0763),
                (1.34, .0769), (5.0, .077)])
P1DB, VDD, TJMAX = 2090.0, 65.0, 225.0     # W, V, degC of the same data sheet
LOSS_COMB = 0.2                            # dB, A-607
CASE = 60.0                                # degC, A-608
LOSS_CABLE = read("ch33", "cable_loss_assumed")
RELOAD = [read("ch33", "body_coil_b1_per_root_watt_loaded"), read("ch33", "efficiency_range_body")[0]]
B1_TOP = read("ch33", "transmit_peak_limit")


def gain(p, tail=1.0):
    """dB. Below the drawn curve it goes on with `tail` times its last slope (A-609)."""
    x, xs = np.log(np.maximum(p, 1e-9)), np.log(GAIN[:, 0])
    slope = (GAIN[1, 1] - GAIN[0, 1]) / (xs[1] - xs[0])
    return np.where(x < xs[0], GAIN[0, 1] + tail * slope * (x - xs[0]), np.interp(x, xs, GAIN[:, 1]))


def efficiency(p):
    """Below the curve it follows the square root of the power, as class B does."""
    p = np.maximum(p, 1e-9)
    return np.where(p < EFF[0, 0], EFF[0, 1] / 100 * np.sqrt(p / EFF[0, 0]), np.interp(p, EFF[:, 0], EFF[:, 1] / 100))


# [start: distort]
def amplify(shape, p_top, tail=1.0):
    """shape: wanted voltage, between -1 and 1. The drive follows
    it exactly and is set so that the highest point gives p_top.
    Returns the voltage that comes out, on the same scale."""
    p_out = np.geomspace(1e-6, 2348, 6000)
    p_in = p_out / 10 ** (gain(p_out, tail) / 10)
    drive = np.abs(shape) ** 2 * np.interp(p_top, p_out, p_in)
    out = np.interp(drive, p_in, p_out, left=0)
    return np.sign(shape) * np.sqrt(out / p_top)
# [end: distort]


def residual(shape, db=.6, deg=6.0, span=20.0):
    """A corrected amplifier: at the peak right, the error grows evenly in dB down to `span` dB below it (myer2011amplifier)."""
    down = np.minimum(-20 * np.log10(np.maximum(np.abs(shape), 1e-6)), span) / span
    return shape * 10 ** (-db * down / 20) * np.exp(1j * math.radians(deg) * down)


def clinic_pulse():
    b, dt = pulses.slr("excitation", math.pi / 2, 4, read("ch14", "clinic_excitation_duration"))
    return np.real(b), dt


def amp_power(b1, per_root_watt=RELOAD[0]):
    """Both ports together, at the amplifier."""
    return (b1 / per_root_watt) ** 2 * 10 ** (LOSS_CABLE / 10)


def f_class():
    # [start: angle]
    def ideal(theta):
        """Efficiency at full swing for a conduction angle theta."""
        half = theta / 2
        return (theta - math.sin(theta)) \
            / (4 * (math.sin(half) - half * math.cos(half)))
    # [end: angle]
    lines = [f"conduction angle {d} deg: {ideal(math.radians(d)):.1%}" for d in (360, 270, 220, 180, 120)]
    lines.append(f"class B at half the voltage {math.pi / 8:.1%}, at a tenth {math.pi / 40:.1%}")
    for p in (100, 500, 673, 1000, 2000):
        e = float(efficiency(p))
        lines.append(f"module at {p} W: gain {float(gain(p)):.2f} dB, efficiency {e:.1%}, supply {p / e:.0f} W, heat {p / e - p:.0f} W")
    lines.append(f"square root rule from 2000 W: at 500 W {float(efficiency(2000)) / 2:.1%}")
    lines.append(f"heat largest at {max(range(100, 2340, 10), key=lambda q: q / float(efficiency(q)) - q)} W")
    n = 6
    share = 10 ** (-LOSS_COMB / 10)
    lines.append(f"six modules at {P1DB:.0f} W: {n * P1DB:.0f} W, after {LOSS_COMB} dB {n * P1DB * share:.0f} W; one dead: {((n - 1) / n)**2:.3f} = {n * P1DB * share * ((n - 1) / n)**2:.0f} W")
    lines.append(f"in the balance resistors then: {(n - 1) * P1DB - n * P1DB * ((n - 1) / n)**2:.0f} W")
    write_output(__file__, "f_class", lines)
    write_csv("ch35-gain.csv", ("p", "g"), GAIN)
    write_csv("ch35-eff.csv", ("p", "e"), EFF)


def g_faithful():
    b, dt = clinic_pulse()
    top, z = np.abs(b).max(), np.linspace(-.015, .015, 1201)
    g = 4 / (len(b) * dt) / pulses.GBAR / pulses.DZ
    shape = b / top
    lines, keep_ = [f"side lobes {-shape.min():.1%} of the peak in voltage, {shape.min()**2:.1%} in power"], {}
    per_module = amp_power(top) / 12 * 10 ** (LOSS_COMB / 10)
    cases = [("wanted", shape)] + [(f"module at {p:.0f} W, tail {t:g}", amplify(shape, p, t)) for p in (P1DB, P1DB / 2) for t in (0, 1)] \
        + [("corrected to 0.6 dB and 6 deg", residual(shape))]
    for name, s in cases:
        m = slice_of(s * top + 0j, dt, g, z)
        keep_[name] = m
        lines.append(f"{name}: angle at the centre by area {90 * np.real(s).sum() / shape.sum():.1f}, Mxy {abs(m[600]):.3f}, width {pulses.width(z, m) * 1e3:.2f} mm, outside 4 mm over inside {outside(z, m, 4e-3):.3f}, largest beyond 4 mm {np.abs(m[np.abs(z) > 4e-3]).max():.3f}")
    ref = read("ch14", "clinic_refocusing_peak_verse")
    for p in (P1DB,):
        q = p * (ref / top) ** 2
        a = float(abs(amplify(np.array([1.0, ref / top]), p)[1])) / (ref / top)
        lines.append(f"set right at {top * 1e6:.2f} uT = {p:.0f} W: pulse of {ref * 1e6:.2f} uT ({q:.0f} W) comes out {a:.3f} times, 120 deg becomes {120 * a:.0f}")
    names = list(keep_)
    write_csv("ch35-slice.csv", ("z", "want", "raw", "fixed"), [(z[k] * 1e3, *(abs(keep_[n][k]) for n in (names[0], names[2], names[-1]))) for k in range(200, 1001, 3)])
    s = amplify(shape, P1DB)
    write_csv("ch35-wave.csv", ("t", "want", "raw"), [((k + .5) * dt * 1e3, shape[k], s[k]) for k in range(0, len(b), 3)])
    write_output(__file__, "g_faithful", lines)
    return per_module


def rise(heat, dt):
    """Junction above case for a heat (W) given in steps dt; the drawn curve is the answer to a step of 1 W."""
    t = np.arange(len(heat) + 1) * dt
    z = np.interp(np.log(np.maximum(t, 1e-9)), np.log(ZTH[:, 0]), ZTH[:, 1], left=0)
    z[0] = 0
    return np.convolve(heat, np.diff(z))[:len(heat)]


def h_heat(per_module, modules=12, name="h_heat"):
    lines = []
    for p, t in ((2000, 1e-4), (2000, 2e-3), (2000, 1e-2)):
        h = p / float(efficiency(p)) - p
        lines.append(f"{p} W for {t * 1e3:g} ms: heat {h:.0f} W, rise {h * np.interp(math.log(t), np.log(ZTH[:, 0]), ZTH[:, 1]):.0f} K")
    lines.append(f"{p} W for ever: {h * .077:.0f} K")
    ex, dt = clinic_pulse()
    T = 4e-3
    q, d = pulses.slr("refocusing", math.radians(120), 4, T)
    v, _, hstep = pulses.verse(q, 4 / T / pulses.GBAR / pulses.DZ, d, T, 7e-3, pulses.CLINIC["slew"])
    unit = per_module / np.abs(ex).max() ** 2
    step = 2e-5
    ta, tb = np.arange(100) * step, np.arange(200) * step
    pa = np.interp(ta, np.arange(len(ex)) * dt, unit * ex**2)
    pb = np.interp(tb, np.arange(len(v)) * hstep, unit * np.abs(v) ** 2)
    slot = np.zeros(int(.2 / step))        # one slice of 20 in TR 4 s: 0.2 s
    slot[:100] = pa / efficiency(pa) - pa
    esp = int(.01 / step)                  # echo spacing 10 ms, A-610
    for k in range(16):
        a = esp // 2 + k * esp
        slot[a:a + 200] = pb / efficiency(pb) - pb
    train = np.tile(slot, 8)
    r = rise(train, step)
    last = r[-len(slot):]
    lines.append(f"module peak in the slice pulse {per_module:.0f} W; mean heat in the protocol {slot.mean():.1f} W; mean RF {(pa.sum() + 16 * pb.sum()) / len(slot):.1f} W")
    lines.append(f"protocol: mean rise {last.mean():.1f} K, highest {last.max():.1f} K")
    lines.append(f"supply for {modules} modules: {modules * (slot.mean() + (pa.sum() + 16 * pb.sum()) / len(slot)):.0f} W mean")
    full = np.full(100, P1DB / float(efficiency(P1DB)) - P1DB)
    lines.append(f"rectangular 2 ms at {P1DB:.0f} W: {rise(full, step).max():.0f} K")
    if modules == 6:
        write_csv("ch35-heat.csv", ("t", "h", "r"), [(k * step * 1e3, slot[k], last[k]) for k in range(0, 2500, 5)])
    # current of one module and the capacitor that keeps the voltage
    amp = P1DB / float(efficiency(P1DB)) / VDD
    cap = amp * 2e-3 / (.02 * VDD)
    lines.append(f"{P1DB:.0f} W for 2 ms: {amp:.0f} A, {amp * 2:.0f} mC; for a fall of 2 % {cap * 1e3:.0f} mF, {cap * VDD**2 / 2:.0f} J each, {modules * cap * VDD**2 / 2:.0f} J for {modules}")
    write_output(__file__, name, lines)
    return cap


# [start: coupler]
def seen(gamma, directivity_db):
    """Smallest and largest reflection a coupler can show."""
    d = 10 ** (-directivity_db / 20)
    return max(0.0, (gamma - d) / (1 + gamma * d)), \
        (gamma + d) / (1 - gamma * d)
# [end: coupler]


def i_reflect():
    lines, p = [], read("ch33", "power_per_port_15uT_amplifier")
    empty = read("ch33", "reflection_empty")
    for g in (.05, .1, empty, 1.0):
        lines.append(f"reflection {g:.2f}: {g * g:.2%} = {g * g * p:.0f} W of {p:.0f}, voltage up to {math.sqrt(100 * p) * (1 + g):.0f} V, VSWR {(1 + g) / (1 - g) if g < 1 else math.inf:.2f}; coupler 20 dB {seen(g, 20)[0]:.3f} to {seen(g, 20)[1]:.3f}, 30 dB {seen(g, 30)[0]:.3f} to {seen(g, 30)[1]:.3f}")
    lines.append(f"coupler -60 dB: {p * 1e-6 * 1e3:.2f} mW forward")
    e = float(efficiency(2000))
    normal, short = 2000 / e - 2000, 2000 / e
    lines.append(f"module 2000 W: heat {normal:.0f} W matched, {short:.0f} W if nothing leaves, {short / normal:.1f} times")
    limit = (TJMAX - CASE) / short
    lines.append(f"to {TJMAX:.0f} C from {CASE:.0f} C: {limit:.4f} K/W, reached after {math.exp(np.interp(limit, ZTH[:, 1], np.log(ZTH[:, 0]))) * 1e3:.0f} ms; matched for ever {normal * .077 + CASE:.0f} C")
    limit = (TJMAX - CASE - 40) / short
    lines.append(f"if it is 40 K warmer at the start: {math.exp(np.interp(limit, ZTH[:, 1], np.log(ZTH[:, 0]))) * 1e3:.0f} ms")
    for db in (1, 2):                      # the wave crosses the cable twice
        way = 10 ** (-2 * db / 20)
        for name, g in (("empty coil", empty), ("broken at the coil", 1.0)):
            q = g * way
            lines.append(f"at the amplifier, {db} dB cable, {name}: {q:.2f} = {q * q:.0%} = {q * q * p:.0f} W; a 20 dB coupler shows {seen(q, 20)[0]:.2f} to {seen(q, 20)[1]:.2f}, 30 dB {seen(q, 30)[0]:.2f} to {seen(q, 30)[1]:.2f}")
    write_output(__file__, "i_reflect", lines)


def j_size():
    share = 10 ** (-LOSS_COMB / 10)
    have = 12 * P1DB * share
    lines = [f"twelve modules: {have / 1e3:.1f} kW, {have / 2e3:.1f} kW for each port"]
    top = read("ch14", "clinic_excitation_peak")
    lo = RELOAD[1] / RELOAD[0]
    for k in (1.2, 1.0, .9, .8, lo, .6):
        c = RELOAD[0] * k
        lines.append(f"coil factor {k:.2f} ({c * 1e6:.3f} uT/sqrt W): slice {amp_power(top, c) / 1e3:.1f} kW, 15 uT {amp_power(B1_TOP, c) / 1e3:.1f} kW, "
                     f"24 kW gives {c * math.sqrt(have / 10 ** (LOSS_CABLE / 10)) * 1e6:.1f} uT")
    lines.append(f"cable 2 dB instead of 1 dB: 15 uT {amp_power(B1_TOP) * 10**.1 / 1e3:.1f} kW, with the poor coil {amp_power(B1_TOP, RELOAD[1]) * 10**.1 / 1e3:.1f} kW")
    lines.append(f"24 uT: {read('ch33', 'peak_power_24uT_amplifier') / 1e3:.1f} kW")
    need = amp_power(B1_TOP, RELOAD[1])
    lines.append(f"the other side: {need / 1e3:.1f} kW over 1.45 = {need / 1.45e3:.1f} kW; 2 dB of cable {need * 10**.1 / 1e3:.1f} kW; reflection 0.43 {need / (1 - .43**2) / 1e3:.1f} kW")
    port = have / 2
    for db in (1, 2):
        way = 10 ** (-db / 10)
        for name, g in (("empty coil", read("ch33", "reflection_empty")), ("broken", 1.0)):
            q = g * way
            lines.append(f"12 kW port, {db} dB, {name}: back {q * q * port:.0f} W, shown {seen(q, 20)[0]**2 * port:.0f} to {seen(q, 20)[1]**2 * port:.0f} W")
    lines.append(f"mean {read('ch33', 'average_power_amplifier'):.0f} W = {read('ch33', 'average_power_amplifier') / have:.2%} of the peak")
    lines.append(f"the slice pulse uses {amp_power(top) / have:.0%} of it, 15 uT {amp_power(B1_TOP) / have:.0%}")
    lines.append(f"slice pulse 1.5 times longer with the poor coil: {amp_power(top, RELOAD[1]) / 1.5**2 / 1e3:.1f} kW")
    write_output(__file__, "j_size", lines)
    return have


def rec(value, unit, note, tag="computed", source="companion/ch35/amplifier.py"):
    return {"value": value, "unit": unit, "note": note, "tag": tag, "source": source, "retrieved": "2026-12-24"}


def main():
    from ch35 import switch
    assert abs(12 * P1DB * 10 ** (-LOSS_COMB / 10) / 2 - switch.P_FINAL) < 1
    f_class()
    per = g_faithful()
    h_heat(2 * per, 6, "h_heat_six")
    cap = h_heat(per)
    i_reflect()
    have = j_size()
    publish("ch35", {**switch.handover(),
        "amplifier_peak_power": rec(have, "W", "3 T design on paper, both ports: twelve modules at their 1 dB point behind 0.2 dB of combiner"),
        "amplifier_peak_power_per_port": rec(have / 2, "W", "one port"),
        "amplifier_need_15uT_poor_coil": rec(float(amp_power(B1_TOP, RELOAD[1])), "W", "15 uT with the smallest value of chapter 33, muscle cylinder of 17 cm radius, not the largest body; 0.110 uT per root watt, 1 dB of cable"),
        "module_power": rec(P1DB, "W", "1 dB compression of one push-pull LDMOS transistor, 108 MHz, 65 V", "document", "ampleon2022art2k0fe"),
        "module_supply_voltage": rec(VDD, "V", "its supply", "document", "ampleon2022art2k0fe"),
        "module_storage_capacitance": rec(cap, "F", "falls 2 % in 2 ms at full power without recharge"),
        "mismatch_trip_time": rec(1e-4, "s", "length of one test at 65:1, 108 MHz, 2000 W: an upper bound, no promise; built trips aim at a few us", "document", "ampleon2022art2k0fe"),
        "reflection_trip": rec(.6, "1", "amplitude at the amplifier: above the empty coil and below a break at the coil, 20 dB coupler, 1 dB cable; protects the amplifier only, not the patient"),
        "reflected_power_trip": rec(3000.0, "W", "second limit, one port of 12 kW: above what the coupler can show for the empty coil; protects the amplifier only", "assumed"),
        "amplifier_range_15uT": rec([16e3, 30e3], "W", "defensible range of the peak power for 15 uT, both ports; 24 kW is a middle value, no worst case"),
        "amplifier_b1_at_full_power": rec([r * math.sqrt(have / 10 ** (LOSS_CABLE / 10)) for r in RELOAD], "T", "what a false command can send: efficiency 0.154 and 0.110 uT per root watt"),
        "coupler_directivity": rec(20.0, "dB", "of the example", "assumed"),
        "coupler_error": rec(.1, "1", "leak in amplitude of a 20 dB coupler"),
        "gate_time": rec(25e-6, "s", "rise or fall, 10 to 90 %, upper limit in a 1995 patent for 5 to 25 MHz; 0.8 us reported for one product", "document", "us5477188"),
    })


if __name__ == "__main__":
    main()
