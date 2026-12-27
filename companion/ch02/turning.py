"""Chapter 2: complex numbers, turning arrows and the change of frame.
Run it to write every number and every plot of the chapter:

    python companion/ch02/turning.py

Sign convention of the book: seen from the positive z side (B0 along +z) towards the origin, the transverse magnetization
turns clockwise, so M_xy = M_x + i M_y = M(0) exp(-i w0 t) with w0 = gamma B0 > 0.
Only the standard library is used.
"""
from __future__ import annotations

import cmath
import csv
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import ROOT, constant, write_output  # noqa: E402

TWO_PI = 2 * math.pi
GBAR = constant("proton_gyromagnetic_ratio") / TWO_PI      # Hz/T
B0_BENCH, B0_CLIN = constant("bench_field"), constant("clinical_field")

# Hadi's three readings: time (s), (I, Q) in units of the receiver display (A-040)
READINGS = [(0.0, 3 + 4j), (0.1e-3, 3.59 + 3.48j), (0.5e-3, 4.95 + 0.71j)]
FAT_SHIFT = 3.4e-6                                         # story.md
COIL_L, COIL_R = 10e-6, 1.0                                # H, ohm (A-041)
IMAGE_TE = (2e-3, 3e-3)                                    # s, two echo times (A-042)


def deg(z):
    """Phase in degrees, between -180 and +180, from both components."""
    return math.degrees(math.atan2(z.imag, z.real))


# [start: frame]
def lab(t, f0, start=1.0):
    """Transverse magnetization seen from the laboratory (clockwise for f0 > 0)."""
    return start * cmath.exp(-2j * math.pi * f0 * t)


def rotating(m, t, f):
    """The same magnetization seen by an observer who turns clockwise f times a second."""
    return m * cmath.exp(+2j * math.pi * f * t)


def offset(z1, z2, dt):
    """f0 - f_ref in hertz from two readings I + iQ taken dt seconds apart.
    Correct only if the true value lies between -1/(2 dt) and +1/(2 dt)."""
    return -cmath.phase(z2 / z1) / (2 * math.pi * dt)
# [end: frame]


def by_axes(m, t, f):
    """Second route to `rotating`, without complex numbers: components of the vector
    along the axes x' and y' of the frame, which stand at the angle -2 pi f t."""
    a = -TWO_PI * f * t
    ex, ey = (math.cos(a), math.sin(a)), (-math.sin(a), math.cos(a))
    return m[0] * ex[0] + m[1] * ex[1], m[0] * ey[0] + m[1] * ey[1]


def candidates(z1, z2, dt, turns=(-1, 0, 1)):
    """All offsets (Hz) that give the same two readings: whole turns are not seen."""
    return [offset(z1, z2, dt) + n / dt for n in turns]


def small_steps(phi, n):
    """Corner points of n equal small turns (1 + i phi / n) applied to 1."""
    out = [1 + 0j]
    for _ in range(n):
        out.append(out[-1] * (1 + 1j * phi / n))
    return out


def euler_series(phi, terms):
    total, term = 0j, 1 + 0j
    for n in range(terms):
        total += term
        term *= 1j * phi / (n + 1)
    return total


def demodulate(f0, f_ref, phase, t, average, n=20000):
    """Mean of 2 cos(2 pi f0 t + phase) exp(+i 2 pi f_ref t) over `average` seconds."""
    s = 0j
    for k in range(n):
        u = t + average * ((k + 0.5) / n - 0.5)
        s += 2 * math.cos(TWO_PI * f0 * u + phase) * cmath.exp(1j * TWO_PI * f_ref * u) / n
    return s


def beat(a, b, df, t):
    """Length of the sum of two arrows of lengths a and b whose frequencies differ by df."""
    return math.sqrt(a * a + b * b + 2 * a * b * math.cos(TWO_PI * df * t))


def fan(total_turns, n=400):
    """Mean of n arrows spread evenly over `total_turns` turns."""
    return sum(cmath.exp(-2j * math.pi * total_turns * ((k + 0.5) / n - 0.5)) for k in range(n)) / n


