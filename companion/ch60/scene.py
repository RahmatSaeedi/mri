"""Chapter 60: sixty daily readings of the bench machine, one hidden change; temperature; readjusting.

    python companion/ch60/scene.py

Everything is simulated. The daily number is the image SNR of a bottle from the difference of two
images (chapter 57), region of 1600 pixels. Healthy scatter: 1.77 % (number of pixels), 0.8 % (place of
the bottle), and the temperature. From day CHANGE on, a contact in the cable of the receive coil is bad and the ratio falls by 2.5 % (a contact between coil and preamplifier that absorbs 4.9 % of the power).
"""
import math
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bookdata import publish, read, write_csv, write_output  # noqa: E402
from ch60.rules import running_sum, single_days  # noqa: E402

DAYS, BASE, CHANGE, LOSS = 60, 20, 36, 0.025
PIXELS = 1600
PIXEL_PART = 1 / math.sqrt(2 * (PIXELS - 1))        # scatter of a standard deviation, chapter 57
PLACE = 0.008
COPPER = 0.0039                                     # per kelvin, resistance of the coil
WARM = 1 / 293 + 0.5 / 293 + COPPER / 2             # loss of SNR per kelvin: magnetization, thermal noise, resistance
NEED = 86.0                                         # acceptance limit of chapter 57


def series(seed, change=CHANGE, days=DAYS, loss=LOSS):
    rng = np.random.default_rng(seed)
    t = np.arange(1, days + 1)
    kelvin = 0.4 * rng.standard_normal(days) + 0.5 * (t - 1) / 59      # room at the time of the test, minus 20 C
    x = 100 * (1 - WARM * kelvin) * (1 + PLACE * rng.standard_normal(days)) * (1 + PIXEL_PART * rng.standard_normal(days))
    x[t >= change] *= 1 - loss
    return np.round(x, 1), np.round(20 + kelvin, 1)


def accept(x):
    """All conditions with which the series of the story was chosen."""
    b, rest = x[:BASE], x[BASE:]
    m, s = round(b.mean(), 1), round(b.std(ddof=1), 1)
    if (m, s) != (100.0, 2.0) or x.min() <= NEED or (np.abs(b - m) > 3 * s).any():
        return False
    out = np.flatnonzero(np.abs(rest - m) > 3 * s) + BASE + 1
    c = np.array(running_sum(rest, m, s / 2))
    hit = np.flatnonzero(c > 5 * s) + BASE + 1
    up = np.array(running_sum(-rest, -m, s / 2))
    zero = change_day(rest, BASE + 1)[1]
    return (len(out) == 1 and 23 <= out[0] <= CHANGE - 5 and rest[out[0] - BASE - 1] < m
            and len(hit) > 0 and CHANGE + 5 <= hit[0] <= CHANGE + 11 and up.max() <= 5 * s
            and abs(zero - CHANGE) <= 4 and (np.abs(rest - m) >= 2.95 * s).sum() == 1)


def pick(limit=2000000):
    for seed in range(limit):
        if accept(series(seed)[0]):
            return seed
    raise RuntimeError("no series")


def change_day(rest, first, mean=100.0, s=2.0):
    """Alarm day and the day after the last zero of the running sum before the alarm."""
    c = running_sum(rest, mean, s / 2)
    for i, v in enumerate(c):
        if v > 5 * s:
            zero = max([j for j in range(i) if c[j] == 0], default=-1)
            return first + i, first + zero + 1
    return None, None


def many(runs=4000, seed=11):
    """How well does the last zero show the day of the change? Known mean and scatter; no alarm before the change."""
    rng = np.random.default_rng(seed)
    late, start = [], []
    for _ in range(runs):
        x = 100 + 2 * rng.standard_normal(75)
        x[15:] -= 2.5
        a, z = change_day(x, 21)
        if a is None or a < 36:
            continue
        late.append(a - 36 + 1)
        start.append(z - 36)
    return np.array(late), np.array(start), runs


def cables(seed=21, repeats=20):
    """New data: old and new cable in turn, the bottle is not moved."""
    rng = np.random.default_rng(seed)
    noise = 1 + PIXEL_PART * rng.standard_normal((2, repeats))
    return 100 * (1 - LOSS) * noise[0], 100 * noise[1]


def frequency(seed=2, step=-600.0, day=55, days=80):
    """Separate data, 80 days: frequency of the bench magnet and its temperature; from `day` on a lasting change of `step` hertz."""
    slope = read("ch26", "bench_magnet_temperature_coefficient") * 2129000.0
    rng = np.random.default_rng(seed)
    t = np.arange(1, days + 1)
    kelvin = 0.5 * rng.standard_normal(days) + 2.5 / (1 + np.exp(-(t - 50) / 6))
    f = slope * kelvin + np.where(t >= day, step, 0.0) + 5 * rng.standard_normal(days)
    seen = kelvin + 0.05 * rng.standard_normal(days)                   # thermometer in the magnet
    return t, seen, f, slope


