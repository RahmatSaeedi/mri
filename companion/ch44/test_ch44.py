"""Second routes for chapter 44. A test never writes a file the book prints."""
import math

import numpy as np
import pytest
from scipy.integrate import quad
from scipy.special import jv

from ch44 import recon as rc


def test_four_numbers_by_hand():
    # one point one pixel to the right: s(k) = exp(-i 2 pi k/4) = -1, i, 1, -i for k = -2 ... 1
    s = np.array([-1, 1j, 1, -1j])
    assert np.allclose(np.fft.ifft(s), [0, -1, 0, 0])
    assert np.allclose(np.fft.fftshift(np.fft.ifft(np.fft.ifftshift(s))), [0, 0, 0, 1])


def test_picture_from_lines_is_the_plain_sum():
    kx, ky, d = rc.line_file()
    im = rc.crop(rc.picture_from_lines(d, rc.DK / 2, rc.DK))
    for j, i in ((40, 22), (32, 32), (10, 50)):
        plain = np.sum(d * np.exp(2j * np.pi * (kx * rc.X[j, i] + ky * rc.Y[j, i]))) * rc.DK ** 2 / 2
        assert im[j, i] == pytest.approx(plain, abs=1e-12)


def test_phantom_against_numerical_integration():
    # one disc, centre value: integral over the disc of exp(-i 2 pi k x)
    r, k = .012, 40.0
    num = quad(lambda x: 2 * math.sqrt(r * r - x * x) * math.cos(2 * math.pi * k * x), -r, r)[0]
    assert math.pi * r * r * rc.disc(np.array(k), np.array(0.), 0, 0, r) == pytest.approx(num, rel=1e-6)


def test_kernel_transform_by_quadrature():
    for w, a in ((4, 2), (3, 1.25)):
        b = rc.bessel_shape(w, a)
        for x in (0, .1, .25, .7, 1.3):
            num = quad(lambda u: float(rc.kernel(np.array(u), w, b)) * math.cos(2 * math.pi * u * x), -w / 2, w / 2, limit=200)[0]
            assert rc.kernel_transform(np.array(x), w, b) == pytest.approx(num, rel=1e-6, abs=1e-6)


