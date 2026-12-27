"""Second routes for chapter 15. A test never writes a file the book prints."""
import math

import numpy as np
import pytest
from scipy.optimize import linprog

from ch13 import kspace
from ch15 import gradients as gr


def test_triangle_by_hand():
    # 4 mT ms/m at 100 T/m/s: peak sqrt(4 * 100) = 20 mT/m, two ramps of 0.2 ms
    t, p, r, f = gr.trapezoid(4e-6, 45e-3, 100)
    assert (t, p, r, f) == pytest.approx((0.4e-3, 20e-3, 0.2e-3, 0))


@pytest.mark.parametrize("area,m", [(3.355e-6, gr.CLINIC), (20e-6, gr.CLINIC), (6.11e-6, gr.BENCH)])
def test_no_waveform_is_faster(area, m):
    # linear programming knows nothing of triangles: largest area in a given time, limits on G and on its steps
    def best(t, n=200):
        dt = t / n
        a = np.zeros((2 * (n + 1), n))
        for j in range(n + 1):
            if j < n:
                a[j, j] = 1
            if j > 0:
                a[j, j - 1] = -1
        a[n + 1:] = -a[:n + 1]
        res = linprog(-np.ones(n) * dt, A_ub=a, b_ub=np.full(2 * n + 2, m["slew"] * dt), bounds=[(-m["g"], m["g"])] * n)
        return -res.fun
    t = gr.trapezoid(area, **m)[0]
    assert best(t) == pytest.approx(area, rel=0.02)
    assert best(0.95 * t) < area


def test_raster_keeps_area_and_limits():
    for area in (6.11e-6, 5.87e-6, 1e-6):
        t, p, r, f = gr.on_raster(area, **gr.BENCH)
        assert p * (r + f) == pytest.approx(area)
        assert p <= 10e-3 + 1e-12 and p / r <= 30 + 1e-9
        assert t >= gr.trapezoid(area, **gr.BENCH)[0]


def test_line_k_is_the_integral():
    area = gr.WIDTH / gr.GBAR
    t, p, r, f = gr.trapezoid(area, **gr.PLAN)
    u = np.linspace(0, t, 20001)
    g = np.interp(u, [0, r, r + f, t], [0, p, p, 0])
    k = gr.GBAR * np.r_[0, np.cumsum((g[1:] + g[:-1]) / 2) * (u[1] - u[0])] - gr.KMAX
    assert np.max(abs(k - gr.line_k(u, area, **gr.PLAN))) < 1e-3


def test_nerve_numbers_by_hand():
    # 60 mT/m in 0.3 ms, 0.34 m: 68 T/s * 0.8 = 54.4 against 0.8 * 20 * 2.2 = 35.2
    assert gr.nerve_load({"LR": .06}, {"LR": 200.}) == pytest.approx(54.4 / 35.2)
    assert gr.nerve_load({"LR": .06}, {"LR": 200.}, r=.2) == pytest.approx(32 / 35.2)


@pytest.mark.parametrize("r,ms", [(.20, 23.45), (.25, 25.57), (.30, 29.09), (.34, 31.71)])
def test_answer_depends_on_the_radius(r, ms):
    # other route: scan the slew rate, peak from the straight line w r dG <= 16 (ts + 0.36)
    area, c = gr.WIDTH / gr.GBAR * 1e6, 16 / (.8 * r)
    best = 9
    for s in np.arange(40, 200.01, .2):
        g = 45 if s <= c else min(45, s * .36 * c / (s - c) / 2)
        best = min(best, area / g + g / s if g * g / s <= area else 2 * math.sqrt(area / s))
    assert 64 * best == pytest.approx(ms, abs=.03)
    assert 64e3 * gr.nerve_line(area * 1e-6, "LR", r=r)[0] == pytest.approx(64 * best, abs=.03)


def test_chosen_line_is_on_the_raster_and_allowed():
    t, p, ramp, flat = gr.trapezoid(gr.WIDTH / gr.GBAR, **gr.PLAN)
    for q in (t, ramp, flat):
        assert q / 1e-5 == pytest.approx(round(q / 1e-5), abs=1e-6)
    assert (t, ramp, flat) == pytest.approx((.52e-3, .16e-3, .20e-3))
    alone = gr.nerve_load({"LR": 2 * p}, {"LR": p / ramp})
    assert .90 < alone < .95 and gr.nerve_load({"AP": 2 * p}, {"AP": p / ramp}) > 1
    b = 1 / gr.FOV / gr.GBAR / .03e-3                               # blip of two 30 us ramps
    assert alone < gr.nerve_load({"LR": 2 * p, "AP": b}, {"LR": p / ramp, "AP": b / .03e-3}) < alone + .025
    assert 25 * 64 * t < 1


