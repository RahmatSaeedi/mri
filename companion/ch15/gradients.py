"""Chapter 15: gradient pulses with real limits, and the paths they travel. Run it to write every number:

    python companion/ch15/gradients.py                    # all numbers and plots of the chapter
    python companion/ch15/gradients.py 45 200 224 64      # your limits: mT/m, T/m/s, mm, lines
    python companion/ch15/gradients.py 45 200 224 64 0.25 # the same with another effective radius, m

Lengths in m, times in s, gradients in T/m, slew rate in T/m/s, areas in T s/m, k in turns per metre.
Signs as in chapter 13: a point at x has the factor exp(-i 2 pi k x); an offset Df gives exp(-i 2 pi Df t).
"""
from __future__ import annotations

import math
import os
import struct
import sys
import zlib

import numpy as np
from scipy.special import j1

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import publish, read, write_csv, write_output  # noqa: E402
from ch11 import nmr  # noqa: E402

GBAR = nmr.GAMMA / (2 * math.pi)          # Hz/T
FAT = 3.4e-6 * GBAR * 3                   # Hz at 3 T
BENCH = {"g": 10e-3, "slew": 30.0}        # chapter 13
CLINIC = {"g": 45e-3, "slew": 200.0}      # the book's clinical machine
FOV, N = 0.224, 64                        # one-excitation head image of chapter 13
KMAX, WIDTH = N / FOV / 2, N / FOV
FAST = {"g": 30e-3, "slew": 200.0}        # first train: limits of the machine only
RAMP, FLAT = 0.16e-3, 0.20e-3             # chosen line on the 10 us raster, meets the nerve limit
PLAN = {"g": WIDTH / GBAR / (RAMP + FLAT), "slew": WIDTH / GBAR / (RAMP + FLAT) / RAMP}
RADIUS = 0.34                             # effective radius of the coil, dB/dt = slew * radius (A-300)
WEIGHT = {"AP": 1.0, "LR": 0.8, "HF": 0.7}
OFFSET = 25.0                             # Hz (A-301)
DELAY = 2e-6                              # s, teaching value (A-302)


# [start: trapezoid]
def trapezoid(area, g, slew):
    """Shortest pulse of a given area: (duration, peak, ramp, flat)."""
    if area >= g * g / slew:              # the limit of amplitude is reached
        ramp = g / slew
        return area / g + ramp, g, ramp, area / g - ramp
    peak = math.sqrt(area * slew)         # triangle
    return 2 * peak / slew, peak, peak / slew, 0.0
# [end: trapezoid]


def on_raster(area, g, slew, raster=1e-5):
    """Same area with ramp and flat rounded UP to the raster; then the peak falls: (duration, peak, ramp, flat)."""
    _, _, ramp, flat = trapezoid(area, g, slew)
    up = lambda t: math.ceil(t / raster - 1e-9) * raster
    ramp, flat = up(ramp), up(flat)
    return 2 * ramp + flat, area / (ramp + flat), ramp, flat


# [start: nerve]
def nerve_load(swings, slews, mode=0.8, r=RADIUS):
    """Output over limit, all axes. swings in T/m, slews in T/m/s."""
    out = 0.0
    for axis, slew in slews.items():
        ts = swings[axis] / slew * 1e3                     # effective duration, ms
        limit = mode * 20 * (1 + 0.36 / ts)                # T/s
        out += (WEIGHT[axis] * slew * r / limit) ** 2
    return math.sqrt(out)
# [end: nerve]


def nerve_line(area, axis, mode=0.8, slew=200.0, gmax=45e-3, r=RADIUS):
    """Shortest readout line that meets the machine AND the nerve limit: (time, peak, slew), over all peaks."""
    best = (math.inf, 0, 0)
    for g in np.arange(5e-3, gmax + 1e-9, 2e-5):
        lo, hi = 0.0, slew
        if nerve_load({axis: 2 * g}, {axis: slew}, mode, r) > 1:
            for _ in range(50):
                mid = (lo + hi) / 2
                lo, hi = (mid, hi) if nerve_load({axis: 2 * g}, {axis: mid}, mode, r) <= 1 else (lo, mid)
        else:
            lo = slew
        t, peak, _, _ = trapezoid(area, g, lo)
        if peak > g - 1e-9 and t < best[0]:
            best = (t, g, lo)
    return best


def line_k(t, area, g, slew):
    """k along one ramp-sampled line, from -W/2 at t = 0; before and after it the neighbours turn back."""
    dur, peak, ramp, flat = trapezoid(area, g, slew)
    t = np.asarray(t, float)

    def half(u):                          # area from 0 to u, 0 <= u <= dur
        a = np.where(u < ramp, slew * u * u / 2, peak * ramp / 2 + peak * (u - ramp))
        return np.where(u > ramp + flat, area - slew * (dur - u) ** 2 / 2, a)
    a = np.where(t < 0, half(-t), np.where(t > dur, half(2 * dur - t), half(np.clip(t, 0, dur))))
    return GBAR * (a - area / 2)


def line_time(k, area, g, slew):
    """Time at which the commanded k is reached (inverse of line_k), by a fine table."""
    dur = trapezoid(area, g, slew)[0]
    t = np.linspace(0, dur, 40001)
    return np.interp(k, line_k(t, area, g, slew), t)


