"""Choice of materials: stiffness, conduction, dielectric loss, cold, creep, and the final decision."""
from __future__ import annotations

import math

import numpy as np

from bookdata import publish, read, write_csv, write_output
from ch50 import limits as lim
from ch50.pieces import MU0, four, sphere_points, span

EPS0 = 1 / (MU0 * 299792458.0**2)
G = 9.80665

# name: modulus GPa, density g/cm3, strength MPa (yield, or tensile for the composites), at room temperature
SOLIDS = {
    "aluminium 6061-T6": (68.9, 2.70, 276),
    "titanium grade 2": (103.0, 4.51, 275),
    "glass composite": (45.0, 1.95, 1730),
    "carbon composite": (67.6, 1.57, 827),
    "PEEK": (4.0, 1.30, 98),
    "PLA, data sheet": (1.86, 1.255, None),
    "PLA, after a week": (1.04, 1.255, None),
}


# [start: a]
def beam(modulus, density, length=0.5, load=98.0, sag=0.5e-3):
    """Square bar on two supports, load in the middle: side, mass and largest stress at the given sag."""
    side = (load * length**3 / (4 * modulus * sag))**0.25
    mass = density * length * side**2
    stress = load * length / 4 * (side / 2) / (side**4 / 12)
    return side, mass, stress
# [end: a]


def beam_strength(density, stress, length=0.5, load=98.0):
    """The same bar if only strength counted: side from bending stress."""
    side = (1.5 * load * length / stress)**(1 / 3)
    return side, density * length * side**2


def plate_time(width, thickness, sigma):
    """Slowest decay time of eddy currents in a long thin plate, field across it.

    0.249 from the matrix of strips in the tests; Dorsey 1995 gives 0.255 from an approximation."""
    return 0.249 * (width / 2) * thickness * MU0 * sigma


def field_behind(width, thickness, sigma, f, n=400):
    """Field at the middle of a long thin sheet over the uniform field across it, alternating at f (current uniform in depth)."""
    h, w = width / n, 2 * math.pi * f
    x = (np.arange(n) + .5) * h - width / 2
    r = np.abs(x[:, None] - x[None]) + np.eye(n) * h * math.exp(-1.5)
    kernel = -MU0 / 2 / math.pi * np.log(r) * thickness * h           # vector potential of the current densities
    j = np.linalg.solve(np.eye(n) + 1j * w * sigma * kernel, -1j * w * sigma * x.astype(complex))
    a = x + kernel @ j                                               # for a field of 1 T along the normal
    mid = np.abs(x) < width / 20                                     # mean field over the middle tenth
    k = np.nonzero(mid)[0]
    return abs((a[k[-1]] - a[k[0]]) / (x[k[-1]] - x[k[0]]))


def skin(sigma, f):
    return 1 / math.sqrt(math.pi * f * MU0 * sigma)


# [start: b]
def quality_with_former(q_empty, tuning, stray, eps, tan):
    """Quality factor of a coil whose stray capacitance `stray` (its value in air) lies in the plastic."""
    return 1 / (1 / q_empty + eps * stray / tuning * tan)
# [end: b]


DIELECTRICS = {                       # permittivity, loss tangent, state; printed plastics at 1 to 4.9 MHz
    "PLA silver, printed": (3.12, 0.0085), "PLA green, printed": (3.45, 0.0074), "PETG, printed": (4.21, 0.0236),
    "ABS, printed": (3.45, 0.0100), "FR-4, maker A, dry": (5.0, 0.025), "FR-4, maker A, 48 h at 50 C wet": (5.4, 0.045),
    "FR-4, maker B, dry": (4.8, 0.017), "PTFE": (2.04, 0.00027),
}


def teflon_contraction(t):
    c = (-2.125e3, -8.201e-1, 6.161e-2, -3.171e-4, 6.850e-7)
    return sum(a * t**k for k, a in enumerate(c)) * 1e-5


def creep_modulus(hours):
    """Printed PLA in bending at 4.8 MPa and 20 C: stretched-exponential form with exponent 0.35 fitted to the
    published ratio 1040/1860 after 170 h; only an interpolation inside that week."""
    tau = 170 / math.log(1860 / 1040)**(1 / 0.35)
    return 1860 * math.exp(-(hours / tau)**0.35)


