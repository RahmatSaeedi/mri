"""Second routes for chapter 19. The file tests of pypulseq are skipped where pypulseq is missing."""
import importlib.util
import math
import os

import numpy as np
import pytest
from scipy.integrate import solve_ivp

from ch16 import contrast as c16
from ch19 import bloch, lab

HAVE = importlib.util.find_spec("pypulseq") is not None
needs_pypulseq = pytest.mark.skipif(not HAVE, reason="pypulseq is not installed: pip install pypulseq, then run again")


def test_step_against_an_ode_solver():
    f, b1, ph, t1, t2, T = 370.0, 833.0, .7, .29, .1, .6e-3

    def rhs(t, v):
        w = 2 * math.pi * np.array([b1 * math.cos(ph), b1 * math.sin(ph), f])
        return np.cross(v, w) - np.array([v[0] / t2, v[1] / t2, (v[2] - 1) / t1])
    v = solve_ivp(rhs, (0, T), [.2, -.3, .8], rtol=1e-11, atol=1e-13).y[:, -1]
    m, z = .2 - .3j, .8
    for _ in range(6000):
        m, z = bloch.step(m, z, T / 6000, f, b1, ph, t1, t2)
    assert abs(m - (v[0] + 1j * v[1])) < 2e-6 and abs(z - v[2]) < 2e-6


@pytest.mark.parametrize("fault,seen", [("no 2 pi", "free turn"), ("T1 and T2 exchanged", "recovery"), ("no regrowth", "recovery"),
                                        ("turns the wrong way", "place"), ("Euler step", "length")])
def test_every_planted_fault_is_found(fault, seen):
    assert max(lab.tests("none").values()) < .01
    assert lab.tests(fault)[seen] > .01


def graph(tissue, turns_increment, pulses=200, k=200):
    """The same train with the extended phase graph of chapter 16: no spins at all."""
    t1, t2, w = tissue
    s = np.zeros((3, k), complex)
    s[2, 0] = 1
    for n in range(pulses):
        ph = math.radians((turns_increment * n * (n + 1) / 2) % 360)
        s = c16.pulse_matrix(math.pi / 2, ph) @ s
        s = c16.relax(s, 5, t1, t2)
        s = c16.pulse_matrix(math.pi, ph + math.pi / 2) @ s
        s = c16.relax(s, 5, t1, t2)
        out = w * abs(s[0, 0])
        s = c16.dephase(c16.relax(s, 290, t1, t2))
    return out


@pytest.mark.parametrize("tube", "WGCFL")
def test_many_spins_closed_form_and_phase_graph_agree(tube):
    t = lab.LOW[tube]
    many = abs(lab.voxel(t, 64)[-1])
    assert many == pytest.approx(lab.full_voxel(t), rel=2e-4)
    assert many == pytest.approx(graph(t, 0), rel=1e-3)
    assert abs(lab.voxel(t, 128, increment=117)[-1]) == pytest.approx(graph(t, 117), rel=5e-3)
    phi = np.linspace(0, 2 * math.pi, 2001)[:-1]
    assert lab.by_phase(t, phi).mean() == pytest.approx(lab.full_voxel(t), rel=1e-6)


def test_formula_is_that_of_chapter_16_and_needs_no_leftover():
    t = lab.LOW["C"]
    assert lab.formula(t) == pytest.approx(float(c16.spin_echo(t, 300, 10)), rel=1e-9)
    assert lab.full_voxel((3700, 1.0, 1.0)) == pytest.approx(lab.formula((3700, 1.0, 1.0)), rel=1e-6)


def test_too_few_spins():
    t = lab.LOW["C"]
    assert abs(lab.voxel(t, 1)[-1]) == pytest.approx(lab.by_phase(t, 0), rel=1e-3)
    assert abs(lab.voxel(t, 2)[-1]) == pytest.approx(lab.by_phase(t, math.pi), rel=1e-3)
    assert abs(lab.voxel(t, 1, 4)[-1]) == pytest.approx(abs(lab.voxel(t, 2, 4)[-1]), rel=1e-9)     # a doubling that shows nothing


def graph_with_diffusion(tissue, increment, static, d=lab.WATER, pulses=120, k=60):
    """Phase graph with real k (1/m): spoiler 1000 at once, then a static field gradient (Hz/m) for 290 ms."""
    t1, t2, w = tissue
    s = np.zeros((3, k), complex)
    s[2, 0] = 1
    n, q, wait = np.arange(k), 1000 + static * .29, .29

    def loss(a, b, t):
        return np.exp(-d * (2 * math.pi)**2 * (a * a + a * b + b * b) / 3 * t)
    for p in range(pulses):
        ph = math.radians((increment * p * (p + 1) / 2) % 360)
        s = c16.relax(c16.pulse_matrix(math.pi / 2, ph) @ s, 5, t1, t2)
        s = c16.relax(c16.pulse_matrix(math.pi, ph + math.pi / 2) @ s, 5, t1, t2)
        out = w * abs(s[0, 0])
        s = c16.relax(s, 290, t1, t2)
        s[0] *= loss(n * q + 1000, (n + 1) * q, wait)
        s[1] *= loss(-n * q + 1000, (1 - n) * q, wait)
        s[2] *= np.exp(-d * (2 * math.pi * n * q)**2 * .3)
        s = c16.dephase(s)
    return out


