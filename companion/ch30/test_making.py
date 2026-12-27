"""Hand calculations and second routes. A test never writes a file the book prints."""
import math

import numpy as np
import pytest

from ch29 import coils as C
from ch30 import losses as LO
from ch30 import making as M
from ch30.tube import Tube


def closed(length, radius, wall, young, poisson, density, n, half_waves=1):
    """lowest frequency with ends held round: u cos, v sin, w sin in z satisfy Love's equations exactly (3 x 3 matrix)"""
    k, m, h = half_waves * math.pi / length, n / radius, wall
    c, d, nu = young * h / (1 - poisson**2), young * h**3 / 12 / (1 - poisson**2), poisson
    s = (1 - nu) / 2
    r = 1 / radius
    a = np.array([[c * (k * k + s * m * m), -c * (nu + s) * k * m, -c * nu * k * r],
                  [0, c * (m * m + s * k * k) + d * r * r * (m * m + 4 * s * k * k), c * m * r + d * r * (m**3 + (nu + 4 * s) * k * k * m)],
                  [0, 0, c * r * r + d * (k * k + m * m)**2]])
    a = a + np.triu(a, 1).T
    return math.sqrt(np.linalg.eigvalsh(a)[0] / density / h) / 2 / math.pi


@pytest.mark.parametrize("n", [1, 2, 3, 5])
def test_ritz_against_closed_solution(n):
    a = (.59, .18775, .0115, 2.8e9, .39, 1200)
    assert Tube(*a, n, ends="held").elastic(20)[0] == pytest.approx(closed(*a, n), rel=1e-3)


def test_long_tube_is_a_beam():
    L, R = 12.0, 0.1
    t = Tube(L, R, .002, 15e9, .3, 2000, 1)
    beam = 4.730**2 / 2 / math.pi * math.sqrt(15e9 / 2000) * R / math.sqrt(2) / L**2
    assert t.elastic(1.0)[0] == pytest.approx(beam, rel=0.02)
    assert (t.f < 0.5).sum() == 2                                       # shift and tilt of the rigid tube


def test_terms_are_enough():
    a = {**M.RIBBON, "young": 15e9, "n": 1}
    assert Tube(**a, terms=16).elastic(20)[:6] == pytest.approx(Tube(**a, terms=22).elastic(20)[:6], rel=2e-3)


def test_square_root_of_stiffness():
    assert M.tube(30e9).elastic(20)[3] / M.tube(15e9).elastic(20)[3] == pytest.approx(math.sqrt(2), rel=1e-6)


def test_forces_sum_to_zero():
    z = np.linspace(-.76, .76, 8001)
    p = M.pressure(z)
    assert abs(np.trapezoid(p, z)) < 1e-3 * np.trapezoid(np.abs(p), z)
    push, _ = C.band_forces(C.coil("x"))
    assert push[0] - push[1] == pytest.approx(20.2e3, rel=0.01)


def test_trapezoid_share():
    t = np.linspace(0, 2 * M.SLOW, 200001)
    x = np.interp(t, [0, .08e-3, .52e-3, .68e-3, 1.12e-3, 1.2e-3], [0, 1, 1, -1, -1, 0]) * M.PEAK
    for n in (1, 3):
        a = 2 * np.mean(x * np.sin(2 * math.pi * n * t / 2 / M.SLOW))
        assert abs(a) == pytest.approx(abs(M.share(n, M.SLOW)), rel=2e-3)


def test_heat_by_hand():
    q = 382**2 * 1.724e-8 / (8.9e-3 * 4e-3)
    assert q == pytest.approx(70.7, rel=5e-3)
    assert M.line_heat(14.315e-3) == pytest.approx(q, rel=0.01)
    s, T = M.strip_profile(1, .3, q)
    a, p = 400 * 8.9e-3 * 4e-3, 10.4e-3 * np.minimum(1 / np.cos(s / .3875), 3)
    assert np.trapezoid(.3 * p / 2e-3 * T, s) == pytest.approx(q * s[-1], rel=2e-3)      # all heat leaves through the gap


