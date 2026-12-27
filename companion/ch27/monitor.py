"""Field probes: what a set of probes can see, and how often the frequency of the bench magnet must be renewed.

    python monitor.py
"""
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bookdata import read, write_csv, write_output  # noqa: E402

from ch27.harmonics import basis, sphere_points  # noqa: E402

GAMMA = 42.577e6
CORNERS = 0.1 * np.array([[1, 1, 1], [1, -1, -1], [-1, 1, -1], [-1, -1, 1]]) / math.sqrt(3)       # tetrahedron


# [start: probes]
def solve(points, change, top):
    """Field change (tesla) of order 0..top from the readings of the probes; returns it at any points."""
    c = np.linalg.pinv(basis(points, top)[0]) @ change
    return lambda q: basis(q, top)[0] @ c
# [end: probes]


def change_of_field(p):
    """An example: common 0.5 uT, gradient 20 uT/m along x, and a second-order part of 50 uT/m2."""
    x, y, z = p.T
    return 0.5e-6 + 20e-6 * x + 50e-6 * (z * z - (x * x + y * y) / 2)


def out_probes(noise=2e-9):
    head = sphere_points(0.08, 500)
    truth = change_of_field(head)
    lines = [f"change to find: 0.5 uT + 20 uT/m along x + 50 uT/m2 of second order; noise {noise * 1e9:.0f} nT per probe", "",
             "probes    order    unknowns    condition    largest error in a ball of 8 cm (Hz)"]
    rng = np.random.default_rng(3)
    for name, p, tops in (("4", CORNERS, (0, 1)), ("16", sphere_points(0.1, 16), (1, 2, 3)), ("32", sphere_points(0.1, 32), (2, 3, 4))):
        for top in tops:
            a = basis(p, top)[0]
            worst = [abs(solve(p, change_of_field(p) + rng.normal(0, noise, len(p)), top)(head) - truth).max() for _ in range(50)]
            lines.append(f"{name:>5s} {top:8d} {(top + 1)**2:10d} {np.linalg.cond(a):12.1f} {np.median(worst) * GAMMA:20.1f}")
    lines += ["", "readout of 40 ms: phase error (degrees) from 1 Hz: " f"{360 * 0.04:.1f}"]
    write_output(__file__, "i_probes", lines)


def out_drift(step=2.0):
    """The air becomes 2 K warmer; the magnet follows with its time constant."""
    tau, slope = read("ch26", "bench_magnet_time_constant"), -read("ch26", "bench_magnet_temperature_coefficient")
    f0 = read("ch26", "bench_magnet_field_centre") * GAMMA
    rate = f0 * slope * step / tau
    echo, allowed = 20e-3, 10.0
    hertz = allowed / 360 / echo
    lines = [f"air +{step:.0f} K, time constant {tau:.0f} s: fastest drift {rate:.2f} Hz/s = {rate / f0 * 1e6:.2f} ppm/s",
             f"one minute: {rate * 60:.0f} Hz; after 12 minutes {f0 * slope * step * (1 - math.exp(-720 / tau)):.0f} Hz",
             f"phase error of {allowed:.0f} degrees at an echo time of {echo * 1e3:.0f} ms: {hertz:.2f} Hz",
             f"renew the frequency every {hertz / rate:.1f} s",
             f"a probe that measures the frequency to 0.5 Hz leaves {360 * 0.5 * echo:.1f} degrees"]
    write_output(__file__, "i_drift", lines)
    t = np.linspace(0, 60, 61)
    write_csv("ch27-drift.csv", ("t", "f"), [(q, -f0 * slope * step * (1 - math.exp(-q * 60 / tau)) / 1e3) for q in t])
    return {"bench_drift_rate": (round(rate, 2), "Hz/s", f"fastest drift after a {step:.0f} K step of the air temperature"),
            "bench_frequency_update_interval": (round(math.floor(10 * hertz / rate) / 10, 1), "s",
                                                "phase error at most 10 degrees at an echo time of 20 ms")}


if __name__ == "__main__":
    out_probes()
    out_drift()
