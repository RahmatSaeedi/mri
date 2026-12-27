"""Chapter 63: known answers, a second route for each result, and the values of other chapters."""
import math
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import safety as s  # noqa: E402
from bookdata import read  # noqa: E402


def test_pull_known_answers():
    assert abs(s.weights_saturated(1.) - 22.22) < .02
    assert math.isclose(s.weights_soft(3., 2., 1 / 3), s.weights_saturated(2.))
    assert abs(s.weights_soft(.1, 1., 1 / 3) - .3 / 2.15 * s.weights_saturated(1.)) < 1e-9
    assert abs(s.weights_weak(2.26, 4.18, 1.8e-4, 4500.) - .0307) < 3e-4


def test_axis_field_against_magnet_chapter():
    b, _ = s.on_axis(np.array([read("ch22", "clinical_stray_axial_05mT"), read("ch22", "clinical_stray_axial_09mT")]))
    assert np.allclose(b, [.5e-3, .9e-3], rtol=.03)
    assert math.isclose(read("ch22", "clinical_cryostat_length") / 2, s.MOUTH)
    # the gradient integrates back to the field
    z, bb, g = s.axis()
    assert abs(np.trapezoid(g[z >= .9], z[z >= .9]) - (np.interp(.9, z, bb) - bb[-1])) < 2e-3


def test_ring_pole_against_dipole_and_ellipsoid():
    # force on poles = force from the volume form
    bt = s.Bottle()
    for z in (2.5, 2., 1.5):
        a, b = bt.pull(z)
        assert abs(a / b - 1) < 1e-3
    # a long thin full rod in a weak field: factor of a cylinder with this length (book value near 0.02 at 10:1)
    assert abs(bt.weights(1.5) / 22.5 - 1) < .01 and abs(bt.weights(2.) / 3.50 - 1) < .02 and abs(bt.weights(2.5) / .56 - 1) < .02
    # between the bounds: never above the largest local gradient, saturated
    g = s.on_axis(2. - .325)[1]
    assert bt.weights(2.) < s.weights_saturated(g)


def test_fall_known_answer():
    t, v, *_ = s.fall(lambda q: 9.8, 2., 1.)
    assert abs(t - math.sqrt(2 / 9.8)) < 2e-3 and abs(v - math.sqrt(2 * 9.8)) < .01
    # a pull that grows exponentially: v^2 = 2 a0 L (e^(d/L) - 1)
    t, v, *_ = s.fall(lambda q: math.exp((2 - q) / .25), 2., 1.)
    assert abs(v - math.sqrt(2 * .25 * (math.exp(4) - 1))) < .01


def test_fall_of_the_bottle_by_steps_in_time():
    zs = np.linspace(.85, 2.1, 60)
    bt = s.Bottle()
    acc = np.array([bt.weights(q) for q in zs]) * s.GRAV
    x, v, t, dt = 2., 0., 0., 2e-5
    while x > s.MOUTH:
        v += np.interp(x, zs, acc) * dt
        x -= v * dt
        t += dt
    a = s.read("ch63", "bottle_fall_2m0")
    assert abs(t - a[0]) < .006 and abs(v - a[1]) < .2


def test_nerve_and_heart():
    assert math.isclose(s.nerve(.36), 40.)
    assert abs(s.heart(.45) - 143.6) < .1
    assert 11 < 1660 / s.heart(.45) < 12 and 6 < 92.9 / s.heart(.45, 2.) < 7        # ratios printed with the pig data
    sr, gp = read("ch15", "head_epi_slew"), read("ch15", "head_epi_peak_gradient")
    ts = 2 * gp / sr * 1e3
    assert abs(read("ch15", "effective_radius") * sr / s.nerve(ts) - read("ch15", "head_epi_nerve_load")) < 2e-3
    stop, dt = read("ch31", "clinical_hard_stop")
    assert abs(stop * dt - .045) < 3e-4
    r = s.cylinder()["y"][0]
    assert abs(r - .363) < .002 and abs(r * stop / s.nerve(dt * 1e3) - 1.54) < .02 and abs(r * stop / s.heart(dt * 1e3) - .27) < .01
    assert abs(read("ch29", "clinical_y_body_e_field") * stop / s.heart(dt * 1e3, 2.) - .32) < .01
    soft, ds = read("ch31", "clinical_soft_stop")
    assert r * soft / s.nerve(ds * 1e3) < .3


def test_field_on_the_cylinder_by_hand():
    # a pure x gradient of Bz has Bz = G r; the other components can only add
    for name in ("x", "y", "z"):
        v = s.cylinder()[name]
        assert v[0] >= v[2] > .2 and .30 < v[1] < .50, name


def test_three_axes_between_bounds():
    q = s.cylinder()
    one = [q[n][0] for n in ("x", "y", "z")]
    assert max(one) < q["all"] < sum(one)
    assert abs(q["all"] - .634) < .01                       # recalculated independently by the reviewer


def test_front_end_and_hand_steps():
    assert math.isclose(s.FRONT, 1.225)
    a = read("ch63", "cylinder_front_at_mouth_2m0")
    x, v, t, dt = 2., 0., 0., 2e-5
    zs, bt = np.linspace(1.1, 2.1, 40), s.Bottle()
    acc = np.array([bt.weights(q) for q in zs]) * s.GRAV
    while x > s.FRONT:
        v += np.interp(x, zs, acc) * dt
        x -= v * dt
        t += dt
    assert abs(t - a[0]) < .006 and abs(v - a[1]) < .2
    # constant pull: the steps give the school formula
    rows = s.steps([2., 2., 2.], [2., 1.5, 1.])
    assert math.isclose(rows[-1][3], math.sqrt(2 / (2 * s.GRAV)))


def test_magnetization_and_shielding():
    bt = s.Bottle()
    share = [np.mean(bt.magnetize(q)[0]) * s.MU0 / s.JS for q in (2.5, 1.5)]
    assert abs(share[0] - .69) < .01 and abs(share[1] - .98) < .01
    s.SOURCE = s.unshielded()
    try:
        assert abs(s.on_axis(0.)[0] - 3) < .01
        away = bt.weights(2.5), bt.weights(1.5)
    finally:
        s.SOURCE = None
    assert abs(away[0] - 2.36) < .05 and abs(away[1] - 26.5) < .3        # values of the reviewer's own program
    assert abs(bt.weights(2.5) - .563) < .01


def test_other_chapters():
    assert read("ch24", "time_to_20mT_button") == pytest.approx(23, abs=.5)
    assert read("ch24", "largest_field_rate") == pytest.approx(.34, abs=.005)
    assert read("ch37", "limit_whole_body_normal") == 2 and read("ch37", "limit_whole_body_first") == 4 and read("ch37", "limit_head") == 3.2
    assert read("ch37", "local_tissue_temperature_limits") == [38, 39, 40]
    assert read("ch26", "bench_magnet_stray_09mT_largest") == pytest.approx(.597, abs=.005)


def test_sound():
    assert abs(s.add_levels(70, 70) - 73.01) < .01
    assert abs(480 * 10**-1.4 - 19.1) < .1
