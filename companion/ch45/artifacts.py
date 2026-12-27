"""Chapter 45: images that show something which is not in the object. Run it to write every number and plot:

    python companion/ch45/artifacts.py

Signs of the book: s(k) = integral of rho(r) exp(-i 2 pi k r) exp(-i 2 pi df t); df = f0 - f_ref, so fat has df < 0.
Lengths in m, k in turns per metre. A picture array has y as its first index, both rising.
Every object is a list of ellipses with an exact transform or a fine grid; nothing was measured on a person or a machine.
"""
from __future__ import annotations

import functools
import itertools
import math
import os
import sys
from dataclasses import dataclass, replace

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.interpolate import RectBivariateSpline
from scipy.special import j1, jv

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import publish, read, write_csv, write_output  # noqa: E402

PLOTS = os.path.join(HERE, "..", "..", "diagrams", "data")
GAMMA = 42.577e6                                    # Hz/T
FAT = -434.0                                        # Hz at 3 T (story file: 3.4 ppm)
SEED = 45


def centred(n):
    return np.arange(n) - n // 2


def ellipse(kx, ky, x, y, a, b, turn=0.0):
    """Transform of a uniform ellipse: half axes a, b, centre (x, y), turned by `turn` rad."""
    c, s = math.cos(turn), math.sin(turn)
    q = 2 * np.pi * np.hypot(a * (c * kx + s * ky), b * (-s * kx + c * ky))
    q = np.where(q < 1e-9, 1e-9, q)
    return math.pi * a * b * 2 * j1(q) / q * np.exp(-2j * np.pi * (kx * x + ky * y))


def picture(data, dkx, dky):
    """Zero to the front, inverse FFT, zero to the middle (chapter 44)."""
    return np.fft.fftshift(np.fft.ifft2(np.fft.ifftshift(data))) * data.size * dkx * dky


def far(a, b, where=None):
    """root of the mean squared difference over that of b"""
    w = np.ones(np.shape(b), bool) if where is None else where
    return math.sqrt(np.sum(abs(a - b)[w] ** 2) / np.sum(abs(b)[w] ** 2))


def write_image(name, im, top=1.0, zoom=4):
    """a grey picture for a figure: 0 is black, `top` is white, y upwards, every pixel zoom x zoom points"""
    v = np.rint(11 + 244 * np.clip(np.real(im) / top, 0, 1)).astype(np.uint8)[::-1]
    Image.fromarray(np.kron(v, np.ones((zoom, zoom), np.uint8))).save(os.path.join(PLOTS, name))


# ------------------------------------------------------------------ the exercise of Maryam: a slice of a belly
PIX = .002                                          # m
PULSE = 1.0                                         # Hz, heart beats of the simulated person
BEAT = .55                                          # the vessel signal is a (1 + BEAT cos(2 pi PULSE t))
TE = 3 / 434.0                                      # third time fat and water are in phase: 6.9 ms
WATER = [                                           # signal added, x, y, a, b (m)
    (.35, 0, 0, .148, .100),                        # body without the skin fat
    (.17, -.055, .022, .078, .062),                 # liver
    (-.20, .000, -.062, .020, .017),                # bone
    (.25, -.095, .035, .0080, .0080),               # spot A: water, at rest
]
VESSEL = (.90, -.030, -.034, .0080, .0080)          # added to what is below it; its mean signal
FATS = [                                            # fat signal, moves with FAT
    (.60, 0, 0, .156, .108), (-.60, 0, 0, .148, .100),
    (.25, -.0563, .053, .0080, .0080),              # spot C: fat inside the liver
]
ARMS = [(.45, -.206, -.010, .027, .027), (.45, .206, -.010, .027, .027)]


@dataclass(frozen=True)
class Scan:
    phase: str = "y"                                # direction of phase encoding
    band: float = 100.0                             # Hz per pixel of the readout
    tr: float = .120                                # s
    over: float = 1.0                               # field of view in the phase direction, times the usual one
    beat: float = BEAT
    te: float = TE
    noise: float = .020                             # of one part of a pixel at 100 Hz per pixel, 128 lines
    late: float = 0.0                               # part of a heart period between the peak and the central line

    def lines(self):
        return int(round((128 if self.phase == "y" else 176) * self.over))

    def samples(self):                              # the receiver takes twice as many as needed (chapter 36)
        return 2 * (176 if self.phase == "y" else 128)

    def fov(self):
        return self.lines() * PIX

    def pixel_noise(self):
        return self.noise * math.sqrt(self.band / 100 * 128 / self.lines())


def belly(scan: Scan, seed=SEED, water=WATER, fats=FATS):
    """k-space of the slice; rows are the lines in the order of time."""
    n, m = scan.lines(), scan.samples()
    line, along = np.meshgrid(centred(n) / (n * PIX), centred(m) / (m * PIX), indexing="ij")
    kx, ky = (along, line) if scan.phase == "y" else (line, along)
    t_line = centred(n) * scan.tr                   # from the central line
    t_read = centred(m) / m / scan.band             # from the echo: one readout lasts 1/band
    s = sum(a * ellipse(kx, ky, x, y, p, q) for a, x, y, p, q in water + ARMS)
    pulse = 1 + scan.beat * np.cos(2 * np.pi * (PULSE * t_line + scan.late))
    a, x, y, p, q = VESSEL
    s = s + a * ellipse(kx, ky, x, y, p, q) * pulse[:, None]
    f = sum(a * ellipse(kx, ky, x, y, p, q) for a, x, y, p, q in fats)
    s = s + f * np.exp(-2j * np.pi * FAT * (scan.te + t_read))[None, :]
    cell = 1 / (n * PIX) / (m * PIX)
    sigma = scan.pixel_noise() / math.sqrt(n * m) / cell
    rng = np.random.default_rng(seed)
    return s + sigma * (rng.standard_normal(s.shape) + 1j * rng.standard_normal(s.shape)), cell


