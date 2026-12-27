"""Chapter 41: every result by a second route."""
import math
import os
import sys
from dataclasses import replace

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import compiler as k  # noqa: E402
import prescan as p  # noqa: E402
import states as s  # noqa: E402
import tasks as t  # noqa: E402

M = k.Machine()


def test_ramp_by_hand():
    assert k.ramp_time(10, 30, 10) == 340 and k.ramp_time(3.6698, 30, 10) == 130 and k.ramp_time(9, 30, 10) == 300


def test_pulse_angle_from_a_bloch_rotation():
    b = k.SHAPE / k.SHAPE.max() * k.angle_to_peak(90)
    v = np.array([0.0, 1.0])
    for x in b:
        a = 2 * math.pi * k.GBAR * x * 1e-6
        v = np.array([v[0] * math.cos(a) + v[1] * math.sin(a), v[1] * math.cos(a) - v[0] * math.sin(a)])
    assert abs(v[0] - 1) < 1e-9 and abs(v[1]) < 1e-6


def test_row_played_back_and_faults():
    for kp in (-250.0, 0.0, 7.8125, 250.0):
        tab = k.compile_row(k.bench_row(kp), M)
        assert k.limits(tab, M) == [] and k.differs(tab, kp) == []
    row = k.bench_row(250.0)
    for f in ("ramp rounded down", "one lobe reversed", "two axes exchanged", "delay added", "waits rounded"):
        tab = k.compile_row(row, M, f)
        assert k.differs(tab, 250.0), f
        assert bool(k.limits(tab, M)) == (f == "ramp rounded down")


def test_wrong_calibration_is_invisible():
    w = replace(M, nt_per_step=M.nt_per_step * 22000 / 6000)
    tab = k.compile_row(k.bench_row(250.0), w)
    assert k.limits(tab, w) == [] and k.differs(tab, 250.0, w) == []
    assert abs(k.judge(tab, 250.0, M)["angle"] - 90 * 6000 / 22000) < .05


def test_limits_can_fail():
    tab = k.compile_row(k.bench_row(250.0), M)
    assert "memory" in k.limits(tab, replace(M, memory_rows=2000))
    assert "slice: gradient" in k.limits(tab, replace(M, g_max=9))
    assert "gain left on" in k.limits([r for r in tab if r[1:] != ("gain", 0)], M)
    assert k.limits(tab[:-1], M) == ["no end row"]
    assert "pulse too long" in k.limits(tab, replace(M, pulse_limit=1000))


def test_calibration():
    n = 22000
    assert abs(p.two_pulses(p.signal(8000, n), p.signal(16000, n), 8000) - n) < 1e-6
    assert abs(p.top(p.SERIES, p.signal(p.SERIES, n)) - n) < 1
    assert p.sine_fit(p.SERIES, p.signal(p.SERIES, n)) == n
    assert p.top(p.SERIES[:3], [.1, .3, .4]) is None


def test_steady_state_by_repetition():
    a = math.radians(24.545)
    mz = 1.0
    for _ in range(60):
        out = mz * math.sin(a)
        mz = 1 + (mz * math.cos(a) - 1) * math.exp(-p.TR / p.T1)
    assert abs(out / (1 - math.exp(-2)) - .4737) < 2e-4


def test_off_resonance_by_steps():
    n90, df, n = 22000, 1000.0, 22000
    f1, m = n / n90 * .25 / 300e-6, np.array([0, 0, 1.0])
    dt = 1e-7
    for _ in range(3000):
        w = 2 * math.pi * np.array([f1, 0, df])
        m = m + dt * np.cross(m, w)
        m /= np.linalg.norm(m)
    assert abs(math.hypot(m[0], m[1]) - p.off_resonance(n, n90, df)) < 2e-3


def test_story():
    assert s.story(s.OldControl).scan == 6000 and s.story(s.Control).scan == 22000


def walk(cls, left, c=None):
    """Every order one by one, nothing merged: (orders kept, orders broken)."""
    c = c or cls(s.SMALL, s.TRUTH)
    if not left:
        return 1, 0
    good = bad = 0
    for e in c.events(5):
        d = c.copy()
        d.do(e)
        if len(d.messages) > 5:
            continue
        if s.broken(d):
            bad += 1
        else:
            g, b = walk(cls, left - 1, d)
            good, bad = good + g, bad + b
    return good, bad


