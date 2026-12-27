"""Chapter 38: the console. Every number and every plot of the chapter.

    python companion/ch38/console.py                         # all tables and plots, under a minute
    python companion/ch38/console.py --offset 30 --gradient 8 --tr 0.4 --late 5
        # slice offset (mm), slice gradient (mT/m), repetition time (s), usual error of the start (us)

The transverse magnetization turns as exp(-i w t), as in the whole book; offsets are f - f0.
"""
from __future__ import annotations

import argparse
import math
import os
import sys

import numpy as np
from scipy.special import j1

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import ROOT, constant, publish, read, write_csv, write_output  # noqa: E402

PI = math.pi
F_BENCH, F_CLIN = read("ch11", "larmor_frequency_bench"), read("ch11", "larmor_frequency_clinical")
GBAR = F_CLIN / 3.0                              # Hz/T

LIMIT = 0.1                                      # rad: the group's criterion, 1 % of the energy leaves its place
TICK = 8e-9                                      # s, one cycle of the bench console (125 MHz)
Z, G_SLICE, TR = 0.020, 0.010, 0.5               # the slice of the story (m, T/m, s)
FOV, N = 0.128, 64
T1 = 0.25                                        # s, doped water of the phantom (assumed)
G_READ, B_BENCH = read("ch13", "bench_readout_gradient"), read("ch36", "bench_image_bandwidth")
PULSE = read("ch14", "bench_slice_pulse_duration")
OFFSET = GBAR * G_SLICE * Z                      # Hz


def late(name):
    """Stored measurement of measure_delays.py, seconds."""
    return 1e-6 * np.loadtxt(os.path.join(HERE, "data", f"late-{name}.txt"))


# [start: rule]
def tolerance(frequency, phase=LIMIT):
    """Usual error of time (s) that turns the phase by `phase` rad, if two things
    that belong together differ by `frequency` (Hz)."""
    return phase / (2 * math.pi * abs(frequency))
# [end: rule]


def spread(phase_rms):
    """Share of the energy that random phases (rad, normal, independent from line to line) take out of its place."""
    return 1 - math.exp(-phase_rms**2)


# ---------------------------------------------------------------- the phantom and its rows
SHAPE = [(0, 0, 46, 1), (-18, 16, 12, -1), (16, 20, 6, -1), (20, -14, 9, -1), (-6, -26, 4, -1)]      # x, y, radius (mm), value


