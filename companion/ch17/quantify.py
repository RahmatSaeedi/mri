"""Chapter 17: from images to numbers with units. Run it to write every number of the chapter:

    python companion/ch17/quantify.py                    # all numbers and plots
    python companion/ch17/quantify.py exercises          # examples and exercises only
    python companion/ch17/quantify.py b 40 20 30         # b-value: gradient mT/m, delta ms, Delta ms
    python companion/ch17/quantify.py flow 0.695         # blood flow from dM/M0 in per cent (3 T, 1.8 s, 1.8 s)
    python companion/ch17/quantify.py t1 0.93            # apparent T1 of white matter if the true angle is 0.93 of the nominal

Times in ms unless a name says otherwise, D in 1e-3 mm2/s, b in s/mm2.
"""
from __future__ import annotations

import math
import os
import sys

import numpy as np
from scipy.optimize import brentq, minimize_scalar
from scipy.special import ive
from scipy.stats import norm

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import publish, read, write_csv, write_output  # noqa: E402

GAMMA = 2 * math.pi * 42.577e6
T1W, T2W, T1G = 840.0, 70.0, 1330.0           # 3 T, chapter 12
T1B = 1650.0                                  # arterial blood at 3 T
Q_INV = read("ch16", "clinic_inversion_quality")   # Mz after the inversion over Mz before
STEP = read("ch16", "rf_spoil_increment")     # phase step of the pulses, degrees
F_B = 0.90                                    # true angle over nominal angle in hospital B (A-700)
D0, K0 = 0.81, 1.0                            # diffusivity and kurtosis of white matter (A-701)
CBF_A, CBF_B = 60.0, 48.0                     # grey matter, before and after coffee (A-702)
rad = math.radians


# ------------------------------------------------------------ T2, T1
def rice_mean(a, s=1.0):
    """Mean of a magnitude reading with true signal a and noise s in each channel."""
    x = (a / s) ** 2 / 4
    return s * math.sqrt(math.pi / 2) * ((1 + 2 * x) * ive(0, x) + 2 * x * ive(1, x))


def t2_two(s1, s2, gap):
    return gap / math.log(s1 / s2)


def recovery(ti, t1, tr, q=1.0):
    """Mz at the readout, 90 degree readout, constant repetition time."""
    return 1 + q * math.exp(-tr / t1) - (1 + q) * np.exp(-np.asarray(ti, float) / t1)


# [start: spgr]
def ernst(t1, tr, angle):
    e = math.exp(-tr / t1)
    return math.sin(angle) * (1 - e) / (1 - e * math.cos(angle))


def two_angles(s1, s2, a1, a2, tr):
    """T1 from two spoiled gradient echoes: the line y = E1 x + const with y = S/sin a, x = S/tan a."""
    slope = (s2 / math.sin(a2) - s1 / math.sin(a1)) / (s2 / math.tan(a2) - s1 / math.tan(a1))
    return -tr / math.log(slope)
# [end: spgr]


def pulse(angle, phase):
    c, s, h = math.cos(angle), math.sin(angle), math.cos(angle / 2) ** 2
    u = np.exp(1j * phase)
    return np.array([[h, u * u * (1 - h), -1j * u * s], [np.conj(u * u) * (1 - h), h, 1j * np.conj(u) * s],
                     [-.5j * np.conj(u) * s, .5j * u * s, c]])


def graph(t1, t2, angles, tr, phases=None, inverted=False, te=0.0, kmax=60):
    """Extended phase graph; one more gradient area after every pulse. t1, t2 may be arrays (a dictionary).
    Returns the signal at te after every pulse, shape (entries, pulses)."""
    t1, t2 = np.atleast_1d(np.asarray(t1, float)), np.atleast_1d(np.asarray(t2, float))
    n = len(angles)
    trs = np.broadcast_to(tr, n)
    s = np.zeros((len(t1), 3, kmax), complex)
    s[:, 2, 0] = -1 if inverted else 1
    out = np.empty((len(t1), n), complex)
    for i in range(n):
        p = 0.0 if phases is None else phases[i]
        s = np.einsum("ab,nbk->nak", pulse(angles[i], p), s)
        out[:, i] = s[:, 0, 0] * np.exp(-1j * p) * np.exp(-te / t2)
        e1, e2 = np.exp(-trs[i] / t1)[:, None], np.exp(-trs[i] / t2)[:, None]
        f, g, z = s[:, 0] * e2, s[:, 1] * e2, s[:, 2] * e1
        z[:, 0] += 1 - e1[:, 0]
        s[:, 0, 1:], s[:, 1, :-1], s[:, 1, -1], s[:, 2] = f[:, :-1], g[:, 1:], 0, z
        s[:, 0, 0] = np.conj(s[:, 1, 0])
    return out


def spoiled(t1, t2, angle, tr, inc=STEP, n=600):
    i = np.arange(n)
    return abs(graph(t1, t2, [angle] * n, tr, np.radians((inc * i * (i + 1) / 2) % 360))[0, -1])


def corrected(ratio, f, t2=T2W, a1=4, a2=20, tr=10.0):
    """T1 from the measured signal ratio S(a2)/S(a1), B1 map value f and a simulated table with the assumed t2."""
    return brentq(lambda t: spoiled(t, t2, f * rad(a2), tr) / spoiled(t, t2, f * rad(a1), tr) - ratio, 600, 1200)


def vfa(t1, t2=None, f=1.0, a1=4, a2=20, tr=10.0, inc=STEP):
    """Apparent T1 from nominal angles a1, a2 (degrees) when the true angle is f times as large."""
    sig = (lambda a: ernst(t1, tr, a)) if t2 is None else (lambda a: spoiled(t1, t2, a, tr, inc))
    return two_angles(sig(f * rad(a1)), sig(f * rad(a2)), rad(a1), rad(a2), tr)


# ------------------------------------------------------------ diffusion
# [start: diffusion]
def b_value(g, small, big):
    """Gradient in mT/m, times in ms, result in s/mm2."""
    return (GAMMA * g * 1e-3 * small * 1e-3) ** 2 * (big - small / 3) * 1e-3 * 1e-6


def adc(s1, s2, b1, b2):
    return 1e3 * math.log(s1 / s2) / (b2 - b1)


def tensor(adcs):
    """Six ADCs in the directions (1,1,0) (1,-1,0) (1,0,1) (1,0,-1) (0,1,1) (0,1,-1), each over root 2."""
    a, b, c, d, e, f = adcs
    xx, yy, zz = (a + b + c + d - e - f) / 2, (a + b - c - d + e + f) / 2, (-a - b + c + d + e + f) / 2
    return np.array([[xx, (a - b) / 2, (c - d) / 2], [(a - b) / 2, yy, (e - f) / 2], [(c - d) / 2, (e - f) / 2, zz]])


def md_fa(tensor_):
    l = np.linalg.eigvalsh(tensor_)
    m = l.mean()
    return m, math.sqrt(1.5 * ((l - m) ** 2).sum() / (l ** 2).sum())
# [end: diffusion]


