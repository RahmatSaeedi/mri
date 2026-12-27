"""Chapter 72: which spare parts to keep, how many, and how many waiting hours they save.

    python companion/ch72/shelf.py                 # all printed results, figure data, handover
    python companion/ch72/shelf.py --budget 60     # best purchase for another budget

The story (eight scanners, counts, prices, delivery times) is invented.
"""
from __future__ import annotations

import argparse
import math
import os
import sys

import numpy as np
from scipy import special, stats
from scipy.linalg import expm

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bookdata import publish, read, write_csv, write_output  # noqa: E402

SRC = "companion/ch72/shelf.py"
YEAR = 8760.0                       # hours
MACHINES, LOG_YEARS = 8, 4
BUDGET = 45
keep: dict = {}


def k(name, value, unit, note, tag="computed", source=SRC):
    keep[name] = dict(value=value, unit=unit, note=note, tag=tag, source=source, retrieved="2026-12-24")


# ---- numbers of other chapters, by name --------------------------------------
WAIT = read("ch67", "part_waits")                          # hours: visit 12, regional store 30, factory 144
HOLD_H = 24 * read("ch68", "hold_days_level_70")           # helium time with the cooler off, 70 per cent full
MOMENT = 5803.0                                            # A m2, all cubes of the bench magnet in one direction (chapter 26, output i_stray)
ARRAY = 24.0                                               # A m2, far field of the complete array (chapter 26)
HEAD_H = read("ch68", "cold_head_part_wait")[0]            # factory part plus visit

# ---- part: (failures in the log, delivery time h, share of the work that stops, price in units)
R, F = WAIT["regional store"], WAIT["factory"]
PARTS = {
    "fan": (16, R, 1.0, 1),
    "receive coil": (14, F, 0.2, 15),
    "supply": (6, F, 1.0, 4),
    "RF module": (5, F, 1.0, 25),
    "pump": (4, 240, 1.0, 6),
    "gradient module": (3, F, 1.0, 40),
    "control board": (2, 672, 1.0, 8),
    "table controller": (0, 1008, 1.0, 20),
}
FOUR = ("fan", "supply", "pump", "control board")        # firm
CHOSEN = ("fan", "supply", "RF module", "pump", "control board")


# [start: core]
def waiting(per_year, delivery_h, on_shelf, share=1.0):
    """Mean hours lost per year: every use orders one new part, demand is Poisson."""
    mu = per_year * delivery_h / YEAR                      # mean number of parts on order
    n = np.arange(on_shelf)
    missing = mu - on_shelf + ((on_shelf - n) * stats.poisson.pmf(n, mu)).sum()
    return share * YEAR * missing


