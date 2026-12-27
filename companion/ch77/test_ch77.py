"""Chapter 77: sums by hand, a second route for every formula, the printed claims."""
import math
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import claims as c  # noqa: E402


def test_interval_solves_its_own_equation():
    for k, n in ((115, 125), (23, 31), (36, 79), (28, 30), (70, 75)):
        for limit in c.wilson(k, n):
            assert abs(k / n - limit) == pytest.approx(c.Z * math.sqrt(limit * (1 - limit) / n))


def test_nothing_seen():
    for n in (4, 20, 240):
        assert (1 - c.none_in(n)) ** n == pytest.approx(0.05)
    assert c.none_in(20) == pytest.approx(0.139, abs=5e-4)
    assert c.none_in(300) == pytest.approx(3 / 300, rel=0.01)


def test_time_for_equal_voxel():
    assert c.equal_time(6.25) == pytest.approx((0.5 * 0.5 / (0.2 * 0.2)) ** 2) == pytest.approx(39.06, abs=.01)
    assert 2.7 < 39.06 * 257 / 3600 < 2.9


def test_temporal_ratio_by_simulation():
    rng = np.random.default_rng(1)
    s = 80 * (1 + 0.02 * rng.normal(size=400000)) + rng.normal(size=400000)
    assert s.mean() / s.std() == pytest.approx(c.temporal(80, 0.02), rel=0.01)


def test_diffusion_weight_by_adding_up_the_waveform():
    gamma = 267.522e6
    for g, slew in (c.CLINIC, c.FIRST, c.SECOND):
        d, r = c.lobe(1e10, g, slew), g / slew
        dt = 1e-6
        t = np.arange(0, 2 * (d + r) + c.REFOCUS, dt)
        one = lambda u: g * np.clip(np.minimum(u, d + r - u) / r, 0, 1)
        q = gamma * np.cumsum(one(t) - one(t - (d + r) - c.REFOCUS)) * dt
        assert (q ** 2).sum() * dt == pytest.approx(1e10, rel=2e-3)


def test_echo_gain_is_that_of_the_paper():
    assert 1.15 < c.gain(1e10, c.SECOND, c.FIRST) < 1.35       # printed in the paper: about 1.2 to 2 at the highest b


def test_spots():
    r = c.spots(6000)
    assert r["best"] == pytest.approx(c.four_choice(r["ratio"]), abs=0.012)
    assert r["best"] > r["smooth"][1] > r["plain"][1] > 0.25
    assert abs(r["drawn"][1] - 0.25) < 0.07 and r["drawn"][0] < 0.02 < r["smooth"][0] < 0.25
    for name in ("plain", "smooth", "drawn"):
        assert r[name][1] <= r["best"]
    assert c.four_choice(0) == pytest.approx(0.25, abs=1e-3)


def test_pairs_by_simulation():
    n, rng = c.pairs(.2, .1), np.random.default_rng(2)
    a, b, _ = rng.multinomial(n, [.2, .1, .7], size=20000).T
    found = (a - b) / np.sqrt(a + b) > c.Z
    assert found.mean() == pytest.approx(0.80, abs=0.02)
    assert n <= c.SCANS


def test_money_and_studio():
    assert c.test_cost() == 300 * 40 + 5000 + 3000 + 2000 == 22000 <= c.BUDGET
    cost, sent = c.studio_exam(600, .1, 28 / 30, .95, 90000, 300)
    assert 600 * sent == pytest.approx(56 + 27)
    assert cost == pytest.approx((90000 + 83 * 300) / 600) == pytest.approx(191.5)
    assert c.wilson(28, 30)[0] < 0.80 and [c.least_right(n, .8) for n in (30, 45, 60, 75, 90)] == [29, 42, 55, 67, 80]
    drawn = np.random.default_rng(5).binomial(75, 28 / 30, 100000)
    assert (drawn >= 67).mean() == pytest.approx(c.at_least(75, 67, 28 / 30), abs=0.005)
    assert c.at_least(75, 67, 28 / 30) > 0.9 > c.at_least(60, 55, 28 / 30)
    assert 1 - c.at_least(60, 2, 0.0766) == pytest.approx(0.05, abs=0.001)        # one false spot in 60 blank scans


def test_rule_of_the_group():
    a, b, _ = np.random.default_rng(4).multinomial(c.SCANS, [.2, .1, .7], size=50000).T
    gain = (a - b) / c.SCANS
    assert (gain >= 0.07 - 1e-9).mean() == pytest.approx(c.first_condition(.2, .1), abs=0.006)
    assert (gain >= 0.10 - 1e-9).mean() == pytest.approx(c.first_condition(.2, .1, .10), abs=0.008)
    rng = np.random.default_rng(6)
    false = rng.binomial(c.BLANK, 0.02, 50000)
    both = c.first_condition(.2, .1) * c.second_condition(.02)
    assert ((gain >= 0.07) & (false <= 1)).mean() == pytest.approx(both, abs=0.008) == pytest.approx(0.54, abs=0.01)
    votes = np.where(rng.random((50000, 4)) < .6, 0, rng.integers(1, 4, (50000, 4)))
    count = np.stack([(votes == i).sum(1) for i in range(4)], 1)
    assert (count[:, 0] > count[:, 1:].max(1)).mean() == pytest.approx(c.majority(.6), abs=0.008)


def test_plan_of_the_studio():
    rng = np.random.default_rng(7)
    sick = np.minimum(rng.binomial(800, .1, 20000), 75)
    right = rng.binomial(sick, 28 / 30)
    need = np.array([c.least_right(k, .8) if k >= 16 else 99 for k in range(76)])
    enough, win = c.studio_plan(800)
    assert (sick == 75).mean() == pytest.approx(enough, abs=0.012) and (right >= need[sick]).mean() == pytest.approx(win, abs=0.01)


def test_several_lesions_in_one_examination():
    rng = np.random.default_rng(3)
    seen = rng.random((200000, 3)) < 36 / 79
    two, three = seen[:, :2].any(1).mean(), seen.any(1).mean()
    assert two < 1 - (43 / 79) ** (79 / 31) < three
