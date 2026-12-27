"""Hand calculations and second routes. A test never writes a file the book prints."""
import itertools
import math

import numpy as np
import pytest

from ch03 import mixing as m

Q = math.pi / 2
Z = np.array([0.0, 0.0, 1.0])


def test_opening_by_hand():
    # x1 + 0.9 x2 = 9.6, 0.9 x1 + x2 = 9.4: sum 19 / 1.9 = 10, difference 0.2 / 0.1 = 2
    assert np.linalg.solve(m.NEAR, m.RUN1) == pytest.approx([6, 4])
    assert np.linalg.solve(m.NEAR, m.RUN2) == pytest.approx([5, 5])
    # both runs are possible readings of the weighed tubes: every reading is off by less than 0.1 mV
    for a, runs in ((m.NEAR, (m.RUN1, m.RUN2)), (m.APART, (m.MOVED,)), (m.THREE, (m.RUN3,))):
        assert all(np.abs(r - a @ m.WEIGHED).max() <= m.ERR for r in runs)


def test_worst_errors_by_hand_and_by_trying():
    for a, hand in ((m.NEAR, 1.0), (m.APART, 0.125), (m.THREE, None)):
        got = m.worst_error(a, m.ERR)
        assert got == pytest.approx(m.worst_by_trying(a, m.ERR))
        if a is not m.THREE:
            assert got == pytest.approx([hand, hand])
    assert m.worst_error(m.THREE, m.ERR)[0] == pytest.approx(0.1506, abs=1e-4)


def test_sense_of_rotation_is_the_one_of_chapter_11():
    from ch11 import nmr
    rng = np.random.default_rng(0)
    for _ in range(5):
        n, v, t = rng.standard_normal(3), rng.standard_normal(3), rng.uniform(0, 6)
        n /= np.linalg.norm(n)
        assert m.about(n, -t) @ v == pytest.approx(np.array(nmr.rotate(tuple(v), tuple(n), t)))
    for r, n in ((m.rot_x, (1, 0, 0)), (m.rot_y, (0, 1, 0)), (m.rot_z, (0, 0, 1))):
        assert r(0.7) == pytest.approx(m.about(n, 0.7))
        assert r(0.7).T @ r(0.7) == pytest.approx(np.eye(3)) and np.linalg.det(r(0.7)) == pytest.approx(1)


def test_order_of_two_pulses():
    assert m.rot_y(-Q) @ m.rot_x(-Q) @ Z == pytest.approx([0, 1, 0], abs=1e-12)
    assert m.rot_x(-Q) @ m.rot_y(-Q) @ Z == pytest.approx([-1, 0, 0], abs=1e-12)


def test_plane_rotation_is_complex_multiplication():
    v = np.array([0.6, 0.8])
    w = m.rot_z(0.4)[:2, :2] @ v
    assert complex(*w) == pytest.approx(complex(*v) * np.exp(0.4j))


def test_fourier_is_unitary_and_keeps_white_noise_white():
    for n in (2, 4, 8, 7):
        f = m.fourier(n)
        assert f.conj().T @ f == pytest.approx(np.eye(n), abs=1e-12)
        assert np.abs(np.linalg.eigvals(f)) == pytest.approx(np.ones(n))
    # a circular shift is what the Fourier columns diagonalize; the Fourier matrix itself is not
    shift = np.roll(np.eye(8), 1, axis=0)
    f = m.fourier(8)
    d = f @ shift @ f.conj().T
    assert d == pytest.approx(np.diag(np.diag(d)), abs=1e-12)
    d = f @ f @ f.conj().T
    assert np.abs(d - np.diag(np.diag(d))).max() > 0.1


