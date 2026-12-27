"""Hand calculations and second routes. A test never writes a file the book prints."""
import math

import pytest

from bookdata import read
from ch21 import wire as W
from ch22 import magnet as M


def test_same_fit_and_margins_as_chapter_22():
    for b, t in ((5.12, 4.2), (3.0, 4.2), (8.0, 2.0), (1.0, 7.0)):
        assert math.isclose(W.jc_nbti(b, t), M.jc_nbti(b, t), rel_tol=1e-12)
    ic, frac, ts = W.operating(W.I0, W.B_PEAK, 4.2, W.A_SC)
    assert math.isclose(frac, read("ch22", "clinical_load_line"), rel_tol=1e-4)
    assert math.isclose(ts, read("ch22", "clinical_sharing_temperature"), rel_tol=1e-4)


def test_critical_current_by_hand():
    # x = 5.12/10.677 = 0.4795; 3000 * 5.281 * 0.6577 * 0.5557 * 0.4916 = 2847 A/mm2
    assert W.jc_nbti(5.12, 4.2) / 1e6 == pytest.approx(2847, abs=3)
    assert W.jc_nbti(11, 4.2) == 0 and W.jc_nbti(1, 9.3) == 0


def test_flux_quantum_and_spacing():
    assert W.PHI0 == pytest.approx(2.067834e-15, rel=1e-6)
    # triangular lattice: one vortex per a^2 sqrt(3)/2
    a = 21.6e-9
    assert W.PHI0 / (a * a * math.sqrt(3) / 2) == pytest.approx(5.12, rel=0.01)


def test_nb3sn_against_the_facts_file():
    assert W.jc_nb3sn(7, 4.2) / 1e6 == pytest.approx(1520, rel=0.01)
    assert W.jc_nb3sn(12, 4.2) / 1e6 == pytest.approx(650, rel=0.01)
    assert W.jc_nb3sn(12, 4.2, 0.0025) / W.jc_nb3sn(12, 4.2) == pytest.approx(0.87, abs=0.01)


def test_flux_jump_limit_is_where_the_released_heat_equals_the_needed_heat():
    # numerical second route: slab, current density lowered by a small warming
    b, t0, dt = 3.0, 4.2, 1e-3
    a = W.largest_filament(b, t0) / 2
    jc = W.jc_nbti(b, t0)
    dj = jc / (W.tc_nbti(b) - t0) * dt
    n, heat = 20000, 0.0
    for k in range(n):                      # flux crossing x while the profile flattens
        x = (k + 0.5) * a / n
        heat += jc * W.MU0 * dj * (a * x - x * x / 2) * (1 / n)
    assert heat == pytest.approx(W.capacity_nbti(t0) * dt, rel=1e-3)


def test_heat_of_the_wire_agrees_with_chapter_10():
    assert W.heat_nbti(4.2, 7.5) / 1e3 == pytest.approx(46.7)
    assert W.heat_copper(4.2, 7.5) / 1e3 == pytest.approx(6.14, rel=0.12)


def test_magnetization_of_a_round_filament():
    d, jc = 60e-6, 1e10
    assert W.sheet_magnetization(d, jc) == pytest.approx(2 / (3 * math.pi) * jc * d, rel=2e-3)


def test_hysteresis_with_another_integration():
    # B = u^3 removes the steep start at zero field
    n, end = 20000, 5.12 ** (1 / 3)
    s = sum(W.jc_nbti(((k + .5) * end / n) ** 3, 4.2) * 3 * ((k + .5) * end / n) ** 2 for k in range(n)) * end / n
    assert W.hysteresis(5.12, 60e-6, 4.2) == pytest.approx(2 / (3 * math.pi) * 60e-6 * s, rel=0.01)


def test_coupling_grows_with_the_square_of_pitch_and_rate():
    t1, p1 = W.coupling(1e-3, 0.05, 1.2e-10)
    t2, p2 = W.coupling(2e-3, 0.10, 1.2e-10)
    assert t2 == pytest.approx(4 * t1) and p2 == pytest.approx(16 * p1)


def test_stekly_reproduces_the_published_example():
    # BEBC conductor, Bottura 2014: 0.55
    assert W.stekly(3.4e-10, 5700, 176.5e-6, 0.061, 7.4 - 4.2) == pytest.approx(0.55, abs=0.03)


def test_index_rule_by_logarithms():
    # Parizh 2017 (Ic at 1e-4 V/m): 40 %, 65 %, 70 % for n = 15, 30, above 35; other magnet, so only near
    e = 2.5e-9 * 500 / 76000
    for n, published in ((15, 0.40), (30, 0.65), (40, 0.70)):
        f = W.allowed_fraction(e, n, 1e-4)
        assert n * math.log(f) == pytest.approx(math.log(e / 1e-4))
        assert f == pytest.approx(published, abs=0.07)


def test_round_filament_limit_by_direct_sum():
    # second route: potential of small squares of current, logarithmic law, coarse grid
    n, js, pts = 30, 1 / 30, []
    for i in range(n):
        for k in range(n):
            x, y = (i + .5) / n - .5, (k + .5) / n - .5
            if x * x + y * y < .25:
                pts.append((x, y, 1 if x > 0 else -1))
    total = 0.0
    for x, y, s in pts:
        a = sum(-t * math.log((x - u) ** 2 + (y - v) ** 2 or (0.2236 * 2 * js) ** 2) for u, v, t in pts) / (4 * math.pi) * js * js
        total += a * s * js * js
    assert math.sqrt(1 / 12 / (total / (math.pi / 4))) == pytest.approx(W.round_factor(), rel=0.03)


def test_load_line_by_interpolation():
    # the two trials of the lesson
    s = W.B_PEAK / W.I0
    a, b = (W.A_SC * W.jc_nbti(s * i, 4.2) - i for i in (700, 750))
    assert 700 + 50 * a / (a - b) == pytest.approx(W.I0 / W.operating(W.I0, W.B_PEAK, 4.2, W.A_SC)[1], rel=2e-3)


def test_table_interpolation_keeps_the_measured_points():
    assert W.je_table("REBCO", 5) == pytest.approx(1188e6)
    assert W.je_table("Nb3Sn", 5) is None
