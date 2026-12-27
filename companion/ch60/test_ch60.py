"""Printed numbers of chapter 60 against a hand calculation, another route or a published table."""
import math

import numpy as np
import pytest

from ch60 import rules as r
from ch60 import scene as s
from ch60 import sure

SEED = 372589


def test_story_meets_its_conditions():
    x, _ = s.series(SEED)
    assert s.accept(x)
    assert x.min() > s.NEED and np.flatnonzero(x < 94).tolist() == [25]
    assert s.change_day(x[20:], 21) == (42, 37)


def test_sum_by_hand():
    ten = [101, 98, 100, 102, 97, 96, 99, 96, 97, 95]
    assert r.running_sum(ten, 100, 1) == [0, 1, 0, 0, 2, 5, 5, 8, 10, 14]


def test_run_lengths_against_the_nist_table():
    # NIST/SEMATECH e-Handbook, one-sided, allowance 0.5: limit 4 and 5; single limit of three
    for shift, four, five, single in ((0, 336, 930, 371), (1, 8.38, 10.4, 44), (1.5, 4.75, 5.75, 15), (2, 3.34, 4.01, 6.30), (3, 2.19, 2.57, 2.0)):
        assert r.sum_days(shift, h=4.0) == pytest.approx(four, rel=.01)
        assert r.sum_days(shift, h=5.0) == pytest.approx(five, rel=.01)
        assert r.single_days(shift) == pytest.approx(single, rel=.01)


def test_the_cell_of_the_nist_table_that_differs():
    # the page prints 30.0 for a change of 0.5 s with limit 5; chain and simulation give 38
    assert r.sum_days(.5, h=5.0) == pytest.approx(38.0, abs=.1)
    assert r.simulate(.5, r.Mixed(total=5.0), seed=17).mean() == pytest.approx(38.0, rel=.04)


def test_second_method_finds_the_same_day():
    d, w = sure.likelihood(s.series(SEED)[0])
    assert d[w.argmax()] == 37 and w[(d >= 34) & (d <= 42)].sum() > .9


def test_alarm_routine_against_the_hand_rule():
    x = s.series(SEED)[0]
    a, f = sure.alarms(((100 - x[20:]) / 2)[None, :])
    assert (a[0] + 21, f[0] + 21) == (42, 37)


def test_a_healed_contact_acquits_the_cable():
    # both cables good, difference scatters by 0.56: more than 1.1 in about 2.5 % of the tests
    assert r.tail(1.1 / (1.77 * math.sqrt(2 / 20))) == pytest.approx(.025, abs=.002)


def test_chain_against_simulation():
    for shift in (.5, 1.25):
        days = r.simulate(shift, r.Mixed(total=5.0), seed=9)
        assert days.mean() == pytest.approx(r.sum_days(shift), rel=.05)


def test_false_alarms_a_year():
    assert r.YEAR / r.single_days(0) == pytest.approx(250 * .0027, abs=.01)
    assert 250 * (1 - .9973**20) == pytest.approx(13.2, abs=.1)
    assert 1 - .9973**40 == pytest.approx(.10, abs=.005)
    assert r.both(0) == pytest.approx(465, rel=.01)


def test_scatter_from_its_parts():
    assert s.PIXEL_PART == pytest.approx(.0177, abs=5e-5)
    assert math.sqrt(1.77**2 + .8**2 + .28**2) == pytest.approx(1.96, abs=.01)
    x = np.array([s.series(k)[0][:20] for k in range(400)])
    assert x.std() / x.mean() == pytest.approx(.0196, rel=.03)


def test_power_of_the_contact():
    assert 1 - .975**2 == pytest.approx(.049, abs=.001)


def test_readjusting_without_a_walk_adds_the_scatter():
    error, seen = s.readjust(0.0, "always")
    assert error == pytest.approx(.5, rel=.02) and seen == pytest.approx(.5 * math.sqrt(2), rel=.02)
    never, limit, always = (s.readjust(.3, p)[0] for p in ("never", "limit", "always"))
    assert always < limit < never


def test_wrong_slope_takes_a_part_of_the_change():
    t, seen, f, slope = s.frequency()
    whole = np.polyfit(seen, f, 1)[0]
    assert slope == pytest.approx(-2555, abs=1) and abs(whole) > 1.04 * abs(slope)
    left = f - slope * seen
    assert left[54:].mean() - left[:54].mean() == pytest.approx(-600, abs=60)


def test_room_thermometer():
    assert 2 * (1 - math.exp(-1800 / 4470)) == pytest.approx(.66, abs=.01)
