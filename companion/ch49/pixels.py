"""Finer pixels in chapter 49: zero filling, shifted slices and a trained linear network; noise floor.

    python companion/ch49/pixels.py        (about two seconds)
"""
import os
import sys

import numpy as np
from scipy.optimize import nnls
from scipy.special import ive

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bookdata import write_csv, write_output  # noqa: E402

STEP, THICK, LENGTH = 0.5, 5.0, 40.0                         # mm: fine step, slice thickness, length of the scene
NOISE = 0.01                                                 # noise of one slice value, water = 1
Z = np.arange(-LENGTH / 2, LENGTH / 2, STEP) + STEP / 2
TWO = ((abs(Z - 1.5) < .5) | (abs(Z + 1.5) < .5)) * 1.0      # two layers of 1 mm, 2 mm of water between them
ONE = (abs(Z) < 1.0) * 1.0                                   # one layer of 2 mm


def slices(shift):
    """Matrix from the fine profile to the slice values of a stack moved by `shift` mm (ideal slice edges)."""
    edges = np.arange(-LENGTH / 2 - THICK / 2, LENGTH / 2 + THICK, THICK) + shift
    return np.array([((Z > a) & (Z < a + THICK)) * STEP / THICK for a in edges[:-1]])


def joined(values, matrix, bins=2):
    """Profile in steps of 1 mm, never negative, that explains all stacks best."""
    wide = np.repeat(np.eye(len(Z) // bins), bins, axis=0)
    return wide @ nnls(matrix @ wide, values)[0]


def learned(matrix, rng, count=4000):
    """Linear rule with the smallest mean square error on examples that all have two layers of 1 mm."""
    scenes = np.zeros((count, len(Z)))
    for s in scenes:
        middle, half = rng.uniform(-10, 10), rng.uniform(1, 2)
        s[(abs(Z - middle - half) < .5) | (abs(Z - middle + half) < .5)] = 1
    data = scenes @ matrix.T + rng.normal(0, NOISE, (count, len(matrix)))
    return np.linalg.lstsq(data, scenes, rcond=None)[0].T


def mean_magnitude(signal):
    """Mean of the magnitude (Rice distribution) in units of the noise of one part."""
    q = signal ** 2 / 4
    return np.sqrt(np.pi / 2) * ((1 + 2 * q) * ive(0, q) + 2 * q * ive(1, q))


def main():
    rng = np.random.default_rng(3)
    single = slices(0)
    shifts = [-2, -1, 0, 1, 2]
    five = np.vstack([slices(s) for s in shifts])
    rule = learned(single, rng)
    out = {}
    for name, scene in (("two", TWO), ("one", ONE)):
        clean = single @ scene
        out[name] = dict(scene=scene, slice=clean, learned=rule @ clean,
                         joined=joined(five @ scene + rng.normal(0, NOISE, len(five)), five))
    middle = int(np.argmax(out["two"]["slice"]))
    lines = [f"middle slice value: two layers {out['two']['slice'][middle]:.3f}, "
             f"one layer {out['one']['slice'][middle]:.3f}",
             f"largest difference of all slice values: {abs(out['two']['slice'] - out['one']['slice']).max():.1e}",
             f"largest difference after the learned rule: {abs(out['two']['learned'] - out['one']['learned']).max():.1e}",
             "", "five stacks moved by 1 mm: water at the middle / at 1.5 mm",
             f"two layers: {out['two']['joined'][abs(Z) < .5].mean():.2f} / {out['two']['joined'][(abs(Z) > 1) & (abs(Z) < 2)].mean():.2f}",
             f"one layer : {out['one']['joined'][abs(Z) < .5].mean():.2f} / {out['one']['joined'][(abs(Z) > 1) & (abs(Z) < 2)].mean():.2f}"]
    for off in (0, .5):                                      # .5: layers do not fit the steps of 1 mm
        trials = []
        for _ in range(200):
            pair = [joined(five @ np.roll(q, round(off / STEP)) + rng.normal(0, NOISE, len(five)), five) for q in (TWO, ONE)]
            dark = [p[abs(Z - off) < .5].mean() < p[(abs(Z - off) > 1) & (abs(Z - off) < 2)].mean() for p in pair]
            trials.append((dark[0], not dark[1]))
        right = np.mean(trials, 0) * 100
        lines.append(f"200 repetitions, layers {off} mm off the steps, told apart: two {right[0]:.0f} %, one {right[1]:.0f} %")
    write_output(__file__, "layers", lines)
    s = np.array([0, 1, 2, 3, 5, 10.0])
    m = mean_magnitude(s)
    write_output(__file__, "floor", ["signal/noise   mean of magnitude   too large by %"] + [
        f"{a:8.0f} {b:16.2f} " + (f"{100 * (b / a - 1):16.1f}" if a else "               -") for a, b in zip(s, m)])
    write_csv("ch49-layers.csv", ["z", "two", "one", "learned", "jtwo", "jone"],
              [r for r in zip(Z, TWO, ONE, out["two"]["learned"], out["two"]["joined"], out["one"]["joined"]) if abs(r[0]) < 6])
    return out, m


if __name__ == "__main__":
    main()
