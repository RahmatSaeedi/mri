"""Second routes for chapter 47. A test never writes a file the book prints."""
import glob
import math
import os

os.environ.setdefault("OPENBLAS_NUM_THREADS", "4")
import numpy as np  # noqa: E402
import pytest

from bookdata import read
from ch46 import iterate as it
from ch47 import learned as L
from ch47 import net


@pytest.fixture(scope="module")
def m():
    return L.machine()


def test_one_number_against_the_closed_form():
    w, log = L.train_one(L.FILES)
    assert w == pytest.approx(2.16 / 8, abs=1e-6)
    assert log[1][0] == pytest.approx(.144) and log[2][0] == pytest.approx(.2112)


def test_layers_against_plain_loops():
    rng = np.random.default_rng(0)
    p = [a.astype(float) for a in net.new_weights(rng)]
    x = rng.normal(size=(1, 1, net.N, net.N))
    out = net.unpack(net.forward(p, net.pack(x))[0])[0]
    now = x[0]
    for n, gap in enumerate(net.SPACING):
        big = np.pad(now, ((0, 0), (gap, gap), (gap, gap)))
        new = np.zeros((p[2 * n].shape[1], net.N, net.N)) + p[2 * n + 1][:, None, None]
        c = len(now)
        for q, (i, j) in enumerate([(i, j) for i in (-1, 0, 1) for j in (-1, 0, 1)]):
            part = big[:, gap + i * gap:gap + i * gap + net.N, gap + j * gap:gap + j * gap + net.N]
            new += np.tensordot(p[2 * n][q * c:(q + 1) * c].T, part, 1)
        now = np.maximum(new, 0) if n < 3 else new
    assert np.allclose(out, now[0], atol=1e-9)


def test_slopes_against_finite_differences(m):
    rng = np.random.default_rng(3)
    u = net.Unrolled([m], rng)
    u.p = [a.astype(float) for a in u.p]
    u.p[6] *= 10
    u.logm = u.logm.astype(float)
    u.eig = [tuple(a.astype(float) for a in u.eig[0])]
    f = net.Fruit(rng, .8)
    b, ref = m.real_back(m.data(f)).astype(float), L.reference(f)[None]

    def loss():
        return .5 * float(np.sum((u.run(b)[0] - ref) ** 2))
    x, tape = u.run(b, keep=True)
    g = u.grad(tape, x - ref)
    for which, place in ((0, (4, 3)), (1, (5,)), (2, (70, 2)), (6, (30, 0)), (8, (0,)), (8, (3,))):
        a = u.p[which] if which < 8 else u.logm
        h, old = 1e-5, a[place]
        a[place] = old + h
        up = loss()
        a[place] = old - h
        down = loss()
        a[place] = old
        assert g[which][place] == pytest.approx((up - down) / 2 / h, rel=2e-3, abs=1e-5)


def test_data_step_against_a_direct_solution_and_leaves_the_missing_part(m):
    rng = np.random.default_rng(4)
    u = net.Unrolled([m], rng)
    z = rng.normal(size=net.N ** 2)
    b = m.real_back(m.data(net.Fruit(rng, .8)))[0].astype(float)
    x = u.solve(0, (b + .02 * z)[None].astype("f4"), .02)[0]
    plain = np.linalg.solve(m.H.astype(float) + .02 * np.eye(len(z)), b + .02 * z)
    assert np.linalg.norm(x - plain) < 4e-3 * np.linalg.norm(plain)
    left = lambda v: v - L.measured_part(m, v)[0]
    assert np.allclose(left(x), left(z), atol=2e-3)


def test_fruit_against_chapter_46_and_against_a_fine_grid():
    f = net.Fruit(np.random.default_rng(1), 0)
    f.angle, f.centre, f.level = it.TURN, np.zeros(2), np.ones(10)
    kx, ky = np.array([0., 30, -80, 200]), np.array([0., 12, 40, -100])
    assert np.allclose(f.signal(kx, ky), it.signal(it.orange(), kx, ky), atol=3e-6)
    f = net.Fruit(np.random.default_rng(2), 1)
    x, y = f.pip(3)
    t = np.linspace(-.05, .05, 2001)
    X, Y = np.meshgrid(t, t)
    a = (np.hypot(X - x, Y - y) < net.PIP_R) * -net.PIP_DEPTH
    for k in ((0, 0), (40, 70)):
        plain = np.sum(a * np.exp(-2j * np.pi * (k[0] * X + k[1] * Y))) * (t[1] - t[0]) ** 2
        assert f.one(np.array(k[0] * 1.), np.array(k[1] * 1.), x, y) == pytest.approx(plain, abs=3e-8)


