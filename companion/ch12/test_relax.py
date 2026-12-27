"""Hand calculations and second routes. A test never writes a file the book prints."""
import math

import numpy as np
import pytest

from ch12 import relax


def test_recovery_by_hand():
    # e^-1 = 0.3679; from zero, one T1 leaves 63.2 % recovered; from -1, the null is T1 ln 2
    assert relax.mz_free(3, 3, 0) == pytest.approx(0.6321, abs=1e-4)
    assert relax.mz_free(3 * math.log(2), 3, -1) == pytest.approx(0, abs=1e-12)


def test_free_step_solves_the_equations():
    # Runge-Kutta knows only the differential equations, not the exponentials
    m = relax.free_step((1.0, 0.0), 0.1, 20.0, 0.84, 0.07)
    r = relax.runge_kutta((1, 0, 0), 0, 20.0, 0.84, 0.07, 0.1, 4000)
    assert r == pytest.approx([m[0].real, m[0].imag, m[1]], abs=1e-6)


def test_step_size_does_not_matter():
    one = relax.free_step((1.0, -1.0), 0.05, 33.0, 0.84, 0.07)
    m = (1.0, -1.0)
    for _ in range(50):
        m = relax.free_step(m, 0.001, 33.0, 0.84, 0.07)
    assert abs(m[0] - one[0]) < 1e-12 and abs(m[1] - one[1]) < 1e-12


def test_sense_of_rotation_and_pulse():
    # 90 deg about x' brings +z to +y'; free precession of +x goes towards -y
    m = relax.hard_pulse((0j, 1.0), math.pi / 2)
    assert m[0] == pytest.approx(1j) and m[1] == pytest.approx(0, abs=1e-15)
    assert relax.free_step((1.0, 0.0), 0.001, 250.0, 1e9, 1e9)[0] == pytest.approx(-1j, abs=1e-6)


def test_pulse_agrees_with_chapter_11():
    from ch11 import nmr
    x, y, z = nmr.pulse(800.0, 0, 2e-4, (0.3, 0.2, 0.9))
    m = relax.hard_pulse((0.3 + 0.2j, 0.9), 2 * math.pi * 800 * 2e-4)
    assert (m[0].real, m[0].imag, m[1]) == pytest.approx((x, y, z), abs=1e-12)


def test_matrix_solution():
    w1 = 2 * math.pi / 4 / 2e-3
    a, _, lam = relax.matrix_solution((0, 0, 1), w1, 120, 0.84, 0.07, 2e-3)
    assert a == pytest.approx(relax.runge_kutta((0, 0, 1), w1, 120, 0.84, 0.07, 2e-3, 2000), abs=1e-7)
    assert max(lam.real) < 0
    # T1 = T2: eigenvalues -1/T and -1/T +- i w1
    lam = relax.matrix_solution((0, 0, 1), 50.0, 0, 0.5, 0.5, 1)[2]
    assert sorted(lam.imag) == pytest.approx([-50, 0, 50])
    assert lam.real == pytest.approx([-2, -2, -2])


def test_t2star_adds_rates():
    off = relax.lorentz_offsets(21.29)
    m = relax.free_step((np.ones(len(off), complex), 0.0), 0.01, off, 3, 3)[0].mean()
    assert abs(m) == pytest.approx(math.exp(-0.01 / 3 - 2 * math.pi * 21.29 * 0.01), abs=1e-3)


def test_echo_returns_only_the_static_part():
    off = relax.lorentz_offsets(21.29)
    at, early = relax.echo_run([0.1, 0.09], 0.05, off, 3, 3)
    assert at == pytest.approx(math.exp(-0.1 / 3), abs=1e-6)
    assert early < 0.3
    # a field that changes at the moment of the pulse is not refocused
    m = relax.hard_pulse((np.zeros(len(off), complex), np.ones(len(off))), math.pi / 2)
    m = relax.hard_pulse(relax.free_step(m, 0.05, off, 3, 3), math.pi, math.pi / 2)
    assert abs(relax.free_step(m, 0.05, off[::-1], 3, 3)[0].mean()) < 0.01


def test_shifted_phase_protects_the_train():
    off = relax.lorentz_offsets(21.29, 2001)
    a = math.radians(171)
    cp = [abs(z) for z in relax.train(10, 0.005, off, 1e9, 1e9, a, 0.0)]
    mg = [abs(z) for z in relax.train(10, 0.005, off, 1e9, 1e9, a, math.pi / 2)]
    assert cp[9] < 0.4 and min(mg) > 0.98


def test_steady_state_against_repetition():
    a, tr, t1 = math.radians(15), 0.01, 0.84
    m = relax.approach(a, tr, t1, 600)[-1]
    assert m * math.sin(a) == pytest.approx(relax.spoiled(a, tr, t1), rel=1e-9)


