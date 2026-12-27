"""Chapter 70: which test first? Ten suspects, a table of predictions, minutes.

    python companion/ch70/suspects.py            # all printed results, figure data, handover
    python companion/ch70/suspects.py --left 1,2,4   # best next test for these suspects

The story (suspects, counts, minutes) is invented. The signal and noise of each
suspect come from a small model of the receive chain (function `chain`).
"""
from __future__ import annotations

import argparse
import math
import os
import sys
from functools import lru_cache

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bookdata import publish, read, write_csv, write_output  # noqa: E402

SRC = "companion/ch70/suspects.py"
keep: dict = {}

NAMES = {1: "weak pulse", 2: "wrong bottle", 3: "coil off resonance", 4: "bad connector",
         5: "noisy preamplifier", 6: "outside interference", 7: "gradient amplifier noise",
         8: "transmit amplifier noise", 9: "receiver gain too low", 10: "one average of four"}
COUNT = {1: 1, 2: 1, 3: 1, 4: 4, 5: 6, 6: 3, 7: 1, 8: 1, 9: 1, 10: 1}   # log of 20 faults
ALL = frozenset(NAMES)


def k(name, value, unit, note, tag="computed", source=SRC):
    keep[name] = dict(value=value, unit=unit, note=note, tag=tag, source=source, retrieved="2026-12-24")


# ---- the small model: each suspect alone gives half the image SNR;
# signal and noise are those of the RAW FILE -----------
PREAMP = 1 - 10 ** (-1.3 / 10)                # share of the preamplifier in the healthy noise power, 1.3 dB


def contact(r, own=PREAMP):
    """Series resistance r (ohm) between a 50 ohm coil and a 50 ohm input:
    signal and noise at the input, relative to r = 0; `own` stays constant."""
    s = 100 / (100 + r)
    return s, math.sqrt((1 - own) * (50 + r) / 50 * s ** 2 + own)


def detuned(f, own=PREAMP):
    """f = share of the voltage that passes, the same for pulse and echo."""
    return f * math.sin(math.pi / 2 * f), math.sqrt((1 - own) * f ** 2 + own)


def low_gain(g, coil=0.60, adc=0.07):
    """Gain g relative to the right one; coil and converter noise in converter steps."""
    return g, math.hypot(coil * g, adc) / math.hypot(coil, adc)


def solve(f, lo, hi):
    """Parameter for which signal / noise is one half (bisection)."""
    up = f(hi)[0] / f(hi)[1] > f(lo)[0] / f(lo)[1]
    for _ in range(80):
        m = (lo + hi) / 2
        s, n = f(m)
        if (s / n > .5) == up:
            hi = m
        else:
            lo = m
    return (lo + hi) / 2


T1_WATER, TR = 2.9, 2.0                       # s, assumed
R_CONTACT = solve(contact, 1, 1000)
F_COIL = solve(detuned, .01, .99)
G_LOW = solve(low_gain, .001, .9)
CHAIN = {1: (math.sin(math.radians(30)), 1.0), 2: (1 - math.exp(-TR / T1_WATER), 1.0),
         3: detuned(F_COIL), 4: contact(R_CONTACT), 5: (1.0, 2.0), 6: (1.0, 2.0), 7: (1.0, 2.0),
         8: (1.0, 2.0), 9: low_gain(G_LOW), 10: (1.0, 1.0)}      # 10: all four averages are in the raw file


# ---- predictions: test -> (minutes, {suspect: answer}); others give "-" ------
def split(*groups):
    return {s: a for a, g in groups for s in g}


TESTS = {
    "two files": (3, split(("S", (1, 2, 4)), ("N", (5, 6, 7, 8)), ("B", (3, 9)))),
    "label": (1, split(("other bottle", (2,)))),
    "noise, amplifiers off": (4, split(("high", (5, 6)), ("low", (3, 9)))),
    "noise, gradient on": (4, split(("high", (5, 6, 7)), ("low", (3, 9)))),
    "noise, transmitter on": (4, split(("high", (5, 6, 8)), ("low", (3, 9)))),
    "old data, new program": (5, split(("bad", (10,)))),
    "50 ohm for the coil": (10, split(("high", (5,)), ("low", (9,)))),
    "known signal": (15, split(("low", (3, 4, 9)))),
    "pickup loop": (15, split(("low", (1, 3)))),
    "exchange cable": (20, split(("good", (4,)))),
    "network analyser": (40, split(("off", (3,)))),
    "exchange preamplifier": (60, split(("good", (4, 5)))),
    "log": (3, {}),
    "repeat": (8, {}),
}