def test_four_times_the_bench_readout():
    # guess of the lesson on bandwidth, exactly 4 x 3.2 ms with T2* = 7.12 ms
    f = lambda t: math.sqrt(t / 7.12) * math.exp((1 - t / 7.12) / 2)
    assert (f(3.2), f(12.8)) == pytest.approx((.883, .900), abs=1e-3)


def test_spiral_axes_combined_at_each_instant():
    # a circle: k = K exp(i w t). When one axis changes fastest the other stands still
    s = gr.SPIRAL_SLEW
    assert gr.spiral_load(s) <= 1 < gr.spiral_load(s + 1.5)
    g = math.sqrt(gr.KMAX * s / gr.GBAR)
    ts = 2 * g / s * 1e3
    ph = np.linspace(0, 2 * np.pi, 3601)
    want = max(np.hypot(.8 * np.sin(ph), np.cos(ph))) * s * gr.RADIUS / (16 * (1 + .36 / ts))
    assert gr.spiral_load(s) == pytest.approx(want, rel=5e-3)
    assert gr.separate_maxima(s) == pytest.approx(want * math.hypot(1, .8), rel=5e-3)


def test_eddy_delay_of_the_train():
    # exact solution of the periodic train, ramp by ramp
    al, tau = .02, 1e-4
    t, p, ramp, flat = gr.trapezoid(gr.WIDTH / gr.GBAR, **gr.PLAN)
    er, ef = math.exp(-2 * ramp / tau), math.exp(-flat / tau)
    push = al * tau * p / ramp * (1 - er)                          # one reversal from -p to p adds this
    start = push / (1 + er * ef)                                    # periodic with change of sign
    e = start * math.exp(-flat / 2 / tau)
    assert gr.eddy_delay(al, tau, gr.PLAN) == pytest.approx(al * tau - tau * e / p, rel=2e-3)
    assert gr.eddy_delay(al, 5e-6, gr.PLAN) == pytest.approx(al * 5e-6, rel=1e-3)


def test_shortest_nerve_line_by_brute_force():
    area = gr.WIDTH / gr.GBAR
    for ax in ("LR", "AP"):
        best = min(area / g + g / s for g in np.arange(.01, .0451, 2e-4) for s in np.arange(50, 200.1, 1)
                   if g * g / s <= area and gr.nerve_load({ax: 2 * g}, {ax: s}) <= 1)
        assert gr.nerve_line(area, ax)[0] == pytest.approx(best, rel=3e-3)


def test_spiral_limits_and_step():
    t, k, g = gr.spiral(90.)
    dt = t[1] - t[0]
    slew = abs(np.diff(g)) / dt
    assert slew[5:].max() < 90 * 1.01 and slew[2000:].min() > 90 * .99
    # k from the gradient, and the gap between turns
    assert abs(np.cumsum(g) * dt * gr.GBAR - k)[-1] < .5
    ph = np.unwrap(np.angle(k[10:]))
    r = np.interp([20 * math.pi, 22 * math.pi], ph, abs(k[10:]))
    assert r[1] - r[0] == pytest.approx(1 / gr.FOV, rel=1e-3)
    assert abs(gr.spiral(200., g=.02)[2]).max() < .0201


def test_ghost_sign_and_size_with_arrows():
    # arrows, no k: one point at x = 3 cm; the gradient acts 2 us later than the receiver believes
    x, g, d, dt = .03, 30e-3, 2e-6, 1e-7
    want = {}
    for sign in (1, -1):
        n = int(40e-6 / dt)
        t = np.arange(-n, n) * dt
        wave = np.where(t >= -20e-6 + d, sign * g, 0.0)          # real gradient starts late
        s = kspace.signal_by_arrows([(x, 0)], [1], 0, wave, 0 * wave, dt)
        believed = gr.GBAR * sign * g * 20e-6
        at = n                                                    # receiver time 0
        want[sign] = s[at] * np.exp(2j * np.pi * believed * x)
    dk = gr.GBAR * g * d
    assert np.angle(want[1]) == pytest.approx(2 * math.pi * dk * x, abs=.02)
    assert np.angle(want[1] / want[-1]) == pytest.approx(4 * math.pi * dk * x, abs=.04)


