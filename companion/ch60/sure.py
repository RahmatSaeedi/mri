"""Chapter 60: how sure is the day, how often is the alarm false, how rare is the series that is shown.

    python companion/ch60/sure.py
"""
import math
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bookdata import write_output  # noqa: E402
from ch60 import scene as sc  # noqa: E402
from ch60.rules import H, K, Mixed, YEAR, both, simulate, sum_days  # noqa: E402

FIRST, TRUE = sc.BASE + 1, sc.CHANGE


def alarms(z):
    """Per row of standardised losses: index of the first alarm of the sum (-1: none) and first index after its last zero."""
    n, days = z.shape
    total, start = np.zeros(n), np.zeros(n, int)
    alarm, first = np.full(n, -1), np.zeros(n, int)
    for t in range(days):
        total = np.maximum(0, total + z[:, t] - K)
        hit = (total > H) & (alarm < 0)
        alarm[hit], first[hit] = t, start[hit]
        start = np.where(total == 0, t + 1, start)
    return alarm, first


def white(rng, shape, share=0.0):
    e = rng.standard_normal(shape)
    if share:
        for t in range(1, shape[1]):
            e[:, t] = share * e[:, t - 1] + math.sqrt(1 - share**2) * e[:, t]
    return e


def interval(loss=2.5, estimated=True, share=0.0, every=False, runs=40000, seed=31):
    """Share of alarms whose interval [estimate - 3, estimate + 7] holds the true day (day 36), 95 days."""
    rng = np.random.default_rng(seed)
    x = 100 + 2 * white(rng, (runs, 95), share)
    x[:, TRUE - 1:] -= loss
    m, s = (x[:, :20].mean(axis=1), x[:, :20].std(axis=1, ddof=1)) if estimated else (np.full(runs, 100.), np.full(runs, 2.))
    a, f = alarms((m[:, None] - x[:, 20:]) / s[:, None])
    a, f = a + FIRST, f + FIRST
    use = (a >= FIRST) & (np.ones(runs, bool) if every else a >= TRUE)
    error = f[use] - TRUE
    return float(((error >= -7) & (error <= 3)).mean()), np.percentile(error, (5, 95))


def false_in(days=40, estimated=True, runs=40000, seed=32):
    """Share of healthy machines with at least one alarm: both running sums; both rules."""
    rng = np.random.default_rng(seed)
    x = rng.standard_normal((runs, 20 + days))
    b = x[:, :20]
    z = (x[:, 20:] - b.mean(axis=1)[:, None]) / b.std(axis=1, ddof=1)[:, None] if estimated else x[:, 20:]
    total = (alarms(z)[0] >= 0) | (alarms(-z)[0] >= 0)
    return float(total.mean()), float((total | (np.abs(z) > 3).any(axis=1)).mean())


def double_rate(base, draws=6000, longest=3000, seed=33):
    """False alarms a year of the double rule: mean over baselines of the length `base` (restart after an alarm)."""
    rng = np.random.default_rng(seed)
    b = rng.standard_normal((draws, base))
    m, s = b.mean(axis=1), b.std(axis=1, ddof=1)
    rule, state, count = Mixed(total=5.0, single=3.0), Mixed().start(draws), np.zeros(draws)
    for _ in range(longest):
        hit = rule.step(state, (rng.standard_normal(draws) - m) / s)
        count += hit
        for v in state.values():
            v[hit] = 0
    return YEAR * count / longest


def scene_block(rng, runs, days):
    """Rows of the scene of scene.py, vectorised."""
    t = np.arange(1, days + 1)
    kelvin = 0.4 * rng.standard_normal((runs, days)) + 0.5 * (t - 1) / 59
    x = 100 * (1 - sc.WARM * kelvin) * (1 + sc.PLACE * rng.standard_normal((runs, days))) * (1 + sc.PIXEL_PART * rng.standard_normal((runs, days)))
    x[:, t >= TRUE] *= 1 - sc.LOSS
    return np.round(x, 1)


