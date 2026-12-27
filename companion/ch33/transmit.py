"""Chapter 33, part 3: numbers, tables and curves of the chapter (python companion/ch33/transmit.py)."""
from __future__ import annotations

import math
import os
import struct
import sys
import zlib
from functools import lru_cache

import numpy as np
from scipy.linalg import eigh
from scipy.ndimage import map_coordinates

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import constant, publish, read, write_csv, write_output  # noqa: E402
from ch33.cage import (C0, MU0, PI, Cage, capacitor_loss, copper, end_ring_capacitor, field_at,  # noqa: E402
                       mode_frequency, plus, solve)
from ch33.slice2d import Slice, ellipse, magnitude_fit  # noqa: E402

GBAR = constant("proton_gyromagnetic_ratio") / (2 * PI)
F_CLIN, F_BENCH = GBAR * constant("clinical_field"), GBAR * constant("bench_field")
MUSCLE = (0.719, 63.5)                                            # S/m and eps_r at 127.7 MHz (IT'IS 5.0, chapter 8)

COIL = Cage(0.36, 0.49, 16, 0.07, 0.10, 0.38)                      # the body coil of the chapter
GE = Cage(0.35, 0.49, 16, 0.07, 0.10, 0.37)                       # Boskamp 2016
GE_LOADED = Cage(0.35, 0.49, 16, 0.07, 0.10, 0.37, [(0.1475, 0.0, 1.0), (0.1725, 0.7, 80.0)])
GE_EMPTY_MEASURED, GE_LOADED_MEASURED = 0.243e-6, 0.154e-6        # tesla per root watt
PEAK_LIMIT = 15e-6                                                # tesla, limit that chapter 14 sets for this design
CABLE_DB = 1.0                                                    # assumed loss between amplifier and coil


# [start: wires]
def wires_field(n, u, phi):
    """n endless wires with currents cos(phi_n) at radius 1: By over its value on the axis at u = r/a."""
    z = u * np.exp(1j * np.asarray(phi))
    p = 2 * PI * np.arange(n) / n
    total = sum(math.cos(q) / (np.exp(1j * q) - z) for q in p)    # field of a straight wire: 1/(distance)
    return total / sum(math.cos(q) * np.exp(-1j * q) for q in p)
# [end: wires]


def uniform_radius(n, limit=0.1):
    """Largest r/a within which every point differs by less than `limit` from the axis."""
    phi = np.linspace(0, 2 * PI, 721)
    lo, hi = 0.0, 0.999
    for _ in range(40):
        mid = (lo + hi) / 2
        ok = np.max(np.abs(wires_field(n, mid, phi) - 1)) < limit
        lo, hi = (mid, hi) if ok else (lo, mid)
    return lo


@lru_cache(None)
def body_coil():
    return solve(COIL, F_CLIN)


@lru_cache(None)
def ge(loaded):
    return solve(GE_LOADED if loaded else GE, F_CLIN)


def efficiency(sol, q):
    """B1+ on the axis per root watt (average power over one period)."""
    r = sol["R"] + sum(copper(sol)) + capacitor_loss(sol, q)
    return float(plus(field_at(sol, 1e-4, 0.0))) / math.sqrt(r / 2)


@lru_cache(None)
def fitted_q():
    """One free number: the Q that stands for all losses of the real empty coil except the copper."""
    lo, hi = 20.0, 2000.0
    for _ in range(50):
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if efficiency(ge(False), mid) < GE_EMPTY_MEASURED else (lo, mid)
    return lo


