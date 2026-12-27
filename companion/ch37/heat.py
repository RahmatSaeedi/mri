"""Chapter 37, part 5: numbers, tables, curves and pictures of the chapter (python companion/ch37/heat.py).

The seven body fields are read from companion/ch37/data (1.8 MB, short form); `python companion/ch37/body3d.py` makes them again.
"""
from __future__ import annotations

import math
import os
import struct
import sys
import zlib
from functools import lru_cache

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import constant, publish, read, write_csv, write_output  # noqa: E402
from ch37 import degrees, slice_time  # noqa: E402
from ch37.averages import QUAD, load, points, watts  # noqa: E402
from ch37.body3d import CASES, DENSITY, FREQ, MAPS, MUSCLE, SOFT  # noqa: E402

PI, C0 = math.pi, constant("speed_of_light")
F_BENCH = constant("proton_gyromagnetic_ratio") / (2 * PI) * constant("bench_field")
SCREEN = 2.0                                                      # W/kg on the console, both scans
OUT = os.path.join(os.path.dirname(os.path.dirname(HERE)), "diagrams", "data")


@lru_cache(None)
def person(name):
    return load(name)


# [start: judge]
def judge(d, drive, screen=SCREEN):
    """One drive (weights of the two ports), scaled until the whole body takes `screen` W/kg."""
    k = screen / watts(d["whole"][None], drive)[0]                 # squared scale factor
    ten = watts(d["q10"], drive) * k                               # W/kg in ten grams round each cell
    b1 = np.abs(d["plus"] @ drive) * math.sqrt(k)
    return dict(hot=ten.max(), at=d["where"][ten.argmax()], b1=b1.mean(), spread=b1.std() / b1.mean(), k=k, ten=ten)
# [end: judge]


def drive(ratio, degree):
    """Second port `ratio` times the first, `degree` later."""
    w = np.array([1.0, ratio * np.exp(1j * math.radians(degree))])
    return w / np.linalg.norm(w)


@lru_cache(None)
def sweep(name):
    """All two-port drives: ratio, phase, spread of B1+, hottest ten grams at the same screen number, W/kg per uT2."""
    d, rows = person(name), []
    for e in np.linspace(-2, 3, 41):
        for deg in range(0, 360, 10):
            j = judge(d, drive(2**e, deg))
            rows.append((2**e, deg, j["spread"], j["hot"], SCREEN / (j["b1"] * 1e6)**2))
    return np.array(rows)


CABLES = np.array([[1, 1], [1, -1]]) / math.sqrt(2)               # field directions from two cables at 45 degrees on either side


def peak_watts(d, v, total, efficiency, turn=CABLES):
    """Peak watts at the amplifier per cable for the same mean B1+: heat in the body plus copper loss (current squared).
    `total`: both cables in quadrature. Returns watts used and watts that must be sent (part of them comes back)."""
    share = 1 - (efficiency / read("ch33", "body_coil_b1_per_root_watt_empty"))**2
    body = turn.T @ d["whole"] @ turn
    unit = lambda u: 1 / judge(d, u)["b1"]**2 * judge(d, u)["k"]  # noqa: E731  squared current for one tesla
    quad = watts(d["whole"][None], QUAD)[0]
    z = body + quad * (1 - share) / share * np.eye(2)              # resistance seen by the cables
    c = turn.T @ v
    scale = total * share / quad * unit(v) / unit(QUAD)
    used = (c.conj() * (z @ c)).real * scale
    seen = np.where(np.abs(c) > 1e-3, (z @ c) / np.where(np.abs(c) > 1e-3, c, 1), z[0, 0])
    back = np.abs((seen - np.diag(z)) / (seen + np.diag(z)))**2     # each cable is matched with the other one silent
    return used, used / (1 - back)


