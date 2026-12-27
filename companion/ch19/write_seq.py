"""Chapter 19: write the spin-echo sequence of the bench machine with PyPulseq.

    python companion/ch19/write_seq.py                 # both files of the chapter, into expected/
    python companion/ch19/write_seq.py --te 6          # try another TE (ms); a file is written only if it fits

Needs pypulseq 1.5 (pip install pypulseq). The rest of the chapter runs without it.
"""
from __future__ import annotations

import argparse
import math
import os

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
N, FOV, DWELL = 64, 0.128, 20e-6
TURNS = 2                       # turns of phase across one pixel, by each crusher and at the end of TR
DUMMIES = 16


# [start: limits]
def machine():
    import pypulseq as pp
    return pp.Opts(max_grad=10, grad_unit="mT/m", max_slew=30, slew_unit="T/m/s",
                   rf_dead_time=100e-6, rf_ringdown_time=100e-6, adc_dead_time=10e-6,
                   gamma=42.577e6, B0=0.05)
# [end: limits]


# [start: events]
def events(hw, n, dk):
    import pypulseq as pp
    rf90 = pp.make_block_pulse(math.pi / 2, duration=0.3e-3, system=hw,
                               delay=hw.rf_dead_time, use="excitation")
    rf180 = pp.make_block_pulse(math.pi, duration=0.6e-3, system=hw,
                                delay=hw.rf_dead_time, use="refocusing")
    gx = pp.make_trapezoid("x", flat_area=n * dk, flat_time=n * DWELL, system=hw)
    adc = pp.make_adc(n, duration=n * DWELL, delay=gx.rise_time, system=hw)
    return rf90, rf180, gx, adc
# [end: events]


# [start: loop]
def add_lines(seq, hw, parts, steps, t1, dummies, increment):
    import pypulseq as pp
    rf90, before, rf180, after, gx, adc, spoil, rest = parts
    phase = 0.0
    for i in range(-dummies, len(steps)):
        rf90.phase_offset, rf180.phase_offset = phase, phase + math.pi / 2
        adc.phase_offset = phase
        ky = steps[max(i, 0)]
        gy = pp.make_trapezoid("y", area=-ky, duration=t1, system=hw)
        back = pp.make_trapezoid("y", area=-ky, duration=3e-3, system=hw)
        seq.add_block(rf90)
        seq.add_block(before, gy)
        seq.add_block(rf180)
        seq.add_block(after)
        seq.add_block(gx, adc) if i >= 0 else seq.add_block(gx)
        seq.add_block(spoil, back)
        seq.add_block(rest)
        phase += math.radians(increment) * (i + dummies + 1)
        phase %= 2 * math.pi
# [end: loop]


def raster(t, unit=10e-6):
    return round(t / unit) * unit