SIX = np.array([[1, 1, 0], [1, -1, 0], [1, 0, 1], [1, 0, -1], [0, 1, 1], [0, 1, -1]]) / math.sqrt(2)


def kurtosis_signal(b, d=D0, k=K0):
    x = b * d * 1e-3
    return math.exp(-x + x * x * k / 6)


def fibre(l, angle):
    """Tensor with eigenvalues l, first axis in the xy plane at `angle` degrees from x."""
    c, s = math.cos(rad(angle)), math.sin(rad(angle))
    r = np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])
    return r @ np.diag(l) @ r.T


def sphere(n):
    i = np.arange(n) + .5
    z = 1 - i / n                                    # half sphere: g and -g are the same measurement
    t = math.pi * (1 + 5 ** .5) * i
    return np.stack([np.sqrt(1 - z * z) * np.cos(t), np.sqrt(1 - z * z) * np.sin(t), z], 1)


def fit_tensor(g, b, s):
    """Weighted linear fit of ln S; the first rows of g are zeros for b = 0."""
    x, y, z = g.T
    a = np.column_stack([np.ones(len(b))] + [-b * 1e-3 * c for c in (x * x, y * y, z * z, 2 * x * y, 2 * x * z, 2 * y * z)])
    w = s[:, None]
    p = np.linalg.lstsq(a * w, np.log(s) * s, rcond=None)[0]
    return np.array([[p[1], p[4], p[5]], [p[4], p[2], p[6]], [p[5], p[6], p[3]]])


# ------------------------------------------------------------ flow, perfusion, BOLD
def venc_moment(venc):
    """Difference of first moments (mT/m ms2) for half a turn at venc (m/s)."""
    return 1 / (2 * GAMMA / (2 * math.pi) * venc) * 1e9


def seen_velocity(v, venc):
    return (v + venc) % (2 * venc) - venc


# [start: asl]
def label_signal(cbf, delay=1.8, length=1.8, t1b=1.65, alpha=.85, part=.9):
    """dM/M0 for a flow in mL/100 g/min; times in s; all label has arrived and decays with T1 of blood."""
    return 2 * alpha * t1b * (cbf / 6000) / part * (1 - math.exp(-length / t1b)) * math.exp(-delay / t1b)


def flow(dm, delay=1.8, length=1.8, t1b=1.65, alpha=.85, part=.9):
    return 6000 * part * dm * math.exp(delay / t1b) / (2 * alpha * t1b * (1 - math.exp(-length / t1b)))
# [end: asl]


def late_signal(cbf, arrival, delay=1.8, length=1.8, t1b=1.65, alpha=.85, part=.9):
    """The part of the label that has arrived at the readout; same decay with T1 of blood."""
    first, last = max(arrival, delay), delay + length
    if arrival >= last:
        return 0.0
    # blood read now that was labelled at age a (since labelling), a from max(arrival, delay) to delay + length
    return 2 * alpha * (cbf / 6000) / part * t1b * (math.exp(-first / t1b) - math.exp(-last / t1b))


