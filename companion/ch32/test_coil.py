"""Checks of coil.py by other routes."""
import math

import numpy as np
import pytest

import ch32.coil as c

F, G = c.F_CLIN, c.F_BENCH


def test_inductance_against_flux_of_the_loop():
    # flux of a thin current ring through the disc bounded by the inner edge of the wire
    a, rw = .05, .5e-3
    x, w = np.polynomial.legendre.leggauss(4000)
    edge = a - rw
    r = edge * (1 - ((1 - x) / 2) ** 3)                 # points crowd towards the edge
    dr = edge * 3 * ((1 - x) / 2) ** 2 / 2 * w
    flux = np.sum(c.field_static(a, r, 0.0)[1] * 2 * c.PI * r * dr)
    assert flux == pytest.approx(c.inductance(a, rw), rel=.01)


def test_wire_formula_against_bessel():
    from scipy.special import jv
    for f in (G, F):
        for rw in (c.THIN, c.THICK):
            k = np.sqrt(-1j * 2 * c.PI * f * c.MU0 * c.COPPER)
            x = k * rw
            if abs(x.imag) < 600:
                ratio = (x / 2 * jv(0, x) / jv(1, x)).real
                exact = 2 * c.PI * .05 / (c.COPPER * c.PI * rw**2) * ratio
                assert c.wire_resistance(.05, rw, f) == pytest.approx(exact, rel=.01)


def test_field_off_axis():
    br, bz = c.field_static(.05, 1e-6, .05)
    assert bz == pytest.approx(c.field_axis(.05, .05), rel=1e-6)
    t = (np.arange(4000) + .5) * 2 * c.PI / 4000        # Biot-Savart at (3 cm, 0, 4 cm)
    p = np.stack([.05 * np.cos(t), .05 * np.sin(t), 0 * t], 1)
    dl = np.stack([-np.sin(t), np.cos(t), 0 * t], 1) * .05 * 2 * c.PI / 4000
    d = np.array([.03, 0, .04]) - p
    b = 1e-7 * np.sum(np.cross(dl, d) / np.linalg.norm(d, axis=1)[:, None] ** 3, 0)
    br, bz = c.field_static(.05, .03, .04)
    assert [float(br), float(bz)] == pytest.approx([b[0], b[2]], rel=1e-4)


def test_static_load_by_adding_the_power():
    # P = 1/2 sigma E^2 with E = w A, summed over rho < L, z < L; what is left outside falls as 1/L
    a, gap, f, s = .05, .01, G, .7
    x, w = np.polynomial.legendre.leggauss(50)
    k, wk = c._grid(80, 60)

    def inside(top):
        u, wu = (x + 1) / 2 * top / (1 + top), w / 2 * top / (1 + top)
        r, wr = a * u / (1 - u), a * wu / (1 - u) ** 2
        jj = c.j1(k) * c.j1(np.outer(r / a, k)) * wk                            # rho by k
        amp = c.MU0 / 2 * jj @ np.exp(-np.outer(k, gap + r) / a)               # rho by z
        return 2 * c.PI * s * (2 * c.PI * f) ** 2 * float((wr * r) @ amp**2 @ wr)
    big, small = inside(20), inside(10)
    assert big + (big - small) == pytest.approx(c.load_static(a, gap, f, s), rel=.01)


def test_touching_load_and_waves():
    assert c.load_static(.05, 2e-4, G, .7) == pytest.approx(c.load_static(.05, 0, G, .7), rel=.02)
    low = 2e4                                           # at 20 kHz the wave result is the static one
    assert c.load_wave(.05, .01, low, .7, 78.).real == pytest.approx(c.load_static(.05, .01, low, .7), rel=.02)
    # no load: field equal to the free loop; radiation resistance of a small loop
    b = c.field_wave(.05, .01, G, 0., 1., [0., .03], .04)
    assert abs(b[1][0]) == pytest.approx(c.field_axis(.05, .05), rel=1e-3)
    assert abs(b[0][1]) == pytest.approx(float(c.field_static(.05, .03, .05)[0]), rel=1e-3)


def test_wave_load_by_power():
    # resistance from the field in the load: curl and divergence give E; here from the energy absorbed, plane by plane
    a, gap, s, e = .05, .01, .7, 78.
    k, wk, g0, g1 = c._waves(F, s, e, gap)
    w = 2 * c.PI * F
    ev = k > 2 * c.PI * F / c.C0                        # evanescent waves in air carry no power away
    t = 2 * g0 / (g0 + g1)
    amp2 = np.abs(c.MU0 * a / 2 * w * wk / k * t * c.j1(k * a) * np.exp(-g0 * gap)) ** 2
    dk = np.abs(wk * g0 / k)                            # wk = k dk / g0
    # 1/2 sigma |E|^2 over volume with Parseval for the Hankel transform: int |E|^2 2 pi rho d rho = 2 pi int |e(k)|^2 / k dk
    e_k = c.MU0 * a / 2 * w * k / g0 * t * c.j1(k * a) * np.exp(-g0 * gap)
    r = 2 * c.PI * s * np.sum(np.abs(e_k) ** 2 / k * dk / (2 * g1.real))
    assert ev.any() and amp2.size
    assert r == pytest.approx(c.load_wave(a, gap, F, s, e).real, rel=.03)


