"""Chapter 40: choosing a console and testing it on the desk. Every number and every plot of the chapter.

    python companion/ch40/desk.py                              # all tables and plots, a few seconds
    python companion/ch40/desk.py --full-scale -2 --snr 76.8 --rate 122.88
        # allowed gain of another converter: full scale (dBm), signal-to-noise ratio (dB), sampling rate (MS/s)

Nothing here talks to hardware. All "measurements" are simulated.
"""
from __future__ import annotations

import argparse
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import publish, read, write_csv, write_output  # noqa: E402

PI = math.pi
GBAR = read("ch11", "larmor_frequency_clinical") / 3.0           # Hz/T
F_BENCH = read("ch11", "larmor_frequency_bench")
BAND = read("ch36", "bench_image_bandwidth")                     # Hz
S_MAX, NOISE = read("ch36", "bench_largest_signal"), read("ch36", "bench_noise")     # dBm at the input of the chain
LOSS = read("ch36", "receiver_snr_loss_limit")
GAIN = read("ch36", "bench_gain_total")
P90, SENS = read("ch33", "bench_peak_power_20uT"), read("ch33", "bench_b1_per_root_watt")
AMP_GAIN = 37.0                                                  # dB, bench amplifier of chapter 35 (assumed there)
FOV, N, TR = 0.128, 64, 0.5
CURRENT, EFF = read("ch29", "bench_amplifier_class")[0], read("ch29", "bench_bore_efficiency")
G_MAX = read("ch29", "bench_gradient")
LIMIT = read("ch38", "phase_criterion")                          # rad


# ---------------------------------------------------------------- levels
def volts(dbm):
    """Peak voltage of a sine of this power in 50 ohm."""
    return math.sqrt(2 * 50 * 1e-3 * 10 ** (dbm / 10))


def dbm(volt):
    return 10 * math.log10(volt**2 / (2 * 50) / 1e-3)


# [start: load]
def at_load(open_voltage, load, source):
    """Voltage at a load; `source` is the output resistance."""
    return open_voltage * load / (source + load)


def pad(open_voltage, load, source, db=20.0):
    """Console, 50-ohm attenuator (pi of three resistors), load.
    Returns the voltages at the console connector and at the load."""
    k = 10 ** (db / 20)
    shunt, series = 50 * (k + 1) / (k - 1), 50 * (k - 1 / k) / 2
    g = np.array([[1 / source + 1 / shunt + 1 / series, -1 / series],
                  [-1 / series, 1 / shunt + 1 / series + 1 / load]])
    return np.linalg.solve(g, [open_voltage / source, 0])
# [end: load]


SOURCES = {"0": 1e-9, "13": 13.0, "13j": 13.0j, "50": 50.0}      # ohm; 3 to 13 near 2 MHz read from the maker's plots


def open_ratio(source):
    """1 Mohm against 50 ohm: (directly at the output, behind the 20 dB attenuator)."""
    direct = abs(at_load(1, 1e6, source) / at_load(1, 50, source))
    return direct, abs(pad(1, 1e6, source)[1] / pad(1, 50, source)[1])


# ---------------------------------------------------------------- receiver
# [start: gain]
def gain_range(full_scale, snr, rate,
               signal=S_MAX, noise=NOISE, band=BAND, loss=LOSS):
    """Lowest and highest gain (dB); levels in dBm, rate in Hz."""
    noise_in_band = full_scale - snr - 10 * math.log10(rate / 2 / band)
    above = -10 * math.log10(1 / (1 - loss) ** 2 - 1)
    return noise_in_band + above - noise, full_scale - 3 - signal
# [end: gain]


def snr_kept(gain, full_scale, snr, rate):
    nb = full_scale - snr - 10 * math.log10(rate / 2 / BAND)
    return 1 / math.sqrt(1 + 10 ** ((nb - NOISE - gain) / 10))


BOARDS = {"14": (read("ch36", "bench_converter_full_scale"), read("ch36", "bench_converter_snr"), 125e6),
          "16": (-2.0, 76.8, 122.88e6)}


# ---------------------------------------------------------------- gradient steps
# [start: step]
def edge_phase(bits, area=N / 2 / FOV / GBAR, g_max=G_MAX, full=CURRENT, eff=EFF):
    """Largest phase error (rad) at the edge of the image from rounding one phase-encoding gradient."""
    step = 2 * full / 2**bits * eff                       # T/m
    time = area / g_max                                   # s, plateau that reaches the outermost line
    return 2 * PI * GBAR * (step / 2) * time * (FOV / 2)