def impedance(f, r=COIL_R, l=COIL_L, c=None):
    c = c if c else tuning_capacitor(GBAR * B0_BENCH, l)
    w = TWO_PI * f
    return r + 1j * w * l + 1 / (1j * w * c)


def tuning_capacitor(f, l):
    return 1 / ((TWO_PI * f) ** 2 * l)


def ladder(f, r, l, c, cycles=1200, per_cycle=400):
    """Second route to the impedance: the circuit equation v = R i + L di/dt + q/C is
    stepped in time (fourth-order Runge-Kutta) until only the steady oscillation is
    left; then amplitude and phase of the current are read from the last cycle."""
    w, h = TWO_PI * f, 1 / (f * per_cycle)
    q, i, t = 0.0, 0.0, 0.0
    s = 0j

    def slope(t, q, i):
        return i, (math.cos(w * t) - r * i - q / c) / l

    n = cycles * per_cycle
    for k in range(n):
        a1, b1 = slope(t, q, i)
        a2, b2 = slope(t + h / 2, q + h / 2 * a1, i + h / 2 * b1)
        a3, b3 = slope(t + h / 2, q + h / 2 * a2, i + h / 2 * b2)
        a4, b4 = slope(t + h, q + h * a3, i + h * b3)
        q += h / 6 * (a1 + 2 * a2 + 2 * a3 + a4)
        i += h / 6 * (b1 + 2 * b2 + 2 * b3 + b4)
        t = (k + 1) * h
        if k >= n - per_cycle:
            s += 2 * i * cmath.exp(-1j * w * t) / per_cycle
    return s


def mirror(eps, delta):
    """Exact ratio |wrong-way arrow| / |right arrow| for gain error eps and angle
    error delta (rad) of the Q channel."""
    g = (1 + eps) * cmath.exp(1j * delta)
    return abs(1 - g.conjugate()) / abs(1 + g)


def mirror_by_projection(eps, delta, n=4096):
    """The same ratio from simulated readings, by averaging against both senses."""
    a = b = 0j
    for k in range(n):
        th = TWO_PI * k / n
        s = math.cos(th) - 1j * (1 + eps) * math.sin(th + delta)
        a += s * cmath.exp(1j * th) / n
        b += s * cmath.exp(-1j * th) / n
    return abs(b) / abs(a)


def path_integral(f, centre, radius, n=2000):
    """Integral of f along a circle, counter-clockwise, by the midpoint rule."""
    total = 0j
    for k in range(n):
        a, b = TWO_PI * k / n, TWO_PI * (k + 1) / n
        z = centre + radius * cmath.exp(0.5j * (a + b))
        total += f(z) * radius * (cmath.exp(1j * b) - cmath.exp(1j * a))
    return total


def line(offset_hz, t2):
    """Spectrum of exp(-t/T2) exp(-i 2 pi df t), t > 0, at the distance offset_hz from
    the centre of the line: 1 / (1/T2 + i 2 pi offset)."""
    return 1 / (1 / t2 + 1j * TWO_PI * offset_hz)


def line_by_sum(offset_hz, t2, n=200000):
    """Second route: the Fourier integral itself, summed over 30 T2."""
    h, s = 30 * t2 / n, 0j
    for k in range(n):
        t = (k + 0.5) * h
        s += cmath.exp(-(1 / t2 + 1j * TWO_PI * offset_hz) * t) * h
    return s


def field_offset(x):
    """Invented field error along the phantom, in hertz; x from -1 to 1 (A-042)."""
    return 700 * x + 250 * x * x


def coil_phase(x):
    return 0.6 + 0.9 * x                                   # rad, the same in both echoes


def pixel(x, te):
    """A uniform phantom: signal 1, coil phase, and the turn from the field error."""
    return cmath.exp(1j * coil_phase(x)) * cmath.exp(-2j * math.pi * field_offset(x) * te)


def write_csv(name, header, rows):
    folder = os.path.join(ROOT, "diagrams", "data")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, name), "w", encoding="utf-8", newline="") as fh:
        w = csv.writer(fh, lineterminator="\n")
        w.writerow(header)
        w.writerows([[f"{v:.6g}" for v in row] for row in rows])


def c(z, d=4):
    return f"{z.real:+.{d}f} {z.imag:+.{d}f} i"


