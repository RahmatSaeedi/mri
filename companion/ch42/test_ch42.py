"""Tests of chapter 42. Each printed number of the text is tied to one of these or to expected/."""
import math
import os
import sys

import numpy as np
import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
import bench  # noqa: E402
import compare  # noqa: E402
import train  # noqa: E402
from bookdata import read  # noqa: E402
from interpreter import (FULL, GBAR, Machine, angle, check, gradient_number, pulse_numbers, read_file, receiver_setting, replay, rows,  # noqa: E402
                         translate, unpack, wish)

try:
    import pypulseq  # noqa: F401
    HAVE = True
except ImportError:
    HAVE = False
needs_pypulseq = pytest.mark.skipif(not HAVE, reason="pypulseq is not installed")

BLOCKS = read_file(train.FILE)
SHOTS = train.shots(BLOCKS)
TIMES = train.echo_times(SHOTS[0])


def test_unpack_by_hand():
    # ramp 0.2 0.4 0.6 0.8 1.0: differences 0.2 five times = 0.2 0.2 and three repeats
    assert np.allclose(unpack(["0.2", "0.2", "3"], 5), [.2, .4, .6, .8, 1])
    assert np.allclose(unpack(["1", "0", "0", "2"], 5), [1, 1, 1, 1, 1])
    assert np.allclose(unpack(["3", "1", "2"], 3), [3, 1, 2])             # as many as the samples: stored as it is
    with pytest.raises(ValueError):
        unpack(["1", "0", "0", "2"], 6)


def test_reader_refuses(tmp_path):
    text = open(train.FILE, encoding="utf-8").read()
    for change in (("[VERSION]\nmajor 1\nminor 5\nrevision 0\n", ""), ("minor 5", "minor 4"),
                   ("[ADC]\n1 64 20000 310 0 0 0 0 0", "[ADC]\n1 64 20000 310 0 0 0 5 0"), ("[ADC]", "[EXTENSIONS]\n1 1 1 0\n[ADC]"),
                   ("[ADC]", "[SOFT_THINGS]\n1 1\n[ADC]"), ("Name train", "Name train\nRequiredExtensions ROTATIONS"), ("revision 0", "revision 9"),
                   ("[ADC]\n1 64 20000 310", "[ADC]\n1 64 20000 990")):
        assert change[0] in text
        p = tmp_path / "x.seq"
        p.write_text(text.replace(*change), encoding="utf-8")
        with pytest.raises(ValueError):
            read_file(p)


def test_file_as_printed():
    assert len(BLOCKS) == 1400 and len(SHOTS) == 40
    b = BLOCKS[4]
    assert b["start"] == 10330 and b["gx"] == {"amp": 390625.0, "rise": 310.0, "flat": 1280.0, "fall": 310.0, "delay": 0.0}
    r = SHOTS[16][2]["rf"]
    assert (r["freq"], r["center"], r["phase"]) == (1777.78, 1500.0, -16.7552)
    assert [t - 1280 for t in TIMES] == [10000 * n for n in range(1, 9)]


def test_gradient_by_hand():
    mt = 390.625 / 42.57748
    assert mt == pytest.approx(9.1745, abs=1e-4) and mt / 1.22 == pytest.approx(7.5200, abs=1e-4)
    assert gradient_number(390625, "read", Machine()) == 16427 == round(mt / 1.22 / 15 * 32767)
    assert gradient_number(390625 / 62, "read", Machine()) == 265
    assert read("ch42", "readout_number") == 16427


def test_signs_of_the_two_numbers():
    # I cos(wt) + Q sin(wt) must be cos(wt + angle)
    i, q = pulse_numbers(GBAR, 0.7, Machine())                            # 1 uT = 1000 steps
    w = np.linspace(0, 6, 50)
    assert np.allclose((i * np.cos(w) + q * np.sin(w)) / 1000, np.cos(w + .7), atol=1e-3)


def test_table_follows_the_specification():
    """Table against wish(): two routes from file to field, all five slices."""
    for s in SHOTS[::8]:
        table, zero = translate(s)
        assert compare.seen(compare.report(s, replay(table, zero))) == []