def main():
    out = ["bar 0.5 m, 98 N in the middle, sag 0.5 mm"]
    base = beam(68.9e9, 2700)[1]
    for k, (e, rho, s) in SOLIDS.items():
        side, mass, stress = beam(e * 1e9, rho * 1e3)
        line = f"{k:<20s} side {side*1e3:5.1f} mm  mass {mass:6.3f} kg ({mass/base:4.2f})  stress {stress/1e6:5.1f} MPa"
        if s:
            line += f"  of {s}"
        out.append(line)
    for k in ("aluminium 6061-T6", "titanium grade 2", "carbon composite"):
        e, rho, s = SOLIDS[k]
        side, mass = beam_strength(rho * 1e3, s * 1e6 / 3)
        out.append(f"only strength, one third of it: {k} {side*1e3:.1f} mm, {mass:.3f} kg, sag {98*.5**3/(4*e*1e9*side**4)*1e3:.1f} mm")
    write_output(__file__, "stiffness", out)
    write_csv("ch50-solids.csv", ("rho", "e"), [(r, e) for e, r, _ in SOLIDS.values()])

    al = 1 / 3.99e-8
    out = [f"aluminium plate 200 mm x 3 mm: {plate_time(.2,.003,al)*1e3:.2f} ms; strips 20 mm {plate_time(.02,.003,al)*1e6:.0f} us; "
           f"5 mm {plate_time(.005,.003,al)*1e6:.0f} us",
           f"ramp of the bench gradient 333 us",
           f"titanium screw thread 6 mm across: {MU0/4.95e-7*.003**2/5.783*1e6:.1f} us"]
    for f in (2.128e6, 127.7e6):
        out.append(f"skin depth at {f/1e6:.1f} MHz: carbon composite along the fibres {skin(3e4,f)*1e3:.2f} mm, copper {skin(5.96e7,f)*1e6:.1f} um")
        for s in (3e4, 1.5e4):
            t = plate_time(.2, .001, s)
            out.append(f"carbon sheet 200 x 1 mm, {s:.1e} S/m: time {t*1e6:.2f} us, omega tau {2*math.pi*f*t:.1f}, "
                       f"field at its middle {field_behind(.2, .001, s, f)*100:.0f} per cent")
    write_output(__file__, "conductors", out)

    ctune = 1 / ((2 * math.pi * 2.128e6)**2 * 332e-6)
    out = [f"tuning capacitance {ctune*1e12:.1f} pF"]
    for stray in (.5e-12, 1e-12, 2e-12):
        for k, (e, t) in DIELECTRICS.items():
            q = quality_with_former(47, ctune, stray, e, t)
            out.append(f"stray {stray*1e12:.1f} pF {k:<26s} eps*tan {e*t:.4f}  Q {q:5.1f}  signal to noise {math.sqrt(q/47):.3f}")
    u, w = 1000.0, 2 * math.pi * 2.128e6
    rows = [(i, math.sqrt(quality_with_former(47, ctune, 1e-12, *DIELECTRICS[k]) / 47) * 100) for i, k in
            enumerate(("PTFE", "PLA green, printed", "PLA silver, printed", "ABS, printed", "FR-4, maker B, dry",
                       "PETG, printed", "FR-4, maker A, dry", "FR-4, maker A, 48 h at 50 C wet"))]
    write_csv("ch50-loss.csv", ("i", "s"), rows)
    out.append(f"1 pF in air, 1000 V peak: FR-4 {w*1e-12*5.0*.025*u*u/2:.3f} W, at 127.7 MHz {w*60*1e-12*5.0*.025*u*u/2:.1f} W")
    write_output(__file__, "dielectrics", out)

    out = [f"PTFE from 293 to 4 K: {teflon_contraction(4)*100:.2f} per cent",
           f"copper on glass composite, strain difference 0.33-0.25: {(0.33-0.25)*1e-2*130e9/1e6:.0f} MPa (130 GPa)",
           f"aluminium bar fixed at both ends to the composite: {(0.42-0.25)*1e-2*68.9e9/1e6:.0f} MPa",
           f"PTFE disc 60 mm in an aluminium ring: gap {60*(-teflon_contraction(4)-.0042):.2f} mm"]
    write_output(__file__, "cold", out)

    out = [f"PLA creep modulus after {h:g} h: {creep_modulus(h):.0f} MPa, sag {1860/creep_modulus(h):.2f} times" for h in (1, 10, 24, 100, 170)]
    clamp = 3 * 10 * G / 0.2 / 4
    out += [f"clamp force per screw {clamp:.0f} N, stress in M6 {clamp/20.1:.1f} MPa",
            f"PA66: strain {clamp/20.1/700*100:.1f} per cent with the 1000 h modulus, tested range 0.5",
            f"PA66 stress at 0.5 per cent {700*.005:.1f} MPa"]
    write_output(__file__, "creep", out)
    write_csv("ch50-creep.csv", ("t", "e"), [(t, creep_modulus(t) / 1000) for t in np.linspace(0, 170, 120)])

    pts = sphere_points()
    records = {}
    p_coarse = sphere_points(3000)

    def put(name, value, unit, note, tag="computed", source="companion/ch50"):
        records[name] = dict(value=value, unit=unit, note=note, tag=tag, source=source, retrieved="2026-12-24")
    put("bench_steel_screws_ppm", round(span(four(pts, .8, .2))), "ppm",
        "four M6x20 screws, head permeability 1.8, thread 1.2, peak to peak in the 20 cm sphere at 50 mT")
    put("bench_titanium_screws_ppm", round(span(four(pts, 182e-6)), 2), "ppm", "the same screws of titanium, susceptibility 182 ppm")
    put("bench_screw_share", 20, "ppm", "share of the deviation given to the four screws", "assumed", "choice of the group")
    put("bench_screw_susceptibility_limit", round(20 / span(four(pts, 1e-4)) * 1e-4, 4), "",
        "largest uniform susceptibility for that share, screws in this place")
    c = lim.corners(np.array([lim.readings()[:2].sum(axis=0), lim.readings()[2]]), np.array(lim.SCREW_LIMITS, float))
    put("bench_screw_two_readings_limit", lim.SCREW_LIMITS[0], "mg",
        f"M6x20 screw, magnet cube 20 mm away: head down plus tip down; with the next limit four screws give at most "
        f"{lim.worst(lim.slice_fields(p_coarse), c):.0f} ppm", "computed", "limits.py")
    put("bench_screw_lying_limit", lim.SCREW_LIMITS[1], "mg", "the same screw lying, thread middle above the magnet, axis 25 mm from its centre",
        "computed", "limits.py")
    put("bench_nut_two_faces_limit", lim.NUT_LIMIT, "mg", "M6 brass nut, 20 mm away, sum of the readings of its two faces",
        "computed", "limits.py")
    put("bench_screws_and_nuts_ppm_max", round(lim.total_bound(p_coarse)), "ppm",
        "upper bound for four titanium screws and four brass nuts that pass their limits", "computed", "limits.py")
    put("bench_screw_clamp_force", round(clamp), "N", "per screw: 10 kg, factor 3, friction 0.2", "computed", "assumed load, factor and friction")
    publish("ch50", records)


if __name__ == "__main__":
    main()
