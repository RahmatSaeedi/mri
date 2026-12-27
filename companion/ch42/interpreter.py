"""Chapter 42: the interpreter. Reads a Pulseq 1.5 file and writes the event table of the bench console.

    read_file()   text -> blocks with their events (needs no pypulseq)
    translate()   blocks -> rows (tick, output, whole number); the numbers of the machine enter HERE
    replay()      rows -> fields in the object, without using any function of translate()
    wish()        blocks -> what the file asks for at one instant, straight from the specification

Times: microseconds from the first block. File units: Hz, Hz/m, radian. Outputs: whole numbers.
Nothing here has run on a console.
"""
from __future__ import annotations

import math
import os
import sys
from dataclasses import dataclass, field

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import read  # noqa: E402

GBAR = 42.57748                                     # Hz per microtesla = kHz per millitesla
FULL = 32767
AXIS = {"gx": "read", "gy": "phase", "gz": "slice"}


@dataclass(frozen=True)
class Machine:
    """What belongs to this machine and stands in no sequence file."""
    tick: float = read("ch38", "bench_tick") * 1e6                      # us
    grad_step: float = 10.0                                             # us
    pulse_step: float = 5.0                                             # us, one new pulse number
    amps: float = 15.0                                                  # A at the largest number (chapter 41)
    per_amp: dict = field(default_factory=lambda: {"slice": 0.71, "phase": 1.16, "read": 1.22})     # mT/m per A
    nt_per_step: float = 1.0                                            # nT of B1 for one step (chapter 41, object 1)
    delay_grad: float = read("ch38", "bench_gradient_path_delay") * 1e6
    delay_rf: float = round(read("ch38", "bench_rf_path_delay") * 1e6, 1)
    lead: float = 20.0                                                  # gain on before the pulse
    g_max: float = 10.0                                                 # mT/m
    slew: float = 30.0                                                  # T/m/s
    rms_max: float = read("ch31", "bench_amplifier_rms_limit")          # A, bore axis
    b1_max: float = 20.0                                                # uT
    memory: int = read("ch39", "rows_max")


# [start: receiver]
def receiver_setting(dwell, tick=0.008):
    """Dwell of the file (us) -> first and second reduction of the filters
    and their delay (us). The console gives two numbers in one dwell."""
    ticks = dwell / 2 / tick
    second = 5
    first = round(ticks / second)
    if abs(first * second - ticks) > 1e-6:
        raise ValueError(f"dwell of {dwell} us does not fit the clock")
    delay = (4 * (first - 1) / 2 + 30 * first) * tick   # 4 stages, 61 taps
    return first, second, delay
# [end: receiver]


# ------------------------------------------------------------------ the file
def unpack(numbers, count):
    """A stored shape: differences; two equal ones are followed by the number of further repeats."""
    numbers = [float(v) for v in numbers]
    if len(numbers) == count:                       # stored as it is
        return np.array(numbers)
    out, i = [], 0
    while i < len(numbers):
        out.append(numbers[i])
        if i + 2 < len(numbers) and numbers[i] == numbers[i + 1]:
            out += [numbers[i]] * (int(numbers[i + 2]) + 1)
            i += 3
        else:
            i += 1
    if len(out) != count:
        raise ValueError(f"shape has {len(out)} samples, not {count}")
    return np.cumsum(out)


def check_block(b):
    """The specification demands an error if an event is longer than its block."""
    ends = [0.0]
    if b["rf"]:
        ends.append(b["rf"]["delay"] + len(b["rf"]["shape"]) * b["rf"]["raster"])
    ends += [g["delay"] + g["rise"] + g["flat"] + g["fall"] for g in (b["gx"], b["gy"], b["gz"]) if g]
    if b["adc"]:
        ends.append(b["adc"]["delay"] + b["adc"]["n"] * b["adc"]["dwell"])
    if max(ends) > b["duration"] + 1e-6:
        raise ValueError(f"block at {b['start']:.0f} us: an event ends at {max(ends):.0f} us, the block at {b['duration']:.0f} us")


