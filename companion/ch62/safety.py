"""Chapter 62: two channels, a common part, tests, times and risk.

    python companion/ch62/safety.py                      # all outputs, curves, handover
    python companion/ch62/safety.py --a 5 --b 6 --both 4 --days 500     # your own log
"""
import argparse
import itertools
import math
import os
import sys

import numpy as np
from scipy import stats

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bookdata import publish, read, write_csv, write_output  # noqa: E402

DAYS, DEAD_A, DEAD_B, DEAD_BOTH, STUCK = 500, 5, 6, 4, 2      # the log of the scene
GOAL = 1e-4                  # group's own criterion: both found dead, per morning
SCREEN, SCREEN_STAGGERED = .10, .05        # NUREG/CR-5485, table 3-1, one of two
LIMIT_10S = 40.              # J/kg: twice 2 W/kg during 10 s
MASS = 75.


# [start: tree]
def tree(top, p):
    """Probability of `top`, summed over all states of the basic events."""
    names, total = list(p), 0.0
    for state in itertools.product((False, True), repeat=len(names)):
        s = dict(zip(names, state))
        if top(s):
            total += math.prod(p[n] if s[n] else 1 - p[n] for n in names)
    return total
# [end: tree]


def cut_sets(top, names):
    """Smallest sets of basic events that are enough for the top event."""
    found = []
    for k in range(1, len(names) + 1):
        for c in itertools.combinations(names, k):
            if not any(set(f) <= set(c) for f in found) and top({n: n in c for n in names}):
                found.append(c)
    return found


# [start: draws]
def draws(a, b, c, days, seed=1):
    """Random days. a, b: own failures per day; c: common failures per day.
    Returns: share of mornings with both dead, share of the time with both dead."""
    rng = np.random.default_rng(seed)
    ta, tb, tc = (rng.exponential(1 / r, days) if r else np.full(days, 9.)
                  for r in (a, b, c))
    both_dead_from = np.minimum(np.maximum(ta, tb), tc)
    return np.mean(both_dead_from < 1), np.mean(np.clip(1 - both_dead_from, 0, 1))
# [end: draws]


def hidden_both(a, b, c, T=1.):
    """Time average of 'both dead' for small rates, both tested together every T."""
    return a * b * T**2 / 3 + c * T / 2


def hidden_both_staggered(a, b, c, T=1.):
    """The same with the test of B half an interval after that of A; a test that finds one
    channel dead has the other one checked at once."""
    return 5 / 24 * a * b * T**2 + c * T / 4


def chance_of_overlap(days, a, b, both):
    """Chance of at least `both` common mornings if the mornings of A and B are unrelated."""
    return float(stats.hypergeom.sf(both - 1, days, a, b))


def interval(k, n, conf=.95):
    e = (1 - conf) / 2
    lo = stats.beta.ppf(e, k, n - k + 1) if k else 0.
    return float(lo), float(stats.beta.ppf(1 - e, k + 1, n - k))


def window_watchdog(times, first, last, end):
    """Instant of the stop request; messages must come between `first` and `last` after each other."""
    t = 0.
    for m in times:
        if m - t > last:
            return t + last
        if m - t < first:
            return m
        t = m
    return t + last if end - t > last else None


def exact_hidden_both(a, b, c, T, n=200001):
    """Time average of 'both dead' without the approximation of small rates."""
    t = np.linspace(0, T, n)
    y = 1 - np.exp(-c * t) * (1 - (1 - np.exp(-a * t)) * (1 - np.exp(-b * t)))
    return float(np.mean((y[1:] + y[:-1]) / 2))


# [start: design]
def new_design(p, share, own_revealed, common_revealed):
    """Both dead at the morning test. p: failures of one channel per morning."""
    own = (1 - share) * p * (1 - own_revealed)
    common = share * p * (1 - common_revealed)
    return own**2 + common
# [end: design]


def loop_current(asked_open, fault):
    """Current of a permission loop: True flows. fault: None, 'broken', 'short' or 'welded'."""
    return {None: not asked_open, "broken": False, "short": True, "welded": True}[fault]


def comparison_alarm(asked_open, fault):
    """The comparison speaks when current and wanted state of the contact disagree."""
    return loop_current(asked_open, fault) != (not asked_open)


