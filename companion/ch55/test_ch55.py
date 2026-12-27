"""Chapter 55: every printed result by a second route, and the printed numbers against the finished chapters."""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import first as f  # noqa: E402
from bookdata import read  # noqa: E402


def test_expected_signal_by_hand():
    level, ratio = f.expected(0.25)
    assert abs(level - (-61.4 - 12.04)) < .02 and round(ratio) == 650
    volt = math.sqrt(2 * 50 * 10 ** (level / 10) * 1e-3)
    assert abs(volt * 1e6 - 67.3) < .1 and round(volt * 1000 / f.STEP) == 551
    assert round(f.expected(.001)[1], 1) == 2.6


def test_shared_values_used_in_the_text():
    assert read("ch36", "bench_largest_signal") == -61.4 and read("ch36", "bench_noise") == -129.7
    assert read("ch36", "bench_gain_total") == 60.0 and round(read("ch35", "first_clean_sample_bench") * 1e6) == 287
    assert read("ch52", "board_line_frequency") == 2126400.0 and read("ch26", "bench_magnet_time_constant") == 4470.0
    assert (read("ch26", "bench_magnet_field_centre_least"), read("ch26", "bench_magnet_field_centre_largest")) == (.0489, .0511)
    assert read("ch27", "bench_shimmed_homogeneity_20cm") == 660.0 and read("ch20", "bench_required_deviation") == 1600.0
    assert read("ch19", "bench_se_b1") == 19.57 and read("ch19", "bench_se_scan_time") == 24.0


def test_pulse_against_step_by_step_bloch():
    for b1, d in ((833.0, 0.0), (833.0, 3000.0), (500.0, -9000.0)):
        m = np.array([0.0, 0.0, 1.0])
        n = 6000
        dt = 3e-4 / n
        axis = 2 * math.pi * np.array([b1, 0, d])
        for _ in range(n):                                        # midpoint rule
            k = m + .5 * dt * np.cross(m, axis)
            m = m + dt * np.cross(k, axis)
        assert abs(math.hypot(m[0], m[1]) - abs(f.after_pulse(b1, 3e-4, d))) < 2e-3


def test_pulse_is_ninety_degrees():
    assert abs(360 * f.B1 * f.GBAR * f.T90 - 90) < .1


def test_coil_field_against_formula_on_the_axis():
    z = np.array([0, .02, .05])
    end = lambda s: s / np.sqrt(s**2 + .075**2)
    exact = (end(.075 - z) + end(.075 + z)) / (2 * end(.075))
    assert np.allclose(f.coil_field(np.zeros(3), z), exact, atol=3e-3)


def test_only_a_cut_or_the_frequency_makes_silence():
    x = f.faults()
    height = {k: s / n * f.PEAK for k, (s, n) in x.items()}
    weak = [k for k, h in height.items() if h > 5]
    assert set(height) - set(weak) == {"field 2 % off", "no pulse", "cable to preamplifier open", "preamplifier off"}
    assert min(height[k] for k in weak) > 190


def test_noise_ratios_by_hand():
    nf = 10 ** .13
    assert abs(f.noise_level("open") - math.sqrt(.26)) < .02 and abs(nf - 1.349) < .001
    assert .11 < f.noise_level("preamplifier off") < .13


def test_sources_against_tests():
    for seed in (55, 1, 2):
        m = f.matrix(seed)
        yes = {t: {s for s in f.SOURCES if m[t][s]} for t in f.TESTS}
        assert yes["phase"] == yes["zero"] == {"water", "holder", "ringing"}
        assert yes["both"] == {"water", "cable"} and yes["bottle"] == {"water"}
        assert yes["warm"] == yes["wait"] == {"water", "holder"}
        assert yes["reference"] == {"water", "holder", "cable", "station"}


def test_steady_wave_and_the_order_of_the_phases():
    turns = np.arange(8) * math.pi / 2
    share, _ = f.steady_pass(turns)
    # by hand: the sum is a geometric series; |sin(4y)/(8 sin(y/2))| > 0.8 for a gain y away from 90 degrees
    y = np.linspace(1e-6, math.pi, 200001)
    g = np.abs(np.sin(4 * y) / (8 * np.sin(y / 2)))
    assert abs(share - (g > .8).mean()) < .002 and .08 < share < .10
    none, best = f.steady_pass(f.TURNS)
    assert none == 0 and best < .51
    assert abs(np.exp(-1j * f.TURNS).sum()) < 1e-12                # a wave of constant phase still cancels


def test_evening_phases_do_not_follow():
    line, water = f.phases()
    assert f.follows(np.exp(1j * np.radians(line)), f.TURNS) < .5 and water == f.ORDER.tolist()
    assert (line[5], line[7]) == (11, 244) and f.ORDER[5] == f.ORDER[7]


def test_record_cut_in_two():
    (wave, water), _ = f.halves()
    assert abs(wave[0] - f.LINE_HEIGHT / math.sqrt(2)) < .5 and abs(wave[0] - wave[1]) < .5
    assert water[0] > 30 and water[1] < 1


def test_noise_of_the_first_evening():
    a, b = f.rms_with_line()
    assert abs(b - math.sqrt(1 + 25**2 / 320)) < 1e-9 and abs(a - math.sqrt(1 + 2 * 25**2 / 320)) < 1e-9
    assert round(a * f.chain()["noise steps"], 1) == 1.3


