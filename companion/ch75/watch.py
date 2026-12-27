"""After the sale: which day is the last day, and what do small counts of events really say?

    python companion/ch75/watch.py                         all numbers of chapter 75
    python companion/ch75/watch.py --aware 2026-06-01      the time limits from one day
    python companion/ch75/watch.py --machines 200 --rate 0.5   rate: events in 100 machine-years

The maker, the machines, the complaint and the rates are invented. Time limits: Regulation (EU) 2017/745,
article 87, and 21 CFR 803.50, 803.53 and 806.10 as opened on 24 December 2026. No legal advice.
"""
import argparse
import math
import os
import sys
from datetime import date, timedelta

for _n in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS"):
    os.environ.setdefault(_n, "1")
from scipy import stats  # noqa: E402
from scipy.optimize import brentq  # noqa: E402

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bookdata import publish, write_csv, write_output  # noqa: E402

DAY = "2026-12-24"
MACHINES, RATE = 200, 0.5            # invented: installed machines, events in 100 machine-years
AWARE, SEEN, DECIDED = date(2026, 6, 1), date(2026, 6, 9), date(2026, 6, 10)   # invented story


# [start: calendar]
US_HOLIDAYS_2026 = {date(2026, 6, 19), date(2026, 7, 3)}   # only those near the story


def calendar_days(start, n):
    """The last day of a limit of n calendar days; the start day itself is not counted."""
    return start + timedelta(days=n)


def work_days(start, n, holidays=US_HOLIDAYS_2026):
    """The same for work days: Monday to Friday without federal holidays."""
    day = start
    while n:
        day += timedelta(days=1)
        if day.weekday() < 5 and day not in holidays:
            n -= 1
    return day
# [end: calendar]


# [start: counts]
def false_alarm(mean, limit):
    """Chance of reaching the limit although nothing has changed."""
    return stats.poisson.sf(limit - 1, mean)


def machine_years(rate, factor=2, alarm=0.05, find=0.80):
    """Least machine-years after which one look finds the changed rate; rate in 100 machine-years."""
    limit = 1
    while True:
        limit += 1
        mean = brentq(lambda m: false_alarm(m, limit) - alarm, 1e-9, limit)   # as long as the limit allows
        if false_alarm(factor * mean, limit) >= find:
            least = brentq(lambda m: false_alarm(factor * m, limit) - find, 1e-9, mean)
            return 100 * least / rate, limit, least
# [end: counts]


def interval(events, cover=0.95):
    """Exact two-sided interval for the mean of a Poisson count."""
    tail = (1 - cover) / 2
    low = stats.chi2.ppf(tail, 2 * events) / 2 if events else 0.0
    return low, stats.chi2.ppf(1 - tail, 2 * events + 2) / 2


def zero_upper(years, cover=0.95):
    """Upper limit of the rate in 100 machine-years after no event at all."""
    return -100 * math.log(1 - cover) / years


def none_missed(n, cover=0.95):
    """Upper limit of the share of misses if n of n were read correctly."""
    return 1 - (1 - cover) ** (1 / n)


def pairs_needed(share, cover=0.95):
    return math.ceil(math.log(1 - cover) / math.log(1 - share))


DEVICES = (  # summaries K192002 and K260616: field in tesla, whole weight in kg
    ("K170978", 1.0, 5500), ("K192002", 0.064, 630), ("K260616", 0.048, 258))


def rows():
    mean = MACHINES * RATE / 100
    out = {"mean": mean}
    out["false3"], out["find3"] = false_alarm(mean, 3), false_alarm(2 * mean, 3)
    out["false4"], out["find4"] = false_alarm(mean, 4), false_alarm(2 * mean, 4)
    out["ten"] = 1 - (1 - out["false3"]) ** 10
    out["ten_find"] = 1 - (1 - out["find3"]) ** 10
    out["four_false"], out["four_find"] = (1 - (1 - out[k]) ** 4 for k in ("false3", "find3"))    # limit 3, four single years
    out["sum_false"], out["sum_find"] = false_alarm(4 * mean, 9), false_alarm(8 * mean, 9)        # limit 9, the four years together
    out["none"] = math.exp(-mean)
    for name, rate in (("rare", RATE), ("often", 10 * RATE)):
        out[name + "_my"], out[name + "_limit"], out[name + "_mean"] = machine_years(rate)
        out[name + "_years"] = out[name + "_my"] / MACHINES
    out["triple_my"], out["triple_limit"], _ = machine_years(RATE, 3)
    out["zero"] = zero_upper(MACHINES)
    out["three"] = interval(3)
    return out


