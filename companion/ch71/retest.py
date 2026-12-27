"""Chapter 71: what to test after a repair, and which lines of a log save hours.

    python companion/ch71/retest.py                 # all printed results, figure data, handover
    python companion/ch71/retest.py --touched plug,settings   # shortest set of tests for these

The story (two bench machines, the log, minutes, shares) is invented.
"""
from __future__ import annotations

import argparse
import itertools
import math
import os
import sys

from scipy import stats

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bookdata import publish, read, write_csv, write_output  # noqa: E402

SRC = "companion/ch71/retest.py"
keep: dict = {}


def k(name, value, unit, note, tag="computed", source=SRC):
    keep[name] = dict(value=value, unit=unit, note=note, tag=tag, source=source, retrieved="2026-12-24")


# ---- numbers of other chapters, by name --------------------------------------
THETA = read("ch68", "exchange_brings_failure")          # share of exchanges that bring a new failure
WAIT_H = read("ch67", "part_waits")["factory"]           # hours until a part from the factory arrives
SCATTER = read("ch60", "daily_ratio_scatter")            # per cent, one reading a day
LIMIT = read("ch60", "alarm_limit_single")               # per cent of the healthy mean
PIXEL, PLACE, ROOM = 1.77, 0.8, 0.28                     # per cent, the three parts of the scatter (chapter 60)

# ---- the full list of tests of the bench machine: minutes (assumed) ----------
TESTS = {"stop chain": 10, "settings and version": 3, "noise, transmitter off": 4,
         "noise, transmitter ready": 4, "input closed during a pulse": 5, "reflected power, low power": 5, "pulse calibration": 10,
         "one image, ratio": 8, "fourteen images": 112, "known signal": 15, "marked phantom": 12,
         "image uniformity": 15, "field map": 40, "gradient delay": 45, "low-contrast discs": 60}

# ---- exchange of the receive cable: touched -> (cases in 1000 repairs, needs, share of the cases
#      in which one good-looking picture shows it). A need is a set of tests, any one of which is
#      enough; every need of a row must be met. All assumed.
TOUCHED = {
    "plug": (15, [{"one image, ratio", "fourteen images", "known signal"}], 0.9),
    "contact": (5, [{"fourteen images"}], 0.2),
    "screen": (5, [{"noise, transmitter off"}], 0.5),
    "transmit plug": (6, [{"reflected power, low power"}, {"pulse calibration"}], 0.5),
    "blanking": (3, [{"input closed during a pulse"}, {"noise, transmitter ready"}], 0.5),
    "stop chain": (2, [{"stop chain"}], 0.0),
    "settings": (4, [{"settings and version"}], 0.3),
}
SEEN = 0.95                                               # a matched test sees the fault, assumed


# [start: cover]
def shortest(touched):
    """The set of tests with the fewest minutes that sees every touched thing."""
    best = (math.inf, ())
    for n in range(len(TESTS) + 1):
        for some in itertools.combinations(TESTS, n):
            if all(need & set(some) for t in touched for need in TOUCHED[t][1]):
                best = min(best, (sum(TESTS[s] for s in some), some))
    return best
# [end: cover]


def hidden(share_missed, bad=THETA):
    """Chance of a fault, given that every test done was good."""
    return bad * share_missed / (bad * share_missed + 1 - bad)


def any_false(n, z):
    """Chance that at least one of n sound, independent readings lies beyond z deviations."""
    return 1 - (1 - 2 * stats.norm.sf(z)) ** n


def spread(n):
    """Scatter of the mean of n readings of one day, the bottle placed anew each time."""
    return math.sqrt((PIXEL ** 2 + PLACE ** 2) / n + ROOM ** 2)


def readings_needed(loss, z_reject=1.645, z_miss=1.28, sigma=SCATTER):
    return ((z_reject + z_miss) * sigma / loss) ** 2


def interval(bad, n, level=.95):
    a = (1 - level) / 2
    return (stats.beta.ppf(a, bad, n - bad + 1) if bad else 0.0,
            stats.beta.ppf(1 - a, bad + 1, n - bad) if bad < n else 1.0)


def images_for(p, risk=.05):
    return math.ceil(math.log(risk) / math.log(1 - p))


# ---- the hours of the second machine, minutes ---------------------------------
IMAGE, SEARCH, CABLE, EXCHANGE, LOOK = 8, 300, 20, 60, 10
SERIES = TESTS["fourteen images"]
REST = sum(TESTS[t] for t in ("stop chain", "settings and version", "noise, transmitter off",
                              "noise, transmitter ready", "input closed during a pulse",
                              "reflected power, low power", "pulse calibration"))
REPAIR = CABLE + LOOK + REST + SERIES


def replay(search=SEARCH, wait=WAIT_H * 60):
    """Minutes out of work, for what the log offers the second laboratory."""
    first = wait + EXCHANGE
    return {"old line": first + IMAGE + search + REPAIR,
            "old line, fourteen images": first + SERIES + search + REPAIR,
            "no line": search + REPAIR,
            "old line, cause: assumed": search + REPAIR,
            "cause with its evidence": REPAIR,
            "link to the later row": REPAIR}


