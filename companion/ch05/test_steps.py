"""Hand calculations and second routes. A test never writes a file the book prints."""
import cmath
import math

import pytest

from ch05 import steps as s


def test_coil_by_hand_and_by_steps():
    assert s.TAU == 400 and s.U_END == 40
    assert s.coil(400) == pytest.approx(40 * (1 - math.exp(-1)))
    assert s.run(s.rk4, s.coil_slope, 0.0, 1.0, 400)[-1] == pytest.approx(s.coil(400), abs=1e-8)


def test_variable_input_formula():
    # u' = -u/tau + q(t), q = t: weighted integral of the past against RK4
    tau, t, n = 2.0, 3.0, 20000
    h = t / n
    memory = 1.5 * math.exp(-t / tau) + sum(math.exp(-(t - (k + .5) * h) / tau) * (k + .5) * h for k in range(n)) * h
    assert s.run(s.rk4, lambda x, u: -u / tau + x, 1.5, 0.003, 1000)[-1] == pytest.approx(memory, rel=1e-6)


@pytest.mark.parametrize("z", [0.1, 0.7, 1.0, 2.0])
def test_damped_motion_two_routes(z):
    for x in (0.5, 3.0, 9.0):
        assert s.damped(z, x) == pytest.approx(s.damped_by_steps(z, x), abs=1e-8)


def test_critical_is_fastest_without_sign_change_but_not_to_two_percent():
    assert s.settle(1.0) < s.settle(1.2) < s.settle(2.0)
    assert min(s.damped(1.0, 0.01 * k) for k in range(3000)) > 0
    assert min(s.damped(0.95, 0.01 * k) for k in range(3000)) < 0
    assert s.settle(0.78) < s.settle(1.0)


def test_overshoot():
    for z in (0.1, 0.5, 0.7):
        low = min(s.damped(z, 0.001 * k) for k in range(12000))
        assert -low == pytest.approx(math.exp(-math.pi * z / math.sqrt(1 - z * z)), rel=1e-5)


def test_driven_motion_reaches_the_phasor_result():
    for z, x in ((0.1, 1.0), (0.2, 0.5), (0.1, 2.0)):
        rows = s.driven(z, x, 200, 40000)
        s_end, y = rows[-1]
        assert y == pytest.approx((s.gain(x, z) * cmath.exp(1j * x * s_end)).real, abs=1e-6)


def test_width():
    assert s.width(0.02) == pytest.approx(0.04, rel=2e-3)


def test_orders():
    ex = s.coil(400)
    err = lambda m, n: abs(s.run(m, s.coil_slope, 0.0, 400 / n, n)[-1] - ex)  # noqa: E731
    for m, p in ((s.euler, 1), (s.midpoint, 2), (s.rk4, 4)):
        assert math.log2(err(m, 32) / err(m, 64)) == pytest.approx(p, abs=0.06)


def test_step_functions_have_the_stated_growth_factors():
    z = 0.3 - 0.4j
    for m, name in ((s.euler, "euler"), (s.midpoint, "midpoint"), (s.rk4, "rk4")):
        assert m(lambda t, u: z * u, 0, 1.0, 1.0) == pytest.approx(s.R[name](z))


def test_stability_limits():
    assert s.limit("euler", -1) == pytest.approx(2)
    assert s.limit("euler", 1j) < 1e-5
    assert s.limit("midpoint", 1j) < 0.02                       # grows like y^4/8: very slowly
    assert s.limit("rk4", -1) == pytest.approx(2.7853, abs=1e-3)
    assert s.limit("rk4", 1j) == pytest.approx(math.sqrt(8), abs=1e-3)
    # by running: just inside dies out, just outside grows
    f = lambda t, u: -u  # noqa: E731
    assert abs(s.run(s.rk4, f, 1.0, 2.75, 400)[-1]) < 1e-3 < 1e3 < abs(s.run(s.rk4, f, 1.0, 2.82, 400)[-1])
    assert abs(s.run(s.euler, f, 1.0, 1.95, 400)[-1]) < 1e-3 < 1e3 < abs(s.run(s.euler, f, 1.0, 2.05, 400)[-1])


def test_implicit_methods_in_the_left_half_plane():
    for a in (1e-3, 0.5, 3, 1e4):
        for b in (-50, -1, 0, 2, 1e3):
            assert abs(s.R["implicit"](complex(-a, b))) < 1
            assert abs(s.R["trapezoid"](complex(-a, b))) < 1
    assert abs(s.R["trapezoid"](0.7j)) == pytest.approx(1)
    assert abs(s.R["implicit"](0.7j)) < 1


def test_precession_sense_and_limit_of_chapter_12():
    lam = -1 / 0.1 - 2j * math.pi * 250
    assert cmath.phase(cmath.exp(lam * 1e-4)) < 0                # clockwise
    h = 2 * 0.1 / (1 + (2 * math.pi * 250 * 0.1) ** 2)
    assert abs(1 + h * lam) == pytest.approx(1, abs=1e-12)


def test_stiff_pair():
    for t in (0.3, 5, 400):
        n = 200000
        c, u = s.explicit_pair(t / n, n)[-1][1:]
        assert (c, u) == pytest.approx(s.pair(t), rel=1e-4)
    assert abs(s.explicit_pair(1.05, 300)[-1][2]) > 1e6
    assert s.implicit_pair(100, 100)[-1][2] == pytest.approx(40, abs=0.01)


