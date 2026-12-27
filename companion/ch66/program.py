"""Chapter 66: networks of tasks in an emergency drill, and what a drill proves.

    python companion/ch66/program.py                       # outputs, curves, handover (about 20 s)
    python companion/ch66/program.py --plan new --set trolley=8 --set table=25

All times are assumptions of the story. A calculation for learning, no emergency plan.
"""
import argparse
import math
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np  # noqa: E402

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bookdata import publish, read, write_csv, write_output  # noqa: E402

# task: (seconds, tasks that must have ended, who). Two tasks of one person never overlap:
# the earlier one stands among the predecessors of the later one.
OLD = {
    "call":     (5, (), "N"),
    "check":    (8, ("call",), "N"),
    "table":    (15, ("check",), "N"),
    "phone":    (20, ("call",), "C"),
    "travel":   (75, ("phone",), "T"),
    "meet":     (10, ("travel",), "CT"),
    "trolley":  (25, ("meet",), "C"),
    "bag":      (30, ("call",), "S"),
    "transfer": (12, ("table", "trolley"), "NC"),
    "out":      (10, ("transfer",), "NC"),
    "connect":  (15, ("out", "bag"), "S"),
}
NEW = {
    "call":     (5, (), "N"),
    "check":    (8, ("call",), "N"),
    "table":    (15, ("check",), "N"),
    "trolley":  (25, ("call",), "C"),
    "phone":    (20, ("call",), "S"),
    "bag":      (30, ("phone",), "S"),
    "travel":   (75, ("phone",), "T"),
    "transfer": (12, ("table", "trolley"), "NC"),
    "out":      (10, ("transfer",), "NC"),
    "lock":     (5, ("out",), "N"),
    "connect":  (15, ("out", "bag"), "S"),
}
PHONE_FIRST = NEW | {"trolley": (25, ("phone",), "C"), "phone": (20, ("call",), "C"), "bag": (30, ("call",), "S")}
# night: two people. Outside, N presses the chest without a break; C locks, then fetches and connects the defibrillator
NIGHT = {k: v for k, v in PHONE_FIRST.items()} | {"lock": (5, ("out",), "C"), "bag": (30, ("lock",), "C"), "connect": (15, ("bag",), "C")}


# [start: network]
def schedule(plan, **seconds):
    """Earliest start and end of every task: a task starts when the last of
    its predecessors has ended. `seconds` replaces single durations."""
    times = {}

    def end(name):
        if name not in times:
            duration, before, _ = plan[name]
            start = max((end(b) for b in before), default=0.0)
            times[name] = (start, start + seconds.get(name, duration))
        return times[name][1]

    for name in plan:
        end(name)
    return times


def chain(plan, goal, **seconds):
    """The longest chain to `goal`: go back to the predecessor that ended last."""
    times, path = schedule(plan, **seconds), [goal]
    while plan[path[0]][1]:
        path.insert(0, max(plan[path[0]][1], key=lambda b: times[b][1]))
    return path


def slack(plan, goal, **seconds):
    """How much longer each task may take before `goal` ends later."""
    times = schedule(plan, **seconds)
    latest = {goal: times[goal][1]}
    for name in sorted(plan, key=lambda n: -times[n][1]):       # from the end backwards
        for b in plan[name][1]:
            if name in latest:
                latest[b] = min(latest.get(b, math.inf), latest[name] - (times[name][1] - times[name][0]))
    return {n: latest[n] - times[n][1] for n in latest}
# [end: network]


def ends(plan, **s):
    t = schedule(plan, **s)
    return {k: v[1] for k, v in t.items()}


SPREADS = {"0.7 / 1 / 1.8": lambda g, n: g.triangular(.7, 1, 1.8, n), "0.7 / 1 / 1.3": lambda g, n: g.triangular(.7, 1, 1.3, n),
           "0.8 / 1 / 2.5": lambda g, n: g.triangular(.8, 1, 2.5, n), "lognormal 0.3": lambda g, n: g.lognormal(0, .3, n),
           "lognormal 0.5": lambda g, n: g.lognormal(0, .5, n)}


def random_times(plan, factor=SPREADS["0.7 / 1 / 1.8"], runs=100_000, seed=66, common=False, **seconds):
    """Every duration multiplied by its own random factor; `common`: one factor for all tasks."""
    rng = np.random.default_rng(seed)
    one = factor(rng, runs) if common else None
    return schedule_arrays(plan, {n: seconds.get(n, plan[n][0]) * (one if common else factor(rng, runs)) for n in plan})


