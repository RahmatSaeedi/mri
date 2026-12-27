"""Chapter 41: from a sequence in physical units to the event table, the check of limits, and the way back.

A row of the table: (instant in ticks of 8 ns, output, whole number). compile_row() writes it, replay() reads it without
using any function of compile_row(). Times: microseconds. Gradients: mT/m. B1: microtesla.
"""
from __future__ import annotations

import math
import os
import sys
from dataclasses import dataclass, field, replace

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import read  # noqa: E402

GBAR = 42.57748                                     # Hz per microtesla
FULL = 32767                                        # largest number of a 16 bit converter with sign


@dataclass(frozen=True)
class Machine:
    """What belongs to this machine and not to the sequence."""
    tick: float = 0.008                             # us
    grad_step: float = 10.0                         # us, one new gradient number
    g_max: float = 10.0                             # mT/m, each coil
    slew: float = 30.0                              # T/m/s = mT/m per ms
    amps: float = 15.0                              # A at the largest number
    per_amp: dict = field(default_factory=lambda: {"slice": 0.71, "phase": 1.16, "read": 1.22})      # mT/m per A
    nt_per_step: float = 1.0                        # nT of B1 for one step: from the calibration with THIS object
    delay_grad: float = 20.0
    delay_rf: float = 7.0
    lead: float = 20.0                              # gain on before the pulse
    memory_rows: int = 8192
    pulse_limit: float = 10000.0                    # us


@dataclass(frozen=True)
class Pulse:
    centre: float
    duration: float
    angle: float                                    # degree


@dataclass(frozen=True)
class Lobe:
    axis: str
    start: float
    ramp: float
    flat: float
    g: float


@dataclass(frozen=True)
class Read:
    start: float
    duration: float


# [start: ramp]
def ramp_time(g, slew, step):
    """Shortest ramp (us) from 0 to g (mT/m) that keeps the slew rate (T/m/s)
    and is a whole number of gradient steps (us)."""
    exact = 1000 * abs(g) / slew
    return step * math.ceil(exact / step - 1e-9)      # always up


def height(area, flat, ramp):
    """Gradient (mT/m) of a lobe with the wanted area (mT us/m)."""
    return area / (flat + ramp)
# [end: ramp]


def shape():
    """Sinc pulse with a Hann window, time-bandwidth product 4, one number each microsecond, sum 1."""
    n = round(read("ch14", "bench_slice_pulse_duration") * 1e6)
    t = np.arange(n) + .5 - n / 2
    b = np.sinc(4 * t / n) * (.5 + .5 * np.cos(2 * math.pi * t / n))
    return b / b.sum()


SHAPE = shape()


def angle_to_peak(angle, form=SHAPE):
    """Peak B1 (uT) of a pulse of this form for the angle (degree)."""
    return angle / 360 / GBAR / 1e-6 * float(np.abs(form).max())      # turn = GBAR * integral of B1


def bench_row(k_phase=250.0, m=Machine()):
    """One row of a gradient echo on the bench: k_phase in 1/m."""
    c = 1280.0                                      # centre of the pulse
    r = ramp_time(10, m.slew, m.grad_step)
    flat = 1880.0
    first = c - flat / 2 - r
    lobe = c + flat / 2 + r                         # start of the three lobes in the middle
    a_slice = 10 * (flat / 2 + r / 2)
    f2 = m.grad_step * math.ceil((a_slice / 10 - r) / m.grad_step)
    g_read = read("ch13", "bench_readout_gradient") * 1e3
    rr = ramp_time(g_read, m.slew, m.grad_step)
    echo = c + 6000
    half = 1600.0
    return [Pulse(c, len(SHAPE), 90.0),
            Lobe("slice", first, r, flat, 10.0), Lobe("slice", lobe, r, f2, -height(a_slice, f2, r)),
            Lobe("phase", lobe, r, f2, height(k_phase / GBAR * 1e3, f2, r)),
            Lobe("read", lobe, r, f2, -height(g_read * (half + rr / 2), f2, r)),
            Lobe("read", echo - half - rr, rr, 2 * half, g_read),
            Read(echo - half, 2 * half)]


