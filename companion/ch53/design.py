"""Chapter 53: table board, bolt, stray-field force, isolation, and from vibration to phase.

    python companion/ch53/design.py          # a few seconds; writes all outputs and plots

beam.py holds the beam elements. All persons here are masses in a calculation on paper.
"""
from __future__ import annotations

import math
import os
import re
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import constant, publish, read, write_csv, write_output  # noqa: E402
from ch22 import field as F  # noqa: E402
from ch53 import hold as H  # noqa: E402
from ch53.beam import BODY, G, Beam  # noqa: E402

PI = math.pi
SPAN, WIDTH, FACE, CORE = 1.8, 0.45, 3e-3, 44e-3           # m: the first board
LOAD = 250.0                                               # kg, chosen design load
CORE_SHEAR, CORE_RHO = 27e6, 80.0                          # foam H80 data sheet
# skins: modulus along the sheet Pa, density kg/m3, lowest tensile strength in any direction of the sheet Pa
SKINS = {"glass": (18.6e9, 1850.0, 241e6), "carbon": (67.6e9, 1570.0, 827e6), "aluminium": (68.9e9, 2700.0, 276e6)}
BIRCH = (10.05e9, 716.0, 40.2e6)
ZETA = 1 / (2 * PI * 22 * 0.2)                             # decay in 0.2 s at 22 Hz (Gallichan 2009)
STRIP = 35e6                                               # N/m2: vertical stiffness per metre of the two strips
SEATED, LOCK = 0.60, 20e6                                  # friction of rubber (upper case), stiffness of the lock N/m
DELTA, BIG = 0.020, 0.030                                  # s, the diffusion pair of chapter 17
RAD_PER_UM = read("ch17", "motion_phase_per_mm_s") / (BIG * 1e3) # gamma G delta, rad per micrometre
HEAD = SPAN / 2                                            # middle of the head at the middle of the span


# ---- section ------------------------------------------------------------------------
def section(skin="glass", face=FACE, core=CORE, width=WIDTH):
    """Bending stiffness (N m2), shear stiffness (N), mass per metre, half thickness, strength of a sandwich."""
    e, rho, s = SKINS[skin]
    t = core + 2 * face
    second = width * (t**3 - core**3) / 12
    return e * second, CORE_SHEAR * width * (core + face)**2 / core, 2 * face * width * rho + core * width * CORE_RHO, t / 2, s, second


def closed_board(radius=0.34, half=0.225, wall=3e-3):
    """Closed glass-laminate shell: a flat top of width 2 half, closed below by the arc of this radius."""
    top = math.asin(half / radius)
    a = np.linspace(-top, top, 4001)
    y = -radius * np.cos(a) + radius * math.cos(top)       # below the flat top
    arc, flat = 2 * top * radius * wall, 2 * half * wall
    c = np.trapezoid(y, a) * radius * wall / (arc + flat)
    second = np.trapezoid((y - c)**2, a) * radius * wall + flat * c * c
    e, rho, _ = SKINS["glass"]
    return e * second, (arc + flat) * rho, second


def board(skin="glass", strip=0.0, person=0.0, n=60, core=CORE, crown=HEAD - 0.09, scale=1.0, face=FACE):
    ei, s, own, *_ = section(skin, core=core, face=face)
    b = Beam(SPAN, ei, s, own, n, strip=strip, supports=strip == 0)
    for start, length, share in BODY:
        if person:
            b.spread(crown + start * scale, length * scale, share * person)
    return b


# ---- from shaking to phase ----------------------------------------------------------
def pulses(t, ramp=5e-4):
    g = lambda u: np.clip(np.minimum((u + ramp / 2) / ramp, (DELTA + ramp / 2 - u) / ramp), 0, 1)  # noqa: E731
    a, b = g(t), g(t - BIG)
    return a + b, b - a


def difference(freqs, weights, zeta, repeat=0.143, n=2048):
    """Mean place of the head in pulse 2 minus pulse 1, per unit motion of the support.

    The support follows the pulse pair and this repeats every `repeat` seconds for ever.
    head = support + sum(weight * relative motion of an oscillator)."""
    dt = repeat / n
    t = np.arange(n) * dt
    push, sense = pulses(t - 0.003)
    f = np.fft.fftfreq(n, dt)
    h = np.ones(n, complex)
    for f0, w in zip(np.atleast_1d(freqs), np.atleast_1d(weights)):
        x = f / f0
        h += w * x**2 / (1 - x**2 + 2j * zeta * x)
    head = np.fft.ifft(h * np.fft.fft(push)).real
    return float(sense @ head) * dt / DELTA


REPEATS = np.linspace(0.08, 0.25, 171)


def worst(freqs, weights=1.0, zeta=ZETA, repeats=REPEATS):
    return max(abs(difference(freqs, weights, zeta, r)) for r in repeats)


def allowed(f, at22):
    """Allowed difference of place (um) at frequency f: the wave gets shorter, the limit falls as 1/f."""
    return at22 * 22 / np.asarray(f)


def free(f):
    """Difference between the pulses for a vibration of amplitude 1 that lasts, worst moment."""
    return 2 * abs(np.sinc(np.asarray(f) * DELTA) * np.sin(PI * np.asarray(f) * BIG))