def schedule_arrays(plan, duration):
    done = {}

    def end(name):
        if name not in done:
            before = [end(b) for b in plan[name][1]]
            done[name] = duration[name] + (np.maximum.reduce(before) if before else 0.0)
        return done[name]

    for name in plan:
        end(name)
    return done


def threshold(ratio):
    """Press when the probability of real danger is larger than this;
    `ratio` = damage of not pressing when needed / damage of pressing in vain."""
    return 1 / (1 + ratio)


def upper(n, k=0, level=0.95):
    """Largest probability of failure that n drills with k failures leave open (one-sided, exact)."""
    def seen(p):
        return sum(math.comb(n, i) * p**i * (1 - p) ** (n - i) for i in range(k + 1))
    a, b = 0.0, 1.0
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if seen(m) > 1 - level else (a, m)
    return a


OPTIONS = {"alarm": dict(phone=3), "near": dict(trolley=8), "fixed": dict(bag=3)}


def night(choice):
    """End times for the chosen options of the studio."""
    if "third" in choice:
        plan = NEW
        return ends(plan, **{k: v for c in choice if c != "third" for k, v in OPTIONS[c].items()})
    return ends(NIGHT, **{k: v for c in choice for k, v in OPTIONS[c].items()})


# companion/ch26/expected/g_forces.txt, "building from the end", ring at -154 mm:
# extra gap (mm) -> attraction (N); negative = pushed away
PULL = {0: 87, 5: 44, 10: 19, 20: -6, 50: -17}


def screw(force, pitch=1.25e-3, efficiency=0.2):
    """Torque on a screw that pulls with `force`."""
    return force * pitch / (2 * math.pi * efficiency)


def field_after_button():
    """Central field after the emergency button, from the program of chapter 24."""
    sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "ch24"))
    import quench as Q24
    g = Q24.Q.book_magnet()
    with np.errstate(divide="ignore"):
        r = Q24.Q.run(Q24.Q.Case(start=None, fire_at=0.0), g)
    return np.asarray(r["t"]), np.array([g.field_centre(i) for i in r["i"]])


ORDER = ("call", "check", "table", "phone", "travel", "meet", "trolley", "bag", "transfer", "out", "lock", "connect")


