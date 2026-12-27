"""Chapter 64: where a fault current goes, and what stays when nothing flows.

    python companion/ch64/fault_path.py              # all outputs, curves, handover
    python companion/ch64/fault_path.py --extra 1.0  # a joint of 1 ohm in the
                                                     # protective conductor
A calculation for learning. It judges no installation and protects nobody.
"""
import argparse
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bookdata import publish, read, write_csv, write_output  # noqa: E402

U, F = 230., 50.                    # mains of the story
RHO, ALPHA = 1.72e-8, 3.93e-3       # copper at 20 C; per kelvin
R_OUTSIDE = 0.35                    # source and street, line and return together
LEAD, CORD = (20., 2.5e-6), (2., 1.5e-6)    # length, cross-section
BREAKER = 16.                       # A, type C: magnetic part between 5 and 10 times
C_Y = 4.7e-9                        # from each conductor to the enclosure
METER_HIGH, METER_LOW = 10e6, 10e3
BODY = 1000.
RCD = 0.030
BLEEDER = 5000.                     # one axis, chapter 31; two halves of 2500 ohm

# read from figure 6 of the BEAMA guide (redrawn from IEC 60479): mA, ms
CURVE_B = [(200, 10), (5, 6500), (5, 10000)]
CURVE_C1 = [(500, 10), (490, 50), (440, 100), (350, 200), (270, 300), (100, 500),
            (50, 1000), (40, 2000), (36, 5000), (35, 10000)]
CURVE_C3 = [(1480, 10), (1400, 50), (1300, 100), (1000, 200), (450, 450), (150, 900),
            (100, 1600), (82, 5000), (80, 10000)]


def wire(length, area):
    return RHO * length / area


R_LEAD = wire(*LEAD)
R_CORD = wire(*CORD)
R_PE = R_LEAD + R_CORD              # enclosure to main earth terminal of the building


# [start: loop]
def fault_loop(extra=0.0, body=math.inf):
    """Line touches the enclosure. `extra`: added resistance in the protective
    conductor (math.inf = broken). `body`: from enclosure to building earth.
    Returns fault current, voltage enclosure to building earth, body current."""
    g = (0 if math.isinf(extra) else 1 / (R_PE + extra)) + 1 / body
    if g == 0:
        return 0.0, U, 0.0          # nothing flows; the full voltage waits
    r_back = 1 / g
    current = U / (R_OUTSIDE + R_LEAD + R_CORD + r_back)
    return current, current * r_back, current * r_back / body
# [end: loop]


# [start: leak]
def leakage(load, c=C_Y):
    """No insulation fault, protective conductor broken: the two filter capacitors
    halve the mains. `load`: resistance from enclosure to earth.
    Returns voltage and current (rms)."""
    w = 2 * math.pi * F
    open_voltage = U / 2
    z = 1 / (1j * w * 2 * c)        # both capacitors, seen from the enclosure
    i = open_voltage / (z + load)
    return abs(i * load), abs(i)
# [end: leak]


def open_voltage(c_line, c_neutral):
    """Enclosure without any path to earth, unequal filter capacitors."""
    return U * c_line / (c_line + c_neutral)


def leak_brute(load, c=C_Y):
    """The same by the node equation, without Thevenin."""
    y = 1j * 2 * math.pi * F * c
    v = U * y / (2 * y + 1 / load)
    return abs(v), abs(v) / load


def curve(points, ms):
    """Current of a read curve at a duration (log-log)."""
    i, t = np.array(points, float).T
    return float(np.exp(np.interp(math.log(ms), np.log(t), np.log(i))))


def bank(t, r_half, failed=False):
    """Two banks of 24 mF, each with its OWN supply (chapter 31): their voltages
    t seconds after switching off. failed: the resistor of the second is open."""
    c_half = 2 * read("ch31", "clinical_amplifier_bank")
    v0 = read("ch31", "clinical_amplifier_voltage") / 2
    good = v0 * np.exp(-np.asarray(t, float) / (r_half * c_half))
    other = np.full_like(good, v0) if failed else good
    return good, other