def compile_row(items, m=Machine(), fault=None):
    """Sequence in physical units -> rows (tick, output, number), sorted. `fault` builds one mistake in, for the tests."""
    ev = []
    sign = 1 if fault == "delay added" else -1
    per = dict(m.per_amp)
    for it in items:
        if isinstance(it, Pulse):
            t0 = it.centre - it.duration / 2 + sign * m.delay_rf
            b = SHAPE / np.abs(SHAPE).max() * angle_to_peak(it.angle)
            ev.append((t0 - m.lead, "gain", 1))
            ev += [(t0 + i, "pulse", round(1e3 * v / m.nt_per_step)) for i, v in enumerate(b)]
            ev += [(t0 + it.duration, "pulse", 0), (t0 + it.duration, "gain", 0)]
        elif isinstance(it, Lobe):
            ramp = it.ramp - m.grad_step if fault == "ramp rounded down" else it.ramp
            g = -it.g if fault == "one lobe reversed" and it.axis == "read" and it.g < 0 else it.g
            axis = {"phase": "read", "read": "phase"}.get(it.axis, it.axis) if fault == "two axes exchanged" else it.axis
            n = round(ramp / m.grad_step)
            up = [(i + .5) / n for i in range(n)]
            values = [g * u for u in up] + [g] + [g * u for u in reversed(up)] + [0.0]
            times = [i * m.grad_step for i in range(n)] + [ramp] + [ramp + it.flat + i * m.grad_step for i in range(n)] + [2 * ramp + it.flat]
            ev += [(it.start + sign * m.delay_grad + t, axis, round(v / per[axis] / m.amps * FULL)) for t, v in zip(times, values)]
        else:
            ev += [(it.start, "receive", 1), (it.start + it.duration, "receive", 0)]
    ev.append((max(e[0] for e in ev), "end", 0))
    zero = min(e[0] for e in ev)
    ev = sorted(((t - zero, o, v) for t, o, v in ev), key=lambda e: e[0])
    if fault == "waits rounded":                    # to whole microseconds, one after the other
        out, last, now = [], 0.0, 0
        for t, o, v in ev:
            now += math.floor(t - last)
            last = t
            out.append((round(now / m.tick), o, v))
        return out
    return [(round(t / m.tick), o, v) for t, o, v in ev]


def replay(table, m=Machine()):
    """What the body would get: played with the numbers of the machine. No function of compile_row is used here."""
    t = {o: ([], []) for o in ("gain", "pulse", "slice", "phase", "read", "receive", "end")}
    for tick, o, v in table:
        t[o][0].append(tick * m.tick)
        t[o][1].append(v)
    out = {}
    for o, (a, v) in t.items():
        a, v = np.array(a), np.array(v, float)
        if o == "pulse":
            a, v = a + m.delay_rf, v * m.nt_per_step * 1e-3
        elif o in m.per_amp:
            a, v = a + m.delay_grad, v / FULL * m.amps * m.per_amp[o]
        out[o] = (a, v)
    return out


def area(wave, start, stop):
    """Integral of a held staircase between two instants."""
    t, v = wave
    if not len(t):
        return 0.0
    edges = np.r_[t, max(t[-1], stop) + 1]
    a, b = np.clip(edges[:-1], start, stop), np.clip(edges[1:], start, stop)
    return float(np.sum(v * (b - a)))


def judge(table, k_phase, m=Machine()):
    """Physical results of the played table: angle, centre of the pulse in the slice gradient, k at the echo."""
    w = replay(table, m)
    tp, _ = w["pulse"]
    end = tp[-1]
    turn = area(w["pulse"], tp[0], end) * GBAR * 1e-6 * 360
    centre = (tp[0] + end) / 2
    ts, g = w["slice"]
    top = np.flatnonzero(np.isclose(g, g.max(), rtol=1e-4))
    r_on, r_off = w["receive"][0]
    echo = (r_on + r_off) / 2
    k = {a: GBAR * 1e-3 * area(w[a], centre, echo) for a in ("slice", "phase", "read")}
    return {"angle": turn, "pulse off centre": centre - (ts[top[0]] + ts[top[-1] + 1]) / 2, "k_slice": k["slice"], "k_phase": k["phase"] - k_phase,
            "k_read": k["read"], "echo time": echo - centre}


ALLOWED = {"angle": .5, "pulse off centre": 1.0, "k_slice": 1.0, "k_phase": 1.0, "k_read": 1.0, "echo time": 1.0}


def differs(table, k_phase, m=Machine()):
    want = {"angle": 90.0, "echo time": 6000.0}
    return [n for n, v in judge(table, k_phase, m).items() if abs(v - want.get(n, 0)) > ALLOWED[n]]


def limits(table, m):
    """Every limit that is broken by the finished table (empty list: none of THESE limits is broken)."""
    bad, held, on = [], {}, None
    if len(table) > m.memory_rows:
        bad.append("memory")
    if any(a[0] > b[0] for a, b in zip(table, table[1:])):
        bad.append("order")
    for tick, output, n in table:
        if abs(n) > FULL:
            bad.append(f"{output}: number too large")
        if output in m.per_amp:
            g, g0 = n / FULL * m.amps * m.per_amp[output], held.get(output, 0.0)
            if abs(g) > 1.0005 * m.g_max:
                bad.append(f"{output}: gradient")
            if g0 * g != 0 and 1000 * abs(g - g0) / m.grad_step > 1.005 * m.slew:      # steps between two values of a ramp
                bad.append(f"{output}: slew")
            held[output] = g
        if output == "gain":
            if n and on is None:
                on = tick
            if not n:
                if on is not None and (tick - on) * m.tick > m.pulse_limit:
                    bad.append("pulse too long")
                on = None
    if on is not None:
        bad.append("gain left on")
    if not table or table[-1][1] != "end":
        bad.append("no end row")
    return sorted(set(bad))


