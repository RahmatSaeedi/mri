"""Chapter 29: all numbers of the chapter.

    python coils.py      about 3 minutes; also wires_{x,y,z}.csv, gradient_field.csv; writes expected/*.txt, handover.json and diagrams/data/ch29-*.csv
"""
from __future__ import annotations

import math
import os
import sys
from functools import lru_cache

for _name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_name, "2")
import numpy as np  # noqa: E402

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bookdata import publish, read, write_csv, write_output  # noqa: E402

from scipy.optimize import linprog  # noqa: E402

from ch29 import bench as Q  # noqa: E402
from ch29 import design as D  # noqa: E402
from ch29 import hand as H  # noqa: E402
from ch29.body import surface_field  # noqa: E402

G, S, B0 = 45e-3, 200.0, 3.0
AMP, VOLT = 1200.0, 2250.0
BUILT = (4e-3, 3.5e-3)                                              # copper of primary and shield that leaves 2 mm for insulation (chapter 30)
THICK, GAP = 5e-3, 1.5e-3                                           # copper 5 mm thick, 1.5 mm between neighbours: assumed
RHEO, CHRON = 2.2, 0.36e-3                                          # V/m, s (Roemer 2021)
DENSE = 150e3 / G
LIMITS = dict(ha=0.70, hb=0.76, sphere=0.20, eps=0.05, stray=0.044, eddy=0.02, spacing=DENSE)
PLACE = {"x": dict(m=1, a=0.3875, b=0.4375), "y": dict(m=1, a=0.3935, b=0.443, eps=0.06), "z": dict(m=0, a=0.3995, b=0.432)}
HOT = 1 + 0.00393 * 60                                               # copper 60 K warmer than 20 C
LARGE = (0.25, 0.15)                                                 # half axes of a large body, m
BENCH = {"bore": dict(m=1, a=0.1385, turns=24), "b0": dict(m=2, a=0.1425, turns=20), "up": dict(m=2, a=0.1465, turns=20)}
WIRE = 2e-3


@lru_cache(None)
def coil(name, **change):
    return D.Coil(**{**LIMITS, **PLACE[name], **change})


def alone(name):
    p = PLACE[name]
    return coil(name, b=None, hb=None, stray=None, eddy=None)


def mva(c, g=G, s=S):
    return c.energy2 * g * s / 1e6


def threshold(ramp):
    """E-field (V/m) at which half of the volunteers feel a ramp of this duration"""
    return RHEO * (1 + CHRON / ramp)


def ball(radius, nt=37, nf=49):
    """points on a whole sphere"""
    t, f = np.meshgrid(np.linspace(0, math.pi, nt), np.linspace(0, 2 * math.pi, nf)[:-1])
    return radius * np.stack([np.sin(t) * np.cos(f), np.sin(t) * np.sin(f), np.cos(t)], -1).reshape(-1, 3)


@lru_cache(None)
def wound(name):
    """The coil as wires with 1200 A for 45 mT/m."""
    c = coil(name)
    w = c.wires(G, AMP)
    d = 1e-3
    b = D.biot_savart(w, np.array([[d, 0, 0]] if c.m else [[0, 0, d]]), AMP)[0, 2]
    eta = b / d / AMP
    pitch = AMP / (G * max(c.dense(0), c.dense(1)))
    q = ball(c.radius)
    goal = q[:, 0] if c.m else q[:, 2]
    zz = np.linspace(0, 0.85, 171)
    radial = [D.biot_savart(w, np.stack([0.48 * math.cos(f) + 0 * zz, 0.48 * math.sin(f) + 0 * zz, zz], 1), AMP)[:, :2] @ (math.cos(f), math.sin(f))
              for f in (np.linspace(0, 0.4, 9) if c.m else (0.0,))]
    edge = c.radius * np.eye(3)[0 if c.m else 2]
    side = D.biot_savart(w, np.array([edge * 1.005, edge * 0.995]), AMP)[:, 2]
    r = {"wires": w, "eta": eta, "pitch": pitch, "width": pitch - GAP, "length": D.wire_length(w),
         "loops": [sum(1 for i, _ in w if i == k) for k in (0, 1)],
         "error": float(np.max(np.abs(D.biot_savart(w, q, AMP)[:, 2] / (eta * AMP) - goal)) / c.radius),
         "stray": float(np.max(np.abs(radial))) / (eta * AMP), "edge": float(side[0] - side[1]) / (0.01 * c.radius) / (eta * AMP),
         "L": c.energy2 * eta**2}
    r["R"] = D.resistance(w, r["width"], THICK)
    r["I"] = G / eta
    r["V"] = r["L"] * S / eta + r["R"] * r["I"]
    return r


# ---------------------------------------------------------------- lessons
def pair():
    a = PLACE["z"]["a"]
    d = a * math.sqrt(3) / 2
    e = H.pair_efficiency(a, d)
    lines = [f"pair a {a} m, d {d:.4f} m: {e * 1e6:.4f} uT/m per A-turn; 45 mT/m needs {G / e:.0f} A-turns in each loop",
             f"mu0 factor: {e * a * a / H.MU0:.4f}",
             "field on the axis over G z - 1 in % at 10, 15, 20, 22.5 cm: "
             + ", ".join(f"{100 * H.pair_error(a, d, z):.2f}" for z in (.1, .15, .2, .225))]
    for f in (0.5, math.sqrt(3) / 2, 1.2):
        lines.append(f"d/a {f:.3f}: efficiency {H.pair_efficiency(a, f * a) * 1e6:.3f} uT/m/A-turn, at 20 cm {100 * H.pair_error(a, f * a, .2):.2f} %")
    lines.append(f"axis at 20 cm: field of one ampere-turn pair with 8912: {(H.loop_axis(a, .2 - d) - H.loop_axis(a, .2 + d)) * G / e * 1e3:.3f} mT, wanted 9.000")
    write_output(__file__, "a_pair", lines)
    z = np.linspace(-0.6, 0.6, 121)
    write_csv("ch29-pair.csv", ("z", "near", "best", "far", "ideal"),
              [[100 * v] + [(H.loop_axis(a, v - f * a) - H.loop_axis(a, v + f * a)) / H.pair_efficiency(a, f * a) for f in (.5, .866, 1.2)]
               + [v] for v in z])