# [start: bits]
def groups(test, left):
    """The suspects of `left`, sorted by the answer they predict."""
    out = {}
    for s in left:
        out.setdefault(test[1].get(s, "-"), set()).add(s)
    return [frozenset(g) for g in out.values()]


def bits(test, left, count):
    """Mean number of halvings that the answer is worth."""
    total = sum(count[s] for s in left)
    p = [sum(count[s] for s in g) / total for g in groups(test, left)]
    return sum(q * math.log2(1 / q) for q in p)
# [end: bits]


def greedy(left, tests=TESTS, count=COUNT):
    return max(tests, key=lambda t: bits(tests[t], left, count) / tests[t][0])


def best_plan(tests, count, everything):
    """Smallest mean time over all orders of testing (each subset solved once)."""
    @lru_cache(None)
    def cost(left):
        if len(left) == 1:
            return 0.0, None
        total = sum(count[s] for s in left)
        best = (math.inf, None)
        for t, (minutes, _) in tests.items():
            gs = groups(tests[t], left)
            if len(gs) == 1:
                continue
            c = minutes + sum(sum(count[s] for s in g) / total * cost(g)[0] for g in gs)
            if c < best[0] - 1e-12:
                best = (c, t)
        return best
    return cost(frozenset(everything)), cost


def forced(test, tests=TESTS, count=COUNT, everything=ALL):
    """Mean time when `test` comes first and the best order follows."""
    _, cost = best_plan(tests, count, everything)
    total = sum(count[s] for s in everything)
    return tests[test][0] + sum(sum(count[s] for s in g) / total * cost(g)[0] for g in groups(tests[test], everything))


REPAIR = {5: ("exchange preamplifier", 60), 4: ("exchange cable", 20)}   # exchanges whose time the story gives


def with_repair(rule):
    """Mean time until the failed preamplifier or cable is also exchanged; other repairs have no time."""
    total = 0
    for s, c in COUNT.items():
        spent, way = minutes_for(rule, s)
        test, extra = REPAIR.get(s, ("", 0))
        total += c * (spent + (0 if test in way else extra))
    return total / sum(COUNT.values())


def minutes_for(rule, truth, tests=TESTS, everything=ALL):
    """Follow `rule(left)` until one suspect is left."""
    left, spent, way = frozenset(everything), 0, []
    while len(left) > 1:
        t = rule(left)
        left = next(g for g in groups(tests[t], left) if truth in g)
        spent += tests[t][0]
        way.append(t)
    return spent, way


def mean_minutes(rule, tests=TESTS, count=COUNT, everything=ALL):
    n = sum(count[s] for s in everything)
    return sum(count[s] * minutes_for(rule, s, tests, everything)[0] for s in everything) / n


def after(first, then):
    """A rule: the tests of `first` in this order while they still separate, then `then`."""
    def rule(left):
        for t in first:
            if len(groups(TESTS[t], left)) > 1:
                return t
        return then(left)
    return rule


OWN = {1: "pickup loop", 2: "label", 3: "network analyser", 4: "exchange cable", 5: "exchange preamplifier",
       6: "50 ohm for the coil", 7: "noise, gradient on", 8: "noise, transmitter on", 9: "50 ohm for the coil",
       10: "old data, new program"}


def probable_first(left):
    """The own test of the most frequent suspect that is left; helpers when it does not separate."""
    for s in sorted(left, key=lambda q: (-COUNT[q], q)):
        if len(groups(TESTS[OWN[s]], left)) > 1:
            return OWN[s]
    return greedy(left)


# ---- small case: a dark picture, four suspects ------------------------------
DARK_COUNT = {"pulse": 4, "cable": 2, "bottle": 1, "frequency": 1}
DARK = {"look": (1, {"bottle": "none"}), "pickup loop": (15, {"pulse": "low"}),
        "known signal": (15, {"cable": "low"}), "search frequency": (10, {"frequency": "line"}),
        "repeat": (8, {})}


def order_cost(order, tests=DARK, count=DARK_COUNT):
    def rule(left):
        return next(t for t in order if len(groups(tests[t], left)) > 1)
    return mean_minutes(rule, tests, count, frozenset(count))