# [end: step]


def lines_from_offset(current, time):
    """Displacement in k, in lines, of a constant wrong current acting for `time` seconds."""
    return GBAR * current * EFF * time * FOV


# ---------------------------------------------------------------- the long test
# [start: word]
def played(frequency, bits, clock=125e6):
    """Frequency that an oscillator with a phase register of `bits` bits really makes."""
    return round(frequency / clock * 2**bits) * clock / 2**bits
# [end: word]


def drift(frequency, send_bits=32, receive_bits=48):
    return played(frequency, send_bits) - played(frequency, receive_bits)


def loop_log(frequency, rows=2 * N, tr=TR, noise=0.004, seed=40, send_bits=32, receive_bits=48):
    """Amplitude and phase of one pulse per row, output connected to input. Phase of row 0 is taken off."""
    clock = 125_000_000
    ws = round(frequency / clock * 2**send_bits)
    wr = round(frequency / clock * 2**receive_bits)
    rng = np.random.default_rng(seed)
    out = []
    for r in range(rows):
        tick = r * round(tr * clock)
        ps = (ws * tick) % 2**send_bits / 2**send_bits                 # exact whole-number arithmetic
        pr = (wr * tick) % 2**receive_bits / 2**receive_bits
        z = np.exp(-2j * PI * (ps - pr)) + noise * (rng.normal() + 1j * rng.normal())
        out.append(z)
    z = np.array(out)
    return z * np.exp(-1j * np.angle(z[0]))


# ---------------------------------------------------------------- which test sees which fault
FIRST = read("ch36", "bench_filter_delay")                         # s, first sample without the strong pulse
SAMPLE = 1 / BAND                                                # s, margin of that test: one sample of the image
STEP_LIMIT = read("ch38", "bench_readout_tolerance")             # s
OFFSET_LIMIT = LIMIT / (2 * PI * lines_from_offset(CURRENT / 10, 6e-3) / 2)      # V, 0.1 rad at the edge in 6 ms
SOUND = dict(tx=1.0, rx=1.0, sign_tx=1, sign_rx=1, clock=0.0, beat=0.0, delay_tx=0.0, noise=1.0,
             start=0.0, after_stop=0.0, recovery=FIRST, axis=1.0, gscale=1.0, gtime=0.0, offset=0.0, lead=20e-6)
FAULTS = {"level": dict(tx=0.5, rx=2.0), "receive": dict(rx=0.8), "signs": dict(sign_tx=-1, sign_rx=-1),
          "clock": dict(clock=25e-6), "beat": dict(beat=0.0125), "noise": dict(noise=2.0),
          "start": dict(start=-1.0), "stop": dict(after_stop=0.3), "slow": dict(recovery=600e-6),
          "axes": dict(axis=0.0), "gscale": dict(gscale=0.9), "gtime": dict(gtime=30e-6),
          "offset": dict(offset=5e-3), "gate": dict(lead=0.0)}


# [start: tests]
def readings(c):
    """Per test: (reading, expected, allowed difference)."""
    loop = c["tx"] * c["rx"] * c["sign_tx"] * c["sign_rx"]
    turn = 2 * PI * c["beat"] * TR                 # rad per row
    return {
        # output to input: two rows, then a whole scan
        "loop": [(loop, 1, 0.05), (turn, 0, LIMIT)],
        "long": [(loop, 1, 0.05), (turn * (N - 1), 0, LIMIT)],
        # 50-ohm oscilloscope, known generator: own clocks
        "scope": [(c["tx"] * c["sign_tx"], 1, 0.05),
                  (c["clock"], 0, 5e-6)],
        "source": [(c["rx"] * c["sign_rx"], 1, 0.05),
                   (c["clock"], 0, 5e-6)],
        # 50 ohm at the input; strong, then weak
        "quiet": [(c["noise"], 1, 0.2)],
        "after": [(c["recovery"], FIRST, SAMPLE)],
        # gradient outputs and gain signal on an oscilloscope
        "slow": [(c["axis"] * c["gscale"], 1, 0.05),
                 (c["gtime"], 0, STEP_LIMIT),
                 (c["offset"], 0, OFFSET_LIMIT),
                 (min(c["lead"], 20e-6), 20e-6, 1e-9)],
        # switched on, off, computer stopped
        "power": [(c["start"], 0, 0.01),
                  (c["after_stop"], 0, 0.01)],
    }
