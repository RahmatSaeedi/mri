"""Chapter 44: from the numbers of k-space to a picture, on a grid and off it. Run it to write every number and plot:

    python companion/ch44/recon.py

Signs of the book: s(k) = integral of rho(r) exp(-i 2 pi k r); a picture is the sum of s(k) w exp(+i 2 pi k r).
Lengths in m, k in turns per metre. A picture array has y as its first index, both rising from -N/2 pixels.
All data are simulated from the exact transform of discs. No relaxation and no field error is in them.
"""
from __future__ import annotations

import math
import os
import sys

import numpy as np
from scipy.special import i0, jv

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import keep, publish, read, write_csv, write_output  # noqa: E402
from ch13.kspace import FOV, N, TR, disc  # noqa: E402

DK = read("ch13", "bench_k_step")                 # 7.8125 turns per metre
KMAX = read("ch13", "bench_k_max")                # 250
NR = 2 * N                                        # samples of one readout: the receiver of chapter 36 oversamples twice
SPOKES = 101                                      # pi N / 2, rounded up (chapter 13)
SEED = 44
NOISE_PICTURE = 0.04                              # assumed: noise (one part) of the line picture; water is 1

# phantom drawn by Zohreh: x, y, radius (m), signal added to that of the water around it (water = 1)
BIG, EMPTY = (-.020, .018, .012, .5), (.022, .016, .008, -1.0)
PHANTOM = [(0, 0, .050, 1.0), BIG, EMPTY, (-.024, -.014, .004, .8),
           (.022, -.018, .0015, 2.0), (.027, -.018, .0015, 2.0),
           (-.00125, -.030, .001, 4.0), (.00125, -.030, .001, 4.0)]


def signal(kx, ky):
    return sum(a * math.pi * r * r * disc(kx, ky, x, y, r) for x, y, r, a in PHANTOM)


def centred(n):
    return np.arange(n) - n // 2


def pixels(n=N, fov=FOV):
    x = centred(n) * fov / n
    return np.meshgrid(x, x)


X, Y = pixels()
AX = X[0]                                          # coordinates of columns and rows
INSIDE = np.hypot(X, Y) < .055


# [start: lines]
def picture_from_lines(data, dkx, dky):
    """data[ky, kx], both rising from -K/2. k = 0 goes first,
    then the inverse FFT, then x = 0 goes to the middle."""
    a = np.fft.ifftshift(data)
    a = np.fft.ifft2(a) * a.size * dkx * dky
    return np.fft.fftshift(a)
# [end: lines]


def line_file():
    """64 lines of 128 samples: kx step DK/2, so the picture is 256 mm wide."""
    kx, ky = np.meshgrid(centred(NR) * DK / 2, centred(N) * DK)
    return kx, ky, signal(kx, ky)


