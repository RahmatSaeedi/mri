"""Hand calculations and second routes. A test never writes a file the book prints."""
import math

import numpy as np
import pytest
from scipy import integrate, stats

from ch06 import noise as n


def test_ten_readings_by_hand():
    m, s = n.spread(n.TEN)
    assert m == 100 and math.isclose(s, math.sqrt(776 / 9))


def test_tail_against_integral():
    for k in (1, 2, 3):
        area = integrate.quad(lambda x: math.exp(-x * x / 2) / math.sqrt(2 * math.pi), -k, k)[0]
        assert math.isclose(1 - area, n.outside(k), rel_tol=1e-6)


def test_mean_with_shared_error_from_full_covariance():
    # second route: 1' C 1 / N^2 with the whole covariance matrix
    for k in (1, 4, 16, 256):
        c = 96 * np.eye(k) + 4 * np.ones((k, k))
        assert math.isclose(math.sqrt(c.sum()) / k, n.mean_spread(k), rel_tol=1e-12)


def test_thermal_by_hand():
    assert math.isclose(n.thermal() ** 2, 4 * 1.380649e-23 * 293 * 1 * 1e4, rel_tol=1e-12)


def test_thermal_from_modes_of_a_line():
    # second route: modes of a line of length l, energy kT each, half of it moving each way
    length, v, r, band = 37.0, 2e8, 1.0, 1e4
    modes = band / (v / (2 * length))
    power = modes * n.KB * n.ROOM / 2 / (length / v)
    assert math.isclose(math.sqrt(4 * r * power), n.thermal(), rel_tol=1e-12)


@pytest.mark.parametrize("a", [0, 0.7, 2, 4])
def test_rice_against_integration_over_the_plane(a):
    # the density and the closed mean against a direct average over noise in two components
    x = np.linspace(-9, 9, 721)
    g = np.exp(-x ** 2 / 2)
    w = np.outer(g, g) / (g.sum() ** 2)
    mag = np.hypot(a + x[:, None], x[None, :])
    assert math.isclose((w * mag).sum(), n.rice_mean(a), rel_tol=2e-4)
    assert math.isclose((w * mag ** 2).sum(), a * a + 2, rel_tol=1e-6)
    assert math.isclose(integrate.quad(lambda m: n.rice_pdf(m, a), 0, 30)[0], 1, rel_tol=1e-6)
    assert math.isclose(n.rice_mean(a), stats.rice.mean(a) if a else math.sqrt(math.pi / 2), rel_tol=1e-6)


def test_weights_by_search_and_whitening():
    grid = np.linspace(-1, 2, 3001)
    var = 100 - 120 * grid + 100 * grid ** 2
    assert math.isclose(grid[var.argmin()], 0.6, abs_tol=1e-3) and math.isclose(var.min(), 64, rel_tol=1e-6)
    white = np.linalg.inv(np.array([[10, 0], [6, 8.0]]))
    assert np.allclose(white @ n.COV @ white.T, np.eye(2))
    assert math.isclose(np.linalg.norm(white @ np.array([20.0, 0])), 2.5)     # SNR after whitening = SNR of the best weights


def test_ml_rice_on_a_grid():
    g = np.linspace(0, 30, 3001)
    assert math.isclose(g[np.argmax([n.loglik_rice(a, n.ARCHIVE) for a in g])], n.ml_rice(n.ARCHIVE), abs_tol=0.02)
    assert n.ml_rice([5, 6, 7]) == 0.0


def test_echo_bound_two_routes():
    # propagation of errors against the inverse of the Fisher matrix
    for dt in (30, 110, 250):
        assert math.isclose(n.fisher_t2([10, 10 + dt], 100, math.exp(0.1), 0.1) / 100, n.t2_error(dt, 100, 10), rel_tol=1e-9)


def test_decision_by_counting():
    sens, spec, ppv, _ = n.quality(8, 2)
    assert math.isclose(ppv, 50 * sens / (50 * sens + 950 * (1 - spec)), rel_tol=1e-12)
    assert n.quality(10, 2)[2] > 0.99 > n.quality(8, 2)[2]


def test_scene_is_the_printed_one():
    f, m, e = n.scene(n.SEED, n.SPOT)
    assert round(f.max()) == 32 and int(np.argmax(f)) != n.SPOT and int(np.argmax(m)) == n.SPOT
    assert m[int(np.argmax(f))] < 4 and np.sort(m)[-2] < 7 and n.good(n.SEED)
    assert (f > f[n.SPOT]).sum() == 6 and round(m[n.SPOT], 1) == 19.9 and round(e[n.SPOT], 1) == 15.2


def test_first_image_is_not_used_again():
    # the mean must be the same when the numbers of image 1 are drawn and thrown away
    rng = np.random.default_rng(n.SEED)
    rng.standard_normal((2, 1, 100, 2))
    a, b = rng.standard_normal((16, 100, 2)), rng.standard_normal((16, 100, 2))
    x = (a + 1j * b) @ np.array([[10, 6], [0, 8.0]])
    y = x[:, :, 0] - .6 * x[:, :, 1]
    y[:, n.SPOT] += 20 * np.exp(.7j)
    assert np.allclose(np.abs(y.mean(axis=0)), n.scene(n.SEED, n.SPOT)[1])


def test_spacing_by_search():
    d = np.linspace(1, 200, 19901)
    assert math.isclose(d[np.argmax(np.exp(-d / 100) - np.exp(-d / 20))], n.best_spacing(), abs_tol=0.02)


def test_brightest_pixel_exactly_32():
    # density of the largest of 100 by numerical derivative of its distribution function, dry against one pixel of 20
    dry = lambda t: stats.rayleigh.cdf(t / 10) ** 100
    wet = lambda t: stats.rayleigh.cdf(t / 10) ** 99 * stats.rice.cdf(t / 10, 2)
    q = (wet(32.01) - wet(31.99)) / (dry(32.01) - dry(31.99))
    assert math.isclose(q, 0.969, abs_tol=1e-3) and math.isclose(.05 * q / (.05 * q + .95), 0.0485, abs_tol=1e-4)


def test_tail_of_twelve_by_convolution():
    h = 1 / 400
    p = np.ones(400)
    q = p.copy()
    for _ in range(11):
        q = np.convolve(q, p) * h
    x = (np.arange(q.size) + 6) * h                     # sum of 12 numbers from 0 to 1
    assert math.isclose(2 * q[x < 2].sum() * h, n.TAIL12, rel_tol=0.03)


def test_liquid_ratio_against_plug_in():
    # with the first signal known, the ratio of two Rice densities must have the same order of magnitude
    m, e = 20.0, 20 * math.exp(-.4)
    plug = stats.rice.pdf(e / 2, m * math.exp(-.4) / 2) / stats.rice.pdf(e / 2, m * math.exp(-2) / 2)
    assert abs(math.log10(plug / n.liquid_ratio(m, e))) < 0.5


def test_window_weights():
    h = np.array([.25, .5, .25])
    assert h @ h == 0.375 and math.isclose((h[:2] @ h[1:]) / (h @ h), 2 / 3)
