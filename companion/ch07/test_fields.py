"""Hand calculations and second routes. A test never writes a file the book prints."""
import math

import numpy as np
import pytest

from ch07 import fields as f


def test_loop_against_sum_of_pieces():
    for z in (0.0, 0.05, 0.3):
        b = f.wire_field(f.circle(0.1), np.array([0, 0, z]), 0.01)
        assert b[2] == pytest.approx(f.loop_axis(z, 0.1, 0.01), rel=1e-4)
        assert abs(b[0]) < 1e-9 * b[2]


def test_direction_of_the_field():
    # current from +x to +y: field up inside the loop, down outside in its plane
    assert f.wire_field(f.circle(1), np.zeros(3), 1)[2] > 0
    assert f.wire_field(f.circle(1), np.array([2.0, 0, 0]), 1)[2] < 0
    # off the axis above the loop, the lines spread outwards
    assert f.wire_field(f.circle(1), np.array([0.3, 0, 0.8]), 1)[0] > 0


def test_pair_by_hand():
    # 0.71554 * 4 pi 1e-7 * 0.01 / 0.1 = 89.92 nT
    assert f.pair_axis(0, 0.1, 0.01, 0.1) == pytest.approx(89.92e-9, rel=1e-4)


def test_only_gap_equal_to_radius_kills_the_second_derivative():
    def second(gap, h=1e-3):
        b = lambda z: f.pair_axis(z, 1, 1 / f.MU0, gap)  # noqa: E731
        return (b(h) - 2 * b(0) + b(-h)) / h**2
    assert abs(second(1.0)) < 1e-4
    assert second(0.9) < -0.05 and second(1.1) > 0.05


def test_fourth_order_coefficient():
    z = 0.05
    c = (1 - f.pair_axis(z, 1, 1, 1) / f.pair_axis(0, 1, 1, 1)) / z**4
    assert c == pytest.approx(144 / 125, rel=1e-2)


def test_solenoid_as_a_stack_of_loops():
    n = 3000
    zs = (np.arange(n) + 0.5) / n * 1.2 - 0.6
    stack = sum(f.loop_axis(0.25 - z, 0.45, 1.2 / n) for z in zs)
    assert f.solenoid_axis(0.25, 1.2, 0.45, 1) == pytest.approx(stack, rel=1e-6)
    # the first draft called this a loss of 25 % against the centre; it is 6.4 %
    assert 1 - f.solenoid_axis(.25, 1.2, .45, 1) / f.solenoid_axis(0, 1.2, .45, 1) == pytest.approx(0.064, abs=1e-3)


def test_circulation_counts_the_current():
    # Ampere's law without using it: walk around one side of a loop with Biot-Savart
    wire, n = f.circle(1, n=2000), 400
    total = 0.0
    for k in range(n):
        t = 2 * math.pi * (k + 0.5) / n
        # around the wire at (1, 0), whose current runs towards +y; right hand rule
        r = np.array([1 + 0.4 * math.cos(t), 0, -0.4 * math.sin(t)])
        dl = 0.4 * 2 * math.pi / n * np.array([-math.sin(t), 0, -math.cos(t)])
        total += f.wire_field(wire, r, 1.0) @ dl
    assert total == pytest.approx(f.MU0, rel=1e-3)


def test_dipole_far_away():
    r = np.array([6.0, 3.0, 9.0])
    m = np.array([0, 0, math.pi])
    assert f.wire_field(f.circle(1), r, 1.0) == pytest.approx(f.dipole(m, r), rel=5e-2, abs=1e-12)
    assert f.loop_axis(3, 1, 1) / f.dipole(m, np.array([0, 0, 3.0]))[2] == pytest.approx(0.9**1.5, rel=1e-9)


def test_reciprocity_by_two_integrals():
    pair = [(f.circle(.1, .05), 1.0), (f.circle(.1, -.05), 1.0)]
    there = f.flux_through_disc(pair, .01, 0)
    back = 2 * f.flux_through_disc([(f.circle(.01), 1.0)], .1, .05, 60)
    assert there == pytest.approx(back, rel=1e-4)
    assert there == pytest.approx(2 * f.mutual_coaxial(.1, .01, .05), rel=1e-4)


def test_neumann_and_closed_formula():
    assert f.mutual_neumann(.1, .1, .1) == pytest.approx(f.mutual_coaxial(.1, .1, .1), rel=1e-9)
    assert f.mutual_neumann(.1, .03, .05) == pytest.approx(f.mutual_coaxial(.03, .1, .05), rel=1e-9)


def test_voltage_by_hand():
    # 1.3376e7 * 8.992e-8 * 3.1416e-4 = 3.779e-4 V
    assert f.W_BENCH * f.pair_axis(0, .1, .01, .1) * f.AREA == pytest.approx(3.779e-4, rel=1e-3)


def test_faraday_by_a_finite_difference():
    flux = lambda t: f.pair_axis(0, .1, .01, .1) * f.AREA * math.cos(f.W_BENCH * t)  # noqa: E731
    h, t = 1e-12, 1 / f.F_BENCH / 4
    assert -(flux(t + h) - flux(t - h)) / (2 * h) == pytest.approx(3.779e-4, rel=1e-3)


