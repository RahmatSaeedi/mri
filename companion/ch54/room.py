"""Chapter 54: the shielded room. Every number and every curve of the chapter.

    python companion/ch54/room.py                         # all tables and curves, one to two minutes
    python companion/ch54/room.py --field 1e-3 --freq 127.7e6 --slot 0.3 0.001 --distance 3

The second line answers for your own case: allowed field, required attenuation, one slot.
SI units. Phasors: the real quantity is Re{X exp(+i w t)}. Fields are rms values. dB of a power ratio everywhere.
"""
from __future__ import annotations

import argparse
import cmath
import math
import os
import sys

import numpy as np
from scipy.special import ellipe, ellipk, jnp_zeros, jv

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import constant, publish, read, write_csv, write_output  # noqa: E402

PI = math.pi
MU0, C0, KB = constant("vacuum_permeability"), constant("speed_of_light"), constant("boltzmann")
Z0 = MU0 * C0
EPS0 = 1 / (Z0 * C0)
F_BENCH, F_CLIN = read("ch11", "larmor_frequency_bench"), read("ch11", "larmor_frequency_clinical")
COPPER, ALU = 58.0e6, 35.0e6
SEEN = 0.1                       # A-1080: line power over noise power of ONE pixel: 5 % more noise in its column
MATRIX = 256
ROOM = (7.0, 7.0, 2.9)           # m; length and height from chapter 20, width from the plate of chapter 28
FIELD = 3.5e-3                   # V/m rms: 10 W at 5 km in free sight (A-1081)
PIPE = (0.05, 0.30)              # m, diameter and length of the pipe in the wall (A-1082)
WIRE = 2e-3                      # m, radius of the lead (A-1082)
BORE = ((0.65, 0.70), 0.9)       # m, shield in the bore, end of the cryostat to the centre (A-1086)
WATER = {"pure": (80, 5e-6), "tap": (78, 0.05), "salt": (75, 1.5)}   # relative permittivity, S/m (A-1087)


def db(ratio):
    return 20 * math.log10(ratio)


# ---------------------------------------------------------------- what the receiver allows
# [start: need]
def allowed_field(freq, area, r_coil, noise_dbm, band, matrix=MATRIX, seen=SEEN):
    """Largest rms field (V/m) at the coil; line power = seen x noise of one pixel."""
    noise = 10 ** (noise_dbm / 10) * 1e-3 / matrix     # W, one pixel
    emf = math.sqrt(4 * r_coil * seen * noise)         # V rms, P = emf^2 / 4R
    return emf * C0 / (2 * PI * freq * area)           # emf = w (E / c) A


def free_field(power, distance):
    """rms field of a sender in free sight, gain 1: E = sqrt(30 P) / d."""
    return math.sqrt(30 * power) / distance
# [end: need]


def itu_field(freq, band, c, d):
    """Man-made noise of ITU-R P.372-9: median field (V/m rms) in `band`, short monopole over ground."""
    fa = c - d * math.log10(freq / 1e6)
    return 1e-6 * 10 ** ((fa + 20 * math.log10(freq / 1e6) + 10 * math.log10(band) - 95.5) / 20)


# ---------------------------------------------------------------- a closed sheet
def skin_depth(freq, sigma=COPPER):
    return 1 / math.sqrt(PI * freq * MU0 * sigma)


# [start: sheet]
def sheet_loss(freq, t, sigma=COPPER):
    """Attenuation in dB of an endless closed sheet for a plane wave: exact."""
    k = (1 + 1j) / skin_depth(freq, sigma)
    eta = k / sigma
    if (k * t).real > 300:                                  # cosh would overflow
        return db(abs((eta / Z0 + Z0 / eta) / 2 + 1) / 2) + db(math.e) * (k * t).real
    return db(abs(cmath.cosh(k * t) + (eta / Z0 + Z0 / eta) / 2 * cmath.sinh(k * t)))
# [end: sheet]


def closed_ball(freq, radius, t, sigma=COPPER):
    """Uniform slowly changing field inside a closed thin ball over the field outside."""
    return 1 / abs(1 + 2j * PI * freq * MU0 * sigma * radius * t / 3)


# ---------------------------------------------------------------- holes: static polarizability
def alpha_ellipse(length, width):
    """Magnetic polarizability (m^3) of an elliptic hole, field along `length`: dipole seen inside = 2 alpha H."""
    a, b = length / 2, width / 2
    if a == b:
        return 4 * a**3 / 3
    m = 1 - (b / a) ** 2
    return PI * a**3 * m / (3 * (ellipk(m) - ellipe(m)))


def _corner(x, y):
    r = np.hypot(x, y)
    with np.errstate(divide="ignore", invalid="ignore"):
        out = np.where(np.abs(x) > 1e-15, x * np.arcsinh(y / np.abs(x)), 0) + np.where(np.abs(y) > 1e-15, y * np.arcsinh(x / np.abs(y)), 0)
    return np.where(r == 0, 0, out)


def patch_potential(px, py, cells):
    """Integral of 1/r over rectangles (x1, x2, y1, y2), at points of the plane."""
    x1, x2, y1, y2 = (cells[:, i][None, :] for i in range(4))
    px, py = px[:, None], py[:, None]
    return _corner(x2 - px, y2 - py) - _corner(x1 - px, y2 - py) - _corner(x2 - px, y1 - py) + _corner(x1 - px, y1 - py)


def cells_of(holes, nx, ny):
    """Cells of rectangular holes (xc, yc, lx, ly), finer towards the edges."""
    out = []
    for xc, yc, lx, ly in holes:
        gx = xc - lx / 2 * np.cos(np.linspace(0, PI, nx + 1))
        gy = yc - ly / 2 * np.cos(np.linspace(0, PI, ny + 1))
        out += [(gx[i], gx[i + 1], gy[j], gy[j + 1]) for i in range(nx) for j in range(ny)]
    return np.array(out)


