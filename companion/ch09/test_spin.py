"""Hand calculations and second routes. A test never writes a file the book prints."""
import math

import numpy as np
import pytest

from ch09 import spin as s

X, Y, Z = np.eye(3)
Q = math.pi / 2


def test_polarization_belongs_to_the_boltzmann_factor():
    x = s.HBAR * s.GAMMA * 0.05 / (s.KB * 293)
    assert math.isclose(math.tanh(x / 2), s.P_BENCH, rel_tol=1e-4)


@pytest.mark.parametrize("angle", [0.0, 0.3, math.pi / 3, 2.0, math.pi])
def test_probability_is_half_angle_rule_and_gives_the_classical_mean(angle):
    p = s.probability(s.direction(angle), s.density([s.UP]))
    assert math.isclose(p, math.cos(angle / 2) ** 2, abs_tol=1e-12)
    assert math.isclose(2 * p - 1, math.cos(angle), abs_tol=1e-12)


@pytest.mark.parametrize("theta,phi", [(0.4, 0.0), (1.1, 2.0), (2.5, -1.0)])
def test_state_has_the_certain_direction(theta, phi):
    r = s.density([s.state(theta, phi)])
    assert np.allclose(s.vector(r), s.direction(theta, phi))
    assert math.isclose(s.probability(s.direction(theta, phi), r), 1.0)


def test_global_phase_is_not_seen_but_relative_phase_is():
    psi = s.state(1.0, 0.5)
    assert np.allclose(s.density([psi]), s.density([np.exp(0.7j) * psi]))
    assert not np.allclose(s.density([psi]), s.density([psi * [1, np.exp(0.7j)]]))


def test_precession_is_clockwise():
    # a quarter of a turn after +x the mean points along -y, as M_xy ~ exp(-i w0 t)
    r = s.after(s.turn(Z, Q), s.density([s.state(Q)]))
    assert np.allclose(s.vector(r), -Y)
    assert math.isclose(r[0, 0].real, 0.5)                 # no change of the level probabilities


def test_pulse_turns_to_plus_y():
    psi = s.turn(X, Q) @ s.UP
    assert np.allclose(psi, np.array([1, 1j]) / math.sqrt(2))
    assert np.allclose(s.vector(s.density([psi])), Y)
    assert np.allclose(s.turn(X, 2 * math.pi), -s.ONE)     # one full turn changes the sign of the state


def test_quantum_against_classical_in_the_laboratory_frame():
    # turning RF field at 50 mT, 625 turns, 0.02 % off resonance: two programs that share only H = -mu.B
    b0, f = 0.05, s.GAMMA * 0.05 / (2 * math.pi) * 0.9998
    field = lambda t: np.array([s.B1 * math.cos(2 * math.pi * f * t), -s.B1 * math.sin(2 * math.pi * f * t), b0])
    t90 = math.pi / 2 / (s.GAMMA * s.B1)
    steps = 625 * 40
    v = s.classical(Z, field, t90, steps)
    r = s.density([s.quantum(s.UP, field, t90, steps)])
    assert np.allclose(s.vector(r), v, atol=1e-8)
    assert math.hypot(v[0], v[1]) > 0.9


def test_wrong_sign_would_be_found():
    field = lambda t: np.array([0, 0, 0.05])
    v = s.classical(X, field, 1e-7, 100)
    r = s.density([s.turn(Z, -s.GAMMA * 0.05 * 1e-7) @ s.state(Q)])
    assert not np.allclose(s.vector(r), v, atol=0.1)


def test_different_mixtures_one_matrix():
    half = s.ONE / 2
    assert np.allclose(s.density([s.UP, s.DOWN]), half)
    assert np.allclose(s.density([s.state(Q), s.state(Q, math.pi)]), half)
    assert not np.allclose(s.density([s.state(Q)]), half)


@pytest.mark.parametrize("p", [0.0, 0.1, 0.3])
def test_all_directions_equal_two_levels(p):
    assert np.allclose(s.all_directions(p), s.thermal(p), atol=1e-4)


def test_purity_and_eigenvalues():
    r = s.density([s.UP, s.state(Q)])
    p = np.linalg.norm(s.vector(r))
    assert math.isclose(p, math.sqrt(0.5))
    assert math.isclose(s.purity(r), (1 + p * p) / 2)
    assert np.allclose(np.linalg.eigvalsh(r), [(1 - p) / 2, (1 + p) / 2])


def test_pauli_products():
    assert np.allclose(s.SX @ s.SY, 1j * s.SZ)
    assert np.allclose(s.SZ @ s.SX - s.SX @ s.SZ, 2j * s.SY)


def test_singlet_is_opposite_along_every_axis_and_unchanged_by_pulses():
    r = np.outer(s.SINGLET, s.SINGLET.conj())
    for n in (X, Y, Z, s.direction(0.9, 2.2)):
        assert math.isclose(s.opposite(n, r), 1.0)
        u = np.kron(s.turn(n, 1.234), s.turn(n, 1.234))
        assert np.allclose(u @ r @ u.conj().T, r)
        assert np.allclose([np.trace(r @ np.kron(k, s.ONE)).real for k in s.SIGMA], 0)


