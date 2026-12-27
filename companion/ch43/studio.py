"""Design studio of volume 5: checks a plan on paper for one readout of the bench machine.

    python companion/ch43/studio.py companion/ch43/data/studio-answer.csv
    python companion/ch43/studio.py my-plan.csv        # copy data/studio-empty.csv and fill it in

What the names mean: table "key" of the studio. Times are COMMAND times in microseconds, zero = centre of the pulse in the object. The program knows only the
data of the studio. A plan that passes is no permission to switch anything on.
"""
import csv
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from archive import place, places_needed  # noqa: E402

GBAR = 42.577                                           # Hz per (uT) = kHz/mT
DELAY_G, DELAY_P, DELAY_R = 30, 10, 170                 # us: gradient, pulse, receive (10 coil + 160 filters)
RISE, PULSE, LEAD, HALF_FILTER = 200, 1000, 20, 160     # us
SPARE = 500                                             # us: no gradient and no receiver on longer than this without need
ECHO, READ = 8000, 3200                                 # us: echo in the object, length of the readout
G_SLICE, G_READ, G_MAX, K_MAX = 9.39, 3.67, 10.0, 250   # mT/m, mT/m, mT/m, 1/m
TICK = 0.008                                            # us
INTERVAL, SAVE, PAUSE = 100, 5, 350                     # ms
MARK = (24.0, 10.0, -15.0)                              # marker, patient axes (mm); it lies in the middle plane of the slice
EVENTS = ["slice_up", "gain_on", "pulse_start", "pulse_end", "gain_off", "slice_down", "lobes_up", "lobes_down",
          "receiver_on", "read_up", "read_down", "receiver_off"]
OTHERS = ["rephase", "prephase", "places", "label_minus", "first_x", "first_y", "first_z", "row_x", "col_y", "column", "row"]


def tests(p):
    """(what, needed, got, passed) for every requirement."""
    t = lambda name: p[name]
    out = []

    def rule(what, value, low=None, high=None):
        ok = (low is None or value >= low - 1e-6) and (high is None or value <= high + 1e-6)
        out.append((what, ("" if low is None else f">= {low:g} ") + ("" if high is None else f"<= {high:g}"), value, ok))

    start, end = ECHO - READ / 2, ECHO + READ / 2
    off = max(abs(p[n] / TICK - round(p[n] / TICK)) for n in EVENTS)
    rule("distance from the grid of 8 ns (ticks)", round(off, 4), None, 0)
    rule("pulse starts in the object", t("pulse_start") + DELAY_P, -PULSE / 2, -PULSE / 2)
    rule("pulse ends in the object", t("pulse_end") + DELAY_P, PULSE / 2, PULSE / 2)
    rule("gain on before the pulse command", t("pulse_start") - t("gain_on"), LEAD, 100)
    rule("gain off after the end of the pulse", t("gain_off") - t("pulse_end"), 0, 20)
    rule("slice gradient steady before the pulse", (t("pulse_start") + DELAY_P) - (t("slice_up") + DELAY_G + RISE), 0, SPARE)
    rule("slice gradient steady to the end of the pulse", (t("slice_down") + DELAY_G) - PULSE / 2, 0, SPARE)
    rule("lobes begin after the slice gradient is zero", t("lobes_up") - t("slice_down") - RISE, 0)
    rule("readout gradient rises after the lobes", t("read_up") - t("lobes_down") - RISE, 0)
    rule("readout gradient steady before the first sample", start - (t("read_up") + DELAY_G + RISE), 0, SPARE)
    rule("readout gradient steady to the last sample", t("read_down") + DELAY_G - end, 0, SPARE)
    rule("receiver on early enough for the filters", (start + DELAY_R - 2 * HALF_FILTER) - t("receiver_on"), 0, SPARE)
    rule("receiver on after the gain is off", t("receiver_on") - t("gain_off"), 50)
    rule("receiver off after the last sample has left", t("receiver_off") - (end + DELAY_R), 0, SPARE)
    lobe = t("lobes_down") - t("lobes_up")                                        # area/peak of a lobe with two ramps
    rule("lobes long enough to be flat", lobe, RISE)
    lobe = max(lobe, 1e-9)
    k_need = K_MAX / GBAR * 1e3 / lobe
    rule("phase-encoding gradient (mT/m)", round(k_need, 2), None, G_MAX)
    rule("rephasing and prephasing gradient (mT/m)", max(abs(t("rephase")), abs(t("prephase"))), 0, G_MAX)
    slice_area = G_SLICE * (t("slice_down") + DELAY_G + RISE / 2)
    rule("rephasing area over needed area", round(abs(t("rephase")) * lobe / slice_area, 3), .98, 1.02)
    before = abs(t("prephase")) * lobe / G_READ - RISE / 2                            # flat time until the areas are equal
    rule("echo in the object (us)", round(t("read_up") + DELAY_G + RISE + before, 1), ECHO - 8, ECHO + 8)
    rule("places in the buffer", t("places"), places_needed(INTERVAL, SAVE, PAUSE))
    rule("part of a place", t("places") % 1, None, 0)
    rule("subtracted from the time at the filters", t("label_minus"), DELAY_R, DELAY_R)
    # Geometry: any file is accepted that puts the marker in its place and the slice where it was measured.
    first, way = (t("first_x"), t("first_y"), t("first_z")), (t("row_x"), 0, 0, 0, t("col_y"), 0)
    rule("length of the row direction", abs(t("row_x")), 1, 1)
    rule("length of the column direction", abs(t("col_y")), 1, 1)
    seen = place(first, way, (2, 2), t("column"), t("row"))
    for name, got, want in zip("xyz", seen, MARK):
        rule(f"marker in the file, {name} (mm)", float(got), want, want)
    for name, k in (("column", 0), ("row", 1)):
        rule(f"{name} of the marker is a pixel", t(name), 0, 63)
        centre = -first[k] / (2 * way[4 * k]) if way[4 * k] else -1            # pixel at the centre of the slice
        rule(f"{name} at the centre of the slice (31 or 32)", centre, 31, 32)
        rule(f"half pixels ({name})", centre % 1, None, 0)
    return out


def table(p):
    """Rows of the table of events: name, ticks from the first command, ticks to wait. Instants are rounded."""
    order = sorted(EVENTS, key=lambda n: (p[n], EVENTS.index(n)))
    zero = p[order[0]]
    ticks = [round((p[n] - zero) / TICK) for n in order]
    return [(n, k, k - q) for n, k, q in zip(order, ticks, [0] + ticks)]


def read_plan(path):
    with open(path, encoding="utf-8-sig") as fh:
        rows = {r["name"].strip(): r["value"].strip() for r in csv.DictReader(fh)}
    empty = [n for n in EVENTS + OTHERS if not rows.get(n)]
    if empty:
        sys.exit("still empty: " + ", ".join(empty))
    return {n: float(rows[n]) for n in EVENTS + OTHERS}


def report(p):
    lines = [f"{'ok  ' if ok else 'FAIL'} {what}: {got:g}  (needed {need.strip()})" for what, need, got, ok in tests(p)]
    lines += [f"{n:13s} tick {k:8d}  wait {w:7d}" for n, k, w in table(p)]
    lines.append("all requirements met" if all(x[3] for x in tests(p)) else "NOT all requirements met")
    return lines


if __name__ == "__main__":
    if len(sys.argv) != 2 or sys.argv[1].startswith("-"):
        sys.exit(__doc__)
    print("\n".join(report(read_plan(sys.argv[1]))))
