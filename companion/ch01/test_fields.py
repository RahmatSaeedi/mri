"""Hand calculations and second routes. A test never writes a file the book prints."""
import math

import pytest

from ch01 import fields as f


def test_centre_and_ten_centimetres_by_hand():
    # mu0 N I / 2a = 4 pi 1e-7 * 500 / 0.2; at z = a the factor is 2^(-3/2)
    assert math.isclose(f.field(0), 4e-7 * math.pi * 500 / 0.2, rel_tol=1e-8)
    assert math.isclose(f.field(0.1), f.field(0) / 2**1.5, rel_tol=1e-12)


@pytest.mark.parametrize("z", [0.0, 0.05, 0.1, 0.25])
def test_axis_formula_against_the_current(z):
    b = f.biot_savart(0.0, z)
    assert math.isclose(b[1], f.field(z), rel_tol=1e-9)
    assert abs(b[0]) < 1e-15


@pytest.mark.parametrize("z", [0.02, 0.05, 0.1, 0.3])
def test_derivatives_against_differences(z):
    assert math.isclose(f.central(f.field, z, 1e-5), f.slope(z), rel_tol=1e-6)
    assert math.isclose(f.central(f.slope, z, 1e-5), f.curvature(z), rel_tol=1e-5, abs_tol=1e-6)


def test_central_difference_is_second_order():
    e = [abs(f.central(f.field, 0.1, h) - f.slope(0.1)) for h in (0.01, 0.005)]
    assert 3.8 < e[0] / e[1] < 4.2


def test_pull_area_does_not_depend_on_speed():
    want = f.SEARCH * (f.field(0.1) - f.field(1.0))
    for duration in (0.5, 1.0, 2.0):
        assert math.isclose(f.simpson(lambda t: f.pull_voltage(t, duration), 0, duration, 800), want, rel_tol=1e-6)


@pytest.mark.parametrize("rule, order", [(f.left_sum, 1), (f.trapezoid, 2), (f.simpson, 4)])
def test_order_of_the_rules(rule, order):
    e = [abs(rule(lambda x: math.exp(-x), 0, 3, n) - (1 - math.exp(-3))) for n in (40, 80)]
    assert math.isclose(math.log2(e[0] / e[1]), order, abs_tol=0.06)


def test_wire_gradient():
    x, y, h = 0.03, 0.04, 1e-6
    size = lambda a, b: f.wire_field(math.hypot(a, b))  # noqa: E731
    gx, gy = f.wire_gradient(x, y)
    assert math.isclose((size(x + h, y) - size(x - h, y)) / 2 / h, gx, rel_tol=1e-6)
    assert math.isclose((size(x, y + h) - size(x, y - h)) / 2 / h, gy, rel_tol=1e-6)
    assert math.isclose(math.hypot(gx, gy), f.wire_field(0.05) / 0.05, rel_tol=1e-9)


def test_no_flux_is_lost():
    ends, side = f.flux_through_cylinder(f.biot_savart, 0.03, 0.095, 0.105)
    assert abs(ends + side) < 1e-4 * abs(side)
    # a field that does have a source: F = (rho, z) has divergence 3
    ends, side = f.flux_through_cylinder(lambda r, z: (r, z), 0.03, 0.095, 0.105)
    assert math.isclose(ends + side, 3 * math.pi * 0.03**2 * 0.01, rel_tol=1e-9)


def test_circulation_counts_the_current_inside():
    mu0i = f.MU0 * f.CURRENT
    assert math.isclose(f.line_integral(f.wire_vector, f.circle(0, 0, 0.03)), mu0i, rel_tol=1e-6)
    assert math.isclose(f.line_integral(f.wire_vector, f.circle(0.01, 0.005, 0.03)), mu0i, rel_tol=1e-6)
    assert abs(f.line_integral(f.wire_vector, f.circle(0.06, 0, 0.03))) < 1e-6 * mu0i


def test_stokes_for_rigid_rotation():
    # F = (-y, x): curl 2, so the circulation is 2 pi R^2
    assert math.isclose(f.line_integral(lambda p: (-p[1], p[0]), f.circle(0.4, 0.1, 0.3)),
                        2 * math.pi * 0.09, rel_tol=1e-5)


def test_the_answer():
    near, exact = f.beside_axis(0.03, 0.1), f.biot_savart(0.03, 0.1)
    assert math.hypot(near[0] - exact[0], near[1] - exact[1]) < 0.004 * math.hypot(*exact)
    assert 13.0 < f.tilt(exact) < 13.4
    # the first neglected terms explain what is left: rho^3/16 B''' and rho^4/64 B''''
    b3 = f.central(f.curvature, 0.1, 1e-4)
    b4 = (f.curvature(0.101) - 2 * f.curvature(0.1) + f.curvature(0.099)) / 1e-6
    assert math.isclose(near[0] + 0.03**3 / 16 * b3, exact[0], rel_tol=2e-3)
    assert math.isclose(near[1] + 0.03**4 / 64 * b4, exact[1], rel_tol=3e-4)


def test_linear_field_needs_a_radial_part():
    # B = (-G rho / 2, G z): outward flux zero from any cylinder
    ends, side = f.flux_through_cylinder(lambda r, z: (-r / 2, z), 0.2, -0.1, 0.3)
    assert abs(ends + side) < 1e-12


def test_tilt_limits_of_the_exercises():
    """5.5 degrees at 2.0 cm, so the safe limit is 1.8 cm; 10 degrees at 4.3 and 21.0 cm."""
    tilt = lambda z: f.tilt(f.biot_savart(f.RHO0, z))  # noqa: E731
    assert abs(tilt(.020) - 5.5) < .05
    assert tilt(.018) < 5 < tilt(.019)
    assert abs(tilt(.043) - 10) < .1 and abs(tilt(.210) - 10) < .1


def test_series_about_the_centre_fails_beyond_the_radius():
    x = 1.2 ** 2
    sums = [3.1416 * s for s in (1, 1 - 1.5 * x, 1 - 1.5 * x + 1.875 * x**2)]
    errors = [abs(s - f.field(.12) * 1e3) for s in sums]
    assert errors[0] < errors[1] < errors[2]


def test_fraction_of_the_axis_integral():
    part = f.trapezoid(f.field, -.4, .4, 80)
    assert abs(part / (f.MU0 * f.NI) - .4 / math.hypot(.4, f.A)) < 1e-4