@lru_cache(None)
def spectrum():
    """Resonances of the ladder with the capacitors that put mode 1 at the Larmor frequency."""
    c, f, out = body_coil()["C"], 1.55e8, {}
    for m in ("same", "opposite") + tuple(range(1, COIL.n // 2 + 1)):
        f = out[m] = mode_frequency(COIL, m, c, f)
    return out


@lru_cache(None)
def need(m):
    """1/C that puts mode m of the ladder at the Larmor frequency, and its slope against ln f."""
    def inv(f):
        return 1 / (end_ring_capacitor(COIL, f, False) if m == 0 else solve(COIL, f, m)["C"])
    d = 0.002
    return inv(F_CLIN), (inv(F_CLIN * (1 + d)) - inv(F_CLIN * (1 - d))) / (2 * d)


def capacitor_share():
    """Part of the electric energy of the working mode that sits in the 32 capacitors (1 for a bare ladder)."""
    inv, slope = need(1)
    return 2 * inv / slope


# [start: ladder]
def ladder(caps):
    """Resonances near the Larmor frequency; caps[k, 0..1] = the two ring capacitors of mesh k.

    The meshes are joined by what the wave solution asks of each mode, so mutual inductance, shield and the
    charge on the strips are inside. Linear in (f / f0)^p, with p the power
    law of the working mode: good for a few per cent.
    """
    n = COIL.n
    inv, slope = np.array([need(min(k, n - k)) for k in range(n)]).T
    k = np.arange(n)
    ring = lambda v: np.array([[np.sum(v * np.cos(2 * PI * k * (i - j) / n)) / n for j in k] for i in k])  # noqa: E731
    p = slope[1] / inv[1]
    y, v = eigh(np.diag(1 / caps[:, 0] + 1 / caps[:, 1]) - 2 * ring(inv - slope / p), 2 * ring(slope / p))
    return F_CLIN * np.maximum(y, 0)**(1 / p), v
# [end: ladder]


def split(caps):
    """Distance of the two resonances that belong to mode 1."""
    f, _ = ladder(caps)
    pair = np.sort(f[np.argsort(np.abs(f - F_CLIN))[:2]])
    return pair[1] - pair[0]


def l_match(r, r0=50.0):
    """r > r0: shunt reactance at the coil, series reactance towards the cable (opposite kinds)."""
    q = math.sqrt(r / r0 - 1)
    return r / q, r0 * q


def two_angle(s1, s2):
    return math.acos(s2 / (2 * s1))


def afi_ratio(alpha, n):
    """Actual flip angle imaging, TR1, TR2 = n TR1, both short against T1 (Yarnykh 2007)."""
    return (1 + n * math.cos(alpha)) / (n + math.cos(alpha))


def afi_exact(alpha, tr1, tr2, t1):
    """Steady state with full spoiling: ratio of the second signal to the first."""
    e1, e2, c = math.exp(-tr1 / t1), math.exp(-tr2 / t1), math.cos(alpha)
    m1 = (1 - e2 + (1 - e1) * e2 * c)
    m2 = (1 - e1 + (1 - e2) * e1 * c)
    return m2 / m1


# ------------------------------------------------------------------ bench machine
def solenoid(d, l, n, f, q):
    """B1+ per ampere, inductance, resistance, B1+ per root watt; Wheeler's formula for the inductance."""
    ind = MU0 * n**2 * PI * d**2 / 4 / (l + 0.45 * d)
    b = MU0 * n / math.hypot(d, l) / 2                            # half of the linear field turns with the spins
    r = 2 * PI * f * ind / q
    return b, ind, r, b / math.sqrt(r / 2)


def saddle(d, l, f, q, wire=0.0005, m=1500):
    """One pair of 120 degree saddle turns in series: the same four numbers, from Neumann's integral."""
    a, ph = d / 2, PI / 3
    def loop(sign):
        arc = np.linspace(-ph, ph, m // 3)
        up = np.linspace(-l / 2, l / 2, m // 4)
        p = np.concatenate([np.stack([a * np.cos(arc), a * np.sin(arc), 0 * arc - l / 2], 1),
                            np.stack([0 * up + a * math.cos(ph), 0 * up + a * math.sin(ph), up], 1),
                            np.stack([a * np.cos(arc[::-1]), a * np.sin(arc[::-1]), 0 * arc + l / 2], 1),
                            np.stack([0 * up + a * math.cos(ph), 0 * up - a * math.sin(ph), up[::-1]], 1)])
        if sign < 0:
            p = p * [-1, -1, 1]
            p = p[::-1]
        return (p + np.roll(p, -1, 0)) / 2, np.roll(p, -1, 0) - p
    (x1, d1), (x2, d2) = loop(1), loop(-1)
    x, dl = np.r_[x1, x2], np.r_[d1, d2]
    dist = np.sqrt(((x[:, None] - x[None])**2).sum(2) + (wire * math.exp(-0.25))**2)
    ind = 1e-7 * float(np.sum(dl @ dl.T / dist))
    b = 1e-7 * np.sum(np.cross(dl, -x) / np.linalg.norm(x, axis=1)[:, None]**3, 0)
    b1 = float(np.linalg.norm(b)) / 2
    r = 2 * PI * f * ind / q
    return b1, ind, r, b1 / math.sqrt(r / 2)


def mean_plus(sol, radius):
    """B1+ averaged over the disc of this radius in the middle of the coil, for 1 A in the rungs."""
    x, w = np.polynomial.legendre.leggauss(12)
    r, phi = (x + 1) / 2 * radius, np.linspace(0, 2 * PI, 16, endpoint=False)
    return float(sum(wi * ri * np.mean(plus(field_at(sol, ri, phi))) for wi, ri in zip(w, r)) / np.sum(w * r))


def body_factor(tissue, axes=None):
    """Mean B1+ per ampere in the elliptic abdomen over the same mean in the empty coil (2-D)."""
    axes = axes or BODY
    a, e = (np.abs(x.drive(x.turning())[0])[x.mask].mean() for x in (abdomen(None, t, None, axes) for t in (tissue, (0.0, 1.0))))
    return float(a / e)


# ------------------------------------------------------------------ body and head in the coil
BODY = (0.19, 0.12)                                              # half axes of the abdomen, m


@lru_cache(None)
def abdomen(pads=None, tissue=MUSCLE, f=None, axes=BODY, h=0.005):
    s = Slice(f or F_CLIN, COIL.a, COIL.shield, COIL.n, ellipse(*axes, *tissue, pads), h)
    s.mask = (s.X / (axes[0] - h))**2 + (s.Y / (axes[1] - h))**2 <= 1
    return s


HEAD = (0.075, 0.095)


@lru_cache(None)
def head7():
    h = 0.0025
    s = Slice(GBAR * 7.0, 0.15, 0.18, 16, ellipse(*HEAD, 0.55, 52.0), h)
    s.mask = (s.X / (HEAD[0] - 2 * h))**2 + (s.Y / (HEAD[1] - 2 * h))**2 <= 1
    return s


def report(s, currents, ref=None):
    """Spread, extremes over the mean, and loss and highest pointwise loss density for the same mean B1+."""
    p, _, e = s.drive(currents)
    a = np.abs(p)[s.mask]
    k = 1 / a.mean()
    loss, peak = s.loss(e) * k * k, float((0.5 * s.sig * np.abs(e)**2)[s.mask].max()) * k * k
    ref = ref or (loss, peak)
    return dict(cv=a.std() / a.mean(), lo=a.min() / a.mean(), hi=a.max() / a.mean(), loss=loss / ref[0] if ref[0] else 0.0,
                peak=peak / ref[1] if ref[1] else 0.0, ref=(loss, peak))


def ports(s, n):
    """Columns: rung currents of each channel. 2 = the two linear modes; 8 = pairs of neighbouring rungs."""
    if n == 2:
        return np.stack([np.cos(s.phi), np.sin(s.phi)], 1).astype(complex)
    w = np.zeros((len(s.phi), n), complex)
    r = len(s.phi) // n
    for i in range(n):
        w[r * i:r * i + r, i] = 1
    return w


# [start: shim]
def shim(s, n, reg=1e-3, starts=6, floor=0.0):
    """Channel weights with the most even |B1+|; several starts, because the problem has many local minima."""
    w = ports(s, n)
    a = np.tensordot(w.T, s.Bp[:, s.mask], 1).T
    a = a / np.sqrt(np.mean(np.abs(a)**2))
    best = None
    for k in range(starts):
        rng = np.random.default_rng(k)
        x0 = np.exp(2j * PI * np.arange(n) / (4 if n == 2 else n)) if k == 0 else rng.normal(size=n) + 1j * rng.normal(size=n)
        x = magnitude_fit(a, np.ones(len(a)), reg * len(a), x0)
        m = np.abs(a @ x)
        if m.min() / m.mean() < floor:
            continue
        err = np.sum((m - 1)**2) + reg * len(a) * np.sum(np.abs(x)**2)
        if best is None or err < best[0]:
            best = (err, x)
    return w @ best[1], best[1]
# [end: shim]


def spokes(s, n, points, reg=1e-3, floor=0.0, starts=6):
    """Small-angle design with one sub-pulse at each point (kx, ky) in 1/m: |sum over points| as even as possible."""
    w = ports(s, n)
    a0 = np.tensordot(w.T, s.Bp[:, s.mask], 1).T
    a0 = a0 / np.sqrt(np.mean(np.abs(a0)**2))
    x, y = s.X[s.mask], s.Y[s.mask]
    a = np.concatenate([a0 * np.exp(2j * PI * (kx * x + ky * y))[:, None] for kx, ky in points], 1)
    best = None
    for k in range(starts):
        rng = np.random.default_rng(k)
        x0 = rng.normal(size=a.shape[1]) + 1j * rng.normal(size=a.shape[1])
        if k == 0:
            x0 = np.tile(np.exp(2j * PI * np.arange(n) / n), len(points)) / len(points)
        v = magnitude_fit(a, np.ones(len(a)), reg * len(a), x0)
        m = np.abs(a @ v)
        if best is None or m.std() / m.mean() < best[0]:
            best = (m.std() / m.mean(), m.min() / m.mean(), m.max() / m.mean(), m)
    return best


def tem_frequency(width, height, length, caps):
    """One TEM rung: strip above the shield, closed at both ends, `caps` in series. Hammerstad's line impedance."""
    u = width / height
    z = 60 * math.log(8 / u + u / 4) if u <= 1 else 120 * PI / (u + 1.393 + 0.667 * math.log(u + 1.444))
    ind, c = z / C0 * length, 1 / sum(1 / x for x in caps)
    return z, ind, 1 / (2 * PI * math.sqrt(ind * c))


def rec(value, unit, note, tag="computed"):
    return {"value": value, "unit": unit, "note": note, "tag": tag, "source": "companion/ch33/transmit.py", "retrieved": "2026-12-24"}


def main():
    line = []
    def out(name):
        write_output(__file__, name, list(line))
        line.clear()
    say = line.append
    p90, t90 = read("ch14", "clinic_excitation_peak"), read("ch14", "clinic_excitation_duration")

    # a -------------------------------------------------- wires
    say("wires   deviation at r = a/2   radius with less than 10 %")
    phi = np.linspace(0, 2 * PI, 721)
    for n in (4, 8, 16, 32):
        say(f"{n:4d} {100 * np.max(np.abs(wires_field(n, 0.5, phi) - 1)):14.4f} % {uniform_radius(n):18.2f} a")
    s = body_coil()
    say(f"endless, 16 wires, 1 A: {MU0 * 16 / (4 * PI * COIL.a) * 1e6:.2f} uT")
    free = Cage(COIL.a, COIL.length, 16, COIL.rung, COIL.ring)
    low = solve(free, 1e5, charges=False)
    say(f"finite, no shield, low frequency: {plus(field_at(low, 1e-4, 0.)) * 1e6:.2f} uT/A")
    for z in (0, .1, .15, .2, .25):
        say(f"  z = {z * 100:4.0f} cm: {plus(field_at(s, 1e-4, 0., z)) / plus(field_at(s, 1e-4, 0.)):.2f}")
    rows = [[r / COIL.a] + [float(np.max(np.abs(wires_field(n, r / COIL.a, phi) - 1)) * 100) for n in (4, 8, 16)] for r in np.linspace(.005, .3, 60)]
    write_csv("ch33-deviation.csv", ("u", "n4", "n8", "n16"), rows)
    out("a_wires")

    # b -------------------------------------------------- ladder
    sp = spectrum()
    say(f"ring capacitor {s['C'] * 1e12:.1f} pF, ring current {s['ring']:.2f} A per ampere of the rung")
    for k, v in sp.items():
        say(f"mode {k!s:9} {v / 1e6:7.1f} MHz")
    write_csv("ch33-modes.csv", ("m", "f"), [(m, sp[m] / 1e6) for m in range(1, 9)])
    x1, x2 = (1 / ((2 * PI * sp[m])**2 * s["C"]) for m in (1, 2))
    s1, s2, s3 = (math.sin(PI * m / 16)**2 for m in (1, 2, 3))
    lr = (x2 - x1) / (2 * (s2 - s1))
    le = x1 - 2 * s1 * lr
    say(f"effective inductances from modes 1 and 2: ring {le * 1e9:.1f}, rung {lr * 1e9:.0f} nH; "
        f"they give mode 3 {1 / (2 * PI * math.sqrt((le + 2 * s3 * lr) * s['C'])) / 1e6:.0f}, mode 0 {1 / (2 * PI * math.sqrt(le * s['C'])) / 1e6:.0f} MHz")
    say(f"of 1 A in the middle of a rung, {2 * math.sin(PI / 16) * s['ring']:.2f} A passes the ring capacitors")
    say(f"share of the electric energy in the capacitors {capacitor_share():.2f}, so d ln f = -{capacitor_share() / 2:.3f} d ln C")
    for c in (23e-12, 0.8 * s["C"], 0.95 * s["C"], 1.05 * s["C"], 1.2 * s["C"]):
        say(f"  {c * 1e12:.1f} pF: frequency {100 * (mode_frequency(COIL, 1, c, 1.4e8) / F_CLIN - 1):+.1f} %")
    # low-pass with the same conductors, rung capacitors for mode 1 at the Larmor frequency
    lp = [solve(COIL, F_CLIN, kind="low", charges=ch)["C"] for ch in (False, True)]
    say(f"low-pass version: {lp[0] * 1e12:.1f} pF per rung without charge on the conductors")
    say("  with charge: " + ("no capacitor brings it to this frequency" if math.isnan(lp[1]) else f"{lp[1] * 1e12:.2f} pF"))
    say(f"without charge on the conductors: {solve(COIL, F_CLIN, charges=False)['C'] * 1e12:.1f} pF")
    out("b_modes")

    # c -------------------------------------------------- published coils
    kem = Cage(.0415, .058, 12, .005, .010, .055)
    kem2 = Cage(.0415, .068, 12, .005, .010, .055)
    say(f"Kemper 2022, 12 rungs, low-pass, 300 MHz: {solve(kem, 3e8, kind='low')['C'] * 1e12:.2f} to "
        f"{solve(kem2, 3e8, kind='low')['C'] * 1e12:.2f} pF; built with 2.35")
    fr = Cage(.352, .42, 16, .04, .08, .372)
    say(f"van Leeuwen 2021, simulated 29.9 pF: {solve(fr, 128e6)['C'] * 1e12:.1f} pF")
    for w in (.01, .02, .03):
        g = Cage(.0575, .165, 8, w, w)
        say(f"Gurler 2013, strips {w * 1e3:.0f} mm: LP {solve(g, 122.11e6, kind='low')['C'] * 1e12:5.2f} (10 pF),"
            f" HP {solve(g, 131.4e6)['C'] * 1e12:5.1f} (30 pF)")
    out("c_published")

    # d -------------------------------------------------- shield
    q = fitted_q()
    say(f"Q that stands for the losses of the empty GE coil: {q:.0f}")
    say("gap/mm   uT/A   C/pF   empty uT/rtW   loaded uT/rtW")
    for gap in (.01, .02, .03, .04, .06):
        e, l = Cage(COIL.a, .49, 16, .07, .1, COIL.a + gap), Cage(COIL.a, .49, 16, .07, .1, COIL.a + gap, GE_LOADED.layers)
        e, l = solve(e, F_CLIN), solve(l, F_CLIN)
        say(f"{gap * 1e3:5.0f} {plus(field_at(e, 1e-4, 0.)) * 1e6:7.2f} {e['C'] * 1e12:6.1f} {efficiency(e, q) * 1e6:11.3f} {efficiency(l, q) * 1e6:14.3f}")
    un = solve(free, F_CLIN)
    say(f"no shield: {plus(field_at(un, 1e-4, 0.)) * 1e6:.2f} uT/A, radiation resistance {un['R']:.0f} ohm, {efficiency(un, q) * 1e6:.3f} uT/rtW")
    out("d_shield")

    # e -------------------------------------------------- watts
    g0, g1 = ge(False), ge(True)
    say(f"GE empty: measured 0.243 (used to find Q); -6 dB test: field at z = 22.5 cm is {plus(field_at(g0, 1e-4, 0., .225)) / plus(field_at(g0, 1e-4, 0.)):.2f}")
    pred = efficiency(g1, q)
    say(f"GE loaded: predicted {pred * 1e6:.3f}, measured 0.154")
    rl, rc, rq = g1["R"], sum(copper(g1)), capacitor_loss(g1, q)
    say(f"loaded: phantom {rl:.1f}, copper {rc:.2f}, rest {rq:.1f} ohm (rung current)")
    qe = 2 * GE.n * g0["ring"]**2 / (2 * PI * F_CLIN * g0["C"]) / (sum(copper(g0)) + capacitor_loss(g0, q))
    ql = qe * (GE_LOADED_MEASURED / GE_EMPTY_MEASURED)**2
    say(f"Q empty {qe:.0f}, loaded (from the measured pair) {ql:.0f}, bandwidth {F_CLIN / ql / 1e6:.1f} MHz")
    say(f"share of the patient (measured pair) {1 - (GE_LOADED_MEASURED / GE_EMPTY_MEASURED)**2:.2f}")
    beta, x = plus(field_at(s, 1e-4, 0.)), 1 / (2 * PI * F_CLIN * s["C"])
    cable = 10**(CABLE_DB / 10)
    say("B1+/uT  coil/kW  amplifier/kW  rung/A  ring/A  capacitor/V  W per capacitor")
    for b in (4.03e-6, p90, 15e-6, 20e-6, 24e-6):
        p = (b / GE_LOADED_MEASURED)**2
        i = b / beta
        say(f"{b * 1e6:5.2f} {p / 1e3:8.2f} {p * cable / 1e3:9.2f} {i:12.1f} {i * s['ring']:7.1f} {i * s['ring'] * x:9.0f} {(i * s['ring'])**2 * x / 1000 / 2:12.1f}")
    say("field per ampere, mean over the body, over the empty coil; voltage for a mean of 12.07 and 15 uT")
    factor = {}
    for name, tis in (("muscle", MUSCLE), ("0.5 S/m, 50", (.5, 50.)), ("0.3 S/m, 40", (.3, 40.))):
        k = factor[name] = body_factor(tis)
        v = s["ring"] * x / beta / k
        cyl = solve(Cage(COIL.a, COIL.length, 16, COIL.rung, COIL.ring, COIL.shield, [(math.sqrt(BODY[0] * BODY[1]),) + tis]), F_CLIN)
        rad = cyl["cage"].layers[0][0]
        eff = efficiency(cyl, q) * mean_plus(cyl, rad) / plus(field_at(cyl, 1e-4, 0.))
        say(f"  {name:12s} {k:.2f} {p90 * v:6.0f} V {15e-6 * v:6.0f} V {24e-6 * v:6.0f} V; finite coil, round body of the same area: "
            f"{mean_plus(cyl, rad) / mean_plus(s, rad):.2f}, {eff * 1e6:.3f} uT/rtW, {(p90 / eff)**2 / 1e3:.1f} kW")
    say(f"  shell phantom {plus(field_at(solve(Cage(COIL.a, .49, 16, .07, .1, .38, GE_LOADED.layers), F_CLIN), 1e-4, 0.)) / beta:.2f}")
    rms = 1.82e-6
    mean_w = (rms / GE_LOADED_MEASURED)**2
    say(f"mean power for B1rms 1.82 uT: {mean_w:.0f} W at the coil, {mean_w * cable:.0f} W at the amplifier")
    say(f"mean power for the 2 uT criterion: {(2e-6 / GE_LOADED_MEASURED)**2:.0f} W")
    p1 = (p90 / GE_LOADED_MEASURED)**2
    v1 = p90 / beta * s["ring"] * x
    say(f"gap resistance per port, loaded {v1**2 / p1:.0f} ohm, empty {v1**2 / p1 * (GE_EMPTY_MEASURED / GE_LOADED_MEASURED)**2:.0f} ohm")
    rp = v1**2 / p1
    xs, xl = l_match(rp)
    ratio = (GE_EMPTY_MEASURED / GE_LOADED_MEASURED)**2
    say(f"L match: shunt {xs:.0f} ohm = {1e12 / (2 * PI * F_CLIN * xs):.1f} pF, series {xl:.0f} ohm = {xl / (2 * PI * F_CLIN) * 1e9:.0f} nH")
    say(f"reflection when matched loaded and then empty: {(ratio - 1) / (ratio + 1):.2f}, power {((ratio - 1) / (ratio + 1))**2:.2f}")
    out("e_watts")

    # f -------------------------------------------------- tolerance
    c = np.full((16, 2), s["C"])
    c1 = c.copy(); c1[0, 0] *= 1.05
    say(f"one capacitor 5 % too large: split {split(c1) / 1e3:.0f} kHz; all energy in the capacitors {0.05 / 32 * F_CLIN / 1e3:.0f}, "
        f"with their share {0.05 / 32 * F_CLIN * capacitor_share() / 1e3:.0f} kHz")
    for want in (0.6e6,):
        lo, hi = 0.5, 1.0
        for _ in range(40):
            mid = (lo + hi) / 2
            c2 = c.copy(); c2[0, 0] *= mid
            lo, hi = (lo, mid) if split(c2) < want else (mid, hi)
        say(f"split {want / 1e3:.0f} kHz: one capacitor {100 * (1 - lo):.0f} % too small; bare ladder, small error {3200 * want / F_CLIN:.0f} %")
    rng = np.random.default_rng(33)
    for tol in (.01, .02, .05):
        sp1 = [split(c * (1 + tol * rng.uniform(-1, 1, c.shape))) for _ in range(400)]
        say(f"tolerance {100 * tol:.0f} %: median {np.median(sp1) / 1e3:.0f} kHz, 95 % below {np.percentile(sp1, 95) / 1e3:.0f} kHz")
    say(f"half bandwidth: empty {F_CLIN / qe / 2e3:.0f}, loaded {F_CLIN / ql / 2e3:.0f} kHz")
    for d, qq in (("empty", qe), ("loaded", ql)):
        for sw in (200e3, 600e3):
            d2 = sw / (F_CLIN / qq)                                 # detuning of each linear mode in half bandwidths
            a, b = 1 / (1 + 1j * d2), 1 / (1 - 1j * d2)
            say(f"{d}, split {sw / 1e3:.0f} kHz: wrong sense {abs(a - b) / abs(a + b):.2f} of the right one")
    c2 = c.copy(); c2[0, 0] *= 0.75
    sw2 = split(c2)
    say(f"one capacitor 25 % too small: split {sw2 / 1e6:.2f} MHz, only the pattern with current at this place moves")
    fs = np.linspace(-2.5e6, 4e6, 261)

    def seen(sw, qq):                                               # port half way between the two patterns
        return np.abs(sum(0.5 / (1 + 2j * qq * (fs - o) / F_CLIN) for o in (0.0, sw)))
    write_csv("ch33-split.csv", ("f", "good", "bad", "body"), list(zip(fs / 1e6, seen(0, qe), seen(sw2, qe), seen(sw2, ql))))
    out("f_tolerance")

    # g -------------------------------------------------- measuring
    a60 = math.radians(60)
    say(f"two angles 60/120: ratio {math.sin(2 * a60) / math.sin(a60):.3f} gives {math.degrees(two_angle(1, 1)):.0f} degrees")
    for deg in (24, 40, 60):
        r, ex = afi_ratio(math.radians(deg), 5), afi_exact(math.radians(deg), .02, .1, .8)
        back = math.degrees(math.acos((ex * 5 - 1) / (5 - ex)))
        say(f"AFI n = 5, {deg} degrees: ratio {r:.3f}, with T1 = 800 ms, 20/100 ms {ex:.3f} read as {back:.1f}")
    out("g_measure")

    # h -------------------------------------------------- abdomen
    say("body/cm      tissue        spread  lowest  highest (over the mean)")
    for name, tis, f, ax in (("3 T muscle", MUSCLE, None, BODY), ("3 T, 0.5 S/m, 50", (.5, 50.), None, BODY),
                             ("3 T, 0.3 S/m, 40", (.3, 40.), None, BODY), ("3 T thin body", MUSCLE, None, (.17, .11)),
                             ("3 T large body", MUSCLE, None, (.22, .15)), ("1.5 T muscle", (.688, 72.3), F_CLIN / 2, BODY),
                             ("3 T oil", (0., 2.2), None, BODY)):
        sl = abdomen(None, tis, f, ax)
        r = report(sl, sl.turning())
        say(f"{200 * ax[0]:.0f} x {200 * ax[1]:.0f}  {name:18s} {r['cv']:.2f} {r['lo']:7.2f} {r['hi']:7.2f}")
    sl = abdomen()
    r0 = report(sl, sl.turning())
    p, m, _ = sl.drive(sl.turning())
    oil = abdomen(None, (0.0, 2.2))
    po = np.abs(oil.drive(oil.turning())[0])
    grid(oil, po / po[oil.mask].mean(), "ch33-map-oil.png")
    bar = np.linspace(0, 1, 240)[:, None] * np.ones((1, 24))
    write_rgb("ch33-map-bar.png", colours(np.clip(np.round(bar.T * 20) / 20, 0, 1)), np.ones((24, 240), bool))
    rd = abdomen(None, MUSCLE, None, (math.sqrt(BODY[0] * BODY[1]),) * 2)
    pr = np.abs(rd.drive(rd.turning())[0])
    k, m = len(rd.g) // 2, pr[rd.mask].mean()
    for name, mp, mm, axes in (("round body of the same area", pr, m, rd), ("ellipse", np.abs(p), np.abs(p)[sl.mask].mean(), sl)):
        low = []
        for deg in range(0, 91, 15):
            u = np.linspace(.02, .105, 86) / axes.h
            c, s_ = math.cos(math.radians(deg)), math.sin(math.radians(deg))
            low.append((map_coordinates(mp, [k + u * c, k + u * s_], order=1) / mm).min())
        say(f"{name}: lowest on the way out at 0, 15 ... 90 degrees: " + " ".join(f"{v:.2f}" for v in low))
    pw, _, _ = sl.drive(sl.turning(-1))
    mean = np.abs(p)[sl.mask].mean()
    k = len(sl.g) // 2
    y = sl.g[k:]
    write_csv("ch33-lines.csv", ("r", "x", "y"), [(float(100 * y[i]), float(abs(p[k + i, k]) / mean) if y[i] < BODY[0] else math.nan,
              float(abs(p[k, k + i]) / mean) if y[i] < BODY[1] else math.nan) for i in range(len(y)) if y[i] < BODY[0]])
    say(f"wrong sense: mean {np.abs(pw)[sl.mask].mean() / mean:.2f}, centre {abs(pw[k, k]) / abs(p[k, k]):.3f}")
    grid(sl, np.abs(p) / mean, "ch33-map-cp.png")
    grid(sl, np.abs(pw) / mean, "ch33-map-wrong.png")
    say(f"with the mean at 30 degrees: lowest {30 * r0['lo']:.0f}, highest {30 * r0['hi']:.0f} degrees")
    i0 = np.unravel_index(np.argmin(np.where(sl.mask, np.abs(p), 1)), p.shape)
    say(f"  darkest point: x = {100 * sl.g[i0[0]]:.1f}, y = {100 * sl.g[i0[1]]:.1f} cm")
    j0rows = []
    from scipy.special import jv
    kc = np.sqrt((2 * PI * F_CLIN)**2 * MU0 * (63.5 / (MU0 * C0**2) - 1j * MUSCLE[0] / (2 * PI * F_CLIN)))
    for r in np.linspace(0, .15, 61):
        j0rows.append((100 * r, abs(jv(0, kc.real * r)), abs(jv(0, kc * r)), abs(jv(2, kc * r))))
    write_csv("ch33-bessel.csv", ("r", "nolos", "j0", "j2"), [tuple(map(float, q1)) for q1 in j0rows])
    out("h_abdomen")

    # i -------------------------------------------------- pads and shims
    say("                    spread lowest highest loss peak(point)")
    def show(name, s1, cur, ref):
        r = report(s1, cur, ref)
        say(f"{name:20s} {r['cv']:.2f} {r['lo']:6.2f} {r['hi']:6.2f} {r['loss']:6.2f} {r['peak']:6.2f}")
        return r
    show("quadrature", sl, sl.turning(), r0["ref"])
    for th, ep, sg in ((.02, 110., .1), (.03, 110., .1), (.01, 300., .4), (.02, 300., .4)):
        pd = abdomen((th, .12, sg, ep, .005))
        show(f"pads {th * 1e3:.0f} mm, {ep:.0f}", pd, pd.turning(), r0["ref"])
        if (th, ep) == (.02, 110.):
            pp = np.abs(pd.drive(pd.turning())[0])
            grid(pd, pp / pp[pd.mask].mean(), "ch33-map-pads.png")
    cur2, x2 = shim(sl, 2)
    r2 = show("2 channels", sl, cur2, r0["ref"])
    say(f"  weights: ratio {abs(x2[0] / x2[1]):.2f}, phase {math.degrees(np.angle(x2[1] / x2[0])):.0f} degrees")
    cur8, _ = shim(sl, 8)
    show("8 channels", sl, cur8, r0["ref"])
    grid(sl, np.abs(sl.drive(cur2)[0]) / np.abs(sl.drive(cur2)[0])[sl.mask].mean(), "ch33-map-two.png")
    better = []
    for rr in np.linspace(-1, 1, 21):
        for ph in np.radians(np.arange(0, 360, 10)):
            w = ports(sl, 2) @ np.array([1.0, 2**(1.5 * rr) * np.exp(1j * ph)])
            r = report(sl, w, r0["ref"])
            if r["cv"] < r0["cv"]:
                better.append((r["peak"], r["loss"], r["cv"], r["lo"]))
    b = np.array(better)
    say(f"two-channel settings that are more even than quadrature: {len(b)};")
    say(f"  highest point loss {b[:, 0].min():.2f} to {b[:, 0].max():.2f}, total {b[:, 1].min():.2f} to {b[:, 1].max():.2f}")
    better_b, top = b, b[b[:, 3].argmax()]
    say(f"  largest lowest value among them: {top[3]:.2f}, spread {top[2]:.2f}, highest point loss {top[0]:.2f}")
    soft = abdomen(None, (.5, 50.))
    rs = report(soft, soft.turning())
    show("0.5 S/m, quadrature", soft, soft.turning(), rs["ref"])
    show("0.5 S/m, 2 channels", soft, shim(soft, 2)[0], rs["ref"])
    out("i_shim")

    # j -------------------------------------------------- 7 T head
    hd = head7()
    h0 = report(hd, hd.turning())
    show("7 T quadrature", hd, hd.turning(), h0["ref"])
    ch8, _ = shim(hd, 8)
    show("7 T 8 ch, any phase", hd, ch8, h0["ref"])
    chf, _ = shim(hd, 8, floor=0.2, starts=20)
    show("7 T 8 ch, no hole", hd, chf, h0["ref"])
    m0 = np.abs(hd.drive(hd.turning())[0]); m8 = np.abs(hd.drive(ch8)[0])
    grid(hd, m0 / m0[hd.mask].mean(), "ch33-map-seven.png")
    grid(hd, m8 / m8[hd.mask].mean(), "ch33-map-hole.png")
    dk = 1 / 0.25
    pts = [(0., 0.), (dk, 0.), (-dk, 0.), (0., dk), (0., -dk)]
    for n in (1, 3, 5):
        b8 = spokes(hd, 8, pts[:n])
        say(f"8 channels, {n} point(s): {b8[0]:.2f} {b8[1]:.2f} {b8[2]:.2f}")
    for n in (3, 5):
        b2 = spokes(hd, 2, pts[:n])
        say(f"2 channels, {n} points: {b2[0]:.2f} {b2[1]:.2f} {b2[2]:.2f}")
    z, ind, ftem = tem_frequency(.026, .020, .42, [36e-12] * 4)
    say(f"TEM rung 26 x 420 mm, 20 mm above the shield: {z:.0f} ohm, {ind * 1e9:.0f} nH, 4 x 36 pF: {ftem / 1e6:.0f} MHz")
    hc = Cage(.15, .20, 16, .015, .015, .18)
    for f in (F_CLIN, GBAR * 7):
        say(f"head birdcage 30 cm, {f / 1e6:.0f} MHz: ring {solve(hc, f)['C'] * 1e12:.1f} pF")
    say(f"cut-off of an empty tube of radius 0.38 m: {1.8412 * C0 / (2 * PI * .38) / 1e6:.0f} MHz")
    out("j_seven")

    # k -------------------------------------------------- bench
    sb = solenoid(.15, .15, 57, F_BENCH, 47)
    say(f"solenoid 15 x 15 cm, 57 turns, Q 47: {sb[0] * 1e6:.0f} uT/A, {sb[1] * 1e6:.0f} uH, {sb[2]:.0f} ohm, {sb[3] * 1e6:.1f} uT/rtW")
    sd = saddle(.15, .15, F_BENCH, 47)
    say(f"saddle of one turn, same size and Q: {sd[0] * 1e6:.2f} uT/A, {sd[1] * 1e6:.2f} uH, {sd[3] * 1e6:.1f} uT/rtW")
    bs = read("ch14", "bench_slice_pulse_peak")
    for b in (bs, 20e-6):
        p = (b / sb[3])**2
        i = b / sb[0]
        say(f"{b * 1e6:.1f} uT: {p:.2f} W, {i * 1e3:.0f} mA, {i * 2 * PI * F_BENCH * sb[1]:.0f} V over the coil, {i * 2 * PI * F_BENCH * sb[1] / 4:.0f} per section")
    say(f"saddle for 20 uT: {(20e-6 / sd[3])**2:.2f} W")
    kb = np.sqrt((2 * PI * F_BENCH)**2 * MU0 * (768 / (MU0 * C0**2) - 1j * .551 / (2 * PI * F_BENCH)))
    say(f"phantom of radius 6 cm at the bench: J0 at the edge {abs(jv(0, kb * .06)):.4f}")
    out("k_bench")

    # l -------------------------------------------------- transmit coil during reception
    wn = 2 * PI * F_CLIN
    rtot = 2 * GE.n * g0["ring"]**2 / (wn * g0["C"]) / ql
    sec = beta * COIL.n * wn * COIL.a * COIL.length / rtot
    say(f"field of the current induced in a tuned, loaded body coil over the field that drives it: {sec:.0f}")
    say(f"parallel inductor that blocks one ring capacitor: {x / wn * 1e9:.1f} nH; blocked impedance at Q 100: {100 * x:.0f} ohm")
    say(f"  resistance of the whole mode {rtot:.1f} ohm, referred to the rung current")
    ir = p90 / beta
    say(f"charge of half a period: rung {ir:.1f} A {ir / (PI * F_CLIN) * 1e9:.0f} nC, ring {ir * s['ring']:.1f} A {ir * s['ring'] / (PI * F_CLIN) * 1e9:.0f} nC")
    out("l_detune")

    publish("ch33", {
        "body_coil_b1_per_root_watt_loaded": rec(GE_LOADED_MEASURED, "T/sqrt(W)", "at the coil, quadrature, shell phantom that stands for 75 kg; measured on a coil of 70 cm, Boskamp 2016", "document"),
        "body_coil_b1_per_root_watt_empty": rec(GE_EMPTY_MEASURED, "T/sqrt(W)", "same coil, empty", "document"),
        "cable_loss_assumed": rec(CABLE_DB, "dB", "between amplifier and coil", "assumed"),
        "peak_power_slice_90": rec(round(p1, -1), "W", "at the coil, 12.07 uT", "computed"),
        "peak_power_15uT_coil": rec(round((15e-6 / GE_LOADED_MEASURED)**2, -1), "W", "at the coil, average over one RF period", "computed"),
        "peak_power_15uT_amplifier": rec(round((15e-6 / GE_LOADED_MEASURED)**2 * cable, -2), "W", "both ports together, 1 dB of cable", "computed"),
        "average_power_protocol": rec(round((rms / GE_LOADED_MEASURED)**2), "W", "at the coil, B1+rms 1.82 uT of chapter 14", "computed"),
        "port_impedance": rec(50.0, "ohm", "at each port after matching, shell phantom inside", "assumed"),
        "port_gap_resistance_loaded": rec(round(rp), "ohm", "across one ring capacitor before matching; shell phantom of Boskamp 2016, not a patient", "computed"),
        "channels_body_coil": rec(2, "", "two ports, 90 degrees apart, separately driven", "assumed"),
        "capacitor_voltage_15uT": rec(round(15e-6 / beta * s["ring"] * x), "V", "peak across one ring capacitor; empty coil or shell phantom, whose field per ampere is that of the empty coil; for a body see capacitor_voltage_15uT_body", "computed"),
        "capacitor_voltage_15uT_body": rec([round(15e-6 / beta * s["ring"] * x / factor[n]) for n in ("0.3 S/m, 40", "muscle")], "V", "same, for a mean of 15 uT in the 2-D abdomen: tissue 0.3 S/m, 40 and muscle; the larger one is taken for the choice of capacitors"),
        "transmit_peak_limit": rec(PEAK_LIMIT, "T", "largest B1+ this design may send, set in chapter 14; for peak current, voltage, trap and diode", "assumed"),
        "power_per_port_15uT_amplifier": rec(round((PEAK_LIMIT / GE_LOADED_MEASURED)**2 * cable / 2, -1), "W", "shell phantom, 1 dB of cable"),
        "peak_power_24uT_amplifier": rec(round((24e-6 / GE_LOADED_MEASURED)**2 * cable, -2), "W", "both ports, shell phantom; 24 uT is the ceiling of the implant mode in MHRA 2026"),
        "average_power_amplifier": rec(round(mean_w * cable), "W", "B1+rms 1.82 uT, 1 dB of cable, shell phantom"),
        "reflection_empty": rec(round((ratio - 1) / (ratio + 1), 2), "", "amplitude at a port matched with the shell phantom, when the coil is empty; power 18 %"),
        "loaded_q": rec(round(ql), "", "shell phantom, from the measured pair of efficiencies and the model Q of the empty coil"),
        "loaded_bandwidth": rec(round(F_CLIN / ql, -5), "Hz", "f0/Q, shell phantom"),
        "efficiency_range_body": rec([1.1e-7, GE_LOADED_MEASURED], "T/sqrt(W)", "muscle cylinder of 15 to 17 cm radius in the model (mean B1+), to the measured shell phantom"),
        "rung_current_15uT": rec(round(PEAK_LIMIT / beta, 1), "A", "peak, series diode in a rung; empty coil or shell phantom"),
        "body_share_phantom": rec(round(1 - 1 / ratio, 2), "", "share of the coil power that heats the shell phantom, measured pair"),
        "field_per_ampere_empty": rec(round(beta, 9), "T/A", "B1+ on the axis per ampere of rung current; model, not compared with a measurement"),
        "field_per_ampere_body_factor": rec([round(factor["muscle"], 2), round(factor["0.3 S/m, 40"], 2)], "", "mean over the 2-D abdomen over the empty coil: muscle, and 0.3 S/m with 40"),
        "shim_point_loss_range": rec([round(better_b[:, 0].min(), 2), round(better_b[:, 0].max(), 2)], "", "highest point loss of two-channel settings more even than quadrature, over quadrature, same mean B1+; points, not 10 g"),
        "abdomen_model": rec([BODY[0], BODY[1], MUSCLE[0], MUSCLE[1]], "m, m, S/m, 1", "half axes, conductivity, relative permittivity; uniform, 2-D", "assumed"),
        "bench_peak_power_slice": rec(round((bs / sb[3])**2, 2), "W", "at the coil, 12.8 uT"),
        "bench_coil_current_20uT": rec(round(20e-6 / sb[0], 3), "A", "peak"),
        "bench_coil_voltage_20uT": rec(round(20e-6 / sb[0] * 2 * PI * F_BENCH * sb[1], -1), "V", "peak over the whole coil"),
        "bench_ring_down": rec(round(2 * 47 / (2 * PI * F_BENCH), 7), "s", "time constant 2Q/omega of the coil alone, Q 47"),
        "ring_capacitor": rec(round(s["C"], 14), "F", "32 of them, high-pass, 127.7 MHz", "computed"),
        "bench_b1_per_root_watt": rec(round(sb[3], 8), "T/sqrt(W)", "solenoid 15 x 15 cm, Q 47", "computed"),
        "bench_peak_power_20uT": rec(round((20e-6 / sb[3])**2, 2), "W", "at the coil", "computed"),
    })


STOPS = np.array([(0.0, 20, 11, 53), (0.25, 101, 21, 110), (0.5, 188, 55, 84), (0.75, 249, 142, 9), (1.0, 252, 255, 180)])


def grid(s, val, name, top=2.0, zoom=6):
    """Colour picture of a map -> diagrams/data/<name>.png: dark = weak, bands of 0.1 of the mean, white outside."""
    ix = np.where(s.mask.any(1))[0]
    iy = np.where(s.mask.any(0))[0]
    x = np.linspace(ix[0] - 0.5, ix[-1] + 0.5, zoom * (len(ix) + 1))
    y = np.linspace(iy[0] - 0.5, iy[-1] + 0.5, zoom * (len(iy) + 1))
    xx, yy = np.meshgrid(x, y, indexing="ij")
    v = map_coordinates(np.asarray(val, float), [xx, yy], order=1)
    half = (s.g[ix[-1]] + s.h / 2, s.g[iy[-1]] + s.h / 2)
    inside = ((xx - len(s.g) // 2) * s.h / half[0])**2 + ((yy - len(s.g) // 2) * s.h / half[1])**2 <= 1
    write_rgb(name, colours(np.clip(np.round(v * 10) / 10 / top, 0, 1)), inside)


def colours(u):
    return np.stack([np.interp(u, STOPS[:, 0], STOPS[:, k]) for k in (1, 2, 3)], -1)


def write_rgb(name, rgb, inside):
    pic = np.where(inside[..., None], rgb, 255).round().astype(np.uint8).transpose(1, 0, 2)[::-1]
    raw = b"".join(b"\0" + row.tobytes() for row in pic)
    part = lambda tag, d: struct.pack(">I", len(d)) + tag + d + struct.pack(">I", zlib.crc32(tag + d))  # noqa: E731
    data = (b"\x89PNG\r\n\x1a\n" + part(b"IHDR", struct.pack(">IIBBBBB", pic.shape[1], pic.shape[0], 8, 2, 0, 0, 0))
            + part(b"IDAT", zlib.compress(raw, 9)) + part(b"IEND", b""))
    path = os.path.join(os.path.dirname(os.path.dirname(HERE)), "diagrams", "data", name)
    if not os.path.exists(path) or open(path, "rb").read() != data:
        with open(path, "wb") as f:
            f.write(data)


if __name__ == "__main__":
    main()