def read_file(path):
    """Blocks of the file, each with start, duration, rf, gx, gy, gz, adc. What this reader does not know, it refuses."""
    part, table = None, {}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.split("#")[0].strip()
            if line.startswith("["):
                part = line.strip("[]")
                table[part] = []
            elif line:
                table[part].append(line.split())
    # [start: refuse]
    if "VERSION" not in table:
        raise ValueError("no [VERSION]: the columns are unknown")
    v = {k: int(n) for k, n in table["VERSION"]}
    if (v["major"], v["minor"]) != (1, 5):
        raise ValueError(f"file format {v}, this interpreter knows 1.5")
    for name in ("GRADIENTS", "EXTENSIONS"):
        if table.get(name):
            raise ValueError(f"[{name}] is not supported here")
    # [end: refuse]
    if v.get("revision", 0) > 2:
        raise ValueError(f"file format {v}, the newest that was read is 1.5.2")
    known = {"VERSION", "DEFINITIONS", "BLOCKS", "RF", "TRAP", "ADC", "SHAPES", "SIGNATURE", "GRADIENTS", "EXTENSIONS"}
    if set(table) - known:
        raise ValueError(f"unknown section {sorted(set(table) - known)}")
    define = {r[0]: r[1:] for r in table["DEFINITIONS"]}
    if define.get("RequiredExtensions"):
        raise ValueError(f"the file requires extensions {define['RequiredExtensions']}")
    raster = float(define["BlockDurationRaster"][0]) * 1e6
    rf_raster = float(define["RadiofrequencyRasterTime"][0]) * 1e6
    shapes, key = {}, None
    for r in table.get("SHAPES", []):
        if r[0] == "shape_id":
            key = int(r[1])
        elif r[0] == "num_samples":
            shapes[key] = [int(r[1])]
        else:
            shapes[key].append(r[0])
    shapes = {k: unpack(s[1:], s[0]) for k, s in shapes.items()}
    rf, trap, adc = {}, {}, {}
    for r in table.get("RF", []):
        if int(r[4]) != 0:
            raise ValueError("only shapes on the pulse raster are supported here")
        if float(r[7]) or float(r[8]):
            raise ValueError("ppm offsets are not supported here")
        turn = shapes[int(r[3])] if int(r[3]) else 0.0
        rf[r[0]] = {"shape": float(r[1]) * shapes[int(r[2])] * np.exp(2j * math.pi * turn), "center": float(r[5]),
                    "delay": float(r[6]), "freq": float(r[9]), "phase": float(r[10]), "use": r[11], "raster": rf_raster}
    for r in table.get("TRAP", []):
        trap[r[0]] = dict(zip(("amp", "rise", "flat", "fall", "delay"), map(float, r[1:6])))
    for r in table.get("ADC", []):
        if any(float(x) for x in r[4:8]):
            raise ValueError("offsets of the receiver are not supported here")
        adc[r[0]] = {"n": int(r[1]), "dwell": float(r[2]) * 1e-3, "delay": float(r[3])}
    blocks, now = [], 0.0
    for b in table["BLOCKS"]:
        d = int(b[1]) * raster
        blocks.append({"start": now, "duration": d, "rf": rf.get(b[2]), "gx": trap.get(b[3]), "gy": trap.get(b[4]),
                       "gz": trap.get(b[5]), "adc": adc.get(b[6])})
        check_block(blocks[-1])
        now += d
    return blocks


# ------------------------------------------------------------------ file -> table
# [start: angle]
def angle(p, t, origin):
    """Angle (radian) of the pulse, t microseconds after the start
    of its shape."""
    zero = {"start": 0.0, "center": p["center"]}[origin]
    return p["phase"] + 2 * math.pi * p["freq"] * (t - zero) * 1e-6
# [end: angle]