def test_opposite_vectors_reach_only_two_thirds():
    r = s.opposite_vectors()
    for n in (X, Z, s.direction(1.0, 0.3)):
        assert math.isclose(s.opposite(n, r), 2 / 3, abs_tol=1e-4)
    ud = np.diag([0, 0.5, 0.5, 0]).astype(complex)
    assert math.isclose(s.opposite(Z, ud), 1.0) and math.isclose(s.opposite(X, ud), 0.5)


@pytest.mark.parametrize("te", [0.01, 0.0714, 0.143, 0.2])
def test_j_echo(te):
    assert math.isclose(s.j_echo(7, te, 33.0), math.cos(math.pi * 7 * te), abs_tol=1e-12)
    assert math.isclose(s.j_echo(7, te, 33.0, flip_partner=False), 1.0, abs_tol=1e-12)
    assert math.isclose(s.j_echo(0, te, 33.0), 1.0, abs_tol=1e-12)


@pytest.mark.parametrize("i", [0.5, 1, 1.5, 2.5])
def test_spin_matrices(i):
    x, y, z = s.spin_matrices(i)
    assert np.allclose(x @ y - y @ x, 1j * z)
    assert np.allclose(x @ x + y @ y + z @ z, i * (i + 1) * np.eye(int(2 * i) + 1))


def test_sodium_mean_vector_and_lines():
    # strengths 3:4:3; in a magnetic field alone the vector of a spin 3/2 keeps its length
    share = [k[1] for k in s.quadrupole_lines(1.5, 1e6, 500)]
    assert np.allclose(share, [0.3, 0.4, 0.3])
    assert np.allclose([k[0] - 1e6 for k in s.quadrupole_lines(1.5, 1e6, 500)], [-500, 0, 500])
    x, y, z = s.spin_matrices(1.5)
    w, fq, t = 0.0, 2 * math.pi * 500, 0.0007
    rho = np.eye(4) + 0.01 * x
    u = np.diag(np.exp(-1j * fq / 2 * (np.diag(z).real ** 2 - 1.25) * t))
    r = u @ rho @ u.conj().T
    got = np.trace(r @ x).real / np.trace(rho @ x).real
    assert math.isclose(got, 0.4 + 0.6 * math.cos(fq * t), abs_tol=1e-12)


def test_euler_gains_length():
    # exercise 10: a step of 1/100 turn lengthens the vector by (1 + (2 pi/100)^2)^(1/2) each time
    h = -math.pi * s.SZ                                    # one turn in unit time, hbar = 1
    r, dt = s.density([s.state(Q)]), 0.01
    for _ in range(100):
        r = r - 1j * dt * (h @ r - r @ h)
    assert math.isclose(np.linalg.norm(s.vector(r)), (1 + (2 * math.pi * dt) ** 2) ** 50, rel_tol=1e-9)
    assert min(np.linalg.eigvalsh(r)) < 0


def test_uncertainty_product():
    r = s.density([s.UP])
    dx = math.sqrt(np.trace(r @ s.SX @ s.SX).real - s.vector(r)[0] ** 2)
    assert math.isclose(dx, 1.0)


def test_no_pair_of_directions_exceeds_two_thirds_on_three_axes():
    rng = np.random.default_rng(1)
    for _ in range(200):
        a, b = (v / np.linalg.norm(v) for v in rng.normal(size=(2, 3)))
        angles = [(math.acos(v[2]), math.atan2(v[1], v[0])) for v in (a, b)]
        pair = np.kron(s.state(*angles[0]), s.state(*angles[1]))
        r = np.outer(pair, pair.conj())
        assert sum(s.opposite(n, r) for n in (X, Y, Z)) / 3 <= 2 / 3 + 1e-12


def test_lactate_turns_over_at_high_field_only():
    assert s.lactate_echo(3.0) < -0.98 and s.lactate_echo(1.5) < -0.95
    assert s.lactate_echo(0.05) > 0.5
    # far above any real field the full calculation must meet the weak-coupling formula; without J nothing happens
    for te in (0.05, 0.1, 1 / 7):
        assert math.isclose(s.lactate_echo(300.0, te=te), math.cos(math.pi * 7 * te), abs_tol=1e-3)
    assert math.isclose(s.lactate_echo(0.05, j=1e-9, te=0.1), 1.0, abs_tol=1e-6)


def test_fixed_shares_differ_from_independent_spins():
    # 1000 spins with exactly 750 up: the count of + never changes; independent spins at 60 degrees scatter by about 14
    rng = np.random.default_rng(2)
    p = s.probability(Z, s.density([s.state(math.pi / 3)]))
    counts = rng.binomial(1000, p, size=4000)
    assert abs(counts.mean() - 750) < 1.5 and 13 < counts.std() < 15
