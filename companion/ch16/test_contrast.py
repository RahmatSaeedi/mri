"""Second routes for chapter 16. A test never writes a file the book prints."""
import math

import numpy as np
import pytest
from scipy.integrate import solve_ivp

from ch16 import contrast as c


def bloch(t1, t2, events, cycles=30):
    """Transverse part ignored between events: only Mz by ODE; events = [(time, function of Mz)], period last."""
    m = 1.0
    for _ in range(cycles):
        for gap, f in events:
            m = solve_ivp(lambda t, y: (1 - y) / t1, (0, gap), [m], rtol=1e-10, atol=1e-12).y[0, -1]
            m, seen = f(m)
            if seen is not None:
                out = seen
    return out


def test_spin_echo_and_inversion_from_the_equation():
    te, tr = 30, 800
    got = bloch(840, 70, [(0, lambda m: (0.0, m)), (te / 2, lambda m: (-m, None)), (tr - te / 2, lambda m: (m, None))])
    assert .7 * got * math.exp(-te / 70) == pytest.approx(float(c.spin_echo(c.T3["W"], tr, te)), rel=1e-6)
    q = .95
    got = bloch(4300, 2000, [(0, lambda m: (-q * m, None)), (2380, lambda m: (0.0, m)), (170, lambda m: (0.0, None)), (9000 - 2550, lambda m: (m, None))])
    assert got == pytest.approx(float(c.inversion((4300, 1e12, 1), 9000, 2380, 0, 170, q)), abs=1e-6)


def isochromats(t1, t2, tr, angle, inc, n, points=2000):
    turn = 2 * np.pi * (np.arange(points) + .5) / points
    m = np.zeros((3, points)); m[2] = 1
    e1, e2, a = math.exp(-tr / t1), math.exp(-tr / t2), math.radians(angle)
    for i in range(n):
        p = math.radians(inc * i * (i + 1) / 2)
        u = np.array([math.cos(p), math.sin(p), 0])
        m = m * math.cos(a) + np.cross(np.repeat(u[:, None], points, 1), m, axis=0) * math.sin(a) + u[:, None] * (u @ m) * (1 - math.cos(a))
        s = abs(np.mean(m[0] + 1j * m[1]))
        w = (m[0] + 1j * m[1]) * np.exp(1j * turn) * e2
        m = np.array([w.real, w.imag, 1 + (m[2] - 1) * e1])
    return s


@pytest.mark.parametrize("inc", [0, 50, 117])
def test_phase_graph_against_isochromats(inc):
    n = 150
    assert c.rf_spoiled(840, 70, 10, 20, inc, pulses=n, kmax=n + 2)[-1] == pytest.approx(isochromats(840, 70, 10, 20, inc, n), rel=2e-3)


def test_truncated_graph_is_enough():
    assert c.rf_spoiled(1300, 120, 10, 20, 117)[-1] == pytest.approx(c.rf_spoiled(1300, 120, 10, 20, 117, kmax=700)[-1], rel=1e-3)


def test_echo_train():
    assert c.train(1e9, 1e9, [120] * 2, 10) == pytest.approx([.75, .9375], abs=1e-6)       # by hand, chapter 14
    assert c.train(840, 70, [180] * 5, 10) == pytest.approx(np.exp(-np.arange(1, 6) / 7))


def test_balanced_against_formula_and_iteration():
    t1, t2, w = c.T3["G"]
    tr, a = 5, math.radians(45)
    e1, e2 = math.exp(-tr / t1), math.exp(-tr / t2)
    f = w * math.sin(a) * (1 - e1) / (1 - (e1 - e2) * math.cos(a) - e1 * e2) * math.sqrt(e2)
    assert c.balanced((t1, t2, w), tr, 45) == pytest.approx(f, rel=1e-9)
    m, s = np.array([0, 0, 1.0]), 1
    for i in range(3000):                                             # pulses of alternating sign, offset 37 Hz
        b = a * s
        m = np.array([m[0], m[1] * math.cos(b) + m[2] * math.sin(b), -m[1] * math.sin(b) + m[2] * math.cos(b)])
        out = math.hypot(m[0], m[1])
        z = complex(m[0], m[1]) * np.exp(-2j * np.pi * 37 * tr / 1e3) * e2
        m = np.array([z.real, z.imag, 1 + (m[2] - 1) * e1]); s = -s
    assert c.balanced((t1, t2, w), tr, 45, 37) == pytest.approx(w * out * math.sqrt(e2), rel=1e-6)