def third_component():
    """concomitant fields"""
    lines = []
    for nm, b0, g, x, y, z in (("clinical", 3.0, G, .2, 0, .2), ("bench", .05, .01, .1, 0, .1)):
        zg, tr = (g * x / 2)**2 / 2 / b0, (g * z)**2 / 2 / b0
        full = (g * x)**2 / 2 / b0
        f = 42.577e6
        lines.append(f"{nm}: z coil of a cylinder, at r: {zg * 1e6:.3f} uT = {zg * f:.1f} Hz = {zg / b0 * 1e6:.2f} ppm; x coil at z: {tr * 1e6:.3f} uT = "
                     f"{tr * f:.1f} Hz; gradient along B0 across the bore: {full * 1e6:.2f} uT = {full * f:.0f} Hz = {full / b0 * 1e6:.0f} ppm")
    write_output(__file__, "b_fields", lines)


def arcs():
    a = PLACE["x"]["a"]
    u = H.golay_places()
    e = H.golay_efficiency(a, *u)
    lines = [f"zeros of the third order: {u[0]:.4f} a and {u[1]:.4f} a, for a = {a}: {u[0] * a:.4f} and {u[1] * a:.4f} m, whole coil {2 * u[1] * a:.3f} m",
             f"shape there: {H.arc_shape(u[0]):.4f} and {H.arc_shape(u[1]):.4f}; cos part of the arcs {H.ARC:.4f}",
             f"efficiency {e * 1e6:.4f} uT/m per A-turn; {G / e:.0f} A-turns in each saddle for 45 mT/m; share of the far arcs {-H.arc_shape(u[1]) / (H.arc_shape(u[0]) - H.arc_shape(u[1])) * 100:.1f} %"]
    # wires of one saddle set, to test the hand result with Biot-Savart
    loops = golay_loops(a, *u)
    b = D.biot_savart(loops, np.array([[1e-3, 0, 0], [.1, 0, 0], [.2, 0, 0], [0, 0, .2], [.02, 0, .2], [.1, 0, .1], [.1414, 0, .1414]]), 1.0)[:, 2]
    g = b[0] / 1e-3
    lines.append(f"Biot-Savart: {g * 1e6:.4f} uT/m; field over G x - 1 in %: x=10 cm {100 * (b[1] / g / .1 - 1):.2f}, x=20 cm {100 * (b[2] / g / .2 - 1):.2f}, "
                 f"x=2 z=20 cm {100 * (b[4] / g / .02 - 1):.2f}, 45 degrees 20 cm {100 * (b[6] / g / .1414 - 1):.2f}")
    short = golay_loops(a, u[0], 0.70 / a)
    b = D.biot_savart(short, np.array([[1e-3, 0, 0], [.2, 0, 0], [.02, 0, .2]]), 1.0)[:, 2]
    g = b[0] / 1e-3
    lines.append(f"return arcs moved to 0.70 m: {g * 1e6:.3f} uT/m; x=20 cm {100 * (b[1] / g / .2 - 1):.2f} %, x=2 z=20 cm {100 * (b[2] / g / .02 - 1):.2f} %")
    q = ball(0.20)
    for n, lo in (("return arcs at 1.00 m", loops), ("return arcs at 0.70 m", short)):
        g = D.biot_savart(lo, np.array([[1e-3, 0, 0]]), 1.0)[0, 2] / 1e-3
        worst = np.abs(D.biot_savart(lo, q, 1.0)[:, 2] / g - q[:, 0]).max() / .2
        lines.append(f"{n}: largest error on the whole 40 cm sphere {100 * worst:.1f} % of G R; volt-amperes if each arc is a bundle of the width: "
                     + ", ".join(f"{100 * v:.0f} cm {D.neumann(lo, v, THICK, .01) / g**2 * G * S / 1e6:.2f} MVA" for v in (.02, .06, .10, .15)))
    write_output(__file__, "c_arcs", lines)
    v = np.linspace(0, 3.2, 161)
    write_csv("ch29-arc.csv", ("u", "shape", "third"), [[x, H.arc_shape(x), H.arc_third(x)] for x in v])


def golay_loops(a, u1, u2):
    out = []
    for sx in (0, math.pi):
        for sz in (1, -1):
            f = np.linspace(-math.pi / 3, math.pi / 3, 121) + sx
            up = np.linspace(u1 * a, u2 * a, 200)
            ff = np.concatenate([f, np.full(200, f[-1]), f[::-1], np.full(200, f[0])])
            zz = np.concatenate([np.full(121, u1 * a), up, np.full(121, u2 * a), up[::-1]]) * sz
            p = np.stack([a * np.cos(ff), a * np.sin(ff), zz], 1)
            p = np.vstack([p, p[:1]])
            out.append((0, p if not sx else p[::-1]))
    return out


def machines():
    """published machines: reactive power of one axis"""
    rows = [("Vida XQ, 70 cm bore", 45e-3, 200, 900, 2250), ("Prisma, 60 cm bore", 80e-3, 200, 900, 2250)]
    lines = [f"{n}: {i * u / 1e6:.3f} MVA; L/eta2 = {i * u / g / s:.4g} V A per (T/m)(T/m/s)" for n, g, s, i, u in rows]
    lines.append(f"ratio of L/eta2: {80 / 45:.3f}; fifth power of the inner diameters 76 and 66 cm: {(76 / 66)**5:.3f}")
    for ax, l_, r in (("X", 519e-6, .101), ("Y", 518e-6, .100), ("Z", 486e-6, .109)):
        lines.append(f"MR750 {ax}: L/R {l_ / r * 1e3:.2f} ms")
    e = 0.05e-3
    lines.append(f"example eta 0.05 mT/m/A, L 1 mH, R 0.1 ohm: I {G / e:.0f} A; L S/eta {1e-3 * S / e:.0f} V; R I {0.1 * G / e:.0f} V; twice the turns: "
                 f"{G / e / 2:.0f} A, {4e-3 * S / e / 2:.0f} V")
    lines.append(f"scale to radius 0.8: volt-amperes times {0.8**5:.4f}; half radius 1/{2**5}")
    write_output(__file__, "d_volts", lines)