def rarity(blocks=60, runs=50000, seed=34):
    """Share of series that meet all conditions of scene.accept: baseline part times the part of the other days."""
    rng = np.random.default_rng(seed)
    good_base = good_rest = method = n = near = 0
    for k in range(blocks):
        x = scene_block(rng, runs, 60)
        b, rest = x[:, :20], x[:, 20:]
        m, s = np.round(b.mean(axis=1), 1), np.round(b.std(axis=1, ddof=1), 1)
        good_base += ((m == 100) & (s == 2) & (np.abs(b - 100) <= 6).all(axis=1)).sum()
        a, f = alarms((100 - rest) / 2)
        a, f = a + FIRST, f + FIRST
        up = alarms((rest - 100) / 2)[0]
        out = rest - 100
        far = np.abs(out) >= 5.9 - 1e-9
        lone = np.argmax(far, axis=1)
        value = out[np.arange(runs), lone]
        fits = (a >= TRUE + 5) & (a <= TRUE + 11) & (np.abs(f - TRUE) <= 4)
        method += fits.sum()
        good_rest += (fits & (up < 0) & (far.sum(axis=1) == 1) & (value < -6) & (lone + FIRST >= 23) & (lone + FIRST <= TRUE - 5) & (rest.min(axis=1) > sc.NEED)).sum()
        n += runs
        if k < 2:                                          # unselected: baseline of the series itself
            mm, ss = b.mean(axis=1), b.std(axis=1, ddof=1)
            e, g = alarms((mm[:, None] - rest) / ss[:, None])
            near += ((e >= 0) & (np.abs(g + FIRST - TRUE) <= 4)).sum()
    return good_base / n, good_rest / n, method / n, near / (2 * runs), int(good_rest)


def likelihood(x):
    """Chance of each day of change: one jump, free means before and after, common scatter, all days used."""
    n = len(x)
    days = np.arange(3, n - 1)                              # the first changed day
    rest = np.array([((x[:d - 1] - x[:d - 1].mean())**2).sum() + ((x[d - 1:] - x[d - 1:].mean())**2).sum() for d in days])
    weight = np.sqrt(1 / ((days - 1) * (n - days + 1))) * rest**(-(n - 2) / 2) / rest.min()**(-(n - 2) / 2)
    return days, weight / weight.sum()


def main():
    lines = ["share of alarms whose interval (estimate - 3 to estimate + 7) holds the true day; 5 and 95 % of the error"]
    for name, kw in (("known baseline, valid alarm", dict(estimated=False)), ("20-day baseline, valid alarm", {}),
                     ("20-day baseline, every alarm", dict(every=True)), ("the same, correlation 0.3", dict(every=True, share=0.3)),
                     ("20-day baseline, loss 2.0", dict(loss=2.0)), ("20-day baseline, loss 1.5", dict(loss=1.5))):
        c, e = interval(**kw)
        lines.append(f"  {name:32s} {100 * c:.0f} %   {e[0]:.0f} to {e[1]:.0f}")
    lines += ["", "healthy machine, 40 days: at least one false alarm, sums only; both rules"]
    for name, est in (("known baseline", False), ("20-day baseline", True)):
        a, b = false_in(estimated=est)
        lines.append(f"  {name:18s} {100 * a:.0f} %  {100 * b:.0f} %")
    exact = YEAR / simulate(0.0, Mixed(total=5.0, single=3.0), seed=35, runs=8000).mean()
    lines += ["", f"double rule, false alarms a year: exact baseline {exact:.2f}, seven quantities {7 * exact:.1f}"]
    for base in (20, 40):
        r = double_rate(base)
        lines.append(f"  baseline {base} days: mean {r.mean():.1f}, median {np.median(r):.1f}; seven quantities {7 * r.mean():.0f}")
    pb, pr, pm, near, hits = rarity()
    lines += ["", f"series shown: baseline part {100 * pb:.2f} %, other days {100 * pr:.3f} % ({hits} hits), together one in {1 / (pb * pr):.0f}",
              f"alarm on days 41 to 47 and estimate within 4 days: {100 * pm:.0f} %",
              f"unselected series: alarm and estimate within 4 days: {100 * near:.0f} %"]
    seed = int(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "expected", "seed.txt")).read())
    d, w = likelihood(sc.series(seed)[0])
    lines += ["", f"second method (one jump, all 60 days): most probable day {d[w.argmax()]}, days 34 to 42 together {100 * w[(d >= 34) & (d <= 42)].sum():.0f} %"]
    lines += ["", f"check: one-sided sum, change 0.5 s: {sum_days(0.5):.1f} readings; healthy, both sides {both(0):.0f}"]
    write_output(__file__, "c_sure", lines)


if __name__ == "__main__":
    main()
