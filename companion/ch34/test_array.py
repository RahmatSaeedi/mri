"""Checks of array.py and sphere.py by other routes."""
import math

import numpy as np
import pytest

import ch32.coil as c32
from ch34 import array as a
from ch34 import sphere as sp

F, G = a.F_CLIN, a.F_BENCH


def test_large_square_is_the_sum_of_four():
    big, small, out = a.tiles()
    assert small.sum() == pytest.approx(big, rel=1e-6)
    for v in out.values():
        assert v["b"].sum() == pytest.approx(v["big"], rel=1e-9)
        assert v["best"] >= max(v["equal"], v["single"]) - 1e-9


def test_tile_resistance_against_round_loop():
    n, rad = 24, .05                         # a disc made of small squares carries the current on its edge
    s = 2 * rad / n
    cs = np.array([((i + .5) * s - rad, (j + .5) * s - rad) for i in range(n) for j in range(n)])
    cs = cs[np.hypot(*cs.T) < rad]
    kx, ky, base = a.tile_waves(s, .01)
    total = np.sum(base * abs(sum(np.exp(1j * (kx * x + ky * y)) for x, y in cs)) ** 2)
    exact = c32.load_static(s * math.sqrt(len(cs) / math.pi), .01, G, .7) / (.7 * (2 * math.pi * G * c32.MU0) ** 2)
    assert total == pytest.approx(exact, rel=.03)


def test_mutual_inductance_against_flux():
    d, h = .08, .003                         # flux of one loop through the other, summed over its area
    x, w = np.polynomial.legendre.leggauss(60)
    t = (np.arange(120) + .5) * 2 * math.pi / 120
    r = .05 * (x + 1) / 2
    rho = np.sqrt((r[:, None] * np.cos(t) + d) ** 2 + (r[:, None] * np.sin(t)) ** 2)
    bz = c32.field_static(.05, rho, h)[1]
    flux = np.sum(bz * (w * .025 * r)[:, None]) * 2 * math.pi / 120
    assert a.mutual_air(.05, d, h) == pytest.approx(flux, abs=.3e-9)


def test_shared_resistance_reduces_to_own():
    assert a.mutual_load(.05, 0.0, F).real == pytest.approx(c32.load_wave(.05, .01, F, a.SIGMA, a.EPS_R).real, rel=1e-6)
    assert a.critical_distance(.05) / .10 == pytest.approx(.76, abs=.01)


def test_ball_resistance_against_heat_in_the_ball():
    ball, al = sp.Ball(F), sp.loop_angle(32)
    x, w = np.polynomial.legendre.leggauss(40)
    heat = 0.0
    axis = np.array([[0, 0, 1.0]])
    coef = ball.source(al) * ball.T
    for r, wr in zip(ball.ball * (x + 1) / 2, w * ball.ball / 2):
        d = sp.legendre(ball.lmax, x)[1][1:]
        e = ball.w * (coef * sp.jl(ball.l, ball.k1 * r)[0]) @ d * np.sqrt(1 - x * x)
        heat += wr * r * r * 2 * math.pi * np.sum(w * abs(e) ** 2) * ball.sigma
    # radiation of the loop is the small rest
    assert ball.resistance(al, np.array([1.0]))[0] == pytest.approx(heat, rel=.02)
    assert axis.shape == (1, 3)


def test_ball_field_reduces_to_free_space():
    ball, al = sp.Ball(G, sigma=1e-6, eps=1.0), math.radians(60)
    r, h = .105 * math.sin(al), .105 * math.cos(al)
    p = np.array([.03, 0, .02])
    b = ball.fields(al, np.array([[0, 0, 1.0]]), p)[0]
    br, bz = c32.field_static(r, .03, .02 - h)
    assert [b[0].real, b[2].real] == pytest.approx([float(br), float(bz)], rel=1e-3)


def test_no_array_beats_the_ultimate():
    ball = sp.Ball(F)
    for r in (.03, .07):
        u = ball.ultimate(np.array([r, 1e-6, 1e-7]))
        s = [a.on_ball(n, F, (r,), coil=1e-9, nf=0.0, ball=ball)["best"][0] / u for n in (8, 32, 64)]
        assert s[0] < s[1] < s[2] < 1


def test_against_published_arrays():
    ball = sp.Ball(F)
    s32, s64 = (a.on_ball(n, F, (0.0, .07), ball=ball) for n in (32, 64))
    ratio = s64["best"] / s32["best"]
    assert ratio[0] == pytest.approx(1.0, abs=.03)         # Keil 2013: similar at the centre
    assert ratio[1] == pytest.approx(1.3, abs=.1)          # 1.3 times in the cortex
    assert 4 < s64["q"] < 6                                # measured 4.1 to 5.9