def rings():
    h, F, M, goal = H.ring_problem()
    lines = ["h (cm): " + " ".join(f"{100 * x:.1f}" for x in h)]
    out = {}
    for b in (0, 1e-6, 1e-5, 3e-5, 1e-4, 2e-4, 3e-4, 1e-3, 3e-3):
        x = np.linalg.lstsq(F, goal, rcond=1e-15)[0] if b == 0 else H.design(F, goal, M, b)
        out[b] = x
        lines.append(f"beta {b:g}: worst error {100 * np.abs(F @ x - goal).max() / .2:.3f} % of G r, centre gradient {(F @ x)[-1] / goal[-1]:.4f}, "
                     f"{x @ M @ x * G * S / 1e6:.3f} MVA, largest {np.abs(x).max() * G / 1e3:.1f} kA")
        lines.append("   kA for 45 mT/m: " + " ".join(f"{v * G / 1e3:.2f}" for v in x))
    lines.append(f"condition of F: {np.linalg.cond(F):.3g}")
    write_output(__file__, "f_rings", lines)
    write_csv("ch29-rings.csv", ("h", "free", "small", "chosen", "large"),
              [[100 * a, *(out[b][i] * G / 1e3 for b in (0, 1e-6, 1e-4, 1e-3))] for i, a in enumerate(h)])
    # stream function of the chosen pattern: sum of the currents from the end, and wires at half steps of 1200 A
    x = out[1e-4] * G
    psi = np.cumsum(x[::-1])[::-1]
    lines = ["stream function between the rings, A, from the end of the coil: " + " ".join(f"{v:.0f}" for v in psi),
             f"ampere-turns of one half {np.abs(x).sum():.0f}, sum {x.sum():.0f}; steps of 1200 A: {psi.max() / 1200:.1f}"]
    write_output(__file__, "e_stream", lines)


def shield():
    a, b = 0.40, 0.44
    from scipy.special import ivp as dI, kvp as dK
    lines = [f"long waves: a={a}, b={b}: 1-(a/b)^2 = {1 - (a / b)**2:.4f}"]
    for lam in (10.0, 4.0, 2.0, 1.4, 1.0, 0.8):
        k = 2 * math.pi / lam
        row = f"wavelength {lam} m:"
        for m in (0, 1):
            cur = a * dI(m, k * a) / (b * dI(m, k * b))
            left = 1 - dI(m, k * a) * dK(m, k * b) / (dI(m, k * b) * dK(m, k * a))
            row += f" m={m}: shield/primary current density {cur:.3f}, field left inside {left:.3f};"
        lines.append(row)
    for nm in PLACE:
        u, c = alone(nm), coil(nm)
        lines.append(f"{nm}: alone {mva(u):.3f} MVA, stray/G {u.stray * 100:.1f} cm, missing after ramp {100 * u.missing(0):.1f} %, 1 ms {100 * u.missing(1e-3):.1f} %, "
                     f"10 ms {100 * u.missing(1e-2):.1f} %")
        lines.append(f"   shielded {mva(c):.3f} MVA, stray/G {c.stray * 100:.2f} cm ({c.stray * G * 1e3:.2f} mT at 45 mT/m), missing after ramp {100 * c.missing(0):.2f} %, "
                     f"1 ms {100 * c.missing(1e-3):.2f} %, 10 ms {100 * c.missing(1e-2):.2f} %, 50 ms {100 * c.missing(5e-2):.2f} %; "
                     f"ampere-turns of one eye {G * np.abs(c.psi(0, np.linspace(0, .7, 2001))).max():.0f} and {G * np.abs(c.psi(1, np.linspace(0, .76, 2001))).max():.0f}")
        al, tau = c.modes()
        o = np.argsort(-np.abs(al))[:5]
        lines.append("   largest terms (%, ms): " + ", ".join(f"({100 * al[i]:.2f}, {1e3 * tau[i]:.1f})" for i in o))
    only = D.SHELLS[:1]
    u = coil("x", eddy=None)
    lines.append(f"x with the limit at the cold shield but none on the eddy field: stray {u.stray * G * 1e3:.2f} mT, 1 ms {100 * u.missing(1e-3):.1f} %")
    lines.append(f"x alone, steel bore only: after 1 ms {100 * alone('x').missing(1e-3, shells=only):.1f} %")
    write_output(__file__, "g_shield", lines)


