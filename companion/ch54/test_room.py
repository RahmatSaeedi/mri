"""Known answers and second ways for chapter 54."""
import math
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import room as R  # noqa: E402
from bookdata import read  # noqa: E402


def printed(name):
    with open(os.path.join(R.HERE, "expected", name + ".txt"), encoding="utf-8") as fh:
        return " ".join(fh.read().split())


def test_numbers_of_other_chapters():
    assert read("ch36", "clinical_noise") == read("ch34", "noise_power_200khz") == -120.5
    assert read("ch36", "bench_noise") == -129.7
    assert read("ch36", "clinical_image_bandwidth") == 2e5 and read("ch36", "bench_image_bandwidth") == 2e4
    assert R.clinical_loop()[1] == pytest.approx(13.23, abs=0.005)
    assert R.skin_depth(R.F_CLIN) == pytest.approx(read("ch08", "copper_skin_depth_clinical"), rel=2e-3)
    assert R.skin_depth(R.F_BENCH) == pytest.approx(read("ch08", "copper_skin_depth_bench"), rel=2e-3)
    assert [read("ch22", "clinical_stray_" + k) for k in ("axial_05mT", "radial_05mT", "axial_09mT", "radial_09mT")] == [4.71, 2.742, 4.161, 2.558]
    assert [read("ch24", k) for k in ("stray_09mT_quench_axial", "stray_09mT_quench_radial", "gas_flow", "time_to_20mT_button")] == [4.56, 3.0, 11.8, 23]
    assert [1e3 * read("ch28", "clinical_wall_plate_" + k) for k in ("corridor", "corridor_poor_steel")] == [pytest.approx(0.85, abs=0.005), pytest.approx(1.16, abs=0.005)]
    assert read("ch20", "clinical_lift_distance") == 15 and read("ch26", "bench_magnet_stray_09mT_largest") == 0.597
    assert [read("ch25", k) for k in ("boiloff_cooler_off", "vacuum_loss_mass_flow")] == [98, 5.5]


def test_lines_of_chapter_22_come_out_again():
    t = printed("i_magnet")
    assert "0.9 mT: axis 4.16 m, sideways 2.56 m" in t and "0.5 mT: axis 4.71 m, sideways 2.74 m" in t


def test_allowed_line_in_a_simulated_image():
    """Noise plus a steady wave of random phase in every row: its column becomes 5 % noisier."""
    rng, n, rms = np.random.default_rng(1), 256, []
    area, r = R.clinical_loop()
    e = R.allowed_field(R.F_CLIN, area, r, -120.5, 2e5)
    power = (2 * math.pi * R.F_CLIN * e / R.C0 * area) ** 2 / (4 * r)
    noise = 10 ** (-12.05) * 1e-3                             # W in the whole band = variance of one sample
    for _ in range(60):
        k = rng.normal(size=(n, n, 2)) @ [1, 1j] * math.sqrt(noise / 2)
        k = k + math.sqrt(power) * np.exp(2j * np.pi * (rng.random((n, 1)) + 40 * np.arange(n) / n))
        im = np.fft.fft2(k)
        rms.append(np.mean(np.abs(im[:, 40]) ** 2) / np.mean(np.abs(im[:, 100:200]) ** 2))
    assert math.sqrt(np.mean(rms)) == pytest.approx(1.05, abs=0.012)


def test_sheet_against_two_half_sheets_and_the_thin_rule():
    for f in (R.F_CLIN, R.F_BENCH):
        k = (1 + 1j) / R.skin_depth(f)
        eta, t = k / R.COPPER, 2e-5
        half = np.array([[np.cosh(k * t / 2), eta * np.sinh(k * t / 2)], [np.sinh(k * t / 2) / eta, np.cosh(k * t / 2)]])
        assert R.insertion_loss(half @ half, R.Z0, R.Z0) == pytest.approx(R.sheet_loss(f, t), abs=1e-6)
        assert R.sheet_loss(f, 1e-6) == pytest.approx(R.db(R.Z0 * R.COPPER * 1e-6 / 2), abs=0.1)


