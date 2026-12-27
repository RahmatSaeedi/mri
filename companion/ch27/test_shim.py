"""Each test takes a second route to a result of the chapter."""
import json
import math
import os

import numpy as np
import pytest

from ch08.matter import outside_sphere
from ch26.field import cube_field
from ch27 import bench, clinical, harmonics, monitor, person

HERE = os.path.dirname(os.path.abspath(__file__))


def test_dipole_against_a_real_cube():
    c, b = np.array([[0.05, 0.10, 0.24]]), np.array([0.7])
    p = harmonics.sphere_points(0.1, 50)
    exact = cube_field(p, c, b, 0.012, bench.BR)[:, 2]
    dipole = bench.dipole_z(p, c, b, 8 * bench.UNIT)[:, 0]
    assert np.allclose(exact, dipole, rtol=0, atol=2e-3 * np.abs(exact).max())


def test_mean_over_the_sphere_is_the_centre():
    c, b = bench.places()
    surface = bench.dipole_z(harmonics.sphere_points(0.1, 4000), c[::37], b[::37]).mean(0)
    centre = bench.dipole_z(np.zeros((1, 3)), c[::37], b[::37])[0]
    assert np.allclose(surface, centre, rtol=0, atol=2e-3 * np.abs(centre).max())


def test_surface_map_gives_the_inside():
    c, b = np.array([[0.1, 0.2, 0.15]]), np.array([0.3])
    p = harmonics.sphere_points(0.1, 400)
    inside = 0.6 * harmonics.sphere_points(0.1, 60)
    k = harmonics.fit(p, bench.dipole_z(p, c, b)[:, 0], 12)
    real = bench.dipole_z(inside, c, b)[:, 0]
    assert np.abs(harmonics.basis(inside, 12)[0] @ k - real).max() < 1e-3 * np.abs(real).max()


def test_low_orders_are_harmonic():
    """The mean of each polynomial over a small sphere anywhere equals its value at the middle of that sphere."""
    middle = np.array([0.02, -0.03, 0.04])
    around = harmonics.low_orders(middle + harmonics.sphere_points(0.05, 20000)).mean(0)
    assert np.allclose(around, harmonics.low_orders(middle[None])[0], atol=1e-3)


def test_choice_beats_rounding_and_uses_the_drawer():
    rng = np.random.default_rng(1)
    a, target = rng.normal(size=(80, 20)), 30 * rng.normal(size=80)
    w, free = bench.choose(a, target, 5.0)
    rounded = bench.LEVELS[abs(free[:, None] - bench.LEVELS).argmin(1)]

    def cost(v):
        r = (a - a.mean(0)) @ v + target - target.mean()
        return r @ r + 25 * v @ v
    assert cost(w) <= cost(rounded) + 1e-9
    assert all(np.isclose(bench.LEVELS, v).any() for v in w)


def test_magic_angle_and_iron_moment():
    z = 0.43 / math.sqrt(2)
    assert clinical.iron(np.zeros((1, 3)), np.array([[0.43, 0, z]]))[0, 0] == pytest.approx(0, abs=1e-12)
    beside = clinical.iron(np.zeros((1, 3)), np.array([[0.43, 0, 0]]), 0.01)[0, 0]
    assert beside == pytest.approx(-1e-7 * 2.175 / 0.43**3, rel=1e-9)


def test_z2_coil_by_differences():
    h1, h2, k, z2, _ = clinical.z2_coil(0.38)

    def b(s):
        return sum(w * 2e-7 * math.pi * 0.38**2 / (0.38**2 + (s - q)**2)**1.5
                   for h, w in ((h1, 1), (h2, k)) for q in (h, -h))
    assert abs(b(0)) < 1e-10
    assert (b(0.01) + b(-0.01) - 2 * b(0)) / 2 / 0.01**2 == pytest.approx(z2, rel=5e-3)


def test_air_sphere_against_chapter_8():
    p = np.array([[0.0, 52.0, 12.0]])
    old, person.AIR = person.AIR, (((0, 52, -48), 14.0),)
    try:
        assert person.off_resonance(p)[0] == pytest.approx(outside_sphere(9.41, 14.0, 60.0, 0.0) * person.F0, rel=1e-6)
    finally:
        person.AIR = old


def test_unwrap_a_known_hill():
    x, y = np.meshgrid(np.linspace(-1, 1, 41), np.linspace(-1, 1, 41), indexing="ij")
    true = 9 * np.exp(-2 * (x**2 + y**2))
    got, seen = person.unwrap(np.angle(np.exp(1j * true)), np.ones_like(true, bool))
    assert seen.all()
    assert np.ptp(got - true) < 1e-9


def test_sixteen_probes_find_a_second_order_change():
    p, q = harmonics.sphere_points(0.1, 16), harmonics.sphere_points(0.08, 100)
    assert np.allclose(monitor.solve(p, monitor.change_of_field(p), 2)(q), monitor.change_of_field(q), atol=1e-15)
    assert abs(monitor.solve(monitor.CORNERS, monitor.change_of_field(monitor.CORNERS), 1)(q) - monitor.change_of_field(q)).max() > 1e-7


def test_published_map_and_value_agree():
    data = np.genfromtxt(os.path.join(HERE, "field_map_shimmed.csv"), delimiter=",", skip_header=1)[-400:]
    with open(os.path.join(HERE, "expected", "handover.json"), encoding="utf-8") as fh:
        value = json.load(fh)["bench_shimmed_example_20cm"]["value"]
    assert 1e6 * np.ptp(data[:, 4]) / data[:, 4].mean() == pytest.approx(value, abs=8)