def main() -> None:
    save = lambda name, lines: write_output(__file__, name, lines)  # noqa: E731
    f_bench = GBAR * B0_BENCH
    (t0, z0), (t1, z1), (t2, z2) = READINGS

    save("a_plane", [f"t = {1e3 * t:.1f} ms: {c(z, 2)}  length {abs(z):.3f}  phase {deg(z):+.2f} deg"
                     for t, z in READINGS] + [
        f"-3 - 4i: atan(b/a) {math.degrees(math.atan(4 / 3)):.2f}, atan2 {deg(-3 - 4j):.2f} deg",
        f"sum of (3+4i) and (1-2i): {c(4 + 2j, 1)}"])

    q = z2 / z0
    save("b_product", [
        f"(3+4i)(1-2i) = {c((3 + 4j) * (1 - 2j), 1)}; lengths {5 * math.sqrt(5):.3f} = {abs(11 - 2j):.3f};"
        f" phases {deg(3 + 4j):.2f} {deg(1 - 2j):+.2f} = {deg(11 - 2j):.2f} deg",
        f"(3+4i)/(1-2i) = {c((3 + 4j) / (1 - 2j), 1)}",
        f"z2 conj(z0) = {c(z2 * z0.conjugate(), 2)}; / 25 = {c(q, 3)}",
        f"length {abs(q):.4f}, phase {deg(q):+.2f} deg",
        f"(1 - i)/sqrt 2 = {c((1 - 1j) / math.sqrt(2), 4)}"])

    save("c_exponential", [
        "n steps to 90 degrees: end point, length, phase",
        *[f"{n:6d}  {c(small_steps(math.pi / 2, n)[-1])}  {abs(small_steps(math.pi / 2, n)[-1]):.4f}"
          f"  {deg(small_steps(math.pi / 2, n)[-1]):.2f}" for n in (1, 2, 4, 16, 100, 1000)],
        f"series with 4, 8, 14 terms at 90 deg: {c(euler_series(math.pi / 2, 4))},"
        f" {c(euler_series(math.pi / 2, 8))}, {c(euler_series(math.pi / 2, 14), 8)}",
        f"exp(-i pi/4) = {c(cmath.exp(-0.25j * math.pi))}"])

    save("d_turning", [
        f"f0 at 50 mT {f_bench:.0f} Hz; angle in 100 ns {360 * f_bench * 1e-7:.2f} deg",
        *[f"250 Hz, t = {1e3 * t:.2f} ms: clockwise {c(lab(t, 250), 3)}; other sense {c(lab(t, -250), 3)}"
          for t in (0, 0.25e-3, 0.5e-3, 1e-3)],
        f"decay in 0.5 ms with T2 = 80 ms: {math.exp(-0.5 / 80):.4f};"
        f" at 40 ms {math.exp(-0.5):.3f}"])

    save("e_frame", [
        f"offset from readings 0 and 0.5 ms: {offset(z0, z2, t2):+.1f} Hz",
        "candidates: " + ", ".join(f"{v:+.0f}" for v in candidates(z0, z2, t2)) + " Hz",
        "their turn in 0.1 ms: " + ", ".join(f"{-360 * v * t1:+.0f}" for v in (-1750, 250, 2250)) + " deg",
        f"measured turn in 0.1 ms: {deg(z1 / z0):+.2f} deg",
        f"next candidates: {candidates(z0, z1, t1)[0]:.0f} and {candidates(z0, z1, t1)[2]:.0f} Hz",
        f"250 Hz = {250 / GBAR * 1e6:.2f} uT = {250 / f_bench * 1e6:.0f} ppm;"
        f" magnet cooler by {250 / (1200e-6 * f_bench):.2f} K at -1200 ppm/K",
        f"new reference {f_bench / 1e6:.6f} MHz is right if the old was {(f_bench - 250) / 1e6:.6f} MHz",
        f"offset after moving the wrong way: {f_bench - (f_bench - 500):.0f} Hz",
        f"demodulated 2 cos at 20250 Hz with 20000 Hz, phase 0, 0.5 ms:"
        f" {deg(demodulate(20250, 20000, 0, 0.5e-3, 4e-4)):+.2f} deg"])

    df = FAT_SHIFT * GBAR * B0_CLIN
    save("f_beat", [
        f"3.4 ppm at 3 T: {df:.1f} Hz; period {1e3 / df:.3f} ms; first zero {500 / df:.3f} ms",
        f"at 50 mT: {FAT_SHIFT * f_bench:.2f} Hz, period {1e3 / (FAT_SHIFT * f_bench):.0f} ms",
        f"lengths 0.8 and 0.2: between {beat(.8, .2, df, .5 / df):.2f} and {beat(.8, .2, df, 0):.2f}",
        f"roots of unity, n = 8: {c(cmath.exp(-0.25j * math.pi))}; sum"
        f" {abs(sum(cmath.exp(-0.25j * math.pi * k) for k in range(8))):.1e}",
        "arrows spread over m turns: length of the mean",
        *[f"   {m:5.2f}  {abs(fan(m)):.4f}  sin(pi m)/(pi m) = {abs(math.sin(math.pi * m) / (math.pi * m)):.4f}"
          for m in (0.25, 0.5, 1, 1.5)]])

    save("f_kspace", [
        f"uniform sample {100 * size:.0f} cm, k = {k} 1/m: {k * size:.2f} turns, |sum| / |sum at k = 0| = {abs(fan(k * size)):.3f}"
        for size, k in ((0.10, 5), (0.10, 10), (0.05, 10))] + [
        f"nine drawn arrows, k = 5 1/m, 10 cm: {abs(fan(0.5, 9)):.3f}"])

    save("g_image", [
        f"field error at the ends: {field_offset(-1):.0f} and {field_offset(1):.0f} Hz",
        f"turn at TE = 2 ms at the ends: {-field_offset(-1) * 2e-3:+.2f}, {-field_offset(1) * 2e-3:+.2f} turns",
        f"largest offset without a jump for 1 ms: {0.5 / 1e-3:.0f} Hz",
        f"2.3 ms and -1 rad: {1 / (TWO_PI * 2.3e-3):.1f} Hz = {1 / (TWO_PI * 2.3e-3) / GBAR * 1e6:.2f} uT ="
        f" {1 / (TWO_PI * 2.3e-3) / (GBAR * 1.5) * 1e6:.2f} ppm at 1.5 T; limit {500 / 2.3:.0f} Hz",
        f"50 Hz in 40 ms: {50 * 0.04:.1f} turns"])

    cap = tuning_capacitor(f_bench, COIL_L)
    qf = TWO_PI * f_bench * COIL_L / COIL_R
    save("h_phasor", [
        f"w0 = {TWO_PI * f_bench:.4e}; w0 L = {TWO_PI * f_bench * COIL_L:.1f} ohm; C = {cap * 1e12:.1f} pF",
        f"Q = {qf:.1f}; f0 / Q = {f_bench / qf / 1e3:.2f} kHz = R / (2 pi L) = {COIL_R / TWO_PI / COIL_L / 1e3:.2f} kHz",
        "f - f0 (kHz)   Z (ohm)              |Z|     phase   |current| / largest",
        *[f"{d:8.1f}   {c(impedance(f_bench + 1e3 * d), 3)}  {abs(impedance(f_bench + 1e3 * d)):7.3f}"
          f" {deg(impedance(f_bench + 1e3 * d)):+8.2f} {1 / abs(impedance(f_bench + 1e3 * d)):8.3f}"
          for d in (-20, -7.96, -4, 0, 4, 7.96, 20)],
        f"1.5 T, 200 nH, 0.5 ohm: C = {tuning_capacitor(GBAR * 1.5, 200e-9) * 1e12:.1f} pF,"
        f" Q = {TWO_PI * GBAR * 1.5 * 200e-9 / 0.5:.0f}, {0.5 / TWO_PI / 200e-9 / 1e3:.0f} kHz",
        f"3 T, 150 nH, 0.4 ohm: C = {tuning_capacitor(GBAR * 3, 150e-9) * 1e12:.2f} pF,"
        f" Q = {TWO_PI * GBAR * 3 * 150e-9 / 0.4:.0f}, {0.4 / TWO_PI / 150e-9 / 1e3:.0f} kHz",
        f"  current at +-50 kHz there: {1 / math.hypot(1, 50 / (0.2 / TWO_PI / 150e-9 / 1e3)):.3f} of the largest"])

    z = 1 + 1j
    h = 1e-3
    save("i_analytic", [
        "slope of f at 1 + i along the real and the imaginary axis",
        *[f"  {name:8s} {c((f(z + h) - f(z)) / h, 3)}    {c((f(z + 1j * h) - f(z)) / (1j * h), 3)}"
          for name, f in (("z^2", lambda w: w * w), ("conj z", lambda w: w.conjugate()),
                          ("exp z", cmath.exp), ("|z|^2", lambda w: abs(w) ** 2 + 0j))],
        f"exp(1+i) = {c(cmath.exp(1 + 1j), 3)}"])

    save("j_residue", [
        *[f"circle around 0, z^{n:+d}: {c(path_integral(lambda w, n=n: w ** n, 0, 1.3), 4)}" for n in (-2, -1, 0, 1, 2)],
        f"1/z on a circle that does not go round 0: {c(path_integral(lambda w: 1 / w, 3, 1), 6)}",
        "T2 (ms)  width of Re S (Hz)  1/(pi T2)   height   area of Re S    area of |S|^2",
        *[f"{1e3 * t:6.0f} {2 * _half(t):14.3f} {1 / math.pi / t:14.3f} {line(0, t).real:10.4f}"
          f" {_area(lambda f, t=t: line(f, t).real, t):12.4f} {_area(lambda f, t=t: abs(line(f, t)) ** 2, t):14.5f}"
          for t in (0.02, 0.05, 0.1)],
        f"line by direct sum, 3 Hz off, 100 ms: {c(line_by_sum(3, 0.1), 5)}; formula {c(line(3, 0.1), 5)}"])

    r = [2 * cmath.exp(1j * (math.pi + TWO_PI * k) / 4) for k in range(4)]
    a, b = 2 * cmath.exp(1j * math.pi / 3), 4 * cmath.exp(-1j * math.pi / 6)
    save("x_examples", [
        *[f"mirror {100 * e:.0f} %, {d} deg: exact {mirror(e, math.radians(d)):.5f}, estimate"
          f" {0.5 * math.hypot(e, math.radians(d)):.5f}, {-20 * math.log10(mirror(e, math.radians(d))):.1f} dB"
          for e, d in ((0.01, 1), (0.02, 2))],
        f"a b = {c(a * b, 3)}; a/b = {c(a / b, 3)}; a^3 = {c(a ** 3, 3)}",
        "z^4 = -16: " + ", ".join(c(v, 3) for v in r),
        f"4 readings exercise: 5+0i -> {c(5 * cmath.exp(0.5j * math.pi * 0.6), 3)} in 0.2 ms:"
        f" {offset(5, 5 * cmath.exp(0.3j * math.pi), 0.2e-3):+.0f} Hz",
        f"exercise 13, 8 Hz apart, T2 50 ms, height 1 each: middle {2 * line(4, .05).real / .05:.3f}, centre {1 + line(8, .05).real / .05:.3f}",
        "exercise 14, slow term after the mean over 3 fast periods: " + ", ".join(
            f"{math.sin(math.pi * 10 * 3 / f) / (math.pi * 10 * 3 / f):.3f}" for f in (210, 230)),
        f"T2* 50 ms: {1 / math.pi / 0.05:.2f} Hz; decay to 1 / e",
        f"water and fat 1.5 T: {FAT_SHIFT * GBAR * 1.5:.1f} Hz; 1.8 ms: {360 * FAT_SHIFT * GBAR * 1.5 * 1.8e-3:.0f} deg;"
        f" length 1 and 0.5: {beat(1, .5, FAT_SHIFT * GBAR * 1.5, 1.8e-3):.3f}",
        f"two tubes 20 mm, 1 mT/m: {GBAR * 1e-3 * 0.02:.0f} Hz, first zero {500 / (GBAR * 1e-3 * 0.02):.3f} ms,"
        f" {1 / (GBAR * 1e-3 * 0.02) * 1e3:.3f} ms",
        f"cos^3: 3cos - ... at 0.7: {math.cos(2.1):.6f} = {4 * math.cos(.7)**3 - 3 * math.cos(.7):.6f}",
        f"echo pair: 1.2 rad in 1 ms at 50 mT: {1.2 / TWO_PI / 1e-3:.0f} Hz ="
        f" {1.2 / TWO_PI / 1e-3 / f_bench * 1e6:.0f} ppm"])

    # ---- plots ---------------------------------------------------------------
    for n in (2, 4, 16):
        write_csv(f"ch02-steps-{n}.csv", ("x", "y"), [(v.real, v.imag) for v in small_steps(math.pi / 2, n)])
    write_csv("ch02-turning.csv", ("t", "i", "qcw", "qccw"), [
        (t, lab(t * 1e-3, 250).real, lab(t * 1e-3, 250).imag, lab(t * 1e-3, -250).imag)
        for t in (0.04 * k for k in range(151))])
    write_csv("ch02-beat.csv", ("t", "equal", "unequal"), [
        (t, beat(.5, .5, df, t * 1e-3), beat(.8, .2, df, t * 1e-3)) for t in (0.02 * k for k in range(301))])
    rows = []
    for k in range(401):
        x = -1 + k / 200
        p1, p2 = pixel(x, IMAGE_TE[0]), pixel(x, IMAGE_TE[1])
        rows.append((50 * x, abs(p1), deg(p1), field_offset(x), offset(p1, p2, IMAGE_TE[1] - IMAGE_TE[0])))
    write_csv("ch02-image.csv", ("x", "mag", "phase", "true", "map"), rows)
    write_csv("ch02-coil.csv", ("d", "current", "phase"), [
        (d, 1 / abs(impedance(f_bench + 1e3 * d)), deg(1 / impedance(f_bench + 1e3 * d)))
        for d in (-40 + 0.4 * k for k in range(201))])
    write_csv("ch02-line.csv", ("f", "long", "short"), [
        (f, line(f, 0.1).real, line(f, 0.05).real) for f in (-15 + 0.1 * k for k in range(301))])
    for name, f in (("start", lambda w: w), ("square", lambda w: w * w), ("conj", lambda w: w.conjugate())):
        pts, lines = letter(f)
        write_csv(f"ch02-letter-{name}.csv", ("x", "y"), [(w.real, w.imag) for w in pts])
        write_csv(f"ch02-grid-{name}.csv", ("x", "y"), [
            row for one in lines for row in [(w.real, w.imag) for w in one] + [(math.nan, math.nan)]])


