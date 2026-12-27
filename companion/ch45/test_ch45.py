"""Second routes to the numbers of chapter 45. Writes no file."""
import math
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ch45 import artifacts as A  # noqa: E402


def test_ellipse_against_a_fine_sum():
    p = (np.arange(1200) + .5) / 1200 * .12 - .06
    x, y = np.meshgrid(p, p)
    c, s = math.cos(.4), math.sin(.4)
    u, v = c * (x - .01) + s * (y + .005), -s * (x - .01) + c * (y + .005)
    m = (u / .03) ** 2 + (v / .012) ** 2 <= 1
    for kx, ky in ((0, 0), (20, -35), (-60, 10)):
        exact = np.sum(m * np.exp(-2j * np.pi * (kx * x + ky * y))) * (p[1] - p[0]) ** 2
        assert abs(A.ellipse(kx, ky, .01, -.005, .03, .012, .4) - exact) < 3e-3 * math.pi * .03 * .012


def test_copies_predict_the_picture():
    """A picture from spoiled lines is the sum of shifted copies with the strengths of rows_to_ghosts."""
    f = 1 + .4 * np.cos(2 * np.pi * A.ROW / 4) + .1j * np.sin(2 * np.pi * A.ROW * 5 / 64)
    good, c = A.with_rows(np.ones(64)), A.rows_to_ghosts(f)
    total = sum(c[i] * np.roll(good, m, axis=0) for i, m in enumerate(A.ROW))
    assert np.allclose(A.with_rows(f), total, atol=1e-12)


@pytest.mark.parametrize("scan", [A.Scan(noise=0), A.Scan(noise=0, tr=.15), A.Scan(noise=0, phase="x")])
def test_ghost_stands_where_the_rule_says(scan):
    """Brightest place of the difference between a beating and a steady vessel, away from the vessel itself."""
    d = abs(A.show(scan) - A.show(A.replace(scan, beat=0)))
    x, y = A.VESSEL[1], A.VESSEL[2]
    g = A.ghost_shift(A.PULSE, scan.tr, scan.fov())
    q = (x, y + g) if scan.phase == "y" else (x + g, y)
    assert A.value(d, *q) == pytest.approx(A.VESSEL[0] * A.BEAT / 2, rel=.12)


@pytest.mark.parametrize("band", [100, 400])
def test_fat_stands_where_the_rule_says(band):
    s = A.Scan(noise=0, band=band)
    only = abs(A.show(s) - A.show(s, fats=A.FATS[:2]))
    n, m = only.shape
    x = np.sum(only ** 2 * A.centred(m)[None, :]) / np.sum(only ** 2) * A.PIX
    assert x == pytest.approx(A.FATS[2][1] - 434 / band * A.PIX, abs=2e-4)


def test_predictions_of_the_three_causes():
    s = A.TESTS
    assert A.predicted("ghost", A.SPOTS["B"], s["swap"])[0] == pytest.approx(-.030 + .04224, abs=1e-4)
    assert A.predicted("ghost", A.SPOTS["B"], s["tr150"])[1] == pytest.approx(-.034 + .0384, abs=1e-3)
    assert A.predicted("fat", A.SPOTS["C"], s["band400"])[0] == pytest.approx(-.0563 - .00217, abs=2e-4)
    right = {"A": "real", "B": "ghost", "C": "fat"}
    for test, scan in s.items():
        im = A.show(scan)
        for k, spot in A.SPOTS.items():
            assert A.value(im, *A.predicted(right[k], spot, scan)) > .55


