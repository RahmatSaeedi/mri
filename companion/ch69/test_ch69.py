"""Chapter 69: sums by hand, a second route for each formula, and the printed claims."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import signs as s  # noqa: E402

X, Y = [.5, 1.5, 2.5, 3.5, 4.5], [20.4, 21.5, 22.7, 24.0, 25.0]


def test_line_by_hand_and_with_numpy():
    mx, my, b, sxx = s.line(X, Y)
    assert math.isclose(mx, 2.5) and math.isclose(my, 22.72) and math.isclose(sxx, 10)
    assert math.isclose(b, (-2 * 20.4 - 21.5 + 24.0 + 2 * 25.0) / 10)
    assert np.allclose(np.polyfit(X, Y, 1), [b, my - b * mx])


def test_band_of_the_line_against_random_lines():
    rng = np.random.default_rng(3)
    sig, true = .224, lambda t: 20 + 1.2 * t
    at8 = []
    for _ in range(20000):
        mx, my, b, sxx = s.line(X, [true(t) + e for t, e in zip(X, rng.normal(0, sig, 5))])
        at8.append(my + b * (8 - mx))
    assert abs(np.std(at8) / (sig * math.sqrt(1 / 5 + 5.5 ** 2 / 10)) - 1) < .02


def test_band_holds_a_true_line_in_19_of_20():
    rng = np.random.default_rng(4)
    ok = 0
    for _ in range(1000):
        d = s.date(X, [20 + 1.2 * t + e for t, e in zip(X, rng.normal(0, .224, 5))], 30, .224)
        ok += d[1] <= 10 / 1.2 <= d[2]
    assert .93 < ok / 1000 < .975


def test_dates_printed():
    d = s.date(X, Y, 30, .5 / math.sqrt(5))
    assert [round(v, 1) for v in d] == [8.7, 8.0, 9.6]


def test_counts_by_hand_and_by_throwing():
    assert abs(s.right_share(.01, .9, .02) - 9 / 28.8) < 1e-12
    rng = np.random.default_rng(5)
    sound, worn = rng.normal(0, 1, 990 * 400), rng.normal(3, 1, 10 * 400)
    found, false, missed, hours = s.trade(2)
    assert abs((sound > 2).sum() / 400 - false) < .5 and abs((worn > 2).sum() / 400 - found) < .2
    assert math.isclose(hours, false * 2 + missed * 48)


def test_wear_against_small_steps():
    r = s.START
    for _ in range(80000):
        r += s.FAST * (1 + (r - s.START) / s.STEP) * 1e-4
    assert abs(r - s.grow(s.START, 8, s.FAST)) < 1e-3
    assert math.isclose(s.weeks_to(s.START, r, s.FAST), 8, abs_tol=1e-3)


def test_experiment_without_scatter_and_with():
    assert np.allclose(s.effects([1.1, 0, 0, 1.1]), (1.1, 0))
    assert np.allclose(s.effects([0, 1, 0, 1]), (0, 1))
    assert np.allclose(s.effects([0, .1, .2, .3]), (0, .1))          # drift: software free, oven not
    rng = np.random.default_rng(6)
    e = [s.effects([r[2] for r in s.experiment(rng)[0]]) for _ in range(1000)]
    assert abs(np.std([a for a, _ in e]) - s.slope_error(2)) < .03 and abs(np.mean([b for _, b in e])) < .07


def test_quiet_time_by_throwing():
    first = np.random.default_rng(8).exponential(12, 200000)
    assert abs((first > 36).mean() - math.exp(-3)) < .002


def test_chance_matches():
    rng = np.random.default_rng(9)
    m = (rng.random((4000, 40, 3)) < .3).all(axis=2).sum(axis=1)
    assert abs(m.mean() - 40 * .3 ** 3) < .06


def test_swing_against_small_steps():
    for scan, pause, low in ((10, 10, 0), (3, 1, 0), (5, 2, 14)):
        y, top, bottom = 0.0, 0, 0
        for _ in range(60):
            for goal, minutes in ((20, scan), (low, pause)):
                for _ in range(int(minutes * 200)):
                    y += (goal - y) / s.TAU / 200
                top, bottom = (y, bottom) if goal == 20 else (top, y)
        assert abs(top - bottom - s.swing(scan, pause, low)) < .03


def test_linked_mornings():
    assert abs(s.linked_study(0)[0] - s.slope_error(2)) < .02
    a, held = s.linked_study(.5)
    assert .38 < a < .46 and .70 < held < .85
