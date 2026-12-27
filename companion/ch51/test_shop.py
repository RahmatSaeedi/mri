"""Every printed number of the chapter against a hand calculation, another route or its owner chapter."""
import math
import os
import re

import numpy as np
import pytest

from bookdata import read
from ch26 import magnet as M
from ch51 import holders as h
from ch51 import shop as s

HERE = os.path.dirname(os.path.abspath(__file__))


@pytest.fixture(scope="module")
def bench():
    return h.Bench()


def column(n, value):
    t = np.zeros(h.RINGS)
    t[n] = value
    return t[:, None]


def test_numbers_of_other_chapters():
    assert read("ch26", "bench_magnet_rings") == 25 and read("ch26", "bench_magnet_cubes") == 3126
    assert read("ch26", "bench_magnet_cube_side") == 0.012 and M.PITCH == 0.022
    assert read("ch26", "bench_magnet_warmest") == 80 and read("ch26", "bench_magnet_cube_pair_force") == 85
    assert round(read("ch26", "bench_magnet_field_centre") * 1e3) == 50
    assert read("ch26", "bench_magnet_built_homogeneity_20cm") == 3290
    assert read("ch26", "bench_magnet_loose_homogeneity_20cm") == 18300
    assert read("ch08", "copper_skin_depth_bench") * 1e6 == pytest.approx(45.3, abs=.05)
    assert read("ch08", "copper_skin_depth_clinical") * 1e6 == pytest.approx(5.85, abs=.01)
    assert read("ch22", "clinical_homogeneity_45cm") == pytest.approx(9.3, abs=.05)
    text = open(os.path.join(HERE, "..", "ch26", "expected", "e_tolerance.txt"), encoding="utf-8").read()
    assert re.search(r"place 0\.1 mm.*\s660\s", text) and re.search(r"0\.10 degree\s+1967", text)


def test_chain_by_counting():
    c = s.coins()
    assert [c.count(v) for v in (-.3, -.1, .1, .3)] == [1, 3, 3, 1]
    assert math.sqrt(np.mean(np.square(c))) == pytest.approx(.1 * math.sqrt(3))
    common, spread, worst = s.chain(np.ones(25), .098, .1, .25)
    assert (common, spread, worst) == pytest.approx((2.45, .5, 6.25))
    v = s.simulated_length(25, 0, .1)
    assert v.std() == pytest.approx(.5, rel=.01) and np.mean(abs(v) > 1) == pytest.approx(.0455, abs=.003)


def test_place_of_the_rings():
    e = h.positions(column(12, .1))[:, 0]                        # middle holder thicker: both sides move by half of it
    assert e[12] == 0 and e[13] == pytest.approx(.05) and e[0] == pytest.approx(-.05)
    e = h.positions(np.full((25, 1), .1))[:, 0]
    assert e[-1] == pytest.approx(1.2) and np.allclose(np.diff(e), .1)


def test_ring_response_against_moved_dipoles(bench):
    """Second route: the cubes are really moved and the whole field is summed again."""
    t = np.full((25, 1), 1e-4)
    g, e = bench.g, h.positions(t)[:, 0]
    move = np.stack([e[bench.number], 0 * e[bench.number], 0 * e[bench.number]], axis=1)
    again = g.f0 + (g.unit(g.c + move, g.b) - g.unit(g.c, g.b)).sum(axis=1)
    assert float(h.ppm(again)) == pytest.approx(float(bench.ppm(t)[0]), rel=.02)


def test_two_sets(bench):
    rng = np.random.default_rng(51)
    a, b = h.scattered(rng, 2000), h.alike(rng, 2000)
    for v in (a, b):
        assert np.sqrt((v**2).mean(axis=0)) == pytest.approx(1e-4)
    (ta, qa), (tb, qb) = h.example(bench, a), h.example(bench, b)
    assert max(abs(ta).max(), abs(tb).max()) <= .25e-3
    assert 1e3 * ta.sum() == pytest.approx(-.01, abs=.001) and 1e3 * tb.sum() == pytest.approx(2.47, abs=.001)
    assert np.median(qa) == pytest.approx(1682, abs=1) and np.median(qb) == pytest.approx(568, abs=1)
    assert float(bench.ppm(ta[:, None])[0]) == pytest.approx(1688, abs=1)
    assert float(bench.ppm(tb[:, None])[0]) == pytest.approx(567, abs=1)
    assert np.mean(qa < qb) < .02
    half = np.where(np.arange(25) < 12, 1e-4, -1e-4)
    half[12] = 0
    assert float(bench.ppm(half[:, None])[0]) == pytest.approx(5164, abs=5)


