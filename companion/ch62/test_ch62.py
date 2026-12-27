"""Chapter 62: known answers, a second route for each result, and the values of other chapters."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import safety as s  # noqa: E402
from bookdata import read  # noqa: E402


def test_tree_known_answers():
    p = dict(A=.02, B=.03)
    assert math.isclose(s.tree(lambda x: x["A"] and x["B"], p), 6e-4)
    assert math.isclose(s.tree(lambda x: x["A"] or x["B"], p), .0494)
    top = lambda x: (x["C"] or x["A"]) and (x["C"] or x["B"])  # noqa: E731
    assert math.isclose(s.tree(top, dict(C=.01, A=.02, B=.03)), .01 + .99 * 6e-4)
    assert s.cut_sets(top, ["C", "A", "B"]) == [("C",), ("A", "B")]


def test_overlap_by_random_order():
    rng = np.random.default_rng(4)
    hits = [np.sum(rng.choice(400, 8, replace=False) < 10) for _ in range(60000)]
    assert abs(np.mean(np.array(hits) >= 1) - s.chance_of_overlap(400, 8, 10, 1)) < .006
    by_hand = sum(math.comb(6, k) * math.comb(494, 5 - k) for k in (4, 5)) / math.comb(500, 5)
    assert math.isclose(s.chance_of_overlap(500, 5, 6, 4), by_hand, rel_tol=1e-6)


def test_draws_and_formulas():
    a, b, c = .02, .04, .01
    found, hidden = s.draws(a, b, c, 4_000_000)
    assert abs(found / (c + a * b) - 1) < .03
    assert abs(hidden / s.hidden_both(a, b, c) - 1) < .03
    _, alone = s.draws(.05, .05, 0., 8_000_000)
    assert abs(alone / (.05**2 / 3) - 1) < .06        # a quarter would be 25 % lower


def test_staggered_by_integration():
    t = np.linspace(0, .5, 200001)
    assert abs(np.mean(t * (t + .5)) - 5 / 24) < 1e-5


def test_example_numbers():
    q = .01
    assert round(1 / (.1 * q + (.9 * q)**2)) == 925


def test_answer_rows():
    d = s.new_design
    assert math.isclose(.010 * .012, 1.2e-4)                       # two supplies, old line
    assert abs(d(.011, .1, 0, 0) - 1.2e-3) < 1e-5                  # 1 in 840
    assert abs(d(.003, .1, 0, 0) - 3.07e-4) < 1e-6
    assert abs(d(.003, .1, .9, 0) - 3.0e-4) < 1e-6
    assert abs(d(.003, .1, .9, .5) - 1.5e-4) < 1e-6
    assert abs(d(.003, .1, .9, .9) - 3.0e-5) < 1e-6
    assert abs(d(.011, .1, .9, .9) - 1.1e-4) < 2e-6                # goal just missed
    assert d(.003, .1, .9, .67) < s.GOAL < d(.003, .1, .9, 2 / 3)  # two thirds: just not
    assert d(.009, .1, .9, .9) < s.GOAL
    assert d(.003, .0305, 0, 0) < s.GOAL < d(.003, .0307, 0, 0)


def test_answer_by_random_mornings():
    rng = np.random.default_rng(8)
    n, k = 4_000_000, 20                                           # rates 20 times larger
    p, share = .003 * k, .1
    common = (rng.random(n) < share * p) & (rng.random(n) > .5)
    own = [(rng.random(n) < (1 - share) * p) & (rng.random(n) > .9) for _ in "ab"]
    got = np.mean(common | (own[0] & own[1]))
    assert abs(got / s.new_design(p, share, .9, .5) - 1) < .03


def test_comparison_needs_an_opening():
    for fault in ("short", "welded"):
        assert not s.comparison_alarm(False, fault) and s.comparison_alarm(True, fault)
    assert s.comparison_alarm(False, "broken")
    assert not s.comparison_alarm(False, None) and not s.comparison_alarm(True, None)


def test_stop_line_is_a_cut_set():
    top = lambda x: x["F"] and (x["L"] or ((x["S"] or x["A"]) and (x["S"] or x["B"])))  # noqa: E731
    assert s.cut_sets(top, list("FLSAB")) == [("F", "L"), ("F", "S"), ("F", "A", "B")]


def test_month_exact():
    r = .008 * 30
    assert abs(s.exact_hidden_both(0, 0, .008, 30) - (1 - (1 - math.exp(-r)) / r)) < 1e-6


def test_watchdog_window():
    ok = np.arange(1, 50) * 1.
    assert s.window_watchdog(ok, .8, 2., 49.5) is None
    assert s.window_watchdog(ok[:10], .8, 2., 49.5) == 12.
    assert math.isclose(s.window_watchdog(list(ok[:10]) + [10.1], .8, 2., 49.5), 10.1)


def test_rule_of_three():
    assert abs((1 - 3 / 500)**500 - .05) < .001
    assert abs(math.log(.05) / math.log(1 - 1e-4) / 365 - 82) < .5


def test_values_of_other_chapters():
    """Every printed number that comes from another chapter."""
    sar = read("ch33", "body_share_phantom") * read("ch35", "amplifier_peak_power") * 10**-.1 / 75
    assert abs(sar - 152) < 1 and abs(40 / sar - .26) < .005
    assert read("ch38", "pulse_time_limit") == .01 and read("ch38", "watchdog_time") == .25
    assert abs(sar * .25 - 38) < .5 and abs(sar * .01 - 1.5) < .05
    assert abs(read("ch31", "clinical_hard_stop")[0] - 264) < 1
    assert abs(read("ch31", "clinical_soft_stop")[1] - 2.45e-3) < 1e-5
    assert abs(read("ch31", "clinical_amplifier_bank_energy") - 40560) < 500
    tau = 5000 * read("ch31", "clinical_amplifier_bank")
    assert abs(tau * math.log(read("ch31", "clinical_amplifier_voltage") / 50) - 237) < 1
    assert round(read("ch24", "time_to_20mT_button")) == 23
    assert abs(read("ch22", "clinical_energy") / 1e6 - 11) < .1
    assert abs(read("ch33", "bench_peak_power_20uT") - .66) < .005
    store = 12 * .5 * read("ch35", "module_storage_capacitance") * read("ch35", "module_supply_voltage")**2
    k = .73 * 10**-.1 * .6 / 75
    assert abs(store * k - 7.9) < .05 and abs(1000 * k - 4.6) < .05
    assert abs((40 - store * k) / (1000 * k) - 6.9) < .05
    assert abs(read("ch33", "average_power_amplifier") / .44 - 400) < 25      # efficiency of chapter 35 at 32 % power
    hand = .6 * 140 / 60, .6 * 140 / 90                                       # chapter 37, wrong weight
    assert abs(hand[0] - 1.40) < .005 and abs(hand[1] - .93) < .005