def text(r):
    f = "{:<62}{}".format
    lines = ["CALENDAR (invented complaint)"]
    for who, start in (("counted from the call, 1 June", AWARE), ("wrongly from the quality desk, 9 June", SEEN)):
        lines += [f(f"EU 15 days, {who}", calendar_days(start, 15)), f(f"US 30 calendar days, {who}", calendar_days(start, 30))]
    lines += [f("EU 2 days from 1 June (serious public health threat)", calendar_days(AWARE, 2)),
              f("US 5 work days from 1 June", work_days(AWARE, 5)),
              f("US 10 work days after the correction began, 10 June", work_days(DECIDED, 10)),
              f("the same without the holiday of 19 June", work_days(DECIDED, 10, ())), "",
              "COUNTS (200 machines, 0.5 events in 100 machine-years, invented)",
              f("expected in one year", f"{r['mean']:.2f}"), f("chance of a year without an event", f"{r['none']:.3f}"),
              f("limit 3: false alarm, finds a doubled rate", f"{r['false3']:.4f}  {r['find3']:.4f}"),
              f("limit 4: false alarm, finds a doubled rate", f"{r['false4']:.4f}  {r['find4']:.4f}"),
              f("limit 3, at least one false alarm in ten years", f"{r['ten']:.3f}"),
              f("limit 3, at least one alarm in ten years, rate doubled", f"{r['ten_find']:.3f}"),
              f("four years, limit 3 in each: false alarm, finds doubled", f"{r['four_false']:.3f}  {r['four_find']:.3f}"),
              f("four years together, limit 9: false alarm, finds doubled", f"{r['sum_false']:.3f}  {r['sum_find']:.3f}"),
              f("no event in 200 machine-years: upper 95 % limit per 100", f"{r['zero']:.2f}"),
              f("3 events: exact 95 % interval of the mean", f"{r['three'][0]:.2f} to {r['three'][1]:.2f}"), "",
              "MACHINE-YEARS TO FIND A CHANGE (one look, false alarm 5 %, found in 80 %)"]
    for name, what in (("rare", "doubled, 0.5 per 100"), ("often", "doubled, 5 per 100")):
        lines.append(f(what, f"{r[name + '_my']:.0f} machine-years, {r[name + '_years']:.2f} years, limit {r[name + '_limit']}, old mean {r[name + '_mean']:.2f}"))
    lines += [f("doubled, 0.5 per 100, only half of the events reported", f"{2 * r['rare_my']:.0f} machine-years, {2 * r['rare_years']:.1f} years"),
              f("tripled, 0.5 per 100", f"{r['triple_my']:.0f} machine-years, limit {r['triple_limit']}"), "",
              "PAIRS OF IMAGES", f("30 of 30 read correctly: misses up to", f"{none_missed(30):.3f}"),
              f("pairs without a miss needed for less than 1 %", pairs_needed(0.01)), "", "CHAIN OF COMPARISONS"]
    for a, b in zip(DEVICES, DEVICES[1:]):
        lines.append(f(f"{a[0]} to {b[0]}: field and weight divided by", f"{a[1] / b[1]:.1f}  {a[2] / b[2]:.1f}"))
    lines.append(f("first to last", f"{DEVICES[0][1] / DEVICES[2][1]:.1f}  {DEVICES[0][2] / DEVICES[2][2]:.1f}"))
    return lines


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--aware", type=date.fromisoformat)
    p.add_argument("--machines", type=int)
    p.add_argument("--rate", type=float, default=RATE)
    a = p.parse_args()
    if a.aware:
        print("EU 15 days:", calendar_days(a.aware, 15), "  US 30 calendar days:", calendar_days(a.aware, 30))
        return
    if a.machines:
        need, limit, _ = machine_years(a.rate)
        print(f"expected a year {a.machines * a.rate / 100:.2f}; a doubled rate needs {need:.0f} machine-years"
              f" = {need / a.machines:.1f} years, limit {limit} events")
        return
    r = rows()
    write_output(__file__, "watch", text(r))
    write_csv("ch75-counts.csv", ["n", "old", "new"],
              [(n, round(100 * stats.poisson.pmf(n, 1), 3), round(100 * stats.poisson.pmf(n, 2), 3)) for n in range(8)])
    notes = {
        "watch_example_mean": (r["mean"], "1", "expected events a year, 200 invented machines, 0.5 in 100 machine-years"),
        "watch_example_false_alarm": (round(r["false3"], 4), "1", "chance of 3 or more events in an unchanged year"),
        "watch_example_found": (round(r["find3"], 4), "1", "chance of 3 or more events after the rate has doubled"),
        "watch_doubling_machine_years": (round(r["rare_my"]), "machine-year", "one look, false alarm 5 %, found in 80 %, base 0.5 in 100 machine-years"),
        "watch_zero_upper": (round(r["zero"], 2), "events in 100 machine-years", "95 % limit after 200 machine-years without an event")}
    publish("ch75", {k: {"value": v, "unit": u, "note": n, "tag": "computed", "source": "companion/ch75/watch.py",
                         "retrieved": DAY} for k, (v, u, n) in notes.items()})


if __name__ == "__main__":
    main()
