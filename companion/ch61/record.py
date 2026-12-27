"""Opening story of chapter 61: the record sheet of the bench machine and a second installation of its reconstruction.

    python companion/ch61/record.py

Before calibration, converter and amplifier are assumed to give 2.5 % less current per command than designed. Version 3 of the reconstruction holds a calibration
factor for this; version 4 was installed anew and its factor stands at 1. Images are simulated, nothing was measured.
"""
import hashlib
import math
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bookdata import publish, read, write_csv, write_output  # noqa: E402
from ch58 import machine  # noqa: E402

TRUE = 160.0                                                 # mm between the two tubes
DEMAND = read("ch58", "demand_length")                       # mm
READING_U = 0.4                                              # mm, assumed standard uncertainty of one length reading
ACCEPT = DEMAND - 2 * READING_U                              # mm, largest accepted error
WEAKER = 0.025                                               # assumed: current per command below design, before calibration (chapter 58 tests what is left after it)


# [start: position]
def length_in_image(factor_true, factor_used, warm_gain, reader):
    """Length in mm. factor = true gradient / design gradient; the program divides by the factor it was given."""
    x, y = reader.profile(factor_true * warm_gain)
    return 1000 * reader.distance(x, y) / factor_used
# [end: position]


def warm_gain():
    """Gradient of the healthy amplifier after four scans, relative to its cold value (chapter 58)."""
    return machine.sheet(machine.GOOD)["warm"][1] / machine.sheet(machine.GOOD)["cold"][1]


def lengths(weaker=WEAKER):
    g = warm_gain()
    return tuple(length_in_image(1 - weaker, used, g, machine) for used in (1 - weaker, 1.0))


# [start: chain]
def toy(previous, value):
    """Check number of one row: from the check number before it and its own value."""
    return (10 * previous + value) % 97


def seal(rows):
    """The same idea with a real function: each row carries the fingerprint of all rows before it."""
    mark, out = "", []
    for text in rows:
        mark = hashlib.sha256((mark + text).encode("utf-8")).hexdigest()
        out.append(mark)
    return out
# [end: chain]


def toy_chain(values, start=0):
    out = []
    for v in values:
        start = toy(start, v)
        out.append(start)
    return out


def main():
    old, new = lengths()
    lines = ["length of the 160 mm distance, simulated image, after four scans",
             f"  calibration factor in the settings (version 3): {old:.1f} mm, error {abs(old - TRUE):.1f}",
             f"  factor 1 (version 4, new installation):         {new:.1f} mm, error {abs(new - TRUE):.1f}",
             f"  demand {DEMAND:.1f} mm, reading u {READING_U} mm, accepted error {ACCEPT:.1f} mm", "",
             "gradient less by length with factor 1   error   demand met"]
    for w in (0.0, 0.01, 0.015, 0.02, 0.025, 0.03):
        v = lengths(w)[1]
        lines.append(f"  {100 * w:4.1f} %          {v:.1f} mm            {TRUE - v:.1f}     {'yes' if TRUE - v <= DEMAND else 'no'}")
    edge = 1 - (TRUE - DEMAND) / old
    lines += [f"demand fails from {100 * edge:.1f} % on; the acceptance limit already from {100 * (1 - (TRUE - ACCEPT) / old):.1f} %", ""]
    a, b = [96, 84, 97], [96, 95, 97]
    lines += [f"toy chain {a}: {toy_chain(a)}", f"one value changed {b}: {toy_chain(b)}",
              "sha256 of the first row '96': " + seal(["96"])[0][:16] + "...",
              "sha256 of the first row '97': " + seal(["97"])[0][:16] + "..."]
    write_output(__file__, "a_record", lines)
    g = warm_gain()
    x, y = machine.profile((1 - WEAKER) * g)
    write_csv("ch61-length.csv", ("old", "new", "y"), [(1000 * p / (1 - WEAKER), 1000 * p, q) for p, q in zip(x, y)])

    def rec(value, unit, note, tag="computed"):
        return dict(value=value, unit=unit, note=note, tag=tag, source="companion/ch61/record.py", retrieved="2026-12-24")
    from ch61 import counting, studio
    publish("ch61", {
        "length_with_factor": rec(round(old, 1), "mm", "simulated image of 160 mm, calibration factor of the bore gradient in the settings, after four scans"),
        "length_without_factor": rec(round(new, 1), "mm", "the same data, factor 1 after a new installation of the reconstruction"),
        "length_accepted_error": rec(round(ACCEPT, 1), "mm", "demand 4.0 mm less two standard uncertainties of 0.4 mm of one reading"),
        "bore_gradient_below_design": rec(100 * WEAKER, "%", "current, so gradient, per command below design before calibration: conversion of the command, not a faulty coil; story of chapter 61", "assumed"),
        "units_95_95": rec([counting.needed(.95, .95, k) for k in range(5)], "tests",
                           "independent tests needed for a share of at least 95 % with 95 % confidence, with 0, 1, 2, 3, 4 misses"),
        "studio_plan": rec("reference bottle in every image, bottle weighed", "",
                           "measuring task of the studio: volume of an orange week by week, decline of 5 %; paper design, no person"),
        "studio_change_u_needed": rec(round(100 * studio.needed_u(), 1), "%", "largest standard uncertainty of the change for which a true decline of 5 % is reported with at least 90 %; demand of the studio"),
        "studio_uncertainty_alone": rec(round(100 * studio.difference_u("alone"), 1), "%", "standard uncertainty of the change of volume between two weeks, machine alone"),
        "studio_uncertainty_bottle": rec(round(100 * studio.difference_u("bottle"), 1), "%", "the same with a reference bottle in each image"),
    })


if __name__ == "__main__":
    main()