def letter(f, corner=0.9 + 0.35j, size=0.42):
    """A small letter F and the grid behind it, both sent through f: points (x, y)."""
    outline = [0.25, 0.25 + 0.85j, 0.8 + 0.85j, 0.8 + 0.68j, 0.43 + 0.68j, 0.43 + 0.53j,
               0.68 + 0.53j, 0.68 + 0.37j, 0.43 + 0.37j, 0.43, 0.25]
    pts = [a + (b - a) * k / 8 for a, b in zip(outline, outline[1:]) for k in range(8)] + outline[:1]
    lines = []
    for m in range(5):
        lines.append([m / 4 + 1j * k / 16 for k in range(17)])
        lines.append([k / 16 + 1j * m / 4 for k in range(17)])
    go = lambda w: f(corner + size * w)  # noqa: E731
    return [go(w) for w in pts], [[go(w) for w in one] for one in lines]


def _half(t2):
    """Distance from the centre at which Re S is half its height, by bisection."""
    a, b, top = 0.0, 1 / t2, line(0, t2).real
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if line(m, t2).real > top / 2 else (a, m)
    return a


def _area(g, t2, n=20000):
    """Integral over all f (Hz), with f = tan(u) / (2 pi T2) to reach infinity."""
    s = 0.0
    for k in range(n):
        u = math.pi * ((k + 0.5) / n - 0.5)
        s += g(math.tan(u) / (TWO_PI * t2)) / math.cos(u) ** 2
    return s * math.pi / n / (TWO_PI * t2)


if __name__ == "__main__":
    main()
