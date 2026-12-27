"""Checks of Chapter 20 against hand calculations and second routes."""
import math
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from ch20 import price as P  # noqa: E402
from ch20 import requirements as R  # noqa: E402
from ch22 import field as F  # noqa: E402


@pytest.fixture(scope="module")
def coils():
    return R.clinical_coils()


def test_body_resistance_by_direct_integration():
    """Circular electric field E = w B1 s / 2 around the axis of B1; s = distance from that axis."""
    w, b1, a, sigma = 2 * math.pi * 2.129e6, R.MU0 / 0.28, 0.09, 0.5
    r = (np.arange(400) + 0.5) * a / 400
    c, wc = np.polynomial.legendre.leggauss(20)
    e2 = (w * b1 / 2) ** 2 * (r[:, None] ** 2) * (1 - c**2)
    power = 0.5 * sigma * np.sum(e2 * 2 * math.pi * r[:, None] ** 2 * wc) * a / 400     # peak amplitude
    assert 2 * power == pytest.approx(R.resistances(0.05)[1], rel=2e-3)


def test_snr_limits():
    assert R.slope(0.001) == pytest.approx(7 / 4, abs=0.01)
    assert R.slope(7.0) == pytest.approx(1.0, abs=0.01)
    assert 60 < R.snr(3) / R.snr(0.05) < 60**1.75


def test_field_choice_by_hand():
    assert R.scan_time(3.0) == pytest.approx(12 / (4 * 650 / 840))
    b = R.smallest_field()
    t1 = 0.650 * (b / 1.5) ** (math.log(840 / 650) / math.log(2))
    assert 12 / ((b / 1.5) ** 2 * 0.650 / t1) == pytest.approx(5.0)


def test_single_terms():
    assert R.zonal_ratio(2)[0] == pytest.approx(1.5 * math.sqrt(5), rel=1e-4)
    assert R.zonal_ratio(2)[1] == pytest.approx(1.5 * math.sqrt(5) * math.sqrt(7 / 3), rel=1e-4)


def test_volume_rms_with_random_points(coils):
    rng = np.random.default_rng(1)
    p = rng.uniform(-0.225, 0.225, (60000, 3))
    p = p[(p**2).sum(1) < 0.225**2][:20000]
    b = F.field(coils, np.hypot(p[:, 0], p[:, 1]), p[:, 2])[0]
    assert 1e6 * b.std() / 3 == pytest.approx(R.deviation_numbers(coils, 0.225)[2], rel=0.05)


def test_drift_and_ghosts():
    # exact decay of the current in one hour against the linear rule
    assert 1e6 * (1 - math.exp(-3600 * 2.457e-9 / 88.45)) == pytest.approx(R.ppm_per_hour(2.457e-9, 88.45), rel=1e-6)
    assert R.ppm_per_hour(2.457e-9, 88.45) == pytest.approx(0.1, rel=1e-3)
    assert R.ghost(0.02) == pytest.approx(0.02, rel=1e-3)
    assert R.ghost_sine(0.02, 9) == pytest.approx(0.01, rel=1e-3)


def test_screening_by_flux(coils):
    """dI = - dB flux / L with the flux of a uniform field counted turn by turn."""
    share, _, w = R.screening(coils)
    inductance = 2 * w / 500**2
    d_i = -R.flux_of_uniform_field(coils, 500) / inductance          # per tesla outside
    assert 1 + 3.0 * d_i / 500 == pytest.approx(share, abs=2e-3)


def test_dipole_distance():
    assert R.dipole_distance(4.96e6, 0.5e-3) == pytest.approx((2e-7 * 4.96e6 / 0.5e-3) ** (1 / 3))
    x = R.dipole_distance(4.96e6, 0.5e-3, axis=False)
    assert x / R.dipole_distance(4.96e6, 0.5e-3) == pytest.approx(2 ** (-1 / 3))


def test_price_scales_with_field():
    """Without a limit on the stray field and with free current density the coils would only scale;
    the real check: 1.5 T needs less than a quarter of the energy, because the windings are thinner."""
    a, b = P.page(field=1.5, stray=None), P.page(stray=None)
    assert a[0] < b[0] / 4


def test_price_is_a_real_magnet():
    e, _ = P.page(field=1.5)
    assert 2.0 < e < 4.0                                             # published range for 1.5 T (Cosmus 2011)
    assert P.page(field=3.3, bore=0.77, length=1.44, sphere=0.495, stray=(2.7, 4.5), deviation=7.2) is None


def test_floors_by_hand():
    """Centre 1.0 m above the floor, slab 0.3 m, storey 2.9 m, 0.9 mT line at 2.558 m."""
    lower, ceiling, upper = R.floors(2.558)
    assert lower == pytest.approx(4.2 - 2.558) and lower < 1.75      # the head of a standing adult is inside
    assert ceiling == pytest.approx(1.258)
    assert upper == pytest.approx(0.358) and upper > 0               # the zone enters the upper floor
    assert R.floors(2.558, height=3.9)[2] < 0                        # only a much higher storey avoids that


def test_line_reaches_the_floors(coils):
    """Second route: the field itself at the two heights, straight above and below the centre."""
    for y in (1.0 + 0.3 + 1.258, 1.9 + 0.3 + 0.358):
        bz, br = F.field(coils, np.array([y]), np.array([0.0]))
        assert 1e3 * math.hypot(bz[0], br[0]) == pytest.approx(0.9, rel=0.01)


def test_loss_model_of_chapter_32():
    from ch32 import coil
    for b in (0.05, 3.0):
        f = 42.577e6 * b
        radiation = 20 * math.pi**2 * (2 * math.pi * f * 0.14 / coil.C0) ** 4      # absent inside the RF screen
        assert R.full_coil_resistance(b) == pytest.approx(coil.coil_resistance(0.14, 2e-3, f) - radiation, rel=3e-3)
    assert R.full_equal_noise_field() == pytest.approx(0.24, abs=0.005)
    assert R.full_snr(3.0) / R.full_snr(0.05) == pytest.approx(175, abs=2)


def test_lift():
    assert R.lift_distance(36.7) == pytest.approx(15.0, abs=0.1)
    assert R.lift_distance(4000) == pytest.approx(3.15, abs=0.01)


def test_deviation_is_worth_little_diameter():
    """10 % in ppm is worth 1.1**(1/11.6) = 0.8 % in diameter: both steps must cost about the same."""
    base = P.page()[0]
    ppm, sphere = P.page(deviation=7.2)[0] / base - 1, P.page(sphere=0.45 * 1.1 ** (1 / 11.6))[0] / base - 1
    assert ppm == pytest.approx(sphere, abs=0.003) and ppm < 0.01


def test_no_solution_and_its_condition():
    assert P.page(bore=0.77, length=1.44, sphere=0.495) is None
    assert P.page(**P.SIX, density=140e6) is None
    assert P.page(**P.SIX, density=150e6) is not None
