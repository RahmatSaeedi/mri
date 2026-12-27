"""Chapter 23: numbers of building the 3 T magnet of chapter 22.
Run it to write every number and every plot of the chapter (about 80 s):

    python companion/ch23/build.py

place.py  position errors, forces between the coils, shorted turn
coil.py   tension, cooling, slip, resin, resistances, own resonance of a coil
zone.py   least slip that starts a growing normal zone (heat equation)
"""
from __future__ import annotations

import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import publish, read, write_csv, write_output  # noqa: E402
from ch22 import field as F  # noqa: E402
from ch22 import magnet as M  # noqa: E402
from ch23 import coil as C  # noqa: E402
from ch23 import place as P  # noqa: E402
from ch23 import zone as Z  # noqa: E402

I0, L0 = C.I0, C.L0
KM = (3.46, 5.26, 15.54, 13.74)                    # length of each single coil, checked in main()
SLIP = 40e-6                                       # m, the loose wire of the story (A-462)
SHARE = 0.5                                        # share of the work that heats the wire (A-463)
SITES = (180, 320, 430, 480, 540)                  # A, currents at which five loose places slip (A-464)
PIECE = 0.10                                       # m, length of each loose piece (A-464)
PIECE_KM = 8                                       # longest wire piece the group orders (A-465)
JOINT_BUDGET = 2.5e-9                              # ohm, all joints (chapter 20)
TEST_L = 1e-7                                      # H, loop for testing one joint
V_RAMP = 10.0                                      # V (chapter 22)
VOLUME = 2.59e3                                    # J that evaporate one litre of liquid helium


# [start: pieces]
def joints(piece_km):
    """Joints of the closed circuit: every coil has its own pieces, the pieces and the
    switch form one ring, and a ring of n parts has n joints."""
    pieces = 2 * sum(math.ceil(km / piece_km) for km in KM)
    return pieces, pieces + 1
# [end: pieces]


def training(sites, needed, slip=SLIP):
    """Currents of the quenches of successive charges. needed(i) is the least slip that
    quenches at the current i. A place that has slipped sits better and stays."""
    left, history = sorted(sites), []
    while True:
        reached, quench = I0, False
        for i in list(left):
            if i > I0:
                break
            left.remove(i)
            if slip >= needed(i):
                reached, quench = i, True
                break
        history.append(reached)
        if not quench:
            return history


