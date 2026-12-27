"""Hand calculations and second routes. A test never writes a file the book prints."""
import math

import numpy as np
import pytest

from bookdata import read
from ch22 import design as D
from ch22 import fem
from ch22 import field as F
from ch22 import magnet as M


@pytest.fixture(scope="module")
def coils():
    return M.design()[3]


def test_loop_on_and_off_the_axis():
    # centre of a loop of 0.5 m: mu0/(2a) = 1.2566e-6
    assert math.isclose(F.loop_field(0.5, 0.0, 0.0, 0.0)[0], 1.25664e-6, rel_tol=1e-5)
    # far away the loop is a dipole: Bz = -mu0 m / (4 pi r^3) in its plane
    assert math.isclose(F.loop_field(0.5, 0.0, 50.0, 0.0)[0], -1e-7 * math.pi * 0.25 / 50**3, rel_tol=2e-4)


def test_loop_against_direct_biot_savart():
    phi = (np.arange(4000) + 0.5) * 2 * math.pi / 4000
    a, r, d = 0.5, 0.31, 0.22
    dist = np.sqrt((r - a * np.cos(phi)) ** 2 + (a * np.sin(phi)) ** 2 + d**2)
    bz = 1e-7 * np.sum(a * (a - r * np.cos(phi)) / dist**3) * 2 * math.pi / 4000
    br = 1e-7 * np.sum(a * d * np.cos(phi) / dist**3) * 2 * math.pi / 4000
    assert F.loop_field(a, 0.0, r, d) == pytest.approx((bz, br), rel=1e-8)


def test_solenoid_by_hand():
    # c2 = -1.5/(1 + (b/a)^2)^2, here with b/a = 1: -0.375
    a = 0.5
    c = F.sheet_field(a, -a, a, 1e-6, np.array([0.0, 0.01]))[0]
    assert math.isclose((c[1] / c[0] - 1) / 0.02**2, -0.375, rel_tol=2e-3)
    assert math.isclose(c[0], F.MU0 / math.sqrt(2), rel_tol=1e-9)


def test_helmholtz_and_maxwell_pairs():
    assert math.isclose(F.loop_zonal(1.0, 0.5, 2), 0, abs_tol=1e-20)
    assert math.isclose(F.loop_zonal(1.0, math.sqrt(3) / 2, 3), 0, abs_tol=1e-20)
    assert math.isclose(M.loop_pairs(1)[0][0], 0.5, rel_tol=1e-9)


def test_axis_determines_the_volume(coils):
    t, r = 0.9, 0.2
    direct = F.field(coils, [r * math.sin(t)], [r * math.cos(t)], 10)[0][0] / F.zonal(coils, 0) - 1
    series = sum(v * M.eval_legendre(n, math.cos(t)) for n, v in M.zonal_ppm(coils, range(2, 41, 2), r).items())
    assert math.isclose(1e6 * direct, series, abs_tol=1e-3)


def test_field_inside_winding_meets_field_outside(coils):
    p = np.array([0.45, 0.62]), np.array([0.3, 0.1])
    assert np.allclose(F.field_inside(coils, *p), F.field(coils, *p, 12), rtol=1e-6)


def test_design_meets_its_limits(coils):
    assert math.isclose(F.zonal(coils, 0), 3.0, abs_tol=1e-4)
    assert M.deviation(coils)[0] <= 10
    assert M.stray_distance(coils, 0.0, 0.5e-3) <= 5.0
    assert M.stray_distance(coils, math.pi / 2, 0.5e-3) <= 3.0
    assert max(c[3] for c in coils) <= 0.8 + 1e-9 and min(c[0] for c in coils) >= 0.5 - 1e-9


