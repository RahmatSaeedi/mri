"""Chapter 68: which part is exchanged before it fails, when, and how long cooling can be absent.

    python companion/ch68/interval.py                                   # all outputs, curves, handover
    python companion/ch68/interval.py --mean 24 --shape 4 --fail 54 --plan 6 --own 0.04   # your own part
"""
import argparse
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from bookdata import constant, publish, read, write_csv, write_output  # noqa: E402,F401

# ---- assumptions of the story ------------------------------------------------------------------
MEAN = 24.0                                   # months, mean life of both parts
SHAPE = dict(pump=4.0, board=1.0, early=0.5)  # rising, constant, falling failure rate
FAIL_PARTS = dict(notice=1., wait=42., isolate=2., find=4., access=1.5, exchange=1., adjust=.5, retest=2.)
PLAN_PARTS = dict(notice=0., wait=0., isolate=1., find=0., access=1.5, exchange=1., adjust=.5, retest=2.)
FAIL, PLAN = sum(FAIL_PARTS.values()), sum(PLAN_PARTS.values())          # hours: 54 and 6
OWN = 0.04                                    # share of all exchanges that bring a new failure
YEARLY = 12.0
MACHINES, YEARS = 20, 5                       # record of the story: 100 machine-years
LOG = dict(pump=((3, 23), (8, 31), (12, 19), (19, 25), (22, 13), (31, 29), (34, 21), (43, 35), (50, 17), (57, 27)),   # month of the log, age
           board=((2, 10), (9, 33), (11, 4), (17, 45), (25, 19), (28, 1), (37, 25), (41, 82), (52, 7), (55, 14)))
TEN = dict(pump=(13, 17, 19, 21, 23, 25, 27, 29, 31, 35),                # lives in months, mean 24
           board=(1, 4, 7, 10, 14, 19, 25, 33, 45, 82))


# [start: model]
def scale(shape, mean=MEAN):
    """Characteristic life of a Weibull part with this mean life."""
    return mean / math.gamma(1 + 1 / shape)


def sound(t, shape, mean=MEAN):
    """Probability that the part is still sound at age t."""
    return math.exp(-(t / scale(shape, mean)) ** shape)


def mean_stay(limit, shape, mean=MEAN, n=2000):
    """Mean time in the machine if a part leaves at `limit` at the latest."""
    # x = u^2 removes the steep start of a falling failure rate
    u = np.linspace(0, math.sqrt(limit), 2 * n + 1)
    f = np.exp(-(u * u / scale(shape, mean)) ** shape) * 2 * u
    simpson = f[0] + f[-1] + 4 * f[1::2].sum() + 2 * f[2:-1:2].sum()
    return float(simpson * (u[1] - u[0]) / 3)


def hours_per_month(limit, shape, fail=FAIL, plan=PLAN, own=OWN, mean=MEAN):
    """Down hours per month; exchange at `limit` (None: after a failure)."""
    if limit is None:
        return fail * (1 + own) / mean
    r = sound(limit, shape, mean)
    hours = (1 - r) * fail + r * plan + own * fail
    return hours / mean_stay(limit, shape, mean)
# [end: model]


def per_year(limit, shape, own=OWN):
    """Failures of the part, failures brought by exchanges, planned exchanges, per machine-year."""
    if limit is None:
        return 12 / MEAN, own * 12 / MEAN, 0.0
    stay, r = mean_stay(limit, shape), sound(limit, shape)
    return 12 * (1 - r) / stay, 12 * own / stay, 12 * r / stay


def best_age(shape, fail=FAIL, plan=PLAN, own=OWN, mean=MEAN):
    ages = np.arange(2, 120, .05)
    v = [hours_per_month(float(a), shape, fail, plan, own, mean) for a in ages]
    i = int(np.argmin(v))
    return float(ages[i]), float(v[i])


def by_hand(lives, limit):
    """Ten lives cut at `limit`: failures, planned exchanges, months in service."""
    failed = [x for x in lives if x <= limit]
    return len(failed), len(lives) - len(failed), sum(min(x, limit) for x in lives)


