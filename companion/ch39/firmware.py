"""Chapter 39: every number and plot of the chapter.

    python companion/ch39/firmware.py                              # all, under a minute
    python companion/ch39/firmware.py --waits 3 1 4 2              # your own small table, tick by tick
    python companion/ch39/firmware.py --slack 0.3 --tau 47 --starts 1   # ns, ps, starts per second

The Verilog files beside this program are read and played by minisim.py. check_yosys.py repeats the
checks on the gates that an open synthesis tool (Yosys) makes of the same files; it needs that tool.
"""
from __future__ import annotations

import argparse
import math
import os
import random
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import publish, read, write_csv, write_output  # noqa: E402
from minisim import Module  # noqa: E402
from model import END, SAFE, expected, failures_per_start, merged  # noqa: E402

TICK = read("ch38", "bench_tick")
F_BENCH, F_CLIN = read("ch11", "larmor_frequency_bench"), read("ch11", "larmor_frequency_clinical")


def source(name):
    with open(os.path.join(HERE, name), encoding="utf-8") as fh:
        return fh.read()


# ---------------------------------------------------------------- small tables
def play_small(name, waits, ticks, memory=8):
    """player.v or its first attempt: one line per tick (tick, addr, q, age, fire)."""
    p = Module(source("player.v"), name)
    p.mem["mem"][:] = (list(waits) + [15] * memory)[:memory]
    p.tick(start=1)
    out = []
    for t in range(ticks):
        out.append((t + 1, p["addr"], p["q"], p["age"], p["fire"])); p.tick(start=0)     # the start pulse is tick 0
    return out


# ---------------------------------------------------------------- the sequencer
def pack(wait, out):
    return wait << 96 | out


def drive(table, start=4, written=None, stop=None, text=None, limit=400, seq=None, loaded=False, leap=False):
    """Plays the Verilog; returns the changes of `out`, the module. written[k]: tick of row k."""
    s = seq or Module(text or source("sequencer.v"), "sequencer")
    if seq is None:
        s.tick(stop=1)                                     # reset: safe state
    if loaded:
        written = []
    elif written is None:
        s.tick(stop=0, start=0, clear=1)
        for w, o in table:
            s.tick(clear=0, write=1, row=pack(w, o))
        s.tick(write=0); s.tick(); s.tick()
        written = []
    else:
        s.tick(stop=0, start=0, clear=1); s.tick(clear=0); s.tick()
    out, now, t = [], s["out"], 0
    when = {w: k for k, w in enumerate(written)}
    while t < limit:
        if s["out"] != now:
            now = s["out"]; out.append((t, now))
        k = when.get(t)
        w, o = table[k] if k is not None else (0, 0)
        s.tick(start=int(t == start), stop=int(stop == t), write=int(k is not None), row=pack(w, o))
        t += 1
        if t > start + 1 and not s["run"]:
            if s["out"] != now: out.append((t, s["out"]))
            break
        if leap and s["run"] and s["out"] == now:                              # nothing happens while waiting: jump
            free = (s["q"] >> 96) - s["age"] - 2
            if free > 0:
                s.v["age"] += free; s.settle(); t += free
    return out, s


FAULTS = {
    "== instead of >=": ("fire    = run && !missing && (age >= q[127:96])", "fire    = run && !missing && (age == q[127:96])"),
    "memory gets the old address": ("q     <= mem[next[12:0]]", "q     <= mem[addr[12:0]]"),
    "row counted one tick too early": ("(addr >= ready)", "(addr >= have)"),
    "end row plays its own outputs": ("run <= 1'b0;                // three ways to the same state\n            out <= SAFE;",
                                      "run <= 1'b0;\n            out <= (stop || missing) ? SAFE : {q[95:16], 1'b0, q[14:0]};"),
    "empty table not noticed": ("missing = run && (addr >= ready)", "missing = run && (addr >= 14'd9999)"),
    "second start does not return to row 0": ("next = go ? 14'd0 : fire", "next = fire"),
    "address with 13 bits": ("(addr >= ready)", "(addr[12:0] >= ready)"),   # what a 13-bit register does here
}