# [end: tests]


def seen(fault):
    c = {**SOUND, **FAULTS[fault]}
    return {t: any(abs(x - e) > d for x, e, d in rows) for t, rows in readings(c).items()}


# ---------------------------------------------------------------- an output that flattens, for the worked example
def flat(x, top=0.8, sharp=12):
    """Amplitude that follows the command and then bends towards `top`."""
    return x / (1 + (x / top) ** sharp) ** (1 / sharp)


# ---------------------------------------------------------------- the overflow of the exercise
# [start: sent]
def sent(command):
    """round(32767 x) written into 16 bits without a check."""
    number = int(round(32767 * command))
    return ((number + 32768) % 65536 - 32768) / 32767
# [end: sent]


def main():
    p = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    p.add_argument("--full-scale", type=float)
    p.add_argument("--snr", type=float)
    p.add_argument("--rate", type=float, default=125.0)
    a = p.parse_args()
    if a.full_scale is not None and a.snr is not None:
        lo, hi = gain_range(a.full_scale, a.snr, a.rate * 1e6)
        print(f"lowest gain {lo:.1f} dB, highest gain {hi:.1f} dB, room {hi - lo:.1f} dB")
        return
    L = []
    say = L.append
    say("LEVELS")
    drive = 10 * math.log10(P90 / 1e-3) - AMP_GAIN
    v = volts(drive)
    say(f"power for 20 uT {P90} W = {drive + AMP_GAIN:.2f} dBm; console gives {drive:.2f} dBm = {1e3 * v:.1f} mV peak in 50 ohm")
    ratios = {}
    for name, r in SOURCES.items():
        ratios[name] = open_ratio(r)
        e = v / abs(at_load(1, 50, r))                             # right console: v in 50 ohm
        node, end = np.abs(pad(e, 1e6, r))
        say(f"  output resistance {name} ohm: open / 50 ohm directly {ratios[name][0]:.2f}, behind 20 dB {ratios[name][1]:.3f}; "
            f"right console with open attenuator: connector {1e3 * node:.1f} mV, shown {1e4 * end:.1f} mV; "
            f"halved: 50 ohm {500 * v:.1f} mV, attenuator in 50 ohm {500 * abs(pad(e, 50, r)[1]):.2f}, in 1 Mohm {500 * end:.2f} mV; "
            f"adjusted to read exactly {1e3 * v:.1f}: amplifier gets {1e3 * v * v / (10 * end):.1f} mV")
    say(f"  set for 50 ohm, load 100 ohm: factor {at_load(1, 100, 50) / at_load(1, 50, 50):.2f} with 50 ohm inside, {at_load(1, 100, 13) / at_load(1, 50, 13):.2f} with 13 ohm")
    say(f"  power {P90 / 4:.3f} W, field {1e6 * SENS * math.sqrt(P90):.2f} -> {1e6 * SENS * math.sqrt(P90 / 4):.2f} uT, angle 90 -> 45, sin 45 = {math.sin(PI / 4):.3f}")
    say(f"  dummy load peak {math.sqrt(100 * P90):.2f} V -> {math.sqrt(100 * P90 / 4):.2f} V")
    say(f"  wrong the other way: field 40 uT, power {4 * P90:.2f} W, angle 180")
    say(f"  full scale: +10 dBm {volts(10):.3f} V, -2 dBm {volts(-2):.3f} V, 0 dBm {volts(0):.3f} V")
    say(f"  largest echo at the converter {S_MAX + GAIN:.1f} dBm = {1e3 * volts(S_MAX + GAIN):.0f} mV")
    say("RECEIVER")
    ranges = {}
    for k, b in BOARDS.items():
        lo, hi = ranges[k] = gain_range(*b)
        say(f"  {k} bit: noise in band {b[0] - b[1] - 10 * math.log10(b[2] / 2 / BAND):.1f} dBm, gain {lo:.1f} to {hi:.1f} dB, room {hi - lo:.1f}; at {GAIN:.0f} dB kept {snr_kept(GAIN, *b):.4f}, signal over full scale {S_MAX + GAIN - b[0]:+.1f} dB")
    lo, hi = gain_range(-2, 76.8 - 10, 122.88e6)
    say(f"  16 bit, board 10 dB worse than its chip: {lo:.1f} to {hi:.1f}")
    lo, hi = gain_range(-2, 76.8 - 20, 122.88e6)
    say(f"  16 bit, board 20 dB worse than its chip: {lo:.1f} to {hi:.1f}")
    say(f"  16 bit at 50 dB: kept {snr_kept(50, *BOARDS['16']):.4f}; 14 bit at 50 dB: {snr_kept(50, *BOARDS['14']):.4f}")
    noise_out = NOISE + 50
    say(f"  noise test, 50 dB gain: chain noise at converter {noise_out:.1f} dBm in 20 kHz")
    say(f"  without the 50-ohm terminator at the 14-bit input: largest echo {2e3 * volts(S_MAX + GAIN):.0f} mV, highest gain {ranges['14'][1] - 20 * math.log10(2):.1f} dB")
    say(f"  known generator -20 dBm = {1e3 * volts(-20):.1f} mV peak in 50 ohm, {2e3 * volts(-20):.1f} mV at an open input")
    say("GRADIENT")
    t_enc = N / 2 / FOV / GBAR / G_MAX
    say(f"  outermost line {N / 2 / FOV:.0f} 1/m, plateau {1e3 * t_enc:.3f} ms at 10 mT/m; current {G_MAX / EFF:.1f} A")
    rows = []
    for bits in (8, 10, 12, 14, 16, 18):
        step = 2 * CURRENT / 2**bits
        rows.append((bits, edge_phase(bits)))
        say(f"  {bits} bit: step {1e3 * step:.3f} mA, {1e6 * step * EFF:.3f} uT/m, edge phase {edge_phase(bits):.5f} rad")
    write_csv("ch40-step.csv", ("bits", "rad"), rows)
    for mv in (1, 5):
        i = mv * 1e-3 / 10 * CURRENT
        say(f"  offset {mv} mV: {1e3 * i:.1f} mA, {1e6 * i * EFF:.2f} uT/m, in 6 ms {lines_from_offset(i, 6e-3):.3f} lines, phase at edge {2 * PI * lines_from_offset(i, 6e-3) / 2:.3f} rad")
    say(f"  -10 V at switch-on: {CURRENT:.0f} A, {1e3 * CURRENT * EFF:.2f} mT/m, heat {CURRENT**2 * read('ch29', 'bench_bore_resistance'):.0f} W in the coil")
    say(f"  largest current of a 10 A stage: {1e3 * 10 * EFF:.1f} mT/m on the bore axis, {1e3 * 10 * read('ch29', 'bench_b0_efficiency'):.1f} on the B0 axis, {1e3 * 10 * read('ch29', 'bench_up_efficiency'):.1f} on the third")
    say("LONG TEST")
    f_ref = F_BENCH
    d = drift(f_ref)
    say(f"  asked {f_ref:.4f} Hz, 32 bits {played(f_ref, 32):.6f}, 48 bits {played(f_ref, 48):.6f}, difference {1e3 * d:.3f} mHz")
    say(f"  largest possible difference {1e3 * 125e6 / 2**33:.2f} mHz")
    say(f"  per row {2 * PI * d * TR:.4f} rad, over 63 rows {2 * PI * d * TR * 63:.3f} rad, over 64 rows {2 * PI * d * TR * 64:.3f} rad = {d * TR * 64:.3f} turn")
    z = loop_log(f_ref)
    ph = np.unwrap(np.angle(z))
    say("  row amplitude phase: " + "; ".join(f"{r + 1}: {abs(z[r]):.3f} {math.degrees(np.angle(z[r])):.0f}deg" for r in (0, 1, 2, 3, 15, 31, 47, 63, 64, 127)))
    say(f"  slope of the log {np.polyfit(np.arange(64), ph[:64], 1)[0]:.5f} rad per row; scatter about it {np.std(ph[:64] - np.polyval(np.polyfit(np.arange(64), ph[:64], 1), np.arange(64))):.4f} rad")
    turn = 2 * PI * d * TR * 64
    say(f"  two averages of whole scans: kept {abs(1 + np.exp(1j * turn)) / 2:.3f}; every row twice in succession: {abs(1 + np.exp(1j * turn / 64)) / 2:.5f}")
    shift = d * TR
    say(f"  shift of the image {shift * 64:.3f} pixel = {1e3 * shift * 64 * FOV / N:.2f} mm")
    write_csv("ch40-long.csv", ("row", "deg", "early"), [(r + 1, round(math.degrees(ph[r]), 3), round(math.degrees(ph[r]), 3)) for r in range(128)])
    for f in (2.128e6, 2.1285e6, 2.129e6, 2.13e6, 2.0e6):
        say(f"  asked {f / 1e6} MHz: difference {1e3 * drift(f):.2f} mHz, {2 * PI * drift(f) * TR * 64:.2f} rad in a scan")
    say(f"  both 32 bits: {drift(f_ref, 32, 32)}")
    say("CLOCKS")
    for ppm in (5, 25):
        df = ppm * 1e-6 * F_BENCH
        say(f"  {ppm} ppm: {df:.1f} Hz at the bench frequency; {2 * PI * df * 1e-3:.2f} rad in 1 ms between two boards; one turn in {1e3 / df:.1f} ms")
    say("OFFSET LOOP")
    off = read("ch38", "loopback_test_offset")
    say(f"  offset {off} Hz, turns per row {off * TR}, if the angle is counted from the wrong place in row r: {off * TR % 1 * 360:.0f} deg per row")
    say("TESTS AGAINST FAULTS")
    names = list(readings(SOUND))
    assert not any(any(abs(x - e) > d for x, e, d in r) for r in readings(SOUND).values())
    for f in FAULTS:
        s = seen(f)
        say("  " + f"{f:8s}" + " ".join(f"{t}:{'X' if s[t] else '-'}" for t in names))
    say(f"  limits: first sample after a strong pulse {1e6 * FIRST:.0f} us + one sample {1e6 * SAMPLE:.0f} us = {1e6 * (FIRST + SAMPLE):.0f} us; gradient step {1e6 * STEP_LIMIT:.1f} us; offset {1e3 * OFFSET_LIMIT:.2f} mV")
    say("FLATTENED OUTPUT")
    say("  " + "; ".join(f"{x}: {flat(x):.2f}" for x in (0.2, 0.4, 0.6, 0.7, 0.8, 0.9, 1.0)))
    say("OVERFLOW")
    say("  " + "; ".join(f"{x}: {sent(x):+.3f}" for x in (0.2, 0.4, 0.6, 0.8, 1.0, 1.1, 1.2, 1.4)))
    say("ATTENUATION")
    say(f"  5 W = {10 * math.log10(5e3):.1f} dBm = {volts(10 * math.log10(5e3)):.1f} V peak; 0.66 W = {volts(10 * math.log10(660)):.2f} V")
    say(f"  full output +10 dBm through 20 dB: {volts(-10):.3f} V")
    write_output(__file__, "desk", L)
    print("\n".join(L))

    def rec(value, unit, note, tag="computed"):
        return {"value": value, "unit": unit, "note": note, "tag": tag, "source": "companion/ch40/desk.py", "retrieved": "2026-12-24"}

    publish("ch40", {
        "bench_console_drive": rec(round(drive, 1), "dBm", "level into 50 ohm for 20 uT with the 37 dB amplifier of chapter 35"),
        "gain_range_14bit": rec([round(x, 1) for x in ranges["14"]], "dB", "allowed gain before the 14-bit board"),
        "gain_range_16bit": rec([round(x, 1) for x in ranges["16"]], "dB", "allowed gain before the 16-bit board; chip value of the data sheet, board not measured"),
        "gradient_range_needed": rec(round(G_MAX / EFF, 1), "A", "bore axis at 10 mT/m; a 10 A stage is not enough"),
        "desk_test_long_rows": rec(N, "row", "the loop test lasts at least one whole scan, repeats included", "assumed"),
        "desk_tests": rec(list(names), "", "loop, long loop, 50 ohm oscilloscope, known generator, 50 ohm at the input, strong then weak, gradient outputs and gain signal, on/off/computer stops: all before amplifier and magnet, stop line of chapter 38 first", "assumed"),
        "pad_open_ratio": rec([round(ratios[k][1], 2) for k in ("0", "13", "50")], "", "voltage at the open end of a 20 dB, 50-ohm attenuator over the voltage in 50 ohm, for an output resistance of 0, 13 and 50 ohm"),
        "direct_open_ratio": rec([round(ratios[k][0], 2) for k in ("0", "13", "50")], "", "the same directly at the output, without attenuator"),
        "desk_first_sample_limit": rec(round(FIRST + SAMPLE, 6), "s", "weak wave after a strong one: filter delay plus one sample of the image; own choice", "assumed"),
    })


if __name__ == "__main__":
    main()
