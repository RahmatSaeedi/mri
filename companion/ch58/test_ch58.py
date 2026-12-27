"""Printed numbers of chapter 58 against a hand calculation, another route or their owner chapter."""
import itertools
import math

import pytest

from bookdata import read
from ch58 import limits as q
from ch58 import machine as m


def test_story_against_hand():
    # 6.1 W * 5 K/W = 30.5 K; after 2304 s of tau 1350 s: 1 - exp(-1.7067) = 0.8185 -> 24.96 K; 1400e-6 * 24.96 = 3.495 %
    assert m.warming(2304) == pytest.approx(24.96, abs=.02)
    bad = m.sheet(m.FAULTY)
    assert bad["warm"][1] == pytest.approx(10 / 1.03495, abs=2e-3)
    assert bad["warm"][0] == pytest.approx(10, abs=1e-9) and bad["cold"][0] == pytest.approx(10, abs=1e-9)
    assert abs(bad["cold"][1] / 10 - 1) < .006 < abs(bad["warm"][1] / 10 - 1)      # only warm AND outside refuses it
    assert abs(m.sheet(m.GOOD)["warm"][1] / 10 - 1) < .006                         # and the good part passes


def test_image_against_two_points():
    for g, s in ((1.0, 1), (.9662, 1), (.9662, -1)):
        assert m.distance(*m.profile(g, s)) == pytest.approx(m.distance_simple(g, s), abs=1e-4)
    # mean of both polarities: scale only
    assert (m.distance_simple(.9662) + m.distance_simple(.9662, -1)) / 2 == pytest.approx(.16 * .9662)
    assert abs(m.distance_simple(.9662) - .16) > .004 > abs(m.distance_simple(m.sheet(m.GOOD)["warm"][1] / 10) - .16)


def test_budget():
    a = list(q.LIMITS.values())
    assert q.signed_sum(a) == pytest.approx(4.0)
    assert q.root_of_squares(a) == pytest.approx(math.sqrt(2.25 + 2.56 + .25 + .16))
    assert q.share_outside(a, 4) == 0
    assert 1000 * q.shift(15e-6) == pytest.approx(1.5) and .01 * 160 == pytest.approx(q.LIMITS["gradient"])
    k = 4 / q.root_of_squares(a)
    assert .06 < q.share_outside([k * x for x in a], 4) < .10
    # one cause for the two large parts: they form one part of 5.43 mm, uniform; without the small ones 1 - 4 / 5.43 = 0.263
    assert q.share_outside([k * x for x in a], 4, True) == pytest.approx(1 - 4 / (k * 3.1), abs=.01)


def test_coils():
    d, share, ohm = q.coil_series(120, 7)
    assert share.sum() == pytest.approx(1) and len(share) == 96 and ohm.sum() == pytest.approx(4)
    assert d[:, 1].mean() - d[:, 0].mean() == pytest.approx(-1 / 96, abs=.002)
    eff, res = q.decide(d[:, 0], d[:, 1], .0075), q.decide(d[:, 3], d[:, 4], .01)
    assert eff[1] > .3 and res[1] < .1
    assert q.still_faulty(.05, 1, 0) == pytest.approx(.05)


def test_magnet():
    r = q.magnet_test()
    assert r["per_kelvin"] == pytest.approx(399 * .8)
    assert r["aba"] == pytest.approx(-94) and r["two"] == pytest.approx(-158, abs=1)
    assert r["u"] == pytest.approx(20 * math.sqrt(1.5)) and r["accept"] == pytest.approx(251, abs=.6)


def test_transmit():
    assert q.level_ratio(8.12, 1000) == pytest.approx(1, abs=1e-6)
    v = 8.12 / 8.4                                          # by hand
    assert q.output(8.12, 8.4) == pytest.approx(8.12 / (1 + v**6)**(1 / 6))
    assert 1 - q.level_ratio(8.12, 8.4) > .036 > 1 - q.level_ratio(8.12, 16)


