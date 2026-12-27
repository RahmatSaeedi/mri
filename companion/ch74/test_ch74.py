"""Second routes to the numbers of chapter 74. Writes no file."""
import math
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bookdata import read  # noqa: E402
from ch74 import clinic as A  # noqa: E402


@pytest.fixture(scope="module")
def gr():
    return A.groups(count=300)


def test_t2_series_against_chapter_16():
    s = A.C.turbo((840, 70, .70), 4000)
    assert A.signals(A.WHITE)[0] == pytest.approx(float(s), rel=.01)
    f = A.C.flair((840, 70, .70))
    assert A.signals(A.WHITE)[1] == pytest.approx(float(f), rel=.01)


def test_only_the_t2_series_can_go(gr):
    for miss in A.SERIES:
        t = A.table(gr, [k for k in A.SERIES if k != miss])
        assert (min(t.values()) >= 1) == (miss == "T2")


def test_t2_never_is_the_best_series(gr):
    """For no pair does the T2 series give a larger margin than the best of the others."""
    alone = {k: A.table(gr, [k]) for k in A.SERIES}
    for p in A.PAIRS:
        assert alone["T2"][p] <= max(alone[k][p] for k in A.SERIES if k != "T2")


def test_twins_by_direct_noise():
    """F and B: a judge who sees only T2, FLAIR and diffusion is wrong half of the time; with GRE never."""
    rng = np.random.default_rng(5)
    snr = A.ratios()
    a, b = (A.signals((950, 80, .74, .45, star)) for star in (50, 10))
    x = a + rng.normal(size=(4000, 5)) / snr
    far = lambda c, use: sum(((x[:, i] - c[i]) * snr[i]) ** 2 for i in use)
    blind, full = (far(b, u) - far(a, u) for u in ((0, 1, 2, 3), (0, 1, 2, 3, 4)))
    assert np.all(blind == 0)                      # nothing to choose by
    assert np.mean(full < 0) == 0


def test_diffusion_map_noise():
    rng = np.random.default_rng(6)
    snr = A.ratios()
    s = A.signals(A.EXAMPLE["W"])
    z = [np.abs(s[i] + (rng.normal(size=40000) + 1j * rng.normal(size=40000)) / snr[i]) for i in (2, 3)]
    assert np.log(z[0] / z[1]).std() == pytest.approx(A.with_map(s, snr)[1][0, 5], rel=.03)


def test_ball_shares_against_a_radial_integral():
    """Middle pixel, border of two slices: chord integral over the square in polar coordinates."""
    p = (np.arange(4000) + .5) / 4000 * math.pi / 4
    for d, printed in ((2, .18), (3, .29), (4, .39), (8, .80)):
        edge = np.minimum(.5 / np.cos(p), d / 2)
        half = 8 * np.mean(((d * d / 4) ** 1.5 - np.maximum(d * d / 4 - edge ** 2, 0) ** 1.5) / 3) * math.pi / 4
        assert half / 5 == pytest.approx(A.shares(d, 1.0, 5.0, (0, 0, 2.5)).max(), abs=.002)
        assert half / 5 == pytest.approx(printed, abs=.005)
        assert half / 5 <= d / 2 / 5                       # cannot be filled further than the ball reaches


def test_ball_volume_and_limits():
    for d in (2.0, 3.0, 9.0):
        assert A.shares(d, 1.0, 5.0).sum() * 5 == pytest.approx(math.pi * d ** 3 / 6, rel=.005)
    one, two = (A.detect(d, 1, 1, .5) for d in (12.0, 24.0))     # thin slices: energy grows as the volume
    assert two / one == pytest.approx(2 ** 1.5, rel=.03)


def test_healthy_scatter_loses_the_pair_with_and_without_t2():
    for keep in (("FLAIR", "GRE", "DWI"), tuple(A.SERIES)):
        t = A.refined(keep, healthy=A.SCATTER, count=100)
        assert [p for p in t if t[p] < 1] == ["HF"]


def test_at_half_the_noise_ratio_t2_does_save_a_pair():
    lost = [[p for p, v in A.refined(k, unit=30).items() if v < 1] for k in (("FLAIR", "GRE", "DWI"), tuple(A.SERIES))]
    assert lost == [["HF", "WP"], ["HF"]]


def test_threshold_by_drawing():
    rng = np.random.default_rng(7)
    m = np.array([rng.normal(size=10000).max() for _ in range(2000)])
    assert np.mean(m > A.quantile(1 / 1e4)) == pytest.approx(1 - math.exp(-1), abs=.04)


def test_positive_value_by_counting():
    rng = np.random.default_rng(8)
    n = 400000
    ill = rng.random(n) < .2
    pos = np.where(ill, rng.random(n) < 22 / 23, rng.random(n) < .133)
    a, b = A.after(.2, 22 / 23, .867)
    assert ill[pos].mean() == pytest.approx(a, abs=.01)
    assert ill[~pos].mean() == pytest.approx(b, abs=.003)


def test_shift_by_a_transform():
    """A point with an extra frequency, read line by line and transformed, lands where the rule says."""
    n, bw = 112, A.phase_bandwidth()
    k = np.arange(n) - n // 2
    step = 1 / (bw * n)                            # time between neighbouring k lines (acceleration included)
    f = 6 * bw
    data = np.exp(-2j * np.pi * k * 10 / n) * np.exp(-2j * np.pi * f * k * step)
    im = np.abs(np.fft.fftshift(np.fft.ifft(np.fft.ifftshift(data))))
    assert im.argmax() - n // 2 in (16, -16)


def test_handover():
    assert read("ch74", "protocol_three_time") < A.LIMIT < read("ch74", "protocol_four_time")
    assert read("ch73", "false_alarm_two_sd") == pytest.approx(A.tail(2), abs=1e-4)