def test_wave_solves_both_laws():
    # E_y = c B_z = f(x - ct): check dE/dx = -dB/dt and -dB/dx = mu0 eps0 dE/dt
    e = lambda x, t: math.sin(3 * (x - f.C * t))  # noqa: E731
    b = lambda x, t: e(x, t) / f.C  # noqa: E731
    x, t, h, k = 0.2, 1e-9, 1e-5, 1e-14
    ex, bx = (e(x + h, t) - e(x - h, t)) / 2 / h, (b(x + h, t) - b(x - h, t)) / 2 / h
    et, bt = (e(x, t + k) - e(x, t - k)) / 2 / k, (b(x, t + k) - b(x, t - k)) / 2 / k
    assert ex == pytest.approx(-bt, rel=1e-4)
    assert -bx == pytest.approx(f.MU0 * f.EPS0 * et, rel=1e-4)


def test_poynting_fills_the_solenoid():
    b, rate, r = 0.3, 7.0, 0.05                     # T, T/s, m; one metre of length
    inflow = (rate * r / 2) * b / f.MU0 * 2 * math.pi * r
    h = 1e-6
    u = lambda t: (b + rate * t) ** 2 / 2 / f.MU0 * math.pi * r**2  # noqa: E731
    assert inflow == pytest.approx((u(h) - u(-h)) / 2 / h, rel=1e-6)


def test_one_percent_limit_of_the_static_law():
    lam = f.C / f.F_CLIN
    assert f.retarded_factor(lam / 44, f.F_CLIN) == pytest.approx(1.01, abs=3e-4)


def test_exercises_and_examples_of_the_closing():
    """Numbers printed in the worked examples and answers, by a route of their own."""
    # best radius for a depth of 7 cm: scan, no derivative
    radii = np.linspace(.02, .3, 28001)
    best = radii[np.argmax([f.loop_axis(.07, a, 1.0) for a in radii])]
    assert best == pytest.approx(math.sqrt(2) * .07, rel=1e-3)
    assert f.loop_axis(.07, best, 1.0) * 1e6 == pytest.approx(3.45, abs=.01)
    # exercise 13: two loops with opposite currents, gap sqrt(3) R
    R = .1

    def anti(z, gap):
        return f.loop_axis(z - gap / 2, R, 1.0) - f.loop_axis(z + gap / 2, R, 1.0)
    gap = math.sqrt(3) * R
    slope = (anti(1e-4, gap) - anti(-1e-4, gap)) / 2e-4
    assert slope * 1e6 == pytest.approx(80.6, abs=.1)
    assert anti(.01, gap) / .01 == pytest.approx(slope, rel=2e-3)
    assert abs(anti(.01, R) / .01 / ((anti(1e-4, R)) / 1e-4) - 1) > 5e-3
    # exercise 14: distance at which the pair is 100 ppm off, by the sum of pieces
    wires = [f.circle(R, -R / 2), f.circle(R, R / 2)]

    def off(p):
        b = sum(f.wire_field(w, np.array(p), 1.0)[2] for w in wires)
        b0 = sum(f.wire_field(w, np.zeros(3), 1.0)[2] for w in wires)
        return abs(b / b0 - 1) * 1e6
    assert off([0, 0, .0097]) == pytest.approx(100, abs=3)
    assert off([.0123, 0, 0]) == pytest.approx(100, abs=3)


def test_why_two_loops():
    """The pair does not make the field over the receiver's disc more uniform; it makes the place along the axis harmless."""
    R = .1
    up, low = f.circle(R, R / 2, 2880), f.circle(R, -R / 2, 2880)

    def at(wires, p):
        return sum(f.wire_field(w, np.array(p), 1.0)[2] for w in wires)
    for wires in ([low], [low, up]):
        assert (at(wires, [.01, 0, 0]) / at(wires, [0, 0, 0]) - 1) * 1e6 == pytest.approx(-43.6, abs=.2)
    assert abs(at([low], [0, 0, .01]) / at([low], [0, 0, 0]) - 1) == pytest.approx(.119, abs=.001)
    assert (at([low, up], [0, 0, .01]) / at([low, up], [0, 0, 0]) - 1) * 1e6 == pytest.approx(-113.9, abs=.3)
    for gap, change in ((.9, .06), (1.1, -.06)):
        assert f.pair_axis(0, 1, 1, gap) / f.pair_axis(0, 1, 1, 1) - 1 == pytest.approx(change, abs=.002)


def test_delay_and_size_against_the_wavelength():
    r = math.hypot(.1, .05)
    assert r / f.C * 1e9 == pytest.approx(.37, abs=.005)
    assert 1e9 / f.F_BENCH == pytest.approx(470, abs=1)
    assert f.retarded_factor(1 / 44, f.C) == pytest.approx(1.01, abs=.0003)   # wavelength 1 m
    assert f.C / (f.GBAR * .064) / .30 == pytest.approx(370, abs=5)