def show(scan: Scan, **kw):
    """Picture with x to the right and y up; as wide as the field of view, readout cut to the usual frame."""
    d, cell = belly(scan, **kw)
    im = picture(d, cell, 1)
    m = im.shape[1]
    return im[:, m // 2 - 88:m // 2 + 88] if scan.phase == "y" else im[:, m // 2 - 64:m // 2 + 64].T


def value(im, x, y):
    """mean magnitude of 5 x 5 pixels round (x, y)"""
    n, m = im.shape
    j, i = int(round(y / PIX)) + n // 2, int(round(x / PIX)) + m // 2
    return abs(im[j - 2:j + 3, i - 2:i + 3]).mean()


def wrap(v, period):
    return (v + period / 2) % period - period / 2


def ghost_shift(rate, spacing, fov):
    """rate in Hz, spacing: time between neighbouring lines of k-space (s)"""
    return wrap(rate * spacing, 1.0) * fov


# ------------------------------------------------------------------ a small test object, 64 lines (lessons a, b, d)
N = 64
FOV = .128
TUBES = [(.6, 0, 0, .030, .022), (.4, -.014, .006, .006, .006), (-.5, .012, -.004, .005, .005)]
KX, KY = np.meshgrid(centred(N) / FOV, centred(N) / FOV)
ROW = centred(N)


def test_object(kx, ky):
    return sum(a * ellipse(kx, ky, x, y, p, q) for a, x, y, p, q in TUBES)


def with_rows(factor):
    """picture of the test object if line n is multiplied by factor[n]"""
    return picture(test_object(KX, KY) * np.asarray(factor)[:, None], 1 / FOV, 1 / FOV)


# [start: rows]
def rows_to_ghosts(factor):
    """factor[n]: what multiplied line n by mistake, n = -N/2 ... N/2 - 1.
    Returns the strength of the copy moved by m pixels, m = -N/2 ... N/2 - 1.
    The copy with m = 0 is the picture itself."""
    f = np.fft.ifftshift(factor)
    return np.fft.fftshift(np.fft.ifft(f))
# [end: rows]


def a_rows():
    r = np.random.default_rng(3)
    cases = {"constant": np.full(N, np.exp(1j)), "linear": np.exp(-2j * np.pi * ROW * 10 / N),
             "two": np.exp(1j * np.radians(30) * (-1.0) ** ROW),
             "four": 1 + .4 * np.cos(2 * np.pi * ROW / 4),
             "random": np.exp(1j * np.radians(30) * r.standard_normal(N))}
    good = with_rows(np.ones(N))
    out = ["64 lines; difference of the magnitude from the right picture"]
    write_image("ch45-rows-good.png", abs(good), 1.0)
    for name, f in cases.items():
        im = with_rows(f)
        c = rows_to_ghosts(f)
        big = [(int(m), round(float(abs(v)), 3)) for m, v in zip(ROW, c) if abs(v) > .12]
        out.append(f"  {name}: {100 * far(abs(im), abs(good)):.1f} %; copies (pixels, strength) {big}")
        write_image(f"ch45-rows-{name}.png", abs(im), 1.0)
        if name == "random":
            rest = np.delete(abs(c), N // 2)
            out.append(f"    random: centre {abs(c[N // 2]):.3f}, others root mean square {math.sqrt(np.mean(rest ** 2)):.3f}, "
                       f"largest {rest.max():.3f}")
        write_csv(f"ch45-phase-{name}.csv", ("n", "v"),
                  [(int(n), round(float(v.real) if name == "four" else float(np.degrees(np.angle(v))), 3)) for n, v in zip(ROW, f)])
    out.append("alternating phase +-a between even and odd lines: picture cos a, copy half a field away sin a")
    for a in (5, 30, 50):
        out.append(f"  a = {a} deg: {math.cos(math.radians(a)):.3f}, {math.sin(math.radians(a)):.3f}, ratio {math.tan(math.radians(a)):.3f}")
    write_output(__file__, "a_rows", out)


def b_eight():
    n = centred(8)

    def pic(f):
        return np.round(np.real([np.sum(f * np.exp(2j * np.pi * n * q / 8)) / 8 for q in n]), 3) + 0.0
    f = 1 + .4 * np.cos(2 * np.pi * n / 4)
    out = [f"8 lines n = {n}", f"factor {np.round(f, 3) + 0.0}", f"picture at pixels {n}: {pic(f)}",
           f"twice the error: {pic(1 + .8 * np.cos(2 * np.pi * n / 4))}", f"period 8: {pic(1 + .4 * np.cos(2 * np.pi * n / 8))}"]
    base = Scan()
    out.append("vessel ghosts, 60 beats per minute:")
    for name, s in (("scene", base), ("TR 150", replace(base, tr=.15)), ("phase x", replace(base, phase="x")),
                    ("TR 700", replace(base, tr=.7)), ("TR 1000", replace(base, tr=1.0))):
        out.append(f"  {name}: {PULSE * s.tr:.3f} turns per line, shift {1e3 * ghost_shift(PULSE, s.tr, s.fov()):+.1f} mm")
    for tr in (.45, .8):
        d = 1e3 * PULSE * tr * .256 if tr < .5 else 1e3 * ghost_shift(PULSE, tr, .256)
        out.append(f"  TR {1e3 * tr:.0f}: distance {d:+.1f} mm, places " + ", ".join(
            f"{1e3 * VESSEL[2] + q:+.1f} -> {wrap(1e3 * VESSEL[2] + q, 256):+.1f}" for q in (d, -d)))
    f = 1 + BEAT * np.cos(2 * np.pi * PULSE * .12 * centred(128)) + .25 * np.cos(4 * np.pi * PULSE * .12 * centred(128))
    k = centred(128) / .256
    at = [abs(np.mean(f * np.exp(2j * np.pi * k * q * .0307))) for q in (0, 1, 2)]
    out.append(f"  second harmonic of 0.25: copies at 0, d, 2d: {at[0]:.3f}, {at[1]:.3f}, {at[2]:.3f}; 2d stands at y = "
               f"{1e3 * VESSEL[2] + 61.44:+.1f} mm")
    out.append("reference lines 0.52 ms apart, no odd-even error, field error df: false alpha (deg), ghost made by the correction")
    for df in (50, 100):
        ph = [2 * np.pi * df * T_LINE * q for q in range(3)]
        two, three = (ph[1] - ph[0]) / 2, (ph[1] - (ph[0] + ph[2]) / 2) / 2
        out.append(f"  {df} Hz: turn between two lines {math.degrees(ph[1]):.1f}; two lines {math.degrees(two):.1f}, {math.sin(two):.3f}; "
                   f"three lines {math.degrees(three):.1f}")
    n, slabs, tr = 128, 32, .010
    for name, dy, dz in (("slabs inside", slabs * tr, tr), ("lines inside", tr, n * tr)):
        t = centred(n)[:, None] * dy + centred(slabs)[None, :] * dz
        c = abs(np.fft.fft2(np.cos(2 * np.pi * PULSE * t)))
        j, i = np.unravel_index(np.argmax(c), c.shape)
        out.append(f"  3D 128 x 32, 10 ms, {name}: ghost {abs(wrap(j, n)):.0f} pixels along y, {abs(wrap(i, slabs)):.0f} along z")
    out.append(f"  strength of one ghost: {BEAT / 2:.3f} of the vessel's signal {VESSEL[0]} = {BEAT / 2 * VESSEL[0]:.3f}")
    write_output(__file__, "b_eight", out)


# ------------------------------------------------------------------ c: breathing
BREATH = .25                                        # Hz
RISE = .010                                         # m, front wall from the lowest to the highest place
TR_BREATH = .5


def breathing(d, noise=.01, seed=7, back=0.0):
    """128 lines; d[n]: how far the front wall stands above its lowest place in line n. The back stays where it is.
    back: phase correction for this movement (m) of every line."""
    n, m = 128, 176
    kx, ky = np.meshgrid(centred(m) / (m * PIX), centred(n) / (n * PIX))
    s = np.zeros(kx.shape, complex)
    for i in range(n):
        h = d[i]
        for a, x, y, p, q in [WATER[0], FATS[0], FATS[1]]:
            s[i] += a * ellipse(kx[i], ky[i], x, y + h / 2, p, q + h / 2)
        for a, x, y, p, q in [WATER[1], WATER[3]]:
            s[i] += a * ellipse(kx[i], ky[i], x, y + h / 2, p, q)
        a, x, y, p, q = WATER[2]
        s[i] += a * ellipse(kx[i], ky[i], x, y, p, q)
    s = s * np.exp(2j * np.pi * ky * np.reshape(back, (-1, 1)))
    cell = 1 / (n * PIX) / (m * PIX)
    rng = np.random.default_rng(seed)
    sigma = noise / math.sqrt(n * m) / cell
    s = s + sigma * (rng.standard_normal(s.shape) + 1j * rng.standard_normal(s.shape))
    return picture(s, cell, 1)


def c_breath():
    n = np.arange(128)
    d = RISE * (1 + np.cos(2 * np.pi * BREATH * n * TR_BREATH + .7)) / 2
    air = (slice(124, 128), slice(68, 108))         # 120 ... 126 mm: above the highest place of the skin (118 mm)
    pictures = (("no movement", "still", breathing(np.zeros(128))), ("free", "free", breathing(d)),
                ("lines ordered", "ordered", breathing(np.sort(d))), ("front corrected", "fixed", breathing(d, back=d)))
    out = [f"breathing {BREATH} Hz, line every {TR_BREATH} s: {BREATH * TR_BREATH:.3f} turns per line, copies every "
           f"{1e3 * ghost_shift(BREATH, TR_BREATH, .256):.0f} mm; {128 * TR_BREATH:.0f} s"]
    for name, short, im in pictures:
        a = abs(im)
        out.append(f"  {name}: air above {a[air].mean():.3f}, liver spread {a[69:84, 48:73].std():.3f}, air below {a[1:6, 68:108].mean():.3f}")
        write_image(f"ch45-breath-{short}.png", a, .9)
    for part in (.1, .2, .4):                       # gate: only lines with the wall low
        share = math.acos(1 - 2 * part) / math.pi
        out.append(f"gate: wall within the lowest {part:.1f} of its way: {100 * share:.1f} % of the time, scan {1 / share:.1f} times longer")
    b = 2 * math.pi * 50 * RISE / 2
    out.append(f"front wall 5 mm to both sides, line k = 50: ghosts at 32, 64, 96 mm: " + ", ".join(f"{abs(jv(q, b)):.2f}" for q in (1, 2, 3)))
    out.append("stiff object, movement D cos: size of the first copies in line k is J1(2 pi k D)")
    for k in (0, 10, 50, 250):
        for D in (.001, .005):
            b = 2 * math.pi * k * D
            out.append(f"  k = {k}, D = {1e3 * D:.0f} mm: beta {b:.2f}, J0 {jv(0, b):+.3f}, J1 {jv(1, b):+.3f}")
    write_output(__file__, "c_breath", out)


# ------------------------------------------------------------------ d: movement of the head, what a phase can repair
HPIX = .0035
HEAD = [(.9, 0, 0, .078, .098, 0), (-.3, 0, 0, .070, .090, 0), (-.35, -.018, .012, .009, .030, .25),
        (-.35, .018, .012, .009, .030, -.25), (.35, .030, -.045, .010, .010, 0), (.25, -.035, .055, .007, .007, 0)]
OTHER = [(.9, 0, 0, .074, .093, 0), (-.3, 0, 0, .066, .085, 0), (-.35, -.022, .018, .012, .022, .4),
         (-.35, .022, .018, .012, .022, -.4), (.25, .020, .050, .009, .009, 0)]     # the slice after a nod


def head(kx, ky, turn=0.0, dx=0.0, dy=0.0, what=HEAD):
    """a head that was turned by `turn` rad about the origin and then moved by (dx, dy)"""
    c, s = math.cos(turn), math.sin(turn)
    qx, qy = c * kx + s * ky, -s * kx + c * ky
    return sum(a * ellipse(qx, qy, x, y, p, q, t) for a, x, y, p, q, t in what) * np.exp(-2j * np.pi * (kx * dx + ky * dy))


HDK = 1 / (N * HPIX)
HX, HY = np.meshgrid(ROW * HDK, ROW * HDK)
HP = ROW * HPIX
MOVED = (ROW >= -12)[:, None]                       # the head moves after 20 of 64 lines
HNOISE = .02


def solve_turned(data, turn, steps=60, damp=2e-3):
    """Least squares (conjugate gradients) for lines whose true k was turned."""
    c, s = math.cos(turn), math.sin(turn)
    kx, ky = np.where(MOVED, c * HX + s * HY, HX), np.where(MOVED, -s * HX + c * HY, HY)
    ex, ey = np.exp(-2j * np.pi * np.outer(kx.ravel(), HP)), np.exp(-2j * np.pi * np.outer(ky.ravel(), HP))
    area = HPIX ** 2

    def there(m):
        return area * np.einsum("ij,ij->i", ey @ m, ex)

    def back(v):
        return area * (ey.conj().T @ (v[:, None] * ex.conj()))
    b = back(data.ravel())
    x, r, p, rr = np.zeros_like(b), b.copy(), b.copy(), np.vdot(b, b).real
    for _ in range(steps):
        q = back(there(p)) + damp * area ** 2 * N * N * p
        a = rr / np.vdot(p, q).real
        x, r = x + a * p, r - a * q
        new = np.vdot(r, r).real
        p, rr = r + new / rr * p, new
    return x


def d_head():
    rng = np.random.default_rng(5)
    e = HNOISE / N / HDK ** 2 * (rng.standard_normal(HX.shape) + 1j * rng.standard_normal(HX.shape))
    dx, dy, turn = .004, .006, math.radians(8)
    rest = head(HX, HY)
    moved = np.where(MOVED, head(HX, HY, 0, dx, dy), rest) + e
    turned = np.where(MOVED, head(HX, HY, turn), rest) + e
    other = np.where(MOVED, head(HX, HY, what=OTHER), rest) + e

    def pic(v):
        return picture(v, HDK, HDK)

    def shifted(v, a, b):
        return pic(np.where(MOVED, v * np.exp(2j * np.pi * (HX * a + HY * b)), v))
    clean, good = pic(rest), pic(rest + e)
    # best shift for the turned head, judged with the true picture (nobody has it in reality)
    best = min((far(abs(shifted(turned, a, b)), abs(clean)), a, b) for a in np.arange(-6, 7, 2) * 1e-3 for b in np.arange(-6, 7, 2) * 1e-3)
    pictures = {"good": good, "moved": pic(moved), "moved-fixed": shifted(moved, dx, dy),
                "turned": pic(turned), "turned-fixed": solve_turned(turned, turn), "other": pic(other)}
    out = ["head 64 x 64 pixels of 3.5 mm; it moves after 20 lines; difference of the magnitude from the still head without noise (%)"]
    for name, im in pictures.items():
        out.append(f"  {name}: {100 * far(abs(im), abs(clean)):.1f}")
        write_image(f"ch45-head-{name}.png", abs(im))
    out.append(f"  turned, best of 49 shifts instead of the turn: {100 * best[0]:.1f} at {1e3 * best[1]:.0f}, {1e3 * best[2]:.0f} mm")
    all_turned = pic(head(HX, HY, turn))
    out.append(f"  turned: against a head that stood turned from the beginning {100 * far(abs(pictures['turned']), abs(all_turned)):.1f}; "
               f"that head against the still one {100 * far(abs(all_turned), abs(clean)):.1f}")
    out.append(f"  moved, corrected with the wrong sign of y: {100 * far(abs(shifted(moved, dx, -dy)), abs(clean)):.1f}")
    out.append(f"  moved 4 and 6 mm, phase in the line k_y = 143 per m at k_x = 0: {143 * .006:.2f} turns")
    out.append(f"  turn 8 deg: at the end of a line (k_x = 143 per m) the samples are {143 * math.sin(turn) / HDK:.1f} steps from their row")
    write_output(__file__, "d_head", out)


def d_trigger():
    """some lines were taken at the wrong time of the heart beat"""
    rng = np.random.default_rng(11)
    n = 128
    out = ["triggered vessel: every line 1.55 except the wrong ones 0.45; copies relative to the vessel's mean signal"]
    for wrong in (0, 1, 6, 13, 32):
        runs = []
        for _ in range(400):
            f = np.full(n, 1 + BEAT)
            f[rng.choice(n, wrong, replace=False)] = 1 - BEAT
            c = abs(np.fft.ifft(f))
            runs.append((c[0], math.sqrt(np.mean(c[1:] ** 2)), c[1:].max()))
        a, p = np.mean(runs, axis=0), wrong / n
        out.append(f"  {wrong} wrong of {n}: centre {a[0]:.3f}, others rms {a[1]:.4f} (formula "
                   f"{2 * BEAT * math.sqrt(p * (1 - p) / (n - 1)):.4f}), usual largest {a[2]:.3f}")
    write_output(__file__, "d_trigger", out)


# ------------------------------------------------------------------ e: along the readout, and errors that are added
def e_readout():
    out = ["fat at 3 T, pixel 2 mm: band (Hz/pixel), readout (ms), gradient (mT/m), shift (mm), relative noise"]
    for b in (100, 200, 400, 800):
        out.append(f"  {b}: {1e3 / b:.2f}, {1e3 * b / (GAMMA * PIX):.2f}, {1e3 * PIX * FAT / b:+.2f}, {math.sqrt(b / 100):.2f}")
    for t, bw in ((5, 1000), (5, 2000)):
        out.append(f"slice {t} mm, pulse of {bw} Hz: gradient {bw / (GAMMA * t * 1e-3) * 1e3:.2f} mT/m, fat slice {t * FAT / bw:+.2f} mm")
    for name, f in (("1.5 T", 217), ("3 T", 434)):
        out.append(f"{name}: first opposed echo {500 / f:.2f} ms, first in-phase echo {1e3 / f:.2f} ms")
    for w, ff in ((.5, .5), (.7, .3), (.9, .1)):
        out.append(f"pixel with water {w}, fat {ff}: opposed {abs(w - ff):.1f}")
    b = 50e-3 * GAMMA * 3.4e-6
    out.append(f"bench 50 mT, 312.5 Hz per pixel: fat {b:.1f} Hz, {b / 312.5:.3f} pixel")
    x = np.arange(0, 6, .002)
    t = (np.arange(4001) / 4000 - .5) * 10
    waves = np.exp(2j * np.pi * np.outer(x, t / 10))
    for t2 in (5, 10, 20, 50, 1e9):                # decay during a readout of 10 ms
        h = abs(waves @ np.exp(-t / t2)) / len(t)
        out.append(f"readout 10 ms, T2* {t2:.0f} ms: width of one point {2 * x[np.argmax(h < h[0] / 2)]:.2f} pixel")
    write_output(__file__, "e_readout", out)


def f_added():
    """a spark and a foreign tone in the data of the test object, 64 lines"""
    rng = np.random.default_rng(2)
    d, dk = test_object(KX, KY), 1 / FOV
    peak = abs(d).max()
    spark = d.copy()
    spark[N // 2 + 5, N // 2 + 12] += 1.5 * peak
    t = centred(N) / N
    wave = .10 * peak / math.sqrt(N) * np.exp(2j * np.pi * 20 * t)[None, :]
    good, p1, p2, p3 = (abs(picture(v, dk, dk)) for v in (d, spark, d + wave * np.exp(2j * np.pi * rng.random((N, 1))), d + wave))
    write_image("ch45-added-spark.png", p1, 0.8)
    write_image("ch45-added-tone.png", p2, 0.8)
    c = N // 2 - 20                                 # exp(+i 2 pi 20 t) is a frequency with df < 0: the sign of the book
    col = c if p2[:, c].mean() > p2[:, N // 2 + 20].mean() else N // 2 + 20
    out = [f"spark 5 lines and 12 samples from the centre, 1.5 times the largest number: stripes "
           f"{1e3 * FOV / math.hypot(5, 12):.1f} mm apart, amplitude {1.5 * peak * dk * dk:.3f}",
           f"tone, phase new in every line: column {col - N // 2:+d}: mean {p2[:, col].mean():.3f}, column beside it {p2[:, col - 3].mean():.4f}",
           f"the same tone in step with every line: one pixel of {p3[:, col].max():.3f}, the rest of the column at most "
           f"{np.sort(p3[:, col])[-2]:.4f}",
           f"difference from the right picture: spark {100 * far(p1, good):.1f} %, tone {100 * far(p2, good):.1f} %"]
    write_output(__file__, "f_added", out)


# ------------------------------------------------------------------ g: echo-planar readout of a head at 3 T
T_LINE = read("ch15", "head_epi_line_time")
AIR = dict(a=.014, y=.066, h=.024)                  # air sphere below the slice: radius, place, distance to the slice
FINE = 8                                            # points per pixel in each direction


def sinus(x, y, h=AIR["h"]):
    """df (Hz) in a slice h above the centre of a sphere of air, B0 along the axis of the body (chapter 27)"""
    r2 = x ** 2 + (y - AIR["y"]) ** 2 + h ** 2
    return 9.41e-6 / 3 * 3 * GAMMA * AIR["a"] ** 3 / r2 ** 1.5 * (3 * h ** 2 / r2 - 1)


def fine_axis(n, pix, fine):
    """points of a fine grid; pixel j covers fine points round j pix"""
    return (np.arange(n * fine) + .5) / fine * pix - n * pix / 2 - pix / 2


def fine_head():
    p = fine_axis(N, HPIX, FINE)
    x, y = np.meshgrid(p, p)
    m = np.zeros(x.shape)
    for a, x0, y0, q, b, t in HEAD:
        c, s = math.cos(t), math.sin(t)
        u, v = c * (x - x0) + s * (y - y0), -s * (x - x0) + c * (y - y0)
        m += a * ((u / q) ** 2 + (v / b) ** 2 <= 1)
    return p, x, y, m


def epi(m, f, p, sign=1, line=T_LINE, skip=1):
    """64 lines after one excitation; line n is read at the time n * line after the central one.
    sign: direction in which ky is passed. skip = R: the time runs R times faster along ky, and the missing lines are
    taken as found without error by parallel imaging."""
    q = np.exp(-2j * np.pi * np.outer(ROW * HDK, p))
    s = np.zeros((N, N), complex)
    for i in range(N):
        t = sign * ROW[i] * line / skip
        s[i] = ((q[i] @ (m * np.exp(-2j * np.pi * f * t))) * (HPIX / FINE) ** 2) @ q.T
    return picture(s, HDK, HDK)


def undo(im, u):
    """rho(y) = I(y + u(y)) (1 + du/dy); u: shift in pixels along the first index, given at the TRUE places."""
    n, big = im.shape[0], 8
    grow = 1 + np.gradient(u, axis=0)
    out = np.zeros(im.shape)
    for i in range(im.shape[1]):
        col = np.fft.fft(np.fft.ifftshift(im[:, i]))
        wide = np.zeros(n * big, complex)
        wide[:n // 2], wide[-n // 2:] = col[:n // 2], col[-n // 2:]
        fine = abs(np.fft.fftshift(np.fft.ifft(wide))) * big
        out[:, i] = np.interp(np.arange(n) + u[:, i], np.arange(n * big) / big, fine, 0, 0) * np.maximum(grow[:, i], 0)
    return out, grow


def epi_conjugate(m, f, p, fp):
    """the simple sum of lesson k for the same data: every pixel gets the opposite phase of its own field"""
    q = np.exp(-2j * np.pi * np.outer(ROW * HDK, p))
    back = np.exp(2j * np.pi * np.outer(HP, ROW * HDK))
    im = np.zeros((N, N), complex)
    for i in range(N):
        t = ROW[i] * T_LINE
        line = ((q[i] @ (m * np.exp(-2j * np.pi * f * t))) * (HPIX / FINE) ** 2) @ q.T
        im += back[:, i][:, None] * (back @ line)[None, :] * np.exp(2j * np.pi * fp * t)
    return im * HDK ** 2


def g_epi():
    p, x, y, m = fine_head()
    f = sinus(x, y)
    px, py = np.meshgrid(HP, HP)
    fp = sinus(px, py)
    per = 1 / (N * T_LINE)
    inside = (px / .078) ** 2 + (py / .098) ** 2 < 1
    out = [f"echo-planar head: line {1e3 * T_LINE:.2f} ms, {N} lines, {per:.2f} Hz per pixel in the phase direction",
           f"field of the air sphere in the head: {fp[inside].min():.0f} to {fp[inside].max():.0f} Hz",
           f"largest shift {f.max() / per:.1f} pixels = {1e3 * HPIX * f.max() / per:.1f} mm; fat {FAT / per:.1f} pixels"]
    true, up, down = epi(m, 0 * f, p), epi(m, f, p, 1), epi(m, f, p, -1)
    fast = epi(m, f, p, 1, skip=3)
    where = inside & (abs(px) < .04) & (py > .02)
    (fix, grow), (fix2, grow2), (fix3, _) = undo(up, fp / per), undo(down, -fp / per), undo(fast, fp / per / 3)
    w1, w2 = 1 / np.maximum(grow, .05), 1 / np.maximum(grow2, .05)   # a compressed place has little to say
    w1, w2 = 1 / w1, 1 / w2
    both = (fix * w1 + fix2 * w2) / (w1 + w2)
    out.append("difference of the magnitude in the front of the head (%):")
    for name, short, im in (("up", "up", abs(up)), ("down", "down", abs(down)), ("R = 3", "fast", abs(fast)), ("up, field map", "fixed", fix),
                            ("down, field map", "fixed2", fix2), ("up and down, weight 1 + du/dy", "both", both), ("R = 3, field map", "fast-fixed", fix3)):
        out.append(f"  {name}: {100 * far(im, abs(true), where):.0f}")
        write_image(f"ch45-epi-{short}.png", im)
    write_image("ch45-epi-true.png", abs(true))
    simple = abs(epi_conjugate(m, f, p, fp))
    near = inside & (np.hypot(px, py - AIR["y"]) < .03)
    for name, zone in (("front", where), ("within 30 mm of the sinus", near)):
        out.append(f"  conjugate phase, {name}: none {100 * far(abs(up), abs(true), zone):.0f}, simple sum {100 * far(simple, abs(true), zone):.0f}, "
                   f"times 1 + du/dy {100 * far(simple * np.maximum(grow, 0), abs(true), zone):.0f}")
    for name, g in (("up", grow), ("down", grow2)):
        out.append(f"  {name}: 1 + du/dy from {g[inside].min():.2f} to {g[inside].max():.2f}, folded pixels {np.sum(g[inside] <= 0)}")
    write_csv("ch45-epi-line.csv", ("y", "f", "up", "down"),
              [(round(float(1e3 * v), 2), round(float(sinus(0., v)), 2), round(float(1e3 * (v + HPIX * sinus(0., v) / per)), 2),
                round(float(1e3 * (v - HPIX * sinus(0., v) / per)), 2)) for v in np.arange(-.1, .1001, .002)])
    for thick in (.005, .002):                      # signal loss: field over the thickness of the slice
        spread = float(sinus(0., AIR["y"], AIR["h"] - thick / 2) - sinus(0., AIR["y"], AIR["h"] + thick / 2))
        for te in (.030, .015):
            out.append(f"  slice {1e3 * thick:.0f} mm above the sinus: field changes by {spread:.0f} Hz; gradient echo {1e3 * te:.0f} ms: "
                       f"{spread * te:.2f} turns, signal {abs(np.sinc(spread * te)):.2f}")
    out.append(f"  even field of 0.5 uT: {.5e-6 * GAMMA:.1f} Hz, {.5e-6 * GAMMA / per:.2f} pixels")
    write_output(__file__, "g_epi", out)


# ------------------------------------------------------------------ h: the bench magnet
@functools.lru_cache(maxsize=None)
def bench_field():
    """df (Hz) of the example magnet of chapters 26 and 27 in the plane across the bore: y up, z along B0.
    f(z, y, 0): before shimming; f(z, y, 1): after it."""
    from ch27.harmonics import basis, fit
    folder = os.path.dirname(HERE)
    maps = [np.loadtxt(os.path.join(folder, a, b), delimiter=",", skiprows=1)
            for a, b in (("ch26", "field_map.csv"), ("ch27", "field_map_shimmed.csv"))]
    c = [fit(t[:, :3] * 1e-3, t[:, 4], 8) for t in maps]
    rest = max(np.max(abs(basis(t[:, :3] * 1e-3, 8)[0] @ v - t[:, 4])[np.linalg.norm(t[:, :3], axis=1) < 65]) for t, v in zip(maps, c))
    centre = [(basis(np.zeros((1, 3)), 8)[0] @ v)[0] for v in c]

    known = {}

    def f(z, y, which=0):
        key = (z.shape, z.tobytes()[:64], which)    # the same grid is asked for several times
        if key not in known:
            known[key] = work(z, y, which)
        return known[key]

    def work(z, y, which):
        if z.size > 20000:                          # order 8 is smooth: 41 x 41 points and a spline are exact to 0.1 Hz
            g = np.linspace(z.min(), z.max(), 41)
            zz, yy = np.meshgrid(g, g)
            return RectBivariateSpline(g, g, work(zz, yy, which), kx=5, ky=5)(y[:, 0], z[0])
        q = np.stack([np.zeros(z.size), y.ravel(), z.ravel()], axis=1)
        return ((basis(q, 8)[0] @ c[which] - centre[which]) * 1e-3 * GAMMA).reshape(z.shape)
    return f, rest


BP, BN = .002, 64                                   # pixel (m) and lines of the bench
RODS = [(z * 1e-3, y * 1e-3) for z in range(-45, 46, 15) for y in range(-45, 46, 15) if math.hypot(z, y) < 48]
BENCH_NOISE = .03                                   # of one part of a pixel at 312.5 Hz per pixel, water = 1


def bench_object(z, y):
    """a disc of water, 112 mm wide, with empty rods of 8 mm every 15 mm"""
    m = (np.hypot(z, y) <= .056) * 1.0
    for a, b in RODS:
        m -= np.hypot(z - a, y - b) <= .004
    return m


def bench_scan(band, df, noise=0.0, seed=9):
    """spin echo, one line per excitation, readout along z with `band` Hz per pixel. df: function of (z, y)."""
    fine = 8
    p = fine_axis(BN, BP, fine)
    z, y = np.meshgrid(p, p)
    m, d = bench_object(z, y), df(z, y)
    ky, kz = centred(BN) / (BN * BP), centred(2 * BN) / (2 * BN * BP)
    ey = np.exp(-2j * np.pi * np.outer(ky, p))
    out = np.zeros((BN, 2 * BN), complex)
    for j, k in enumerate(kz):                      # kz is passed at the time kz * pixel / band after the echo
        out[:, j] = ey @ ((m * np.exp(-2j * np.pi * d * k * BP / band)) @ np.exp(-2j * np.pi * k * p))
    out *= (BP / fine) ** 2
    cell = 1 / (BN * BP) / (2 * BN * BP)
    rng = np.random.default_rng(seed)
    out += noise / math.sqrt(out.size) / cell * (rng.standard_normal(out.shape) + 1j * rng.standard_normal(out.shape))
    return picture(out, cell, 1)[:, BN // 2:BN // 2 + BN]


def h_bench():
    f, rest = bench_field()
    zz, yy = np.meshgrid(centred(BN) * BP, centred(BN) * BP)
    body = np.hypot(zz, yy) < .054
    out = [f"fit of the two maps up to order 8: largest rest inside 65 mm {1e3 * rest:.2f} uT = {rest * 1e-3 * GAMMA:.0f} Hz"]
    true = abs(bench_scan(1e9, lambda z, y: 0 * z))
    write_image("ch45-bench-true.png", true, 1.5)
    rng = np.random.default_rng(1)
    for which, state in ((0, "before shimming"), (1, "after shimming")):
        g_ = f(zz, yy, which)
        out.append(f"{state}: field in the disc {g_[body].min():.0f} to {g_[body].max():.0f} Hz")
        for band in (312.5, 78.125):
            noise = BENCH_NOISE * math.sqrt(band / 312.5)
            im = abs(bench_scan(band, lambda z, y: f(z, y, which), noise))
            fixed, grow = (v.T for v in undo(im.T, (g_ / band).T))
            rough = g_ + 15 * rng.standard_normal(g_.shape)
            noisy = undo(im.T, (rough / band).T)[0].T
            flat = gaussian_filter(rough, 2)
            smooth = undo(im.T, (flat / band).T)[0].T
            g = grow[body]
            out.append(f"  {band:.0f} Hz per pixel ({1e3 * band / (GAMMA * BP):.2f} mT/m, {1e3 / band:.1f} ms): shift {g_[body].min() / band:+.1f} to "
                       f"{g_[body].max() / band:+.1f} pixels; 1 + du/dz {g.min():.2f} to {g.max():.2f}; folded {np.sum(g <= 0)} of {g.size}; "
                       f"below one half {100 * np.mean(g < .5):.0f} %")
            out.append(f"    difference (%): noise alone {100 * far(abs(bench_scan(1e9, lambda z, y: 0 * z, noise)), true, body):.0f}, as it is "
                       f"{100 * far(im, true, body):.0f}, corrected {100 * far(fixed, true, body):.0f}, map with 15 Hz noise {100 * far(noisy, true, body):.0f}, the same map smoothed "
                       f"{100 * far(smooth, true, body):.0f}; rest of the smoothed map {np.sqrt(np.mean((flat - g_)[body] ** 2)):.1f} Hz")
            write_image(f"ch45-bench-{which}-{band:.0f}.png", im, 1.5)
            write_image(f"ch45-bench-{which}-{band:.0f}-fixed.png", fixed, 1.5)
    g_ = f(zz, yy, 0)[body]
    out.append(f"slice with 10 mT/m: 426 Hz per mm; the field before shimming moves the slice by {g_.min() / 425.77:+.1f} to {g_.max() / 425.77:+.1f} mm")
    for name, g_, r, b0 in (("bench, 10 mT/m, 10 cm", .010, .1, .05), ("bench, 3.67 mT/m, 5 cm", .00367, .05, .05), ("3 T, 45 mT/m, 20 cm", .045, .2, 3)):
        df = GAMMA * (g_ * r) ** 2 / (2 * b0)
        out.append(f"concomitant field, {name}: {df:.1f} Hz, shift in the readout {1e3 * df / (GAMMA * g_):.2f} mm")
    out.append(f"coil 1 mm off centre, 45 mT/m: {.045e-3 * GAMMA:.0f} Hz while it is on, shift in the readout 1.00 mm")
    write_output(__file__, "h_bench", out)


# ------------------------------------------------------------------ i: did the correction invent something?
def i_invent():
    s = Scan()
    n, m = s.lines(), s.samples()
    d, cell = belly(s)
    sigma = s.pixel_noise() / math.sqrt(n * m) / cell
    middle = (slice(n // 2 - 12, n // 2 + 12), slice(m // 2 - 24, m // 2 + 24))
    out = ["data calculated from the corrected object and compared with the raw data: mean square of the rest over the noise"]
    for name, change, water in (("right model", {}, WATER), ("vessel taken as steady", {"beat": 0.0}, WATER), ("dark ellipse filled", {}, [WATER[0], WATER[1], WATER[3]])):
        rest = abs(d - belly(replace(s, noise=0, **change), water=water)[0]) ** 2 / (2 * sigma ** 2)
        out.append(f"  {name}: all samples {rest.mean():.3f}, central 24 lines x 48 samples {rest[middle].mean():.2f}")
    out.append(f"  usual scatter of these means: {1 / math.sqrt(d.size):.4f} and {1 / math.sqrt(24 * 48):.3f}")
    e = belly(replace(s, noise=0), water=[*WATER[:3], (.02, *WATER[3][1:])])[0] - belly(replace(s, noise=0), water=WATER[:3])[0]
    e = abs(e) ** 2 / (2 * sigma ** 2)
    out.append(f"  a spot of 0.02 (the noise of one pixel): adds {e.mean():.5f} to the first mean, {e[middle].mean():.3f} to the second")
    write_output(__file__, "i_invent", out)


# ------------------------------------------------------------------ j: the plan of experiments
SPOTS = {"A": (-.095, .035), "B": (-.030, -.0033), "C": (-.065, .053)}


def predicted(cause, spot, scan: Scan):
    """Where a spot seen in the first picture must stand in another scan, if `cause` is right."""
    x, y = spot
    first = Scan()
    if cause == "real":
        return x, y
    if cause == "ghost":
        sy = y - ghost_shift(PULSE, first.tr, first.fov())
        g = ghost_shift(PULSE, scan.tr, scan.fov())
        return (x, sy + g) if scan.phase == "y" else (x + g, sy)
    sx, d = x - FAT / first.band * PIX, FAT / scan.band * PIX
    return (sx + d, y) if scan.phase == "y" else (sx, y + d)


LEFT = .10                                          # assumed: part of the fat signal left by the fat-selective pulse
TESTS = {"swap": Scan(phase="x"), "tr150": Scan(tr=.150), "band400": Scan(band=400)}


def j_plan():
    first = show(Scan())
    write_image("ch45-scene.png", abs(first), 1.0)
    partner = VESSEL[2] - .03072
    out = ["first picture: " + ", ".join(f"{k} {value(first, *v):.2f}" for k, v in SPOTS.items()) + f"; liver {value(first, -.060, .010):.2f}",
           f"  partner of B at y = {1e3 * partner:.1f} mm: {value(first, VESSEL[1], partner):.2f}, muscle on the other side {value(first, .035, partner):.2f}"]
    for test, scan in TESTS.items():
        im = show(scan)
        n, m = im.shape
        write_image(f"ch45-test-{test}.png", abs(im), 1.0)
        out.append(f"test {test}: {scan.lines()} lines, {scan.lines() * scan.tr:.1f} s, noise {scan.pixel_noise():.3f}, liver {value(im, -.060, .010):.2f}")
        for k, spot in SPOTS.items():
            row = []
            for cause in ("real", "ghost", "fat"):
                q = predicted(cause, spot, scan)
                row.append(f"{cause} ({1e3 * q[0]:.0f}, {1e3 * q[1]:.0f}) {value(im, *q):.2f}")
            out.append(f"   {k}: " + "; ".join(row))
    im = show(TESTS["swap"], fats=[(a * LEFT, *v) for a, *v in FATS])
    out.append(f"swap with a fat-selective pulse that leaves {LEFT:.2f}: C at (-56, 44) {value(im, *predicted('fat', SPOTS['C'], TESTS['swap'])):.2f}, A {value(im, *SPOTS['A']):.2f}")
    arm = ARMS[1]
    wide = Scan(phase="x", over=240 / 176)
    out.append(f"swap: the arm at {1e3 * arm[1]:.0f} mm folds to {1e3 * wrap(arm[1], .352):.0f} mm; without folding "
               f"{math.ceil(2 * (arm[1] + arm[3]) / PIX)} lines are needed; {wide.lines()} lines last {wide.lines() * wide.tr:.0f} s")
    for late in (0, .25, .5):
        im = show(Scan(late=late))
        out.append(f"peak of the pulse {late:.2f} of a period away from the central line: value at B {value(im, *SPOTS['B']):.2f}")
    trig = show(Scan(beat=0.0, band=400))
    out.append(f"every line at the same time of the beat, 400 Hz: A {value(trig, *SPOTS['A']):.2f}, B {value(trig, *SPOTS['B']):.2f}, C at "
               f"({1e3 * predicted('fat', SPOTS['C'], Scan(band=400))[0]:.0f}, 53) {value(trig, *predicted('fat', SPOTS['C'], Scan(band=400))):.2f}; "
               f"one line per beat: {128 / PULSE:.0f} s")
    write_image("ch45-answer.png", abs(trig), 1.0)
    write_output(__file__, "j_plan", out)


SETTINGS = {"again": Scan(), "swap": Scan(phase="x"), "band x4": Scan(band=400), "TR 150": Scan(tr=.15), "wide phase": Scan(over=1.5),
            "reverse": Scan(), "fat pulse": Scan()}
CAUSES = ("real", "ghost", "fat", "field", "fold")    # what can make a round spot


def signature(cause, test):
    """mm to the right, mm up, strength ratio of a spot between the first picture and the test, if `cause` made it.
    field: 434 Hz of field error in one place, sign as for fat. fold: something 180 mm from the centre along the phase
    direction. A foreign wave makes a line and a spark makes stripes: the first picture excludes them."""
    a, b, far_ = Scan(), SETTINGS[test], .180
    turn = -1 if test == "reverse" else 1
    mm = 1e3 * PIX
    if cause == "ghost":
        g0, g1 = 1e3 * ghost_shift(PULSE, a.tr, a.fov()), 1e3 * ghost_shift(PULSE, b.tr, b.fov())
        return (0., g1 - g0, 1.) if b.phase == "y" else (g1, -g0, 1.)
    if cause in ("fat", "field"):
        d0, d1 = mm * FAT / a.band, turn * mm * FAT / b.band
        s = LEFT if cause == "fat" and test == "fat pulse" else 1.
        return (d1 - d0, 0., s) if b.phase == "y" else (-d0, d1, s)
    if cause == "fold":
        p0 = 1e3 * wrap(far_, a.fov())
        return (0., 1e3 * wrap(far_, b.fov()) - p0, 1.) if b.phase == "y" else (0., 1e3 * far_ - p0, 0.)
    return 0., 0., 1.


def told(c1, c2, tests):
    """at least one test moves the two spots more than two pixels apart, or one fades below half of the other"""
    for t in tests:
        a, b = signature(c1, t), signature(c2, t)
        if math.hypot(a[0] - b[0], a[1] - b[1]) > 4 or min(a[2], b[2]) < .5 * max(a[2], b[2]):
            return True
    return False


def j_tests():
    pairs = list(itertools.combinations(CAUSES, 2))
    out = [f"{len(CAUSES)} causes, {len(pairs)} pairs; pairs that one test tells apart"]
    out += [f"  {t}: {sum(told(a, b, (t,)) for a, b in pairs)}" for t in SETTINGS]
    for size in (2, 3):
        rank = sorted(((sum(told(a, b, s) for a, b in pairs), s) for s in itertools.combinations(SETTINGS, size)), key=lambda v: -v[0])
        out.append(f"best sets of {size}: " + "; ".join(f"{v} {s}" for v, s in rank[:7]))
    s = ("swap", "TR 150", "band x4")
    out.append(f"the three of the scene: {sum(told(a, b, s) for a, b in pairs)}; not told apart: "
               + ", ".join(f"{a}-{b}" for a, b in pairs if not told(a, b, s)))
    out.append("signatures (mm to the right, mm up, strength):")
    for c in CAUSES:
        out.append(f"  {c}: " + "; ".join(f"{t} ({', '.join(f'{v:.1f}' for v in signature(c, t))})" for t in SETTINGS))
    write_output(__file__, "j_tests", out)


# ------------------------------------------------------------------ k: spiral readout, conjugate phase
def uneven(x, y):
    """a field left after shimming (Hz): order 1 and 2, assumed size"""
    return 60 * y / .1 + 40 * (x ** 2 - y ** 2) / .01


def k_spiral():
    """One spiral arm with 32 turns that lasts as long as the arm of chapter 15 and passes equal areas in equal times. The
    head of lesson g, once with a smooth field and once with the field of the sinus."""
    length, count = read("ch15", "clinical_spiral_time"), 9000
    u = (np.arange(count) + .5) / count
    theta = np.pi * N * np.sqrt(u)
    k = theta / (2 * np.pi) * HDK
    kx, ky, t = k * np.cos(theta), k * np.sin(theta), u * length
    w = np.pi * (N * HDK / 2) ** 2 / count
    p, _, _, m = fine_head()
    step = 4
    q = p.reshape(-1, step).mean(1)
    mm = m.reshape(len(q), step, len(q), step).mean((1, 3)) * (q[1] - q[0]) ** 2
    qx, qy = np.meshgrid(q, q)
    px, py = np.meshgrid(HP, HP)
    inside = (px / .078) ** 2 + (py / .098) ** 2 < 1
    blocks = np.array_split(np.arange(count), 300)  # the phase of the field is frozen for 0.09 ms

    def waves(block, axis, sign):
        return np.exp(sign * 2j * np.pi * np.outer(kx[block], axis)), np.exp(sign * 2j * np.pi * np.outer(ky[block], axis))

    def signal(df):
        d = np.zeros(count, complex)
        for b in blocks:
            ex, ey = waves(b, q, -1)
            d[b] = np.einsum("ij,ij->i", ey @ (mm * np.exp(-2j * np.pi * df * t[b].mean())), ex)
        return d

    def adjoint(v, df=None):
        im = np.zeros((N, N), complex)
        for b in blocks:
            ex, ey = waves(b, HP, 1)
            part = ey.T @ ((v * w)[b][:, None] * ex)
            im += part if df is None else part * np.exp(2j * np.pi * df * t[b].mean())
        return im
    good = adjoint(signal(0 * qx))
    write_image("ch45-spiral-good.png", abs(good) * inside)
    out = [f"spiral {1e3 * length:.1f} ms; difference of the magnitude in the head (%)"]
    for name, field, zone in (("smooth", uneven, inside), ("sinus", sinus, inside & (np.hypot(px, py - AIR["y"]) < .03))):
        d, fp = signal(field(qx, qy)), field(px, py)
        lo, hi = fp[inside].min(), fp[inside].max()
        plain, exact = adjoint(d), adjoint(d, fp)
        where = "head" if name == "smooth" else "within 30 mm of the sinus"
        out.append(f"{name} field, {lo:.0f} to {hi:.0f} Hz, {(hi - lo) * length:.1f} turns; {where}: no correction "
                   f"{100 * far(abs(plain), abs(good), zone):.0f}, conjugate phase {100 * far(abs(exact), abs(good), zone):.0f}")
        if name == "sinus":
            break
        tt = np.linspace(0, length, 200)
        for few in (2, 3, 5, 7, 9):
            base = np.linspace(lo, hi, few)
            c = np.linalg.lstsq(np.exp(2j * np.pi * np.outer(tt, base)),
                                np.exp(2j * np.pi * np.outer(tt, np.clip(fp, lo, hi).ravel())), rcond=None)[0].reshape(few, N, N)
            im = sum(c[j] * adjoint(d * np.exp(2j * np.pi * base[j] * t)) for j in range(few))
            out.append(f"  {few} base frequencies: {100 * far(abs(im), abs(exact), inside):.1f} % away from the pixel-by-pixel sum")
        write_image("ch45-spiral-plain.png", abs(plain) * inside)
        write_image("ch45-spiral-fixed.png", abs(exact) * inside)
    write_output(__file__, "k_spiral", out)


def handover():
    per = 1 / (N * T_LINE)
    c = "computed in companion/ch45/artifacts.py"
    publish("ch45", {
        "head_epi_phase_bandwidth": dict(value=round(per, 2), unit="Hz/px", note="64 lines, 0.52 ms between them, no parallel imaging", tag="computed", source=c, retrieved="2026-12-24"),
        "head_epi_shift_150hz": dict(value=round(150 / per, 2), unit="px", note="displacement along the phase direction for 150 Hz", tag="computed", source=c, retrieved="2026-12-24"),
        "vessel_ghost_shift": dict(value=round(1e3 * ghost_shift(PULSE, .120, .256), 1), unit="mm", note="1.0 Hz, one line every 120 ms, field of view 256 mm", tag="computed", source=c, retrieved="2026-12-24"),
        "vessel_beat": dict(value=BEAT, unit="1", note="assumed: the vessel signal is a (1 + 0.55 cos)", tag="assumed", source="example of chapter 45", retrieved="2026-12-24"),
        "fat_shift_100hz_per_pixel": dict(value=round(1e3 * PIX * FAT / 100, 1), unit="mm", note="3 T, pixel 2 mm", tag="computed", source=c, retrieved="2026-12-24"),
        "spiral_base_frequencies": dict(value=7, unit="1", note="1 % from the exact conjugate phase sum; 25.8 ms, 130 Hz spread", tag="computed", source=c, retrieved="2026-12-24"),
    })


LESSONS = (a_rows, b_eight, c_breath, d_head, d_trigger, e_readout, f_added, g_epi, h_bench, i_invent, j_plan, j_tests, k_spiral, handover)

if __name__ == "__main__":
    for lesson in LESSONS:
        if len(sys.argv) < 2 or lesson.__name__ in sys.argv[1:]:
            print("==", lesson.__name__)
            lesson()
