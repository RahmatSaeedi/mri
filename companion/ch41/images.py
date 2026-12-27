"""Chapter 41: the three simulated images of the scene. Same noise in all; water of a right image has the pixel value 100."""
from __future__ import annotations

import io
import os
import sys

import numpy as np
from scipy.special import j1

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
from bookdata import ROOT, write_output  # noqa: E402
from prescan import slice_signal  # noqa: E402

FOV, N, NOISE = 0.128, 64, 4.0
MORNING = [(0, 0, 46, 1), (-18, 14, 11, -1), (18, 14, 7, -1), (0, -20, 9, -1)]                    # x, y, radius (mm), value
AFTERNOON = [(0, 0, 50, 1), (0, 24, 8, -1), (-22, -6, 8, -1), (22, -6, 8, -1), (0, -28, 5, -1), (0, 0, 4, -1)]


def image(shapes, factor, seed):
    k = (np.arange(N) - N // 2) / FOV
    kx, ky = np.meshgrid(k, k)
    kr = np.maximum(np.hypot(kx, ky), 1e-9)
    s = np.zeros((N, N), complex)
    for x, y, r, v in shapes:
        x, y, r = 1e-3 * x, 1e-3 * y, 1e-3 * r
        s += v * r * j1(2 * np.pi * kr * r) / kr * np.exp(-2j * np.pi * (kx * x + ky * y))
    im = np.fft.fftshift(np.fft.ifft2(np.fft.ifftshift(s))) * N * N / (FOV * N) ** 2 * N * N / (N * N)
    im = im / np.abs(im[30:34, 44:48]).mean() * 100 * factor if shapes is MORNING else im / np.abs(im[36:40, 42:46]).mean() * 100 * factor
    rng = np.random.default_rng(seed)
    return im + rng.normal(0, NOISE, (N, N)) + 1j * rng.normal(0, NOISE, (N, N))


def save(name, im, top=125):
    from PIL import Image
    a = np.clip(np.abs(im) / top, 0, 1)[::-1]
    buf = io.BytesIO()
    Image.fromarray((255 * a).astype("uint8")).resize((512, 512), Image.BICUBIC).save(buf, "PNG")
    path = os.path.join(ROOT, "diagrams", "data", name)
    if not os.path.exists(path) or open(path, "rb").read() != buf.getvalue():
        open(path, "wb").write(buf.getvalue())


def main():
    dark = slice_signal(6000 / 22000) / slice_signal(1)                      # whole slice
    out = []
    for name, shapes, f, seed, roi in (("morning", MORNING, 1.0, 1, (30, 34, 44, 48)), ("dark", AFTERNOON, dark, 2, (36, 40, 42, 46)), ("right", AFTERNOON, 1.0, 3, (36, 40, 42, 46))):
        im = image(shapes, f, seed)
        a, b, c, d = roi
        corner = np.abs(im[:8, :8])
        out.append(f"{name:8s} water {np.abs(im[a:b, c:d]).mean():6.1f}, corner without signal {corner.mean():.2f} (noise of one channel {corner.mean() / np.sqrt(np.pi / 2):.2f})")
        save(f"ch41-im-{name}.png", im)
    write_output(__file__, "h_images", out)


if __name__ == "__main__":
    main()