def crop(im, n=N):
    lo = [s // 2 - n // 2 for s in im.shape]
    return im[lo[0]:lo[0] + n, lo[1]:lo[1] + n]


def spokes(count=SPOKES, nr=NR, centre=1 / 6):
    """Points and weights of full spokes through the centre. A ring of radius m h has the area 2 pi m h^2 and is
    shared by 2 * count samples. centre = 1/4: area of the disc of radius h/2; 1/6: see derivation 3."""
    h = 2 * KMAX / nr
    k = centred(nr) * h
    angle = np.arange(count) * np.pi / count
    w = np.pi * abs(k) * h / count
    w[nr // 2] = np.pi * h * h * centre / count
    return np.outer(np.cos(angle), k), np.outer(np.sin(angle), k), np.tile(w, (count, 1))


# [start: exact]
def exact_sum(data, kx, ky, x, y):
    """Sum of data * exp(+i 2 pi k r) for every picture point.
    x, y: coordinates of the columns and of the rows.
    data already carries its density weights."""
    ex = np.exp(2j * np.pi * np.outer(x, kx.ravel()))
    ey = np.exp(2j * np.pi * np.outer(y, ky.ravel()))
    return (ey * data.ravel()) @ ex.T
# [end: exact]


def at_points(data, kx, ky, x, y):
    """The same sum for a list of points."""
    return np.array([np.sum(data * np.exp(2j * np.pi * (kx * a + ky * b))) for a, b in zip(x, y)])


def bessel_shape(width, alpha):
    """Shape parameter of the Kaiser-Bessel kernel (Beatty and others 2005); tested in h_kernel."""
    return math.pi * math.sqrt((width / alpha) ** 2 * (alpha - .5) ** 2 - .8)


# [start: kernel]
def kernel(u, width, beta):
    """Kaiser-Bessel kernel; u and width in steps of the fine grid."""
    inside = np.maximum(0, 1 - (2 * u / width) ** 2)
    return np.where(abs(u) <= width / 2, i0(beta * np.sqrt(inside)), 0)


def kernel_transform(x, width, beta):
    """Its Fourier transform; x as a fraction of the wide field of view."""
    a = np.sqrt(beta ** 2 - (np.pi * width * x) ** 2 + 0j)
    return np.real(width * np.sinh(a) / a)
# [end: kernel]


# [start: grid]
def gridding(data, kx, ky, n=N, fov=FOV, alpha=2, width=4):
    """Spread, inverse FFT, cut out the middle, divide.
    data already carries its density weights."""
    size, beta = int(round(alpha * n)), bessel_shape(width, alpha)
    u = kx.ravel() * fov * alpha        # in steps of the fine grid
    v = ky.ravel() * fov * alpha
    grid = np.zeros((size, size), complex)
    first_u, first_v = np.ceil(u - width / 2), np.ceil(v - width / 2)
    for i in range(int(width) + 1):
        for j in range(int(width) + 1):
            c = (kernel(first_u + i - u, width, beta)
                 * kernel(first_v + j - v, width, beta))
            row = (first_v + j).astype(int) % size
            col = (first_u + i).astype(int) % size
            np.add.at(grid, (row, col), data.ravel() * c)
    wide = np.fft.fftshift(np.fft.ifft2(grid)) * size ** 2
    x = centred(size) / size
    fall = kernel_transform(x, width, beta)
    return crop(wide / np.outer(fall, fall), n)
# [end: grid]


def sampling(image, kx, ky, alpha=2, width=6):
    """The way back, picture -> samples: every step of `gridding` transposed (the adjoint without weights)."""
    n = image.shape[0]
    size, beta = int(round(alpha * n)), bessel_shape(width, alpha)
    fall = kernel_transform(centred(size) / size, width, beta)
    lo = size // 2 - n // 2
    wide = np.zeros((size, size), complex)
    wide[lo:lo + n, lo:lo + n] = image
    grid = np.fft.fft2(np.fft.ifftshift(wide / np.outer(fall, fall)))
    u, v = kx.ravel() * FOV * alpha, ky.ravel() * FOV * alpha
    out = np.zeros(u.size, complex)
    a, b = np.ceil(u - width / 2), np.ceil(v - width / 2)
    for i in range(int(width) + 1):
        for j in range(int(width) + 1):
            c = kernel(a + i - u, width, beta) * kernel(b + j - v, width, beta)
            out += c * grid[(b + j).astype(int) % size, (a + i).astype(int) % size]
    return out.reshape(kx.shape)


def rounded(data, kx, ky, how, n=N):
    """Every sample goes to the nearest grid point. how: 'sum' adds, 'mean' averages the samples of a point."""
    i, j = np.rint(kx / DK).astype(int) + n // 2, np.rint(ky / DK).astype(int) + n // 2
    ok = (i >= 0) & (i < n) & (j >= 0) & (j < n)
    g, c = np.zeros((n, n), complex), np.zeros((n, n))
    np.add.at(g, (j[ok], i[ok]), data[ok])
    np.add.at(c, (j[ok], i[ok]), 1)
    if how == "mean":
        g = np.where(c > 0, g / np.maximum(c, 1), 0)
    return picture_from_lines(g, DK, DK), c


ROI_BIG = np.hypot(X - BIG[0], Y - BIG[1]) < .008
ROI_WATER = (np.hypot(X, Y) < .012) & (np.hypot(X - BIG[0], Y - BIG[1]) > .016)
ROI_EMPTY = np.hypot(X - EMPTY[0], Y - EMPTY[1]) < .004
ROI_RIM = (np.hypot(X, Y) > .036) & (np.hypot(X, Y) < .044) & (X > 0) & (abs(Y) < .004)


def ratios(im):
    """big tube, empty tube, rim: each over the water near the centre; magnitudes of the pixels are averaged."""
    a = abs(im)
    w = a[ROI_WATER].mean()
    return a[ROI_BIG].mean() / w, a[ROI_EMPTY].mean() / w, a[ROI_RIM].mean() / w


def far(a, b, where=INSIDE):
    """root of the mean squared difference over that of b"""
    return math.sqrt(np.sum(abs(a - b)[where] ** 2) / np.sum(abs(b)[where] ** 2))


def disc_target():
    """What data inside the circle |k| < KMAX can give: a complete grid without its corners."""
    kx, ky = np.meshgrid(centred(N) * DK, centred(N) * DK)
    return picture_from_lines(signal(kx, ky) * (np.hypot(kx, ky) < KMAX), DK, DK)


def write_image(name, im, top=2.0, low=0.0):
    im = np.clip(np.real(im), low, top)
    ny, nx = im.shape
    write_csv(name, ("x", "y", "v"), [(i, j, round(float(im[j, i]), 3)) for j in range(ny) for i in range(nx)])


def noise_sigma():
    """noise of one part of one sample that gives NOISE_PICTURE in the line picture"""
    return NOISE_PICTURE / (math.sqrt(N * NR) * DK * DK / 2)


def noisy_files():
    rng = np.random.default_rng(SEED)
    s = noise_sigma()

    def add(d):
        return d + s * (rng.standard_normal(d.shape) + 1j * rng.standard_normal(d.shape))
    kx, ky, d = line_file()
    qx, qy, w = spokes()
    return (kx, ky, add(d)), (qx, qy, w, add(signal(qx, qy)))


README = """Chapter 44: two raw files of one phantom (simulated, bench machine).

file1_lines.csv   64 lines of 128 samples. Order: the 128 samples of the first line (ky = -250), then the next line.
                  kx starts at -250 and rises by 3.90625; ky rises by 7.8125.
file2_spokes.csv  101 spokes of 128 samples. Order: the 128 samples of the first spoke, then the next spoke.
                  Spoke number n (from 0) has the angle n * 180/101 degrees, measured from the kx axis.
                  Its first sample lies at -250 along the spoke, the step is 3.90625, the last lies at +246.09.
Columns           kx, ky: turns per metre. re, im: signal in square millimetres
                  (water has the signal 1 per square millimetre of its cross-section).
Sign              s(k) = integral of rho(r) exp(-i 2 pi k r).
Noise             normal, independent, the same in every part of every sample: {sigma:.2f} square millimetres.
Seed              numpy default_rng({seed}): first all of file 1 (re, then im), then all of file 2.
Phantom           signal of the water 1. Discs: x, y, radius in millimetres, signal inside
{tubes}
Not included      signal loss during the readout, field error, gradient delay.
"""
DATA = os.path.join(HERE, "data")


def write_files():
    """Both raw files as text, for the reader and for later chapters."""
    os.makedirs(DATA, exist_ok=True)
    (kx, ky, a), (qx, qy, _, b) = noisy_files()
    for name, u, v, d in (("file1_lines.csv", kx, ky, a), ("file2_spokes.csv", qx, qy, b)):
        rows = [f"{p:.4f},{q:.4f},{z.real * 1e6:.2f},{z.imag * 1e6:.2f}"
                for p, q, z in zip(u.ravel(), v.ravel(), d.ravel())]
        keep(os.path.join(DATA, name), "kx,ky,re,im\n" + "\n".join(rows) + "\n")
    tubes = "\n".join(f"                  {1e3 * x:7.2f} {1e3 * y:7.2f} {1e3 * r:6.2f}  {(0 if i == 0 else 1) + a:.1f}"
                      for i, (x, y, r, a) in enumerate(PHANTOM))
    keep(os.path.join(DATA, "readme.txt"), README.format(sigma=noise_sigma() * 1e6, seed=SEED, tubes=tubes))


def read_file(name, samples=NR):
    """kx, ky, data (in square metres) of one of the two files; one row of the arrays is one readout."""
    t = np.loadtxt(os.path.join(DATA, name), delimiter=",", skiprows=1)
    return tuple(c.reshape(-1, samples) for c in (t[:, 0], t[:, 1], (t[:, 2] + 1j * t[:, 3]) * 1e-6))


def ratio_error(kx, ky, w, time=1.0):
    """Noise of the ratio big tube / water, from the weight that every sample has in it (no assumption that
    pixels are independent). w: weight of the samples; time: factor on the measuring time."""
    def mean_wave(roi):
        m = np.zeros(kx.shape, complex)
        for x, y in zip(X[roi], Y[roi]):
            m += np.exp(2j * np.pi * (kx * x + ky * y))
        return m / roi.sum()
    g = w * (mean_wave(ROI_BIG) - 1.5 * mean_wave(ROI_WATER))
    return noise_sigma() * math.sqrt(np.sum(abs(g) ** 2) / time)


def repeated_ratios(count=150, seed=11):
    """ratio big tube / water in `count` new noisy versions of both files"""
    rng = np.random.default_rng(seed)
    kx, ky, d = line_file()
    qx, qy, w = spokes()
    e, s, out = signal(qx, qy), noise_sigma(), []
    for _ in range(count):
        n = [s * (rng.standard_normal(v.shape) + 1j * rng.standard_normal(v.shape)) for v in (d, e)]
        out.append((ratios(crop(picture_from_lines(d + n[0], DK / 2, DK)))[0], ratios(gridding((e + n[1]) * w, qx, qy))[0]))
    return np.array(out)


# ------------------------------------------------------------------ outputs, one per lesson
def scene():
    (_, _, lines_), (qx, qy, w, sp) = noisy_files()
    raw = abs(np.fft.ifft2(lines_)) * lines_.size * DK * DK / 2
    write_image("ch44-scene-lines.csv", raw[::-1])                   # viewer: first row on top
    im, count = rounded(sp, qx, qy, "sum")
    a = abs(im) / abs(im)[ROI_WATER].mean()
    write_image("ch44-scene-spokes.csv", a)
    good = crop(picture_from_lines(lines_, DK / 2, DK))
    out = [f"file 1: {lines_.shape}, file 2: {sp.shape}; noise of one part of a sample / s(0): "
           f"{noise_sigma() / abs(signal(np.zeros(1), np.zeros(1))[0]):.2e}",
           f"big tube / water: lines {ratios(good)[0]:.3f}; spokes rounded and added {ratios(im)[0]:.3f}",
           f"empty tube / water: lines {ratios(good)[1]:.3f}; spokes rounded and added {ratios(im)[1]:.3f}",
           f"largest number of samples in one cell {count.max():.0f}"]
    write_output(__file__, "scene", out)


def a_wave():
    k = centred(N) * DK
    kx, ky = np.meshgrid(k, k)
    d = signal(kx, ky)
    full = picture_from_lines(d, DK, DK)
    x = centred(4)
    out = ["one number s = 1 at (1, 0), 4 x 4: row of the picture " + str(np.round(np.exp(2j * np.pi * x / 4), 3)),
           "with its mirror number: " + str(np.round(2 * np.cos(2 * np.pi * x / 4), 3))]
    r = np.maximum(abs(kx), abs(ky)) / DK
    for m in (0, 2, 8, 31):
        part = d * (r <= m + .1)
        im = picture_from_lines(part, DK, DK).real
        out.append(f"square of {2 * m + 1} x {2 * m + 1} numbers: difference from the full picture {100 * far(im, full):.0f} %")
        write_image(f"ch44-build-{m}.csv", im)
    quarter = d * ~((kx > 0) & (ky > 0))
    q = picture_from_lines(quarter, DK, DK)
    ne, sw = (X > 0) & (Y > 0) & INSIDE, (X < 0) & (Y < 0) & INSIDE
    nw, se = (X < 0) & (Y > 0) & INSIDE, (X > 0) & (Y < 0) & INSIDE
    out.append("quarter kx > 0, ky > 0 deleted: difference in the four quarters of the picture (NE NW SW SE) "
               + " ".join(f"{100 * far(q, full, z):.1f}" for z in (ne, nw, sw, se)) + " %")
    out.append("  mean magnitude there " + " ".join(f"{abs(q)[z].mean() / abs(full)[z].mean():.3f}" for z in (ne, nw, sw, se)))
    write_image("ch44-quarter.csv", abs(q))
    bad = d.copy()
    bad[N // 2 + 6, N // 2 + 9] += .25 * d[N // 2, N // 2]
    b = picture_from_lines(bad, DK, DK)
    out.append(f"one number (9, 6) raised by a quarter of s(0): wave of amplitude {.25 * abs(d[N // 2, N // 2]) * DK ** 2:.3f}, "
               f"period {FOV * 1e3 / math.hypot(9, 6):.1f} mm")
    write_image("ch44-spike.csv", abs(b))
    out.append(f"s(0) = {d[N // 2, N // 2].real:.6f} m^2, times DK^2 = {d[N // 2, N // 2].real * DK ** 2:.3f}, "
               f"mean of the picture {full.real.mean():.3f}")
    write_output(__file__, "a_wave", out)


def b_order():
    k = centred(4)
    out = ["4 numbers, k = -2 -1 0 1; one point of amount 1"]
    for x0 in (0, 1):
        s = np.exp(-2j * np.pi * k * x0 / 4)
        rows = {"none": np.fft.ifft(s), "after only": np.fft.fftshift(np.fft.ifft(s)),
                "before and after": np.fft.fftshift(np.fft.ifft(np.fft.ifftshift(s)))}
        out.append(f"point at x = {x0}: file {np.round(s, 3)}")
        out += [f"  {n:17s} {np.round(v.real, 3)}" for n, v in rows.items()]
    n5 = np.arange(5) - 2
    out.append(f"5 numbers {n5}: ifftshift {np.fft.ifftshift(n5)}, fftshift {np.fft.fftshift(n5)}")
    out.append(f"4 numbers {k}: ifftshift {np.fft.ifftshift(k)}, fftshift {np.fft.fftshift(k)}")
    kx, ky, d = line_file()
    good = crop(picture_from_lines(d, DK / 2, DK))
    only = crop(np.fft.fftshift(np.fft.ifft2(d)) * d.size * DK * DK / 2)
    out.append(f"phantom, shift after only: magnitude differs by {np.max(abs(abs(only) - abs(good))):.1e}, "
               f"real part has the sign (-1)^(m+n): {np.max(abs(only * (-1.0) ** (centred(N)[:, None] + centred(N)) - good)):.1e}")

    def halves(im):                                       # average of 2 x 2 pixels
        return (im[::2, ::2] + im[1::2, ::2] + im[::2, 1::2] + im[1::2, 1::2]) / 4
    w = np.hypot(*pixels(N // 2)) < .012
    out.append(f"mean of 2 x 2 complex pixels, water: right order {abs(halves(good))[w].mean():.3f}, "
               f"wrong order {abs(halves(only))[w].mean():.3f}")
    write_image("ch44-chess.csv", only.real[20:44, 12:36], 1.6, -1.6)
    write_output(__file__, "b_order", out)


def c_place():
    kx, ky, d = line_file()
    good = abs(crop(picture_from_lines(d, DK / 2, DK)))
    write_image("ch44-right.csv", good)
    out = [f"file 1: step along kx {DK / 2:.4f} -> {2e3 / DK:.0f} mm, along ky {DK:.4f} -> {1e3 / DK:.0f} mm; "
           f"pixels {2e3 / DK / NR:.1f} and {1e3 / DK / N:.1f} mm"]
    k = centred(N)
    wrong = np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(d))) * DK * DK / 2
    wrong = abs(crop(wrong))
    turned = np.roll(good[::-1, ::-1], 1, axis=(0, 1))
    out.append(f"forward instead of inverse transform: picture turned by 180 degrees about pixel N/2, difference "
               f"{np.max(abs(wrong - turned)):.1e}")
    out.append(f"pixel centres {k[0] * 2} to {k[-1] * 2} mm; frame -65 to +63 mm; with 128 pixels -64.5 to 63.5 mm")
    # move the picture by half a pixel with a phase ramp
    x0 = .001
    p = crop(picture_from_lines(d * np.exp(-2j * np.pi * kx * x0), DK / 2, DK))
    want = signal(kx, ky)
    fine = exact_sum(want * DK * DK / 2, kx, ky, AX - x0, AX)
    out.append(f"ramp exp(-i 2 pi kx 1 mm) moves the picture by +1 mm: difference {np.max(abs(p - fine)):.1e}")
    out.append(f"wrong gradient +5 %: true step {1.05 * DK:.3f} per m, field of view {1e3 / (1.05 * DK):.1f} mm: "
               f"100 mm is drawn as {105.0} mm")
    write_output(__file__, "c_place", out)


WINDOWS = {
    "rectangular": lambda t: np.ones_like(t),
    "Hamming": lambda t: .54 + .46 * np.cos(np.pi * t),
    "Hann": lambda t: .5 + .5 * np.cos(np.pi * t),
    "Blackman": lambda t: .42 + .5 * np.cos(np.pi * t) + .08 * np.cos(2 * np.pi * t),
    "Kaiser 4": lambda t: i0(4 * np.sqrt(np.maximum(0, 1 - t * t))) / i0(4)}


def window_facts(f):
    """width of the point spread function (pixels), overshoot at an edge (%), noise with the same data"""
    t = (np.arange(4000) + .5) / 4000 * 2 - 1
    w = f(t)
    x = np.arange(0, 12, .002)
    h = np.array([np.mean(w * np.cos(np.pi * t * v)) for v in x])
    half = x[np.argmax(h < h[0] / 2)]
    edge = .5 + np.concatenate(([0], np.cumsum((h[1:] + h[:-1]) / 2) * .002))
    return 2 * half, 100 * (edge.max() - 1), math.sqrt(np.mean(w * w))


def partial_fourier():
    """40 of 64 lines (ky = -8 ... 31 steps), an object with a phase; zeros against homodyne."""
    m = 1024
    p = (np.arange(m) + .5) / m * FOV - FOV / 2
    px, py = np.meshgrid(p, p)
    body = sum(a * (np.hypot(px - x, py - y) <= r) for x, y, r, a in PHANTOM) * (FOV / m) ** 2
    wave = np.exp(-2j * np.pi * np.outer(centred(N) * DK, p))
    n = centred(N)[:, None]
    middle, single = abs(n) <= 8, n > 8
    out = ["40 of 64 lines; difference of the magnitude from the picture of all lines (%): zeros, homodyne, no phase step"]
    for name, phase in (("phase rises to 90 deg at the rim", np.pi / 2 * (px ** 2 + py ** 2) / .05 ** 2),
                        ("phase +-90 deg, period 20 mm", np.pi / 2 * np.sin(2 * np.pi * py / .02))):
        d = wave @ (body * np.exp(1j * phase)) @ wave.T
        full = abs(picture_from_lines(d, DK, DK))
        zeros = abs(picture_from_lines(d * (n >= -8), DK, DK))
        smooth = np.angle(picture_from_lines(d * middle, DK, DK))
        twice = picture_from_lines(d * (middle + 2.0 * single), DK, DK)
        homodyne = (twice * np.exp(-1j * smooth)).real
        out.append(f"  {name}: {100 * far(zeros, full):.1f}, {100 * far(homodyne, full):.1f}, {100 * far(twice.real, full):.1f}")
    return out


def d_zeros():
    xs = np.arange(-8, 8.01, .125) * 1e-3
    out, rows = [], [xs * 1e3]
    out.append("close pair, centres x = -1.25 and 1.25 mm: value at a centre, in the middle")
    for name, nx, ny in (("file 1", 1, 1), ("128 lines", 1, 2), ("64 lines, kx to 500", 2, 1), ("both to 500", 2, 2)):
        kx, ky = np.meshgrid(centred(NR * nx) * DK / 2, centred(N * ny) * DK)
        p = at_points(signal(kx, ky) * DK * DK / 2, kx, ky, xs, np.full_like(xs, -.030)).real
        if ny == 1:
            rows.append(p)
        out.append(f"  {name:20s} {p[len(xs) // 2 + 10]:.2f} {p[len(xs) // 2]:.2f}")
    write_csv("ch44-pair.csv", ("x", "a", "b"), zip(*rows))
    dots = xs[::16]
    write_csv("ch44-pair-dots.csv", ("x", "a"), zip(dots * 1e3, rows[1][::16]))
    # zero filling is the same curve
    k = centred(N) * DK
    kx, ky = np.meshgrid(k, k)
    d = signal(kx, ky)
    big = np.zeros((4 * N, 4 * N), complex)
    lo = 2 * N - N // 2
    big[lo:lo + N, lo:lo + N] = d
    z = picture_from_lines(big, DK, DK)
    qx, qy = pixels(4 * N)
    row = np.argmin(abs(qy[:, 0] + .030))
    e = at_points(d * DK * DK, kx, ky, qx[row], qy[row])
    out.append(f"zero filling 64 -> 256 against the sum at the same points: {np.max(abs(e - z[row])):.1e}")
    coarse = picture_from_lines(d, DK, DK)
    out.append(f"every fourth pixel of the fine picture is the coarse picture: {np.max(abs(z[::4, ::4] - coarse)):.1e}")
    for name, f in WINDOWS.items():
        w, o, s = window_facts(f)
        out.append(f"window {name:12s} width {w:.2f} pixel, overshoot {o:4.1f} %, noise {s:.2f}, two directions {s * s:.2f}")
    # noise: sum of n numbers
    rng = np.random.default_rng(3)
    g = rng.standard_normal((400, 64, 64)) + 1j * rng.standard_normal((400, 64, 64))
    for name, norm in (("ifft", "backward"), ("ortho", "ortho")):
        out.append(f"noise 1 in every number, {name}: {np.fft.ifft2(g, norm=norm).real.std():.5f} in every pixel")
    pad = np.zeros((400, 128, 128), complex)
    pad[:, 32:96, 32:96] = g
    im = np.fft.ifft2(np.fft.ifftshift(pad, axes=(1, 2)))
    out.append(f"zero filling to 128: noise times 4 {4 * im.real.std():.5f}; correlation of neighbours "
               f"{np.mean(im[:, :, 1:] * np.conj(im[:, :, :-1])).real / np.mean(abs(im) ** 2):.3f}")
    out += partial_fourier()
    write_output(__file__, "d_zeros", out)


def e_round():
    out = ["one spoke at 35 degrees, units of the grid step; point at (0, 48 mm) = 3/8 of the field of view"]
    c, s = math.cos(math.radians(35)), math.sin(math.radians(35))
    for m in (1, 2, 3):
        a, b = m * c, m * s
        dy = round(b) - b
        out.append(f"  m={m}: ({a:.2f}, {b:.2f}) -> ({round(a)}, {round(b)}), moved ({round(a) - a:+.2f}, {dy:+.2f}), "
                   f"phase error {360 * dy * .375:+.0f} deg, at (0, 8 mm) {360 * dy / 16:+.0f} deg")
    qx, qy, w = spokes()
    d, target = signal(qx, qy), disc_target()
    exact = exact_sum(d * w, qx, qy, AX, AX)
    for how in ("sum", "mean"):
        im, count = rounded(d, qx, qy, how)
        im = im / abs(im)[ROI_WATER].mean()
        t = target / abs(target)[ROI_WATER].mean()
        r = ratios(im)
        out.append(f"rounded, {how}: big {r[0]:.3f} empty {r[1]:.3f} rim {r[2]:.3f}, difference {100 * far(abs(im), abs(t)):.1f} %"
                   f"; outside the phantom {abs(im)[np.hypot(X, Y) > .055].mean():.3f}")
        write_image(f"ch44-round-{how}.csv", abs(im))
    kx, ky = np.meshgrid(centred(N), centred(N))
    out.append(f"samples in the central cell {count.max():.0f}, {100 * count.max() / count.sum():.1f} % of all; "
               f"cells inside the circle {np.sum(np.hypot(kx, ky) < 32)}, empty {np.sum((np.hypot(kx, ky) < 32) & (count == 0))}")
    r = ratios(exact)
    out.append(f"positions kept, weighted, exact sum: big {r[0]:.3f} empty {r[1]:.3f} rim {r[2]:.3f}, "
               f"difference {100 * far(exact, target):.2f} %")
    r = ratios(target)
    out.append(f"grid without corners: big {r[0]:.3f} empty {r[1]:.3f} rim {r[2]:.3f}")
    out.append(f"multiplications of the exact sum {X.size * d.size / 1e6:.0f} million")
    write_output(__file__, "e_round", out)


def centre_limits(target, s0):
    """202 spokes with a sample at both ends (the last ring counts half): how good is the centre 1/6?"""
    out = ["1/h (mm): best centre / (pi h^2), difference (%) with 1/6 and with 1/4"]
    for reach in (.512, .256, .160, .128, .112):
        h, count = 1 / reach, 202
        m = int(round(KMAX * reach))
        k = np.arange(-m, m + 1) * h
        w = np.pi * abs(k) * h / count
        w[[0, -1]] /= 2
        a = np.arange(count) * np.pi / count
        qx, qy = np.outer(np.cos(a), k), np.outer(np.sin(a), k)
        rest = exact_sum(signal(qx, qy) * w, qx, qy, AX, AX)
        c = np.pi * h * h * s0
        best = np.mean((target - rest).real[INSIDE]) / c
        out.append(f"  {1e3 * reach:.0f}: {best:.3f}, {100 * far(rest + c / 6, target):.1f}, {100 * far(rest + c / 4, target):.1f}")
    h = DK / 2
    t = np.linspace(0, 2 * np.pi, 180, endpoint=False)

    def ring(k):
        return np.mean(signal(k * np.cos(t), k * np.sin(t))).real
    q = np.linspace(0, h / 2, 101)
    disc_part = np.trapezoid([2 * np.pi * k * ring(k) for k in q], q) / (np.pi * h * h / 4 * s0)
    excess = 0
    for m in range(1, N + 1):
        q = np.linspace((m - .5) * h, (m + .5) * h, 21)
        excess += 2 * np.pi * m * h * h * ring(m * h) - np.trapezoid([2 * np.pi * k * ring(k) for k in q], q)
    out.append(f"true share of the central disc {disc_part:.3f} of its area rule; all rings together give too much by "
               f"{excess / (np.pi * h * h / 4 * s0):.2f} of it")
    return out


def f_density():
    out = ["two pixels m = (3, 1), samples k = 0, 0, 1/2 turn per pixel"]
    k, m = np.array([0, 0, .5]), np.array([3, 1.])
    a = np.exp(-2j * np.pi * np.outer(k, [0, 1]))
    s = a @ m
    out.append(f"  samples {s.real}, plain sum {np.round((a.conj().T @ s).real, 3)}, weights 1/2 1/2 1: "
               f"{np.round((a.conj().T @ (s * [.5, .5, 1])).real, 3)}")
    # four spokes, three samples each, step 1/FOV
    out.append("4 spokes, samples at -1, 0, 1: ring 0.5 to 1.5 has the area 2 pi, 8 samples, pi/4 each; "
               "disc of radius 0.5 has pi/4, 4 samples, pi/16 each")
    ang = np.arange(4) * np.pi / 4
    pts = np.array([(r * np.cos(t), r * np.sin(t)) for t in ang for r in (-1, 0, 1)])
    w = np.array([np.pi / 4 if abs(p).sum() > .1 else np.pi / 16 for p in pts])
    dat = np.where(np.hypot(*pts.T) < .1, 4.0, 1.0)
    out.append(f"  centre worth 4, ring worth 1: share of the centre, plain {16 / 24:.3f}, weighted "
               f"{(dat * w)[dat > 2].sum() / (dat * w).sum():.3f}; sum of the weights {w.sum() / np.pi:.3f} pi")
    target = disc_target()
    ta = target / abs(target)[ROI_WATER].mean()
    for label, centre in (("no weights", None), ("area, centre 1/4", 1 / 4), ("centre 1/6", 1 / 6)):
        qx, qy, w = spokes(centre=centre or 1)
        if centre is None:
            w = np.ones_like(w)
        im = exact_sum(signal(qx, qy) * w, qx, qy, AX, AX)
        level = abs(im)[ROI_WATER].mean()
        r = ratios(im)
        out.append(f"{label:17s}: water {level if centre else 1:.3f} big {r[0]:.3f} empty {r[1]:.3f} rim {r[2]:.3f} "
                   f"difference {100 * (far(im, target) if centre else far(abs(im) / level, abs(ta))):.2f} %")
        if centre is None:
            write_image("ch44-unweighted.csv", abs(im) / level)
    qx, qy, w = spokes()
    out.append(f"sum of the weights / area of the circle {w.sum() / (np.pi * KMAX ** 2):.5f}")
    s0 = signal(np.zeros(1), np.zeros(1))[0].real
    h = KMAX / N
    out.append(f"constant left by the area rule: pi h^2/12 s(0) = {np.pi * h * h / 12 * s0:.4f}")
    out += centre_limits(target, s0)
    p = pipe_menon(qx, qy, 12)
    im = exact_sum(signal(qx, qy) * p, qx, qy, AX, AX)
    f = np.vdot(im[ROI_WATER], target[ROI_WATER]) / np.vdot(im[ROI_WATER], im[ROI_WATER])
    out.append(f"iterated weights (12 steps): big {ratios(im)[0]:.3f} empty {ratios(im)[1]:.3f}, difference {100 * far(im * f, target):.2f} %")
    sx, sy, sw = spiral()
    step = np.hypot(np.diff(sx, axis=1), np.diff(sy, axis=1))
    step = np.concatenate([step, step[:, -1:]], axis=1)
    im = exact_sum(signal(sx, sy) * step * DK, sx, sy, AX, AX)
    out.append(f"spiral, whole distance to the next sample as weight: difference {100 * far(im, target):.0f} %")
    im = exact_sum(signal(sx, sy) * sw, sx, sy, AX, AX)
    out.append(f"spiral, 8 arms, {sx.size} samples, weights from the area rule: big {ratios(im)[0]:.3f}, "
               f"difference {100 * far(im, target):.2f} %")
    p = pipe_menon(sx, sy, 12)
    im = exact_sum(signal(sx, sy) * p, sx, sy, AX, AX)
    f = np.vdot(im[ROI_WATER], target[ROI_WATER]) / np.vdot(im[ROI_WATER], im[ROI_WATER])
    out.append(f"  the same spiral, iterated weights: big {ratios(im)[0]:.3f}, difference {100 * far(im * f, target):.2f} %")
    write_output(__file__, "f_density", out)


def pipe_menon(kx, ky, steps, width=4, alpha=2):
    """w <- w / (C w): C spreads the weights to the grid and reads them back at the samples (Pipe and Menon 1999)."""
    size, beta = 2 * NR, bessel_shape(width, alpha)
    u, v = kx.ravel() / DK * alpha, ky.ravel() / DK * alpha
    a, b = np.ceil(u - width / 2), np.ceil(v - width / 2)
    parts = [((b + j).astype(int) % size, (a + i).astype(int) % size,
              kernel(a + i - u, width, beta) * kernel(b + j - v, width, beta)) for i in range(width + 1) for j in range(width + 1)]
    w = np.ones(u.size)
    for _ in range(steps):
        g = np.zeros((size, size))
        for r, c, f in parts:
            np.add.at(g, (r, c), w * f)
        w = w / sum(f * g[r, c] for r, c, f in parts)
    return w.reshape(kx.shape)


def spiral(arms=8, n=1600):
    """Arms with constant spacing 1/FOV between neighbouring turns, constant step in t^(1/2)-like angle.
    Weight = |k| * |dk| / arms-spacing: area of the strip that one sample stands for."""
    turns = N / 2 / arms
    t = (np.arange(n) + .5) / n
    r, phi = KMAX * np.sqrt(t), 2 * np.pi * turns * np.sqrt(t)
    dphi = 2 * np.pi * turns * .5 / np.sqrt(t) / n
    w = r * dphi * DK                                     # arc length r dphi times the distance DK of the turns
    rot = 2 * np.pi * np.arange(arms) / arms
    return (np.cos(np.add.outer(rot, phi)) * r, np.sin(np.add.outer(rot, phi)) * r, np.tile(w, (arms, 1)))


def folding(width, alpha, beta, copies=40):
    """largest over the picture of root(sum of squared copies) / wanted value, one direction"""
    x = np.linspace(-.5 / alpha, .5 / alpha, 201)
    c = kernel_transform(x, width, beta)
    e = sum((kernel_transform(x + p, width, beta) / c) ** 2 for p in range(-copies, copies + 1) if p)
    return math.sqrt(e.max())


def round_kernel(d, kx, ky, exact):
    """The mistake of a kernel of the distance, divided by the transform of a product; difference from the exact sum."""
    size, beta = 2 * N, bessel_shape(4, 2)
    u, v = kx.ravel() * FOV * 2, ky.ravel() * FOV * 2
    g = np.zeros((size, size), complex)
    a, b = np.ceil(u - 2), np.ceil(v - 2)
    for i in range(5):
        for j in range(5):
            np.add.at(g, ((b + j).astype(int) % size, (a + i).astype(int) % size),
                      d.ravel() * kernel(np.hypot(a + i - u, b + j - v), 4, beta))
    fall = kernel_transform(centred(size) / size, 4, beta)
    im = crop(np.fft.fftshift(np.fft.ifft2(g)) / np.outer(fall, fall))
    return far(im * np.vdot(im, exact) / np.vdot(im, im), exact, X < 9)


def h_kernel():
    out = ["triangle, sample 1 at 0.3 step; x as a fraction of the field of view"]
    for u, xs in ((0, (1 / 8,)), (.3, (1 / 8, 1 / 2)), (.5, (1 / 8,)), (.6, (1 / 4,))):
        for x in xs:
            got = (1 - u) + u * np.exp(2j * np.pi * x)
            sq = np.sinc(x) ** 2
            out.append(f"  u={u}, x={x:.3f}: {got:.3f}, |.| {abs(got):.3f} phase {np.degrees(np.angle(got)):.1f}, "
                       f"exact phase {360 * u * x:.1f}, transform {sq:.3f}, after division {abs(got) / sq:.3f}, "
                       f"error {abs(got / sq - np.exp(2j * np.pi * u * x)):.2f}")
    qx, qy, w = spokes()
    d = signal(qx, qy) * w
    exact = exact_sum(d, qx, qy, AX, AX)
    out.append("alpha  W   beta   folding (one direction)   difference from the exact sum   best beta   folding there")
    for alpha, width in ((1.25, 3), (1.25, 4), (1.25, 5), (2, 2), (2, 3), (2, 4), (2, 5), (2, 6)):
        b = bessel_shape(width, alpha)
        trial = np.linspace(max(.5, b - 2), b + 2, 201)
        f = [folding(width, alpha, t) for t in trial]
        out.append(f"{alpha:5.2f} {width:2d} {b:6.2f}  {folding(width, alpha, b):9.1e}  "
                   f"{100 * far(gridding(d, qx, qy, alpha=alpha, width=width), exact, X < 9):9.1e} %  "
                   f"{trial[int(np.argmin(f))]:6.2f} {min(f):9.1e}")
    g = gridding(d, qx, qy)
    out.append(f"W 4, alpha 2: largest error of a pixel {100 * abs(g - exact).max():.3f} % of water; inside {100 * far(g, exact):.3f} %")
    out.append(f"round kernel, divided by a product (best scale): {100 * round_kernel(d, qx, qy, exact):.2f} %")
    b = bessel_shape(4, 2)
    out.append(f"alpha 2, W 4: transform at the edge of the picture / centre "
               f"{kernel_transform(np.array(.25), 4, b) / kernel_transform(np.array(0.), 4, b):.3f}, "
               f"corner {(kernel_transform(np.array(.25), 4, b) / kernel_transform(np.array(0.), 4, b)) ** 2:.3f}")
    im = gridding(d, qx, qy)
    r = np.array([kernel_transform(np.array(v), 4, b) for v in centred(N) / (2 * N)])
    fall = np.outer(r, r) / kernel_transform(np.array(0.), 4, b) ** 2
    out.append(f"without the division: rim / water {ratios(im * fall)[2]:.3f}; big {ratios(im * fall)[0]:.3f}")
    x = np.linspace(-1.5, 1.5, 301)
    c = kernel_transform(x, 4, b) / kernel_transform(np.array(0.), 4, b)
    write_csv("ch44-fall.csv", ("x", "v", "l", "r"), zip(x, c, kernel_transform(x - 1, 4, b) / kernel_transform(np.array(0.), 4, b),
                                                         kernel_transform(x + 1, 4, b) / kernel_transform(np.array(0.), 4, b)))
    u = np.linspace(-3, 3, 241)
    write_csv("ch44-kernel.csv", ("u", "v"), zip(u, kernel(u, 4, b) / kernel(np.array(0.), 4, b)))
    write_output(__file__, "h_kernel", out)


def clean_radius(count):
    """distance (m) from a point at which its streaks begin: 2 Ns = 2 pi KMAX r"""
    return count / (np.pi * KMAX)


def i_spokes():
    target = disc_target()
    out = ["spokes  time s  clean radius mm  distance at the edge / DK  difference %  big  empty"]
    for ns in (25, 40, 64, 79, 101, 202):
        qx, qy, w = spokes(ns)
        im = exact_sum(signal(qx, qy) * w, qx, qy, AX, AX)
        r = ratios(im)
        out.append(f"{ns:4d} {ns * TR:6.0f} {1e3 * clean_radius(ns):8.1f} {np.pi * KMAX / ns / DK:8.2f} "
                   f"{100 * far(im, target):8.2f} {r[0]:7.3f} {r[1]:7.3f}")
        if ns == 25:
            write_image("ch44-few.csv", abs(im))
        if ns in (25, 101):
            p = exact_sum(w, qx, qy, AX, AX).real / w.sum()
            write_image(f"ch44-psf-{ns}.csv", np.log10(np.maximum(abs(p), 1e-3)), 0, -3)
            rr = np.hypot(X, Y)
            for lo, hi in ((.006, .02), (.034, .06)):
                z = (rr > lo) & (rr < hi)
                out.append(f"   point spread, {1e3 * lo:.0f} to {1e3 * hi:.0f} mm: largest {100 * abs(p[z]).max():.1f} % of the peak")
    # golden angle: 101 spokes, first with equal weights, then with the gap between the neighbours
    k = centred(NR) * 2 * KMAX / NR
    turn = np.arange(SPOKES) * np.radians(180 * (math.sqrt(5) - 1) / 2) % np.pi
    order = np.argsort(turn)
    gap = np.empty(SPOKES)
    gap[order] = (np.roll(turn[order], -1) - np.roll(turn[order], 1)) % np.pi / 2 * SPOKES / np.pi
    gx, gy = np.outer(np.cos(turn), k), np.outer(np.sin(turn), k)
    base = spokes()[2]
    for name, g in (("equal", np.ones(SPOKES)), ("gap", gap)):
        im = exact_sum(signal(gx, gy) * base * g[:, None], gx, gy, AX, AX)
        out.append(f"golden angle, 101 spokes, {name} weights: difference {100 * far(im, target):.1f} %")
    # every spoke moved by half a sample along itself, unknown to the reconstruction (exercise 9)
    qx, qy, w = spokes()
    half = KMAX / NR
    a = np.arange(SPOKES) * np.pi / SPOKES
    im = exact_sum(signal(qx, qy) * w, qx + half * np.cos(a)[:, None], qy + half * np.sin(a)[:, None], AX, AX)
    out.append(f"half a sample along every spoke: rim / water {ratios(im)[2]:.2f}, difference {100 * far(abs(im), abs(target)):.0f} %")
    im = exact_sum(signal(qx, qy) * w, qx, qy, AX, AX)
    out.append(f"imaginary part without noise, because the last ring has one end only: at most {abs(im.imag).max():.3f}")
    # noise
    s = noise_sigma()
    kx, ky, _ = line_file()
    lines_ = s * math.sqrt(N * NR) * DK * DK / 2
    qx, qy, w = spokes()
    radial = s * math.sqrt(np.sum(w ** 2))
    inside = np.hypot(kx, ky) < KMAX
    lines_disc = s * math.sqrt(inside.sum()) * DK * DK / 2
    even = s * w.sum() / math.sqrt(w.size)
    out += [f"noise of a pixel (one part): 64 lines {lines_:.4f}; 64 lines without corners {lines_disc:.4f}; 101 spokes {radial:.4f}",
            f"same total time as 64 lines: spokes {radial * math.sqrt(SPOKES / N):.4f}, over lines without corners "
            f"{radial * math.sqrt(SPOKES / N) / lines_disc:.3f}",
            f"101 spokes over the same number of samples spread evenly in the circle: {radial / even:.4f}, root(4/3) {math.sqrt(4 / 3):.4f}"]
    rng = np.random.default_rng(7)
    got = [gridding(s * (rng.standard_normal(w.shape) + 1j * rng.standard_normal(w.shape)) * w, qx, qy)[8:56, 8:56] for _ in range(40)]
    out.append(f"40 noise files through the gridding: {np.std(np.real(got)):.4f}")
    write_output(__file__, "i_spokes", out)


def j_adjoint():
    a = np.exp(-2j * np.pi * np.outer([0, 1 / 3], [0, 1]))
    m = np.array([3, 1.])
    back = a.conj().T @ (a @ m)
    out = [f"two pixels (3, 1), samples at k = 0 and 1/3: {np.round(a @ m, 3)}",
           f"  adjoint {np.round(back / 2, 3)}, |.| {np.round(abs(back / 2), 3)}; solved {np.round(np.linalg.solve(a, a @ m).real, 3)}"]
    best = min((np.linalg.norm(a.conj().T @ (np.array([w, v]) * (a @ m)) - m) / np.linalg.norm(m), w, v)
               for w in np.linspace(0, 1, 101) for v in np.linspace(0, 1, 101))
    out.append(f"  best pair of weights {best[1]:.2f} {best[2]:.2f}: still {100 * best[0]:.0f} % away")
    kx, ky = np.meshgrid(centred(N) * DK, centred(N) * DK)
    x = picture_from_lines(signal(kx, ky), DK, DK)                    # a picture with corners in its k-space
    px = (FOV / N) ** 2
    round_ = picture_from_lines(signal(kx, ky) * (np.hypot(kx, ky) < KMAX), DK, DK)
    out.append(f"a picture without the corners of k-space is {100 * far(round_, x, X < 9):.1f} % away from the full one")
    for ns in (25, 101):
        qx, qy, w = spokes(ns)
        y = sampling(x, qx, qy) * px
        plain, weighted = exact_sum(y, qx, qy, AX, AX), exact_sum(y * w, qx, qy, AX, AX)
        f = np.vdot(plain, x) / np.vdot(plain, plain)
        again = sampling(weighted, qx, qy) * px
        ring = np.sqrt(w)
        out.append(f"{ns} spokes: picture -> samples -> picture: adjoint alone (best scale) {100 * far(plain * f, x, X < 9):.0f} %, "
                   f"with weights {100 * far(weighted, x, X < 9):.1f} % away; samples of the new picture against the old "
                   f"{100 * np.linalg.norm((again - y) * ring) / np.linalg.norm(y * ring):.1f} %")
    # adjoint test and shift invariance
    rng = np.random.default_rng(5)
    p = rng.standard_normal((N, N)) + 1j * rng.standard_normal((N, N))
    q = rng.standard_normal(qx.shape) + 1j * rng.standard_normal(qx.shape)
    lhs, rhs = np.vdot(sampling(p, qx, qy), q), np.vdot(p, gridding(q, qx, qy, width=6))
    out.append(f"adjoint test: |<Ap,q> - <p,A*q>| / |<Ap,q>| = {abs(lhs - rhs) / abs(lhs):.1e}")
    out.append(f"   forward transform against the exact sum: "
               f"{np.linalg.norm(sampling(p, qx, qy).ravel()[:400] - at_points(p, X, Y, -qx.ravel()[:400], -qy.ravel()[:400])) / np.linalg.norm(sampling(p, qx, qy).ravel()[:400]):.1e}")
    full = exact_sum(sampling(p, qx, qy, width=6) * w, qx, qy, AX, AX)
    n2 = 2 * N
    step = FOV / N
    gx, gy = np.meshgrid(centred(n2) * step, centred(n2) * step)
    psf = gridding(w.astype(complex), qx, qy, n=n2, fov=2 * FOV, width=6)
    big = np.zeros((n2, n2), complex)
    big[:N, :N] = p
    conv = np.fft.ifft2(np.fft.fft2(big) * np.fft.fft2(np.fft.ifftshift(psf)))[:N, :N]
    out.append(f"weights between the two transforms = one convolution on a doubled grid: difference "
               f"{np.linalg.norm(conv - full) / np.linalg.norm(full):.1e}")
    write_output(__file__, "j_adjoint", out)


def k_answer():
    (kx, ky, d), (qx, qy, w, sp) = noisy_files()
    a = crop(picture_from_lines(d, DK / 2, DK))
    b = gridding(sp * w, qx, qy)
    inside = np.hypot(kx, ky) < KMAX
    c = crop(picture_from_lines(d * inside, DK / 2, DK))
    write_image("ch44-final-lines.csv", abs(a))
    write_image("ch44-final-spokes.csv", abs(b))
    s = noise_sigma()
    na, nb = s * math.sqrt(N * NR) * DK * DK / 2, s * math.sqrt(np.sum(w ** 2))
    nc = s * math.sqrt(inside.sum()) * DK * DK / 2
    big, wat = ROI_BIG.sum(), ROI_WATER.sum()
    out = []
    many = repeated_ratios()
    err = ratio_error(kx, ky, np.full(kx.shape, DK * DK / 2)), ratio_error(qx, qy, w)
    for i, (name, im, n) in enumerate((("lines", a, na), ("spokes", b, nb))):
        r = ratios(im)
        plain = n * math.sqrt(1 / big + 1.5 ** 2 / wat)
        out.append(f"{name:7s} big {r[0]:.3f}, empty {r[1]:.3f}, rim {r[2]:.3f}, water {abs(im)[ROI_WATER].mean():.3f}, noise {n:.4f}")
        out.append(f"   noise of the ratio: exact {err[i]:.4f}, 150 new noisy files {many[:, i].std(ddof=1):.4f}, "
                   f"as if pixels were independent {plain:.4f}")
    out.append(f"   difference of the two files {ratios(b)[0] - ratios(a)[0]:.3f}, expected spread {math.hypot(*err):.4f}")
    out.append(f"   at equal total time: spokes {ratio_error(qx, qy, w, N / SPOKES):.4f}, lines {err[0]:.4f}")
    p, q = abs(crop(picture_from_lines(line_file()[2], DK / 2, DK))), abs(gridding(signal(qx, qy) * w, qx, qy))
    far_big = np.hypot(X - BIG[0], Y - BIG[1])
    for radius in (4, 6, 8, 10, 11):
        roi = far_big < radius / 1e3
        out.append(f"   region of {radius} mm, no noise: lines {p[roi].mean() / p[ROI_WATER].mean():.3f}, "
                   f"spokes {q[roi].mean() / q[ROI_WATER].mean():.3f}")
    # noise-free
    (lx, ly, ld) = line_file()
    r = ratios(crop(picture_from_lines(ld, DK / 2, DK)))[0], ratios(gridding(signal(qx, qy) * w, qx, qy))[0]
    out.append(f"the same without noise: lines {r[0]:.3f}, spokes {r[1]:.3f}; drawn by Zohreh {1 + BIG[3]:.1f}")
    out.append(f"pixels in the two regions: {big}, {wat}")
    out.append(f"root mean square difference of the two pictures without corners {np.sqrt(np.mean(abs(b - c)[INSIDE] ** 2) / 2):.4f} per part; "
               f"noise alone predicts {math.hypot(nb, nc):.4f}")
    for name, im in (("lines", a), ("spokes", b)):
        z = np.hypot(X - BIG[0], Y - BIG[1]) < .016
        q = np.clip(abs(im) - 1.25, 0, .25) * z
        out.append(f"centre of the big tube, {name}: x {1e3 * np.sum(q * X) / q.sum():.1f}, y {1e3 * np.sum(q * Y) / q.sum():.1f} mm")
    write_output(__file__, "k_answer", out)
    return r, (ratios(a)[0], ratios(b)[0]), err


def l_volume():
    n, part = int(read("ch16", "clinic_mprage_lines_per_inversion")), int(read("ch16", "clinic_mprage_partitions"))
    ch, byte = int(read("ch34", "channels_head_3t")), 8
    raw = 2 * n * n * part * ch * byte
    one = n * n * part * byte
    out = [f"matrix {n} x {n} x {part}, {ch} channels, readout oversampled twice, {byte} bytes per number",
           f"raw data {raw / 1e9:.2f} GB; after the transform along the readout and the cut {raw / 2e9:.2f} GB",
           f"one channel {one / 1e6:.0f} MB; magnitude picture, 2 bytes per voxel {n * n * part * 2 / 1e6:.0f} MB",
           f"one partition, all channels, zero-free {n * n * ch * byte / 1e6:.0f} MB"]
    lines_, sp = n * n, math.ceil(math.pi * n * n / 2)
    m = sp * 2 * n
    direct = m * n ** 3
    fine = (2 * n) ** 3
    fast = m * 4 ** 3 + fine / 2 * math.log2(fine)
    out.append(f"ball of {n}^3: {sp} spokes against {lines_} lines ({sp / lines_:.2f}); samples {m / 1e6:.0f} million")
    out.append(f"exact sum {direct:.1e} multiplications; gridding W=4, alpha=2 {fast:.1e}; ratio {direct / fast:.0f}; "
               f"at 1e10 per second {direct / 1e10 / 3600:.1f} h and {fast / 1e10:.2f} s")
    for alpha in (2, 1.25):
        out.append(f"  fine grid alpha {alpha}: {(alpha * n) ** 3 * 8 / 1e9:.2f} GB per channel")
    m2, p2 = SPOKES * NR, N * N
    f2 = (2 * N) ** 2
    out.append(f"bench: exact sum {m2 * p2 / 1e6:.0f} million, gridding {(m2 * 16 + f2 / 2 * math.log2(f2)) / 1e6:.2f} million, "
               f"ratio {m2 * p2 / (m2 * 16 + f2 / 2 * math.log2(f2)):.0f}")
    write_output(__file__, "l_volume", out)


def later(noisy, err, src):
    """numbers for chapters 45 to 49"""
    target = disc_target()
    qx, qy, w = spokes()
    clean = gridding(signal(qx, qy) * w, qx, qy)
    lines_ = crop(picture_from_lines(line_file()[2], DK / 2, DK))
    half, a = KMAX / NR, np.arange(SPOKES) * np.pi / SPOKES
    moved = exact_sum(signal(qx, qy) * w, qx + half * np.cos(a)[:, None], qy + half * np.sin(a)[:, None], AX, AX)
    fx, fy, fw = spokes(25)
    few = exact_sum(signal(fx, fy) * fw, fx, fy, AX, AX)
    kx, ky = np.meshgrid(centred(N) * DK, centred(N) * DK)
    x = picture_from_lines(signal(kx, ky), DK, DK)
    y = sampling(x, fx, fy) * (FOV / N) ** 2
    back = exact_sum(y * fw, fx, fy, AX, AX)
    miss = np.linalg.norm((sampling(back, fx, fy) * (FOV / N) ** 2 - y) * np.sqrt(fw)) / np.linalg.norm(y * np.sqrt(fw))
    n = int(read("ch16", "clinic_mprage_lines_per_inversion"))
    part, ch = int(read("ch16", "clinic_mprage_partitions")), int(read("ch34", "channels_head_3t"))
    m = math.ceil(math.pi * n * n / 2) * 2 * n
    fast = m * 64 + (2 * n) ** 3 / 2 * math.log2((2 * n) ** 3)
    hann = window_facts(WINDOWS["Hann"])[2]
    out = {
        "bench_ratio_lines_noisy": (round(noisy[0], 3), "", "file 1 with noise, region of 8 mm in the big tube"),
        "bench_ratio_spokes_noisy": (round(noisy[1], 3), "", "file 2 with noise, same regions"),
        "bench_ratio_lines_noise": (round(err[0], 4), "", "standard deviation of that ratio, noise only"),
        "bench_ratio_spokes_noise": (round(err[1], 4), "", "standard deviation of that ratio, noise only; from the weight of every sample"),
        "bench_ratio_region": (.01, "", "change of the noise-free ratio with the radius of the region, 4 to 11 mm"),
        "bench_noise_per_sample": (float(f"{noise_sigma():.4g}"), "m^2", "noise of one part of one sample, both files (water 1)"),
        "bench_noise_pixel_lines": (NOISE_PICTURE, "", "one part of a pixel, file 1, water 1"),
        "bench_noise_pixel_spokes": (round(noise_sigma() * math.sqrt(np.sum(w ** 2)), 4), "", "one part of a pixel, file 2"),
        "bench_lines_water": (round(float(abs(lines_)[ROI_WATER].mean()), 3), "", "no artefact, no noise: water near the centre"),
        "bench_lines_empty": (round(ratios(lines_)[1], 3), "", "no artefact, no noise: empty tube over water"),
        "bench_lines_rim": (round(ratios(lines_)[2], 3), "", "no artefact, no noise: water near the rim over water near the centre"),
        "bench_spokes_water": (round(float(abs(clean)[ROI_WATER].mean()), 3), "", "the same from 101 spokes"),
        "bench_spokes_empty": (round(ratios(clean)[1], 3), "", "the same from 101 spokes"),
        "bench_spokes_rim": (round(ratios(clean)[2], 3), "", "the same from 101 spokes"),
        "bench_half_sample_rim": (round(ratios(moved)[2], 2), "", "every spoke moved half a sample along itself, not corrected: rim over centre"),
        "bench_half_sample_difference": (round(far(abs(moved), abs(target)), 3), "", "the same: relative difference from the reference inside 55 mm"),
        "bench_25_spokes_difference": (round(far(few, target), 3), "", "25 spokes, weights, exact sum, against the grid without corners, inside 55 mm"),
        "bench_25_spokes_data_mismatch": (round(float(miss), 3), "", "25 spokes: samples of the reconstructed picture against the data, weighted norm"),
        "bench_25_spokes_round_trip": (round(far(back, x, X < 9), 3), "", "25 spokes: picture to samples to picture, whole frame"),
        "volume_raw_bytes": (2 * n * n * part * ch * 8, "byte", "MPRAGE of chapter 16, 64 channels, readout oversampled twice, 8 bytes per number"),
        "volume_cut_bytes": (n * n * part * ch * 8, "byte", "after the transform along the readout and the cut"),
        "volume_channel_bytes": (n * n * part * 8, "byte", "one channel after the cut"),
        "ball_grid_bytes": ((2 * n) ** 3 * 8, "byte", "fine grid of one channel, ball of 224 voxels, alpha 2"),
        "ball_exact_operations": (float(f"{m * n ** 3:.2g}"), "", "multiplications of the exact sum, one channel, 3D radial, 224 voxels"),
        "ball_gridding_operations": (float(f"{fast:.2g}"), "", "the same with gridding, width 4, alpha 2"),
        "assumed_operations_per_second": (1e10, "1/s", "assumption for the times of this chapter (ledger A-883)"),
        "gridding_width": (4, "", "kernel width in steps of the fine grid"),
        "gridding_alpha": (2, "", "grid oversampling factor"),
        "hann_noise_one_direction": (round(hann, 2), "", "noise after a Hann window over noise without, same data"),
        "hann_noise_two_directions": (round(hann ** 2, 2), "", "the same, window in both directions"),
        "zero_filling_correlation": (round(2 / math.pi, 2), "", "noise of neighbouring pixels after doubling the pixels by zero filling"),
    }
    return {k: dict(value=v, unit=u, note=t, **src) for k, (v, u, t) in out.items()}


def main():
    write_files()
    for f in (scene, a_wave, b_order, c_place, d_zeros, e_round, f_density, h_kernel, i_spokes, j_adjoint):
        f()
    r, noisy, err = k_answer()
    l_volume()
    qx, qy, w = spokes()
    src = dict(tag="computed", source="companion/ch44/recon.py", retrieved="2026-12-24")
    exact = exact_sum(signal(qx, qy) * w, qx, qy, AX, AX)
    g = far(gridding(signal(qx, qy) * w, qx, qy), exact, X < 9)
    publish("ch44", {
        "bench_spokes_object": dict(value=math.ceil(math.pi * KMAX * .1), unit="", note="full spokes for an object of 100 mm, pixel 2 mm: pi kmax D", **src),
        "bench_ratio_lines": dict(value=round(r[0], 3), unit="", note="big tube over water without noise, 64 lines; true 1.5", **src),
        "bench_ratio_spokes": dict(value=round(r[1], 3), unit="", note="the same from 101 spokes, density weights, gridding", **src),
        "gridding_difference_w4_a2": dict(value=float(f"{g:.1e}"), unit="", note="gridding against the exact sum, Kaiser-Bessel, width 4, fine grid 2; relative root mean square, bench phantom, 101 spokes", **src),
        "radial_noise_factor": dict(value=round(math.sqrt(np.sum(w ** 2) * w.size) / w.sum(), 4), unit="", note="noise of ONE PIXEL with density weights over evenly spread samples in the same circle; not for a mean over a region", **src),
        **later(noisy, err, src)})


if __name__ == "__main__":
    main()
