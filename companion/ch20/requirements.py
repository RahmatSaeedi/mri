"""Chapter 20: from what the image needs to the numbers of the magnet.

Every function is one relation of the chapter. main() writes the tables and the figure data.
Lengths in m, fields in T, frequencies in Hz, deviations in ppm.
"""
from __future__ import annotations

import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import constant, publish, read, write_csv, write_output  # noqa: E402
from ch22 import field as F  # noqa: E402
from ch22 import magnet as M  # noqa: E402

PI = math.pi
MU0 = 4e-7 * PI
GBAR = 42.577                                      # MHz/T
S_COPPER = 5.80e7                                  # S/m
BENCH, CLINICAL = 0.050, 3.0                       # T
T1_WHITE = {0.05: 0.290, 1.5: 0.650, 3.0: 0.840, 7.0: 1.150}   # s, facts file


# [start: snr]
def resistances(b0, loop=0.14, wire=2e-3, head=0.09, sigma=0.5):
    """Coil resistance (skin effect) and the resistance that the head adds, in ohm.
    One loop around a conducting sphere; B1 is taken as uniform in the sphere."""
    w = 2 * PI * GBAR * 1e6 * b0
    skin = math.sqrt(2 / (w * MU0 * S_COPPER))
    coil = loop / (wire * skin * S_COPPER)      # length / (area * S_COPPER)
    b1_per_ampere = MU0 / (2 * loop)
    body = 2 * PI / 15 * sigma * w**2 * b1_per_ampere**2 * head**5
    return coil, body


def snr(b0, coil_temperature=293.0, **kw):
    """Signal ~ B0^2; noise ~ sqrt(sum of R T). Arbitrary unit."""
    c, b = resistances(b0, **kw)
    return b0**2 / math.sqrt(c * coil_temperature + b * 310.0)
# [end: snr]


def full_coil_resistance(b0, loop=0.14, wire=2e-3, q_capacitors=1000.0):
    """Exact wire formula and tuning capacitors, as in Ch 32. No radiation: the loop is inside the RF screen of the bore."""
    f = GBAR * 1e6 * b0
    skin = math.sqrt(1 / (PI * f * MU0 * S_COPPER))
    metal = 2 * loop / (S_COPPER * wire**2) * (wire / (2 * skin) + 0.25)
    reactance = 2 * PI * f * MU0 * loop * (math.log(8 * loop / wire) - 2)
    return metal + reactance / q_capacitors


def full_snr(b0):
    return b0**2 / math.sqrt(full_coil_resistance(b0) * 293 + resistances(b0)[1] * 310)


def full_equal_noise_field():
    lo, hi = 0.05, 1.0
    for _ in range(60):
        mid = (lo + hi) / 2
        lo, hi = (mid, hi) if full_coil_resistance(mid) * 293 > resistances(mid)[1] * 310 else (lo, mid)
    return lo


def slope(b0, **kw):
    return (math.log(snr(b0 * 1.001, **kw)) - math.log(snr(b0 / 1.001, **kw))) / (2 * math.log(1.001))


def equal_noise_field(**kw):
    lo, hi = 1e-3, 10.0
    for _ in range(80):
        mid = math.sqrt(lo * hi)
        c, b = resistances(mid, **kw)
        lo, hi = (mid, hi) if c * 293 > b * 310 else (lo, mid)
    return lo


def scan_time(b0, reference=1.5, minutes=12.0, exponent=1.0):
    """Time for the same voxel and the same SNR; efficiency ~ B0^exponent / sqrt(T1)."""
    gain = (b0 / reference) ** exponent * math.sqrt(T1_WHITE[reference] / T1_WHITE[b0])
    return minutes / gain**2


def smallest_field(minutes=5.0, reference=1.5, start=12.0):
    p = math.log(T1_WHITE[3.0] / T1_WHITE[1.5]) / math.log(2)          # T1 ~ B0^p between 1.5 and 3 T
    return reference * (start / minutes) ** (1 / (2 - p))


# ---- homogeneity -----------------------------------------------------------------------------
def deviation_numbers(coils, radius, n=40):
    """Peak to peak, RMS over the surface, RMS over the volume (ppm)."""
    x, wx = np.polynomial.legendre.leggauss(n)                         # cos(theta)
    s, ws = np.polynomial.legendre.leggauss(12)
    rad = radius * (s + 1) / 2
    grid_r = (rad[:, None] * np.sqrt(1 - x**2)[None]).ravel()
    grid_z = (rad[:, None] * x[None]).ravel()
    weight = ((ws * rad**2)[:, None] * wx[None]).ravel()
    b = F.field(coils, grid_r, grid_z)[0]
    centre = F.field(coils, np.array([0.0]), np.array([0.0]))[0][0]
    e = 1e6 * (b / centre - 1)
    mean = np.average(e, weights=weight)
    pp, surface = M.deviation(coils, radius)
    return float(pp), float(surface), float(np.sqrt(np.average((e - mean) ** 2, weights=weight)))


