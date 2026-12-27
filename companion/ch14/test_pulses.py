"""Second routes for chapter 14. A test never writes a file the book prints."""
import math

import numpy as np
import pytest
from scipy.integrate import solve_ivp

from ch14 import pulses as p

Z = np.linspace(-0.012, 0.012, 241)


def test_band_by_hand():
    # 42.577e6 * 0.01 * 0.005 = 2128.9 Hz; 4 / 2128.9 = 1.879 ms
    assert p.BW_B == pytest.approx(2128.9, abs=0.1)
    assert p.T_B * 1e3 == pytest.approx(1.879, abs=1e-3)


def test_rotation_against_an_ode_solver():
    # dM/dt = gamma M x B with a smooth pulse, a gradient and an offset; no rotation formula here
    T, g, z, off = 1e-3, 8e-3, 0.0015, 120.0
    b = lambda t: 20e-6 * math.sin(math.pi * t / T)**2 * np.exp(0.7j)
    field = lambda t: np.array([b(t).real, b(t).imag, g * z + 2 * math.pi * off / p.GAMMA])
    ref = solve_ivp(lambda t, m: p.GAMMA * np.cross(m, field(t)), (0, T), [0, 0, 1], rtol=1e-10, atol=1e-12).y[:, -1]
    t = p.steps(T, 1e-6)
    m, mz = p.bloch(np.array([b(x) for x in t]), np.full(t.size, g), 1e-6, [z], off)
    assert m[0] == pytest.approx(ref[0] + 1j * ref[1], abs=1e-5)
    assert mz[0] == pytest.approx(ref[2], abs=1e-5)


def test_pulse_along_x_turns_towards_plus_y():
    m, _ = p.bloch(p.hard(1e-4, math.pi / 2), np.zeros(100), 1e-6, [0.0])
    assert m[0] == pytest.approx(1j, abs=1e-6)


def test_higher_carrier_moves_the_slice_to_plus_z():
    # a transmitter 2 kHz above the reference turns clockwise: exp(-i 2 pi 2000 t)
    b = p.windowed_sinc(4, p.T_B, 0.3)
    t = p.steps(p.T_B, 4e-6)[:len(b)]
    m, _ = p.bloch(b * np.exp(-2j * math.pi * 2000 * t), np.full(len(b), 0.01), 4e-6, Z)
    assert np.sum(Z * abs(m)) / np.sum(abs(m)) == pytest.approx(2000 / (p.GBAR * 0.01), abs=5e-5)


def test_lower_larmor_frequency_moves_the_slice_to_plus_z():
    b = p.windowed_sinc(4, p.T_B, 0.3)
    m, _ = p.bloch(b, np.full(len(b), 0.01), 4e-6, Z, -434.0)
    assert np.sum(Z * abs(m)) / np.sum(abs(m)) == pytest.approx(434 / (p.GBAR * 0.01), abs=5e-5)


def test_small_flip_angle_is_a_fourier_transform_with_phase():
    b = p.windowed_sinc(4, p.T_B, math.radians(3))
    m, _ = p.bloch(b, np.full(len(b), 0.01), 4e-6, Z)
    assert np.abs(m - p.fourier(b, 0.01, 4e-6, Z)).max() < 2e-4


def test_half_area_leaves_no_phase_at_small_angles():
    b = p.windowed_sinc(4, p.T_B, math.radians(3))
    m, _ = p.bloch(b, np.full(len(b), 0.01), 4e-6, Z)
    inside = np.abs(Z) < 2e-3
    m = p.rephase(m, Z, -0.01 * len(b) * 4e-6 / 2)
    assert np.abs(np.angle(m[inside] / 1j)).max() < 0.01


def test_polynomials_against_rotations():
    b, dt = p.slr("excitation", math.pi / 2, 4, p.T_B)
    a_, b_ = p.spinor(b, 0.01, dt, Z)
    assert np.allclose(abs(a_)**2 + abs(b_)**2, 1, atol=1e-10)
    m, mz = p.bloch(b, np.full(len(b), 0.01), dt, Z)
    assert np.abs(np.abs(2 * np.conj(a_) * b_) - np.abs(m)).max() < 1e-3
    assert np.abs(1 - 2 * abs(b_)**2 - mz).max() < 1e-3


def test_two_hard_pulses_by_hand():
    q = math.radians(45)
    A, B = p.forward(np.array([q, q]) / (p.GAMMA * 1e-4) + 0j, 1e-4)
    c, s = math.cos(q / 2), math.sin(q / 2)
    assert A == pytest.approx([c * c, -s * s])
    assert B == pytest.approx([1j * s * c, 1j * s * c])


def test_inverse_undoes_forward():
    rng = np.random.default_rng(3)
    b = (rng.normal(size=60) + 1j * rng.normal(size=60)) * 2e-6
    A, B = p.forward(b, 1e-5)
    assert np.abs(p.inverse(A, B, 1e-5) - b).max() < 1e-15 * 1e3