# [start: bank]
def bank_one_supply(t_on, r_half):
    """The other circuit: ONE supply across two capacitors in series, the resistor
    of the first open since t_on seconds, machine still on. Voltages of both."""
    c = 2 * read("ch31", "clinical_amplifier_bank")
    v = read("ch31", "clinical_amplifier_voltage")
    sound = v / 2 * np.exp(-np.asarray(t_on, float) / (r_half * 2 * c))
    return v - sound, sound     # the sum is held by the supply
# [end: bank]


def one_supply_steps(t_on, r_half, n=200000):
    """The same, step by step: the resistor drains the middle point."""
    c = 2 * read("ch31", "clinical_amplifier_bank")
    v = read("ch31", "clinical_amplifier_voltage")
    middle, dt = v / 2, t_on / n        # voltage of the sound (lower) half
    for _ in range(n):
        middle -= middle / r_half / (2 * c) * dt
    return v - middle, middle


def discharge_time(v0, v, r, c):
    return r * c * math.log(v0 / v)


def conductor_k(t0=30., t1=160.):
    """A s^0.5/mm2 of copper: heat of the metal only, linear resistivity."""
    heat = 3.45e-3                  # J/(K mm3)
    beta = 1 / ALPHA - 20.          # resistivity extrapolates to zero at -beta
    rho20 = RHO * 1e3               # ohm mm
    return math.sqrt(heat * (beta + 20) / rho20 * math.log((beta + t1) / (beta + t0)))


def heat_step(current, seconds, area_mm2, t0=30., n=200000):
    """Final temperature of a copper conductor without cooling, step by step."""
    temp, dt = t0, seconds / n
    beta = 1 / ALPHA - 20.
    for _ in range(n):
        rho = RHO * 1e3 * (beta + temp) / (beta + 20)
        temp += rho * (current / area_mm2) ** 2 * dt / 3.45e-3
    return temp


