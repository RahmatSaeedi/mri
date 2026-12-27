"""Checks of receiver.py by other routes."""
import math

import numpy as np
import pytest

from ch36 import receiver as r


def test_levels_by_hand():
    assert r.volts(10) * 2 * math.sqrt(2) == pytest.approx(2.0, rel=1e-3)          # +10 dBm is 2 V peak to peak on 50 ohm
    assert r.thermal(200e3) == pytest.approx(-174 + 53.0, abs=.1)
    assert r.S_CLIN - r.N_CLIN == pytest.approx(103.1, abs=.1)


def test_bench_signal_from_the_voltage():
    """Emf by reciprocity in a coil of known resistance: V = w M vol B1/I, power V^2 / 8R (peak)."""
    eta = r.read("ch33", "bench_b1_per_root_watt")                                 # T per root watt, rotating part
    res = 3.7                                                                      # any resistance: it must drop out
    b1_per_ampere = 2 * eta * math.sqrt(res / 2)                                   # 1 A peak: P = R/2; linear field is twice the rotating part
    emf = 2 * math.pi * r.F_BENCH * r.read("ch11", "magnetization_water_bench_room") * 1e-3 * b1_per_ampere
    assert r.db(emf**2 / 8 / res / 1e-3) == pytest.approx(r.bench_signal(), abs=.01)


@pytest.mark.parametrize("sigma", [.2, .5, 1.25])
def test_rounding_series_against_readings(sigma):
    rng = np.random.default_rng(5)
    for x in (.1, .3, .45):
        reads = np.round(x + sigma * rng.normal(size=400_000))
        assert reads.mean() == pytest.approx(r.mean_reading(x, sigma), abs=6 * reads.std() / 400_000**.5 + 1e-4)
    if sigma >= .5:
        assert reads.var() == pytest.approx(sigma**2 + 1 / 12, rel=.03)            # at 0.5 step the rest of the series is up to 2.4 %


def test_ideal_converter_counted():
    n = 2**16
    x = 2047.5 * np.sin(2 * np.pi * 12345 * np.arange(n) / n + .3)
    e = np.round(x) - x
    assert 10 * math.log10(np.mean(x**2) / np.mean(e**2)) == pytest.approx(r.snr_ideal(12), abs=.15)
    assert r.enob(r.snr_ideal(14)) == pytest.approx(14)


def test_process_gain_by_filtering():
    rng = np.random.default_rng(2)
    n, keep = 2**18, 1 / 32                                                        # complex band kept / rate
    x = rng.normal(size=n) * 2 * np.exp(2j * np.pi * .137 * np.arange(n))
    spec = np.fft.fft(x) / n
    f = np.fft.fftfreq(n)
    inside = np.sum(np.abs(spec[np.abs(f) < keep / 2]) ** 2)
    # a real carrier of amplitude a has power a^2/2 before and a^2 after: gain in SNR = (a^2/inside)/(a^2/2/1)
    assert 10 * math.log10(2 / inside) == pytest.approx(r.process_gain(1, keep), abs=.15)


def test_gain_window():
    """At the lower end the SNR falls by exactly the allowed share; the upper end lies 3 dB below full scale."""
    lo, hi = r.gain_window(-60, -130, r.BOARD, 125e6, 20e3)
    assert r.snr_kept(lo, -130, r.BOARD, 125e6, 20e3) == pytest.approx(.95, abs=1e-9)
    assert -60 + hi == pytest.approx(7)
    # brute force: coil noise and converter noise as random numbers
    rng = np.random.default_rng(4)
    c, a = 1.0, 10 ** (-r.margin() / 20)
    both = c * rng.normal(size=10**6) + a * rng.normal(size=10**6)
    assert c / both.std() == pytest.approx(.95, abs=.003)


def test_zones_by_sampling():
    for f, fs in ((127.732e6, 100e6), (127.732e6, 50e6), (127.732e6, 125e6)):
        n = np.arange(2**14)
        s = np.abs(np.fft.rfft(np.cos(2 * np.pi * f / fs * n) * np.hanning(len(n))))
        assert s.argmax() * fs / 2**14 == pytest.approx(r.alias(f, fs)[0], abs=fs / 2**14)
        for g in r.neighbours(f, fs):
            assert r.alias(g, fs)[0] == pytest.approx(r.alias(f, fs)[0], abs=1)


def test_jitter_counted():
    rng = np.random.default_rng(6)
    f, sig, t = 127.7e6, 20e-12, np.arange(200_000) / 100e6
    e = np.sin(2 * np.pi * f * (t + sig * rng.normal(size=t.size))) - np.sin(2 * np.pi * f * t)
    assert -10 * math.log10(np.mean(e**2) / .5) == pytest.approx(r.jitter_snr(f, sig), abs=.1)