def passes(freqs, weights, zeta=ZETA):
    """Largest motion of the head per motion of the support between 833 and 1300 Hz."""
    return max(abs(1 + sum(a * (x / q)**2 / (1 - (x / q)**2 + 2j * zeta * x / q) for q, a in zip(freqs, weights)))
               for x in np.linspace(833, 1300, 200))


def head_modes(b, top=30):
    """(frequencies, weights) of the oscillators that move the head of the person on board b."""
    f, shape, share = b.modes()
    i = int(np.argmin(abs(b.x - HEAD)))
    return f[:top], (shape[2 * i] * share)[:top]


def isolate(ratio, zeta):
    """Motion of the body over motion of its support."""
    return np.sqrt((1 + (2 * zeta * ratio)**2) / ((1 - ratio**2)**2 + (2 * zeta * ratio)**2))


def natural(sag):
    return math.sqrt(G / sag) / 2 / PI


# ---- the parts of the chapter -------------------------------------------------------
def out_board():
    ei, s, own, half, strength, second = section()
    w = LOAD * G
    m = w * SPAN / 8
    stress = m * half / second
    bend, shear = 5 * w * SPAN**3 / 384 / ei, w * SPAN / 8 / s
    solid = WIDTH * (2 * FACE)**3 / 12
    out = [f"I {second*1e12:.4g} mm4, EI {ei:.0f} N m2, shear stiffness {s/1e3:.0f} kN, own mass {own:.2f} kg/m, {own*SPAN:.1f} kg",
           f"the two skins together, without core: I {solid*1e12:.4g} mm4, ratio {second/solid:.0f}",
           f"load {w:.0f} N, moment {m:.1f} N m, stress {stress/1e6:.2f} MPa, strength/stress {strength/stress:.1f}",
           f"factor 4: {strength/4e6:.1f} MPa, margin over it {strength/4/stress:.1f}; factor 6: {strength/6e6:.1f} MPa, {strength/6/stress:.1f}",
           f"sag from bending {bend*1e3:.2f} mm, from shear {shear*1e3:.2f} mm, sum {(bend+shear)*1e3:.2f} mm",
           f"core shear stress {w/2/WIDTH/(CORE+FACE)/1e6:.3f} MPa of 1.15"]
    over = 0.6
    for kg, dyn in ((135, 1), (135, 2)):
        p = kg * G * dyn
        out.append(f"{kg} kg x {dyn} on the end, {over} m out: moment {p*over:.0f} N m, stress {p*over*half/second/1e6:.1f} MPa, "
                   f"strength/stress {strength/(p*over*half/second):.1f}, deflection {(p*over**3/3/ei+p*over/s)*1e3:.2f} mm")
    # equal load, three thicknesses
    for core in (0.020, 0.044, 0.094):
        e2, s2, o2, h2, _, i2 = section(core=core)
        out.append(f"core {core*1e3:.0f} mm: EI {e2:.0f}, own {o2:.2f} kg/m, stress {m*h2/i2/1e6:.1f} MPa, sag {(5*w*SPAN**3/384/e2+w*SPAN/8/s2)*1e3:.2f} mm")
    write_output(__file__, "a_board", out)
    x = np.linspace(0, SPAN, 73)
    q = w / SPAN
    write_csv("ch53-bend.csv", ("x", "m", "y"), [(a, q * a * (SPAN - a) / 2, -(q * a * (SPAN**3 - 2 * SPAN * a * a + a**3) / 24 / ei
              + q * a * (SPAN - a) / 2 / s) * 1e3) for a in x])
    return dict(stress=stress, sag=bend + shear, factor=strength / stress, ei=ei, s=s, own=own)


def out_materials():
    out = ["same shape, other skins; the head of a 75 kg person in the middle of the span"]
    rows = {}
    for k in SKINS:
        ei, s, own, *_ = section(k)
        f = board(k, person=75).modes()[0][0]
        w = LOAD * G
        rows[k] = f
        out.append(f"{k:<10s} EI {ei:7.0f} N m2  mass {own*SPAN:5.1f} kg  sag at 250 kg {(5*w*SPAN**3/384/ei+w*SPAN/8/s)*1e3:.2f} mm  f {f:.1f} Hz")
    e, rho, strength = BIRCH
    t = CORE + 2 * FACE
    ei = e * WIDTH * t**3 / 12
    b = Beam(SPAN, ei, 5 / 6 * 0.6e9 * WIDTH * t, rho * WIDTH * t).person(75, HEAD - 0.09)
    out.append(f"solid birch plywood {t*1e3:.0f} mm: EI {ei:.0f}, mass {rho*WIDTH*t*SPAN:.1f} kg, f {b.modes()[0][0]:.1f} Hz, "
               f"stress at 250 kg {LOAD*G*SPAN/8*6/WIDTH/t**2/1e6:.2f} MPa of {strength/1e6}")
    out.append(f"birch sag at 250 kg {5*LOAD*G*SPAN**3/384/ei*1e3 + LOAD*G*SPAN/8/(5/6*0.6e9*WIDTH*t)*1e3:.2f} mm")
    rows["birch"] = b.modes()[0][0]
    rows["glass100"] = board(core=0.094, person=75).modes()[0][0]
    ei, own, second = closed_board()
    d = Beam(SPAN, ei, 1e9, own).person(75, HEAD - 0.09)
    out.append(f"glass, core 94 mm: f {rows['glass100']:.1f} Hz")
    rows["tube"] = d.modes()[0][0]
    out.append(f"closed board, arc of radius 340 mm, 450 mm wide, wall 3 mm, {(0.34 - math.sqrt(0.34**2 - 0.225**2))*1e3:.0f} mm deep: I {second*1e12:.3g} mm4, EI {ei:.0f}, {own:.1f} kg/m, f {rows['tube']:.1f} Hz (beam only, no local bending, no shear)")
    base = rows["glass"]
    for goal in (60,):
        out.append(f"from {base:.1f} to {goal} Hz: stiffness times {(goal/base)**2:.0f}")
    write_output(__file__, "c_materials", out)
    return rows