def gain(per_year, delivery_h, copy, share=1.0, pairs=0.0):
    """Hours per year saved by the copy-th part on the shelf; pairs: share of events that take two parts."""
    mu = per_year * delivery_h / YEAR / (1 + pairs)        # events on order; the mean number of parts stays
    if not pairs:
        return share * YEAR * special.pdtrc(copy - 1, mu)     # P(X >= copy)
    two = np.arange(copy // 2 + 1)                         # n parts on order = singles + 2 x pairs
    below = sum(stats.poisson.pmf(n - 2 * two[2 * two <= n], mu * (1 - pairs)) @ stats.poisson.pmf(two[2 * two <= n], mu * pairs)
                for n in range(copy))
    return share * YEAR * (1 - below)


def best(parts, rates, budget, most=3, pairs=0.0):
    """Largest saving for a budget: every number 0...most of every part is tried (exact)."""
    table = {0: (0.0, {})}                                 # money spent -> (hours saved, purchase)
    for name, (_, delivery, share, price) in parts.items():
        new = {}
        for spent, (hours, bought) in table.items():
            for n in range(most + 1):
                if spent + n * price > budget:
                    break
                h = hours + sum(gain(rates[name], delivery, c, share, pairs) for c in range(1, n + 1))
                if h > new.get(spent + n * price, (-1,))[0]:
                    new[spent + n * price] = (h, {**bought, name: n} if n else bought)
        table = new
    spent = max(table, key=lambda s: table[s][0])
    return table[spent][0], spent, table[spent][1]
# [end: core]


def rates_of(parts=PARTS, extra=0.0):
    return {n: (v[0] + extra) / LOG_YEARS for n, v in parts.items()}


def saved(bought, rates=None, parts=PARTS, pairs=0.0):
    rates = rates or rates_of()
    return sum(gain(rates[n], parts[n][1], c, parts[n][2], pairs) for n, m in bought.items() for c in range(1, m + 1))


def by_order(key, parts=PARTS, budget=BUDGET):
    """Buy one of each in the order of key with everything that still fits."""
    left, bought = budget, {}
    for n in sorted(parts, key=key):
        if parts[n][3] <= left:
            bought[n] = 1
            left -= parts[n][3]
    return bought


def interval(count):
    lo = stats.chi2.ppf(.025, 2 * count) / 2 if count else 0.0
    return lo, stats.chi2.ppf(.975, 2 * count + 2) / 2


def enough(mu, chance):
    return int(stats.poisson.ppf(chance, mu))


def last_order(boards, rate, years=6, fail=0.05):
    """Chance that no failure in the machines meets an empty store; stored boards fail too and are found at once."""
    size = boards + 2                                      # states: boards left n...0, then "one was missing"
    q = np.zeros((size, size))
    for i in range(boards + 1):
        out = rate + fail * (boards - i)
        q[i, i], q[i, i + 1] = -out, out
    return 1 - expm(q * years)[0, -1]


def last_order_unsure(boards, count=2, seen=LOG_YEARS, share=1.0, **kw):
    """The same with the rate known only from `count` failures: mean over the gamma distribution."""
    x = (np.arange(400) + .5) / 400
    return float(np.mean([last_order(boards, share * v, **kw) for v in stats.gamma.ppf(x, count + .5) / seen]))


def simulate(per_year, delivery_h, stock, years, rng):
    """Second route: failures one by one; each waits for the first part that is free."""
    t = np.cumsum(rng.exponential(YEAR / per_year, int(years * per_year)))
    free, lost = [0.0] * stock, 0.0
    for x in t:
        if stock:
            arrives = free.pop(0)
            lost += max(0.0, arrives - x)
            free.append(x + delivery_h)
        else:
            lost += delivery_h
    return lost / (t[-1] / YEAR)


def bad_when_needed(fail, use, test_every=None):
    """Chance that a stored part is bad when it is needed (rates per year)."""
    if test_every is None:
        return fail / (fail + use)
    t = test_every
    return 1 - (1 - math.exp(-fail * t)) / (fail * t)


# ---- studio: three compact machines, faults per year, hours -------------------
FAULTS = {"fan": (3, 30, 2, 3), "cable": (4, 12, 12, 1), "supply": (1, 144, 8, 4),
          "RF module": (.5, 144, 14, 6), "board": (.25, 672, 16, 4)}      # per year; wait, search, work
MEASURES = {"shelf fan": 1, "shelf cable": 2, "shelf supply": 4, "shelf RF module": 25, "planned fans": 3,
            "alarm supply": 5, "log": 2, "test order": 3, "quick RF change": 6}


def studio(chosen):
    total = 0.0
    for f, (n, wait, search, work) in FAULTS.items():
        if f == "fan" and "planned fans" in chosen:
            n *= .2                                        # four of five failures prevented
        if "shelf " + f in chosen:
            wait = 0
        if f == "supply" and "alarm supply" in chosen:
            wait *= .3                                     # seven of ten announced early enough
        if "test order" in chosen:
            search /= 2
        if f == "cable" and "log" in chosen:
            search = (search + 3 * min(search, 2)) / 4     # first of four searched, the others follow the entry
        if f == "RF module" and "quick RF change" in chosen:
            work = 2
        total += n * (wait + search + work)
    return total


def best_studio(budget):
    names, top = list(MEASURES), []
    for m in range(1 << len(names)):
        c = [n for i, n in enumerate(names) if m >> i & 1]
        cost = sum(MEASURES[n] for n in c)
        if cost <= budget:
            top.append((studio(c), cost, c))
    return sorted(top, key=lambda x: (x[0], x[1]))


def main():
    rates = rates_of()
    out = [f"{'part':17}{'per year':>9}{'delivery':>9}{'price':>6}{'mean':>7}{'none':>7}{'1st':>7}{'2nd':>7}{'1st/price':>10}"]
    for n, (c, d, w, p) in PARTS.items():
        r = rates[n]
        g = [gain(r, d, i, w) for i in (1, 2)] if r else [0, 0]
        out.append(f"{n:17}{r:9.2f}{d:9.0f}{p:6}{r * d / YEAR:7.4f}{waiting(r, d, 0, w):7.1f}{g[0]:7.1f}{g[1]:7.2f}{g[0] / p:10.1f}")
    base = sum(waiting(rates[n], v[1], 0, v[2]) for n, v in PARTS.items())
    out.append(f"no stock: {base:.0f} h a year, {base / MACHINES:.0f} per machine")
    often = by_order(lambda n: -PARTS[n][0])
    dear = by_order(lambda n: -PARTS[n][3])
    for name, b in (("most failures", often), ("highest price", dear), ("chosen", {n: 1 for n in CHOSEN})):
        out.append(f"{name}: {b}, price {sum(PARTS[n][3] * m for n, m in b.items())}, saved {saved(b):.0f}, left {base - saved(b):.0f}")
    for b in (10, 19, 25, 35, 45, 60, 75, 100):
        h, s, got = best(PARTS, rates, b)
        out.append(f"budget {b}: saved {h:.0f}, spent {s}, {got}")
    out.append(f"travel from the shared store 4 h: {4 * sum(rates[n] for n in CHOSEN):.0f} h a year")
    out.append(f"cold head: helium {HOLD_H:.0f} h, part and visit {HEAD_H} h; one failure in 4 years, 300 h after the loss of "
               f"the field: {0.25 * 300:.0f} h a year for a price of 30")
    rest = {n: v for n, v in PARTS.items() if n in dear and n != "gradient module"}
    out.append(f"highest price in two halves: gradient module {saved({'gradient module': 1}):.0f}, the rest {saved({n: 1 for n in rest}):.0f}")
    out.append(f"four cheap parts: price {sum(PARTS[n][3] for n in FOUR)}, saved {saved({n: 1 for n in FOUR}):.0f}")
    left, h9 = 9, 0
    for n in sorted(PARTS, key=lambda n: -(gain(rates[n], PARTS[n][1], 1, PARTS[n][2]) if rates[n] else 0) / PARTS[n][3]):
        if PARTS[n][3] <= left:
            left, h9 = left - PARTS[n][3], h9 + saved({n: 1})
    out.append(f"9 units: by hours per unit {h9:.0f}, best {best(PARTS, rates, 9)[0]:.0f}")
    out.append(f"second fan in one hospital: {rates['fan'] / 4 * 4:.0f} h of travel a year")
    write_output(__file__, "a_choice", out)
    write_csv("ch72-choice.csv", ("row", "count", "price", "first"),
              [(i, v[0], v[3], gain(rates[n], v[1], 1, v[2]) if v[0] else 0) for i, (n, v) in enumerate(PARTS.items())])

    out = []
    mu = rates["pump"] * 240 / YEAR
    out.append(f"pump mean {mu:.4f}: none {math.exp(-mu):.4f}, one {mu * math.exp(-mu):.4f}, two or more {stats.poisson.sf(1, mu):.6f}")
    for m in (.03, .2, 1, 3):
        out.append(f"mean {m}: at least 1, 2, 3, 4: " + " ".join(f"{stats.poisson.sf(i, m):.4f}" for i in range(4))
                   + f"; stock for 95 %: {enough(m, .95)}, 99 %: {enough(m, .99)}")
    rng = np.random.default_rng(72)
    for n, stock in (("pump", 0), ("pump", 1), ("RF loop", 1)):
        r, d = (rates["pump"], 240) if n == "pump" else (rates["RF module"], 1440)
        out.append(f"{n}, {stock} on the shelf: formula {waiting(r, d, stock):.1f}, 50000 years simulated {simulate(r, d, stock, 50000, rng):.1f}")
    x = np.linspace(0, 3, 121)
    write_csv("ch72-copies.csv", ("mu", "one", "two", "three"), [(m, *(100 * stats.poisson.sf(i, m) for i in range(3))) for m in x])

    r = rates["control board"]
    one, four = waiting(r, 672, 1), 4 * waiting(r / 4, 672, 1)
    out.append(f"board: none {waiting(r, 672, 0):.0f}, one shared {one:.1f} (+{4 * r:.0f} h of travel), one in each of 4 hospitals {four:.1f}")
    r = rates["RF module"]
    mu = r * 1440 / YEAR
    out.append(f"RF module: new one bought 144 h: {waiting(r, 144, 1):.1f}; the same one repaired in 1440 h, mean {mu:.3f}: "
               f"shelf empty {100 * stats.poisson.sf(0, mu):.0f} %, lost {waiting(r, 1440, 1):.0f}, with two {waiting(r, 1440, 2):.0f}")
    write_output(__file__, "b_copies", out)

    out = []
    for n, v in PARTS.items():
        lo, hi = interval(v[0])
        out.append(f"{n}: {v[0]} counted, {lo:.2f} to {hi:.2f} fit; per year {lo / 4:.2f} to {hi / 4:.2f}; "
                   f"first part {gain(max(lo / 4, 1e-9), v[1], 1, v[2]):.0f} to {gain(hi / 4, v[1], 1, v[2]):.0f} h")
    half = rates_of(extra=.5)
    h, s, got = best(PARTS, half, BUDGET)
    out.append(f"half a failure added to each count: {got}, saved {h:.0f}; table controller {gain(half['table controller'], 1008, 1):.0f} h")
    draws, same, regret = 1000, 0, []
    has = dict.fromkeys(PARTS, 0)
    rng = np.random.default_rng(720)
    mine = {n: 1 for n in CHOSEN}
    for _ in range(draws):
        q = {n: rng.gamma(v[0] + .5) / 4 for n, v in PARTS.items()}
        h, _, got = best(PARTS, q, BUDGET, most=2)
        for n in got:
            has[n] += 1
        same += set(CHOSEN) <= set(got)
        regret.append(1 - saved(mine, q) / h)
    out.append(f"{draws} draws: chosen five in the best purchase {100 * same / draws:.0f} %; loss against the best: mean "
               f"{100 * np.mean(regret):.0f} %, 95 % of draws below {100 * np.quantile(regret, .95):.0f} %")
    for prior in (.02, 1.0):
        rng, n_rf = np.random.default_rng(721), 0
        for _ in range(draws):
            q = {n: rng.gamma(v[0] + prior) / 4 for n, v in PARTS.items()}
            n_rf += "RF module" in best(PARTS, q, BUDGET, most=2)[2]
        out.append(f"with {prior} added to the counts: RF module in {100 * n_rf / draws:.0f} %")
    out.append("in the best purchase: " + ", ".join(f"{n} {100 * c / draws:.0f} %" for n, c in has.items()))
    write_output(__file__, "c_few", out)
    write_csv("ch72-few.csv", ("row", "lo", "mid", "hi"),
              [(i, *(gain(max(c / 4, 1e-9), v[1], 1, v[2]) for c in (interval(v[0])[0], v[0], interval(v[0])[1]))) for i, v in enumerate(PARTS.values())])

    out = []
    p = bad_when_needed(.05, .5)
    out.append(f"board on the shelf fails .05 a year, used .5 a year: bad when needed {100 * p:.1f} %, lost {p * .5 * 672:.0f} h a year")
    for t in (1, .5):
        q = bad_when_needed(.05, .5, t)
        out.append(f"tested every {t} years: {100 * q:.1f} %, lost {q * .5 * 672:.0f} h")
    out.append(f"fits only 6 of 8 machines: gain {gain(.5 * 6 / 8, 672, 1):.0f} instead of {gain(.5, 672, 1):.0f} h")
    mu = .5 * 6
    out.append(f"six years, mean {mu}: enough with 95 %: {enough(mu, .95)}; " + ", ".join(f"{n}: {100 * stats.poisson.cdf(n, mu):.1f} %" for n in range(3, 9)))
    nb = stats.nbinom(2.5, 4 / (4 + 6))                    # rate gamma(2.5, 4 years), counted over 6 years
    out.append(f"rate uncertain (2 counted): mean {nb.mean():.2f}, enough with 95 %: {int(nb.ppf(.95))}; 6 enough with {100 * nb.cdf(6):.0f} %")
    known = next(n for n in range(20) if last_order(n, .5) >= .95)
    unsure = next(n for n in range(30) if last_order_unsure(n) >= .95)
    out.append(f"stored boards fail .05 a year: 6 enough with {100 * last_order(6, .5):.0f} % (rate known), {100 * last_order_unsure(6):.0f} % (unsure), "
               f"10 with {100 * last_order_unsure(10):.0f} %; for 95 %: {known} and {unsure}")
    nb7 = stats.nbinom(2.5, 4 / (4 + 6 * 7 / 8))
    out.append(f"seven machines, mean {mu * 7 / 8:.2f}: 95 % with {enough(mu * 7 / 8, .95)} (5: {100 * stats.poisson.cdf(5, mu * 7 / 8):.1f} %), unsure {int(nb7.ppf(.95))}")
    out.append(f"three or more boards in two years at .5 a year: {100 * stats.poisson.sf(2, 1):.0f} %")
    out.append(f"boards 6 x 8 = {6 * 8}, {int(nb.ppf(.95))} x 8 = {int(nb.ppf(.95)) * 8}; adapter 60 + 6 x 5 = {60 + 6 * 5}")
    write_csv("ch72-last.csv", ("n", "known", "unsure"), [(n, 100 * stats.poisson.cdf(n, mu), 100 * nb.cdf(n)) for n in range(13)])
    old, new = 60, 1000 / 10 + 30
    for t in (1, 2, 3, 5):
        out.append(f"repair 120 that lasts {t} years: {120 / t + old:.0f} a year against {new:.0f}")
    out.append(f"repair pays from {120 / (new - old):.2f} years")
    i, per = .10, 0
    per = 1000 * i / (1 - (1 + i) ** -10) + 30
    out.append(f"real interest 10 %: new {per:.0f} a year, repair for one year {120 * (1 + i) + old:.0f}")
    write_csv("ch72-repair.csv", ("t", "repair"), [(t, 120 / t + old) for t in np.linspace(.75, 6, 85)])
    write_output(__file__, "d_later", out)

    out = []
    for p, read_h in ((.3, 0), (.8, 1), (.95, 1)):
        out.append(f"right part in the car {p}: {2 - p:.2f} visits, {read_h + 12 * (2 - p):.1f} h")
    out.append(f"one hour of reading pays from a rise of {1 / 12:.3f}")
    limit = 5.25e-7                                        # T, 0.00525 gauss, 49 CFR 173.21(d), at 15 ft from the package
    at = 2e-7 * MOMENT / 4.6**3
    out.append(f"at 4.5 m, as the American rule prints it: {2e-7 * MOMENT / 4.5**3 / limit:.0f} limits")
    out.append(f"complete array {ARRAY} A m2: {2e-7 * ARRAY / 2.1**3 * 1e6:.2f} microtesla at 2.1 m (second line 0.2), {2e-7 * ARRAY / 4.6**3 / limit:.3f} of the limit at 4.6 m")
    out.append(f"cubes of one direction {at * 1e6:.1f} microtesla at 4.6 m = {at / limit:.0f} limits; limit reached at {(2e-7 * MOMENT / limit) ** (1 / 3):.1f} m")
    mass, ratio = read("ch22", "clinical_conductor_mass"), read("ch22", "clinical_copper_ratio")
    cu = mass * ratio * 8.96 / (ratio * 8.96 + 6.0)        # densities copper 8.96, NbTi about 6.0
    out.append(f"conductor {mass} kg: copper {cu:.0f}, NbTi {mass - cu:.0f} kg; energy {read('ch22', 'clinical_energy') / 1e6:.2f} MJ")
    # the machine that is taken away
    seven = {n: r * 7 / 8 for n, r in rates.items()}
    full = saved({n: 1 for n in CHOSEN}, seven)
    more = saved({"gradient module": 1, "receive coil": 1}, seven)
    out.append(f"seven machines: no stock {base * 7 / 8:.0f}, chosen five save {full:.0f}; tested gradient module and coil of the old machine {more:.0f} more")
    write_output(__file__, "e_field", out)

    out = []

    def case(name, parts=PARTS, rates=None, budget=BUDGET, pairs=0.0):
        rates = rates or rates_of(parts)
        h, s, got = best(parts, rates, budget, pairs=pairs)
        out.append(f"{name}: chosen five save {saved({n: 1 for n in CHOSEN}, rates, parts, pairs):.0f}, best {h:.0f} (spent {s}) {got}")

    def put(n, i, x):
        q = dict(PARTS)
        v = list(q[n])
        v[i] = x
        q[n] = tuple(v)
        return q
    case("story")
    case("board arrives in 144 h", put("control board", 1, 144))
    case("board price 30", put("control board", 3, 30))
    case("coil stops all work", put("receive coil", 2, 1.0))
    case("coil stops half of the work", put("receive coil", 2, .5))
    case("all delivery times halved", {n: (c, d / 2, w, p) for n, (c, d, w, p) in PARTS.items()})
    case("one failure of the table controller", put("table controller", 0, 1))
    case("two failures of the table controller", put("table controller", 0, 2))
    case("RF module 3 counted", put("RF module", 0, 3))
    case("RF module price 27", put("RF module", 3, 27))
    for q in (.1, .15, .2):
        case(f"share {q} of the events takes two parts", pairs=q)
    case("four parts, 36 units", budget=36)
    for x in np.arange(.1, .3, .01):
        if "table controller" in best(PARTS, {**rates, "table controller": x}, BUDGET)[2]:
            out.append(f"table controller enters from {x:.2f} a year: {best(PARTS, {**rates, 'table controller': x}, BUDGET)[2]}")
            break
    for s in np.arange(.2, 1.01, .01):
        if best(put("receive coil", 2, s), rates, BUDGET)[2].get("receive coil"):
            out.append(f"coil enters from share {s:.2f}")
            break
    write_output(__file__, "f_answer", out)

    out = [f"nothing: {studio([]):.1f} h"]
    for f, (n, w, s, a) in FAULTS.items():
        out.append(f"{f}: {n * w:.1f} + {n * s:.1f} + {n * a:.1f} = {n * (w + s + a):.1f}")
    for m, p in MEASURES.items():
        d = studio([]) - studio([m])
        out.append(f"{m}: price {p}, saves {d:.1f}, per unit {d / p:.1f}")
    for b in (6, 8, 10, 12, 15):
        for h, c, names in best_studio(b)[:4]:
            out.append(f"budget {b}: {h:.1f} h left, price {c}: {', '.join(names)}")
    for c in (["shelf fan", "planned fans"], ["shelf supply", "alarm supply"], ["log", "test order"]):
        out.append(f"{' + '.join(c)}: together {studio([]) - studio(c):.1f}, sum of both {sum(studio([]) - studio([x]) for x in c):.1f}")
    write_output(__file__, "s_studio", out)

    # examples and exercises
    out = [f"fans of 40 machines: mean {40 * .5 * 30 * 24 / YEAR:.3f}, 95 % {enough(40 * .5 * 720 / YEAR, .95)}",
           f"filters: 24 a year, order costs 6, keeping 0.5: {math.sqrt(2 * 24 * 6 / .5):.1f}; cost at 12, 24, 48: "
           + ", ".join(f"{24 / q * 6 + q / 2 * .5:.0f}" for q in (12, 24, 48)),
           f"boards of the laboratory: mean 1.5: " + ", ".join(f"{n}: {100 * stats.poisson.cdf(n, 1.5):.1f}" for n in range(6))]
    write_output(__file__, "g_examples", out)

    story = "story, eight scanners in four hospitals; counts, prices and delivery times assumed: "
    k("shelf_saving", {"chosen five": round(saved({n: 1 for n in CHOSEN})), "most failures": round(saved(often)),
                       "highest price": round(saved(dear)), "no stock": round(base)}, "h/year", story + "saved waiting hours; last entry: lost without stock")
    k("shelf_choice", list(CHOSEN), "", story + "one of each, price 44 of 45")
    k("last_order_boards", {"rate known": enough(3, .95), "rate from two failures": int(nb.ppf(.95)),
                            "rate from two failures, stored boards fail": unsure}, "",
      story + "enough with 95 per cent for six years")
    k("firm_parts", {"parts": list(FOUR), "price": sum(PARTS[n][3] for n in FOUR), "saving": round(saved({n: 1 for n in FOUR}))}, "h/year",
      story + "stay in the purchase in nearly every tested case")
    k("repair_pays_from_years", round(120 / (new - old), 1), "year", "assumed prices: repair 120, old 60 a year, new 1000 for 10 years and 30 a year")
    k("scanner_copper_mass", round(cu, -2), "kg", "estimate from the conductor mass of chapter 22, copper ratio 8, densities 8.96 and 6.0")
    publish("ch72", keep)


if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("--budget", type=float)
    a = ap.parse_args()
    if a.budget:
        h, s, got = best(PARTS, rates_of(), a.budget)
        print(f"{h:.0f} h a year, spent {s}: {got}")
    else:
        main()
