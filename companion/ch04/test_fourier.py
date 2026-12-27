"""Hand calculations and second routes. A test never writes a file the book prints."""
import math

import numpy as np
import pytest

from ch04 import fourier as t

PI = math.pi


def test_answer_of_the_opening():
    # 180 + 1000 m = -320 + 1250 n has one solution between -2500 and 2500: m = n = 2
    assert t.common(t.candidates(180, 1000, 2500), t.candidates(-320, 1250, 2500)) == [2180]
    # second route: the two files themselves, built from the stream of 5000 values a second
    for keep, seen in ((5, 180), (4, -320)):
        s, dt = t.receiver_file(keep, water=0)
        f = np.arange(-.5 / dt, .5 / dt, 1.0)
        assert f[np.argmax(np.abs(t.spectrum(s, dt, f)))] == seen
        assert t.apparent(2180, 1 / dt) == seen


def test_sign_of_the_axis():
    # a Larmor frequency 120 Hz above the reference turns clockwise (Ch 2) and stands at -120 Hz
    from ch02 import turning
    dt = 1e-3
    s = np.array([turning.rotating(turning.lab(k * dt, 5120.0), k * dt, 5000.0) for k in range(200)])
    f = np.arange(-500, 500, 5.0)
    assert f[np.argmax(np.abs(t.spectrum(s, dt, f)))] == -120


def test_square_and_triangle():
    sq = lambda u: np.where(u < .5, 1.0, -1.0)  # noqa: E731
    for n in range(1, 8):
        assert t.coefficient(sq, n) == pytest.approx(t.square_coefficient(n), abs=1e-6)
    assert t.partial(np.array([.1, .25, .4]), 4001) == pytest.approx([1, 1, 1], abs=1e-3)
    assert t.partial(.5, 41) == pytest.approx(0, abs=1e-12)              # the mean of the two sides


def test_transform_rules_against_direct_sums():
    dt = 1e-6
    s = np.ones(1000)
    for f in (0.0, 300.0, 700.0, 1000.0):
        assert abs(t.spectrum(s, dt, f)[0]) == pytest.approx(1e-3 * abs(t.sinc(f * 1e-3)), abs=1e-8)
    # modulation: the spectrum moves; shift: only the phase changes
    tt = np.arange(1000) * dt
    assert t.spectrum(s * np.exp(2j * PI * 400 * tt), dt, 900)[0] == pytest.approx(t.spectrum(s, dt, 500)[0])
    late = np.concatenate([np.zeros(200), s])
    assert t.spectrum(late, dt, 700)[0] == pytest.approx(t.spectrum(s, dt, 700)[0] * np.exp(-2j * PI * 700 * 2e-4))
    # a real signal: S(-f) is the conjugate of S(f)
    r = np.random.default_rng(1).standard_normal(50)
    assert t.spectrum(r, dt, -4e4)[0] == pytest.approx(np.conj(t.spectrum(r, dt, 4e4)[0]))


def test_convolution_theorem():
    rng = np.random.default_rng(2)
    a, b = rng.standard_normal(20) + 1j * rng.standard_normal(20), rng.standard_normal(9)
    c = np.convolve(a, b)
    for f in (-.31, 0, .2):
        assert t.spectrum(c, 1, f)[0] == pytest.approx(t.spectrum(a, 1, f)[0] * t.spectrum(b, 1, f)[0])
    # through the DFT the convolution is circular; enough zeros make it the ordinary one
    ring = np.fft.ifft(np.fft.fft(a) * np.fft.fft(b, 20))
    assert abs(ring[0] - c[0]) > 1e-3
    assert ring[0] == pytest.approx(c[0] + c[20])
    assert np.allclose(np.fft.ifft(np.fft.fft(a, 28) * np.fft.fft(b, 28)), c)
    assert t.trapezoid(2000) * 1e3 == pytest.approx(1.2 * t.sinc(2.4) * t.sinc(.4), abs=1e-6)


def test_two_lines_by_direct_sum():
    gap, length = 7.24, 1 / 7.24
    n = 20000
    tt = (np.arange(n) + .5) / n * length
    s = np.exp(1j * PI * gap * tt) + np.exp(-1j * PI * gap * tt)
    for f in (0.0, 2.0, 3.62):
        direct = abs(np.sum(s * np.exp(-2j * PI * f * tt)) * length / n)
        assert t.two_lines(np.array([f]), length, gap)[0] == pytest.approx(direct, abs=1e-6)