def broken(name):
    a, b = FAULTS[name]
    text = source("sequencer.v")
    assert text.count(a) == 1, name
    return text.replace(a, b)


A, B, C = 0x10002, 0x20003, 0x30006                        # three different sets of outputs
DESK = [(0, A), (5, B), (4, C), (6, A), (3, END | SAFE)]
ROWS = 8192
TABLE_WORDS = "127:96 wait; 95:80 pulse I; 79:64 pulse Q; 63:48 gx; 47:32 gy; 31:16 gz; 15 end; 2 receiver; 1 diodes; 0 gain"


def tests():
    """name -> function(text) -> True if the circuit does what model.py expects."""
    def one(table, **k):
        def f(text):
            got, s = drive(table, text=text, **{a: b for a, b in k.items()})
            return got == merged(expected(table, 4, k.get("written"), k.get("stop")))
        return f

    def twice(text):
        got, s = drive(DESK, text=text)
        again, _ = drive_again(s)
        return got == merged(expected(DESK, 4)) == again

    def streamed(text):
        rng = random.Random(39)
        for _ in range(60):
            table = [(rng.randint(1, 6), rng.choice((A, B, C))) for _ in range(8)] + [(2, END | SAFE)]
            due, last = [], 5
            for k, (w, _o) in enumerate(table):
                due.append(last); last += max(w, 1) if k else w
                last = last if k else 5 + w
            written, w0 = [], -1
            for d in due:                                  # each row arrives in a random tick near its deadline
                w0 = max(w0 + 1, d - rng.choice((1, 1, 1, 2, 3))); written.append(w0)
            got, _ = drive(table, text=text, written=written)
            if got != merged(expected(table, 4, written)):
                return False
        return True

    def full(text):
        """8192 rows, then one row too many, no end row: safe after the last row, with the fault flag."""
        s = Module(text or source("sequencer.v"), "sequencer"); s.tick(stop=1); s.tick(stop=0)
        s.v["have"] = ROWS - 1; s.settle()
        s.tick(write=1, row=pack(1, A)); s.tick(write=1, row=pack(1, C)); s.tick(write=0); s.tick()
        s.mem["mem"][:ROWS - 1] = [pack(int(k > 0), A if k % 2 else B) for k in range(ROWS - 1)]   # loading, shortened
        table = [(int(k > 0), A if k % 2 else B) for k in range(ROWS)]
        got, s = drive(table, text=text, seq=s, loaded=True, limit=ROWS + 200)
        return got == merged(expected(table, 4)) and s["empty"] == 1 and not s["run"]

    return {
        "ordinary table": one(DESK),
        "waits of 1": one([(0, A), (1, B), (1, C), (4, A), (3, END | SAFE)]),
        "a wait of 0 inside": one([(0, A), (5, B), (0, C), (4, A), (3, END | SAFE)]),
        "nothing in the table": one([]),
        "no end row": one(DESK[:3]),
        "end row with outputs on": one(DESK[:4] + [(3, END | B)]),
        "stop in the middle": one(DESK, stop=11),
        "two runs, one after the other": twice,
        "rows written at the last moment": streamed,
        "full memory, no end row": full,
    }


def drive_again(s, start=4):
    """A second start with the table that is already there."""
    out, now, t = [], s["out"], 0
    while t < 400:
        if s["out"] != now:
            now = s["out"]; out.append((t, now))
        s.tick(start=int(t == start), stop=0, write=0, clear=0); t += 1
        if t > start + 1 and not s["run"]:
            if s["out"] != now: out.append((t, s["out"]))
            break
    return out, s


