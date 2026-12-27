"""Hand calculations and second routes. A test never writes a file the book prints."""
import math

import pytest

from bookdata import constant
from ch11 import nmr


def test_gamma_from_g_factor():
    # a different input route: g factor and nuclear magneton instead of gamma itself
    g = constant("proton_g_factor") * constant("nuclear_magneton") / nmr.HBAR
    assert math.isclose(g, nmr.GAMMA, rel_tol=1e-8)
    shield = 1 - constant("proton_gyromagnetic_ratio_shielded_water") / nmr.GAMMA
    assert math.isclose(shield, constant("proton_shielding_water"), rel_tol=1e-3)


def test_magnetization_by_hand():
    # 50 mT, 293 K: 6.674e28 * (2.8213e-26)^2 * 0.05 / (4 * 1.380649e-23 * 293)
    hand = 6.674e28 * 2.8213e-26**2 * 0.05 / (4 * 1.380649e-23 * 293)
    n = nmr.proton_density(constant("water_density_293K"))
    assert math.isclose(nmr.magnetization(0.05, 293, n), hand, rel_tol=2e-4)
    assert math.isclose(nmr.curie(0.05, 293, n), hand, rel_tol=2e-4)


@pytest.mark.parametrize("spin", [0.5, 1, 1.5, 2.5])
def test_curie_against_sum_over_levels(spin):
    # at 3 K and 3 T x is 2e-3: the exact sum and the straight line still agree
    exact = nmr.mean_moment_by_levels(3, 3, spin)
    assert math.isclose(exact, nmr.curie(3, 3, 1.0, spin), rel_tol=1e-4)


def test_curie_can_fail():
    # at 5 mK the straight line promises too much
    assert nmr.curie(3, 0.005, 1.0) > 1.1 * nmr.mean_moment_by_levels(3, 0.005, 0.5)


def test_directions_give_the_same_average():
    for p in (0.0, 0.1, 0.3):
        assert math.isclose(nmr.mean_cosine(p), p, abs_tol=1e-6)
    z = [d[1] for d in nmr.directions(0.2, 4000)]
    assert math.isclose(sum(z) / len(z), 0.2, abs_tol=1e-3)


def test_free_precession_is_clockwise():
    # a quarter turn about +z: x -> -y for gamma > 0
    m = nmr.rotate((1.0, 0.0, 0.0), (0.0, 0.0, 1.0), math.pi / 2)
    assert m == pytest.approx((0, -1, 0), abs=1e-12)


def test_rotation_obeys_the_equation():
    # dM/dt = gamma M x B, by a small step
    m, axis, h = (0.36, 0.48, 0.8), (0.6, 0.0, 0.8), 1e-6
    a = nmr.rotate(m, axis, h)
    cross = (m[1] * axis[2] - m[2] * axis[1], m[2] * axis[0] - m[0] * axis[2],
             m[0] * axis[1] - m[1] * axis[0])
    for k in range(3):
        assert math.isclose((a[k] - m[k]) / h, cross[k], abs_tol=2e-6)


def test_90_degree_pulse_ends_on_plus_y():
    f1 = nmr.GBAR * 20e-6
    assert math.isclose(1 / (4 * f1), 293.6e-6, rel_tol=1e-3)
    assert nmr.pulse(f1, 0, 1 / (4 * f1)) == pytest.approx((0, 1, 0), abs=1e-12)


def test_laboratory_frame_agrees():
    # 625 turns followed in the laboratory frame, without the effective field
    b0, b1 = 0.05, 20e-6
    f0, t90 = nmr.GBAR * b0, 1 / (4 * nmr.GBAR * b1)
    assert math.isclose(f0 * t90, 625)
    tuned, _ = nmr.lab_run(b0, nmr.rotating_field(b1, f0), t90, 60)
    assert math.isclose(nmr.transverse(tuned), 1, abs_tol=1e-3)
    off, _ = nmr.lab_run(b0, nmr.rotating_field(b1, 0.999 * f0), t90, 60)
    expected = nmr.pulse(nmr.GBAR * b1, 0.001 * f0, t90)
    assert math.isclose(off[2], expected[2], abs_tol=1e-2)


def test_wrong_sense_of_rotation_does_nothing():
    b0, b1 = 0.05, 20e-6
    f0 = nmr.GBAR * b0
    m, _ = nmr.lab_run(b0, nmr.rotating_field(b1, -f0), 1 / (4 * nmr.GBAR * b1), 60)
    assert nmr.transverse(m) < 1e-3


def test_rabi_formula():
    for r in (0, 0.5, 1, 2.5):
        eff = math.hypot(1, r)
        p = math.sin(math.pi * eff * 0.25) ** 2 / (1 + r * r)
        assert math.isclose((1 - nmr.pulse(1, r, 0.25)[2]) / 2, p, abs_tol=1e-12)


def test_transverse_plane_is_reached_up_to_offset_f1():
    # the first draft said an off-resonance pulse can never bring all of M there
    reach = lambda r: max(nmr.transverse(nmr.pulse(1, r, k / 4000)) for k in range(4001))  # noqa: E731
    assert reach(0.8) > 0.9999
    assert math.isclose(reach(2.5), 2 * 2.5 / 7.25, rel_tol=1e-3)


def test_receiver_shows_the_rotating_frame():
    # 100 Hz too low a reference, 2.5 ms = a quarter turn: phase -90 degrees
    z = nmr.demodulate(20100, 20000, 0.0, 2.5e-3, 2e-4)
    assert z.real == pytest.approx(0, abs=1e-2)
    assert z.imag == pytest.approx(-1, abs=1e-2)


def test_adiabatic_sweep():
    # a long sweep from far away: the closed formula of the endless sweep
    assert nmr.sweep(1000, 100e3, 0.02)[2] == pytest.approx(
        nmr.landau_zener_mz(1000, 100e3, 0.02), abs=0.05)
    assert nmr.sweep(700, 1e4, 0.01, 8000)[2] < -0.9
    # the printed limits: half of B1, and ten times faster (true value and formula)
    assert nmr.sweep(500, 1e4, 0.01, 8000)[2] == pytest.approx(-0.71, abs=0.01)
    assert nmr.sweep(1000, 1e4, 0.001)[2] == pytest.approx(-0.59, abs=0.005)
    assert nmr.landau_zener_mz(1000, 1e4, 0.001) == pytest.approx(-0.25, abs=0.01)


def test_voltage_by_hand():
    # 1.3376e7 rad/s * 1.375e-10 T * 3.1416e-4 m^2 = 5.78e-7 V
    assert math.isclose(nmr.loop_voltage(0.05, 1.6414e-4), 5.78e-7, rel_tol=1e-3)


def test_bloch_siegert():
    b0, b1 = 0.001, 2e-5
    f0, f1 = nmr.GBAR * b0, nmr.GBAR * b1
    shifted = nmr.slow_turning(b0, b1, f0 + f1**2 / (4 * f0))
    assert shifted < nmr.slow_turning(b0, b1, f0)
    assert shifted < nmr.slow_turning(b0, b1, f0 + 2 * f1**2 / (4 * f0))