# [start: numbers]
def gradient_number(hz_per_m, axis, m):
    """Hz/m -> mT/m -> ampere -> number of the converter."""
    ampere = hz_per_m / 1e3 / GBAR / m.per_amp[axis]
    return round(ampere / m.amps * FULL)


def pulse_numbers(b1_hz, angle, m):
    """Hz -> nanotesla -> two numbers, I and Q, for I cos + Q sin."""
    steps = b1_hz / GBAR * 1e3 / m.nt_per_step
    return round(steps * math.cos(angle)), round(-steps * math.sin(angle))
# [end: numbers]


def staircase(g, step):
    """(time after the start of the trapezoid, share of the height) for each new number: ramps by the MIDDLE of each step."""
    up, down = round(g["rise"] / step), round(g["fall"] / step)
    out = [(i * step, (i + .5) / up) for i in range(up)] + [(g["rise"], 1.0)]
    out += [(g["rise"] + g["flat"] + i * step, 1 - (i + .5) / down) for i in range(down)]
    return out + [(g["rise"] + g["flat"] + g["fall"], 0.0)]


def translate(blocks, m=Machine(), origin="start"):
    """Rows (tick, output, number) in the order of time; tick 0 is the first command."""
    ev = []
    for b in blocks:
        t0 = b["start"]
        if b["rf"]:
            p, n = b["rf"], round(m.pulse_step / b["rf"]["raster"])
            s = p["shape"].reshape(-1, n).mean(axis=1)             # one number for n samples of the file
            on = t0 + p["delay"] - m.delay_rf
            ev.append((on - m.lead, "gain", 1))
            for i, v in enumerate(s):
                a = angle(p, (i + .5) * m.pulse_step, origin) + np.angle(v)
                ev.append((on + i * m.pulse_step, "pulse", pulse_numbers(abs(v), a, m)))
            off = on + len(s) * m.pulse_step
            ev += [(off, "pulse", (0, 0)), (off, "gain", 0)]
        for name, axis in AXIS.items():
            if b[name]:
                g = b[name]
                ev += [(t0 + g["delay"] - m.delay_grad + t, axis, gradient_number(g["amp"] * u, axis, m)) for t, u in staircase(g, m.grad_step)]
        if b["adc"]:
            a = b["adc"]
            fill = receiver_setting(a["dwell"], m.tick)[2]
            on = t0 + a["delay"] + m.delay_rf - fill               # the coil delays the signal, the filter needs a lead
            ev += [(on, "receive", 1), (on + a["n"] * a["dwell"] + 2 * fill, "receive", 0)]
    zero = min(e[0] for e in ev)
    return sorted(((round((t - zero) / m.tick), o, v) for t, o, v in ev), key=lambda e: e[0]), zero


def rows(table):
    """Rows of the memory: everything of one tick is one row; one more for the end."""
    return len({t for t, _, _ in table}) + 1


def heat_current(table, axis, period, m=Machine()):
    """Effective (rms) current of one axis in ampere, if the table is repeated every `period` microseconds."""
    e = [(t * m.tick, v / FULL * m.amps) for t, o, v in table if o == axis]
    return math.sqrt(sum(v * v * (b - a) for (a, v), (b, _) in zip(e, e[1:])) / period)


def check(table, period, m=Machine()):
    """Limits of THIS machine, on the finished table, repeated every `period` us. An empty list says only that none of
    these is broken."""
    bad, held = set(), {}
    if heat_current(table, "slice", period, m) > m.rms_max:
        bad.add("slice: heat of the amplifier")
    for tick, o, v in table:
        if o == "pulse":
            if math.hypot(*v) * m.nt_per_step * 1e-3 > m.b1_max:
                bad.add("pulse: B1")
            if max(map(abs, v)) > FULL:
                bad.add("pulse: number")
        elif o in m.per_amp:
            g, g0 = v / FULL * m.amps * m.per_amp[o], held.get(o, 0.0)
            if abs(v) > FULL:
                bad.add(o + ": number")
            if abs(g) > 1.0005 * m.g_max:
                bad.add(o + ": gradient")
            if g * g0 != 0 and 1e3 * abs(g - g0) / m.grad_step > 1.005 * m.slew:
                bad.add(o + ": slew")
            held[o] = g
    if any(held.values()):
        bad.add("gradient left on")
    if rows(table) > m.memory:
        bad.add("memory")
    return sorted(bad)