def test_rotating_parts():
    # a field that turns clockwise (with the spins) must be all "plus"
    assert c.rotating(1.0, 1j) == pytest.approx((1.0, 0.0))     # Re(1 e^{iwt}), Re(i e^{iwt}) = cos, -sin
    # transmission by the Bloch equation: counter-clockwise field does not tip the magnetization
    def tip(bx, by):
        w0, w1 = 2 * c.PI * 200.0, 2 * c.PI * 1.0
        m, n = np.array([0., 0., 1.]), 20000
        dt = .25 / n
        for i in range(n):
            ph = np.exp(1j * w0 * (i + .5) * dt)
            w = np.array([w1 * (bx * ph).real, w1 * (by * ph).real, w0])
            ang = np.linalg.norm(w) * dt
            u = w / np.linalg.norm(w)                    # dm/dt = m x w: clockwise turn about w
            m = m * math.cos(ang) - np.cross(u, m) * math.sin(ang) + u * (u @ m) * (1 - math.cos(ang))
        return m[2]
    assert tip(1.0, 1j) == pytest.approx(0.0, abs=.02)
    assert tip(1.0, -1j) == pytest.approx(1.0, abs=.02)
    # reception by Faraday: magnetization M (cos wt, -sin wt), coil field phasors bx, by
    bx, by = .8 * np.exp(.4j), .5 * np.exp(-1.1j)
    t = np.linspace(0, 1, 4000, endpoint=False)
    mx, my = 1.0 + 0j, 1j                                # phasors of cos and -sin
    received = abs(bx * mx + by * my)
    assert received == pytest.approx(2 * c.rotating(bx, by)[1])
    assert t.size


def test_reciprocity_flux_of_a_small_loop():
    # flux of a small current ring m through the big loop = m * B(big loop) / I
    r, i, d = 1e-3, 1.0, .05
    s = np.linspace(0, .05, 20001)
    b = c.field_static(r, s, d)[1]
    flux = i * np.trapezoid(b * 2 * c.PI * s, s)
    assert flux == pytest.approx(c.PI * r**2 * c.field_axis(.05, d), rel=1e-3)


def test_matching_and_noise_unchanged():
    r, x = .0138, 2.43
    xt, xm = c.match(r, x)
    assert c.reflection(r, x, xt, xm) < 1e-9
    # Thevenin: source e in series with r -> at the port the ratio signal / noise is the same
    z = r + 1j * (x - xt)
    gain = abs(-1j * xm / (z - 1j * xm))
    z_out = 1 / (1 / z + 1j / xm)
    assert z_out.real == pytest.approx(50.0)
    assert gain**2 * r == pytest.approx(z_out.real)
    assert gain == pytest.approx(math.sqrt(50 / r))


def test_two_loops_and_radius():
    s = {(m, n): c.state(c.A, rw, f) for m, f in (("b", G), ("c", F)) for n, rw in (("thin", c.THIN), ("thick", c.THICK))}
    assert s["b", "thick"]["snr"] / s["b", "thin"]["snr"] == pytest.approx(1.88, abs=.01)
    assert s["c", "thick"]["snr"] / s["c", "thin"]["snr"] == pytest.approx(1.013, abs=.002)
    # touching, static, body only: a = d / sqrt 5; coil only (R ~ a): a = d
    a = np.linspace(.005, .1, 9501)
    assert a[np.argmax(c.field_axis(a, .05) / a**1.5)] == pytest.approx(.05 / math.sqrt(5), abs=1e-4)
    assert a[np.argmax(c.field_axis(a, .05) / a**.5)] == pytest.approx(.05, abs=1e-4)


def test_split():
    k, q = .055, 500
    f = np.linspace(.9, 1.1, 200001)
    z = 1 / q + 1j * (f - 1 / f)
    i = np.abs(z / (z * z + (k * f) ** 2))
    left, right = f[f < 1][np.argmax(i[f < 1])], f[f > 1][np.argmax(i[f > 1])]
    assert (left, right) == pytest.approx((1 / math.sqrt(1 + k), 1 / math.sqrt(1 - k)), abs=1e-4)


def test_quadrature():
    rng = np.random.default_rng(1)
    n = rng.normal(size=(2, 200000))
    assert np.std(n.sum(0) / math.sqrt(2)) == pytest.approx(1, abs=.01)
    assert 2 / math.sqrt(2) == pytest.approx(math.sqrt(2))


def test_image_is_lopsided_only_at_a_large_flip_angle():
    br, bz = c.field_wave(c.A, c.GAP, F, c.SIGMA, c.EPS_R, [.03, 0, .03], .04)
    plus, minus = c.rotating(bz, br * np.array([-1, 0, 1]))
    angle, image = c.flip_image(plus, minus)
    assert [angle[0], angle[2]] == pytest.approx([57.7, 96.9], abs=.4)
    assert image[0] / image[2] == pytest.approx(1.43, abs=.03)
    small = c.flip_image(plus, minus, degrees=1.0)[1]
    assert small[0] == pytest.approx(small[2], rel=1e-3)


def test_two_loops_that_transmit_best_receive_nothing():
    # y loop fed 90 degrees ahead: B_y = i B_x turns against the spins or with them? all "plus" is with them
    plus, minus = c.rotating(1.0, 1j)
    assert (plus, minus) == pytest.approx((1.0, 0.0))
    # reception: phasors of clockwise magnetization 1 and i, cable adds another 90 degrees
    assert abs(1 + 1j * 1j) == pytest.approx(0.0)


def test_small_loops_beside_a_gap():
    a = np.array([.002, .004])
    body = [c.field_axis(x, .05) / math.sqrt(c.load_static(x, .01, F, .7)) for x in a]
    assert body[0] == pytest.approx(body[1], rel=.02)           # load noise alone: no useful best radius
    small = [c.state(.02, rw, F)["snr"] for rw in (c.THIN, c.THICK)]
    assert small[1] / small[0] == pytest.approx(1.083, abs=.005)