def test_least_squares_three_routes():
    # normal equations by hand; the library; QR
    assert m.least_squares(m.THREE, m.RUN3) == pytest.approx([(2.06 * 18.36 - 1.55 * 17.74) / 1.8411,
                                                             (2.06 * 17.74 - 1.55 * 18.36) / 1.8411])
    q, r = m.gram_schmidt(m.THREE)
    assert q @ r == pytest.approx(m.THREE) and q.T @ q == pytest.approx(np.eye(2))
    assert np.linalg.solve(r, q.T @ m.RUN3) == pytest.approx(m.least_squares(m.THREE, m.RUN3))
    # every other answer has a larger sum of squares
    x = m.least_squares(m.THREE, m.RUN3)
    best = np.linalg.norm(m.THREE @ x - m.RUN3)
    for d in itertools.product((-0.01, 0, 0.01), repeat=2):
        assert np.linalg.norm(m.THREE @ (x + d) - m.RUN3) >= best


def test_tikhonov_as_added_rows():
    for b in (0.05, 0.3):
        a = np.vstack([m.NEAR, b * np.eye(2)])
        assert m.least_squares(m.NEAR, m.RUN1, b) == pytest.approx(
            np.linalg.lstsq(a, np.append(m.RUN1, [0, 0]), rcond=None)[0])
    # as the parameter goes to zero: the shortest solution
    one = np.array([[1.0, 1.0]])
    assert m.least_squares(one, np.array([10.0]), 1e-5) == pytest.approx([5, 5])
    # no parameter brings the worst error below 0.2 ml: search with the real operator and all error signs
    low = 9.0
    for b in np.logspace(-3, 1, 200):
        e = max(np.abs(m.least_squares(m.NEAR, m.NEAR @ m.WEIGHED + s, b) - m.WEIGHED).max()
                for s in itertools.product((-m.ERR, m.ERR), repeat=2))
        low = min(low, e)
    assert 0.7 < low < 0.77


def test_svd_example_by_hand():
    s = m.sv(m.SKEW)
    assert s == pytest.approx([3 * math.sqrt(5), math.sqrt(5)])
    v1, u1 = np.array([1, 1]) / math.sqrt(2), np.array([1, 3]) / math.sqrt(10)
    assert m.SKEW @ v1 == pytest.approx(s[0] * u1)
    v2, u2 = np.array([1, -1]) / math.sqrt(2), np.array([3, -1]) / math.sqrt(10)
    assert m.SKEW @ v2 == pytest.approx(s[1] * u2)
    assert m.sv(m.THREE) == pytest.approx([1.9, math.sqrt(0.51)])


def test_condition_number_bound_is_reached():
    # reading along u1, error along u2
    u, s, vh = np.linalg.svd(m.SKEW)
    x, d = np.linalg.solve(m.SKEW, u[:, 0]), np.linalg.solve(m.SKEW, 0.01 * u[:, 1])
    assert np.linalg.norm(d) / np.linalg.norm(x) == pytest.approx(0.01 * 3)


def test_low_rank_error_and_no_better_matrix():
    sig, data = m.array_data()
    s = m.sv(data)
    assert np.linalg.norm(data - m.cut(data, 6), 2) == pytest.approx(s[6])
    rng = np.random.default_rng(5)
    for _ in range(5):
        c = data @ (p := np.linalg.qr(rng.standard_normal((16, 6)))[0]) @ p.T
        assert np.linalg.norm(data - c, 2) >= s[6]
    # cutting at 12 removes more noise than signal
    err = lambda p: np.linalg.norm(m.cut(data, p) - sig)  # noqa: E731
    assert err(12) < err(16) < err(9)


def test_bloch_eigenvalues_and_exponential():
    a = m.on_resonance(2 * math.pi * 50, 0.5, 0.05)
    lam = np.linalg.eigvals(a)
    assert lam.real == pytest.approx([-11, -11])
    assert abs(lam[0].imag) == pytest.approx(math.sqrt((100 * math.pi) ** 2 - 81))
    assert m.exp_matrix(a, 0.004).real == pytest.approx(m.exp_steps(a, 0.004, 2000), abs=1e-8)
    # precession matrix: (1, -i) belongs to -i w, i.e. to the clockwise turn
    p = np.array([[0, 2.0], [-2.0, 0]])
    assert p @ np.array([1, -1j]) == pytest.approx(-2j * np.array([1, -1j]))


