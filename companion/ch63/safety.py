"""Chapter 63: forces near the 3 T paper magnet, the fall of a gas cylinder, stimulation limits, sound, bench magnet.

    python companion/ch63/safety.py                       all numbers of the chapter
    python companion/ch63/safety.py --start 2.0           fall of the bottle from another place on the axis
Teaching model on paper. It decides nothing about a person, an object or an implant.
"""
from __future__ import annotations

import argparse
import json
import math
import os
import sys
from functools import lru_cache

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bookdata import constant, publish, read, write_csv, write_output  # noqa: E402

MU0, GRAV = constant("vacuum_permeability"), 9.80665
JS, RHO_STEEL, CHI_STEEL = 2.15, 7850., 1000.          # T (pure iron, 217.5 emu/g, NASA TM X-2542), kg/m3, slope: assumed
CHI_TI, RHO_TI = 1.8e-4, 4500.                         # titanium, assumed
SIGMA_AL = 3.5e7                                       # S/m; 61 per cent IACS, nearly pure aluminium
LENGTH, RADIUS, WALL = .65, .055, .0033                # steel gas cylinder of the scene, assumed
KEPT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data", "cylinder.json")
MOUTH = .90                                            # half of clinical_cryostat_length
FRONT = MOUTH + LENGTH / 2                             # place of the middle when the front end is at the mouth
SOURCE = None                                          # other coils than the magnet of chapter 22 (see unshielded)


@lru_cache(None)
def coils():
    from ch22 import magnet
    return tuple(magnet.design()[3])


def unshielded():
    """The same main coils without the shielding coils (negative current), scaled back to 3 T in the centre."""
    from ch22 import field
    main_coils = [c for c in coils() if c[4] > 0]
    zero = np.array([1e-5]), np.array([0.])
    k = field.field_inside(coils(), *zero)[0][0] / field.field_inside(main_coils, *zero)[0][0]
    return tuple((*c[:4], c[4] * k) for c in main_coils)


def field_rz(r, z):
    from ch22 import field
    r, z = np.broadcast_arrays(np.asarray(r, float), np.asarray(z, float))
    return [np.asarray(q) for q in field.field_inside(SOURCE or coils(), np.maximum(r, 1e-5).ravel(), np.abs(z).ravel())]


def size(r, z):
    return np.hypot(*field_rz(r, z))


def slope(r, z, d=1e-3):
    """Gradient of |B| (T/m): along the axis and as a vector length."""
    r, z = np.broadcast_arrays(np.asarray(r, float), np.asarray(z, float))
    gz = (size(r, z + d) - size(r, z - d)) / (2 * d)
    gr = np.where(r > 2 * d, (size(r + d, z) - size(np.abs(r - d), z)) / (2 * d), 0.)
    return gz, np.hypot(gz, gr)


def axis():
    return axis_of(SOURCE)


@lru_cache(None)
def axis_of(_source):
    z = np.linspace(0, 6, 601)
    return z, size(0., z), -np.gradient(size(0., z), z)


def on_axis(z):
    a, b, g = axis()
    return np.interp(np.abs(z), a, b), np.interp(np.abs(z), a, g)


# [start: pull]
def weights_saturated(g):
    """Pull over weight of fully magnetized steel: only the gradient counts."""
    return JS * g / (MU0 * RHO_STEEL * GRAV)


def weights_soft(b, g, n):
    """The same for a solid body with shape factor n (1/3: ball); below saturation M = B / (mu0 n)."""
    j = np.minimum(b / n, JS)
    return j * g / (MU0 * RHO_STEEL * GRAV)


def weights_weak(b, g, chi, rho):
    """Hardly magnetic body: the product of field and gradient counts."""
    return chi * b * g / (MU0 * rho * GRAV)
# [end: pull]


def weights_upright(b, g, radius=RADIUS, wall=WALL):
    """Long thin soft tube across the field, below saturation: moment 2 pi R^2 B / mu0 per length."""
    return radius * b * g / (MU0 * wall * RHO_STEEL * GRAV)


