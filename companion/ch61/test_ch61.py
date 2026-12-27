"""Printed numbers of chapter 61 by a hand calculation or a second route."""
import hashlib
import itertools
import math

import numpy as np
import pytest

from bookdata import read
from ch61 import agreement as g
from ch61 import counting as c
from ch61 import record as r
from ch61 import studio as s


def test_story_against_two_points():
    old, new = r.lengths()
    # second route: two points instead of an image; 159.1 * 0.975 = 155.1
    simple = 1000 * r.machine.distance_simple(.975 * r.warm_gain())
    assert new == pytest.approx(simple, abs=.15) and new == pytest.approx(155.1, abs=.05)
    assert old == pytest.approx(159.1, abs=.05) and old * .975 == pytest.approx(new, abs=.05)
    assert abs(old - 160) < r.ACCEPT < r.DEMAND < abs(new - 160)
    assert r.ACCEPT == pytest.approx(3.2)


def test_chain_by_hand():
    # 960 + 84 = 1044 = 10 * 97 + 74; 740 + 97 = 837 = 8 * 97 + 61
    assert r.toy_chain([96, 84, 97]) == [96, 74, 61]
    assert r.toy_chain([96, 95, 97]) == [96, 85, 74] and r.toy_chain([96, 84, 88])[2] == 52
    assert r.toy_chain([96, 84 + 97, 97]) == [96, 74, 61]                  # a change of exactly 97 stays unseen
    a, b = r.seal(["159", "154", "160"]), r.seal(["159", "160", "160"])
    assert a[0] == b[0] == hashlib.sha256(b"159").hexdigest() and a[1] != b[1] and a[2] != b[2]


def test_counts():
    assert .95**58 > .05 > .95**59
    assert [c.needed(.95, .95, k) for k in range(5)] == [59, 93, 124, 153, 181]
    # all outcomes of a small case, one by one
    want = sum(math.prod(.2 if x else .8 for x in t) for t in itertools.product((0, 1), repeat=6) if sum(t) <= 2)
    assert c.at_most(2, 6, .2) == pytest.approx(want)
    assert c.lower_bound(100, 0) == pytest.approx(.05**.01, abs=1e-6)
    assert .92 < c.lower_bound(100, 3) < .93
    assert c.lower_bound(20, 0) == pytest.approx(.05**.05, abs=1e-6)
    assert c.extended(59, 93, .05) == pytest.approx(.95**59 + 59 * .05 * .95**92)
    assert math.log(.05) / math.log(1 - 1e-4) == pytest.approx(29955.8, abs=.5)


def test_missed_by_drawing():
    rng = np.random.default_rng(61)
    blind = rng.random(200000) < .3
    pas = blind | (rng.random((3, 200000)) > .6).all(axis=0)
    assert pas.mean() == pytest.approx(c.missed(.3, .6, 3), abs=.005)
    assert c.missed(.3, .6, 2) == pytest.approx(.3 + .7 * .16)


def test_agreement_by_hand():
    m, sd, lo, hi = g.limits(g.WATER, g.IMAGE)
    # deviations 1 -3 3 -2 -4 4 -1 2: squares 1 9 9 4 16 16 1 4 = 60; 60 / 7 = 8.571
    assert m == 10 and sd == pytest.approx(math.sqrt(60 / 7))
    assert (round(lo, 1), round(hi, 1)) == (4.3, 15.7)
    assert g.correlation(g.WATER, g.IMAGE) > .998 and g.correlation(g.WATER, 2 * g.IMAGE) == pytest.approx(g.correlation(g.WATER, g.IMAGE))
    assert 1.96 * sd < g.ALLOWED < 1.96 * sd + g.limit_doubt(sd, 8)
    rng = np.random.default_rng(1)                            # the standard error of a limit, by simulation
    d = rng.normal(0, 1, (40000, 30))
    assert (d.mean(1) + 1.96 * d.std(1, ddof=1)).std() == pytest.approx(math.sqrt(3 / 30), abs=.02)


def test_studio_by_drawing():
    rng = np.random.default_rng(2)
    n = 200000
    v = lambda true: true * (1 + rng.uniform(-.01, .01, n) + rng.normal(0, s.READING, n))**3 * (1 + rng.normal(0, s.EDGE, n))
    assert (v(1.0) - v(1.0)).std() == pytest.approx(s.difference_u("alone"), rel=.02)
    assert s.difference_u("bottle") == pytest.approx(.012)
    assert sum(s.HOURS[k] for k in s.CHOSEN) == pytest.approx(5.0) and sum(s.HOURS.values()) > s.BUDGET
    # by the normal table: 90 % needs 2 + 1.2816 standard uncertainties
    assert s.needed_u() == pytest.approx(.05 / 3.2816, rel=1e-3) and s.seen(.025) == pytest.approx(.5)
    assert s.difference_u("bottle") < s.needed_u() < s.difference_u("alone", .005)
    true, u = .05, s.difference_u("bottle")
    assert (true + rng.normal(0, u, n) > 2 * u).mean() == pytest.approx(s.seen(u), abs=.003)
    assert s.seen(s.difference_u("alone")) < .45 and s.seen(s.difference_u("bottle")) > .95


def test_numbers_of_other_chapters():
    assert read("ch59", "package_map_new_found") == .97 and read("ch57", "snr_acceptance_limit") == 86
    assert read("ch57", "temporal_snr_acceptance_limit") == 92 and read("ch58", "acceptance_gradient_change") == .6
    assert read("ch62", "bench_joint_after_change") < read("ch62", "joint_failure_goal") < read("ch62", "bench_joint_common_not_revealed")
