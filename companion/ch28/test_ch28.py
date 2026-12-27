"""Checks of chapter 28. Run from companion/:  python -m pytest -q ch28"""
import numpy as np
import pytest

from ch28 import heat as H
from ch28 import room as R
from ch28 import sheet as S
from ch28 import steel
from ch28 import tube as T
from ch28.fem import Mesh, bar, bar_exact, lines, solve


def test_bar_by_hand():
    assert bar(1)[0] == pytest.approx(1 / 3)
    # half side = 2 h: 4A0-4A1 = 4/3, 4A1-A0-2A2 = 1, 4A2-2A1 = 1 (in h^2)
    a = np.linalg.solve([[4, -4, 0], [-1, 4, -2], [0, -2, 4]], [4 / 3, 1, 1])
    assert a == pytest.approx([5 / 4, 11 / 12, 17 / 24])
    assert bar(2)[0] == pytest.approx(a[0] / 4)


def test_bar_converges_with_the_square_of_the_cell():
    exact = bar_exact()[1]
    e = [exact - bar(n)[1] for n in (16, 32, 64)]
    assert all(v > 0 for v in e)                                  # energy never too large
    assert e[0] / e[1] == pytest.approx(4, rel=.02) and e[1] / e[2] == pytest.approx(4, rel=.02)


def test_uniform_field_is_exact_around_the_axis():
    m = Mesh(np.linspace(0, 1, 11), np.linspace(0, 1, 11))
    psi = m.p[:, 0] ** 2 / 2
    br, bz = R.field(m, psi)
    assert bz == pytest.approx(np.ones(len(bz))) and br == pytest.approx(np.zeros(len(br)), abs=1e-12)


def test_sum_of_currents_and_known_coil():
    from ch28.numbers import simple_coil
    m = Mesh(lines([.5, .55], .02, 1, 15), lines([.5], .02, 1, 15))
    coil = [(.5, .55, 0., .5, R.J)]
    assert 2 * (R.current(m, coil) * m.area).sum() == pytest.approx(R.J * .05)
    psi = R.magnet(m, coils=coil).psi
    assert m.read(R.field(m, psi)[1], np.array([0.]), np.array([0.]))[0] == pytest.approx(simple_coil(), rel=2e-3)


def test_magnet_against_sum_of_loops():
    m = R.mesh(.02)
    a = R.magnet(m)
    b = R.on_sphere(m, a.psi)
    assert b.mean() == pytest.approx(3.0, rel=2e-4)
    assert R.energy(a) == pytest.approx(11.06e6, rel=.01)
    assert R.spread(b) > 100                                     # useless for homogeneity
    assert R.spread(R.exact_sphere()) == pytest.approx(9.3, abs=.05)


@pytest.fixture(scope="module")
def plate():
    m = R.mesh(.04, R.PLATE, mirror=False)
    a, p = R.magnet(m), R.magnet(m, R.PLATE)
    return m, a, p, R.on_sphere(m, p.psi) - R.on_sphere(m, a.psi)


def test_two_routes_agree_on_the_plate(plate):
    d = 1e6 * np.ptp(plate[3]) / 3
    s = S.magnetize(S.disc_cells(R.PLATE[2], .12), 3.505, .01)
    q = S.ppm(S.plate_field(s, S.sphere_points(.225))[:, 2])
    assert d == pytest.approx(q, rel=.07)


def test_mirror_removes_the_linear_part():
    m = R.mesh(.04, R.PLATE)
    d = R.on_sphere(m, R.magnet(m, R.PLATE).psi) - R.on_sphere(m, R.magnet(m).psi)
    assert abs(R.orders(d)[1]) < .01 and 1e6 * np.ptp(d) / 3 < .6


def test_steel_is_on_its_curve(plate):
    m, _, p, _ = plate
    st = m.inside(0, R.PLATE[2], *R.PLATE[:2])
    b = R.size(m, p.psi)[st]
    assert p.nu[st] * b == pytest.approx(steel.h_of_b(b), rel=1e-3)


def test_charges_of_a_weakly_magnetic_plate():
    """mu_r = 1.5: hardly any demagnetization, so the plate is a set of dipoles with known M."""
    keep = S.chi_of_h
    S.chi_of_h = lambda h, scale=1: np.full(np.shape(h), .5)
    try:
        s = S.magnetize(S.disc_cells(R.PLATE[2], .12), 3.505, .01)
    finally:
        S.chi_of_h = keep
    d = S.plate_field(s, S.sphere_points(.225))[:, 2]
    m = R.mesh(.04, R.PLATE, mirror=False)
    f = R.on_sphere(m, R.magnet(m, R.PLATE, linear=1.5).psi) - R.on_sphere(m, R.magnet(m).psi)
    assert 1e6 * d.mean() / 3 == pytest.approx(R.orders(f)[0], rel=.05)


def test_heat_is_balanced_and_finds_the_doubled_source():
    b = H.Body()
    assert b.lost(b.steady()) == pytest.approx(H.POWER, rel=1e-6)
    assert b.mean(b.steady()) < H.POWER / H.LOSS * 2.5
    w = H.Body(whole_power_in_half=True)
    assert w.lost(w.steady()) == pytest.approx(2 * H.POWER, rel=1e-6)
    o, e, left, stored = b.run(7200, 60)
    assert e == pytest.approx(left + stored, rel=1e-9)


def test_heat_with_a_good_conductor_meets_the_ring_model():
    b = H.Body(k_body=50.)
    assert b.top_minus_bottom(b.steady()) == pytest.approx(H.ring_model(0, 50.), rel=.06)


def test_tube_against_ring_model():
    C = T.C8
    d, s = C.WALL["aluminium"], C.SIG["aluminium"]
    assert T.response(d, s) == pytest.approx(C.fraction(C.wall_modes(s, d), 1e-3), rel=.01)


def test_fixed_nodes_are_zero():
    m = Mesh(np.linspace(0, 1, 5), np.linspace(0, 1, 5))
    u = solve(m.matrix(np.ones(len(m.t))), m.load(np.ones(len(m.t))), np.arange(5))
    assert np.all(u[:5] == 0) and u[-1] > 0


def test_boundary_and_corridor_with_the_same_lines():
    r, z = [v for c in R.COILS for v in c[:2]], [v for c in R.COILS for v in c[2:4]]
    zero, got = np.array([0.0]), []
    for far in (5, 15):
        m = Mesh(lines(r, .02, 1.0, far), lines(z, .02, 4.4, far))
        got.append(m.read(R.field(m, R.magnet(m).psi)[1], zero, zero + R.CORRIDOR)[0])
    loops = S.coil_field(np.array([[0, 0, R.CORRIDOR]]))[0, 2]
    assert got[0] / loops == pytest.approx(.914, abs=.005) and got[1] == pytest.approx(loops, rel=3e-3)


def test_most_of_the_warm_top_is_a_gradient():
    b = H.Body()
    total, rest, slope = H.cube_ppm(b, b.steady())
    assert total == pytest.approx(H.PPM_PER_KELVIN * b.top_minus_bottom(b.steady()), rel=.06)
    assert rest < total / 3 and slope == pytest.approx(.28e-3, rel=.03)