class Bottle:
    """Thin steel tube along the axis: M along the tube, poles on rings, Froehlich curve."""

    def __init__(self, length=LENGTH, radius=RADIUS, wall=WALL, n=60):
        self.x = (np.arange(n) + .5) * length / n - length / 2
        self.h = length / n
        self.area, self.mass = 2 * math.pi * radius * wall, 2 * math.pi * radius * wall * length * RHO_STEEL
        edge = np.linspace(-length / 2, length / 2, n + 1)
        self.edge = edge
        self.k = self.ring(self.x[:, None] - edge[None], radius)      # field of a ring pole at each edge

    @staticmethod
    def ring(d, radius):
        """Axial field on the ring wall itself (mean over the ring), points on the same radius."""
        f = (np.arange(180) + .5) * math.pi / 180
        s = 4 * radius**2 * np.sin(f / 2)**2
        return np.mean(d[..., None] / (d[..., None]**2 + s)**1.5, -1) / (4 * math.pi)

    def magnetize(self, z):
        """M (A/m) of each slice when the middle of the bottle is at z."""
        h0 = on_axis(z + self.x)[0] / MU0
        ms = JS / MU0
        diff = np.zeros((len(self.edge), len(h0)))          # pole strength at the edges from M
        for i in range(len(h0)):
            diff[i, i] -= self.area
            diff[i + 1, i] += self.area
        kk = self.k @ diff
        m = np.zeros_like(h0)
        for _ in range(100):                                # Newton for H(M) = applied + own field, |M| < Ms
            room = 1 - np.abs(m) / ms
            step = np.linalg.solve(np.diag(1 / (CHI_STEEL * room**2)) - kk, m / (CHI_STEEL * room) - h0 - kk @ m)
            goal = m - step
            t = min(1., .9 * float(np.min(np.where(np.abs(goal) > ms, (ms - np.abs(m)) / np.maximum(np.abs(step), 1e-9), 9.))))
            m = m - t * step
            if np.abs(step).max() < 1e-7 * ms:
                return m, diff
        raise RuntimeError("magnetization not found")

    def pull(self, z):
        """Force toward the magnet (N): volume form; and the second route, force on the poles."""
        m, diff = self.magnetize(z)
        g = on_axis(z + self.x)[1]
        poles = diff @ m
        return float(np.sum(m * g) * self.area * self.h), -float(np.sum(poles * on_axis(z + self.edge)[0]))

    def weights(self, z):
        return self.pull(z)[0] / (self.mass * GRAV)


def steps(pull, places):
    """The fall by hand: a few places, mean pull in each step, mean speed in each step."""
    v, t, rows = 0., 0., [(places[0], pull[0], 0., 0.)]
    for a, b, p, q in zip(places, places[1:], pull, pull[1:]):
        new = math.sqrt(v * v + (p + q) * GRAV * (a - b))
        t += 2 * (a - b) / (v + new)
        v = new
        rows.append((b, q, v, t))
    return rows


def fall(acc, start, end, dz=.002):
    """Free slide along the axis from rest: time and speed at the end."""
    z = np.arange(start, end - dz / 2, -dz)
    a = np.array([acc(q) for q in z])
    v2 = np.r_[0, np.cumsum((a[1:] + a[:-1]) * dz)]        # v^2 = 2 integral a
    v = np.sqrt(v2)
    t = np.sqrt(2 * dz / (.5 * (a[0] + a[1]))) + np.sum(2 * dz / (v[1:-1] + v[2:]))
    return float(t), float(v[-1]), z, v


# [start: limits]
def nerve(ts, base=20., chron=.36):
    """Mean threshold for nerve stimulation (T/s), ts in ms; hyperbola."""
    return base * (1 + chron / ts)


def heart(ts, base=20., tau=3.):
    """Limit of the cardiac formula (T/s), ts in ms; exponential, without a square root."""
    return base / (1 - np.exp(-np.asarray(ts, float) / tau))
# [end: limits]


@lru_cache(None)
def field_per_gradient(name, radius=.20):
    """Largest |B| on a cylinder of this radius per unit gradient (m), with the coil of chapter 29; and the largest Bz part."""
    from ch29 import coils as C
    w = C.wound(name)["wires"]
    b0 = C.D.biot_savart(w, np.array([[1e-3, 0, 0]] if C.coil(name).m else [[0, 0, 1e-3]]), C.AMP)[0, 2] / 1e-3
    z, f = np.meshgrid(np.linspace(0, .9, 91), np.linspace(0, math.pi / 2, 13))
    b = C.D.biot_savart(w, np.stack([radius * np.cos(f), radius * np.sin(f), z], -1).reshape(-1, 3), C.AMP) / b0
    s = np.linalg.norm(b, axis=1)
    k = s.argmax()
    return float(s[k]), float(z.ravel()[k]), float(np.abs(b[:, 2]).max())