def by_age(lives, edges=(0, 12, 24, 10**6)):
    """Failures and months at risk in each class of age."""
    out = []
    for a, b in zip(edges, edges[1:]):
        out.append((a, b, sum(a < x <= b for x in lives), sum(max(0, min(x, b) - a) for x in lives)))
    return out


def fixed_date(shape, every=12.0, n=1200):
    """All parts exchanged on one date of the year: failures of the part, failures
    brought by exchanges, hours, per machine and year. Renewal equation M = F + F*M."""
    f = np.array([1 - sound(i * every / n, shape) for i in range(n + 1)])
    step, m = np.diff(f), np.zeros(n + 1)
    for i in range(1, n + 1):
        old = m[i - 1::-1][:i]                                  # M at the mean of each step
        m[i] = f[i] + float(np.dot(step[:i], (old + m[i:0:-1][:i]) / 2))
    own = OWN * (1 + m[-1])
    return float(m[-1]), float(own), float((m[-1] + own) * FAIL + PLAN)


def seen_in_time(interval, sign, need):
    """Share of failures whose sign is found at least `need` before the failure."""
    return min(1.0, max(0.0, (sign - need) / interval))


def seen_scattered(interval, need, law, mean=42.0):
    """The same share when warning times scatter around `mean` (days)."""
    q = (np.arange(20000) + .5) / 20000
    signs = 2 * mean * q if law == "even" else -mean * np.log(1 - q)
    return float(np.mean([seen_in_time(interval, float(x), need) for x in signs]))


def shape_of(lives):
    """Most likely shape parameter for each row of complete lives."""
    log, lo, hi = np.log(lives), np.full(len(lives), .05), np.full(len(lives), 60.)
    for _ in range(50):
        m = (lo + hi) / 2
        y = np.exp(m[:, None] * (log - log.max(1, keepdims=True)))
        g = (y * log).sum(1) / y.sum(1) - 1 / m - log.mean(1)
        lo, hi = np.where(g > 0, lo, m), np.where(g > 0, m, hi)
    return (lo + hi) / 2


def recognised(n, shape, seed=68, repeat=4000):
    """How often n lives show a rising rate, if 5 of 100 constant rates may be mistaken."""
    rng = np.random.default_rng(seed)
    limit = np.quantile(shape_of(rng.exponential(size=(5 * repeat, n))), .95)
    return float((shape_of(rng.exponential(size=(repeat, n)) ** (1 / shape)) > limit).mean())


# ---- cooling -----------------------------------------------------------------------------------
WATT_LITRES = 3600 * 1 / (20560.0 * 124.7) * 1e3     # litres of liquid per hour and watt (chapter 25)


# [start: cooling]
AGEING = 10.0 / 10000                                # per cent of capacity per hour, the limit printed in chapter 25
WARM = 5.0                                           # per cent less at high room temperature, same source


def cooling():
    """Margin of the cooler (= power of the heater) against hours of running."""
    r = lambda k: read("ch25", k)                    # noqa: E731
    new, aged = r("cooler_margin_new"), r("cooler_margin_aged")
    watt = (new - aged) / 14.5                       # W for each per cent of capacity
    return dict(new=new, watt=watt, month=watt * AGEING * 730, warm=watt * WARM)
# [end: cooling]


def scatter(n=4000, seed=68, own=OWN):
    """Second route: event by event, MACHINES old machines watched for YEARS."""
    rng = np.random.default_rng(seed)
    out = {}
    for part in ("pump", "board"):
        for limit in (None, YEARLY):
            counts = np.zeros(n)
            for i in range(n):
                k = 0
                for _ in range(MACHINES):
                    t, end = -120.0, YEARS * 12.0
                    while t < end:
                        x = scale(SHAPE[part]) * rng.exponential() ** (1 / SHAPE[part])
                        stay = x if limit is None else min(x, limit)
                        t += stay
                        if 0 <= t < end:
                            k += (stay == x) + (rng.random() < own)
                counts[i] = k
            out[part, limit] = float(counts.mean()), float(counts.std())
    return out


