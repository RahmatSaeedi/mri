"""Chapter 70: sums by hand, a second route for each result, and the printed claims."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import suspects as s  # noqa: E402

LOG = s.COUNT


def test_every_suspect_halves_the_ratio():
    assert all(abs(a / b - .5) < .003 for q, (a, b) in s.CHAIN.items() if q != 10)
    assert s.CHAIN[10] == (1, 1)      # a fault after the raw file cannot change the raw file


def test_contact_by_hand():
    a, n = s.contact(150, 0)                 # 50 ohm source, 150 ohm in the plug, 50 ohm input
    assert math.isclose(a, (50 / 250) / (50 / 100))
    assert math.isclose(n, math.sqrt(200 * (50 / 250) ** 2 / (50 * (50 / 100) ** 2)))
    assert math.isclose(a / n, math.sqrt(50 / 200))
    a, n = s.contact(129)                 # 1.3 dB: 0.259 of the healthy noise power is the preamplifier's
    assert math.isclose(a, 100 / 229) and abs(n - math.sqrt(.741 * 179 / 50 * a ** 2 + .259)) < .001
    assert abs(a / n - .5) < .001


def test_bits_by_hand():
    assert math.isclose(s.bits(s.DARK["pickup loop"], s.DARK_COUNT, s.DARK_COUNT), 1)
    p = [.3, .55, .1, .05]
    assert math.isclose(s.bits(s.TESTS["two files"], s.ALL, LOG), -sum(q * math.log2(q) for q in p))
    assert s.bits(s.TESTS["repeat"], s.ALL, LOG) == 0 == s.bits(s.TESTS["log"], s.ALL, LOG)


def brute(left, tests, count):
    """The best mean time, written again without memory and without the program's helpers."""
    if len(left) == 1:
        return 0
    total, best = sum(count[q] for q in left), math.inf
    for minutes, says in tests.values():
        answers = {says.get(q, "-") for q in left}
        if len(answers) > 1:
            t = minutes
            for a in answers:
                part = [q for q in left if says.get(q, "-") == a]
                t += sum(count[q] for q in part) / total * brute(part, tests, count)
            best = min(best, t)
    return best


def test_best_plan_second_route():
    assert math.isclose(brute(list(s.DARK_COUNT), s.DARK, s.DARK_COUNT), 17.875)
    few = {t: s.TESTS[t] for t in ("two files", "label", "noise, amplifiers off", "50 ohm for the coil", "known signal",
                                   "noise, gradient on", "exchange preamplifier")}
    some = [1, 2, 4, 5, 6, 7]
    assert math.isclose(brute(some, few, LOG), s.best_plan(few, LOG, some)[0][0])


def test_answer():
    (opt, first), cost = s.best_plan(s.TESTS, LOG, s.ALL)
    assert first == "two files" and math.isclose(opt, 14.95)
    assert s.minutes_for(s.greedy, 4) == (19, ["two files", "label", "known signal"])
    # by hand, suspects 1 to 10: minutes of the way times the counts of the log
    best = (19 + 4 + 13 + 19 * 4 + 13 * 6 + 17 * 3 + 21 + 21 + 13 + 3) / 20
    one_step = (19 + 4 + 13 + 19 * 4 + 17 * 6 + 17 * 3 + 11 + 11 + 13 + 3) / 20
    assert math.isclose(best, opt) and math.isclose(one_step, s.mean_minutes(s.greedy))
    assert math.isclose(3 + .3 * 13.5 + .55 * 138 / 11 + .1 * 10, opt)          # group by group
    assert math.isclose(s.with_repair(lambda left: cost(left)[1]), best + .3 * 60 + .2 * 20)


def test_where_the_order_flips():
    rest = 14.95 - 3
    for minutes, wins in ((3.5, True), (3.7, False)):
        tests = {**s.TESTS, "two files": (minutes, s.TESTS["two files"][1])}
        assert math.isclose(s.forced("two files", tests), minutes + rest)
        assert (s.forced("two files", tests) < s.forced("noise, amplifiers off", tests)) == wins


def test_dark_orders_by_hand():
    assert math.isclose(s.order_cost(("look", "pickup loop", "search frequency", "known signal")), 1 + 7 / 8 * 15 + 3 / 8 * 10)
    assert math.isclose(s.order_cost(("pickup loop", "look", "search frequency", "known signal")), 15 + 4 / 8 + 3 / 8 * 10)


def test_bayes_by_counting():
    rng = np.random.default_rng(1)
    bad_plug = rng.random(400_000) < .8
    low = rng.random(400_000) < np.where(bad_plug, .9, .05)
    w = {"pulse": 1, "connector": 4}
    assert abs(bad_plug[low].mean() - s.update(w, {"pulse": .05, "connector": .9})["connector"]) < .003
    assert abs(bad_plug[~low].mean() - s.update(w, {"pulse": .95, "connector": .1})["connector"]) < .006


def test_two_faults_multiply():
    a, n = s.CHAIN[4]
    assert math.isclose(a / n / math.sqrt(4), .25, abs_tol=.001)
    assert math.ceil(math.log(.05) / math.log(.8)) == 14