# [start: spiral]
def spiral(slew, g=45e-3, fov=FOV, kmax=KMAX, arms=1, dt=1e-7):
    """Archimedean spiral k = a phi exp(i phi) at the largest allowed acceleration, then speed."""
    a, top = arms / (2 * math.pi * fov), GBAR * slew
    phi, w, out = 0.0, 0.0, []
    while a * phi < kmax:
        out.append((phi, w))
        p, q = 1 + phi * phi, 2 * phi * w * w              # |k''| = top is a quadratic in phi''
        c = w ** 4 * (phi * phi + 4) - (top / a) ** 2
        acc = (-q + math.sqrt(max(q * q - 4 * p * c, 0))) / (2 * p)
        w += acc * dt
        w = min(w, GBAR * g / (a * math.sqrt(1 + phi * phi)))
        phi += w * dt
    phi, w = np.array(out).T
    k = a * phi * np.exp(1j * phi)
    v = a * (1 + 1j * phi) * w * np.exp(1j * phi)          # dk/dt
    return np.arange(len(phi)) * dt, k, v / GBAR
# [end: spiral]


# ------------------------------------------------------------- numerical head and images
HEAD = [(0, 0, .085, 1.0), (-.040, .030, .020, .6), (.040, .028, .014, -.6), (-.038, -.034, .008, .8),
        (.0, -.050, .006, .8), (.040, -.034, .004, .8)]     # A-303


def disc(kx, ky, x0, y0, r):
    u = np.maximum(2 * np.pi * r * np.hypot(kx, ky), 1e-9)
    return 2 * j1(u) / u * np.exp(-2j * np.pi * (kx * x0 + ky * y0))


def head(kx, ky):
    return sum(a * math.pi * r * r * disc(kx, ky, x, y, r) for x, y, r, a in HEAD)


