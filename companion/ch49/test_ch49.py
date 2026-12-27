"""Checks of chapter 49 by hand calculation or a second route."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import outline as o  # noqa: E402
import pixels as p  # noqa: E402


def cap(n):
    m = np.zeros((1, 40, 40), bool)
    m.flat[:n] = True
    return m


def test_ellipse_formula_agrees_with_counting():
    """Mean brightness of the picture = area of the ellipse; a fine drawing gives the same k-space."""
    k = o.ellipse(20, 15, 3, -5)
    assert math.isclose(k[32, 32].real * o.PIXEL ** 2, math.pi * 300, rel_tol=1e-12)
    f = (np.arange(2048) - 1024) * 128 / 2048
    x, y = np.meshgrid(f, f)
    fine = np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(((x - 3) / 20) ** 2 + ((y + 5) / 15) ** 2 < 1))) / 1024
    assert abs(fine[1024 - 6:1024 + 7, 1024 - 6:1024 + 7] - k[26:39, 26:39]).max() < .5


def test_share_adds_up_to_the_volume():
    _, share = o.scan()
    assert math.isclose(share.sum() * o.VOXEL, o.gel_volume(o.AXES), rel_tol=.01)


def test_overlap_by_hand():
    a, b = cap(500), cap(460)
    assert math.isclose(o.overlap(a, b), 920 / 960)


def test_bounds_of_volume_for_one_overlap():
    """Overlap D allows volume ratios from D/(2 - D) to (2 - D)/D, and not one pixel more."""
    d, n = .93, 1000
    ratios = [m / n for m in range(1, 1600) if 2 * min(m, n) / (m + n) >= d]
    assert abs(min(ratios) - d / (2 - d)) < .002 and abs(max(ratios) - (2 - d) / d) < .002


def test_smoothing_moves_a_curved_edge():
    """Half level of a smoothed disc moves inward by about s^2/(2R)."""
    r, s = 10.0, 1.3
    g = np.arange(-24, 24, .1)
    x, y = np.meshgrid(g, g)
    from scipy.ndimage import gaussian_filter
    disc = gaussian_filter((np.hypot(x, y) < r) * 1.0, s / .1)
    edge = math.sqrt((disc > .5).sum() * .01 / math.pi)      # radius from the area of the new disc
    assert abs((r - edge) - s ** 2 / (2 * r)) < .01


def test_moved_picture_in_the_plane_has_the_same_data():
    clean, _ = o.scan()
    k = np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(clean[5])))
    moved = o.ellipse(o.BOTTLE, o.BOTTLE, 1.0, 0)            # half a pixel
    assert np.allclose(moved, o.BOTTLE_K * np.exp(-2j * np.pi * o.KX), atol=1e-9)
    assert k.shape == (64, 64)


def test_two_layers_and_one_give_the_same_slices():
    assert abs(p.slices(0) @ (p.TWO - p.ONE)).max() == 0
    assert abs(p.slices(1) @ (p.TWO - p.ONE)).max() > .09


def test_noise_floor():
    rng = np.random.default_rng(0)
    for a in (0, 2, 5):
        m = abs(a + rng.normal(size=400000) + 1j * rng.normal(size=400000))
        assert abs(m.mean() - p.mean_magnitude(float(a))) < .01
        assert abs((m ** 2).mean() - 2 - a ** 2) < .06


def test_training_learns_a_simple_rule():
    rng = np.random.default_rng(1)
    x = rng.normal(0, .2, (4000, 49))
    t = (x.mean(1) > 0) * 1.0
    net = o.train(x, t, rng, steps=800)
    assert np.mean((o.forward(net, x)[1] > .5) == t) > .95


def test_interval_of_a_limit():
    """Numbers of a chi-square table for 20 degrees of freedom: 34.17 and 9.591."""
    low, high = o.interval(2.29, 20)
    assert abs(low - 2.29 * math.sqrt(20 / 34.17)) < .001 and abs(high - 2.29 * math.sqrt(20 / 9.591)) < .001


def test_small_false_spot_is_missed_by_the_95_percent_distance():
    a = np.zeros((o.SLICES, o.N, o.N), bool)
    a[2:8, 22:42, 22:42] = True
    b = a.copy()
    b[4, 5:9, 5:9] = True
    assert o.edge_distance(b, a) == 0 and o.edge_distance(b, a, 1) > 30


def test_scatter_of_the_outline_by_hand():
    """s.d. of the edge: 0.75 * sqrt(5) / 3 = 0.56 pixel."""
    rng = np.random.default_rng(3)
    level = [o.by_hand(np.array([20., 20., 18.]), (0, 0, 0), rng)[5].sum() for _ in range(300)]
    radius = np.sqrt(np.array(level) / math.pi)              # a mean over the angle: only the constant part, 0.25
    assert abs(radius.std() - .25) < .04