def coils():
    text = open(os.path.join(os.path.dirname(HERE), "ch22", "expected", "d_design.txt"), encoding="utf-8").read()
    j = float(re.search(r"J = ([\d.]+)", text)[1]) * 1e6
    rows = [tuple(float(v) / 1e3 for v in m.groups()) for m in
            re.finditer(r"^(?:main \d|shield)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)\s+([\d.]+)", text, re.M)]
    return [(*r, j if i < 3 else -j) for i, r in enumerate(rows)]


MS, RHO_FE = 217.5 * 7874, 7874.0                          # A/m, kg/m3 (iron of chapter 27)


def pull(b, slope):
    """Force over weight of an iron ball: magnetization 3B/mu0 until saturation."""
    return min(3 * b / F.MU0, MS) * slope / (RHO_FE * G)


def out_pull():
    c = coils()
    z = np.linspace(0.0, 5.0, 1001)
    b = F.field(c, np.zeros_like(z), z)[0]
    slope = -np.gradient(b, z)
    ratio = np.array([pull(x, max(y, 0)) for x, y in zip(b, slope)])
    k = int(np.argmax(ratio))
    one = z[np.where(ratio >= 1)[0][-1]]
    out = [f"field in the centre {b[0]:.4f} T, saturation {MS/1e6:.3f} MA/m, iron ball saturates at {F.MU0*MS/3:.3f} T",
           f"largest ratio {ratio[k]:.0f} at z = {z[k]:.2f} m where B = {b[k]:.2f} T and slope {slope[k]:.2f} T/m",
           f"ratio 1 at z = {one:.2f} m, B = {b[z == one][0]*1e3:.0f} mT, slope {slope[z == one][0]*1e3:.0f} mT/m"]
    for d in (0.9, 1.2, 1.5, 1.8, 2.0, 2.5, 3.0):
        i = int(round(d / 0.005))
        out.append(f"z {d:.1f} m: B {b[i]*1e3:7.1f} mT  slope {slope[i]*1e3:7.1f} mT/m  force/weight {ratio[i]:6.2f}  force on 1 kg {ratio[i]*G:.0f} N")
    write_output(__file__, "d_pull", out)
    write_csv("ch53-pull.csv", ("z", "ratio", "b"), [(a, r, v) for a, r, v in zip(z, ratio, b) if 0.5 <= a <= 3.5 and round(a / 0.005) % 4 == 0])
    return dict(one=one, top=ratio[k], at=z[k], r2=ratio[400], r15=ratio[300])


BOLT_AREA = 20.1e-6
THROUGH = 10e9                                             # Pa, laminate squeezed through its thickness (assumed)


def out_bolt():
    kb = 103e9 * BOLT_AREA / 0.040
    kc = THROUGH * PI / 4 * (0.018**2 - 0.0066**2) / 0.040
    out = [f"bolt M6 titanium, 40 mm clamped: {kb/1e6:.1f} MN/m; laminate ring 18/6.6 mm: {kc/1e6:.1f} MN/m; ratio R {kc/kb:.2f}, share {1/(1+kc/kb):.3f}"]
    pre, ext = 4000.0, 1000.0
    for r in (kc / kb, 5.0):
        share = 1 / (1 + r)
        out.append(f"R {r:.2f}: preload {pre:.0f} N, external 0..{ext:.0f} N: bolt {pre:.0f}..{pre+share*ext:.0f} N, swing {share*ext/BOLT_AREA/1e6:.1f} MPa; "
                   f"opens at {pre*(1+r)/r:.0f} N; loose bolt swing {ext/BOLT_AREA/1e6:.1f} MPa")
    out.append(f"preload stress {pre/BOLT_AREA/1e6:.0f} MPa, torque with K = 0.2: {0.2*pre*0.006:.1f} N m; with 0.15 and 0.30 the same torque gives {0.2/0.15*pre:.0f} and {0.2/0.30*pre:.0f} N")
    halves = read("ch26", "bench_magnet_largest_cut_force")
    out.append(f"bench: largest force between two parts {halves:.0f} N, four bolts: {halves/4:.1f} N each; weight of the magnet {read('ch26','bench_magnet_total_mass_estimate')*G:.0f} N")
    write_output(__file__, "e_bolt", out)
    share = 1 / (1 + kc / kb)
    rows = []
    for e in np.linspace(0, 10000, 101):
        rows.append((e / 1e3, max(pre + share * e, e) / 1e3, e / 1e3))
    write_csv("ch53-bolt.csv", ("ext", "tight", "loose"), rows)
    return dict(share=share, opens=pre / (1 - share))


