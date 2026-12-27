"""Chapter 38: every result by a second route."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import console as c  # noqa: E402


def test_tolerance_by_hand():
    assert abs(c.tolerance(1e4) - 1.59e-6) < 1e-8
    assert abs(c.tolerance(127.732435e6) - 0.1246e-9) < 1e-12


def test_random_phase_energy():
    rng = np.random.default_rng(1)
    z = np.exp(1j * rng.normal(0, .3, 400000))
    assert abs((1 - abs(z.mean()) ** 2) - c.spread(.3)) < 2e-3
    got = np.mean([c.misplaced(np.exp(1j * rng.normal(0, .1, c.N))) for _ in range(200)])
    assert .004 < got < c.spread(.1)


def test_disc_samples_against_sum_over_points():
    h = 5e-4
    g = np.arange(-.064, .064, h) + h / 2
    x, y = np.meshgrid(g, g)
    rho = np.zeros_like(x)
    for a, b, r, v in c.SHAPE:
        rho += v * (np.hypot(x - a / 1e3, y - b / 1e3) < r / 1e3)
    s = c.rows_of_kspace()
    for iy, ix in ((32, 32), (33, 30), (28, 35)):
        kx, ky = (ix - 32) / c.FOV, (iy - 32) / c.FOV
        direct = (rho * np.exp(-2j * np.pi * (kx * x + ky * y))).sum() * h * h
        assert abs(direct - s[iy, ix]) < 3e-3 * abs(s[32, 32])


def test_counted_scan_moves_image():
    a = np.abs(c.image(np.ones(c.N), 4))
    b = np.abs(c.image(c.row_factor(c.OFFSET, np.zeros(c.N)), 4))
    n = len(a)
    turn = lambda p: np.angle((p.sum(1) * np.exp(2j * np.pi * np.arange(n) / n)).sum()) / (2 * np.pi)
    move = (turn(b) - turn(a) + .5) % 1 - .5
    assert abs(move * 128 + 32.3) < .8


def test_two_causes_needed():
    late, zero = c.late("rows_sleep"), np.zeros(c.N)
    assert c.misplaced(c.row_factor(0, late)) < 1e-3
    assert c.misplaced(c.row_factor(c.OFFSET, late)) > .3
    assert c.misplaced(c.row_factor(c.OFFSET, late, oscillator="centre")) < 1e-3
    assert c.misplaced(c.row_factor(c.OFFSET, zero, oscillator="centre")) < 1e-9


def test_phase_rule_from_bloch():
    t, b = c.envelope(c.PULSE)
    base = c.bloch([c.Z], c.G_SLICE, t, c.offset_pulse(b, t, c.OFFSET))[0][0]
    p = c.offset_pulse(b, t + 1e-5, c.OFFSET)                       # oscillator went on for 10 us before this pulse
    got = c.bloch([c.Z], c.G_SLICE, t, p)[0][0]
    assert abs(abs(base) - 1) < .01
    assert abs(math.degrees(np.angle(got / base)) + 30.66) < .1


def test_slice_side_and_mirror():
    t, b = c.envelope(c.PULSE)
    m = abs(c.bloch([c.Z, -c.Z], c.G_SLICE, t, c.offset_pulse(b, t, c.OFFSET))[0])
    assert m[0] > .99 and m[1] < 1e-3
    m = abs(c.bloch([c.Z, -c.Z], c.G_SLICE, t, c.offset_pulse(b, t, c.OFFSET, mirror=.01))[0])
    assert abs(m[1] - math.sin(math.radians(.9))) < 5e-4


def test_stairs_line_from_spectrum():
    f, hold, dt = 24e3, 10e-6, 1e-7
    t = np.arange(0, 1e-3, dt)                                      # whole periods of 1 kHz
    s = np.exp(-2j * np.pi * f * np.floor(t / hold) * hold)
    line = lambda q: abs((s * np.exp(2j * np.pi * q * t)).mean())
    assert abs(line(f - 1e5) / line(f) - 24 / 76) < 1e-3


def test_table_rounds_times():
    ev = [(k * 1e-3 / 3, "gate", k) for k in range(3000)]
    for (now, _, k), (time, _, _) in zip(c.play(c.to_ticks(ev)), ev):
        assert abs(now * c.TICK - time) <= c.TICK / 2 + 1e-12
    wait = round(1e-3 / 3 / c.TICK)
    assert abs(wait * 1000 * c.TICK - 1 / 3 - 2.67e-6) < 1e-8


def test_axis_by_hand():
    send = {n: 1e6 * t for n, _, t in c.row_events()}
    first = min(send.values())
    assert abs(send["pulse starts"] - first - 346.3) < .1
    assert abs(send["pulse starts"] - send["gain on"] - 20) < 1e-6
    assert abs(send["first sample leaves the filters"] - 4567) < .1
    assert abs(send["receiver on"] - 4247) < .1
    names = [n for n, _, _ in c.row_events()]
    assert names.index("gain on") < names.index("pulse starts") < names.index("pulse ends, gain off") < names.index("receiver on")


def test_receiver_on_early_enough():
    """A sum over the filter's window: only samples after 'receiver on' are used for the first wanted number."""
    send = {n: t for n, _, t in c.row_events()}
    assert abs(send["first sample leaves the filters"] - c.FILL - send["receiver on"]) < 1e-7


def test_refocusing_counts_twice():
    m = np.array([np.exp(.7j), 0])                                  # Mxy, Mz
    def turn(axis):                                                 # 180 degree about an axis in the plane
        return np.exp(2j * axis) * np.conj(m[0])
    assert abs(np.angle(turn(.1) / turn(0)) - .2) < 1e-12


def test_steady_drift_is_shear():
    """Two clocks 1 ppm apart: a point at the edge moves by a third of a pixel, one in the centre stays."""
    n = np.arange(64) - 32
    for f, want in ((1e4, .32), (0, 0)):
        row = np.exp(2j * np.pi * f * n * .5e-6)
        big = np.abs(np.fft.ifft(row, 6400))
        k = np.argmax(big)
        k = k - 6400 if k > 3200 else k
        assert abs(abs(k) / 100 - want) < .011


def old_counter(first_wait, bits=8):
    """The old Verilog counter in small: subtract first, compare afterwards."""
    n, steps = first_wait, 0
    while True:
        n = (n - 1) % 2**bits
        steps += 1
        if n == 0:
            return steps


def test_zero_wait_of_old_counter():
    assert old_counter(5) == 5 and old_counter(0) == 2**8
    assert abs(2**32 * 8e-9 - 34.4) < .05


def test_hand_numbers_of_text():
    g = c.GBAR
    f = g * .0094 * .060
    assert abs(f - 24013.6) < 1 and abs(c.tolerance(f) - .66e-6) < 5e-9
    assert abs((g * .010 * .015 * .5) % 1 - .3) < .02
    f9 = g * .008 * .030
    assert abs(f9 - 10219) < 1 and abs(c.spread(2 * math.pi * f9 * 5e-6) - .098) < .002
    assert abs(8515.496 * 1.504381 % 1 - .55) < .01
    assert abs(40 / (.6 * 9490 / 75) - .527) < .001
