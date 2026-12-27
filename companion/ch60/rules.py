"""Chapter 60: price of the rules that watch one number a day.

    python companion/ch60/rules.py

All quantities in units of the healthy scatter s; one reading a day; 250 working days a year.
"""
import math
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bookdata import write_csv, write_output  # noqa: E402

YEAR = 250
K, H = 0.5, 5.0                                   # allowance and limit of the running sum


def tail(z):
    """Chance that a Gaussian reading lies above z."""
    return 0.5 * math.erfc(z / math.sqrt(2))


# [start: sum]
def running_sum(x, mean, k):
    """Losses below the mean, each reduced by k, added up; never below zero."""
    total, out = 0.0, []
    for value in x:
        total = max(0.0, total + (mean - value) - k)
        out.append(total)
    return out
# [end: sum]


def single_days(shift, limit=3.0, scale=1.0):
    """Mean number of days until one reading lies outside mean +- limit."""
    return 1 / (tail((limit - shift) / scale) + tail((limit + shift) / scale))


def sum_days(shift, k=K, h=H, scale=1.0, cells=300):
    """Mean days until a one-sided running sum exceeds h (Markov chain, cells of width w)."""
    w = 2 * h / (2 * cells - 1)
    at = np.arange(cells) * w
    cdf = np.vectorize(lambda z: 1 - tail(z))
    upper = cdf((at[None, :] + w / 2 - at[:, None] + k - shift) / scale)
    lower = cdf((at[None, :] - w / 2 - at[:, None] + k - shift) / scale)
    q = upper - lower
    q[:, 0] = upper[:, 0]
    return float(np.linalg.solve(np.eye(cells) - q, np.ones(cells))[0])


def both(shift, k=K, h=H, scale=1.0):
    """Two running sums, one for losses and one for gains."""
    return 1 / (1 / sum_days(shift, k, h, scale) + 1 / sum_days(-shift, k, h, scale))


def simulate(shift, rule, runs=4000, longest=6000, seed=1, block=250):
    """Mean days until the alarm of a rule object with .start(n) and .step(state, x) -> alarm."""
    rng = np.random.default_rng(seed)
    day = np.zeros(runs)
    alive = np.arange(runs)
    state = rule.start(runs)
    for t in range(1, longest + 1):
        x = rng.standard_normal(len(alive)) + shift
        hit = rule.step(state, x)
        day[alive[hit]] = t
        keep = ~hit
        alive = alive[keep]
        state = {name: v[keep] for name, v in state.items()}
        if not len(alive):
            break
    day[alive] = longest
    return day


class Mixed:
    """Any mixture: single limit, run on one side, running sums, moving average."""

    def __init__(self, single=None, run=None, total=None, average=None):
        self.single, self.run, self.total, self.average = single, run, total, average

    def start(self, n):
        return {name: np.zeros(n) for name in ("up", "down", "high", "low", "z")}

    def step(self, s, x):
        hit = np.zeros(len(x), bool)
        if self.single:
            hit |= np.abs(x) > self.single
        if self.run:
            s["up"][:] = np.where(x > 0, s["up"] + 1, 0)
            s["down"][:] = np.where(x < 0, s["down"] + 1, 0)
            hit |= (s["up"] >= self.run) | (s["down"] >= self.run)
        if self.total:
            s["high"][:] = np.maximum(0, s["high"] + x - K)
            s["low"][:] = np.maximum(0, s["low"] - x - K)
            hit |= (s["high"] > self.total) | (s["low"] > self.total)
        if self.average:
            weight, limit = self.average
            s["z"][:] = weight * x + (1 - weight) * s["z"]
            hit |= np.abs(s["z"]) > limit * math.sqrt(weight / (2 - weight))
        return hit


RULES = [("single 2 s", Mixed(single=2.0)), ("single 3 s", Mixed(single=3.0)),
         ("single 3 s, or 8 on one side", Mixed(single=3.0, run=8)),
         ("running sum, limit 4 s", Mixed(total=4.0)), ("running sum, limit 5 s", Mixed(total=5.0)),
         ("running sum 5 s, or single 3 s", Mixed(total=5.0, single=3.0)),
         ("moving average 0.2, limit 2.95", Mixed(average=(0.2, 2.95)))]
SHIFTS = (0.0, 0.5, 1.25, 3.0)


def remembering(share=0.5, runs=1500, days=1500, seed=13):
    """False alarms a year of both running sums when each reading keeps a share of the day before."""
    rng = np.random.default_rng(seed)
    rule, x = Mixed(total=5.0), rng.standard_normal(runs)
    state, count = rule.start(runs), 0
    for _ in range(days):
        x = share * x + math.sqrt(1 - share**2) * rng.standard_normal(runs)
        hit = rule.step(state, x)
        count += hit.sum()
        for v in state.values():
            v[hit] = 0                                   # a new start after an alarm
    return YEAR * count / runs / days


