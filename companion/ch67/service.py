"""Chapter 67: where the lost hours of a machine go, and which change of a drawing recovers them.

    python companion/ch67/service.py                     # all outputs, curves, handover
    python companion/ch67/service.py --days 6 --per10 5  # your own long wait and its count
"""
import argparse
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bookdata import publish, write_csv, write_output  # noqa: E402

YEAR, TEN = 8760., 87600.
PARTS = ("notice", "wait", "isolate", "find", "access", "exchange", "adjust", "retest")

# ---- assumptions of the story, hours ----------------------------------------------------------
KINDS = ("fan", "supply", "rf", "stage", "board")
COUNT = dict(fan=16, supply=9, rf=6, stage=5, board=4)          # failures in ten years
NEW_CONNECTORS = 6                                              # more failures in ten years, drawing B
NOTICE, VISIT, STORE, FACTORY, ISOLATE = 1., 12., 30., 144., 1.
FIND, NAME = dict(fan=1., supply=4., rf=4., stage=4., board=4.), .5
EXCHANGE = dict(fan=.5, supply=.5, rf=1., stage=2., board=.5)
EXCHANGE_B = dict(fan=.5, supply=.5, rf=.5, stage=1., board=.5)
ADJUST = dict(fan=0., supply=1., rf=4., stage=6., board=3.)
ADJUST_B = dict(fan=0., supply=0., rf=.5, stage=1., board=.5)
RETEST = dict(fan=.5, supply=1., rf=2., stage=2., board=2.)

# taking off and putting back, hours; what stands in front of what
OFF_A = dict(panel=.5, door=.5, tray=1., cover=.5, water=2.5, rf=2.)
WAY_A = dict(fan=("panel",), supply=("door", "tray", "cover"), rf=("door", "water"),
             stage=("door", "tray", "water", "rf"), board=("door", "cover"))
OFF_B = dict(panel=.25, door=.25, slide=.25, coupling=1.)
WAY_B = dict(fan=("panel",), supply=("door", "slide"), rf=("door", "slide"),
             stage=("door", "slide", "coupling"), board=("door", "slide"))
MODULES = ("fan", "supply", "rf", "stage", "board")


def access(way, off):
    """Hours to reach a part, and the healthy modules taken out on the way."""
    return sum(off[x] for x in way), [x for x in way if x in MODULES]


# [start: bar]
def bar(kind, named, wait, reach, disturbed, exchange, adjust, find=None):
    """Down time of ONE failure, cut into its parts (hours). Steps follow each other;
    only the technician and a part that was ordered in advance travel at the same time."""
    find = FIND[kind] if find is None else find
    b = dict.fromkeys(PARTS, 0.)
    b["notice"] = NOTICE
    if named:                                   # one visit, with the part in the hand
        b["find"], b["wait"], b["isolate"] = NAME, max(VISIT, wait), ISOLATE
    else:                                       # first visit finds, second visit exchanges
        b["find"], b["wait"] = find, VISIT + wait
        b["isolate"] = ISOLATE * (2 if wait else 1)
    b["access"], b["exchange"], b["adjust"] = reach, exchange, adjust
    b["retest"] = RETEST[kind] + sum(RETEST[d] for d in disturbed)
    return b
# [end: bar]


WAIT_A = dict(fan=0., supply=STORE, rf=STORE, stage=FACTORY, board=STORE)


def drawing(changes=(), wait=WAIT_A):
    """All kinds of failure of drawing A after the named changes: kind -> (count, bar)."""
    out = {}
    for k in KINDS:
        w, named = wait[k], "name" in changes
        reach, dist = access(WAY_B[k], OFF_B) if "reach" in changes else access(WAY_A[k], OFF_A)
        adj, exc, n = ADJUST[k], EXCHANGE[k], float(COUNT[k])
        if "settings" in changes or ("same" in changes and k == "stage"):
            adj = ADJUST_B[k]
        if "same" in changes and k == "stage":
            w = 0.
        if "fast" in changes:
            exc = exc / 2
        if "fans" in changes and k == "fan" or "stages" in changes and k == "stage" or "all" in changes:
            n = n / 2
        out[k] = (n, bar(k, named, w, reach, dist, exc, adj))
    return out