def out_frequency():
    out = [f"damping from a decay in 0.2 s at 22 Hz: {ZETA:.4f}"]
    for d in (0.05e-3, 0.1e-3, 0.5e-3, 1e-3, 4e-3, 7.6e-3, 9.9e-3, 0.25):
        out.append(f"sag {d*1e3:7.2f} mm: mass on spring {natural(d):6.2f} Hz")
    out.append(f"even beam on two supports: factor {PI**2/math.sqrt(384/5)/1:.4f}")
    ei, s, own, *_ = section()
    for kg in (0, 75, 250):
        q = own + kg / SPAN
        d = 5 * q * G * SPAN**4 / 384 / ei + q * G * SPAN**2 / 8 / s
        k2 = (PI / SPAN)**2
        exact = math.sqrt(ei * k2 * k2 / q / (1 + ei * k2 / s)) / 2 / PI
        out.append(f"board with {kg} kg spread evenly: sag {d*1e3:.2f} mm, rule {natural(d):.2f} Hz, times 1.127 {1.127*natural(d):.2f}, exact {exact:.2f} Hz")
    for kg in (15, 30, 60, 75, 135, 250):
        b = board(person=kg, scale=min(1, (kg / 75)**(1 / 3)))
        f = b.modes()[0]
        out.append(f"elements, head in the middle, {kg} kg: sag {b.sag().max()*1e3:.2f} mm, f {f[0]:.2f}, {f[1]:.1f} Hz")
    write_output(__file__, "f_frequency", out)
    x = np.geomspace(0.02, 20, 80)
    write_csv("ch53-rule.csv", ("sag", "f"), [(d, natural(d * 1e-3)) for d in x])


def out_phase():
    g1, g2 = 1640.0, 800.0                                 # Pa at 25 Hz, Sack 2011
    c = math.sqrt(2 * (g1**2 + g2**2) / 1040 / (g1 + math.hypot(g1, g2)))
    lam = c / 22
    voxel = 2e-3
    pair = PI / 2 / RAD_PER_UM                             # um between neighbouring voxels, 3/4 partial Fourier
    wave = pair / (2 * PI * voxel / lam)
    out = [f"phase {RAD_PER_UM:.4f} rad/um = {math.degrees(RAD_PER_UM):.1f} degrees per um; half a turn {PI/RAD_PER_UM:.1f} um",
           f"0.1 rad: {0.1/RAD_PER_UM:.2f} um",
           f"pi/2 between neighbours 2 mm apart: {pair:.2f} um; full k-space {2*pair:.1f} um",
           f"shear wave {c:.2f} m/s, at 22 Hz wavelength {lam*1e3:.0f} mm; amplitude of the difference {wave:.0f} um; full {2*wave:.0f} um",
           f"turning of the head for the same ramp: {pair*1e-6/voxel*1e3:.2f} mrad"]
    for f in (7.5, 10, 12.8, 18.6, 22, 25, 32, 40, 50, 60, 67, 120):
        a, d = float(allowed(f, wave)), float(free(f))
        out.append(f"{f:5.1f} Hz: allowed difference {a:5.1f} um; free vibration of 1 um gives {d:.2f} um; allowed amplitude " + (f"{a/d:.0f} um" if d > 0.02 else "very large"))
    write_output(__file__, "g_phase", out)
    x = np.linspace(0, 160, 161)
    write_csv("ch53-wave.csv", ("x", "d"), [(a, wave * math.sin(2 * PI * a / lam / 1e3)) for a in x])
    return dict(one=0.1 / RAD_PER_UM, pair=pair, wave=wave)


def out_elements():
    ei, s, own, *_ = section()
    w = LOAD * G
    exact = w * SPAN / 8 / s + 5 * w * SPAN**3 / 384 / ei
    q = own + 75 / SPAN
    k2 = (PI / SPAN)**2
    f1 = math.sqrt(ei * k2 * k2 / q / (1 + ei * k2 / s)) / 2 / PI
    f3 = math.sqrt(ei * (9 * k2)**2 / q / (1 + ei * 9 * k2 / s)) / 2 / PI
    out = [f"exact sag {exact*1e3:.5f} mm; exact f1 {f1:.4f}, f3 {f3:.3f} Hz"]
    rows = []
    for n in (2, 4, 8, 16, 32, 64):
        b = Beam(SPAN, ei, s, 0.0, n).spread(0, SPAN, LOAD)
        v = Beam(SPAN, ei, s, own, n).spread(0, SPAN, 75).modes()[0]
        p = board(person=75, n=n).modes()[0][0]
        rows.append((n, abs(v[0] / f1 - 1) * 100, abs(v[2] / f3 - 1) * 100))
        out.append(f"{n:3d} elements: sag {b.sag().max()*1e3:.5f} mm, f1 {v[0]:.4f} ({rows[-1][1]:.4f} per cent), f3 {v[2]:.3f} ({rows[-1][2]:.3f}), person {p:.3f} Hz")
    out.append(f"person, elements 60: {board(person=75).modes()[0][0]:.3f} Hz; sines: {sines(75):.3f} Hz")
    soft = Beam(SPAN, ei, s, own, 60, supports=False)      # the same board on two springs, not on two rigid supports
    soft.person(75, HEAD - .09)
    for k in (0, 2 * soft.n):
        soft.k[k, k] += 1e6
    out.append(f"supports of 1 MN/m instead of rigid ones: {soft.modes()[0][0]:.2f} Hz")
    soft.k[0, 0] -= 0.8e6
    soft.k[-2, -2] -= 0.8e6
    out.append(f"supports of 0.2 MN/m: {soft.modes()[0][0]:.2f} Hz")
    write_output(__file__, "h_elements", out)
    write_csv("ch53-mesh.csv", ("n", "one", "three"), [(n, max(a, 1e-6), max(b, 1e-6)) for n, a, b in rows])
    b = board(person=75)
    f, shape, _ = b.modes()
    rows = []
    for i in range(0, b.n + 1):
        rows.append((b.x[i], *(shape[2 * i, k] / abs(shape[::2, k]).max() * np.sign(shape[2, k]) for k in range(2))))
    write_csv("ch53-shapes.csv", ("x", "one", "two"), rows)


