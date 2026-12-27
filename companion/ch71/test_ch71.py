"""Chapter 71: sums by hand, a second route for each result, and the printed claims."""
import math
import os
import random
import sys

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import retest as r  # noqa: E402


def test_shortest_set_by_hand():
    # stop, settings, noise off, noise ready, input closed, reflected, calibration, image or series
    assert r.shortest([t for t in r.TOUCHED if t != "contact"])[0] == 10 + 3 + 4 + 4 + 5 + 5 + 10 + 8 == 49
    assert r.shortest(r.TOUCHED)[0] == 49 - 8 + 112 == 153
    assert sum(r.TESTS.values()) == 348 and len(r.TESTS) == 15


def test_every_touched_thing_has_a_test():
    names = set(r.TESTS)
    assert all(need and need <= names for _, needs, _ in r.TOUCHED.values() for need in needs)
    assert sum(v[0] for v in r.TOUCHED.values()) == 1000 * r.THETA


def test_old_line_against_empty_log():
    # at the limit both logs cost the same mean time: right saves 300, wrong loses the rest
    for wait, printed in ((0, .18), (12, .72), (30, .86), (144, .97)):
        p = r.old_line_limit(wait)
        assert math.isclose(p * 300, (1 - p) * (wait * 60 + 68)) and abs(p - printed) < .006


def test_contact_against_chapter_70():
    a, n = r.contact(129)
    assert round(a, 2) == .44 and round(n, 2) == .87 and abs(a / n - .5) < .002
    a, n = r.contact(250)
    assert round(a / n, 2) == .36 and round(2 * a / n, 2) == .72


def test_hidden_by_counting():
    missed = 1.5 + 4 + 2.5 + 3 + 1.5 + 2 + 2.8
    assert math.isclose(sum(v[0] * (1 - v[2]) for v in r.TOUCHED.values()), missed)
    assert math.isclose(r.hidden(missed / 40), missed / (960 + missed))
    rng, passed, bad = random.Random(71), 0, 0
    for _ in range(400_000):
        fault = rng.random() < .04
        if not fault or rng.random() < missed / 40:
            passed, bad = passed + 1, bad + fault
    assert abs(bad / passed - missed / (960 + missed)) < .001


def test_false_alarms_and_scatter():
    assert math.isclose(r.any_false(12, 2), 1 - .9545 ** 12, abs_tol=.001)
    assert round(r.spread(1), 2) == 1.96 and round(r.spread(4), 2) == 1.01


def test_intervals_second_route():
    # Clopper-Pearson from binomial sums
    def tail(k, n, p):
        return sum(math.comb(n, i) * p ** i * (1 - p) ** (n - i) for i in range(k, n + 1))
    for k, n in ((6, 30), (6, 10), (18, 30)):
        lo, hi = r.interval(k, n)
        assert math.isclose(tail(k, n, lo), .025, abs_tol=1e-6)
        assert math.isclose(1 - tail(k + 1, n, hi), .025, abs_tol=1e-6)
    assert r.images_for(.2) == 14 and r.images_for(.08) == 36


def test_hours_by_hand():
    q = r.replay()
    assert q["cause with its evidence"] == 20 + 10 + 41 + 112 == 183
    assert q["no line"] == 300 + 183
    assert q["old line"] == 144 * 60 + 60 + 8 + 300 + 183
    assert r.wrong_lead() == 60


def test_wrong_lead_by_simulation():
    rng, total = random.Random(5), 0
    for _ in range(100_000):
        total += 20
        while True:
            total += 8
            if rng.random() < .2:
                break
    assert abs(total / 100_000 - 60) < .5


def test_wrong_cause_leads():
    p = sum(math.comb(10, k) * .6 ** k * .4 ** (10 - k) for k in range(6))
    assert math.isclose(p, r.reversed_order(10))
    assert math.isclose(r.poisson_tail(3, .4), 1 - math.exp(-.4) * (1 + .4 + .08))