def build(te=10e-3, tr=300e-3, increment=0.0, n=N, dummies=DUMMIES, round_times=True, half_prephase=False):
    import pypulseq as pp
    hw = machine()
    fix = raster if round_times else (lambda t: t)
    seq = pp.Sequence(hw)
    dk = 1 / FOV
    turn = TURNS * n * dk                                         # area for TURNS turns across a pixel, 1/m
    rf90, rf180, gx, adc = events(hw, n, dk)
    half = gx.area / 2
    t1 = fix(te / 2 - (rf90.shape_dur / 2 + hw.rf_ringdown_time) - (hw.rf_dead_time + rf180.shape_dur / 2))
    t2 = fix(te / 2 - (rf180.shape_dur / 2 + hw.rf_ringdown_time) - pp.calc_duration(gx) / 2)
    before = pp.make_trapezoid("x", area=turn + (0.5 * n * dk if not half_prephase else 0), duration=t1, system=hw)
    after = pp.make_trapezoid("x", area=turn + 0.5 * n * dk - half, duration=t2, system=hw)
    spoil = pp.make_trapezoid("x", area=turn - half, duration=3e-3, system=hw)
    steps = (np.arange(n) - n // 2) * dk
    used = sum(pp.calc_duration(e) for e in (rf90, before, rf180, after, gx, spoil))
    rest = pp.make_delay(fix(tr - used))
    add_lines(seq, hw, (rf90, before, rf180, after, gx, adc, spoil, rest), steps, t1, dummies, increment)
    seq.set_definition("FOV", [FOV, FOV, 0.1])
    seq.set_definition("Name", "bench_se")
    seq.set_definition("TE", te)
    seq.set_definition("TR", tr)
    return seq


def report(seq):
    """What the library itself says about the sequence."""
    ok, errors = seq.check_timing()
    k = seq.calculate_kspace(output_as_dict=True)
    kadc, t_exc, t_adc = k["k_traj_adc"], k["t_excitation"], k["t_adc"]
    rows = kadc.shape[1] // N
    centre = kadc[0].reshape(rows, N)
    echo = [np.interp(0, centre[r], t_adc.reshape(rows, N)[r]) for r in (0, rows - 1)]
    te = echo[0] - max(t for t in t_exc if t < echo[0])
    return {"ok": ok, "errors": errors, "te": te, "duration": seq.duration()[0], "blocks": seq.duration()[1],
            "kx": (kadc[0].min(), kadc[0].max()), "ky": (kadc[1].min(), kadc[1].max()),
            "step": np.diff(np.unique(np.round(kadc[1], 4))).max(), "tr": np.diff(t_exc).max()}


def main():
    try:
        import pypulseq as pp
    except ModuleNotFoundError:
        raise SystemExit("PyPulseq is missing. Install it with\n    pip install pypulseq==1.5.0.post2\n"
                         "The simulator (lab.py) and the two stored files work without it.")
    from importlib.metadata import version
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("--te", type=float)
    a.add_argument("--tr", type=float, default=300)
    a.add_argument("--increment", type=float, default=0)
    a.add_argument("--out", default="mine.seq")
    a = a.parse_args()
    if a.te:
        try:
            seq = build(a.te / 1e3, a.tr / 1e3, a.increment)
        except (ValueError, AssertionError) as e:
            raise SystemExit(f"does not fit into this machine: {e}")
        print(report(seq))
        return seq.write(a.out)
    lines = [f"pypulseq {version('pypulseq')}"]
    hw = machine()
    lines.append(f"limits inside the library: {hw.max_grad:.0f} Hz/m, {hw.max_slew:.4g} Hz/m/s")
    for name, inc in (("bench_se", 0.0), ("bench_se_phase", 117.0)):
        seq = build(increment=inc)
        r = report(seq)
        seq.write(os.path.join(HERE, "expected", name + ".seq"))
        g = seq.waveforms()
        peak = [np.abs(w[1]).max() if w.size else 0 for w in g[:3]]
        slew = [np.abs(np.diff(w[1]) / np.diff(w[0])).max() if w.size else 0 for w in g[:3]]
        lines += [f"{name}: timing ok {r['ok']}, {r['blocks']} blocks, {r['duration']:.2f} s, TE {1e3 * r['te']:.3f} ms, TR {1e3 * r['tr']:.3f} ms",
                  f"  kx {r['kx'][0]:.2f} to {r['kx'][1]:.2f}, ky {r['ky'][0]:.2f} to {r['ky'][1]:.2f} per m, step {r['step']:.4f}",
                  f"  peak gradient x {peak[0] / 42577:.2f}, y {peak[1] / 42577:.2f} mT/m; slew x {slew[0] / 42.577e6:.1f}, y {slew[1] / 42.577e6:.1f} T/m/s",
                  f"  peak B1 {max(e.signal.__abs__().max() for e in (seq.get_block(1).rf, seq.get_block(3).rf)):.1f} Hz"]
    bad = build(te=10.005e-3, round_times=False)
    ok, errors = bad.check_timing()
    kinds = sorted({(e.event, e.error_type) for e in errors})
    lines.append(f"TE 10.005 ms without rounding: ok {ok}, {len(errors)} errors, {kinds}")
    r = report(build(half_prephase=True))
    lines.append(f"wrong first gradient (prephasing part forgotten): timing ok {r['ok']}, kx {r['kx'][0]:.1f} to {r['kx'][1]:.1f}")
    for te in (9, 8, 7, 6.5, 6, 5.5, 5):
        try:
            build(te=te / 1e3)
            lines.append(f"TE {te} ms fits")
        except Exception as e:
            lines.append(f"TE {te} ms: {type(e).__name__}: {str(e)[:110]}")
            break
    import sys
    sys.path.insert(0, os.path.dirname(HERE))
    from bookdata import write_output
    write_output(__file__, "b_file", lines)


if __name__ == "__main__":
    main()