def sines(kg, terms=24):
    """Second route: deflection and shear angle as sine and cosine series, exact integrals of the energy; no elements."""
    ei, s, own, *_ = section()
    n = np.arange(1, terms + 1)
    k = n * PI / SPAN
    x = (np.arange(20000) + 0.5) * SPAN / 20000
    dens = np.full_like(x, own)
    for start, length, share in BODY:
        a = HEAD - 0.09 + start
        dens += kg * share / length * ((x >= a) & (x < a + length))
    phi = np.sin(np.outer(k, x))
    m = (phi * dens) @ phi.T * SPAN / 20000
    stiff = np.diag(SPAN / 2 * ei * k**4 / (1 + ei * k**2 / s))
    from scipy.linalg import eigh
    return math.sqrt(eigh(stiff, m, eigvals_only=True)[0]) / 2 / PI


def out_isolation():
    out = []
    for sag in (0.1e-3, 0.5e-3, 4e-3, 9.9e-3):
        f = natural(sag)
        out.append(f"feet sag {sag*1e3:5.1f} mm: f {f:5.1f} Hz, floor at 25 Hz passes {isolate(25/f, .05):.3f}, with damping 0.3 {isolate(25/f, .3):.3f}")
    limit = 1e-4 * G
    for f in (5, 10, 20, 22, 50):
        out.append(f"-80 dB(g) at {f} Hz: {limit/(2*PI*f)**2*1e6:.3f} um")
    for r in (3.0, 4.0, 5.0):
        out.append(f"ratio {r}: {isolate(r, ZETA):.3f}")
    out.append(f"1 Hz needs a sag of {G/(2*PI)**2*1e3:.0f} mm")
    write_output(__file__, "i_isolation", out)
    r = np.linspace(0.02, 4, 400)
    write_csv("ch53-isolate.csv", ("r", "low", "high"), [(a, isolate(a, .05), isolate(a, .4)) for a in r])