def by_hand(b1, touch_area, sigma=SOFT[0]):
    """Contact of hand and thigh on paper: loop area 0.03 m2, one arm, the bridge and the narrowing on both sides."""
    emf = 2 * PI * FREQ * b1 * 0.03
    arm = 0.35 / (sigma * 40e-4)
    bridge = 0.02 / (sigma * touch_area)
    narrowing = 2 / (4 * sigma * math.sqrt(touch_area / PI))
    i = emf / (arm + bridge + narrowing)
    return emf, arm, bridge, narrowing, i, (i / touch_area)**2 / (2 * sigma * DENSITY)


def rec(value, unit, note, tag="computed", source="companion/ch37/heat.py"):
    return {"value": value, "unit": unit, "note": note, "tag": tag, "source": source, "retrieved": "2026-12-24"}


STOPS = np.array([(0.0, 238, 242, 247), (0.3, 178, 205, 236), (0.55, 247, 201, 120), (0.8, 226, 96, 47), (1.0, 120, 12, 30)])


def picture(d, ten, name, zoom=4, lo=0.3, hi=120.0):
    """Largest ten-gram value along the line of sight (from the front), logarithmic colours."""
    vol = np.zeros(d["inside"].shape)
    vol[d["inside"]] = ten
    seen, there = vol.max(1), d["inside"].any(1)
    keep = slice(30, None)
    seen, there = seen[:, keep], there[:, keep]
    u = np.clip(np.log(np.maximum(seen, 1e-6) / lo) / math.log(hi / lo), 0, 1)
    u = np.round(u * 12) / 12
    rgb = np.stack([np.interp(u, STOPS[:, 0], STOPS[:, k]) for k in (1, 2, 3)], -1)
    write_rgb(name, np.kron(rgb, np.ones((zoom, zoom, 1))), np.kron(there, np.ones((zoom, zoom))) > 0)


def write_rgb(name, rgb, inside):
    pic = np.where(inside[..., None], rgb, 255).round().astype(np.uint8).transpose(1, 0, 2)[::-1]
    raw = b"".join(b"\0" + row.tobytes() for row in pic)
    part = lambda tag, d: struct.pack(">I", len(d)) + tag + d + struct.pack(">I", zlib.crc32(tag + d))  # noqa: E731
    data = (b"\x89PNG\r\n\x1a\n" + part(b"IHDR", struct.pack(">IIBBBBB", pic.shape[1], pic.shape[0], 8, 2, 0, 0, 0))
            + part(b"IDAT", zlib.compress(raw, 9)) + part(b"IEND", b""))
    path = os.path.join(OUT, name)
    if not os.path.exists(path) or open(path, "rb").read() != data:
        with open(path, "wb") as f:
            f.write(data)