def test_signs(bench):
    v = h.axis_sensitivity()
    common, rss, worst = s.chain(v, 1, 1, 1)
    assert (common, rss, worst) == pytest.approx((132, 663, 2768), abs=1)
    assert v[:12].sum() + v[12] + v[13:].sum() == pytest.approx(common)
    # one ring by the closed formula: derivative of the axis field of a ring is odd about its own plane
    assert h.ring_on_axis(.03, .163, 54) == pytest.approx(h.ring_on_axis(-.03, .163, 54))
    assert h.ring_on_axis(0, .163, 54) == pytest.approx(1.5 * 54 * M.BR * .012**3 / (4 * math.pi * .163**3))


def test_one_cube_by_hand():
    share = 2 * 1.35 * .012**3 / (4 * math.pi * .163**3)
    assert share * 1e6 == pytest.approx(86, abs=.5)
    exact = share * ((.163 / .1629)**3 - 1) / .05
    assert exact * 1e6 == pytest.approx(3.2, abs=.1)
    assert (163 / 63)**3 == pytest.approx(17.3, abs=.05)
    assert 3 * .05 / 12 == pytest.approx(.0125)


def test_zone_fit_corner():
    d, ratio = s.zone(.1)
    assert d == pytest.approx(.2828, abs=1e-4) and ratio == pytest.approx(math.pi / 2)
    for r in (.5, 1.5, 3):                                       # the corner lies on the arc
        q = s.corner_offset(r)
        assert math.hypot(r - q, r - q) == pytest.approx(r)
    assert math.degrees(.22 / 12) == pytest.approx(1.05, abs=.005)


def test_printer():
    k, c, pocket = s.printer(((200.0, 199.35), (20.0, 20.01)), (12.20, 12.06))
    assert 200 * k + c == pytest.approx(199.35) and 20 * k + c == pytest.approx(20.01)
    assert pocket == pytest.approx(12.07, abs=.005)
    assert k * s.file_size(200, k, c) + c == pytest.approx(200)
    assert k * s.file_size(12.12, k, c, True) - c == pytest.approx(12.12)
    assert s.printed_height(.3, .2, 22) == pytest.approx((21.9, 22.1))
    assert s.printed_height(.2, .2, 22) == pytest.approx((22.0,))


def test_measuring():
    rng = np.random.default_rng(0)
    x, e = rng.normal(0, .5, 2_000_000), rng.uniform(-.25, .25, 2_000_000)
    reject, accept, bad = s.judged_wrong(.25)
    good, passed = abs(x) <= 1, abs(x + e) <= 1
    assert np.mean(good & ~passed) == pytest.approx(reject, abs=4e-4)
    assert np.mean(~good & passed) == pytest.approx(accept, abs=4e-4)
    assert bad == pytest.approx(math.erfc(2 / math.sqrt(2)), abs=4e-4)
    assert 300 * 10 * s.aluminium_expansion() == pytest.approx(.068, abs=.0005)


def test_capability_and_roughness():
    cp, cpk, out = s.capability(.25, 0, .25 / 3)
    assert (cp, cpk) == pytest.approx((1, 1)) and out == pytest.approx(2700, abs=1)
    assert s.capability(.25, .098, .02)[:2] == pytest.approx((4.17, 2.53), abs=.005)
    assert s.rough_copper(2, 5.847) == pytest.approx(1.103, abs=.001) and s.rough_copper(1e9, 1) == pytest.approx(2)


def test_image():
    b0 = read("ch26", "bench_magnet_field_centre")
    assert 1690e-6 * b0 / .010 * 1e3 == pytest.approx(8.4, abs=.05)
    assert 570e-6 * b0 / .010 * 1e3 == pytest.approx(2.8, abs=.05)


