"""A model head at 3 T: the field of five air spaces, two-echo maps, and shimming of the volume and of slices.

    python person.py       about 40 seconds

The head is an ellipsoid of tissue with five round air spaces; it is a model for teaching, not a person.
Axes: x to the left, y to the front, z to the crown (along B0), millimetres.
"""
import heapq
import math
import os
import sys

for _name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_name, "2")                    # many threads fight over small matrices
import numpy as np  # noqa: E402
from scipy.optimize import lsq_linear

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bookdata import write_csv, write_output  # noqa: E402

from ch27.harmonics import basis  # noqa: E402

F0 = 127.7                                               # Hz per ppm at 3 T
CHANGE = 9.41                                            # ppm, air minus tissue (chapter 8)
AXES = (70.0, 88.0, 65.0)                                # half axes of the brain volume
AIR = (((0, 52, -48), 14.0), ((52, -10, -50), 9.0), ((-52, -10, -50), 9.0),      # sinus, two ears
       ((0, 95, -135), 60.0), ((0, -100, -140), 55.0))   # under the chin, behind the neck: centre, radius
STEP = 4.0


# [start: field]
def off_resonance(p):
    """Frequency offset (Hz at 3 T) of the air spaces, first order in susceptibility."""
    total = np.zeros(len(p))
    for centre, a in AIR:
        r = p - np.array(centre, float)
        d = np.sqrt((r**2).sum(1))
        total += CHANGE / 3 * (a / np.maximum(d, a))**3 * (3 * (r[:, 2] / np.maximum(d, 1e-9))**2 - 1) * F0
    return total
# [end: field]


def head(step=STEP):
    g = [np.arange(-a, a + 0.1, step) for a in AXES]
    p = np.stack([v.ravel() for v in np.meshgrid(*g, indexing="ij")], axis=1)
    inside = ((p / AXES)**2).sum(1) <= 1
    for centre, a in AIR:
        inside &= ((p - np.array(centre))**2).sum(1) > (a + 2)**2      # wall of bone and mucosa
    return p[inside]


def shapes(p, top):
    return basis(p[:, [2, 1, 0]] / 1e3, top, 0.1)[0]


def loops(radius=0.125, rows=4, columns=12, size=0.0235):
    """48 small loops on a cylinder round the head: centres and outward normals (m)."""
    phi = 2 * np.pi * np.arange(columns) / columns
    z = (np.arange(rows) - (rows - 1) / 2) * 0.05 - 0.01
    n = np.array([[math.cos(a), math.sin(a), 0] for _ in z for a in phi])
    c = np.array([[radius * math.cos(a), radius * math.sin(a), h] for h in z for a in phi])
    return c, n, size


def loop_field(p, turns=100):
    """Hz per ampere at the points of each loop, by straight pieces of wire (Biot-Savart)."""
    c, n, size = loops()
    out = np.zeros((len(p), len(c)))
    t = np.linspace(0, 2 * np.pi, 25)
    for j in range(len(c)):
        u = np.array([-n[j, 1], n[j, 0], 0])
        w = np.cross(n[j], u)
        ring = c[j] + size * (np.cos(t)[:, None] * u + np.sin(t)[:, None] * w)
        middle, piece = (ring[1:] + ring[:-1]) / 2, np.diff(ring, axis=0)
        for q, l in zip(middle, piece):
            r = p / 1e3 - q
            out[:, j] += 1e-7 * (l[0] * r[:, 1] - l[1] * r[:, 0]) / (r**2).sum(1)**1.5
    return out * turns * 42.577e6


def out_shim():
    p = head()
    f = off_resonance(p)
    def sd(v): return float(np.std(v))
    rows, done = [("no shim", f - f.mean())], {}
    for top, name in ((1, "order 1, whole volume"), (2, "order 1-2, whole volume"), (3, "order 1-3, whole volume")):
        a = shapes(p, top)
        rows.append((name, f - a @ np.linalg.lstsq(a, f, rcond=None)[0]))
    zs = np.unique(p[:, 2])
    for top, name in ((1, "order 1, each slice"), (2, "order 1-2, each slice"), (3, "order 1-3, each slice")):
        rest = np.zeros(len(p))
        for z in zs:
            k = p[:, 2] == z
            a = shapes(p[k], top)
            rest[k] = f[k] - a @ np.linalg.lstsq(a, f[k], rcond=1e-6)[0]
        rows.append((name, rest))
    b = loop_field(p)
    one = np.c_[b, np.ones(len(p))]
    limit = np.r_[np.ones(48), 1e6]
    w = lsq_linear(one, f, bounds=(-limit, limit)).x
    rows.append(("48 loops, whole volume", f - one @ w))
    rest, used = np.zeros(len(p)), []
    for z in zs:
        k = p[:, 2] == z
        w = lsq_linear(one[k], f[k], bounds=(-limit, limit)).x
        rest[k] = f[k] - one[k] @ w
        used.append(np.abs(w[:48]).mean())
    rows.append(("48 loops, each slice", rest))
    lines = [f"{len(p)} voxels of {STEP:.0f} mm, 3 T", "", "shim                         SD (Hz)   95 % of voxels within (Hz)   largest (Hz)"]
    for name, v in rows:
        done[name] = sd(v)
        lines.append(f"{name:26s} {sd(v):8.1f} {np.percentile(abs(v), 95):16.0f} {abs(v).max():24.0f}")
    lines += ["", f"48 loops of 47 mm, 100 turns, at most 1 A: mean current for slices {np.mean(used):.2f} A"]
    write_output(__file__, "g_shim", lines)
    write_csv("ch27-headshim.csv", ("i", "sd"), [(i + 1, sd(v)) for i, (_, v) in enumerate(rows)])
    z0 = zs[abs(zs + 24).argmin()]
    k = (p[:, 2] == z0) & (abs(p[:, 0]) < 1)
    return done, z0, k