def holes_static(holes, nx, ny):
    """Holes in a thin ideal wall, unit field along x outside. Returns cells, normal field, polarizability.

    By symmetry the potential in every hole is half of the outer one: phi = x / 2 + a constant of the hole
    that lets no net flux through (no hole leads anywhere).
    """
    cells = cells_of(holes, nx, ny)
    cx, cy = (cells[:, 0] + cells[:, 1]) / 2, (cells[:, 2] + cells[:, 3]) / 2
    area = (cells[:, 1] - cells[:, 0]) * (cells[:, 3] - cells[:, 2])
    n, h = len(cx), len(holes)
    own = np.kron(np.eye(h), np.ones((nx * ny, 1)))         # which cell belongs to which hole
    m = np.block([[patch_potential(cx, cy, cells) / (2 * PI), own], [own.T * area, np.zeros((h, h))]])
    s = np.linalg.solve(m, np.concatenate([cx / 2, np.zeros(h)]))
    return cells, s[:n], float(np.sum(s[:n] * area * cx))


def slot_loss_static(alpha, freq, r):
    """Attenuation at distance r straight behind a small hole, against the plane wave without wall."""
    k = 2 * PI * freq / C0
    return -db(alpha / PI * abs(1 / r**3 + 1j * k / r**2 - k * k / r))


