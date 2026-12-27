"""Hand calculations and second routes. A test never writes a file the book prints."""
import math

import numpy as np
import pytest

from bookdata import read
from ch29 import bench as Q
from ch29 import coils as C
from ch29 import design as D
from ch29 import hand as H
from ch29.body import surface_field
from ch29.sheet import Layer, energy, stack


def test_pair_by_hand():
    a = 0.4
    d = a * math.sqrt(3) / 2
    # 3 (sqrt3/2) / (7/4)^2.5 = 0.6413
    assert math.isclose(H.pair_efficiency(a, d) * a * a / H.MU0, 0.6413, rel_tol=1e-4)
    e1, e2 = H.pair_error(a, d, .02), H.pair_error(a, d, .04)
    assert e2 / e1 == pytest.approx(16, rel=0.05)              # fifth-order term left, so the relative error grows with z^4
    assert H.pair_error(a, .5 * a, .04) / H.pair_error(a, .5 * a, .02) == pytest.approx(4, rel=0.05)


def test_arcs_against_wires():
    a = 0.3875
    u = H.golay_places()
    assert u == pytest.approx((0.389, 2.57), abs=2e-3)
    b = D.biot_savart(C.golay_loops(a, *u), np.array([[1e-3, 0, 0], [0, .1, 0]]), 1.0)[:, 2]
    assert b[0] / 1e-3 == pytest.approx(H.golay_efficiency(a, *u), rel=1e-3)
    assert abs(b[1]) < 1e-3 * abs(b[0]) * 100                  # no field along y


def test_ring_program():
    h, F, M, goal = H.ring_problem()
    assert np.all(np.linalg.eigvalsh(M) > 0)
    a, d = 0.3995, 0.1
    t = np.linspace(0, 2 * math.pi, 721)
    ring = [(0, np.stack([a * np.cos(t), a * np.sin(t), 0 * t + d], 1))]
    p = np.array([[.12, 0, .05]])
    assert D.biot_savart(ring, p, 1.0)[0, 2] == pytest.approx(H.ring_bz(a, d, .12, .05), rel=1e-4)


def test_sheet_against_wires():
    for n in ("x", "z"):
        w = C.wound(n)
        assert w["eta"] * 1200 == pytest.approx(45e-3, rel=0.03)
        assert D.neumann(w["wires"], w["width"], C.THICK) == pytest.approx(w["L"], rel=0.10)


def test_long_wave_shield():
    # slowly varying current: shield current (a/b)^2 for z coils and field 1 - (a/b)^2; the outside field vanishes
    a, b, k = 0.40, 0.44, 1e-3
    from scipy.special import ivp, kvp
    for m in (0, 1):
        left = 1 - ivp(m, k * a) * kvp(m, k * b) / (ivp(m, k * b) * kvp(m, k * a))
        assert left == pytest.approx(1 - (a / b)**2, rel=1e-3)


def test_design_keeps_its_limits():
    for n in C.PLACE:
        c = C.coil(n)
        assert c.error <= C.c_limit(n) + 1e-6 and c.stray <= 0.044 + 1e-6
        assert max(c.dense(0), c.dense(1)) <= C.DENSE * 1.01
        assert abs(c.missing(0, ramp=1e-9)) < 0.021 if c.m == 0 else True


def test_energy_is_least():
    c = C.alone("x")
    rng = np.random.default_rng(1)
    base = c.c @ c.M @ c.c
    for _ in range(200):                                       # no allowed neighbour stores less
        v = c.c + 0.02 * np.abs(c.c).max() * rng.normal(size=len(c.c))
        v /= (c.centre(c.layers) @ v)[0]
        if np.max(np.abs(c.F @ v - c.goal)) / .2 <= c.error:
            assert v @ c.M @ v >= base * (1 - 1e-6)