def test_area_of_every_gradient():
    m = Machine()
    for s in SHOTS[:8]:
        table, zero = translate(s)
        w = replay(table, zero)
        for name, axis in (("gx", "read"), ("gy", "phase"), ("gz", "slice")):
            t, v = w[axis]
            for k, e in enumerate(TIMES):                                 # k at each echo, from the centre of the 90 pulse
                def total(a, b):
                    lo, hi = np.clip(t, a, b), np.clip(np.r_[t[1:], 1e9], a, b)
                    return float((v * (hi - lo)).sum()) * GBAR * 1e-3
                pulses = [p["start"] + p["rf"]["delay"] + p["rf"]["center"] for p in s if p["rf"]]
                kk = 0.0
                for a, b in zip(pulses[:k + 2], pulses[1:k + 2] + [e]):
                    kk = (kk if a == pulses[0] else -kk) + total(a, b)
                want = {"gx": 0, "gz": 0, "gy": (8 * k + SHOTS.index(s) - 32) / .128}[name]
                assert kk == pytest.approx(want, abs=.35)


def test_phase_error_of_the_two_origins():
    for i, z in enumerate(train.SLICES):
        for j, per in ((0, 5.0), (2, 7.5)):                               # thickness in mm
            p = SHOTS[8 * i][j]["rf"]
            turns = (angle(p, 0, "start") - angle(p, 0, "center")) / 2 / math.pi
            assert turns == pytest.approx(2 * z / per, abs=1e-3)          # 2 z / thickness, time-bandwidth product 4


def test_centre_angles_in_the_file():
    for s in SHOTS[::8]:
        a = [train.angle_at_centre(b["rf"]) for b in s if b["rf"]]
        assert a[0] == pytest.approx(math.pi / 2, abs=1e-3) and max(map(abs, a[1:])) < 1e-3


def test_bloch_simple_cases():
    # 90 degree about x from equilibrium: |M| = 1 in the middle; ideal echo returns
    b = .25 / GBAR / 100e-6                                               # uT for a quarter turn in 100 us
    f = lambda t: (np.where(t < 100, b + 0j, 0), np.zeros(t.size))
    m = train.bloch(f, [100.0], 0, step=5.0, half=2.5, n=3)
    assert abs(m[0]) == pytest.approx(1.5, abs=2e-3)                      # three places of 2.5 mm over 5 mm


@pytest.mark.parametrize("i", [1, 2])
def test_opening_puzzle(i):
    good = np.abs(train.bloch(train.asked(SHOTS[8 * i]), TIMES[:4], train.SLICES[i]))
    start = np.abs(train.bloch(train.played(SHOTS[8 * i]), TIMES[:4], train.SLICES[i]))
    bad = np.abs(train.bloch(train.played(SHOTS[8 * i], "center"), TIMES[:4], train.SLICES[i]))
    assert np.allclose(good, start, atol=3e-3)
    assert bad[0] == pytest.approx(good[0], abs=.01) and bad[1] / good[1] == pytest.approx(.625, abs=.015) and bad[3] / good[3] == pytest.approx(.53, abs=.02)


def test_healthy_places():
    for i in (0, 3):
        a, b = SHOTS[8 * i], train.SLICES[i]
        assert np.allclose(np.abs(train.bloch(train.asked(a), TIMES[:3], b)), np.abs(train.bloch(train.played(a, "center"), TIMES[:3], b)), atol=3e-3)


def test_two_repairs():
    s, z = SHOTS[16], 10
    good = np.abs(train.bloch(train.asked(s), TIMES[:3], z))
    out = train.compensated(s, -1)
    assert np.allclose(np.abs(train.bloch(train.played(out, "center"), TIMES[:3], z)), good, atol=3e-3)     # hides the fault here
    assert np.abs(train.bloch(train.played(out, "start"), TIMES[:3], z))[1] < .7 * good[1]                  # and breaks every other machine


def test_half_a_turn_hides_in_the_image():
    s, z = SHOTS[16], 10                                                  # all refocusing pulses reversed: exercise 4
    turned = [dict(b, rf=dict(b["rf"], phase=b["rf"]["phase"] + math.pi)) if b["rf"] and b["rf"]["use"] == "r" else b for b in s]
    a, b = train.bloch(train.asked(s), TIMES[:4], z), train.bloch(train.asked(turned), TIMES[:4], z)
    assert np.allclose(np.abs(a), np.abs(b), atol=.01) and np.allclose(np.angle(b / a), 0, atol=.05)
    seen = compare.seen(compare.report(s, replay(*translate(turned))))
    assert seen == ["angle"]


