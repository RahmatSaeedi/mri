import cmath
import math

import numpy as np
import pytest

import ch08.matter as m


def test_exact_ball_and_first_order():
    h, b, mag = m.inside(4.0, 1 / 3)
    assert b == pytest.approx(3 * 5 / 7)                      # 3 mu_r / (mu_r + 2)
    assert b == pytest.approx(h + mag)
    assert m.inside(1e-6, 1 / 3)[1] - 1 == pytest.approx(2e-6 / 3, rel=1e-4)


def test_ball_by_bound_currents():
    """Second route: a ball of magnetization M is a set of rings with K = M sin(theta). Biot-Savart, no poles."""
    u, w = np.polynomial.legendre.leggauss(80)
    def axis(z):
        rho, zz = np.sqrt(1 - u * u), u
        # dl = d(theta) = du / rho; ring current = M rho * du/rho = M du
        return float(np.sum(w * rho**2 / 2 / (rho**2 + (z - zz) ** 2) ** 1.5))
    assert axis(0.0) == pytest.approx(2 / 3, rel=1e-3)        # B = (2/3) mu0 M inside
    assert axis(3.0) == pytest.approx(2 / 3 / 27, rel=1e-3)   # outside: dipole on the axis


def test_wall_magnetization_by_the_same_currents():
    one = m.wall_magnetized(1.0, 3e-3)
    slab = 0.0
    for a, s in ((m.BORE + 3e-3, 1), (m.BORE, -1)):
        x, w = np.polynomial.legendre.leggauss(200)
        z = x * m.LENGTH / 2
        slab += s * float(np.sum(w * m.LENGTH / 2 * a * a / 2 / (a * a + z * z) ** 1.5))
    assert one == pytest.approx(slab, rel=1e-6)
    assert one < 0


def test_neighbour_sum_vanishes():
    """Lorentz: aligned dipoles on a cubic lattice inside a ball give no field at the centre."""
    r = np.arange(-8, 9)
    x, y, z = np.meshgrid(r, r, r)
    d2 = (x * x + y * y + z * z).astype(float)
    keep = (d2 > 0) & (d2 <= 64)
    s = ((3 * z**2 - d2)[keep] / d2[keep] ** 2.5).sum()
    assert abs(s) < 1e-10


def test_skin_depth_copper():
    assert m.skin_depth(1e3, 58e6) == pytest.approx(2.09e-3, rel=2e-3)


def test_skin_profile_numerically():
    """d2E/dx2 = i w mu0 sigma E on a grid against exp(-(1+i) x/delta)."""
    n, length = 800, 10.0
    x = np.linspace(0, length, n + 1)
    h = x[1]
    a = np.diag(np.full(n - 1, -2 / h**2 - 2j)) + np.diag(np.full(n - 2, 1 / h**2), 1) + np.diag(np.full(n - 2, 1 / h**2), -1)
    b = np.zeros(n - 1, complex)
    b[0] = -1 / h**2
    e = np.linalg.solve(a, b)
    assert e[79] == pytest.approx(cmath.exp(-(1 + 1j) * x[80]), rel=2e-3)
    assert cmath.phase(e[79]) == pytest.approx(-1.0, abs=2e-3)      # deeper = later