def test_cold_start_by_steps():
    t, rate, _ = M.time_to(70)
    T, dt = 0.0, 1e-3
    for _ in range(int(t / dt)):
        T += rate * (1 + M.ALPHA * T) * dt
    assert T == pytest.approx(70, rel=2e-3)


def test_foil_limits():
    a, b = M.skin(4e-3)
    d = M.depth(960)
    y = np.linspace(0, 4e-3, 40001)
    k = (1 + 1j) / d
    j = np.cosh(k * y)                                                  # field on one face only
    loss = np.trapezoid(np.abs(j)**2, y) * 4e-3 / abs(np.trapezoid(j, y))**2
    assert b == pytest.approx(loss, rel=1e-3)
    j = np.cosh(k * (y - 2e-3))
    assert a == pytest.approx(np.trapezoid(np.abs(j)**2, y) * 4e-3 / abs(np.trapezoid(j, y))**2, rel=1e-3)


def test_water_by_hand():
    p = M.pipe(25e3, 10, 20)
    assert p["flow"] * 20 == pytest.approx(25e3 / 998 / 4180 / 10)
    assert p["drop"] == pytest.approx(48.4e3, rel=0.03)


def test_a_weighting():
    assert M.weight_a(1000) == pytest.approx(0, abs=0.01)
    assert M.weight_a(100) == pytest.approx(-19.1, abs=0.1)


def test_answer_of_the_chapter():
    d = M.level(M.SLOW) - M.level(M.FAST)
    assert 8 < d < 10
    assert M.level(M.SLOW, 20e9) - M.level(M.FAST, 20e9) < -10


def test_growing_resistance():
    r = 42.4
    x = r
    for _ in range(60):
        x = r * (1 + M.ALPHA * (10 + x)) / (1 + 10 * M.ALPHA)
    assert M.warm(r) == pytest.approx(x, rel=1e-6)


def test_foil_in_a_field_on_both_faces():
    h, d = 4e-3, M.depth(962)
    y = np.linspace(-h / 2, h / 2, 40001)
    k = (1 + 1j) / d
    j = k * np.sinh(k * y) / np.cosh(k * h / 2)                         # field 1 A/m on both faces, J = dH/dy
    assert LO.along(h, d) == pytest.approx(LO.RHO * np.trapezoid(np.abs(j)**2, y), rel=1e-3)
    assert LO.own(h, d) == pytest.approx(M.skin(h, 962)[0], rel=1e-6)


def test_heat_of_all_layers():
    strips, solid = LO.factors("x")[0], LO.factors("x", solid=True)[0]
    assert 1.5 < strips < M.AC < solid < 3


def test_neighbours_fade_at_low_frequency():
    assert LO.factors("x", f=20)[0] == pytest.approx(1, abs=0.01)


def test_path_by_hand():
    a = LO.factors("x")[1]
    q = 381.5**2 * 1.724e-8 / (8.9e-3 * 4e-3) / 10.4e-3
    hand = q * 2e-3 / 1.3 * (3 * a["x"] + 2 * a["y"] + a["z"]) * 0.6 * 1.039
    assert M.steady(1.3) == pytest.approx(hand, rel=0.01)


def test_pipes_cover_the_ring():
    pitch = 2 * math.pi * 0.4075 * 1.4 / (20 * 15)
    assert 8e-3 < pitch < 13e-3


def test_sign_changes_with_stiffness():
    d = [M.level(M.SLOW, e * 1e9) - M.level(M.FAST, e * 1e9) for e in (11, 15, 19, 24, 27)]
    assert [v > 0 for v in d] == [False, True, False, False, True]


def test_real_train():
    d = M.level(M.SLOW) - M.level(M.FAST) - (M.train(M.SLOW) - M.train(M.FAST))
    assert 0 < d < 1.5


def test_insulation_margin():
    assert M.BANK == 2600
    assert M.DESIGN / M.BANK - 1 == pytest.approx(0.154, abs=0.001)
    assert 0.95 < M.DESIGN / 1e6 / M.GAP < 2.25                          # inside the range of the tested resins: the resin decides
