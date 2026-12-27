"""Hand calculations and second routes. A test never writes a file the book prints."""
import math

import numpy as np
import pytest
from scipy.integrate import solve_ivp

from bookdata import read
from ch53 import design as D
from ch53 import hold as H
from ch53.beam import BODY, G, Beam


def test_body_shares_make_a_person():
    assert sum(b[2] for b in BODY) == pytest.approx(1.0, abs=0.002)
    b = Beam(1.9, 1e4, 1e6, 0.0, 95).person(75, 0.0)
    up = np.zeros(len(b.k))
    up[::2] = 1
    assert up @ b.m @ up == pytest.approx(75, rel=0.002)


def test_first_board_by_hand():
    i = 0.45 * (50**3 - 44**3) / 12 * 1e-9
    ei = 18.6e9 * i
    m = 250 * G * 1.8 / 8
    assert m * 0.025 / i == pytest.approx(9.24e6, rel=1e-3)
    sag = 5 * 250 * G * 1.8**3 / 384 / ei + 250 * G * 1.8 / 8 / (27e6 * 0.45 * 0.047**2 / 0.044)
    assert sag == pytest.approx(7.61e-3, rel=1e-3)
    assert read("ch53", "clinical_board_sag") == pytest.approx(sag * 1e3, abs=0.05)
    assert read("ch53", "clinical_board_strength_ratio") == pytest.approx(241e6 / 9.24e6, abs=0.5)


@pytest.mark.parametrize("n", [1, 3])
def test_cantilever_is_exact_at_the_nodes(n):
    ei, s = 2.8e4, 6.1e5
    b = Beam(0.6, ei, s, 1.0, n, clamped=True)
    assert b.point(n, 1324.0)[-1] == pytest.approx(1324 * 0.6**3 / 3 / ei + 1324 * 0.6 / s, rel=1e-9)


def test_board_on_strip_moves_as_a_block():
    b = Beam(1.8, 2.8e4, 6.1e5, 100.0, 40, strip=25e6, supports=False)
    assert b.modes()[0][0] == pytest.approx(math.sqrt(25e6 / 100) / 2 / math.pi, rel=1e-3)
    assert b.sag().max() == pytest.approx(100 * G / 25e6, rel=1e-6)


def test_elements_against_sine_series():
    for kg in (15, 75, 250):
        assert D.board(person=kg).modes()[0][0] == pytest.approx(D.sines(kg), rel=1e-3)


@pytest.mark.parametrize("f0,repeat", [(12.8, 0.143), (22.0, 0.2), (57.0, 0.143)])
def test_pulse_pair_by_time_steps(f0, repeat):
    """Second route: the oscillator integrated in time over many repeats, without Fourier transform."""
    w, z = 2 * math.pi * f0, D.ZETA
    s = lambda t: D.pulses(np.asarray((t % repeat) - 0.003))[0]  # noqa: E731
    turns = int(math.ceil(1.6 / repeat))
    y = [0.0, 0.0]
    # head x: x'' = w^2 (s - x) + 2 z w (s' - x'); state (x, x' - 2 z w s)
    run = solve_ivp(lambda t, q: [q[1] + 2 * z * w * s(t), w * w * (s(t) - q[0]) - 2 * z * w * (q[1] + 2 * z * w * s(t))],
                    (0, turns * repeat), y, max_step=2e-4, rtol=1e-7, atol=1e-9, dense_output=True)
    t = np.linspace(0, repeat, 4000, endpoint=False)
    x = run.sol(t + (turns - 1) * repeat)[0]
    slow = float(np.sum(D.pulses(t - 0.003)[1] * x)) * repeat / 4000 / D.DELTA
    assert D.difference(f0, 1.0, z, repeat) == pytest.approx(slow, abs=0.03)


def test_phase_by_hand():
    assert D.RAD_PER_UM == pytest.approx(2.6752e8 * 0.040 * 0.020 * 1e-6, rel=1e-3)
    assert read("ch53", "clinical_shared_shift_limit") == pytest.approx(0.1 / 0.214, abs=0.01)
    c = math.sqrt(2 * 1825**2 / 1040 / (1640 + 1825))
    assert read("ch53", "clinical_wave_limit") == pytest.approx(math.pi / 2 / 0.214 / (2 * math.pi * 0.002 * 22 / c), abs=1)


def test_isolation_by_hand():
    assert D.isolate(math.sqrt(2), 0.05) == pytest.approx(1, abs=1e-12)
    assert D.isolate(math.sqrt(2), 0.7) == pytest.approx(1, abs=1e-12)
    assert D.isolate(4, 0) == pytest.approx(1 / 15)
    assert D.natural(4e-3) == pytest.approx(0.498 / math.sqrt(4e-3), rel=2e-3)


def test_pull_on_iron():
    # saturated iron: force over weight is sigma times slope over g
    assert D.pull(2.0, 1.0) == pytest.approx(217.5 / G)
    assert D.pull(0.1, 0.3) == pytest.approx(3 * 0.1 * 0.3 / (4e-7 * math.pi) / 7874 / G, rel=1e-3)
    c = D.coils()
    assert D.F.field(c, np.array([0.0]), np.array([0.0]))[0][0] == pytest.approx(3.0, abs=1e-3)


def test_bolt_by_hand():
    kb, kc = 103e9 * 20.1e-6 / 0.04, 10e9 * math.pi / 4 * (18**2 - 6.6**2) * 1e-6 / 0.04
    assert kb / (kb + kc) == pytest.approx(0.485, abs=0.001)