def main():
    save = lambda n, lines: write_output(__file__, n, lines)  # noqa: E731
    rec = lambda v, u, n: dict(value=v, unit=u, note=n, tag="computed", source="companion/ch66/program.py", retrieved="2026-12-24")  # noqa: E731

    lines = []
    for label, plan in (("old", OLD), ("new", NEW), ("phone first", PHONE_FIRST), ("night", NIGHT)):
        t = schedule(plan)
        lines.append(f"{label}: " + ", ".join(f"{k} {t[k][0]:.0f}-{t[k][1]:.0f}" for k in ORDER if k in t))
        lines.append("  chain " + " > ".join(chain(plan, "out")) + f"; to connect: {' > '.join(chain(plan, 'connect'))}")
        lines.append("  slack " + ", ".join(f"{k} {v:.0f}" for k, v in slack(plan, "out").items()))
    save("c_network", lines)
    old, new = ends(OLD), ends(NEW)

    single = [("table", 5), ("trolley", 5), ("travel", 45), ("phone", 3), ("check", 3), ("transfer", 7)]
    lines = []
    for name, value in single:
        lines.append(f"{name} {OLD[name][0]} -> {value}: old {ends(OLD, **{name: value})['out']:.0f}"
                     + (f", new {ends(NEW, **{name: value})['out']:.0f}" if name in NEW else ""))
    lines.append(f"trolley 8 in the new plan: {ends(NEW, trolley=8)['out']:.0f}")
    lines.append(f"team 200 s: old {ends(OLD, travel=200)['out']:.0f}, new {ends(NEW, travel=200)['out']:.0f}")
    lines.append(f"sum of all durations old {sum(v[0] for v in OLD.values())}")
    save("d_single", lines)

    lines = []
    for label, plan in (("old", OLD), ("new", NEW)):
        d = random_times(plan)
        q = np.percentile(d["out"], (5, 50, 95))
        lines.append(f"{label}: out 5/50/95 % {q[0]:.0f} {q[1]:.0f} {q[2]:.0f}; up to 60 s {100*np.mean(d['out'] <= 60):.0f} %; table later than trolley {100*np.mean(d['table'] > d['trolley']):.0f} %")
        if "lock" in d:
            lines.append(f"  team before the lock {100*np.mean(d['travel'] < d['lock']):.2f} %; connected 5/50/95 % " + " ".join(f"{x:.0f}" for x in np.percentile(d["connect"], (5, 50, 95))))
            share = float(np.mean(d["out"] <= 60))
    d = random_times(NEW, trolley=8)
    lines.append(f"new, trolley 8 s: median {np.median(d['out']):.0f}, up to 60 s {100*np.mean(d['out'] <= 60):.0f} %")
    for name, f in list(SPREADS.items()) + [("one common factor", None)]:
        a, b = (random_times(pl, f or SPREADS["0.7 / 1 / 1.8"], common=f is None)["out"] for pl in (OLD, NEW))
        lines.append(f"  factor {name}: old {np.median(a):.0f}, new {np.median(b):.0f} ({np.percentile(b, 5):.0f} to {np.percentile(b, 95):.0f}), ratio {np.median(a)/np.median(b):.2f}, new up to 60 s {100*np.mean(b <= 60):.0f} %")
    a, b = random_times(NIGHT)["out"], random_times(NIGHT, trolley=8, bag=3)["out"]
    lines.append(f"night, nothing: median {np.median(a):.0f}; near+fixed: median {np.median(b):.0f}, later than 72 s {100*np.mean(b > 72):.0f} %")
    slow = {k: v[0] * 1.5 for k, v in NEW.items()}
    lines.append(f"all 1.5 times slower: out {ends(NEW, **slow)['out']:.0f}, lock {ends(NEW, **slow)['lock']:.1f}, team {ends(NEW, **slow)['travel']:.1f}")
    lines.append(f"team already in the corridor, travel 20 s: team {ends(NEW, travel=20)['travel']:.0f}, lock {new['lock']:.0f}")
    save("h_random", lines)

    lines = [f"N {n}: threshold {100*threshold(n):.2f} %" for n in (10, 20, 100, 1000)]
    lines.append("curve: expected damage per unit of a vain press")
    write_csv("ch66-threshold.csv", ("p", "press", "wait"), [(p, 1 - p / 100, 20 * p / 100) for p in np.linspace(0, 12, 25)])
    lines += [f"p {p} %: press {1-p/100:.2f}, wait {20*p/100:.2f} (N = 20)" for p in (1, 5, 10)]
    save("b_threshold", lines)

    lines = [f"seven steps, none missed: memory {0.77**7:.3f}, list {0.94**7:.3f}; missed on average {7*.23:.1f} and {7*.06:.1f}"]
    lines += [f"{n} drills, no failure: below {100*upper(n):.1f} %, three over n {300/n:.0f} %" for n in (1, 3, 14, 30, 59)]
    lines.append(f"14 drills, one failure: below {100*upper(14, 1):.0f} %")
    write_csv("ch66-drills.csv", ("n", "none", "one"), [(n, 100 * upper(n), 100 * upper(n, 1) if n > 1 else 100) for n in range(1, 61)])
    lam = 0.2
    exact = lambda T: 1 - (1 - math.exp(-lam * T)) / (lam * T)  # noqa: E731
    lines += [f"hidden fault 0.2 per year, look every {m} months: {100*lam*m/24:.1f} % (exact {100*exact(m/12):.1f} %)" for m in (1, 3, 12, 36)]
    save("g_drills", lines)

    t, b = field_after_button()
    at = lambda s: float(np.interp(s, t, b))  # noqa: E731
    k = np.arange(0, 24.01, 0.5)
    write_csv("ch66-field.csv", ("t", "b"), [(x, max(at(x), 1e-3)) for x in k])
    nose, low, alarm = (read("ch65", n) for n in ("story_time_18_nose", "story_time_18_nose_down", "story_time_alarm"))
    lines = [f"field after {s:.0f} s: {at(s):.3f} T" for s in (5, low, nose, alarm, read("ch24", "time_to_20mT_button"))]
    lines.append(f"20 mT at {t[np.argmax(b < 0.02)]:.1f} s; nose below 18 % at {nose:.0f} s; {t[np.argmax(b < 0.02)] - nose:.0f} s between")
    lines.append(f"rescue team with own air after 300 s: too late by {300 - nose:.0f} s")
    save("f_two_clocks", lines)

    lines, table = [], {}
    names = ("third", "alarm", "near", "fixed")
    cost = dict(third=2, alarm=1, near=1, fixed=1)
    pairs = [()] + [(a,) for a in names] + [(a, c) for i, a in enumerate(names) for c in names[i + 1:]]
    for c in pairs:
        e = night(c)
        price = sum(cost[x] for x in c)
        table[c] = e
        lines.append(f"{'+'.join(c) or 'nothing'} (cost {price}): out {e['out']:.0f}, lock {e['lock']:.0f}, team {e['travel']:.0f}, connected {e['connect']:.0f}")
    fails = {"third: absent": ends(NIGHT), "third: defibrillator dead, other one 30 s": ends(NEW, bag=60),
             "alarm+near: alarm dead": ends(NIGHT, phone=43, trolley=8), "alarm+near: trolley away": ends(NIGHT, phone=3),
             "alarm+fixed: alarm dead": ends(NIGHT, phone=43, bag=3), "alarm+fixed: defibrillator dead": ends(NIGHT, phone=3),
             "near+fixed: trolley away": ends(NIGHT, bag=3), "near+fixed: defibrillator dead": ends(NIGHT, trolley=8)}
    lines += [f"{k}: out {e['out']:.0f}, team {e['travel']:.0f}, connected {e['connect']:.0f}" for k, e in fails.items()]
    save("s_night", lines)

    big, pull = read("ch26", "bench_magnet_largest_cut_force"), PULL[0]
    lines = [f"finished magnet, worst cut: {big:.0f} N REPULSION = weight of {big/9.81:.0f} kg; ring at -154 mm in place: {pull} N attraction = {pull/9.81:.0f} kg",
             f"screw 1.25 mm, efficiency 0.2: {screw(pull):.3f} N m against {pull} N, {screw(big):.2f} N m against {big:.0f} N; 1 mm pitch: {screw(pull, 1e-3):.3f}",
             f"efficiency 0.1: {screw(pull, efficiency=.1):.2f} and {screw(big, efficiency=.1):.2f} N m"]
    write_csv("ch66-ring.csv", ("gap", "force"), [(g, -f) for g, f in sorted(PULL.items())])
    save("j_bench", lines)

    publish("ch66", {
        "old_out": rec(old["out"], "s", "drill of the story, patient out of the room"),
        "new_out": rec(new["out"], "s", "new plan, same durations"),
        "old_connect": rec(old["connect"], "s", "defibrillator connected, old plan"),
        "new_connect": rec(new["connect"], "s", "defibrillator connected, new plan"),
        "new_lock": rec(new["lock"], "s", "door of the magnet room locked, new plan"),
        "team_arrival": rec(new["travel"], "s", "resuscitation team at the door of zone 3"),
        "phone_first_out": rec(ends(PHONE_FIRST)["out"], "s", "new plan, but the colleague phones first"),
        "share_within_60": rec(round(share, 2), "1", "random durations, new plan"),
        "field_at_18_percent": rec(round(at(nose), 2), "T", "central field when oxygen at the nose is 18 % (chapter 65)"),
        "bench_nut_torque": rec(round(screw(pull), 2), "N m", "nut 1.25 mm, efficiency 0.2, against the largest attraction of a ring, 87 N"),
        "bench_nut_torque_repulsion": rec(round(screw(big), 1), "N m", "same nut, all of the largest repulsion 614 N on one rod")})


if __name__ == "__main__":
    p = argparse.ArgumentParser()
    p.add_argument("--plan", choices=("old", "new", "night"))
    p.add_argument("--set", action="append", default=[], metavar="TASK=SECONDS")
    a = p.parse_args()
    if a.plan:
        plan = dict(old=OLD, new=NEW, night=NIGHT)[a.plan]
        s = {k: float(v) for k, v in (x.split("=") for x in a.set)}
        for n, (x, y) in sorted(schedule(plan, **s).items(), key=lambda q: q[1]):
            print(f"{n:9s} {x:6.0f} {y:6.0f}")
        print("longest chain:", " > ".join(chain(plan, "out", **s)))
    else:
        main()
