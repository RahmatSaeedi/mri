"""Chapter 19: every number and curve of the chapter. Needs numpy and scipy, not pypulseq.

    python companion/ch19/lab.py                       # all numbers and plots (about a minute)
    python companion/ch19/lab.py FILE.seq --spins 11   # your own file: signals of the five tubes
    python companion/ch19/lab.py --studio TR TE N      # your TR, TE (ms), number of averages for the design studio

Data for other programs: companion/ch19/expected/handover.json.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
import math
import os
import sys

import numpy as np
from scipy.linalg import expm

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import publish, read, write_csv, write_output  # noqa: E402
from ch16.contrast import LOW, write_png  # noqa: E402
from ch19.bloch import TURN, Spins, image, read_seq, run, step  # noqa: E402

FILE = {k: os.path.join(HERE, "expected", k + ".seq") for k in ("bench_se", "bench_se_phase")}
PIXEL, N = 2e-3, 64
TR, TE = .300, .010
PLACE = {"W": (34, 20), "G": (0, 20), "L": (-34, 20), "C": (17, -20), "F": (-17, -20)}    # mm; radius 10
F0 = read("ch11", "larmor_frequency_bench")
WORST = read("ch20", "bench_required_deviation") * 1e-6 * F0          # Hz over the 20 cm sphere
KAPPA = read("ch16", "bench_snr_unit")
RINGING = read("ch35", "dead_time_bench")                             # s, coil ringing without damping
WATER = 2.02e-9                                                      # diffusion of water at 20 C, m^2/s (chapter 12)
GRID = (np.arange(N) - N // 2) * PIXEL * 1e3


def inside(k, radius):
    a, b = np.meshgrid(GRID, GRID)
    return (a - PLACE[k][0])**2 + (b - PLACE[k][1])**2 <= radius**2


def tubes(per_pixel, field=0.0, centre=0.0, tissue=LOW):
    """Five tubes; per_pixel spins in every pixel, evenly spaced along x; field: Hz at 10 cm, grows with r^2."""
    parts = []
    a, b = np.meshgrid(GRID, GRID)
    off = ((np.arange(per_pixel) + .5) / per_pixel - .5) * PIXEL * 1e3
    for k in PLACE:
        s = inside(k, 10)
        x, y = (a[s][:, None] + off).ravel(), np.repeat(b[s], per_pixel)
        t1, t2, water = tissue[k]
        parts.append(np.c_[x, y, np.full(x.size, t1), np.full(x.size, t2), np.full(x.size, water / per_pixel)])
    x, y, t1, t2, w = np.concatenate(parts).T
    return Spins(x / 1e3, y / 1e3, field * (x**2 + y**2) / 1e4 - centre, t1 / 1e3, t2 / 1e3, w)


def mean_of(im, k, radius=6):
    return float(abs(im)[inside(k, radius)].mean() / N**2)


def picture(name, per_pixel, **kw):
    im = image(run(read_seq(FILE[name]), tubes(per_pixel, **kw)))
    return im, {k: mean_of(im, k) for k in PLACE}


def row(s):
    return "  ".join(f"{k} {v:.4f}" for k, v in s.items()) + f"  C/W {s['C'] / s['W']:.3f}"


# ------------------------------------------------ one voxel, short pulses
# [start: voxel]
def voxel(tissue, n, turns=2.0, increment=0.0, tr=TR, te=TE, offset=0.0, repeats=200, b1=1.0):
    """Echoes of a voxel with n spins; the spoiler gives `turns` turns."""
    t1, t2, water = tissue[0] / 1e3, tissue[1] / 1e3, tissue[2]
    wave = np.exp(-1j * TURN * turns * ((np.arange(n) + .5) / n - .5))      # crusher or spoiler
    m, z, out = np.zeros(n, complex), np.ones(n), []
    for p in range(repeats):
        phase = math.radians(increment * p * (p + 1) / 2)
        m, z = step(m, z, 1e-9, 0, .25e9 * b1, phase, t1, t2)           # 90
        m, z = step(m, z, te / 2, offset, 0, 0, t1, t2)
        m, z = step(m * wave, z, 1e-9, 0, .5e9 * b1, phase + math.pi / 2, t1, t2)
        m, z = step(m * wave, z, te / 2, offset, 0, 0, t1, t2)
        out.append(water * m.mean() * np.exp(-1j * phase))
        m, z = step(m * wave, z, tr - te, offset, 0, 0, t1, t2)
    return np.array(out)
# [end: voxel]


def formula(tissue, tr=TR, te=TE):
    t1, t2, w = tissue[0] / 1e3, tissue[1] / 1e3, tissue[2]
    return w * (1 - 2 * math.exp(-(tr - te / 2) / t1) + math.exp(-tr / t1)) * math.exp(-te / t2)


def by_phase(tissue, phi, tr=TR, te=TE):
    """Steady echo of a spin whose transverse part turns by phi between echo and next pulse (key derivation)."""
    t1, t2, w = tissue[0] / 1e3, tissue[1] / 1e3, tissue[2]
    e1, e2 = math.exp(-tr / t1), math.exp(-tr / t2)
    r = 1 - 2 * math.exp(-(tr - te / 2) / t1) + e1
    return w * r * (1 + e2 * np.cos(phi)) / (1 - e1 * e2**2 + e2 * (1 - e1) * np.cos(phi)) * math.exp(-te / t2)


def full_voxel(tissue, tr=TR, te=TE):
    """Mean of by_phase over all phases, in closed form."""
    t1, t2, w = tissue[0] / 1e3, tissue[1] / 1e3, tissue[2]
    e1, e2 = math.exp(-tr / t1), math.exp(-tr / t2)
    r = 1 - 2 * math.exp(-(tr - te / 2) / t1) + e1
    a, b = 1 - e1 * e2**2, e2 * (1 - e1)
    return w * r * (e2 / b + (1 - a * e2 / b) / math.sqrt(a * a - b * b)) * math.exp(-te / t2)


# ------------------------------------------------------------ lessons
def a_step():
    lines = []
    m, z = step(1 + 0j, 0.0, 1e-3, 250.0, 0.0, 0.0, .3, .1)
    lines.append(f"250 Hz above the reference, 1 ms, T1 300, T2 100 ms: Mx {m.real:.4f}, My {m.imag:.4f}, Mz {z:.4f}")
    m, z = step(0j, 1.0, .3e-3, 0.0, 1 / 1.2e-3, 0.0, 1e9, 1e9)
    lines.append(f"rectangular pulse 833.3 Hz, 0.3 ms: My {m.imag:.6f}, Mz {z:.6f}")
    lines.append(f"833.3 Hz are {1e6 * 833.333 / 42.577e6:.2f} uT")
    s = Spins(f=500.0, t1=.29, t2=.1)
    s.pulse(.3e-3, 833.333, 0)
    lines.append(f"the same pulse for a spin 500 Hz off: size of Mxy {abs(s.m[0]):.4f}, Mz {s.z[0]:.4f}")
    write_output(__file__, "a_step", lines)


FAULTS = ("none", "no 2 pi", "T1 and T2 exchanged", "no regrowth", "turns the wrong way", "Euler step", "one spin in a voxel")


def faulty(kind):
    def f(m, z, dt, f0, b1, phase, t1, t2):
        if kind == "no 2 pi":
            f0, b1 = f0 / TURN, b1 / TURN
        if kind == "T1 and T2 exchanged":
            t1, t2 = t2, t1
        if kind == "turns the wrong way":
            f0 = -f0
        if kind == "Euler step":
            for _ in range(max(1, round(dt / 10e-6))):
                h = dt / max(1, round(dt / 10e-6))
                n = b1 * np.exp(1j * phase)
                dm = -1j * TURN * (f0 * m - n * z) - m / t2
                dz = -TURN * (np.conj(n) * m).imag + (1 - z) / t1
                m, z = m + h * dm, z + h * dz
            return m, z
        m, z = step(m, z, dt, f0, b1, phase, t1, t2)
        return m, z - (1 - np.exp(-dt / t1)) if kind == "no regrowth" else z
    return f


def tests(kind):
    """The six tests of the chapter -> name: relative error."""
    st, out = faulty(kind), {}
    m, z = st(1 + 0j, 0.0, 1e-3, 250.0, 0.0, 0.0, .3, .1)
    out["free turn"] = abs(m - (-1j * math.exp(-.01)))
    m, z = 0j, 1.0
    for _ in range(100):
        m, z = st(m, z, 10e-6, 500.0, 833.0, .3, 1e12, 1e12)
    out["length"] = abs(math.sqrt(abs(m)**2 + z**2) - 1)
    m, z = st(0j, 0.0, .3 * math.log(2), 0.0, 0.0, 0.0, .3, .1)
    out["recovery"] = abs(z - .5) / .5
    m, z, a = 0j, 1.0, math.radians(20)
    for _ in range(300):
        m, z = st(0j, z, 1e-4, 0.0, a / TURN / 1e-4, 0.0, .3, .1)
        s = abs(m)
        m, z = st(m, z, 10e-3, 0.0, 0.0, 0.0, .3, .1)
    e1 = math.exp(-10.1e-3 / .3)
    out["Ernst"] = abs(s / (math.sin(a) * (1 - e1) / (1 - e1 * math.cos(a))) - 1)
    f = np.linspace(-200, 200, 401)
    m, z = np.zeros(401, complex), np.ones(401)
    m, z = st(m, z, 1e-6, f, .25e6, 0.0, .3, .1)
    m, z = st(m, z, 20e-3, f, 0.0, 0.0, .3, .1)
    m, z = st(m, z, 1e-6, f, .5e6, math.pi / 2, .3, .1)
    m, z = st(m, z, 20e-3, f, 0.0, 0.0, .3, .1)
    out["echo"] = abs(abs(m.mean()) / math.exp(-.4) - 1)
    # a point at +20 mm: k from -32 to 31 steps of 1/128 mm, one step in 20 us
    m, z = 1 + 0j, 0.0
    f0, sig = 20e-3 / .128 / 20e-6, []
    m, z = st(m, z, 640e-6, -f0, 0.0, 0.0, 1e9, 1e9)
    for _ in range(64):
        sig.append(m)
        m, z = st(m, z, 20e-6, f0, 0.0, 0.0, 1e9, 1e9)
    line = abs(np.fft.fftshift(np.fft.ifft(np.fft.ifftshift(sig))))
    out["place"] = abs(GRID[line.argmax()] - 20) / 20
    return out


def d_tests():
    lines = ["relative error of six tests; over 0.01 = fault found"]
    for k in FAULTS:
        t = tests("none" if k == "one spin in a voxel" else k)
        lines.append(f"{k:22s} " + "  ".join(f"{n} {v:.2g}{'*' if not v < .01 else ''}" for n, v in t.items()))
    write_output(__file__, "d_tests", lines)


def e_halving():
    lines = []
    for dt in (20e-6, 10e-6, 5e-6):
        blocks, s = read_seq(FILE["bench_se"]), []
        for n in (1, 2):
            im = image(run(blocks, tubes(n), dt=dt))
            s.append(mean_of(im, "C") / mean_of(im, "W"))
        lines.append(f"RF step {1e6 * dt:.0f} us: C/W with 1 spin {s[0]:.5f}, with 2 spins {s[1]:.5f}")
    # a shaped pulse in a gradient: sinc with Hann window, 1.88 ms, 5 mm at 10 mT/m, T1 290, T2 100 ms
    T, f = 1.88e-3, np.linspace(-3000, 3000, 121)
    shape = lambda t: np.sinc(4 * (t / T - .5)) * (.5 + .5 * np.cos(TURN * (t / T - .5)))  # noqa: E731
    q = np.arange(20000) + .5
    peak = .25 / (shape(q / 20000 * T).mean() * T)

    def slice_(n):
        m, z = np.zeros(f.size, complex), np.ones(f.size)
        for i in range(n):
            m, z = step(m, z, T / n, f, peak * shape((i + .5) * T / n), 0.0, .29, .1)
        return m
    best, rows = slice_(8192), []
    last = None
    for n in (8, 16, 32, 64, 128, 256):
        now = slice_(n)
        err = abs(now - best).max()
        diff = "" if last is None else f"{abs(now - last).max():.2e}"
        rows.append((1e6 * T / n, err))
        lines.append(f"shaped pulse, {n:4d} steps of {1e6 * T / n:6.1f} us: largest error of Mxy {err:.2e}; change by the last halving {diff}")
        last = now
    write_csv("ch19-halving.csv", ("h", "e"), rows)
    # rotation then relaxation against the matrix exponential, one rectangular pulse
    b1, f0, t1, t2, T = 833.333, 500.0, .29, .1, .6e-3
    w, d = TURN * b1, TURN * f0
    A = np.array([[-1 / t2, d, 0, 0], [-d, -1 / t2, w, 0], [0, -w, -1 / t1, 1 / t1], [0, 0, 0, 0]])
    ex = expm(A * T) @ [0, 0, 1, 1]
    for n in (1, 2, 4, 8, 60):
        m, z = 0j, 1.0
        for _ in range(n):
            m, z = step(m, z, T / n, f0, b1, 0.0, t1, t2)
        lines.append(f"180 pulse, 500 Hz off, {n} steps: distance from the exact answer {math.hypot(abs(m - ex[0] - 1j * ex[1]), z - ex[2]):.2e}")
    write_output(__file__, "e_halving", lines)


def f_voxel():
    lines, turns = [], np.array([-3, -1, 1, 3]) / 8
    for k in range(5):
        a = np.exp(-1j * TURN * turns * k)
        lines.append(f"4 spins after {k} spoilers: phases {np.round((-360 * turns * k) % 360, 1)}, sum {a.sum().real:.3f}")
    e1, e2 = math.exp(-300 / 3700), math.exp(-300 / 1600)
    r = 1 - 2 * math.exp(-295 / 3700) + e1
    lines.append(f"liquid: E1 {e1:.4f}, E2 {e2:.4f}, R {r:.4f}; R/(1-E1E2) {r / (1 - e1 * e2):.4f}; R/(1+E1E2) {r / (1 + e1 * e2):.4f}; decay to the echo {math.exp(-10 / 1600):.4f}")
    e1, e2 = math.exp(-300 / 290), math.exp(-300 / 100)
    lines.append(f"white: E1 {e1:.4f}, E2 {e2:.4f}, E1E2 {e1 * e2:.4f}")
    phi = np.linspace(-180, 180, 181)
    write_csv("ch19-phase.csv", ("phi", "liquid", "white"), [(p, by_phase(LOW["C"], math.radians(p)), by_phase(LOW["W"], math.radians(p))) for p in phi])
    lines.append(f"by phase: liquid at 0 {by_phase(LOW['C'], 0):.4f}, at 90 {by_phase(LOW['C'], math.pi / 2):.4f}, at 180 {by_phase(LOW['C'], math.pi):.4f}, mean {full_voxel(LOW['C']):.4f}")
    lines.append("closed mean / formula of chapter 16: " + ", ".join(f"{k} {full_voxel(LOW[k]):.4f} {formula(LOW[k]):.4f}" for k in LOW))
    f = 1 / (2 * (TR - TE))
    lines.append(f"offset {f:.2f} Hz ({1e6 * f / F0:.2f} ppm): one spin {abs(voxel(LOW['C'], 1, offset=f)[-1]):.4f}, 7 spins {abs(voxel(LOW['C'], 7, offset=f)[-1]):.4f}; without: {abs(voxel(LOW['C'], 1)[-1]):.4f}, {abs(voxel(LOW['C'], 7)[-1]):.4f}")
    write_output(__file__, "f_voxel", lines)


def g_number():
    lines = ["liquid tube, echo in the steady state; number of spins in a voxel: signal"]
    for turns in (1, 2, 4):
        lines.append(f"  {turns} turns: " + ", ".join(f"{n}: {abs(voxel(LOW['C'], n, turns)[-1]):.4f}" for n in (1, 2, 3, 4, 5, 7, 8, 11, 16, 32, 64)))
    W, t2 = 100.0, .1
    t = np.linspace(0, .16, 321)
    decay = np.exp(-t / t2)
    even = lambda n: np.cos(TURN * np.outer(t, ((np.arange(n) + .5) / n - .5) * W)).mean(1) * decay  # noqa: E731
    rng = np.random.default_rng(19)                       # first and only seed
    ran = np.exp(-1j * TURN * np.outer(t, (rng.random(100) - .5) * W)).mean(1) * decay
    write_csv("ch19-number.csv", ("t", "exact", "ten", "random"), [(1e3 * a, abs(b), abs(c), abs(d)) for a, b, c, d in zip(t, np.sinc(W * t) * decay, even(10), ran)])
    lines.append(f"100 Hz across the voxel, 10 even spins: at 100 ms {abs(even(10)[200]):.4f}, true {abs(np.sinc(W * t[200])) * decay[200]:.1e}; exp(-1) {math.exp(-1):.4f}")
    late = (t > .03) & (t < .09)
    lines.append(f"  100 random spins, 30 to 90 ms, before the decay: root mean square {np.sqrt(np.mean((abs(ran) / decay)[late]**2)):.3f}, expected 0.1")
    lines.append(f"  20 even spins, largest error up to 160 ms {abs(abs(even(20)) - abs(np.sinc(W * t) * decay)).max():.4f}")
    write_output(__file__, "g_number", lines)


# [start: walk]
def walk(tube, increment, ppm, diffusion=WATER, n=40000, pulses=50, last=25, seed=19):
    """Bloch-Torrey by random walk with the pulses and times of the file -> mean size of the echo in the 2 mm
    pixels of a tube. The field error is ppm over the 20 cm sphere, grows with r^2 and is constant along the tube."""
    rng = np.random.default_rng(seed)
    t1, t2, water = tube_data(tube)
    r, a = 6e-3 * np.sqrt(rng.random(n)), TURN * rng.random(n)
    x, y = PLACE[tube][0] / 1e3 + r * np.cos(a), PLACE[tube][1] / 1e3 + r * np.sin(a)
    pixel = np.unique(np.round(x / PIXEL) * 1000 + np.round(y / PIXEL), return_inverse=True)[1]
    top = ppm * 1e-6 * F0
    field = lambda x, y: top * (x * x + y * y) / .01 - 265 * ppm / 1600  # noqa: E731
    m, z, out = np.zeros(n, complex), np.full(n, (formula if increment else full_voxel)(LOW[tube]) / water), 0       # near the steady state

    def free(t, area=0.0):
        """Exact for a linear field: displacement and time integral of the path are drawn together."""
        nonlocal m, z, x, y
        m = m * np.exp(-1j * TURN * area * x)
        dx, dy = (math.sqrt(2 * diffusion * t) * rng.standard_normal((2, n)))
        ex, ey = (math.sqrt(2 * diffusion * t / 12) * rng.standard_normal((2, n)))
        f = field(x + dx / 2 + ex, y + dy / 2 + ey)
        x, y = x + dx, y + dy
        m, z = step(m, z, t, f, 0, 0, t1, t2)

    for p in range(pulses):
        phase = math.radians(increment * p * (p + 1) / 2 % 360)
        m, z = step(m, z, .3e-3, field(x, y), 1 / 1.2e-3, phase, t1, t2)
        free(4.55e-3, 1000)
        m, z = step(m, z, .6e-3, field(x, y), 1 / 1.2e-3, phase + math.pi / 2, t1, t2)
        free(4.7e-3, 1000)
        if p >= pulses - last:
            out = out + m * np.exp(-1j * phase) / last
        free(2.4e-3, 1000)                                            # spoiler, then waiting
        free(TR - TE - .15e-3 - 2.4e-3)
    count = np.bincount(pixel)
    size = np.hypot(np.bincount(pixel, out.real), np.bincount(pixel, out.imag))
    return water * float(size.sum() / count.sum())
# [end: walk]


def tube_data(k):
    return LOW[k][0] / 1e3, LOW[k][1] / 1e3, LOW[k][2]


def k_machine(hand, s):
    """Both files in four fields, with diffusion; error of B1; first recorded lines."""
    lines = ["liquid and white tube, finite pulses, random walk; field in ppm over the 20 cm sphere"]
    names = {"C": "csf", "W": "white"}
    key = {800: "_half_field", 1600: "_field"}
    cases = ((0, 0), (WATER, 0), (WATER, 800), (WATER, 1600), (0, 1600), (WATER, 2400), (WATER, 3300))
    jobs = [(k, inc, ppm, d) for d, ppm in cases for inc in (0, 117) for k in "CW"]
    with ProcessPoolExecutor(4) as pool:
        done = dict(zip(jobs, pool.map(walk, *zip(*jobs))))
    unit = KAPPA * 400 * math.sqrt(64 * 1.28e-3)
    for d, ppm in cases:
        v = {(inc, k): done[k, inc, ppm, d] for inc in (0, 117) for k in "CW"}
        q = [v[i, "C"] / v[i, "W"] for i in (0, 117)]
        lines.append(f"  {ppm:4d} ppm, {'with' if d else 'no'} diffusion: file 1 liquid {v[0, 'C']:.4f} white {v[0, 'W']:.4f} ratio {q[0]:.3f};"
                     f" file 2 {v[117, 'C']:.4f} {v[117, 'W']:.4f} {q[1]:.3f}; liquid differs by {unit * abs(v[0, 'C'] - v[117, 'C']):.1f} times the noise of a pixel")
        if d and ppm in key:
            note = f"random walk with diffusion of water at 20 C, {ppm} ppm over the 20 cm sphere growing with r^2, constant along the tube"
            hand["bench_se_ratio_csf_white" + key[ppm]] = record(round(q[1], 2), "", "phase step 117 degrees; " + note)
            hand["bench_se_ratio_csf_white_no_phase" + key[ppm]] = record(round(q[0], 2), "", "constant phase; " + note)
        if d and ppm == 1600:
            for (inc, k), w in v.items():
                hand[f"bench_se{'' if inc else '_no_phase'}_field_signal_{names[k]}"] = record(round(w, 3), "", ("phase step 117; " if inc else "constant phase; ") + note)
    # noise and seed: how far the ratio of the hardest case moves
    lines.append("  other seed, 1600 ppm, file 1: ratio " + f"{walk('C', 0, 1600, seed=20) / walk('W', 0, 1600, seed=20):.3f}")
    for g in (PLACE["C"], PLACE["W"]):
        slope = 2 * WORST * math.hypot(*g) * 1e-3 / .01
        lines.append(f"  slope of the field at {math.hypot(*g):.1f} mm: {slope / 1e3:.1f} kHz/m = {1e3 * slope / 42.577e6:.2f} mT/m; turns in a pixel in 290 ms {slope * .29 * PIXEL:.1f}")
    for b1 in (.9, 1.0, 1.1):
        a = [[abs(voxel(LOW[k], 64, increment=i, b1=b1)[-64:]).mean() for k in "CW"] for i in (0, 117)]
        lines.append(f"  B1 times {b1}: ratio file 1 {a[0][0] / a[0][1]:.3f}, file 2 {a[1][0] / a[1][1]:.3f} (mean of the last 64 repetitions)")
    lines.append(f"  pixels in the mean of a tube: {inside('C', 6).sum()}")
    for i in (0, 117):
        v = abs(voxel(LOW["C"], 64, increment=i))
        lines.append(f"  phase step {i}: first recorded lines over the steady state " + ", ".join(f"{q:.2f}" for q in v[16:26] / v[-1]) + f"; line of k = 0: {v[48] / v[-1]:.3f}")
    lines.append(f"  time from the end of the 180 pulse to the first sample {.1 + 3.65 + .31:.2f} ms; ringing of the coil (chapter 35) {1e6 * RINGING:.0f} us")
    write_output(__file__, "k_machine", lines)


def record(v, u, n, t="computed"):
    return {"value": v, "unit": u, "note": n, "tag": t, "source": "companion/ch19/lab.py", "retrieved": "2026-12-24"}


def h_answer(hand):
    lines, s = [], {}
    im1, s["one"] = picture("bench_se", 1)
    im2, s["two"] = picture("bench_se", 2)
    im7, s["seven"] = picture("bench_se", 7)
    _, s["eleven"] = picture("bench_se", 11)
    imp, s["phase"] = picture("bench_se_phase", 7)
    _, s["phase11"] = picture("bench_se_phase", 11)
    wiped = image(run(read_seq(FILE["bench_se"]), tubes(7), wipe=True))
    s["wiped"] = {k: mean_of(wiped, k) for k in PLACE}
    s["formula"] = {k: formula(LOW[k]) for k in PLACE}
    for k, v in s.items():
        lines.append(f"{k:8s} " + row(v))
    top = .75 * N**2
    for n, im in (("one", im1), ("two", im2), ("seven", im7), ("phase", imp)):
        write_png(f"ch19-im-{n}.png", np.clip(abs(im) / top, 0, 1), 6)
    lines.append("other relaxation of the liquid, file 1, file 2 (last 64 pulses), formula:")
    for t1, t2 in ((3700, 1600), (3700, 800), (3700, 400), (3000, 1600), (3700, 2400)):
        t = (t1, t2, 1.0)
        lines.append(f"  T1 {t1} T2 {t2}: {abs(voxel(t, 32)[-1]):.3f}  {abs(voxel(t, 64, increment=117)[-64:]).mean():.3f}  {formula(t):.3f}")
    for inc in (0, 90, 117, 120, 180):
        v = abs(voxel(LOW["C"], 64, increment=inc)[-64:])
        lines.append(f"  phase step {inc}: {v.mean():.4f}, from {v.min():.4f} to {v.max():.4f}")
    unit = KAPPA * 2 * 2 * 100 * math.sqrt(64 * 1.28e-3)
    lines.append(f"signal over noise for a signal of 1: {unit:.1f}; white {unit * s['phase']['W']:.1f}, liquid {unit * s['phase']['C']:.1f}")
    write_output(__file__, "h_answer", lines)
    hand.update({
        "bench_se_te": record(TE, "s", "spin echo of the bench machine, bench_se_phase.seq"),
        "bench_se_tr": record(TR, "s", "the same"),
        "bench_se_scan_time": record(24.0, "s", "64 lines and 16 idle repetitions"),
        "bench_se_field_of_view": record(.128, "m", "64 x 64, pixel 2 mm, no slice selection"),
        "bench_se_dwell": record(20e-6, "s", "64 samples in 1.28 ms at 9.17 mT/m"),
        "bench_se_phase_increment": record(117, "degree", "phase of excitation, refocusing pulse (+90) and receiver: n(n+1)/2 times this")})
    peak = [g for b in read_seq(FILE["bench_se_phase"]) for g in (b["gx"], b["gy"]) if g]
    b0 = read_seq(FILE["bench_se_phase"])
    gam = 42.577e6
    hand.update({
        "bench_se_file": record("companion/ch19/expected/bench_se.seq", "", "Pulseq 1.5.0, constant phase"),
        "bench_se_file_phase": record("companion/ch19/expected/bench_se_phase.seq", "", "Pulseq 1.5.0, phase step 117 degrees: the file to use"),
        "bench_se_blocks": record(len(b0), "", "blocks in each file, 7 for each repetition"),
        "bench_se_block_raster": record(1e-5, "s", "every block is a multiple of it"),
        "bench_se_pulse_90": record(.3e-3, "s", "rectangular"),
        "bench_se_pulse_180": record(.6e-3, "s", "rectangular, phase of the 90 pulse plus 90 degrees"),
        "bench_se_b1": record(round(b0[0]["rf"]["b1"] / gam * 1e6, 2), "uT", "both pulses, 833.3 Hz"),
        "bench_se_dead_time": record(100e-6, "s", "before and after each pulse; chapter 35 finds a longer ringing without damping", "assumed"),
        "bench_se_dummies": record(16, "", "repetitions without recorded data, first in the file"),
        "bench_se_first_line": record(-250.0, "1/m", "ky of the first recorded line, then steps of 7.8125 upwards"),
        "bench_se_peak_gradient": record(round(max(abs(g[0]) for g in peak) / gam * 1e3, 2), "mT/m", "readout"),
        "bench_se_peak_slew": record(round(max(abs(g[0]) / g[1] for g in peak) / gam, 1), "T/m/s", "largest of all trapezoids")})
    for k, n in (("W", "white"), ("G", "grey"), ("L", "lesion"), ("C", "csf"), ("F", "fat")):
        hand[f"bench_se_signal_{n}"] = record(round(s["phase"][k], 4), "", "simulated, share of pure water after 90 degrees, field without error")
    hand["bench_se_ratio_csf_white"] = record(round(s["phase"]["C"] / s["phase"]["W"], 3), "", "with the phase step of 117 degrees; uniform field, no diffusion")
    hand["bench_se_ratio_csf_white_no_phase"] = record(round(s["seven"]["C"] / s["seven"]["W"], 3), "", "constant phase; uniform field, no diffusion; NOT an acceptance number, not a prediction for the machine: see the keys with _field")
    return s


def i_field():
    lines = [f"1600 ppm over the 20 cm sphere: {WORST:.0f} Hz; tube centres at {math.hypot(34, 20):.1f} and {math.hypot(17, 20):.1f} mm"]
    for k in PLACE:
        r = math.hypot(*PLACE[k])
        f = WORST * (r / 100)**2
        lines.append(f"  {k}: {f:.0f} Hz at its centre, shift {f / 781.25:.2f} pixel = {2 * f / 781.25:.1f} mm")
    for n in (23,):
        centre = 265.0
        im, s = picture("bench_se_phase", n, field=WORST, centre=centre)
        lines.append(f"reference {centre:.0f} Hz higher, {n} spins: " + row(s))
        g = {}
        for k in PLACE:
            a, b = np.meshgrid(GRID, GRID)
            near = (a - PLACE[k][0])**2 + (b - PLACE[k][1])**2 < 15**2
            w = abs(im) * near
            g[k] = (w * a).sum() / w.sum() - PLACE[k][0]
        lines.append("   moved along x (mm): " + ", ".join(f"{k} {v:.1f}" for k, v in g.items()))
        if n == 23:
            write_png("ch19-im-tuned.png", np.clip(abs(im) / (.75 * N**2), 0, 1), 6)
    for f in (0, 265, 530, 800):
        sp = Spins(x=((np.arange(64) + .5) / 64 - .5) * PIXEL, f=float(f), t1=1e9, t2=1e9, weight=1 / 64)
        sp.pulse(.3e-3, 833.333, 0)
        sp.free(4.55e-3, ax=1000)
        sp.pulse(.6e-3, 833.333, math.pi / 2)
        sp.free(4.7e-3, ax=1000)
        lines.append(f"pulses for a spin {f} Hz off, without relaxation: echo {abs(sp.signal()):.3f}")
    write_output(__file__, "i_field", lines)


def studio(tr, te, averages, n=11, thick=20.0, tissue=LOW, kappa=KAPPA):
    """Judge a plan for the design studio: lesion tube against grey tube, slice of 20 mm, 50 mT."""
    s = {k: float(abs(voxel(tissue[k], n, increment=117, tr=tr / 1e3, te=te / 1e3)[-64:]).mean()) for k in "LG"}
    unit = kappa * 4 * thick * math.sqrt(64 * averages * 1.28e-3)
    d = abs(s["L"] - s["G"])
    t = (64 * averages + 16) * tr / 1e3
    return {"L": s["L"], "G": s["G"], "cnr": d * unit, "relative": d / max(s.values()), "time": t,
            "ok": d * unit >= 5 and d / max(s.values()) >= .1 and t <= 600}


def j_studio():
    lines = []
    for tr, te, n in ((2000, 110, 4), (300, 12, 31), (200, 12, 46), (200, 12, 28), (200, 12, 26)):
        r = studio(tr, te, n)
        lines.append(f"TR {tr} TE {te} averages {n}: L {r['L']:.4f} G {r['G']:.4f} difference/noise {r['cnr']:.2f}, relative {100 * r['relative']:.0f} %, {r['time']:.0f} s, {'passes' if r['ok'] else 'fails'}; formula L {formula(LOW['L'], tr / 1e3, te / 1e3):.4f} G {formula(LOW['G'], tr / 1e3, te / 1e3):.4f}")
    unit = KAPPA * 80 * math.sqrt(64 * 1.28e-3)
    lines.append(f"signal over noise of one average for a signal of 1: {unit:.2f}")
    for name, sign in (("lesion darker", -1), ("lesion brighter", 1)):
        best = (0,)
        for tr in range(50, 4001, 10):
            n = int((600e3 / tr - 16) // 64)
            for te in range(12, min(tr - 10, 300), 2):
                d = sign * (formula(LOW["L"], tr / 1e3, te / 1e3) - formula(LOW["G"], tr / 1e3, te / 1e3))
                if n > 0 and d * unit * math.sqrt(n) > best[0]:
                    best = (d * unit * math.sqrt(n), tr, te, n, d)
        lines.append(f"best of all TR and TE in 600 s, {name}: difference/noise {best[0]:.2f} at TR {best[1]}, TE {best[2]}, averages {best[3]}, difference {best[4]:.4f}")
    for t1 in (400, 450, 550, 600):
        f = [formula(t, .2, .012) for t in ((t1, 140, .85), LOW["G"])]
        lines.append(f"lesion tube with T1 {t1}: difference/noise {abs(f[0] - f[1]) * unit * math.sqrt(46):.1f}, relative {100 * abs(f[0] - f[1]) / max(f):.0f} %")
    for water in (.80, .85, .90, .95, 1.0):
        f = [formula(t, .2, .012) for t in ((500, 140, water), LOW["G"])]
        lines.append(f"lesion tube with water {water}, formula, 46 averages: difference/noise {abs(f[0] - f[1]) * unit * math.sqrt(46):.1f}, relative {100 * abs(f[0] - f[1]) / max(f):.0f} %")
    q = [abs(formula(LOW["L"], .2, .012) - formula(LOW["G"], .2, .012)) * unit * math.sqrt(n) for n in (28, 46)]
    lines.append(f"formula: difference/noise with 28 averages {q[0]:.2f}, with 46 {q[1]:.2f}")
    lines.append(f"smallest noise constant for a ratio of 5: 28 averages {KAPPA * 5 / q[0]:.3f}, 46 averages {KAPPA * 5 / q[1]:.3f}")
    for k in "LG":
        lines.append(f"{k} at TR 200, TE 12: " + ", ".join(f"{n} spins {abs(voxel(LOW[k], n, tr=.2, te=.012)[-1]):.4f}" for n in (1, 2, 5, 7, 11)) + f"; phase step 117, 11 spins {abs(voxel(LOW[k], 11, increment=117, tr=.2, te=.012)[-1]):.4f}; 1 spin {abs(voxel(LOW[k], 1, increment=117, tr=.2, te=.012)[-64:]).mean():.4f}")
    write_output(__file__, "j_studio", lines)


def main():
    a = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    a.add_argument("file", nargs="?")
    a.add_argument("--spins", type=int, default=7)
    a.add_argument("--studio", type=float, nargs=3, metavar=("TR", "TE", "AVERAGES"))
    a = a.parse_args()
    if a.studio:
        r = studio(a.studio[0], a.studio[1], int(a.studio[2]))
        print(f"signal of the lesion tube {r['L']:.3f}, of the grey tube {r['G']:.3f}")
        for text, ok in ((f"difference over noise {r['cnr']:.2f}, at least 5", r["cnr"] >= 5),
                         (f"difference over the brighter tube {r['relative']:.3f}, at least 0.1", r["relative"] >= .1),
                         (f"time {r['time']:.0f} s, at most 600", r["time"] <= 600)):
            print(f"  {text}: {'holds' if ok else 'does NOT hold'}")
        return
    if a.file:
        im = image(run(read_seq(a.file), tubes(a.spins)))
        print(row({k: mean_of(im, k) for k in PLACE}))
        return
    hand = {}
    a_step(); d_tests(); e_halving(); f_voxel(); g_number()
    s = h_answer(hand)
    k_machine(hand, s)
    i_field(); j_studio()
    publish("ch19", hand)


if __name__ == "__main__":
    main()