def out_answer(limits):
    out, table = [f"strip {STRIP/1e6:.0f} MN/m2 (vertical); worst repeat time between {REPEATS[0]*1e3:.0f} and {REPEATS[-1]*1e3:.0f} ms; per um of support"], []
    f = np.geomspace(4, 300, 260)
    curve = [worst(x) for x in f]
    write_csv("ch53-sense.csv", ("f", "d"), list(zip(f, [max(c, 1e-3) for c in curve])))
    for name, lo, hi in (("4-30 Hz", 4, 30), ("30-50 Hz", 30, 50), ("above 50 Hz", 50, 300)):
        sel = (f >= lo) & (f < hi)
        out.append(f"one oscillator, {name}: largest {max(np.array(curve)[sel]):.2f}")
    values = {}
    for kg in (15, 30, 75, 135, 250):
        scale = min(1, (kg / 75)**(1 / 3))
        line = f"{kg:3d} kg"
        for label, strip in (("supports", 0.0), ("strip", STRIP)):
            b = board(person=kg, strip=strip, scale=scale)
            fr, w = head_modes(b)
            d = worst(fr, w)
            h = passes(fr, w)
            values[kg, label] = (fr[0], d, h, b.sag().max())
            line += f" | {label}: f {fr[0]:6.2f} Hz, sag {b.sag().max()*1e3:.3f} mm, difference {d:.2f} um/um, sound path {h:.4f}"
        out.append(line)
    persons = np.r_[15, np.arange(20, 251, 10)]
    every = {}
    for label, strip in (("supports", 0.0), ("strip", STRIP)):
        every[label] = [worst(*head_modes(board(person=kg, strip=strip, scale=min(1, (kg / 75)**(1 / 3))))) for kg in persons]
    write_csv("ch53-persons.csv", ("kg", "supports", "strip"), list(zip(persons, every["supports"], every["strip"])))
    a, s = max(every["supports"]), max(every["strip"])
    fr, w = head_modes(board(person=75))
    out.append(f"75 kg on supports, repeat times twice as long, worst: {worst(fr, w, repeats=2*REPEATS):.2f}")
    out.append(f"largest over persons of 15 to 250 kg in steps of 10: supports {a:.2f}, strip {s:.2f}, ratio {a/s:.0f}")
    lim = limits["wave"]
    first = {kg: float(allowed(values[kg, "supports"][0], lim)) / values[kg, "supports"][1] for kg in (15, 30, 75, 135, 250)}
    out.append("allowed motion of the support, one excitation, limit at the board's own frequency: supports "
               + ", ".join(f"{kg} kg {v:.1f}" for kg, v in first.items()) + " um")
    out.append("the same on strips, computed board: " + ", ".join(
        f"{kg} kg {float(allowed(values[kg, 'strip'][0], lim)) / values[kg, 'strip'][1]:.0f}" for kg in (15, 30, 75, 135, 250)) + " um")
    high = f >= 45
    one = max(np.array(curve)[high])
    careful = float(min(allowed(f[high], lim) / np.array(curve)[high]))
    out.append(f"careful value, one oscillator anywhere above 45 Hz: difference {one:.2f} per um, allowed motion {careful:.0f} um; ratio to the first board {careful/min(first.values()):.1f}")
    out.append(f"several excitations without correction ({limits['one']:.2f} um): first board {limits['one']/a:.3f} um, strips {limits['one']/one:.2f} (careful) and {limits['one']/s:.1f} um (computed)")
    for z in (ZETA, 0.2, 0.3):
        d = worst(natural(3e-3), 1.0, z)
        out.append(f"head on a pad that sinks 3 mm: {natural(3e-3):.1f} Hz, damping {z:.2f}: difference {d:.1f} per um, allowed motion of the board {float(allowed(natural(3e-3), lim))/d:.0f} um")
    for kg in (75, 250):
        out.append(f"{kg} kg: stiffness times {(50/values[kg, 'supports'][0])**2:.0f} to reach 50 Hz with the same mass")
    for z in (0.02, ZETA, 0.1, 0.2):
        fr, w = head_modes(board(person=75))
        fs, ws = head_modes(board(person=75, strip=STRIP))
        out.append(f"75 kg, damping {z:.3f}: supports {worst(fr, w, z):.2f}, strip {worst(fs, ws, z):.2f}")
    for k in (12e6, 25e6, 35e6, 50e6, 100e6, 400e6):
        r = []
        for kg in (15, 75, 250):
            b = board(person=kg, strip=k, scale=min(1, (kg / 75)**(1 / 3)))
            fr, w = head_modes(b)
            h = passes(fr, w)
            r.append((fr[0], worst(fr, w), h))
        table.append((k, r))
        out.append(f"strip {k/1e6:5.0f} MN/m2: f " + " ".join(f"{v[0]:.0f}" for v in r) + " Hz; difference " + " ".join(f"{v[1]:.2f}" for v in r)
                   + "; sound path " + " ".join(f"{v[2]:.3f}" for v in r) + " (15, 75, 250 kg)")
    ei, own, _ = closed_board()
    d = Beam(SPAN, ei, 1e9, own).person(75, HEAD - 0.09)
    out.append(f"closed board, 75 kg: {worst(*head_modes(d)):.2f}")
    fr, w = head_modes(board("carbon", person=75))
    out.append(f"carbon skins, 75 kg: f {fr[0]:.1f}, {worst(fr, w):.2f}")
    fr, w = head_modes(board(person=75))
    out.append(f"75 kg on supports, repeat 143 ms: {difference(fr, w, ZETA):.2f}; twice 286 ms: {difference(fr, w, ZETA, 0.286):.2f}")
    p = 250 * H.TRUNK * G
    out.append(f"heaviest metre: {p:.0f} N/m, squeeze of the strips {p/STRIP*1e6:.0f} um")
    ei_l = SKINS["glass"][0] * PI * 0.35**3 * 8e-3
    out.append(f"liner radius 350 mm, wall 8 mm as a beam between its ends: EI {ei_l/1e6:.1f} MN m2, with 250 kg uniform and own {2*PI*.35*8e-3*1850:.0f} kg/m: "
               f"{PI/2/SPAN**2*math.sqrt(ei_l/(250/SPAN+2*PI*.35*8e-3*1850)):.0f} Hz")
    write_output(__file__, "j_answer", out)
    return values, min(first.values()), careful


