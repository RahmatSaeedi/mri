"""Second routes for the numbers of chapter 68."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import interval as m  # noqa: E402


def test_ten_lives_have_the_same_mean():
    assert sum(m.TEN["pump"]) == sum(m.TEN["board"]) == 240
    for part in m.TEN:
        assert sorted(a for _, a in m.LOG[part]) == sorted(m.TEN[part])


def test_mean_stay_against_closed_forms():
    assert abs(m.mean_stay(12, 1.0) - 24 * (1 - math.exp(-.5))) < 1e-6
    assert abs(m.mean_stay(120, 4.0) - 24) < 1e-6                 # nearly no pump lives longer
    assert abs(m.mean_stay(1e5, .5) - 24) < .01


def test_constant_rate_never_gains():
    base = m.hours_per_month(None, 1.0)
    assert all(m.hours_per_month(a, 1.0) > base for a in range(2, 120))


def test_own_rate_of_the_board_does_not_change():
    a, _, _ = m.per_year(12.0, 1.0)
    assert abs(a - .5) < 1e-6


def test_best_age_by_the_condition():
    """At the best age: rate * stay - share failed = (planned + own) / (fail - planned)."""
    a, _ = m.best_age(4.0)
    s = m.scale(4.0)
    left = 4 / s * (a / s) ** 3 * m.mean_stay(a, 4.0) - (1 - m.sound(a, 4.0))
    assert abs(left - (m.PLAN + m.OWN * m.FAIL) / (m.FAIL - m.PLAN)) < .01


def test_events_against_the_formula():
    s = m.scatter(n=400, seed=5)
    for (part, limit), (mean, sd) in s.items():
        a, b, _ = m.per_year(limit, m.SHAPE[part])
        assert abs(mean - 100 * (a + b)) < 4 * sd / math.sqrt(400) + .3


def test_checks_against_random_signs():
    rng = np.random.default_rng(3)
    start = rng.random(200000) * 84                               # sign begins at a random time before the next check
    assert abs(np.mean(84 - start + 3 <= 42) - m.seen_in_time(84, 42, 3)) < .005


def test_watt_in_litres():
    assert abs(24 * m.WATT_LITRES - 86400 / 20560 / 124.7 * 1000) < 1e-9


def test_heater_after_ten_thousand_hours():
    c = m.cooling()
    assert abs(c["new"] - c["month"] * 10000 / 730 - c["warm"] - .39) < .015     # chapter 25 multiplies .90 by .95: 14.5, not 15


def test_fixed_date_against_random_years():
    """Constant rate: exactly 12/24 failures a year. Wearing part: renewals one by one."""
    assert abs(m.fixed_date(1.0)[0] - .5) < 1e-3
    rng, n = np.random.default_rng(9), 40000
    count, s = np.zeros(n), np.zeros(n)
    while (s < 12).any():
        s += m.scale(4.0) * rng.exponential(size=n) ** .25
        count += s < 12
    assert abs(m.fixed_date(4.0)[0] - count.mean()) < .005


def test_scattered_warning_against_integral():
    # even 0..84, need 3, interval 28: 28 of the 84 days grow linearly, 53 are always seen
    assert abs(m.seen_scattered(28, 3, "even") - (28 / 2 + 53) / 84) < 1e-3
    assert abs(m.seen_scattered(28, 3, "exp") - math.exp(-3 / 42) * 42 / 28 * (1 - math.exp(-28 / 42))) < 1e-3