def test_cic_is_repeated_moving_average():
    x = np.random.default_rng(7).integers(-8000, 8000, 5000).astype(float)
    y = r.down_convert(x, 0, 25, np.array([1.0]), r2=1)
    z = 2 * x
    for _ in range(r.CIC_N):
        z = np.convolve(z, np.ones(25) / 25)[:len(z)]
    assert np.allclose(y.real, z[24::25], atol=1e-6)
    f = .3
    box = abs(np.exp(-2j * np.pi * f / 25 * np.arange(25)).mean()) ** r.CIC_N
    assert r.cic_response(f, r=25) == pytest.approx(box)


def test_register_length_is_needed():
    assert r.word_length(14, r.R1_BENCH) == 52 and r.word_length(16, r.R1_CLIN) == 39


def test_echo_comes_back():
    clock, z, delay = r.simulate(noise_on=False, noise_steps=0)
    use = np.abs(clock - delay) < 1.6e-3
    assert np.abs(z - r.profile_signal(clock - delay))[use].max() < 3e-4
    assert np.abs(z - r.profile_signal(clock))[use].max() > .5                     # delay forgotten


def test_noise_of_the_echo():
    clock, z, delay = r.simulate()
    clean = r.simulate(noise_on=False, noise_steps=0)[1]
    got = np.sqrt(np.mean(np.abs(z - clean)[30:] ** 2))
    h = r.fir_taps(r.R1_BENCH)
    f = np.linspace(-.5, .5, 4001)
    resp = np.abs(np.exp(-2j * np.pi * np.outer(f, np.arange(len(h)))) @ h) * r.cic_response(f)
    want = 2 * math.sqrt(1.25**2 + 1 / 12) / 5000 * math.sqrt(np.mean(resp**2) / r.R1_BENCH)
    assert got == pytest.approx(want, rel=.25)


def test_group_delay_of_a_slow_envelope():
    """A slow Gaussian through the chain: its centre moves by the calculated delay."""
    fs, r1 = 100e6, 50
    t = np.arange(400_000) / fs
    env = np.exp(-(((t - 2e-3) / 3e-4) ** 2)) * 8000
    z = np.abs(r.down_convert(np.round(env), 0, r1, r.fir_taps(r1)))
    clock = (r1 - 1 + r1 * 5 * np.arange(len(z))) / fs
    assert np.sum(clock * z) / z.sum() - 2e-3 == pytest.approx(sum(r.delay_seconds(fs, r1)), abs=2e-8)


def test_ball_by_summation():
    x = np.linspace(-r.RADIUS, r.RADIUS, 40001)
    area = np.pi * (r.RADIUS**2 - x**2)
    for k in (3.0, 11.0, 47.0):
        s = np.trapezoid(area * np.cos(2 * np.pi * k * x), x) / np.trapezoid(area, x)
        assert r.ball(k) == pytest.approx(s, abs=1e-6)


def test_field_of_the_loop_by_its_wire():
    """Elliptic integrals against the sum over 720 straight pieces of the wire."""
    ph = (np.arange(720) + .5) * 2 * np.pi / 720
    wire = np.stack([np.full(720, r.HEIGHT), r.LOOP * np.cos(ph), r.LOOP * np.sin(ph)], 1)
    dl = np.stack([np.zeros(720), -np.sin(ph), np.cos(ph)], 1)
    want, got = [], []
    for p in ((0, 0, 0), (.05, .03, -.02), (.08, 0, .03), (-.04, -.06, .01)):
        d = np.array(p) - wire
        b = np.sum(np.cross(dl, d) / np.linalg.norm(d, axis=1)[:, None] ** 3, axis=0)
        want.append(b[0] - 1j * b[1])
        got.append(complex(r.loop_field(*map(np.float64, p))))
    assert np.allclose(np.array(got) / got[0], np.array(want) / want[0], rtol=1e-4)


def test_echoes_of_the_loop_by_direct_sum():
    """Points of another, finer lattice and the Fourier sum written out, against the program."""
    f, power = r.loop_kspace(128)
    q = (np.arange(170) + .5) / 85 * r.RADIUS - r.RADIUS
    x = np.stack(np.meshgrid(q, q, q), -1).reshape(-1, 3)
    x = x[np.sum(x**2, 1) < r.RADIUS**2]
    b = r.loop_field(*x.T)
    for k in ((0, 0, 1), (0, 1, 0), (0, 3, 2), (0, 0, 4), (2, 0, 3)):
        want = abs(np.sum(b * np.exp(-2j * np.pi * x @ np.array(k) / r.FOV)) / b.sum())
        assert f[k] == pytest.approx(want, abs=.003)
    assert power == pytest.approx(np.mean(abs(b) ** 2) / abs(b.mean()) ** 2 / (4 / 3 * np.pi * (r.RADIUS / r.FOV) ** 3 * r.LINES**3), rel=.04)


