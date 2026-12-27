"""Checks of the programs of chapter 37 by other routes."""
import math

import numpy as np
import pytest

from ch33.slice2d import Slice
from ch37 import averages as a
from ch37 import body3d, degrees, heat, slice_time


@pytest.mark.parametrize("port", [0, 1])
def test_coil_current_has_no_gap(port):
    j = body3d.coil_path(0.02, port)
    div = sum(j[k] - np.roll(j[k], 1, k) for k in range(3))
    assert np.abs(div).max() < 1e-5


def test_exact_answer_against_faraday_at_low_frequency():
    f = slice_time.exact((0.5, 50.0), 1e5)
    b = 1.25663706e-6 * 16 / (4 * math.pi * 0.36) * (1 - (0.36 / 0.38)**2)     # cosine sheet and its image in the tube
    assert abs(f(0.10)) == pytest.approx(2 * math.pi * 1e5 * b * 0.10, rel=1e-3)


def test_exact_answer_against_the_matrix_solution_of_chapter_33():
    tis = (0.5, 50.0)
    s = Slice(slice_time.FREQ, 0.36, 0.50, 16, lambda x, y: tuple(np.where(np.hypot(x, y) < 0.15, u, v) for u, v in zip(tis, (0.0, 1.0))), 0.01)
    e = np.abs(s.drive(np.cos(s.phi))[2])
    k = len(s.g) // 2
    slice_time.SHIELD, old = 0.50, slice_time.SHIELD
    try:
        f = slice_time.exact(tis)
    finally:
        slice_time.SHIELD = old
    assert e[k + 10, k] / e[k + 5, k] == pytest.approx(abs(f(0.10)) / abs(f(0.05)), rel=0.02)
    assert e[k + 10, k] == pytest.approx(abs(f(0.10)), rel=0.05)


def test_time_steps_against_exact_and_the_limit():
    w, p, *_ = slice_time.compare(0.02, (0.5, 50.0))
    assert p * p / w == pytest.approx(1, abs=0.01)
    assert np.abs(slice_time.simulate(0.02, (0.5, 50.0), 2, 1.03)[3]).max() > 1e20
    assert np.abs(slice_time.simulate(0.02, (0.5, 50.0), 2, 0.99)[3]).max() < 1e3


@pytest.mark.parametrize("name", list(body3d.CASES))
def test_watts_supplied_are_watts_absorbed(name):
    d = heat.person(name)
    for m in (0, 1):
        assert d["whole"][m, m].real * d["mass"] == pytest.approx(d["supplied"][m], rel=0.01)


def test_short_form_keeps_the_maximum():
    d = heat.person("apart")
    keep = np.linalg.eigvalsh(d["q10"])[:, -1] > 0.98 * a.least_top(d["q10"])
    rng = np.random.default_rng(2)
    for _ in range(200):
        w = rng.normal(size=2) + 1j * rng.normal(size=2)
        assert a.watts(d["q10"][keep], w).max() == a.watts(d["q10"], w).max()


def test_symmetric_cables_share_quadrature():
    used, sent = heat.peak_watts(heat.person("apart"), a.QUAD, 11900.0, 1.54e-7)
    assert used == pytest.approx([5950, 5950], rel=1e-3) and (sent > used).all()


def test_ten_grams_by_counting_cells():
    d = heat.person("touch")
    j = heat.judge(d, a.QUAD)
    p = a.watts(d["q"], a.QUAD) * j["k"]
    near = np.abs(d["where"] - j["at"]).max(1) < 0.0151            # 27 cells at most round the hottest place
    m = near.sum() * body3d.DENSITY * 1e-3                         # grams
    assert m > 10
    assert p[near].mean() < j["hot"] < p.max()


def test_average_never_beats_its_parts():
    d = heat.person("apart")
    lam, lam10 = (np.linalg.eigvalsh(q)[:, -1].max() for q in (d["q"], d["q10"]))
    assert lam10 < lam


def test_virtual_points_lie_above_every_cell():
    d = heat.person("apart")
    v = a.points(d["q10"], 0.05)
    rng = np.random.default_rng(1)
    top = np.linalg.eigvalsh(d["q10"])[:, -1].max()
    for _ in range(200):
        w = rng.normal(size=2) + 1j * rng.normal(size=2)
        w /= np.linalg.norm(w)
        true, guess = a.watts(d["q10"], w).max(), a.watts(v, w).max()
        assert true <= guess * (1 + 1e-9) and guess <= true + 0.0501 * top


def test_heat_without_borders():
    box = np.ones((9, 9, 9), bool)                                 # np.roll closes the box, so no heat leaves
    t = degrees.warm(np.full(box.shape, 10.0), box, 0.01, (30, 300))
    tau = degrees.time_constant("muscle")
    end = 10 / degrees.sink("muscle")
    assert t[0].max() == pytest.approx(end * (1 - math.exp(-1800 / tau)), rel=2e-3)
    assert t[1].max() == pytest.approx(end, rel=2e-3)


def test_heat_line_source_length():
    n = 81                                                         # a hot plane: T falls by e in one thermal length
    sar, box = np.zeros((n, 3, 3)), np.ones((n, 3, 3), bool)
    sar[40] = 100.0
    t = degrees.warm(sar, box, 0.005, (240,), dt=20.0)[0][:, 1, 1]
    assert math.log(t[42] / t[48]) * degrees.length("muscle") == pytest.approx(0.03, rel=0.03)


def test_coarse_run_of_the_body():
    e, h, _ = body3d.run((0.02, 0, body3d.SOFT, 0, 5, 1.0, 0.0))
    inside = body3d.body(0.02, 0)
    got = sum((np.abs(v[inside])**2).sum() for v in body3d.corners(e)) / 4 * 0.5 * 0.5 * 0.02**3
    assert got == pytest.approx(body3d.supplied(0.02, e, body3d.coil_path(0.02, 0)), rel=0.02)