def test_numbers_of_examples_and_exercises():
    assert round(289.855 / 42.577 / .71 / 15 * 32767) == 20946 and round(390.625 / 42.577 / 1.16 / 15 * 32767) == 17277 and gradient_number(390625, "phase", Machine()) == 17277
    assert round(12.336 / .89e-3) == 13861
    assert 122.88 * 25 == pytest.approx(3072) and all(abs(122.88 * n - round(122.88 * n)) > 1e-6 for n in range(1, 25))
    assert receiver_setting(24.0) == (300, 5, pytest.approx(76.784))
    assert receiver_setting(24.96)[0] == 312 and receiver_setting(24.96)[2] == pytest.approx(79.856)
    with pytest.raises(ValueError):
        receiver_setting(25.0)
    assert 25 / 5 / .008 == pytest.approx(625) and receiver_setting(10.0)[:2] == (125, 5)      # five numbers in a dwell of 25 us
    assert 42.577 / 42.576 - 1 == pytest.approx(.00002, abs=5e-6)
    assert 2.04 * math.sqrt(1000 / 600) == pytest.approx(2.63, abs=.01)
    assert [n * (n + 1) // 2 * 117 % 360 for n in range(5)] == [0, 117, 351, 342, 90]
    assert [n * (n + 1) // 2 * 50 % 360 for n in range(5)] == [0, 50, 150, 300, 140]
    assert 390625 * .064 * 360 * 5e-6 == pytest.approx(45)
    for z, a, b in ((4, 144, 24), (8, 72, 48), (11, 144, 24)):             # exercise 8
        rest = [abs(math.remainder(2 * z / s, 1)) * 360 for s in (5, 7.5)]
        assert rest == pytest.approx([a, b])


def test_late_gradient_as_printed():
    want = ((1.0, .99, .99), (1.0, .99, .99), (1.0, .98, .98), (1.0, .96, .96), (1.0, .94, .93))
    assert np.allclose(compare.late_echoes(13), want, atol=.0055)


def test_very_late_gradient_copies_the_pattern_but_not_the_centre():
    second = [x[1] for x in compare.late_echoes(270)]
    assert second == pytest.approx([.66, .35, .35, .66, .35], abs=.006)


def test_early_gradient_is_excluded_by_the_record_only():
    """134 us too early: nearly the images of the scene, the centre healthy. The record against the wish shows it at once."""
    assert [x[1] for x in compare.late_echoes(-134)] == pytest.approx([.98, .60, .61, .98, .60], abs=.012)
    s = SHOTS[16]
    table, zero = translate(s, compare.replace(Machine(), delay_grad=150.0))       # the interpreter believes 150, the path has 20
    assert "time" in compare.seen(compare.report(s, replay(table, zero)))


@pytest.mark.parametrize("fault, where", [("read and phase swapped", "read"), ("read reversed", "read"), ("phase missing", "phase"),
                                          ("read 13 us late", "read"), ("receive window 96 us late", "receive"), ("gain missing", "gain")])
def test_the_test_finds(fault, where):
    rows_ = compare.report(SHOTS[16], compare.miswired(fault, SHOTS[16]))
    assert where in {x[0] for x in rows_ if compare.seen([x])}


def test_what_the_test_cannot_find():
    """A fault in the reader that both programs share: frequency and phase doubled for both."""
    s = [dict(b, rf=dict(b["rf"], freq=2 * b["rf"]["freq"], phase=2 * b["rf"]["phase"])) if b["rf"] else b for b in SHOTS[16]]
    assert compare.seen(compare.report(s, replay(*translate(s)))) == []


def test_single_echo_images():
    """Counted from the centre, one echo for each excitation: same size, one phase for all 64 lines of a slice."""
    single = train.shots(read_file(train.SINGLE))
    assert len(single) == 320
    for i, z in enumerate(train.SLICES):
        lines = single[64 * i:64 * i + 64]
        assert all((x["rf"]["freq"], x["rf"]["phase"]) == (y["rf"]["freq"], y["rf"]["phase"]) for s in lines for x, y in zip(s, lines[0]) if x["rf"])
        t = train.echo_times(lines[0])
        a, b = train.bloch(train.asked(lines[0]), t, z), train.bloch(train.played(lines[0], "center"), t, z)
        assert np.allclose(train.picture(b), train.picture(a), atol=.01 * train.picture(a).max())


def test_record_as_printed():
    for i, want in enumerate((0, -120, 120, 0, -120)):
        r = [x for x in compare.report(SHOTS[8 * i], compare.play("angle from the centre", SHOTS[8 * i])[1]) if x[0] in ("pulse e", "pulse r")]
        assert all(x[1] == pytest.approx(1, abs=.005) and abs(x[2]) < .05 for x in r) and abs(r[0][3]) < .01
        assert all(math.degrees(x[3]) == pytest.approx(want, abs=.5) for x in r[1:])


def test_matrix_as_printed():
    m = {r[0]: r for r in compare.matrix(2)}
    n = {r[0]: r for r in compare.matrix(3)}
    seen = lambda r: (bool(r[1]), r[2] > .1, bool(r[3]))
    want = {"none": (0, 0, 0), "angle from the centre": (0, 0, 1), "angle runs on between pulses": (0, 1, 1), "Q reversed": (0, 0, 1),
            "delays added": (0, 0, 1), "steps rounded one by one": (0, 0, 1), "old calibration number": (0, 0, 0),
            "gradient path 33 us, table says 20": (0, 0, 0), "repetition 300 ms": (1, 0, 0)}
    assert {k: tuple(map(int, seen(r))) for k, r in m.items()} == want
    assert n["angle from the centre"][3] == []                            # 15 mm from the centre the same test finds nothing
    assert n["delays added"][4][3] == pytest.approx(.83, abs=.01) and m["gradient path 33 us, table says 20"][4][1] == pytest.approx(.98, abs=.005)
    assert n["angle runs on between pulses"][4][1] == pytest.approx(.54, abs=.01) and n["old calibration number"][4][1] == pytest.approx(.97, abs=.01)


def test_ticks():
    t = [10.0 * i for i in range(8001)]
    a, w = bench.by_instants(t, 1 / 122.88), bench.by_waits(t, 1 / 122.88)
    assert max(abs(x / 122.88 - y) for x, y in zip(a, t)) < .5 / 122.88 + 1e-9
    assert w[-1] / 122.88 - 80000 == pytest.approx(13.02, abs=.01)
    assert bench.by_waits(t, .008) == bench.by_instants(t, .008) == [1250 * i for i in range(8001)]


def test_receiver_agrees_with_chapter_36():
    r1, r2, d = receiver_setting(50.0)
    assert (r1, r2) == (read("ch36", "bench_decimation_cic"), read("ch36", "bench_decimation_fir"))
    assert d * 1e-6 == pytest.approx(read("ch36", "bench_filter_delay"), rel=1e-9)
    assert receiver_setting(20.0) == (250, 5, pytest.approx(63.984))
    with pytest.raises(ValueError):
        receiver_setting(25.1)


def test_limits_of_the_machine():
    table, _ = translate(SHOTS[0])
    assert rows(table) == 7190 == read("ch42", "train_table_rows") and check(table, 1e6) == [] and check(table, 440e3) == []
    assert check(table, 430e3) == ["slice: heat of the amplifier"]
    assert "memory" in check(translate(SHOTS[0], Machine(pulse_step=1.0))[0], 1e6)
    assert read("ch42", "train_shortest_repetition") == 433


def test_measured_delay():
    many = [compare.measured_delay(seed=s)[0] for s in range(40)]
    assert np.mean(many) == pytest.approx(20.0, abs=.15)
    assert compare.measured_delay(noise=0)[0] == pytest.approx(20.0, abs=.05)


@needs_pypulseq
def test_file_is_what_the_author_program_writes(tmp_path):
    import make_files
    p = tmp_path / "train.seq"
    make_files.build().write(str(p))
    keep = lambda f: [x for x in open(f, encoding="utf-8").read().split("[SIGNATURE]")[0].splitlines()]
    assert keep(p) == keep(train.FILE)


@needs_pypulseq
def test_timing_check_does_not_know_the_heat():
    import make_files
    make_files.build(shots=1, tr=.3)                                      # raises if check_timing() finds anything


@needs_pypulseq
def test_default_limits_are_not_ours():
    o = pypulseq.Opts()
    assert o.max_grad / o.gamma == pytest.approx(40e-3) and o.max_slew / o.gamma == pytest.approx(170) and o.gamma == 42.576e6


def test_wide_rule_of_turns():
    # exercise 8 and self-test h1: 2 z / thickness
    assert [2 * 7.5 / s for s in (5, 7.5)] == [3, 2]


def test_wish_and_reader_simple():
    b1, gz = wish(SHOTS[16], [1280.0])
    p = SHOTS[16][0]["rf"]
    assert abs(b1[0]) == pytest.approx(12.336, abs=.01) and gz[0] == pytest.approx(9.9943, abs=1e-3)
    assert math.degrees(np.angle(b1[0])) == pytest.approx(90, abs=1)