def test_preamplifier_circuit():
    for r in (.0138, 13.5):
        x, source, mesh = a.loop_circuit(r, 1.5)
        assert source == pytest.approx(50)
        assert mesh.real / r == pytest.approx(1 + 50 / 1.5)
        assert abs(mesh.imag) < 1e-9


def test_tuned_loop_uses_the_field_of_chapter_14():
    emf = 2 * math.pi * F * a.CLINIC["b1"] * math.pi * a.A**2
    assert a.read("ch34", "tuned_loop_current") == pytest.approx(emf / a.pair(.2, F)["R"], abs=.05)


def test_blocking_keeps_the_ratio():
    # signal and noise of the loop and noise of the amplifier at the input, for two input resistances
    out = []
    for r_in in (1.5, 50):
        x, source, _ = a.loop_circuit(13.5, r_in)
        divide = r_in / (source.real + r_in)
        signal, noise2 = 1e-6 * divide, 4 * a.KB * 290 * 50 * a.lin(.5) * divide**2
        out.append(signal / math.sqrt(noise2))
    assert out[0] == pytest.approx(out[1])


def test_lossless_coupling_does_not_change_the_best_ratio():
    rng = np.random.default_rng(1)
    b, psi = np.array([1, .4 + .2j]), np.array([[1, .28], [.28, 1.0]])
    m = np.eye(2) + rng.normal(size=(2, 2)) * .4j
    b2, p2 = m @ b, m @ psi @ m.conj().T
    f = lambda v, p: (v.conj() @ np.linalg.solve(p, v)).real  # noqa: E731
    assert f(b2, p2) == pytest.approx(f(b, psi))


def test_mean_of_root_sum_of_squares():
    rng = np.random.default_rng(3)
    for amp in (0, 7.8):
        z = rng.standard_normal((200000, 64))
        z[:, 0] += amp
        m = np.sqrt((z**2).sum(1))
        assert a.rss_mean(amp, 32) == pytest.approx(m.mean(), rel=2e-3)
    # published: 32 channels, apparent ratio 13 must be multiplied by 0.6
    assert amp / (m.mean() / m.std()) == pytest.approx(.6, abs=.03)


def test_chain_by_adding_the_noise():
    k, t = a.KB, 290
    after = k * t * a.lin(.5) * a.lin(28)
    after = after / a.lin(3) + k * t * (1 - 1 / a.lin(3))
    after += k * t * (a.lin(8) - 1)
    total = after / (k * t * a.lin(28) / a.lin(3))
    assert total == pytest.approx(a.chain([(a.lin(.5), a.lin(28)), (a.lin(3), 1 / a.lin(3)), (a.lin(8), 1)]))


def test_answer_depends_on_depth_and_distance():
    ns, ball = (16, 32, 64, 128), sp.Ball(F)
    got = np.array([a.on_ball(n, F, (.08, .07, .06, .05), ball=ball)["best"] for n in ns])
    assert [a.worth(ns, got[:, i]) for i in range(4)] == [128, 64, 32, 16]
    for rad, shell in ((.075, .09), (.09, .115)):
        v = [a.on_ball(n, F, (rad - .02,), ball=sp.Ball(F, ball=rad, shell=shell))["best"][0] for n in ns]
        assert a.worth(ns, v) == 32


def test_whole_measurement_without_acceleration():
    ball = sp.Ball(F)
    assert a.accelerated(ball, 32, 1)[0] == pytest.approx(a.on_ball(32, F, (0.0,), ball=ball)["best"][0], rel=.02)


def test_shared_resistance_changes_sign_only_at_3_t():
    assert a.pair(.10, F)["Rm"] > 0 > a.pair(.12, F)["Rm"]
    assert all(a.pair(d, G)["Rm"] > 0 for d in (.12, .15, .20, .30))


def test_equal_wire_on_the_bench():
    ball, r = sp.Ball(G, ball=.04, shell=.05), (0.0,)
    one = a.winding(ball, a.turns(8), G, 1e-3, radii=r)[2][0]
    eight = a.on_ball(8, G, r, 1e-3, a.REAL, a.NF_BENCH, ball)["best"][0]
    assert a.wire_length(a.turns(8), .05) < 8 * a.wire_length([sp.loop_angle(8, .05)], .05)
    assert one > eight                       # one channel, slightly less wire