def test_examples_and_exercises():
    assert 25 * .012 + 2 * .02 * 5 == pytest.approx(.5)
    assert s.file_size(2.40, .9963, .083, True) == pytest.approx(2.49, abs=.005)
    assert s.file_size(230, .9963, .083) == pytest.approx(230.77, abs=.02)
    assert 3126 * s.judged_wrong(.4)[0] == pytest.approx(116, abs=2)
    c = s.coins(.1, 4)
    assert [c.count(v) for v in (-.4, -.2, 0, .2, .4)] == [1, 4, 6, 4, 1] and math.sqrt(np.mean(np.square(c))) == pytest.approx(.2)
    assert math.sqrt(.1**2 + .15**2 + .05**2 + .2**2) == pytest.approx(.274, abs=.001)
    assert math.hypot(.4, .3) == pytest.approx(.5)
    assert 1 / math.sqrt(2 * 24) == pytest.approx(.144, abs=.001)
    assert math.pi / (2 * math.sqrt(2)) == pytest.approx(1.11, abs=.001)


def test_alternating_holders(bench):
    t = 1e-4 * np.where(np.arange(25) % 2 == 0, 1.0, -1.0)
    assert np.allclose(h.positions(t[:, None]), 0)               # half of two neighbours is the nominal pitch
    assert float(bench.ppm(t[:, None])[0]) == pytest.approx(float(h.ppm(bench.f0)))


def test_play_of_the_rods_against_moved_dipoles(bench):
    """The rings are really moved across the bore, for the case of the median and for the common side."""
    g = bench.g
    across = [np.stack([g.by_place[i][:, bench.number == k].sum(axis=1) for k in range(25)], axis=1) for i in (1, 2)]
    linear, moved = [], []
    y, z = h.rod_play(np.random.default_rng(12), 2000)
    assert np.hypot(y, z).min() >= 1e-4 - 1e-9 and np.hypot(y, z).max() <= 2e-4 + 1e-9
    assert np.median(h.ppm(g.f0[:, None] + across[0] @ y + across[1] @ z)) == pytest.approx(1021, abs=1)
    for j in range(30):
        linear.append(float(h.ppm(g.f0 + across[0] @ y[:, j] + across[1] @ z[:, j])))
        move = np.stack([0 * y[bench.number, j], y[bench.number, j], z[bench.number, j]], axis=1)
        moved.append(float(h.ppm(g.f0 + (g.unit(g.c + move, g.b) - g.unit(g.c, g.b)).sum(axis=1))))
    assert np.array(moved) == pytest.approx(np.array(linear), rel=.03)
    y, z = h.rod_play(np.random.default_rng(1), 500, same_side=True)
    assert np.median(h.ppm(g.f0[:, None] + across[0] @ y + across[1] @ z)) == pytest.approx(287, abs=3)
    assert 10.2 - .1 == pytest.approx(10.1) and 10.2 - .28 < 10 <= 10.2 - .2 + 1e-9


def test_round_two(bench):
    for k, point, centre in ((-2, -129, -329), (7, -320, -99)):
        assert h.axis_split(k) == pytest.approx((point, centre), abs=1)
    k, c, _ = s.printer(((200.0, 199.35), (20.0, 20.01)), (12.20, 12.06))
    assert round(k, 5) == .99633 and k * 22.1 == pytest.approx(22.02, abs=.005)
    assert 2 * .02 / math.sqrt(10) > .012 and 3 * .03 / 25 == pytest.approx(.0036)
    ramp = np.linspace(-1, 1, 25)
    ramp *= 1e-4 / np.sqrt((ramp**2).mean())
    assert abs(ramp.sum()) < 1e-12 and float(bench.ppm(ramp[:, None])[0]) == pytest.approx(4014, abs=5)
    half = np.where(np.arange(25) < 12, 1e-4, -1e-4)
    half[12] = 0
    assert float(h.ppm(bench.without_orders(bench.field(half[:, None]), 1))[0]) == pytest.approx(1256, abs=3)
    assert s.judged_wrong(.2)[:2] == pytest.approx((.014, .008), abs=5e-4)
    text = open(os.path.join(HERE, "expected", "g_full_magnet.txt"), encoding="utf-8").read()
    assert "32 % of all random" in text
