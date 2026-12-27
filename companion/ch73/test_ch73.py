"""Second routes to the numbers of chapter 73. Writes no file."""
import math
import os
import sys
from dataclasses import replace

import numpy as np
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bookdata import read  # noqa: E402
from ch73 import body as A  # noqa: E402


def test_angle_rule_against_angles_it_was_not_given():
    ends = (A.T1RHO[0], A.T1RHO[55])
    for t in (30, 70, 90):
        assert A.time_constant(t, ends) == pytest.approx(A.T1RHO[t], rel=.08)


def test_dipole_average_vanishes_at_the_magic_angle():
    """Direct route: field of a neighbour proton on a fibre at theta, seen along B0."""
    for t in (0, 20, A.MAGIC, 80):
        u = np.array([math.sin(math.radians(t)), 0, math.cos(math.radians(t))])
        bz = 3 * u[2] * u[2] - 1
        assert (bz / 2) ** 2 == pytest.approx(A.order(t), abs=1e-12)
    assert A.order(A.MAGIC) == pytest.approx(0, abs=1e-12)


@pytest.mark.parametrize("ends,low,high", [(A.DU, 24, 29), (A.WU, 9, 11)])
def test_the_piece_becomes_brighter(ends, low, high):
    r = A.piece_signal(A.SECOND, ends) / A.piece_signal(A.FIRST, ends)
    assert low < r < high


def test_pictures_agree_with_the_sum():
    im = {k: A.ankle(s) for k, s in (("a", A.FIRST), ("b", A.SECOND))}
    quiet = A.ankle(replace(A.SECOND, noise=0))
    assert A.spot(quiet, 75) == pytest.approx(A.TENDON * A.piece_signal(A.SECOND), rel=.05)
    assert A.spot(im["b"], 75) > 10 * A.spot(im["a"], 25)


def test_three_measurements_separate_the_causes():
    f = A.needed_fluid()
    first = lambda **k: A.piece_signal(replace(A.FIRST, **k))
    angle = A.piece_signal(replace(A.SECOND, te=.1)) / first(te=.1)
    fluid = first(te=.1, fluid=f) / first(te=.1)
    assert angle < 1.05 and fluid > 1.5
    assert first(fluid=f) == pytest.approx(A.piece_signal(A.SECOND), rel=1e-9)


def test_vein_against_a_sum_of_dipoles():
    """Infinite cylinder: shift outside at distance 2R, field perpendicular, from line dipoles."""
    dchi, R, B = 5e-7, 1.0, 3.0
    z = np.linspace(-400, 400, 160001)
    m = dchi * B * math.pi * R ** 2                      # moment per length times mu0
    r = np.sqrt(4 * R * R + z ** 2)
    along = np.sum(m / (4 * math.pi) * (3 * (2 * R / r) ** 2 - 1) / r ** 3) * (z[1] - z[0])
    assert along == pytest.approx(dchi * B / 2 * (1 / 2) ** 2, rel=1e-3)
    assert A.vein_hz(dchi, 90) == pytest.approx(-A.vein_hz(dchi, 0) / 2)


def test_sphere_is_the_ball_of_chapter_8():
    assert A.sphere_hz(9.41e-6, 1, 1) == pytest.approx(read("ch08", "air_ball_shift_pole_clinical"), rel=2e-3)
    assert A.sphere_hz(9.41e-6, 14, 30) == pytest.approx(81, abs=1)


def test_metal_keeps_the_signal_of_a_plain_field():
    assert A.beside_metal("none", step=.5).mean() == pytest.approx(
        A.shaded(*np.meshgrid(np.arange(-50, 50, .1), np.arange(-50, 50, .1))).mean(), rel=.12)
    f = A.sphere_hz(A.METAL["cobalt"] * 1e-6, 14, A.reach("cobalt", 1000, 1.5), 1, 1.5)
    assert f == pytest.approx(1000)


def test_false_alarms_by_counting():
    x = np.random.default_rng(1).normal(size=400000)
    assert np.mean(x > 2) == pytest.approx(A.normal_tail(2), abs=8e-4)


def test_handover_matches_the_functions():
    assert read("ch73", "vein_shift_parallel_3t") == pytest.approx(A.vein_hz(A.deoxy_shift(.43, .65), 0), abs=.06)
    assert A.DU == (read("ch73", "tendon_t2star_along_field"), read("ch73", "tendon_t2star_magic_angle"))


def test_two_organs_change_places():
    """Spleen and liver at 3 T by a stepped Bloch model, not by the formula of the lesson."""
    def shown(water, t1, t2, tr, te, dt=.01):
        mz = 0.0
        for _ in range(int(tr / dt)):
            mz += dt * (1 - mz) / t1
        for _ in range(int(te / dt)):
            mz -= dt * mz / t2
        return water * mz
    spleen, liver = (.793, 1328, 61), (.763, 810, 34)
    assert shown(*liver, 500, 5) / shown(*spleen, 500, 5) == pytest.approx(1.32, abs=.01)
    assert shown(*spleen, 5000, 60) / shown(*liver, 5000, 60) == pytest.approx(2.22, abs=.01)


def test_one_motion_fits_one_field_only():
    share, tau = A.one_motion(1.25, .029)
    free = np.array([1 / 4.3, 1 / 2.0])
    assert 1 / (free + share * np.array(A.pair_rates(tau, 3.0))) == pytest.approx([1.25, .029], rel=.01)
    assert 1 / (free[0] + share * A.pair_rates(tau, 1.5)[0]) < .5            # table of chapter 12: 0.98 s
    slow, fast = A.pair_rates(1e-13, 3.0)
    assert slow == pytest.approx(fast, rel=1e-3)                             # very fast motion: T1 = T2


def test_slow_part_lowers_the_ratio():
    f, a, b = A.SLOW["healthy"]
    dark = f * math.exp(-10 / a) + (1 - f) * math.exp(-10 / b)
    assert 3.5 < A.piece_signal(A.SECOND) / dark < 6 and 3.5 < A.piece_signal(A.SECOND, A.WU) / dark < 6