def zonal_ratio(n):
    """Peak to peak over RMS for the single term r^n P_n: on the surface and in the volume."""
    x = np.linspace(-1, 1, 20001)
    p = np.polynomial.legendre.Legendre.basis(n)(x)
    pp = p.max() - p.min()
    return pp * math.sqrt(2 * n + 1), pp * math.sqrt(2 * n + 1) * math.sqrt((2 * n + 3) / 3)


# ---- time ------------------------------------------------------------------------------------
def ppm_per_hour(resistance, inductance):
    return 1e6 * 3600 * resistance / inductance


def ghost(phase, n=256):
    """An object of one line; every second line has the phase +phase, the others -phase.
    Returns the size of the ghost relative to the object without error."""
    k = np.arange(n)
    line = np.exp(2j * PI * k * 30 / n) * np.exp(1j * phase * (-1.0) ** k)
    return float(np.abs(np.fft.fft(line))[(30 + n // 2) % n] / n)


def ghost_sine(phase, cycles, n=256):
    k = np.arange(n)
    line = np.exp(1j * phase * np.sin(2 * PI * cycles * k / n))
    return float(np.abs(np.fft.fft(line))[cycles] / n)


def screening(coils):
    """Fraction of a uniform slow external field that reaches the centre of a closed magnet."""
    w = F.energy_from_inductance(coils)
    b = float(F.field(coils, np.array([0.0]), np.array([0.0]))[0][0])
    m = dipole_moment(coils)
    return 1 - b * m / (2 * w), m, w


def dipole_moment(coils):
    """Sum of J dz pi r^2 dr over the windings, both halves of the magnet (A m^2)."""
    return sum(2 * j * (z2 - z1) * PI * (r2**3 - r1**3) / 3 for r1, r2, z1, z2, j in coils)


def flux_of_uniform_field(coils, current):
    """Second route: flux of 1 T through all turns of the magnet, in Wb."""
    total = 0.0
    for r1, r2, z1, z2, j in coils:
        r = r1 + (np.arange(400) + 0.5) * (r2 - r1) / 400
        total += 2 * np.sum(PI * r**2) * (r2 - r1) / 400 * (z2 - z1) * j / current
    return float(total)


# ---- stray field -----------------------------------------------------------------------------
def dipole_distance(moment, field, axis=True):
    return (MU0 * moment / ((2 if axis else 4) * PI * field)) ** (1 / 3)


def floors(reach, height=2.9, centre=1.0, slab=0.3):
    """Heights of the line above the three floors of the building (m): where the zone ends above the
    LOWER floor, how far it stands below that floor's ceiling, how far it rises above the UPPER floor."""
    below_ceiling = reach - centre - slab
    return height - below_ceiling, below_ceiling, reach - (height - centre) - slab


def lift_distance(allowed, near=5.0, change=1000.0):
    """Distance (m) at which a lift that gives `change` nT at `near` m gives `allowed` nT."""
    return near * (change / allowed) ** (1 / 3)


def clinical_coils():
    return M.design()[3]


def main():
    out = []
    c, b = resistances(BENCH)
    cross = equal_noise_field()
    out.append(f"50 mT: coil {1e3*c:.1f} mohm, head {1e3*b:.2f} mohm; equal noise at {cross:.3f} T")
    out.append(f"  sigma halved: {equal_noise_field(sigma=.25):.2f} T; doubled {equal_noise_field(sigma=1.):.2f} T")
    for f in (BENCH, 0.2, 1.5, 3.0):
        out.append(f"  {f:5.2f} T: {['%.4g' % v for v in resistances(f)]} ohm, exponent {slope(f):.2f}, SNR/SNR(3T) {snr(f)/snr(3.):.5f}")
    out.append(f"  SNR ratio 3 T / 50 mT: {snr(3.)/snr(.05):.0f}; per root time {snr(3.)/snr(.05)*math.sqrt(.290/.840):.0f}")
    grid = np.geomspace(0.02, 7.0, 60)
    write_csv("ch20-snr.csv", ("b0", "snr", "coil", "body"),
              [(f, snr(f) / snr(3.0), f**2 / math.sqrt(resistances(f)[0] * 293) / snr(3.0),
                f**2 / math.sqrt(resistances(f)[1] * 310) / snr(3.0)) for f in grid])

    out.append(f"with capacitors (Q 1000): coil {full_coil_resistance(.05):.3f} and {full_coil_resistance(3.):.2f} ohm, "
               f"equal noise {full_equal_noise_field():.2f} T, ratio {full_snr(3.)/full_snr(.05):.0f}")
    clinical_pixel, bench_pixel = GBAR * 1e6 * 5e-3 * 1e-3, GBAR * 1e6 * 10e-3 * 4e-3
    out.append(f"readout pixel: {clinical_pixel:.0f} and {bench_pixel:.0f} Hz, noise ratio {math.sqrt(bench_pixel/clinical_pixel):.2f}")
    out.append("field: time for the same image (min), SAR ratio, fat-water (Hz)")
    for f in (1.5, 3.0, 7.0):
        out.append(f"  {f} T: {scan_time(f):.2f}  {(f/1.5)**2:.1f}  {3.4*GBAR*f:.0f}")
    lb, lt = np.log([1.5, 3.0, 7.0]), np.log([T1_WHITE[v] for v in (1.5, 3.0, 7.0)])
    write_csv("ch20-choice.csv", ("b0", "minutes", "sar"),
              [(f, 12 / ((f / 1.5) ** 2 * 0.650 / math.exp(np.interp(math.log(f), lb, lt))), (f / 1.5) ** 2)
               for f in np.geomspace(1.5, 7.0, 50)])
    out.append(f"  smallest field for 5 min: {smallest_field():.2f} T")

    coils = clinical_coils()
    out.append("deviation of the clinical design: diameter, p-p, RMS surface, RMS volume, ratio")
    for d in (0.20, 0.30, 0.40, 0.45, 0.50):
        pp, s, v = deviation_numbers(coils, d / 2)
        out.append(f"  {100*d:.0f} cm: {pp:8.3f} {s:7.3f} {v:7.3f} {pp/v:5.1f}")
    for n in (2, 4, 8):
        out.append(f"  single term of order {n}: p-p/RMS {zonal_ratio(n)[0]:.2f} surface, {zonal_ratio(n)[1]:.2f} volume")
    write_csv("ch20-dsv.csv", ("d", "pp", "volume"),
              [(100 * d, *np.array(deviation_numbers(coils, d / 2))[[0, 2]]) for d in np.arange(0.10, 0.5201, 0.02)])

    zz = np.linspace(0, 0.25, 51)
    e = 1e6 * (F.field(coils, np.zeros(51), zz)[0] / 3.0 - 1)
    e -= e[0]
    g = np.gradient(e, zz)
    for d in (0.10, 0.20, 0.225):
        s = float(np.interp(d, zz, g))
        hz = abs(s) * 3e-3 * 127.7
        out.append(f"  slope on the axis at {100*d:.1f} cm: {s:7.1f} ppm/m, 3 mm: {hz:.2f} Hz, sinc at 30 ms {abs(np.sinc(hz*.03)):.3f}")

    l_, w_ = read("ch22", "clinical_inductance"), read("ch22", "clinical_energy")
    r_ = 0.1e-6 / 3600 * l_
    out.append(f"0.1 ppm/h: resistance {1e9*r_:.2f} nohm; {0.1*127.7:.1f} Hz/h; one year {0.1*8766:.0f} ppm")
    out.append(f"ghost for phase 0.02 rad: {ghost(.02):.4f} (alternating) {ghost_sine(.02, 9):.4f} (sine)")
    out.append(f"  0.02 rad at TE 30 ms: {0.02/(2*PI*.03):.3f} Hz = {0.02/(2*PI*.03)/127.7*1e3:.2f} ppb")
    s0, m0, w0 = screening(scaled([c for c in coils if c[4] > 0]))
    s1, m1, w1 = screening(coils)
    out.append(f"screening: main coils alone S={s0:.3f} (m={m0:.3e}, W={w0/1e6:.2f} MJ); shielded S={s1:.3f} (m={m1:.3e}, W={w1/1e6:.2f} MJ)")

    pixel = 1 / 0.064                              # Hz per pixel along the phase direction of the echo train
    allowed, bench_allowed = 0.1 * pixel / GBAR * 1e3, 0.1 * bench_pixel / GBAR * 1e3       # nT
    near = lift_distance(allowed)
    out.append(f"bench: 0.1 pixel = {bench_allowed:.0f} nT, {lift_distance(bench_allowed):.1f} m; "
               f"1000 nT at 6 m gives {lift_distance(allowed, near=6.0):.1f} m; moment of the lift {1e-6*125/2e-7:.0f} A m2")
    own = [1e6 * float(F.field(coils, np.zeros(1), np.array([z]))[0][0]) for z in (6.0, 10.0, 15.0)]
    out.append(f"field of the magnet on its axis at 6, 10, 15 m: {abs(own[0]):.0f}, {abs(own[1]):.0f}, {abs(own[2]):.0f} uT")
    out.append(f"echo train: {pixel:.1f} Hz per pixel; 0.1 pixel = {0.1*pixel/GBAR*1e3:.0f} nT; lift beyond {near:.1f} m")
    write_csv("ch20-lift.csv", ("r", "nt"), [(r, 1000 * (5 / r) ** 3) for r in np.geomspace(5, 30, 20)])
    out.append("stray field of the clinical design (read from Ch 22)")
    lines_22 = {"0.5 mT, axis": read("ch22", "clinical_stray_axial_05mT"),
                "0.5 mT, middle plane": read("ch22", "clinical_stray_radial_05mT"),
                "0.9 mT, axis": read("ch22", "clinical_stray_axial_09mT"),
                "0.9 mT, middle plane": read("ch22", "clinical_stray_radial_09mT")}
    out += [f"  {k}: {v} m" for k, v in lines_22.items()]
    for name, reach in (("0.9", 2.558), ("0.5", 2.742)):
        lower, ceiling, upper = floors(reach)
        out.append(f"  {name} mT: ends {lower:.2f} m above the lower floor ({ceiling:.2f} m below its ceiling), rises {upper:.2f} m above the upper floor")
    angles = np.radians(np.arange(0, 361, 4))
    fold = [min(a % PI, PI - a % PI) for a in angles]
    lines = [[float(M.stray_distance(coils, a, level)) for a in fold] for level in (0.9e-3, 0.5e-3)]
    write_csv("ch20-fringe.csv", ("z9", "y9", "z5", "y5"),
              [(p * math.cos(a), p * math.sin(a), q * math.cos(a), q * math.sin(a)) for a, p, q in zip(angles, *lines)])
    out.append(f"  main coils alone: 0.9 mT at {dipole_distance(m0, .9e-3):.1f} m, 0.5 mT at {dipole_distance(m0, .5e-3):.1f} m")
    mb = 1.3 / MU0 * 75 / 7500
    out.append(f"bench, all magnets parallel: m={mb:.0f} A m2, 0.5 mT {dipole_distance(mb, .5e-3):.2f} m, 0.9 mT {dipole_distance(mb, .9e-3):.2f} m")
    write_output(__file__, "requirements", out)
    price()
    today = "2026-12-24"
    note = lambda v, u, n: {"value": v, "unit": u, "note": n, "tag": "assumed", "source": "requirement chosen in Ch 20", "retrieved": today}  # noqa: E731
    publish("ch20", {
        "clinical_required_field": note(3.0, "T", "central field asked for"),
        "clinical_required_deviation": note(10.0, "ppm", "largest peak-to-peak deviation on the 45 cm sphere"),
        "clinical_required_drift": note(0.1, "ppm/h", "largest drift of the closed magnet"),
        "clinical_patient_bore": note(0.70, "m", "diameter free for the patient"),
        "clinical_lift_distance": note(15.0, "m", "smallest distance of a lift from the centre, worst case, before the site is measured"),
        "clinical_required_deviation_40cm": note(3.4, "ppm", "largest peak-to-peak deviation on the 40 cm sphere, for fat suppression"),
        "bench_required_deviation": note(1600.0, "ppm", "largest peak-to-peak deviation on the 20 cm sphere, for a readout gradient of 10 mT/m"),
        "bench_readout_gradient": note(0.010, "T/m", "readout gradient on which both bench limits rest"),
        "bench_required_temperature_drift": note(0.3, "K", "largest change of magnet temperature between two frequency updates, for a readout gradient of 10 mT/m"),
    })


def scaled(coils):
    """The same windings with the current density that gives 3 T."""
    b = float(F.field(coils, np.array([0.0]), np.array([0.0]))[0][0])
    return [(*c[:4], c[4] * 3.0 / b) for c in coils]


def price():
    from ch20 import price as P
    r = P.table({k: {**v, "peak": True} for k, v in {**P.TEN, **P.OTHER}.items()})
    base = r["base"]
    out = ["requirement                       energy MJ, change, conductor kA km, change, peak field T"]
    for k, v in r.items():
        out.append(f"{k:32s} " + ("no solution" if v is None else
                   f"{v[0]:9.2f} {100*(v[0]/base[0]-1):+8.1f} % {v[1]:11.1f} {100*(v[1]/base[1]-1):+8.1f} % {v[2]:5.2f}"))
    out.append("")
    out.append("rises (%) in other basic designs: field, bore, length, sphere, stray, deviation")
    for name, (energy, rises) in P.sturdy().items():
        out.append(f"{name:22s} {energy:6.2f} MJ  " + "  ".join(f"{x:5.1f}" for x in rises))
    write_output(__file__, "price", out)


if __name__ == "__main__":
    main()