def drawing_b():
    out = {}
    for k in KINDS:
        reach, dist = access(WAY_B[k], OFF_B)
        out[k] = (float(COUNT[k]), bar(k, True, 0. if k == "stage" else WAIT_A[k], reach, dist, EXCHANGE_B[k], ADJUST_B[k]))
    # a bad contact: the self-test cannot name it; the part is in the tool bag
    c = dict.fromkeys(PARTS, 0.)
    c.update(notice=NOTICE, wait=VISIT, isolate=ISOLATE, find=NAME + 4., access=.5, exchange=.5, retest=1.)
    out["connector"] = (float(NEW_CONNECTORS), c)
    return out


# ---- a message that is sometimes wrong, for every kind of failure ------------------------------
def named_hours(kind, c, wait=WAIT_A):
    """Mean hours of one failure of drawing A if the self-test names the module, right with probability c."""
    reach, dist = access(WAY_A[kind], OFF_A)
    right = hours(bar(kind, True, wait[kind], reach, dist, EXCHANGE[kind], ADJUST[kind]))
    extra = FIND[kind] + (wait[kind] + ISOLATE if wait[kind] else 0.)      # search, wait again, isolate again
    return right + (1 - c) * extra


def naming_all(c, wait=WAIT_A):
    """Hours recovered in ten years by the message alone."""
    return total(drawing((), wait)) - sum(COUNT[k] * named_hours(k, c, wait) for k in KINDS)


def equal_wait(c):
    """Factory wait (hours) at which one kind of module and the message save the same hours."""
    lo, hi = 0., 1000.
    for _ in range(60):
        w = (lo + hi) / 2
        t = dict(WAIT_A, stage=w)
        one_kind = total(drawing((), t)) - total(drawing(("same",), t))
        lo, hi = (w, hi) if one_kind < naming_all(c, t) else (lo, w)
    return lo


