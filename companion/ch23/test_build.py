"""Hand calculations and second routes. A test never writes a file the book prints."""
import math

import numpy as np
import pytest

from bookdata import read
from ch22 import field as F
from ch22 import magnet as M
from ch23 import build as B
from ch23 import coil as C
from ch23 import place as P
from ch23 import zone as Z


@pytest.fixture(scope="module")
def coils():
    return M.design()[3]


def test_position_agrees_with_the_table_of_chapter_22(coils):
    # second route: slope of chapter 22 (806.4 ppm per mm, order 1: -422) times 0.5 mm
    q = P.change(coils[2], P.moved(coils[2], dz=5e-4))
    assert math.isclose(P.pp(q), 806.4 / 2, rel_tol=2e-3)
    assert math.isclose(P.orders(q)[1], -422 / 2, rel_tol=3e-3)


def test_removing_all_orders_leaves_nothing(coils):
    q = P.change(coils[2], P.moved(coils[2], dz=5e-4))
    assert P.rest(q, range(1, 13)) < 0.01 * P.pp(q)
    assert P.rest(q, []) == pytest.approx(P.pp(q))


def test_uniform_scaling_keeps_the_relative_field(coils):
    s = 0.997                                      # same current, everything 0.3 % smaller
    small = [(*(s * x for x in c[:4]), c[4] / s**2) for c in coils]
    b0 = F.field(coils, [0.1], [0.1])[0] / F.field(coils, [0.0], [0.0])[0]
    b1 = F.field(small, [0.1 * s], [0.1 * s])[0] / F.field(small, [0.0], [0.0])[0]
    assert b0[0] == pytest.approx(b1[0], rel=1e-9)
    ratio = F.field(small, [0.0], [0.0])[0][0] / F.field(coils, [0.0], [0.0])[0][0]
    assert ratio == pytest.approx(1 / s, rel=1e-9)


def test_sideways_force_is_half_and_opposite(coils):
    # direct integral of I dl x B around displaced loops, not Laplace's equation
    a, z, cur = F.filaments([coils[3]], 4)
    phi = (np.arange(24) + 0.5) * 2 * math.pi / 24
    d, total = 1e-3, 0.0
    for r, h, i in zip(a, z, cur):
        rho = np.hypot(r * np.cos(phi) + d, r * np.sin(phi))
        bz = F.field(coils[:3], rho, np.full(24, h))[0]
        total += i * r * np.sum(np.cos(phi) * bz) * 2 * math.pi / 24
    axial = P.force_between([coils[3]], coils[:3], d)
    assert total == pytest.approx(-axial / 2, rel=0.02)
    assert axial > 0


def test_layers_are_in_equilibrium():
    # pull of all layers = push of the former (not used in the recursion)
    for n, s in ((2, 5.0), (48, 20.06), (18, 7.5)):
        stress, eps = C.layers(n, s, 60e6)
        assert sum(stress) == pytest.approx(s * eps * C.E_WIRE, rel=1e-12)
    # two layers on a former as stiff as one layer: the second takes half from the first
    assert C.layers(2, 1.0, 60e6)[0] == [30e6, 60e6]


def test_balance_by_hand():
    # one layer, former of the same stiffness, no mismatch: grip = 2 sigma/E
    e = C.E_WIRE * C.T_LAYER / C.T_FORMER
    g, cool, charge, left, outer = C.balance(1, 50e6, e, C.ALPHA_WIND, 50e6)
    assert g == pytest.approx(2 * 50e6 / C.E_WIRE)
    assert (cool, charge, left) == pytest.approx((0, 50e6 / C.E_WIRE, 50e6 / C.E_WIRE))
    assert outer == pytest.approx(75e6)            # the former gives back half
    # at the moment of lift-off both formulas give the same stress
    x = C.balance(18, C.E_WIRE * C.grip(18, C.stiffness(200e9), 60e6) - 1e-5 * C.E_WIRE - 1, 200e9, 3e-3)[4]
    y = C.balance(18, C.E_WIRE * C.grip(18, C.stiffness(200e9), 60e6) - 1e-5 * C.E_WIRE + 1, 200e9, 3e-3)[4]
    assert x == pytest.approx(y, abs=10)


def test_slip_numbers_of_chapter_21():
    assert C.heat_needed(500) == pytest.approx(read("ch21", "wire_heat_to_sharing"), rel=2e-3)
    assert C.slip_limit(500) * 1e6 == pytest.approx(0.02049 / (500 * 5.119) * 1e6, rel=2e-3)
    assert C.slip_limit(500, 0.5) == pytest.approx(2 * C.slip_limit(500))


def test_resin_by_hand():
    s1, u1, s2, u2 = C.crack(6e9, 9e-3, 0.3)
    assert (s1, u1) == pytest.approx((54e6, 0.5 * 54e6 * 9e-3))
    assert (s2, u2) == pytest.approx((54e6 / 0.7, 2 * u1 / 0.7))


def test_joints():
    assert B.joints(3) == (30, 31)
    assert B.joints(8) == (12, 13)                 # two pieces per coil or one
    assert B.joints(16) == (8, 9)


def test_training_sequence():
    def needed(i):
        return 40e-6 if i > 401 else 1
    assert B.training((180, 320, 430, 480, 540), needed) == [430, 480, 500]
    assert B.training((), needed) == [500]
    assert B.training((500,), needed) == [500, 500]
    assert B.training((430, 480), needed, 20e-6) == [500]


def test_self_inductance_against_a_formula():
    # Brooks coil (square section c, mean radius 1.5 c): L = 1.6994e-6 a N^2 henry
    c = 0.1
    ind = P.self_inductance((0.10, 0.20, 0.0, c, 1.0), 1000, cell=0.0025)[0]
    assert ind == pytest.approx(1.6994e-6 * 0.15 * 1000**2, rel=5e-3)


def test_decay_and_switch():
    assert 1e-7 / 1e-11 == pytest.approx(1e4)
    assert C.loop_inductance(0.025, 1e-3) == pytest.approx(3.14159e-8 * (math.log(200) - 2), rel=1e-4)
    assert C.L0 * 500 / 10 / 3600 == pytest.approx(1.23, abs=0.01)
    assert C.dc_resistance(1000) == pytest.approx(1.72e-5 / 4.2533e-6, rel=1e-3)


def test_growing_zone_against_two_other_routes():
    # a long piece loses almost nothing at its ends: the margin alone decides
    assert Z.least_slip(480, 0.10) == pytest.approx(C.slip_limit(480), rel=0.05)
    # a short piece: energy like the smallest zone of chapter 21 (one-line estimate)
    e = Z.least_slip(500, 0.02) * 500 * C.B_PEAK * 0.02
    assert 0.8 < e / read("ch21", "wire_smallest_zone_energy") < 2
    # half of the work, twice the slip
    assert Z.least_slip(480, 0.10, 0.5) == pytest.approx(2 * Z.least_slip(480, 0.10), rel=0.05)


def test_resonance_by_hand():
    # two plates of 1 m2, 0.1 mm apart: 88.5 nF; two layers wound to and fro: one third
    assert C.layer_capacitance(2, 1.0, 1e-4, 1.0) == pytest.approx(8.854e-8 / 3)
    drop, cycles = C.shorted(0.4, 1.0)
    assert (drop, cycles) == pytest.approx((0.2, 0.8 / 0.2 / math.pi))


def test_buckling_by_hand():
    assert C.buckling(200e9, 0.02, 0.49) == pytest.approx(3.74e6, rel=0.01)