def out_hold(limits):
    """Every direction of the final design."""
    ei, s, own, *_ = section()
    lim = limits["wave"]
    normal, tangent = H.rubber(H.SHEAR, 0.05, 0.025)
    out = [f"rubber: shear modulus {H.SHEAR/1e6:.2f} MPa, strip 50 x 25 mm: pressed {normal/1e6:.1f}, sheared {tangent/1e6:.1f} MN/m2; two at 45 degrees, upward or sideways {(normal+tangent)/1e6:.1f}"]
    thin = 35e6 / (4 * (1 + 2.5**2) * 5 + 5)
    n2, t2 = H.rubber(thin, 0.05, 0.010)
    old = ((45.0, 0.05, 0.010), (-45.0, 0.05, 0.010))
    out.append(f"thin soft strip 50 x 10 mm with the same upward stiffness: shear modulus {thin/1e6:.2f} MPa, pressed {n2/1e6:.1f}, sheared {t2/1e6:.1f} MN/m2")
    out.append(f"trunk: {H.TRUNK:.3f} of the mass per metre")
    skins = 2 * FACE * WIDTH**3 / 12 * SKINS["glass"][0]
    for g in (3e9, 5e9):
        side = [Beam(SPAN, skins, 5 / 6 * g * 2 * FACE * WIDTH, own).person(kg, HEAD - .09).modes()[0][0] for kg in (75, 250)]
        out.append(f"first board bending sideways, rigid supports: EI {skins/1e3:.0f} kN m2, {skins/ei:.0f} times; skin shear modulus {g/1e9:.0f} GPa: {side[0]:.0f} Hz (75 kg), {side[1]:.0f} Hz (250 kg)")
    rows, keep = [], {}
    for name, how in (("thin soft", dict(strips=old, shear=thin)), ("thick hard", {}), ("thick hard, 1.5 times stiffer", dict(factor=1.5))):
        for kg in (15, 30, 75, 135, 250):
            f, _, _ = H.modes(kg, own, **how)
            line = f"{name}, {kg} kg: " + " ".join(f"{v:.1f}" for v in f) + " Hz"
            for d, word in ((0, "sideways"), (1, "up")):
                q = H.head(kg, own, d, **how)
                big, noise = worst(*q), passes(*q)
                line += f" | {word}: difference {big:.2f}, sound path {noise:.3f}"
                keep[name, kg, word] = (f[0], big, noise)
            if not how:
                line += f" | allowed sideways {float(allowed(f[0], lim))/keep[name, kg, 'sideways'][1]:.0f} um | turning only {H.swing_by_hand(kg, own):.1f} Hz"
            out.append(line)
    for kg in np.r_[15, np.arange(20, 251, 10)]:
        rows.append((kg, H.modes(kg, own, strips=old, shear=thin)[0][0], H.modes(kg, own)[0][0], H.modes(kg, own)[0][1]))
    write_csv("ch53-swing.csv", ("kg", "thin", "thick", "up"), rows)
    first50 = [r[0] for r in rows if r[2] < 50]
    out.append(f"thick strip below 50 Hz from {first50[0] if first50 else 'never'} kg")
    for width in (0.03, 0.05):
        f = H.modes(250, own, side=width)[0][0]
        q = H.head(15, own, 0, side=width)
        out.append(f"two side strips {width*1e3:.0f} mm more: 250 kg {f:.1f} Hz, sound path sideways at 15 kg {passes(*q):.2f}")
    ea = SKINS["glass"][0] * 2 * FACE * WIDTH
    for lock in (0.0, 5e6, 12e6, LOCK, 50e6):
        out.append(f"lengthwise, lock {lock/1e6:.0f} MN/m: " + " ".join(f"{H.along(kg, own, SPAN, ea, lock):.1f}" for kg in (15, 75, 250)) + " Hz (15, 75, 250 kg)")
    w = (LOAD + own * SPAN) * G
    out.append(f"weight {w:.0f} N; pull by hand: rollers with 0.05: {0.05*w:.0f} N; lying on the strips, friction 0.3: {0.3*w*math.sqrt(2):.0f} N, {SEATED}: {SEATED*w*math.sqrt(2):.0f} N")
    side = 1.5
    for kg in (15, 75, 250):
        fr, q = head_modes(board(person=kg, strip=side * STRIP, scale=min(1, (kg / 75)**(1 / 3))))
        out.append(f"strip {side} times stiffer at 833 Hz, {kg} kg: sound path up {passes(fr, q):.3f}")
    write_output(__file__, "l_hold", out)
    return keep


def box(b, h, t):
    return (b * h**3 - (b - 2 * t) * (h - 2 * t)**3) / 12


def out_bench():
    e, length = 68.9e9, 1.0
    i = 2 * box(0.040, 0.080, 0.003)
    area = 2 * (0.040 * 0.080 - 0.034 * 0.074)
    mass, long = read("ch26", "bench_magnet_total_mass_estimate"), 0.54
    b = Beam(length, e * i, 26e9 * area / 2, area * 2700, 100).spread((length - long) / 2, long, mass)
    f = b.modes()[0][0]
    out = [f"two box beams 40x80x3 mm: I {i*1e12:.4g} mm4, EI {e*i:.0f} N m2, {area*2700:.2f} kg/m",
           f"magnet {mass:.0f} kg over {long} m: sag {b.sag().max()*1e3:.3f} mm, f {f:.1f} Hz"]
    plain = Beam(length, e * i, 26e9 * area / 2, area * 2700, 100)
    out.append(f"beams alone: f {plain.modes()[0][0]:.0f} Hz")
    for kg in (10, 20, 30, 40):
        out.append(f"{kg} kg in the middle: {-0 + plain.point(50, kg*G)[50]*1e6:.0f} um, hand {kg*G*length**3/48/e/i*1e6:.0f} um")
    ply = BIRCH[0] * 0.6 * 0.018**3 / 12
    out.append(f"plywood 18 mm, 0.6 m wide, alone: EI {ply:.0f}, sag with point load {mass*G*length**3/48/ply*1e3:.1f} mm, rule {natural(mass*G*length**3/48/ply):.1f} Hz")
    for k in (1e6, 2e6, 5e6):
        c = Beam(length, e * i, 26e9 * area / 2, area * 2700, 100, supports=False).spread((length - long) / 2, long, mass)
        c.k[0, 0] += k
        c.k[-2, -2] += k
        out.append(f"each end on {k/1e6:.0f} MN/m: sag {c.sag().max()*1e3:.2f} mm, f {c.modes()[0][0]:.1f} Hz")
    out.append(f"moved by 2 mm: sideways force on the coil in the magnet {read('ch26','bench_magnet_sideways_force_2mm'):.0f} N" if False else "")
    write_output(__file__, "k_bench", [o for o in out if o])
    return f, plain.point(50, 20 * G)[50]


