"""Chapter 42: the author's side. Writes the two sequence files of the chapter with PyPulseq 1.5.0.post2.

    train.seq    five slices, eight echoes for each excitation, 64 lines
    single.seq   the same slices, one echo for each excitation, 64 lines

Needs pypulseq (pip install pypulseq==1.5.0.post2, in a virtual environment). All the other programs of the
chapter read the finished files and need only numpy.
"""
from __future__ import annotations

import math
import os

HERE = os.path.dirname(os.path.abspath(__file__))
SLICES = (0.0, 5.0, 10.0, 15.0, 20.0)               # mm from the centre
LINES, ECHOES, FOV, SPACING, TR = 64, 8, 0.128, 10e-3, 1.0


def build(echoes=ECHOES, shots=LINES // ECHOES, compensate=True, tr=TR):
    import numpy as np
    import pypulseq as pp

    # [start: system]
    system = pp.Opts(max_grad=10, grad_unit="mT/m",
                     max_slew=30, slew_unit="T/m/s",
                     rf_dead_time=30e-6, rf_ringdown_time=130e-6,
                     gamma=42.57748e6)
    seq = pp.Sequence(system)
    # [end: system]
    def pulse(degree, duration, thick, use):
        return pp.make_sinc_pulse(math.radians(degree), duration=duration, slice_thickness=thick, time_bw_product=4,
                                  apodization=0.5, use=use, return_gz=True, system=system)
    p90, g90, _ = pulse(90, 1.88e-3, 5e-3, "excitation")
    p180, g180, _ = pulse(180, 3e-3, 7.5e-3, "refocusing")
    gx = pp.make_trapezoid("x", flat_area=LINES / FOV, flat_time=1.28e-3, system=system)
    adc = pp.make_adc(LINES, duration=1.28e-3, delay=gx.rise_time, system=system)

    def grid(t):
        return round(t * 1e5) / 1e5
    crush = 600.0                                   # 1/m on each side of a refocusing pulse
    gap1 = grid(SPACING / 2 - 0.94e-3 - g90.fall_time - 1.5e-3 - g180.rise_time)
    gap2 = grid(SPACING / 2 - 1.5e-3 - g180.fall_time - gx.rise_time - 0.64e-3)
    first = pp.make_trapezoid("z", area=crush - 10e-3 * 42.57748e6 * (0.94e-3 + g90.fall_time / 2), duration=gap1, system=system)
    first_x = pp.make_trapezoid("x", area=gx.area / 2, duration=gap1, system=system)
    side = pp.make_trapezoid("z", area=crush, duration=gap2, system=system)
    for z in SLICES:
        # [start: slice]
        for rf, gz, phase in ((p90, g90, math.pi / 2), (p180, g180, 0.0)):
            rf.freq_offset = gz.amplitude * z * 1e-3               # Hz
            rf.phase_offset = phase
            if compensate:                       # the angle counts from the start
                rf.phase_offset -= 2 * math.pi * rf.freq_offset * rf.center
        # [end: slice]
        for shot in range(shots):
            seq.add_block(p90, g90)
            seq.add_block(first, first_x)
            for e in range(echoes):
                ky = (e * (LINES // ECHOES) + shot - LINES // 2) / FOV
                gy = pp.make_trapezoid("y", area=ky, duration=gap2, system=system)
                back = pp.make_trapezoid("y", area=-ky, duration=gap2, system=system)
                seq.add_block(p180, g180)
                seq.add_block(side, gy)
                seq.add_block(gx, adc)
                seq.add_block(side, back)
            seq.add_block(pp.make_delay(grid(tr - sum(list(seq.block_durations.values())[-(2 + 4 * echoes):]))))
    ok, report = seq.check_timing()
    if not ok:
        raise ValueError(str(report))
    seq.set_definition("FOV", [FOV, FOV, 0.03])
    seq.set_definition("Name", "train" if echoes > 1 else "single")
    return seq


def main():
    for name, seq in (("train", build()), ("single", build(echoes=1, shots=LINES))):
        seq.write(os.path.join(HERE, "expected", name + ".seq"))
        print(name, len(seq.block_events), "blocks", seq.duration()[0], "s")


if __name__ == "__main__":
    main()
