"""Chapter 34: receive arrays and the first amplifier. Every number and every plot of the chapter.

    python companion/ch34/array.py                                      # about a minute and a half
    python companion/ch34/array.py --loops 32 --freq 127.7e6            # one array on the ball

SI units, phasors exp(+i w t). sphere.py holds the loops on a ball; ch32/coil.py the single loop.
"""
from __future__ import annotations

import argparse
import math
import os
import sys

import numpy as np
from scipy.optimize import brentq
from scipy.special import gammaln, j0, j1

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
import ch32.coil as c32  # noqa: E402
from ch14.pulses import CLINIC  # noqa: E402
from bookdata import publish, read, write_csv, write_output  # noqa: E402
from ch34 import sphere as sp  # noqa: E402

PI, MU0, C0, KB = math.pi, c32.MU0, c32.C0, c32.KB
F_BENCH, F_CLIN, SIGMA, EPS_R = c32.F_BENCH, c32.F_CLIN, c32.SIGMA, c32.EPS_R
A, GAP = c32.A, c32.GAP                      # loop of 5 cm, 1 cm above the tank, as in chapter 32
WIRE, TUBE = 0.65e-3, c32.THICK              # radius of the wire of the arrays (1.3 mm thick) and of the bench tube
CROSS = 3.0e-3                               # height between the two wires where the loops cross
Z0, T0 = 50.0, 290.0
R_IN, NF, GAIN = 1.5, 0.5, 28.0              # preamplifier: input resistance, noise figure (dB), gain (dB)
CABLE, NF_RX = 3.0, 8.0                      # loss of the cable, noise figure of the receiver (dB)
NF_BENCH = 1.3                               # dB, measured at 3 MHz (Nasonov 2026)
BALL_R = sp.BALL
REAL = 2.0                                   # resistance of a real loop / model (chapter 32: 1.4 to 2)


def db(x):
    return 10 * math.log10(x)


def lin(x):
    return 10 ** (x / 10)


# ---------------------------------------------------------------- square tiles over a flat load
def tile_waves(side, gap):
    """Flat waves (kx, ky) and what each adds to the resistance of one square over a half-space, long waves."""
    x, w = np.polynomial.legendre.leggauss(16)
    edges = np.linspace(0, 12 / gap, 121)
    k = ((edges[1:] + edges[:-1])[:, None] / 2 + (edges[1] / 2) * x).ravel()
    wk = np.tile(w * edges[1] / 2, len(edges) - 1)
    t = (np.arange(96) + .5) * PI / 48
    kx, ky = np.outer(k, np.cos(t)), np.outer(k, np.sin(t))
    psi2 = (side**2 * np.sinc(kx * side / 2 / PI) * np.sinc(ky * side / 2 / PI)) ** 2
    return kx, ky, psi2 * (wk * np.exp(-2 * k * gap))[:, None] * (PI / 48) / (32 * PI**2)


def tile_matrix(side, centres, gap):
    """Resistance matrix of equal squares, unit sigma (w mu0)^2 (m^3)."""
    kx, ky, base = tile_waves(side, gap)
    return np.array([[np.sum(base * np.cos(kx * (p[0] - q[0]) + ky * (p[1] - q[1]))) for q in centres] for p in centres])


def tile_field(side, centre, point):
    """B along the axis of the square, per ampere: four straight wires."""
    x, y, z = np.asarray(point, float) - np.r_[centre, 0.0]
    h = side / 2
    total = 0.0
    for u, v in ((x, y), (y, x)):
        for s in (1, -1):
            e = h - s * u                    # distance to the wire at u = s h, counted inwards
            r2 = e * e + z * z
            total += MU0 / (4 * PI) * e / r2 * ((h - v) / math.sqrt(r2 + (h - v) ** 2) + (h + v) / math.sqrt(r2 + (h + v) ** 2))
    return total


def tiles():
    """One square of 10 cm against four of 5 cm; SNR over that of the large one."""
    cs = [(-.025, -.025), (.025, -.025), (-.025, .025), (.025, .025)]
    big_r, small_r = tile_matrix(.10, [(0, 0)], GAP)[0, 0], tile_matrix(.05, cs, GAP)
    out = {}
    for name, p in (("deep", (0, 0, .10)), ("middle", (0, 0, .05)), ("near", (.025, .025, .02))):
        big = tile_field(.10, (0, 0), p)
        b = np.array([tile_field(.05, c, p) for c in cs])
        ref = abs(big) / math.sqrt(big_r)
        copper = abs(big) / math.sqrt(.40)          # noise from the wire only: resistance goes with its length
        out[name] = dict(big=big, b=b, single=max(abs(b)) / math.sqrt(small_r[0, 0]) / ref,
                         best=math.sqrt(b @ np.linalg.solve(small_r, b)) / ref,
                         equal=b.sum() / math.sqrt(small_r.sum()) / ref,
                         copper_equal=b.sum() / math.sqrt(4 * .20) / copper,
                         copper_best=math.sqrt(b @ b / .20) / copper)
    return big_r, small_r, out