NUMBERS = [("ch26", "bench_magnet_largest_cut_force", 614), ("ch26", "bench_magnet_halves_force", 503),
           ("ch26", "bench_magnet_total_mass_estimate", 75), ("ch24", "shield_quench_pressure", 120e3),
           ("ch24", "largest_field_rate", 0.34), ("ch25", "bore_collapse_pressure", 169),
           ("ch22", "clinical_warm_bore", 0.90), ("ch22", "clinical_cryostat_length", 1.80),
           ("ch20", "clinical_patient_bore", 0.70), ("ch30", "clinical_coil_mass", 690),
           ("ch17", "motion_phase_per_mm_s", 6.42)]


@pytest.mark.parametrize("chapter,name,printed", NUMBERS)
def test_numbers_of_other_chapters(chapter, name, printed):
    assert read(chapter, name) == pytest.approx(printed, rel=0.005)


def test_platform_of_chapter_5():
    f = math.sqrt(50e3 / 50) / 2 / math.pi
    assert f == pytest.approx(5.03, abs=0.01)
    assert D.isolate(50 / f, 0.1) == pytest.approx(0.023, abs=0.001)


def test_exercises_by_hand():
    k = lambda n: n * math.pi / 1.8  # noqa: E731
    ei, s, own, *_ = D.section()
    m = own + 250 / 1.8
    f = [math.sqrt(ei * k(n)**4 / m / (1 + ei * k(n)**2 / s)) / 2 / math.pi for n in (1, 2, 3, 4)]
    assert f == pytest.approx([6.70 * n * n / math.sqrt(1 + 0.139 * n * n) for n in (1, 2, 3, 4)], rel=3e-3)
    assert f[2] == pytest.approx(40, abs=0.5) and f[3] == pytest.approx(60, abs=0.5)
    fs = (26**-2 - 38.5**-2)**-0.5
    assert 79 * (2 * math.pi * fs)**2 / 2e6 == pytest.approx(1.9, abs=0.1)
    assert D.pull(0.3, 1.0) == pytest.approx(9.3, abs=0.05)
    assert D.section(core=0.094)[5] == pytest.approx(6.35e-6, rel=2e-3)


def test_choice_of_the_strip():
    """Up and down: at least 50 Hz for 250 kg, also with a strip a quarter softer than ordered."""
    for k in (0.75 * D.STRIP, D.STRIP):
        assert D.board(person=250, strip=k).modes()[0][0] > 50
    assert D.board(person=250, strip=12e6).modes()[0][0] < 50


def test_limit_falls_with_frequency():
    assert D.allowed(22, 36.1) == pytest.approx(36.1)
    assert D.allowed(11, 36.1) == pytest.approx(72.2)
    # a vibration that lasts: mean over each pulse by summing, no formula
    t = np.linspace(0, D.DELTA, 4001)
    for f in (12.8, 22.0, 50.0):
        w = 2 * math.pi * f
        d = [np.sin(w * (t + D.BIG) + a).mean() - np.sin(w * t + a).mean() for a in np.linspace(0, 2 * math.pi, 721)]
        assert max(d) == pytest.approx(float(D.free(f)), abs=2e-3)


def test_strip_stiffness_by_hand():
    normal, tangent = H.rubber(H.SHEAR, 0.05, 0.025)
    assert normal + tangent == pytest.approx(D.STRIP)
    assert normal == pytest.approx(4 * H.SHEAR * 2 * 2)


def test_slice_against_the_energy_of_many_springs():
    """Second route: the strips as many small springs; the energy of a small motion gives the stiffness matrix."""
    normal, tangent = H.rubber(H.SHEAR, 0.05, 0.025)

    def energy(q):
        total = 0.0
        for a in (math.radians(45), -math.radians(45)):
            n, t = np.array([-math.sin(a), math.cos(a)]), np.array([math.cos(a), math.sin(a)])
            for u in (np.arange(400) + 0.5) / 400 * 0.05 - 0.025:
                p = -H.R * n + u * t
                move = np.array([q[0] - q[2] * p[1], q[1] + q[2] * p[0]])
                total += (normal * (move @ n)**2 + tangent * (move @ t)**2) / 800
        return total
    k, _ = H.matrices(250, 6.58)
    for q in (np.array([1, 0, 0.0]), np.array([0, 1, 0.0]), np.array([0, 0, 1.0]), np.array([1, 0.5, -2.0])):
        assert energy(q) == pytest.approx(q @ k @ q / 2, rel=1e-3)


def test_the_final_design_in_every_direction():
    f = H.modes(250, D.section()[2])[0]
    assert 48 < f[0] < 50                                    # one demand is missed, and the chapter says so
    assert f[0] < H.swing_by_hand(250, D.section()[2])       # a free slice is never stiffer than a guided one
    assert D.passes(*H.head(15, D.section()[2], 0)) > 0.1    # the second one that is missed
    assert D.passes(*H.head(75, D.section()[2], 0)) < 0.1


def test_lengthwise_limits():
    ea, k = 18.6e9 * 2.7e-3, 2 * H.rubber(H.SHEAR, 0.05, 0.025)[1]
    m = 6.58 + 250 / 1.8
    assert H.along(250, 6.58, 1.8, ea, 0.0) == pytest.approx(math.sqrt(k / m) / 2 / math.pi, rel=1e-6)
    tied = math.sqrt((k + ea * (math.pi / 3.6)**2) / m) / 2 / math.pi
    assert H.along(250, 6.58, 1.8, ea, 1e12) == pytest.approx(tied, rel=1e-3)
