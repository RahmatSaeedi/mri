"""Second routes for chapter 46. A test never writes a file the book prints."""
import math
import os
from fractions import Fraction as Q

os.environ.setdefault("OPENBLAS_NUM_THREADS", "4")     # many threads on a busy machine made the tests 20 times slower
import numpy as np  # noqa: E402
import pytest
from scipy.optimize import linprog, minimize

from ch13.kspace import disc
from ch46 import iterate as it


@pytest.fixture(scope="module")
def m():
    return it.Machine()


def test_polygon_against_the_disc_of_chapter_13():
    kx, ky = np.array([0., 40, -90, 200]), np.array([0., 10, 60, -150])
    p = it.disc_corners(.01, -.004, .012, 400)
    assert np.allclose(it.polygon(kx, ky, p), math.pi * .012 ** 2 * disc(kx, ky, .01, -.004, .012), atol=2e-8)


def test_segment_against_a_fine_grid():
    p = it.segment(2)
    x = np.linspace(-.04, .04, 1601)
    X, Y = np.meshgrid(x, x)
    from matplotlib.path import Path
    inside = Path(p).contains_points(np.c_[X.ravel(), Y.ravel()]).reshape(X.shape)
    for k in ((0, 0), (30, -20), (80, 50)):
        plain = np.sum(inside * np.exp(-2j * np.pi * (k[0] * X + k[1] * Y))) * (x[1] - x[0]) ** 2
        assert it.polygon(np.array(k[0] * 1.), np.array(k[1] * 1.), p) == pytest.approx(plain, abs=2e-6)


def test_there_and_back(m):
    rng = np.random.default_rng(0)
    im = rng.normal(size=(it.N, it.N)) + 1j * rng.normal(size=(it.N, it.N))
    d = rng.normal(size=m.size) + 1j * rng.normal(size=m.size)
    back = it.pictures(m.back(d))[0]
    assert np.vdot(m.forward(im), d) == pytest.approx(np.vdot(im, back), rel=1e-5)
    flat = np.concatenate([im.real.reshape(1, -1), im.imag.reshape(1, -1)])
    assert np.allclose(it.pictures(flat @ m.H)[0], it.pictures(m.back(m.forward(im)))[0], atol=1e-4)
    # the forward sum itself, one sample by hand
    j = 777
    x = it.centred(it.N) * it.PIXEL
    plain = sum(im[b, a] * np.exp(-2j * np.pi * (m.kx[j] * x[a] + m.ky[j] * x[b])) for a in range(it.N) for b in range(it.N))
    assert m.forward(im)[j] == pytest.approx(plain * m.scale, rel=1e-9)


def test_error_rises_also_in_double_precision(m):
    ref = it.reference(it.orange() + it.spot())
    d = m.data(it.orange() + it.spot()) + m.noise(np.random.default_rng(26), 1)
    H, b, e = m.H.astype(float), m.back(d).astype(float), {}
    it.conjugate(H, b, 40, lambda k, x: e.__setitem__(k, it.error(it.pictures(x)[0], ref)[0]))
    assert min(e, key=e.get) in (5, 6, 7) and e[40] > 1.3 * min(e.values()) and e[1] > 3 * min(e.values())
    # the same end through the singular values: weak directions carry the noise
    w, V = np.linalg.eigh(H)
    keep = w > 1e-5
    x = ((b @ V)[:, keep] / w[keep]) @ V[:, keep].T
    keep = w > 1e-2
    y = ((b @ V)[:, keep] / w[keep]) @ V[:, keep].T
    assert it.error(it.pictures(x)[0], ref)[0] > it.error(it.pictures(y)[0], ref)[0]


def test_conjugate_against_a_direct_solution(m):
    rng = np.random.default_rng(1)
    b = rng.normal(size=(2, it.N ** 2))
    H = m.H.astype(float) + .1 * np.eye(it.N ** 2)
    assert np.allclose(it.conjugate(H, b, 60), np.linalg.solve(H, b.T).T, atol=1e-5)