def test_square_hole_and_convergence():
    a = R.holes_static([(0, 0, 1, 1)], 24, 24)[2]
    assert a == pytest.approx(0.260, rel=0.005)             # value that finer cells approach
    assert R.alpha_ellipse(2, 1.9999) == pytest.approx(4 / 3, rel=1e-3)
    assert R.holes_static(R.SLOT, 60, 8)[2] == pytest.approx(R.holes_static(R.SLOT, 100, 14)[2], rel=5e-3)
    assert R.alpha_ellipse(0.1, 1e-3) == pytest.approx(math.pi * 1e-3 / 24 / (math.log(400) - 1), rel=1e-3)


def test_no_flux_through_any_hole():
    cells, s, _ = R.holes_static(R.HOLES[:4], 8, 8)
    area = (cells[:, 1] - cells[:, 0]) * (cells[:, 3] - cells[:, 2])
    flux = (s * area).reshape(4, -1)
    assert np.all(np.abs(flux.sum(1)) < 1e-9 * np.abs(flux).sum())


def test_wire_impedance_reciprocity_ampere_and_power():
    lam = R.C0 / R.F_CLIN
    w = R.Wire(lam / 2, 1e-7 * lam, R.F_CLIN, 60)
    i = w.driven()
    z = 1 / i[w.mid]
    assert z.real == pytest.approx(75, abs=4) and z.imag == pytest.approx(43, abs=3)      # thin half-wave dipole 73.1 + 42.5i
    assert w.in_field()[w.mid] == pytest.approx(np.sum(i) * np.sum(w.weight * w.shape), rel=1e-9)
    assert 2 * math.pi * 1e-3 * abs(w.h(i, 1e-3, w.d)) == pytest.approx(abs(i[w.mid + 1]), rel=0.02)
    th, wt = np.polynomial.legendre.leggauss(60)
    far = 200 * lam
    p = sum(q * abs(w.h(i, far * math.sqrt(1 - c * c), far * c)) ** 2 for c, q in zip(th, wt)) * R.Z0 / 2 * 2 * math.pi * far**2
    assert p == pytest.approx(i[w.mid].real / 2, rel=0.01)


def test_slot_by_two_ways():
    for r in (1.0, 3.0):
        assert R.slot_loss(0.05, 1e-3, R.F_CLIN, r) == pytest.approx(R.slot_loss_static(R.alpha_ellipse(0.05, 1e-3), R.F_CLIN, r), abs=2)


def test_pipe():
    d, length = 0.05, 0.3
    kc = 1.8411838 / (d / 2)
    alpha = math.sqrt(kc**2 - (2 * math.pi * R.F_CLIN / R.C0) ** 2)
    assert R.pipe_loss(d, length, R.F_CLIN) == pytest.approx(20 * alpha * length * math.log10(math.e), rel=1e-6)
    assert R.pipe_loss(d, length, 5e9) == 0


def test_filters_by_hand():
    good = R.insertion_loss(R.shunt(R.capacitor(1e-9, 0, R.F_CLIN, 0)))
    assert good == pytest.approx(10 * math.log10(1 + (25 * 2 * math.pi * R.F_CLIN * 1e-9) ** 2), abs=1e-9)
    # a wire bonded to nothing: through the wall and back must carry the same base current
    a = R.through_wall(1.0, 1.0, R.F_CLIN, np.eye(2), 1.0, 1.0)[0]
    w = R.Wire(2.0, R.WIRE, R.F_CLIN)
    assert a == pytest.approx(abs(w.in_field()[w.mid]) / 2, rel=1e-9)


def test_modes_and_spread():
    m = R.box_modes(R.ROOM, 3e8)
    v = np.prod(R.ROOM)
    assert m[0] == pytest.approx(R.C0 / 2 * math.hypot(1 / 7, 1 / 7), rel=1e-12)
    assert len(m) == pytest.approx(8 * math.pi * v * 3e8**3 / 3 / R.C0**3, rel=0.06)
    rng = np.random.default_rng(3)
    p = np.abs(np.exp(2j * np.pi * rng.random((40000, 60))) @ (rng.normal(size=60) / 1)) ** 2
    lo, hi = R.many_waves_spread()
    assert 10 * np.log10(np.quantile(p, 0.05) / p.mean()) == pytest.approx(lo, abs=0.5)
    assert 10 * np.log10(np.quantile(p, 0.95) / p.mean()) == pytest.approx(hi, abs=0.4)