def test_converter_moves_the_peak_five_times():
    a, b = f.converter_test()
    assert b - a == 500


def biot_savart(rho, z, turns=57, radius=.075, length=.15, parts=360):
    """Axial field by adding straight pieces of every turn; no elliptic integral."""
    a = (np.arange(parts) + .5) * 2 * math.pi / parts
    def at(x, h):
        total = 0.0
        for c in (np.arange(turns) - (turns - 1) / 2) * length / turns:
            dx, dy = x - radius * np.cos(a), -radius * np.sin(a)
            dist = np.sqrt(dx**2 + dy**2 + (h - c) ** 2)
            total += np.sum((-np.sin(a) * dy - np.cos(a) * dx) * radius / dist**3)
        return total
    return at(rho, z) / at(0.0, 0.0)


def test_coil_field_beside_the_axis():
    for rho, z in ((.028, 0.0), (.028, .05), (.015, .03), (0.0, .05)):
        assert abs(biot_savart(rho, z) - float(f.coil_field(np.array(rho), np.array(z)))) < 5e-4


def test_averages():
    a, b, _ = f.average()
    assert a == 1 / 8 and abs(b - 1 / 8) < .01


def test_temperature_story():
    assert round(f.F_NOM * f.ALPHA) == -2555 and round(f.F_LINE - f.F_NOM) == -2474
    assert abs(1 - math.exp(-1800 / 4470) - .33) < .005
    assert abs(f.OFFSET + 30.6e3) < 100 and f.B_LOW < f.B_BUILT < f.B_HIGH


def test_halving():
    n = 12
    assert abs(f.one_by_one(n) - sum(min(k, n - 1) for k in range(1, n + 1)) / n) < 1e-12
    assert abs(f.halving([1 / 12] * 12) - (4 * 3 + 8 * 4) / 12) < 1e-9 and abs(f.halving([1 / 8] * 8) - 3) < 1e-12


def test_order_of_the_example():
    ranked = f.best_order(f.SUSPECTS)
    assert ranked[0][1] == ("frequency", "cable", "preamplifier", "pulse") and abs(ranked[0][0] - 3.9) < 1e-9
    by_hand = .35 * 1 + .20 * 2 + .10 * 7 + .35 * 7
    assert abs(by_hand - 3.9) < 1e-9 and len(ranked) == 24
    # the rule of derivation 4: fix the last one, order the others by chance over time
    best = min(f.mean_time([f.SUSPECTS[s] for s in sorted((t for t in f.SUSPECTS if t != last),
               key=lambda t: -f.SUSPECTS[t][0] / f.SUSPECTS[t][1])] + [f.SUSPECTS[last]]) for last in f.SUSPECTS)
    assert abs(best - ranked[0][0]) < 1e-9


def test_best_order_against_all_orders():
    from itertools import permutations
    items = [(.4, 1.0), (.3, 6.0), (.2, 2.0), (.1, 1.0)]
    # full cost, last one checked too: the rule chance over time is exact
    cost = lambda o: sum(c * sum(t for _, t in o[:k + 1]) for k, (c, _) in enumerate(o))
    best = min(permutations(items), key=cost)
    assert abs(cost(best) - cost(sorted(items, key=lambda x: -x[0] / x[1]))) < 1e-12


def test_search():
    batch, warm = f.span()
    assert round(batch) == 46835 and round(warm) == 5109
    v = f.visible_range(f.PEAK)
    assert abs(len(v) * 250 / 2 / batch - .52) < .01
    s = f.search_table()
    follows = [x for x in s if x[3] > .8]
    assert len(follows) == 1 and abs(follows[0][1] - f.OFFSET) < 125
    assert f.records_needed(batch + warm, f.PEAK, 60e-6, .25)[1] == 4


def test_second_solution():
    u = np.arange(0, 4.2, .01)
    c = f.flip_curve(u)
    i, j = c.argmax(), c.argmin()
    assert .96 < -c[j] / c[i] < .98 and f.flip_curve(u[i] / 3)[0] < .55 * c[i] and f.flip_curve(u[j] / 3)[0] > c[i] * .95


def test_echo_moves_with_the_second_pulse():
    d = read("ch38", "bench_receive_label_delay")
    t = [f.echo_record(te, d) for te in (10e-3, 12e-3)]
    p = [x[s.argmax()] for x, s in t]
    assert abs(p[1] - p[0] - 2e-3) < 3e-5
    assert abs(p[0] - 10e-3 - d + 1 / (f.T2 * (2 * math.pi * f.SPREAD) ** 2)) < 5e-6      # the T2 decay pulls the top forward


def test_picture_shows_the_bottle():
    im, pn, _ = f.first_image()
    line = im[28:36].mean(0) > .5 * im[28:36].mean(0).max()
    assert 44 <= line.sum() <= 52 and im[:8].mean() < 3 * pn


def test_handover_carries_the_printed_numbers():
    assert read("ch55", "bench_bottle_signal") == -73.4 and read("ch55", "bench_bottle_snr") == 650
    assert read("ch55", "bench_search_half_span") == 51945 and read("ch55", "bench_window_share") == .52
    assert read("ch55", "bench_first_evening_noise") == 1.3 and read("ch55", "steady_wave_share") == .09
    assert read("ch42", "teaching_interpreter_receive_delay") == 71.0
    assert read("ch55", "bench_built_mean_field") == .0493 and read("ch55", "bench_second_flip_height") == .973
