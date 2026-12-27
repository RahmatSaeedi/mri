"""Hand calculations and second routes. A test never writes a file the book prints."""
import math

import pytest

from ch10 import cold as C


def test_helium_by_hand():
    # 20.5644 kJ/kg x 0.124669 kg/L = 2.564 kJ/L; 3600 / 2564 = 1.404 L/h per watt
    litre = C.L_HE * C.RHO_HE / 1e3
    assert litre == pytest.approx(2563.7, abs=0.5)
    assert 3600 / litre == pytest.approx(1.404, abs=0.001)


def test_copper_against_nsrds18():
    # an evaluation of 1968 from other measurements: J/mol / 63.546 g/mol
    h = C.interpolator(C.CU_ROWS, 2, 1 / C.M_CU)
    assert C.heat("copper", 4.0, 293) == pytest.approx(h(293) - h(4), rel=0.012)
    assert C.heat("copper", 4.0, 77.36) == pytest.approx(h(77.36) - h(4), rel=0.012)
    assert C.fit(C.C_FIT["copper"], 4) == pytest.approx(0.00582 / C.M_CU, rel=0.10)


def test_debye_limits():
    assert C.debye(5.0) == pytest.approx(1.0, abs=0.003)
    # 12 pi^4/5 R t^3 = 3 R (4 pi^4 / 5) t^3
    assert C.debye(0.02) == pytest.approx(4 * math.pi ** 4 / 5 * 0.02 ** 3, rel=1e-3)
    assert C.einstein(0.01) == pytest.approx(1.0, abs=1e-4)


def test_oscillator_mean_by_direct_sum():
    x = 1.3
    z = sum(math.exp(-n * x) for n in range(400))
    mean = sum(n * x * math.exp(-n * x) for n in range(400)) / z
    var = sum((n * x) ** 2 * math.exp(-n * x) for n in range(400)) / z - mean ** 2
    assert mean == pytest.approx(x / math.expm1(x), rel=1e-12)
    assert var == pytest.approx(C.einstein(x), rel=1e-10)      # fluctuation relation


def test_carnot_and_entropy():
    assert C.carnot(4.2) == pytest.approx(293 / 4.2 - 1)
    s = C.interpolator(C.CU_ROWS, 3, 1 / C.M_CU)
    h = C.interpolator(C.CU_ROWS, 2, 1 / C.M_CU)
    a, b = 4.2, 293
    work = C.integral(lambda T: C.fit(C.C_FIT["copper"], T) * C.carnot(T), a, b)
    assert work == pytest.approx(293 * (s(b) - s(a)) - (h(b) - h(a)), rel=0.02)


def test_stefan_boltzmann_constant():
    assert C.SIGMA == pytest.approx(5.670374e-8, rel=1e-6)


def test_floating_shields():
    # relaxation of the shield temperatures must give 1/(N+1)
    n, e = 3, C.effective(.05, .05)
    t = [293.0 ** 4] + [0.0] * n + [50.0 ** 4]
    for _ in range(3000):
        for i in range(1, n + 1):
            t[i] = (t[i - 1] + t[i + 1]) / 2
    assert C.SIGMA * e * (t[0] - t[1]) == pytest.approx(C.radiation(1, e, 293, 50) / 4, rel=1e-6)


def test_resistivity_and_wiedemann_franz():
    assert C.resistivity(273, 1e9) == pytest.approx(15.4e-9, rel=0.01)
    lorenz = C.resistivity(4.2, 100) * C.k_copper(100, 4.2) / 4.2
    assert lorenz == pytest.approx(2.443e-8, rel=0.05)        # two independent NIST fits


def test_cooldown_by_time_steps():
    # second route: pour helium in small portions, the gas leaves at the temperature of the metal
    T, m, dm = 77.355, 0.0, 0.01
    while T > 4.6:
        T -= dm * (C.L_HE + C.gas_he(T)) / C.capacity(T)
        m += dm
    rest = C.coolant_mass(C.capacity, C.gas_he, C.L_HE, T, C.T_HE)
    whole = C.coolant_mass(C.capacity, C.gas_he, C.L_HE, 77.355, C.T_HE)
    assert m + rest == pytest.approx(whole, rel=0.003)


def test_constant_capacity_by_hand():
    # no gas and constant c: m = M c dT / L
    kg = C.coolant_mass(lambda T: 100.0, lambda T: 0.0, 2e4, 100, 20, 0)
    assert kg == pytest.approx(100 * 80 / 2e4, rel=1e-3)


def test_studio_sample_resistance():
    # numerical integral of sigma E^2 over the sphere, uniform field b per ampere
    a, r0, sig = .06, .05, .5
    w, b = 2 * math.pi * C.F_BENCH, C.MU0 / .12
    n, total = 200, 0.0
    for i in range(n):
        s = (i + .5) * r0 / n
        total += (w * b * s / 2) ** 2 * sig * 2 * math.pi * s * 2 * math.sqrt(r0 ** 2 - s ** 2) * r0 / n
    assert C.coil(a, 293, r0)["Rs"] == pytest.approx(total, rel=2e-3)


def test_lower_limit_by_blocks():
    # many blocks in series approach the energy balance with gas leaving at 77 K; one block does not
    ideal = C.ideal_mass(C.capacity, C.gas_he, C.L_HE, C.T_N2, C.T_HE)
    one = C.coolant_mass(C.capacity, C.gas_he, C.L_HE, C.T_N2, C.T_HE)
    masses = [C.block_mass(n, C.T_N2, dm=.05) for n in (1, 5, 40)]
    assert masses[0] == pytest.approx(one, rel=0.05)
    assert masses[0] > masses[1] > masses[2] > 0.99 * ideal
    assert masses[2] < 1.08 * ideal