# [start: unwrap]
def unwrap(phase, mask):
    """Neighbour by neighbour from the middle, the smallest phase step first."""
    out, seen = np.where(mask, phase, 0.0), np.zeros_like(mask)
    start = tuple(np.argwhere(mask)[len(np.argwhere(mask)) // 2])
    seen[start], heap = True, []

    def push(i, j):
        for a, b in ((i + 1, j), (i - 1, j), (i, j + 1), (i, j - 1)):
            if 0 <= a < mask.shape[0] and 0 <= b < mask.shape[1] and mask[a, b] and not seen[a, b]:
                step = np.angle(np.exp(1j * (phase[a, b] - phase[i, j])))
                heapq.heappush(heap, (abs(step), a, b, out[i, j] + step))
    push(*start)
    while heap:
        _, a, b, value = heapq.heappop(heap)
        if not seen[a, b]:
            seen[a, b], out[a, b] = True, value
            push(a, b)
    return out, seen
# [end: unwrap]


def out_map(z=-30.0, snr=50.0):
    x, y = np.arange(-72, 73, 3.0), np.arange(-90, 91, 3.0)
    gx, gy = np.meshgrid(x, y, indexing="ij")
    p = np.stack([gx.ravel(), gy.ravel(), np.full(gx.size, z)], axis=1)
    mask = ((p / AXES)**2).sum(1) <= 1
    for centre, a in AIR:
        mask &= ((p - np.array(centre))**2).sum(1) > (a + 2)**2
    f = off_resonance(p)
    f = f - f[mask].mean()
    rng = np.random.default_rng(27)
    lines = [f"slice z = {z:.0f} mm, {mask.sum()} voxels, SNR {snr:.0f} in each echo",
             f"true offset: {f[mask].min():.0f} to {f[mask].max():.0f} Hz", "",
             "echo      range      noise (Hz)          voxels    wrong after",
             "spacing   +-(Hz)   formula  measured     wrapped   unwrapping"]
    shape, kept = gx.shape, None
    for dt in (0.5e-3, 1.0e-3, 2.30e-3, 4.6e-3):
        def echo(t):
            return np.exp(-2j * np.pi * f * t) + (rng.normal(size=len(f)) + 1j * rng.normal(size=len(f))) / snr
        ph = np.angle(echo(3e-3 + dt) / echo(3e-3))
        direct = -ph / (2 * np.pi * dt)
        wrapped = mask & (abs(f) > 0.5 / dt)
        un, seen = unwrap(ph.reshape(shape), mask.reshape(shape))
        g = -un.ravel() / (2 * np.pi * dt)
        turns = np.round(np.median((g - f)[mask]) * dt) / dt        # one whole turn common to all voxels
        g = g - turns
        good = mask & ~wrapped
        noise = np.std((direct - f)[good & (abs(direct - f) < 0.5 / dt)])
        wrong = mask & (abs(g - f) > 0.5 / dt)
        lines.append(f"{dt * 1e3:5.2f} ms {0.5 / dt:8.0f} {math.sqrt(2) / snr / (2 * np.pi * dt):9.2f} {noise:9.2f}"
                     f" {wrapped.sum():11d} {wrong.sum():11d}")
        if dt == 2.30e-3:
            kept = (direct, g)
    write_output(__file__, "f_map", lines)
    line = (abs(gx.ravel()) < 1) & mask
    write_csv("ch27-line.csv", ("y", "true", "wrapped", "unwrapped"),
              [(a, b, c, d) for a, b, c, d in zip(p[line, 1], f[line], kept[0][line], kept[1][line])])
    return f, mask


if __name__ == "__main__":
    out_map()
    out_shim()