def test_measured_part_changes_the_samples_and_the_rest_does_not(m):
    f = net.Fruit(np.random.default_rng(5), .8)
    ref = L.reference(f)
    a = L.measured_part(m, ref)[0]
    assert np.abs(m.forward((ref - a).reshape(net.N, net.N))).max() < .05 * m.sigma
    assert np.linalg.norm(a) ** 2 / np.linalg.norm(ref) ** 2 == pytest.approx(read("ch47", "fruit_share_measured") / 100, abs=.01)


def test_training_and_test_oranges_are_different():
    a = [f.angle for f in net.fruits("D", 200, 1)]
    b = [net.Fruit(np.random.default_rng([4712, i]), .8).angle for i in range(100)]
    assert not set(np.round(a, 9)) & set(np.round(b, 9))


def test_denoised_mean_is_the_slope_of_the_probability():
    q = lambda y: .75 * math.exp(-(y - .6) ** 2 / .18) + .25 * math.exp(-y * y / .18)
    mean = .75 * .6 * math.exp(-(.3 - .6) ** 2 / .18) / q(.3)
    slope = (math.log(q(.3 + 1e-6)) - math.log(q(.3 - 1e-6))) / 2e-6
    assert mean == pytest.approx(.45) and .3 + .09 * slope == pytest.approx(mean, rel=1e-6)


def test_several_pictures_have_the_right_mean_and_spread_when_the_denoiser_is_exact(m, monkeypatch):
    """Pixels independent with mean 0.5 and variance 0.1: denoiser and answer are both known in closed form."""
    monkeypatch.setattr(L, "denoise", lambda p, y, s: ((.1 * y + s * s * .5) / (.1 + s * s)).astype("f4"))
    d = m.forward((.5 + .3 * np.random.default_rng(3).normal(size=(net.N, net.N))))[None]
    x = L.several("G", m, d, 200, np.random.default_rng(4))
    w, V = np.linalg.eigh(m.H.astype(float))
    exact = 1 / (np.maximum(w, 0) / m.sigma ** 2 + 10)
    found = ((x - x.mean(0)) @ V).var(0)
    for part in (w > .05 * w.max(), w < 1e-6):
        assert found[part].mean() == pytest.approx(exact[part].mean(), rel=.08)
    mean = V @ (exact * (V.T @ (m.real_back(d)[0] / m.sigma ** 2 + 5)))
    assert np.abs(x.mean(0) - mean).max() < 6 * math.sqrt(.1 / 200)


def test_gradient_of_the_hidden_spokes_against_finite_differences(m):
    rng = np.random.default_rng(3)
    f = net.fruits("D", 1, 10)[0]
    x = L.reference(f).astype(float)
    kx, ky, d = [a.astype(np.result_type(a, float)) for a in net.hidden_spokes(f, m, rng)]
    g, rest = net.hidden_gradient(x, kx, ky, d, m)
    assert rest == pytest.approx(1, abs=.15)
    at, w = net.centred(net.N) * net.PIXEL, np.hypot(kx, ky)
    A = np.exp(-2j * np.pi * (kx[:, None] * np.tile(at, net.N) + ky[:, None] * np.repeat(at, net.N))) * m.scale
    v = rng.normal(size=x.size)
    cost = [20 * np.sum(w / w.mean() * abs(A @ (x + h * v) - d) ** 2) for h in (-1e-3, 1e-3)]
    assert g @ v == pytest.approx((cost[1] - cost[0]) / 2e-3, rel=1e-3)


def test_printed_numbers_are_the_calculated_ones():
    text = "".join(open(f, encoding="utf-8").read() for f in glob.glob(os.path.join(os.path.dirname(__file__), "..", "..", "chapters", "47", "*.qmd"))).replace("۳۷۷", "377")
    for key, shown in (("error_stopped", "13.4 |"), ("error_edges", "12.2 |"), ("error_seeded_training", "6.4 |"), ("error_seedless_training", "5.9 |"),
                       ("false_pips", "304 از 1000"), ("strong_machine_own", "3.8"), ("strong_machine_on_bench", "9.9"), ("fruit_share_measured", "98.4"),
                       ("pip_share_measured", "42.9"), ("spot_share_seedless", "0.26 | 143"),
                       ("error_no_reference", "8.3 | 7.8"), ("pips_in_residual", "377 دانه")):
        value = str(read("ch47", key)).removesuffix(".0")
        assert shown.startswith(value) and shown in text, key