def test_subtraction_rule():
    got = R.cancel(10, 10, 1, 1, np.random.default_rng(2), 40000)
    assert got == pytest.approx(math.sqrt(1 + 100 / 101), rel=0.02)


def test_numbers_printed_in_the_text():
    assert "field 0.204 uV/m" in printed("a_need") and "needs 84.6 dB" in printed("a_need")
    assert "through the pipe: 5.18 uA, 16.2 dB, field 544 uV/m" in printed("g_answer")
    assert "ratio 78, 37.8 dB" in printed("c_slot")


def exact_rod(b, a, ec, guess):
    """Slowest wave of a rod in an ideal pipe, field equations in both parts: loss in Np/m."""
    from scipy.optimize import root
    from scipy.special import jv, yv
    k = 2 * math.pi * R.F_CLIN / R.C0

    def miss(v):
        g = v[0] + 1j * v[1]
        h1, h0 = np.sqrt(k * k * ec + g * g + 0j), np.sqrt(k * k + g * g + 0j)
        z0 = jv(0, h0 * a) * yv(0, h0 * b) - yv(0, h0 * a) * jv(0, h0 * b)
        z1 = jv(1, h0 * a) * yv(0, h0 * b) - yv(1, h0 * a) * jv(0, h0 * b)
        q = ec / h1 * jv(1, h1 * a) / jv(0, h1 * a) - z1 / (h0 * z0)
        return [q.real, q.imag]
    r = root(miss, [guess, guess], tol=1e-10)
    assert r.success
    return abs(r.x[0])


def test_hose_against_the_field_equations():
    for kind in ("salt", "tap"):
        for hose in (0.008, 0.012, 0.02):
            line = R.hose_loss(0.05, hose, 0.3, R.F_CLIN, *R.WATER[kind])
            ec = R.wet(*R.WATER[kind], R.F_CLIN)
            assert exact_rod(0.025, hose / 2, ec, line / 0.3 / 8.686) * 0.3 * 8.686 == pytest.approx(line, abs=2.5)
    assert R.hose_loss(0.05, 0.004, 0.3, R.F_CLIN, 1, R.COPPER) < 0.1          # a metal wire: no loss
    assert R.filled_pipe_loss(0.05, 0.3, R.F_CLIN, 1, 0) == pytest.approx(R.pipe_loss(0.05, 0.3, R.F_CLIN), rel=1e-9)


def test_wings_of_the_line_in_a_transform():
    for off in (-105.0, 20.5):
        t = np.arange(256)
        col = np.abs(np.fft.fft(np.exp(2j * np.pi * (off + 0.04) * t / 256))) / 256 * 10 ** (59 / 20)
        assert R.line_columns(59, off + 0.04) == np.sum(col > 1)


def test_net_against_a_sheet_of_small_holes():
    """Window net: the reactance rule against holes in step, solved with their neighbours."""
    p, open_side, n = 2e-3, 1.5e-3, 5
    holes = [((i - 2) * p, (j - 2) * p, open_side, open_side) for i in range(n) for j in range(n)]
    cells, s, _ = R.holes_static(holes, 6, 6)
    area = (cells[:, 1] - cells[:, 0]) * (cells[:, 3] - cells[:, 2])
    x = (cells[:, 0] + cells[:, 1]) / 2
    middle = slice(12 * 36, 13 * 36)
    alpha = float(np.sum(s[middle] * area[middle] * x[middle]))
    loss = -R.db(2 * (2 * math.pi * R.F_CLIN / R.C0) * alpha / p**2)
    assert loss == pytest.approx(R.grid_loss(p, p - open_side, R.F_CLIN), abs=3)


def test_numbers_of_the_examples():
    a = 10 ** (-85 / 20) * 3 * math.pi / (2 * math.pi * R.F_CLIN / R.C0) ** 2
    ell = 0.14
    for _ in range(20):
        ell = (24 * a * (math.log(4 * ell / 1e-3) - 1) / math.pi) ** (1 / 3)
    assert ell == pytest.approx(0.144, abs=0.0015)
    assert R.mix_oxygen(20, 142.1) == pytest.approx(18.8, abs=0.05)
    assert 32 * 5 == pytest.approx(159, abs=1.1)
    assert R.db(1.028e-3) == pytest.approx(-59.8, abs=0.05)