def test_rotation_against_the_equation_of_motion():
    # dM/dt = gamma M x B stepped in time (unit field along n, gamma = 1): a turn by -t about n
    rng = np.random.default_rng(7)
    for _ in range(3):
        n, v, t = rng.standard_normal(3), rng.standard_normal(3), rng.uniform(0.5, 5)
        n /= np.linalg.norm(n)
        cross = np.array([np.cross(e, n) for e in np.eye(3)]).T      # M -> M x n as a matrix
        assert m.exp_steps(cross, t, 4000) @ v == pytest.approx(m.about(n, -t) @ v, abs=1e-8)
    assert np.trace(m.about(n, 0.7)) == pytest.approx(1 + 2 * math.cos(0.7))


def test_shortest_solution():
    a = np.array([[1.0, 2.0, 0.5], [0.0, 1.0, -1.0]])
    b = np.array([3.0, 1.0])
    x = a.T @ np.linalg.solve(a @ a.T, b)
    assert a @ x == pytest.approx(b) and m.least_squares(a, b) == pytest.approx(x)


def test_calibration_and_repetition():
    # one reading per entry is not enough for any arrangement; one entry off by one percent is harmless with coils on two sides
    assert m.matrix_error(m.APART, m.WEIGHED, 0.1) == pytest.approx(1.25, abs=0.005)
    assert m.matrix_error(m.THREE, m.WEIGHED, 0.1) == pytest.approx(1.68, abs=0.005)
    assert np.linalg.det(m.NEAR + np.array([[-.05, .05], [.05, -.05]])) == pytest.approx(0, abs=1e-12)     # unlimited
    assert m.matrix_error(m.NEAR, m.WEIGHED, 0, 0.01) == pytest.approx(0.31, abs=0.005)
    assert m.matrix_error(m.APART, m.WEIGHED, 0, 0.01) == pytest.approx(0.059, abs=0.001)
    # usual error: root of the sum of squares of the row of the inverse, times 0.05 mV
    assert 0.05 * math.hypot(1, 0.9) / 0.19 == pytest.approx(0.354, abs=0.001)
    assert m.worst_error(m.THREE[[0, 2]], 0.1).max() == pytest.approx(0.1 * 1.5 / 0.95)


def test_regularization_depends_on_the_volumes():
    # by hand: with volumes 6 and 4 the difference keeps the factor g, its error is (1 - g) + g = 1 at least
    for b in np.logspace(-3, 1, 41):
        assert m.total_error((6, 4), b) >= 1 - 1e-9
        g1, g2 = 3.61 / (3.61 + b * b), 0.01 / (0.01 + b * b)
        by_hand = max(5 * (1 - g1) + 0.1 * g2 / 0.1, 5 * (1 - g1) + 0.1 * g1 / 1.9)
        assert m.total_error((5, 5), b) == pytest.approx(by_hand)
    assert min(m.total_error((5, 5), b) for b in np.logspace(-2, 0, 201)) == pytest.approx(0.219, abs=0.001)


def test_virtual_channels_cost_noise_only():
    assert m.noise_increase(16, 4)[0] == pytest.approx(0, abs=1e-9)
    assert m.noise_increase(8, 4)[0] < 0.01 and 0.35 < m.noise_increase(4, 4)[0] < 0.45


def test_shifted_origin_of_the_line():
    def usual(z):
        a = np.column_stack([np.ones(4), z])
        return np.sqrt(np.diag(np.linalg.inv(a.T @ a))), np.linalg.cond(a)
    z = np.array([-2.0, -1, 1, 2])
    (e0, k0), (e1, k1) = usual(z), usual(z + 12)
    assert e1[0] / e0[0] == pytest.approx(7.7, abs=0.05) and e1[1] == pytest.approx(e0[1])
    assert (k0, k1) == (pytest.approx(1.58, abs=0.01), pytest.approx(93.3, abs=0.1))
    assert (usual(z / 100)[1], usual((z + 12) / 100)[1]) == (pytest.approx(63, abs=0.5), pytest.approx(64, abs=0.5))


def test_product_with_numbers():
    a, b = np.array([[1, 2], [0, 1]]), np.array([[2, 0], [1, 1]])
    assert (b @ a).tolist() == [[2, 4], [1, 3]] and (a @ b).tolist() == [[4, 2], [1, 1]]
