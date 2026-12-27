"""Checks of the bench magnet against other routes and hand calculations."""
import math

import numpy as np
import pytest

from ch26 import magnet as m
from ch26.field import MU0, cube_field, cube_on_axis, dipole_field, directions, force_torque
from ch26.optimise import dipole_sum, octant, ppm, reaction, rings_to_cubes


@pytest.fixture(scope="module")
def magnet():
    g = m.Magnet()
    g.responses()
    g.torque_ = g.torque()
    m.G = g
    return g


def test_cube_against_charge_sheets():
    """The closed formula against a sum over 80 x 80 small charges on each pole face."""
    a, br = 0.012, 1.35
    u = (np.arange(80) + 0.5) / 80 * a - a / 2
    x, y = [v.ravel() for v in np.meshgrid(u, u)]
    p = np.array([0.004, 0.011, 0.013])
    b = np.zeros(3)
    for s in (1, -1):
        r = p - np.stack([x, y, np.full(len(x), s * a / 2)], axis=-1)
        b += s * br / 4 / math.pi * (a / 80)**2 * (r / np.linalg.norm(r, axis=1, keepdims=True)**3).sum(0)
    assert np.allclose(cube_field(p, np.zeros((1, 3)), [0.0], a, br)[0], b, rtol=2e-3)


def test_cube_inside_and_far():
    inside = cube_field(np.zeros((1, 3)), np.zeros((1, 3)), [0.4], 0.012, 1.0)[0]
    assert np.allclose(inside, -directions(0.4) / 3)                         # demagnetizing factor one third
    far = np.array([[0.05, 0.08, -0.06]])
    moment = directions([0.9]) * 1.35 * 0.012**3 / MU0
    assert np.allclose(cube_field(far, np.zeros((1, 3)), [0.9], 0.012, 1.35), dipole_field(far, np.zeros((1, 3)), moment),
                       rtol=2e-3)


def test_axis_formula():
    p = np.array([[0, 0, 0.02]])
    assert cube_field(p, np.zeros((1, 3)), [0.0], 0.012, 1.35)[0, 2] == pytest.approx(cube_on_axis(0.02, 0.012, 1.35))


def test_force_from_energy():
    """Force of the face charges against the change of the interaction energy (both cubes rigid)."""
    a, br, d = 0.012, 1.35, 0.03
    f, _ = force_torque(np.array([0, 0, d]), 0.0, a, br, (np.zeros((1, 3)), [0.0], br), 12)
    x, w = np.polynomial.legendre.leggauss(8)
    grid = np.stack([v.ravel() for v in np.meshgrid(x, x, x)], axis=-1) * a / 2
    weight = np.einsum("i,j,k->ijk", w, w, w).ravel() / 8 * a**3 * br / MU0

    def energy(s):
        return -(weight * cube_field(grid + [0, 0, s], np.zeros((1, 3)), [0.0], a, br)[:, 2]).sum()
    assert f[2] == pytest.approx(-(energy(d + 1e-5) - energy(d - 1e-5)) / 2e-5, rel=1e-3)


def test_long_cylinder():
    """Thin rings, very long: the dipole sum reaches Br A/(2 pi R^2)."""
    r, n, pitch = 0.2, 72, 0.02
    b = dipole_sum(np.zeros((1, 3)), pitch * np.arange(400), np.full((400, 1), r), np.full((400, 1), n), 0.012, 1.35)[0]
    thin = 1.35 * n * 0.012**3 / pitch / (2 * math.pi * r**2)
    assert b == pytest.approx(thin, rel=1e-3)
    assert m.ideal_cylinder(1.35, r, r * 1.0001) == pytest.approx(1.35e-4, rel=1e-3)


def test_length_factor():
    r, n = 0.2, 72
    long_, short = [dipole_sum(np.zeros((1, 3)), 0.02 * np.arange(k), np.full((k, 1), r), np.full((k, 1), n), 0.012, 1.35)[0]
                    for k in (400, 13)]
    assert short / long_ == pytest.approx(m.length_factor(25 * 0.02, r), rel=1e-3)


def test_all_parallel_long_cylinder_is_empty():
    c, _, _ = rings_to_cubes(0.02 * np.arange(400), np.full((400, 1), 0.2), np.full((400, 1), 72))
    b = dipole_field(np.zeros((1, 3)), c, np.tile([0, 0, 1.856], (len(c), 1)))[0, 2]
    one_ring = 1e-7 * 1.856 * 72 / 2 / 0.2**3
    assert abs(b) < 1e-3 * one_ring * 799


def test_orders():
    w = m.long_ring_harmonics(2, 8, range(10))
    assert [i for i, v in enumerate(w) if v > 1e-9] == [0, 8]
    assert [i for i, v in enumerate(m.long_ring_harmonics(3, 54, range(10))) if v > 1e-9] == [1]


def test_design(magnet):
    assert len(magnet.c) == 3126
    assert magnet.centre == pytest.approx(0.05, rel=5e-4)
    assert ppm(magnet.f0) < 300
    for r, n in zip(m.R, m.N):                                    # every cube has its room
        assert np.diff(r)[0] > 0.0184
        assert all(2 * math.pi * q / k > 0.0184 for q, k in zip(r, n))
        assert r[0] - m.SIDE / math.sqrt(2) > 0.150


