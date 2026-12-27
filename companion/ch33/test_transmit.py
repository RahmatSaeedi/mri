"""Tests of chapter 33: every solver against a second route or a published coil."""
import math

import numpy as np
from scipy.special import jv

from ch33 import transmit as t
from ch33.cage import MU0, PI, Cage, electric_energy, field_at, minus, plus, solve


def test_wires_give_the_circle_harmonics():
    # n wires: beside the wanted field only the powers u^(n-2), u^n, ... appear
    for n in (6, 8, 16):
        err = np.max(np.abs(t.wires_field(n, 0.4, np.linspace(0, 6.28, 400)) - 1))
        assert 0.8 < err / 0.4**(n - 2) < 1.4


def test_cage_against_biot_savart():
    n, a, length = 16, 0.36, 0.49
    sol = solve(Cage(a, length, n, 0.005, 0.005), 1e5, charges=False)
    b = np.zeros(2, complex)
    for k in range(n):
        p = 2 * PI * k / n
        b += np.exp(1j * p) * 2e-7 / a * (length / 2) / math.hypot(a, length / 2) * np.array([math.sin(p), -math.cos(p)])
    m = 4800
    ph = (np.arange(m) + 0.5) * 2 * PI / m
    cur = np.exp(1j * (np.floor(ph / (2 * PI / n)) + 0.5) * 2 * PI / n) / (2 * math.sin(PI / n)) * (-1j)
    for sg in (1, -1):
        d3 = math.hypot(a, length / 2)**3
        dl = a * 2 * PI / m
        b[0] += np.sum(1e-7 * np.cos(ph) * dl * (-sg * length / 2) * cur * sg) / d3
        b[1] += np.sum(1e-7 * np.sin(ph) * dl * (-sg * length / 2) * cur * sg) / d3
    want = max(abs(b[0] - 1j * b[1]), abs(b[0] + 1j * b[1])) / 2
    got = max(plus(field_at(sol, 1e-4, 0.0)), minus(field_at(sol, 1e-4, 0.0)))
    assert abs(got / want - 1) < 0.01


def test_power_balance():
    # power that leaves the coil arrives as heat in the phantom: integral of sigma |E|^2 / 2
    s = solve(Cage(0.36, 0.49, 16, 0.07, 0.10, 0.38, [(0.15, 0.7, 60.0)]), t.F_CLIN)
    r = np.linspace(0.0025, 0.1475, 30)
    z = np.linspace(-1.0, 1.0, 81)
    phi = np.linspace(0, 2 * PI, 16, endpoint=False)
    tot = 0.0
    for ri in r:
        for zi in z[40:]:
            f = field_at(s, ri, phi, zi)
            e2 = np.mean(sum(np.abs(f[k])**2 for k in ("Ex", "Ey", "Ez")))
            tot += (1 if zi == 0 else 2) * 0.5 * 0.7 * e2 * 2 * PI * ri * 0.005 * 0.025
    assert abs(tot / (s["R"] / 2) - 1) < 0.03


def test_built_coil_of_kemper():
    c = [solve(Cage(.0415, length, 12, .005, .010, .055), 3e8, kind="low")["C"] for length in (.058, .068)]
    assert max(c) > 2.2e-12 and min(c) < 2.35e-12 * 1.05 and min(c) > 2.0e-12


def test_loaded_coil_of_general_electric():
    q = t.fitted_q()
    assert abs(t.efficiency(t.ge(False), q) / 0.243e-6 - 1) < 1e-3
    assert 0.75 < t.efficiency(t.ge(True), q) / 0.154e-6 < 1.0             # the model asks for more power, not for less
    drop = plus(field_at(t.ge(False), 1e-4, 0., .225)) / plus(field_at(t.ge(False), 1e-4, 0.))
    assert abs(drop - 0.5) < 0.04


def test_energy_outside_the_capacitors():
    # Two routes to the share of the capacitors: integral of |E|^2 over the space in the shield, and the slope of C(f).
    # A ladder without the charge on the strips has the share 1 and fails here.
    s = t.body_coil()
    caps = 32 * 0.25 * s["ring"]**2 / ((2 * PI * t.F_CLIN)**2 * s["C"])
    share = caps / (caps + electric_energy(s))
    assert abs(share / t.capacitor_share() - 1) < 0.005
    assert 0.80 < share < 0.85


def test_one_wrong_capacitor():
    c = np.full((16, 2), t.body_coil()["C"])
    assert t.split(c) < 200
    f, _ = t.ladder(1.05 * c)                                        # all of them wrong: the wave solution knows the answer
    assert abs(np.min(np.abs(f / t.mode_frequency(t.COIL, 1, 1.05 * c[0, 0], 1.25e8) - 1))) < 5e-4
    c[3, 1] *= 1.02
    assert abs(t.split(c) / (0.02 / 32 * t.capacitor_share() * t.F_CLIN) - 1) < 0.05


def test_slice_against_bessel():
    # The edge of the round body is a staircase of cells, so the error falls with the cell, though not smoothly:
    # J2 part 0.027 at 10 mm, 0.011 at 5 mm (used in the chapter), 0.006 at 3 mm. The finer grid gets the tighter limit.
    k = np.sqrt((2 * PI * t.F_CLIN)**2 * MU0 * (63.5 / (MU0 * t.C0**2) - 1j * .719 / (2 * PI * t.F_CLIN)))
    err = {}
    for h in (.010, .005, .003):
        s = t.Slice(t.F_CLIN, .36, .38, 16, t.ellipse(.15, .15, *t.MUSCLE), h)
        p, m, _ = s.drive(s.turning())
        c, n = len(s.g) // 2, int(round(.135 / h)) + 1
        r, one = s.g[c:c + n], abs(p[c, c])
        err[h] = max(np.max(np.abs(np.abs(f[c:c + n, c]) / one - np.abs(jv(o, k * r)))) for f, o in ((p, 0), (m, 2)))
    assert err[.003] < err[.005] < err[.010]
    assert err[.005] < 0.015 and err[.003] < 0.008


def test_grid_of_the_abdomen():
    a, b = t.abdomen(), t.abdomen(h=0.004)
    ra, rb = t.report(a, a.turning()), t.report(b, b.turning())
    assert abs(ra["cv"] - rb["cv"]) < 0.02 and abs(ra["lo"] - rb["lo"]) < 0.03


def test_match():
    for r in (119.0, 297.0):
        xs, xl = t.l_match(r)
        z = 1 / (1 / r + 1j / xs) + 1j * xl                          # shunt capacitor, series inductor
        assert abs(z - 50) < 1e-9


def test_flip_angle_measurement():
    for deg in (20, 40, 60):
        assert abs(t.afi_exact(math.radians(deg), .02, .1, .8) - t.afi_ratio(math.radians(deg), 5)) < 0.005


def test_solenoid_against_oreilly():
    b, ind, r, eff = t.solenoid(.15, .15, 57, t.F_BENCH, 54)
    turns = np.linspace(-.075, .075, 57)
    exact = sum(MU0 * .075**2 / 2 / (.075**2 + z * z)**1.5 for z in turns) / 2
    assert abs(b / exact - 1) < 0.03
    c = 1 / ((2 * PI * t.F_BENCH)**2 * ind)                          # coil opened in four sections: three capacitors in series + match
    assert 10e-12 < c < 25e-12
    assert 20e-6 < eff < 35e-6