def main():
    line = []
    def out(name):
        write_output(__file__, name, list(line))
        line.clear()
    say = line.append
    w = 2 * PI * FREQ
    protocol = 1.82e-6

    # a ---------------------------------------------- by hand
    say("round long body, B1+ = 1.82 uT turning, E = w B1 r;  muscle and 0.5 S/m")
    for r in (0, .05, .10, .15):
        e = w * protocol * r
        say(f"r = {100 * r:4.0f} cm: {e:6.1f} V/m, {MUSCLE[0] * e * e / 2 / DENSITY:6.2f} W/kg, {SOFT[0] * e * e / 2 / DENSITY:6.2f} W/kg")
    f = slice_time.exact(MUSCLE)
    b0 = abs(f(1e-3)) / (w * 1e-3)
    say("with waves, over the hand value for the same field in the middle: "
        + ", ".join(f"{100 * r:.0f} cm {abs(f(r)) / (b0 * w * r):.2f}" for r in (.05, .10, .15)))
    out("a_hand")

    # b ---------------------------------------------- chain of averages
    d = person("apart")
    j = judge(d, QUAD)
    p = watts(d["q"], QUAD) * j["k"]
    x = d["where"]
    coil = abs(x[:, 2]) < 0.245
    order = np.sort(p)[::-1]
    n95 = int(np.searchsorted(np.cumsum(order) / p.sum(), 0.95)) + 1
    r = n95 / len(p)
    partial = order[:n95].mean()
    head = x[:, 2] > 0.52
    say(f"mass {d['mass']:.1f} kg; B1+rms for 2 W/kg {j['b1'] * 1e6:.2f} uT (mean in the belly)")
    say(f"hottest cell {p.max():.1f}, hottest ten grams {j['hot']:.1f} at {j['at'].round(3)}")
    say(f"tissue inside the coil length {p[coil].mean():.2f}, {coil.sum() * DENSITY * 1e-6:.1f} kg")
    say(f"95 % of the watts in {100 * r:.0f} % of the mass, mean there {partial:.2f}; limit 10 - 8 r = {10 - 8 * r:.1f}, 10 - 6 r = {10 - 6 * r:.1f}")
    say(f"head {p[head].mean():.2f}; whole body {p.mean():.2f}; watts {p.mean() * d['mass']:.0f}")
    out("b_chain")
    chain = dict(cell=p.max(), ten=j["hot"], partial=partial, coil=p[coil].mean(), head=p[head].mean(), share=r)

    # c ---------------------------------------------- narrow place
    for area in (4e-4, 16e-4):
        emf, arm, bridge, nar, i, s = by_hand(protocol, area)
        say(f"contact {area * 1e4:.0f} cm2: {emf:.0f} V; arm {arm:.0f}, bridge {bridge:.0f}, narrowing {nar:.0f} ohm; {1e3 * i:.0f} mA; {s:.0f} W/kg")
    i = by_hand(protocol, 4e-4)[4]
    say(f"the same current in the forearm of 40 cm2: {(i / 40e-4)**2 / (2 * SOFT[0] * DENSITY):.2f} W/kg")
    out("c_narrow")

    # d ---------------------------------------------- time steps on a slice
    say("cell/mm  steps/period  watts/exact  field at 10 cm/exact  field2/watts")
    for h in (.02, .01, .005):
        a, b, n, g, e = slice_time.compare(h, SOFT)
        say(f"{1e3 * h:7.0f} {n:10d} {a:12.2f} {b:16.2f} {b * b / a:18.3f}")
        if h != .005:
            ex = slice_time.exact(SOFT)
            keep = (g > 0) & (g < .149)
            write_csv(f"ch37-slice{1e3 * h:.0f}.csv", ("r", "e"), [(100 * u, v / b / abs(ex(.10))) for u, v in zip(g[keep], e[keep])])
    ex = slice_time.exact(SOFT)
    write_csv("ch37-exact.csv", ("r", "e"), [(100 * u, abs(ex(u)) / abs(ex(.10))) for u in np.linspace(0, .15, 61)])
    old = slice_time.SHIELD
    slice_time.SHIELD = .50
    a, b, *_ = slice_time.compare(.01, SOFT)
    slice_time.SHIELD = old
    say(f"metal tube 14 instead of 2 cm behind the coil, 10 mm: watts {a:.2f}, field {b:.2f}")
    say(f"largest step: 10 mm, slice {.01 / C0 / math.sqrt(2) * 1e12:.1f} ps, space {.01 / C0 / math.sqrt(3) * 1e12:.1f} ps; period {1e12 / FREQ:.0f} ps")
    _, _, _, e, _ = slice_time.simulate(.01, SOFT, 1, 1.03)
    say(f"3 % beyond the limit, one period: 10^{math.log10(np.abs(e).max()):.0f} V/m")
    say(f"pulse sent back by the edge of the grid: metal {100 * slice_time.edge('wall'):.0f} %, absorbing {100 * slice_time.edge('simple'):.2f} %")
    out("d_steps")

    # e ---------------------------------------------- seven bodies
    say("case          kg    B1/uT  hottest 10 g  at x, z (cm)  absorbed/supplied")
    hot = {}
    for name in CASES:
        q = person(name)
        c = judge(q, QUAD)
        hot[name] = c["hot"]
        ab = [q["whole"][m, m].real * q["mass"] / q["supplied"][m] for m in (0, 1)]
        say(f"{name:13s} {q['mass']:.1f} {c['b1'] * 1e6:6.2f} {c['hot']:9.1f} {100 * c['at'][0]:9.0f} {100 * c['at'][2]:5.0f}     {ab[0]:.3f} {ab[1]:.3f}")
        if name in MAPS:
            picture(q, c["ten"], f"ch37-body-{name}.png")
            picture(q, c["ten"] * 0 + 1.1, f"ch37-plain-{name}.png")
    bar = np.round(np.linspace(0, 1, 300) * 12) / 12
    write_rgb("ch37-bar.png", np.stack([np.interp(bar, STOPS[:, 0], STOPS[:, k]) for k in (1, 2, 3)], -1)[:, None].repeat(20, 1), np.ones((300, 20), bool))
    say(f"touch over apart: {hot['touch'] / hot['apart']:.1f} (0.5 S/m), {hot['touch-muscle'] / hot['apart-muscle']:.1f} (muscle), wide contact {hot['touch-wide'] / hot['apart']:.1f}")
    out("e_bodies")

    # f ---------------------------------------------- degrees
    say("tissue   K per minute and W/kg   time constant/min   length/cm   end value K per W/kg")
    for t in degrees.TISSUE:
        say(f"{t:7s} {60 / degrees.TISSUE[t][1]:12.4f} {degrees.time_constant(t) / 60:18.1f} {100 * degrees.length(t):14.1f} {1 / degrees.sink(t):14.2f}")
    minutes = (1, 3, 6, 10, 15, 20, 30)
    rise = {}
    say("rise in K after " + ", ".join(map(str, minutes)) + " min")
    for name in ("apart", "touch"):
        q = person(name)
        c = judge(q, QUAD)
        box = degrees.crop(q, watts(q["q"], QUAD) * c["k"], c["at"])
        for flow in (0, 1, 3):
            rise[name, flow] = [float(t.max()) for t in degrees.warm(*box, minutes, flow)]
            say(f"{name:6s} flow x {flow}: " + " ".join(f"{v:5.1f}" for v in rise[name, flow]))
    write_csv("ch37-rise.csv", ("t", "a1", "a3", "b1", "b3"), [(0, 0, 0, 0, 0)] + [
        (m, rise["apart", 1][i], rise["apart", 3][i], rise["touch", 1][i], rise["touch", 3][i]) for i, m in enumerate(minutes)])
    out("f_degrees")

    # g ---------------------------------------------- what the console knows
    share, coilw = read("ch33", "body_share_phantom"), read("ch33", "average_power_protocol")
    say(f"{coilw} W at the coil, share {share}: {coilw * share:.0f} W, 75 kg: {coilw * share / 75:.2f} W/kg")
    for s2, kg in ((.5, 75), (.8, 75), (.6, 60), (.6, 90), (.8, 60)):
        say(f"  share {s2}, {kg} kg: {coilw * s2 / kg:.2f} W/kg")
    say(f"watts for 2 W/kg and 75 kg: body {2 * 75}, coil {150 / share:.0f}")
    say(f"energy dose at 2 W/kg: 120 W min/kg after {120 / 2:.0f} min")
    say(f"10 s mean: 4 W/kg for 10 s warms the mean of the body by {4 * 10 / 3421:.3f} K, the contact by {2 * hot['touch'] * 10 / 3421:.2f} K")
    model = (protocol * 1e6)**2 * 2 / (1e6 * j["b1"])**2
    say(f"the protocol in the model body: {model:.2f} W/kg, {model * d['mass']:.0f} W; over the phantom: watts x {model * d['mass'] / (coilw * share):.2f}, mass x {75 / d['mass']:.2f}")
    low, empty = read("ch33", "efficiency_range_body")[0], read("ch33", "body_coil_b1_per_root_watt_empty")
    s2 = 1 - (low / empty)**2
    say(f"muscle cylinder of chapter 33: share {s2:.2f}, {(protocol / low)**2 * s2:.0f} W in the body")
    burst = 24e3 * 10**-.1 * share / 75
    say(f"24 kW without a pause: {burst:.0f} W/kg, 10 s limit filled after {40 / burst:.2f} s, contact then {40 * hot['touch'] / 2 / 3421:.1f} K")
    out("g_console")

    # h ---------------------------------------------- two ports
    for name in ("apart", "touch"):
        q = person(name)
        say(f"{name}: whole body {q['whole'][0, 0].real:.3f} {q['whole'][1, 1].real:.3f}, off {abs(q['whole'][0, 1]):.4f} W/kg per A2")
        for label, cell in (("contact", (.175, .005, -.195)), ("armpit", (.175, .005, .215)), ("hip", (.065, -.065, -.155))):
            m = q["q10"][np.linalg.norm(q["where"] - cell, axis=1).argmin()]
            say(f"  {label:8s} {m[0, 0].real:7.3f} {m[1, 1].real:7.3f} {m[0, 1].real:+7.3f} {m[0, 1].imag:+7.3f}i  largest eigenvalue {np.linalg.eigvalsh(m)[-1]:.3f}")
        for label, v in (("quadrature", QUAD), ("port 1", np.array([1, 0j])), ("port 2", np.array([0, 1 + 0j]))):
            c = judge(q, v)
            say(f"  {label:10s} hottest {c['hot']:6.1f} at z {100 * c['at'][2]:4.0f}, B1 {1e6 * c['b1']:.2f}, spread {c['spread']:.2f}")
        s = sweep(name)
        base = judge(q, QUAD)
        better = s[s[:, 2] < base["spread"]]
        say(f"  drives more even than quadrature: {len(better)} of {len(s)}, hottest {better[:, 3].min():.0f} to {better[:, 3].max():.0f}")
        say(f"  all drives: {s[:, 3].min():.0f} to {s[:, 3].max():.0f}")
        for m in (.05, .10):
            v = points(q["q10"], m)
            say(f"  virtual observation points, {100 * m:.0f} %: {len(v)} for {len(q['q10'])} cells")
    s = sweep("apart")
    pick = s[(s[:, 1] % 30 == 0)]
    write_csv("ch37-sweep.csv", ("cv", "hot"), [(a, b) for a, b in zip(pick[:, 2], pick[:, 3])])
    out("h_ports")

    # i ---------------------------------------------- wires
    k = w * np.sqrt(slice_time.MU0 * (slice_time.EPS0 * MUSCLE[1] - 1j * MUSCLE[0] / w))
    say(f"half a wave in air {100 * C0 / FREQ / 2:.0f} cm, at 1.5 T {100 * C0 / FREQ:.0f} cm; in muscle {100 * PI / k.real:.1f} cm")
    say(f"muscle at 1.5 T, 0.688 S/m, 72.3: {100 * PI / (w / 2 * np.sqrt(slice_time.MU0 * (slice_time.EPS0 * 72.3 - 2j * .688 / w))).real:.1f} cm")
    out("i_wires")

    # k ---------------------------------------------- bench
    b = read("ch14", "bench_slice_pulse_peak")
    e = .5 * 2 * PI * F_BENCH * 2 * b * .06
    say(f"bench, solenoid, r = 6 cm, B1+ {b * 1e6:.1f} uT: {e:.1f} V/m, {.551 * e * e / 2 / 1090:.3f} W/kg during the peak")
    say(f"0.27 W for 1 s in 1 kg of water: {.27 / 4180 * 1e3:.3f} mK")
    e = .5 * 2 * PI * F_BENCH * 2 * 20e-6 * .075
    say(f"head of 7.5 cm, 20 uT without a pause: {.551 * e * e / 2 / 1090:.3f} W/kg at the edge")
    say(f"the same at 200 uT: {100 * .551 * e * e / 2 / 1090:.1f} W/kg")
    out("k_bench")

    # s ---------------------------------------------- studio
    s = sweep("apart")
    ok = s[s[:, 2] < judge(d, QUAD)["spread"]]
    even, cool = s[s[:, 2].argmin()], ok[ok[:, 3].argmin()]
    settings = {"quadrature": (1.0, 90.0), "most even": tuple(even[:2]), "least hot": tuple(cool[:2]), "port 2 only": (1e6, 0.0)}
    say("setting       ratio phase | spread  W/kg per uT2  hottest/screen in: apart touch stout muscle | share of port 1")
    keep = {}
    for name, (ra, ph) in settings.items():
        v = drive(ra, ph)
        c = judge(d, v)
        hots = [judge(person(n), v)["hot"] / 2 for n in ("apart", "touch", "apart-stout", "apart-muscle")]
        per = [2 / (1e6 * judge(person(n), v)["b1"])**2 for n in ("apart", "apart-stout", "apart-muscle")]
        q = d["whole"]
        p1 = abs(v[0])**2 * q[0, 0].real / watts(q[None], v)[0]
        keep[name] = (c["spread"], per, hots, p1)
        say(f"{name:12s} {min(ra, 99):5.2f} {ph:4.0f} | {c['spread']:.2f} " + " ".join(f"{u:.3f}" for u in per) + " | "
            + " ".join(f"{u:5.1f}" for u in hots) + f" | {p1:.2f}")
    need = {}
    for label, turn in (("cables along the two fields", np.eye(2)), ("cables at 45 degrees", CABLES)):
        say(label + ": kW per cable at the amplifier, used (sent), 15 uT, phantom coil and poorest coil")
        for name, (ra, ph) in settings.items():
            v, text = drive(ra, ph), []
            for total, eff in ((read("ch33", "peak_power_15uT_amplifier"), read("ch33", "body_coil_b1_per_root_watt_loaded")),
                               (read("ch35", "amplifier_need_15uT_poor_coil"), low)):
                used, sent = peak_watts(d, v, total, eff, turn)
                need[label[:12], name, eff] = sent.max()
                text.append(f"{used[0] / 1e3:5.1f} ({sent[0] / 1e3:5.1f}) {used[1] / 1e3:5.1f} ({sent[1] / 1e3:5.1f})")
            say(f"  {name:12s} " + " | ".join(text))
    even_sent = need["cables at 45", "most even", low]
    say(f"most even, poorest coil: 12 kW per cable gives {15 * math.sqrt(12e3 / even_sent):.1f} uT")
    one = CABLES @ np.array([1, 0j])
    say("fault: all watts in one cable, hottest/screen: " + ", ".join(f"{n} {judge(person(n), one)['hot'] / 2:.1f}" for n in ("apart", "touch")))
    say("one field direction alone (port 1): " + ", ".join(f"{n} {judge(person(n), np.array([1, 0j]))['hot'] / 2:.1f}" for n in ("apart", "touch")))
    out("s_studio")

    publish("ch37", {
        "whole_body_share_of_coil_length": rec(round(float(p[coil].sum() / p.sum()), 2), "", "share of the watts that lies within the length of the coil; model body, quadrature"),
        "hottest_ten_grams_apart": rec(round(hot["apart"], 1), "W/kg", "largest SAR averaged over 10 g (not a temperature) at 2 W/kg whole body, arms apart from the trunk, uniform tissue 0.5 S/m, 3 T, quadrature, belly in the middle of the coil"),
        "hottest_ten_grams_contact": rec(round(hot["touch"], 1), "W/kg", "same, hand and thigh joined by a bridge of tissue 2 cm long, 2 cm by 2 cm wide, 19 cm below the middle of the coil, near the end ring; capacitor fields missing"),
        "hottest_ten_grams_wide_contact": rec(round(hot["touch-wide"], 1), "W/kg", "same, 4 cm by 4 cm"),
        "contact_rise_15min": rec(round(rise["touch", 1][4], 1), "K", "same, 15 min at 2 W/kg, constant blood flow of resting muscle; 12 K with three times the flow, as resting skin; no time allowed: finer published models are 3 to 15 times faster"),
        "apart_rise_15min": rec(round(rise["apart", 1][4], 1), "K", "arms apart, hottest place (armpit), 15 min at 2 W/kg"),
        "b1rms_at_2_w_per_kg": rec(round(1e6 * j["b1"], 2) * 1e-6, "T", "mean in the belly of the model body, no property of a patient"),
        "muscle_perfusion_time": rec(round(degrees.time_constant("muscle")), "s", "heat capacity over blood flow, IT'IS 5.0"),
        "muscle_perfusion_length": rec(round(degrees.length("muscle"), 4), "m", "square root of conduction over blood flow"),
        "hottest_ten_grams_contact_middle": rec(round(hot["touch-middle"], 1), "W/kg", "same contact of 2 cm by 2 cm, but in the middle of the coil"),
        "contact_rise_15min_range": rec([round(rise["touch", 3][4], 1), round(rise["touch", 1][4], 1)], "K", "blood flow three times that of resting muscle, and once; model, no time allowed"),
        "absorbed_split_field_directions": rec(round(keep["quadrature"][3], 2), "", "share of the front-to-back field in quadrature, heat in the body only, ellipse 34 x 22 cm; no split between two cables"),
        "cable_split_symmetric": rec(0.5, "", "quadrature, two cables at 45 degrees to the front-back line, body with equal sides"),
        "peak_per_cable_15uT_poor_coil": rec(round(need["cables at 45", "quadrature", low], -2), "W", "at the amplifier with 1 dB of cable and about 3 % reflection, quadrature, 0.110 uT per root watt, cables at 45 degrees; just at the 12 kW of chapter 35, no margin"),
        "studio_drive": rec([round(float(cool[0]), 2), float(cool[1])], "1, degree", "current of field direction 2 (side to side) over direction 1 (front to back), and its phase; least local SAR among drives more even than quadrature; paper design, no use on people"),
        "studio_repetition_time": rec(4.5, "s", "with margin, worst of three simple bodies 1.7 W/kg; paper design, no use on people"),
        "partial_body_limit_formulas": rec(["10 - 8 r", "10 - 6 r"], "W/kg", "normal, first level; r = exposed mass / body mass, exposed = takes 95 % of the watts", "document", "mhra2026mri"),
        "ten_second_factor": rec(2, "", "mean of any 10 s over the 6 min limit; the 6 min limit holds as well", "document", "mhra2026mri"),
        "room_temperature_rule": rec([25, 0.25], "degC, W/kg per degC", "first level whole body falls above 25 degC until the normal mode value", "document", "mhra2026mri"),
        "absorbed_energy_indication": rec(120, "W min/kg", "the machine tells the operator, scanning is not interrupted by it; no permitted time", "document", "mhra2026mri"),
        "local_tissue_temperature_limits": rec([38, 39, 40], "degC", "head, trunk, extremities; the same in normal and first level", "document", "mhra2026mri"),
        "local_sar_limits": rec([[10, 10, 20], [20, 20, 40]], "W/kg", "10 g, 6 min, head, trunk, extremities; normal, first level; column local RF transmit coil", "document", "mhra2026mri"),
        "volume_coil_definition": rec("homogeneous field over an extended volume: body coil and most head and extremity transmit/receive coils", "", "local = any other, e.g. a surface coil that transmits", "document", "mhra2026mri"),
        "monitor_test_list": rec(["each port alone", "both ports at 0 and at 90 degrees", "zero watts during a pulse is a fault", "trip of the 10 s mean", "trip of the 6 min mean", "trip of the watchdog"], "", "for the bench tests, phantom only"),
        "rf_hazards": rec(["skin contact", "cable or loop", "receive coil that fails to detune", "wrong weight", "wrong body share", "dead power sensor", "one port lost", "wrong phase between ports"], "", "for the risk file; not complete"),
        "calibration_needed": rec(["directional coupler of each port", "power sensor of each port", "phase between the ports"], "", "whole-body SAR rests on them"),
        "limit_whole_body_normal": rec(2.0, "W/kg", "volume transmit coils, 6 min, as given by MHRA 2026", "document", "mhra2026mri"),
        "limit_whole_body_first": rec(4.0, "W/kg", "volume transmit coils, 6 min, as given by MHRA 2026; lower above 25 degC", "document", "mhra2026mri"),
        "limit_head": rec(3.2, "W/kg", "volume transmit coils, 6 min, normal and first level, as given by MHRA 2026", "document", "mhra2026mri"),
    })


if __name__ == "__main__":
    main()