def rows_of_kspace():
    """Exact samples of discs: k[row, column], row = phase encoding."""
    k = (np.arange(N) - N // 2) / FOV
    kx, ky = np.meshgrid(k, k)
    kr = np.maximum(np.hypot(kx, ky), 1e-9)
    s = np.zeros((N, N), complex)
    for x, y, r, v in SHAPE:
        x, y, r = 1e-3 * x, 1e-3 * y, 1e-3 * r
        s += v * r * j1(2 * PI * kr * r) / kr * np.exp(-2j * PI * (kx * x + ky * y))
    return s


def row_factor(offset, start_error, tr=TR, oscillator="free"):
    """One complex factor per row. free: the transmitter runs at f0 + offset without a pause, the receiver at f0.
    centre: the phase of the offset is counted from the centre of each pulse."""
    n = np.arange(N)
    t = n * tr + start_error
    phase = -2 * PI * offset * t if oscillator == "free" else 0 * t
    gap = np.diff(t, prepend=-tr)                                   # time since the pulse before
    size = (1 - np.exp(-gap / T1)) / (1 - math.exp(-tr / T1))
    return size * np.exp(1j * phase)


def image(factor, pad=1):
    s = rows_of_kspace() * np.asarray(factor)[:, None]
    m = N * pad
    big = np.zeros((m, m), complex)
    a = (m - N) // 2
    big[a:a + N, a:a + N] = s
    return np.fft.fftshift(np.fft.ifft2(np.fft.ifftshift(big))) * pad**2 / FOV**2


def misplaced(factor):
    """Share of the energy that is not in the true image, after the best shared factor is taken out."""
    a, b = image(np.ones(N)).ravel(), image(factor).ravel()
    return 1 - abs(np.vdot(a, b)) ** 2 / (np.vdot(a, a).real * np.vdot(b, b).real)


def save_png(name, img, top):
    from PIL import Image
    a = np.clip(np.abs(img) / top, 0, 1)[::-1]                      # y upwards
    im = Image.fromarray((255 * a).astype("uint8")).resize((512, 512), Image.BICUBIC)
    path = os.path.join(ROOT, "diagrams", "data", name)
    import io
    buf = io.BytesIO()
    im.save(buf, "PNG")
    if not os.path.exists(path) or open(path, "rb").read() != buf.getvalue():
        open(path, "wb").write(buf.getvalue())


# ---------------------------------------------------------------- pulse and slice
def envelope(duration, tbw=4.0, dt=1e-6):
    t = (np.arange(round(duration / dt)) + .5) * dt - duration / 2
    b = np.sinc(tbw * t / duration) * (.5 + .5 * np.cos(2 * PI * t / duration))
    return t, b * .25 / (b.sum() * dt)                              # Hz: 90 degrees on resonance


def bloch(z, gradient, t, b, dt=1e-6, late_pulse=0.0):
    """Mxy just after pulse and rephasing for spins at z (m). b: complex pulse in Hz in the frame of f0, exp(-i) sense.
    late_pulse: pulse and gradient start later together; the free oscillator phase is already in b."""
    z = np.atleast_1d(np.asarray(z, float))
    f = GBAR * gradient * z
    m = np.zeros((len(z), 3)); m[:, 2] = 1
    for bk in b:
        w = -2 * PI * np.stack([np.full(len(z), bk.real), np.full(len(z), bk.imag), f], 1)      # dM/dt = w x M, clockwise
        a = np.linalg.norm(w, axis=1)
        u = w / np.maximum(a, 1e-30)[:, None]
        c, s = np.cos(a * dt)[:, None], np.sin(a * dt)[:, None]
        m = m * c + np.cross(u, m) * s + u * (u * m).sum(1)[:, None] * (1 - c)
    mxy = (m[:, 0] + 1j * m[:, 1]) * np.exp(2j * PI * f * len(b) * dt / 2)                      # rephasing lobe
    return mxy, m[:, 2]


def offset_pulse(b, t, offset, mirror=0.0, step=0):
    """Pulse at f0 + offset; mirror: complex share of the conjugate (two analogue channels); step: update time in samples."""
    p = b * np.exp(-2j * PI * offset * t)
    if step:
        held = p[step // 2::step]
        p = np.repeat(held, step)[:len(p)]
        p = np.pad(p, (0, len(b) - len(p)), mode="edge")
    return p + mirror * np.conj(p)


# ---------------------------------------------------------------- table and counter
# [start: table]
def to_ticks(events, tick=TICK):
    """(time in s, output, value) -> (ticks to wait, output, value).
    Each TIME is rounded, not each waiting time: so the errors do not add up."""
    table, last = [], 0
    for time, output, value in sorted(events, key=lambda e: e[0]):
        n = round(time / tick)
        table.append((n - last, output, value))
        last = n
    return table

def play(table):
    """What the counter does: wait, change one output, next line."""
    now = 0
    for wait, output, value in table:
        now += wait
        yield now, output, value
# [end: table]


# ---------------------------------------------------------------- one row of the bench machine, times at the body
TE = 6e-3
RAMP_S, RAMP_R = G_SLICE / 30, 122e-6
READ = N / B_BENCH
D_RF = 2 * 47 / (2 * PI * F_BENCH)               # delay of the envelope in the coil, 2Q/w
D_GRAD = 20e-6                                   # assumed: update step, amplifier and coil
D_RX = read("ch36", "bench_filter_delay") + D_RF    # filters and, once more, the coil
LEAD = read("ch35", "unblank_lead_time")         # gain on before the pulse
FILL = read("ch36", "bench_filter_fill_time")    # signal behind every number that leaves the filters


def row_events():
    """name, instant at the body (s, zero = centre of the pulse; None: nothing reaches the body), instant of the command.
    The gain line does not pass the coil: gain and pulse meet in the amplifier, so it is counted from the COMMAND of the pulse."""
    out = [("slice gradient starts to rise", -PULSE / 2 - RAMP_S, D_GRAD),
           ("pulse starts", -PULSE / 2, D_RF),
           ("pulse ends, gain off", PULSE / 2, D_RF),
           ("readout gradient starts to rise", TE - READ / 2 - RAMP_R, D_GRAD),
           ("first sample leaves the filters", TE - READ / 2, -D_RX),
           ("echo leaves the filters", TE, -D_RX)]
    out = [(n, t, t - d) for n, t, d in out]
    out.append(("gain on", None, -PULSE / 2 - D_RF - LEAD))
    out.append(("receiver on", None, TE - READ / 2 + D_RF - FILL / 2))
    return sorted(out, key=lambda e: e[2])


hand: dict = {}


def keep(name, value, unit, note, tag="computed"):
    hand[name] = dict(value=value, unit=unit, note=note, tag=tag, source="companion/ch38/console.py", retrieved="2026-12-24")


def main():
    us = 1e6
    rows, slp, wat = late("rows_sleep"), late("sleep"), late("watch")

    # a: the computer
    out = [f"{n:12s} {len(x):5d} starts: median {us * np.median(x):8.1f} us, 95 % {us * np.quantile(x, .95):9.1f}, largest {us * x.max():9.1f}, rms about mean {us * x.std():8.1f}"
           for n, x in (("rows", rows), ("sleep", slp), ("watch", wat))]
    for lim in (1e-6, 10e-6, 1e-3):
        out.append(f"later than {us * lim:g} us: rows {(rows > lim).sum()}/64, sleep {(slp > lim).mean():.3f}, watch {(wat > lim).mean():.3f} ({(wat > lim).sum()} of {len(wat)})")
    for q in (1.6e-6, ):
        p = (wat > q).mean()
        out.append(f"watch: later than 1.6 us {p:.3f}; expected in 64 rows {64 * p:.1f}")
    idx = np.flatnonzero(wat > 1e-6) + 1
    runs = np.split(idx, np.flatnonzero(np.diff(idx) > 1) + 1)
    out.append("watch: late starts come in groups; the longest: " + ", ".join(f"{g[0]} to {g[-1]}" for g in sorted(runs, key=len)[-3:]))
    write_output(__file__, "a_late", out)
    for n, x in (("sleep", slp), ("watch", wat)):
        s = np.sort(np.maximum(x, 1e-7))[::-1]
        write_csv(f"ch38-late-{n}.csv", ("late", "share"), [(us * v, (i + 1) / len(s)) for i, v in enumerate(s) if i % 5 == 0 or i < 10])

    # b: tolerances
    edge = FOV / 2
    tol = [("carrier 3 T", F_CLIN), ("phase encoding 3 T, 45 mT/m, 112 mm", GBAR * .045 * .112), ("readout edge 3 T", 100e3), ("carrier bench", F_BENCH),
           ("phase encoding bench, 10 mT/m, 64 mm", GBAR * .010 * edge), ("readout edge bench", GBAR * G_READ * edge),
           ("slice 20 mm", OFFSET), ("field error 100 Hz, twice", 200.0)]
    out = [f"{n:38s} f {f:14.1f} Hz  tolerance {1e9 * tolerance(f):12.3f} ns" for n, f in tol]
    out.append(f"energy out of place for 0.1 rad: {spread(.1):.4f}; for 0.05: {spread(.05):.4f}; 0.2: {spread(.2):.4f}; 0.18 rad (MaRCoS): {spread(.18):.3f}")
    out.append(f"whole row late, centre slice: signal changes at most by the share dTR/TR; 10 % of {TR} s = {100 * TR:.0f} ms; with T1 {T1} s the change for 10 ms is "
               f"{(math.exp(-TR / T1) - math.exp(-(TR + .01) / T1)) / (1 - math.exp(-TR / T1)) * 100:.2f} %")
    rng = np.random.default_rng(38)
    for w in (.1, .3):
        got = np.array([misplaced(np.exp(1j * rng.normal(0, w, N))) for _ in range(2000)])
        out.append(f"simulated with {w} rad, 2000 images: mean {got.mean():.4f}, bound of the mean {spread(w):.4f}; one in ten above {np.quantile(got, .9):.4f}, one in a hundred above {np.quantile(got, .99):.4f}")
    write_output(__file__, "b_tolerance", out)

    # c: table
    ev = row_events()
    first, last = ev[0][2], 0
    out = []
    for name, t, send in ev:
        n = round((send - first) / TICK)
        body = "        -" if t is None else f"{us * t:9.1f}"
        out.append(f"{name:32s} body {body}  command {us * send:9.1f}  from start {us * (send - first):9.1f} us = {n} ticks, wait {n - last}")
        last = n
    t3 = 1e-3 / 3
    out.append(f"1000 waits of 333.333 us = {t3 / TICK:.3f} ticks: rounded waits end {(round(t3 / TICK) * 1000 * TICK - 1000 * t3) * us:.2f} us late; rounded times at most {us * TICK / 2:.3f} us")
    out.append(f"1 us of pulse per entry: {PULSE * us:.0f} entries, 16 bytes: {PULSE * us * 16 / 1e3:.1f} kB; counter of 32 bits at 125 MHz: {2**32 * TICK:.1f} s")
    out.append(f"left uncorrected: gradient {us * (D_GRAD - D_RF):.1f} us behind the pulse, slice at 20 mm gets {360 * OFFSET * (D_GRAD - D_RF):.0f} degree, the same in all rows; "
               f"echo {D_GRAD * B_BENCH:.2f} image samples late from the gradient, {D_RX * B_BENCH:.2f} from filters and coil")
    order, on, off = read("ch35", "sequence_order"), read("ch35", "diode_lead_time"), read("ch35", "diode_switch_off_time")
    ready, clean = read("ch35", "dead_time_clinic"), read("ch35", "first_clean_sample_clinic")
    out.append("3 T, order of chapter 35: " + ", ".join(order))
    out.append(f"   zero = start of the pulse: diodes {-us * (on + LEAD):.0f} us, gain {-us * LEAD:.0f} us; after the pulse: gain off up to {us * read('ch35', 'gate_time'):.0f} us, diodes off up to {us * max(off):.1f} us, "
               f"analogue circuit ready after {us * ready[0]:.0f} to {us * ready[1]:.0f} us, first clean sample {us * clean[0]:.0f} to {us * clean[1]:.0f} us")
    write_output(__file__, "c_table", out)

    # d: clocks
    ppm, dwell = 1e-6, 1 / B_BENCH
    out = [f"two crystals, 1 ppm apart: after one row {us * TR * ppm:.2f} us, after 64 rows {us * N * TR * ppm:.0f} us, after 5 minutes {us * 300 * ppm:.0f} us = {300 * ppm / dwell:.0f} samples of {us * dwell:.0f} us",
           f"   steady drift: at the edge of the image {B_BENCH / 2 * TR * ppm:.4f} turn per row = {N * B_BENCH / 2 * TR * ppm:.2f} pixel of shift, opposite at the other edge",
           f"100 MHz made from 400 MHz: 4 possible starts, {360 * F_CLIN * 2.5e-9:.0f} degree each at 3 T (less whole turns {360 * F_CLIN * 2.5e-9 % 360:.0f}); one 8 ns tick on the bench {360 * F_BENCH * 8e-9:.1f} degree",
           f"cable, 2/3 of c: {1 / (2 / 3 * constant('speed_of_light')) * 1e9:.2f} ns per m; at 3 T {360 * F_CLIN / (2 / 3 * constant('speed_of_light')) :.0f} degree per m, bench {360 * F_BENCH / (2 / 3 * constant('speed_of_light')):.1f}"]
    write_output(__file__, "d_clock", out)

    # e: pulse from numbers
    a, ph = .6, math.radians(30)
    turn = 360 * OFFSET * 10e-6
    out = [f"0.6 at 30 degree: I {a * math.cos(ph):.4f} Q {a * math.sin(ph):.4f}; 14 bits: {round(8191 * a * math.cos(ph))} and {round(8191 * a * math.sin(ph))}",
           f"offset {OFFSET:.1f} Hz: {turn:.1f} degree in 10 us; next point 30 {30 - turn:+.1f}: I {a * math.cos(math.radians(30 - turn)):.4f} Q {a * math.sin(math.radians(30 - turn)):.4f}"]
    full, peak = 20e-6, read("ch14", "bench_slice_pulse_peak")
    out.append(f"full scale 20 uT: peak of the 90 degree pulse {8191 * peak / full:.0f} steps, 5 degree {8191 * peak / full * 5 / 90:.0f} steps")
    te_, be = envelope(PULSE)
    mu = .5 * complex(.01, math.radians(1))
    m1, mz1 = bloch([Z, -Z], G_SLICE, te_, offset_pulse(be, te_, OFFSET, mirror=mu))
    out.append(f"two analogue channels, 1 % and 1 degree: mirror {abs(mu):.4f}; slice at +20 mm {abs(m1[0]):.3f}, at -20 mm {abs(m1[1]):.4f} of M0")
    swap, _ = bloch([Z, -Z], G_SLICE, te_, np.conj(offset_pulse(be, te_, OFFSET)))
    out.append(f"sign of Q wrong: at +20 mm {abs(swap[0]):.3f}, at -20 mm {abs(swap[1]):.3f}")
    # stairs at 3 T
    dur, g3 = read("ch14", "clinic_excitation_duration"), 9.4e-3
    t3_, b3 = envelope(dur)
    f3 = GBAR * g3 * .060
    for step in (10, 5, 1):
        zi = (f3 - 1 / (step * 1e-6)) / (GBAR * g3)
        zz = np.linspace(zi - .003, zi + .003, 25) if step > 1 else np.array([zi])
        if step > 1:
            mm, mz = bloch(np.r_[.060, zz], g3, t3_, offset_pulse(b3, t3_, f3, step=step))
            out.append(f"3 T, slice at 60 mm ({f3 / 1e3:.1f} kHz), new value every {step} us: main slice {abs(mm[0]):.3f}, second slice at {1e3 * zi:.0f} mm with up to {abs(mm[1:]).max():.3f} of M0 "
                       f"(flip {math.degrees(math.acos(mz[1:].min())):.0f} degree); ratio of the lines {f3 / (1 / (step * 1e-6) - f3):.3f}")
        else:
            out.append(f"   every 1 us: second line at {zi:.2f} m, ratio {f3 / (1e6 - f3):.3f}")
    write_output(__file__, "e_pulse", out)
    zz = np.linspace(-.23, .1, 661)
    mm, _ = bloch(zz, g3, t3_, offset_pulse(b3, t3_, f3, step=10))
    ok, _ = bloch(zz, g3, t3_, offset_pulse(b3, t3_, f3))
    write_csv("ch38-stairs.csv", ("z", "stairs", "fine"), [(1e3 * a_, abs(b_), abs(c_)) for a_, b_, c_ in zip(zz, mm, ok)])

    # f/i: images
    zero = np.zeros(N)
    cases = {"centre": row_factor(0, rows), "computer": row_factor(OFFSET, rows), "counter": row_factor(OFFSET, zero),
             "repaired": row_factor(OFFSET, zero, oscillator="centre"), "phaseonly": row_factor(OFFSET, rows, oscillator="centre"),
             "watch": row_factor(OFFSET, wat[:N])}
    top = np.abs(image(np.ones(N), 4)).max() * .95
    out = [f"slice offset {OFFSET:.1f} Hz, tolerance {us * tolerance(OFFSET):.2f} us; {OFFSET * TR:.3f} turns per row: step {360 * (OFFSET * TR % 1):.1f} degree = {-360 * (OFFSET * TR % 1):.1f} in the sense of the phase"]
    sh = OFFSET * TR % 1
    out.append(f"image of the counted scan moves by {sh * FOV * 1e3:+.1f} mm, the same as {(sh - 1) * FOV * 1e3:+.1f} mm in a field of view of 128")
    for n, f in cases.items():
        save_png(f"ch38-im-{n}.png", image(f, 4), top)
        out.append(f"{n:10s} energy out of place {misplaced(f):.4f}")
    out.append(f"centre slice: strength of the rows varies by {100 * np.std(np.abs(cases['centre'])):.2f} % (usual), smallest {np.abs(cases['centre']).min():.3f} largest {np.abs(cases['centre']).max():.3f}")
    ph = np.degrees(-2 * PI * OFFSET * rows)
    out.append("first eight rows: late (us) " + ", ".join(f"{us * v:.0f}" for v in rows[:8]))
    out.append("   turns " + ", ".join(f"{-OFFSET * v:.2f}" for v in rows[:8]) + "; angle less whole turns " + ", ".join(f"{((p + 180) % 360) - 180:.0f}" for p in ph[:8]))
    turns = -(np.arange(8) * TR + rows[:8]) * OFFSET
    out.append("   with the 0.748 turn per row: angle " + ", ".join(f"{(((360 * q) + 180) % 360) - 180:.0f}" for q in turns))
    out.append("   counted rows: angle " + ", ".join(f"{(((-360 * OFFSET * TR * n) + 180) % 360) - 180:.0f}" for n in range(8)))
    for n in (0, 3):
        t = n * TR + rows[n]
        q = -OFFSET * t
        out.append(f"row {n + 1}: centre of the pulse {t:.6f} s, {q:.3f} turns, rest {360 * (q - round(q)):.0f} degree; counted from the centre: 0")
    # the rival: slice gradient, average over a slice of 5 mm
    zz = Z + np.linspace(-.0025, .0025, 21)
    sel, reph = (GBAR * G_SLICE * zz * PULSE / 2 * 2 * PI * .01 for _ in range(2))
    for text, w in (("both lobes", 0 * sel), ("one lobe", reph)):
        out.append(f"rival: slice gradient wrong by 1 % in one row, {text}: {math.degrees(abs(np.angle(np.exp(1j * w).mean()))):.1f} degree at 20 mm (from the areas; Bloch in i_bloch)")
    fr = .020 * B_BENCH / FOV
    out.append(f"receiver moved by 20 mm: {fr:.0f} Hz, {fr * TR:.1f} turns per row, start may err by {us * tolerance(fr):.1f} us")
    out.append(f"0.1 ms more repetition time moves the image by another {OFFSET * 1e-4 % 1:.2f} field of view; example 1: 10 us more give {GBAR * .0094 * .06 * 1e-5:.2f}")
    out.append("TR for whole turns near 0.5 s: " + ", ".join(f"{k / OFFSET:.6f}" for k in (4257, 4258)) + f" s; receiver also at the offset: image moves {OFFSET / (B_BENCH / N):.1f} pixels in the readout direction")
    write_output(__file__, "i_images", out)
    write_csv("ch38-phase-computer.csv", ("n", "a"), [(n, (((-360 * OFFSET * (n * TR + rows[n])) + 180) % 360) - 180) for n in range(N)])
    write_csv("ch38-phase-counter.csv", ("n", "a"), [(n, (((-360 * OFFSET * n * TR) + 180) % 360) - 180) for n in range(N)])

    # Bloch: pulse with free oscillator, started late
    out = []
    for z in (0.0, Z):
        f = GBAR * G_SLICE * z
        base = None
        for e in (0, 10e-6, 30e-6):
            p = offset_pulse(be, te_, f) * np.exp(-2j * PI * f * e)
            v = bloch([z], G_SLICE, te_, p)[0][0]
            base = v if base is None else base
            out.append(f"z {1e3 * z:3.0f} mm, start {us * e:3.0f} us late: |M| {abs(v):.3f}, phase {math.degrees(np.angle(v / base)):7.1f} degree; rule {-360 * f * e:7.1f}")
    zz = Z + np.linspace(-.0025, .0025, 21)
    p = offset_pulse(be, te_, OFFSET)
    ref = lambda g, h: (bloch(zz, g, te_, p)[0] * np.exp(2j * PI * GBAR * zz * (h - g) * PULSE / 2)).mean()       # h: gradient of the rephasing lobe
    base = ref(G_SLICE, G_SLICE)
    for text, g, h in (("selection lobe", 1.01, 1), ("rephasing lobe", 1, 1.01), ("both", 1.01, 1.01)):
        v = ref(G_SLICE * g, G_SLICE * h)
        out.append(f"slice gradient 1 % too large, {text}: phase {math.degrees(np.angle(v / base)):.1f} degree, signal {abs(v / base):.3f}")
    write_output(__file__, "i_bloch", out)

    # h: how long may a stuck pulse last
    p15, share = read("ch33", "peak_power_15uT_coil"), read("ch33", "body_share_phantom")
    pmax = read("ch35", "amplifier_peak_power") * 10**(-.1)
    out = []
    for n, p in (("15 uT", p15), ("whole amplifier", pmax)):
        sar = p * share / 75
        out.append(f"{n}: {p:.0f} W at the coil, {p * share:.0f} W in 75 kg = {sar:.0f} W/kg; 10 s limit 4 W/kg = 40 J/kg reached after {40 / sar:.2f} s; 10 ms give {sar * .01:.2f} J/kg")
    out.append(f"   largest computer delay measured {1e3 * max(slp.max(), wat.max(), rows.max()):.0f} ms; zero wait in a 32 bit down counter lasts {2**32 * TICK:.0f} s")
    write_output(__file__, "h_stop", out)

    # j: data
    rate64, rate1 = 64 * read("ch36", "clinical_data_rate_per_channel"), read("ch36", "bench_data_rate_per_channel")
    worst = max(slp.max(), wat.max(), rows.max())
    out = [f"64 channels {rate64 / 1e6:.0f} MB/s = {rate64 * 8 / 1e9:.2f} Gbit/s; computer away for {1e3 * worst:.0f} ms: {rate64 * worst / 1e6:.1f} MB; bench {rate1 * worst / 1e3:.0f} kB",
           f"read-out one third of the time: {rate64 / 3e6:.0f} MB/s on average, 1 Gbit/s carries 125 MB/s before headers",
           f"bench, whole scan unrolled: {N} rows x ({PULSE * us:.0f} + 200) entries x 16 B = {N * (PULSE * us + 200) * 16 / 1e6:.1f} MB; one row and a loop {(PULSE * us + 200) * 16 / 1e3:.0f} kB",
           f"echo train at 3 T, 20 slices x 14 shots x 17 pulses of 1 us entries (2 + 16 x 4 ms): {280 * 66000 * 16 / 1e6:.0f} MB unrolled for one transmit channel; stored once {6000 * 16 / 1e3:.0f} kB"]
    write_output(__file__, "j_data", out)

    worst = float(worst)
    A = "assumed"
    keep("phase_criterion", LIMIT, "rad", "group's criterion: standard deviation of a random phase error from row to row; on average at most 1 % of the image energy leaves its place", A)
    keep("bench_tick", TICK, "s", "one cycle of the counter, 125 MHz", A)
    keep("table_rule", ["round instants, not waits", "events of one tick are one line", "wait 0 is forbidden or handled", "no wait above max_wait"], "", "rules of the event table for chapter 39", A)
    keep("end_state", ["gain off", "pulse 0", "gradient ramps to 0"], "", "state after the last line and after a stop", A)
    keep("reset_state", ["gain off", "pulse 0", "gradient 0"], "", "state after reset, before the first line", A)
    keep("max_wait", .05, "s", "longest wait in one line; longer pauses are cut into pieces, so that the counter reports in time", A)
    keep("watchdog_time", .25, "s", "example 3 of the chapter: longer than max_wait; no recommended setting", A)
    keep("external_trigger_timeout_needed", True, "", "a line that waits for an outside trigger needs a limit of time", A)
    keep("pulse_time_limit", .01, "s", "a separate circuit ends any transmission; own choice for the 3 T design, longest pulse of chapter 14 is 4 ms", A)
    keep("oscillator_rule", "never restarted, never retuned between rows", "", "transmitter and receiver count f0 without interruption", A)
    keep("phase_reference_rule", "reference at f0, angle of the offset counted from the centre of each pulse, in reception from the echo", "", "answer of the chapter")
    keep("loopback_test_offset", round(OFFSET, 1), "Hz", "slice 20 mm from the centre at 10 mT/m: phase must be the same in all rows; comparison test for consoles")
    keep("bench_start_tolerance_20mm", round(tolerance(OFFSET), 8), "s", "permitted timing error of the start if the offset oscillator runs free")
    keep("bench_readout_tolerance", round(tolerance(B_BENCH / 2), 8), "s", "permitted timing error of reception against the readout gradient, edge of the image")
    keep("clinical_readout_tolerance", round(tolerance(100e3), 8), "s", "the same at 3 T, 200 kHz")
    keep("computer_delay_median", round(float(np.median(slp)), 7), "s", "measured on one busy Windows server, Python sleep, 1500 starts", "data")
    keep("computer_delay_largest", round(worst, 4), "s", "largest of 3064 starts in that measurement; not an upper limit, not a rate for other computers", "data")
    keep("buffer_time_min", .05, "s", "above the largest lateness measured, for that computer only; an empty buffer marks the data as invalid", A)
    keep("pulseq_phase_origin", "start of the shape", "", "pulse and reception; the author adds -2 pi delta times (start to centre)", "document")
    keep("bench_gradient_path_delay", D_GRAD, "s", "update step, amplifier and coil together; assumed until measured", A)
    keep("bench_rf_path_delay", round(D_RF, 9), "s", "delay of the envelope in the transmit coil, 2Q/omega, Q 47")
    keep("bench_receive_label_delay", round(D_RX, 9), "s", "subtract from the instant at which a number leaves the filters: coil and filters")
    keep("bench_receiver_lead", round(FILL / 2, 6), "s", "receiver on this long before the first wanted sample leaves the coil")
    keep("clinical_data_rate", rate64, "B/s", "64 channels while reading")
    keep("clinical_buffer_min", round(rate64 * worst, -5), "B", "data of the largest lateness measured")
    keep("row_record", ["row number", "start time", "valid or not"], "", "stored with each row of data", A)
    keep("event_size", 16, "byte", "32 bit wait, 2 x 16 bit pulse, 3 x 16 bit gradient, 16 bit switches and receiver", A)
    publish("ch38", hand)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        p = argparse.ArgumentParser()
        for name, d in (("offset", 20.), ("gradient", 10.), ("tr", TR), ("late", 10.)):
            p.add_argument("--" + name, type=float, default=d)
        q = p.parse_args()
        f = GBAR * q.gradient * q.offset * 1e-6
        print(f"offset {f:.1f} Hz; start may err by {1e6 * tolerance(f):.2f} us; {q.late} us give {2 * PI * f * q.late * 1e-6:.2f} rad, "
              f"{100 * spread(2 * PI * f * q.late * 1e-6):.1f} % of the energy out of place; exact starts: {360 * (f * q.tr % 1):.0f} degree per row")
    else:
        main()