# ---------------------------------------------------------------- one row of the image, from chapter 38
def image_row(seconds_per_value=1e-6):
    """(tick, outputs) -> table with waits. Shape of the pulse: one value each microsecond."""
    sys.path.insert(0, os.path.join(os.path.dirname(HERE), "ch38"))
    import console
    ev = {n: s for n, _t, s in console.row_events()}
    zero = ev["slice gradient starts to rise"]
    tk = {n: round((s - zero) / TICK) for n, s in ev.items()}
    gz, gx = 32767 << 16, round(32767 * console.G_READ / console.G_SLICE) << 48
    pulse, end = tk["pulse starts"], tk["pulse ends, gain off"]
    _t, shape = console.envelope(console.PULSE)
    top = max(abs(shape))
    rows = [(0, gz | 2), (tk["gain on"], gz | 3)]
    for i, b in enumerate(shape):
        at = pulse + round(i * seconds_per_value / TICK)
        if at < end:
            rows.append((at, (round(32767 * b / top) & 0xFFFF) << 80 | gz | 3))
    fall = tk["pulse ends, gain off"] + round((read("ch38", "bench_rf_path_delay") - read("ch38", "bench_gradient_path_delay")) / TICK)
    rows = [(t, o if t < fall else o & ~(0xFFFF << 16)) for t, o in rows]
    held = [o for t, o in rows if t < fall][-1]
    rows.append((fall, held & ~(0xFFFF << 16)))
    rows += [(end, 2), (end + round(read("ch35", "ring_down_bench") / TICK) + 1, 0),
             (tk["receiver on"], 4), (tk["readout gradient starts to rise"], gx | 4)]
    last = tk["first sample leaves the filters"] + round(console.READ / TICK)
    rows.append((last, END))
    rows = sorted(dict(rows).items())
    waits = [(t - (rows[i - 1][0] if i else 0), o) for i, (t, o) in enumerate(rows)]
    return rows, waits, tk


def pulse_part(changes):
    """ticks at which the gain line is on, and the largest pulse value"""
    on = [t for t, o in changes if o & 1]
    off = [t for t, o in changes if not o & 1 and on and t > on[0]]
    return on[0], off[0]


hand: dict = {}


def keep(name, value, unit, note, tag="computed"):
    hand[name] = dict(value=value, unit=unit, note=note, tag=tag, source="companion/ch39/firmware.py", retrieved="2026-12-24")


# longest path: ns, slowest speed grade -1 of the data sheet DS187 v1.21; the wire is assumed
BRAM_OUT, BRAM_OUT_REG, LUT, FF_OUT, FF_SETUP, BRAM_SETUP = 2.46, 0.89, 0.13, 0.53, 0.11, 0.57
WINDOW = 2e-12                                             # s, measured on another chip (Polzer 2013, rising edge)
TAUS = (30e-12, 47e-12, 90e-12)


def start_phase(f, tick, rng, how):
    """Phase of the signal against the receiver when the outside edge falls anywhere (irregular heart)."""
    edge = rng.uniform(.8, 1.2)
    seen = math.ceil(edge / tick)                          # everything after this counts whole ticks
    tx = seen
    rx = seen + (rng.randint(0, 1) if how.startswith("two") else 0)
    if how.startswith("transmitter"): rx = 0
    pulse, sample = seen + 1000, seen + 500_000
    turns = f * tick * ((pulse - tx) + (sample - pulse) - (sample - rx))      # transmitter, spins, receiver
    return 2 * math.pi * (turns % 1)


def path(first, luts, last, wire):
    return first + luts * LUT + (luts + 1) * wire + last


def short_start():
    """ns: from the register of the start pulse to the address of the memory, wires of 0.5 ns"""
    return path(FF_OUT, 2, BRAM_SETUP, .5)


