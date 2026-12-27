import math
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ch31 import amplifier as a  # noqa: E402


@pytest.mark.parametrize("kind,step,freq", [("two", 2.0, 1), ("halves", 1.0, 2), ("four", .5, 4)])
def test_ripple_formula_against_waveform(kind, step, freq):
    w = max(a.ripple_of(a.bridge_wave(kind, m), 1000, 1e4, 1e-3)[0] for m in np.linspace(-.98, .98, 197))
    assert w == pytest.approx(a.ripple(step * 1000, freq * 1e4, 1e-3), rel=.01)


@pytest.mark.parametrize("m", [-.8, -.2, .1, .6])
def test_mean_of_the_wave_is_the_command(m):
    for kind in ("two", "halves", "four"):
        assert a.bridge_wave(kind, m).mean() == pytest.approx(m, abs=2e-3)


def test_loop_roots():
    for g in (.1, .25, .5, .9, 1.1):
        r = max(abs(np.roots([1, -1, g])))
        e = np.array(a.hand_loop(g, 400))
        assert (r < 1) == (abs(e[-6:]).max() < 10)
    e = a.hand_loop(1.0, 24)
    assert e[6:12] == e[12:18]                                       # period of six steps


def test_margin_with_delay_of_one_and_a_half_steps():
    for g in (.1, .25, .35, .5):
        assert a.margin(g)[0] == pytest.approx(90 - math.degrees(1.5 * g), abs=1.5)


def test_simulation_conserves_energy():
    """what leaves the bank: heat, switch losses and what is still in the coil"""
    t, o = a.simulate(vbus=2600, cap=20e-3, supply=0, pulses=1)
    dt = t[1] - t[0]
    out = 20e-3 * (2600**2 - o[-1, 1]**2) / 2
    heat = ((a.R + a.SIC_R) * o[:, 0]**2 + [0] * len(t)).sum() * dt
    sw = sum(a.switch_power(abs(i), v / 2) for i, v in zip(o[::10, 0], o[::10, 1])) * dt * 10
    # the bank is charged with v*i, which contains the conduction loss, and with the switching loss
    assert out == pytest.approx(heat + sw + a.L * o[-1, 0]**2 / 2, rel=.01)


def test_bank_by_hand_and_by_simulation():
    t, o = a.simulate()
    h = a.pair_hand(loss=a.switch_power(a.IM, a.V0 / 2) + a.SIC_R * a.IM**2)
    assert o[int((a.RAMP + a.FLAT) / 1e-6) + 16, 1] == pytest.approx(h[1], rel=.01)


def test_first_ramp_right_second_late_and_not_with_the_large_bank():
    t, o = a.simulate()
    q = a.pair_numbers(t, o)
    assert q[0][0] < 6 and q[1][0] > 100
    for g in (.2, .5, .7):
        assert a.pair_numbers(*a.simulate(gain=g))[1][0] > 100      # gain cannot replace volts
    t, o = a.simulate(vbus=a.BUS, cap=12e-3, r=a.Y["built_hot"] + a.LEAD_R, ind=a.L + a.LEAD_L)
    q = a.pair_numbers(t, o)
    assert q[1][0] < 10


def test_all_off_time():
    i, t = a.IM, 0.0
    while i > 0:
        i -= 1e-8 * (2500 + a.R * i) / a.L
        t += 1e-8
    assert t == pytest.approx(a.L / a.R * math.log(1 + a.R * a.IM / 2500), rel=1e-3)


def test_preemphasis_puts_the_field_right():
    pts, end = a.trapezoids(pulses=1)
    t, ref, cur, der, plain = a.emphasise("y", pts, .01)
    al, tau = a.eddy_modes("y")
    p, worst = np.zeros(len(al)), 0.0
    for k in range(1, len(t)):
        p = (p + al * (cur[k] - cur[k - 1])) * np.exp(-1e-6 / tau)
        worst = max(worst, abs(cur[k] - p.sum() - ref[k]))
    assert worst < 1.0 and max(abs(plain)) > 12


def test_supply_and_flat_top_decide_the_scene():
    lag = lambda **k: a.pair_numbers(*a.simulate(**k), flat=k.get("flat"))[1][0]  # noqa: E731
    assert lag(supply=20e3) > 150 and lag(supply=100e3) < 10
    assert lag(flat=5e-3) < 11


def test_handover_kept_and_rms():
    assert a.read("ch31", "clinical_amplifier_rms_current") == pytest.approx(280, abs=15)
    assert a.read("ch31", "clinical_hard_stop")[0] > a.S > a.read("ch31", "clinical_soft_stop")[0]


def test_blanking_time_by_counting_volt_seconds():
    """four half-bridges, each one late by td once in a period of 32 us"""
    td, per = .5e-6, 1 / a.FSW
    assert 2 * a.BUS * td / per == pytest.approx(81, abs=1)
