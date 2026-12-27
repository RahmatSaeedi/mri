"""Chapter 72: sums by hand, a second route for each result, and the printed claims."""
import itertools
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import shelf as s  # noqa: E402


def test_nothing_on_the_shelf_by_hand():
    for per_year, hours in ((4, 30), (1.5, 144), (.5, 672)):
        assert math.isclose(s.waiting(per_year, hours, 0), per_year * hours)


def test_first_copy_by_hand():
    mu = 240 / 8760
    assert math.isclose(s.gain(1, 240, 1), 8760 * (1 - math.exp(-mu)))
    assert math.isclose(s.gain(1, 240, 2), 8760 * (1 - math.exp(-mu) * (1 + mu)), rel_tol=1e-9)


def test_gain_is_the_step_of_the_waiting():
    for copy in (1, 2, 3):
        step = s.waiting(3, 1440, copy - 1, .2) - s.waiting(3, 1440, copy, .2)
        assert math.isclose(step, s.gain(3, 1440, copy, .2), rel_tol=1e-9)


def test_waiting_against_events_one_by_one():
    rng = np.random.default_rng(1)
    for per_year, hours, stock in ((4, 1440, 0), (4, 1440, 1), (4, 1440, 2)):
        assert math.isclose(s.simulate(per_year, hours, stock, 40000, rng), s.waiting(per_year, hours, stock), rel_tol=.04)


def test_waiting_does_not_depend_on_the_spread_of_the_delivery():
    """Palm: only the mean delivery time counts, if each order travels by itself. Counted every 100 h."""
    rng = np.random.default_rng(2)
    t = np.cumsum(rng.exponential(8760 / 4, 80000))
    back = np.sort(t + rng.exponential(1440, len(t)))
    look = np.arange(1e4, t[-1] - 1e4, 100.0)
    on_order = np.searchsorted(t, look) - np.searchsorted(back, look)
    assert math.isclose(8760 * np.maximum(on_order - 1, 0).mean(), s.waiting(4, 1440, 1), rel_tol=.05)


def test_best_purchase_against_all_purchases():
    rates, top = s.rates_of(), 0
    names = list(s.PARTS)
    for n in itertools.product(range(3), repeat=len(names)):
        if sum(m * s.PARTS[a][3] for a, m in zip(names, n)) <= s.BUDGET:
            top = max(top, s.saved(dict(zip(names, n)), rates))
    assert math.isclose(top, s.best(s.PARTS, rates, s.BUDGET)[0], rel_tol=1e-9)


def test_printed_answer():
    five = {n: 1 for n in s.CHOSEN}
    assert sum(s.PARTS[n][3] for n in five) == 44
    assert round(s.saved(five)) == 1077
    often, dear = s.by_order(lambda n: -s.PARTS[n][0]), s.by_order(lambda n: -s.PARTS[n][3])
    assert set(often) == {"fan", "receive coil", "supply", "RF module"} and round(s.saved(often)) == 609
    assert set(dear) == {"gradient module", "supply", "fan"} and round(s.saved(dear)) == 440
    assert round(s.saved({"gradient module": 1})) == 107
    four = {n: 1 for n in s.FOUR}
    assert sum(s.PARTS[n][3] for n in four) == 19 and round(s.saved(four)) == 899


def test_pairs_by_counting():
    rng = np.random.default_rng(5)
    mu, q = 1.2, .2
    n = rng.poisson(mu / (1 + q) * (1 - q), 400000) + 2 * rng.poisson(mu / (1 + q) * q, 400000)
    assert math.isclose(n.mean(), mu, rel_tol=.01)
    for copy in (1, 2, 3):
        assert math.isclose(np.mean(n >= copy), s.gain(mu, 8760, copy, pairs=q) / 8760, abs_tol=.004)
    assert math.isclose(s.gain(4, 700, 2, pairs=1e-12), s.gain(4, 700, 2), rel_tol=1e-6)


def test_last_order_by_events():
    assert math.isclose(s.last_order(6, .5, fail=0), .9665, abs_tol=2e-4)      # Poisson, mean 3
    rng, good = np.random.default_rng(6), 0
    for _ in range(20000):
        dies, uses, t = list(rng.exponential(20, 6)), 0, rng.exponential(2)
        ok = True
        while t < 6 and ok:
            dies = sorted(x for x in dies if x > t)
            ok = bool(dies)
            if ok:
                dies.pop(rng.integers(len(dies)))
            t += rng.exponential(2)
        good += ok
    assert math.isclose(good / 20000, s.last_order(6, .5), abs_tol=.01)


def test_interval_and_uncertain_rate():
    lo, hi = s.interval(2)
    assert math.isclose(1 - math.exp(-lo) * (1 + lo), .025, rel_tol=1e-6)
    assert math.isclose(math.exp(-hi) * (1 + hi + hi**2 / 2), .025, rel_tol=1e-6)
    assert math.isclose(s.interval(0)[1], -math.log(.025))
    rng = np.random.default_rng(3)
    need = rng.poisson(rng.gamma(2.5, 1 / 4, 200000) * 6)
    assert np.mean(need <= 10) > .95 > np.mean(need <= 9)
    assert math.isclose(np.mean(need <= 6), .84, abs_tol=.01)


def test_stored_part_by_counting():
    rng = np.random.default_rng(4)
    dies, needed = rng.exponential(20, 400000), rng.exponential(2, 400000)
    assert math.isclose(np.mean(dies < needed), s.bad_when_needed(.05, .5), abs_tol=.002)
    since = rng.uniform(0, 1, 400000)
    assert math.isclose(np.mean(dies < since), s.bad_when_needed(.05, .5, 1), abs_tol=.001)


def test_studio_by_hand():
    assert math.isclose(s.studio([]), 3 * 35 + 4 * 25 + 156 + .5 * 164 + .25 * 692)
    both = s.studio([]) - s.studio(["shelf supply", "alarm supply"])
    assert math.isclose(both, 144)
