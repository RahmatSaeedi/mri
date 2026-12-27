import math
import os
import sys

import numpy as np
import pytest
from scipy import stats

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..")]
import series as S  # noqa: E402
from bookdata import read  # noqa: E402

printed = lambda n: " ".join(open(os.path.join(HERE, "expected", n + ".txt"), encoding="utf-8").read().split())  # noqa: E731


def test_chain_against_a_slow_search():
    """Go through the 250 places one by one, straight from the two delivery borders."""
    slow = {}
    for m in range(1, 11):
        for p in range(1, 26):
            ring = 251 if (m, p) == (3, 9) else 25 * (m - 1) + p
            if ring > 160:
                slow[m] = slow.get(m, 0) + 1
    assert S.where(S.built(S.ring_records(), S.REPAIRS), "C") == slow == {3: 1, 7: 15, 8: 25, 9: 25, 10: 25}


def test_two_directions_agree():
    now = S.built(S.ring_records(), S.REPAIRS)
    assert len(now) == 250 and len({r for r, _, _ in now.values()}) == 250
    assert sum(sum(S.where(now, c).values()) for c in "ABC") == 250
    assert 59 not in {r for r, _, _ in now.values()}          # the broken ring has left machine 3


@pytest.mark.parametrize("n", [3, 10, 59, 299])
def test_zero_rule(n):
    assert S.upper(0, n) == pytest.approx(1 - .05**(1 / n), rel=1e-9)
    assert S.needed(S.upper(0, n) + 1e-9) == n


def test_interval_by_sums():
    lo, hi = S.interval(12, 19)
    tail = lambda p, ks: sum(math.comb(19, k) * p**k * (1 - p)**(19 - k) for k in ks)  # noqa: E731
    assert tail(lo, range(12, 20)) == pytest.approx(.025, rel=1e-6)
    assert tail(hi, range(0, 13)) == pytest.approx(.025, rel=1e-6)


def test_small_lot_by_counting():
    assert S.needed_of(100, 1) == 95 and S.needed_of(20, 1) == 19 and S.needed_of(10, 1) == 10


def test_capability_bound_by_simulation():
    """If the true index equals the bound, an estimate as good as ours or better comes up in 5 % of the trials."""
    c, n = S.one_sided(.02, .055, .25), 10
    true = S.lower_bound(c, n)
    x = np.random.default_rng(1).normal(0, 1, (200000, n))
    found = (3 * true - x.mean(1)) / (3 * x.std(1, ddof=1))
    assert np.mean(found >= c) == pytest.approx(.05, abs=.002)
    assert S.approximate_bound(c, n) == pytest.approx(true, abs=.02)


def test_effects_against_least_squares():
    _, aged = S.experiment()
    rows, y = [], []
    for (a, b), v in aged.items():
        for q in v:
            u, w = (1 if a == "C" else -1), (1 if b == "G2" else -1)
            rows.append((1, u, w, u * w))
            y.append(q)
    coef, rss, *_ = np.linalg.lstsq(np.array(rows, float), np.array(y), rcond=None)
    s = math.sqrt(rss[0] / 20)
    e = S.effects(aged)
    assert e[:3] == pytest.approx((2 * coef[1], 2 * coef[2], 4 * coef[3]))
    assert e[3] == pytest.approx(stats.t.ppf(.975, 20) * 2 * s / math.sqrt(24))


def test_edge_stress_by_adding_strips():
    """A linear stress over the glued face carries exactly the torque: sum of 1000 strips."""
    a, m = .012, .26
    y = (np.arange(1000) + .5) / 1000 * a - a / 2
    top = 6 * m / a**3
    assert np.sum(top * y / (a / 2) * y * a * a / 1000) == pytest.approx(m, rel=1e-5)


def test_printed_story():
    h = lambda k: read("ch56", k)  # noqa: E731
    assert (h("series_opened_magnets"), h("series_rings_replaced"), h("joint_stress"), h("one_cube_turn_ppm")) == (4, 91, .09, 40)
    assert "6: 375" in printed("a_hidden") and "Cpk 1.39, lower bound 0.82" in printed("f_capability")
    assert "aged: cubes -7.3 +- 0.5, glue -0.3 +- 0.5, interaction +0.1 +- 0.9" in printed("g_cause")
    assert h("joint_strength_required") == 4 and h("joint_edge_stress") == .9
    b, c = S.witnesses()
    assert len(b) == 16 and len(c) == 19 and c.max() < 4 < b.min() - 3 and c[-1] == 3.3
    assert S.harmonics_in((2076.9, 2180.9), 500, .1) == [4] and S.harmonics_in((2076.9, 2180.9), 600, .05) == []