def readjust(walk, policy, days=60, runs=4000, seed=4, r=0.5):
    """Length of the phantom: true error of the machine (mm) when the scale is readjusted by a rule."""
    rng = np.random.default_rng(seed)
    error, squares, seen = np.zeros(runs), 0.0, 0.0
    for _ in range(days):
        error = error + walk * rng.standard_normal(runs)
        reading = error + r * rng.standard_normal(runs)
        squares += (error**2).mean() / days
        seen += (reading**2).mean() / days
        if policy == "always":
            error = error - reading
        elif policy == "half":
            error = error - reading / 2
        elif policy == "limit":
            error = np.where(np.abs(reading) > 3 * r, error - reading, error)
    return math.sqrt(squares), math.sqrt(seen)


def main():
    seed_file = os.path.join(os.path.dirname(os.path.abspath(__file__)), "expected", "seed.txt")
    if os.path.exists(seed_file) and accept(series(int(open(seed_file).read()))[0]):
        seed = int(open(seed_file).read())
    else:
        seed = pick()
        os.makedirs(os.path.dirname(seed_file), exist_ok=True)
        open(seed_file, "w").write(f"{seed}\n")
    x, temperature = series(seed)
    rest = x[BASE:]
    c = running_sum(rest, 100.0, 1.0)
    alarm, start = change_day(rest, BASE + 1)
    out = int(np.flatnonzero(np.abs(rest - 100) > 6)[0]) + BASE + 1
    before, after = np.r_[x[BASE:CHANGE - 1]], x[CHANGE - 1:]
    lines = [f"seed {seed}: the first that meets all conditions, series number {seed + 1} (rate: sure.py)",
             f"baseline mean {x[:BASE].mean():.2f}, s {x[:BASE].std(ddof=1):.2f}; loss of SNR per kelvin {100 * WARM:.2f} %",
             f"parts of the scatter: pixels {100 * PIXEL_PART:.2f} %, place {100 * PLACE:.1f} %, 0.4 K {40 * WARM:.2f} %, "
             f"together {100 * math.sqrt(PIXEL_PART**2 + PLACE**2 + (0.4 * WARM)**2):.2f} %",
             f"smallest {x.min()} on day {int(x.argmin()) + 1}, largest {x.max()}; below 94: day {out} ({x[out - 1]})",
             f"alarm of the running sum on day {alarm} ({c[alarm - BASE - 1]:.1f}), last zero before it: change from day {start}; true day {CHANGE}",
             f"mean of days 27 to 31: {x[26:31].mean():.1f} +- {2 / math.sqrt(5):.1f}",
             f"mean of days 21 to 35: {before.mean():.2f}; of days 36 to 60: {after.mean():.2f}, smallest {after.min()}; s after {after.std(ddof=1):.2f}",
             f"mean of days {start} to 60: {x[start - 1:].mean():.2f} +- {2 / math.sqrt(61 - start):.2f}; of the 18 days after the alarm {x[alarm:].mean():.2f}, "
             f"difference from the baseline +- {2 * math.sqrt(1 / 18 + 1 / 20):.2f}",
             f"rest after cable and temperature +- {math.sqrt(4 / (61 - start) + 4 / 20 + 2 * PIXEL_PART**2 * 1e4 / 20):.2f}",
             f"readings below 100 from day {start} on: {(x[start - 1:] < 100).sum()} of {61 - start}",
             f"temperature, mean of days 1 to 20 {temperature[:20].mean():.2f}, days {start} to 60 {temperature[start - 1:].mean():.2f}; "
             f"this explains {100 * WARM * (temperature[start - 1:].mean() - temperature[:20].mean()):.2f} %; needed for {100 - x[start - 1:].mean():.1f} %: "
             f"{(100 - x[start - 1:].mean()) / 100 / WARM:.1f} K"]
    lines += [f"new colleague from day 44: mean of days {start} to 43 {x[start - 1:43].mean():.2f}, of days 44 to 60 {x[43:].mean():.2f}"]
    late, first, runs = many()
    lines += [f"{runs} series with this change: alarm before the change in {100 * (1 - len(late) / runs):.1f} %; days until the alarm, 10, 50, 90 %: "
              f"{np.percentile(late, 10):.0f} {np.percentile(late, 50):.0f} {np.percentile(late, 90):.0f}",
              f"first day by the last zero minus true day, 5, 50, 95 %: {np.percentile(first, 5):.0f} {np.percentile(first, 50):.0f} {np.percentile(first, 95):.0f}; "
              f"within 3 days {100 * (np.abs(first) <= 3).mean():.0f} %, within 5 days {100 * (np.abs(first) <= 5).mean():.0f} %"]
    old, new = cables()
    gap, sd = new.mean() - old.mean(), math.hypot(old.std(ddof=1), new.std(ddof=1)) / math.sqrt(len(old))
    lines += [f"cables, 20 each: old {old.mean():.2f}, new {new.mean():.2f}, difference {gap:.2f} +- {sd:.2f}",
              f"power that the contact absorbs for a loss of 2.5 %: {100 * (1 - (1 - LOSS)**2):.1f} %",
              f"one repeat inside 3 s after a change of 1.25 s: {100 * (1 - 1 / single_days(1.25)):.0f} %, of 3 s: {100 * (1 - 1 / single_days(3)):.0f} %, of 5 s: {100 * (1 - 1 / single_days(5)):.0f} %", ""]
    t, seen, f, slope = frequency()
    left = f - slope * seen
    early = np.polyfit(seen[:BASE], f[:BASE], 1)
    whole = np.polyfit(seen, f, 1)
    left_whole = f - np.polyval(whole, seen)
    left_early = f - np.polyval(early, seen)
    lines += [f"frequency: slope {slope:.0f} Hz/K; readings {f.min():.0f} to {f.max():.0f} Hz; s of the first 20: raw {f[:20].std(ddof=1):.0f}, corrected {left[:20].std(ddof=1):.0f}",
              f"corrected, mean of days 1 to 54 {left[:54].mean():.0f}, of days 55 to 80 {left[54:].mean():.0f}",
              f"slope from days 1 to 20: {early[0]:.0f}, corrected with it: {left_early[20:54].mean():.0f} and {left_early[54:].mean():.0f}",
              f"slope from all 80 days: {whole[0]:.0f}, corrected with it: {left_whole[:54].mean():.0f} and {left_whole[54:].mean():.0f}, s {left_whole.std(ddof=2):.0f}"]
    tau = read("ch26", "bench_magnet_time_constant")
    rise = 2 * (1 - math.exp(-1800 / tau))
    lines += [f"room 2 K warmer for 30 min: magnet {rise:.2f} K, true change {slope * rise:.0f} Hz, by the room thermometer {2 * slope:.0f}, error {slope * (rise - 2):.0f} Hz", "",
              "length of the phantom, reading scatter 0.5 mm: true error of the machine and scatter of the readings (rms of 60 days, mm)",
              "walk mm/day   never          outside 1.5 mm   always   half of the difference"]
    for walk in (0.0, 0.1, 0.3, 1.0):
        lines.append(f"  {walk:.1f}       " + "    ".join("{:.2f} {:.2f}".format(*readjust(walk, p)) for p in ("never", "limit", "always", "half")))
    ten = [101, 98, 100, 102, 97, 96, 99, 96, 97, 95]
    lines += ["", "chance that 40 healthy readings hold at least one outside 3 s: " + f"{100 * (1 - (1 - 1 / single_days(0))**40):.0f} %",
              "ten numbers by hand: " + " ".join(f"{v:.0f}" for v in running_sum(ten, 100, 1)),
              "all readings: " + " ".join(f"{v:.1f}" for v in x)]
    write_output(__file__, "b_scene", lines)
    write_csv("ch60-days60.csv", ("day", "x", "sum"), [(d, x[d - 1], c[d - BASE - 1] if d > BASE else 0) for d in range(1, DAYS + 1)])
    write_csv("ch60-ten.csv", ("day", "x", "sum"), [(i + 1, a, b) for i, (a, b) in enumerate(zip(ten, running_sum(ten, 100, 1)))])
    write_csv("ch60-frequency.csv", ("day", "kelvin", "raw", "left", "whole"), [(a, b, p / 1000, q / 1000, w / 1000) for a, b, p, q, w in zip(t, seen, f, left, left_whole)])
    rng = np.random.default_rng(6)
    r = 0.5 * rng.standard_normal(61)
    write_csv("ch60-adjust.csv", ("day", "left", "adjusted"), [(d, r[d], r[d] - r[d - 1]) for d in range(1, 61)])

    def rec(value, unit, note, tag="computed"):
        return dict(value=value, unit=unit, note=note, tag=tag, source="companion/ch60/scene.py", retrieved="2026-12-24")
    publish("ch60", {
        "daily_ratio_mean": rec(100.0, "", "daily image SNR of the bottle, bench machine, mean of 20 healthy days, simulated"),
        "daily_ratio_scatter": rec(2.0, "", "standard deviation from day to day of the same number"),
        "alarm_limit_single": rec(94.0, "", "mean minus three standard deviations; alarm limit, not the acceptance limit 86"),
        "running_sum_rule": rec([0.5, 5.0], "standard deviations", "allowance and limit of the running sum", "assumed"),
        "false_alarms_single": rec(round(250 / single_days(0), 2), "per year", "one number a day, 250 days, limit three standard deviations, both sides, mean and scatter known"),
        "false_alarms_double": rec(1.1, "per year", "one quantity a day, 250 days, limit three standard deviations or running sum 5, exact baseline"),
        "coil_contact_loss": rec(2.5, "%", "loss of image SNR put into the story by a contact of the receive cable", "assumed"),
    })


if __name__ == "__main__":
    main()
