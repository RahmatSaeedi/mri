"""Second routes for chapter 13. A test never writes a file the book prints."""
import math

import numpy as np
import pytest

from ch13 import kspace as ks


def test_k_by_hand():
    # 10 mT/m for 1 ms: 42.577e6 * 0.01 * 0.001 = 425.77 turns per metre, one turn in 2.349 mm
    k = ks.k_path(np.full(100, 0.01), 1e-5)[-1]
    assert k == pytest.approx(425.77, abs=0.01)
    assert 1e3 / k == pytest.approx(2.349, abs=1e-3)


def test_sign_against_the_bloch_equation():
    # Runge-Kutta on dM/dt = gamma M x B, B = G x along z: a point at +x must turn clockwise
    g, x, t, n = 5e-3, 0.01, 2e-4, 2000
    m, h = np.array([1.0, 0, 0]), 2e-4 / 2000
    b = np.array([0, 0, g * x])
    f = lambda v: 2 * math.pi * ks.GBAR * np.cross(v, b)
    for _ in range(n):
        a1 = f(m); a2 = f(m + h / 2 * a1); a3 = f(m + h / 2 * a2); a4 = f(m + h * a3)
        m = m + h / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
    k = ks.GBAR * g * t
    assert m[0] + 1j * m[1] == pytest.approx(np.exp(-2j * math.pi * k * x), abs=1e-6)
    assert m[1] < 0


def test_real_voltage_through_a_receiver_gives_the_formula():
    # no complex number before the receiver: cosines at a scaled-down carrier, slow factors kept in the derivative
    pts, amp = np.array([[0.02, 0], [-0.012, 0]]), np.array([1.0, 0.7])
    f0, g, fs = 2.0e5, 1e-3, 2.0e7
    t = np.arange(int(1.5e-3 * fs)) / fs
    flux = sum(a * np.cos(2 * math.pi * (f0 + ks.GBAR * g * x) * t) for a, (x, _) in zip(amp, pts))
    v = -np.gradient(flux, 1 / fs)
    base = v * 2 * np.exp(2j * math.pi * f0 * t)
    n = int(fs / f0) * 10                                     # average over ten periods
    smooth = np.convolve(base, np.ones(n) / n, "same")
    at = [int(ms * 1e-3 * fs) for ms in (0.4, 0.587, 0.9)]
    got = smooth[at] / (2j * math.pi * f0)                     # C = i w0 * (one tesla per ampere)
    want = ks.signal_by_formula(pts, amp, ks.GBAR * g * t[at], np.zeros(3))
    ratio = got / want
    assert np.allclose(abs(ratio), 1, atol=0.02)
    assert np.allclose(np.angle(ratio), 0, atol=0.02)


@pytest.mark.parametrize("flips", [(), (300,)])
def test_arrows_equal_formula_also_after_180(flips):
    rng = np.random.default_rng(1)
    pts = rng.uniform(-0.05, 0.05, (300, 2))
    amp = rng.random(300)
    dt = 5e-6
    gx = 3e-3 * np.sin(np.arange(600) / 40.0)
    gy = 2e-3 * np.cos(np.arange(600) / 70.0)
    direct = ks.signal_by_arrows(pts, amp, 0.0, gx, gy, dt, flips)
    k = ks.k_path(gx, dt, flips), ks.k_path(gy, dt, flips)
    assert np.max(abs(direct - ks.signal_by_formula(pts, amp, *k))) < 1e-9 * 300


def test_echo_needs_equal_areas():
    # same sign of the two lobes with a 180 pulse, opposite signs without it: |s| peaks where k = 0
    pts = np.c_[np.linspace(-0.05, 0.05, 101), np.zeros(101)]
    for first, flips in ((-1, ()), (1, (100,))):
        gx = np.r_[np.full(100, first * 5e-3), np.full(300, 5e-3)]
        s = abs(ks.signal_by_arrows(pts, np.ones(101), 0, gx, 0 * gx, 1e-5, flips))
        assert 101 + np.argmax(s[101:]) == 200
        assert s[200] == pytest.approx(101)


def test_a_180_pulse_also_mirrors_an_offset():
    s = ks.signal_by_arrows([(0, 0), (0, 0)], [1, 1], np.array([30.0, -20.0]), np.zeros(200), np.zeros(200), 1e-4, (100,))
    assert s[-1] == pytest.approx(2) and abs(s[100]) < 1e-9


