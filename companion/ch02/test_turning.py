"""Hand calculations and second routes. A test never writes a file the book prints."""
import cmath
import math

import pytest

from ch02 import turning as t


def test_the_offset_of_the_opening_by_hand():
    # (4.95 + 0.71 i)(3 - 4 i) / 25 = (17.69 - 17.67 i) / 25: 45 degrees clockwise
    z0, z2 = t.READINGS[0][1], t.READINGS[2][1]
    assert (z2 / z0) == pytest.approx((17.69 - 17.67j) / 25)
    assert t.offset(z0, z2, 0.5e-3) == pytest.approx(250, abs=0.5)
    # the third reading keeps one candidate of the three
    z1 = t.READINGS[1][1]
    left = [f for f in t.candidates(z0, z2, 0.5e-3)
            if abs(cmath.phase(z1 / z0 * cmath.exp(2j * math.pi * f * 0.1e-3))) < math.radians(3)]
    assert left == pytest.approx([250], abs=0.5)


def test_sense_is_the_one_of_chapter_11():
    # dM/dt = gamma M x B with B along +z: M on x goes to -y in a quarter turn
    assert t.lab(0.25, 1.0) == pytest.approx(-1j)
    from ch11 import nmr
    m = nmr.rotate((0.6, 0.8, 0.0), (0.0, 0.0, 1.0), 2 * math.pi * 0.1)
    assert t.lab(0.1, 1.0, 0.6 + 0.8j) == pytest.approx(complex(m[0], m[1]))


def test_derivative_of_the_turning_arrow():
    # by small differences: dM/dt = -i w0 M in the laboratory, -i (w0 - w) M' in the frame
    h, f0, f, u = 1e-7, 1000.0, 750.0, 3.1e-4
    d = (t.lab(u + h, f0) - t.lab(u - h, f0)) / (2 * h)
    assert d == pytest.approx(-2j * math.pi * f0 * t.lab(u, f0), rel=1e-6)
    g = lambda s: t.rotating(t.lab(s, f0), s, f)  # noqa: E731
    d = (g(u + h) - g(u - h)) / (2 * h)
    assert d == pytest.approx(-2j * math.pi * (f0 - f) * g(u), rel=1e-6)


def test_frame_by_projection_on_turning_axes():
    # without complex numbers: the frame's axes stand at -2 pi f t
    for u in (0.0, 1.3e-4, 7e-4):
        m = t.lab(u, 1000, 0.6 + 0.8j)
        assert complex(*t.by_axes((m.real, m.imag), u, 800)) == pytest.approx(t.rotating(m, u, 800))
    # a frame that turned the other way would not stop the arrow
    m = t.lab(2e-4, 1000)
    assert t.rotating(m, 2e-4, 1000) == pytest.approx(1)
    assert abs(t.rotating(m, 2e-4, -1000) - 1) > 0.5


def test_receiver_gives_the_same_sign():
    # real voltage, multiplied by exp(+i w_ref t) and averaged; agrees with ch11's receiver
    from ch11 import nmr
    z = t.demodulate(20250, 20000, 0.3, 0.5e-3, 4e-4)
    assert z == pytest.approx(nmr.demodulate(20250, 20000, 0.3, 0.5e-3, 4e-4), abs=1e-9)
    assert t.deg(z) == pytest.approx(-45 - math.degrees(0.3), abs=1)


def test_exponential_three_ways():
    for phi in (-2.0, 0.4, math.pi / 2):
        assert t.euler_series(phi, 30) == pytest.approx(complex(math.cos(phi), math.sin(phi)))
        assert t.small_steps(phi, 200000)[-1] == pytest.approx(complex(math.cos(phi), math.sin(phi)), abs=2e-5)
    assert abs(t.small_steps(1.0, 4)[-1] - cmath.exp(1j)) > 0.05          # few steps are not enough


def test_beat_and_fan():
    for u in (0.0, 4e-4, 1.1e-3):
        assert t.beat(0.8, 0.2, 434, u) == pytest.approx(abs(0.8 * t.lab(u, 0) + 0.2 * t.lab(u, -434)))
    assert abs(t.fan(1)) < 1e-9
    assert abs(t.fan(0.5)) == pytest.approx(2 / math.pi, rel=1e-4)


def test_coil_against_the_circuit_equation_in_time():
    # Q is only 13.4 here, so that the start-up dies out quickly
    f0 = t.GBAR * t.B0_BENCH
    cap = t.tuning_capacitor(f0, 10e-6)
    for f in (f0, 1.05 * f0):
        steady = t.ladder(f, 10.0, 10e-6, cap, cycles=60)
        assert steady == pytest.approx(1 / t.impedance(f, 10.0, 10e-6, cap), rel=1e-3)


def test_mirror_two_routes_and_the_estimate():
    for e, d in ((0.01, 1), (0.02, 2), (-0.03, 0.5)):
        exact = t.mirror(e, math.radians(d))
        assert t.mirror_by_projection(e, math.radians(d)) == pytest.approx(exact, rel=1e-9)
        assert exact == pytest.approx(0.5 * math.hypot(e, math.radians(d)), rel=0.02)
    assert t.mirror(0.0, 0.0) == 0


def test_residues():
    assert t.path_integral(lambda z: 1 / z, 0, 0.7) == pytest.approx(2j * math.pi, rel=1e-5)
    # 1/(z^2 + a^2), a = 2, round the pole at 2i only: 2 pi i / (2 i a) = pi / a
    assert t.path_integral(lambda z: 1 / (z * z + 4), 2j, 1) == pytest.approx(math.pi / 2, rel=1e-5)


def test_line_width_and_areas():
    assert t.line_by_sum(3, 0.1) == pytest.approx(t.line(3, 0.1), rel=1e-6)
    for t2 in (0.02, 0.1):
        assert 2 * t._half(t2) == pytest.approx(1 / (math.pi * t2), rel=1e-6)
        assert t._area(lambda f: t.line(f, t2).real, t2) == pytest.approx(0.5, rel=1e-4)
        # the squared spectrum has the same width but its area grows with T2
        assert t._area(lambda f: abs(t.line(f, t2)) ** 2, t2) == pytest.approx(t2 / 2, rel=1e-4)


def test_phase_map_fails_beyond_half_a_turn():
    dte = t.IMAGE_TE[1] - t.IMAGE_TE[0]
    got = lambda x: t.offset(t.pixel(x, t.IMAGE_TE[0]), t.pixel(x, t.IMAGE_TE[1]), dte)  # noqa: E731
    assert got(0.3) == pytest.approx(t.field_offset(0.3))                 # 232 Hz: the coil phase is gone
    assert got(0.9) == pytest.approx(t.field_offset(0.9) - 1 / dte)       # 832 Hz comes out as -168 Hz


def test_row_of_arrows_for_two_k():
    # k turns per metre over a sample of 10 or 5 cm: the sum by adding arrows, against |sin(pi m) / (pi m)|
    assert abs(t.fan(5 * 0.10)) == pytest.approx(2 / math.pi, rel=1e-4)
    assert abs(t.fan(10 * 0.10)) < 1e-9
    assert abs(t.fan(10 * 0.05)) == pytest.approx(2 / math.pi, rel=1e-4)
    assert abs(t.fan(0.5, 9)) == pytest.approx(0.640, abs=5e-4)          # the nine arrows of the figure