def test_crossing_time_numerically():
    """Implicit steps of the field in a sheet: the last decay gives d^2 mu0 sigma / pi^2."""
    d, s, n = 5e-3, 2.5e7, 100
    h, dt = d / n, 1e-6
    q = dt / (m.MU0 * s * h * h)
    a = np.diag(np.full(n - 1, 1 + 2 * q)) - np.diag(np.full(n - 2, q), 1) - np.diag(np.full(n - 2, q), -1)
    inv = np.linalg.inv(a)
    v = np.ones(n - 1)
    for _ in range(200):
        v = inv @ v
    last = v[n // 2]
    v = inv @ v
    assert -dt / math.log(v[n // 2] / last) == pytest.approx(m.crossing_time(d, s), rel=1e-2)


def test_tube_time_is_l_over_r():
    a, d, s = 0.45, 5e-3, 2.5e7
    ind, res = m.MU0 * math.pi * a * a, 2 * math.pi * a / (s * d)       # per metre of tube
    assert m.tube_time(a, d, s) == pytest.approx(ind / res)


def test_rings_against_waves_along_the_wall():
    """Rings with inductance and resistance (wall of 1.8 m) against Bessel functions (endless wall)."""
    for name, d in m.WALL.items():
        tau, al = m.wall_modes(m.SIG[name], d)
        for t in (0.0, 1e-3):
            rings = 1 - float(np.sum(al * np.exp(-t / tau)))
            assert rings == pytest.approx(m.endless_wall(m.SIG[name], d, t), abs=0.01)


def test_rings_converge():
    a = m.fraction(m.wall_modes(2.5e7, 5e-3, 180), 1e-3)
    b = m.fraction(m.wall_modes(2.5e7, 5e-3, 360), 1e-3)
    assert a == pytest.approx(b, abs=2e-3)


def test_ramp_formula_by_steps():
    tau, al = m.wall_modes(m.SIG["steel"], 3e-3)
    n = 2000
    s = sum(1 - float(np.sum(al * np.exp(-(1e-3 + m.RAMP * (k + .5) / n) / tau))) for k in range(n)) / n
    assert m.fraction((tau, al), 1e-3) == pytest.approx(s, abs=1e-5)


def test_sign_eddy_field_opposes():
    for name, d in m.WALL.items():
        f = [m.fraction(m.wall_modes(m.SIG[name], d), t) for t in (0, 1e-3, 1e-2, 1)]
        assert f == sorted(f) and f[0] < 1 and f[-1] == pytest.approx(1, abs=1e-9)


def test_pre_emphasis():
    ap, tp = m.pre_emphasis(.05, 8e-3)
    dt = 1e-5
    out = m.respond([1 + ap * math.exp(-k * dt / tp) for k in range(3000)], dt, .05, 8e-3)
    assert max(abs(x - 1) for x in out) < 1e-4
    bad = m.respond([1 + .05 * math.exp(-k * dt / 8e-3) for k in range(3000)], dt, .05, 8e-3)
    assert max(abs(x - 1) for x in bad) > 2e-3


def test_wire_limits():
    f = 1 / (math.pi * m.MU0 * 58e6 * 1e-6)                    # delta = 1 mm
    assert m.wire_ratio(0.1e-3, f, 58e6) == pytest.approx(1, abs=1e-4)
    assert m.wire_ratio(10e-3, f, 58e6) == pytest.approx(5.25, rel=2e-2)


def test_tissue_against_facts():
    g = m.wave_number(m.F_CLIN, .719, 63.5)
    assert 2 * math.pi / g.imag == pytest.approx(.245, abs=1e-3)
    metal = m.wave_number(1e3, 58e6, 1)
    assert 1 / metal.real == pytest.approx(m.skin_depth(1e3, 58e6))


def test_shells_reduce_to_the_wall():
    for name, d in m.WALL.items():
        one = m.shell_modes([(m.BORE + d / 2, d, m.SIG[name], m.LENGTH)], 360)
        assert m.fraction(one, 1e-3) == pytest.approx(m.fraction(m.wall_modes(m.SIG[name], d), 1e-3), abs=1e-6)


def test_cold_shield_against_waves():
    """Rings (1.8 and 1.7 m) against endless tubes; and the shield must make it worse."""
    for name, d in m.WALL.items():
        tau, al = m.with_shield(name)
        for t in (1e-3, 1e-2):
            rings = 1 - float(np.sum(al * np.exp(-t / tau)))
            waves = m.endless_shells([(m.BORE + d / 2, d, m.SIG[name]), m.SHIELD[:3]], t)
            assert rings == pytest.approx(waves, abs=0.02)
        assert m.fraction((tau, al), 1e-3) < m.fraction(m.wall_modes(m.SIG[name], d), 1e-3)


def test_tube_gain_thin_limit():
    """Thin tube: 1 / sqrt(1 + (w tau)^2), the L/R circuit."""
    w = 2 * math.pi * 100
    tau = m.tube_time(.35, 35e-6, 58e6)
    assert m.tube_gain(.35, 35e-6, 58e6, 100) == pytest.approx(1 / math.sqrt(1 + (w * tau) ** 2), rel=1e-3)