# ---------------------------------------------------------------- two round loops over a flat load
def mutual_air(a, d, height=0.0, n=360):
    """Neumann's double sum; height: difference of height of the two planes."""
    t = (np.arange(n) + .5) * 2 * PI / n
    p, q = np.meshgrid(t, t)
    r = np.sqrt((a * np.cos(p) - a * np.cos(q) - d) ** 2 + (a * np.sin(p) - a * np.sin(q)) ** 2 + height**2)
    return float(np.sum(np.cos(p - q) / r) * a * a * (2 * PI / n) ** 2 * MU0 / (4 * PI))


def mutual_load(a, d, f, gap=GAP):
    """Impedance that the tank adds between two loops: real part = shared resistance, imaginary part = w (change of M)."""
    k, wk, g0, g1 = c32._waves(f, SIGMA, EPS_R, gap)
    s = np.sum(wk * (g0 - g1) / (g0 + g1) * j1(k * a) ** 2 * j0(k * d) * np.exp(-2 * g0 * gap))
    return complex(1j * 2 * PI * f * MU0 * PI * a * a * s)


def pair(d, f, rw=WIRE, a=A):
    """Two equal loops, centres d apart, beside the tank."""
    w, z = 2 * PI * f, mutual_load(a, d, f)
    rb, rc = mutual_load(a, 0.0, f).real, c32.coil_resistance(a, rw, f)
    m = mutual_air(a, d, CROSS) + z.imag / w
    r = rb + rc
    return dict(M=m, wM=w * m, Rm=z.real, Rb=rb, Rc=rc, R=r, body=z.real / rb, rho=z.real / r, x=w * m / r)


# [start: overlap]
def critical_distance(a, f=None):
    """Distance of the centres at which M = 0; f None: loops in air."""
    m = lambda d: mutual_air(a, d, CROSS) + (mutual_load(a, d, f).imag / (2 * PI * f) if f else 0.0)
    return brentq(m, 1.2 * a, 1.8 * a)
# [end: overlap]


# ---------------------------------------------------------------- the loop and its preamplifier
# [start: block]
def loop_circuit(r, r_in, r_opt=Z0, r_l=0.0):
    """Loop tuned as one mesh, C_m across the port, L_d in series with the preamplifier; all three reactances = x.
    Returns x, impedance offered to the preamplifier, impedance of the loop mesh with the preamplifier in place."""
    x = math.sqrt(r * r_opt)
    source = 1 / (1 / (r + 1j * x) + 1j / x) + 1j * x + r_l
    mesh = r + 1j * x + 1 / (1j / x + 1 / (1j * x + r_l + r_in))
    return x, source, mesh
# [end: block]


def noise_factor(z_source, f_min=lin(NF), rn=5.0, y_opt=1 / Z0):
    y = 1 / z_source
    return f_min + rn / y.real * abs(y - y_opt) ** 2


# [start: friis]
def chain(stages):
    """Noise factor of (noise factor, gain) stages in order; a cable of loss A at 290 K is (A, 1/A)."""
    total, gain = 1.0, 1.0
    for f, g in stages:
        total += (f - 1) / gain
        gain *= g
    return total
# [end: friis]


def rss_mean(a, n):
    """Mean of the root sum of squares; a = sqrt(sum |A_k|^2) in units of sigma of one part, n channels."""
    k = np.arange(0, int(a * a / 2 + 12 * a + 60))
    weight = np.exp(k * math.log(a * a / 2) - a * a / 2 - gammaln(k + 1)) if a else (k == 0) * 1.0
    return float(np.sum(weight * math.sqrt(2) * np.exp(gammaln(n + k + .5) - gammaln(n + k))))


# ---------------------------------------------------------------- arrays on the ball
_SPREAD = {}


def directions(n):
    if n not in _SPREAD:
        _SPREAD[n] = sp.spread(n) if n > 1 else np.array([[1.0, 0, 0]])
    return _SPREAD[n]