def test_windows_and_ringing():
    # by a large FFT of the sampled window, independent of the formula for the PSF
    for name in ("rect", "hann", "hamming", "blackman"):
        w = t.window(name, (np.arange(256) - 127.5) / 256)
        p = np.abs(np.fft.fft(w, 256 * 200))
        p /= p[0]
        wide = 2 * np.argmax(p < .5) / 200
        full, zero, side, _ = t.window_facts(name)
        assert wide == pytest.approx(full, abs=.02)
        assert 20 * math.log10(p[zero * 200 + 5:256 * 100].max()) == pytest.approx(side, abs=.3)
    # the 9 per cent: sum of the series of a square wave (jump 2) against the sine integral
    top = t.partial(np.linspace(0, .01, 20001), 2001).max()
    assert (top - 1) / 2 == pytest.approx(t.si(PI) / PI - .5, abs=1e-4)
    assert t.edge(1.0, .5) == pytest.approx(1.0895, abs=1e-4)
    assert t.edge(.25, 2.0) == pytest.approx(1.0895, abs=1e-4)
    assert t.edge(1.0, .5) + t.edge(-1.0, .5) == pytest.approx(1)


def test_samples_know_the_folded_spectrum_only():
    # Poisson: dt * sum s(n dt) e^{-i 2 pi f n dt} = sum over m of S(f + m / dt), Gauss exp(-pi t^2)
    dt = .8
    n = np.arange(-40, 41)
    for f in (0.0, .3, .6):
        left = dt * np.sum(np.exp(-PI * (n * dt) ** 2) * np.exp(-2j * PI * f * n * dt))
        right = np.sum(np.exp(-PI * (f + n / dt) ** 2))
        assert left == pytest.approx(right)
    # two different signals with the same samples
    k = np.arange(50) * 1e-3
    assert np.allclose(np.exp(2j * PI * 180 * k), np.exp(2j * PI * 2180 * k))


def test_dft_and_fft():
    assert np.allclose(t.dft([1, 1j, -1, -1j]), [0, 4, 0, 0])
    assert np.allclose(t.dft([1, 1, 0, 0]), [2, 1 - 1j, 0, 1 + 1j])
    x = np.random.default_rng(3).standard_normal(64) + 0j
    assert np.allclose(t.fft(x), np.fft.fft(x))
    assert np.allclose(t.dft(x), np.fft.fft(x))
    assert np.sum(np.abs(np.fft.fft(x)) ** 2) / 64 == pytest.approx(np.sum(np.abs(x) ** 2))


def test_filter_before_discarding():
    h = t.lowpass(500, 81)
    assert abs(t.response(h, 0)[0]) == pytest.approx(1)
    assert np.abs(t.response(h, np.arange(600, 2501, 2))).max() < .007
    s, dt = t.receiver_file(5, h, water=0)
    assert np.abs(s[10:-10]).max() < 1e-3 * t.PICKUP_SIZE          # away from the two ends
    # the SAME 81 numbers at 1000 values a second cut at 100 Hz: the water goes too
    assert abs(t.response(h, 100, 1000.0)[0]) == pytest.approx(.5, abs=.001)
    assert abs(t.response(h, 120, 1000.0)[0]) < .01
    # all 5000 values show the line at its place; -2820 and 7180 Hz would stand there as well
    s, dt = t.receiver_file(1, water=0)
    f = np.arange(-2500, 2500, 5.0)
    assert f[np.argmax(np.abs(t.spectrum(s, dt, f)))] == 2180
    assert t.apparent(-2820, 5000) == t.apparent(7180, 5000) == 2180


def test_starting_phase():
    # record 1/gap: two peaks in phase (at +-0.69 gap), one in opposite phase; 1.5/gap: two for every phase
    p, _ = t.peaks(1, 1, 0)
    assert 7.24 * p == pytest.approx([-4.96, 4.96], abs=.1)
    assert len(t.peaks(1, 1, PI)[0]) == 1
    for q in t.PHASES:
        p, middle = t.peaks(1.5, 1, q)
        assert p == pytest.approx([-.5, .5], abs=.07) and middle < .8
        assert len(t.peaks(.512, 4, q, .15)[0]) == 2


def test_distance_from_the_water():
    near = min(abs(v + 120) for v in [*t.candidates(180, 1000, 2500), *t.candidates(-320, 1250, 2500)])
    assert near == 200 and t.ppm(near) == pytest.approx(94, abs=.1)


def test_exponential_and_lorentzian():
    a, dt = 2 * PI * 21.3, 1e-5
    tt = np.arange(-40000, 40001) * dt
    for f in (0, 10, 50):
        direct = np.sum(np.exp(-a * abs(tt)) * np.cos(2 * PI * f * tt)) * dt
        assert direct == pytest.approx(21.3 / PI / (21.3 ** 2 + f ** 2), rel=1e-4)


def test_band_pass_example():
    # real samples of a high carrier, 50 million a second: compare with the folded frequency
    f, rate = 127.732435e6, 50e6
    k = np.arange(400)
    a = np.cos(2 * PI * f * k / rate)
    b = np.cos(2 * PI * t.apparent(f, rate) * k / rate)
    assert np.allclose(a, b, atol=1e-6)
    lo, hi = f - .25e6, f + .25e6
    assert math.floor(2 * lo / rate) == math.floor(2 * hi / rate) == 5     # inside one half-rate zone
