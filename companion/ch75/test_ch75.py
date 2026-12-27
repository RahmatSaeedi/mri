"""Chapter 75: calendars by hand, counts by a second route, the printed claims."""
import math
import os
import sys
from datetime import date

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import watch as w  # noqa: E402


def test_calendar_by_hand():
    assert w.AWARE.weekday() == 0 and w.DECIDED.weekday() == 2
    assert w.calendar_days(w.AWARE, 15) == date(2026, 6, 16) and w.calendar_days(w.AWARE, 30) == date(2026, 7, 1)
    assert (w.SEEN - w.AWARE).days == 8
    # 11 12 | 15 16 17 18 (19 is a holiday) | 22 23 24 25
    assert w.work_days(w.DECIDED, 10) == date(2026, 6, 25) and w.work_days(w.AWARE, 5) == date(2026, 6, 8)


def test_counts_by_the_series():
    p = lambda m, n: math.exp(-m) * m ** n / math.factorial(n)
    assert math.isclose(w.false_alarm(1, 3), 1 - 2.5 * math.exp(-1))
    assert math.isclose(w.false_alarm(2, 3), 1 - 5 * math.exp(-2))
    assert math.isclose(w.false_alarm(2, 5), 1 - sum(p(2, k) for k in range(5)))


def test_machine_years_against_random_fleets():
    need, limit, mean = w.machine_years(0.5)
    rng = np.random.default_rng(1)
    old, new = rng.poisson(mean, 400000), rng.poisson(2 * mean, 400000)
    assert (old >= limit).mean() < 0.051 and abs((new >= limit).mean() - 0.80) < 0.003
    assert math.isclose(need, 200 * mean) and math.isclose(w.machine_years(5)[0], need / 10)


def test_limits():
    assert math.isclose(math.exp(-w.zero_upper(200) * 2), 0.05)          # 200 machine-years = 2 hundreds
    low, high = w.interval(3)
    assert math.isclose(w.false_alarm(low, 3), 0.025, rel_tol=1e-6) and math.isclose(1 - w.false_alarm(high, 4), 0.025, rel_tol=1e-6)
    assert math.isclose((1 - w.none_missed(30)) ** 30, 0.05)
    assert 0.99 ** w.pairs_needed(0.01) <= 0.05 < 0.99 ** (w.pairs_needed(0.01) - 1)


def test_printed_claims():
    r = w.rows()
    assert round(r["false3"], 3) == 0.080 and round(r["find3"], 2) == 0.32
    assert round(r["ten"], 2) == 0.57 and round(r["none"], 2) == 0.37 and round(r["zero"], 1) == 1.5
    assert round(r["ten_find"], 2) == 0.98
    assert round(r["four_false"], 2) == 0.28 and round(r["four_find"], 2) == 0.79
    assert round(r["sum_false"], 2) == 0.02 and round(r["sum_find"], 2) == 0.41


def test_same_four_years_by_chance():
    """Equal periods: the limit in every single year against one limit for the sum."""
    rng = np.random.default_rng(2)
    r = w.rows()
    for mean, single, together in ((1, "four_false", "sum_false"), (2, "four_find", "sum_find")):
        n = rng.poisson(mean, (200000, 4))
        assert abs((n >= 3).any(axis=1).mean() - r[single]) < 0.005 and abs((n.sum(axis=1) >= 9).mean() - r[together]) < 0.005
    # half of the events reported: half the mean from the same machines
    assert math.isclose(w.machine_years(0.25)[0], 2 * w.machine_years(0.5)[0])