# [start: bayes]
def update(weight, chance):
    """Weights before the answer times the chance of the answer, scaled to 1."""
    w = {s: weight[s] * chance[s] for s in weight}
    return {s: v / sum(w.values()) for s, v in w.items()}
# [end: bayes]


def pictures(n=40, ratio=24.0):
    """A bottle seen end-on, last week and today, each scaled to its own brightness."""
    rng = np.random.default_rng(7)
    y, x = np.mgrid[0:n, 0:n]
    body = np.hypot(x - (n - 1) / 2, y - (n - 1) / 2) < .36 * n
    for name, r in (("last", ratio), ("today", ratio / 2)):
        z = np.abs(body + (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))) / r)
        z = np.clip(z / z[body].mean(), 0, 1.15)
        write_csv(f"ch70-{name}.csv", ("x", "y", "v"), list(zip(x.ravel(), y.ravel(), z.ravel())))


def main():
    out = [f"{s:2} {NAMES[s]:26} signal {a:.2f} noise {b:.2f} ratio {a / b:.3f}  count {COUNT[s]}" for s, (a, b) in CHAIN.items()]
    out.append(f"contact {R_CONTACT:.0f} ohm; coil passes {F_COIL:.3f}, pulse {90 * F_COIL:.0f} deg; gain {G_LOW:.4f} = {20 * math.log10(G_LOW):.1f} dB")
    write_output(__file__, "a_model", out)
    write_csv("ch70-chain.csv", ("nr", "signal", "noise"), [(s, a, b) for s, (a, b) in CHAIN.items()])

    pictures()
    out = []
    for t, v in TESTS.items():
        b = bits(v, ALL, COUNT)
        out.append(f"{t:24} {v[0]:3} min {b:.3f} bit {b / v[0]:.4f} bit/min  groups {sorted(sum(COUNT[s] for s in g) for g in groups(v, ALL))}")
    left = frozenset((1, 2, 4))
    out.append("after 'two files', signal fallen: 1, 2, 4")
    for t, v in TESTS.items():
        b = bits(v, left, COUNT)
        if b:
            out.append(f"   {t:24} {b:.3f} bit {b / v[0]:.4f} bit/min")
    out.append("left 1 and 4: " + ", ".join(f"{t} {bits(v, (1, 4), COUNT) / v[0]:.4f}" for t, v in TESTS.items() if bits(v, (1, 4), COUNT)))
    write_output(__file__, "b_value", out)

    (opt, first), cost = best_plan(TESTS, COUNT, ALL)
    best = lambda left: cost(left)[1]  # noqa: E731
    rules = {"best plan": best, "bits per minute": greedy, "most frequent first": probable_first,
             "exact instrument first": after(["network analyser"], best),
             "preamplifier first": after(["exchange preamplifier"], best)}
    out = [f"best plan {opt:.2f} min, begins with: {first}"]
    means = {name: mean_minutes(r) for name, r in rules.items()}
    means["repeat first"] = TESTS["repeat"][0] + opt
    for name, m in means.items():
        extra = f"; with the exchange of a bad preamplifier or cable {with_repair(rules[name]):.2f}" if name in rules else ""
        out.append(f"{name:32} mean {m:.2f} min{extra}")
    ways = {}
    for s in NAMES:
        m, way = minutes_for(best, s)
        g, way_g = minutes_for(greedy, s)
        out.append(f"{s:2} count {COUNT[s]} best {m:3}, bits a minute {g:3}, frequent {minutes_for(probable_first, s)[0]:3}: " + "; ".join(way)
                   + ("" if way == way_g else "   | bits: " + "; ".join(way_g)))
        ways[s] = {"minutes": m, "tests": way}
    for t in TESTS:          # what is the first test worth? forced first test, then the best order
        out.append(f"first {t:24} then best: {forced(t):.2f}")
    for m in (2, 3, 4, 5, 6, 8):
        ts = {**TESTS, "two files": (m, TESTS["two files"][1])}
        out.append(f"two files in {m} min: first {forced('two files', ts):.2f}, noise with amplifiers off first {forced('noise, amplifiers off', ts):.2f}, best starts with {best_plan(ts, COUNT, ALL)[0][1]}")
    lo, hi = 2.0, 10.0
    for _ in range(40):
        m = (lo + hi) / 2
        ts = {**TESTS, "two files": (m, TESTS["two files"][1])}
        lo, hi = (m, hi) if forced("two files", ts) <= min(forced(q, ts) for q in ts if q != "two files") + 1e-9 else (lo, m)
    out.append(f"the two files are the best start up to {lo:.2f} min")
    write_output(__file__, "c_plans", out)
    k("two_files_first_up_to", round(lo, 1), "min", "story: above this reading time the noise record with the amplifiers off is the better start")
    k("mean_minutes_with_exchange", {n: round(with_repair(rules[n]), 1) for n in rules}, "min", "as mean_minutes, plus the exchange of a bad preamplifier (60) or cable (20)")
    k("way_to_connector", ways[4], "min", "story: tests and minutes until one suspect is left; confirmation not included")
    k("mean_minutes", {n: round(v, 1) for n, v in means.items()}, "min", "ten suspects of the story, mean over the group's log of 20 faults; all minutes assumed")

    rng = np.random.default_rng(70)
    hit = near = apart = 0
    reads = {"two files", "noise, amplifiers off", "noise, gradient on", "noise, transmitter on", "50 ohm for the coil"}
    N = 400
    lost = []
    for _ in range(N):
        c = {s: float(v) for s, v in zip(NAMES, rng.dirichlet(np.ones(10)))}
        ts = {t: (v[0] * 2 ** rng.uniform(-1, 1), v[1]) for t, v in TESTS.items()}
        (o, f), cst = best_plan(ts, c, ALL)
        hit += f == "two files"
        apart += f in reads
        f2 = ts["two files"][0] + sum(sum(c[s] for s in g) * cst(g)[0] for g in groups(ts["two files"], ALL))
        lost.append(f2 / o - 1)
        near += f2 <= 1.1 * o
    out = [f"{N} random sets of counts and minutes (half to double): 'two files' first in {hit / N:.2f}; within 10 % of the best in {near / N:.2f}; worst loss {max(lost):.2f}; mean loss {np.mean(lost):.3f}; first test is one that reads noise alone in {apart / N:.2f}"]
    for c5 in (6, 12, 24, 60, 200):
        c = {**COUNT, 5: c5}
        out.append(f"preamplifier count {c5}: best first {best_plan(TESTS, c, ALL)[0]}")
    write_output(__file__, "d_robust", out)

    out = []
    import itertools
    names = [t for t in DARK if t != "repeat"]
    allo = sorted((order_cost(o), o) for o in itertools.permutations(names))
    out += [f"{c:.3f} {o}" for c, o in allo[:4]] + [f"worst {allo[-1]}"]
    for t, v in DARK.items():
        b = bits(v, DARK_COUNT, DARK_COUNT)
        out.append(f"{t:18} {v[0]:3} min {b:.3f} bit {b / v[0]:.4f}")
    rest = {s: c for s, c in DARK_COUNT.items() if s != "bottle"}
    out.append("after look: " + ", ".join(f"{t} {bits(v, rest, DARK_COUNT):.3f} {bits(v, rest, DARK_COUNT) / v[0]:.4f}" for t, v in DARK.items()))
    for o in (("look", "pickup loop", "search frequency", "known signal"), ("look", "search frequency", "pickup loop", "known signal"),
              ("pickup loop", "look", "search frequency", "known signal"), ("pickup loop", "known signal", "look", "search frequency")):
        out.append(f"{order_cost(o):.3f} {o}")
    fast = {**DARK, "search frequency": (8, DARK["search frequency"][1])}
    out.append(f"frequency in 8 min: bits/min {bits(fast['search frequency'], rest, DARK_COUNT) / 8:.4f}; "
               f"look, frequency, loop {order_cost(('look', 'search frequency', 'pickup loop', 'known signal'), fast):.3f}; "
               f"look, loop, frequency {order_cost(('look', 'pickup loop', 'search frequency', 'known signal'), fast):.3f}")
    write_output(__file__, "e_dark", out)

    d = {"pulse": 4, "cable": 2}
    dl, dn = {"pulse": .05, "cable": .9}, {"pulse": .95, "cable": .1}
    dark = [f"dark picture, low answer: {update(d, dl)}", f"dark picture, normal answer: {update(d, dn)}",
            f"dark picture, low, with an unknown cause: {update({**d, 'unknown': 1}, {**dl, 'unknown': .5})}"]
    w = {"pulse": 1, "connector": 4}
    low, ok = {"pulse": .05, "connector": .9}, {"pulse": .95, "connector": .1}
    out = dark + [f"low answer: {update(w, low)}", f"normal answer: {update(w, ok)}"]
    w3, l3 = {**w, "unknown": 1 * .5 * .5}, {**low, "unknown": .5}   # .5 also for the two answers before
    out.append(f"with an unknown cause, weight 1, chance .5 for each of three answers: {update(w3, l3)}")
    pc, back = {"preamplifier": 7, "connector": 3}, {"preamplifier": 1, "connector": .8}
    a = update(pc, back)
    b = update(a, {"preamplifier": 1, "connector": .2})
    out.append(f"after a helpful exchange: {a}")
    out.append(f"old part back, fault back: {b}")
    out.append(f"old part back, still good: {update(a, {'preamplifier': 0, 'connector': .8})}")
    w14 = 1 / (1 + .8 ** 14)
    out.append(f"14 good pictures, repair works in half of the cases: {w14:.3f}; in one of five: {.2 / (.2 + .8 * .8 ** 14):.3f}; one good picture: {1 / 1.8:.3f}")
    write_output(__file__, "f_bayes", out)
    k("connector_after_known_signal", {"low": round(update(w, low)["connector"], 3), "normal": round(update(w, ok)["connector"], 3), "low, with unknown cause": round(update(w3, l3)["connector"], 3)}, "", "story; chances .9 and .05 assumed")
    k("preamp_after_helpful_exchange", {"once": round(a["preamplifier"], 2), "old part back, fault back": round(b["preamplifier"], 2)}, "", "general example 7 : 3; unplugging heals the connector with chance .8 (assumed)")

    out = [f"fault in a share q of pictures, good pictures until (1-q)^n < 5 %: " + ", ".join(f"q={q}: {math.ceil(math.log(.05) / math.log(1 - q))}" for q in (.5, .3, .2, .1))]
    for t in (1, 3, 9):
        out.append(f"mean gap 3 days, {t} quiet days: {math.exp(-t / 3):.3f}")
    c = CHAIN[4]
    out.append(f"connector and outside interference together: signal {c[0]:.2f}, noise {math.sqrt(c[1] ** 2 + 3):.2f}, ratio {c[0] / math.sqrt(c[1] ** 2 + 3):.2f}; connector and one average of four: raw {c[0]:.2f} and {c[1]:.2f}, image ratio {c[0] / c[1] / 2:.2f}")
    out.append(f"weak pulse and noisy preamplifier: signal .5 noise 2 ratio .25; after a new preamplifier .5")
    write_output(__file__, "g_two", out)

    chu = {"coil": 29, "software": 25, "cooling water": 15, "communication": 13, "RF module": 10, "people": 7}
    write_output(__file__, "h_published", [f"{a}: {b} of 99 = {100 * b / 99:.0f} %" for a, b in chu.items()] + [f"sum {sum(chu.values())}", f"no problem found {684 / 3581:.3f}"])
    k("scanner_failures_published", chu, "", "one clinical scanner, 2016 to 2018, 99 failures by group", "document", "refs.bib: chu2022mriram")
    k("first_test_story", "read signal and noise separately from the two files at hand", "", "answer of the chapter; 3 min")
    k("cause_story_ch70", "contact in the plug between T/R switch and preamplifier", "", "answer of the chapter; the preamplifier was sound", "assumed")
    k("signal_noise_of_bad_contact", {"resistance": round(R_CONTACT), "signal": round(CHAIN[4][0], 2), "noise": round(CHAIN[4][1], 2)}, "ohm, 1, 1", "raw file relative to last week; preamplifier 1.3 dB")
    publish("ch70", keep)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        q = argparse.ArgumentParser()
        q.add_argument("--left", required=True, help="numbers of the suspects that are left, e.g. 1,2,4")
        left = frozenset(int(v) for v in q.parse_args().left.split(","))
        for t in sorted(TESTS, key=lambda t: -bits(TESTS[t], left, COUNT) / TESTS[t][0]):
            print(f"{t:24} {bits(TESTS[t], left, COUNT):5.2f} bit in {TESTS[t][0]:2} min")
    else:
        main()
