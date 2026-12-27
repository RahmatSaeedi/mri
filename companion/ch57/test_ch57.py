"""Printed numbers of chapter 57 against a hand calculation, another route or their owner chapter."""
import math
import os

import numpy as np
import pytest

from bookdata import read
from ch57 import measure as m
from ch57 import series as q

HERE = os.path.dirname(os.path.abspath(__file__))


@pytest.fixture(scope="module")
def story():
    with open(os.path.join(HERE, "expected", "seed.txt")) as fh:
        return q.images(int(fh.read()))


def test_values_of_other_chapters():
    assert read("ch29", "bench_bore_resistance") == 0.364
    assert read("ch33", "bench_coil_voltage_20uT") == 530 and read("ch33", "bench_coil_current_20uT") == 0.118
    assert read("ch33", "bench_peak_power_20uT") == 0.66
    assert read("ch11", "larmor_frequency_bench") == 2128874 and read("ch11", "larmor_frequency_clinical") == 127732435
    assert read("ch13", "bench_path_time") == 0.07516
    assert read("ch34", "chain_noise_figure") == pytest.approx(0.571)
    assert read("ch27", "bench_drift_rate") == 1.14
    assert read("ch41", "calibration_number_fit_error") == 0.008
    assert read("ch29", "clinical_y_eddy_after_1ms") == 0.013


def test_story(story):
    a, b = story[0][q.square(20)], story[1][q.square(20)]
    assert a.size == 400
    assert (a.mean(), b.mean()) == pytest.approx((976.0, 1003.7), abs=.05)
    assert (a - b).std(ddof=1) == pytest.approx(13.97, abs=.005)
    assert math.sqrt(2) * 989.85 / 13.97 == pytest.approx(100.2, abs=.05)
    assert q.two_images(story[0], story[1]) == pytest.approx(100.2, abs=.05)
    p = story[:, 32, 26]
    assert (p.mean(), p.std(ddof=1)) == pytest.approx((998.8, 19.57), abs=.05)
    assert 1 / q.fluctuation(story) == pytest.approx(51.0, abs=.05)
    assert 100 * q.fluctuation(story, 20) == pytest.approx(1.70, abs=.005)
    assert q.with_tube(story) == pytest.approx(99.6, abs=.05) and q.disc(q.TUBE).sum() == 69
    assert q.without_trend(story) == pytest.approx(51.1, abs=.05)
    assert q.background(story[0]) * 100.6 == pytest.approx(976, rel=.001)
    assert read("ch57", "snr_two_images") == 100.2 and read("ch57", "snr_pixel_series") == 51.0
    assert read("ch57", "region_fluctuation") == 1.70 and read("ch57", "snr_with_reference_tube") == 99.6


def test_second_route_by_subtraction(story):
    """Pixel fluctuation less the common part gives the noise of one image, without any difference of images."""
    own = math.sqrt(q.fluctuation(story)**2 - q.fluctuation(story, 20)**2)
    assert 1 / own == pytest.approx(102, abs=1.5)


def test_region_rule_has_both_outcomes():
    """The test can fail: without the common factor the fluctuation of 400 pixels falls to one twentieth."""
    s = q.images(5, common=0.0)
    assert q.fluctuation(s, 1) / q.fluctuation(s, 20) == pytest.approx(20, rel=.25)
    s = q.images(5)
    assert q.fluctuation(s, 1) / q.fluctuation(s, 20) < 1.4


def test_difference_does_not_see_the_common_factor():
    rng = np.random.default_rng(1)
    n1, n2 = rng.normal(0, 10, (2, 400))
    assert (1.03 * 1000 + n2 - 1000 - n1).std() == pytest.approx((n2 - n1).std())
    first, second = [1010, 995, 1005, 990], [1035, 1030, 1025, 1030]          # the four pixels printed in the lesson
    d = np.subtract(second, first)
    assert list(d) == [25, 35, 20, 40] and d.mean() == 30 and d.std(ddof=1) == pytest.approx(9.13, abs=.005)
    assert 9.13 / math.sqrt(2) == pytest.approx(6.5, abs=.05)


def test_readings_and_budget():
    rng = np.random.default_rng(0)
    x = .2 + rng.normal(0, .003, (4000, 100)).mean(axis=1)
    assert math.sqrt((x**2).mean()) == pytest.approx(m.mean_error(.2, .003, 100), rel=.001)
    g, r, v = rng.uniform(-.02, .02, 200000), rng.uniform(-.01, .01, 200000), rng.normal(0, .005, 200000)
    p = (1 + g + v)**2 / (1 + r)
    assert 100 * p.std() == pytest.approx(2.58, abs=.02)
    e1, e2 = rng.normal(0, .005, (2, 200000))
    assert 100 * ((1 + g + e1) / (1 + g + e2)).std() == pytest.approx(.71, abs=.01)
    assert 100 * ((1 + g + e1) * (1 + g + e2)).std() == pytest.approx(2.42, abs=.02)


