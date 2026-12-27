"""Hand calculations and second routes. A test never writes a file the book prints."""
import math

import numpy as np
import pytest

from bookdata import read
from ch24 import circuit as Q
from ch24 import materials as M
from ch24 import quench as Z


@pytest.fixture(scope="module")
def magnet():
    return Q.book_magnet()


def test_wiedemann_franz_constant():
    assert math.isclose(M.LORENZ, 2.443e-8, rel_tol=1e-3)


def test_copper_in_field_agrees_with_chapter_21():
    assert float(M.rho(4.2, 5.0)) == pytest.approx(3.4e-10, rel=0.05)
    assert float(M.rho(4.2, 0.0)) == pytest.approx(15.53e-9 / 100, rel=0.01)


def test_heat_capacity_of_a_measured_winding():
    # ten points of NBSIR 76-837, table 3-3
    assert max(abs(M.c_winding_nbs(t) / c - 1) for t, c in M.COIL) < 0.13


def test_alloy_against_measured_heat_of_chapter_10():
    # 46.7 mJ/cm3 from 4.2 to 7.5 K
    t = np.linspace(4.2, 7.5, 200)
    assert np.trapezoid(M.c_alloy(t) * M.D_SC, t) == pytest.approx(46.7e3, rel=0.03)


def test_hot_spot_by_hand():
    # constant heat capacity and resistivity between 200 and 210 K: dT = rho I^2 t / (A c)
    b, i, dt = 5.0, 500.0, 0.1
    q = np.interp(200, M.T, M.current_integral(b))
    by_hand = float(M.rho(200, b)) / M.A_CU * i**2 * dt / float(M.line_capacity(200))
    assert M.hot_spot(q + i**2 * dt, b) - 200 == pytest.approx(by_hand, rel=0.02)


def test_inductance_and_field_of_chapter_22(magnet):
    assert magnet.L.sum() == pytest.approx(read("ch22", "clinical_inductance"), rel=1e-3)
    assert magnet.field_centre(np.full(8, 500.0)) == pytest.approx(3.0, rel=1e-4)
    f = magnet.axial_force(np.full(8, 500.0))
    assert abs(f[2]) == pytest.approx(3.905e6, rel=2e-3)
    assert abs(f.sum()) < 1.0


def test_flux_matrix_gives_the_mean_field(magnet):
    # one turn at the inner edge of the shield links the flux of the field inside it: rough disc sum
    k = np.flatnonzero(magnet.own == 0)[0]
    r = (np.arange(400) + 0.5) / 400 * magnet.r[k]
    amp = magnet.n * magnet.sign[magnet.own] * 500.0
    from ch22.field import loop_field
    outside = magnet.own != 0
    bz = loop_field(magnet.r[outside][None], magnet.z[outside][None], r[:, None], magnet.z[k])[0] @ amp[outside]
    flux = np.sum(2 * np.pi * r * bz) * r[0] * 2
    cur = np.full(8, 500.0); cur[0] = 0.0
    assert float(magnet.flux[k] @ cur) == pytest.approx(flux, rel=2e-3)


def test_closed_circuit_keeps_its_energy(magnet):
    r = Q.run(Q.Case(start=2), magnet)
    assert r["heat"] == pytest.approx(magnet.L.sum() * 500**2 / 2, rel=0.01)
    # inner voltage = I R (1 - share of the inductance)
    j = int(np.argmax(r["span"]))
    share = magnet.L[2].sum() / magnet.L.sum()
    assert r["span"][j] == pytest.approx(r["resistive"][j] * (1 - share), rel=0.01)


def test_dump_alone_is_an_exponential(magnet):
    r = Q.run(Q.Case(start=None, dump=10.0, end=8.0), magnet)
    expected = 500 * math.exp(-10.0 * r["t"][-1] / magnet.L.sum())
    assert r["i"][-1].max() == pytest.approx(expected, rel=5e-3)


def test_split_circuit_keeps_its_energy(magnet):
    r = Q.run(Q.Case(sections=Z.PAIRS, shunt=100.0, heaters=True), magnet)
    assert r["heat"] + r["shunt_energy"] == pytest.approx(magnet.L.sum() * 500**2 / 2, rel=0.012)


def test_speed_formula_is_an_upper_estimate():
    slow, _, _ = Z.front()
    assert 0.6 < slow / Z.ONE(Q.speed, 500, 5.12) < 0.8


def test_pipe_by_hand():
    # 1 kg/s, 100 K, 0.2 m: density 0.4879, area 0.031416, speed 65.2 m/s
    dp, v, rho = Z.pipe(1.0, 100.0)
    assert v == pytest.approx(1 / (0.4879 * 0.031416), rel=2e-3)
    assert dp == pytest.approx(rho * v * v / 2 * 4.7, rel=1e-9)


def test_one_of_two_circuits_is_enough(magnet):
    # the design of the chapter: 200 ohm per circuit and section, the other circuit dead
    r = Q.run(Q.Case(start=2, sections=Z.PAIRS, shunt=200.0, heaters=True), magnet)
    s = Q.summary(r, magnet)
    assert s["T_hot"] < 150 and s["V_layer"] < 142


def test_eddy_pressure_by_hand():
    # constant dB/dt and temperature: current = tau (dB/dt) / mu0
    class G:                                                       # field falls by 0.3 T/s from 3 T
        field_centre = staticmethod(lambda i: float(i))
    t = np.arange(0, 0.5, 0.01)
    _, p, k, b, temp = Z.shield_load({"t": t, "i": 3 - 0.3 * t}, G)
    tau = 4e-7 * math.pi * 0.48 * 3e-3 / 2 / 4e-9
    assert k == pytest.approx(0.3 * tau * (1 - math.exp(-t[-5] / tau)) / (4e-7 * math.pi), rel=0.05)
    assert p == pytest.approx(k * b, rel=0.05)
    assert Z.rho_aluminium(293.0) == pytest.approx(3.0e-8, rel=0.03)


def test_diodes_only_buy_time():
    assert 500 * read("ch22", "clinical_inductance") / 3 / 3600 == pytest.approx(4.1, abs=0.05)