def test_prepared_against_pulse_by_pulse_with_ode():
    t1 = 840
    m, seen = 1.0, None
    rec = lambda m, t: solve_ivp(lambda _, y: (1 - y) / t1, (0, t), [m], rtol=1e-9, atol=1e-11).y[0, -1]
    for _ in range(4):
        m = rec(-m, 116)
        for n in range(224):
            if n == 112:
                seen = m * math.sin(math.radians(8))
            m = rec(m * math.cos(math.radians(8)), 7)
        m = rec(m, 2300 - 116 - 224 * 7)
    assert c.prepared((t1, 1, 1), 2300, 116, angle=8, te=0)[112] == pytest.approx(seen, rel=2e-3)


def test_zero_angle():
    a = math.degrees(c.zero_angle(c.T3["W"], c.T3["G"], 10))
    assert float(c.spoiled(c.T3["W"], 10, a)) == pytest.approx(float(c.spoiled(c.T3["G"], 10, a)))


def test_anchor_from_published_ratio():
    # Triantafyllou 2011: noise ratio 1.20 = SNR / 105.4 for 27 mm3, 64 lines at 2298 Hz per pixel, TR 5400, TE 30
    grey = .82 * (1 - math.exp(-5400 / 1330)) * math.exp(-30 / 47)
    assert 1.20 * 105.4 / (27 * grey * math.sqrt(64 / 2298)) == pytest.approx(c.VOXEL_SNR, rel=.03)


def test_noise_of_a_difference_is_not_forgotten():
    # the criterion counts one noise deviation; two noisy pixels differ with root 2 of it
    rng = np.random.default_rng(1)
    d = rng.normal(5, 1, 200000) - rng.normal(0, 1, 200000)
    assert d.std() == pytest.approx(math.sqrt(2), rel=.01)


def test_verdict():
    p = c.clinic_protocol()
    ok = {n: c.separated(c.judge(*q[:3], c.VOXEL_SNR), q[0]) for n, q in p.items()}
    assert "WG" in ok["mprage"] and "LC" not in ok["t2"] and set(ok["flair"]) == set(c.PAIRS)
    assert sum(q[3] for q in p.values()) <= 600
    b = c.bench_stir()
    assert set(c.separated(c.judge(*b[:3], c.BENCH_SNR), b[0])) == set(c.PAIRS) and b[3] <= 600


def test_tissues_are_those_of_chapter_12():
    assert [c.T3[k][:2] for k in "WGCF"] == [(840, 70), (1330, 90), (4300, 2000), (380, 68)]
    assert [c.T15[k][:2] for k in "WGCF"] == [(650, 80), (1100, 95), (4300, 2000), (290, 70)]


def test_bench_reading_keeps_the_gradient_of_chapter_20():
    assert c.BENCH["gradient"] == c.read("ch20", "bench_readout_gradient")
    assert c.BENCH_READ * c.GBAR * c.BENCH["gradient"] * c.BENCH["pixel"] == pytest.approx(1)


def test_bench_noise_unit_is_the_thermal_limit_of_the_coil():
    # solenoid 15 x 15 cm, one turn, Q 47, 293 K: water signal over sqrt(4 k T R); finite length at the centre
    mu, d, l, w, k = 4e-7 * math.pi, .15, .15, 2 * math.pi * 2.129e6, 1.380649e-23
    field = mu / math.hypot(d, l)                                   # T per A, one turn
    ind = .688 * mu * math.pi * d ** 2 / 4 / l                      # Nagaoka factor for length = diameter
    m0 = c.read("ch11", "magnetization_water_bench_room")
    emf = w * field * m0 * 1e-9 / math.sqrt(2)                      # 1 mm3, rms
    assert emf / math.sqrt(4 * k * 293 * w * ind / 47) * math.sqrt(2) == pytest.approx(.6, abs=.05)


def test_inversion_off_resonance_with_the_bench_limit_of_20_microtesla():
    t = 6e-4                                                        # hard 180 degree pulse, s
    w1 = 1 / (2 * t)                                                # Hz
    assert w1 / 42.577 < 20 < 1 / (2 * 5e-4) / 42.577               # 0.6 ms stays below the limit, 0.5 ms does not
    for off, expected in ((265, -.80), (1700, .93)):
        eff = math.hypot(w1, off)
        assert 1 - 2 * (w1 / eff) ** 2 * math.sin(math.pi * eff * t) ** 2 == pytest.approx(expected, abs=.01)