def main():
    hand = {}

    def keep(name, value, unit, note, tag="computed"):
        hand[name] = dict(value=value, unit=unit, note=note, tag=tag, source="chapter 62, companion/ch62/safety.py", retrieved="2026-12-24")

    pa, pb, pj = DEAD_A / DAYS, DEAD_B / DAYS, DEAD_BOTH / DAYS
    a, b, c = (DEAD_A - DEAD_BOTH) / DAYS, (DEAD_B - DEAD_BOTH) / DAYS, pj
    f = STUCK / DAYS
    lo, hi = interval(DEAD_BOTH, DAYS)
    write_output(__file__, "0_opening", [
        f"A dead {DEAD_A}, B dead {DEAD_B}, both {DEAD_BOTH} of {DAYS} mornings: pA {pa:.3f}, pB {pb:.3f}, product {pa * pb:.2e} = 1 in {1 / (pa * pb):.0f}",
        f"expected common mornings {DAYS * pa * pb:.3f}; seen {DEAD_BOTH}; ratio {pj / (pa * pb):.0f}",
        f"chance of >= {DEAD_BOTH} if unrelated {chance_of_overlap(DAYS, DEAD_A, DEAD_B, DEAD_BOTH):.2e}; of >= 1 {chance_of_overlap(DAYS, DEAD_A, DEAD_B, 1):.3f}",
        f"rough by hand: 5 x (6/500)^4 = {5 * pb**4:.1e}",
        f"both: {100 * pj:.1f} %, 95 % interval {100 * lo:.2f} to {100 * hi:.1f} %; B dead given A dead {DEAD_BOTH / DEAD_A:.2f}, given A alive {(DEAD_B - DEAD_BOTH) / (DAYS - DEAD_A):.4f}"])

    # c, d: trees on the average of a day
    qa, qb, qs = a / 2, b / 2, c / 2
    two = tree(lambda s: s["F"] and s["A"] and s["B"], {"F": f, "A": pa / 2, "B": pb / 2})
    top = lambda s: s["F"] and (s["S"] or s["A"]) and (s["S"] or s["B"])  # noqa: E731
    whole = lambda s: s["F"] and (s["L"] or ((s["S"] or s["A"]) and (s["S"] or s["B"])))  # noqa: E731
    p = {"F": f, "S": qs, "A": qa, "B": qb}
    real = tree(top, p)
    cuts = cut_sets(top, list(p))
    out = [f"stuck pulse {f:.4f} per day; A dead {pa / 2:.4f}, B dead {pb / 2:.4f} of the time; product {pa * pb / 4:.2e}; top {two:.2e} per day = 1 in {1 / two / 365:.0f} years",
           f"with the supply as one event: S {qs:.4f}, own A {qa:.4f}, own B {qb:.4f}; top {real:.2e} per day = 1 in {1 / real / 365:.0f} years; ratio {real / two:.0f}"]
    out += [f"cut set {x}: {math.prod(p[n] for n in x):.2e}" for x in cuts]
    out.append(f"with stop line and gain switch L, no number: {cut_sets(whole, ['F', 'L', 'S', 'A', 'B'])}")
    out += [f"sum of the cut sets {sum(math.prod(p[n] for n in x) for x in cuts):.4e}, all states {real:.4e}",
            f"share of the common part in all failures of A {DEAD_BOTH / DEAD_A:.2f}, of B {DEAD_BOTH / DEAD_B:.2f}, mean {DEAD_BOTH / ((DEAD_A + DEAD_B) / 2):.2f}"]
    q = .01
    rows = []
    for k in range(0, 21):
        s = k / 20
        rows.append((s, 100 * (s * q + ((1 - s) * q)**2) / q))
        if s in (0, .01, .05, .1, .5, 1):
            out.append(f"channel dead 1 %, common share {s:.2f}: both {s * q + ((1 - s) * q)**2:.2e} = 1 in {1 / (s * q + ((1 - s) * q)**2):.0f}")
    s = .01
    out.append(f"channel dead 1 %, common share {s:.2f}: both {s * q + ((1 - s) * q)**2:.2e} = 1 in {1 / (s * q + ((1 - s) * q)**2):.0f}")
    write_output(__file__, "d_common", out)
    grid = np.logspace(-4, 0, 81)
    write_csv("ch62-share.csv", ("share", "one", "both", "product"), [(s, q, s * q + ((1 - s) * q)**2, q * q) for s in grid])

    # e: hidden failures and the interval between tests
    n = 5_000_000
    got = draws(a, b, c, n)
    ind = draws(pa, pb, 0., n, 2)
    out = [f"formula both found dead {c + a * b:.5f}, draws {got[0]:.5f}; both dead share of time {hidden_both(a, b, c):.3e}, draws {got[1]:.3e}",
           f"unrelated channels with the same failures: found {pa * pb:.2e}, draws {ind[0]:.2e}; share of time {hidden_both(pa, pb, 0):.2e}, draws {ind[1]:.2e}",
           f"in {DAYS} days both dead {DAYS * hidden_both(a, b, c):.2f} days; unrelated {DAYS * 24 * 60 * hidden_both(pa, pb, 0):.0f} minutes; product of the averages {DAYS * 1440 * pa * pb / 4:.0f} minutes"]
    for name, T in (("month", 30.), ("week", 7.), ("day", 1.), ("half day", .5), ("hour", 1 / 24), ("minute", 1 / 1440)):
        if T == 30:
            x = exact_hidden_both(a, b, c, T)
            out.append(f"test every month, exact: {x:.3f} of the time, {DAYS * x:.0f} days in {DAYS}")
        out.append(f"test every {name}: both dead {hidden_both(a, b, c, T):.2e} of the time, {DAYS * 24 * hidden_both(a, b, c, T):.3g} hours in {DAYS} days; unrelated part {a * b * T * T / 3:.1e}")
    out.append(f"staggered, each once a day: {hidden_both_staggered(a, b, c):.2e}; together {hidden_both(a, b, c):.2e}")
    write_output(__file__, "e_interval", out)
    t = np.linspace(0, 4, 401)
    write_csv("ch62-saw.csv", ("t", "p"), [(x, 100 * c * (x % 1)) for x in t])

    # f: time to harm against time to act
    eta = read("ch33", "body_share_phantom")
    sar15 = eta * read("ch33", "peak_power_15uT_coil") / MASS
    sarmax = eta * read("ch35", "amplifier_peak_power") * 10**-.1 / MASS
    pulse, dog = read("ch38", "pulse_time_limit"), read("ch38", "watchdog_time")
    hard, soft = read("ch31", "clinical_hard_stop"), read("ch31", "clinical_soft_stop")
    bank = read("ch31", "clinical_amplifier_bank_energy")
    volt, cap = read("ch31", "clinical_amplifier_voltage"), read("ch31", "clinical_amplifier_bank")
    bleed = 5000 * cap * math.log(volt / 50)
    write_output(__file__, "f_time", [
        f"stuck pulse: {sar15:.0f} W/kg reaches {LIMIT_10S:.0f} J/kg in {LIMIT_10S / sar15:.2f} s; whole amplifier {sarmax:.0f} W/kg in {LIMIT_10S / sarmax:.2f} s",
        f"pulse limit {1e3 * pulse:.0f} ms: {sarmax * pulse:.1f} J/kg; watchdog {1e3 * dog:.0f} ms: {sarmax * dog:.0f} J/kg; computer late {1e3 * read('ch38', 'computer_delay_largest'):.0f} ms: {sarmax * read('ch38', 'computer_delay_largest'):.1f} J/kg",
        f"six pulses of the limit length in a row: {6 * sarmax * pulse:.1f} J/kg; pulses needed for 40 J/kg {LIMIT_10S / (sarmax * pulse):.0f}",
        f"trip of the amplifier: test of the maker {1e6 * read('ch35', 'mismatch_trip_time'):.0f} us",
        f"gradient: hard stop {hard[0]:.0f} T/m/s in {1e6 * hard[1]:.0f} us; soft {soft[0]:.1f} T/m/s, time constant {1e3 * soft[1]:.2f} ms",
        f"bank {bank / 1e3:.1f} kJ stays; 5 kohm: {bleed:.0f} s to 50 V",
        f"magnet: {read('ch24', 'time_to_20mT_button')} s to 20 mT, energy {read('ch22', 'clinical_energy') / 1e6:.1f} MJ, gas {1500 * .75:.0f} m3",
        f"window watchdog 0.8 to 2 ms: healthy {window_watchdog(np.arange(1, 50) * 1.0, .8, 2., 49.5)}, stops at 10 ms -> {window_watchdog(np.arange(1, 11) * 1.0, .8, 2., 49.5)}, runs away after 10 ms -> {window_watchdog(list(np.arange(1, 11) * 1.0) + [10.1, 10.2], .8, 2., 49.5):.1f}"])

    # h: one risk with uncertain inputs
    mid = dict(stuck=.1, hidden=.005, person=.5, harm=.1)
    rng = np.random.default_rng(3)
    m = 400000
    factor = {k: (10 if k != "person" else 1) for k in mid}
    x = np.ones(m)
    for k in mid:
        x = x * mid[k] * factor[k]**rng.uniform(-1, 1, m)
    middle = math.prod(mid.values())
    out = [f"middle {middle:.2e} per machine and year = 1 in {1 / middle:.0f}; lowest {middle / 1e3:.1e}, highest {middle * 1e3:.1e}",
           f"draws, even on a logarithmic scale: 5 % {np.quantile(x, .05):.1e}, 95 % {np.quantile(x, .95):.1e}, ratio {np.quantile(x, .95) / np.quantile(x, .05):.0f}, mean {x.mean():.1e} = {x.mean() / middle:.0f} times the middle"]
    for k in ("stuck", "hidden", "harm"):
        out.append(f"only {k} times and over 10: {middle / 10:.1e} to {middle * 10:.1e}")
    out.append(f"1000 machines, 10 years: middle {middle * 1e4:.2f}, 90 % range {np.quantile(x, .05) * 1e4:.4f} to {np.quantile(x, .95) * 1e4:.1f}")
    write_output(__file__, "h_judge", out)

    # i: less energy instead of more supervision; people
    module_c, module_v = read("ch35", "module_storage_capacitance"), read("ch35", "module_supply_voltage")
    store = 12 * .5 * module_c * module_v**2
    to_body = .73 * 10**-.1 * eta / MASS
    from_store = store * to_body
    supply = 1000.
    later = supply * to_body
    need = read("ch33", "average_power_amplifier") / .44
    write_output(__file__, "i_order", [
        f"twelve modules store {store:.0f} J at {module_v:.0f} V: at most {from_store:.1f} J/kg in {MASS:.0f} kg; at full power empty after {from_store / sarmax * 1e3:.0f} ms",
        f"full power: 23951 W x 0.794 (1 dB) x {eta} / {MASS:.0f} kg = {sarmax:.1f} W/kg; supply 1000 W x 0.73 x 0.794 x {eta} / {MASS:.0f} = {later:.2f}",
        f"supply limited to {supply:.0f} W (protocol needs about {need:.0f} W): then {later:.2f} W/kg; {LIMIT_10S:.0f} J/kg after {(LIMIT_10S - from_store) / later:.1f} s instead of {LIMIT_10S / sarmax:.2f} s; ratio {(LIMIT_10S - from_store) / later / (LIMIT_10S / sarmax):.0f}",
        f"bench pulse needs {read('ch33', 'bench_peak_power_20uT'):.2f} W at 20 uT; amplifier 50 W is {50 / read('ch33', 'bench_peak_power_20uT'):.0f} times, 2 W is {2 / read('ch33', 'bench_peak_power_20uT'):.1f} times",
        f"weight 90 typed, 60 true: shown {eta * 140 / 90:.2f}, true {eta * 140 / 60:.2f} W/kg, ratio {90 / 60:.2f}",
        "alarm with 1 % real: chance of at least one real among n ignored: " + ", ".join(f"{n}: {1 - .99**n:.2f}" for n in (1, 10, 50, 100)),
        "the same with 15 % real: " + ", ".join(f"{n}: {1 - .85**n:.2f}" for n in (1, 5, 10))])

    # j: the answer
    p0 = (a + b) / 2
    out = [f"own failures per morning: A {a:.4f}, B {b:.4f}, mean {p0:.4f}; interval of 1 in 500: {100 * interval(1, 500)[0]:.3f} to {100 * interval(1, 500)[1]:.2f} %; of 2: {100 * interval(2, 500)[0]:.3f} to {100 * interval(2, 500)[1]:.2f} %; of 3 in 1000: {100 * interval(3, 1000)[0]:.3f} to {100 * interval(3, 1000)[1]:.2f} %",
           f"unrelated product {a * b:.1e}; goal {GOAL:.0e}; today {pj:.3f} = {pj / GOAL:.0f} times the goal"]
    old = (pa + pb) / 2
    rows = [("today, one supply", pj),
            ("two supplies, old line, nothing shared", pa * pb),
            ("two supplies, old line, share 0.1", new_design(old, SCREEN, 0, 0)),
            ("two supplies and loop, plain product", a * b),
            ("two supplies and loop, share 0.1", new_design(p0, SCREEN, 0, 0)),
            ("the same, own 90 %, common 0 % revealed", new_design(p0, SCREEN, .9, 0)),
            ("the same, own 90 %, common 50 % revealed", new_design(p0, SCREEN, .9, .5)),
            ("the same, own 90 %, common 90 % revealed", new_design(p0, SCREEN, .9, .9)),
            ("the same, three times the failures", new_design(3 * p0, SCREEN, .9, .9)),
            ("90 % of all failures revealed, supply trips included, no loop", new_design(old, SCREEN, .9, .9))]
    out += [f"{n}: {x:.2e} = 1 in {1 / x:.0f}; {x / GOAL:.2f} of the goal" for n, x in rows]
    need_common = 1 - (GOAL - new_design(p0, SCREEN, .9, 1)) / (SCREEN * p0)
    out.append(f"goal reached if more than {100 * need_common:.2f} % of the common failures reveal themselves; exactly two thirds: {new_design(p0, SCREEN, .9, 2 / 3):.5e}")
    out.append(f"largest share without self-revealing: {next(x for x in np.linspace(.05, .01, 4001) if new_design(p0, x, 0, 0) < GOAL):.4f}")
    out += ["contact not asked to open: alarm for short " + str(comparison_alarm(False, "short")) + ", welded " + str(comparison_alarm(False, "welded")) + ", broken " + str(comparison_alarm(False, "broken")),
            "contact asked to open: alarm for short " + str(comparison_alarm(True, "short")) + ", welded " + str(comparison_alarm(True, "welded")) + ", healthy " + str(comparison_alarm(True, None))]
    out += [f"third equal channel, 10 %: {SCREEN * p0 + ((1 - SCREEN) * p0)**3:.1e}",
            f"mornings without a common failure needed for 1e-4 with 95 %: {math.log(.05) / math.log(1 - GOAL):.0f} = {math.log(.05) / math.log(1 - GOAL) / 365:.0f} years; 500 clean mornings show only below {100 * (1 - .05**(1 / 500)):.2f} %"]
    write_output(__file__, "j_answer", out)

    # k: votes
    q, sh, fs = .003, .1, .01
    o = (1 - sh) * q
    write_output(__file__, "k_votes", [
        f"one channel: dead {q:.1e}, needless stop {fs:.1e}",
        f"one of two: dead {sh * q + o * o:.2e}, needless {1 - (1 - fs)**2:.1e}",
        f"two of two: dead {sh * q + 1 - (1 - o)**2:.2e}, needless {fs**2:.1e}",
        f"two of three: dead {sh * q + 3 * o * o * (1 - o) + o**3:.2e}, needless {3 * fs**2 * (1 - fs) + fs**3:.1e}"])

    # x: examples and exercises
    xa, xb, xj, xd = 8, 10, 3, 400
    write_output(__file__, "x_examples", [
        f"example 1: 400 tests, 8, 10, 3 both: product {xa * xb / xd**2:.1e}, expected {xa * xb / xd:.2f}, chance {chance_of_overlap(xd, xa, xb, xj):.1e}, both {xj / xd:.4f}, share {xj / 9:.2f}",
        f"own step: only 1 both: chance {chance_of_overlap(xd, xa, xb, 1):.2f}",
        f"example 2: failure 0.5 per year, test each 90 days: hidden {.5 * 90 / 365 / 2:.3f}; test each 7 days {.5 * 7 / 365 / 2:.4f}; share .1 of two: {.1 * .5 * 90 / 365 / 2 + (.9 * .5 * 90 / 365)**2 / 3:.4f}",
        f"example 3: pump stops, 40 s to limit; sensor 5 s, filter 10 s, relay .1 s, ramp .0123 s: {5 + 10 + .1 + 5 * soft[1]:.2f} s",
        f"exercise tree: or(.01,.02) and or(.01c,.03): {tree(lambda s: (s['C'] or s['A']) and (s['C'] or s['B']), dict(C=.01, A=.02, B=.03)):.5f}; as unrelated {(1 - .99 * .98) * (1 - .99 * .97):.2e}",
        f"exercise oxygen: 2 sensors 2 %/month each, share .1, test monthly both: found {.1 * .02 + (.9 * .02)**2:.2e}, time {.1 * .02 / 2 + (.9 * .02)**2 / 3:.2e}",
        f"exercise 0 of 200: below {100 * (1 - .05**(1 / 200)):.1f} %",
        f"check gap: 100 W/kg, 10 J/kg allowed by the group: {10 / 100:.2f} s"])

    keep("joint_failure_seen", pj, "per morning", "both channels of the bench stop chain found dead; log of the story", "assumed")
    keep("joint_failure_product", pa * pb, "per morning", "what the product of two separate rates promised")
    keep("joint_failure_goal", GOAL, "per morning", "group's own criterion for the bench machine; no value of a standard, nothing about people", "assumed")
    keep("common_share_screening", [SCREEN, SCREEN_STAGGERED], "", "share of the failures of one channel that takes both, one of two; tested together, tested in turn; screening values of NUREG/CR-5485; do not combine 0.05 with the halved exposure of staggered tests", "document")
    keep("bench_joint_after_change", float(f"{new_design(p0, SCREEN, .9, .9):.2g}"), "per morning", "two supplies, permission loops, short opening tests; common share 0.1 and 90 % of own and of common failures revealed at once, all assumed")
    keep("bench_joint_common_not_revealed", float(f"{new_design(p0, SCREEN, .9, 0):.2g}"), "per morning", "the same if no common failure reveals itself: goal missed three times")
    keep("common_revealed_needed", round(need_common, 3), "", "share of the common failures that must reveal themselves before the goal is reached, in this model")
    keep("hidden_time_rule", ["one: rate T / 2", "both unrelated: rate_a rate_b T^2 / 3", "common: rate_c T / 2"], "", "small rates, perfect test every T, both tested together")
    keep("safe_directions", {"rf": "gain off at once", "gradient": "current down along a limited ramp", "magnet": "no automatic quench; people out, button only for danger to life", "ventilation": "stays on"}, "", "table of the chapter; chapters 63 to 66 continue", "assumed")
    keep("restart_rule", "no restart by itself: cause found, then reset by the person in charge, then a test of both channels", "", "chapters 64 to 66 continue", "assumed")
    keep("stuck_pulse_body", [round(LIMIT_10S / sarmax, 2), round(LIMIT_10S / sar15, 2)], "s", "time to 40 J/kg, whole body mean, 3 T paper design; no permitted time, local heating may be faster")
    keep("limited_supply_time", round((LIMIT_10S - from_store) / later, 1), "s", "the same with a supply of 1 kW and the stored energy of the modules, all of it turned into RF at 73 %")
    keep("bench_cut_sets", [["stuck pulse", "stop line or gain switch"], ["stuck pulse", "common supply"], ["stuck pulse", "own failure power channel", "own failure time channel"]], "", "first design of the bench machine; the log gives no probability for the stop line")
    publish("ch62", hand)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        q = argparse.ArgumentParser()
        for k, d in (("a", 5), ("b", 6), ("both", 4), ("days", 500)):
            q.add_argument("--" + k, type=int, default=d)
        v = q.parse_args()
        lo, hi = interval(v.both, v.days)
        print(f"product {v.a * v.b / v.days**2:.2e}, seen {v.both / v.days:.2e} (95 % interval {lo:.1e} to {hi:.1e})")
        print(f"chance of so many common days if unrelated {chance_of_overlap(v.days, v.a, v.b, v.both):.1e}")
    else:
        main()