def trade():
    """what each wish costs, for the x coil: one change at a time"""
    tab = [("design", {}), ("error 3 %", dict(eps=.03)), ("error 7 %", dict(eps=.07)), ("sphere 35 cm", dict(sphere=.175)), ("sphere 45 cm", dict(sphere=.225)),
           ("no eddy limit", dict(eddy=None)), ("eddy 0.5 %", dict(eddy=.005)), ("both halves 10 cm shorter", dict(ha=.60, hb=.66)),
           ("gap 1 cm wider", dict(b=.4475)), ("gap 1 cm narrower", dict(b=.4275)), ("both layers 5 cm in", dict(a=.3375, b=.3875)),
           ("alone, no shield", None)]
    lines = []
    for n, ch in tab:
        c = alone("x") if ch is None else coil("x", **ch)
        lines.append(f"{n}: {mva(c):.2f} MVA, {mva(c) / mva(coil('x')):.2f}, closest pitch at 1200 A {AMP / G / max(c.dense(i) for i in range(len(c.layers))) * 1e3:.1f} mm, "
                     f"stray {100 * c.stray:.2f} cm, 1 ms {100 * c.missing(1e-3):.2f} %")
    p = coil("x", eps=.01, sphere=.225, stray=.01, eddy=.005, spacing=None)
    lines.append(f"best on paper (1 % in 45 cm, stray 1 cm, eddy 0.5 %): {mva(p):.1f} MVA, pitch {AMP / G / max(p.dense(0), p.dense(1)) * 1e3:.2f} mm, "
                 f"density {max(p.dense(0), p.dense(1)) * G / 1e3:.0f} kA/m, eye {G * np.abs(p.psi(0, np.linspace(0, .7, 2001))).max():.0f} A")
    free = coil("x", spacing=None)
    lines.append(f"design without any limit on the density: {mva(free):.3f} MVA, {free.dense(0) * G / 1e3:.0f} kA/m; with it {mva(coil('x')):.3f}, {coil('x').dense(0) * G / 1e3:.0f}: the limit is not active")
    lines.append(f"the wishes of the best design on paper kept: least possible density {least_density(p) * G / 1e3:.0f} kA/m, pitch {AMP / G / least_density(p) * 1e3:.1f} mm (linear program)")
    write_output(__file__, "h_trade", lines)
    z = np.linspace(0, .76, 191)
    c = coil("x")
    f = lambda q, i, v: q.dpsi(i, v) * G / 1e3 * (v <= q.layers[i].h)  # noqa: E731
    write_csv("ch29-density.csv", ("z", "design", "designouter", "paper", "paperouter"),
              list(zip(100 * z, -f(c, 0, z), -f(c, 1, z), -f(p, 0, z), -f(p, 1, z))))


def least_density(c, eps=.01, stray=.01, eddy=.005):
    """smallest largest current density (A/m per T/m) that any pattern on these two layers can have if it keeps the wishes"""
    n = len(c.c)
    e = c.eddy_matrix()
    big, top = [c.F, -c.F, c.S, -c.S, e, -e], [c.goal + eps * c.radius, eps * c.radius - c.goal, 0 * c.zc + stray, 0 * c.zc + stray]
    top += [0 * c.goal + eddy * c.radius] * 2
    rows = [np.c_[x * 1e5, np.zeros(len(x))] for x in big]
    for i, x in enumerate(c.layers):
        z = np.linspace(0, x.h, 60)
        for v in (x.dp(z).T, x.p(z).T / x.a):
            r = np.zeros((60, n))
            r[:, i * x.n:(i + 1) * x.n] = v
            rows += [np.c_[r, -np.ones(60)], np.c_[-r, -np.ones(60)]]
            top += [np.zeros(60)] * 2
    one = np.append(c.centre(c.layers).ravel() * 1e5, 0)[None]
    r = linprog(np.append(np.zeros(n), 1), A_ub=np.vstack(rows), b_ub=np.concatenate(top), A_eq=one, b_eq=[1], bounds=[(None, None)] * n + [(0, None)], method="highs")
    if not r.success:
        raise RuntimeError(r.message)
    return r.x[-1] * 1e5


def wires():
    lines = []
    for nm in PLACE:
        c, w = coil(nm), wound(nm)
        n = D.neumann(w["wires"], w["width"], THICK)
        rise = w["L"] / w["R"] * math.log(VOLT / (VOLT - w["R"] * w["I"]))
        lines.append(f"{nm}: loops {w['loops']}, eta {w['eta'] * 1e6:.2f} uT/m/A, I {w['I']:.0f} A, L {w['L'] * 1e6:.0f} uH (Neumann {n * 1e6:.0f}), R {w['R'] * 1e3:.0f} mohm, "
                     f"pitch {w['pitch'] * 1e3:.2f} mm, copper {w['width'] * 1e3:.2f} x 5 mm, length {w['length']:.0f} m, mass {w['length'] * w['width'] * THICK * 8960:.0f} kg")
        lines.append(f"   sheet {mva(c):.3f} MVA; V = {w['L'] * S / w['eta']:.0f} + {w['R'] * w['I']:.0f} = {w['V']:.0f} V; at 45 mT/m {w['R'] * w['I']**2 / 1e3:.0f} kW; "
                     f"L/R {w['L'] / w['R'] * 1e3:.2f} ms; rise with 2250 V {rise * 1e3:.3f} ms; slew at full current {(VOLT - w['R'] * w['I']) * w['eta'] / w['L']:.0f} T/m/s; "
                     f"error on the whole sphere {100 * w['error']:.1f} %, local gradient at the edge {w['edge']:.2f}, stray/G {100 * w['stray']:.1f} cm = {w['stray'] * G * 1e3:.1f} mT")
        lines.append(f"   energy at 45 mT/m {w['L'] * w['I']**2 / 2:.0f} J; current density {AMP / w['width'] / THICK / 1e6:.1f} A/mm2")
    rms = read("ch15", "head_epi_rms_gradient")
    for nm in PLACE:
        w = wound(nm)
        lines.append(f"{nm}: copper 60 K hotter {w['R'] * HOT * 1e3:.0f} mohm, {w['L'] * S / w['eta'] + w['R'] * HOT * w['I']:.0f} V; EPI of chapter 15 {w['R'] * (rms / w['eta'])**2 / 1e3:.1f} kW; "
                     f"with 1.3 % pre-emphasis and 3 % for the leads (assumed) {1.013 * w['I']:.0f} A, {1.043 * (w['L'] * S / w['eta'] + w['R'] * HOT * w['I']):.0f} V")
    w = wound("x")
    lines.append(f"EPI of chapter 15: rms {rms * 1e3:.2f} mT/m -> {w['R'] * (rms / w['eta'])**2 / 1e3:.1f} kW in the x coil at 20 C; copper 60 C hotter: times {1 + .00393 * 60:.2f}")
    write_output(__file__, "h_wires", lines)
    return


def band_forces(c):
    push = [math.pi * la.a * B0 * G * np.abs(c.psi(i, np.linspace(0, la.h, 2001))).max() for i, la in enumerate(c.layers)]
    half = [math.pi * la.a * np.trapezoid(c.psi(i, np.linspace(0, la.h, 4001)), np.linspace(0, la.h, 4001)) * G for i, la in enumerate(c.layers)]
    return push, half