def test_ernst_angle_is_the_maximum():
    best = max(range(1, 9000), key=lambda k: relax.spoiled(math.radians(k / 100), 0.01, 0.84)) / 100
    assert best == pytest.approx(math.degrees(relax.ernst(0.01, 0.84)), abs=0.01)
    e1 = math.exp(-0.01 / 0.84)
    assert relax.spoiled(relax.ernst(0.01, 0.84), 0.01, 0.84) == pytest.approx(
        math.sqrt((1 - e1) / (1 + e1)))


def test_grey_white_difference_at_ernst_is_not_zero():
    # the first draft said the contrast there is about zero
    a = relax.ernst(0.010, 0.84)
    w, g = relax.spoiled(a, 0.010, 0.84), relax.spoiled(a, 0.010, 1.33)
    assert (w - g) / w > 0.2
    # with the water contents 0.70 and 0.82 less than half of it is left
    assert 0.05 < 1 - 0.82 * g / (0.70 * w) < 0.12


def test_dipolar_limits():
    # fast motion: T1 = T2 and 1/T1 = 1.5 b^2 tau, by hand 1.5 * (2.065e5)^2 * 2.16e-12
    r1, r2 = relax.dipolar_rates(1.3e7, 2.16e-12)
    assert r1 == pytest.approx(r2, rel=1e-6) and r1 == pytest.approx(0.138, abs=0.001)
    for w0 in (1e7, 1e9):
        for tau in np.logspace(-12, -4, 60):
            r1, r2 = relax.dipolar_rates(w0, tau)
            assert r2 >= r1 * (1 - 1e-12)          # T2 <= T1 for this mechanism


def test_t1_minimum():
    u = relax.t1_minimum()
    assert u == pytest.approx(0.616, abs=1e-3)
    top = relax.dipolar_rates(1e9, u / 1e9)[0]
    assert top > relax.dipolar_rates(1e9, 0.9 * u / 1e9)[0]
    assert top > relax.dipolar_rates(1e9, 1.1 * u / 1e9)[0]


def test_length_limit_at_full_polarization():
    # T2 = 2 T1 keeps |M| <= 1 from every direction; T2 = 2.2 T1 does not
    def longest(ratio):
        return max(math.hypot(math.sin(a) * math.exp(-t / ratio), 1 + (math.cos(a) - 1) * math.exp(-t))
                   for a in np.linspace(0.05, 3, 40) for t in np.linspace(0.01, 6, 80))
    assert longest(2.0) <= 1 + 1e-12
    assert longest(2.2) > 1 + 1e-6


def test_b_of_the_pair():
    # by hand: (2.6752e8 * 0.04 * 0.02)^2 * 0.02333 = 1.0688e9 s/m^2
    b = relax.b_pair(0.04, 0.02, 0.03)
    assert b == pytest.approx(1.0688e9, rel=1e-4)
    assert relax.b_numeric(relax.pair_profile(0.04, 0.02, 0.03), 0.05) == pytest.approx(b, rel=1e-6)


def test_random_walk_agrees():
    # molecules with random steps; no Bloch-Torrey equation, no b
    prof = relax.pair_profile(0.04, 0.02, 0.03)
    s = relax.random_walk(prof, 0.05, 0.7e-9, particles=40000, steps=200)
    assert s == pytest.approx(0.473, abs=0.012)
    assert relax.random_walk(prof, 0.05, 0.0, particles=10, steps=200) == pytest.approx(1)


def test_euler_limit():
    # dt = 2 T2 / (1 + (w T2)^2): below it Euler steps shrink Mxy, above it they grow
    w, t2 = 2 * math.pi * 21.29, 3.0
    limit = 2 * t2 / (1 + (w * t2) ** 2)
    size = lambda dt: abs(1 - dt / t2 - 1j * w * dt)  # noqa: E731
    assert size(0.9 * limit) < 1 < size(1.1 * limit)


def test_two_pools():
    lam = np.linalg.eigvals(np.array([[-3.0, 18.0], [2.0, -19.0]]))
    assert sorted(-lam) == pytest.approx([1, 21])


def test_number_of_pulses_is_rounded_up():
    # 0.7632^14 = 0.0227 is above 2 %, 0.7632^15 = 0.0173 is below
    f = math.exp(-5 / 1330) * math.cos(math.radians(40))
    assert relax.pulses(0.02, f) == 15 and f**15 < 0.02 < f**14


def test_lesion_changes_its_order():
    # longer T1 and longer T2: brighter in the echo image, darker with fast repetition
    signal = lambda t1, t2: (1 - 2 * math.exp(-2981 / t1)) * math.exp(-80 / t2)  # noqa: E731
    assert signal(1300, 120) > signal(840, 70)
    a = math.radians(15)
    assert relax.spoiled(a, 10, 1300) < relax.spoiled(a, 10, 840)
