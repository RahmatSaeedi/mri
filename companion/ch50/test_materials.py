"""Every printed number of the chapter against another route or a hand calculation."""
import json
import math

import numpy as np
import pytest

from bookdata import read
from ch50 import choice as c
from ch50 import limits as lim
from ch50 import pieces as p


def test_point_formula_and_signs():
    m = np.array([0, 0, 9.37e-3])
    on = p.ppm_of(np.array([[0, 0, .04]]), np.zeros(3), m)[0]
    beside = p.ppm_of(np.array([[0, .04, 0]]), np.zeros(3), m)[0]
    assert on == pytest.approx(2e-7 * 9.37e-3 / .04**3 / .05 * 1e6, rel=1e-6)
    assert beside == pytest.approx(-on / 2)
    d = .04 * np.array([[math.sqrt(2 / 3), 0, math.sqrt(1 / 3)]])
    assert abs(p.ppm_of(d, np.zeros(3), m)[0]) < 1e-9 * on


def test_volumes_by_hand():
    assert p.V_HEAD * 1e9 == pytest.approx(math.pi * 25 * 6 - 65, abs=1)
    assert p.V_THREAD * 1e9 == pytest.approx(20.1 * 20)


def test_demagnetizing_factors():
    assert sum(np.array(p.demag(.006, .010)) * [1, 2]) == pytest.approx(1)
    assert p.demag(1.0000001, 1)[0] == pytest.approx(1 / 3)
    assert p.demag(1e-4, 1)[0] == pytest.approx(1, abs=1e-3)
    assert p.demag(1000, 1)[0] < 1e-4


@pytest.fixture(scope="module")
def grid():
    q, v, head = p.cells()
    return q, v, head, np.where(head, .8, .2)


def test_screw_against_cells(grid):
    """Independent route: about 870 cubes that magnetize one another; no ellipsoid, no two points."""
    q, v, head, chi = grid
    field = np.tile([p.B0, 0, 0], (len(q), 1))                         # B0 across the screw axis
    m = p.solve_cells(field, chi, q, v)
    # the cell frame has B0 along its first axis; turn it into the bench frame: screw axis x, B0 along z
    turn = np.array([[0, 0, 1], [0, 1, 0], [1, 0, 0]])
    pts = p.sphere_points(1500)
    seat, u = p.screw_places()[0]
    where = seat + ((q - [0, 0, p.HEAD_L]) @ turn) * np.sign(u[0])
    total = sum(p.ppm_of(pts, w, mm) for w, mm in zip(where, m @ turn))
    simple = p.screw_ppm(pts, seat, u, .8, .2)
    assert p.span(total) == pytest.approx(p.span(simple), rel=.04)


def test_balance_against_cells(grid):
    """The same cubes above the magnet: pull from the solved moments against the simple shape factors."""
    from ch26.field import cube_field
    q, v, head, chi = grid
    side, br = read("ch26", "bench_magnet_cube_side"), read("ch26", "bench_magnet_remanence")
    above = q + [0, 0, .020]

    def b(x):
        return cube_field(x, np.zeros((1, 3)), [0.0], side, br)
    m = p.solve_cells(b(above), chi, q, v)
    s = np.array([0, 0, 1e-5])
    pull = -(m * (b(above + s) - b(above - s)) / 2e-5).sum() / p.G * 1e3
    assert pull == pytest.approx(p.balance_grams(.020, .8, .2), rel=.08)


def test_simple_force_formula():
    """A 3 mm cube far away: closed formula against the difference of the energy."""
    m = 1.35 * .012**3 / p.MU0

    def energy(z):
        return -.01 * 2.7e-8 * (p.MU0 * m / (2 * math.pi * z**3))**2 / (2 * p.MU0)
    slope = (energy(.05 + 1e-6) - energy(.05 - 1e-6)) / 2e-6
    assert p.simple_force(.05, .01, 2.7e-8) == pytest.approx(slope, rel=1e-6)


def test_harmonics_reproduce_harmonics():
    pts = p.sphere_points(1500)
    x, y, z = pts.T / p.SPHERE
    v = 3 * x + 2 * y * z + (x**2 - y**2) * z
    assert p.span(p.after_shim(pts, v, 3)) < 1e-9
    assert p.span(p.after_shim(pts, v, 2)) > .5


def test_budget():
    pts = p.sphere_points()
    steel = p.span(p.four(pts, .8, .2))
    room = read("ch20", "bench_required_deviation") - read("ch27", "bench_shimmed_homogeneity_20cm_p95")
    assert room == 700 and steel == pytest.approx(863, abs=2) and steel > room
    assert p.span(p.four(pts, .004)) == pytest.approx(9.4, abs=.1)
    assert p.span(p.four(pts, .015)) == pytest.approx(35, abs=.5)
    assert p.span(p.four(pts, 182e-6)) == pytest.approx(.43, abs=.01)
    assert p.span(p.after_shim(pts, p.four(pts, .8, .2), 4)) == pytest.approx(716, abs=3)
    limit = read("ch50", "bench_screw_susceptibility_limit")
    assert p.span(p.four(pts, limit)) == pytest.approx(20, abs=.3)


