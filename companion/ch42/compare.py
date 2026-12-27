"""Chapter 42: record of the outputs against the wish of the file, and faults built in on purpose.

wish() is written from the specification and shares no function with translate(). Both use the same reader of the file
and the same numbers of the machine: a fault in one of those is NOT seen here. The "record" is simulated.
"""
from __future__ import annotations

import math
import os
import sys
from dataclasses import replace

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import write_output  # noqa: E402
from interpreter import AXIS, FULL, Machine, check, held, read_file, replay, translate, wish, wished_gradient, wished_window  # noqa: E402
from train import FILE, SLICES, bloch, echo_times, played, shots  # noqa: E402

ALLOWED = {"size": 0.02, "time": 1.0, "angle": 0.1}                       # share, us, rad (chapter 38)


# [start: compare]
def compare(record, wanted, t):
    """One event: record and wish at the same instants t (us).
    Returns ratio of the sizes, lateness (us), angle (rad)."""
    size = np.abs(record).sum() / np.abs(wanted).sum()
    middle = lambda a: (np.abs(a) * t).sum() / np.abs(a).sum()
    turned = np.angle((np.conj(wanted) * record).sum())
    return size, middle(record) - middle(wanted), turned
# [end: compare]


def windows(shot):
    """(name, begin, end) of each pulse and each gradient lobe of a shot, with 40 us on both sides."""
    out = []
    for b in shot:
        if b["rf"]:
            p = b["rf"]
            a = b["start"] + p["delay"]
            out.append(("pulse " + p["use"], a - 40, a + len(p["shape"]) * p["raster"] + 40))
        for name, axis in AXIS.items():
            g = b[name]
            if g and g["amp"]:
                a = b["start"] + g["delay"]
                out.append((axis, a - 40, a + g["rise"] + g["flat"] + g["fall"] + 40))
    return out


def report(shot, waves, m=Machine()):
    """Record against wish for every event of the shot: pulses, three gradients, gain, receive window, and the time in
    which the file asks for nothing. waves: result of replay(). Rows (name, ratio of the sizes, lateness us, angle)."""
    out, places = [], windows(shot)
    names = {axis: name for name, axis in AXIS.items()}
    for name, a, b in places:
        t = np.arange(a, b) + .5
        if name.startswith("pulse"):
            out.append((name, *map(float, compare(held(waves["pulse"], t), wish(shot, t)[0], t))))
            continue
        got, want = held(waves[name], t), wished_gradient(shot, t, names[name])
        keep = np.abs(want) > 0.3 * np.abs(want).max()                    # a lobe may share its window with its neighbour
        s = float((got[keep] * want[keep]).sum() / (want[keep]**2).sum())
        slope = np.gradient(want)
        out.append((name, s, float(((want - got) * slope).sum() / (slope**2).sum()), 0.0))
    last = shot[-1]["start"] + shot[-1]["duration"]
    t = np.arange(-60, min(last, 100e3)) + .5
    for output, top in (("pulse", m.b1_max), ("read", m.g_max), ("phase", m.g_max), ("slice", m.g_max)):
        quiet = np.ones(t.size, bool)                                     # here the file asks for nothing on this output
        for name, a, b in places:
            if name.startswith(output):
                quiet &= (t < a) | (t > b)
        out.append((output + " elsewhere", 1 + float(np.abs(held(waves[output], t[quiet])).max()) / top, 0.0, 0.0))
    out += switch("gain", waves["gain"], [(b["start"] + b["rf"]["delay"] - m.delay_rf - m.lead,
                                           b["start"] + b["rf"]["delay"] + len(b["rf"]["shape"]) * b["rf"]["raster"] - m.delay_rf)
                                          for b in shot if b["rf"]])
    return out + switch("receive", waves["receive"], [wished_window(b, m) for b in shot if b["adc"]])