# ---- second model: hands-on work only in a shift; people and parts travel by the calendar -------
def after_work(t, work, shift):
    """Clock time (hours, Monday 0:00 = 0) at which `work` hours are done, begun not before t."""
    start, end, days = shift
    while True:
        day, h = int(t // 24), t % 24
        if day % 7 >= days or h >= end:
            t = (day + 1) * 24. + start
        elif h < start:
            t = day * 24. + start
        elif h + work <= end:
            return t + work
        else:
            work, t = work - (end - h), (day + 1) * 24. + start


def shift_bar(kind, t0, shift, change="", c=1.):
    """Down time of one failure of drawing A that happens at clock time t0."""
    wait, reach = WAIT_A[kind], access(WAY_A[kind], OFF_A)
    adj, exc = ADJUST[kind], EXCHANGE[kind]
    if change == "reach":
        reach = access(WAY_B[kind], OFF_B)
    if change == "settings" or change == "same" and kind == "stage":
        adj = ADJUST_B[kind]
    if change == "same" and kind == "stage":
        wait = 0.
    if change == "fast":
        exc /= 2
    rest = reach[0] + exc + adj + RETEST[kind] + sum(RETEST[d] for d in reach[1])
    t = t0 + NOTICE
    if change != "name":
        t = after_work(t + VISIT, ISOLATE + FIND[kind], shift)
        if wait:
            t = after_work(t + wait, ISOLATE, shift)
        return after_work(t, rest, shift) - t0
    t = after_work(t, NAME, shift) + max(VISIT, wait)
    right = after_work(after_work(t, ISOLATE, shift), rest, shift)
    wrong = after_work(t, ISOLATE + FIND[kind], shift)
    if wait:
        wrong = after_work(wrong + wait, ISOLATE, shift)
    return c * right + (1 - c) * after_work(wrong, rest, shift) - t0


ROUND_THE_CLOCK, DAY_SHIFT = (0., 24., 7), (8., 17., 5)


def shift_total(shift, change="", c=1.):
    """Ten years; failures fall evenly on 8 to 18 h of all seven days (a grid, no random numbers)."""
    starts = [24 * d + 8.125 + .25 * i for d in range(7) for i in range(40)]
    return sum(COUNT[k] * (.5 if change == "fans" and k == "fan" else 1)
               * sum(shift_bar(k, t, shift, change, c) for t in starts) / len(starts) for k in KINDS)


# ---- one MRI system in Shanghai: repair times from the printed Weibull parameters ---------------
SHANGHAI = {"RF coils": (29, .66689, 42.868, 50), "RF module": (10, .50589, 69.840, 137),
            "communication": (13, .47768, 22.653, 50), "software": (25, .70560, 10.526, 13),
            "human factors": (7, .51543, 50.343, 95), "water cooling": (15, .61788, 14.568, 21)}


def weibull(shape, scale):
    """Mean and median of 1 - exp(-(t/scale)^shape)."""
    return scale * math.gamma(1 + 1 / shape), scale * math.log(2)**(1 / shape)


def hours(b):
    return sum(b.values())


def total(d):
    return sum(n * hours(b) for n, b in d.values())


def failures(d):
    return sum(n for n, _ in d.values())


def by_part(d):
    return {p: sum(n * b[p] for n, b in d.values()) for p in PARTS}


# [start: availability]
def availability(up, down):
    """Long-run share of time in which the machine can be used."""
    return up / (up + down)


def series(rates, downs):
    """Several parts, each stops the machine; none fails while the machine stands still."""
    return 1 / (1 + sum(r * d for r, d in zip(rates, downs)))
# [end: availability]


def run(d, years, rng, s_wait=.8, s_work=.4):
    """Lost hours of single years: Poisson counts, lognormal durations with the same means."""
    lost, number = np.zeros(years), np.zeros(years, int)
    for n, b in d.values():
        k = rng.poisson(n / 10, years)
        m, idx = int(k.sum()), np.repeat(np.arange(years), k)
        t = np.zeros(m)
        for p, mean in b.items():
            s = s_wait if p in ("wait", "find") else s_work
            t += mean * rng.lognormal(-s * s / 2, s, m)
        np.add.at(lost, idx, t)
        number += k
    return lost, number


# ---- mean and median ---------------------------------------------------------------------------
LINAC = dict(A=(4122, 119.1, 2), B=(666, 210.4, 15), C=(171, 965.4, 127))  # faults, hours, median min


def lognormal_width(mean, median):
    return math.sqrt(2 * math.log(mean / median))


# ---- naming the module, module boundary, exchange ----------------------------------------------
def one_by_one(n):
    return (n - 1) * (n + 2) / (2 * n)


def halving(n):
    k = math.floor(math.log2(n))
    return k + 2 * (n - 2**k) / n


def naming_gain(c, wait=STORE):
    """Hours recovered per failure if the module is named rightly with probability c."""
    old = VISIT + wait + 2 * ISOLATE + FIND["rf"]
    right = NAME + max(VISIT, wait) + ISOLATE
    wrong = NAME + max(VISIT, wait) + ISOLATE + FIND["rf"] + wait + ISOLATE
    return old - (c * right + (1 - c) * wrong)


J_ALL, LAMBDA, H_CONTACT = 40., 2.4, 20.5


def lost_by_cut(n, contact=.1):
    """Hours a year: tuning of the exchanged piece, and failures of the added contacts."""
    return LAMBDA * J_ALL / n + contact * (n - 1) * H_CONTACT


# ---- wrong plugs and the picture of a phantom --------------------------------------------------
DISK = [(math.cos(a), math.sin(a)) for a in np.linspace(0, 2 * math.pi, 24, endpoint=False)]
MARK = [(.55, .25)]                         # one hole beside the axes and the diagonals
STATES = dict(right=((1, 0), (0, 1)), swapped=((0, 1), (1, 0)), reversed=((-1, 0), (0, 1)),
              gain=((1.01, 0), (0, 1)))


def image(points, m):
    return [(m[0][0] * x + m[0][1] * y, m[1][0] * x + m[1][1] * y) for x, y in points]


def differs(points, state, tol=.005):
    a, b = np.array(points), np.array(image(points, STATES[state]))
    return any(np.min(np.hypot(*(a - q).T)) > tol for q in b)


def main():
    hand = {}

    def keep(k, v, unit, note, tag="computed", source="companion/ch67/service.py"):
        hand[k] = dict(value=v, unit=unit, note=note, tag=tag, source=source, retrieved="2026-12-24")

    a, b = drawing(), drawing_b()
    ta, tb = total(a), total(b)
    out = []
    for name, d in (("A", a), ("B", b)):
        out.append(f"drawing {name}: {failures(d):.0f} failures in ten years, {total(d):.1f} h = {total(d) / 24:.1f} days, "
                   f"mean {total(d) / failures(d):.1f} h")
        out.append(f"  availability {1 - total(d) / TEN:.4f}; days per year {total(d) / 240:.2f}")
        out.append("  kind       n  " + " ".join(f"{p[:7]:>7}" for p in PARTS) + "    sum  n*sum")
        for k, (n, x) in d.items():
            out.append(f"  {k:9} {n:3.0f}  " + " ".join(f"{x[p]:7.2f}" for p in PARTS) + f" {hours(x):6.2f} {n * hours(x):6.1f}")
        w = by_part(d)
        out.append("  all           " + " ".join(f"{w[p]:7.1f}" for p in PARTS))
        out.append("  per cent      " + " ".join(f"{100 * w[p] / total(d):7.1f}" for p in PARTS))
    write_output(__file__, "a_bars", out)

    # b: availability
    up = TEN - ta
    out = [f"A: up {up:.0f} h, MTBF {up / 40:.0f} h, MDT {ta / 40:.2f} h, A = {availability(up / 40, ta / 40):.4f}",
           f"A by parts: {series([COUNT[k] / up for k in KINDS], [hours(a[k][1]) for k in KINDS]):.4f}"]
    for v in (.90, .95, .97, .98, .99, .995, .999):
        out.append(f"{100 * v:5.1f} %: {365 * (1 - v):6.2f} days a year, {20 * 365 * (1 - v):5.0f} patients at 20 a day")
    out += [f"Canada 102.5 h: of 8760 h {100 * 102.5 / 8760:.2f} %, of 97.4 h a week {100 * 102.5 / (97.4 * 52):.2f} %",
            f"A in staffed hours at 97.4 h a week: {ta / 10 * 97.4 / 168:.0f} h; B {tb / 10 * 97.4 / 168:.0f} h",
            f"UK linacs: 1.46 long faults per 1000 h = {171 / (6 * 19536) * 1000:.2f}; at 2600 h a year {171 / (6 * 19536) * 2600:.1f}",
            f"MTBF 1000, MDT 20: {availability(1000, 20):.4f}; 2000,20 {availability(2000, 20):.4f}; 1000,10 {availability(1000, 10):.4f}"]
    write_output(__file__, "b_availability", out)

    # c: 50 000 hours
    m = 50000.
    out = [f"one fan, MTBF 50000 h = {m / YEAR:.2f} years; failures per year {YEAR / m:.3f}; nine fans {9 * YEAR / m:.2f}",
           f"100 fans, one year, replaced at once: {100 * YEAR / m:.1f}",
           *(f"still working after {t:>6} h: {math.exp(-t / m):.3f}" for t in (8760, 25000, 34657, 50000, 100000)),
           "test: 1000 fans for 2000 h with 40 failures: MTBF " + f"{1000 * 2000 / 40:.0f} h"]
    write_output(__file__, "c_mtbf", out)
    t = np.linspace(0, 100000, 101)
    wear = np.exp(-t / m) * np.exp(-(t / 32000)**6)
    write_csv("ch67-survive.csv", ("t", "random", "wear"), [(x / 1000, math.exp(-x / m), w) for x, w in zip(t, wear)])

    # d: tails
    faults, hrs = sum(v[0] for v in LINAC.values()), sum(v[1] for v in LINAC.values())
    out = [f"linac {k}: {v[0]} faults ({100 * v[0] / faults:.1f} %), {v[1]} h ({100 * v[1] / hrs:.1f} %), mean {60 * v[1] / v[0]:.1f} min, median {v[2]}"
           for k, v in LINAC.items()]
    s = lognormal_width(338.8, 127)
    out += [f"lognormal: sigma {s:.2f}, mean/median {338.8 / 127:.2f}; one in ten longer than {127 * math.exp(1.2816 * s) / 60:.1f} h; share longer than the mean {.5 * math.erfc(s / 2 / math.sqrt(2)):.3f}",
            f"two values: 9 x 1 h and 1 x 91 h: mean {(9 + 91) / 10}, median 1"]
    order = sorted(((hours(x), n) for n, x in a.values()))
    out.append("A: hours and counts, sorted " + ", ".join(f"{h:.1f} x{n:.0f}" for h, n in order))
    out.append(f"A: 5 stage failures = {5 / 40 * 100:.1f} % of failures, {100 * 5 * hours(a['stage'][1]) / ta:.1f} % of hours; fans {100 * 16 * hours(a['fan'][1]) / ta:.1f} %")
    lst = np.repeat([h for h, _ in order], [int(n) for _, n in order])
    out.append(f"A: mean {lst.mean():.1f}, median {np.median(lst):.1f}")
    rng = np.random.default_rng(67)
    ya, na = run(a, 200000, rng)
    yb, nb = run(b, 200000, rng)
    for nme, y in (("A", ya), ("B", yb)):
        out.append(f"years of {nme}: mean {y.mean():.0f} h, median {np.median(y):.0f}, 10 % below {np.quantile(y, .1):.0f}, 10 % above {np.quantile(y, .9):.0f}; below 87.6 h (99 %): {100 * np.mean(y < 87.6):.0f} %")
    da, db = ya[:200000].reshape(-1, 10).sum(1), yb.reshape(-1, 10).sum(1)
    out += [f"one year: B loses fewer hours in {100 * np.mean(yb < ya):.0f} % ; fails more often in {100 * np.mean(nb > na):.0f} %",
            f"ten years: B loses fewer hours in {100 * np.mean(db < da):.1f} %; mean {da.mean():.0f} and {db.mean():.0f}"]
    write_output(__file__, "d_tails", out)

    # e: naming
    out = [f"six suspects: one by one {one_by_one(6):.2f}, halving {halving(6):.2f}; at 1.2 h {1.2 * one_by_one(6):.1f} h; at 0.2 h {.2 * halving(6):.2f} h"]
    out += [f"named rightly {c:.2f}: {naming_gain(c):+.2f} h per failure, 19 failures {19 * naming_gain(c):+.0f} h" for c in (1, .9, .75, .5, .25)]
    c0 = -naming_gain(0) / (naming_gain(1) - naming_gain(0))
    out.append(f"no gain at {c0:.3f}; wrong {naming_gain(0):+.2f}; factory part, right {naming_gain(1, FACTORY):+.1f}, wrong {naming_gain(0, FACTORY):+.1f}")
    write_output(__file__, "e_naming", out)

    # f: access
    out = []
    for k in KINDS:
        ra, xa = access(WAY_A[k], OFF_A)
        rb, xb = access(WAY_B[k], OFF_B)
        out.append(f"{k:7} A {ra:.2f} h through {', '.join(WAY_A[k])}; healthy modules moved {len(xa)}   B {rb:.2f} h")
    out.append(f"in ten years: A {by_part(a)['access']:.1f} h, B {by_part(b)['access']:.1f} h; isolation A {by_part(a)['isolate']:.0f} h, B {by_part(b)['isolate']:.0f} h")
    write_output(__file__, "f_access", out)

    # g: how many modules
    out = [f"best n = {math.sqrt(LAMBDA * J_ALL / (.1 * H_CONTACT)):.2f}"]
    for n in (1, 2, 4, 7, 12, 24):
        out.append(f"n {n:2}: tuning {LAMBDA * J_ALL / n:5.1f}, contacts {.1 * (n - 1) * H_CONTACT:5.1f}, sum {lost_by_cut(n):5.1f}")
    for c in (.02, .1, .3):
        ns = min(range(1, 60), key=lambda n: lost_by_cut(n, c))
        out.append(f"contact {c} a year: best {ns}, {lost_by_cut(ns, c):.1f} h; seven modules {lost_by_cut(7, c):.1f} h")
    write_output(__file__, "g_boundary", out)
    write_csv("ch67-cut.csv", ("n", "tune", "contact", "sum"),
              [(n, LAMBDA * J_ALL / n, .1 * (n - 1) * H_CONTACT, lost_by_cut(n)) for n in range(1, 25)])

    # h, i: same stage, plugs, retest
    out = [f"chance that a second stage fails while the shelf is empty: {.5 * FACTORY / YEAR:.4f}",
           f"gain 1 %: 200 mm shows {200 * .01:.1f} mm; 0.2 %: {200 * .002:.1f} mm; limit 1.0 mm, u 0.15 mm: accept to {1 - 2 * .15:.1f} mm"]
    for st in ("swapped", "reversed", "gain"):
        out.append(f"{st:9}: symmetric disk shows it {differs(DISK, st)}; with one mark {differs(DISK + MARK, st)}")
    write_output(__file__, "h_same", out)

    # j: one change at a time
    names = dict(all="all parts live twice as long", same="same stage, spare on the shelf", stages="stages live twice as long",
                 name="module named before the visit", fans="fans live twice as long", reach="free access",
                 settings="settings stay in the module", fast="exchange in half the time")
    out, gain = [], {}
    for k, v in names.items():
        gain[k] = ta - total(drawing((k,)))
        out.append(f"{v:34} {gain[k]:7.1f} h {100 * gain[k] / ta:5.1f} %")
    both = ta - total(drawing(("same", "name")))
    four = drawing(("same", "name", "reach", "settings"))
    out += [f"same + name: {both:.1f} h (sum of the two alone {gain['same'] + gain['name']:.1f})",
            f"same, name, reach, settings: left {total(four):.1f} h; B {tb:.1f} h",
            f"B recovers {ta - tb:.1f} h = {100 * (ta - tb) / ta:.1f} %"]
    st = hours(a["stage"][1]) - hours(drawing(("same",))["stage"][1])
    out.append(f"one stage failure: {hours(a['stage'][1]):.0f} h before, {hours(a['stage'][1]) - st:.0f} h after")
    for days in (30 / 24, 3, 6, 14):
        w = dict(WAIT_A, stage=24. * days)
        base = total(drawing((), w))
        out.append(f"wait for the stage {days:5.2f} days: same {base - total(drawing(('same',), w)):6.0f} h, name {base - total(drawing(('name',), w)):6.0f} h, base {base:.0f}")
    for n in (1, 2, 3, 5, 8):
        old = COUNT["stage"]
        COUNT["stage"] = n
        base = total(drawing())
        out.append(f"stage failures {n}: same {base - total(drawing(('same',))):6.0f} h, name {base - total(drawing(('name',))):6.0f} h")
        COUNT["stage"] = old
    spare = COUNT["stage"] * (FACTORY + ISOLATE)
    out.append(f"no new drawing: one spare for one of three kinds {spare / 3:.0f} h; three spares {spare:.0f} h; "
               f"factory part in 30 h {ta - total(drawing((), dict(WAIT_A, stage=STORE))):.0f} h; "
               f"supply, RF and board on the shelf {19 * (STORE + ISOLATE):.0f} h")
    for c in (1, .95, .9, .8):
        out.append(f"message right {100 * c:3.0f} %: {naming_all(c):5.0f} h; equal to one kind at {equal_wait(c) / 24:.1f} days")
    for days in (30 / 24, 3, 6, 14):
        out.append(f"  right 90 %, factory wait {days:5.2f} days: {naming_all(.9, dict(WAIT_A, stage=24. * days)):5.0f} h")
    for n in (2, 3, 8):
        old, COUNT["stage"] = COUNT["stage"], n
        out.append(f"  right 90 %, {n} stage failures: {naming_all(.9):5.0f} h")
        COUNT["stage"] = old
    win = vary(20000)
    out.append("every assumption between half and double, best single change: " + ", ".join(f"{k} {100 * v:.0f} %" for k, v in win.items()))
    write_output(__file__, "j_answer", out)
    write_csv("ch67-gain.csv", ("i", "h"), [(i, gain[k]) for i, k in enumerate(("fast", "settings", "reach", "fans", "name", "same"))])
    write_csv("ch67-gain-shelf.csv", ("i", "h"),
              [(-3.6, spare / 3), (-2.6, ta - total(drawing((), dict(WAIT_A, stage=STORE)))), (-1.6, spare)])

    for name, d in (("a", a), ("b", b)):                     # one row per failure, four groups of parts
        rows, y = [], 0.
        for n, x in d.values():
            for _ in range(int(n)):
                rows.append((y, x["wait"], x["notice"] + x["isolate"] + x["find"], x["access"] + x["exchange"], x["adjust"] + x["retest"]))
                y += 1
            y += 1.5
        write_csv(f"ch67-bars-{name}.csv", ("y", "wait", "find", "reach", "test"), rows)

    # k: work in shifts
    out, shifts = [], {}
    for label, sh in (("round the clock", ROUND_THE_CLOCK), ("8 to 17, Monday to Friday", DAY_SHIFT), ("8 to 18, every day", (8., 18., 7))):
        base = shift_total(sh)
        g = {k: base - shift_total(sh, k) for k in ("same", "name", "fans", "reach", "settings", "fast")}
        g["name, right 90 %"] = base - shift_total(sh, "name", .9)
        shifts[label] = (base, g)
        out.append(f"{label}: {base:.0f} h; " + ", ".join(f"{k} {v:.0f}" for k, v in g.items()))
    write_output(__file__, "k_shifts", out)

    # l: published repair times of one MRI system
    out = []
    for k, (n, a1, b1, printed) in SHANGHAI.items():
        mean, med = weibull(a1, b1)
        out.append(f"{k:14} {n:3} failures, mean printed {printed:4}, from parameters {mean:5.0f}, median {med:5.1f} h, ratio {mean / med:.1f}")
    out.append(f"{sum(v[0] for v in SHANGHAI.values())} failures in three years: one per {26304 / 99:.0f} h")
    write_output(__file__, "l_shanghai", out)

    # x: examples and exercises
    out = [f"chiller: 3 a year x 9 h, 0.25 x 120 h: {27 + 30} h; A {1 - 57 / 8760:.4f}",
           f"exercise availability 1500/30: {availability(1500, 30):.4f}; per year {8760 / 1530:.2f} failures, {8760 / 1530 * 30:.0f} h",
           f"exercise 80 machines, 3 failures each year of 4 h median, mean 11 h: {3 * 11} h; width {lognormal_width(11, 4):.2f}",
           f"exercise 2-year test: 200 pumps, 4380 h, 6 failures: MTBF {200 * 4380 / 6:.0f} h = {200 * 4380 / 6 / 8760:.1f} years",
           f"exercise cut: 1.2 a year x 30 h, contact 0.2 x 15 h: n* {math.sqrt(1.2 * 30 / (.2 * 15)):.2f}: " + ", ".join(f"{n}:{36 / n + 3 * (n - 1):.1f}" for n in (2, 3, 4, 5)),
           f"example naming: visit 5, part 20, find 3, isolate 1, name .5: old {5 + 3 + 20 + 2}, right {.5 + 20 + 1}, wrong {.5 + 20 + 1 + 3 + 20 + 1}; no gain at {15.5 / 24:.2f}",
           f"exercise 99.5 %: {8760 * .005:.0f} h a year"]
    write_output(__file__, "x_examples", out)

    keep("cabinet_failures_ten_years", {"A": failures(a), "B": failures(b)}, "", "story: equipment cabinet of the 3 T paper design, invented rates", "assumed")
    keep("cabinet_down_hours_ten_years", {"A": round(ta, 1), "B": round(tb, 1)}, "h", "calendar hours, reference case of chapter 67; all durations assumed")
    keep("cabinet_availability", {"A": round(1 - ta / TEN, 4), "B": round(1 - tb / TEN, 4)}, "", "same reference case, unplanned down time only")
    keep("recovered_hours_one_change", {k: round(v, 1) for k, v in gain.items()}, "h", "drawing A, ten years, one change at a time")
    keep("down_time_parts", list(PARTS), "", "order of the parts of one down time; chapters 68 to 72 use the same cut", "assumed")
    keep("part_waits", {"visit": VISIT, "regional store": STORE, "factory": FACTORY}, "h", "mean waits of the story", "assumed")
    keep("mri_unplanned_downtime_canada", 102.5, "h/year", "mean of 103 sites, range 1 to 1500, all units of a site, 2022-2023; basis of the hours not stated", "document", "refs.bib: cadth2024cmiimri")
    keep("long_faults_share_linac", [.034, .746], "", "share of faults longer than 60 min and their share of the lost hours, six UK linacs, 2011-2018", "document", "refs.bib: wroe2020linac")
    keep("recovered_hours_message_90_percent", round(naming_all(.9), 1), "h", "as naming the module, but one message of ten is wrong")
    keep("equal_factory_wait_days", {"message always right": round(equal_wait(1) / 24, 1), "right in 90 percent": round(equal_wait(.9) / 24, 1)}, "day", "below it the message saves more than one kind of module with a spare")
    keep("recovered_hours_without_new_drawing", {"one spare for one of three kinds": round(spare / 3), "three spares": round(spare), "contract 30 h": round(ta - total(drawing((), dict(WAIT_A, stage=STORE))))}, "h", "drawing A, ten years")
    keep("recovered_hours_day_shift", {k: round(v) for k, v in shifts["8 to 17, Monday to Friday"][1].items()}, "h", "hands-on work only 8 to 17 h, Monday to Friday; second model")
    publish("ch67", hand)


def vary(n, seed=5):
    """Every assumed count and duration multiplied by its own factor, log-uniform from 1/2 to 2."""
    g = globals()
    rng = np.random.default_rng(seed)
    f = lambda: float(2**rng.uniform(-1, 1))  # noqa: E731
    saved = {k: (dict(g[k]) if isinstance(g[k], dict) else g[k]) for k in
             ("COUNT", "FIND", "ADJUST", "RETEST", "EXCHANGE", "OFF_A", "VISIT", "STORE", "FACTORY", "ISOLATE", "NAME")}
    keys, wins = ("same", "name", "fans", "reach", "settings", "fast"), {}
    for _ in range(n):
        for k, v in saved.items():
            if isinstance(v, dict):
                g[k].update({q: x * f() for q, x in v.items()})
            else:
                g[k] = v * f()
        w = dict(fan=0., supply=g["STORE"], rf=g["STORE"], stage=g["FACTORY"], board=g["STORE"])
        base = total(drawing((), w))
        best = max(keys, key=lambda c: base - total(drawing((c,), w)))
        wins[best] = wins.get(best, 0) + 1 / n
    for k, v in saved.items():
        if isinstance(v, dict):
            g[k].update(v)
        else:
            g[k] = v
    return dict(sorted(wins.items(), key=lambda x: -x[1]))


if __name__ == "__main__":
    if len(sys.argv) > 1:
        q = argparse.ArgumentParser()
        q.add_argument("--days", type=float, default=6)
        q.add_argument("--per10", type=float, default=5)
        v = q.parse_args()
        COUNT["stage"], w = v.per10, dict(WAIT_A, stage=24 * v.days)
        base = total(drawing((), w))
        for c, label in (("same", "same stage, spare on the shelf"), ("name", "module named before the visit")):
            print(f"{label:34} recovers {base - total(drawing((c,), w)):6.0f} h of {base:.0f} h in ten years")
    else:
        main()