def forces():
    lines = [f"force on 1 m of a wire that runs round the tube, 1200 A in 3 T: {AMP * B0:.0f} N"]
    for nm in ("x", "y"):
        push, half = band_forces(coil(nm))
        lines.append(f"{nm}: sideways force on the band from the middle to the centre of the eyes: inner {push[0] / 1e3:.1f} kN, outer {push[1] / 1e3:.1f} kN; "
                     f"moment of one half {half[0]:.0f} and {half[1]:.0f} A m2, sum {sum(half):.0f}: torque {sum(half) * B0:.0f} N m on each half, opposite")
    m = 0.19 * 2 * math.sin(math.pi / 3) * 0.20 * 2 * 10000
    lines.append(f"one-sided head coil, two saddles 120 degrees, radius 0.19, length 0.20 m, 10000 A-turns: {m:.0f} A m2, torque {m * B0:.0f} N m = {m * B0 / 0.5:.0f} N at 0.5 m")
    write_output(__file__, "i_forces", lines)


@lru_cache(None)
def body(name, axes=(0.20, 0.10), **change):
    z, t, e, _ = surface_field(coil(name, **change), math.pi / 2 if name == "y" else 0.0, axes)
    j = np.unravel_index(e.argmax(), e.shape)
    return float(e.max()), float(abs(z[j[0]])), math.degrees(t[j[1]]), z, t, e


def slew_80(e, dg=2 * G):
    """slew rate at which a swing dg reaches 80 % of the threshold: e S = 0.8 rheobase (1 + chronaxie S / dg)"""
    return 0.8 * RHEO / (e - 0.8 * RHEO * CHRON / dg)


def nerves():
    lines = []
    dg = 2 * G
    for ax in ((.17, .10), (.20, .10), (.225, .125), LARGE):
        lines.append(f"body {200 * ax[0]:.0f} x {200 * ax[1]:.0f} cm: " + "; ".join(
            f"{n} ratio {S * body(n, ax)[0] / threshold(dg / S):.2f}, 80 % at {slew_80(body(n, ax)[0]):.0f}" for n in PLACE))
    z, t, e = body("y")[3:]
    row = [(z[i], math.degrees(t[e[i].argmax()])) for i in range(len(z)) if z[i] > -1e-9]
    k = next(i for i in range(1, len(row)) if abs(math.cos(math.radians(row[i][1]))) > .9)
    lines.append(f"y: the place of the largest field jumps from the front (angle {row[k - 1][1]:.0f}) to the side ({row[k][1]:.0f}) at z = {100 * row[k][0]:.0f} cm: corner of the curve")
    for nm in PLACE:
        e, z, t, *_ = body(nm)
        s = slew_80(e)
        lines.append(f"{nm}: {e * 1e3:.1f} mV/m per T/m/s at z {100 * z:.0f} cm, angle {t:.0f}; at 200: {200 * e:.2f} V/m; swing -45 to +45 in {dg / S * 1e3:.2f} ms, threshold "
                     f"{threshold(dg / S):.2f}, ratio {200 * e / threshold(dg / S):.2f}; slew for 80 % with this swing {s:.0f} T/m/s; "
                     f"dGmin {RHEO * CHRON / e * 1e3:.1f} mT/m, SRmin {RHEO / e:.0f}; swing from 0 to 45: ratio {200 * e / threshold(G / S):.2f}")
        lines.append(f"   largest swing at 200 T/m/s with 80 %: {0.8 * RHEO * CHRON * S / (S * e - 0.8 * RHEO) * 1e3:.1f} mT/m")
    for n, ch in (("sphere 35 cm", dict(sphere=.175)), ("sphere 45 cm", dict(sphere=.225)), ("halves 10 cm shorter", dict(ha=.60, hb=.66))):
        lines.append(f"y, {n}: {body('y', **ch)[0] * 1e3:.1f}")
    lines.append(f"chapter 15 EPI, x: swing {2e3 * read('ch15', 'head_epi_peak_gradient'):.1f} mT/m at {read('ch15', 'head_epi_slew')}: "
                 f"{read('ch15', 'head_epi_slew') * body('x')[0]:.2f} V/m against {threshold(2 * read('ch15', 'head_epi_peak_gradient') / read('ch15', 'head_epi_slew')):.2f}")
    write_output(__file__, "j_nerves", lines)
    z = body("y")[3]
    write_csv("ch29-skin.csv", ("z", "x", "y", "zc"), [[100 * z[i]] + [200 * body(n)[5][i].max() for n in PLACE] for i in range(len(z)) if z[i] >= -1e-9])


@lru_cache(None)
def bench_coil(name):
    p = BENCH[name]
    return Q.BenchCoil(p["m"], p["a"], 0.25, 0.10, 0.05)


@lru_cache(None)
def bench_sum(name):
    return Q.summary(bench_coil(name), 10e-3, BENCH[name]["turns"], WIRE)


def stir_power(p, slew=30.0, top=10e-3):
    """mean power of the readouts of the STIR protocol of chapter 16 in a coil that takes p watts at 10 mT/m; two ramps count as 2/3 of one"""
    g = read("ch16", "bench_stir_gradient")
    return p * (g / top)**2 * read("ch16", "bench_stir_echoes") * (read("ch16", "bench_stir_readout") + 2 / 3 * g / slew) / read("ch16", "bench_stir_tr")