def test_three_routes_to_the_energy(coils):
    rings = F.energy_from_inductance(coils)
    assert math.isclose(sum(f[2] for f in F.body_forces(coils)), rings, rel_tol=5e-4)
    coarse, fine = (fem.solve(coils, h) for h in (0.02, 0.01))
    assert math.isclose(fine[0], rings, rel_tol=2e-3)
    assert abs(fine[0] - rings) < 0.5 * abs(coarse[0] - rings)          # it converges
    assert max(fine[2]) < max(p[0] for p in F.peak_field(coils))        # element centres lie inside


def test_the_checks_can_fail(coils):
    wrong = [*coils[:3], (*coils[3][:4], 0.9 * coils[3][4])]            # shield with 10 % too little
    assert M.deviation(wrong)[0] > 50
    assert M.stray_distance(wrong, 0.0, 0.5e-3) > 5.0


def test_mutual_inductance_by_flux():
    # small loop on the axis of a large one: M = pi b^2 B
    b = 0.001
    assert math.isclose(F.mutual(0.5, b, 0.2), math.pi * b**2 * F.loop_field(0.5, 0, 0, 0.2)[0], rel_tol=1e-4)


def test_single_ring_self_inductance():
    # 1 cm x 1 cm section, mean radius 0.5 m: mu0 a (ln(8a/0.00447) - 2) = 3.154e-6 H per turn^2
    w = F.energy_from_inductance([(0.495, 0.505, 100.0, 100.01, 1e4)], cell=0.001)   # 1 A in each of two far rings
    assert math.isclose(w, F.MU0 * 0.5 * (math.log(4 / 0.00447) - 2), rel_tol=2e-3)


def test_nbti_against_the_facts_file():
    ratio = lambda b, t: M.jc_nbti(b, t) / 3e9                            # noqa: E731
    assert ratio(3, 4.2) == pytest.approx(1.60, abs=0.01)
    assert ratio(5.4, 4.2) == pytest.approx(0.89, abs=0.01)
    assert ratio(9, 1.8) == pytest.approx(0.77, abs=0.01)


def test_random_errors_grow_with_sigma(coils):
    assert np.median(M.random_errors(coils, 0.5, 200)) > 2 * np.median(M.random_errors(coils, 0.2, 200))


def test_published_values(coils):
    w, i, ind = (read("ch22", f"clinical_{k}") for k in ("energy", "current", "inductance"))
    assert math.isclose(w, ind * i**2 / 2, rel_tol=1e-3)
    assert math.isclose(w, F.energy_from_inductance(coils), rel_tol=1e-3)


def test_sideways_shift_against_a_moved_winding(coils):
    # move the filaments of main coil 2 by 1 mm in x and compare the two ends phi = 0 and 180 degrees
    c, r, z = coils[1], 0.15, 0.1
    f = F.filaments([c], 6)[:, :36]
    near, far = (F.loop_field(f[0], f[1], np.array([[q]]), np.array([[z]]))[0] @ f[2] for q in (r - 1e-3, r + 1e-3))
    assert M.sideways_ppm([c])[0] > 1e6 * abs(float(far[0] - near[0])) / M.B0 > 0


def test_axial_forces_split_adds_up(coils):
    whole = [f[1] / 1e6 for f in F.body_forces(coils)]
    for (main, shield), k in zip(M.axial_force_parts(coils), (2, 3)):
        assert main + shield == pytest.approx(whole[k], abs=0.01)


def test_first_order_of_the_sensitivity_matrix(coils):
    # an end coil moved 1 mm: the linear term is the slope of its own field on the axis, moved with it
    f = F.filaments([coils[2]], 6)[:, :36]
    second = [float((F.loop_field(f[0], f[1], np.array([[1e-6]]), np.array([[q]]))[0] @ f[2])[0]) for q in (-1e-2, 0, 1e-2)]
    curvature = (second[0] - 2 * second[1] + second[2]) / 1e-4
    assert M.harmonics_per_mm(coils)[2, 0, 0] == pytest.approx(-1e6 * curvature * 1e-3 * D.R_DSV / M.B0, rel=0.01)
