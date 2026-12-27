"""Chapter 40: every result by a second route."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import desk as d  # noqa: E402


def test_levels_by_hand():
    assert abs(d.volts(10) - 1.0) < 1e-12 and abs(d.volts(0) - 0.31623) < 1e-5
    assert abs(d.volts(-2) * 2 - 0.5) < 0.005                      # the maker writes 0.5 Vpp and -2 dBm
    assert abs(d.dbm(d.volts(-8.8)) + 8.8) < 1e-12


def test_load_divider_by_node_equation():
    for s in (3, 13, 50):
        for r in (25, 50, 100, 1e6):
            v = d.at_load(0.23, r, s)
            assert abs((0.23 - v) / s - v / r) < 1e-12             # same current in source and load


def ladder(emf, load, source):
    """The attenuator again, by series and parallel resistors instead of node equations."""
    shunt, series = 50 * 11 / 9, 50 * 99 / 20
    end = 1 / (1 / shunt + 1 / load)
    seen = 1 / (1 / shunt + 1 / (series + end))
    first = emf * seen / (source + seen)
    return first, first * end / (series + end)


def test_open_end_doubles_whatever_drives_it():
    for s in (1e-9, 3, 13, 13j, 50):
        for load in (50, 1e6):
            assert np.allclose(d.pad(0.23, load, s), ladder(0.23, load, s), rtol=1e-6)
        assert 1.98 <= round(d.open_ratio(s)[1], 3) <= 2.0
    assert abs(d.open_ratio(50)[0] - 2) < 1e-3 and d.open_ratio(13)[0] < 1.27 and d.open_ratio(13j)[0] < 1.04


def test_wrong_level_gives_half_angle():
    v = d.volts(10 * math.log10(660) - d.AMP_GAIN)
    halved = d.pad(v / d.at_load(1, 50, 13), 50, 13)[0] / 2        # the factor was halved
    p = 0.66 * (halved / v) ** 2
    assert abs(p - 0.165) < 1e-6
    assert abs(math.sqrt(p / 0.66) * 90 - 45) < 1e-9


def test_gain_range_by_adding_noise():
    """Both ends found again by simulation of variances, not by the formula."""
    for fs, snr, rate in d.BOARDS.values():
        lo, hi = d.gain_range(fs, snr, rate)
        chain = 10 ** ((d.NOISE + lo) / 10)
        conv = 10 ** ((fs - snr) / 10) * d.BAND / (rate / 2)
        assert abs(math.sqrt(chain / (chain + conv)) - 0.95) < 1e-9
        assert abs(d.S_MAX + hi + 3 - fs) < 1e-9
        assert abs(d.snr_kept(lo, fs, snr, rate) - 0.95) < 1e-9
    lo, hi = d.gain_range(*d.BOARDS["14"])
    assert abs(lo - 51.5) < 0.1 and abs(hi - 68.4) < 0.05          # chapter 36
    assert d.gain_range(*d.BOARDS["16"])[1] < 60 < hi              # the finer board overflows with the same cable


def test_step_by_rounding_all_lines():
    """Round every phase-encoding current for real and look at the worst phase at the edge."""
    for bits in (8, 10, 12):
        step = 2 * d.CURRENT / 2**bits
        k = np.linspace(-1, 1, 4001) * d.N / 2 / d.FOV
        t = d.N / 2 / d.FOV / d.GBAR / d.G_MAX
        i = k / (d.GBAR * t * d.EFF)
        err = np.round(i / step) * step - i
        worst = np.max(np.abs(2 * np.pi * d.GBAR * err * d.EFF * t * d.FOV / 2))
        assert abs(worst / d.edge_phase(bits) - 1) < 0.02


def test_long_log_against_exact_rounding():
    z = d.loop_log(d.F_BENCH, noise=0)
    want = -2 * np.pi * d.drift(d.F_BENCH) * d.TR * np.arange(len(z))
    assert np.max(np.abs(np.angle(z * np.exp(-1j * want)))) < 1e-6
    assert abs(d.drift(d.F_BENCH)) <= 125e6 / 2**33 + 1e-6
    assert d.drift(d.F_BENCH, 32, 32) == 0
    assert np.ptp(np.unwrap(np.angle(d.loop_log(d.F_BENCH, send_bits=32, receive_bits=32)))) < 0.03


def test_two_averages():
    z = d.loop_log(d.F_BENCH, noise=0)
    kept = abs(np.mean((z[:64] + z[64:]) / 2 / z[:64]))
    assert abs(kept - 0.541) < 1e-3


def test_table_of_faults():
    assert not d.seen("level")["loop"] and d.seen("level")["scope"]
    assert not d.seen("beat")["loop"] and d.seen("beat")["long"]
    for f in d.FAULTS:
        assert any(d.seen(f).values())
    tests = list(d.readings(d.SOUND))
    for t in tests:                                                # no test alone finds all
        assert not all(d.seen(f)[t] for f in d.FAULTS)


def test_overflow_against_numpy():
    for x in (0.3, 1.0, 1.2, 1.4, -0.7):
        raw = np.array([round(32767 * x) & 0xFFFF], dtype=np.uint16).view(np.int16)[0]
        assert abs(raw / 32767 - d.sent(x)) < 1e-12


def test_story_with_the_attenuator():
    """Right console: asked v, shown 2 v. Halved: shown v, connector carries v / 2. Within 1 % for 0 to 50 ohm."""
    v = d.volts(10 * math.log10(660) - d.AMP_GAIN)
    for s in (1e-9, 13, 50):
        e = v / d.at_load(1, 50, s)
        assert abs(ladder(e, 1e6, s)[1] * 10 / (2 * v) - 1) < 0.0101
        assert abs(ladder(e / 2, 1e6, s)[1] * 10 / v - 1) < 0.0101
        assert abs(ladder(e / 2, 50, s)[0] / (v / 2) - 1) < 1e-9


def test_limits_of_the_slow_outputs():
    i = d.OFFSET_LIMIT / 10 * d.CURRENT                            # offset that turns the edge by 0.1 rad in 6 ms
    assert abs(2 * math.pi * d.GBAR * i * d.EFF * 6e-3 * d.FOV / 2 - 0.1) < 1e-12
    assert abs(d.FIRST + d.SAMPLE - 210e-6) < 1e-7
    for f in ("axes", "gscale", "gtime", "offset", "gate"):
        assert [t for t, x in d.seen(f).items() if x] == ["slow"]


def test_flattened_output_is_no_overflow():
    x = np.array([.2, .4, .6, .8, 1.0])
    y = d.flat(x)
    assert np.all(np.diff(y) > 0) and np.allclose(y[:3], x[:3], atol=.003) and y[-1] < .8


def test_examples_and_exercises():
    lo, hi = d.gain_range(*d.BOARDS["14"], signal=-50, noise=-125)
    assert abs(lo - 46.8) < .1 and abs(hi - 57) < 1e-9
    lo, hi = d.gain_range(*d.BOARDS["16"], signal=-50, noise=-125)
    assert abs(lo - 21) < .1 and abs(hi - 45) < 1e-9
    assert d.gain_range(-2, 56.8, 122.88e6, signal=-50, noise=-125)[0] > 40
    assert abs(d.volts(-7) - .141) < 1e-3 and abs(d.volts(-2.8) - .229) < 1e-3
    assert abs(d.volts(10 * math.log10(270) - 37) - .0734) < 2e-4
    assert abs(d.sent(1.5) + .5) < 1e-3 and abs(d.sent(-1.1) - .9) < 1e-3
    assert abs(.1 / (2 * math.pi * 3.2e-3) / 2.129 - 2.34) < .01                    # ppm
    # 256 lines, 12 bits, computed with another field of view: the same number
    big = d.edge_phase(12, area=128 / .2 / d.GBAR) * .2 / d.FOV
    assert abs(big - math.pi * 256 * (30 / 4096 * d.EFF) / (4 * d.G_MAX)) < 1e-12 and abs(big - .1046) < 2e-4
    assert abs(2 * math.pi * 125e6 / 2**41 * 600 - .214) < .001
    extra = 10 ** .5 - 1                                                            # chain over converter, noise +5 dB
    assert abs(1 / math.sqrt(1 + 1 / extra) - .827) < 1e-3
    assert abs(10 * math.log10(1 + 10 ** ((d.NOISE + 60 + 87.96) / 10)) - 18.3) < .1