def out_examples(board_):
    out = []
    ei = board_["ei"]
    out.append(f"exm walker: 80 kg in the middle, bending only {80*G*SPAN**3/48/ei*1e3:.2f} mm, stress {80*G*SPAN/4*.025/section()[5]/1e6:.2f} MPa")
    # same mass, material moved outward: a square tube against a square bar
    a = 0.02
    for wall in (0.002,):
        side = (a * a + 4 * wall**2) / (4 * wall)
        ih = (side**4 - (side - 2 * wall)**4) / 12
        out.append(f"bar {a*1e3:.0f} mm square and tube of {side*1e3:.0f} mm, wall {wall*1e3:.0f} mm, equal area: I {a**4/12*1e12:.0f} and {ih*1e12:.0f} mm4, ratio {ih/(a**4/12):.0f}")
    out.append(f"fan 29 Hz, feet that sink 3 mm: f {natural(3e-3):.2f} Hz, passes {isolate(29/natural(3e-3), .05):.3f}; starting up it crosses {natural(3e-3):.1f} Hz, gain {isolate(1, .05):.1f}")
    out.append(f"feet that sink 1 mm: f {natural(1e-3):.2f} Hz, passes {isolate(29/natural(1e-3), .05):.3f}")
    for core in (0.044, 0.094):
        e2, s2, _, h2, st, i2 = section(core=core)
        p = 2 * 135 * G
        out.append(f"end load 2 x 135 kg, 0.6 m out, core {core*1e3:.0f} mm: {p*.6*h2/i2/1e6:.1f} MPa, {(p*.6**3/3/e2 + p*.6/s2)*1e3:.1f} mm")
    out.append(f"80 mT/m and 12 ms: {RAD_PER_UM*80*12/40/20:.3f} rad/um, 0.1 rad at {0.1/(RAD_PER_UM*80*12/40/20):.2f} um, 1/delta {1/.012:.0f} Hz")
    write_output(__file__, "x_examples", out)


def main():
    b = out_board()
    mats = out_materials()
    p = out_pull()
    bolt = out_bolt()
    out_frequency()
    lim = out_phase()
    out_elements()
    out_isolation()
    values, first, careful = out_answer(lim)
    keep = out_hold(lim)
    fb, sag20 = out_bench()
    out_examples(b)

    def rec(value, unit, note, tag="computed"):
        return dict(value=value, unit=unit, note=note, tag=tag, source="companion/ch53/design.py", retrieved="2026-12-24")
    publish("ch53", {
        "clinical_table_design_load": rec(LOAD, "kg", "chosen load for the board on paper", "assumed"),
        "clinical_board_sag": rec(round(b["sag"] * 1e3, 1), "mm", "first board, two supports 1.8 m apart, 250 kg spread evenly"),
        "clinical_board_strength_ratio": rec(round(b["factor"]), "", "lowest tensile strength of the sheet (241 MPa) over the computed skin stress, 250 kg spread evenly on two supports; no other load case"),
        "clinical_board_frequency_75kg": rec(round(values[75, "supports"][0], 1), "Hz", "first board, head in the middle, person as dead mass"),
        "clinical_strip_stiffness": rec(STRIP / 1e6, "MN/m^2", "vertical and sideways stiffness per metre of the two strips under the board; turning about the tunnel axis is softer", "assumed"),
        "clinical_strip_frequency_250kg": rec(round(values[250, "strip"][0]), "Hz", "board on strips, liner rigid"),
        "clinical_strip_frequency_15kg": rec(round(values[15, "strip"][0]), "Hz", "board on strips, liner rigid"),
        "clinical_shared_shift_limit": rec(round(lim["one"], 2), "um", "0.1 rad between excitations, diffusion pair of ch 17"),
        "clinical_wave_limit": rec(round(lim["wave"]), "um", "amplitude of the difference between the two pulses, one excitation, 3/4 k-space, 2 mm voxel, at 22 Hz only; falls as 1/f"),
        "clinical_strip_swing_250kg": rec(round(keep["thick hard", 250, "sideways"][0]), "Hz", "lowest sideways and rolling frequency, strips 50 x 25 mm, rigid liner; below the 50 Hz goal"),
        "clinical_support_motion_first": rec(round(first, 1), "um", "allowed motion of the support, first board, one excitation, worst person, limit at its own frequency"),
        "clinical_support_motion_strip": rec(round(careful), "um", "the same on strips, careful value (one oscillator above 45 Hz)"),
        "clinical_iron_weight_distance": rec(round(float(p["one"]), 2), "m", "on the axis, from the centre: pull on an iron ball equals its weight"),
        "bench_stand_frequency": rec(round(fb), "Hz", "75 kg on two aluminium box beams, rigid ends"),
        "bench_stand_deflection_20kg": rec(round(sag20 * 1e6), "um", "middle of the empty beams, 20 kg in the middle"),
    })


if __name__ == "__main__":
    main()