def bench():
    lines = []
    for n in BENCH:
        s = bench_sum(n)
        lines.append(f"{n}: a {BENCH[n]['a']}, {BENCH[n]['turns']} turns per eye, eta {s['eta'] * 1e3:.3f} mT/m/A, I {s['I']:.1f} A, R {s['R']:.3f} ohm, L {s['L'] * 1e6:.0f} uH, "
                     f"V {s['L'] * 30 / s['eta']:.1f} + {s['R'] * s['I']:.1f} = {s['V']:.1f} V, P {s['P']:.0f} W at 10 mT/m, pitch {s['pitch'] * 1e3:.2f} mm, error {100 * s['error']:.1f} %, length {s['length']:.0f} m")
    for nm, m, a, h, sp, e, t, meas in (("de Vos, along the bore", 1, .135, .19, .075, .10, 15, "0.59, 0.37, 180"), ("de Vos, across", 2, .139, .21, .095, .05, 12, "1.02, 0.40, 224")):
        s = Q.summary(Q.BenchCoil(m, a, h, sp, e), 10e-3, t, 1.5e-3)
        lines.append(f"{nm}: our model {s['eta'] * 1e3:.2f} mT/m/A, {s['R']:.2f} ohm, {s['L'] * 1e6:.0f} uH; built and measured (another pattern): {meas}")
    # heat: chapter 26 gives time constant 4470 s and -1200 ppm/K; 12 W/K and 35 kJ/K are its assumptions
    p = bench_sum("bore")["P"]
    cap = read("ch26", "bench_magnet_time_constant") * 12
    ppm = -1e6 * read("ch26", "bench_magnet_temperature_coefficient")
    up = read("ch26", "bench_magnet_extra_ppm_per_kelvin_vertical")
    lines.append(f"uneven heating: {up:.0f} ppm/K between top and bottom; 0.1 K gives {up / 10:.0f} ppm across the sphere")
    for duty, n in ((1.0, "10 mT/m all the time"), (.36**2, "3.67 mT/m all the time")):
        w = p * duty
        lines.append(f"{n}: {w:.1f} W -> steady {w / 12:.2f} K = {ppm * w / 12:.0f} ppm; first minute {ppm * w * 60 / cap:.1f} ppm = {ppm * w * 60 / cap * 2.129:.0f} Hz")
    per, t = stir_power(p), read("ch16", "bench_stir_scan_time")
    hz, rise = 42.577 * read("ch26", "bench_magnet_field_centre"), per / 12 * (1 - math.exp(-t * 12 / cap))
    lines.append(f"STIR of chapter 16, readout along the bore only: {per:.2f} W -> steady {per / 12:.3f} K = {ppm * per / 12:.0f} ppm; after {t:.0f} s {ppm * rise:.0f} ppm = "
                 f"{ppm * rise * hz:.0f} Hz; one pixel {1 / read('ch16', 'bench_stir_readout'):.0f} Hz")
    k = read("ch20", "bench_required_temperature_drift")
    lines.append(f"chapter 20 allows {k} K = {ppm * k:.0f} ppm between two frequency updates: mean power {12 * k:.1f} W without any update")
    s, a = bench_sum("b0"), BENCH["b0"]["a"]
    f = np.linspace(0, 2 * math.pi, 361)
    ring = [(0, np.stack([a * np.cos(f), i * a * np.sin(f), 0 * f + i * a * math.sqrt(3) / 2], 1)) for i in (1, -1)]
    b = D.biot_savart(ring, np.array([[1e-3, 0, 0], [0, 0, 1e-3]]), 1.0)
    q = ball(0.10, 19, 25)
    err = np.abs(D.biot_savart(ring, q, 1.0)[:, 0] / b[0, 0] * 1e-3 - q[:, 0]).max() / .10
    n = s["length"] / (4 * math.pi * a)
    eta = n * abs(b[0, 0]) / 1e-3
    lines.append(f"Maxwell pair at {a} m, one ampere-turn: along the bore {b[1, 2] * 1e9:.1f} uT/m, field along B0 {b[0, 0] * 1e9:.1f} uT/m per m of b; with the wire of the b0 coil ({s['length']:.0f} m) "
                 f"{n:.0f} turns, {eta * 1e3:.2f} mT/m/A, {10e-3 / eta:.1f} A, {s['R'] * (10e-3 / eta)**2:.0f} W against {s['P']:.0f} W; largest error in the 20 cm sphere {100 * err:.0f} %")
    for t in ("copper 50 um",):
        for m in (1, 2):
            tau = H.MU0 * 5.8e7 * 50e-6 * 0.124 / 2 / m
            lines.append(f"closed copper tube 50 um, radius 0.124 m, field of order {m}: {tau * 1e6:.0f} us; ramp 0 to 10 mT/m at 30: 333 us")
    inner = BENCH["bore"]["a"] - WIRE / 2 - 0.0015
    lines.append(f"inner surface of the coils {inner * 1e3:.0f} mm; tube 4, gap 12, RF coil and former 5: free {1e3 * inner - 21:.0f} mm (5+15+5: {1e3 * inner - 25:.0f}; 3+10+5: {1e3 * inner - 18:.0f})")
    lines.append(f"nerve comparison, dB/dt at 10 cm: {30 * .1:.1f} T/s")
    write_output(__file__, "l_bench", lines)


def eyes():
    """wires for the drawings: one quadrant of the x coil on the unrolled cylinder, a few contours; the patterns of the bench coils"""
    c = coil("x")
    import contourpy
    for layer, name in ((0, "inner"),):
        la = c.layers[layer]
        z, f = np.linspace(-la.h, la.h, 281), np.linspace(-math.pi, math.pi, 241)
        p = c.psi(layer, z) * G
        rows = []
        for k, lev in enumerate((np.arange(-20, 20) + .5) * 2400):
            for line in contourpy.contour_generator(np.degrees(f), 100 * z, np.outer(p, np.cos(f))).lines(lev):
                rows += [[x, y] for x, y in line[::2]] + [[line[-1][0], line[-1][1]], [math.nan, math.nan]]
        write_csv(f"ch29-eyes-{name}.csv", ("phi", "z"), rows)
    for n in ("bore", "b0"):
        q = bench_coil(n)
        z, f = np.linspace(-.25, .25, 201), np.linspace(-math.pi, math.pi, 241)
        p = q.psi(z) * 1e-2
        top = np.abs(p).max()
        rows = []
        for lev in (np.arange(-6, 6) + .5) * top / 6:
            for line in contourpy.contour_generator(np.degrees(f), 100 * z, np.outer(p, np.cos(q.m * f))).lines(lev):
                rows += [[x, y] for x, y in line[::2]] + [[line[-1][0], line[-1][1]], [math.nan, math.nan]]
        write_csv(f"ch29-bench-{n}.csv", ("phi", "z"), rows)