def test_ring_weights_from_a_voronoi_like_count():
    # throw points in the circle; the share nearest to a ring of samples is the ring's area
    qx, qy, w = rc.spokes(centre=1 / 4)
    h = 2 * rc.KMAX / rc.NR
    rng = np.random.default_rng(1)
    r = (rc.KMAX) * np.sqrt(rng.random(400000))
    m = 20
    share = np.mean(abs(r - m * h) < h / 2) * math.pi * rc.KMAX ** 2
    ring = 2 * rc.SPOKES * w[0, rc.NR // 2 + m]
    assert share == pytest.approx(ring, rel=.03)


def test_centre_weight_one_sixth():
    # integral of a gaussian over the plane from rings of step h, true value 1
    def miss(h, centre):
        rings = sum(2 * math.pi * (m * h) * h * math.exp(-math.pi * (m * h) ** 2) for m in range(1, 60))
        return rings + centre * math.pi * h * h - 1
    # half the step: the area rule improves 4 times (second order), the centre 1/6 improves 16 times
    assert miss(.2, 1 / 4) / miss(.1, 1 / 4) == pytest.approx(4, rel=.1)
    assert miss(.2, 1 / 6) / miss(.1, 1 / 6) == pytest.approx(16, rel=.1)
    assert miss(.2, 1 / 4) == pytest.approx(math.pi * .04 / 12, rel=.05)


def test_streaks_begin_where_the_bessel_series_says():
    # one ring of samples, 2 Ns points: J0 + 2 J_2Ns(z) cos(...) + ...
    ns, k = 25, 200.0
    phi = np.arange(2 * ns) * np.pi / ns
    for r, a in ((.02, .3), (.045, .3), (.06, 1.1)):
        ring = np.mean(np.exp(2j * np.pi * k * r * np.cos(phi - a)))
        z = 2 * np.pi * k * r
        series = jv(0, z) + sum(2 * (-1) ** (ns * p) * jv(2 * ns * p, z) * math.cos(2 * ns * p * a) for p in (1, 2, 3))
        assert ring == pytest.approx(series, abs=1e-9)
    assert abs(jv(50, 2 * np.pi * rc.KMAX * .9 * rc.clean_radius(25))) < .02
    assert max(abs(jv(50, 2 * np.pi * rc.KMAX * t * rc.clean_radius(25))) for t in np.linspace(1, 1.2, 30)) > .1


def test_gridding_of_one_sample_far_from_the_centre():
    d = np.array([1.0 + 0j])
    kx, ky = np.array([101.3]), np.array([-37.7])
    want = np.exp(2j * np.pi * (kx * rc.X + ky * rc.Y))
    assert np.max(abs(rc.gridding(d, kx, ky) - want)) < 4 * rc.folding(4, 2, rc.bessel_shape(4, 2))


def test_adjoint_pair():
    rng = np.random.default_rng(2)
    qx, qy, _ = rc.spokes(9)
    p = rng.standard_normal((64, 64)) + 1j * rng.standard_normal((64, 64))
    q = rng.standard_normal(qx.shape) + 1j * rng.standard_normal(qx.shape)
    a, b = np.vdot(rc.sampling(p, qx, qy), q), np.vdot(p, rc.gridding(q, qx, qy, width=6))
    assert abs(a - b) / abs(a) < 1e-12


def test_noise_of_the_line_picture():
    rng = np.random.default_rng(3)
    s = rc.noise_sigma()
    im = [rc.crop(rc.picture_from_lines(s * (rng.standard_normal((64, 128)) + 1j * rng.standard_normal((64, 128))),
                                        rc.DK / 2, rc.DK)).real for _ in range(30)]
    assert np.std(im) == pytest.approx(rc.NOISE_PICTURE, rel=.02)


def test_two_pixels_adjoint_and_solution():
    a = np.exp(-2j * np.pi * np.outer([0, 1 / 3], [0, 1]))
    s = a @ np.array([3, 1])
    assert abs((a.conj().T @ s)[1] / (a.conj().T @ s)[0]) == pytest.approx(2.179 / 3.279, abs=1e-3)
    assert np.allclose(np.linalg.solve(a, s), [3, 1])


def test_noise_of_the_ratio_from_repeated_files():
    kx, ky, _ = rc.line_file()
    qx, qy, w = rc.spokes()
    exact = rc.ratio_error(kx, ky, np.full(kx.shape, rc.DK ** 2 / 2)), rc.ratio_error(qx, qy, w)
    assert exact == pytest.approx((.0083, .0034), abs=1e-4)
    many = rc.repeated_ratios(200, seed=5).std(axis=0, ddof=1)
    assert many == pytest.approx(exact, rel=.2)
    # the shortcut "independent pixels" is right for the lines and wrong for the spokes
    pixel = rc.noise_sigma() * math.sqrt(np.sum(w ** 2))
    short = pixel * math.sqrt(1 / rc.ROI_BIG.sum() + 1.5 ** 2 / rc.ROI_WATER.sum())
    assert short > 1.6 * exact[1]


def test_raw_files_give_the_answer():
    kx, ky, d = rc.read_file("file1_lines.csv")
    qx, qy, e = rc.read_file("file2_spokes.csv")
    assert kx[0, 0] == ky[0, 0] == -250 and kx[1, 0] == -250
    assert math.hypot(qx[7, 0], qy[7, 0]) == pytest.approx(250, abs=1e-3)
    h = 250 / 64
    w = np.pi * np.hypot(qx, qy) * h / 101
    w[:, 64] = np.pi * h * h / 6 / 101
    assert rc.ratios(rc.crop(rc.picture_from_lines(d, h, 2 * h)))[0] == pytest.approx(1.496, abs=1e-3)
    assert rc.ratios(rc.gridding(e * w, qx, qy))[0] == pytest.approx(1.509, abs=1e-3)


def test_lines_do_not_separate_tubes_that_lie_along_the_readout():
    def values(nx, ny):
        kx, ky = np.meshgrid(rc.centred(128 * nx) * rc.DK / 2, rc.centred(64 * ny) * rc.DK)
        return rc.at_points(rc.signal(kx, ky), kx, ky, [0, .00125], [-.03, -.03]).real
    assert values(1, 2)[0] > values(1, 2)[1]
    assert values(2, 1)[0] < values(2, 1)[1] / 2
