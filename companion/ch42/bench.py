"""Chapter 42: the numbers that the text works out by hand: one gradient, the clock, the units, the receiver, the limits."""
from __future__ import annotations

import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import read, write_csv, write_output  # noqa: E402
from compare import measured_delay  # noqa: E402
from interpreter import FULL, GBAR, Machine, check, gradient_number, heat_current, held, read_file, receiver_setting, replay, rows, translate  # noqa: E402
from train import FILE, bloch, echo_times, played, shots  # noqa: E402

M = Machine()


# [start: ticks]
def by_instants(times, step):
    """Instants (us) -> ticks: every instant rounded by itself."""
    return [round(t / step) for t in times]


def by_waits(times, step):
    """The same, but every wait is rounded and the waits are added."""
    out, last = [round(times[0] / step)], times[0]
    for t in times[1:]:
        out.append(out[-1] + round((t - last) / step))
        last = t
    return out
# [end: ticks]


def lag(command, t, dead=8.0, tau=12.0):
    """Current behind a pure delay and a first-order lag; command: function of time (us), t: fine regular grid."""
    dt = t[1] - t[0]
    u = command(t - dead)
    out = np.zeros(t.size)
    for i in range(1, t.size):
        m = (u[i] + u[i - 1]) / 2
        out[i] = m + (out[i - 1] - m) * math.exp(-dt / tau)
    return out


def main():
    out = []
    blocks = read_file(FILE)
    first = shots(blocks)[0]
    # --- one gradient
    b = blocks[4]
    g = b["gx"]
    mt = g["amp"] / 1e3 / GBAR
    amp = mt / M.per_amp["read"]
    top = gradient_number(g["amp"], "read", M)
    out.append(f"block 5 starts at {b['start']:.0f} us; readout {g['amp']:.0f} Hz/m = {mt:.4f} mT/m = {amp:.4f} A = {amp / M.amps * FULL:.2f} -> {top}")
    n = round(g["rise"] / 10)
    out.append(f"   ramp {g['rise']:.0f} us = {n} steps; first three numbers {[gradient_number(g['amp'] * (i + .5) / n, 'read', M) for i in range(3)]}, last {gradient_number(g['amp'] * (n - .5) / n, 'read', M)}")
    out.append(f"   slew {mt / g['rise'] * 1e3:.2f} T/m/s; one unit of the converter {M.amps / FULL * 1e3:.3f} mA = {M.amps / FULL * M.per_amp['read'] * GBAR * 1e3:.2f} Hz/m")
    table, zero = translate(blocks[:40])
    t = next(t for t, o, v in table if o == "read" and t * M.tick + zero > b["start"] - 30 and v == gradient_number(g["amp"] * .5 / n, "read", M))
    out.append(f"   first command {t * M.tick + zero:.1f} us on the clock of the file, first command of all {zero:.0f}: tick {t}")
    back = top / FULL * M.amps * M.per_amp["read"] * GBAR * 1e3
    out.append(f"   back: {back:.1f} Hz/m, difference {back - g['amp']:.1f}; k over the readout {back * 1.28e-3:.3f} 1/m")
    p = blocks[0]["rf"]
    peak = abs(p["shape"]).max()
    out.append(f"90 pulse: peak {peak:.3f} Hz = {peak / GBAR:.3f} uT = number {round(peak / GBAR * 1e3)}; 180: {abs(blocks[2]['rf']['shape']).max() / GBAR:.3f} uT")
    # --- the clock
    out.append("--- clock: 125 MHz and 122.88 MHz")
    for f in (125.0, 122.88):
        times = np.arange(0, 100001) * 10.0
        a, w = np.array(by_instants(times, 1 / f)), np.array(by_waits(times[:101], 1 / f))
        out.append(f"{f} MHz: 10 us = {10 * f:.2f} ticks; instants: largest error {np.abs(a / f - times).max() * 1e3:.2f} ns; waits: after 100 steps {(w[-1] / f - 1000) * 1e3:.1f} ns too late, "
                   f"after 80 ms {(1229 / f * 8000 - 80000) if f < 125 else 0:.2f} us, after 1 s {(round(10 * f) / f * 1e5 - 1e6):.1f} us")
    out.append(f"pulse steps of 1 us as 123 ticks: 3000 steps last {3000 * 123 / 122.88:.3f} us; gradient steps 1229 ticks: 300 steps last {300 * 1229 / 122.88:.3f} us")
    out.append(f"half a gradient step 5 us at 10 kHz: {360 * 1e4 * 5e-6:.0f} degree")
    # --- receiver
    out.append("--- receiver")
    for dwell in (50.0, 20.0, 10.0):
        r1, r2, d = receiver_setting(dwell)
        out.append(f"dwell {dwell} us: reductions {r1} and {r2}, one number each {r1 * r2 * M.tick:.0f} us, filter delay {d:.3f} us, with the coil {d + M.delay_rf:.1f}")
    a = b["adc"]
    echo = echo_times(first)[0]
    for k in (0, 31, 32, 63):
        s = b["start"] + a["delay"] + (k + .5) * a["dwell"]
        out.append(f"   sample {k}: {s:.0f} us, {s - echo:.0f} us from the echo, k = {(s - echo) * 1e-6 * g['amp']:.3f} 1/m")
    wrong = receiver_setting(50.0)[2] - receiver_setting(20.0)[2]
    out.append(f"label with the delay of the slower filter: {wrong:.1f} us = {wrong / 20:.2f} samples")
    # --- limits
    out.append("--- limits")
    table, _ = translate(first)
    out.append(f"rows of one shot {rows(table)} of {M.memory}; with a pulse number each 1 us {rows(translate(first, Machine(pulse_step=1.0))[0])}")
    for tr in (1000, 500, 440, 430, 300):
        out.append(f"repetition {tr} ms: effective current on the bore axis {heat_current(table, 'slice', tr * 1e3):.2f} A; {check(table, tr * 1e3) or 'none of these limits broken'}")
    r = heat_current(table, "slice", 1e6)
    shortest = (r / M.rms_max)**2 * 1e3
    out.append(f"shortest repetition for {M.rms_max} A: {shortest:.0f} ms")
    w = replay(translate(first)[0], -20.0)
    out.append(f"largest current {np.abs(w['slice'][1]).max() / .71:.2f} A")
    # --- old calibration
    a90 = [90 * x for x in (1.0, .89)]
    out.append(f"--- calibration of object 1 with object 2 in the coil: {a90[1]:.0f} and {2 * a90[1]:.0f} degree instead of 90 and 180")
    d, t, command, current = measured_delay()
    many = [measured_delay(seed=s)[0] for s in range(40)]
    out.append(f"delay from one simulated record (true 20): {d:.2f} us; forty records: mean {np.mean(many):.2f}, usual scatter {np.std(many):.2f}")
    write_output(__file__, "c_bench", out)
    write_csv("ch42-delay.csv", ("t", "command", "current"), [(x, 100 * u, 100 * v) for x, u, v in zip(t[::2], command[::2], current[::2]) if x < 450])
    figures(blocks, first)
    note = "Pulseq 1.5 file read by the teaching interpreter of the chapter; calculated, no console"
    return {
        "teaching_interpreter_receive_delay": (round(receiver_setting(20.0)[2] + M.delay_rf, 1), "us", "coil and filters for a dwell of 20 us: 71.0; the filters of chapter 36 (dwell 50 us) give 167"),
        "train_shortest_repetition": (round(shortest), "ms", "one shot of train.seq repeated, 3.1 A effective on the bore axis; " + note),
        "train_table_rows": (rows(table), "row", "one shot of train.seq, one pulse number each 5 us; " + note),
        "readout_number": (top, "", "390625 Hz/m on the read axis, 1.22 mT/m per ampere, 32767 = 15 A; " + note),
        "record_limits": ({"size": 0.02, "time_us": 1.0, "angle_rad": 0.1}, "", "largest allowed difference between a recorded output and the wish of the file; own choice, the angle from chapter 38"),
    }