def test_limit():
    rng = np.random.default_rng(2)
    for true, bare, guard in ((80, 50, 1.7), (90, 99.9, 89.5), (76, 6.9, 0)):
        s = true / np.sqrt(rng.chisquare(399, 100000) / 399)              # real estimate of a standard deviation
        assert 100 * np.mean(s >= 80) == pytest.approx(bare, abs=2.5)
        assert 100 * np.mean(s >= 86) == pytest.approx(guard, abs=2.5)
    assert 80 * (1 + 2 / math.sqrt(2 * 399)) < 86 and 80 * (1 + 2 / math.sqrt(2 * 99)) < 92


def test_scope_by_simulated_filter():
    f, band = 127.732e6, 100e6
    dt = 1e-11
    t = np.arange(0, 2e-7, dt)
    y, out, k = 0.0, [], 1 - math.exp(-2 * math.pi * band * dt)
    for v in np.sin(2 * math.pi * f * t):
        y += k * (v - y)
        out.append(y)
    assert max(out[len(out) // 2:]) == pytest.approx(m.one_pole(f, band), abs=.01) and m.one_pole(f, band) == pytest.approx(.616, abs=.001)
    assert math.log(9) / (2 * math.pi) == pytest.approx(.35, abs=.001)
    rate = 1e5 / .07516
    n = np.arange(400) / rate
    assert np.cos(2 * math.pi * 2128874 * n) == pytest.approx(np.cos(2 * math.pi * m.seen_frequency(2128874, rate) * n), abs=1e-6)
    assert m.seen_frequency(2128874, rate) == pytest.approx(.532e6, abs=1e3)


def test_probe():
    x = 530 / .118
    c = 1 / (2 * math.pi * 2128874 * x)
    assert c * 1e12 == pytest.approx(16.6, abs=.05)
    assert 2.129 * math.sqrt(16.6 / 28.6) == pytest.approx(1.62, abs=.005) and 2.129 * math.sqrt(16.6 / 40.6) == pytest.approx(1.36, abs=.005)
    assert m.without_probe(1.62, 1.36) == pytest.approx(2.125, abs=.001)


def test_plane():
    raw = [m.raw(g, .05, .9, .1) for g in (-1, 1, 0)]
    assert m.three_standards(*raw) == pytest.approx((.05, .9, .1))
    assert m.corrected(.141, .05, .9, .1) == pytest.approx(.1, abs=.0005)
    for g in (.3 + .4j, -.2j):                                     # points that are not standards
        assert m.corrected(m.raw(g, .05, .9, .1), .05, .9, .1) == pytest.approx(g)
    # the cable as a transmission line, without reflection coefficients
    f, length = 2128874, 3
    b = 2 * math.pi * f / (.66 * 299792458) * length
    z = 92.857
    line = 50 * (z + 50j * math.tan(b)) / (50 + 1j * z * math.tan(b))
    seen, turn = m.through_cable(.3, f, length)
    assert m.impedance(seen) == pytest.approx(line, rel=1e-4) and turn == pytest.approx(23.2, abs=.05)
    assert abs(m.through_cable(.5, f, 3, 3)[0]) == pytest.approx(.25, abs=.002)


def test_spectrum():
    z = np.random.default_rng(4).exponential(size=2_000_000)
    assert -10 * np.log10(z).mean() == pytest.approx(2.51, abs=.02) and m.LOG_ERROR == pytest.approx(2.507, abs=.001)
    assert [m.noise_level(b, 20) for b in (1e3, 1e4, 1e5)] == pytest.approx([-124, -114, -104], abs=.05)
    assert 0.571 - m.LOG_ERROR == pytest.approx(-1.94, abs=.005)


def test_droplet_by_summing_a_sphere():
    g = np.linspace(-1, 1, 61)
    x, y, z = np.meshgrid(g, g, g)
    inside = x * x + y * y + z * z <= 1
    for k in (250, 500, 1000):
        assert np.cos(2 * math.pi * k * .5e-3 * z[inside]).mean() == pytest.approx(m.droplet(k, .5e-3), abs=.02)


def test_phantom():
    from scipy.special import jn_zeros
    assert jn_zeros(1, 1)[0] == pytest.approx(3.8317, abs=1e-4) and jn_zeros(0, 1)[0] == pytest.approx(2.4048, abs=1e-4)
    assert .04**2 / (3.8317**2 * 1e-6) == pytest.approx(109, abs=.5)
    assert 1 / (.4 + 20.46 * .421) == pytest.approx(.111, abs=.001)


def test_examples():
    best = {n: m.rss(4 / math.sqrt(n), 1.14 * (n - 1) / 2 / math.sqrt(3), 2.129 / math.sqrt(3)) for n in (1, 4, 16)}
    assert best == pytest.approx({1: 4.18, 4: 2.55, 16: 5.18}, abs=.01)
    assert 10 * math.log10(m.noise_factor(15, 14)) == pytest.approx(1.18, abs=.005)
    assert .08 * 10**(3 / 20) == pytest.approx(.113, abs=.0005)
    assert 180 * (1 + .67 / 1.33) == pytest.approx(271, abs=.5)
    assert math.sqrt(2) * 980 / 19.4 == pytest.approx(71.4, abs=.05)


def test_flip_angle_cannot_be_the_cause():
    assert 100 * (1 - math.cos(math.pi / 2 * .008)) < .01
    assert 1 - math.sin(math.pi / 2 * 1.117) == pytest.approx(.017, abs=.0005)


def test_answer_lesson(story):
    a, b = story[0][q.square(20)], story[1][q.square(20)]
    assert (b.mean() - a.mean()) / (13.97 / 20) == pytest.approx(40, abs=.5)
    pairs = [q.two_images(story[k], story[k + 1]) for k in range(0, 100, 2)]
    assert np.mean(pairs) == pytest.approx(100, abs=.5)
    assert 1 / math.sqrt(1.96**2 - 1.70**2) * 100 == pytest.approx(102, abs=.6)
    others = [story[:, r, c].mean() / story[:, r, c].std(ddof=1) for r, c in
              ((25, 20), (25, 32), (39, 20), (39, 32), (32, 14), (32, 38), (20, 26), (44, 26), (28, 23))]
    assert (min(others), max(others)) == pytest.approx((42.4, 55.0), abs=.05)
    clean = q.images(145, common=0.0)
    assert 100 * q.fluctuation(clean, 20) == pytest.approx(.052, abs=.001)


def test_nickel_bottle_moves_little():
    c = (1 / .3 - .4) / .66
    assert 1e3 / (.4 + .59 * c) == pytest.approx(331, abs=1)


def test_exercise_with_a_steady_drift():
    s = q.images(3, common=0.0) * np.linspace(1.03, .97, 100)[:, None, None]
    assert 100 * q.fluctuation(s, 20) == pytest.approx(1.75, abs=.05)          # far above 0.05: shared by all pixels
    assert q.without_trend(s) == pytest.approx(100, abs=15) and 1 / q.fluctuation(s) < 60
    assert q.two_images(s[0], s[1]) == pytest.approx(100, abs=10)


def test_background_tells_gain_from_pulse(story):
    """A change of the receiver gain also moves the empty background; a change of the signal alone does not."""
    assert q.moves_together(story) == pytest.approx(.82, abs=.005) == read("ch57", "background_correlation")
    for k in (400, 401, 402):
        assert q.moves_together(q.images(k)) > .7 and abs(q.moves_together(q.images(k, signal_only=True))) < .35


def test_prediction_before_the_look():
    assert math.sqrt(1.96**2 - 1.00**2) == pytest.approx(1.69, abs=.005)
    assert (1.96 / 1.70)**2 == pytest.approx(1.33, abs=.005)


def test_tube_on_a_new_series():
    s = q.images(146)
    assert q.with_tube(s) == pytest.approx(102.3, abs=.05) == read("ch57", "snr_with_reference_tube_new_series")
    assert 1 / q.fluctuation(s) == pytest.approx(58.3, abs=.05)


def test_two_state_method_by_simulated_powers():
    """Noise of source and amplifier added as voltages, powers averaged, then averaged as decibels."""
    rng = np.random.default_rng(8)
    n, own = 400000, 1.311 - 1

    def power(source):
        z = rng.normal(size=(4, n))
        return ((np.sqrt(source) * z[0] + np.sqrt(own) * z[1])**2 + (np.sqrt(source) * z[2] + np.sqrt(own) * z[3])**2) / 2
    hot, cold = power(1 + 10**1.5), power(1)
    y = hot.mean() / cold.mean()
    assert 10**1.5 / (y - 1) == pytest.approx(1.311, abs=.01) and 10 * math.log10(y) == pytest.approx(14, abs=.05)
    logs = 10 * np.log10(hot).mean() - 10 * np.log10(cold).mean()
    assert logs == pytest.approx(10 * math.log10(y), abs=.03)                  # the 2.51 dB cancel
    assert math.hypot(.20, .10) == pytest.approx(.224, abs=.001)


def test_sensitivity_of_the_extrapolation():
    f0 = m.without_probe(1.623, 1.362)
    a = m.without_probe(1.633, 1.362) - f0
    b = m.without_probe(1.623, 1.372) - f0
    assert math.hypot(a, b) == pytest.approx(.06, abs=.003)


def test_line_through_the_drift():
    rng = np.random.default_rng(9)
    k = np.arange(16)
    v = [np.polyfit(k, 1.14 * k + rng.normal(0, 4, 16), 1)[1] for _ in range(4000)]
    assert np.std(v) == pytest.approx(1.91, abs=.08) and np.mean(v) == pytest.approx(0, abs=.1)


def test_correlated_noise_between_two_images():
    rng = np.random.default_rng(10)
    c, a, b = rng.normal(size=(3, 200000))
    assert (math.sqrt(.5) * (a - b)).std() == pytest.approx(1.0, abs=.01)     # half of the variance shared: variance 1, not 2