def files():
    """for chapters 30 and 45: paths of the wires, and the field of each coil in and on the imaging sphere"""
    here = os.path.dirname(os.path.abspath(__file__))
    turn = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1]])              # the y coil is calculated in the position of the x coil
    for nm in PLACE:
        with open(os.path.join(here, f"wires_{nm}.csv"), "w", encoding="utf-8", newline="\n") as fh:
            fh.write("loop,layer,x_m,y_m,z_m\n")
            for i, (la, w) in enumerate(wound(nm)["wires"]):
                for v in D.resample(w, 0.03) @ (turn.T if nm == "y" else np.eye(3)):
                    fh.write(f"{i},{la},{v[0]:.4f},{v[1]:.4f},{v[2]:.4f}\n")
    u = np.linspace(-.225, .225, 19)
    q = np.stack(np.meshgrid(u, u, u, indexing="ij"), -1).reshape(-1, 3)
    q = q[np.linalg.norm(q, axis=1) < .2251]
    col = []
    for nm in PLACE:
        w = wound(nm)
        rot = turn if nm == "y" else np.eye(3)
        col.append(D.biot_savart(w["wires"], q @ rot, AMP) @ rot.T / (w["eta"] * AMP))
    with open(os.path.join(here, "gradient_field.csv"), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("x_m,y_m,z_m," + ",".join(f"B{c}_{n}_coil" for n in PLACE for c in "xyz") + "\n")
        for i, v in enumerate(q):
            fh.write(",".join(f"{a:.3f}" for a in v) + "," + ",".join(f"{a:.5f}" for c in col for a in c[i]) + "\n")


def built(w):
    """resistance at 20 C with the thinner copper of chapter 30, same wires and strip width"""
    return sum(D.resistance([p for p in w["wires"] if p[0] == k], w["width"], t) for k, t in enumerate(BUILT))


def hand_over():
    r = lambda v, u, n, t="computed", s="chapter 29, companion/ch29/coils.py": {  # noqa: E731
        "value": v, "unit": u, "note": n, "tag": t, "source": s, "retrieved": "2026-12-24"}
    rd = lambda v, n: float(f"{v:.{n}g}")  # noqa: E731
    out = {"clinical_gradient": r(G, "T/m", "each axis alone", "assumed"), "clinical_slew": r(S, "T/m/s", "each axis alone", "assumed"),
           "clinical_current_max": r(AMP, "A", "current of one wire step of the patterns; amplifier of chapter 31", "assumed"),
           "clinical_voltage_max": r(VOLT, "V", "amplifier class of published machines", "assumed"),
           "clinical_copper_thickness": r(THICK, "m", "strip, width differs from coil to coil", "assumed")}
    for nm in PLACE:
        c, w = coil(nm), wound(nm)
        out |= {f"clinical_{nm}_efficiency": r(rd(w["eta"], 3), "T/m/A", "wires, Biot-Savart"), f"clinical_{nm}_inductance": r(rd(w["L"], 3), "H", "low frequency, coil alone, without leads"),
                f"clinical_{nm}_resistance": r(rd(w["R"], 3), "ohm", "20 C, direct current, one strip width at the closest place"),
                f"clinical_{nm}_current": r(rd(w["I"], 4), "A", "at 45 mT/m"), f"clinical_{nm}_voltage": r(rd(w["V"], 3), "V", "end of a ramp at 200 T/m/s"),
                f"clinical_{nm}_radii": r([c.layers[0].a, c.layers[1].a], "m", "middle of the copper: primary, shield", "assumed"),
                f"clinical_{nm}_lengths": r([2 * c.layers[0].h, 2 * c.layers[1].h], "m", "primary, shield", "assumed"),
                f"clinical_{nm}_strip_width": r(rd(w["width"], 3), "m", "closest pitch less 1.5 mm"), f"clinical_{nm}_wire_length": r(rd(w["length"], 3), "m", "both layers, without leads"),
                f"clinical_{nm}_stray_cold_shield": r(rd(w["stray"] * G, 2), "T", "largest radial field at radius 0.48 m, |z| below 0.85 m, all angles, 45 mT/m, wires, no metal"),
                f"clinical_{nm}_eddy_after_1ms": r(rd(c.missing(1e-3), 2), "", "missing share of the gradient 1 ms after a ramp of 0.225 ms, before pre-emphasis; bore wall and cold shield of chapter 8"),
                f"clinical_{nm}_nonlinearity": r(round(w["error"], 3), "", "wires: largest error of Bz on the 40 cm sphere over G R"),
                f"clinical_{nm}_edge_gradient": r(round(w["edge"], 2), "", "local gradient over the one at the centre, 20 cm from the centre on the axis of the coil"),
                f"clinical_{nm}_resistance_hot": r(rd(w["R"] * HOT, 3), "ohm", "copper at 80 C, direct current; y then needs 2.2 kV without leads, pre-emphasis or high-frequency loss: margin about 10 % or a smaller slew rate"),
                f"clinical_{nm}_resistance_built": r(rd(built(w), 3), "ohm", "20 C, direct current, copper 4 mm (primary) and 3.5 mm (shield) as chapter 30 builds it; same wires"),
                f"clinical_{nm}_resistance_built_hot": r(rd(built(w) * HOT, 3), "ohm", "the same at 80 C"),
                f"clinical_{nm}_loops": r(w["loops"], "", "closed loops: primary, shield"),
                f"clinical_{nm}_psi_max": r([rd(G * np.abs(c.psi(i, np.linspace(0, la.h, 2001))).max(), 4) for i, la in enumerate(c.layers)], "A", "largest stream function: primary, shield, 45 mT/m"),
                f"clinical_{nm}_copper_mass": r(rd(w["length"] * w["width"] * THICK * 8960, 3), "kg", "both layers, without leads"),
                f"clinical_{nm}_closest_pitch": r(rd(w["pitch"], 3), "m", "centre to centre, both layers"),
                f"clinical_{nm}_power_45mT": r(rd(w["R"] * w["I"]**2, 3), "W", "45 mT/m without interruption, 20 C; no sequence does this"),
                f"clinical_{nm}_energy": r(rd(w["L"] * w["I"]**2 / 2, 3), "J", "at 45 mT/m"),
                f"clinical_{nm}_eddy_terms": r([[rd(100 * a, 3), rd(1e3 * t, 3)] for a, t in main_terms(c)], "%, ms", "share of the gradient after a step, with sign (positive: gradient missing), and time constant; terms above 1 ms"),
                f"clinical_{nm}_nerve_slew_80": r([round(slew_80(body(nm)[0])), round(slew_80(body(nm, LARGE)[0]))], "T/m/s", "swing -45 to +45 mT/m, one axis, 80 % of the MEAN threshold in a uniform elliptic cylinder 40 x 20 cm and 50 x 30 cm; not a permitted value"),
                f"clinical_{nm}_body_e_field": r(rd(body(nm)[0], 3), "V/m per T/m/s", "largest value on an elliptic cylinder 40 x 20 cm, uniform")}
    out["clinical_epi_heat_x"] = r(rd(wound("x")["R"] * (read("ch15", "head_epi_rms_gradient") / wound("x")["eta"])**2, 2), "W", "head EPI of chapter 15, copper at 20 C")
    for nm in ("y", "z"):
        out[f"clinical_epi_heat_{nm}"] = r(rd(wound(nm)["R"] * (read("ch15", "head_epi_rms_gradient") / wound(nm)["eta"])**2, 2), "W", "head EPI of chapter 15 read along this axis, copper at 20 C")
    for nm in ("x", "y"):
        push, half = band_forces(coil(nm))
        out |= {f"clinical_{nm}_push_primary": r(rd(push[0], 3), "N", "sideways, from the middle plane to the centre of the eyes, each side of the middle plane; 45 mT/m, 3 T"),
                f"clinical_{nm}_push_shield": r(rd(push[1], 3), "N", "the same, opposite direction"),
                f"clinical_{nm}_half_moment": r(rd(sum(half), 3), "A m2", "moment of one half of the coil, both layers; the other half has the opposite one; in 3 T a torque of 4.5 kN m on each half")}
    out |= {"clinical_free_ring": r([0.404, 0.427], "m", "radii between primary and shield layers for cooling, shim trays and resin", "assumed"),
            "clinical_layer_clearance": r([0.001, 0.0005], "m", "radial gap between neighbouring copper layers: primary, shield; insulation and crossings must fit", "assumed"),
            "clinical_concomitant_transverse_20cm": r(rd(B0 / 2 * (G * .2 / B0)**2 * 42.577e6, 3), "Hz", "x or y coil, 20 cm along the bore, 45 mT/m, 3 T"),
            "clinical_concomitant_axial_20cm": r(rd(B0 / 2 * (G * .1 / B0)**2 * 42.577e6, 3), "Hz", "z coil, 20 cm across the bore, 45 mT/m, 3 T"),
            "bench_concomitant_10cm": r(rd(.05 / 2 * (.01 * .1 / .05)**2 * 42.577e6, 3), "Hz", "gradient along B0, 10 cm upwards, 10 mT/m, 50 mT"),
            "clinical_peak_power_per_axis": r(AMP * VOLT, "V A", "1200 A times 2250 V; three pairs of leads through the filter panel"),
            "bench_amplifier_class": r([15.0, 30.0], "A, V", "each axis, for 10 mT/m and 30 T/m/s"),
            "clinical_wire_files": r("companion/ch29/wires_{x,y,z}.csv", "", "points of every closed loop, 3 cm apart; layer 0 primary, 1 shield"),
            "clinical_field_file": r("companion/ch29/gradient_field.csv", "", "field of each coil for 1 T/m on a 25 mm grid up to 22.5 cm from the centre")}
    for n, full in (("bore", "along the bore"), ("b0", "along B0"), ("up", "vertical")):
        s = bench_sum(n)
        out |= {f"bench_{n}_efficiency": r(rd(s["eta"], 3), "T/m/A", full), f"bench_{n}_inductance": r(rd(s["L"], 3), "H", full), f"bench_{n}_resistance": r(rd(s["R"], 3), "ohm", full + ", wire 2 mm, 20 C"),
                f"bench_{n}_current": r(rd(s["I"], 3), "A", "at 10 mT/m"), f"bench_{n}_voltage": r(rd(s["V"], 3), "V", "end of a ramp at 30 T/m/s"),
                f"bench_{n}_power_10mT": r(rd(s["P"], 2), "W", "while 10 mT/m is on"), f"bench_{n}_radius": r(BENCH[n]["a"], "m", "middle of the wire", "assumed")}
    out |= {"bench_gradient": r(10e-3, "T/m", "each axis alone", "assumed"), "bench_slew": r(30.0, "T/m/s", "each axis alone", "assumed"),
            "bench_coil_length": r(0.50, "m", "all three", "assumed"), "bench_inner_radius": r(round(BENCH["bore"]["a"] - WIRE / 2 - .0015, 4), "m", "free inside the gradient coils, former 1.5 mm"),
            "bench_mean_power_limit": r(round(12 * read("ch20", "bench_required_temperature_drift"), 1), "W", "0.3 K of chapter 20, no frequency update, 12 W/K; uneven heat is the real limit"),
            "bench_nonlinearity": r(0.05, "", "largest error in the 20 cm sphere over G r")}
    publish("ch29", out)


def c_limit(nm):
    return {**LIMITS, **PLACE[nm]}["eps"]


def main_terms(c):
    al, tau = c.modes()
    return [(al[i], tau[i]) for i in np.argsort(-np.abs(al)) if tau[i] > 1e-3 and abs(al[i]) > 2e-3]


def main():
    for f in (pair, third_component, arcs, machines, rings, shield, trade, wires, forces, nerves, bench, eyes, files, hand_over):
        f()


if __name__ == "__main__":
    main()