def test_fall_with_field():
    assert p.whole_field(1e-3) == pytest.approx(1, abs=.01)
    assert p.whole_field(.05) == pytest.approx(.84, abs=.01)
    assert p.whole_field(3) == pytest.approx(.058, abs=.002)


def test_beam_by_hand():
    side, mass, stress = c.beam(68.9e9, 2700)
    inertia = side**4 / 12
    assert 98 * .5**3 / (48 * 68.9e9 * inertia) == pytest.approx(.5e-3)
    assert mass == pytest.approx(.403, abs=.002) and stress / 1e6 == pytest.approx(14.3, abs=.1)
    # the index: mass ratio equals the ratio of density over root of modulus
    m2 = c.beam(67.6e9, 1570)[1]
    assert m2 / mass == pytest.approx(1570 / 2700 * math.sqrt(68.9 / 67.6))


def test_plate_time_against_loops():
    """The constant 0.249 from a matrix of coupled strip pairs."""
    n, w, d, sigma = 200, .2, .003, 1 / 3.99e-8
    x = (np.arange(n) + .5) / n * w - w / 2
    h = w / n
    r = np.abs(x[:, None] - x[None]) + np.eye(n) * h * math.exp(-1.5)
    kernel = -p.MU0 / 2 / math.pi * np.log(r / w)                       # vector potential of unit currents
    odd = kernel[n // 2:, n // 2:] - kernel[n // 2:, :n // 2][:, ::-1]
    tau = np.linalg.eigvals(odd * sigma * d * h).real.max()
    assert tau == pytest.approx(c.plate_time(w, d, sigma), rel=.01)
    assert tau * 1e3 == pytest.approx(2.35, abs=.02)


def test_skin_and_quality():
    assert c.skin(3e4, 2.128e6) * 1e3 == pytest.approx(1.99, abs=.02)
    assert c.skin(3e4, 127.7e6) * 1e3 == pytest.approx(.26, abs=.01)
    ctune = 1 / ((2 * math.pi * 2.128e6)**2 * 332e-6)
    assert ctune * 1e12 == pytest.approx(16.8, abs=.1)
    # second route: complex admittance of coil and lossy capacitor
    y = 2 * math.pi * 2.128e6 * (1e-12 * 4.21) * complex(.0236, 1)
    q = 1 / (1 / 47 + y.real / (2 * math.pi * 2.128e6 * ctune))
    assert c.quality_with_former(47, ctune, 1e-12, 4.21, .0236) == pytest.approx(q)
    assert q == pytest.approx(36.8, abs=.1)


def test_cold_and_creep():
    assert c.teflon_contraction(293) == pytest.approx(0, abs=1e-4)
    assert c.teflon_contraction(4) == pytest.approx(-.0213, abs=1e-4)
    assert c.creep_modulus(170) == pytest.approx(1040)
    assert c.creep_modulus(24) == pytest.approx(1388, abs=2)


def test_values_of_other_chapters():
    assert read("ch20", "bench_required_deviation") == 1600
    assert read("ch27", "bench_shimmed_homogeneity_20cm") == 660
    assert read("ch27", "bench_shimmed_homogeneity_20cm_p95") == 900
    assert read("ch26", "bench_magnet_cube_side") == .012
    assert read("ch26", "bench_magnet_remanence") == 1.35
    assert read("ch29", "bench_inner_radius") == .136
    assert read("ch28", "bench_top_bottom_difference") == pytest.approx(1.82, abs=.01)
    assert read("ch28", "bench_top_bottom_difference_aluminium") == pytest.approx(.44, abs=.01)


def test_expected_files_are_current(tmp_path, monkeypatch):
    with open(p.__file__.replace("pieces.py", "expected/screws.txt"), encoding="utf-8") as fh:
        assert "862.56" in fh.read()


def test_two_readings_with_uniform_parts():
    """Head uniform and thread uniform: 25 mg in two readings mean less than 20 ppm (the third reading covers the rest)."""
    pts = p.sphere_points(3000)
    for share in (0, .1, .3, .5, .7, .9, 1):
        a, b = .01 * share, .01 * (1 - share)
        total = (p.balance_grams(.02, a, b) + p.balance_grams(.02, a, b, False)) * 1e3
        assert p.span(p.four(pts, a, b)) * 25 / total < 20
    assert p.balance_grams(.02, .8, .2) == pytest.approx(2.36, abs=.02)


def test_lying_reading_against_cells(grid):
    """The cubes of the other grid, turned to lie above the magnet, against the slices."""
    q, v, _, _ = grid
    lying = np.stack([q[:, 2] - .016, q[:, 0], .025 + q[:, 1]], 1)
    whole = (lim.unit_pull(lying) * v).sum()
    assert whole == pytest.approx(lim.readings()[2].sum(), rel=.05)
    assert whole * .015 == pytest.approx(38, abs=2)


def test_limits_hold_for_random_screws():
    """Independent of the corner search: random distributions scaled until one limit is reached."""
    pts, r = p.sphere_points(1500), lim.readings()
    f = lim.slice_fields(pts)
    two = r[0] + r[1]
    rng = np.random.default_rng(50)
    top = 0
    for _ in range(3000):
        w = rng.random((4, 26))**rng.integers(1, 40)
        w *= np.minimum(25 / (w @ two), 15 / (w @ r[2]))[:, None]
        top = max(top, p.span(sum(a @ g for a, g in zip(w, f))))
    assert 10 < top < 17.5
    only_two = np.array([25.0])
    assert lim.worst(f, lim.corners(two[None], only_two)) == pytest.approx(58, abs=1)
    c = lim.corners(np.array([two, r[2]]), np.array([25., 15.]))
    assert lim.worst(f, c) == pytest.approx(17.4, abs=.2)


def test_annealed_and_grade4_against_the_limits():
    r = lim.readings().sum(axis=1)
    assert (r[0] + r[1]) * .004 < 25 and r[2] * .004 < 15          # annealed steel passes
    assert (r[0] + r[1]) * .015 > 25                                # typical A4 does not
    assert (r[0] + r[1]) * 182e-6 == pytest.approx(1.1, abs=.05)
    assert r[0] * .001 == pytest.approx(4.3, abs=.1)


def test_nuts():
    assert lim.V_NUT * 1e9 == pytest.approx((86.6 - 22.5) * 5.2, abs=1)
    pts = p.sphere_points(3000)
    assert p.span(lim.nut_ppm(pts, 1e-3)) == pytest.approx(1.7, abs=.05)
    assert p.span(lim.nut_ppm(pts, .2)) == pytest.approx(321, abs=2)
    assert lim.nut_rows()[0].sum() * 1e-3 == pytest.approx(3.3, abs=.1)
    assert lim.total_bound(pts) == pytest.approx(14, abs=.3)
    assert 40 / lim.nut_rows().sum() == pytest.approx(.006, abs=1e-4)


def test_worked_reading():
    """30 mg at 20 mm, piece of 0.1 cm3: by hand from the closed formula."""
    f = 30e-6 * 9.81
    chi_v = p.MU0 * .020 * f / (3 * .045**2)
    assert f == pytest.approx(2.9e-4, abs=1e-5) and chi_v == pytest.approx(1.2e-9, abs=3e-11)
    assert chi_v / 1e-7 == pytest.approx(.012, abs=3e-4)
    assert 2 * chi_v / (4 * math.pi * .05**3) * 1e6 == pytest.approx(1.5, abs=.06)


def test_sheet():
    """Sheet of carbon composite: numbers of the lesson; a narrow or poor sheet lets the field through."""
    w = 2 * math.pi * 2.128e6
    assert w * c.plate_time(.2, .001, 3e4) == pytest.approx(12.6, abs=.1)
    assert c.field_behind(.2, .001, 3e4, 2.128e6) == pytest.approx(.04, abs=.005)
    assert c.field_behind(.2, .001, 1.5e4, 2.128e6) == pytest.approx(.08, abs=.01)
    assert c.field_behind(.2, .001, 3., 2.128e6) == pytest.approx(1, abs=.01)
    # nearly perfect conductor: field between two wide half-sheets behind; the current is that of the known strip solution
    assert c.field_behind(.2, .001, 3e7, 2.128e6) < .001


def test_panel_with_ordinary_laminate():
    """2700 kpsi and 1.85 g/cm3 from the maker's sheet."""
    e = 2700e3 * 6894.76 / 1e9
    assert e == pytest.approx(18.6, abs=.05)
    assert e**(1 / 3) / 1.85 == pytest.approx(1.43, abs=.01)
    assert 68.9**(1 / 3) / 2.70 / (e**(1 / 3) / 1.85) == pytest.approx(1.06, abs=.01)


def test_nearest_metal():
    seat, u = p.screw_places()[0]
    tip = seat + u * p.THREAD_L
    r = np.linalg.norm(tip)
    assert r - .1 == pytest.approx(.0284, abs=2e-4)
    assert r - .1 - p.THREAD_R * np.hypot(tip[1], tip[2]) / r == pytest.approx(.026, abs=2e-4)


def test_farther_screws():
    pts = p.sphere_points(3000)
    for radius, value in ((.130, 20), (.140, 11)):
        total = 0
        for s, u in p.screw_places():
            s = np.array([s[0], *(s[1:] * radius / p.SCREW_RADIUS)])
            total = total + p.screw_ppm(pts, s, u, .015, .015)
        assert p.span(total) == pytest.approx(value, abs=.7)