def three_axes(radius=.20):
    """Largest |B| on the cylinder when all three coils work with the same gradient, over all signs (m)."""
    from ch29 import coils as C
    z, f = np.meshgrid(np.linspace(-.9, .9, 91), np.linspace(0, 2 * math.pi, 48, endpoint=False))
    points = np.stack([radius * np.cos(f), radius * np.sin(f), z], -1).reshape(-1, 3)
    parts = []
    for name in ("x", "y", "z"):                            # both transverse coils of chapter 29 are wound as x coils: turn the second by 90 degrees
        turn = np.array([[0, -1, 0], [1, 0, 0], [0, 0, 1.]]) if name == "y" else np.eye(3)
        w, near = C.wound(name)["wires"], [[0, 0, 1e-3]] if name == "z" else [[1e-3, 0, 0]]
        unit = C.D.biot_savart(w, np.array(near), C.AMP)[0, 2] / 1e-3
        parts.append(C.D.biot_savart(w, points @ turn, C.AMP) @ turn.T / unit)
    return float(max(np.linalg.norm(parts[0] + p * parts[1] + q * parts[2], axis=1).max() for p in (1, -1) for q in (1, -1)))


def cylinder(new=False):
    """field_per_gradient of the three coils and of all together; minutes of work, so kept in data/ (renew: --coils)."""
    if new or not os.path.exists(KEPT):
        q = {n: field_per_gradient(n) for n in ("x", "y", "z")} | {"all": three_axes()}
        with open(KEPT, "w", encoding="utf-8", newline="\n") as fh:
            json.dump(q, fh, indent=1)
    with open(KEPT, encoding="utf-8") as fh:
        return json.load(fh)


def add_levels(*db):
    return 10 * math.log10(sum(10**(x / 10) for x in db))


def sheet_drag(sigma, thick, a, g, v):
    """Braking force on a thin round sheet moved flat-on through a gradient, without its own field (N)."""
    return math.pi * sigma * thick * a**4 / 8 * g**2 * v