def test_field_is_harmonic(magnet):
    """The mean over the sphere equals the centre value: no error of the sum inside the sphere."""
    assert magnet.f0.mean() == pytest.approx(magnet.centre, rel=2e-5)


def test_errors_are_linear(magnet):
    rng = np.random.default_rng(3)
    e = magnet.errors(rng)
    c, d = magnet.c + e[2], directions(magnet.b + e[1][:, 0]) + e[1][:, 1:] * [1.0, 0, 0]
    exact = dipole_field(magnet.sphere, c, magnet.moment * d * (1 + e[0])[:, None])[:, 2]
    start = dipole_field(magnet.sphere, magnet.c, magnet.moment * magnet.e)[:, 2]
    assert ppm(magnet.f0 + exact - start) == pytest.approx(ppm(magnet.built(e)), rel=0.02)


def test_torque_sign(magnet):
    """Exact torque of one cube against the dipole estimate; about +x means falling beta."""
    i = int(np.argmax(np.abs(magnet.torque_)))
    rest = np.arange(len(magnet.c)) != i
    _, t = force_torque(magnet.c[i], magnet.b[i], m.SIDE, m.BR, (magnet.c[rest], magnet.b[rest], m.BR), 6)
    assert -t[0] == pytest.approx(magnet.torque_[i], rel=0.15)


def test_order_table():
    p = m.sphere_points(0.1)
    f = 1 + 1e-4 * p[:, 0] / 0.1 + 2e-4 * (p[:, 1]**2 - p[:, 2]**2) / 0.01
    t = m.order_table(p, f)
    assert t[1] == pytest.approx(200, rel=0.02) and t[2] == pytest.approx(400, rel=0.02) and t[4] < 1


def test_temperature_of_loss():
    br, hc, beta = m.GRADES["N48"]
    t = m.least_temperature_of_loss(br, hc, beta, 0.461)
    assert 0.461 * br * (1 + m.ALPHA * (t - 20)) / MU0 == pytest.approx(hc * (1 + beta * (t - 20)))


def test_octant_is_enough(magnet):
    assert ppm(magnet.field(octant(0.1))[:, 2]) == pytest.approx(ppm(magnet.f0), rel=0.05)


def test_softness_of_two_directions():
    """Eight cubes far apart: across the magnetization the change is chi_across times the field of the others."""
    c = np.array([[a, b, d] for a in (0.03, -0.03) for b in (0.03, -0.03) for d in (0.03, -0.03)])
    beta = np.sign(c[:, 1] * c[:, 2]) * 0.7                       # mirror symmetric, like the magnet
    h, change = reaction(c, beta, 0.012, 1.35, (0.05, 0.15))
    e = directions(beta)
    side_ = np.stack([np.zeros(8), e[:, 2], -e[:, 1]], axis=1)
    assert np.allclose((change * e).sum(1), 0.05 * (h * e).sum(1), rtol=1e-3)
    assert np.allclose((change * side_).sum(1), 0.15 * (h * side_).sum(1), rtol=1e-3)
    direct = cube_field(c[:1], c, beta, 0.012, 1.35)[0]           # first order: less than 5 % of the reaction missing
    assert np.allclose(h[0], direct, atol=0.07 * np.linalg.norm(direct))


def test_tilt_and_pockets(magnet):
    """The larger softness across spoils the plain design; pockets turned back repair it."""
    plain = m.Magnet(corrected=False)
    assert 5500 < ppm(plain.f0) < 6800
    turned = magnet.rule - magnet.b
    assert math.degrees(abs(turned).max()) == pytest.approx(0.63, abs=0.02)
    across = magnet.e[:, 2] * magnet.h[:, 1] - magnet.e[:, 1] * magnet.h[:, 2]
    assert np.allclose(turned, 0.10 * across / 1.35, atol=math.radians(0.02))
    assert m.signs_agree(np.degrees(turned)) == len(turned)       # tilt, torque and sin 2 phi: one pattern


def test_pattern_decides(magnet):
    """The same small turn: in one sense nearly harmless, in the direction of the torque not."""
    n, a = len(magnet.c), math.radians(0.95)
    none = (np.zeros(n), np.zeros((n, 3)))
    alike = ppm(magnet.built((none[0], np.tile([a, 0.0], (n, 1)), none[1])))
    pattern = ppm(magnet.built((none[0], np.stack([a * np.sign(magnet.torque_), np.zeros(n)], axis=1), none[1])))
    assert alike < 400 and pattern > 40 * alike


def test_one_ring_by_hand():
    b = dipole_sum(np.zeros((1, 3)), np.array([0.0]), np.array([[0.163]]), np.array([[54]]), 0.012, 1.35)[0]
    assert b == pytest.approx(1.5 * 54 * 1.35 * 0.012**3 / (4 * math.pi * 0.163**3))
    assert b == pytest.approx(3.47e-3, rel=2e-3)


def test_forces_by_name(magnet):
    """Rings at 154 and 176 mm attract; their neighbours further out repel."""
    q = magnet.total * m.SIDE**3 / MU0
    ring = [abs(magnet.c[:, 0] - x) < 1e-6 for x in (0.154, 0.176, 0.198)]
    near, far = [m.pair_force(magnet.c[a], q[a], magnet.c[b], q[b])[0] for a, b in ((ring[1], ring[0]), (ring[2], ring[1]))]
    assert near < -80 and far > 300
