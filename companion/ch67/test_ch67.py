"""Chapter 67: sums by hand, a second route for each formula, and the printed claims."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import service as s  # noqa: E402


def test_bars_by_hand():
    a, b = s.drawing(), s.drawing_b()
    assert s.hours(a["stage"][1]) == 1 + 12 + 144 + 2 + 4 + 6 + 2 + 6 + 4
    assert s.total(a) == 16 * 16.5 + 9 * 53.5 + 6 * 59 + 5 * 181 + 4 * 55.5 == 2226.5
    assert s.total(b) == 1145.5 and s.failures(b) == s.failures(a) + 6
    assert math.isclose(sum(s.by_part(a).values()), s.total(a))


def test_single_changes_by_hand():
    base = s.total(s.drawing())
    gain = {k: base - s.total(s.drawing((k,))) for k in ("same", "name", "reach", "settings", "fast", "fans", "all")}
    assert math.isclose(gain["same"], 5 * (144 + 1 + 5))
    assert math.isclose(gain["name"], 24 * 16.5 + 16 * .5)
    assert math.isclose(gain["reach"], 16 * .25 + 9 * 1.5 + 6 * 2.5 + 5 * (4.5 + 2) + 4 * .5)
    assert math.isclose(gain["settings"], 9 + 6 * 3.5 + 5 * 5 + 4 * 2.5)
    assert math.isclose(gain["fast"], 30.5 / 2) and math.isclose(gain["fans"], 8 * 16.5) and math.isclose(gain["all"], base / 2)


def test_availability_against_alternating_random_times():
    rng = np.random.default_rng(1)
    for down in (rng.exponential(55, 200000), rng.lognormal(math.log(55) - .72, 1.2, 200000), np.full(200000, 55.)):
        up = rng.exponential(2000, 200000)
        assert abs(up.sum() / (up.sum() + down.sum()) - s.availability(2000, 55)) < .0008   # only the means count


def test_series_against_events():
    rng, rates, downs = np.random.default_rng(2), (1 / 500, 1 / 900), (20., 70.)
    n = 200000
    up = rng.exponential(1 / sum(rates), n)
    down = np.where(rng.random(n) < rates[0] / sum(rates), rng.exponential(downs[0], n), downs[1])
    assert abs(up.sum() / (up.sum() + down.sum()) - s.series(rates, downs)) < .001


def test_suspects_and_naming():
    n = 6
    assert math.isclose(s.one_by_one(n), np.mean([1, 2, 3, 4, 5, 5]))
    assert math.isclose(s.halving(8), 3) and math.isclose(s.halving(6), 8 / 3)
    assert math.isclose(s.naming_gain(1), 16.5) and abs(s.naming_gain(18.5 / 35)) < 1e-9


def test_best_cut_is_the_smallest():
    values = {n: s.lost_by_cut(n) for n in range(1, 60)}
    assert min(values, key=values.get) == 7


def test_symmetric_phantom_hides_the_plug():
    for state in ("swapped", "reversed"):
        assert not s.differs(s.DISK, state) and s.differs(s.DISK + s.MARK, state)
    assert not s.differs(s.DISK + [(.5, .5)], "swapped")             # a mark on the diagonal is blind for the swap
    assert not s.differs(s.DISK + [(0., .5)], "reversed")


def test_published_sums():
    hours = sum(v[1] for v in s.LINAC.values())
    assert abs(s.LINAC["C"][1] / hours - .746) < .001 and abs(60 * 965.4 / 171 - 338.8) < .2


def test_vary_leaves_the_assumptions_untouched():
    before = s.total(s.drawing())
    win = s.vary(200)
    assert math.isclose(s.total(s.drawing()), before) and math.isclose(sum(win.values()), 1)


def test_message_that_is_sometimes_wrong():
    assert math.isclose(s.naming_all(1), 404)
    by_hand = 19 * (16.5 - .1 * 35) + 5 * (16.5 - .1 * 149) + 16 * (.5 - .1 * 1)   # a wrong name: search, wait, isolate again
    assert math.isclose(s.naming_all(.9), by_hand)
    assert math.isclose(5 * (s.equal_wait(1) + 6), 404, rel_tol=1e-6)


def test_shift_clock():
    day = s.DAY_SHIFT
    assert s.after_work(9, 3, day) == 12                     # Monday 9 to 12
    assert s.after_work(16, 3, day) == 24 + 10               # one hour on Monday, two on Tuesday
    assert s.after_work(4 * 24 + 16, 2, day) == 7 * 24 + 9   # over the weekend
    for change in ("", "same", "name", "reach", "settings", "fast"):   # without a night: the first model again
        assert math.isclose(s.shift_total(s.ROUND_THE_CLOCK, change), s.total(s.drawing((change,))), rel_tol=1e-9)
    assert math.isclose(s.shift_total(s.ROUND_THE_CLOCK, "name", .9), s.total(s.drawing()) - s.naming_all(.9), rel_tol=1e-9)


def test_first_place_survives_the_shift():
    base = s.shift_total(s.DAY_SHIFT)
    gain = {k: base - s.shift_total(s.DAY_SHIFT, k) for k in ("same", "name", "fans", "reach", "settings", "fast")}
    assert max(gain, key=gain.get) == "same" and gain["reach"] > 3 * 67


def test_weibull_mean_and_median():
    t = np.random.default_rng(3).weibull(.50589, 400000) * 69.84
    mean, med = s.weibull(.50589, 69.84)
    assert abs(np.median(t) / med - 1) < .02 and abs(t.mean() / mean - 1) < .02 and round(mean) == 137
