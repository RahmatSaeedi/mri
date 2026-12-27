import math

import pytest
from bookdata import read
from ch64 import fault_path as f


def test_fault_loop_and_handover():
    i, v, _ = f.fault_loop()
    assert i == pytest.approx(342.4, abs=.5) and v == pytest.approx(55.1, abs=.2)
    assert read("ch64", "enclosure_fault_current") == pytest.approx(i, abs=.06)
    assert read("ch64", "enclosure_touch_voltage") == pytest.approx(v, abs=.06)
    assert i > 10 * f.BREAKER                        # magnetic part certain to act


def test_kirchhoff_with_body():
    i, v, ib = f.fault_loop(2., 500.)
    assert i == pytest.approx(v / (f.R_PE + 2) + ib)
    assert f.U == pytest.approx(v + i * (f.R_OUTSIDE + f.R_LEAD + f.R_CORD))


def test_broken_conductor():
    assert f.fault_loop(math.inf) == (0., 230., 0.)
    assert 1e3 * f.fault_loop(math.inf, f.BODY)[2] == pytest.approx(230, abs=.5)
    assert read("ch64", "enclosure_voltage_open_conductor") == 230.


def test_weak_joint_row():
    i, v, _ = f.fault_loop(2.)
    assert i == pytest.approx(86.1, abs=.1) and v == pytest.approx(186, abs=.5)
    i, v, _ = f.fault_loop(10.)
    assert 1 < i / f.BREAKER < 1.45 and v == pytest.approx(219, abs=.5)


@pytest.mark.parametrize("load", [10e6, 10e3, 1000., .16])
def test_leakage_two_ways(load):
    assert f.leakage(load) == pytest.approx(f.leak_brute(load))


def test_readings_of_the_scene():
    assert f.leakage(f.METER_HIGH)[0] == pytest.approx(115, abs=.2)
    v, i = f.leakage(f.METER_LOW)
    assert v == pytest.approx(3.4, abs=.02) and 1e3 * i == pytest.approx(.34, abs=.001)
    assert read("ch64", "bench_leakage_current") == pytest.approx(1e3 * i, abs=.001)


def test_bank_uses_chapter_31():
    v, c = read("ch31", "clinical_amplifier_voltage"), read("ch31", "clinical_amplifier_bank")
    assert f.discharge_time(v, 50, 5000, c) == pytest.approx(237, abs=.5)
    good, other = f.bank(237., 2500., True)
    assert good == pytest.approx(25, abs=.1) and other == read("ch64", "bank_half_voltage_after_resistor_failure")
    assert f.energy(2 * c, 1300.) == pytest.approx(read("ch31", "clinical_amplifier_bank_energy") / 2)


def test_bank_with_one_supply():
    for minutes, high, low in ((2, 2122, 478), (5, 2493, 107), (10, 2591, 9)):
        got = f.bank_one_supply(60. * minutes, 2500.)
        assert got == pytest.approx((high, low), abs=.6)
    assert f.one_supply_steps(300., 2500.) == pytest.approx(f.bank_one_supply(300., 2500.), abs=.1)
    v = read("ch31", "clinical_amplifier_voltage")
    assert read("ch64", "bank_half_voltage_one_supply_resistor_failure") == v
    assert f.energy(.024, v) == pytest.approx(81.1e3, rel=.01)


def test_unequal_filter():
    assert f.open_voltage(.8, 1.2) == pytest.approx(92) and f.open_voltage(1.2, .8) == pytest.approx(138)


def test_zone_points():
    assert f.curve(f.CURVE_C1, 40) > 230 > f.curve(f.CURVE_C1, 500)
    assert 55 < f.curve(f.CURVE_C1, 400) < 184 + 20


def test_conductor_heat_by_steps():
    k = f.conductor_k()
    assert k == pytest.approx(143, abs=1.5)
    area = 342.4 * math.sqrt(.4) / k
    assert f.heat_step(342.4, .4, area) == pytest.approx(160, abs=.5)


def test_core_inside_cable():
    k = f.conductor_k(70.)
    assert k == pytest.approx(115, abs=1)
    assert 342.7 * math.sqrt(.4) / k == pytest.approx(1.89, abs=.02)
    assert (1.5 * k / 342.7) ** 2 == pytest.approx(.25, abs=.01)