def switch(name, wave, wanted):
    """Rows for an output that is on or off: size 0 if the number of switchings is wrong, and the larger lateness."""
    t, v = wave
    on, off = t[v == 1], t[v == 0]
    if len(on) != len(wanted) or len(off) != len(wanted):
        return [(name, 0.0, 0.0, 0.0)]
    return [(name, 1.0, float(max((x - a, y - b), key=abs)), 0.0) for x, y, (a, b) in zip(on, off, wanted)]


def seen(rows):
    """Which kind of difference is larger than allowed."""
    bad = set()
    for _, size, late, turned in rows:
        bad |= ({"size"} if abs(size - 1) > ALLOWED["size"] else set()) | ({"time"} if abs(late) > ALLOWED["time"] else set()) \
            | ({"angle"} if abs(turned) > ALLOWED["angle"] else set())
    return sorted(bad)


def centre_angles(waves, shot):
    """Angle of the record in the middle of each pulse, for the test that compares rows of the image."""
    t = [b["start"] + b["rf"]["delay"] + b["rf"]["center"] - 2.5 for b in shot if b["rf"]]
    return np.angle(held(waves["pulse"], t))


TRUE = Machine()
FAULTS = ("none", "angle from the centre", "angle runs on between pulses", "Q reversed", "delays added", "steps rounded one by one",
          "old calibration number", "gradient path 33 us, table says 20", "repetition 300 ms")


def play(fault, shot):
    """(table, waves at the outputs of the console moved back by the delays in the table, waves in the object)."""
    origin, believed, object_ = "start", TRUE, TRUE
    if fault == "angle from the centre":
        origin = "center"
    if fault == "delays added":
        believed = replace(TRUE, delay_grad=-TRUE.delay_grad, delay_rf=-TRUE.delay_rf)
    if fault == "old calibration number":                                 # object 2 of chapter 41 lies in the coil
        object_ = replace(TRUE, nt_per_step=0.89)
    if fault == "gradient path 33 us, table says 20":
        object_ = replace(TRUE, delay_grad=33.0)
    if fault == "angle runs on between pulses":                           # offset oscillator started once, with the file
        shot = [dict(b, rf=dict(b["rf"], phase=b["rf"]["phase"] + 2e-6 * math.pi * b["rf"]["freq"] * (b["at"] + b["rf"]["delay"])))
                if b["rf"] else b for b in shot]
    table, zero = translate(shot, believed, origin)
    if fault == "Q reversed":
        table = [(t, o, (v[0], -v[1]) if o == "pulse" else v) for t, o, v in table]
    if fault == "steps rounded one by one":                               # 122.88 MHz: 1229 ticks for each 10 us
        table = [(round(t * 1229 / 1228.8), o, v) for t, o, v in table]
    return table, replay(table, zero, TRUE), replay(table, zero, object_)


# faults behind which the first version of this comparison was blind: one test each
WIRING = ("read and phase swapped", "read reversed", "phase missing", "read 13 us late", "receive window 96 us late", "gain missing")


def miswired(fault, shot):
    """Record of the outputs with one fault of WIRING in the table."""
    table, zero = translate(shot)
    move = lambda name, us: [(t + round(us / TRUE.tick) if o == name else t, o, v) for t, o, v in table]
    swap = {"read": "phase", "phase": "read"}
    table = {"read and phase swapped": lambda: [(t, swap.get(o, o), v) for t, o, v in table],
             "read reversed": lambda: [(t, o, -v if o == "read" else v) for t, o, v in table],
             "phase missing": lambda: [e for e in table if e[1] != "phase"],
             "read 13 us late": lambda: move("read", 13),
             "receive window 96 us late": lambda: move("receive", 96),
             "gain missing": lambda: [e for e in table if e[1] != "gain"]}[fault]()
    return replay(sorted(table, key=lambda e: e[0]), zero, TRUE)