def paths():
    """name -> (k commanded, k as function of a delay, time from the centre, weight). Clinical head image."""
    grid = (np.arange(N) - N // 2) / FOV
    out = {}
    tr = 2e-3                                               # quiet readout: 500 Hz per pixel
    g = WIDTH / GBAR / tr
    ky, kx = np.meshgrid(grid, grid, indexing="ij")
    out["cart"] = ((kx + 1j * ky).ravel(), lambda d: (kx - GBAR * g * d + 1j * ky).ravel(),
                   (kx / WIDTH * tr).ravel(), np.full(N * N, 1 / FOV ** 2))
    area = WIDTH / GBAR
    esp = trapezoid(area, **PLAN)[0]
    sign = np.where(np.arange(N) % 2 == 0, 1, -1)[:, None]
    t_in = line_time(sign * kx, area, **PLAN)               # time inside its own line
    t_all = t_in + (np.arange(N)[:, None] - N // 2) * esp - esp / 2

    def epi_k(d):
        return (sign * line_k(t_in - d, area, **PLAN) + 1j * ky).ravel()
    out["epi"] = (epi_k(0), epi_k, t_all.ravel(), np.full(N * N, 1 / FOV ** 2))
    spokes = math.ceil(math.pi * N / 2)
    th = np.pi * np.arange(spokes) / spokes
    turn = np.exp(1j * th)[:, None]
    grid = (np.arange(2 * N) - N) / FOV / 2                 # twice oversampled along the spoke, no extra time
    w = np.abs(grid) / FOV / 2 * np.pi / spokes
    w[N] = np.pi / spokes / 6 / (2 * FOV) ** 2              # 1/6: cancels the repeats of the |k| filter
    out["radial"] = ((grid * turn).ravel(), lambda d: ((grid - GBAR * g * d) * turn).ravel(),
                     np.tile(grid / WIDTH * tr, spokes), np.tile(w, spokes))
    t, k, gr = spiral(SPIRAL_SLEW)
    step = max(1, int(round(3e-6 / (t[1] - t[0]))))
    sel = np.arange(step // 2, len(t), step)
    phi = np.abs(k[sel]) * 2 * math.pi * FOV
    w = np.abs(gr[sel]) * GBAR * step * (t[1] - t[0]) * phi / np.sqrt(1 + phi ** 2) / FOV

    def spiral_k(d):
        return np.interp(t[sel] - d, t, k.real) + 1j * np.interp(t[sel] - d, t, k.imag)
    out["spiral"] = (k[sel], spiral_k, t[sel], w)
    return out


def picture(data, k, w):
    """Direct sum of w * s * exp(+i 2 pi k r) on the 64 x 64 pixels (row = y)."""
    x = (np.arange(N) - N // 2) * FOV / N
    ex = np.exp(2j * np.pi * np.outer(k.real, x))
    ey = np.exp(2j * np.pi * np.outer(k.imag, x))
    return ey.T @ ((w * data)[:, None] * ex)


def spiral_load(slew, g=45e-3, fov=FOV, kmax=KMAX, r=RADIUS, dt=1e-6):
    """Largest nerve output over limit of a spiral, both axes combined at each instant.
    Along one turn each axis swings by 2|G| with the largest slew |dG/dt|, which gives its duration."""
    t, _, w = spiral(slew, g, fov, kmax, dt=dt)
    s = np.gradient(w, t)[5:-5]
    ts = 2 * abs(w[5:-5]) / abs(s) * 1e3
    limit = 0.8 * 20 * (1 + 0.36 / ts)
    return float(np.max(r / limit * np.hypot(WEIGHT["LR"] * s.real, WEIGHT["AP"] * s.imag)))


def spiral_limit(load=spiral_load):
    """Largest slew of the one-arm spiral that meets the normal-mode limit."""
    lo, hi = 20.0, 200.0
    for _ in range(18):
        s = (lo + hi) / 2
        lo, hi = (s, hi) if load(s) <= 1 else (lo, s)
    return lo


def separate_maxima(slew):
    """Cautious estimate: the largest outputs of the two axes added as if they came at one time."""
    g = math.sqrt(KMAX * slew / GBAR)
    return nerve_load({"LR": 2 * g, "AP": 2 * g}, {"LR": slew, "AP": slew})


SPIRAL_SLEW = math.floor(spiral_limit())


def mean_square(area, g, slew):
    dur, peak, ramp, flat = trapezoid(area, g, slew)
    return peak ** 2 * (flat + 2 * ramp / 3) / dur


def eddy_delay(share, tau, plan, lines=40, dt=1e-7):
    """Shift of k at the centre of a late line, written as a delay (s), for a short eddy term of the train."""
    dur, peak, ramp, flat = trapezoid(WIDTH / GBAR, **plan)
    t = np.arange(int(round((lines + .5) * dur / dt)) + 1) * dt
    one = np.interp(t % dur, [0, ramp, ramp + flat, dur], [0, peak, peak, 0]) * np.where((t // dur) % 2 == 0, 1, -1)
    e, keep = 0.0, math.exp(-dt / tau)
    for d in np.diff(one):
        e = e * keep + share * d
    return tau * (share - e / one[-1])                     # integral of e = tau (share G - e)


# ------------------------------------------------------------------ outputs
def txt(p):
    return f"T {p[0] * 1e3:.4f} ms, peak {p[1] * 1e3:.2f} mT/m, ramp {p[2] * 1e3:.4f}, flat {p[3] * 1e3:.4f}"


def a_pulse():
    area = KMAX / GBAR
    lines = [f"head: kmax {KMAX:.2f} /m, prephasing area {area * 1e6:.3f} mT ms/m",
             "  clinical: " + txt(trapezoid(area, **CLINIC)), "  80 mT/m:  " + txt(trapezoid(area, .08, 200))]
    t = area / .03
    got = min(200 * t, .03) * t
    lines.append(f"rectangle 30 mT/m for {t * 1e3:.4f} ms: reached {200 * t * 1e3:.1f} mT/m, "
                 f"area {got * 1e6:.3f} = {got / area:.3f}, k {GBAR * got:.1f}")
    for nm, m in (("bench", BENCH), ("clinical", CLINIC)):
        ac = m["g"] ** 2 / m["slew"]
        lines.append(f"critical area {nm}: {ac * 1e6:.3f} mT ms/m, k {GBAR * ac:.1f} /m = pixel "
                     f"{1e3 / (2 * GBAR * ac):.2f} mm; duration {2 * m['g'] / m['slew'] * 1e3:.3f} ms")
    rows = []
    for q in np.linspace(0, 20, 201):
        rows.append((q, trapezoid(q * 1e-6, **CLINIC)[0] * 1e3 if q else 0, trapezoid(q * 1e-6, **BENCH)[0] * 1e3 if q else 0))
    write_csv("ch15-area.csv", ("a", "clinic", "bench"), rows)
    a = 20e-6
    lines.append("20 mT ms/m clinical: " + txt(trapezoid(a, **CLINIC)) + "; bench: " + txt(trapezoid(a, **BENCH)))
    write_output(__file__, "a_pulse", lines)


def b_timing():
    g = read("ch13", "bench_readout_gradient")
    kmax = read("ch13", "bench_k_max")
    ramp = g / BENCH["slew"]
    r = math.ceil(ramp / 1e-5) * 1e-5
    pre = kmax / GBAR + g * r / 2
    lines = [f"readout {g * 1e3:.3f} mT/m: ramp {ramp * 1e3:.4f} -> {r * 1e3:.2f} ms, area of ramp {g * r / 2 * 1e6:.4f}",
             f"flat half {kmax / GBAR * 1e6:.3f}, prephasing area {pre * 1e6:.3f} mT ms/m",
             "  exact: " + txt(trapezoid(pre, **BENCH)), "  raster: " + txt(on_raster(pre, **BENCH)),
             f"  slew after rounding {on_raster(pre, **BENCH)[1] / on_raster(pre, **BENCH)[2]:.2f}",
             "phase, largest: " + txt(on_raster(kmax / GBAR, **BENCH))]
    d = on_raster(pre, **BENCH)[0]
    lines.append(f"echo after the pulse: {(d + r + 1.6e-3) * 1e3:.2f} ms; end of readout ramp {(d + 2 * r + 3.2e-3) * 1e3:.2f} ms")
    lines.append(f"ramp area forgotten: k error {GBAR * g * r / 2:.2f} /m = {GBAR * g * r / 2 / read('ch13', 'bench_k_step'):.2f} steps, "
                 f"echo {r / 2 * 1e6:.0f} us early")
    shape = on_raster(pre, **BENCH)
    lines.append(f"phase pulse in the same shape: peak {kmax / GBAR / (shape[2] + shape[3]) * 1e3:.2f} mT/m, "
                 f"step {read('ch13', 'bench_k_step') / GBAR / (shape[2] + shape[3]) * 1e3:.4f} mT/m")
    write_output(__file__, "b_timing", lines)


def c_spoil():
    lines = []
    for n in (0.25, .5, 1, 1.5, 2, 4, 4.5):
        lines.append(f"{n} turns across the pixel: |sinc| {abs(np.sinc(n)):.3f}, bound 1/(pi n) {1 / math.pi / n:.3f}")
    k = 4 / .005
    lines.append(f"4 turns in 5 mm: k {k:.0f} /m, area {k / GBAR * 1e6:.2f} mT ms/m; " + txt(trapezoid(k / GBAR, **CLINIC)))
    k2 = 4 / .002
    lines.append(f"4 turns in 2 mm: k {k2:.0f} /m, area {k2 / GBAR * 1e6:.2f} mT ms/m, " + txt(trapezoid(k2 / GBAR, **CLINIC)))
    lines.append(f"left after TR 1 s with T2 150 ms: {math.exp(-1 / .15):.1e}; TR 10 ms, T2 90 ms: {math.exp(-10 / 90):.2f}")
    # refocusing pulse of 170 degrees between two equal crushers, voxel average over 4 turns
    ph = 2 * np.pi * 4 * (np.arange(4000) + .5) / 4000
    al = math.radians(170)
    # M before: along y (transverse, 1), plus longitudinal 1; rotation about x
    for turns in (0, 4):
        ph = 2 * np.pi * turns * (np.arange(4000) + .5) / 4000
        m = np.exp(-1j * ph)
        refoc = np.conj(m) * math.sin(al / 2) ** 2
        rest = m * math.cos(al / 2) ** 2
        fresh = np.full(4000, 1j * math.sin(al))
        after = np.exp(-1j * ph)
        lines.append(f"170 deg pulse, {turns} turns each side: echo {abs((refoc * after).mean()):.4f}, "
                     f"not refocused {abs((rest * after).mean()):.4f}, new from Mz {abs((fresh * after).mean()):.4f}")
    write_output(__file__, "c_spoil", lines)


def d_band():
    fov, n = .160, 320
    lines = ["knee, 160 mm, 320 points, 3 T: Hz/px  BW kHz  G mT/m  Tread ms  fat px  fat mm  noise  slot ms"]
    for hz in (110, 220, 440):
        bw = hz * n
        g = bw / GBAR / fov
        t = 1 / hz
        ramp = g / 200
        pre = trapezoid(g * (t + ramp) / 2, **CLINIC)[0]
        lines.append(f"  {hz} {bw / 1e3:.1f} {g * 1e3:.2f} {t * 1e3:.2f} {FAT / hz:.2f} {FAT / hz * fov / n * 1e3:.2f} "
                     f"{math.sqrt(hz / 220):.2f} {(pre + 2 * ramp + t) * 1e3:.2f}")
    lines.append(f"fat {FAT:.1f} Hz; limit 1 mm = 2 px: at least {FAT / 2:.1f} Hz/px")
    t2 = 7.12e-3
    f = lambda t: math.sqrt(t / t2) * math.exp(-t / 2 / t2)
    top = f(t2)
    for t in (1.6e-3, 3.2e-3, 6.4e-3, 7.12e-3, 4 * 3.2e-3):
        lines.append(f"bench: readout {t * 1e3:.2f} ms = {t / t2:.2f} T2*: SNR/best {f(t) / top:.3f}")
    write_csv("ch15-best.csv", ("u", "s", "r"), [(u, math.sqrt(u) * math.exp(-u / 2) / math.exp(-.5), math.sqrt(u) / math.exp(-.5))
                                                 for u in np.linspace(0, 3, 151)])
    write_output(__file__, "d_band", lines)


def e_zigzag():
    area = WIDTH / GBAR
    lines = [f"line width {WIDTH:.1f} /m, area {area * 1e6:.3f} mT ms/m; blip {1 / FOV / GBAR * 1e6:.4f} mT ms/m"]
    old = read("ch13", "head_epi_spacing")
    lines.append(f"flat-top sampling of chapter 13: {old * 1e3:.4f} ms, 64 lines {64 * old * 1e3:.1f} ms")
    flat45 = area / .045 + .45e-3
    lines.append(f"flat-top at 45 mT/m: {flat45 * 1e3:.3f} ms, 64 lines {64 * flat45 * 1e3:.1f} ms")
    for g in (.045, .030, .020):
        p = trapezoid(area, g, 200)
        lines.append(f"ramp sampling, up to {g * 1e3:.0f}: {txt(p)}; 64 lines {64 * p[0] * 1e3:.2f} ms; "
                     f"dt <= {1e6 / (GBAR * p[1] * FOV):.3f} us, BW {GBAR * p[1] * FOV / 1e3:.0f} kHz")
    esp = trapezoid(area, **FAST)[0]
    dt = 1 / (GBAR * .03 * FOV)
    lines.append(f"samples per line {esp / dt:.1f}")
    b = trapezoid(1 / FOV / GBAR, **CLINIC)
    lines.append("shortest blip: " + txt(b))
    for f in (OFFSET, 50, FAT):
        lines.append(f"offset {f:.0f} Hz: {f * N * esp:.3f} px = {f * N * esp * FOV / N * 1e3:.2f} mm (new), {f * N * old:.2f} px (old)")
    lines.append(f"Hz per pixel along y {1 / (N * esp):.1f}; signal left {math.exp(-N * esp / .046):.3f}")
    r = mean_square(area, **FAST)
    mean = area / esp
    lines.append(f"rms gradient {math.sqrt(r) * 1e3:.2f} mT/m; noise factor of uneven speed {math.sqrt(r) / mean:.3f}; "
                 f"noise against 64 readouts of 2 ms: {math.sqrt(128e-3 / (N * esp)):.2f}, with the factor "
                 f"{math.sqrt(128e-3 / (N * esp)) * math.sqrt(r) / mean:.2f}")
    write_output(__file__, "e_zigzag", lines)


def f_nerve():
    area = WIDTH / GBAR
    lines = [f"effective radius {RADIUS} m; from a measured coil 20/59.5 = {20 / 59.5:.3f} m, 20.9/59.5 = {20.9 / 59.5:.3f} ms",
             f"swing 60 mT/m at 200: ts {60 / 200:.2f} ms, dB/dt {200 * RADIUS:.0f} T/s, threshold {20 * (1 + .36 / .3):.1f}, "
             f"normal {16 * (1 + .36 / .3):.1f}"]
    for nm, m in (("30 at 200", FAST), ("45 at 200", CLINIC), ("chosen", PLAN)):
        ts = 2 * m["g"] / m["slew"] * 1e3
        for ax in ("LR", "AP"):
            lines.append(f"  {nm} {ax}: ts {ts:.2f} ms, output {WEIGHT[ax] * m['slew'] * RADIUS:.1f}, limit {16 * (1 + .36 / ts):.1f} T/s, "
                         f"ratio {nerve_load({ax: 2 * m['g']}, {ax: m['slew']}):.3f}")
    for ax in ("LR", "AP"):
        for r in (.20, .25, .30, .34):
            t, g, sl = nerve_line(area, ax, r=r)
            lines.append(f"  shortest line {ax}, r {r:.2f} m: {t * 1e3:.4f} ms with {g * 1e3:.1f} mT/m, {sl:.1f} T/m/s; "
                         f"64 lines {64 * t * 1e3:.2f} ms; +-30 at 200 gives {nerve_load({ax: .06}, {ax: 200.}, r=r):.2f}")
    fast = nerve_line(area, "LR", slew=1000., gmax=.2)
    lines.append(f"  LR, machine of 200 mT/m and 1000 T/m/s: {64 * fast[0] * 1e3:.2f} ms")
    for ax in ("LR", "AP"):
        a = 16 / WEIGHT[ax] / RADIUS                               # mT/m per ms
        ts = a * .36 / (200 - a)
        lines.append(f"  line {ax}: {a:.1f} (ts + 0.36); full slew allowed up to swing {200 * ts:.1f} mT/m, amplitude {100 * ts:.1f}")
    best = (999, 0, 0)
    for ramp in range(8, 40):
        for flat in range(0, 40):
            g = area / ((ramp + flat) * 1e-5)
            sl = g / (ramp * 1e-5)
            if g <= .045 and sl <= 200 and nerve_load({"LR": 2 * g}, {"LR": sl}) <= 1:
                best = min(best, (2 * ramp + flat, ramp, flat))
    lines.append(f"shortest line on the raster: {best[0] / 100:.2f} ms (ramp {best[1] / 100:.2f}, flat {best[2] / 100:.2f}), 64 lines {.64 * best[0]:.1f} ms")
    lines.append("chosen line: " + txt(trapezoid(area, **PLAN)) + f", slew {PLAN['slew']:.1f}, 64 lines {64 * (2 * RAMP + FLAT) * 1e3:.2f} ms")
    b = 1 / FOV / GBAR
    x = nerve_load({"LR": 2 * PLAN["g"]}, {"LR": PLAN["slew"]})
    for half in (.03e-3, RAMP):
        g = b / half
        lines.append(f"  blip of {2 * half * 1e3:.2f} ms: peak {g * 1e3:.2f} mT/m, slew {g / half:.0f}, own ratio "
                     f"{nerve_load({'AP': g}, {'AP': g / half}):.3f}, together {nerve_load({'LR': 2 * PLAN['g'], 'AP': g}, {'LR': PLAN['slew'], 'AP': g / half}):.3f} "
                     f"(alone {x:.3f}); kx moves {PLAN['slew'] * half ** 2 / 2 / b:.2f} steps in half of it")
    lines.append(f"cardiac limit at 0.3 ms: {20 / math.sqrt(1 - math.exp(-.1)):.0f} T/s; bench at 5 cm: {30 * .05:.1f} T/s")
    write_output(__file__, "f_nerve", lines)


def g_delay(im):
    g = PLAN["g"]
    lines = []
    for d in (1e-6, 2e-6, 5e-6):
        dk = GBAR * g * d
        lines.append(f"delay {d * 1e6:.0f} us at {g * 1e3:.1f} mT/m: dk {dk:.3f} /m = {dk * FOV:.3f} steps; at 5 cm phase "
                     f"{360 * dk * .05:.1f} deg, ghost {abs(math.sin(2 * math.pi * dk * .05)):.3f}, image {abs(math.cos(2 * math.pi * dk * .05)):.3f}")
    r = HEAD[0][2]
    lim = math.asin(.05) / (2 * math.pi * GBAR * g * r)
    lines.append(f"ghost below 5 % at {r * 1e3:.0f} mm: delay known to {lim * 1e9:.1f} ns")
    g2 = WIDTH / GBAR / 2e-3
    lines.append(f"quiet readout {g2 * 1e3:.2f} mT/m, 2 us: {GBAR * g2 * 2e-6 * FOV:.4f} steps")
    # measurement: two opposite lines without phase encoding, noise 2 % of the largest pixel
    rng = np.random.default_rng(15)
    k = (np.arange(N) - N // 2) / FOV
    x = (np.arange(N) - N // 2) * FOV / N
    ft = np.exp(2j * np.pi * np.outer(x, k)) / FOV
    dk = GBAR * g * DELAY
    clean = [ft @ head(k - s * dk, 0 * k) for s in (1, -1)]
    top = np.max(abs(clean[0]))
    got = []
    for _ in range(400):
        p, m = [c + .02 * top * (rng.normal(size=N) + 1j * rng.normal(size=N)) for c in clean]
        z = p * np.conj(m)
        use = abs(x) < .07
        ph = np.unwrap(np.angle(z[use]))
        w = abs(z[use])
        sl = np.polyfit(x[use], ph, 1, w=w)[0]
        got.append(sl / (4 * math.pi * GBAR * g))
    lines.append(f"slope for 2 us: {4 * math.pi * dk:.2f} rad/m = {4 * math.pi * dk / 100:.3f} rad/cm; "
                 f"measured {np.mean(got) * 1e6:.4f} us, spread {np.std(got) * 1e9:.1f} ns, noise 2 %")
    lines.append(f"eddy term 2 % with 100 us: long pulse {.02 * 100:.0f} us, chosen train {eddy_delay(.02, 1e-4, PLAN) * 1e6:.2f} us, "
                 f"first train {eddy_delay(.02, 1e-4, FAST) * 1e6:.2f} us")
    write_output(__file__, "g_delay", lines)
    z = clean[0] * np.conj(clean[1])
    write_csv("ch15-slope.csv", ("x", "p"), [(a * 1e3, 180 / math.pi * 4 * math.pi * dk * a) for a in x if abs(a) < .08])
    p, m = [c + .02 * top * (rng.normal(size=N) + 1j * rng.normal(size=N)) for c in clean]
    use = abs(x) < .08
    write_csv("ch15-slope-data.csv", ("x", "p"), list(zip(x[use] * 1e3, np.degrees(np.unwrap(np.angle((p * np.conj(m))[use]))))))


def write_png(name, v, zoom=6):
    """Grey picture for a figure -> diagrams/data/<name>; row 0 of v is the bottom, v from 0 to 1."""
    g = np.clip(np.round(v[::-1] * 244 + 11), 11, 255).astype(np.uint8).repeat(zoom, 0).repeat(zoom, 1)
    raw = b"".join(b"\0" + row.tobytes() for row in g)
    part = lambda tag, d: struct.pack(">I", len(d)) + tag + d + struct.pack(">I", zlib.crc32(tag + d))
    data = (b"\x89PNG\r\n\x1a\n" + part(b"IHDR", struct.pack(">IIBBBBB", g.shape[1], g.shape[0], 8, 0, 0, 0, 0))
            + part(b"IDAT", zlib.compress(raw, 9)) + part(b"IEND", b""))
    path = os.path.join(os.path.dirname(os.path.dirname(HERE)), "diagrams", "data", name)
    if not os.path.exists(path) or open(path, "rb").read() != data:
        with open(path, "wb") as f:
            f.write(data)


def images():
    out, lines = {}, []
    for name, (k0, k_of, t, w) in paths().items():
        s0 = head(k0.real, k0.imag)
        good = picture(s0, k0, w)
        ref = np.sqrt(np.mean(abs(good) ** 2))
        out[name, "good"] = good
        out[name, "off"] = picture(s0 * np.exp(-2j * np.pi * 50 * t), k0, w)
        for d, tag in ((2e-6, "late"), (10e-6, "late10")):
            kd = k_of(d)
            out[name, tag] = picture(head(kd.real, kd.imag), k0, w)
        e = {q: 100 * np.sqrt(np.mean((abs(out[name, q]) - abs(good)) ** 2)) / ref for q in ("off", "late", "late10")}
        noise = math.sqrt(np.sum(w ** 2))
        lines.append(f"{name:7s} samples {len(k0)}, centre {abs(good[N // 2, N // 2]):.3f}; change by 50 Hz {e['off']:.1f} %, "
                     f"2 us {e['late']:.1f} %, 10 us {e['late10']:.1f} %; time {t.max() * 1e3 - t.min() * 1e3:.2f} ms")
        x = (np.arange(N) - N // 2) * FOV / N * 1e3
        for q in ("good", "off", "late"):
            v = np.where(np.add.outer(x ** 2, x ** 2) < 112 ** 2, abs(out[name, q]), 0)
            write_png(f"ch15-im-{name}-{q}.png", v / 1.8)
    write_output(__file__, "h_images", lines)
    return out


def h_paths():
    t, k, g = spiral(200.)
    t2, k2, g2 = spiral(SPIRAL_SLEW)
    lam = 1 / (2 * math.pi * FOV)
    phi = 2 * math.pi * FOV * KMAX
    s = math.sqrt(GBAR * 200 / lam)
    lines = [f"turns {FOV * KMAX:.0f}, length {math.pi * KMAX ** 2 * FOV:.0f} /m, lines {N * WIDTH:.0f} /m, "
             f"at 45 mT/m {math.pi * KMAX ** 2 * FOV / GBAR / .045 * 1e3:.2f} ms",
             f"spiral 200 T/m/s: {t[-1] * 1e3:.2f} ms, end gradient {abs(g[-1]) * 1e3:.2f} mT/m; formula (2/3)phi^1.5/sqrt: "
             f"{2 / 3 * phi ** 1.5 / s * 1e3:.2f} ms, end {math.sqrt(KMAX * 200 / GBAR) * 1e3:.2f}",
             f"nerve limit at each instant: slew {spiral_limit():.1f} -> {SPIRAL_SLEW}: {t2[-1] * 1e3:.2f} ms, end {abs(g2[-1]) * 1e3:.2f} mT/m, "
             f"swing {2 * abs(g2[-1]) * 1e3:.1f} mT/m, ts {2e3 * abs(g2[-1]) / SPIRAL_SLEW:.3f} ms; at 200 the output is {spiral_load(200.):.2f} of the limit",
             f"cautious, separate maxima added: slew {spiral_limit(separate_maxima):.1f}, "
             f"{spiral(math.floor(spiral_limit(separate_maxima)))[0][-1] * 1e3:.1f} ms",
             f"time to half radius {np.interp(KMAX / 2, abs(k2), t2) * 1e3:.2f} ms = {np.interp(KMAX / 2, abs(k2), t2) / t2[-1]:.3f} "
             f"(power 1.5 gives {.5 ** 1.5:.3f})"]
    for arms in (1, 2, 4, 8):
        ta, _, ga = spiral(SPIRAL_SLEW, arms=arms)
        lines.append(f"  {arms} arms: {ta[-1] * 1e3:.2f} ms each, end {abs(ga[-1]) * 1e3:.1f} mT/m, total {arms * ta[-1] * 1e3:.1f}, "
                     f"50 Hz phase {50 * ta[-1]:.2f} turns")
    m = math.ceil(math.pi * N / 2)
    lines.append(f"radial spokes {m}; sampling time {m * 2} ms against 128 ms; noise factor radial {math.sqrt(4 / 3):.3f}, "
                 f"slew-limited spiral {math.sqrt(.8 * 4 / 3):.3f}")
    # density of samples along the radius, relative to the edge
    lines.append(f"disc against sinc: first zero {1.2197:.3f}, half width {1.4100 / 1.2067:.3f}")
    write_output(__file__, "h_paths", lines)


def i_field():
    area = WIDTH / GBAR
    esp = trapezoid(area, **PLAN)[0]
    ms = mean_square(area, **PLAN)
    lines = [f"mean of G^2: {ms * 1e6:.1f} (mT/m)^2, rms {math.sqrt(ms) * 1e3:.2f}"]
    for z in (.02, .05, .10):
        f = GBAR * ms * z * z / 6
        lines.append(f"  concomitant 3 T, z = {z * 100:.0f} cm: {f:.2f} Hz, shift {f * N * esp:.3f} px = {f * N * esp * 3.5:.2f} mm")
    g = read("ch13", "bench_readout_gradient")
    for z in (.05,):
        f = GBAR * (g * z) ** 2 / .1
        lines.append(f"  bench 50 mT, readout, z = 5 cm: {f:.1f} Hz, along x {f / (GBAR * g) * 1e3:.3f} mm; "
                     f"the same train at 50 mT, 10 cm: {GBAR * ms * .01 / .1:.0f} Hz")
    c = -.05 / .2 ** 2
    for x in (.05, .10, .20):
        lines.append(f"  field 5 % low at 20 cm: x {x * 100:.0f} cm -> image {(x + c * x ** 3) * 1e3:.2f} mm, error "
                     f"{-c * x ** 3 * 1e3:.2f} mm, local gradient {1 + 3 * c * x * x:.4f}, brightness {1 / (1 + 3 * c * x * x):.3f}")
    lines.append(f"sound: {1 / (2 * esp):.0f} Hz")
    mean = area / esp
    lines.append(f"fat {FAT * N * esp:.2f} px = {FAT * N * esp * 3.5:.1f} mm; Hz per pixel: y {1 / (N * esp):.1f}, x {GBAR * PLAN['g'] * FOV / N / 1e3:.2f} k; "
                 f"dt <= {1e6 / (GBAR * PLAN['g'] * FOV):.2f} us; signal left {math.exp(-N * esp / .046):.3f}")
    lines.append(f"noise: 128 ms / train {128e-3 / N / esp:.3f}, root {math.sqrt(128e-3 / N / esp):.3f}, uneven {math.sqrt(ms) / mean:.3f}, "
                 f"product {math.sqrt(128e-3 / N / esp * ms) / mean:.2f}")
    for n in (36, 40, 48):
        lines.append(f"  {n} lines: {n * esp * 1e3:.1f} ms")
    lines.append(f"answer: line {esp * 1e3:.4f} ms, 64 lines {N * esp * 1e3:.2f} ms, shift 25 Hz {25 * N * esp:.2f} px")
    write_output(__file__, "i_field", lines)


def j_moment():
    a, sep, v = 5e-6, 2e-3, .5
    lines = [f"pair 5 mT ms/m, centres 2 ms apart: M1 {a * sep * 1e9:.1f} mT ms^2/m; 0.5 m/s: {GBAR * a * sep * v:.4f} turns "
             f"= {360 * GBAR * a * sep * v:.1f} deg"]
    lines.append(f"half a turn at 1 m/s: M1 = {1 / (2 * GBAR) * 1e9:.2f} mT ms^2/m, area for 2 ms {1 / (2 * GBAR) / 2e-3 * 1e6:.2f} mT ms/m")
    lobes = lambda areas: (sum(areas), sum(q * j for j, q in enumerate(areas)), sum(q * j * j for j, q in enumerate(areas)))
    lines.append(f"areas 1,-1: {lobes((1, -1))}; 1,-2,1: {lobes((1, -2, 1))}")
    write_output(__file__, "j_moment", lines)


def x_exercises():
    lines = ["1) " + txt(trapezoid(25e-6, **CLINIC)) + " | bench " + txt(trapezoid(25e-6, **BENCH))]
    k = 1 / (2 * .8e-3)
    lines.append(f"2) pixel 0.8 mm: kmax {k:.0f}, area {k / GBAR * 1e6:.2f}; " + txt(trapezoid(k / GBAR, **CLINIC)))
    fov, n, hz = .24, 320, 300
    g = hz * n / GBAR / fov
    lines.append(f"3) 240 mm, 320, 300 Hz/px: dt {1e6 / (hz * n):.2f} us, T {1e3 / hz:.2f} ms, G {g * 1e3:.2f}, kmax {n / fov / 2:.0f}, "
                 f"fat {FAT / hz:.2f} px, ramp {g / 200 * 1e3:.3f} ms, prephase area {(g / hz / 2 + g * g / 400) * 1e6:.2f}")
    esp = .7e-3
    lines.append(f"4) 96 lines, 0.7 ms: {96 * esp * 1e3:.1f} ms, {1 / 96 / esp:.2f} Hz/px, 217 Hz {217 * 96 * esp:.1f} px; two shots half")
    a = 128 / .256 / GBAR * 2
    lines.append(f"5) swing 80 mT/m at 200 LR: ts .4, load {nerve_load({'LR': .08}, {'LR': 200.}):.3f}; needed ts {80 * .8 * RADIUS / 16 - .36:.2f} ms, "
                 f"slew {80 / (80 * .8 * RADIUS / 16 - .36):.0f}; r = 10 cm: {nerve_load({'LR': .08}, {'LR': 200.}, r=.1):.3f}")
    d = 4.0 / (4 * math.pi * GBAR * 20e-3)
    lines.append(f"6) slope 4 rad/m at 20 mT/m: delay {d * 1e6:.3f} us; ghost at 8 cm {math.sin(2 * math.pi * GBAR * .02 * d * .08):.3f}")
    lines.append(f"7) spiral 200 mm, 2.5 mm: turns {.2 * 200:.0f}, length {math.pi * 200 ** 2 * .2:.0f}, 1 arm "
                 f"{spiral(100., fov=.2, kmax=200.)[0][-1] * 1e3:.1f} ms; formula one arm "
                 f"{2 / 3 * (2 * math.pi * 40) ** 1.5 / math.sqrt(GBAR * 100 * 2 * math.pi * .2) * 1e3:.2f}")
    for m in (4, 5, 6, 7, 8):
        lines.append(f"     {m} arms: {spiral(100., fov=.2, kmax=200., arms=m)[0][-1] * 1e3:.2f} ms, end "
                     f"{abs(spiral(100., fov=.2, kmax=200., arms=m)[2][-1]) * 1e3:.1f} mT/m; formula "
                     f"{2 / 3 * (2 * math.pi * 40 / m) ** 1.5 / math.sqrt(GBAR * 100 * 2 * math.pi * .2 / m) * 1e3:.2f}")
    lines.append(f"8) slab 160 mm, 1 mm, 192 lines, TR 8 ms: {160 * 192 * 8e-3:.0f} s; SNR against one 1 mm slice sqrt(160) {160 ** .5:.1f}")
    lines.append(f"9) volt: L 0.7 mH, 600 A, 45 mT/m at 200: rise {45 / 200:.3f} ms, {0.7e-3 * 600 / .225e-3:.0f} V, plus 0.1 ohm {60:.0f} V")
    # design: 192 mm, 3 mm, 64 lines
    w = 1 / .003
    p = trapezoid(w / GBAR, .02, 110)
    lines.append(f"10) 192 mm, 3 mm: area {w / GBAR * 1e6:.3f}, {txt(p)}, 64 lines {64 * p[0] * 1e3:.1f} ms, 25 Hz {25 * 64 * p[0]:.2f} px, "
                 f"dt {1e6 / (GBAR * .02 * .192):.2f}, nerve LR {nerve_load({'LR': .04}, {'LR': 110.}):.3f}")
    for ax in ("LR", "AP"):
        lines.append(f"   self-test +-20 at 100 {ax}: {nerve_load({ax: .04}, {ax: 100.}):.3f}")
    lines.append(f"11) shift of the echo: 20 us late at 100 kHz: {20e-6 * 1e5:.0f} samples")
    write_output(__file__, "x_exercises", lines)


def design(g, slew, fov, n, r=RADIUS):
    """The reader's own machine: pulse, zigzag, nerve load, spiral."""
    area = n / fov / GBAR
    p = trapezoid(area, g, slew)
    print("prephasing:", txt(trapezoid(area / 2, g, slew)))
    print("one line, sampled on the ramps:", txt(p))
    print(f"{n} lines: {n * p[0] * 1e3:.2f} ms; 25 Hz moves {25 * n * p[0]:.2f} pixels; dt <= {1e6 / (GBAR * p[1] * fov):.2f} us")
    print(f"nerve limit, normal mode, effective radius {r:.2f} m:")
    for ax in WEIGHT:
        t, peak, s = nerve_line(area, ax, slew=slew, gmax=g, r=r)
        print(f"  readout {ax}: output/limit {nerve_load({ax: 2 * p[1]}, {ax: slew}, r=r):.2f}; "
              f"shortest allowed {n * t * 1e3:.1f} ms with {peak * 1e3:.1f} mT/m, {s:.0f} T/m/s")
    t, k, gr = spiral(slew, g, fov, n / fov / 2, dt=2e-7)
    print(f"spiral, one arm, machine limits: {t[-1] * 1e3:.2f} ms, end gradient {abs(gr[-1]) * 1e3:.1f} mT/m, "
          f"nerve {spiral_load(slew, g, fov, n / fov / 2, r):.2f} of the limit")


def main():
    if len(sys.argv) in (5, 6):
        g, s, f, n, *r = map(float, sys.argv[1:])
        return design(g / 1e3, s, f / 1e3, int(n), *r)
    for f in (a_pulse, b_timing, c_spoil, d_band, e_zigzag, f_nerve, h_paths, i_field, j_moment, x_exercises):
        f()
        print()
    g_delay(images())
    esp = trapezoid(WIDTH / GBAR, **PLAN)[0]
    src = dict(tag="computed", source="companion/ch15/gradients.py", retrieved="2026-12-24")
    publish("ch15", {
        "head_epi_line_time": dict(value=round(esp, 8), unit="s", note="224 mm, 64 lines, ramp 0.16 ms, flat 0.20 ms, ramps sampled, normal mode left-right", **src),
        "head_epi_readout_time": dict(value=round(N * esp, 7), unit="s", note="64 lines, one excitation", **src),
        "head_epi_peak_gradient": dict(value=round(PLAN["g"], 6), unit="T/m", note="readout axis", **src),
        "head_epi_slew": dict(value=round(PLAN["slew"], 2), unit="T/m/s", note="readout axis", **src),
        "head_epi_shortest_readout": dict(value=round(N * nerve_line(WIDTH / GBAR, "LR")[0], 6), unit="s",
                                          note="nerve limit, normal mode, left-right, effective radius 0.34 m, no raster", **src),
        "effective_radius": dict(value=RADIUS, unit="m", note="A-300; one older whole-body coil; the maker declares the real value", **src),
        "head_epi_rms_gradient": dict(value=round(math.sqrt(mean_square(WIDTH / GBAR, **PLAN)), 6), unit="T/m",
                                      note="readout axis, during the train", **src),
        "head_epi_nerve_load": dict(value=round(nerve_load({"LR": 2 * PLAN["g"]}, {"LR": PLAN["slew"]}), 4), unit="",
                                    note="output over the normal-mode limit, readout left-right, effective radius 0.34 m", **src),
        "clinical_spiral_time": dict(value=round(float(spiral(SPIRAL_SLEW)[0][-1]), 6), unit="s",
                                     note=f"one arm, 224 mm, 3.5 mm, slew {SPIRAL_SLEW} T/m/s by the nerve limit at each instant, effective radius 0.34 m", **src)})


if __name__ == "__main__":
    main()