# ------------------------------------------------------------------ table -> object
def replay(table, zero, m=Machine()):
    """Fields in the object: for each output (instants, values held from then on). Pulse: complex B1 (uT) = I - iQ,
    that is |B1| exp(+i angle) in the counting of the file."""
    out = {o: ([], []) for o in ("pulse", "slice", "phase", "read", "gain", "receive")}
    for tick, o, v in table:
        out[o][0].append(tick * m.tick + zero)
        out[o][1].append(complex(v[0], -v[1]) if o == "pulse" else v)
    done = {}
    for o, (t, v) in out.items():
        t, v = np.array(t), np.array(v)
        if o == "pulse":
            t, v = t + m.delay_rf, v * m.nt_per_step * 1e-3
        elif o in m.per_amp:
            t, v = t + m.delay_grad, v / FULL * m.amps * m.per_amp[o]
        done[o] = (t, v)
    return done


def held(wave, t):
    """Value of a held staircase at the instants t."""
    a, v = wave
    if len(v) == 0:                                 # this output never got a command
        return np.zeros(np.shape(t))
    i = np.searchsorted(a, np.asarray(t) + 1e-6, side="right") - 1
    return np.where(i >= 0, v[np.maximum(i, 0)], 0)


# ------------------------------------------------------------------ the wish of the file, by a second route
def wish(blocks, t):
    """B1 (complex, uT) and slice gradient (mT/m) that the file asks for at the instants t; from the specification."""
    t = np.asarray(t, float) + 1e-6                 # a hair later: an instant on an edge belongs to what begins there
    b1 = np.zeros(t.shape, complex)
    for b in blocks:
        inside = (t >= b["start"]) & (t < b["start"] + b["duration"])
        if not inside.any():
            continue
        if b["rf"]:
            p = b["rf"]
            u = t - b["start"] - p["delay"]
            on = inside & (u >= 0) & (u < len(p["shape"]) * p["raster"])
            b1[on] = p["shape"][(u[on] / p["raster"]).astype(int)] / GBAR * np.exp(1j * (p["phase"] + 2e-6 * math.pi * p["freq"] * u[on]))
    return b1, wished_gradient(blocks, t, "gz")


def wished_gradient(blocks, t, name):
    """Gradient (mT/m) that the file asks for on one axis: gx, gy or gz."""
    t = np.asarray(t, float)
    out = np.zeros(t.shape)
    for b in blocks:
        g = b[name]
        inside = (t >= b["start"]) & (t < b["start"] + b["duration"])
        if g and inside.any():
            u = t[inside] - b["start"] - g["delay"]
            out[inside] = np.interp(u, np.cumsum([0, g["rise"], g["flat"], g["fall"]]), [0, 1, 1, 0]) * g["amp"] / 1e3 / GBAR
    return out


def wished_window(b, m=Machine()):
    """(open, close) of the receive window at the console in us, for the samples that block b asks for. The delay of the
    filters is the centre of mass of their impulse response, not the formula of receiver_setting()."""
    a = b["adc"]
    ratio = round(a["dwell"] / 2 / 5 / m.tick)                      # two numbers in one dwell, second filter 5 to 1
    h = np.ones(1)
    for _ in range(4):
        h = np.convolve(h, np.ones(ratio))
    fill = (float((h * np.arange(h.size)).sum() / h.sum()) + 30 * ratio) * m.tick       # 61 taps, symmetric
    begin = b["start"] + a["delay"] + m.delay_rf
    return begin - fill, begin + a["n"] * a["dwell"] + fill