def test_ripple_relations():
    # excitation: |Mxy| = 2|b| sqrt(1 - |b|^2) near |b| = 1/sqrt 2 and near 0
    f = lambda b: 2 * b * math.sqrt(1 - b * b)
    for d in (0.01, 0.001):
        inside = min(f(math.sqrt(0.5) * (1 + s * math.sqrt(d / 2))) for s in (-1, 1))
        assert 1 - inside == pytest.approx(d, rel=0.2)
        assert f(math.sqrt(0.5) * d / math.sqrt(2)) == pytest.approx(d, rel=1e-3)


def test_energy_bound_and_minimum_phase():
    z = np.linspace(-0.04, 0.04, 16001)
    for b, dt in (p.slr("excitation", math.pi / 2, 4, p.T_B), p.slr("refocusing", 2.0, 4, p.T_B),
                  (p.windowed_sinc(4, p.T_B, 3.0, window=0), 4e-6), (p.windowed_sinc(4, p.T_B, 1.5), 4e-6)):
        e = np.sum(np.abs(p.GAMMA * b)**2) * dt
        limit = -4 * p.GBAR * 0.01 * np.trapezoid(np.log(np.maximum(1 - np.abs(p.spinor(b, 0.01, dt, z)[1])**2, 1e-12)), z)
        assert e > limit * (1 - 3e-3)
    # same |b| for every z, energy moved to one end of the pulse: other shape, same energy
    b, dt = p.slr("excitation", math.pi / 2, 4, p.T_B)
    _, B = p.forward(b, dt)
    n = 16384
    c = np.fft.fft(np.log(np.maximum(np.abs(np.fft.fft(B, n)), 1e-7))) / n
    c[1:n // 2] *= 2
    c[n // 2 + 1:] = 0
    early = np.fft.fft(np.exp(np.fft.ifft(c) * n))[:len(B)] / n
    q = p.inverse(p.partner(1j * early), 1j * early, dt)
    assert np.abs(q - b).max() > 3e-6
    assert p.energy(q, dt) == pytest.approx(p.energy(b, dt), rel=0.01)


def test_verse_keeps_the_slice_on_resonance():
    T = 4e-3
    g0 = 4 / T / p.GBAR / 5e-3
    b, dt = p.slr("refocusing", math.radians(120), 4, T)
    v, g, h = p.verse(b, g0, dt, T, 7e-3, 200)
    assert g.max() < 7.001e-3 and np.abs(np.diff(g)).max() / h < 201
    assert len(v) * h == pytest.approx(T, rel=1e-3)
    q0 = np.abs(p.spinor_path(b, np.full(len(b), g0), dt, Z)[1])**2
    q1 = np.abs(p.spinor_path(v, g, h, Z)[1])**2
    assert np.abs(q0 - q1).max() < 1e-3


def test_hyperbolic_secant_against_the_exact_solution():
    b, dt = p.secant(1000, 5, 15e-6, cut=1e-4)
    for f in (0, 300, 450, 600):
        mz = p.bloch(b, np.zeros(len(b)), dt, [0.0], f)[1][0]
        assert mz == pytest.approx(float(p.secant_mz(1000, 5, 15e-6, f)), abs=5e-3)


def test_echo_train_by_hand():
    # first echo sin^2(beta/2), second echo at 120 degrees 15/16
    e = p.echo_train(math.radians(120))
    assert e[0] == pytest.approx(0.75, abs=1e-6) and e[1] == pytest.approx(15 / 16, abs=1e-6)
    assert np.mean(e[8:]) == pytest.approx(math.sin(math.radians(60)), abs=5e-3)


def test_budget_by_hand():
    # 20 slices x (62.1 + 16 x 37.6) / 4000 ms = 3.32 uT^2
    assert math.sqrt(20 * (62.1 + 16 * 37.6) / 4000) == pytest.approx(1.82, abs=0.01)


def test_scene_is_a_small_difference():
    # 1.77 - 0.94 = 0.83: the two parts point in opposite directions
    m, _ = p.bloch(p.hard(294e-6, math.pi / 2), np.full(294, 0.01), 1e-6, p.TUBE)
    r = p.rephase(m, p.TUBE, p.RAMP_B) * 0.025
    inside = np.abs(p.TUBE) < 5e-3
    assert abs(r[inside].sum()) - abs(r[~inside].sum()) == pytest.approx(abs(r.sum()), abs=1e-3)
    assert abs(r.sum()) == pytest.approx(0.83, abs=0.01)


def test_ratio_reads_the_last_pulse():
    A, B = p.forward(np.radians([60, 30]) / (p.GAMMA * 1e-4) + 0j, 1e-4)
    assert (B[0] / A[0]).imag == pytest.approx(math.tan(math.radians(15)))


def test_transmit_share_by_hand():
    assert 20 * (2 + 16 * 4) / 4000 == pytest.approx(0.33)