def test_eight_lines_by_hand():
    f = np.array([1.4, 1, .6, 1, 1.4, 1, .6, 1])
    assert f.sum() / 8 == pytest.approx(1)
    assert sum(v * (-1) ** (i // 2) * (i % 2 == 0) for i, v in enumerate(f)) / 8 == pytest.approx(.2)


def test_breathing_object_fits_its_phases():
    """A stiff shift of one line by h is the phase exp(-i 2 pi ky h): the correction undoes it for everything that moves alike."""
    h = .007
    k = np.linspace(-200, 200, 9)
    moved = A.ellipse(0 * k + 30, k, .01, .02 + h, .03, .01)
    assert np.allclose(moved * np.exp(2j * np.pi * k * h), A.ellipse(0 * k + 30, k, .01, .02, .03, .01))


def test_turn_theorem():
    """Turned head = turned k-space, against a grid of 0.22 mm."""
    p = A.fine_axis(64, .0035, 16)
    x, y = np.meshgrid(p, p)
    t = .3
    m = np.zeros(x.shape)
    for a, x0, y0, q, b, e in A.HEAD:
        xs, ys = math.cos(t) * x + math.sin(t) * y, -math.sin(t) * x + math.cos(t) * y
        u = math.cos(e) * (xs - x0) + math.sin(e) * (ys - y0)
        v = -math.sin(e) * (xs - x0) + math.cos(e) * (ys - y0)
        m += a * ((u / q) ** 2 + (v / b) ** 2 <= 1)
    for kx, ky in ((0, 0), (12, 30), (-40, 9)):
        direct = np.sum(m * np.exp(-2j * np.pi * (kx * x + ky * y))) * (p[1] - p[0]) ** 2
        assert abs(A.head(kx, ky, t) - direct) < 2e-4 * abs(A.head(0, 0))


def test_echo_planar_shift_and_undoing():
    """An even field moves everything by df N T; a linear one stretches; undoing brings both back."""
    p, x, y, m = A.fine_head()
    per = 1 / (64 * A.T_LINE)
    true = abs(A.epi(m, 0 * y, p))
    three = abs(A.epi(m, 0 * y + 3 * per, p))
    assert A.far(three, np.roll(true, 3, axis=0)) < 1e-6
    f = 400 * y                                     # Hz, 0.4 Hz per mm
    u = 400 * A.HP[:, None] * np.ones(64) / per
    fixed, grow = A.undo(abs(A.epi(m, f, p)), u)
    assert grow[5, 5] == pytest.approx(1 + 400 * A.HPIX / per)
    inner = (slice(8, 56), slice(12, 52))
    assert A.far(fixed[inner], true[inner]) < .06 < A.far(abs(A.epi(m, f, p))[inner], true[inner])


def test_air_sphere_on_its_axis():
    """On the axis: chi/3 * 2 a^3/h^3."""
    a, h = A.AIR["a"], A.AIR["h"]
    assert A.sinus(0, A.AIR["y"]) == pytest.approx(9.41e-6 / 3 * 3 * A.GAMMA * 2 * (a / h) ** 3)


def test_bench_field_against_the_map():
    f, rest = A.bench_field()
    t = np.loadtxt(os.path.join(os.path.dirname(A.HERE), "ch26", "field_map.csv"), delimiter=",", skiprows=1)
    on = t[(t[:, 0] == 0) & (np.linalg.norm(t[:, :3], axis=1) < 65)]
    centre = t[np.linalg.norm(t[:, :3], axis=1) == 0][0, 4]
    want = (on[:, 4] - centre) * 1e-3 * A.GAMMA
    assert len(on) > 10 and np.max(abs(f(on[:, 2] * 1e-3, on[:, 1] * 1e-3) - want)) < 25


def test_trigger_formula():
    p, n = 13 / 128, 128
    f = np.full(n, 1 + A.BEAT)
    f[::10] = 1 - A.BEAT                            # 13 lines
    c = np.fft.ifft(f)
    assert np.sum(abs(f - 1 - A.BEAT) > 0) == 13
    assert math.sqrt(np.mean(abs(c[1:]) ** 2)) == pytest.approx(2 * A.BEAT * math.sqrt(p * (1 - p) / (n - 1)))


def test_least_squares_for_the_turned_head_fits_its_data():
    data = np.where(A.MOVED, A.head(A.HX, A.HY, .1), A.head(A.HX, A.HY))
    im = A.solve_turned(data, .1)
    still = abs(A.picture(A.head(A.HX, A.HY), A.HDK, A.HDK))
    assert A.far(abs(im), still) < .5 * A.far(abs(A.picture(data, A.HDK, A.HDK)), still)


def test_swap_alone_and_swap_with_fat_pulse():
    import itertools
    pairs = list(itertools.combinations(A.CAUSES, 2))
    assert [v for v in pairs if not A.told(*v, ("swap",))] == [("fat", "field")]
    assert all(A.told(*v, ("swap", "fat pulse")) for v in pairs)


def test_counts_of_the_printed_table():
    import itertools
    pairs = list(itertools.combinations(A.CAUSES, 2))
    count = {t: sum(A.told(a, b, (t,)) for a, b in pairs) for t in A.SETTINGS}
    assert len(pairs) == 10
    assert count == {"again": 0, "swap": 9, "band x4": 6, "TR 150": 4, "wide phase": 7, "reverse": 6, "fat pulse": 4}


def test_simple_sum_lacks_the_density():
    """For lines one after the other the conjugate phase sum is I(y + u) without 1 + du/dy."""
    p, x, y, m = A.fine_head()
    f = 400 * y
    fp = 400 * A.HP[:, None] * np.ones(64)
    im = abs(A.epi_conjugate(m, f, p, fp))
    fixed, grow = A.undo(abs(A.epi(m, f, p)), fp * 64 * A.T_LINE)
    inner = (slice(12, 52), slice(14, 50))
    assert A.far((im * grow)[inner], fixed[inner]) < .02
