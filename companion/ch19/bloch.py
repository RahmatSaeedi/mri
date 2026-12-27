"""Chapter 19: a small Bloch simulator, and a reader for the Pulseq files that this chapter writes.

It needs only numpy. Units: s, m, Hz (offsets AND the size of B1, as in a .seq file), gradients in Hz/m,
areas of gradients in 1/m, phases in radians. Sign of the book: M+ = Mx + i My turns as exp(-i 2 pi f t).
"""
from __future__ import annotations

import math

import numpy as np

TURN = 2 * math.pi


# [start: step]
def step(m, z, dt, f, b1, phase, t1, t2):
    """Constant fields: turn, then relax. f, b1 in Hz; m = Mx + i My."""
    size = np.sqrt(f**2 + b1**2)                      # effective field, Hz
    unit = np.where(size > 0, size, 1.0)
    n, nz = b1 * np.exp(1j * phase) / unit, f / unit  # its direction: (nx + i ny, nz)
    c, s = np.cos(TURN * size * dt), np.sin(TURN * size * dt)
    along = ((np.conj(n) * m).real + nz * z) * (1 - c)
    turned = m * c - 1j * (nz * m - n * z) * s + n * along
    z = z * c - (np.conj(n) * m).imag * s + nz * along
    return turned * np.exp(-dt / t2), 1 + (z - 1) * np.exp(-dt / t1)
# [end: step]


class Spins:
    """Isochromats: place (m), offset (Hz), T1, T2 (s) and weight; every array has one entry for each spin."""

    def __init__(self, x=0.0, y=0.0, f=0.0, t1=1.0, t2=0.1, weight=1.0):
        self.x, self.y, self.f, self.t1, self.t2, self.weight = (
            np.array(a, float) for a in np.broadcast_arrays(*map(np.atleast_1d, (x, y, f, t1, t2, weight))))
        self.rest()

    def rest(self):
        self.m, self.z = np.zeros(self.x.size, complex), np.ones(self.x.size)

    def pulse(self, duration, b1, phase, dt=10e-6):
        n = max(1, round(duration / dt))
        for _ in range(n):
            self.m, self.z = step(self.m, self.z, duration / n, self.f, b1, phase, self.t1, self.t2)

    def free(self, t, ax=0.0, ay=0.0):
        """Exact: only the area of a gradient counts (1/m)."""
        self.m = self.m * np.exp(-1j * TURN * (self.f * t + ax * self.x + ay * self.y) - t / self.t2)
        self.z = 1 + (self.z - 1) * np.exp(-t / self.t1)

    def signal(self):
        return np.dot(self.weight, self.m)


# ---------------------------------------------------------------- the file
def unpack(numbers, count):
    """Shape of a .seq file: list of differences; two equal ones are followed by the number of further repeats."""
    numbers = [float(v) for v in numbers]
    if len(numbers) == count:
        return np.array(numbers)
    out, i = [], 0
    while i < len(numbers):
        out.append(numbers[i])
        if i + 2 < len(numbers) and numbers[i] == numbers[i + 1]:
            out += [numbers[i]] * (int(numbers[i + 2]) + 1)
            i += 3
        else:
            i += 1
    if len(out) != count:
        raise ValueError(f"shape has {len(out)} samples, not {count}")
    return np.cumsum(out)


def read_seq(path):
    """Blocks of a Pulseq 1.5 file with rectangular pulses, trapezoids and ADC; anything else is refused."""
    part, table = None, {}
    with open(path, encoding="utf-8") as fh:
        for line in fh:
            line = line.split("#")[0].strip()
            if line.startswith("["):
                part = line.strip("[]")
                table[part] = []
            elif line:
                table[part].append(line.split())
    version = {k: int(v) for k, v in table["VERSION"]}
    if (version["major"], version["minor"]) != (1, 5):
        raise ValueError(f"this reader knows format 1.5 only, the file says {version}")
    if table.get("GRADIENTS") or table.get("EXTENSIONS"):
        raise ValueError("arbitrary gradients and extensions are not supported here")
    raster = float(dict((r[0], r[1]) for r in table["DEFINITIONS"])["BlockDurationRaster"])
    shapes, key = {}, None
    for r in table.get("SHAPES", []):
        if r[0] == "shape_id":
            key = int(r[1])
        elif r[0] == "num_samples":
            shapes[key] = [int(r[1])]
        else:
            shapes[key].append(r[0])
    shapes = {k: unpack(v[1:], v[0]) for k, v in shapes.items()}
    rf, trap, adc = {}, {}, {}
    for r in table.get("RF", []):
        mag, when = shapes[int(r[2])], shapes[int(r[4])]
        if np.ptp(mag) > 1e-9:
            raise ValueError("this reader knows rectangular pulses only")
        rf[r[0]] = {"b1": float(r[1]) * mag[0], "delay": float(r[6]) * 1e-6, "phase": float(r[10]),
                    "duration": (when[-1] - when[0]) * 1e-6}
    for r in table.get("TRAP", []):
        trap[r[0]] = (float(r[1]), *(float(v) * 1e-6 for v in r[2:6]))        # Hz/m; rise, flat, fall, delay in s
    for r in table.get("ADC", []):
        adc[r[0]] = {"n": int(r[1]), "dwell": float(r[2]) * 1e-9, "delay": float(r[3]) * 1e-6, "phase": float(r[7])}
    return [{"duration": int(b[1]) * raster, "rf": rf.get(b[2]), "gx": trap.get(b[3]), "gy": trap.get(b[4]),
             "gz": trap.get(b[5]), "adc": adc.get(b[6])} for b in table["BLOCKS"]]


def area(g, t):
    """Area (1/m) of a trapezoid from its block start to time t."""
    if g is None:
        return 0.0
    amp, rise, flat, fall, delay = g
    t = min(max(t - delay, 0.0), rise + flat + fall)
    a = amp * min(t, rise)**2 / (2 * rise)
    a += amp * min(max(t - rise, 0.0), flat)
    late = max(t - rise - flat, 0.0)
    return a + amp * (late - late**2 / (2 * fall))


# [start: run]
def run(blocks, spins, dt=10e-6, wipe=False):
    """Play the blocks to the spins; one row of samples for each ADC event. wipe=True: remove the old
    transverse magnetization before each excitation, which no real machine can do."""
    rows = []
    for b in blocks:
        now, done = 0.0, [0.0, 0.0]

        def go(t):
            nonlocal now, done
            new = [area(b["gx"], t), area(b["gy"], t)]
            spins.free(t - now, new[0] - done[0], new[1] - done[1])
            now, done = t, new

        if b["rf"]:
            p = b["rf"]
            go(p["delay"])
            if wipe and p["b1"] * p["duration"] < 0.3:   # an excitation, not a refocusing pulse
                spins.m[:] = 0
            spins.pulse(p["duration"], p["b1"], p["phase"], dt)
            now += p["duration"]
        if b["adc"]:
            a, row = b["adc"], []
            for i in range(a["n"]):
                go(a["delay"] + (i + 0.5) * a["dwell"])
                row.append(spins.signal())
            rows.append(np.array(row) * np.exp(-1j * a["phase"]))    # the receiver follows the pulse
        go(b["duration"])
    return np.array(rows)
# [end: run]


def image(rows):
    """k-space (ky, kx) -> image (y, x); the kernel of the signal is exp(-i 2 pi k r)."""
    return np.fft.fftshift(np.fft.ifft2(np.fft.ifftshift(rows))) * rows.size