def main():
    global CHI_STEEL, JS, SOURCE
    hand = {}

    def keep(name, value, unit, note, tag="computed"):
        hand[name] = dict(value=value, unit=unit, note=note, tag=tag, source="companion/ch63/safety.py", retrieved="2026-12-24")

    bottle = Bottle()
    z, b, g = axis()
    out = [f"bottle: {bottle.mass:.2f} kg, tube {LENGTH} m, radius {RADIUS}, wall {WALL}",
           "z m   B mT      G T/m     saturated  tube    ball    tube second route"]
    for q in (3.5, 3.0, 2.5, 2.0, 1.8, 1.5, 1.2, 1.0, .9):
        bb, gg = on_axis(q)
        f, f2 = bottle.pull(q)
        out.append(f"{q:.1f} {1e3 * bb:9.3f} {gg:8.5f} {weights_saturated(gg):9.4f} {f / bottle.mass / GRAV:9.4f} {weights_soft(bb, gg, 1 / 3):9.4f} {f2 / bottle.mass / GRAV:9.4f}  hand {f:.2f} N")
    w = {q: bottle.weights(q) for q in (3., 2.5, 2., 1.5)}
    out.append("ratios " + ", ".join(f"{p}->{q}: {w[q] / w[p]:.1f}" for p, q in ((3., 2.5), (2.5, 2.), (2., 1.5), (2.5, 1.5))) + f"; field 2.5->1.5: {on_axis(1.5)[0] / on_axis(2.5)[0]:.1f}, gradient {on_axis(1.5)[1] / on_axis(2.5)[1]:.1f}")
    zz = np.linspace(1., 4, 121)
    ww = np.array([bottle.weights(q) for q in zz])
    for lev in (.1, .5, 1.):
        out.append(f"tube pulled with {lev} weights at {np.interp(-lev, -ww, zz):.2f} m")
    ms = JS / MU0
    share = {q: float(np.mean(bottle.magnetize(q)[0])) / ms for q in w}
    out.append("mean magnetization of the tube over saturation: " + ", ".join(f"{q} m {v:.2f}" for q, v in share.items()) + f"; growth 2.5->1.5 {share[1.5] / share[2.5]:.2f}; largest slice at 2.5 m {bottle.magnetize(2.5)[0].max() / ms:.2f}")
    mean_g = {q: float(np.mean(on_axis(q + bottle.x)[1])) for q in w}
    out.append(f"mean gradient over the tube: 2.5 m {mean_g[2.5]:.4f}, 1.5 m {mean_g[1.5]:.3f} T/m, ratio {mean_g[1.5] / mean_g[2.5]:.1f}; near half at 1.5 m {float(np.mean(on_axis(1.5 + bottle.x[:30])[1])):.2f}")
    out.append(f"field times gradient 2.5->1.5: {on_axis(1.5)[0] / on_axis(2.5)[0] * on_axis(1.5)[1] / on_axis(2.5)[1]:.0f}; ball {float(weights_soft(*on_axis(1.5), 1 / 3) / weights_soft(*on_axis(2.5), 1 / 3)):.0f}")
    out.append("upright tube, long and thin, estimate: " + ", ".join(f"{q} m {weights_upright(*on_axis(q)):.3f}" for q in (2.5, 2.)) + f"; polarization of the wall at 2.0 m near {on_axis(2.)[0] * 2 * RADIUS / WALL / 2:.2f} T mean, {on_axis(2.)[0] * 2 * RADIUS / WALL / math.pi * 2:.2f} largest")
    k = int(np.argmax(g)), int(np.argmax(b * g))
    out.append(f"axis: largest gradient {g[k[0]]:.2f} T/m at {z[k[0]]:.2f} m, B {b[k[0]]:.2f}; largest product {(b * g)[k[1]]:.2f} at {z[k[1]]:.2f} m, B {b[k[1]]:.2f}")
    write_output(__file__, "a_pull", out)
    write_csv("ch63-axis.csv", ("z", "b", "g", "bg", "tube", "ball", "ti"),
              [[q, *on_axis(q), on_axis(q)[0] * on_axis(q)[1], bottle.weights(q) if q >= .9 else np.nan, float(weights_soft(*on_axis(q), 1 / 3)), float(weights_weak(*on_axis(q), CHI_TI, RHO_TI))] for q in np.linspace(.3, 4.2, 157)])

    def falls(body):
        at = np.array([body.weights(q) for q in tab]) * GRAV
        t = [fall(lambda q: float(np.interp(q, tab, at)), 2., e)[0] for e in (MOUTH, FRONT)]
        return f"from 2.0 m middle {t[0]:.3f} s, front end {t[1]:.3f} s"

    # the fall
    tab = np.linspace(.5, 4, 141)
    acc_tab = np.array([bottle.weights(q) for q in tab]) * GRAV
    acc = lambda q: float(np.interp(q, tab, acc_tab))  # noqa: E731
    out = []
    for s in (2.5, 2.2, 2., 1.8, 1.5):
        t, v, *_ = fall(acc, s, MOUTH)
        t2 = math.sqrt(2 * (s - MOUTH) / acc(s))
        out.append(f"from {s} m: {t:.3f} s, {v:.1f} m/s = {3.6 * v:.0f} km/h, {.5 * bottle.mass * v * v:.0f} J, height of the same fall {v * v / 2 / GRAV:.1f} m; with the pull of the start all the way {t2:.3f} s; sags {.5 * GRAV * t * t:.2f} m")
    for s in (2.5, 2.2, 2., 1.8, 1.5):
        t, v, *_ = fall(acc, s, FRONT)
        out.append(f"front end at the mouth, middle from {s} to {FRONT:.3f} m: {t:.3f} s, {v:.1f} m/s = {3.6 * v:.0f} km/h; with the pull of the start all the way {math.sqrt(2 * (s - FRONT) / acc(s)):.3f} s")
    places = (2., 1.9, 1.8, 1.6, 1.4, FRONT)
    out.append("by hand, middle at m / pull / speed / time: " + "; ".join(f"{a:.3f} / {p:.1f} / {u:.1f} / {q:.3f}" for a, p, u, q in steps([bottle.weights(q) for q in places], places)))
    tr = .213
    for s in (2., 1.5):
        _, _, zf, vf = fall(acc, s, MOUTH)
        tt = np.r_[0, np.sqrt(2 * .002 / acc(s)), np.sqrt(2 * .002 / acc(s)) + np.cumsum(2 * .002 / (vf[1:-1] + vf[2:]))]
        out.append(f"after {tr} s from {s}: at {np.interp(tr, tt, zf):.2f} m, {np.interp(tr, tt, vf):.1f} m/s; after .1 s at {np.interp(.1, tt, zf):.2f} m")
    for name, bt in (("wall 6 mm", Bottle(wall=.006)), ("length 0.45", Bottle(length=.45)), ("radius 0.08", Bottle(radius=.08))):
        at = np.array([bt.weights(q) for q in tab]) * GRAV
        ff = lambda q: float(np.interp(q, tab, at))  # noqa: E731
        out.append(f"{name} ({bt.mass:.1f} kg): 2.5 {bt.weights(2.5):.2f}, 2.0 {bt.weights(2.):.2f}, 1.5 {bt.weights(1.5):.1f}; from 1.5 {fall(ff, 1.5, MOUTH)[0]:.3f} s; from 2.0 {fall(ff, 2., MOUTH)[0]:.3f} s; front end from 2.0 {fall(ff, 2., MOUTH + bt.edge[-1])[0]:.3f} s")
    for name, n in (("ball", 1 / 3), ("rod N .02", .02)):
        ff = lambda q: float(weights_soft(*on_axis(q), n)) * GRAV  # noqa: E731
        out.append(f"{name}: 2.5 {ff(2.5) / GRAV:.3f}, 2.0 {ff(2.) / GRAV:.2f}, 1.5 {ff(1.5) / GRAV:.1f}; from 1.5 {fall(ff, 1.5, MOUTH)[0]:.3f} s, {fall(ff, 1.5, MOUTH)[1]:.1f} m/s; from 2.0 {fall(ff, 2., MOUTH)[0]:.3f}")
    for chi in (300., 3000.):
        CHI_STEEL = chi
        out.append(f"slope of the steel curve {chi:.0f}: " + ", ".join(f"{q} {bottle.weights(q):.2f}" for q in (2.5, 2., 1.5)) + f", ratio {bottle.weights(1.5) / bottle.weights(2.5):.1f}; " + falls(bottle))
    CHI_STEEL = 1000.
    JS = 2.
    out.append("saturation 2.0 T: " + ", ".join(f"{q} {bottle.weights(q):.2f}" for q in (2.5, 2., 1.5)) + f", ratio {bottle.weights(1.5) / bottle.weights(2.5):.1f}; " + falls(bottle))
    JS = 2.15
    SOURCE = unshielded()
    away = {q: bottle.weights(q) for q in (3., 2.5, 2., 1.5)}
    out.append(f"no shielding coils, centre {on_axis(0.)[0]:.3f} T: " + ", ".join(f"{q} {v:.2f}" for q, v in away.items()) + f", ratio {away[1.5] / away[2.5]:.1f}; field at 2.5 m {1e3 * on_axis(2.5)[0]:.0f} mT; " + falls(bottle))
    SOURCE = None
    write_output(__file__, "b_fall", out)
    zf, vf = fall(acc, 2., MOUTH)[2:]
    tf = np.r_[0, np.sqrt(4e-3 / acc(2.)), np.sqrt(4e-3 / acc(2.)) + np.cumsum(4e-3 / (vf[1:-1] + vf[2:]))]
    write_csv("ch63-fall.csv", ("t", "x", "front", "v"), [[1e3 * tf[i], zf[i], zf[i] - LENGTH / 2, vf[i]] for i in range(0, len(tf), 10)])

    # body in the field: other materials, torque, map
    out = []
    pmax = float((b * g).max())
    out.append(f"titanium at the largest product of the axis: {weights_weak(b[k[1]], g[k[1]], CHI_TI, RHO_TI):.4f} weights; steel there {weights_saturated(g[k[1]]):.0f}")
    vol = 1e-6
    out.append(f"1 cm3 steel ({RHO_STEEL * vol * 1e3:.2f} g) rod across 45 deg at 3 T, N .02 and .49: torque {(.49 - .02) * JS**2 / MU0 * .5 * vol:.3f} N m; titanium shape part {CHI_TI**2 * .47 * 9 / MU0 * .5 * vol:.1e} N m; scale chi^2")
    for r in (0., .1, .2, .3, .35):
        zc = np.linspace(.3, 2., 341)
        bb, gg = size(r, zc), slope(r, zc)[1]
        i, j = gg.argmax(), (gg * bb).argmax()
        out.append(f"radius {r:.2f} m: gradient {gg[i]:.2f} T/m at {zc[i]:.2f} m, B {bb[i]:.2f}; product {(gg * bb)[j]:.1f} at {zc[j]:.2f}; titanium {float(weights_weak(1., (gg * bb)[j], CHI_TI, RHO_TI)):.3f}")
        if r in (0., .2, .35):
            keep(f"largest_spatial_gradient_r{int(100 * r):02d}", round(float(gg[i]), 2), "T/m", f"gradient of |B| of the 3 T paper magnet, radius {r} m, everywhere along the bore")
    alu = sheet_drag(SIGMA_AL, .002, .15, g[k[0]], 1.)
    out.append(f"aluminium sheet radius 15 cm, 2 mm, flat-on at the largest gradient: {alu:.0f} N at 1 m/s, {.2 * alu:.0f} N at 0.2 m/s; weight {2700 * math.pi * .15**2 * .002 * GRAV:.1f} N")
    for f, eps, sig in ((63.87e6, 72.2, .688), (127.74e6, 63.5, .719)):
        k_wave = 2 * math.pi * f / 2.998e8 * np.sqrt(eps - 1j * sig / (2 * math.pi * f * 8.854e-12))
        out.append(f"half wavelength in muscle at {f / 1e6:.1f} MHz: {100 * math.pi / k_wave.real:.0f} cm")
    alpha = 12.
    out.append(f"deflection {alpha} deg: force {math.tan(math.radians(alpha)):.3f} weights; tested at 1.5 T bore, G 3.0: saturated at {g[k[0]]:.2f}: {math.tan(math.radians(alpha)) * g[k[0]] / 3:.2f}; at 8.8: {math.tan(math.radians(alpha)) * slope(.35, .80)[1].item() / 3:.2f}")
    whole = weights_saturated(3.)
    out.append(f"thread: all steel at 3 T/m would be {whole:.0f} weights, angle {math.degrees(math.atan(whole)):.1f} deg; share of steel {100 * math.tan(math.radians(alpha)) / whole:.2f} per cent")
    write_output(__file__, "c_bodies", out)
    grid_z = np.linspace(.3, 1.8, 76)
    write_csv("ch63-gradient-map.csv", ("z", "r00", "r10", "r20", "r30", "r35"), np.c_[grid_z, *[slope(r, grid_z)[1] for r in (0., .1, .2, .3, .35)]])

    # moving through the field
    gm = float(g.max())
    out = [f"on the axis dB/dt = speed x gradient, largest gradient {gm:.2f}: 1 m/s {gm:.1f} T/s; 0.2 m/s {.2 * gm:.2f}; 0.1 m/s {.1 * gm:.2f}; 3 T/s at {3 / gm:.2f} m/s",
           f"at radius 0.35, {slope(.35, .80)[1].item():.2f} T/m: 3 T/s at {3 / slope(.35, .80)[1].item():.2f} m/s",
           f"quench: {read('ch24', 'largest_field_rate'):.2f} T/s, like {read('ch24', 'largest_field_rate') / gm:.3f} m/s on the axis",
           f"head loop radius 7 cm at 0.9 T/s: E = r/2 dB/dt = {.07 / 2 * .9 * 1e3:.0f} mV/m; at 4.5: {.07 / 2 * gm * 1e3:.0f} mV/m",
           f"blood 0.6 m/s across 3 T, vessel 25 mm: {.6 * 3 * .025 * 1e3:.0f} mV"]
    write_output(__file__, "d_move", out)

    # nerve and heart
    sr, gp = read("ch15", "head_epi_slew"), read("ch15", "head_epi_peak_gradient")
    reff = read("ch15", "effective_radius")
    ts1 = 2 * gp / sr * 1e3
    stop, tstop = read("ch31", "clinical_hard_stop")
    ts2 = tstop * 1e3
    soft, tsoft = read("ch31", "clinical_soft_stop")
    radii = cylinder()
    out = [f"{n}: largest |B| on the cylinder of 20 cm = {v[0]:.3f} m x gradient at z {v[1]:.2f}; Bz alone {v[2]:.3f}" for n, v in radii.items() if n != "all"]
    ry = radii["y"][0]
    out.append(f"train: ts {ts1:.3f} ms, {reff * sr:.1f} T/s, mean threshold {nerve(ts1):.1f}, ratio {reff * sr / nerve(ts1):.3f}, heart {heart(ts1):.0f}, ratio {reff * sr / heart(ts1):.2f}")
    for nm, r in (("0.34", reff), ("y coil", ry), ("0.20", .20), ("0.40", .40)):
        out.append(f"hard stop, radius {nm} = {r:.3f}: {r * stop:.0f} T/s, ts {ts2:.3f} ms, nerve {r * stop / nerve(ts2):.2f} of {nerve(ts2):.0f}, heart {r * stop / heart(ts2):.2f} of {heart(ts2):.0f}; with a root {r * stop / (20 / math.sqrt(1 - math.exp(-ts2 / 3))):.2f} of {20 / math.sqrt(1 - math.exp(-ts2 / 3)):.0f}")
    out.append(f"radius at which the hard stop would reach the heart limit: {heart(ts2) / stop:.2f} m")
    out.append(f"two axes at once, both 264: {math.hypot(ry, radii['x'][0]) * stop:.0f} T/s; three together {radii['all']:.3f} m, {radii['all'] * stop:.0f} T/s, heart {radii['all'] * stop / heart(ts2):.2f}")
    ey = read("ch29", "clinical_y_body_e_field")
    out.append(f"electric field: skin {ey * stop:.1f} V/m, limit for the heart {heart(ts2, 2.):.0f}, ratio {ey * stop / heart(ts2, 2.):.2f}")
    out.append(f"soft stop {soft} T/m/s in {tsoft * 1e3:.2f} ms: {ry * soft:.1f} T/s, nerve {ry * soft / nerve(tsoft * 1e3):.2f}, heart {ry * soft / heart(tsoft * 1e3):.2f}")
    full = 2 * .045 / 200 * 1e3
    out.append(f"y, swing 90 mT/m at 200: ts {full:.2f} ms, {200 * ry:.0f} T/s, nerve {200 * ry / nerve(full):.2f}, heart {200 * ry / heart(full):.2f}; radius .34: {200 * reff / nerve(full):.2f}, {200 * reff / heart(full):.2f}")
    t = np.geomspace(.05, 40, 4000)
    cross = t[np.argmin(np.abs(nerve(t) - heart(t)))]
    out.append(f"curves: nerve and heart limits meet at {cross:.2f} ms?; ratio heart/nerve at .1 {heart(.1) / nerve(.1):.1f}, .3 {heart(.3) / nerve(.3):.1f}, 1 {heart(1.) / nerve(1.):.2f}, 3 {heart(3.) / nerve(3.):.2f}, 10 {heart(10.) / nerve(10.):.2f}")
    out.append(f"check of the formula: pig 1660 T/s at 0.45 ms over the limit: {1660 / heart(.45):.1f} without root, {1660 / (20 / math.sqrt(1 - math.exp(-.15))):.0f} with root; 92.9 V/m: {92.9 / heart(.45, 2.):.1f}, {92.9 / (2 / math.sqrt(1 - math.exp(-.15))):.0f}; paper says 11 and 6")
    write_output(__file__, "e_stimulation", out)
    write_csv("ch63-strength.csv", ("ts", "mean", "normal", "heart"), [(q, nerve(q), .8 * nerve(q), float(heart(q))) for q in np.geomspace(.05, 10, 80)])
    write_csv("ch63-points.csv", ("ts", "d"), [(ts1, reff * sr), (ts2, ry * stop), (tsoft * 1e3, ry * soft)])

    # sound
    lev = 115.
    out = [f"level at the ear {lev - p:.0f} with protection {p}; time for the dose of 85 dB(A) in 8 h: {8 * 60 * 10**(-(lev - p - 85) / 10):.1f} min" for p in (0, 16, 20, 25, 30)]
    out += [f"99 dB(A): 8 h dose of 85 after {480 * 10**-1.4:.0f} min; intensity against 80: {10**1.9:.0f}",
            f"two protectors 25 and 20: sum would be 45; rule better + 5 = 30; ways: plug and muff in series 45, way through the bone 40 dB, leak: together {-add_levels(-45, -40):.1f}",
            f"way beside: level 70 + 70 = {add_levels(70, 70):.1f}; 3 dB = {10**.3:.2f}, 10 dB = 10 times",
            f"30 dB lost by one badly placed plug: 25 to 10 dB: level {lev - 25:.0f} to {lev - 10:.0f}, intensity {10**1.5:.0f} times"]
    write_output(__file__, "f_sound", out)

    # bench magnet
    from ch26 import magnet as mag
    m = mag.Magnet()
    c = m.c
    outer = float(np.hypot(c[:, 0], c[:, 1]).max()), float(np.hypot(c[:, 1], c[:, 2]).max()), float(np.abs(c[:, 0]).max())
    out = [f"cube centres: largest distance to the x axis {outer[1]:.3f}, half length {outer[2]:.3f}; side {mag.SIDE}"]
    top = c[np.argmax(np.hypot(c[:, 1], c[:, 2]))]
    e = np.array([0, *top[1:]]) / np.hypot(*top[1:])
    rows = []
    for d in (.005, .01, .02, .05, .1, .2, .3):
        p0 = top + e * (mag.SIDE / 2 + d)
        s = [float(np.linalg.norm(m.field((p0 + e * h)[None])[0])) for h in (-1e-3, 0, 1e-3)]
        gg = abs(s[2] - s[0]) / 2e-3
        out.append(f"{100 * d:4.1f} cm from a cube face: {1e3 * s[1]:.1f} mT, {gg:.2f} T/m; steel ball {float(weights_soft(s[1], gg, 1 / 3)):.2f} weights, rod N .02 {float(weights_soft(s[1], gg, .02)):.3f}, saturated {weights_saturated(gg):.1f}, titanium {weights_weak(s[1], gg, CHI_TI, RHO_TI):.5f}")
        rows.append((100 * d, 1e3 * s[1], gg, float(weights_soft(s[1], gg, 1 / 3)), weights_saturated(gg)))
        if d == .01:
            keep("bench_pull_1cm", [round(float(weights_soft(s[1], gg, 1 / 3)), 1), round(float(weights_saturated(gg)), 1)], "weights", "pull on a small steel ball and on fully magnetized steel 1 cm from a cube of the bench magnet, no yoke or cover")
    write_output(__file__, "g_bench", out)

    # examples and exercises
    out = [f"example gradient: implant condition 5 T/m: centre line needs {gm:.2f}, radius .20 {slope(.2, np.linspace(.5, 1.2, 281))[1].max():.2f}, .35 {slope(.35, np.linspace(.5, 1.2, 281))[1].max():.2f}",
           f"example nerve: swing 40 mT/m in .4 ms, radius .34: {.34 * .04 / .4e-3:.0f} T/s, mean {nerve(.4):.0f}, ratio {.34 * .04 / .4e-3 / nerve(.4):.2f}; in .8 ms: {.34 * .04 / .8e-3 / nerve(.8):.2f}; heart {heart(.4):.0f}",
           f"example sound: 112 with 20: {112 - 20}; 2 min at 112 and 18 min at 100: mean {10 * math.log10((2 * 10**11.2 + 18 * 10**10) / 20):.1f}; over one hour {10 * math.log10((2 * 10**11.2 + 18 * 10**10) / 60):.1f}",
           f"exercise: gradient 2 T/m saturated {weights_saturated(2.):.0f} weights; rate 0.3 m/s x 6 = {.3 * 6:.1f} T/s; 1.5 T to 3 T torque below saturation 4",
           f"exercise 1/3 ball needs B {JS / 3:.2f} T to saturate; rod .02 {JS * .02 * 1e3:.0f} mT"]
    write_output(__file__, "x_examples", out)

    t, v, *_ = fall(acc, 2., MOUTH)
    keep("bottle_pull_weights", {str(q): float(f"{w[q]:.2g}") for q in w}, "weights", "steel gas cylinder (tube 0.65 m, 5.8 kg, assumed) on the axis of the 3 T paper magnet; distance of its middle from the magnet centre in m")
    keep("bottle_fall_2m0", [round(t, 2), round(v, 1)], "s, m/s", "free slide of the gas cylinder from rest at 2.0 m to the mouth of the bore at 0.9 m, reached by its MIDDLE; no friction")
    t, v, *_ = fall(acc, 2., FRONT)
    keep("cylinder_front_at_mouth_2m0", [round(t, 2), round(v, 1)], "s, m/s", "the same slide until the FRONT END is at the mouth of the bore (middle at 1.225 m); the value used in the text")
    keep("hard_stop_three_axes", [round(radii["all"] * stop), round(radii["all"] * stop / float(heart(ts2)), 2)], "T/s, share", "hard stop of all three axes together: largest dB/dt on the cylinder of radius 0.20 m and its share of the cardiac limit")
    keep("steel_pull_per_gradient", round(float(weights_saturated(1.)), 1), "weights per T/m", "fully magnetized steel, 2.15 T")
    keep("largest_axis_gradient", [round(gm, 2), round(float(z[k[0]]), 2)], "T/m, m", "gradient of the field on the axis of the 3 T paper magnet and its place")
    keep("largest_axis_product", round(pmax, 1), "T2/m", "largest product of field and gradient on the axis")
    keep("compliance_field_per_gradient", {n: round(v[0], 3) for n, v in radii.items() if n != "all"}, "m", "largest |B| on a cylinder of radius 0.20 m per unit gradient, coils of chapter 29; dB/dt = value x slew rate")
    keep("cardiac_formula", "dB/dt < 20 / (1 - exp(-ts/3 ms)) T/s", "", "as Klein 2026 quotes IEC 60601-2-33; the guide of the MHRA prints a square root over the denominator, a misprint: Klein 2022 gives 144 T/s at 0.45 ms, which only the form without a root gives; standard not seen", "document")
    keep("hard_stop_nerve_heart", [round(ry * stop / nerve(ts2), 2), round(ry * stop / float(heart(ts2)), 2)], "", "hard stop of y of chapter 31 over the mean nerve threshold and over the cardiac limit")
    keep("dual_hearing_rule", "better protection + 5 dB", "", "MHRA 2026", "document")
    publish("ch63", hand)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        p = argparse.ArgumentParser()
        p.add_argument("--start", type=float, default=2.0)
        p.add_argument("--coils", action="store_true")
        q = p.parse_args()
        if q.coils:
            print(cylinder(new=True))
        s = q.start
        bt = Bottle()
        zs = np.linspace(.5, max(4., s), 176)
        aa = np.array([bt.weights(q) for q in zs]) * GRAV
        for name, end in (("front end", FRONT), ("middle", MOUTH)):
            t, v, *_ = fall(lambda q: float(np.interp(q, zs, aa)), s, end)
            print(f"start {s} m, pull {bt.weights(s):.3g} weights: {name} at the mouth of the bore after {t:.2f} s with {v:.1f} m/s")
    else:
        main()