def test_second_gain_does_not_overload():
    rad, peaks = r.loop_lines(r.loop_kspace(128)[0])
    outside = 20 * math.log10(r.loop_echo(rad, peaks, r.NEAR))
    assert outside + max(r.STEP14, r.STEP16) < -5
    assert r.two_gain_loss(r.STEP14, r.NEAR, r.LTC2145) >= .95 and r.two_gain_loss(r.STEP16, r.NEAR, r.AD9656) >= .95
    assert all(20 * math.log10(p.max()) < r.HEAD for p in peaks)                   # a neighbouring line may exceed the centre a little


def test_coarser_rounding_counted():
    """Two nominal bits fewer: the same analogue noise, steps four times as large."""
    rng = np.random.default_rng(10)
    x0 = rng.uniform(-3000, 3000, 10**6)                                           # a signal that takes all values
    x = x0 + 1.25 * rng.normal(size=10**6)
    adc = dict(bits=14, snr=20 * math.log10(2**13 / math.sqrt(2) / (np.round(x) - x0).std()))
    coarse = 20 * math.log10(2**13 / math.sqrt(2) / (4 * np.round(x / 4) - x0).std())
    assert r.fewer_nominal_bits(adc, 2) == pytest.approx(coarse, abs=.1)


def test_two_definitions_of_the_range():
    """2 S0 over the noise of one channel against the ratio of powers, with random numbers."""
    z = np.random.default_rng(11).normal(size=(2, 10**6))
    s0 = 1000.0
    paper = 20 * math.log10(2 * s0 / z[0].std())
    here = 10 * math.log10(s0**2 / np.mean(z[0] ** 2 + z[1] ** 2))
    assert r.range_from_paper(paper) == pytest.approx(here, abs=.02)


def test_loss_with_the_whole_chain():
    """Preamplifier, cable, later amplifiers and converter together leave 95 % at the narrower limit."""
    f0, f1 = r.lin(r.PRE_NF), r.lin(r.CHAIN_NF)
    total = f1 + f0 * r.lin(-r.margin_with_chain())
    assert math.sqrt(f0 / total) == pytest.approx(.95, abs=1e-6)


def test_two_gains_by_random_noise():
    """Noise of the image = mean of the noise powers of all lines (Parseval)."""
    low, high = r.snr_kept(24.4, r.N_CLIN, r.LTC2145, 100e6, 2e5), r.snr_kept(24.4 + r.STEP14, r.N_CLIN, r.LTC2145, 100e6, 2e5)
    n = 256
    i = np.arange(-n // 2, n // 2)
    m = np.hypot(*np.meshgrid(i, i)) < r.NEAR
    rng = np.random.default_rng(8)
    k = rng.normal(size=(20, n, n)) * np.where(m, 1 / low, 1 / high)
    im = np.fft.fft2(k, norm="ortho")
    assert 1 / np.sqrt(np.mean(np.abs(im) ** 2)) == pytest.approx(r.two_gain_loss(r.STEP14, r.NEAR, r.LTC2145), abs=.004)


def test_clipping_by_integration():
    th = np.linspace(0, 2 * np.pi, 200_001)
    for q in (.7, 1.3, 2.0):
        a = 2 * np.trapezoid(np.clip(q * np.sin(th), -1, 1) * np.sin(th), th) / (2 * np.pi)
        assert float(r.clipped(q)) == pytest.approx(a, abs=1e-5)


def test_oscillator_lines():
    for p in (8, 10, 12):
        assert r.worst_line(p) == pytest.approx(-20 * math.log10(2**p * 2 / math.pi), abs=.1)


def test_two_channels_out_of_balance():
    """Q channel 1 % too strong and 1 degree off: a mirrored line of half the root sum of squares."""
    n = np.arange(4096)
    ph = 2 * np.pi * 100 / 4096 * n
    s = np.cos(ph) + 1.01j * np.sin(ph + math.radians(1))
    f = np.abs(np.fft.fft(s)) / 4096
    assert f[-100] == pytest.approx(math.hypot(.01, math.radians(1)) / 2, rel=.02)
    # phase cycling: 0 and 180 degrees, difference of two scans removes a constant offset, keeps the signal
    a, b = s + .05, -s + .05
    assert np.allclose((a - b) / 2, s)