def baseline(days, draws=1500, seed=3):
    """False alarms a year when mean and scatter come from `days` healthy readings."""
    rng = np.random.default_rng(seed + days)
    x = rng.standard_normal((draws, days))
    m, s = x.mean(axis=1), x.std(axis=1, ddof=1)
    single = np.array([YEAR / single_days(-a / b, 3.0, 1 / b) for a, b in zip(m, s)])
    # a table in shift and scale is not needed: a coarse chain is accurate enough here
    total = np.array([YEAR / (1 / (1 / sum_days(-a / b, scale=1 / b, cells=50) + 1 / sum_days(a / b, scale=1 / b, cells=50)))
                      for a, b in zip(m[:400], s[:400])])
    return np.percentile(s, (10, 90)), np.percentile(single, (10, 50, 90)), np.percentile(total, (10, 50, 90))


def slow_drift(step, days=250, window=20, runs=1500, seed=5):
    """Median day of the alarm of the running sum, and share of machines with one, baseline fixed or moving."""
    rng = np.random.default_rng(seed)
    x = rng.standard_normal((runs, window + days))
    x[:, window:] -= step * np.arange(1, days + 1)
    out = {}
    for name in ("fixed", "moving"):
        total, day = np.zeros(runs), np.full(runs, np.inf)
        for t in range(window, window + days):
            past = x[:, :window] if name == "fixed" else x[:, t - window:t]
            z = (x[:, t] - past.mean(axis=1)) / past.std(axis=1, ddof=1)
            total = np.maximum(0, total - z - K)
            day[(total > H) & np.isinf(day)] = t - window + 1
        out[name] = (float(np.median(day)), float(np.isfinite(day).mean()))
    return out


def main():
    lines = ["rule                               false/year  days until the alarm after a change of", "    " + " " * 40 + "  ".join(f"{s:5.2f} s" for s in SHIFTS[1:])]
    for name, rule in RULES:
        days = [simulate(s, rule).mean() for s in SHIFTS]
        lines.append(f"{name:34s} {YEAR / days[0]:6.2f} ({days[0]:5.0f})  " + "  ".join(f"{d:7.1f}" for d in days[1:]))
    lines += ["", "exact: single 3 s " + " ".join(f"{single_days(s):.1f}" for s in SHIFTS),
              "exact: running sum, one side, 5 s " + " ".join(f"{sum_days(s):.1f}" for s in SHIFTS) + "; both sides, healthy " + f"{both(0):.0f}",
              "exact: running sum, one side, 4 s " + " ".join(f"{sum_days(s, h=4.0):.2f}" for s in SHIFTS) + "; both sides, healthy " + f"{both(0, h=4.0):.0f}",
              "", "chance of seeing 1.25 s within n days, running sum 5 s:"]
    d = simulate(-1.25, Mixed(total=5.0), seed=8)
    lines += [f"  median {np.median(d):.0f}, 10 to 90 % {np.percentile(d, 10):.0f} to {np.percentile(d, 90):.0f}"]
    lines += ["", "scatter of the readings doubled and more: a change of 2.5 units"]
    for s in (1.0, 2.0, 3.0, 5.0):
        lines.append(f"  s = {s:.0f}: change {2.5 / s:.2f} s, single {single_days(2.5 / s):.0f} days, running sum {both(2.5 / s):.0f} days")
    lines += ["", "n pairs of images a day, bottle placed once: scatter, days until the running sum sees 2.5"]
    for n in (1, 4, 16):
        s = math.sqrt(1.77**2 / n + 0.8**2 + 0.28**2)
        lines.append(f"  {n:2d}: {s:.2f}, change {2.5 / s:.2f} s, {sum_days(2.5 / s):.1f} days")
    lines += ["", "readings that keep a share of the day before: running sum, both sides, false alarms a year "
              + ", ".join(f"{share}: {remembering(share):.1f}" for share in (0.0, 0.3, 0.5))]
    lines += ["", f"limit from 20 images in one hour: {3 * 1.77 / 1.96:.2f} s, {YEAR / single_days(0, 3 * 1.77 / 1.96):.1f} false alarms a year"]
    lines += ["", "m numbers a day, each with single 3 s: false alarms a year"]
    lines += [f"  {m:2d}: {YEAR * (1 - (1 - 2 * tail(3))**m):.1f}" for m in (1, 5, 8, 20)]
    lines += ["", "days of baseline: estimated s (10 to 90 %), false alarms a year single 3 s, running sum (10, 50, 90 %)"]
    for n in (5, 10, 20, 40):
        s, a, b = baseline(n)
        lines.append(f"  {n:3d}: {s[0]:.2f} to {s[1]:.2f}   {a[0]:.2f} {a[1]:.2f} {a[2]:.2f}    {b[0]:.2f} {b[1]:.2f} {b[2]:.2f}")
    lines += ["", "loss of a few hundredths of s a day, 250 days: median day of the alarm (share with an alarm)"]
    for step in (0.0, 0.01, 0.02, 0.05):
        out = slow_drift(step)
        lines.append(f"  {step:.2f}: " + "   ".join(f"{name} {v[0]:.0f} ({v[1]:.2f})" for name, v in out.items()))
    write_output(__file__, "a_rules", lines)
    grid = np.arange(0, 4.01, 0.25)
    write_csv("ch60-days.csv", ("shift", "single", "total"), [(g, single_days(g), both(g)) for g in grid])


if __name__ == "__main__":
    main()
