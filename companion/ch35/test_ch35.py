"""Checks of switch.py and amplifier.py by other routes."""
import cmath
import math

import numpy as np
import pytest

from ch35 import amplifier as a
from ch35 import switch as s

W3 = 2 * math.pi * s.F3
REAL = s.DIODE["r"] + 1j * W3 * s.DIODE["l"]


@pytest.mark.parametrize("n", [1, 2])
@pytest.mark.parametrize("zd", [.3 + 0j, REAL, .3 + 2.4j])
def test_protection_against_two_port_matrices(zd, n):
    # the matrix route includes the small change of the coil's own voltage by the branch
    walk = s.protect(1.0, zd, n)[0]
    assert 10 * math.log10(walk / s.abcd_isolation(zd, n, s.F3, s.F3)) == pytest.approx(0, abs=.45)


def test_quarter_wave_from_travelling_waves():
    zd = .3 + .8j
    r = (zd - 50) / (zd + 50) * cmath.exp(-1j * math.pi)     # there and back: half a wave
    assert s.quarter(zd) == pytest.approx(50 * (1 + r) / (1 - r))


def test_lumped_line_is_a_quarter_wave():
    ell, cap = s.c_bench()
    w = 2 * math.pi * s.FB
    for z in (.5 + 0j, 50 + 0j, 3 + 7j):
        right = s.par(z, 1 / (1j * w * cap)) if z else 0
        assert s.par(right + 1j * w * ell, 1 / (1j * w * cap)) == pytest.approx(s.quarter(z), rel=1e-6)


def test_turn_off_by_small_steps():
    q, t, dt = .1 * 14e-6, 0.0, 1e-10
    while q > 0:
        q += dt * (-.1 - q / 14e-6)
        t += dt
    assert s.turn_off(14e-6, .1, .1) == pytest.approx(t, rel=1e-3)


@pytest.mark.parametrize("amp", [.5, 1.0, 5.2])
def test_knee_by_integration(amp):
    x = (np.arange(200000) + .5) / 200000 * 2 * math.pi
    v = amp * np.sin(x)
    out = np.sign(v) * np.maximum(abs(v) - s.KNEE, 0)
    assert s.through_diodes(amp) == pytest.approx(2 * np.mean(out * np.sin(x)), abs=1e-6)


def test_ring_down_against_circuit():
    q, f = 47.0, 2.129e6                   # energy lost per cycle: 2 pi / Q
    n = 0
    p = 1.0
    while p > 1e-15:
        p *= math.exp(-2 * math.pi / q)
        n += 1
    assert s.ring_down(q, f, 150, 0)[1] == pytest.approx(n / f, rel=.01)


def test_noise_isolation_costs_one_percent():
    needed, own, floor = s.e_noise()
    for level in (s.NOISE_ON, s.NOISE_OFF, own(s.P_FINAL)):
        ratio = 1 + 10 ** ((level - needed(level) - floor) / 10)
        assert 1 / math.sqrt(ratio) == pytest.approx(.99, abs=1e-6)
    # kTB at 290 K, ten times worse, amplified from a milliwatt to the port power
    watts = 1.380649e-23 * 290 * 10 * s.P_FINAL / 1e-3
    assert own(s.P_FINAL) == pytest.approx(s.dbm(watts), abs=.05)


def nodal(p, z1, z2):
    """The switch as a nodal network: lossless quarter waves as admittance matrices, a source of 50 ohm."""
    y0 = 1 / 50
    line = np.array([[0, 1j * y0], [1j * y0, 0]])            # Y matrix of a quarter wave
    y = np.zeros((3, 3), complex)
    y[:2, :2] += line
    y[1:, 1:] += line
    y[0, 0] += 2 * y0                                          # source and coil
    y[1, 1] += 1 / z1
    y[2, 2] += 1 / z2 + y0
    v = np.linalg.solve(y, [2 * math.sqrt(2 * 50 * p) * y0, 0, 0])
    return abs(v[2]) ** 2 / 100, abs(v[1] / z1), abs(v[2] / z2)


@pytest.mark.parametrize("p", [s.P_PORT, s.P_FINAL])
@pytest.mark.parametrize("pair", [(REAL, REAL), (REAL, 1e9), (1e9, REAL), (1e9, 1e9)])
def test_faults_by_nodal_analysis(p, pair):
    got = s.fault(p, *pair)
    ref = nodal(p, *pair)
    assert got[0] == pytest.approx(ref[0], rel=1e-3)
    assert got[2] == pytest.approx(ref[1], rel=1e-3)
    assert got[3] == pytest.approx(ref[2], rel=1e-3)