def wrong_lead(p_bad=.2):
    """Minutes lost when the entry names a cause that is not the cause here: cable, then
    images until the fault shows itself again (mean 1/p)."""
    return CABLE + IMAGE / p_bad


def old_line_limit(wait, search=SEARCH):
    """Chance that the preamplifier really is bad, below which the old line is worse than an empty
    log: right, it saves the search; wrong, it loses the wait, the exchange and one picture."""
    lose = wait * 60 + EXCHANGE + IMAGE
    return lose / (lose + search)


def contact(ohm, own=.26):
    """Signal and noise of a bad contact as in chapter 70, own noise of the preamplifier included."""
    sig = 100 / (100 + ohm)
    return sig, math.sqrt((1 - own) * (50 + ohm) / 50 * sig ** 2 + own)


def hours(minutes):
    return round(minutes / 60 + 1e-9, 1)


def reversed_order(n, p=.6):
    """Chance that the less frequent of two causes leads (or draws) after n sound entries."""
    return stats.binom.cdf(n // 2, n, p)


def poisson_tail(count, expected):
    return stats.poisson.sf(count - 1, expected)


def main():
    out = []
    full = sum(TESTS.values())
    out.append(f"full list {full} min, {len(TESTS)} tests")
    steady = [t for t in TOUCHED if t != "contact"]
    for name, what in (("all touched", list(TOUCHED)), ("steady fault, no contact row", steady)):
        m, some = shortest(what)
        out.append(f"{name}: {m} min: {', '.join(some)}")
    bad = sum(v[0] for v in TOUCHED.values())
    missed = {t: v[0] * (1 - v[2]) for t, v in TOUCHED.items()}
    miss_image = sum(missed.values())
    miss_set = bad * (1 - SEEN)
    out.append("missed by one picture, of 1000: " + ", ".join(f"{t} {m:.1f}" for t, m in missed.items()))
    for name, m in (("nothing tested", bad), ("one picture", miss_image), ("matched set", miss_set)):
        out.append(f"{name}: missed {m:.1f} of {1000 - bad + m:.0f} passed = {100 * m / (1000 - bad + m):.2f} %"
                   f"  (formula {100 * hidden(m / bad, bad / 1000):.2f} %)")
    short = 4 + (1 - SEEN) * 35
    out.append(f"short set (one picture instead of fourteen): missed {short:.2f} = {100 * short / (960 + short):.2f} %")
    for part in (.1, .2):
        m = bad * part + bad * (1 - part) * (1 - SEEN)
        out.append(f"{part:.0%} of the faults outside the list: {100 * m / (960 + m):.2f} %")
    out.append(f"first fault only hidden, 7 : 3, reseating heals .8: {100 * 2.4 / 9.4:.1f} % of exchanges that look good")
    for z in (2, 3):
        out.append(f"12 numbers, limit {z} deviations: at least one false alarm {100 * any_false(12, z):.1f} %;"
                   f" 4 numbers {100 * any_false(4, z):.1f} %")
    write_output(__file__, "a_tests", out)
    write_csv("ch71-good.csv", ("n", "fifth", "twelfth"), [(n, 100 * .8 ** n, 100 * .92 ** n) for n in range(41)])
    write_csv("ch71-missed.csv", ("row", "all", "missed"), [(i, v[0], missed[t]) for i, (t, v) in enumerate(TOUCHED.items())])

    out = []
    lo, hi = interval(6, 30)
    out.append(f"6 of 30: {lo:.3f} to {hi:.3f}; images needed at .2: {images_for(.2)}, at {lo:.3f}: {images_for(lo)}, at .08: {images_for(.08)}")
    out.append(f"chance of 14 good images if nothing changed: p .2 {0.8 ** 14:.3f}; p .08 {0.92 ** 14:.3f}")
    out.append(f"upper limit after 14 good images {1 - .05 ** (1 / 14):.3f}; after 36 {1 - .05 ** (1 / 36):.3f}")
    for n in (1, 4):
        s = spread(n)
        lim = LIMIT if n == 1 else 98
        out.append(f"{n} reading(s): scatter {s:.2f}; limit {lim}: sound rejected {100 * stats.norm.cdf((lim - 100) / s):.2f} %; "
                   + "; ".join(f"true {t} accepted {100 * stats.norm.sf((lim - t) / s):.1f} %" for t in (92, 97.5)))
    out.append(f"readings needed for a loss of 8: {readings_needed(8):.2f}; of 2.5: {readings_needed(2.5):.2f}")
    g = 10 ** (1 / 20)
    out.append(f"gain +1 dB: {g:.4f}; hidden loss {1 - 1 / g:.3f}; contact {100 * (g - 1):.1f} ohm")
    for ohm in (130, 250):
        a, n = contact(ohm)
        out.append(f"contact {ohm} ohm: signal {a:.3f}, noise {n:.3f}, ratio {a / n:.3f}, four averages {2 * a / n:.3f}")
    write_output(__file__, "b_sure", out)
    xs = [40 + .25 * i for i in range(261)]
    write_csv("ch71-healthy.csv", ("x", "before", "after", "sound"),
              [(x, *(stats.norm.pdf(x, m, SCATTER) for m in (48, 92, 100))) for x in xs])

    out = []
    r = replay()
    for name, m in r.items():
        out.append(f"{name:28} {m:7.0f} min = {hours(m):6.1f} h")
    out.append(f"repair and its tests {REPAIR} min: cable {CABLE}, look {LOOK}, rest {REST}, series {SERIES}")
    for s in (120, 300, 1200):
        q = replay(search=s)
        out.append(f"search {s / 60:.0f} h: old line {hours(q['old line'])}, none {hours(q['no line'])}, good {hours(q['cause with its evidence'])}")
    for w in (0, 12, 30, 144):
        q = replay(wait=w * 60)
        out.append(f"wait {w} h: old line {hours(q['old line'])}, worse than none if p is below {old_line_limit(w):.3f}")
    lose, gain = wrong_lead(), SEARCH
    out.append(f"wrong lead costs {lose:.0f} min, right lead saves {gain} min, worth it from p = {lose / (lose + gain):.3f}")
    for p in (.1, .3, .65, .9):
        out.append(f"p {p}: mean saving {(p * gain - (1 - p) * lose):.0f} min")
    write_output(__file__, "c_hours", out)

    out = []
    module, joint, heal = 7, 3, .8
    out.append(f"true 7 : 3; log of 'exchanged, good': module {module + heal * joint:.1f}, other {joint * (1 - heal):.1f}")
    for n in (5, 10, 30, 100):
        b = round(.6 * n)
        lo, hi = interval(b, n)
        out.append(f"{b} of {n}: {100 * lo:.0f} to {100 * hi:.0f} %; wrong cause leads or draws {100 * reversed_order(n):.0f} %")
    out.append(f"3 failures, 0.4 expected: {poisson_tail(3, .4):.4f}; at least one of 20 kinds: {1 - (1 - poisson_tail(3, .4)) ** 20:.3f}")
    r2 = .4 ** 2 / (.8 - .4)
    out.append(f"same, variance twice the mean: {stats.nbinom.sf(2, r2, .5):.4f}")
    write_output(__file__, "d_counts", out)
    write_csv("ch71-counts.csv", ("n", "p", "lo", "hi"),
              [(n, 100 * round(.6 * n) / n, *(100 * v for v in interval(round(.6 * n), n))) for n in (5, 10, 30, 100)])

    story = "story, two bench machines; minutes assumed: "
    k("first_fault_only_hidden", round(2.4 / 9.4, 2), "", "share of exchanges that look good and leave a bad contact; 7 modules to 3 contacts, reseating heals 0.8 (assumed)")
    k("old_line_worse_below", {f"{w} h": round(old_line_limit(w), 2) for w in (0, 12, 30, 144)}, "",
      "story: by waiting time, chance that the named part really is bad below which the line is worse than an empty log")
    k("retest_minutes", {"cable, steady fault": shortest(steady)[0], "cable, intermittent fault": shortest(TOUCHED)[0],
                         "full list": full}, "min", story + "shortest set that sees everything the exchange of the receive cable touched")
    k("hidden_after_good_tests", {"one picture": round(miss_image / (1000 - bad + miss_image), 4),
                                  "short set": round(short / (960 + short), 4), "matched set": round(miss_set / (1000 - bad + miss_set), 4)}, "",
      "NEW faults only, brought by the exchange, all touched parts listed: chance although all tests done were good; 0.04 from chapter 68, shares seen assumed; the first fault, only hidden, is not in it")
    k("log_hours_second_machine", {n: hours(m) for n, m in r.items()}, "h",
      story + "hours out of work of the second machine, by what the log offers; waiting by the calendar plus working hours; a sound cable is in stock")
    k("entry_worth_from", round(lose / (lose + gain), 3), "", "chance that the entry fits, from which following it first saves time; no wait for a part")
    k("entry_fields", ["symptom in words and counts", "machine, part, serial numbers, versions",
                       "touched parts; what was switched off first, and who was allowed to work",
                       "cause as a failure mode (assumed, confirmed, unknown) and its evidence; suspects excluded, by which test",
                       "tests with numbers, before and after", "new baseline, from when and why",
                       "state (open, closed, temporary, withdrawn) and links",
                       "name, date, release by whom; hours of waiting, searching, working; what happened later"],
      "", "eight items of an entry; base of a blank form in appendix F", tag="assumed")
    k("log_counts_biased", {"true": [7, 3], "written": [round(module + heal * joint, 1), round(joint * (1 - heal), 1)]}, "",
      "module against contact, if the log writes the exchanged part as the cause; healing by the exchange 0.8 assumed")
    publish("ch71", keep)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--touched", help="comma list of: " + ", ".join(TOUCHED))
    a = ap.parse_args()
    if a.touched:
        m, some = shortest(a.touched.split(","))
        print(m, "min:", ", ".join(some))
    else:
        main()