def on_ball(n, f, radii, rw=WIRE, coil=REAL, nf=NF, ball=None):
    """Array of n loops: SNR (b / sqrt R) of the optimum and of the root sum of squares, averaged over rings of points."""
    ball = ball or sp.Ball(f)
    ax = directions(n)
    al = sp.loop_angle(n, ball.shell) if n > 4 else math.radians(70)
    rb = ball.resistance(al, np.clip(ax @ ax.T, -1, 1))
    rc = sp.own_resistance(al, ball.shell, f, rw, coil)
    cov = rb + np.eye(n) * (rc + (lin(nf) - 1) * (rb[0, 0] + rc))
    best, rss = [], []
    for r in radii:
        b = sp.receive(ball, al, ax, sp.ring(max(r, 1e-3)))
        best.append(sp.best_snr(b, cov).mean())
        rss.append(np.mean(np.sum(abs(b) ** 2, 1) / np.sqrt(np.einsum("pi,ij,pj->p", b.conj(), cov, b).real)))
    off = ~np.eye(n, dtype=bool)
    rho = abs(rb / (rb[0, 0] + rc))[off] if n > 1 else np.zeros(1)
    return dict(a=ball.shell * math.sin(al), Rb=rb[0, 0], Rc=rc, q=1 + rb[0, 0] / rc, best=np.array(best), rss=np.array(rss),
                rho_max=rho.max(), rho_mean=rho.mean())


def winding(ball, angles, f, rw, coil=REAL, nf=NF_BENCH, radii=(0.0,)):
    """Coaxial loops in series on the same sphere (axis across B0), one channel."""
    x = ball.k0 * ball.shell
    rad = sp.jl(ball.l, x)[0] + ball.G * sp.h2(ball.l, x)[0]
    dp = [sp.legendre(ball.lmax, math.cos(a))[1][1:] for a in angles]
    rb = sum((1j * ball.w * ball.shell * ball.source(a) * rad * 2 * PI * math.sin(q) ** 2 * d).real.sum() for a in angles for q, d in zip(angles, dp))
    rc = sum(sp.own_resistance(a, ball.shell, f, rw, coil) for a in angles)
    ax = np.array([[1.0, 0, 0]])
    b = [sum(sp.receive(ball, a, ax, sp.ring(max(r, 1e-3))) for a in angles) for r in radii]
    return rb, rc, np.array([np.mean(abs(v)) for v in b]) / math.sqrt((rb + rc) * lin(nf))


def wire_length(angles, shell):
    return 2 * PI * shell * float(np.sum(np.sin(angles)))


def turns(n):
    """Half-angles of n coaxial turns on a sphere, evenly spread along the axis."""
    return np.arccos(np.linspace(-.8, .8, n))


def covariance(ball, n, f=F_CLIN, rw=WIRE, coil=REAL, nf=NF):
    """Half-angle, axes and noise covariance (ohm; loop, load and preamplifier) of n loops."""
    ax, al = directions(n), sp.loop_angle(n, ball.shell)
    rb = ball.resistance(al, np.clip(ax @ ax.T, -1, 1))
    rc = sp.own_resistance(al, ball.shell, f, rw, coil)
    return al, ax, rb + np.eye(n) * (rc + (lin(nf) - 1) * (rb[0, 0] + rc))


def accelerated(ball, n, step, fov=.19):
    """SNR at the centre when only every step-th line is measured (optimum unfolding), five directions of the lines."""
    al, ax, cov = covariance(ball, n)
    out = []
    for u in ((1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1, 0), (1, 1, 1)):
        u = np.array(u) / np.linalg.norm(u)
        k = sorted((j for j in range(-step, step + 1) if -step < 2 * j <= step and abs(j) * fov / step < ball.ball), key=abs)
        s = sp.receive(ball, al, ax, np.array([u * j * fov / step + 1e-4 for j in k])).T
        out.append(1 / math.sqrt(np.linalg.inv(s.conj().T @ np.linalg.solve(cov, s))[0, 0].real * step))
    return np.array(out)


def _rec(value, unit, note, tag="computed", source="companion/ch34/array.py"):
    return {"value": value, "unit": unit, "note": note, "tag": tag, "source": source, "retrieved": "2026-12-24"}


def worth(ns, values, limit=1.2):
    """Largest number that is still reached by doublings that each add at least 20 %."""
    n = ns[0]
    for i in range(1, len(ns)):
        if values[i] / values[i - 1] < limit:
            break
        n = ns[i]
    return n


def fmt(v, n=3):
    return " ".join(f"{x:.{n}f}" for x in v)