def test_plate_against_the_series():
    # the difference is an error of order dx^2 (dt follows dx^2): a quarter for half the slice
    def off(n, dt):
        u = s.plate(n, dt, 90)[1][-1][1]
        return [u[n * q // 10] - s.series(s.THICK * q / 10, 90) for q in (1, 5, 10)]
    for a, b in zip(off(20, 1.0), off(40, 0.25)):
        assert abs(b) < 4e-4
        assert a / b == pytest.approx(4, abs=0.1)
    assert s.crossing(s.plate(40, 0.125, 120)[1]) == pytest.approx(s.delay(), abs=0.15)


def test_plate_short_time_by_error_function():
    # before the far face matters: erfc(x / 2 sqrt(D t)); at the far face the insulated wall doubles it
    x, t = 0.003, 10.0
    assert s.series(x, t) == pytest.approx(math.erfc(x / (2 * math.sqrt(s.D * t))), rel=1e-6)
    assert s.delay() * s.D == pytest.approx((s.THICK / (2 * 1.58491)) ** 2, rel=2e-3)     # erfc(1.58491) = 0.025
    assert s.delay(0.02, thick=0.02) == pytest.approx(4 * s.delay(), rel=1e-6)


def test_limit_of_the_grid():
    big = lambda r, n: max(map(abs, s.plate(10, r * 1e-6 / s.D, n * r * 1e-6 / s.D)[1][-1][1]))  # noqa: E731
    assert big(0.5, 2000) <= 1 + 1e-9                            # weighted means never leave the range
    assert big(0.52, 2000) > 1e6
    # insulated wall and held wall: the exact limit for 10 slices lies slightly above 1/2
    exact = 0.5 / math.sin(19 * math.pi / 40) ** 2
    assert big(exact * 0.999, 20000) < 2 < big(exact * 1.002, 20000)


def test_implicit_plates():
    for th in (0.5, 1.0):
        assert s.crossing(s.theta_plate(40, 0.5, 120, th)[1]) == pytest.approx(s.delay(), abs=0.7)
        assert max(max(map(abs, u)) for _, u in s.theta_plate(10, 60, 3000, th)[1]) < 2
    # orders in time against the grid's own exact course (very small steps)
    ref = s.theta_plate(10, 0.05, 200, 0.5)[1][-1][1][-1]
    e = lambda th, dt: abs(s.theta_plate(10, dt, 200, th)[1][-1][1][-1] - ref)  # noqa: E731
    assert math.log2(e(1.0, 5) / e(1.0, 2.5)) == pytest.approx(1, abs=0.1)
    assert math.log2(e(0.5, 10) / e(0.5, 5)) == pytest.approx(2, abs=0.2)


def test_laplace_square():
    u = s.laplace()
    assert u[2][2] == pytest.approx(25)                          # four turned copies add up to 100 everywhere
    assert u[1][1] == pytest.approx(42.857, abs=1e-3)
    assert u[3][2] == pytest.approx(9.821, abs=1e-3)


def test_euler_steps_for_the_error_of_rk4():
    err = abs(s.run(s.rk4, s.coil_slope, 0.0, 100, 4)[-1] - s.coil(400))
    # Euler error 40/(2 e n), so n = 20/(e err)
    assert s.euler_steps(err) == pytest.approx(20 / (math.e * err), rel=1e-3)
    assert 12000 < s.euler_steps(err) < 13000


def test_floor_gain_from_motion_in_time():
    # RK4 on y'' = -(y - f) - 2 z (y' - f'), floor f = cos(x s)
    z, x = 0.78, 3.0
    g = lambda t, u: complex(u.imag, -(u.real - math.cos(x * t)) - 2 * z * (u.imag + x * math.sin(x * t)))  # noqa: E731
    h = 0.002
    tail = [abs(u.real) for u in s.run(s.rk4, g, 0j, h, 15000)[12000:]]
    assert max(tail) == pytest.approx(s.floor_gain(x, z), rel=1e-4)


def test_lossy_plate_ends_at_the_steady_state():
    rows = s.plate_with(10, 4, 8000, loss=s.AIR)
    assert rows[-1][1][-1] == pytest.approx(1 / (1 + s.AIR * s.THICK / s.KAPPA), rel=1e-6)
    assert s.plate_with(10, 4, 200)[-1][1] == pytest.approx(s.plate(10, 4, 200)[1][-1][1])


def test_design_depths():
    assert s.delay(0.002) < 5 < s.delay(0.0021)


def test_field_diffusion_in_copper_by_hand():
    # exercise 12: 1.7241e-8 ohm m / (4 pi 1e-7) = 0.01372 m2/s; 4 L^2 / (pi^2 D) with L = 10 mm
    d = 1.7241e-8 / (4 * math.pi * 1e-7)
    assert 1 / (s.constant("vacuum_permeability") * s.SIGMA_CU) == pytest.approx(d, rel=1e-3)
    assert 4 * 0.01 ** 2 / (math.pi ** 2 * d) == pytest.approx(2.95e-3, abs=5e-6)