def test_epi_ghost_is_half_a_field_away():
    # constant shift on alternate lines: image cos, ghost sin at y + FOV/2
    n, fov, x, y = 64, gr.FOV, .021, .035
    grid = (np.arange(n) - n // 2) / fov
    ky, kx = np.meshgrid(grid, grid, indexing="ij")
    dk = gr.GBAR * .03 * 2e-6
    s = np.where(np.arange(n) % 2 == 0, 1, -1)[:, None]
    data = np.exp(-2j * np.pi * ((kx - s * dk) * x + ky * y))
    im = gr.picture(data.ravel(), (kx + 1j * ky).ravel(), np.full(n * n, 1 / n ** 2))
    i, j = round(x / (fov / n)) + n // 2, round(y / (fov / n)) + n // 2
    assert abs(im[j, i]) == pytest.approx(abs(math.cos(2 * math.pi * dk * x)), abs=1e-6)
    assert abs(im[(j + n // 2) % n, i]) == pytest.approx(abs(math.sin(2 * math.pi * dk * x)), abs=1e-6)


def test_offset_in_epi_moves_along_y():
    p = gr.paths()["epi"]
    k, t, w = p[0], p[2], p[3]
    esp = gr.trapezoid(gr.WIDTH / gr.GBAR, **gr.PLAN)[0]
    f = 5 / (64 * esp)                                            # five pixels
    data = np.exp(-2j * np.pi * (k.real * 0 + k.imag * 0 + f * t))
    im = abs(gr.picture(data, k, w))
    j, i = np.unravel_index(im.argmax(), im.shape)
    assert (j - 32, i) == (5, 32)


def test_images_of_all_paths_show_the_head():
    for name, (k, _, _, w) in gr.paths().items():
        im = abs(gr.picture(gr.head(k.real, k.imag), k, w))
        assert im[22:42, 22:42].mean() == pytest.approx(1.0, abs=.15), name
        # empty part INSIDE the circle of the field of view; radial and spiral repeat the head outside it
        assert im[30:35, 2:6].mean() < .12, name


def test_concomitant_mean_by_time_average():
    area = gr.WIDTH / gr.GBAR
    t, p, r, f = gr.trapezoid(area, **gr.PLAN)
    u = (np.arange(100000) + .5) / 100000 * t
    g = np.interp(u, [0, r, r + f, t], [0, p, p, 0])
    assert gr.mean_square(area, **gr.PLAN) == pytest.approx(np.mean(g * g), rel=1e-6)
    full = np.sqrt((3 + 0) ** 2 + (g * .1) ** 2) - 3
    assert gr.GBAR * full.mean() == pytest.approx(gr.GBAR * np.mean(g * g) * .01 / 6, rel=1e-4)


def test_noise_factor_radial_by_weights():
    w = np.arange(1, 2001.)
    assert math.sqrt(np.sum(w ** 2) * len(w)) / np.sum(w) == pytest.approx(math.sqrt(4 / 3), rel=1e-3)


def test_short_eddy_term_is_a_delay():
    dt, tau, al = 1e-7, 100e-6, .02
    t = np.arange(int(3e-3 / dt)) * dt
    cmd = np.interp(t, [0, .5e-3, 1.5e-3, 2e-3], [0, 1, 1, 0])
    e = np.zeros_like(cmd)
    for i in range(1, len(t)):
        e[i] = e[i - 1] * (1 - dt / tau) + al * (cmd[i] - cmd[i - 1])
    late = np.interp(t - al * tau, t, cmd)
    plateau = int(1.4e-3 / dt)
    assert np.sum(cmd - e)[()] * dt == pytest.approx(np.sum(late) * dt, abs=1e-9)
    assert np.sum((cmd - e)[:plateau]) == pytest.approx(np.sum(late[:plateau]), rel=1e-4)


def test_moments():
    # moving point, arrows: areas 1,-2,1 leave no phase, 1,-1 leave gammabar * A * separation * v turns
    dt = 1e-6
    for areas, turns in (((1, -1), None), ((1, -2, 1), 0.0)):
        g = np.concatenate([np.full(1000, a * 5e-3) for a in areas])
        t = (np.arange(len(g)) + .5) * dt
        n = -gr.GBAR * np.sum(g * (.01 + .5 * t)) * dt
        want = gr.GBAR * 5e-6 * 1e-3 * .5 if turns is None else turns
        assert n == pytest.approx(want, abs=1e-6)
