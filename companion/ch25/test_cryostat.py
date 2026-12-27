"""Hand calculations and second routes for chapter 25."""
import math

import pytest

from ch10 import cold as C
from ch25 import cryostat as K


def test_band_measured_against_nist_fit():
    # two different materials data sets, both along the fibres; agreement within 10 percent
    fit = lambda a, b: C.integral(lambda T: C.fit(C.K_FIT["epoxy"], T), a, b, 400)  # noqa: E731
    assert K.band(4.2, 50) == pytest.approx(fit(4.2, 50), rel=0.10)
    assert K.band(50, 293) == pytest.approx(fit(50, 293), rel=0.10)


def test_strap_by_hand():
    load, pull, area = K.straps()
    assert load == pytest.approx(3 * 9.80665 * (K.COLD_MASS + 187))
    assert 4 * pull * math.cos(math.radians(45)) == pytest.approx(load)
    assert area < K.DESIGN["radial_straps"][1]
    # an axial jolt is held by the two straps of one end
    assert load / 2 / K.DESIGN["axial_straps"][1] < 200e6


def test_foil_follows_the_fourth_power():
    row = lambda s: K.budget(dict(K.DESIGN, foil=True, shield=s))["blankets"][1]  # noqa: E731
    assert row(50) == pytest.approx(0.26, abs=0.01)
    assert row(100) / row(50) == pytest.approx(16, rel=0.01)


def test_nodes_of_the_map():
    # the maker states 1.8 W at 4.2 K and 1.5 W at 4.2 K
    assert K.capacity_at("1.5 W", 40) == pytest.approx(1.5, abs=0.02)
    assert K.stages("1.8 W", 60, 1.8) == pytest.approx((61.52, 4.06))
    # the maker states 35 W at 50 K for the 1.5 W model
    assert K.stages("1.5 W", 35, 1.5)[0] == pytest.approx(50, abs=1.5)


def test_operating_point_closes():
    s, q, t2, cap = K.operate("1.8 W", K.DESIGN, 0.855)
    t1, again = K.stages("1.8 W", q[0] / 0.855, q[1] / 0.855)
    assert t1 + 2 == pytest.approx(s, abs=1e-3) and again == pytest.approx(t2)
    assert cap > q[1] and t2 < 4.2


def test_lead_minimum_two_routes():
    # Wiedemann-Franz with a constant against conductivity and resistivity of copper
    low = min(q for _, q in K.lead_curve())
    assert K.lead_minimum(293, 4.2) == pytest.approx(45.8e-3, rel=2e-3)
    assert low / 500 == pytest.approx(K.lead_minimum(293, 4.2), rel=0.10)


def test_lead_profile_by_integration():
    # march the two first-order equations through the best lead and reach 293 K with no heat entering
    shape, qc = min(K.lead_curve(), key=lambda r: r[1])
    T, q, n = 4.2, qc, 200000
    h = shape / n
    for _ in range(n):
        k, r = C.k_copper(100, min(T, 300)), C.resistivity(T, 100)
        T, q = T + h * q / k, q - 500 ** 2 * r * h
    assert T == pytest.approx(293, abs=3) and abs(q) < 1.0


def test_shell_against_the_general_formula():
    # von Mises for hydrostatic pressure, minimum over the number of waves
    E, t, D, L, nu = 200e9, 8e-3, 2.1, 1.8, 0.3
    r = math.pi * D / 2 / L
    best = min(2 * E * (t / D) / (n * n - 1 + r * r / 2) * (
        1 / ((n / r) ** 2 + 1) ** 2 + (t / D) ** 2 / (3 * (1 - nu ** 2)) * ((n * n + r * r) ** 2 - 2 * n * n + 1))
        for n in range(2, 20))
    assert K.collapse_short(E, t, D, L) == pytest.approx(best, rel=0.10)


def test_hold_steady_state():
    # without cooling by the vapour and with a very light load the balance of energy closes
    days, rows = K.hold(dict(K.DESIGN, shield=42.8), 1000, 1.0)
    _, s, cold, _ = rows[-1]
    warm, c = K.total(K.budget(dict(K.DESIGN, shield=s), off=True))
    assert warm - c == pytest.approx(c / C.L_HE * C.gas_he(s), rel=0.05)
    assert days == pytest.approx(1000 / (sum(r[2] for r in rows) / len(rows) * 33.7), rel=0.01)
