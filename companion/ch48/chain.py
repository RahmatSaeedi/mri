"""Chapter 48: moving tube, 32 receivers, and three programs for the same image.

Everything is simulated: a dish of water, a tube without signal that moves along x, receivers in two dimensions.
The numbers of the scan (4 ms per line, 128 lines, 32 receivers) are chosen for teaching.
"""
from __future__ import annotations

import os

os.environ.setdefault("OPENBLAS_NUM_THREADS", "4")
import numpy as np  # noqa: E402
import scipy.fft as sf  # noqa: E402

LINES, PIXELS, SAMPLES, COILS = 128, 128, 256, 32        # image 128 x 128; the readout has twice the samples
TR = 4.0                                                 # ms from line to line
FOV = 256.0                                              # mm, both directions
DISH, TUBE = 90.0, 5.0                                   # mm, radii
SPEED = 50.0                                             # mm/s
BYTES = 8                                                # one complex number, two parts of 4 bytes


def axis(n=LINES):
    return (np.arange(n) - n // 2) * FOV / n


def sensitivity(n=LINES, ring=130.0):
    """Loops on a circle, each two long wires: the field of a wire is 1/(z - z0) in complex numbers."""
    y, x = np.meshgrid(axis(n), axis(n), indexing="ij")
    z = x + 1j * y
    a = 2 * np.pi * (np.arange(COILS) + 0.5) / COILS
    w = 0.9 * np.pi / COILS                              # half the angle of a loop
    p, q = ring * np.exp(1j * (a - w)), ring * np.exp(1j * (a + w))
    s = 1 / (z[None] - p[:, None, None]) - 1 / (z[None] - q[:, None, None])
    return s / np.sqrt((abs(s) ** 2).sum(0)[n // 2, n // 2])


def disc(cx, cy, r, n=LINES):
    """Pixel picture of a disc; the edge pixel holds the covered share, nearly."""
    y, x = np.meshgrid(axis(n), axis(n), indexing="ij")
    return np.clip((r - np.hypot(x - cx, y - cy)) / (FOV / n) + 0.5, 0, 1)


def picture(tube_x, n=LINES, tube_y=0.0):
    return disc(0, 0, DISH, n) - disc(tube_x, tube_y, TUBE, n)


def order(r=1, kind="linear"):
    """Numbers of the recorded lines in the order of time. Line 64 is the middle of k-space."""
    lines = np.arange(0, LINES, r)
    if kind == "linear":
        return lines
    far = np.argsort(-abs(lines - LINES // 2), kind="stable")          # the middle comes last
    return lines[far]


def after_middle(r=1, kind="linear"):
    """ms from the echo of the middle line to the last sample of the image; the echo is in the middle of its line."""
    lines = order(r, kind)
    return (len(lines) - 1 - int(np.where(lines == LINES // 2)[0][0])) * TR + TR / 2


def one_line(ky, o, s):
    """Line ky of the object o as all receivers record it, [sample, receiver]."""
    y = np.arange(LINES) - LINES // 2
    wide = np.zeros((COILS, SAMPLES), complex)
    wide[:, 64:192] = np.einsum("y,yx,cyx->cx", np.exp(-2j * np.pi * (ky - LINES // 2) * y / LINES), o, s)
    return np.fft.fftshift(np.fft.fft(np.fft.ifftshift(wide, axes=1), axis=1), axes=1).T


def scan(centre_x, r=1, kind="linear", s=None, speed=SPEED, along="readout"):
    """Raw data [line in time, sample, receiver] while the tube moves; it is at centre_x when line 64 is recorded.
    along="phase": the tube moves along y instead and is at y = 0 at that instant."""
    s = sensitivity() if s is None else s
    lines = order(r, kind)
    t = np.arange(len(lines)) * TR
    t = t - t[np.where(lines == LINES // 2)[0][0]]
    raw = np.empty((len(lines), SAMPLES, COILS), np.complex64)
    for i, ky in enumerate(lines):
        way = speed * t[i] / 1000
        raw[i] = one_line(ky, picture(centre_x, tube_y=way) if along == "phase" else picture(centre_x + way), s)
    return raw, lines


# --- program 1: written as the formulas stand in the books
def first_program(raw, s, r=1):
    """Lines in rising order. Double precision; the weights are found again for every image."""
    n = LINES // r
    folded = np.empty((COILS, n, PIXELS), complex)
    for c in range(COILS):                               # one receiver after the other
        k = raw[:, :, c].astype(complex)
        p = np.fft.fftshift(np.fft.ifft2(np.fft.ifftshift(k)), axes=1)[:, 64:192]
        folded[c] = np.roll(p, LINES // 2 % n, axis=0)   # pixel y of the picture stands in row y mod n
    return unfold(folded, weights(s.astype(complex), r), r)


# [start: weights]
def weights(s, r):
    """How much of every receiver goes into each pixel (least squares)."""
    n = LINES // r
    a = s.reshape(COILS, r, n, PIXELS).transpose(2, 3, 0, 1)
    h = a.conj().swapaxes(-1, -2)
    return np.linalg.solve(h @ a, h).transpose(2, 3, 0, 1)
# [end: weights]


# [start: unfold]
def unfold(folded, w, r):
    """Weighted sum over the receivers."""
    out = np.einsum("rcyx,cyx->ryx", w, folded)
    return out.reshape(LINES, PIXELS)
# [end: unfold]


# --- program 2: the same sums, prepared before the scan
class Prepared:
    def __init__(self, s, r=1, kind=np.complex64):
        self.r, self.n, self.kind = r, LINES // r, kind
        real = np.float32 if kind == np.complex64 else np.float64
        self.sign_sample = ((-1.0) ** np.arange(SAMPLES)).astype(real)      # moves the centre of the picture:
        turn = LINES // 2 % self.n == 0                                     # signs instead of moving numbers
        self.sign_line = (np.ones(self.n) if turn else (-1.0) ** np.arange(self.n)).astype(real)
        back = (-1.0) ** (np.arange(self.n)[:, None] + np.arange(64, 192))
        self.w = (weights(s.astype(complex), r) * back).astype(kind)
        self.rows = np.zeros((COILS, self.n, PIXELS), kind)

    # [start: line]
    def line(self, i, samples):
        """Line i has just arrived: [receiver, sample]."""
        x = sf.ifft(samples * self.sign_sample, axis=1)
        self.rows[:, i] = x[:, 64:192] * self.sign_line[i]

    def finish(self):
        """Only this is left to do after the last line."""
        folded = sf.ifft(self.rows, axis=1)
        return unfold(folded, self.w, self.r)
    # [end: line]

    def __call__(self, raw, lines=None):
        """All lines at once, [line in time, sample, receiver]."""
        i = np.arange(self.n) if lines is None else np.asarray(lines) // self.r
        x = sf.ifft(raw.transpose(2, 0, 1).astype(self.kind, copy=False) * self.sign_sample, axis=2)
        self.rows[:, i] = x[:, :, 64:192] * self.sign_line[i][:, None]
        return self.finish()


def tube_place(img, near=0.0, reach=30.0):
    """Place of the tube on x: the shift of a resting tube that fits the grey values best, mm."""
    y, x = axis(), axis()
    band = abs(y) < 12
    part = abs(img)[band]
    look = abs(x - near) < reach + 15
    cs = np.arange(near - reach, near + reach + 0.1, 1.0)
    err = np.array([((part - picture(c)[band])[:, look] ** 2).sum() for c in cs])
    i = int(np.clip(err.argmin(), 1, len(cs) - 2))
    a, b, c = err[i - 1:i + 2]                             # parabola through the three smallest
    return float(cs[i] + 0.5 * (a - c) / (a - 2 * b + c))