@pytest.mark.parametrize("ppm", [0, 1600])
def test_walk_agrees_with_a_phase_graph_with_diffusion(ppm):
    """Uniform field: directly. Field error: the graph has ideal pulses, so the static slope alone is compared (10 %)."""
    slope = 2 * ppm * 1e-6 * lab.F0 * math.hypot(17e-3, 20e-3) / .01
    for inc in (0, 117):
        mc = lab.walk("C", inc, ppm, n=20000)
        both = [graph_with_diffusion(lab.LOW["C"], inc, a * slope) for a in ((1, -1) if ppm else (1,))]
        assert min(both) * .88 < mc < max(both) * 1.03, (inc, mc, both)


def test_the_two_files_differ_less_in_a_bad_field():
    a, b = lab.walk("C", 0, 1600, n=20000), lab.walk("C", 117, 1600, n=20000)
    assert .09 < a < .115 and .055 < b < .08


def test_rule_for_the_number_of_spins():
    t = lab.LOW["C"]
    for n in (5, 7, 11):
        assert math.gcd(n, 2) == 1
        assert abs(lab.voxel(t, n)[-1]) == pytest.approx(lab.full_voxel(t), rel=1e-3)


def test_printed_file():
    b = bloch.read_seq(lab.FILE["bench_se"])
    assert sum(x["duration"] for x in b) == pytest.approx(24.0)
    assert b[0]["rf"]["b1"] * b[0]["rf"]["duration"] == pytest.approx(.25, rel=1e-5)
    assert b[2]["rf"]["b1"] * b[2]["rf"]["duration"] == pytest.approx(.5, rel=1e-5)
    peak = max(abs(g[0]) / 42.577e6 for x in b for g in (x["gx"], x["gy"]) if g)
    slew = max(abs(g[0]) / g[1] / 42.577e6 for x in b for g in (x["gx"], x["gy"]) if g)
    assert peak <= 10e-3 and slew <= 30 and b[0]["rf"]["b1"] / 42.577e6 <= 20e-6
    before, after, read = b[1]["gx"], b[3]["gx"], b[4]["gx"]
    half = bloch.area(read, read[1] + read[2] / 2)
    assert bloch.area(after, 1) + half == pytest.approx(bloch.area(before, 1), rel=1e-5)          # echo in the middle
    assert half + bloch.area(b[5]["gx"], 1) == pytest.approx(2 / 2e-3, rel=1e-5)                  # two turns in 2 mm


def test_unpack_shapes():
    assert bloch.unpack([1, 0, 0, 3], 6).tolist() == [1, 1, 1, 1, 1, 1]
    assert bloch.unpack([1, 1, 1, 0, 0, 5], 10).tolist() == [1, 2, 3, 3, 3, 3, 3, 3, 3, 3]
    assert bloch.unpack([0, 300], 2).tolist() == [0, 300]


@needs_pypulseq
def test_library_writes_the_same_file_and_reads_it_as_we_do(tmp_path):
    import pypulseq as pp

    from ch19 import write_seq
    seq = write_seq.build(increment=117.0)
    r = write_seq.report(seq)
    assert r["ok"] and r["te"] == pytest.approx(10e-3, abs=1e-6) and r["tr"] == pytest.approx(.3, abs=1e-9)
    seq.write(str(tmp_path / "x.seq"))
    mine, stored = bloch.read_seq(tmp_path / "x.seq"), bloch.read_seq(lab.FILE["bench_se_phase"])
    assert len(mine) == len(stored) == 560
    back = pp.Sequence()
    back.read(lab.FILE["bench_se_phase"])
    for i in (0, 1, 2, 3, 200, 341, 500, 550):
        a, b, m = back.get_block(i + 1), stored[i], mine[i]
        assert a.block_duration == pytest.approx(b["duration"]) and m["duration"] == pytest.approx(b["duration"])
        if a.gx is not None:
            assert a.gx.area == pytest.approx(bloch.area(b["gx"], 1), rel=1e-4)
        if a.rf is not None:
            assert a.rf.phase_offset == pytest.approx(b["rf"]["phase"], abs=1e-4)


@needs_pypulseq
def test_timing_check_does_not_see_a_wrong_path():
    from ch19 import write_seq
    r = write_seq.report(write_seq.build(half_prephase=True))
    assert r["ok"] and r["kx"][0] > 0