# ---------------------------------------------------------------- thin straight wires
# [start: wire]
class Wire:
    """Straight thin wire: sinusoidal pieces, Galerkin. Current, impedance and exact fields of the pieces."""

    def __init__(self, length, radius, freq, pieces=40):
        n = 2 * (pieces // 2) + 1                           # odd: one node in the middle
        self.k, self.d = 2 * PI * freq / C0, length / (n + 1)
        self.z = (np.arange(n) - n // 2) * self.d
        self.mid = n // 2
        u, w = np.polynomial.legendre.leggauss(16)
        t = np.concatenate([(u - 1) / 2, (u + 1) / 2]) * self.d
        self.shape = np.sin(self.k * (self.d - np.abs(t))) / math.sin(self.k * self.d)
        self.weight = np.concatenate([w, w]) * self.d / 2
        lag = np.array([-np.sum(self.weight * self.shape * self._ez(radius, t + m * self.d)) for m in range(n)])
        self.Z = lag[np.abs(np.arange(n)[:, None] - np.arange(n)[None, :])]

    def _ez(self, rho, s):
        """Field along the wire of one piece with unit current in its middle, s from that middle."""
        r = [np.sqrt(rho**2 + (s - q) ** 2) for q in (-self.d, 0.0, self.d)]
        g = [np.exp(-1j * self.k * q) / q for q in r]
        return -1j * Z0 / (4 * PI) / math.sin(self.k * self.d) * (g[0] + g[2] - 2 * math.cos(self.k * self.d) * g[1])

    def driven(self):
        """Current for 1 V in the middle."""
        v = np.zeros(len(self.z), complex)
        v[self.mid] = 1
        return np.linalg.solve(self.Z, v)

    def in_field(self):
        """Current in a uniform field of 1 V/m along the wire, ends free."""
        return np.linalg.solve(self.Z, np.full(len(self.z), np.sum(self.weight * self.shape), complex))

    def ez(self, current, rho, z):
        return complex(np.sum(current * self._ez(rho, z - self.z)))

    def h(self, current, rho, z):
        """Magnetic field around the wire."""
        g = [np.exp(-1j * self.k * np.sqrt(rho**2 + (z - self.z - q) ** 2)) for q in (-self.d, 0.0, self.d)]
        s = g[0] + g[2] - 2 * math.cos(self.k * self.d) * g[1]
        return complex(np.sum(current * s) * 1j / (4 * PI * rho * math.sin(self.k * self.d)))
# [end: wire]


def slot_loss(length, width, freq, r):
    """Slot of any length by Babinet: the slot acts as a strip of the same size, the strip as a wire of w/4."""
    w = Wire(length, width / 4, freq, pieces=min(60, max(10, int(length / width / 2))))
    return -db(abs(w.ez(w.in_field(), r, 0.0)))


# ---------------------------------------------------------------- pipes, filters, wire through the wall
def cutoff(diameter, eps=1.0):
    return jnp_zeros(1, 1)[0] * C0 / (PI * diameter * math.sqrt(eps))


def pipe_loss(diameter, length, freq, eps=1.0):
    """Attenuation of the slowest-dying wave in a round pipe, below its cutoff."""
    fc = cutoff(diameter, eps)
    if freq >= fc:
        return 0.0
    return db(math.e) * 2 * PI * fc * math.sqrt(eps) / C0 * math.sqrt(1 - (freq / fc) ** 2) * length


def wet(eps, sigma, freq):
    """Complex relative permittivity of water that conducts."""
    return eps - 1j * sigma / (2 * PI * freq * EPS0)


def filled_pipe_loss(diameter, length, freq, eps, sigma):
    """Metal pipe full of water: the slowest-dying wave, with the loss of the water."""
    kc, k = 2 * jnp_zeros(1, 1)[0] / diameter, 2 * PI * freq / C0
    return db(math.e) * cmath.sqrt(kc**2 - k * k * wet(eps, sigma, freq)).real * length


def hose_loss(diameter, hose, length, freq, eps, sigma):
    """Water of diameter `hose` in the axis of an air pipe: a coaxial line with the inner impedance of the water."""
    w, a, ec = 2 * PI * freq, hose / 2, wet(eps, sigma, freq)
    kw, ln = w / C0 * cmath.sqrt(ec), math.log(diameter / hose)
    zi = -1j * Z0 / cmath.sqrt(ec) * jv(0, kw * a) / jv(1, kw * a) / (2 * PI * a)
    zi = zi if zi.real > 0 else -zi
    gamma = cmath.sqrt((zi + 1j * w * MU0 * ln / (2 * PI)) * 1j * w * 2 * PI * EPS0 / ln)
    return db(math.e) * abs(gamma.real) * length


def line_columns(over_noise_db, offset, matrix=MATRIX):
    """Columns in which the wings of a line exceed the noise of one pixel; `offset` in columns from the centre."""
    q = np.arange(matrix) - matrix // 2 - offset
    s = np.sin(PI * q / matrix)
    part = np.where(np.abs(s) < 1e-12, 1.0, np.sin(PI * q) / np.where(s == 0, 1, matrix * s))
    return int(np.sum(np.abs(part) * 10 ** (over_noise_db / 20) > 1))


def tube_estimate(freq, field, length=0.5, radius=0.05, coil=(0.075, 0.15, 57), tunnel=(0.15, 0.30)):
    """Tube of salt water, half of it outside: voltage it brings into a coil with one end on the box.

    Three capacitances, each from a textbook formula: outer half to the surroundings, tube to tunnel, tube to coil.
    Only an order of magnitude. Returns the effective length in m (coil voltage over field) and the voltage.
    """
    w = 2 * PI * freq
    c_out = 2 * PI * EPS0 * length / (math.log(2 * length / radius) - 1)
    c_tun = 2 * PI * EPS0 * tunnel[1] / math.log(tunnel[0] / radius)
    c_coil = 2 * PI * EPS0 * coil[1] / math.log(coil[0] / radius)
    tube = length / 2 * c_out / (c_out + c_tun + c_coil)              # tube voltage over field, m
    ind = MU0 * coil[2] ** 2 * PI * coil[0] ** 2 / (coil[1] + 0.9 * coil[0])   # Wheeler
    eff = tube * w * c_coil * w * ind / 2                              # current enters all along the coil: half
    return eff, eff * field


def series(z):
    return np.array([[1, z], [0, 1]], complex)


def shunt(z):
    return np.array([[1, 0], [1 / z, 1]], complex)


def line(zc, length, freq):
    b = 2 * PI * freq / C0 * length
    return np.array([[math.cos(b), 1j * zc * math.sin(b)], [1j * math.sin(b) / zc, math.cos(b)]], complex)


def capacitor(c, lead, freq, esr=0.05):
    """Capacitor to the wall through `lead` henry of connection."""
    w = 2 * PI * freq
    return esr + 1j * w * lead + 1 / (1j * w * c)


def insertion_loss(chain, zs=50.0, zl=50.0):
    a, b, c, d = np.asarray(chain).ravel()
    return db(abs(a * zl + b + c * zs * zl + d * zs) / abs(zs + zl))


def coax(d_out, r_in):
    return Z0 / (2 * PI) * math.log(d_out / 2 / r_in)


def through_wall(l_out, l_in, freq, chain, rho, y, radius=WIRE):
    """Wire from outside to inside. Returns base current per V/m and the field at the coil over that of the free wave.

    Outside: wave along the wall, electric field along the wire. Each side with its image in the wall is one
    straight wire of double length. `rho` from the wire, `y` from the wall. No echoes from the other walls.
    """
    out, ins = Wire(2 * l_out, radius, freq), Wire(2 * l_in, radius, freq)
    i_free, i_out = out.in_field(), out.driven()
    z_out = 1 / i_out[out.mid] / 2                          # wire over the wall: half of the double wire
    v = i_free[out.mid] / i_out[out.mid] / 2                # open voltage at the wall for 1 V/m
    i_in = ins.driven()
    z_in = 1 / i_in[ins.mid] / 2
    a, b, c, d = np.asarray(chain).ravel()
    base = v / (a * z_in + b + c * z_out * z_in + d * z_out)
    h = ins.h(i_in / i_in[ins.mid] * base, rho, y)
    return abs(base), abs(h) * Z0


# ---------------------------------------------------------------- the room as a box
def box_modes(size, fmax):
    a, b, c = size
    n = [int(2 * fmax * q / C0) + 1 for q in size]
    out = []
    for m in range(n[0] + 1):
        for p in range(n[1] + 1):
            for q in range(n[2] + 1):
                zeros = (m == 0) + (p == 0) + (q == 0)
                if zeros > 1:
                    continue
                f = C0 / 2 * math.sqrt((m / a) ** 2 + (p / b) ** 2 + (q / c) ** 2)
                if f <= fmax:
                    out += [f] * (1 if zeros else 2)
    return np.sort(out)


def many_waves_spread(low=0.05, high=0.95):
    """One component of the field of many random waves: power has an exponential law. Two points in dB of the mean."""
    return 10 * math.log10(-math.log(1 - low)), 10 * math.log10(-math.log(1 - high))


# ---------------------------------------------------------------- subtraction with a second receiver
def cancel(noise_over, ref_over, refs, sources, rng, n=20000):
    """Noise left (rms, coil noise = 1) after the best constant weights.

    noise_over: rms interference of each source in the coil; ref_over: rms in a reference, own noise = 1.
    """
    s = (rng.normal(size=(sources, n)) + 1j * rng.normal(size=(sources, n))) / math.sqrt(2)
    g = np.exp(2j * PI * rng.random(sources))
    m = np.exp(2j * PI * rng.random((refs, sources)))
    white = lambda q: (rng.normal(size=(q, n)) + 1j * rng.normal(size=(q, n))) / math.sqrt(2)  # noqa: E731
    x = noise_over / math.sqrt(sources) * g @ s + white(1)[0]
    r = ref_over / math.sqrt(sources) * m @ s + white(refs)
    h = n // 2                                              # weights from the first half, used on the second
    w = np.linalg.lstsq(r[:, :h].T, x[:h], rcond=None)[0]
    return float(np.sqrt(np.mean(np.abs(x[h:] - w @ r[:, h:]) ** 2)))


def mix_oxygen(litres, volume, expansion=750.0):
    """Oxygen in % after `litres` of liquid helium became gas of 20 C, fully mixed, the mixture pushed out."""
    return 20.9 * math.exp(-litres * 1e-3 * expansion / volume)


def grid_loss(spacing, strip, freq, layers=1, gap=0.05, exact=False):
    """Net of flat wires of width `strip`, holes much smaller than the wave; one or two layers."""
    x = 1j * Z0 * spacing * freq / C0 * math.log(1 / math.sin(PI * strip / 2 / spacing) if exact else 2 * spacing / (PI * strip))
    chain = shunt(x)
    for _ in range(layers - 1):
        chain = chain @ line(Z0, gap, freq) @ shunt(x)
    return insertion_loss(chain, Z0, Z0)


def seam(total, step, width):
    """Seam closed only at contacts `step` apart: sum of the holes in between, all in step (unfavourable)."""
    return total / step * alpha_ellipse(step, width)


def quasi_static_lines(alpha_holes, n=181, half=(0.09, 0.075)):
    """Lines of the current on both faces of the wall = level lines of the potential."""
    cells, s, _ = holes_static(*alpha_holes)
    x, y = np.linspace(-half[0], half[0], n), np.linspace(-half[1], half[1], n)
    gx, gy = np.meshgrid(x, y)
    inner = np.concatenate([patch_potential(gx.ravel()[i:i + 4000], gy.ravel()[i:i + 4000], cells) @ s
                            for i in range(0, gx.size, 4000)]).reshape(gx.shape) / (2 * PI)
    return x, y, gx - inner, inner


def contour_rows(x, y, z, levels, step=1):
    """Level lines as rows (x cm, y cm), broken by nan."""
    import contourpy
    g, rows = contourpy.contour_generator(x, y, z), []
    for q in levels:
        for part in g.lines(q):
            if len(part) > 4:
                keep = part[::step] if np.allclose(part[-1], part[::step][-1]) else np.vstack([part[::step], part[-1]])
                rows += [(a * 100, b * 100) for a, b in keep] + [(float("nan"), float("nan"))]
    return rows


def rec(value, unit, note, tag="computed", source="companion/ch54/room.py"):
    return {"value": value, "unit": unit, "note": note, "tag": tag, "source": source, "retrieved": "2026-12-24"}


SLOT = [(0, 0, 0.1, 0.005)]
HOLES = [(x * 0.02 - 0.04, y * 0.02 - 0.03, 0.005, 0.005) for x in range(5) for y in range(4)]


def clinical_loop():
    """Loop of chapter 32 beside its load: area and resistance."""
    return PI * 0.05**2, read("ch32", "load_resistance_clinical") + read("ch32", "loop_resistance_thick_clinical")


def bench_coil():
    """Solenoid of chapter 33: turns times area, resistance."""
    sys.path.insert(0, os.path.join(os.path.dirname(HERE), "ch33"))
    from transmit import solenoid
    return 57 * PI * 0.075**2, solenoid(0.15, 0.15, 57, F_BENCH, 47)[2]


def main():
    say, hand = [], {}
    out = lambda name: (write_output(__file__, name, list(say)), say.clear())  # noqa: E731
    add = say.append
    area, r = clinical_loop()
    n_clin, n_bench = read("ch36", "clinical_noise"), read("ch36", "bench_noise")
    b_clin, b_bench = read("ch36", "clinical_image_bandwidth"), read("ch36", "bench_image_bandwidth")
    lam = C0 / F_CLIN

    # a ------------------------------------------------------------ need
    ok = allowed_field(F_CLIN, area, r, n_clin, b_clin)
    pix = n_clin - 10 * math.log10(MATRIX)
    add(f"loop: area {area * 1e4:.1f} cm2, R {r:.2f} ohm; wavelength {lam:.3f} m; emf {2 * PI * area / lam * 1e3:.1f} mV per V/m")
    add(f"noise {n_clin} dBm in {b_clin / 1e3:.0f} kHz; one pixel ({b_clin / MATRIX:.0f} Hz) {pix:.1f} dBm; line allowed {pix + 10 * math.log10(SEEN):.1f} dBm")
    p_ok = 10 ** ((pix - 10) / 10) * 1e-3
    add(f"allowed: {p_ok:.2e} W, emf {math.sqrt(4 * r * p_ok) * 1e9:.2f} nV, field {ok * 1e6:.3f} uV/m rms")
    for p, d in ((10, 50e3), (10, 5e3), (55, 5e3), (55, 1e3)):
        e = free_field(p, d)
        add(f"sender {p} W at {d / 1e3:.0f} km: {e * 1e3:.2f} mV/m, needs {db(e / ok):.1f} dB")
    need = db(FIELD / ok)
    city = itu_field(F_CLIN, b_clin, 76.8, 27.7)
    even = allowed_field(F_CLIN, area, r, n_clin, b_clin, matrix=1, seen=1)
    add(f"noise of a city (ITU, median) in {b_clin / 1e3:.0f} kHz: {city * 1e6:.1f} uV/m; equal to coil noise at {even * 1e6:.1f} uV/m")
    add(f"city needs {db(city / even) + 10:.1f} dB for 5 % more noise; steady line {need:.1f} dB")
    for name, kw in (("matrix 512", dict(matrix=512)), ("1 % instead of 5 %", dict(seen=0.02)), ("all rows in step", dict(seen=SEEN / MATRIX))):
        add(f"  {name}: allowed {allowed_field(F_CLIN, area, r, n_clin, b_clin, **kw) * 1e6:.3f} uV/m, needs {db(FIELD / allowed_field(F_CLIN, area, r, n_clin, b_clin, **kw)):.1f} dB")
    hand["clinical_allowed_field"] = rec(round(ok * 1e6, 3), "uV/m", "rms field of a steady wave at the coil whose line adds 5 % to the noise of its column; loop of chapter 32, 200 kHz, 256 pixels")
    hand["clinical_required_attenuation"] = rec(round(need, 1), "dB", "for 3.5 mV/m rms outside (10 W at 5 km in free sight)")
    out("a_need")

    # b ------------------------------------------------------------ sheet
    for f in (F_CLIN, F_BENCH):
        add(f"{f / 1e6:.3f} MHz: skin depth copper {skin_depth(f) * 1e6:.2f} um, aluminium {skin_depth(f, ALU) * 1e6:.1f} um")
        for t in (1e-6, 5e-6, 1e-5, 3.5e-5, 1e-4, 5e-4):
            add(f"  copper {t * 1e6:5.0f} um: {sheet_loss(f, t):6.1f} dB; thin-sheet rule {db(1 + Z0 * COPPER * t / 2):.1f} dB")
    lo, hi = 1e-7, 1e-4
    while hi / lo > 1.0001:
        mid = math.sqrt(lo * hi)
        lo, hi = (mid, hi) if sheet_loss(F_CLIN, mid) < need else (lo, mid)
    add(f"copper needed for {need:.1f} dB: {hi * 1e6:.2f} um; 0.1 mm is {1e-4 / hi:.0f} times thicker")
    t = np.geomspace(1e-6, 1e-3, 61)
    write_csv("ch54-sheet.csv", ("um", "clinical", "bench"), [(q * 1e6, min(sheet_loss(F_CLIN, q), 999), sheet_loss(F_BENCH, q)) for q in t])
    for f in (0.0, 0.1, 10.0, 50.0, 1e3, 1e4):
        add(f"closed copper ball, 3 m radius, 0.1 mm: field inside / outside at {f:g} Hz: {closed_ball(f, 3.0, 1e-4):.4f}")
    add(f"earth wire, 3 m, radius 1 mm: about {MU0 * 3 / (2 * PI) * (math.log(2 * 3 / 1e-3) - 1) * 1e6:.1f} uH, {2 * PI * F_CLIN * MU0 * 3 / (2 * PI) * (math.log(6e3) - 1):.0f} ohm at 127.7 MHz; quarter wave {lam / 4:.2f} m")
    out("b_sheet")

    # c ------------------------------------------------------------ slot
    for l, w in ((0.05, 0.001), (0.1, 0.001), (0.2, 0.001), (0.3, 0.001), (0.5, 0.001), (1.0, 0.001), (lam / 2 * 0.97, 0.001)):
        al = alpha_ellipse(l, w)
        add(f"slot {l * 100:5.0f} cm x {w * 1e3:.0f} mm: alpha {al * 1e6:9.3g} cm3; at 3 m small-hole {slot_loss_static(al, F_CLIN, 3):.1f} dB, full {slot_loss(l, w, F_CLIN, 3):.1f} dB")
    for w in (0.0001, 0.001, 0.005):
        add(f"slot 10 cm x {w * 1e3:g} mm: at 3 m {slot_loss_static(alpha_ellipse(0.1, w), F_CLIN, 3):.1f} dB (ellipse)")
    _, _, a_slot = holes_static(SLOT, 100, 14)
    _, _, a_holes = holes_static(HOLES, 10, 10)
    _, _, a_one = holes_static(HOLES[:1], 10, 10)
    add(f"rectangle 100 x 5 mm: alpha {a_slot * 1e6:.1f} cm3 (ellipse {alpha_ellipse(0.1, 0.005) * 1e6:.1f}); at 3 m {slot_loss_static(a_slot, F_CLIN, 3):.1f} dB")
    add(f"20 squares of 5 mm, same open area 5 cm2: alpha {a_holes * 1e6:.3f} cm3 (20 alone: {20 * a_one * 1e6:.3f}); at 3 m {slot_loss_static(a_holes, F_CLIN, 3):.1f} dB")
    add(f"ratio {a_slot / a_holes:.0f}, {db(a_slot / a_holes):.1f} dB")
    hand["slot_over_holes_field"] = rec(round(a_slot / a_holes), "", "field behind a slot 100 x 5 mm over that behind 20 squares of 5 mm, same open area")
    lengths = np.geomspace(0.02, 2.0, 70)
    write_csv("ch54-slot.csv", ("cm", "full", "small"), [(q * 100, slot_loss(q, 1e-3, F_CLIN, 3), slot_loss_static(alpha_ellipse(q, 1e-3), F_CLIN, 3)) for q in lengths])
    x, y, o, i = quasi_static_lines((SLOT, 60, 8))
    levels = (np.arange(-9, 9) + 0.5) * 0.01                # each line carries 1 cm times the field
    write_csv("ch54-slot-out.csv", ("x", "y"), contour_rows(x, y, o, levels, 3))
    write_csv("ch54-slot-in.csv", ("x", "y"), contour_rows(x, y, i, (np.arange(-5, 5) + 0.5) * 0.005, 3))
    top = i.max()
    x, y, o, i = quasi_static_lines((HOLES, 5, 5), n=241)
    write_csv("ch54-holes-out.csv", ("x", "y"), contour_rows(x, y, o, levels, 3))
    write_csv("ch54-holes-in.csv", ("x", "y"), contour_rows(x, y, i, (np.arange(-5, 5) + 0.5) * 0.005, 3) or [(float("nan"),) * 2])
    add(f"current on the inner face, in units of field x cm: slot {top * 100:.2f} on each side (rule length/4 = 2.50), holes {i.max() * 100:.3f}")
    add("square hole of side 1, polarizability with finer cells: " + ", ".join(f"{holes_static([(0, 0, 1, 1)], n, n)[2]:.4f}" for n in (10, 20, 40)))
    out("c_slot")

    # d ------------------------------------------------------------ door and window
    for s in (0.01, 0.02, 0.05, 0.1):
        add(f"seam 2 m, gap 1 mm, contacts every {s * 100:.0f} cm: {slot_loss_static(seam(2.0, s, 1e-3), F_CLIN, 3):.1f} dB at 3 m")
    base = seam(2.0, 0.01, 1e-3)
    add(f"  contacts every 1 cm, one missing: {slot_loss_static(base + alpha_ellipse(0.02, 1e-3), F_CLIN, 3):.1f} dB; 10 cm missing: {slot_loss_static(base + alpha_ellipse(0.1, 1e-3), F_CLIN, 3):.1f} dB; 30 cm missing: {slot_loss(0.3, 1e-3, F_CLIN, 3):.1f} dB")
    add(f"  strip under the door missing, 1 m: {slot_loss(1.0, 1e-3, F_CLIN, 3):.1f} dB with 1 mm, {slot_loss(1.0, 5e-3, F_CLIN, 3):.1f} dB with 5 mm")
    for sp, st in ((2e-3, 5e-4), (0.5e-3, 1.25e-4), (2e-2, 5e-3)):
        add(f"net {sp * 1e3:g} mm, wires {st * 1e3:g} mm: one layer {grid_loss(sp, st, F_CLIN):.1f} dB, two layers 5 cm apart {grid_loss(sp, st, F_CLIN, 2):.1f} dB")
    add(f"net 2 mm, wires 0.5 mm, logarithm not simplified: {grid_loss(2e-3, 5e-4, F_CLIN, exact=True):.1f} dB")
    out("d_door")

    # e ------------------------------------------------------------ pipe
    d, length = PIPE
    add(f"per length of one diameter: {db(math.e) * 2 * jnp_zeros(1, 1)[0]:.1f} dB far below cutoff")
    for q, u in (PIPE, (0.05, 0.05), (0.10, 0.30), (0.15, 0.30), (0.15, 0.5)):
        add(f"pipe {q * 100:.0f} cm x {u * 100:.0f} cm: cutoff {cutoff(q) / 1e9:.2f} GHz, {pipe_loss(q, u, F_CLIN):.0f} dB")
    add(f"length for 100 dB: {100 / pipe_loss(d, 1, F_CLIN) * 100:.1f} cm at 5 cm, {100 / pipe_loss(0.15, 1, F_CLIN) * 100:.1f} cm at 15 cm")
    add(f"filled with pure water (eps 80): cutoff {cutoff(0.05, 80) / 1e6:.0f} MHz at 5 cm, {cutoff(0.15, 80) / 1e6:.0f} MHz at 15 cm")
    for name, (eps, sig) in WATER.items():
        add(f"{name} water, {eps}, {sig:g} S/m: metal pipe full of it, 5 x 30 cm {filled_pipe_loss(d, length, F_CLIN, eps, sig):.0f} dB, 15 x 30 cm {filled_pipe_loss(0.15, 0.3, F_CLIN, eps, sig):.0f} dB")
        add("  plastic hose in the empty pipe of 5 x 30 cm: " + ", ".join(f"{q * 1e3:.0f} mm inside {hose_loss(d, q, length, F_CLIN, eps, sig):.0f} dB" for q in (0.008, 0.012, 0.02)))
    add("hose of salt water in a pipe of 8 x 25 cm: " + ", ".join(f"{q * 1e3:.0f} mm {hose_loss(0.08, q, 0.25, F_CLIN, *WATER['salt']):.0f} dB" for q in (0.01, 0.02)))
    zc = coax(d, WIRE)
    add(f"with a wire of radius 2 mm in the axis: coaxial line of {zc:.0f} ohm, no cutoff, loss 0 dB")
    out("e_pipe")

    # f ------------------------------------------------------------ the room as a box, and its test
    modes = box_modes(ROOM, F_CLIN + 5e6)
    vol = ROOM[0] * ROOM[1] * ROOM[2]
    add(f"room {ROOM[0]} x {ROOM[1]} x {ROOM[2]} m, {vol:.0f} m3: lowest mode {modes[0] / 1e6:.1f} MHz; modes below 127.7 MHz: {np.sum(modes < F_CLIN)}; between 122.7 and 132.7: {np.sum(modes > F_CLIN - 5e6)}")
    small = box_modes((1.0, 1.0, 1.0), 300e6)
    add(f"box of 1 m: lowest mode {small[0] / 1e6:.0f} MHz")
    lo5, hi5 = many_waves_spread()
    add(f"many echoes: 5 % of places below {lo5:.1f} dB, 5 % above {hi5:+.1f} dB of the mean power")
    friis = 10 * math.log10((1.64 * lam / (4 * PI * 2)) ** 2)
    add(f"two half-wave dipoles 2 m apart, free: {friis:.1f} dB")
    for band in (1e3, 1e5):
        floor = -174 + 10 * math.log10(band) + 15
        add(f"sender 10 dBm: reference {10 + friis:.1f} dBm, behind 100 dB {friis - 90:.1f} dBm; noise of the analyser in {band / 1e3:.0f} kHz {floor:.0f} dBm; largest measurable {10 + friis - floor - 6:.0f} dB with 6 dB distance")
    out("f_room")

    # g ------------------------------------------------------------ the answer
    pipe = line(zc, length, F_CLIN)
    cases = {
        "nothing at the wall": np.eye(2),
        "through the pipe": pipe,
        "earth lead of 5 cm to the wall": pipe @ shunt(0.05 + 2j * PI * F_CLIN * 50e-9),
        "1 nF, lead of 5 cm": pipe @ shunt(capacitor(1e-9, 50e-9, F_CLIN)),
        "1 nF, all around the wire": pipe @ shunt(capacitor(1e-9, 0.1e-9, F_CLIN)),
        "1 nF, 1 uH, 1 nF": pipe @ shunt(capacitor(1e-9, 0.1e-9, F_CLIN)) @ series(5 + 2j * PI * F_CLIN * 1e-6) @ shunt(capacitor(1e-9, 0.1e-9, F_CLIN)),
    }
    grid = np.arange(0.5, 3.01, 0.25)
    for name, chain in cases.items():
        cur, h = through_wall(3.0, 2.0, F_CLIN, chain, 1.0, 1.5)
        allv = np.array([-db(through_wall(p, q, F_CLIN, chain, 1.0, min(q, 1.5))[1]) for p in grid for q in grid])
        inside = h * FIELD
        add(f"{name}: {cur * FIELD * 1e6:.3g} uA, {-db(h):.1f} dB, field {inside * 1e6:.3g} uV/m = {inside / ok:.2g} x allowed; lengths 0.5 to 3 m: {allv.min():.0f} to {allv.max():.0f}, middle {np.median(allv):.0f} dB")
        if name == "through the pipe":
            hand["wire_attenuation_left"] = rec(round(-db(h), 1), "dB", "wire 3 m outside, 2 m inside, through a pipe of 5 x 30 cm, 1 m from the coil; no echoes of the room")
            top, off = db(inside / ok) - 10, (127.65e6 - F_CLIN) / (b_clin / MATRIX)
            add(f"  line over the noise of one pixel: {top:.0f} dB, amplitude {10 ** (top / 20):.0f} x; over the allowed field {db(inside / ok):.0f} dB")
            add(f"  127.65 MHz is {off:.1f} columns from the centre: {line_columns(top, off)} of {MATRIX} columns above noise; half a column further: {line_columns(top, off + 0.5)}")
            bores = [pipe_loss(q, BORE[1], F_CLIN) for q in BORE[0]]
            add(f"  empty bore, shield {BORE[0][0]} to {BORE[0][1]} m: cutoff {cutoff(BORE[0][0]) / 1e6:.0f} to {cutoff(BORE[0][1]) / 1e6:.0f} MHz, {bores[0]:.0f} to {bores[1]:.0f} dB in {BORE[1]} m; wire and bore {-db(h) + bores[0]:.0f} dB, line then {top - bores[0]:.0f} dB = {10 ** ((top - bores[0]) / 20):.0f} x noise")
            ins = Wire(4.0, WIRE, F_CLIN)
            p_in = (cur * FIELD) ** 2 * (1 / ins.driven()[ins.mid] / 2).real
            add(f"  inner wire radiates {p_in * 1e9:.1f} nW; echoes alone, quality 100 (assumed): {math.sqrt(100 * p_in / (2 * PI * F_CLIN * EPS0 * vol)) * 1e3:.2f} mV/m")
            for label, kw in (("coil 0.75 m from the wall", dict(y=0.75)), ("coil 0.5 m from the wire", dict(rho=0.5)), ("coil 2 m from the wire", dict(rho=2.0)), ("radius 0.5 mm", dict(radius=5e-4)), ("radius 0.25 mm", dict(radius=2.5e-4))):
                kw = {"rho": 1.0, "y": 1.5, "radius": WIRE, **kw}
                ch = line(coax(d, kw["radius"]), length, F_CLIN)
                add(f"  {label}: {-db(through_wall(3.0, 2.0, F_CLIN, ch, **kw)[1]):.0f} dB")
    add(f"wall and closed pipe, 100 dB: {FIELD * 1e6 * 1e-5:.3f} uV/m = {FIELD * 1e-5 / ok:.2f} x allowed, line {db(FIELD * 1e-5 / ok) - 10:.1f} dB against one pixel")
    for f in (50.0, 1e3, 1e6, F_CLIN):
        p3 = shunt(capacitor(1e-9, 0.1e-9, f)) @ series(5 * 0 + 2j * PI * f * 1e-6) @ shunt(capacitor(1e-9, 0.1e-9, f))
        add(f"filter 1 nF, 1 uH, 1 nF between 50 ohm at {f:g} Hz: {insertion_loss(p3):.2f} dB; one 1 nF: {insertion_loss(shunt(capacitor(1e-9, 0.1e-9, f))):.2f} dB; with 5 cm lead: {insertion_loss(shunt(capacitor(1e-9, 50e-9, f))):.2f} dB")
    fr = np.geomspace(1e5, 1e9, 161)
    write_csv("ch54-filter.csv", ("mhz", "good", "lead"), [(f / 1e6, insertion_loss(shunt(capacitor(1e-9, 0.1e-9, f))), insertion_loss(shunt(capacitor(1e-9, 50e-9, f)))) for f in fr])
    out("g_answer")

    # h ------------------------------------------------------------ bench
    na, rb = bench_coil()
    okb = allowed_field(F_BENCH, na, rb, n_bench, b_bench)
    even = allowed_field(F_BENCH, na, rb, n_bench, b_bench, matrix=1, seen=1)
    add(f"bench coil: turns x area {na:.2f} m2, R {rb:.0f} ohm; wavelength {C0 / F_BENCH:.0f} m; field equal to coil noise in 20 kHz {even * 1e6:.1f} uV/m; steady line allowed {okb * 1e6:.3f} uV/m")
    for name, c, dd in (("city", 76.8, 27.7), ("residential", 72.5, 27.7), ("rural", 67.2, 27.7)):
        e = itu_field(F_BENCH, b_bench, c, dd)
        add(f"  {name}: {e * 1e6:.1f} uV/m = {e / even:.1f} x coil noise; total {math.hypot(1, e / even):.1f}")
    ce = itu_field(F_BENCH, b_bench, 76.8, 27.7) / even
    add(f"  city needs {db(ce) + 10:.1f} dB for 5 % more noise; 1.6 mV/m station: {1.6e-3 / okb:.0f} x the line limit, {db(1.6e-3 / okb):.0f} dB, if it stood in the image band")
    add(f"tunnel of 30 cm: {pipe_loss(0.3, 0.3, F_BENCH):.0f} dB per 30 cm, empty; aluminium 1 mm {sheet_loss(F_BENCH, 1e-3, ALU):.0f} dB")
    eff, _ = tube_estimate(F_BENCH, 1)
    own = 2 * PI * F_BENCH / C0 * na
    hit = eff * itu_field(F_BENCH, b_bench, 76.8, 27.7) / (own * even)
    add(f"tube of salt water, 1 m x 10 cm, half outside: resistance of the half {0.5 / 1.5 / (PI * 0.05**2):.0f} ohm; effective length {eff * 1e3:.0f} mm (coil in free space {own * 1e3:.0f} mm); city: {hit:.1f} x coil noise, total {math.hypot(1, hit):.1f}; order of magnitude only")
    rng = np.random.default_rng(54)
    for ref in (3, 10, 30, 100):
        add(f"interference 10 x coil noise, reference {ref} x its own noise, one source: {cancel(10, ref, 1, 1, rng):.2f} x; rule {math.sqrt(1 + 100 / (1 + ref**2)):.2f}")
    for refs, src in ((1, 2), (2, 2), (3, 2)):
        add(f"  {refs} reference(s), {src} sources, 30 x: {cancel(10, 30, refs, src, rng):.2f} x")
    for rho in (0.9, 0.99, 0.999):
        add(f"  correlation {rho}: at most {-10 * math.log10(1 - rho**2):.1f} dB")
    hand["bench_field_equal_to_noise"] = rec(round(even * 1e6, 1), "uV/m", "rms field in 20 kHz that gives as much noise as the solenoid of chapter 33 itself")
    out("h_bench")

    # i ------------------------------------------------------------ magnet
    sys.path.insert(0, os.path.join(os.path.dirname(HERE), "ch22"))
    import magnet
    coils = magnet.design()[3]
    for level in (3e-3, 9e-4, 5e-4, 3e-4, 1e-4):
        ax, ra = magnet.stray_distance(coils, 0, level), magnet.stray_distance(coils, PI / 2, level)
        add(f"{level * 1e3:.1f} mT: axis {ax:.2f} m, sideways {ra:.2f} m")
        if level < 4e-4:
            for q, name in ((ax, "axial"), (ra, "radial")):
                hand[f"clinical_stray_{name}_0{round(level * 1e4)}mT"] = rec(round(q, 2), "m", f"distance of {level * 1e3:.1f} mT from the centre, design of chapter 22, no iron")
    rows = []
    for ang in np.radians(np.linspace(0, 90, 19)):
        row = []
        for level in (9e-4, 5e-4, 3e-4, 1e-4):
            q = magnet.stray_distance(coils, ang, level)
            row += [q * math.cos(ang), q * math.sin(ang)]
        rows.append(row)
    write_csv("ch54-lines.csv", ("z9", "x9", "z5", "x5", "z3", "x3", "z1", "x1"), rows)
    for name, m in (("lightest", 5500), ("heaviest", 8000)):
        add(f"3 T machine, {name} of the range, {m} kg on 1.8 x 2.3 m: {m * 9.81 / 1.8 / 2.3 / 1e3:.0f} kPa; on four feet of 0.2 x 0.2 m {m * 9.81 / 0.16 / 1e3:.0f} kPa")
    out("i_magnet")

    # j ------------------------------------------------------------ people
    for l in (5, 10, 20, 50):
        add(f"{l} L of liquid helium in {vol:.0f} m3: {mix_oxygen(l, vol):.1f} % oxygen, fully mixed; in 100 m3 {mix_oxygen(l, 100):.1f} %")
    add(f"1 m3 of gas ({1e3 / 750:.1f} L of liquid) into the closed room: {101325 / vol:.0f} Pa")
    lost = math.log(20.9 / 19.5) * vol / 0.75
    add(f"19.5 % is reached with {lost:.1f} L; gas flow of a quench {read('ch24', 'gas_flow')} kg/s = {read('ch24', 'gas_flow') / 0.1663:.0f} m3/s at 20 C; room full of it in {vol / (read('ch24', 'gas_flow') / 0.1663):.1f} s")
    for p in (50, 100, 200):
        add(f"{p} Pa on a door of 2 m2: {2 * p} N, {p} N at the handle")
    out("j_people")
    publish("ch54", hand)


def own_case(args):
    area, r = clinical_loop()
    ok = allowed_field(args.freq, area, r, read("ch36", "clinical_noise"), 2e5)
    print(f"allowed field {ok * 1e6:.3g} uV/m, required attenuation {db(args.field / ok):.1f} dB (loop of 5 cm, {r:.1f} ohm)")
    if args.slot:
        print(f"slot {args.slot[0]} x {args.slot[1]} m at {args.distance} m: {slot_loss(*args.slot, args.freq, args.distance):.1f} dB")


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--field", type=float)
    ap.add_argument("--freq", type=float, default=F_CLIN)
    ap.add_argument("--slot", type=float, nargs=2)
    ap.add_argument("--distance", type=float, default=3.0)
    a = ap.parse_args()
    own_case(a) if a.field else main()