def test_electric_field_on_the_skin():
    c = C.coil("x")
    z, t, _, e = surface_field(c, 0.0, z=np.array([0.0, .3]))
    x, y = .2 * np.cos(t), .1 * np.sin(t)
    n = np.stack([np.cos(t) / .2, np.sin(t) / .1], 1)
    n /= np.linalg.norm(n, axis=1)[:, None]
    assert np.abs(e[1, :, 0] * n[:, 0] + e[1, :, 1] * n[:, 1]).max() < 0.02 * np.abs(e[1]).max()
    # circulation of E = -flux: integral of Bz over the lower or upper half is odd in x, so take E_z between the two sides instead:
    # curl E = -dB/dt; over the plane y = 0 the flux of B_y belongs to the y coil
    zz = np.linspace(-.02, .02, 5) + .2
    _, t, _, e = surface_field(C.coil("y"), math.pi / 2, z=zz)
    i, j = np.argmin(np.abs(t - 0)), np.argmin(np.abs(t - math.pi))
    assert abs(e[2, i, 2] + e[2, j, 2]) < 0.05 * abs(e[2, i, 2])   # E runs along the two sides in opposite senses


def test_bench_model_against_published_coil():
    # same wire, turns, radius as de Vos 2020 but our own pattern: efficiency 0.59 mT/m/A, 0.37 ohm, 180 uH were measured
    s = Q.summary(Q.BenchCoil(1, .135, .19, .075, .10), 10e-3, 15, 1.5e-3)
    assert s["eta"] == pytest.approx(0.59e-3, rel=0.1)
    assert s["R"] == pytest.approx(0.37, rel=0.1)
    assert s["L"] == pytest.approx(180e-6, rel=0.15)


def test_turned_pattern():
    loops, i = C.bench_coil("up").wires(1e-2, 20)
    g = D.biot_savart(Q.turned(loops), np.array([[0, 1e-3, 0], [1e-3, 0, 0]]), i)
    assert abs(g[1, 0]) < 1e-3 * abs(g[0, 0])
    assert abs(g[0, 0]) / 1e-3 == pytest.approx(1e-2, rel=0.03)


def test_hand_numbers():
    assert 45e-3 * 200 * read("ch29", "clinical_x_inductance") / read("ch29", "clinical_x_efficiency")**2 == pytest.approx(2.36e6, rel=0.01)
    assert 2.2 * (1 + .36 / .45) == pytest.approx(3.96)
    assert C.threshold(0.45e-3) == pytest.approx(3.96)
    assert 0.9**5 == pytest.approx(0.59, abs=0.001)


def test_layer_field_of_a_long_tube():
    la = Layer(0.4, 6.0, 0, 1, "even")
    b = la.bz(np.array([0.0]), np.array([0.0]))
    assert np.isfinite(b).all() and energy([la])[0, 0] > 0 and stack([la], "bz", np.array([0.0]), np.array([0.0])).shape == (1, 1)


def test_round_two():
    assert C.slew_80(0.0438) == pytest.approx(48, abs=0.5)
    e = C.body("y", C.LARGE)[0]
    assert 200 * e / C.threshold(0.45e-3) == pytest.approx(2.70, abs=0.02)
    free = C.coil("x", spacing=None)
    assert C.mva(free) == pytest.approx(C.mva(C.coil("x")), rel=1e-6)          # the limit on the density is not active
    p = C.coil("x", eps=.01, sphere=.225, stray=.01, eddy=.005, spacing=None)
    assert 440e3 < C.least_density(p) * C.G < 490e3 < p.dense(0) * C.G
    assert C.stir_power(72.3) == pytest.approx(1.12, abs=0.01)


def test_pair_across_the_bench_field():
    a, f = 0.1425, np.linspace(0, 2 * math.pi, 721)
    ring = [(0, np.stack([a * np.cos(f), i * a * np.sin(f), 0 * f + i * a * math.sqrt(3) / 2], 1)) for i in (1, -1)]
    b = D.biot_savart(ring, np.array([[1e-3, 0, 0], [0, 0, 1e-3]]), 1.0)
    assert b[0, 0] / b[1, 2] == pytest.approx(-0.5, rel=1e-3)