def main():
    # a, b: by hand
    out = []
    for name in ("counter3", "counter3_safe"):
        for first in (0, 6):
            c = Module(source("counter3.v"), name); c.v["n"] = first; c.settle()
            line = []
            for t in range(10):
                line.append(f"{c['n']}{'*' if c['lamp'] else ''}"); c.tick()
            out.append(f"{name:14s} from {first}: n = " + " ".join(line) + "   (* lamp on)")
    out.append(f"after a missed value: 3 bits come back after 8 ticks, 32 bits after {2**32 * TICK:.1f} s")
    write_output(__file__, "b_counter", out)

    # c: memory
    out = []
    for waits in ((2, 3, 4, 2), (2, 1, 4, 2)):
        for name in ("player_stale", "player"):
            r = play_small(name, waits, 14)
            out.append(f"waits {waits} {name:13s} events in ticks " + " ".join(str(t) for t, *_x, f in r if f))
    out.append("tick addr row age fire, waits 2 1 4 2")
    a, b = play_small("player_stale", (2, 1, 4, 2), 11), play_small("player", (2, 1, 4, 2), 11)
    for x, y in zip(a, b):
        out.append("  first attempt " + " ".join(map(str, x)) + "   | next address " + " ".join(map(str, y)))
    old = Module(source("old/sequence_engine.v"), "sequence_engine")
    rows = [(100, 1), (200, 2), (300, 3), (400, 15)]
    word = lambda k: rows[k][0] << 32 | rows[k][1] << 28 if k < 4 else 0        # noqa: E731
    old.tick(rst_n=0, start=0); q, seen = word(0), []
    old.set(rst_n=1); old.tick(start=1, evt_data=q)
    for t in range(5000):
        if old["ev_strobe"]: seen.append(old["time_cnt"])
        a = old["evt_addr"]; old.tick(start=0, evt_data=q); q = word(a)
    out.append(f"old engine, events for 100, 200, 300: {len(seen)} fired; after 5000 ticks it still waits for {old['next_time']} at time {old['time_cnt']}")
    write_output(__file__, "c_memory", out)

    # d: one row of the image
    rows, waits, tk = image_row()
    got, s = drive(waits, limit=2_000_000, leap=True)
    want = merged([(t + 6, o if not o & END else SAFE, "") for t, o in rows])
    on, off = pulse_part(got)
    out = [f"{len(rows)} rows of 16 bytes = {16 * len(rows) / 1000:.1f} kB; end row at address {len(rows) - 1} = {len(rows) - 1:b}",
           f"outputs {len(got)} changes; every one at the wanted tick + 2 after the start: {got == want}",
           f"gain on {on - 6}, off {off - 6}; pulse {tk['pulse starts']} to {tk['pulse ends, gain off']}; end at {rows[-1][0]} = {rows[-1][0] * TICK * 1e3:.3f} ms; faults {s['empty']}{s['late']}",
           f"64 rows unrolled {64 * 16 * len(rows) / 1e6:.2f} MB; memory of the circuit 8192 rows = {8192 * 16 / 1024:.0f} KiB = {8192 * 128 / 32768:.0f} blocks of 32 Kibit"]
    lost = len(rows) - 1
    out.append(f"a counter that stands still for one tick in each event: end {lost} ticks = {lost * TICK * 1e6:.1f} us late, pulse {1879 * TICK * 1e6:.1f} us longer")
    write_output(__file__, "d_row", out)
    keep("sequencer_start_delay", 2, "tick", "from the tick with start to the first change of the outputs, constant")
    keep("sequencer_rows", 8192, "", "rows of 16 bytes in the memory of the teaching circuit", "assumed")
    keep("bench_row_entries", len(rows), "", "entries for one row of the image: pulse shape each microsecond, switches, gradients as targets")

    # e: tests against faults
    ts = tests()
    out = ["test                              right circuit | " + " | ".join(FAULTS)]
    grid = {}
    for name, f in ts.items():
        grid[name] = [f(None)] + [f(broken(k)) for k in FAULTS]
        out.append(f"{name:33s} " + " ".join("ok" if x else "FOUND" for x in grid[name]))
    write_output(__file__, "e_tests", out)
    r = Module(source("ramp.v"))
    r.set(target=32767); n, trace = 0, []
    while r["value"] != 32767:
        r.tick(); n += 1
        if n % 2500 == 0: trace.append((n * TICK * 1e6, r["value"] / 3276.7))
    r.set(target=0); m = 0
    while r["value"] != 0: r.tick(); m += 1
    ramp = [f"gradient 0 to 10 mT/m: {n} ticks = {n * TICK * 1e6:.1f} us; back {m} ticks; largest step {51538 / 65536:.4f} units"]
    write_output(__file__, "e_ramp", ramp)
    keep("gradient_limiter_time", n * TICK, "s", "0 to 10 mT/m at 30 T/m/s, in the circuit")

    # f: what one tick costs
    out = []
    for name, f, tick in (("carrier bench", F_BENCH, 8e-9), ("carrier 3 T, 10 ns", F_CLIN, 10e-9), ("slice 20 mm bench", read("ch38", "loopback_test_offset"), 8e-9), ("readout edge bench", 1e4, 8e-9), ("readout edge 3 T, 10 ns", 1e5, 10e-9)):
        turns = f * tick
        out.append(f"{name:24s} one tick = {360 * turns:9.4f} degree")
    rng = random.Random(39)
    for name, f, tick in (("bench", F_BENCH, 8e-9), ("3 T, 10 ns", F_CLIN, 10e-9)):
        for how in ("one common start", "two starts, noticed apart", "transmitter restarted, receiver runs on"):
            ph = [start_phase(f, tick, rng, how) for _ in range(4000)]
            z = [complex(math.cos(x), math.sin(x)) for x in ph]
            m = sum(z) / len(z)
            jumps = sorted({round(math.degrees(x - ph[0]) + 360) % 360 for x in ph})
            rms = math.sqrt(sum(math.atan2((a * m.conjugate()).imag, (a * m.conjugate()).real) ** 2 for a in z) / len(z))
            out.append(f"{name:10s} {how:40s}: {'phases differ by ' + ', '.join(map(str, jumps)) + ' degree' if len(jumps) < 5 else 'all angles'}; rms {math.degrees(rms):.1f} degree = {rms:.3f} rad")
    write_output(__file__, "f_tick", out)

    # g: longest path
    out = []
    for w in (.3, .5, .6, .8):
        a, b = path(BRAM_OUT, 6, BRAM_SETUP, w), path(FF_OUT, 0, FF_SETUP, w)
        c, d = path(BRAM_OUT, 4, FF_SETUP, w), path(FF_OUT, 2, BRAM_SETUP, w)
        out.append(f"wire {w} ns: row to address {a:.2f} ns, slack {8 - a:+.2f}; cut in two: {c:.2f} and {d:.2f}, slack {8 - max(c, d):+.2f}; register to register {b:.2f}, slack {8 - b:.2f}")
    short = short_start()
    long = (8 - .1 - FF_OUT - 2 * LUT - BRAM_SETUP) / 3
    out.append(f"start register to address, two logic tables: wire 0.5 ns gives {short:.2f} ns, margin {8 - short:.2f}; margin 0.10 ns needs three wires of {long:.2f} ns")
    write_output(__file__, "g_path", out)

    # h: outside start
    out = gate_story()
    write_output(__file__, "h_gate", out)

    # i: hesitation
    out = []
    for settle in (0.1e-9, .5e-9, 1e-9, 6e-9):
        for tau in TAUS:
            p = failures_per_start(WINDOW, TICK, settle, tau)
            out.append(f"settling {settle * 1e9:.1f} ns, tau {tau * 1e12:.0f} ps: {p:.2e} per start; one start per second: once in {1 / p:.3g} s = {1 / p / 3600:.3g} h = {1 / p / 3.156e7:.3g} years")
    hours = lambda settle, window=WINDOW, tau=47e-12: 1 / failures_per_start(window, TICK, settle, tau) / 3600       # noqa: E731
    out.append("one start per second, hours between two errors:")
    out.append("  margin 0.05, 0.1, 0.2, 0.3 ns: " + ", ".join(f"{hours(x * 1e-9):.3g}" for x in (.05, .1, .2, .3)))
    out.append("  margin 0.1 ns, window 1, 2, 3 ps: " + ", ".join(f"{hours(1e-10, w * 1e-12):.3g}" for w in (1, 2, 3)) + "; tau 30, 47, 90 ps: " + ", ".join(f"{hours(1e-10, tau=t):.3g}" for t in TAUS))
    out.append(f"  margin {8 - short_start():.2f} ns (wires of 0.5 ns): 10^{math.log10(hours((8 - short_start()) * 1e-9) / 8766):.0f} years")
    out.append(f"  a raw wire to two places: 9.3 h would need ways equal to {8e-9 / 3600 / hours(1e-10) * 1e12:.2f} ps")
    first = Module(source("first_start.v"))
    seen_first = []
    for t in range(40):
        if first["start"]: seen_first.append(t)
        first.tick(pin=int(10 <= t < 20 or t >= 30))
    out.append(f"first start circuit in the simulation, edges at 10 and 30: starts {seen_first}; no fault visible")
    out.append(f"probability to fall into the window {WINDOW / TICK:.2e}; no register, 0.5 ns between two ways: {.5e-9 / TICK:.4f} per start")
    full = s["addr"]                                        # where the run before came to rest
    ones = [b for b in range(13) if full >> b & 1]
    left = 0b1110000000 & full
    out.append(f"stop address {full} = {full:b}: {len(ones)} ones, {2 ** len(ones) - 1} wrong first rows; example {left}")
    s2 = Module(source("sequencer.v"), "sequencer")
    s2.tick(stop=1); s2.tick(stop=0, clear=1)
    for w, o in waits: s2.tick(clear=0, write=1, row=pack(w, o))
    s2.tick(write=0); s2.tick()
    s2.v.update(run=1, addr=left, age=0, q=s2.mem["mem"][left]); s2.settle()
    seen, now, t = [], s2["out"], 0
    while s2["run"] and t < 3_000_000:
        s2.tick(); t += 1
        if s2["out"] != now: now = s2["out"]; seen.append((t, now))
        free = (s2["q"] >> 96) - s2["age"] - 2
        if s2["run"] and free > 0: s2.v["age"] += free; s2.settle(); t += free
    a, b = pulse_part(seen)
    out.append(f"wrong start: gain on after {a * TICK * 1e6:.1f} us (right: {tk['gain on'] * TICK * 1e6:.1f}), pulse part of {(b - a) * TICK * 1e6:.0f} us (right {(tk['pulse ends, gain off'] - tk['pulse starts']) * TICK * 1e6:.0f})")
    inside = sum(1 for m in range(1, 2 ** len(ones)) if 2 <= sum(1 << ones[i] for i in range(len(ones)) if m >> i & 1) < 1881)
    out.append(f"of the wrong first rows {inside} lie inside the pulse")
    write_output(__file__, "i_hesitate", out)
    for name, ch in (("right", got), ("wrong", [(t + 4, o) for t, o in seen])):
        pts = [((t - 6) * TICK * 1e6, ((o >> 80 & 0xFFFF) ^ 0x8000) - 0x8000) for t, o in ch if (t - 6) * TICK < 3e-3]
        write_csv(f"ch39-pulse-{name}.csv", ("t", "i"), [(0, 0), (max(0, next(x for x, y in pts if y) - .01), 0)] + [(x, y / 32767) for k, (x, y) in enumerate(pts) if y and (k % 8 == 0 or k > len(pts) - 9)] + [(2400, 0)])
    write_csv("ch39-settle.csv", ("t", "a", "b", "c"), [(x / 100, *(min(1e30, 1 / failures_per_start(WINDOW, TICK, x * 1e-11, tau)) for tau in TAUS)) for x in range(0, 201, 5)])
    keep("synchronizer_registers", 2, "", "for every single-bit signal from outside the clock; several bits need another method", "assumed")
    keep("start_edge_uncertainty", TICK, "s", "an outside edge is noticed at the next clock edge or one tick later, never earlier")
    keep("trigger_edge_uncertainty", 1, "tick", "the same in ticks; two circuits that notice the edge separately may differ by it")
    keep("external_inputs_rule", "one synchronizer (2 registers) per wire, one fan-out point after it", "", "input longer than one tick; numbers of several bits: Gray code or a ready bit", "assumed")
    keep("table_words", TABLE_WORDS, "", "bits of one row; tbl-ch39-row", "assumed")
    keep("table_waits", "first wait 0 or more, all others 1 or more", "tick", "events of one tick are one row; a 0 later in the table runs one tick late and sets `late`", "assumed")
    keep("rows_max", ROWS, "", "the last one must be an end row; the circuit does not stream beyond it; also full and without an end row it stops safely", "assumed")
    keep("fault_flags", "late, empty", "", "either one marks the data as invalid; both stay until the next start", "assumed")
    keep("second_start_rule", "no start before run is 0", "", "a start while run is 1 is ignored; clear and new rows only while run is 0", "assumed")
    keep("gradient_extra_delay", 1, "tick", "ramp.v moves one tick after its target, 3 ticks after the start")
    keep("power_up_state", "out SAFE (diodes on, gain off, receiver off), run 0", "", "initial values in the text of the circuit; before the firmware is loaded none of it exists", "assumed")
    keep("sequencer_checks", "simulation, gate netlist (Yosys 0.72), three proven properties", "", "NOT checked: timing, placement, a board, metastability; see check_yosys.py")
    keep("sequencer_tests", "; ".join(tests()), "", "the tests of tbl-ch39-tests, for the first circuit on a board")
    keep("loopback", "outputs back to inputs: tick of the k-th change = start + 2 + sum of the waits", "", "eq-ch39-instant; the test for a real board")

    # j: oscillator
    n = Module(source("nco.v"))
    table = [round(127 * math.cos(2 * math.pi * k / 16)) & 255 for k in range(16)]
    n.mem["table_cos"][:] = table
    word = read_word()
    good = True
    for k in range(4000):
        good &= n["phase"] == k * word % 2**32
        n.tick(word=word, offset=0)
        good &= n["cosine"] == table[(k * word % 2**32) >> 28]
    write_output(__file__, "j_nco", [f"word {word}: {word * 125e6 / 2**32:.3f} Hz; 4000 ticks equal to exact integers: {good}",
                                     f"first output after 1 tick; phase counter equal to 4000 x word mod 2^32: {n['phase'] == 4000 * word % 2**32}"])
    publish("ch39", hand)


