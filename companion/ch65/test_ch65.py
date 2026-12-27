"""Known answers and second ways for chapter 65."""
import math
import os
import sys

import numpy as np
import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE)]
import air as A  # noqa: E402
import vent as V  # noqa: E402
from bookdata import read  # noqa: E402


def printed(name):
    with open(os.path.join(HERE, "expected", name + ".txt"), encoding="utf-8") as fh:
        return " ".join(fh.read().split())


def test_numbers_of_other_chapters():
    assert [read("ch24", k) for k in ("gas_flow", "liquid_gone_time", "time_to_20mT_button", "refill_litres")] == [11.8, 21, 23, 2500]
    assert read("ch25", "boiloff_cooler_off") == 98 and read("ch25", "bore_collapse_pressure") == 169
    assert read("ch22", "clinical_energy") == pytest.approx(11.06e6) and read("ch22", "clinical_current") == 500


def test_formula_and_flow_of_chapter_24():
    assert [V.simple(read("ch24", "gas_flow"), T, 0.25) / 1e3 for T in (10, 20, 50)] == pytest.approx([26, 51, 130], rel=0.03)
    t = np.arange(0, 21, 0.01)
    f = V.flow_of_chapter_24()
    assert np.trapezoid([f(x) for x in t], t) == pytest.approx(1500 * 0.1247, rel=0.02)


def test_pipe_against_the_closed_formula_for_constant_temperature():
    """p1^2 - p2^2 = G^2 R T (f L/D + 2 ln(p1/p2)): cold wall, no bends. The program keeps the total
    temperature, 0.23 K above that of the moving gas, hence 3 %."""
    x, T, p, v = V.steady(11.8, wall=10.0001, bends=0)
    G = 11.8 / (math.pi * V.BORE**2 / 4)
    p1 = p[-1] * 1.2
    for _ in range(100):
        p1 = math.sqrt(p[-1] ** 2 + G**2 * V.R * 10 * (V.F * 20 / V.BORE + 2 * math.log(p1 / p[-1])))
    assert p[0] - p[-1] == pytest.approx(p1 - p[-1], rel=0.04)


def test_heat_taken_by_the_gas_is_heat_lost_by_the_wall():
    n, dx, w = 40, 0.5, np.full(40, 293.15)
    T = V.gas_temperature(9.0, w, dx)
    gas = 9.0 * V.CP * (T[-1] - T[0])
    wall = sum(V.film(9.0, T[i]) * math.pi * V.BORE * dx * (w[i] - (T[i] + T[i + 1]) / 2) for i in range(n))
    assert wall == pytest.approx(gas, rel=0.02)


def test_opening_small_and_large_pressure():
    rho = V.density(V.P0, 20)
    assert V.nozzle(V.P0 + 500, 20, 1e-3) == pytest.approx(0.6e-3 * math.sqrt(2 * rho * 500), rel=0.01)
    assert V.nozzle(10 * V.P0, 20, 1e-3) == pytest.approx(0.6e-3 * 10 * V.P0 * 0.7262 / math.sqrt(V.R * 20), rel=1e-3)
    assert V.nozzle(V.P0, 20, 1e-3) == 0


def test_mixture_and_volume():
    air = 1000.0
    o, T, rho = A.mixture(1.0, 15, air)
    assert (air + 1) / rho - air / A.AIR == pytest.approx(A.volume_added(15), rel=5e-3)
    assert A.mixture(1e9, A.equal_density())[2] == pytest.approx(A.AIR, rel=1e-6)
    assert 1 / A.WARM == pytest.approx(6.01, abs=.01)


def test_layers_against_full_mixing():
    """Fast mixing and strong heating by the walls: the closed formula of chapter 54."""
    t, z, o, T = A.layers(lambda s: 0.3 if s < 20 else 0.0, lambda s: 15.0, 0.5, dt=0.009, film=2000.0, end=22)
    assert o[-1].mean() == pytest.approx(A.mean_oxygen(6.0 / A.WARM), abs=0.25)
    assert np.ptp(o[-1]) < 0.5 and abs(T[-1].mean() - A.T0) < 2


def test_layers_keep_still_air_and_lag():
    t, z, o, T = A.layers(lambda s: 0.0, lambda s: 15.0, 0.1, end=2)
    assert np.allclose(o, 20.9) and np.allclose(T, A.T0)
    t = np.arange(0, 40, 0.01)
    y = A.lagged(t, np.where(t > 0, 15.0, 20.9), 15.0)
    assert A.first_below(t, y, 19.5) == pytest.approx(15 * math.log(5.9 / 4.5), abs=0.03)


def test_capillary_sensor_against_the_makers_example():
    """80 % helium, 20 % nitrogen: 78 % too high; there the sensor is set in nitrogen-rich gas."""
    assert math.sqrt(28.01 / (0.8 * 4.0026 + 0.2 * 28.01)) == pytest.approx(1.78, abs=0.01)
    assert A.capillary(20.9) == pytest.approx(20.9) and A.capillary(18.5) == pytest.approx(19.5, abs=0.03)


def test_printed_answer():
    h = lambda k: read("ch65", k)
    assert [h(k) for k in ("story_leaked_mass", "story_leaked_share", "story_leaked_volume", "story_mean_oxygen")] == [6.5, .035, 39, 15.9]
    assert [h(k) for k in ("story_time_18_nose", "story_time_alarm", "vent_peak_pressure", "vent_peak_pressure_blocked")] == [13, 17, 80, 129]
    assert "0.7 10: 121 kPa (vessel 129), 6.5 kg, 39 m3, 3.5 %" in printed("d_leak")
    assert "largest pressure in the vessel 80 kPa at 5.5 s" in printed("c_long")
    assert "nothing 6.5 39 15.9 | 5.0 12.8 | 17.0" in printed("j_answer")
    assert "exponent 0.5: reads 19.5 when the true value is 18.5 %" in printed("g_sensor")
    assert "exponent 0.65: reads 19.5 when the true value is 17.9 %" in printed("g_sensor")
    assert [h(k) for k in ("vent_peak_pressure_low", "story_leaked_mass_high", "story_time_18_nose_down", "jet_reach_18")] == [53, 7.4, 10, 8.7]
    assert "ratio^-0.5 53 at 8.0 | 85, 7.4" in printed("c_long")


def test_jet_and_door():
    """Opening in a pipe wall 0.313 and 0.316 (Soleimani nia, table 2); effective diameter from mass and momentum."""
    assert A.JET == pytest.approx(0.315, abs=0.006)
    assert A.reach(18, 1e-3, 15) / A.reach(18, 1e-4, 15) == pytest.approx(math.sqrt(10), rel=1e-3)
    assert A.push(0.9, 0.05) / A.push(0.9, 0.25) == pytest.approx(25)


def test_weaker_heating_only_lowers_the_peak():
    a, b = V.quench(), V.quench(power=-0.5)
    assert b[:, 2].max() < a[:, 2].max() and b[:, 2].argmax() > a[:, 2].argmax()
    assert b[b[:, 2].argmax(), 0] <= b[b[:, 1].argmax(), 0]
    assert b[:, 2].max() > 2 * V.simple(11.8, 10.0)