def main() -> None:
    _, _, turns, coils = M.design()
    per = [r * z for r, z in turns]
    km = [2 * math.pi * (c[0] + c[1]) / 2 * n / 1e3 for c, n in zip(coils, per)]
    assert np.allclose(km, KM, atol=0.006), km
    m3 = coils[2]
    a1, a2, z1, z2, j = m3

    # --- a: position
    out = ["one end coil (main 3) out of place: ppm on the 45 cm sphere",
           "case   peak-to-peak   orders 0..4   rest without 1; 1-2; 1-4"]
    rows = []
    cases = (("0.5 mm along the axis", P.moved(m3, dz=5e-4)), ("radius +0.5 mm", P.moved(m3, dr=5e-4)),
             ("95 turns 10 um too thick", (a1, a2, z1, z2 + 95e-5)), ("48 layers 10 um too thick", (a1, a2 + 48e-5, z1, z2)),
             ("last turn 1.5 mm further", (a1, a2, z1, z2 + 1.5e-3)))
    for name, new in cases:
        q = P.change(m3, new)
        r = [P.pp(q)] + [P.rest(q, range(1, n + 1)) for n in (1, 2, 4)]
        rows.append(r)
        out.append(f"{name}: {r[0]:.0f}   " + " ".join(f"{c:.0f}" for c in P.orders(q)[:5]) + "   "
                   + "; ".join(f"{x:.0f}" for x in r[1:]))
    q05 = P.change(m3, cases[0][1])
    out.append(f"gradient of order 1: {abs(P.orders(q05)[1]) * 1e-6 * P.B0 / 0.225 * 1e3:.2f} mT/m")
    layer = (a2 - 1.75e-3, a2, z1, z2, j)
    turn = (a1, a1 + 1.75e-3, z1, z1 + 3e-3, j)
    out.append(f"outer layer 0.5 mm along the axis: {P.pp(P.change(layer, P.moved(layer, dz=5e-4))):.1f} ppm; "
               f"one turn 0.5 mm: {P.pp(P.change(turn, P.moved(turn, dz=5e-4))):.2f} ppm; "
               f"one turn 0.04 mm: {P.pp(P.change(turn, P.moved(turn, dz=SLIP))):.3f} ppm")
    out.append(f"random +-10 um on 95 turns: {10 * math.sqrt(95):.0f} um; systematic {10 * 95} um")
    write_output(__file__, "a_position", out)
    write_csv("ch23-position.csv", ("i", "axial", "radial"), [(k + 1, *(round(rows[c][k], 1) for c in (0, 1))) for k in range(4)])

    # --- b: slip
    out = ["I (A)  sharing T (K)  heat needed (mJ/m)  force (N/m)  slip limit (um), all, half and a quarter of the work"]
    for i in range(150, 501, 50):
        out.append(f"{i:4d}  {C.sharing(i):.2f}  {1e3 * C.heat_needed(i):.1f}  {i * C.B_PEAK * i / I0:.0f}  "
                   + "  ".join(f"{1e6 * C.slip_limit(i, s):.1f}" for s in (1, .5, .25)))
    lim = {s: C.W.bisect(lambda i: C.slip_limit(i, s) - SLIP, 150, 500) for s in (1, .5, .25)}
    work = SLIP * C.B_PEAK * I0
    out += [f"40 um at 500 A: work {1e3 * work:.1f} mJ/m, needed {1e3 * C.heat_needed(500):.1f}, share {C.heat_needed(500) / work:.2f}",
            "a slip of 40 um quenches above " + ", ".join(f"{v:.0f} A (share {s})" for s, v in lim.items()),
            "slip along the axis at the strongest place (radial field 0.96 T, chapter 22): "
            f"{1e3 * I0 * 0.96 * SLIP:.1f} mJ/m",
            f"smallest zone {1e3 * read('ch21', 'wire_smallest_zone_energy'):.3f} mJ"]
    write_output(__file__, "b_slip", out)
    write_csv("ch23-slip.csv", ("i", "all", "half", "quarter"),
              [(i, *(round(1e6 * C.slip_limit(i, s), 2) for s in (1, .5, .25))) for i in range(150, 501, 10)])

    # --- c: pieces and joints
    out = ["length of single coils (km): " + ", ".join(f"{x:.2f}" for x in km),
           "longest piece (km)  pieces  joints  mean limit per joint (nOhm)"]
    for p in (3, 5.3, 8, 16):
        n, k = joints(p)
        out.append(f"{p:5.1f} {n:4d} {k:4d}  {1e9 * JOINT_BUDGET / k:.3f}")
    out.append(f"drift with 2.5 nOhm: {JOINT_BUDGET / L0 * 3600 * 1e6:.3f} ppm/h")
    write_output(__file__, "c_pieces", out)

    # --- d: tension
    load = [1e6 * x for x in (55.7, 48.8, 34.7, 79.8)]
    n = [r for r, _ in turns]
    out = [f"tension 60 MPa = {C.TENSION * C.METAL:.0f} N; one layer presses {C.TENSION * C.T_LAYER / 0.5 / 1e6:.2f} MPa",
           "former, tension, coil: grip, loss cooling, loss current, remains (1e-4); outer layer at 500 A (MPa)"]
    for name, (e, a) in C.FORMER.items():
        for s in (40e6, 60e6, 80e6):
            for cn, k, x in zip(P.NAMES, n, load):
                b = C.balance(k, x, e, a, s)
                out.append(f"{name} {s / 1e6:.0f} {cn}: " + "  ".join(f"{1e4 * v:.1f}" for v in b[:4]) + f"   {b[4] / 1e6:.0f}")
    for t in (0.005, 0.010):
        b = C.balance(18, load[3], *C.FORMER["steel"], band=200e9 * t / (C.E_WIRE * C.T_LAYER))
        out.append(f"shield, steel, 60 MPa, steel band {1e3 * t:.0f} mm: " + "  ".join(f"{1e4 * v:.1f}" for v in b[:4])
                   + f"   {b[4] / 1e6:.0f}")
    b = C.balance(18, load[3], *C.FORMER["glass-epoxy"], 40e6, band=200e9 * 0.010 / (C.E_WIRE * C.T_LAYER))
    out.append("shield, glass-epoxy, 40 MPa, steel band 10 mm: " + "  ".join(f"{1e4 * v:.1f}" for v in b[:4]) + f"   {b[4] / 1e6:.0f}")
    left, eps = C.layers(48, C.stiffness(200e9), C.TENSION)
    out += [f"main 3 on steel, stress after winding: layer 1 {left[0] / 1e6:.0f}, 12 {left[11] / 1e6:.0f}, 24 {left[23] / 1e6:.0f}, "
            f"48 {left[47] / 1e6:.0f} MPa; layers under half: {sum(x < 30e6 for x in left)}",
            f"strain of the former {1e4 * eps:.1f}e-4, stress {200e9 * eps / 1e6:.0f} MPa, pressure {200e9 * eps * .02 / .5 / 1e6:.1f} MPa",
            f"layers of main 3 that are pressed, not pulled: {sum(x < 0 for x in left)}",
            f"long steel tube 20 mm, radius 490 mm, buckles under a fluid pressure of {C.buckling(200e9, 0.020, 0.490) / 1e6:.1f} MPa"]
    write_output(__file__, "d_tension", out)
    write_csv("ch23-layers.csv", ("k", "steel", "aluminium"),
              [(k + 1, round(x / 1e6, 2), round(y / 1e6, 2)) for k, (x, y) in
               enumerate(zip(left, C.layers(48, C.stiffness(75e9), C.TENSION)[0]))])

    # --- e: resin
    need = read("ch21", "wire_smallest_zone_energy")
    out = [f"minimum quench energy at 500 A (chapter 21): {1e3 * need:.3f} mJ",
           "E (GPa)  mismatch  stress one way, two ways (MPa)  energy (J/m3)  volume with that energy (mm3)"]
    for e, x in ((6e9, 12.0e-3), (7e9, 6.4e-3)):
        s1, u1, s2, u2 = C.crack(e, x - C.ALPHA_WIND)
        out.append(f"{e / 1e9:.0f}  {1e3 * (x - C.ALPHA_WIND):.1f}e-3  {s1 / 1e6:.0f}  {s2 / 1e6:.0f}  {u1:.3g}  {1e9 * need / u1:.2f}")
    write_output(__file__, "e_resin", out)

    # --- f: decay of a small loop
    loop = C.loop_inductance(0.025, 1e-3)
    out = [f"loop of radius 25 mm, wire radius 1 mm: {loop * 1e7:.2f}e-7 H; field at the centre at 500 A "
           f"{4e-7 * math.pi * 500 / 0.05 * 1e3:.1f} mT",
           "R (Ohm)  time constant (h)  left after 1 h and 10 h"]
    for r in (1e-11, 1e-12, 1e-13):
        out.append(f"{r:.0e}  {TEST_L / r / 3600:.3g}  {math.exp(-3600 * r / TEST_L):.4f}  {math.exp(-36000 * r / TEST_L):.4f}")
    out += [f"readings 12.50 and 12.05 mT, 10 h apart: R = {TEST_L / 36000 * math.log(12.50 / 12.05):.3g} Ohm",
            f"smallest R seen in 10 h with 0.1 %: {TEST_L / 36000 * 1e-3:.1e} Ohm; 1 nV at 500 A: {1e-9 / 500:.0e} Ohm"]
    write_output(__file__, "f_decay", out)
    write_csv("ch23-decay.csv", ("t", "a", "b", "c"),
              [(h, *(round(100 * math.exp(-3600 * h * r / TEST_L), 3) for r in (1e-11, 1e-12, 1e-13))) for h in np.arange(0, 10.1, .25)])

    # --- g: switch
    t = L0 * I0 / V_RAMP
    out = [f"charging at 10 V: {t:.0f} s = {t / 3600:.2f} h", "V  R (Ohm)  leakage (A)  power (W)  energy (kJ)  helium (L)"]
    for v in (10.0, 5.0):
        for r in (0.05, 2.2, 20.0):
            tt = L0 * I0 / v
            out.append(f"{v:.0f}  {r}  {v / r:.2f}  {v * v / r:.3g}  {v * v / r * tt / 1e3:.3g}  {v * v / r * tt / VOLUME:.3g}")
    ramp, leads = read("ch21", "ramp_loss") / VOLUME, 1.9
    helium = V_RAMP**2 / 20 * t / VOLUME + leads + ramp
    out += [f"helium of one charge at 10 V: switch {V_RAMP**2 / 20 * t / VOLUME:.1f}, leads {leads} (chapter 25), wire at most {ramp:.1f}, "
            f"together {helium:.0f} L, without the heater",
            f"switch wire of US 4904970 (two parallel wires of 11.9 m: 2.2 Ohm): {20 / 2.2 * 11.9:.0f} m of each for 20 Ohm",
            f"switch turned off by mistake at 500 A, 20 Ohm: {500 * 20 / 1e3:.0f} kV, {500**2 * 20 / 1e6:.0f} MW"]
    write_output(__file__, "g_switch", out)

    # --- h: electrical tests
    ind, a, z, w = P.self_inductance(m3, per[2])
    length = 1e3 * km[2]
    out = [f"resistance at 20 C: {C.dc_resistance(1e3):.2f} Ohm/km; main 3 {C.dc_resistance(length):.1f} Ohm; "
           f"whole magnet {C.dc_resistance(C.LENGTH):.0f} Ohm",
           f"main 3 alone: L = {ind:.1f} H; one turn of {per[2]}: {1e2 / per[2]:.3f} % of R and of the field; "
           f"the same change of R for {1 / per[2] / 0.0039:.3f} K"]
    for name, r0, z0 in (("inner corner", a1 + 1e-3, z1 + 1.5e-3), ("middle", (a1 + a2) / 2, (z1 + z2) / 2),
                         ("outer corner", a2 - 1e-3, z2 - 1.5e-3)):
        m = float(F.mutual(a, r0, z - z0).sum() * w)
        lt = F.MU0 * r0 * (math.log(8 * r0 / (0.2235 * (2.90e-3 + 1.65e-3))) - 2)
        rt = C.dc_resistance(2 * math.pi * r0)
        k2 = m * m / (ind * lt)
        out.append(f"shorted turn, {name}: L_turn {lt * 1e6:.2f} uH, R_turn {rt * 1e3:.1f} mOhm, corner {rt / lt / 2 / math.pi:.0f} Hz, "
                   f"inductance falls by {100 * k2:.0f} %")
        if name == "inner corner":
            rows = []
            for f in np.logspace(0, 5, 101):
                x = (2 * math.pi * f * lt / rt) ** 2
                rows.append((round(f, 3), round(100 * (1 - k2 * x / (1 + x)), 3)))
            write_csv("ch23-short.csv", ("f", "l"), rows)
    out.append("own resonance of main 3 (48 layers, 0.1 mm of insulation) and one shorted turn: inductance falls by, "
               "cycles until the swing is 1/e")
    for eps_r in (2.5, 4.5):
        cap = C.layer_capacitance(48, 2 * math.pi * (a1 + a2) / 2 * (z2 - z1), 1e-4, eps_r)
        f0 = 1 / (2 * math.pi * math.sqrt(ind * cap))
        for k2 in (0.188, 0.388):
            drop, cycles = C.shorted(k2, f0 / 510)
            out.append(f"relative permittivity {eps_r}: {1e9 * cap:.1f} nF, {f0:.0f} Hz; k2 {k2}: {100 * drop:.1f} %, {cycles:.1f} cycles; "
                       f"whole coil, copper only: {2 * f0 * ind / C.dc_resistance(length):.0f} cycles")
    out += [f"RRR taken at 293 K instead of 273 K: 100 instead of {100 / (1 + 0.0043 * 20):.0f}",
            f"field test at 0.5 A: {0.5 * C.dc_resistance(C.LENGTH):.0f} V, {0.25 * C.dc_resistance(C.LENGTH):.0f} W, "
            f"{3e3 * 0.5 / 500:.1f} mT; 211 ppm of it = {211e-6 * 3e3:.2f} uT"]
    write_output(__file__, "h_tests", out)

    # --- i: assembly
    f1 = P.force_between([coils[3]], coils[:3], 1e-3)
    q = P.both_ends(P.change(m3, P.moved(m3, dz=-1e-4)))
    area = math.pi * (0.5**2 - 0.48**2)
    force = read("ch22", "clinical_end_coil_force")
    gap = z1 - coils[1][3]
    out = [f"shielding coils together 1 mm along the axis: force {f1 / 1e3:.1f} kN in the same direction; sideways {-f1 / 2e3:.1f} kN (back)",
           f"end-coil force on a steel tube 20 mm thick: area {area * 1e4:.0f} cm2, {force / area / 1e6:.0f} MPa, strain "
           f"{force / area / 200e9:.2e}; gap {1e3 * gap:.0f} mm shortens {force / area / 200e9 * gap * 1e3:.3f} mm",
           f"both end coils 0.1 mm inwards: {P.pp(q):.0f} ppm, orders 0..4 " + " ".join(f"{c:.0f}" for c in P.orders(q)[:5]),
           f"uniform contraction 0.30 %: field at the same current +{0.30 / 0.997:.2f} %, current down by {0.003 * 500:.1f} A"]
    write_output(__file__, "i_assembly", out)

    # --- j: first charge
    out = [f"least slip (um) that starts a growing zone, own heat equation; loose places slip at {', '.join(map(str, SITES))} A",
           "length (cm), share: at 430 A, 480 A; successive charges with a slip of 40 um"]
    base = {}
    for length in (0.10, 0.05, 0.02):
        base[length] = {i: Z.least_slip(i, length) for i in (430, 480)}
        for share in (1, .5, .25):
            need = {i: v / share for i, v in base[length].items()}
            hist = training((430, 480), need.get)
            out.append(f"{100 * length:.0f}, {share}: {1e6 * need[430]:.0f}, {1e6 * need[480]:.0f}; " + ", ".join(f"{h:.0f}" for h in hist))
    half = {i: v / SHARE for i, v in base[PIECE].items()}
    out.append("half as long a slip, 20 um, 10 cm, share 0.5: " + ", ".join(f"{h:.0f}" for h in training((430, 480), half.get, 20e-6)))
    low = {i: Z.least_slip(i, PIECE) / SHARE for i in (180, 320, 390, 410, 450, 490)}
    out.append("10 cm, share 0.5, other currents: " + ", ".join(f"{i} A {1e6 * v:.0f} um" for i, v in low.items()))
    hist = training(SITES, {**half, **low}.get)
    out += ["story, charge by charge (A): " + ", ".join(f"{h:.0f}" for h in hist),
            "exercise, places at 250, 390, 410, 450, 490 A: " + ", ".join(
                f"{h:.0f}" for h in training((250, 390, 410, 450, 490), {250: 1.0, **low}.get)),
            f"stored energy at 430 A: {0.5 * L0 * 430**2 / 1e6:.1f} MJ, at 480 A {0.5 * L0 * 480**2 / 1e6:.1f} MJ"]
    write_output(__file__, "j_training", out)

    # --- examples
    b2 = C.balance(24, 40e6, 200e9, 3.00e-3, 50e6)
    b3 = C.balance(24, 40e6, 75e9, 4.15e-3, 50e6)
    out = [f"24 layers, 40 MPa load, 50 MPa tension: steel left {1e4 * b2[3]:.1f}e-4, aluminium {1e4 * b3[3]:.1f}e-4",
           f"steel squeeze sum {sum(1 / (C.stiffness(200e9) + k) for k in range(24)):.3f}, stiffness {C.stiffness(200e9):.2f}, "
           f"aluminium sum {sum(1 / (C.stiffness(75e9) + k) for k in range(24)):.3f}, stiffness {C.stiffness(75e9):.2f}",
           f"main 3 sums: steel {sum(1 / (C.stiffness(200e9) + k) for k in range(48)):.3f}, "
           f"aluminium {sum(1 / (C.stiffness(75e9) + k) for k in range(48)):.3f}",
           f"loop 2e-7 H, 1.000 to 0.991 in 12 h: {2e-7 / 43200 * math.log(1 / 0.991):.2e} Ohm",
           f"0.5 T head magnet, 20 H, 200 A, 12 joints of 5e-12: {12 * 5e-12 / 20 * 3600 * 1e6:.4f} ppm/h",
           f"5 V, 20 H, 200 A, 10 Ohm: {20 * 200 / 5:.0f} s, {2.5:.1f} W, {2.5 * 800:.0f} J",
           "main 3 along the axis 0.3 mm and main 1 on the same side 0.2 mm, order 1: "
           f"{-0.3 * 422 + 0.2 * 421:.0f}; order 2: {-0.3 * 112 + 0.2 * 217:.0f} ppm"]
    write_output(__file__, "x_examples", out)

    def rec(value, unit, note, tag="computed", source="companion/ch23/build.py"):
        return dict(value=value, unit=unit, note=note, tag=tag, source=source, retrieved="2026-12-24")
    story = ("assumed", "chosen for teaching, Ch 23")
    publish("ch23", {
        "clinical_joint_count": rec(joints(PIECE_KM)[1], "", "closed circuit, wire pieces of at most 8 km, at most two pieces per coil, one switch"),
        "clinical_joint_count_upper": rec(joints(3)[1], "", "upper estimate for the budget of resistance: wire pieces of at most 3 km"),
        "clinical_winding_tension": rec(C.TENSION, "Pa", "stress on the metal of the wire during winding", *story),
        "clinical_end_coil_shift": rec(5e-4, "m", "axial error of one end coil in the story", *story),
        "clinical_end_coil_shift_ppm": rec(round(P.pp(q05), 0), "ppm", "peak-to-peak on 45 cm, one end coil 0.5 mm along the axis"),
        "loose_wire_length": rec(PIECE, "m", "length of each loose piece of wire in the end coil", *story),
        "loose_wire_slip": rec(SLIP, "m", "sudden slip of a loose piece", *story),
        "first_quench_current": rec(430.0, "A", "first charge; the loose piece slips at this current; half of the work heats the wire", *story),
        "second_quench_current": rec(480.0, "A", "second charge; the third one reaches 500 A", *story),
        "switch_open_resistance": rec(20.0, "ohm", "persistent-current switch above its critical temperature; value of a Nb3Sn tape switch in US 5394130", *story),
        "switch_voltage_without_path": rec(20.0 * I0, "V", "switch turns normal at 500 A and there is no parallel path"),
        "clinical_charge_voltage": rec(V_RAMP, "V", "voltage on the magnet, the switch and every protection path during charging", "assumed", "chosen for teaching, Ch 22"),
        "clinical_warm_resistance": rec(round(C.dc_resistance(C.LENGTH), 0), "ohm", "all eight coils in series at 20 C"),
        "helium_per_charge": rec(round(helium, 0), "L", "switch 8.5, leads 1.9, losses of the wire at most 8.2; without the heater of the switch"),
        "helium_per_training": rec(2000.0, "L", "whole-body magnet, one complete training sequence of one to six quenches, NOT one quench", "document", "US 9324486"),
    })


if __name__ == "__main__":
    main()