def figures(blocks, first):
    b = blocks[4]
    g, t0 = b["gx"], b["start"]
    fine = np.arange(-60, 400, .5)
    want = np.interp(fine, [0, 310, 1590, 1900], [0, 1, 1, 0], left=0, right=0) * g["amp"] / 1e3 / GBAR
    table, zero = translate(blocks[:8])
    tt = np.array([t * M.tick + zero - t0 for t, o, _ in table if o == "read"])
    vv = np.array([v / FULL * M.amps * M.per_amp["read"] for _, o, v in table if o == "read"], float)
    command = lambda t: held((tt, vv), t)
    current = lag(command, fine)
    write_csv("ch42-axis.csv", ("t", "want", "current"), [r for r in zip(fine, want, current) if -45 <= r[0] <= 91])
    keep = (tt >= -45) & (tt < 91)
    write_csv("ch42-command.csv", ("t", "v"), [(-45, 0)] + [(t, v) for t, v in zip(tt[keep], vv[keep])] + [(91, float(command(np.array([90.9]))[0]))])
    wide = np.arange(-60, 2000, 2.0)
    write_csv("ch42-read.csv", ("t", "want"), [(-60, 0), (0, 0), (310, g["amp"] / 1e3 / GBAR), (1590, g["amp"] / 1e3 / GBAR), (1900, 0), (1960, 0)])
    s = bloch(played(first), echo_times(first)[:1], 0)
    # signal of a slab of 80 mm along x in the readout: sinc, for the picture only
    k = (wide - 950) * 1e-6 * g["amp"]
    y = np.sinc(k * .06)
    write_csv("ch42-echo.csv", ("t", "s"), [(t, v) for t, v in zip(wide, y) if 310 <= t <= 1590])
    times = np.arange(0, 80001, 10.0)
    w = np.array(by_waits(times, 1 / 122.88)) / 122.88 - times
    write_csv("ch42-clock.csv", ("t", "waits"), [(times[i] / 1e3, w[i]) for i in range(0, 8001, 400)])


if __name__ == "__main__":
    main()