def test_image_puts_the_tubes_where_they_are():
    kx, ky = np.meshgrid(ks.axis(), ks.axis())
    area = math.pi * ks.RADIUS ** 2
    for p in ks.PAIRS.values():
        im = ks.image(sum(ks.disc(kx, ky, a, b, ks.RADIUS) for a, b in p) * area)
        x = (np.arange(ks.N) - ks.N // 2) * ks.FOV / ks.N
        for a, b in p:
            assert im.real[np.argmin(abs(x - b)), np.argmin(abs(x - a))] == pytest.approx(1, abs=0.25)
        assert abs(im[np.argmin(abs(x - p[0][1])), np.argmin(abs(x + p[0][0]))]) < 0.05


def test_the_two_boxes_give_the_same_readings_on_both_axes():
    k, z = np.linspace(-250, 250, 201), np.zeros(201)
    a, b = (ks.signal_by_formula(ks.PAIRS[n], [1, 1], k, z) for n in "AB")
    c, d = (ks.signal_by_formula(ks.PAIRS[n], [1, 1], z, k) for n in "AB")
    assert np.allclose(a, b) and np.allclose(c, d)
    both = [ks.signal_by_formula(ks.PAIRS[n], [1, 1], [12.5], [12.5])[0].real for n in "AB"]
    assert both == pytest.approx([-2, 2])


def test_disc_transform_against_a_sum_over_points():
    n = 400
    u = (np.arange(n) + 0.5) / n * 2 - 1
    x, y = np.meshgrid(u, u)
    inside = x * x + y * y < 1
    p = np.c_[x[inside] * 0.004 + 0.02, y[inside] * 0.004 - 0.01]
    s = ks.signal_by_formula(p, np.full(len(p), 1 / len(p)), [90.0], [-55.0])[0]
    assert s == pytest.approx(complex(ks.disc(np.array(90.0), np.array(-55.0), 0.02, -0.01, 0.004)), abs=2e-3)


def test_design_by_hand():
    q = ks.design()
    assert q["g"] == pytest.approx(20000 / (42.577e6 * 0.128), rel=1e-4)
    assert q["kmax"] == 250 and q["tread"] == pytest.approx(3.2e-3)


def test_trapezoid_has_the_area_and_keeps_the_limits():
    for area in (1e-6, 5.872e-6, 2e-5):
        d, p, r, f = ks.trapezoid(area, 10e-3, 30.0)
        assert p * (r + f) == pytest.approx(area) and p <= 10e-3 * (1 + 1e-12) and p / r <= 30 * (1 + 1e-9)
        assert d == pytest.approx(2 * r + f)


def test_zigzag_by_hand():
    line, spacing, total = ks.epi(500, 64, 10e-3, 30.0)
    assert line * 1e3 == pytest.approx(500 / 425.77, abs=1e-3)
    assert spacing - line == pytest.approx(2 / 3 * 1e-3)
    best = min(np.linspace(5e-3, 45e-3, 4001), key=lambda g: ks.epi(64 / 0.224, 64, g, 200.0)[1])
    assert best == pytest.approx(math.sqrt(64 / 0.224 / ks.GBAR * 100), rel=1e-3)


def test_offset_shifts_the_image_along_the_readout():
    # 100 Hz above the reference, positive readout gradient: the point appears at larger x
    g = ks.design()["g"]
    k = ks.axis()
    s = np.exp(-2j * np.pi * k * 0.01) * np.exp(-2j * np.pi * 100 * k / (ks.GBAR * g))
    x = np.linspace(-0.03, 0.03, 6001)
    im = abs(np.exp(2j * np.pi * np.outer(x, k)) @ s)
    assert x[np.argmax(im)] == pytest.approx(0.01 + 100 / (ks.GBAR * g), abs=1.5e-5)


def test_concomitant_from_the_length_of_the_field():
    b0, bt = 0.05, 0.5e-3
    assert ks.concomitant(10e-3, 0.05, b0) == pytest.approx(ks.GBAR * (math.hypot(b0, bt) - b0), rel=1e-3)


def test_symmetry_repeats_noise():
    # 40 measured rows (-32 ... 7), 24 repeated: Monte Carlo of the real image against all 64 rows
    rng = np.random.default_rng(5)
    a = b = 0.0
    for _ in range(300):
        z = rng.normal(size=(64, 64)) + 1j * rng.normal(size=(64, 64))
        p = z.copy()
        p[40:] = np.nan
        a += np.var(ks.image(z).real)
        b += np.var(ks.image(ks.fill_by_symmetry(p)).real)
    assert math.sqrt(a / b) == pytest.approx(ks.snr_after_filling(64, 24), abs=0.005)
    assert ks.snr_after_filling(64, 24) == pytest.approx(0.756, abs=5e-4)


def test_33_rows_are_enough_and_32_are_not():
    kx, ky = np.meshgrid(ks.axis(), ks.axis())
    im = ks.image(ks.phantom_data(kx, ky)).real
    d = np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(im))) * ks.FOV ** 2 / im.size
    p = d.copy()
    p[33:] = np.nan                                    # rows -32 ... 0 measured
    assert np.allclose(ks.image(ks.fill_by_symmetry(p)), im)
    q = d.copy()
    q[:32] = np.nan                                    # rows 0 ... 31 measured: row -32 has no mirror row
    assert not np.allclose(ks.image(ks.fill_by_symmetry(q)), im, atol=1e-4)


def test_inverse_sum_written_out():
    # the sum over all measured points, without an FFT
    kx, ky = np.meshgrid(ks.axis(), ks.axis())
    d = ks.phantom_data(kx, ky)
    x, y = 0.022, 0.016
    direct = np.sum(d * np.exp(2j * np.pi * (kx * x + ky * y))) / ks.FOV ** 2
    i, j = round(x / 0.002) + 32, round(y / 0.002) + 32
    assert direct == pytest.approx(ks.image(d)[j, i])


def test_axis_of_the_180_pulse_only_adds_a_common_phase():
    k, xs = 12.5, np.array([-0.02, 0.003, 0.011])
    for theta in (0.0, math.pi / 2, 0.7):
        m = np.array([rotate_180(np.exp(-2j * math.pi * k * x), theta) for x in xs])
        assert np.allclose(m, np.exp(2j * math.pi * k * xs) * np.exp(2j * theta))


def rotate_180(m, theta):
    """Rodrigues rotation by 180 degrees about an axis at angle theta in the transverse plane."""
    a, v = np.array([math.cos(theta), math.sin(theta), 0]), np.array([m.real, m.imag, 0])
    w = 2 * a * np.dot(a, v) - v
    return w[0] + 1j * w[1]


def test_path_times():
    v = ks.GBAR * 0.01
    disc = math.pi * 250 ** 2 * 0.128
    assert [round(t * 1e3) for t in (32000 / v, 32000 / v / 2 ** .5, disc / v / 2 ** .5, disc / v / 8 ** .5)] == [75, 53, 42, 21]
    assert ks.epi(500, 64, 30e-3, 200.0)[2] * 1e3 == pytest.approx(64 * 0.3914 + 63 * 0.3, abs=0.02)
