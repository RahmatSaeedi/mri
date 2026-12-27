"""Checks of sheet.py and board.py against known answers and against the values of other chapters."""
import math

import numpy as np
import pytest

from ch52 import board as b
from ch52.sheet import MU0, Plane, kernel


def row_mutual(n, d, p=1e-3):
    """Mutual partial inductance of two parallel rows of n squares, d cells apart."""
    k = kernel(n, d, p, 0.0)[:, d]
    return sum((n - i) * k[i] * (1 if i == 0 else 2) for i in range(n))


def test_straight_ribbon_and_two_wires():
    n = 200
    l, w = n * 1e-3, 1e-3
    assert row_mutual(n, 0) == pytest.approx(2e-7 * l * (math.log(2 * l / w) + .5), rel=2e-3)
    d = 20e-3
    neumann = 2e-7 * l * (math.asinh(l / d) - math.hypot(1, d / l) + d / l)
    assert row_mutual(n, 20) == pytest.approx(neumann, rel=1e-3)
    assert kernel(60, 0, 1e-3, 0.0)[60, 0] == pytest.approx(1e-7 * 1e-6 / 60e-3, rel=1e-3)


def test_return_under_a_trace_over_a_wide_plane():
    """No resistance, wide plane: density I h / pi / (x^2 + h^2)."""
    p = Plane(70, 61, h=3e-3)
    t = p.trace(((5, 30), (65, 30)))
    s = np.real(p.density(p.solve(t, np.inf))[1][35])
    for x in (0, 3, 6, 10):
        assert -s[30 + x] == pytest.approx(3e-3 / math.pi / (9e-6 + (x * 1e-3) ** 2), rel=.1)   # the plane ends 30 mm away
    assert abs(s.sum() * 1e-3) == pytest.approx(1, abs=1e-6)


def test_direct_current_spreads_like_a_resistor():
    """At very low frequency the plane is a resistor: between two far points the middle is nearly even."""
    p = Plane(60, 10)
    t = p.trace(((2, 5), (57, 5)))
    z = p.impedance(t, t, 1e-3).real
    assert 5.5 * p.rs < z < 7.5 * p.rs                                  # 55 squares long, 10 wide, plus the two ends
    s = np.real(p.density(p.solve(t, 1e-3))[1][30])
    assert s.max() / s.min() == pytest.approx(1, abs=.02)


def test_mutual_of_two_traces_over_a_plane():
    """Two images: M per metre = mu0 / 4 pi ln(1 + (2h/s)^2); the ends drop out in a difference."""
    p = Plane(90, 50, h=1.5e-3)
    m = [p.impedance(p.trace(((5, 20), (84, 20))), p.trace(((45 - a, 28), (45 + a, 28))), np.inf) for a in (10, 20)]
    assert (m[1] - m[0]) / 20e-3 == pytest.approx(MU0 / 4 / math.pi * math.log(1 + (3 / 8) ** 2), rel=.08)


def test_reciprocity():
    for q in (b.A, b.B):
        z = [q[0].impedance(q[1], q[2], b.F0), q[0].impedance(q[2], q[1], b.F0)]
        assert z[0] == pytest.approx(z[1], rel=1e-9)


def test_energy_balance_in_a_field():
    loss, moment, _ = b.A[0].in_field(b.F0)
    assert loss == pytest.approx(-.5 * b.W0 * moment.imag, rel=1e-6)


def test_perfect_disc_in_a_field():
    """Moment of a disc without resistance: 8 a^3 / (3 mu0) per tesla."""
    n, a = 48, 22
    p = Plane(n, n)
    i, j = np.indices((n, n))
    out = np.argwhere((i - 23.5) ** 2 + (j - 23.5) ** 2 > a * a)
    q = Plane(n, n, holes=[(x, x + 1, y, y + 1) for x, y in out])
    assert q.nl < p.nl
    moment = -q.in_field(1e10)[1].real
    assert moment == pytest.approx(8 * (a * 1e-3) ** 3 / 3 / MU0, rel=.06)


def test_slot_adds_a_shared_path():
    assert abs(b.transfer(b.B)) / abs(b.transfer(b.A)) == pytest.approx(51.5, abs=.5)
    own = [q[0].impedance(q[1], q[1], b.F0).imag / b.W0 for q in (b.A, b.B)]
    assert own[1] - own[0] == pytest.approx(3.3e-9, abs=.1e-9)


def test_noise_is_that_of_the_receiver_chapter():
    in_band = b.pixel_noise() ** 2 * b.POINTS / 4 / 50
    assert 10 * math.log10(in_band / 1e-3) == pytest.approx(b.read("ch36", "bench_noise"), abs=.2)
    assert b.BAND == 20e3


def test_triangle_and_pulses_by_fourier():
    t = np.arange(200000) / 200000
    d = b.DUTY
    tri = np.where(t < d, t / d, (1 - t) / (1 - d)) * b.RIPPLE
    pul = (t < d) * 1.0
    k = np.exp(-2j * np.pi * b.ORDER * t)
    assert 2 * abs(np.mean(tri * k)) == pytest.approx(b.triangle(b.ORDER), rel=1e-3)
    assert 2 * abs(np.mean(pul * k)) == pytest.approx(b.pulses(b.ORDER, 1.0), rel=1e-3)


def test_values_taken_from_other_chapters():
    assert b.F0 == pytest.approx(2128874, abs=1)
    assert b.COIL_X / b.COIL_Q == pytest.approx(95.6, abs=.3)
    assert b.read("ch29", "bench_slew") == 30 and b.read("ch29", "bench_gradient") == pytest.approx(.01)
    assert b.read("ch08", "copper_skin_depth_bench") > b.THICK           # one skin depth is thicker than the copper


def test_line_in_one_column():
    n = np.arange(b.POINTS)
    for f in (b.F_SW, 425.3e3):
        s = np.exp(2j * np.pi * (b.ORDER * f - b.F0) / b.BAND * n)
        assert np.abs(np.fft.fft(s)).max() / b.POINTS == pytest.approx(b.column_share(b.ORDER * f)[0], rel=1e-6)
    assert b.column_share(b.ORDER * b.F_SW)[0] > .98


def test_thick_shell_meets_the_thin_formula():
    assert b.shell_thick(2e4, .02, 35e-6) == pytest.approx(b.shell(2e4, .02, 35e-6), rel=.01)
    assert b.shell_thick(b.F0, .02, 200e-6) > 5 * b.shell(b.F0, .02, 200e-6)


def test_plate_in_a_ramp_against_the_ellipse():
    """Thin elliptic plate: heat = pi t / (4 rho) rate^2 a^3 b^3 / (a^2 + b^2); same area as the rectangle."""
    k = math.sqrt(4 / math.pi)
    x, y = .030 * k, .020 * k
    heat = math.pi * b.THICK / 4 / b.RHO_CU * 60 ** 2 * x ** 3 * y ** 3 / (x * x + y * y)
    assert b.gradient_plate(b.A[0], 60, 3)[0] == pytest.approx(heat, rel=.12)


def test_temperature_and_line():
    assert b.rise_external(4, 50 * 25.4e-6, 1.35 * 25.4e-6) == pytest.approx(28, abs=1)        # a case of the source
    assert b.microstrip(b.width_for(50, 1.5e-3), 1.5e-3)[0] == pytest.approx(50, abs=.01)
    assert b.demagnetizing(1.0) == pytest.approx(1 / 3)
    assert b.demagnetizing(1.001) == pytest.approx(1 / 3, abs=1e-3)
    assert b.demagnetizing(.999) == pytest.approx(1 / 3, abs=1e-3)