def rotate(g, degree):
    a = math.radians(degree)
    return math.cos(a) * g[0] - math.sin(a) * g[1], math.sin(a) * g[0] + math.cos(a) * g[1]


def store(pairs, every):
    """Gradient amplifier of the 3 T design, axis y, pair of pulses of chapter 31, one pair each `every` seconds.
    Voltage of the bank (V) at the end of the last ramp of each pair, and the mean heat (kW) that the supply must feed."""
    c, full = read("ch31", "clinical_amplifier_bank"), read("ch31", "clinical_amplifier_bank_energy")
    supply = read("ch31", "clinical_amplifier_supply")
    drawn, pair = read("ch31", "clinical_amplifier_pair_draw"), read("ch31", "clinical_amplifier_pair_heat")      # J
    energy = full
    out = []
    for _ in range(pairs):
        out.append(math.sqrt(2 * max(energy - drawn, 0) / c))
        energy = min(full, energy - pair + supply * every)
    return out, pair / every / 1e3


def main():
    from bookdata import write_output
    m = Machine()
    row = bench_row(250.0, m)
    tab = compile_row(row, m)
    out = [f"ramp 0 to 10 mT/m at 30 T/m/s: {1e4 / 30:.1f} us, on steps of 10 us {ramp_time(10, 30, 10):.0f}; at 330 us the slew is {10e3 / 330:.2f}",
           f"peak B1 for 90 degrees with this form: {angle_to_peak(90):.3f} uT"]
    for n90 in (19600, 22000):
        c = 1e3 * 250 / GBAR / .3 / n90             # nT per step; block pulse of 300 us
        out.append(f"   object with N90 = {n90}: 90 degree in 300 us = {250 / GBAR / .3:.3f} uT; one step = {c:.4f} nT; peak number of the slice pulse {1e3 * angle_to_peak(90) / c:.0f}")
    out.append(f"10 mT/m on the slice axis: {10 / .71:.3f} A = number {round(10 / .71 / 15 * FULL)}; one step {1e3 * 15 / FULL * .71:.3f} uT/m")
    out += ["   " + str(it) for it in row]
    out.append(f"table: {len(tab)} rows, {tab[-1][0]} ticks = {tab[-1][0] * m.tick:.1f} us, {16 * len(tab) / 1e3:.1f} kB; limits broken: {limits(tab, m)}")
    names = {}
    for t, o, v in tab:
        names.setdefault(o, []).append((t, v))
    for o, v in names.items():
        out.append(f"   {o:8s} {len(v):5d} rows, first {v[0]}, largest {max(v, key=lambda x: abs(x[1]))}, last {v[-1]}")
    for n, v in judge(tab, 250.0, m).items():
        out.append(f"played back: {n:18s} {v:10.4f}")
    out.append("built-in mistakes, what the limits say, what playing back says:")
    for f in ("ramp rounded down", "one lobe reversed", "two axes exchanged", "delay added", "waits rounded"):
        t = compile_row(row, m, f)
        out.append(f"   {f:20s} limits {limits(t, m)}; played back {differs(t, 250.0, m)}")
    half = replace(m, nt_per_step=2 * m.nt_per_step)
    t = compile_row(row, half)
    out.append(f"   calibration number 11000 for 22000: limits {limits(t, half)}; played back with the same number {differs(t, 250.0, half)}; with the true number {judge(t, 250.0, m)['angle']:.2f} degree")
    wrong = replace(m, nt_per_step=m.nt_per_step * 22000 / 6000)      # the calibration number is 6000 where 22000 is right
    t = compile_row(row, wrong)
    out.append(f"   calibration number 6000 for 22000: limits {limits(t, wrong)}; played back with the same number {differs(t, 250.0, wrong)}; "
               f"peak number with the true scale of the object {1e3 * angle_to_peak(90) / (1e6 * 250 / GBAR / 300 / 6000 * 1e0):.0f}; with the true number the angle is {judge(t, 250.0, m)['angle']:.2f} degree")
    a = rotate((8, 8), 45)
    out.append(f"two gradients of 8 mT/m turned by 45 degrees: {a[0]:.2f} and {a[1]:.2f} mT/m")
    out.append(f"ramp of 200 us to 10 mT/m: {10e3 / 200:.0f} T/m/s")
    for every in (.8, .6, .4, .3):
        v, heat = store(4, every)
        out.append(f"pair each {1e3 * every:.0f} ms: bank at the end of the last ramp {', '.join(f'{x:.0f}' for x in v)} V, needed {read('ch31', 'clinical_amplifier_voltage_needed')['y']:.0f}; "
                   f"mean heat {heat:.1f} kW, supply {read('ch31', 'clinical_amplifier_supply') / 1e3:.0f} kW")
    out.append(f"usable energy of the full bank {read('ch31', 'clinical_amplifier_bank_usable'):.0f} J, one pair draws {read('ch31', 'clinical_amplifier_pair_draw'):.0f} J")
    write_output(__file__, "a_compiler", out)


if __name__ == "__main__":
    main()
