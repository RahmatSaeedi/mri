"""Second routes and limiting cases for chapter 17."""
import math

import numpy as np
import pytest
from scipy.integrate import quad

from ch17 import quantify as q


def test_rice_mean_against_samples():
    r = np.random.default_rng(1)
    for a in (0, 1.15, 5):
        x = np.hypot(a + r.standard_normal(400000), r.standard_normal(400000))
        assert q.rice_mean(a) == pytest.approx(x.mean(), abs=.005)


def test_inversion_against_stepped_equation():
    """Inversion with efficiency 0.95, wait TI, 90 degree readout, wait TR - TI, repeated."""
    t1, tr, ti, m = 840., 5000., 700., 1.0
    grow = lambda m, t: 1 + (m - 1) * math.exp(-t / t1)
    for _ in range(5):
        seen = grow(-.95 * m, ti)
        m = grow(0.0, tr - ti)
    assert seen == pytest.approx(q.recovery(ti, t1, tr, .95), abs=1e-12)


def test_two_angles_exact_and_small_angle_rule():
    f = lambda a: q.ernst(840, 10, math.radians(a))
    assert q.two_angles(f(4), f(20), math.radians(4), math.radians(20), 10) == pytest.approx(840)
    assert q.vfa(840, f=.95) == pytest.approx(.95 ** 2 * 840, rel=.01)


def test_graph_against_isochromats():
    a, t1, t2, tr, n = 20, 300., 40., 10., 60
    i = np.arange(n)
    ph = np.radians((117 * i * (i + 1) / 2) % 360)
    g = q.graph(t1, t2, [math.radians(a)] * n, tr, ph)[0]
    w = 2 * math.pi * (np.arange(400) + .5) / 400
    mp, mz = np.zeros(400, complex), np.ones(400)
    for k in range(n):
        u = np.exp(1j * ph[k])
        x = mp / u
        c, s = math.cos(math.radians(a)), math.sin(math.radians(a))
        x, mz = x.real + 1j * (c * x.imag - s * mz), s * x.imag + c * mz
        mp = x * u
        last = (mp / u).mean()
        mp = mp * math.exp(-tr / t2) * np.exp(1j * w)
        mz = 1 + (mz - 1) * math.exp(-tr / t1)
    assert abs(last) == pytest.approx(abs(g[-1]), rel=1e-6)


def test_b_value_by_integration():
    g, d, D = .040, .020, .030
    k = lambda t: q.GAMMA * g * (min(t, d) if t < D else d - (t - D))
    b = quad(lambda t: k(t) ** 2, 0, D + d, points=[d, D])[0] * 1e-6
    assert b == pytest.approx(q.b_value(40, 20, 30), rel=1e-6)


def test_tensor_returns():
    t = q.fibre((1.3, .45, .35), 30)
    assert np.allclose(q.tensor([g @ t @ g for g in q.SIX]), t)
    r = np.linalg.qr(np.random.default_rng(2).standard_normal((3, 3)))[0]
    assert q.md_fa(r @ t @ r.T) == pytest.approx(q.md_fa(t))
    G = np.vstack([np.zeros((1, 3)), q.sphere(30)])
    b = np.r_[0, np.full(30, 1000.)]
    assert np.allclose(q.fit_tensor(G, b, np.exp(-b * 1e-3 * np.einsum("ni,ij,nj->n", G, t, G))), t)


def test_velocity():
    assert q.seen_velocity(1.8, 1.5) == pytest.approx(-1.2)
    m1 = q.venc_moment(1.5) * 1e-9                       # T s2/m
    assert q.GAMMA * m1 * 1.5 == pytest.approx(math.pi)


def test_flow_equation_against_integration():
    """Labelled blood delivered during 1.8 s, each part decaying since its own labelling."""
    f, T = 60 / 6000, 1.65
    dm = quad(lambda age: 2 * .85 * f / .9 * math.exp(-age / T), 1.8, 3.6)[0]
    assert dm == pytest.approx(q.label_signal(60), rel=1e-9)
    assert q.flow(dm) == pytest.approx(60)
    assert q.late_signal(60, 1.0) == pytest.approx(q.label_signal(60))


def test_correlated_noise_factor():
    r = np.random.default_rng(3)
    e = r.standard_normal((4000, 240))
    x = np.empty_like(e)
    x[:, 0] = e[:, 0]
    for i in range(1, 240):
        x[:, i] = .4 * x[:, i - 1] + math.sqrt(1 - .16) * e[:, i]
    assert x.mean(1).var() * 240 == pytest.approx(1.4 / .6, rel=.08)


def test_match_ignores_scale_and_phase():
    grid = np.array([(840., 70.), (1330., 90.)])
    t = q.fingerprint(grid[:, 0], grid[:, 1])
    hit, score = q.match(3.7 * np.exp(1.1j) * t[1], t, grid)
    assert tuple(hit) == (1330., 90.) and score == pytest.approx(1)


def test_dipole_kernel_of_ball():
    """Outside a ball the field is the dipole field; inside it is zero (Lorentz sphere)."""
    n = 64
    x = np.arange(n) - n // 2
    X, Y, Z = np.meshgrid(x, x, x, indexing="ij")
    ball = (X ** 2 + Y ** 2 + Z ** 2 <= 49).astype(float)
    f = np.fft.ifftn(np.fft.fftn(ball) * q.dipole_kernel(n)).real
    v = ball.sum()
    c = n // 2
    assert f[c, c, c + 14] == pytest.approx(2 * v / (4 * math.pi * 14 ** 3), rel=.06)
    assert f[c + 14, c, c] == pytest.approx(-v / (4 * math.pi * 14 ** 3), rel=.08)
    assert abs(f[c, c, c]) < .01


def test_correction_uses_only_the_ratio():
    a = [q.spoiled(840, 70, math.radians(.9 * x), 10) for x in (4, 20)]
    assert q.corrected(a[1] / a[0], .9) == pytest.approx(840, abs=.1)
    assert 780 < q.corrected(a[1] / a[0], .93) < 800 < q.corrected(a[1] / a[0], .87) < 905


def test_water_tail_and_noise_alone():
    """Tail of a Lorentz line of width w at distance d is (w/2d)^2; noise at SNR0 6 imitates curvature."""
    d = (4.7 - 3.03) * 127.73
    assert 1 / (1 + (d / 5) ** 2) / (7.10e-3 * 3 / 111) == pytest.approx(2.9, abs=.1)
    r = np.random.default_rng(6)
    m = lambda a: np.hypot(6 * a + r.standard_normal(10 ** 6), r.standard_normal(10 ** 6)).mean()
    assert math.log(m(1) / m(math.exp(-1.4))) / 2 == pytest.approx(.59, abs=.01)


def test_crossing_is_largest_between_bundles():
    f = lambda x: -math.log((math.exp(-(1.7 * math.cos(x) ** 2 + .3 * math.sin(x) ** 2)) + math.exp(-(1.7 * math.sin(x) ** 2 + .3 * math.cos(x) ** 2))) / 2)
    assert f(0) == pytest.approx(.77, abs=.005) and f(math.pi / 4) == pytest.approx(1.0)


def test_block_factor_by_sampling():
    r = np.random.default_rng(8)
    e = np.empty((20000, 120)); e[:, 0] = r.standard_normal(20000)
    for i in range(1, 120):
        e[:, i] = .4 * e[:, i - 1] + math.sqrt(.84) * r.standard_normal(20000)
    on = (np.arange(120) // 10) % 2 == 1
    assert (e[:, on].mean(1) - e[:, ~on].mean(1)).var() * 30 == pytest.approx(q.block_factor(.4), rel=.04)
