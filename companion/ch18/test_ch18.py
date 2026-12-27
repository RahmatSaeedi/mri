"""Tests of chapter 18 by other routes than the programs themselves."""
import json
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bookdata import handover_path  # noqa: E402
from ch18 import accel as a  # noqa: E402
from ch18 import coils as co  # noqa: E402
from ch34 import array as ar  # noqa: E402
from ch34 import sphere as sp  # noqa: E402


def test_field_equals_chapter_34():
    b, axes, al = co.ball(), ar.directions(8), sp.loop_angle(8)
    p = np.array([[.01, .02, -.03], [.05, -.04, .02], [0, 0, .001]])
    one = sp.receive(b, al, axes, p)
    np.testing.assert_allclose(co.receive(b, al, axes, p), one, rtol=1e-10)
    # a covariance has only positive eigenvalues
    low = co.array(8)[2]
    assert np.linalg.eigvalsh(low @ low.T).min() > 0


def test_hand_examples():
    x, U, g = a.unfold([[1, .5], [.5, 1]], [5, 4])
    np.testing.assert_allclose(x, [4, 2])
    np.testing.assert_allclose(U, [[4 / 3, -2 / 3], [-2 / 3, 4 / 3]])
    np.testing.assert_allclose(g, 1.25 / .75)                       # (1 + p^2) / (1 - p^2)
    x, U, g = a.unfold([[1, .5, 0], [.5, 1, .5], [0, .5, 1]], [5, 7, 7])
    np.testing.assert_allclose(x, [4, 2, 6], atol=1e-12)
    np.testing.assert_allclose(np.linalg.norm(U, axis=1), np.sqrt([3.5, 6, 3.5]))


def test_g_is_one_over_sine():
    rng = np.random.default_rng(1)
    C = rng.normal(size=(6, 2)) + 1j * rng.normal(size=(6, 2))
    cos = abs(np.vdot(C[:, 0], C[:, 1])) / np.linalg.norm(C[:, 0]) / np.linalg.norm(C[:, 1])
    np.testing.assert_allclose(a.unfold(C, np.zeros(6))[2], 1 / math.sqrt(1 - cos ** 2))


def test_g_map_against_direct_solution():
    p, m = co.grid(24, 24, (0.0,))
    c = co.maps(16, p, m)
    g = co.geometry(c, m, co.lattice(2, 1))
    i, j = 5, 11
    C = np.stack([c[i, j, 0], c[(i + 12) % 24, j, 0]], 1)
    if not m[(i + 12) % 24, j, 0]:
        C = C[:, :1]
    np.testing.assert_allclose(g[i, j, 0], a.unfold(C, np.zeros(16))[2][0])


def test_lattice_is_dual_to_the_pattern():
    """The point spread of a shifted pattern has its peaks where lattice() says."""
    s = np.zeros((12, 12))
    for j in range(0, 12, 2):
        s[(j // 2) % 2::2, j] = 1
    psf = abs(np.fft.ifft2(s))
    found = {(int(i), int(j)) for i, j in zip(*np.where(psf > .5 * psf.max()))}
    want = {(round(x * 12) % 12, round(y * 12) % 12) for x, y in co.lattice(2, 2, 1, "y")}
    assert found == want


def test_grappa_small_example():
    M, d1, d2, w, guess, true = a.tiny()
    # four equations with targets -2 ... 1 need the lines -3 ... 2 only; line 3 is index 6
    S = np.array([[d1[i - 1], d2[i - 1], d1[i + 1], d2[i + 1]] for i in (1, 2, 3, 4)])
    assert abs(abs(np.linalg.det(S)) - 286) < 1e-6 and max(1, 2, 3, 4) + 1 < 6
    np.testing.assert_allclose(w, [.25, .25, 1, -1], atol=1e-10)
    assert abs(guess - true) < 1e-10


def test_scatter_of_unfolded_noise():
    rng = np.random.default_rng(2)
    psi = np.array([[1, .28], [.28, 1]])
    C = np.array([[1, .5], [.5, 1]])
    n = np.linalg.cholesky(psi) @ rng.normal(size=(2, 200000))
    x = a.unfold(C, n, psi)[0].real
    assert abs(x[0].std() / math.sqrt(np.linalg.inv(C.T @ np.linalg.solve(psi, C))[0, 0]) - 1) < .01


def test_wavelet_and_threshold():
    x = np.random.default_rng(3).normal(size=(a.NX, a.NY)) + 0j
    np.testing.assert_allclose(a.haar(a.haar(x), True), x, atol=1e-12)
    np.testing.assert_allclose(np.linalg.norm(a.haar(x)), np.linalg.norm(x))
    # soft threshold is the minimum of (z - v)^2 / 2 + t |z|, found by search
    z = np.linspace(-5, 5, 100001)
    for v in (3.0, .4, -2.0):
        best = z[((z - v) ** 2 / 2 + 1.0 * abs(z)).argmin()]
        assert abs(best - a.soft(np.array([v]), 1.0)[0]) < 1e-3


def test_time_and_noise_of_the_protocol():
    with open(handover_path("ch18"), encoding="utf-8") as fh:
        h = {k: v["value"] for k, v in json.load(fh).items()}
    assert h["clinic_fast_calibration_time"] + h["clinic_fast_mprage_scan_time"] + h["clinic_fast_flair_scan_time"] < a.STILL
    # scaling by hand: volume, square root of the lines, geometry factor
    white, grey = (json.load(open(handover_path("ch16"), encoding="utf-8"))[f"clinic_mprage_signal_{t}"]["value"] for t in ("white", "grey"))
    seconds = 224 * 42 * .004
    want = 65 * (white - grey) * 2 * math.sqrt(seconds)               # g at 84 mm is 1.00
    assert abs(h["clinic_fast_mprage_wg_centre"] / want - 1) < .01
    # the plan holds over the whole range that is honest for kappa
    assert h["clinic_snr_unit_needed"] < a.KAPPA_RANGE[0]
    assert h["clinic_fast_first_two_time_idle"] < a.STILL


def test_published_array_of_chapter_34():
    with open(handover_path("ch34"), encoding="utf-8") as fh:
        h = json.load(fh)
    axes, al, low = co.array(8)
    cov = low @ low.T
    np.testing.assert_allclose(cov / cov[0, 0], h["array8_covariance"]["value"], atol=2e-3)
    s = np.array(h["array8_sensitivity"]["value"])     # its centre is the point z = 0.1 mm
    mine = co.receive(co.ball(), al, axes, np.array([[0, 0, 1e-4], [.07, 0, 0], [0, .07, 0]])) * 1e6
    np.testing.assert_allclose(mine, s[..., 0] + 1j * s[..., 1], atol=2e-3)