def energy(c, v):
    return 0.5 * c * v * v


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    ap.add_argument("--extra", type=float, help="ohm added to the protective conductor")
    a = ap.parse_args()
    if a.extra is not None:
        i, v, _ = fault_loop(a.extra)
        print(f"fault current {i:.1f} A, enclosure {v:.0f} V to building earth")
        return
    i0, v0, _ = fault_loop()
    loop = U / i0
    lines = [f"loop at the socket {R_OUTSIDE + 2 * R_LEAD:.3f} ohm, at the enclosure {loop:.3f} ohm",
             f"fault current {i0:.0f} A, touch voltage {v0:.1f} V, line part {U - v0:.0f} V"]
    for x in (0, .5, 1, 2, 10, 1000, math.inf):
        i, v, _ = fault_loop(x)
        lines.append(f"extra {x:7} ohm: {i:8.2f} A = {i / BREAKER:6.2f} x 16 A, enclosure {v:6.1f} V")
    i, v, ib = fault_loop(math.inf, BODY)
    lines.append(f"broken, body 1000 ohm: {1e3 * ib:.0f} mA")
    for load in (METER_HIGH, METER_LOW, BODY, R_PE):
        v, i = leakage(load)
        lines.append(f"leak, load {load:10.4g} ohm: {v:10.4g} V  {1e3 * i:.4f} mA")
    for b in (300, 1000, 1e5):
        lines.append(f"230 V over {b:8.0f} ohm: {1e3 * U / b:.4g} mA")
    v31, c31 = read("ch31", "clinical_amplifier_voltage"), read("ch31", "clinical_amplifier_bank")
    for r in (BLEEDER, 10 * BLEEDER):
        lines.append(f"bleeder {r:6.0f} ohm: loss {v31**2 / r:.0f} W, to 50 V {discharge_time(v31, 50, r, c31):.0f} s")
    g, o = bank(237., BLEEDER / 2, True)
    lines.append(f"one resistor failed, 237 s: halves {g:.1f} V and {o:.0f} V, sum {g + o:.0f} V, "
                 f"{energy(2 * c31, float(o)):.0f} J stay")
    for m in (2, 5, 10):
        hi, lo = bank_one_supply(60. * m, BLEEDER / 2)
        lines.append(f"one supply for both, resistor open since {m} min: {hi:.0f} V and {lo:.0f} V")
    lines.append(f"  energy of the open one at {v31:.0f} V: {energy(2 * c31, v31) / 1e3:.0f} kJ")
    lines.append(f"filter capacitors 20 % apart from nominal: {open_voltage(.8, 1.2):.0f} to {open_voltage(1.2, .8):.0f} V")
    k70 = conductor_k(70.)
    lines.append(f"core of a loaded cable: k {k70:.0f}; {i0 * .4**.5 / k70:.2f} mm2 for 0.4 s, "
                 f"{i0 * .1**.5 / k70:.2f} for 0.1 s; 1.5 mm2 bears it {(1.5 * k70 / i0)**2:.2f} s")
    c35, v35 = read("ch35", "module_storage_capacitance"), read("ch35", "module_supply_voltage")
    lines += [f"RF module {energy(c35, v35):.0f} J, twelve {12 * energy(c35, v35):.0f} J",
              f"supply capacitor 330 uF at {U * 2**.5:.0f} V: {energy(330e-6, U * 2**.5):.1f} J",
              f"conductor k {conductor_k():.0f}; area for {i0:.0f} A, 0.4 s: {i0 * .4**.5 / conductor_k():.2f} mm2",
              f"edge 1300 V/100 ns, 0.5 nF: {.5e-9 * 1300 / 100e-9:.1f} A; 50 nH: "
              f"{50e-9 * 6.5 / 100e-9:.2f} V",
              f"contact 0.5 ohm at 16 A: {.5 * 256:.0f} W; 10 mohm at 280 A: "
              f"{.01 * read('ch31', 'clinical_amplifier_rms_current')**2:.0f} W"]
    lw, rw = 4.6e-6, wire(3, 4e-6)
    for f in (50., 1e6, 127.7e6):
        w = 2 * math.pi * f
        lines.append(f"{f:11.0f} Hz: 3 m wire {math.hypot(rw, w * lw):.4g} ohm, 4.7 nF {1 / (w * C_Y):.4g} ohm")
    lines.append(f"equal at {1 / (2 * math.pi * math.sqrt(lw * C_Y)) / 1e6:.2f} MHz")
    write_output(__file__, "results", lines)

    ms = np.geomspace(10, 10000, 60)
    write_csv("ch64-zones.csv", ["b", "c1", "c3", "ms"],
              [[curve(c, t) for c in (CURVE_B, CURVE_C1, CURVE_C3)] + [t] for t in ms])
    t = np.linspace(0, 600, 61)
    ok = sum(bank(t, BLEEDER / 2))
    bad = sum(bank(t, BLEEDER / 2, True))
    write_csv("ch64-bank.csv", ["t", "ok", "bad"], zip(t, ok, bad))
    f = np.geomspace(10, 1e8, 80)
    w = 2 * np.pi * f
    write_csv("ch64-emc.csv", ["f", "wire", "cap"], zip(f, np.hypot(rw, w * lw), 1 / (w * C_Y)))

    def rec(value, unit, note, tag="computed", source="companion/ch64/fault_path.py"):
        return dict(value=value, unit=unit, note=note, tag=tag, source=source, retrieved="2026-12-24")
    v_leak, i_leak = leakage(METER_LOW)
    publish("ch64", {
        "enclosure_fault_current": rec(round(i0, 1), "A", "bench cabinet, line touches enclosure, protective conductor whole; resistances at 20 C"),
        "enclosure_touch_voltage": rec(round(v0, 1), "V", "same fault, enclosure to main earth terminal of the building, until disconnection"),
        "enclosure_voltage_open_conductor": rec(U, "V", "same fault, protective conductor broken; no current, no protection acts"),
        "bench_leakage_current": rec(round(i_leak * 1e3, 3), "mA", "through the filter, 4.7 nF per side, 230 V 50 Hz; no fault"),
        "bank_half_voltage_after_resistor_failure": rec(1300., "V", "one of the two 24 mF banks of one axis, each with its own supply, if its discharge resistor is open; self-discharge neglected"),
        "bank_half_voltage_one_supply_resistor_failure": rec(v31, "V", "other circuit, NOT the design: one supply across both; reached about 10 min after the resistor opened, machine on; stays after switching off"),
        "body_example_resistance": rec(BODY, "ohm", "round teaching value; 300 ohm and 100 kilohm are also met", "assumed", "outline/plans/ch64-ledger.yml A-1402"),
    })


if __name__ == "__main__":
    main()
