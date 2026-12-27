"""Printed numbers of chapter 59 against a hand calculation, another route or the owner chapter."""
import math

import numpy as np
import pytest

from ch59 import machine as m
from ch59 import measures as q


@pytest.fixture(scope="module")
def story():
    return m.story()


def test_sheet_decides_for_b(story):
    a, b = story["A"], story["B"]
    for s in (a, b):
        assert s["ratio"] > 20 and s["edge"] < 3 and s["length"] < 2 and s["ghost"] < 3
    assert a["uniformity"] < 85 < 87.5 < b["uniformity"]
    assert b["ratio"] > 8 * a["ratio"] and b["edge"] < a["edge"] and b["length"] < a["length"] and b["ghost"] < a["ghost"]
    assert a["found"] > .95 and b["found"] < .25
    assert story["map"]["uniformity"] > 87.5 and story["map"]["found"] > .95


def test_ratio_is_signal_over_noise(story):
    # 0.04 of noise in one part; mean brightness of the central square 40 x 40 mm: 1 - 0.36 (2/3) 20^2/50^2 = 0.9616, squares of pixels
    mean = m.coil(m.X, m.Y)[m.CENTRE].mean()
    assert story["A"]["ratio"] == pytest.approx(mean / m.NOISE, rel=.03)
    assert m.NOISE == .04


def test_mean_of_a_disc(story):
    # 9 pixel centres within 3 mm: 0.04/3; package B: far more than one pixel suggests
    assert (m.R < 3.1).sum() == 9 and story["A"]["noise"][1] == pytest.approx(.04 / 3, rel=.12)
    assert story["B"]["noise"][1] > 2.5 * story["B"]["noise"][0] / 3


def test_similar_neighbours_by_hand():
    image = np.ones((21, 21))
    image[9:12, 9:12] = .88                                  # 9 of 81 pixels
    image[:, 17:] = 0                                        # a strong wall, outside the window of the centre
    out = m.alike(image, 9, .25)
    assert out[10, 10] == pytest.approx((72 + 9 * .88) / 81) == pytest.approx(.98667, abs=1e-5)
    assert out[2, 16] == 1 and out[2, 17] == 0               # the wall stays a wall
    assert m.alike(np.where(image == .88, .6, image), 9, .25)[10, 10] == pytest.approx(.6)


def test_limit_from_the_need():
    # depth 0.71 C, scatter of a mean over 9 pixels sigma/3, five times: SNR = 5/(3*0.71*0.12)
    assert 5 / (3 * .71 * m.CONTRAST) == pytest.approx(19.6, abs=.1)


def test_two_pictures_one_ratio():
    t = q.texture(n=100)
    assert t["P"]["ratio"] == pytest.approx(25, rel=.05) and t["Q"]["ratio"] == pytest.approx(25, rel=.05)
    assert math.sqrt((q.SMOOTH ** 2).sum()) == pytest.approx(3 / 8)
    # mean over 3 x 3 of noise smoothed by (1,2,1)/4: weights (1,3,4,3,1)/12 -> 6/12 per direction
    assert t["Q"]["region"][1] == pytest.approx(.04 / .375 * (36 / 144), rel=.05)
    assert t["P"]["found"] > .95 and t["Q"]["found"] < .3


def test_edge_and_bars():
    e = q.edge_numbers()
    assert e[0] < 2 < 2 * e[0] < e[1]
    assert q.bars(2, 0)[1] < .2 and q.bars(2, 1)[1] > .6
    assert min(q.bars(3, s)[1] for s in (0, .5, 1, 1.5)) > .9


def test_geometry_by_hand():
    a, b = q.seen(50, 1), q.seen(-50, 1)
    assert a - b == pytest.approx(102) and a == pytest.approx(53.5) and b == pytest.approx(-48.5)
    assert (q.seen(50, 1) - q.seen(50, -1)) / 2 == pytest.approx(2.5)
    assert 2.5e-3 * q.READ / .05 == pytest.approx(183e-6, rel=.01)


def test_ghost_floor():
    rng = np.random.default_rng(1)
    n = rng.normal(0, .04, (2, 2_000_000))
    assert q.rician_mean(.03, .04) == pytest.approx(np.hypot(.03 + n[0], n[1]).mean(), abs=1e-4)
    assert (np.hypot(.03 + n[0], n[1]) ** 2).mean() - 2 * .04 ** 2 == pytest.approx(.03 ** 2, rel=.05)
    assert q.rician_mean(0, .04) == pytest.approx(.04 * math.sqrt(math.pi / 2))


def test_evenness_of_noise():
    one, area = q.even_reading(1 / 25)
    assert one < 87.5 < area


def test_chances():
    assert q.at_least(9, 20, .25) == pytest.approx(.041, abs=.001) and q.at_least(10, 20, .25) == pytest.approx(.014, abs=.001)
    assert q.any_false_rejection(10, .05) == pytest.approx(1 - .95 ** 10) == pytest.approx(.401, abs=.001)
    assert q.at_least(95, 100, .9) < .06 and q.at_least(95, 100, .98) > .94


def test_fair_comparison():
    assert q.fair(66, 45, 5, 20, 4) == pytest.approx(66 * 20 / 45 * math.sqrt(.8)) == pytest.approx(26.2, abs=.1)


def test_better_than_the_data_allow():
    a, b, before, after = m.edge_without_noise()
    assert b < 1.3 < 1.7 < a                                 # sharper without noise too: the half-bright pixel is pulled aside
    i = int(np.argmin(abs(before - .32)))
    assert before[i] - after[i] > .1


def test_ratio_proves_nothing_either_way():
    f = m.filters(n=30)
    assert f["variation 0.04"][0] > 150 and f["variation 0.04"][3] > .9          # high ratio, disc kept
    assert f["B, step 0.25"][0] > 150 and f["B, step 0.25"][3] < .3              # high ratio, disc lost


def test_total_variation_by_hand():
    # one step of height 1 between two wide halves: both halves move by weight/(number of rows of pixels beside the step)
    x = np.zeros((8, 16))
    x[:, 8:] = 1
    y = m.least_variation(x, .4, 3000)
    assert y[:, 0].mean() == pytest.approx(.4 / 8, abs=.004) and y[:, -1].mean() == pytest.approx(1 - .4 / 8, abs=.004)