def test_orders_counted_one_by_one():
    for cls in (s.OldControl, s.CheckTop, s.FirstStates, s.Control):
        assert walk(cls, 6) == s.search(cls, 6, 5)[0][-1][1:3]


def test_known_broken_orders():
    """The orders of the text and of the review, played one event after the other."""
    def play(cls, order):
        c = cls(s.SMALL, s.TRUTH)
        for e in order:
            c.do(e)
            if s.broken(c):
                return s.broken(c)
        return None
    late = [("start",), ("stop",), ("no message",), ("cause removed",), ("start",), ("stop",), ("arrives", 0)]
    change = [("start",)] + [("send",)] * 4 + [("new object",)] + [("arrives", 0)] * 4 + [("start",)]
    mixed = [("start",), ("send",), ("new object",)] + [("send",)] * 3 + [("arrives", 0)] * 4 + [("start",)]
    assert play(s.FirstStates, late) == "outputs" and play(s.FirstStates, change) == "number" == play(s.FirstStates, mixed)
    for order in (late, change[:6] + change[6:10], mixed[:3]):
        assert play(s.Control, order) is None


def test_complete_program_holds_for_any_length():
    n, depth, rule, done = s.closure(s.Control, 2)
    assert rule is None and done and n == 3830


def test_search_finds_a_removed_cell():
    keep = dict(s.NEXT)
    try:
        del s.NEXT[(s.CALIB, "new object")]
        assert s.closure(s.Control, 4)[2] == "number"
        s.NEXT.update(keep)
        s.NEXT[(s.FAULT, "cause removed")] = s.IDLE
        assert s.closure(s.Control, 2)[2] == "outputs"
    finally:
        s.NEXT.clear()
        s.NEXT.update(keep)


def test_every_state_has_a_way_to_the_fault_state_and_back():
    for st in s.STATES:
        assert s.step(st, "interlock")[0] == s.FAULT
    seen, todo = set(), [s.FAULT]
    while todo:
        x = todo.pop()
        if x not in seen:
            seen.add(x)
            todo += [b for (y, _), b in s.NEXT.items() if y == x]
    assert len(seen) == 6


def test_slice_and_conditions():
    whole = p.slice_signal(1)
    assert abs(p.slice_signal(6 / 22) / whole - .42) < .003 and abs(p.slice_signal(196 / 220) / whole - .98) < .003
    assert abs(p.sine_fit(p.SERIES, p.series_with_recovery(22000, 1.0)) / 22000 - .9) < .005


def test_response_formula_against_the_time_line():
    assert [t.response(t.JOBS, i) for i in range(3)] == [2, 7, 57] == t.run_jobs(t.JOBS)[1]
    worst = 0
    for a in range(10):
        for b in range(0, 20, 3):
            worst = max(worst, t.run_jobs(t.JOBS, True, 300, [a, b, 0])[1][2])
    assert worst <= 57


def test_lock():
    assert t.lock_story(False)[1]["H"] == 23 and t.lock_story(True)[1]["H"] == 3


def test_breathing_by_hand():
    rng = np.random.default_rng(1)
    e = t.follow(.08, "last", rng, noise=0)
    v = math.pi * t.AMP / t.PERIOD
    assert abs(abs(e).max() - v * .08) < .03
    assert abs(np.std(t.follow(0, "last", rng)) - .5) < .02


def test_store_of_the_gradient_amplifier():
    from bookdata import read
    need, supply = read("ch31", "clinical_amplifier_voltage_needed")["y"], read("ch31", "clinical_amplifier_supply") / 1e3
    assert (need, supply, read("ch31", "clinical_amplifier_bank_energy")) == (2390, 20, 40560)      # printed in lesson b
    for every, heat, ok in ((.8, 14.8, True), (.6, 19.7, True), (.3, 39.3, False)):
        v, h = k.store(4, every)
        assert abs(h - heat) < .051 and (min(v) >= need and h <= supply) == ok
    assert abs(v[1] - math.sqrt(2 * (40560 - 5800 - 5587) / .012)) < 1                              # by hand


def test_every_image_row():
    worst = 0
    for n in range(-32, 33, 4):
        kp = n * 7.8125
        j = k.judge(k.compile_row(k.bench_row(kp), M), kp)
        worst = max(worst, abs(j["k_phase"]), abs(j["k_slice"]), abs(j["k_read"]))
    assert worst < .02