def main():
    save = lambda name, lines: write_output(__file__, name, lines)  # noqa: E731
    hand = {}
    # ---- a tiles
    big_r, small, out = tiles()
    lines = [f"R of the 10 cm square / of a 5 cm square: {big_r / small[0, 0]:.3f}; sum of the matrix of four / large: {small.sum() / big_r:.4f}",
             f"shared resistance of neighbours {small[0, 1] / small[0, 0]:.3f}, across the corner {small[0, 3] / small[0, 0]:.3f}"]
    for k, v in out.items():
        lines.append(f"{k}: B large {v['big'] * 1e6:.3f} uT/A, small {fmt(v['b'] * 1e6)}, sum {v['b'].sum() * 1e6:.3f}")
        lines.append(f"  SNR over the large one, load only: best single {v['single']:.3f}, equal weights {v['equal']:.3f}, optimum {v['best']:.3f}; wire only: equal {v['copper_equal']:.3f}, optimum {v['copper_best']:.3f}")
    save("a_tiles", lines)

    # ---- b two loops
    lines = []
    d_air, d_3t = critical_distance(A), critical_distance(A, F_CLIN)
    lines.append(f"critical distance / diameter: air {d_air / 2 / A:.4f}, 3 T beside the tank {d_3t / 2 / A:.4f}; bench {critical_distance(A, F_BENCH) / 2 / A:.4f}")
    lines.append(f"  loop of 3.3 cm in air {critical_distance(.033) / .066:.4f}; wires 1 mm apart {brentq(lambda d: mutual_air(A, d, .001, 1200), .06, .09) / .1:.4f}")
    lself = c32.inductance(A, WIRE)
    lines.append(f"L {lself * 1e9:.1f} nH; loop 3 T: Rc {pair(.1, F_CLIN)['Rc']:.3f}, Rb {pair(.1, F_CLIN)['Rb']:.3f}, wL {2 * PI * F_CLIN * lself:.1f}")
    for f, rw in ((F_CLIN, WIRE), (F_BENCH, TUBE)):
        for d in (.06, .07, d_3t - .003, d_3t - .001, d_3t, d_3t + .001, d_3t + .003, .08, .09, .11, .15, .20):
            p = pair(d, f, rw)
            lines.append(f"{f / 1e6:.0f} MHz d {d * 100:.2f} cm: M {p['M'] * 1e9:.2f} nH, wM/R {p['x']:.3f}, shared R / R body {p['body']:.3f}, noise correlation {p['rho']:.3f}, S21 {20 * math.log10(abs(2 * p['x'] / (4 + p['x']**2)) + 1e-9):.1f} dB")
    save("b_pair", lines)
    ds = np.linspace(.05, .16, 111)
    write_csv("ch34-overlap.csv", ("d", "M", "rho"), [(d * 100, mutual_air(A, d, CROSS) * 1e9 + mutual_load(A, d, F_CLIN).imag / (2 * PI * F_CLIN) * 1e9, pair(d, F_CLIN)["rho"]) for d in ds])
    crit = pair(d_3t, F_CLIN)

    # ---- c covariance: measured from noise, whitened, combined
    rho = round(crit["rho"], 2)
    psi = np.array([[1, rho], [rho, 1.0]])
    rng = np.random.default_rng(34)
    lines = [f"pair at critical distance: correlation {crit['rho']:.4f} used {rho}"]
    for b in ((1, 1), (1, .3), (1, 0), (1, -1), (1, -.3)):
        b = np.array(b, float)
        w = np.linalg.solve(psi, b)
        lines.append(f"b {b}: weights {fmt(w / w[0], 2)}, SNR best {math.sqrt(b @ w):.3f}, sum-of-squares weights {b @ b / math.sqrt(b @ psi @ b):.3f}, no correlation {np.linalg.norm(b):.3f}, first alone {abs(b[0]):.3f}")
    low = np.linalg.cholesky(psi)
    for n in (100, 1000, 10000):
        err = []
        for _ in range(400):
            e = low @ (rng.standard_normal((2, n)) + 1j * rng.standard_normal((2, n)))
            s = e @ e.conj().T / n
            err.append((s[0, 1] / math.sqrt(s[0, 0].real * s[1, 1].real)).real - rho)
        lines.append(f"{n} complex readings: scatter of the correlation {np.std(err):.4f}")
    lines.append(f"Cholesky {low.tolist()}; inverse {np.linalg.inv(low).tolist()}")
    save("c_combine", lines)

    # ---- d root sum of squares
    lines = [f"mean of noise alone, {n} channels: {rss_mean(0, n):.3f} sigma" for n in (1, 8, 32, 64)]
    for n in (1, 32, 64):
        for a in (5, 10, 20, 50):
            lines.append(f"{n} channels, total signal {a} sigma: mean {rss_mean(a, n):.2f} ({100 * (rss_mean(a, n) / a - 1):.1f} %)")
    save("d_rss", lines)
    write_csv("ch34-bias.csv", ("a", "one", "eight", "many"), [(a, rss_mean(a, 1), rss_mean(a, 8), rss_mean(a, 32)) for a in np.linspace(0, 20, 81)])

    # ---- e preamplifier decoupling
    r = crit["R"]
    x, zs, mesh = loop_circuit(r, R_IN)
    w = 2 * PI * F_CLIN
    lines = [f"R {r:.2f}: x {x:.2f} ohm, C_m {1e12 / w / x:.1f} pF, L_d {1e9 * x / w:.1f} nH, C_t {1e12 / w / (w * lself - x):.2f} pF; source {zs:.3f}; mesh {mesh:.2f}, over R {abs(mesh) / r:.2f} = {20 * math.log10(abs(mesh) / r):.1f} dB; against 50 ohm {20 * math.log10(abs(mesh) / 2 / r):.1f} dB"]
    for ri in (1, 1.5, 3, 5, 50):
        lines.append(f"  R_in {ri}: factor {1 + Z0 / ri:.1f}, {20 * math.log10(1 + Z0 / ri):.1f} dB; against 50 ohm {20 * math.log10((1 + Z0 / ri) / 2):.1f}")
    for ql in (100, 200):
        rl = x / ql
        _, z2, m2 = loop_circuit(r, R_IN, r_l=rl)
        lines.append(f"  inductor Q {ql}: adds {rl:.3f} ohm to {z2.real:.2f}; SNR times {math.sqrt(50 / z2.real):.4f}; mesh factor {abs(m2) / r:.1f}")
    lines.append(f"18 dB against 50 ohm means R_in + losses = {50 / (2 * lin(9) - 1):.2f} ohm")
    for d in (.10, .11):
        p = pair(d, F_CLIN)
        extra = p["wM"] ** 2 / r
        rr = r + extra
        lines.append(f"d {d * 100:.0f} cm: |wM| {abs(p['wM']):.2f}, current of neighbour {abs(p['x']):.3f}, blocked {abs(p['wM']) / abs(mesh):.4f}; no blocking: resistance seen {rr:.1f}, source {x * x / rr:.1f} ohm, noise figure {db(noise_factor(x * x / rr)):.2f} dB")
    k1 = sp.Ball(F_CLIN).k1
    lines.append(f"wavelength in the salt water at 3 T {2 * PI / k1.real * 100:.1f} cm, depth of 1/e {100 / abs(k1.imag):.1f} cm")
    # low resistance loops of the bench machine
    b = pair(critical_distance(A, F_BENCH), F_BENCH, TUBE)
    xb, _, mb = loop_circuit(b["R"], R_IN)
    p11 = pair(.11, F_BENCH, TUBE)
    lines.append(f"bench: R {b['R'] * 1e3:.2f} mohm, x {xb:.3f}, C_m {1e9 / (2 * PI * F_BENCH) / xb:.1f} nF, mesh {mb.real:.3f} ohm; d 11 cm wM {p11['wM']:.4f}, over R {p11['x']:.2f}, over mesh {abs(p11['wM']) / abs(mb):.3f}")
    save("e_block", lines)
    fs = np.linspace(-8, 8, 161)
    rows = []
    for df in fs:
        q = 1 + df * 1e6 / F_CLIN
        zl = r + 1j * w * lself * q - 1j * (w * lself - x) / q
        cur = [abs(1 / (zl + 1 / (1j * q / x + 1 / (1j * x * q + ri))) * r) for ri in (50, R_IN)]
        rows.append((df, 20 * math.log10(cur[0]), 20 * math.log10(cur[1])))
    write_csv("ch34-block.csv", ("df", "fifty", "low"), rows)

    # ---- f chain
    pre, cab, rx = (lin(NF), lin(GAIN)), (lin(CABLE), 1 / lin(CABLE)), (lin(NF_RX), 1.0)
    good, bad, none = chain([pre, cab, rx]), chain([cab, pre, rx]), chain([cab, rx])
    short = chain([(lin(.5), 1 / lin(.5)), pre, cab, rx])
    lines = []
    for n, v in (("preamplifier, cable, receiver", good), ("0.5 dB in front", short), ("cable, preamplifier, receiver", bad), ("cable, receiver", none)):
        lines.append(f"{n}: F {v:.4f}, {db(v):.2f} dB, temperature {T0 * (v - 1):.1f} K, SNR times {1 / math.sqrt(v):.3f}")
    lines.append(f"terms: {lin(NF):.4f} + {(lin(CABLE) - 1) / lin(GAIN):.5f} + {(lin(NF_RX) - 1) * lin(CABLE) / lin(GAIN):.5f}")
    for g in (10, 15, 20, 28, 40):
        lines.append(f"  gain {g} dB: {db(chain([(lin(NF), lin(g)), cab, rx])):.2f} dB")
    lines.append(f"kT0 {10 * math.log10(KB * T0 * 1e3):.2f} dBm/Hz; in 100 kHz {10 * math.log10(KB * T0 * 1e3 * 1e5):.1f} dBm; preamplifier temperature {T0 * (lin(NF) - 1):.1f} K; 1.3 dB {T0 * (lin(1.3) - 1):.0f} K")
    lines.append(f"body 310 K: factor for SNR {math.sqrt(310 / (310 + T0 * (lin(NF) - 1))):.4f}; source 293 {math.sqrt(293 / (293 + T0 * (lin(NF) - 1))):.4f}")
    for rs in (13.3, 25, 50, 75, 100, 200):
        lines.append(f"  source {rs} ohm: noise figure {db(noise_factor(rs)):.3f} dB")
    save("f_chain", lines)
    hand["preamp_noise_figure"] = _rec(NF, "dB", "Assumed preamplifier of the chapter, at a source of 50 ohm (reported 0.4 to 0.5 dB at 3 T)", "assumed")
    hand["preamp_gain"] = _rec(GAIN, "dB", "Assumed gain of the preamplifier of the chapter", "assumed")
    hand["chain_noise_figure"] = _rec(round(db(good), 3), "dB", "Preamplifier 0.5 dB / 28 dB, cable 3 dB, receiver 8 dB, in this order")

    # ---- g range: the free signal of the whole ball in one loop
    n_ch = 32
    ball = sp.Ball(F_CLIN)
    al = sp.loop_angle(n_ch)
    mag = c32.M_BENCH * F_CLIN / F_BENCH * 293 / 310
    gx, gw = np.polynomial.legendre.leggauss(12)
    rr_, ct = ball.ball * (gx + 1) / 2, gx
    ph = np.arange(16) * 2 * PI / 16
    tot = 0j
    for u, wu in zip(rr_, gw * ball.ball / 2):
        for cth, wc in zip(ct, gw):
            s = math.sqrt(1 - cth**2)
            pts = np.array([[u * s * math.cos(q), u * s * math.sin(q), u * cth] for q in ph])
            tot += u * u * wu * wc * (2 * PI / 16) * sp.receive(ball, al, np.array([[1.0, 0, 0]]), pts).sum()
    one = on_ball(n_ch, F_CLIN, (0.0,), ball=ball)
    res = one["Rb"] + one["Rc"]
    emf = 2 * PI * F_CLIN * 2 * abs(tot) * mag          # both parts of b act on Mx + i My
    power = emf**2 / 8 / res
    pn = KB * T0 * lin(NF) * 2e5
    lines = [f"32 loops, one loop of {one['a'] * 100:.2f} cm: emf {emf * 1e6:.1f} uV peak, R {res:.2f} ohm, available {10 * math.log10(power * 1e3):.1f} dBm; at 50 ohm {math.sqrt(8 * 50 * power) * 1e6:.0f} uV open",
             f"noise in 200 kHz {10 * math.log10(pn * 1e3):.1f} dBm; signal over noise {10 * math.log10(power / pn):.1f} dB; after {GAIN} dB {10 * math.log10(power * 1e3) + GAIN:.1f} dBm",
             f"0.5 V peak to peak in 50 ohm = {10 * math.log10(.25**2 / 100 * 1e3):.1f} dBm"]
    save("g_range", lines)
    hand["noise_power_200khz"] = _rec(round(10 * math.log10(pn * 1e3), 1), "dBm", "Noise of the same loop with the preamplifier, referred to its input, 290 K, bandwidth 200 kHz; stands beside signal_power_max")
    hand["signal_power_max"] = _rec(round(10 * math.log10(power * 1e3), 1), "dBm", "Largest free signal of a ball of water of 9 cm radius at 3 T, 90 degree pulse, available from one of 32 loops")

    # ---- h detuning
    b1, duty = CLINIC["b1"], 0.05           # assumed limit of the body coil, chapter 14
    ci = pair(.2, F_CLIN)
    emf = 2 * PI * F_CLIN * b1 * PI * A * A
    cur = emf / ci["R"]
    xc = 1 / (2 * PI * F_CLIN * 47e-12)
    lines = [f"B1 {b1 * 1e6} uT: emf {emf:.1f} V, tuned current {cur:.2f} A, power {cur**2 * ci['R'] / 2:.0f} W at the peak, in the body {cur**2 * ci['Rb'] / 2:.0f} W, mean at duty {duty}: {cur**2 * ci['Rb'] / 2 * duty:.1f} W"]
    for rt in (.3, .5, 1.0):
        z = xc * xc / rt
        lines.append(f"trap 47 pF: X {xc:.1f} ohm, L {xc / (2 * PI * F_CLIN) * 1e9:.1f} nH, resistance {rt}: {z:.0f} ohm; current {emf / (z + ci['R']) * 1e3:.0f} mA, less by {20 * math.log10((z + ci['R']) / ci['R']):.1f} dB; power body {(emf / (z + ci['R']))**2 * ci['Rb'] / 2 * 1e3:.1f} mW, trap {(emf / (z + ci['R']))**2 * z / 2:.2f} W peak")
    lines.append(f"B1 at the centre from the tuned loop: {c32.field_axis(A, .0) * cur / 2 * 1e6:.0f} uT rotating")
    lines.append(f"wavelength / 8: 3 T {C0 / F_CLIN / 8:.2f} m, bench {C0 / F_BENCH / 8:.1f} m; quarter in cable (0.66) 3 T {.66 * C0 / F_CLIN / 4:.2f}")
    x, _, mesh = loop_circuit(ci["R"], R_IN)
    low = emf / abs(mesh)
    entry = low * abs(1 / (1j / x + 1 / (1j * x + R_IN)) / (1j * x + R_IN))
    lines.append(f"tuned loop with the {R_IN} ohm input still working: loop {low:.2f} A, input {entry:.1f} A, {entry**2 * R_IN / 2:.1f} W in the input at the peak")
    save("h_detune", lines)
    hand["tuned_loop_current"] = _rec(round(cur, 1), "A", "Worst case: loop of 5 cm radius beside the tank stays tuned with nothing else in its path, 3 T, rotating field 15 uT (limit assumed in chapter 14); peak value")
    hand["tuned_loop_body_power"] = _rec(round(cur**2 * ci["Rb"] / 2), "W", "Same worst case: heat in the tank during the pulse (5 % duty: a twentieth)")
    hand["trap_isolation"] = _rec(round(20 * math.log10((xc * xc / .5 + ci["R"]) / ci["R"]), 1), "dB", "Active trap, 47 pF and 0.5 ohm in all, loop of 13.5 ohm; bias assumed 100 mA")

    # ---- i how many loops
    radii = (0.0, .05, .07, .08)
    b3, b0 = ball, sp.Ball(F_BENCH)
    lines, table = [], {}
    for name, bl, f, rw, nf in (("3 T", b3, F_CLIN, WIRE, NF), ("bench", b0, F_BENCH, TUBE, NF_BENCH)):
        u = np.array([bl.ultimate(np.array([max(r, 1e-3), 1e-6, 1e-7])) for r in radii])
        lines.append(f"{name}: ultimate / that of the centre: {fmt(u / u[0], 2)}")
        for n in (1, 8, 16, 32, 64, 128, 256):
            s = on_ball(n, f, radii, rw, REAL, nf, bl)
            i = on_ball(n, f, radii, rw, 1e-9, 0.0, bl)
            m = on_ball(n, f, radii, rw, 1.0, nf, bl)
            table[name, n] = dict(s, part=s["best"] / u, ideal=i["best"] / u, model=m["best"] / u)
            lines.append(f"{name} n {n}: a {s['a'] * 100:.2f} cm, Q ratio {s['q']:.2f} (model copper {m['q']:.2f}), correlation max {s['rho_max']:.2f} mean {s['rho_mean']:.2f}")
            lines.append(f"   share of ultimate: real {fmt(s['best'] / u)}; model copper {fmt(m['best'] / u)}; no losses {fmt(i['best'] / u)}; RSS/best {fmt(s['rss'] / s['best'])}")
    for a, b_ in ((32, 16), (64, 32), (128, 64), (256, 128)):
        lines.append(f"3 T {a} over {b_}: real {fmt(table['3 T', a]['best'] / table['3 T', b_]['best'])}; model copper {fmt(table['3 T', a]['model'] / table['3 T', b_]['model'])}")
    save("i_count", lines)
    lines = ["ratio of the SNR when the number of loops is doubled, 3 T; wires at a distance g from a ball of radius r"]
    depth = (.01, .02, .03, .04)
    ns = (8, 16, 32, 64, 128, 256)
    got = {n: on_ball(n, F_CLIN, [BALL_R - d for d in depth], ball=b3)["best"] for n in ns}
    for hi, lo in zip(ns[1:], ns):
        lines.append(f"r 9.0 g 1.5: {hi} over {lo}, depth 1, 2, 3, 4 cm: {fmt(got[hi] / got[lo])}")
    lines.append("answer with the limit of 20 %: " + ", ".join(f"{100 * d:.0f} cm {worth(ns, [got[n][i] for n in ns])}" for i, d in enumerate(depth)))
    for rad, g in ((.075, .015), (.10, .015), (.09, .010), (.09, .025)):
        other = sp.Ball(F_CLIN, ball=rad, shell=rad + g)
        v = [on_ball(n, F_CLIN, (rad - .02,), ball=other)["best"][0] for n in ns]
        lines.append(f"r {rad * 100:.1f} g {g * 100:.1f}: 32/16, 64/32, 128/64 at 2 cm: {fmt([v[i + 1] / v[i] for i in (1, 2, 3)])}; answer {worth(ns, v)}")
    for step in (3, 4, 5):
        q = accelerated(b3, 64, step) / accelerated(b3, 32, step)
        lines.append(f"64 over 32 at the centre, every {step}th line, field of view 19 cm: {q.min():.2f} to {q.max():.2f}, mean {q.mean():.2f}")
    save("i_depends", lines)
    prof = [.0, .01, .02, .03, .04, .045, .05, .055, .06, .065, .07, .075, .08, .083]
    uu = np.array([b3.ultimate(np.array([max(r, 1e-3), 1e-6, 1e-7])) for r in prof])
    cols = [on_ball(n, F_CLIN, prof, ball=b3)["best"] / uu for n in (8, 32, 64, 128)]
    write_csv("ch34-ultimate.csv", ("r", "n8", "n32", "n64", "n128"), [(100 * r, *[100 * c[i] for c in cols]) for i, r in enumerate(prof)])
    write_csv("ch34-count.csv", ("n", "centre", "mid", "edge"), [(n, *(table["3 T", n]["best"] / table["3 T", 8]["best"])[[0, 1, 2]]) for n in (8, 16, 32, 64, 128, 256)])
    write_csv("ch34-count-bench.csv", ("n", "centre", "mid", "edge"), [(n, *(table["bench", n]["best"] / table["bench", 8]["best"])[[0, 1, 2]]) for n in (8, 16, 32, 64, 128, 256)])
    hand["channels_head_3t"] = _rec(64, "channels", "9 cm ball, wires 1.5 cm away, 2 cm depth, rule: doubling must add 20 %; 128 add 12 % (16 % with the model resistance), nothing at the centre. Depth 1, 3, 4 cm: 128, 32, 16; ball of 7.5 cm or wires 2.5 cm away: 32")
    hand["snr_64_over_32_2cm"] = _rec(round(float(table["3 T", 64]["best"][2] / table["3 T", 32]["best"][2]), 3), "", "64 against 32 loops on the ball, 2 cm below the surface, 3 T")
    hand["noise_correlation_neighbours"] = _rec(rho, "", "Example: two loops of 5 cm radius at the critical distance, 1 cm above salt water, 3 T; real part, noise covariance [[1, rho], [rho, 1]]")

    al8, ax8, cov8 = covariance(b3, 8)
    c8 = cov8 / cov8[0, 0]
    pts = np.array([[0, 0, 1e-4], [.07, 0, 0], [0, .07, 0]])
    s8 = sp.receive(b3, al8, ax8, pts) * 1e6
    hand["array8_covariance"] = _rec(np.round(c8, 3).tolist(), "", "Noise covariance of 8 loops on the 9 cm ball, 3 T, divided by the variance of one channel; loop, load and preamplifier; same phase reference in all channels")
    hand["array8_sensitivity"] = _rec([[[round(float(z.real), 3), round(float(z.imag), 3)] for z in q] for q in s8], "uT/A", "Same 8 loops: (Bx + i By)/2 as [real, imaginary], rows: centre, (7, 0, 0) cm, (0, 7, 0) cm; columns: loops")

    # ---- j bench: a fruit inside a small coil
    small = sp.Ball(F_BENCH, ball=.04, shell=.05)
    lines = []
    rr = (0.0, .02, .03)
    angles = turns(5)
    wb, wc, sw = winding(small, angles, F_BENCH, 1e-3, radii=rr)
    lines.append(f"ball 4 cm, wire 2 mm: winding of 5 turns in series, {wire_length(angles, .05):.2f} m: R load {wb * 1e3:.3f} mohm, wire {wc * 1e3:.2f} mohm, share of load {wb / (wb + wc):.4f}")
    for n in (1, 2, 8, 16, 32):
        s = on_ball(n, F_BENCH, rr, 1e-3, REAL, NF_BENCH, small)
        lines.append(f"  {n} loops of {s['a'] * 100:.2f} cm: SNR over the winding {fmt(s['best'] / sw)}; Q ratio {s['q']:.4f}, correlation max {s['rho_max']:.3f}")
    for n in (4, 8, 9, 12):
        lines.append(f"  winding of {n} turns, {wire_length(turns(n), .05):.2f} m: {fmt(winding(small, turns(n), F_BENCH, 1e-3, radii=rr)[2] / sw)}")
    for n in (8, 16):
        lines.append(f"  {n} loops: {n * wire_length([sp.loop_angle(n, .05)], .05):.2f} m of wire")
    lines.append(f"  two windings at right angles (quadrature): {math.sqrt(2):.3f}, {2 * wire_length(angles, .05):.2f} m")
    lines.append(f"  noise figure 1.3 against 0.5 dB: SNR times {math.sqrt(lin(1.3 - .5)):.3f}; half the wire resistance {math.sqrt((wb + wc) / (wb + wc / 2)):.3f}")
    save("j_bench", lines)
    publish("ch34", hand)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        p = argparse.ArgumentParser()
        p.add_argument("--loops", type=int, default=32)
        p.add_argument("--freq", type=float, default=F_CLIN)
        p.add_argument("--wire", type=float, default=WIRE)
        q = p.parse_args()
        s = on_ball(q.loops, q.freq, (0.0, .05, .07), q.wire)
        print(f"loop radius {100 * s['a']:.2f} cm, Q ratio {s['q']:.2f}, correlation up to {s['rho_max']:.2f}, SNR (relative) {s['best'] / s['best'][0]}")
    else:
        main()