def test_input_current_carries_the_power():
    i = s.input_current(s.MAX_IN)                              # power taken = offered times (1 - |r|^2)
    r = (s.R_IN - 50) / (s.R_IN + 50)
    assert i**2 * s.R_IN / 2 == pytest.approx(s.MAX_IN * (1 - r * r))


def test_order_after_the_pulse():
    dead, first, bench, first_bench = s.g_order()
    assert dead[0] == pytest.approx(.85e-6 + 9.7e-6, abs=.05e-6)
    assert dead[1] == pytest.approx(25e-6 + 9.7e-6, abs=.05e-6)
    assert first[1] - dead[1] == pytest.approx(16e-6, abs=.1e-6)
    assert first_bench > 2 * bench


def test_class_b_from_the_wave():
    x = (np.arange(100000) + .5) / 100000 * 2 * math.pi
    for theta in (math.pi, 1.3 * math.pi, 2 * math.pi - 1e-9):
        i = np.maximum(np.cos(x) - math.cos(theta / 2), 0)
        ref = np.mean(i * np.cos(x)) / np.mean(i)
        half = theta / 2
        assert (theta - math.sin(theta)) / (4 * (math.sin(half) - half * math.cos(half))) == pytest.approx(ref, rel=1e-4)


def test_curves_meet_the_table_of_the_data_sheet():
    assert a.gain(2000) == pytest.approx(28.4, abs=1.0)      # table: 28.4 dB typical
    assert a.efficiency(2000) == pytest.approx(.721, abs=.02)
    assert np.interp(math.log(1e-4), np.log(a.ZTH[:, 0]), a.ZTH[:, 1]) < .018   # single pulse below 10 % duty
    assert a.ZTH[-1, 1] == pytest.approx(.077)


def test_perfect_amplifier_changes_nothing(monkeypatch):
    monkeypatch.setattr(a, "gain", lambda p, tail=1.0: np.full(np.shape(p), 28.0))
    x = np.linspace(-1, 1, 101)
    assert np.allclose(a.amplify(x, 2000), x, atol=2e-3)


def test_small_angle_slice_is_the_spectrum():
    b, dt = a.clinic_pulse()               # Fourier route for a tenth of the pulse
    z, g = np.linspace(-.01, .01, 41), 4 / 2e-3 / a.pulses.GBAR / a.pulses.DZ
    m = s.slice_of(b * .05 + 0j, dt, g, z)
    f = a.pulses.fourier(b * .05, np.full(len(b), g), dt, z)
    assert np.allclose(abs(m), abs(f), atol=3e-4)


def test_heat_against_sum_of_exponentials():
    dt, t = 1e-4, np.arange(1, 201) * 1e-4
    r = a.rise(np.full(200, 100.0), dt)
    z = np.interp(np.log(t), np.log(a.ZTH[:, 0]), a.ZTH[:, 1])
    assert np.allclose(r, 100 * z)
    pulse = np.r_[np.full(20, 100.0), np.zeros(180)]          # a pulse is a step minus a later step
    later = np.r_[np.zeros(20), r[:-20]]
    assert np.allclose(a.rise(pulse, dt), r - later)


def test_combiner_keeps_the_power():
    n, p = 6, 1.0                          # n equal sources, one silent, through an ideal combiner
    amp = np.r_[np.ones(n - 1), 0] * math.sqrt(p)
    out = abs(amp.sum() / math.sqrt(n)) ** 2
    rest = np.sum(abs(amp - amp.mean()) ** 2)
    assert out / (n * p) == pytest.approx(((n - 1) / n) ** 2)
    assert out + rest == pytest.approx(n - 1)


def test_coupler_bounds_by_turning_the_phase():
    g, d = .34, .1
    ph = np.linspace(0, 2 * math.pi, 361)
    x, y = np.meshgrid(ph, ph)
    r = abs(g * np.exp(1j * x) + d) / abs(1 + g * d * np.exp(1j * y))
    lo, hi = a.seen(g, 20)
    assert (r.min(), r.max()) == (pytest.approx(lo, abs=1e-3), pytest.approx(hi, abs=1e-3))


def test_size_against_chapter_33():
    assert a.amp_power(a.B1_TOP) == pytest.approx(s.read("ch33", "peak_power_15uT_amplifier"), rel=.01)
    assert a.j_size() >= a.amp_power(a.B1_TOP, a.RELOAD[1])