def read_word():
    return round(F_BENCH / 125e6 * 2**32)


def gate_story(delay=30, ignore=100, limit=300):
    """Edges of an outside signal: bounce, regular beats, one missing."""
    g = Module(source("gate.v"))
    edges = [50, 53, 200, 350, 700, 850]                   # rises; the second is bounce, the beat near 520 is missing
    high = {t for e in edges for t in range(e, e + (2 if e == 50 else 20))}
    g.set(delay=delay, ignore=ignore, limit=limit)
    starts, lost = [], []
    g.v["since"] = ignore
    for t in range(1000):
        if g["start"]: starts.append(t)
        if g["lost"]: lost.append(t)
        g.tick(pin=int(t in high), arm=1)
    return [f"edges {edges}; starts {starts}; edge to start {[s - e for s, e in zip(starts, [50, 200, 350, 700, 850])]} ticks for delay {delay}",
            f"lost flag from tick {[t for t in lost if t - 1 not in lost]} to {[t for t in lost if t + 1 not in lost]}"]


def own(args):
    if args.waits:
        r = play_small("player", args.waits, sum(args.waits) + 4)
        print("tick addr row age event")
        for x in r: print("%4d %4d %3d %3d %5d" % x)
    if args.slack is not None:
        p = failures_per_start(WINDOW, TICK, args.slack * 1e-9, args.tau * 1e-12)
        print(f"{p:.3g} per start; once in {1 / p / args.starts / 3600:.3g} hours")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--waits", type=int, nargs="+"); ap.add_argument("--slack", type=float)
    ap.add_argument("--tau", type=float, default=47); ap.add_argument("--starts", type=float, default=1)
    a = ap.parse_args()
    own(a) if a.waits or a.slack is not None else main()