def test_two_rounds_with_fractions():
    H, b = [[Q(2), Q(1)], [Q(1), Q(1)]], [Q(4), Q(3)]
    x, r, p = [Q(0), Q(0)], b[:], b[:]
    for _ in range(2):
        q = [sum(H[i][j] * p[j] for j in range(2)) for i in range(2)]
        rr = sum(v * v for v in r)
        a = rr / sum(u * v for u, v in zip(p, q))
        x = [u + a * v for u, v in zip(x, p)]
        r = [u - a * v for u, v in zip(r, q)]
        p = [u + sum(v * v for v in r) / rr * w for u, w in zip(r, p)]
    assert x == [1, 2]


def test_edge_penalty_is_a_minimum(m):
    d = m.data(it.orange()) + m.noise(np.random.default_rng(3), 1)
    beta, b = .002, m.back(d)
    x = it.edges(m, d, beta, 60)
    cost = lambda v: (.5 * m.misfit(v, b, d) * m.expected + beta * it.variation(v))[0]
    low = cost(it.edges(m, d, beta, 400))
    assert cost(x) == pytest.approx(low, rel=2e-3)
    rng = np.random.default_rng(4)
    long = it.edges(m, d, beta, 400)
    for size in (1e-2, 3e-2):
        assert all(cost(long + size * rng.normal(size=x.shape).astype("f4")) > low for _ in range(5))
        assert cost(long * (1 - size)) > low and cost(long * (1 + size)) > low


def test_split_example_and_direct_minimum():
    f = lambda v: .5 * (v[0] - 4) ** 2 + .5 * (v[1] - 1) ** 2 + abs(v[0] - v[1])
    assert np.allclose(minimize(f, [0, 0], method="Nelder-Mead", options=dict(xatol=1e-8, fatol=1e-12)).x, [3, 2], atol=1e-3)


def test_disc_loses_two_beta_over_r():
    # all samples present: |x - f|^2/2 + beta TV, radius 10 pixels on a 48 x 48 field
    class Plain:
        H, inverse = np.eye(it.N ** 2, dtype="f4"), None
        back = staticmethod(lambda d: d)
    a = it.centred(it.N)
    sub = (np.arange(8) + .5) / 8 - .5
    f = np.mean([[np.hypot(a[None, :] + u, a[:, None] + v) < 10 for u in sub] for v in sub], axis=(0, 1))
    d = np.concatenate([f.reshape(1, -1), 0 * f.reshape(1, -1)]).astype("f4")
    x = it.edges(Plain, d, .5, 3000).reshape(2, it.N, it.N)[0]
    lost = 1 - (x[22:27, 22:27].mean() - x[:3].mean())
    outside = .5 * 2 * math.pi * 10 / (it.N ** 2 - math.pi * 100)        # the surroundings rise a little on a finite field
    assert lost == pytest.approx(.5 * 2 / 10 + outside, rel=.08)


def test_five_pixels():
    F = it.few_waves(5, [-1, 0, 1])
    H = np.real(F.conj().T @ F)
    assert H[0, :3] == pytest.approx([.6, (1 + 2 * math.cos(math.radians(72))) / 5, (1 + 2 * math.cos(math.radians(144))) / 5])
    # the end of the rounds: optimality of 5 - 1/0.6 on one pixel
    x = np.array([0, 5 - 1 / .6, 0, 0, 0])
    g = H @ (x - [0, 5, 0, 0, 0])
    assert g[1] == pytest.approx(-1) and max(abs(np.delete(g, 1))) < 1


def test_count_against_linear_programming():
    # 4 of 64 values, 16 random samples: the smallest sum of sizes from another solver (real pictures, real equations)
    rng, good = np.random.default_rng(5), 0
    for _ in range(12):
        true = np.zeros(64)
        true[rng.permutation(64)[:4]] = rng.normal(size=4)
        F = it.few_waves(64, rng.permutation(64)[:16])
        A = np.vstack([F.real, F.imag])
        s = linprog(np.ones(128), A_eq=np.hstack([A, -A]), b_eq=A @ true, bounds=(0, None), method="highs")
        good += np.allclose(s.x[:64] - s.x[64:], true, atol=1e-5)
    assert good >= 11


def test_places_and_templates():
    assert np.allclose(it.EVERYWHERE.sum(1), 0)
    flat = np.where(np.hypot(it.X - it.PLACES[it.HERE_K][0], it.Y - it.PLACES[it.HERE_K][1]) < it.SPOT_R, .87, 1.0)
    assert it.depths(flat[None])[0][it.HERE_K] == pytest.approx(.13)