def block_factor(r, block=10, pairs=6):
    """Variance of (mean on - mean off) with neighbour correlation r over that of independent noise."""
    n = 2 * block * pairs
    w = np.where((np.arange(n) // block) % 2 == 1, 1.0, -1.0)
    c = r ** np.abs(np.subtract.outer(np.arange(n), np.arange(n)))
    return float(w @ c @ w / n)


def hrf(t):
    t = np.asarray(t, float)
    g = lambda k: t ** (k - 1) * np.exp(-t) / math.gamma(k)
    return g(6) - g(16) / 6


# ------------------------------------------------------------ fingerprinting
def schedule(n=240):
    """Angles (degrees) and TR (ms) of the fingerprint: inversion, then two smooth lobes and a slow change of TR."""
    i = np.arange(n)
    a = 10 + 45 * np.abs(np.sin(math.pi * (i + 5) / 90)) * np.where(i < 90, .8, np.where(i < 180, 1.0, .6))
    return a, 12 + 2 * np.sin(2 * math.pi * i / 57)


def fingerprint(t1, t2, f=1.0):
    a, tr = schedule()
    return graph(t1, t2, np.radians(f * a), tr, inverted=True, te=2.0, kmax=45)


# [start: match]
def match(signal, table, grid):
    """Best entry of the dictionary: the largest normalized inner product."""
    unit = table / np.linalg.norm(table, axis=1, keepdims=True)
    score = np.abs(unit.conj() @ signal) / np.linalg.norm(signal)
    k = int(np.argmax(score))
    return grid[k], score[k]
# [end: match]


def dictionary():
    t1 = 300 * 1.03 ** np.arange(95)
    t2 = 20 * 1.03 ** np.arange(82)
    grid = np.array([(a, b) for a in t1 for b in t2 if b < a])
    return fingerprint(grid[:, 0], grid[:, 1]), grid


# ------------------------------------------------------------ susceptibility
# [start: dipole]
def dipole_kernel(n, axis=(0, 0, 1)):
    k = np.fft.fftfreq(n)
    kx, ky, kz = np.meshgrid(k, k, k, indexing="ij")
    k2 = kx ** 2 + ky ** 2 + kz ** 2
    k2[0, 0, 0] = 1
    d = 1 / 3 - (kx * axis[0] + ky * axis[1] + kz * axis[2]) ** 2 / k2
    d[0, 0, 0] = 0
    return d
# [end: dipole]


def balls(n=64):
    x = np.arange(n) - n // 2
    X, Y, Z = np.meshgrid(x, x, x, indexing="ij")
    chi = np.zeros((n, n, n))
    chi[(X + 10) ** 2 + Y ** 2 + Z ** 2 <= 81] = .10
    chi[(X - 13) ** 2 + (Y - 3) ** 2 + (Z - 4) ** 2 <= 36] = -.05
    return chi


def qsm(threshold=None, noise=.002, axes=((0, 0, 1),), seed=17):
    """Field of two balls, noise, and division by the kernel; below the threshold the kernel is cut to it."""
    chi = balls()
    rng = np.random.default_rng(seed)
    ks = [dipole_kernel(64, a) for a in axes]
    fs = [np.fft.fftn(np.fft.ifftn(np.fft.fftn(chi) * k).real + noise * rng.standard_normal(chi.shape)) for k in ks]
    if len(ks) > 1:                                             # least squares over the orientations
        den = sum(k * k for k in ks)
        est = np.where(den > 1e-6, sum(k * f for k, f in zip(ks, fs)) / np.where(den > 1e-6, den, 1), 0)
    else:
        k = ks[0]
        cut = np.where(np.abs(k) < threshold, np.where(k < 0, -threshold, threshold), k)
        est = fs[0] / cut
        est[0, 0, 0] = 0
    out = np.fft.ifftn(est).real
    body = chi > .05
    ref = chi - chi.mean()
    return out, chi, out[body].mean() - out[chi == 0].mean(), math.sqrt(((out - out.mean() - ref) ** 2).mean())


# ------------------------------------------------------------ pictures
def save_png(name, image):
    """Grey PNG, values 0 to 1, into diagrams/data (written only when changed)."""
    import struct
    import zlib
    a = (np.clip(image, 0, 1) * 255).astype(np.uint8)
    raw = b"".join(b"\0" + r.tobytes() for r in a)
    chunk = lambda t, d: struct.pack(">I", len(d)) + t + d + struct.pack(">I", zlib.crc32(t + d))
    data = b"\x89PNG\r\n\x1a\n" + chunk(b"IHDR", struct.pack(">IIBBBBB", a.shape[1], a.shape[0], 8, 0, 0, 0, 0)) + chunk(b"IDAT", zlib.compress(raw, 9)) + chunk(b"IEND", b"")
    path = os.path.join(os.path.dirname(HERE), "..", "diagrams", "data", name)
    if not (os.path.exists(path) and open(path, "rb").read() == data):
        with open(path, "wb") as fh:
            fh.write(data)


def head(n=128):
    """A drawn slice: grey rim, white inside, two ventricles."""
    y, x = np.mgrid[-1:1:n * 1j, -1:1:n * 1j]
    r = (x / .72) ** 2 + (y / .9) ** 2
    m = np.zeros((n, n))
    m[r < 1] = .62
    m[(x / .60) ** 2 + (y / .77) ** 2 + .05 * np.sin(9 * np.arctan2(y, x)) < 1] = .95
    for s in (-1, 1):
        m[((x - s * .15) / .08) ** 2 + ((y + .05) / .30) ** 2 < 1] = .2
    return m


def shots(count=4, turns=(0, .31, -.22, .43)):
    """The same slice read in `count` interleaved excitations, each with its own phase (turns)."""
    k = np.fft.fftshift(np.fft.fft2(head()))
    for s in range(count):
        k[s::count] *= np.exp(2j * math.pi * turns[s])
    return np.abs(np.fft.ifft2(np.fft.ifftshift(k)))


def spectrum(te=144.0, width=6.0, lactate=3.0):
    """Spectrum at 3 T: (ppm, protons, mmol per kg tissue water, T2 in ms, J sign) with Lorentz lines."""
    lines = [(2.02, 3, 14.26, 264, None), (3.03, 3, 7.10, 155, None), (3.20, 9, 2.65, 202, None), (1.33, 3, lactate, 240, 7.0)]
    ppm = np.linspace(.8, 4.2, 1361)
    y = np.zeros_like(ppm)
    f0 = 127.73
    for p, h, c, t2, j in lines:
        amp = h * c * math.exp(-te / t2)
        for off in ((0,) if j is None else (-j / 2, j / 2)):
            a = amp if j is None else amp / 2 * math.cos(math.pi * j * te * 1e-3)
            y += a / (1 + ((ppm - p) * f0 - off) ** 2 / (width / 2) ** 2)
    return ppm, y


def activation(n=64, seed=4):
    """t map of noise with one active square of 6 x 6 voxels (mean 6)."""
    t = np.random.default_rng(seed).standard_normal((n, n))
    t[40:46, 14:20] += 6
    return t


# ------------------------------------------------------------ numbers of the chapter
def numbers():
    out = {}
    snr = 20.0
    s1, s2 = 100 * math.exp(-20 / T2W), 100 * math.exp(-200 / T2W)
    rows = ["T2 = 70 ms, magnitude images, S0 = 100, T2 from echoes at 20 ms and TE2 (large average, bias only)",
            "SNR0   TE2   true S2/noise   mean S2/noise   T2 found"]
    for sn in (20, 50):
        for te in (100, 200, 300):
            s = 100 / sn
            a, b = 100 * math.exp(-20 / T2W), 100 * math.exp(-te / T2W)
            rows.append(f"{sn:4d}  {te:4d}   {b/s:8.2f}      {rice_mean(b, s)/s:8.2f}      {t2_two(rice_mean(a, s), rice_mean(b, s), te-20):6.1f}")
    rows += [f"two echoes 75.1 and 24.0 at 20 and 100 ms -> T2 = {t2_two(75.1, 24.0, 80):.1f} ms"]
    mix = [.8 * math.exp(-t / 70) + .2 * math.exp(-t / 2000) for t in (20, 100, 200)]
    rows += [f"80 % T2 70 + 20 % T2 2000: echoes 20/100 -> {t2_two(mix[0], mix[1], 80):.0f} ms, 20/200 -> {t2_two(mix[0], mix[2], 180):.0f} ms"]
    write_output(__file__, "a_t2", rows)

    tr, q = 5000.0, Q_INV
    rows = [f"white matter T1 840, TR {tr:.0f} ms", "TI   perfect   q=0.95"]
    for ti in (100, 400, 800, 1600, 3200):
        rows.append(f"{ti:5d}  {recovery(ti, T1W, tr):7.4f}  {recovery(ti, T1W, tr, q):7.4f}")
    nul = lambda q: brentq(lambda t: recovery(t, T1W, tr, q), 1, 4000)
    rows += [f"zero crossing: q=1 {nul(1):.1f}, q=0.95 {nul(.95):.1f} ms"]
    ideal = lambda t1: brentq(lambda t: recovery(t, t1, tr), 1, 4000)
    wrong = brentq(lambda t1: ideal(t1) - nul(.95), 300, 1500)
    rows += [f"T1 from the zero crossing if the inversion is believed perfect: {wrong:.0f} ms ({100*(wrong/T1W-1):.1f} %)"]
    ti = np.array([100, 800, 3200.]); y = recovery(ti, T1W, tr, q)
    from scipy.optimize import least_squares
    fit = least_squares(lambda p: p[0] - p[1] * np.exp(-ti / p[2]) - y, [1, 2, 700], x_scale=[1, 1, 500], xtol=1e-14, ftol=1e-14, gtol=1e-14).x
    rows += [f"three times, three unknowns: a {fit[0]:.4f}, b {fit[1]:.4f}, T1 {fit[2]:.1f}"]
    r = lambda t1, q: (lambda a, b: a * b / (a * a + b * b))(recovery(700, t1, tr, q), recovery(2500, t1, tr, q))
    rows += [f"MP2RAGE ratio, readouts neglected, TI 700/2500: q=1 {r(T1W,1):.4f}; q=0.95 {r(T1W,.95):.4f} -> T1 {brentq(lambda t: r(t,1)-r(T1W,.95), 500, 1200):.0f}"]
    write_output(__file__, "b_t1", rows)
    out["t1_invert"] = wrong

    a = (F_B * 4, F_B * 20)
    sg = [ernst(T1W, 10, rad(x)) for x in a]
    rows = ["two angles 4 and 20 degrees, TR 10 ms, white matter T1 840, T2 70 ms",
            f"ideal spoiling, true angles 3.6 and 18: S {sg[0]:.5f} {sg[1]:.5f}; T1 {vfa(T1W, f=F_B):.0f}",
            f"nominal: y {sg[0]/math.sin(rad(4)):.5f} {sg[1]/math.sin(rad(20)):.5f}  x {sg[0]/math.tan(rad(4)):.5f} {sg[1]/math.tan(rad(20)):.5f}",
            f"true:    y {sg[0]/math.sin(rad(a[0])):.5f} {sg[1]/math.sin(rad(a[1])):.5f}  x {sg[0]/math.tan(rad(a[0])):.5f} {sg[1]/math.tan(rad(a[1])):.5f}",
            "f     angle only   f^2*T1   angle + 117 deg step   angle + 50 deg step"]
    for f in (.8, .85, .9, .95, 1, 1.05, 1.1):
        rows.append(f"{f:.2f}   {vfa(T1W, f=f):7.0f}    {f*f*T1W:6.0f}      {vfa(T1W, T2W, f):7.0f}               {vfa(T1W, T2W, f, inc=50):7.0f}")
    sp = [spoiled(T1W, T2W, rad(x), 10) for x in a]
    fixed = two_angles(sp[0], sp[1], rad(a[0]), rad(a[1]), 10)
    rows += [f"signal at 20 degrees, 117 deg step over ideal: {spoiled(T1W, T2W, rad(20), 10)/ernst(T1W, 10, rad(20)):.4f}; at 4 degrees {spoiled(T1W, T2W, rad(4), 10)/ernst(T1W, 10, rad(4)):.4f}",
             f"hospital B: T1 {vfa(T1W, T2W, F_B):.0f}; after B1 map {fixed:.0f}; f^2 rule {vfa(T1W, T2W, F_B)/F_B**2:.0f}; after spoiling table {brentq(lambda t: two_angles(spoiled(t,T2W,rad(a[0]),10),spoiled(t,T2W,rad(a[1]),10),rad(a[0]),rad(a[1]),10)-fixed,700,1000):.0f}",
             f"double angle: sin(108)/sin(54) = {math.sin(rad(108))/math.sin(rad(54)):.4f}; angle {math.degrees(math.acos(math.sin(rad(108))/math.sin(rad(54))/2)):.1f}"]
    ratio = sp[1] / sp[0]
    rows += ["correction with a wrong input: " + "; ".join(f"map {f:.2f} -> {corrected(ratio, f):.0f}" for f in (.87, .90, .93)),
             "table with another T2: " + "; ".join(f"T2 {t:.0f} -> {corrected(ratio, F_B, t):.0f}" for t in (50, 70, 90))]
    write_output(__file__, "c_angles", rows)
    out["t1_b"], out["t1_map"] = vfa(T1W, T2W, F_B), fixed

    rows = [f"b(40 mT/m, 20, 30) = {b_value(40,20,30):.0f}; root mean square displacement in 30 ms at 0.70: {math.sqrt(2*.7e-3*.030)*1e3:.1f} um, free water 37 C {math.sqrt(2*3e-3*.030)*1e3:.1f} um",
            "b   ln S   S   ADC from b=0"]
    for b in (500, 1000, 1500, 2000, 3000):
        rows.append(f"{b:5d}  {math.log(kurtosis_signal(b)):8.4f}  {kurtosis_signal(b):6.4f}  {adc(1, kurtosis_signal(b), 0, b):6.3f}")
    y1, y2 = -math.log(kurtosis_signal(1000)), -math.log(kurtosis_signal(2000)) / 2
    d = 2 * y1 - y2
    rows += [f"solve: D {d:.3f}  K {6*(y1-y2)/d**2:.3f}", f"turning point of the parabola b = 3/(DK) = {3/(D0*K0)*1e3:.0f}"]
    for kk in (.7, 1.0, 1.3):
        dd = brentq(lambda d: adc(1, kurtosis_signal(1000, d, kk), 0, 1000) - .70, .5, 1.5)
        rows.append(f"K {kk}: D {dd:.3f}, ADC(2000) {adc(1, kurtosis_signal(2000, dd, kk), 0, 2000):.3f}")
    best = minimize_scalar(lambda x: math.sqrt(1 + math.exp(2 * x)) / x, bounds=(.2, 4), method="bounded")
    e = lambda x, sn: math.sqrt(1 + math.exp(2 * x)) / x / sn * 100
    rows += [f"best bD {best.x:.3f} -> b {best.x/.7*1e3:.0f} at 0.70; relative error at SNR0 30: b=200 {e(.14,30):.1f} %, b=1000 {e(.7,30):.1f} %, best {e(best.x,30):.1f} %, 3000 {e(2.1,30):.1f} %",
             f"clinical SNR0 5 (not averaged), b=3000, D=0.70 without kurtosis: magnitude bias ADC {adc(rice_mean(5), rice_mean(5*math.exp(-2.1)), 0, 3000):.3f}",
             "noise alone, D 0.70, no kurtosis, magnitude images: " + "; ".join(f"SNR0 {sn}: b=1000 {adc(rice_mean(sn), rice_mean(sn*math.exp(-.7)), 0, 1000):.3f}, b=2000 {adc(rice_mean(sn), rice_mean(sn*math.exp(-1.4)), 0, 2000):.3f}" for sn in (6, 20)),
             f"TE for the pair with 500 mT/m instead of 40: b=2000 with delta: "]
    for g in (40, 80, 200, 500):
        dl = brentq(lambda x: b_value(g, x, x + 10) - 2000, .5, 80)
        rows.append(f"  G {g} mT/m, gap 10 ms: delta {dl:.1f} ms, TE at least {2*dl+10:.0f} ms, share left with T2 70: {math.exp(-(2*dl+10)/70):.2f}")
    rows += [f"ice water 1.10: b=1000 S {math.exp(-1.1):.3f}, b=2000 S {math.exp(-2.2):.3f}"]
    write_output(__file__, "d_diffusion", rows)
    out["adc_a"], out["adc_b"] = adc(1, kurtosis_signal(1000), 0, 1000), adc(1, kurtosis_signal(2000), 0, 2000)

    l = (1.30, .45, .35)
    t = fibre(l, 30)
    six = [float(g @ t @ g) for g in SIX]
    m, fa = md_fa(t)
    rows = ["eigenvalues 1.30 0.45 0.35, fibre 30 degrees from x in the xy plane", f"six ADC: {np.round(six, 4)}", f"tensor back: {np.round(tensor(six), 4).tolist()}",
            f"MD {m:.3f}  FA {fa:.3f}; ADC along x {t[0,0]:.3f}, y {t[1,1]:.3f}, z {t[2,2]:.3f}", f"lattice values at b=1000: S/S0 {np.round(np.exp(-np.array(six)), 4)}"]
    rng = np.random.default_rng(17)
    rows += ["noise: SNR 20 at b=0, magnitude, b=1000; total 60 weighted images in each row; 2000 trials", "directions   FA isotropic   FA fibre   median angle error (deg)   95 % angle error"]
    e1 = np.array([math.cos(rad(30)), math.sin(rad(30)), 0])
    for n in (6, 30, 60):
        g = SIX if n == 6 else sphere(n)
        rep = 60 // n
        G = np.vstack([np.zeros((6, 3)), np.repeat(g, rep, 0)])
        bb = np.r_[np.zeros(6), np.full(60, 1000.)]
        res = {}
        for name, tt in (("iso", np.eye(3) * .7), ("fib", t)):
            s0 = np.exp(-bb * 1e-3 * np.einsum("ni,ij,nj->n", G, tt, G))
            fas, ang = [], []
            for _ in range(2000):
                s = np.hypot(s0 + rng.standard_normal(66) / 20, rng.standard_normal(66) / 20)
                est = fit_tensor(G, bb, s)
                fas.append(md_fa(est)[1])
                ang.append(math.degrees(math.acos(min(1, abs(np.linalg.eigh(est)[1][:, 2] @ e1)))))
            res[name] = (np.mean(fas), np.median(ang), np.percentile(ang, 95))
        rows.append(f"{n:5d}        {res['iso'][0]:.3f}         {res['fib'][0]:.3f}      {res['fib'][1]:5.1f}                 {res['fib'][2]:5.1f}")
    single = []
    for _ in range(4000):
        g, bb = np.vstack([np.zeros((1, 3)), SIX]), np.r_[0, np.full(6, 1000.)]
        s = np.hypot(np.exp(-bb * .7e-3) + rng.standard_normal(7) / 20, rng.standard_normal(7) / 20)
        single.append(md_fa(fit_tensor(g, bb, s))[1])
    rows.append(f"one image each, 6 directions, isotropic: mean FA {np.mean(single):.3f}")
    g = sphere(200)
    G, bb = np.vstack([np.zeros((1, 3)), g]), np.r_[0, np.full(200, 1000.)]
    f1, f2 = fibre((1.7, .3, .3), 0), fibre((1.7, .3, .3), 90)
    sig = lambda tt: np.exp(-bb * 1e-3 * np.einsum("ni,ij,nj->n", G, tt, G))
    one, two = fit_tensor(G, bb, sig(f1)), fit_tensor(G, bb, (sig(f1) + sig(f2)) / 2)
    rows += [f"one fibre 1.7 0.3 0.3: MD {md_fa(one)[0]:.3f} FA {md_fa(one)[1]:.3f}", f"two crossing at 90: eigenvalues {np.round(np.linalg.eigvalsh(two), 3)} MD {md_fa(two)[0]:.3f} FA {md_fa(two)[1]:.3f}"]
    app = lambda x: (lambda u: -math.log((math.exp(-u @ f1 @ u) + math.exp(-u @ f2 @ u)) / 2))(np.array([math.cos(rad(x)), math.sin(rad(x)), 0]))
    rows += ["crossing, apparent coefficient at b=1000: " + ", ".join(f"{x} deg {app(x):.2f}" for x in (0, 22.5, 45, 90)),
             f"signal along x: bundle x {math.exp(-1.7):.2f}, bundle y {math.exp(-.3):.2f}; at 45 deg each {math.exp(-1.0):.2f}"]
    write_output(__file__, "e_tensor", rows)
    th = np.radians(np.arange(0, 361, 3))
    curve = []
    for x in th:
        u = np.array([math.cos(x), math.sin(x), 0])
        s = (math.exp(-u @ f1 @ u) + math.exp(-u @ f2 @ u)) / 2
        curve.append((math.degrees(x), u @ f1 @ u, -math.log(s), u @ two @ u))
    write_csv("ch17-profile.csv", ("x1", "y1", "x2", "y2", "x3", "y3"), [(r1 * math.cos(rad(d)), r1 * math.sin(rad(d)), r2 * math.cos(rad(d)), r2 * math.sin(rad(d)), r3 * math.cos(rad(d)), r3 * math.sin(rad(d))) for d, r1, r2, r3 in curve])

    ph = GAMMA * .040 * .020 * .030 * 1e-4
    ro = read("ch15", "head_epi_readout_time")
    rows = [f"diffusion pair 40 mT/m, 20 ms, 30 ms at 0.1 mm/s: {ph:.3f} rad = {math.degrees(ph):.1f} deg; half a turn at {math.pi/ph*.1:.2f} mm/s",
            f"M1 difference for venc 1.5 m/s: {venc_moment(1.5):.2f} mT/m ms2; two lobes of 20 mT/m, equal width w: w = {math.sqrt(venc_moment(1.5)/2/20):.3f} ms (measured with +M1 and -M1)",
            f"1.8 m/s at venc 1.5 is shown as {seen_velocity(1.8,1.5):.2f}; 2.2 as {seen_velocity(2.2,1.5):.2f}; 1.3 at 0.8 as {seen_velocity(1.3,.8):.2f}",
            f"velocity noise, SNR 30: venc 1.5 {math.sqrt(2)/math.pi*150/30:.2f} cm/s; venc 0.15 {math.sqrt(2)/math.pi*15/30:.2f} cm/s",
            f"vessel 25 mm, mean 0.20 m/s: {math.pi*1.25**2*20*60/1000:.2f} L/min; phase offset 0.6 cm/s of the background adds {math.pi*1.25**2*.6*60/1000:.3f} L/min ({.6/20*100:.0f} %)",
            f"EPI readout {ro*1e3:.1f} ms: {1/ro:.1f} Hz per pixel in the phase direction; residual field 0.5 uT = {.5e-6*42.577e6:.1f} Hz = {.5e-6*42.577e6*ro:.2f} pixel = {.5e-6*42.577e6*ro*3.5:.1f} mm",
            f"concomitant field at 50 mT, G 10 mT/m, 5 cm: {(.01*.05)**2/(2*.05)*1e6:.2f} uT = {(.01*.05)**2/(2*.05)*42.577e6:.0f} Hz"]
    write_output(__file__, "f_motion", rows)
    save_png("ch17-one-shot.png", shots(4, (0, 0, 0, 0)))
    save_png("ch17-four-shots.png", shots())

    rows = [f"dM/M0 for 60: {100*label_signal(60):.3f} %; for 48: {100*label_signal(48):.3f} %", f"flow from 0.695 %: {flow(.00695):.1f}; from 0.556 %: {flow(.00556):.1f}",
            f"factors: exp(1.8/1.65) {math.exp(1.8/1.65):.4f}; 1-exp(-1.8/1.65) {1-math.exp(-1.8/1.65):.4f}", "arrival (s)  flow found for a true 60"]
    for ar in (1.0, 1.8, 2.0, 2.2, 2.5):
        rows.append(f"  {ar:.1f}   {flow(late_signal(60, ar)):.1f}   with delay 2.5 s: {flow(late_signal(60, ar, 2.5), 2.5):.1f}")
    rows += [f"alpha 0.85 believed, 0.68 true: {60*.68/.85:.0f}; T1 blood 1.65 believed, 1.55 true: {flow(label_signal(60, t1b=1.55)):.1f}",
             f"SNR 100 in one image: difference SNR {100*label_signal(60)/math.sqrt(2):.2f} per pair; pairs for 5: {(5/(100*label_signal(60)/math.sqrt(2)))**2:.0f}; at 8.4 s per pair {(5/(100*label_signal(60)/math.sqrt(2)))**2*8.4/60:.1f} min; pairs in 5 min {300/8.4:.0f}, SNR {math.sqrt(300/8.4)*100*label_signal(60)/math.sqrt(2):.1f}",
             f"limits for a change, Chen 2011 (SD of difference over mean): same session {1.96*3.5:.1f} %, one hour {1.96*5.5:.1f} %, one week {1.96*8.5:.1f} %"]
    write_output(__file__, "g_perfusion", rows)
    def kin(t, ar, cbf=60., L=1.8, T=1.65):
        lo, hi = max(ar, t - L), t
        return 0 if hi <= ar else 100 * 2 * .85 * cbf / 6000 / .9 * T * (math.exp(-lo / T) - math.exp(-hi / T)) if hi > lo else 0
    # label made between 0 and 1.8 s; at time t the ages present are t-1.8 .. t
    write_csv("ch17-label.csv", ("t", "early", "late"), [(t, kin(t, 1.2), kin(t, 2.5)) for t in np.arange(0, 6.01, .04)])

    z = norm.isf(1e-3)
    rows = [f"dR2* 0.98 /s at 3 T: TE 30 -> {.98*.030*100:.1f} %, TE 47 -> {.98*.047*100:.1f} %; at 50 mT, linear: {.98*.05/3:.4f} /s, TE 47 -> {.98*.05/3*.047*100:.3f} %",
            f"TE exp(-TE/47) at 30 over best: {30*math.exp(-30/47)/(47*math.exp(-1)):.3f}",
            f"60 on, 60 off, effect 1 %, noise 1 %: error {math.sqrt(1/60+1/60):.3f} %, t {1/math.sqrt(2/60):.2f}; correlated 0.4: variance x {(1.4/.6):.2f}, t {1/math.sqrt(2/60)/math.sqrt(1.4/.6):.2f}",
            f"20 s blocks, a volume every 2 s, 60 and 60 volumes: variance of the difference x {block_factor(.4):.2f}, t {1/math.sqrt(2/60)/math.sqrt(block_factor(.4)):.2f}",
            f"100000 voxels at p<0.001: {100000*.001:.0f} false; chance of none {(1-.001)**100000:.1e}; Bonferroni p {.05/1e5:.1e}, z {norm.isf(.05/1e5):.2f}"]
    t = activation(); noise = np.ones_like(t, bool); noise[40:46, 14:20] = False
    lo, hi = norm.isf(.01), norm.isf(.05 / 4096)
    rows += [f"map 64 x 64: p<0.01 (z>{lo:.2f}): {int((t[noise]>lo).sum())} false, {int((t[~noise]>lo).sum())} of 36 true; corrected (z>{hi:.2f}): {int((t[noise]>hi).sum())} false, {int((t[~noise]>hi).sum())} of 36 true; expected false {noise.sum()*.01:.0f}"]
    for name, c in (("ch17-map-low.csv", lo), ("ch17-map-high.csv", hi)):
        r, col = np.nonzero(t > c)
        write_csv(name, ("x", "y"), list(zip(col, r)))
    tt = np.arange(0, 120, .1); on = ((tt // 20) % 2 == 1).astype(float)
    resp = np.convolve(on, hrf(np.arange(0, 32, .1)) * .1)[:len(tt)]; resp /= resp.max()
    rng = np.random.default_rng(3)
    vol = np.arange(0, 120, 2.0); meas = np.interp(vol, tt, resp) + rng.standard_normal(60)
    write_csv("ch17-bold.csv", ("t", "resp"), list(zip(tt[::5], resp[::5])))
    write_csv("ch17-boldpoints.csv", ("t", "y"), list(zip(vol, meas)))
    pk = np.arange(0, 32, .01); rows += [f"peak of the model response {pk[np.argmax(hrf(pk))]:.1f} s"]
    write_output(__file__, "h_bold", rows)

    ratio = 14.26e-3 * 3 / (2 * 55.5)
    unit = read("ch16", "clinic_snr_unit")
    eff = 128 * (1 / (math.pi * 6)) / 2
    def snr_line(conc, protons, t2, vol, te=144):
        return unit * vol * .70 * conc * 1e-3 * protons / (2 * 55.5) * math.sqrt(eff) * math.exp(-te / t2)
    rows = [f"NAA signal over water of the same tissue: {ratio:.2e} = 1/{1/ratio:.0f}; NAA-Cr {1.01*127.73:.0f} Hz at 3 T, {1.01*2.1289:.2f} Hz at 50 mT; Cho-Cr {.17*127.73:.0f} Hz, 1.5 T {.17*63.87:.0f}",
            f"128 readings, line 6 Hz: effective reading {eff:.2f} s; NAA SNR in 8 mL {snr_line(14.26,3,264,8000):.0f}, in 8 mm3 {snr_line(14.26,3,264,8):.2f}; lactate 1 mmol/kg in 8 mL {snr_line(1,3,240,8000):.0f}",
            f"quantification: ratio 2.24e-4 at TE 144 -> without decay {2.24e-4*2/3*55.5e3:.1f}; water T2 70: exp {math.exp(-144/70):.4f}; NAA T2 264: {math.exp(-144/264):.4f}",
            ]
    r = ratio * math.exp(-144 / 264) / math.exp(-144 / 70)
    raw = r * 2 / 3 * 55.5e3
    rows += [f"measured ratio NAA/water at TE 144: {r:.3e}; naive {raw:.1f} mmol/kg; corrected {raw*math.exp(-144/70)/math.exp(-144/264):.2f}",
             f"at TE 30: ratio {ratio*math.exp(-30/264)/math.exp(-30/70):.3e}, naive {ratio*math.exp(-30/264)/math.exp(-30/70)*2/3*55.5e3:.1f}",
             f"cos(pi J TE), 7 Hz, 144 ms: {math.cos(math.pi*7*.144):.4f}; 4 % per ppm: lactate-NAA {(2.02-1.33)*4:.1f} % of the voxel side",
             f"CEST: 72 mM x 1 H, 110 M water protons, k 30 /s, T1w 1.33 s: k f T1 = {30*.072/(.80*111)*1.33:.4f}, share {30*.072/(.80*111)*1.33/(1+30*.072/(.80*111)*1.33):.4f}"]
    rows += ["water of the same tissue as a Lorentz line, no suppression, no decay: tail in 1e-4 of the water peak", "width (Hz)   at NAA   NAA peak   at creatine   creatine peak"]
    for w_ in (6, 10, 20):
        tail = lambda ppm: 1e4 / (1 + ((4.7 - ppm) * 127.73 / (w_ / 2)) ** 2)
        rows.append(f"{w_:5d}       {tail(2.02):6.2f}   {ratio*1e4:6.2f}      {tail(3.03):6.2f}      {7.10e-3*3/(2*55.5)*1e4:6.2f}")
    write_output(__file__, "i_spectrum", rows)
    write_csv("ch17-spectrum.csv", ("ppm", "y"), list(zip(*spectrum())))

    table, grid = dictionary()
    rows = [f"dictionary {len(grid)} entries, {table.shape[1]} readings, steps of 3 %", "case   T1   T2   largest product"]
    rng = np.random.default_rng(5)
    for name, s in (("true angles", fingerprint(840, 70)[0]), ("angle 0.90", fingerprint(840, 70, .9)[0]), ("angle 1.10", fingerprint(840, 70, 1.1)[0]),
                    ("half white, half CSF", (.7 * fingerprint(840, 70)[0] + fingerprint(4300, 2000)[0]) / 2)):
        (a, b), c = match(s, table, grid)
        rows.append(f"{name:22s} {a:6.0f} {b:6.0f}   {c:.4f}")
    base = fingerprint(840, 70)[0]
    est = []
    for _ in range(200):
        s = base + np.abs(base).mean() / 5 * (rng.standard_normal(240) + 1j * rng.standard_normal(240))
        est.append(match(s, table, grid)[0])
    est = np.array(est)
    rows.append(f"noise 1/5 of the mean signal, 200 trials: T1 {est[:,0].mean():.0f} +- {est[:,0].std():.0f}, T2 {est[:,1].mean():.1f} +- {est[:,1].std():.1f}")
    sv = np.linalg.svd(table / np.linalg.norm(table, axis=1, keepdims=True), compute_uv=False)
    en = np.cumsum(sv ** 2) / (sv ** 2).sum()
    rows.append(f"share of the energy in the first 5, 10 singular vectors: {en[4]:.5f}, {en[9]:.6f}")
    write_output(__file__, "k_fingerprint", rows)
    pick = np.abs(fingerprint([840, 1330, 840], [70, 90, 140])); pick /= np.linalg.norm(pick, axis=1, keepdims=True)
    an, _ = schedule()
    write_csv("ch17-print.csv", ("n", "angle", "white", "grey", "longt2"), [(i + 1, an[i], *(pick[:, i] * 10)) for i in range(0, 240, 2)])

    rows = [f"share of directions with |D| < 0.1: {math.sqrt(1/3+.1)-math.sqrt(1/3-.1):.3f}; zero angle {math.degrees(math.acos(math.sqrt(1/3))):.1f} deg", "threshold   ball found (true +0.100 against surroundings)   rms error"]
    pics = {}
    for name, kw in (("0.02", dict(threshold=.02)), ("0.10", dict(threshold=.1)), ("0.20", dict(threshold=.2)),
                     ("three orientations", dict(axes=((0, 0, 1), (0, math.sin(rad(40)), math.cos(rad(40))), (math.sin(rad(40)), 0, math.cos(rad(40))))))):
        im, chi, val, err = qsm(**kw)
        rows.append(f"{name:20s} {val:.4f}   {err:.4f}")
        pics[name] = im
    write_output(__file__, "l_susceptibility", rows)
    view = lambda im: np.clip((np.repeat(np.repeat(im[:, 32, ::-1].T, 3, 0), 3, 1) + .08) / .22, 0, 1)
    save_png("ch17-chi-true.png", view(balls()))
    field = np.fft.ifftn(np.fft.fftn(balls()) * dipole_kernel(64)).real
    save_png("ch17-chi-field.png", np.clip((np.repeat(np.repeat(field[:, 32, ::-1].T, 3, 0), 3, 1) + .05) / .1, 0, 1))
    save_png("ch17-chi-low.png", view(pics["0.02"]))
    save_png("ch17-chi-high.png", view(pics["0.20"]))
    save_png("ch17-head.png", head())

    rows = ["hospital A, B: T1 840, %.0f (%.0f %%); ADC %.2f, %.2f (%.0f %%); CBF 60, 48 (-20 %%)" % (out["t1_b"], 100 * (out["t1_b"] / 840 - 1), out["adc_a"], out["adc_b"], 100 * (out["adc_b"] / out["adc_a"] - 1)),
            f"bench: b with 10 mT/m, 40, 50 ms = {b_value(10,40,50):.0f}; water 20 C 2.02: {math.exp(-b_value(10,40,50)*2.02e-3):.3f}; T2 100: {math.exp(-.1):.3f}",
            f"D error from 1 % gradient error: 2 %; water D changes {100*((2.30-2.02)/5)/2.02:.1f} % per degree near 20 C"]
    write_output(__file__, "j_answer", rows)

    gap = np.arange(0, 301, 5.)
    write_csv("ch17-echo.csv", ("te", "true", "mean"), [(t, 100 * math.exp(-t / T2W), rice_mean(100 * math.exp(-t / T2W), 5)) for t in gap])
    write_csv("ch17-invert.csv", ("ti", "good", "poor"), [(t, float(recovery(t, T1W, 5000)), float(recovery(t, T1W, 5000, .8))) for t in np.arange(0, 3001, 25)])
    seen = vfa(T1W, f=F_B)
    scale = ernst(T1W, 10, rad(F_B * 4)) / ernst(seen, 10, rad(4))
    write_csv("ch17-angle.csv", ("angle", "true", "seen"), [(x, 100 * ernst(T1W, 10, rad(x)), 100 * scale * ernst(seen, 10, rad(x))) for x in np.arange(0, 25.01, .25)])
    write_csv("ch17-b.csv", ("b", "lns", "a", "bb", "ice"), [(b, math.log(kurtosis_signal(b)), -b * 1e-3 * out["adc_a"], -b * 1e-3 * out["adc_b"], -b * 1.1e-3) for b in np.arange(0, 3001, 50)])

    ro_shift = .5e-6 * 42.577e6 * ro
    rec = lambda v, u, n, tag="computed": dict(value=round(float(v), 5), unit=u, note=n, tag=tag, source="companion/ch17/quantify.py", retrieved="2026-12-24")
    publish("ch17", {
        "vfa_nominal_angles_tr": rec(10, "ms", "repetition time of the two-angle T1 map, nominal angles 4 and 20 degrees", "assumed"),
        "vfa_t1_white_angle_error": rec(out["t1_b"], "ms", "apparent T1 of white matter (true 840) at 0.90 of the nominal angle, phase step 117 degrees"),
        "vfa_t1_white_corrected_angle": rec(fixed, "ms", "the same after the B1 map; the rest is incomplete spoiling"),
        "adc_white_b1000": rec(out["adc_a"], "1e-3 mm2/s", "from b = 0 and 1000 with D 0.81 and kurtosis 1.0"),
        "adc_white_b2000": rec(out["adc_b"], "1e-3 mm2/s", "from b = 0 and 2000, same tissue"),
        "kurtosis_model_d": rec(D0, "1e-3 mm2/s", "diffusivity of white matter in the kurtosis model", "assumed"),
        "kurtosis_model_k": rec(K0, "", "kurtosis of white matter in the same model", "assumed"),
        "asl_efficiency": rec(.85, "", "labelling efficiency (A-704)", "document"),
        "asl_partition": rec(.9, "mL/g", "water of tissue over water of blood (A-704)", "document"),
        "asl_blood_t1": rec(T1B / 1e3, "s", "arterial blood at 3 T (A-704)", "document"),
        "asl_label_duration": rec(1.8, "s", "duration of the labelling", "document"),
        "asl_post_label_delay": rec(1.8, "s", "delay after the labelling, healthy persons under 70", "document"),
        "asl_label_share_60": rec(label_signal(60), "", "label difference over M0 for 60 mL/100 g/min, 3 T, label 1.8 s, delay 1.8 s"),
        "bold_rate_change_3t": dict(value=.98, unit="1/s", note="size of the change of R2* in a motor task at 3 T", tag="document", source="van der Zwaag et al. 2009, abstract", retrieved="2026-12-24"),
        "motion_phase_per_mm_s": rec(ph / 1e-4 * 1e-3, "rad per mm/s", "diffusion pair 40 mT/m, 20 ms, 30 ms"),
        "venc_moment_150": rec(venc_moment(1.5), "mT ms2/m", "difference of first moments for half a turn at 1.5 m/s"),
        "bench_b_value": rec(b_value(10, 40, 50), "s/mm2", "10 mT/m, delta 40 ms, Delta 50 ms at 50 mT"),
        "epi_shift_half_microtesla": rec(ro_shift, "pixel", "shift in the phase direction by 0.5 uT with the head readout of chapter 15"),
        **{f"mrs_{k}_{q_}": rec(v, u, f"{n} in white matter, 3 T, as drawn in chapter 17", "assumed" if k == "lactate" and q_ != "ppm" else "document")
           for k, n, vals in (("naa", "NAA", (2.02, 14.26, 264)), ("creatine", "creatine", (3.03, 7.10, 155)), ("choline", "choline", (3.20, 2.65, 202)), ("lactate", "lactate doublet", (1.33, 3.0, 240)))
           for q_, u, v in zip(("ppm", "concentration", "t2"), ("ppm", "mmol per kg tissue water", "ms"), vals)},
        "fingerprint_share_5_vectors": rec(en[4], "", "share of the energy of 7790 normalized fingerprints in the first 5 singular vectors"),
        "naa_over_water": rec(ratio, "", "proton signal of 14.26 mmol/kg NAA over that of tissue water, no relaxation"),
    })


def exercises():
    rows = []
    s = [ernst(1330, 10, rad(a * 1.05)) for a in (4, 20)]
    x = [v / math.tan(rad(a)) for v, a in zip(s, (4, 20))]
    y = [v / math.sin(rad(a)) for v, a in zip(s, (4, 20))]
    t = two_angles(s[0], s[1], rad(4), rad(20), 10)
    rows += ["example 1: grey matter 1330, true angles 4.2 and 21", f"S {s[0]:.5f} {s[1]:.5f}; y {y[0]:.5f} {y[1]:.5f}; x {x[0]:.5f} {x[1]:.5f}; slope {(y[0]-y[1])/(x[0]-x[1]):.5f}; T1 {t:.0f}; over 1.05^2 {t/1.1025:.0f}"]
    rows += [f"example 2: venc 100 cm/s: dM1 {venc_moment(1.0):.2f}; noise SNR 25 {math.sqrt(2)/math.pi*100/25:.2f} cm/s; shown -0.70 -> true 1.30; 1.3 shown {seen_velocity(1.3,1.0):.2f}; venc 145: noise {math.sqrt(2)/math.pi*145/25:.2f}"]
    rows += [f"three echoes 80 40 25 at 20 60 100: {t2_two(80,40,40):.0f}, {t2_two(40,25,40):.0f}", f"zero crossing over T1 at q=0.80: {math.log(1.8):.3f}", f"1330 x 1.05^2 = {1330*1.1025:.0f}, line {vfa(1330, f=1.05):.0f}",
             f"ADC at 1500: {adc(1, kurtosis_signal(1500), 0, 1500):.3f}", f"flow 0.25 %: {flow(.0025):.1f}", f"choline over NAA: {2.65*9/(14.26*3):.2f}"]
    ivim = lambda b: .05 * math.exp(-b * 10e-3) + .95 * math.exp(-b * .7e-3)
    rows += [f"IVIM 5 % at 10: S(0,200,1000) {ivim(0):.4f} {ivim(200):.4f} {ivim(1000):.4f}; ADC 0-200 {adc(ivim(0),ivim(200),0,200):.3f}, 200-1000 {adc(ivim(200),ivim(1000),200,1000):.3f}, 0-1000 {adc(ivim(0),ivim(1000),0,1000):.3f}"]
    for n_, g in ((2, .08), (2, .5)):
        rows.append(f"cosine gradient G {g*1e3:.0f} mT/m, 40 ms, {n_} periods: b {(GAMMA*g)**2*.04**3/(8*math.pi**2*n_**2)*1e-6:.0f}")
    rows += [f"root mean square displacement 0.70: 30 ms {math.sqrt(2*.7e-3*.03)*1e3:.1f}, 5 ms {math.sqrt(2*.7e-3*.005)*1e3:.1f} um"]
    rows += [f"FA of 0.9 0.9 0.3: {md_fa(np.diag([.9,.9,.3]))[1]:.2f}, MD 0.70; 1.7 .2 .2 {md_fa(np.diag([1.7,.2,.2]))[1]:.2f}"]
    rows += [f"dR2* for S/S0 0.60 at TE 30: {-math.log(.6)/.03:.1f} /s; CBV 4 mL/100 g, MTT 4 s: {4/4*60:.0f}; MTT 5: {4/5*60:.0f}"]
    rows += [f"BOLD at 7 T 2.55 /s, TE 25: {2.55*.025*100:.1f} %; Bonferroni 20000: {.05/20000:.1e}; 20000 x 0.005 = 100"]
    f = .072 / (.70 * 111)
    rows += [f"CEST white matter water 0.70: fraction {f:.2e}, k f T1 {30*f*.84:.4f}, share {30*f*.84/(1+30*f*.84):.4f}"]
    rows += [f"RC: wsCV 2 % -> {2.77*2:.1f} %; mean of 4 readings: {2.77*2/2:.1f}"]
    r = math.exp(-144 / 155) / math.exp(-144 / 70)
    rows += [f"creatine at TE 144: ratio S_M/S_W {7.10e-3*3/111*r:.3e}, factor {r:.2f}"]
    rows += [f"bench tube: b 420, S ratio 0.45 -> D {-math.log(.45)/b_value(10,40,50)*1e3:.2f}; gradient 2 % low {-math.log(.45)/b_value(9.8,40,50)*1e3:.2f}"]
    write_output(__file__, "x_exercises", rows)


def main():
    a = sys.argv[1:]
    if not a:
        exercises()
        numbers()
    elif a[0] == "exercises":
        exercises()
    elif a[0] == "b":
        print(f"b = {b_value(*map(float, a[1:4])):.0f} s/mm2")
    elif a[0] == "flow":
        print(f"CBF = {flow(float(a[1]) / 100):.0f} mL/100 g/min")
    elif a[0] == "t1":
        f = float(a[1])
        print(f"T1 = {vfa(T1W, T2W, f):.0f} ms, angle error alone {vfa(T1W, f=f):.0f} ms")


if __name__ == "__main__":
    main()