def matrix(which=3):
    """For each fault: limits, rows alike, record against wish, second echo in the object (slice 15 or 10 mm)."""
    train = shots(read_file(FILE))
    group = train[8 * which:8 * which + 4]
    good = None
    out = []
    for fault in FAULTS:
        period = 300e3 if fault == "repetition 300 ms" else 1000e3
        done = [play(fault, s) for s in group]
        angles = np.array([centre_angles(w, s) for (_, w, _), s in zip(done, group)])
        spread = float(np.abs(np.angle(np.exp(1j * (angles - angles[0])))).max())
        w = done[0][2]
        shot = group[0]
        echoes = bloch(lambda t, w=w: (held(w["pulse"], t), held(w["slice"], t)), echo_times(shot)[:4], SLICES[which], step=1.0, n=601)
        good = echoes if good is None else good
        out.append((fault, check(done[0][0], period), spread, seen(report(shot, done[0][1])),
                    [round(float(v), 2) for v in np.abs(echoes) / np.abs(good)]))
    return out


def late_echoes(late, step=1.0):
    """Echoes 1, 2 and 4 over the healthy ones in the five slices, if the gradients come `late` us later than the table
    believes. Steps of 1 us: with 5 us a delay of 13 us would be rounded to 15."""
    out, true, train = [], replace(TRUE, delay_grad=TRUE.delay_grad + late), shots(read_file(FILE))
    for i, z in enumerate(SLICES):
        s = train[8 * i]
        a, b = (abs(bloch(played(s, true=m), echo_times(s)[:4], z, step=step, n=601)) for m in (None, true))
        out.append([float(v) for v in (b / a)[[0, 1, 3]]])
    return out


# ------------------------------------------------------------------ measuring one delay
def measured_delay(dead=8.0, lag=12.0, noise=0.01, seed=42):
    """Simulated record of a gradient ramp behind a path with a pure delay and a first-order lag.
    Delay = area between command and current, divided by the height of the ramp."""
    t = np.arange(-50, 600) + .5
    command = np.clip(t / 310, 0, 1)
    current = np.zeros(t.size)
    late = np.interp(t - dead, t, command)
    for i in range(1, t.size):
        middle = (late[i] + late[i - 1]) / 2
        current[i] = middle + (current[i - 1] - middle) * math.exp(-1 / lag)
    current += noise * np.random.default_rng(seed).standard_normal(t.size)
    return float((command - current).sum()), t, command, current


def main():
    out = []
    train = shots(read_file(FILE))
    for which in (2, 3):
        out.append(f"--- slice {SLICES[which]} mm")
        for fault, limits, spread, diff, echoes in matrix(which):
            out.append(f"{fault}: limits {limits or 'none broken'}; largest change from row to row {math.degrees(spread):.0f} deg; "
                       f"record against wish {diff or 'no difference'}; echoes 1 to 4 over the healthy ones {echoes}")
    out.append("--- opening fault, record against wish, slice 10 mm")
    _, waves, _ = play("angle from the centre", train[16])
    for n, s, late, a in report(train[16], waves)[:5]:
        out.append(f"   {n:8s} size {s:.3f} lateness {late:6.2f} us angle {math.degrees(a):7.1f} deg")
    out.append("--- faults of wiring, record against wish: rows (kind of event) that differ")
    for fault in WIRING:
        r = report(train[16], miswired(fault, train[16]))
        out.append(f"{fault}: {seen(r)} in {sorted({x[0] for x in r if seen([x])})}")
    out.append("--- gradient late by a true delay that is not in the table: echoes 1, 2, 4 over the healthy ones, slices 0, 5, 10, 15, 20 mm")
    for late in (13, 270, -134):
        out.append(f"{late} us: {[[round(v, 3) for v in x] for x in late_echoes(late)]}")
    d, *_ = measured_delay()
    many = [measured_delay(seed=s)[0] for s in range(40)]
    out.append(f"delay of the gradient path from one simulated record (true 20 us): {d:.2f} us; forty records: mean {np.mean(many):.2f}, usual scatter {np.std(many):.2f}")
    write_output(__file__, "b_compare", out)


if __name__ == "__main__":
    main()