def test_rows_and_waiting():
    assert 1 - q.seen(1e-3, 100) == pytest.approx(math.exp(-.1), abs=1e-3)
    assert 1 - q.seen(1e-3, 3000) == pytest.approx(.05, abs=.001)
    tau, start = 4470.0, 3.0                                # direct: 3 K still missing at t = 0
    t = 9000.0
    change = start * (math.exp(-(t - 600) / tau) - math.exp(-t / tau))
    assert q.remaining(change, 600, tau) == pytest.approx(start * math.exp(-t / tau))


def test_owner_values():
    assert read("ch38", "bench_readout_tolerance") == pytest.approx(1.59e-6)
    assert read("ch20", "bench_readout_gradient") == .01 and read("ch16", "bench_stir_scan_time") == 576
    assert read("ch26", "bench_magnet_time_constant") == 4470 and read("ch31", "bench_amplifier_heat_stir") == 6.1
    assert read("ch33", "bench_peak_power_20uT") == .66


def test_examples_and_exercises():
    assert .01 * .002 / .05 / 1200e-6 == pytest.approx(.333, abs=.001)                   # K, one tube, 2 mm
    assert (1 - 1 / 400)**1200 == pytest.approx(.05, abs=.001) and 1200 / 18 * 1.2 == pytest.approx(80, abs=.5)
    rise = (1 / .99 - 1) / m.FAULTY
    t = -m.SINK_R * m.SINK_C * math.log(1 - rise / (m.HEAT * m.SINK_R))
    assert t == pytest.approx(364, abs=2) and m.warming(t) == pytest.approx(rise)
    assert (1 / .99 - 1) / m.warming(m.WARM) == pytest.approx(405e-6, abs=5e-6)
    assert math.degrees(math.acos(-.98)) == pytest.approx(168.5, abs=.05)
    assert 87.3 / 91.0 - 1 == pytest.approx(-.041, abs=.001)
    assert q.aba(12, -75, -4) == -79 and q.aba(0, -40, -60) == -10
    assert q.aba(0, 0, -64) == 32
    assert 7.70 / (2 * 4.02) == pytest.approx(.958, abs=.001)
    assert q.remaining(.9, 600, 1350) == pytest.approx(1.6, abs=.02) and q.remaining(.9, 600, 4470) == pytest.approx(6.3, abs=.05)
    assert 4470 * math.log(30) / 3600 == pytest.approx(4.2, abs=.05)
    assert q.remaining(1, 600, 4470 / 2) == pytest.approx(3.2, abs=.05)
    warm = m.warming(m.WARM)                             # exercise 8: the outside resistor on the heat sink
    i = m.current(10, warm, m.FAULTY)
    assert m.own_monitor(i, warm, m.FAULTY) == pytest.approx(10) and m.own_monitor(i, warm, m.GOOD) == pytest.approx(9.69, abs=.005)


def test_round_two():
    assert read("ch16", "bench_stir_lines") * read("ch16", "bench_stir_averages") == 7680 == 576 / 1.2 * 16
    assert 3000 / 7680 * 576 == pytest.approx(225)
    k = 4 / q.root_of_squares(q.LIMITS.values())
    wide = [k * x for x in q.LIMITS.values()]
    signs = [abs(sum(s * x for s, x in zip(v, wide))) > 4 for v in itertools.product((-1, 1), repeat=4)]
    assert q.share_outside(wide, 4, shape="edge") == pytest.approx(sum(signs) / 16, abs=.005)       # counted by hand: 6 of 16
    assert q.share_outside(wide, 4, shape="peak") < .02
    assert math.hypot(.0015, .0013) == pytest.approx(m.READ_U, abs=5e-5)
    assert q.level_ratio(8.12, 8.4) / .95 == pytest.approx(.955, abs=.002)
    assert 8.124 * 10**.05 == pytest.approx(9.1, abs=.05)
    assert 1000 * m.distance_simple(1 / (1 - .0014 * m.warming(2304))) == pytest.approx(165.3, abs=.1)
    up = [m.distance_simple(m.sheet(m.GOOD)["warm"][1] / 10, s, "y_mm") for s in (1, -1)]
    assert sum(up) / 2 == pytest.approx(.1596, abs=2e-4)
    assert -20 * math.log10(.95) == pytest.approx(.45, abs=.005)                                   # exercise 8