def main():
    keep = {}

    def k(name, value, unit, note, tag="computed", source="companion/ch68/interval.py"):
        keep[name] = dict(value=value, unit=unit, note=note, tag=tag, source=source, retrieved="2026-12-24")

    # a: ages
    out = []
    for p in ("board", "pump"):
        out.append(f"{p}: sum {sum(TEN[p])} months")
        for a, b, n, m in by_age(TEN[p]):
            out.append(f"   age {a:3d} to {b if b < 1000 else 'end':>4}: {n} failures in {m:3d} months, {n / m:.3f} per month")
    r = sound(YEARLY, 1.0)
    out += [f"P(sound at 12) board {r:.4f}, pump {sound(12, 4.):.4f}",
            *(f"no failure before 12 months among {n}: board {r**n:.4f}, pump {sound(12, 4.)**n:.3f}" for n in (3, 5, 10))]
    for n in (5, 10, 30):
        out.append(f"{n} known lives show the rise: " + ", ".join(f"shape {b}: {recognised(n, b):.2f}" for b in (1.5, 2., 4.)))
    write_output(__file__, "a_ages", out)

    # b: exchange at 12 months, ten lives
    out = []
    for p in ("board", "pump"):
        for lim in (10**6, 24, 18, 15, 12):
            f, q, m = by_hand(TEN[p], lim)
            out.append(f"{p:5} limit {lim:7d}: {f:2d} failures {q:2d} planned {m:4d} months; one failure per {m / f if f else 0:6.1f}; "
                       f"hours {f * FAIL + q * PLAN:5.0f}, per year {12 * (f * FAIL + q * PLAN) / m:5.1f}")
    write_output(__file__, "b_same", out)

    # c: record of the story
    my, out = MACHINES * YEARS, []
    for p in ("pump", "board", "early"):
        for lim in (None, YEARLY):
            a, b, q = per_year(lim, SHAPE[p])
            out.append(f"{p:5} {str(lim):5}: part {a * my:5.1f} + own {b * my:4.1f} = {(a + b) * my:5.1f} failures; planned {q * my:5.1f}; "
                       f"hours a year and machine {12 * hours_per_month(lim, SHAPE[p]):5.1f} (planned {q * PLAN:4.1f})")
    for p in ("pump", "board"):
        a, b, hh = fixed_date(SHAPE[p])
        out.append(f"{p}, all on one date of the year: part {a * my:.1f} + own {b * my:.1f} = {(a + b) * my:.1f} failures, {hh:.1f} h a year and machine")
    s = scatter()
    out += [f"events {p:5} {str(l):5}: mean {m:5.1f}, standard deviation {d:4.1f}" for (p, l), (m, d) in s.items()]
    write_output(__file__, "c_record", out)

    # d: best age
    out = []
    for p in ("pump", "board"):
        out.append(f"{p}: only after failure {12 * hours_per_month(None, SHAPE[p]):.1f} h a year")
        for lim in (6, 9, 12, 15, 18, 19.2, 24, 36):
            out.append(f"   {lim:5}: fails before {1 - sound(lim, SHAPE[p]):.3f}, stays {mean_stay(lim, SHAPE[p]):5.2f} months, "
                       f"{12 * hours_per_month(lim, SHAPE[p]):5.1f} h a year")
    age, v = best_age(4.0)
    out.append(f"best age of the pump {age:.1f} months, {12 * v:.2f} h a year")
    near = [float(a) for a in np.arange(5, 25, .05) if hours_per_month(float(a), 4.) < 1.1 * v]
    out.append(f"within 10 per cent of the best: {near[0]:.1f} to {near[-1]:.1f} months")
    write_output(__file__, "d_best", out)
    grid = np.arange(2, 48.1, .5)
    write_csv("ch68-best.csv", ("age", "pump", "board"),
              [(float(a), round(12 * hours_per_month(float(a), 4.), 3), round(12 * hours_per_month(float(a), 1.), 3)) for a in grid])
    rate = lambda t, m: m / scale(m) * (t / scale(m)) ** (m - 1)           # noqa: E731
    write_csv("ch68-shapes.csv", ("age", "falling", "constant", "rising"),
              [(float(t), round(min(rate(t, .5), .2), 5), round(rate(t, 1.), 5), round(rate(t, 4.), 5)) for t in np.arange(.25, 36.1, .25)])

    # e: other assumptions
    out = ["pump, one assumption changed: best age, hours a year at best / at 12 months / only after failure; board at 12 and only after failure"]

    def row(label, shape=4.0, **kw):
        a, v = best_age(shape, **kw)
        flag = "" if v < hours_per_month(None, shape, **kw) else "  NOT WORTH IT"
        edge = " (end of the grid)" if a > 119 else ""
        out.append(f"{label:28} {a:5.1f}{edge} {12 * v:5.1f} {12 * hours_per_month(12., shape, **kw):5.1f} {12 * hours_per_month(None, shape, **kw):5.1f}{flag}; "
                   f"board {12 * hours_per_month(12., 1., **kw):5.1f} {12 * hours_per_month(None, 1., **kw):5.1f}")
    row("nothing")
    for o in (0., .02, .1, .2):
        row(f"own {o}", own=o)
    for f in (12., 18., 27., 108.):
        row(f"failure {f:.0f} h", fail=f)
    row("planned 24 h", plan=24.)
    row("mean life 12", mean=12.)
    for m in (1.5, 2., 3., 6.):
        row(f"shape {m}", shape=m)
    q = next(o for o in np.arange(.05, 5, .001) if hours_per_month(12., 4., own=float(o)) > hours_per_month(None, 4., own=float(o)))
    out.append(f"yearly exchange of the pump is no longer better above own = {q:.2f}")
    write_output(__file__, "e_other", out)

    # f: interval of a check
    out = [f"sign 42 days, need 3 days, every {t:3d} days: seen in time {100 * seen_in_time(t, 42, 3):5.1f} %" for t in (7, 14, 28, 39, 56, 84, 182, 365)]
    for t in (13, 28, 39, 56, 84, 182, 365):
        out.append(f"every {t:3d} days, warning times of mean 42: even 0 to 84 {100 * seen_scattered(t, 3, 'even'):3.0f} %, exponential {100 * seen_scattered(t, 3, 'exp'):3.0f} %")
    out += [f"each check finds the sign in 80 of 100: every 28 days one or two chances; every 13 days three: missed {.2**3:.3f}",
            f"drift .1 % a month, limit 2 %, uncertainty .5 %: {(2 - .5) / .1:.0f} months",
            f"hidden: one failure in 5 years, test yearly {100 * .2 / 2:.0f} %, monthly {100 * .2 / 12 / 2:.1f} %",
            f"morning check in Japan: {11 / 65:.3f} of the failures; {65 / (8 * .75):.1f} failures a year and machine",
            f"check only: planned exchange near the end of life, 1 month early: {12 * (PLAN + OWN * FAIL) / 23:.1f} h a year"]
    write_output(__file__, "f_checks", out)

    # g: cooling
    c = cooling()
    r = lambda k: read("ch25", k)                                           # noqa: E731
    at = lambda level, warm=0.: (c["new"] - warm - level) / c["month"]      # noqa: E731
    out = [f"one per cent of capacity {1000 * c['watt']:.1f} mW; ageing {1000 * c['month']:.1f} mW a month; warm room {1000 * c['warm']:.0f} mW = {c['warm'] / c['month']:.1f} months of ageing",
           f"after 10 000 h ({10000 / 730:.1f} months): {c['new'] - 10 * c['watt']:.2f} W, warm room {c['new'] - 15 * c['watt']:.2f} W",
           f"0.2 W after {at(.2):.1f} months ({at(.2, c['warm']):.1f} warm); zero after {at(0):.1f} ({at(0, c['warm']):.1f} warm); from 0.2 W to zero {.2 / c['month']:.1f} months",
           f"half of the new power to zero in 30 days: from 0.2 W to zero {.2 / (c['new'] / 2) * 30:.0f} days; {c['new'] / 2 / c['month']:.0f} times faster than the line",
           f"1 W evaporates {WATT_LITRES:.3f} L/h = {24 * WATT_LITRES:.1f} L a day"]
    for w in (.02, .06, .1, .3, 1.):
        out.append(f"   {w:4} W short: {24 * WATT_LITRES * w:5.2f} L a day, {30 * 24 * WATT_LITRES * w:6.1f} L in 30 days = {30 * 24 * WATT_LITRES * w / 15:5.1f} % of 1500 L")
    out.append(f"old example: 60 L in 30 days = {60 / 30 / (24 * WATT_LITRES):.3f} W")
    out.append(f"1 % of 1500 L in a week = {15 / 7 / (24 * WATT_LITRES):.3f} W")
    write_csv("ch68-margin.csv", ("month", "cool", "warm"), [(float(m), round(c["new"] - c["month"] * m, 4), round(c["new"] - c["warm"] - c["month"] * m, 4)) for m in np.arange(0, 42.01, .5)])
    w = read("ch67", "part_waits")
    wait = w["visit"] + w["factory"], w["visit"] + w["regional store"]
    out.append(f"wait for a cold head: factory {wait[0]:.0f} h = {wait[0] / 24:.1f} days, regional store {wait[1]:.0f} h = {wait[1] / 24:.2f} days")
    out.append(f"left without cooling: bath {r('hold_days')} days ({r('hold_days_low')} to {r('hold_days_high')}), sealed 7 L {r('hold_hours_7L')} h; ratio {r('hold_days') * 24 / r('hold_hours_7L'):.0f}")
    litres = 1000 / r("hold_days")                                          # mean of a day, chapter 25
    usable = .7 * 1500 - r("minimum_level")
    left = usable / litres
    out.append(f"tank at 70 per cent: {usable:.0f} L usable, {litres:.0f} L a day: {left:.1f} days = {24 * left:.0f} h; factory part comes {wait[0] / 24 - left:.1f} days late")
    write_output(__file__, "g_cooling", out)

    # h: the decision
    h = lambda p, l: 12 * hours_per_month(l, SHAPE[p])                      # noqa: E731
    plans = {"nothing exchanged early": h("pump", None) + h("board", None), "both every year": h("pump", 12.) + h("board", 12.),
             "pump only": h("pump", 12.) + h("board", None)}
    out = [f"{a:26} {b:5.1f} h a year and machine" for a, b in plans.items()]
    after = FAIL - FAIL_PARTS["wait"] + 12 - 1               # board in the centre, one visit, isolated once
    out.append(f"board with a spare in the centre: one failure {after:.0f} h, {12 * hours_per_month(None, 1., fail=after):.1f} h a year")
    with_spare = h("pump", 12.) + 12 * hours_per_month(None, 1., fail=after)
    out.append(f"pump only, and a spare board in the centre: {with_spare:.1f} h a year and machine")
    write_csv("ch68-plans.csv", ("i", "h"), [(i, round(v, 2)) for i, v in enumerate([*plans.values(), with_spare])])
    write_output(__file__, "h_plan", out)

    # x: examples and exercises
    out = []
    lives = (2, 5, 8, 9, 12, 16, 20, 27, 38, 63)
    out.append(f"example fuse: sum {sum(lives)}; {by_age(lives, (0, 10, 20, 10**6))}; exchange at 10: {by_hand(lives, 10)}")
    battery = (40, 44, 47, 49, 51, 53, 55, 58, 60, 63)
    out.append(f"exercise battery: sum {sum(battery)}, {by_age(battery, (0, 36, 48, 10**6))}, at 36 {by_hand(battery, 36)}")
    out.append(f"example level: 1500 L, 72 to 70 % in 20 days: {30 / 20:.2f} L a day, {30 / 20 / (24 * WATT_LITRES):.3f} W; to 500 L from 1050: {(1050 - 500) / 1.5:.0f} days if nothing changes")
    out.append(f"fan, failure 16.5 h, planned 3 h, shape 4, mean 40: after failure {hours_per_month(None, 4., 16.5, 3., .04, 40.) * 12:.2f}")
    a, v = best_age(4., 16.5, 3., .04, 40.)
    out.append(f"   best {a:.1f} months, {12 * v:.2f} h a year")
    out.append(f"bench: field -1200 ppm/K, 2.129 MHz, 1 K: {-1200e-6 * 2.129e6:.0f} Hz")
    write_output(__file__, "x_examples", out)

    # figures: lives cut at 12 months; plans
    for p in ("pump", "board"):
        write_csv(f"ch68-log-{p}.csv", ("date", "age"), LOG[p])
        write_csv(f"ch68-{p}.csv", ("n", "life", "kept"), [(i + 1, x, min(x, 12)) for i, x in enumerate(TEN[p])])
    split = []
    for i, (p, lim) in enumerate((("pump", None), ("pump", 12.), ("board", None), ("board", 12.))):
        a, b, q = per_year(lim, SHAPE[p])
        split.append((i, round(a * FAIL, 2), round(b * FAIL, 2), round(q * PLAN, 2)))
    write_csv("ch68-split.csv", ("i", "part", "own", "planned"), split)

    k("exchange_hours", {"after failure": FAIL, "planned": PLAN}, "h", "one exchange of a part of the story, eight parts of chapter 67", "assumed")
    k("exchange_brings_failure", OWN, "", "share of exchanges that bring a new failure; story", "assumed")
    k("yearly_exchange_failures", {"pump before": round(100 * sum(per_year(None, 4.)[:2])), "pump after": round(100 * sum(per_year(12., 4.)[:2])),
                                   "board before": round(100 * sum(per_year(None, 1.)[:2])), "board after": round(100 * sum(per_year(12., 1.)[:2]))},
      "", "expected failures in 100 machine-years, exchange at the age of 12 months, two parts with mean life 24 months, Weibull shape 4 and 1")
    k("yearly_exchange_hours", {"pump": [round(h("pump", None), 1), round(h("pump", 12.), 1)], "board": [round(h("board", None), 1), round(h("board", 12.), 1)]},
      "h/year", "per machine: only after failure, exchange at the age of 12 months; same model")
    k("best_exchange_age", round(best_age(4.0)[0]), "month", "wearing part of the story, flat minimum: within 10 per cent of the least hours from about 9.7 to 16.5 months")
    k("cold_head_margin_slope", round(1000 * c["month"]), "mW/month", "loss of heater power if 10 per cent of capacity in 10 000 h (upper limit, chapter 25) comes uniformly; an assumption")
    k("cold_head_heater_action_level", .2, "W", "group's own level for ordering the exchange, paper 3 T magnet; no value of a maker", "assumed")
    k("cold_head_maker_interval", 10000, "h", "maintenance interval printed for two two-stage Gifford-McMahon coolers, 1.5 and 1.8 W at 4.2 K", "document", "refs.bib: shi2026rde418, shi2026rdk415")
    k("hold_days_level_70", round(left, 1), "day", "tank at 70 per cent when the cooler stops: 550 L usable at the mean loss of chapter 25; about 10 days hold only for a full tank")
    k("yearly_date_hours", {p: round(fixed_date(SHAPE[p])[2], 1) for p in ("pump", "board")}, "h/year", "per machine, all parts exchanged on one date of the year instead of at the age of 12 months")
    k("cold_head_part_wait", list(wait), "h", "visit plus factory, visit plus regional store; waits of chapter 67", "assumed")
    k("level_loss_per_watt", round(24 * WATT_LITRES, 1), "L/day", "liquid helium for each watt that the cooler does not take; no cooling by the vapour")
    publish("ch68", keep)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        q = argparse.ArgumentParser()
        for name, d in (("mean", 24.), ("shape", 4.), ("fail", 54.), ("plan", 6.), ("own", .04)):
            q.add_argument("--" + name, type=float, default=d)
        a = q.parse_args()
        age, v = best_age(a.shape, a.fail, a.plan, a.own, a.mean)
        rtf = hours_per_month(None, a.shape, a.fail, a.plan, a.own, a.mean)
        print(f"only after a failure: {12 * rtf:.1f} h a year")
        print(f"best age {age:.0f} months: {12 * v:.1f} h a year" if v < .995 * rtf else "no age of exchange is better")
    else:
        main()
