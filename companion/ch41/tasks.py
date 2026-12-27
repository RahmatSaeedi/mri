"""Chapter 41: several jobs on one processor, the lock, the buffer, and following the breathing. All simulated or by formula."""
from __future__ import annotations

import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
from bookdata import publish, read, write_csv, write_output  # noqa: E402
from prescan import slice_signal  # noqa: E402
from states import NEXT  # noqa: E402

# name, work (ms), every (ms); in the order of priority
JOBS = [("fill the buffer", 2, 10), ("fetch data", 5, 20), ("draw the picture", 30, 100)]


# [start: response]
def response(jobs, i, limit=1000):
    """Longest time (ms) from the request to the end of job i. jobs: (name, work,
    every), highest priority first; a higher job interrupts at once."""
    work = jobs[i][1]
    r, last = work, 0
    while r != last and r < limit:
        last = r
        r = work + sum(math.ceil(last / every) * c for _, c, every in jobs[:i])
    return r
# [end: response]


def run_jobs(jobs, priority=True, length=100, start=None):
    """Millisecond by millisecond. Returns the time line and the longest response of each job.
    priority False: first come, first served, and nobody is interrupted."""
    start = start or [0] * len(jobs)
    waiting, line, longest = [], [], [0] * len(jobs)
    now = None
    for t in range(length):
        for i, (_, c, every) in enumerate(jobs):
            if t >= start[i] and (t - start[i]) % every == 0:
                waiting.append([i, c, t])
        if waiting:
            if priority:
                now = min(waiting, key=lambda w: (w[0], w[2]))
            elif now not in waiting:
                now = min(waiting, key=lambda w: (w[2], -w[0]))
            now[1] -= 1
            line.append(now[0])
            if now[1] == 0:
                longest[now[0]] = max(longest[now[0]], t + 1 - now[2])
                waiting.remove(now)
                now = None
        else:
            line.append(None)
    return line, longest


def lock_story(inherit, m_work=20):
    """L (low) holds the lock from 0 and needs it for 3 ms; H (high) comes at 1, needs the lock for 1 ms; M (middle) comes at 2, needs no lock."""
    left = {"H": 1, "M": m_work, "L": 3}
    come = {"H": 1, "M": 2, "L": 0}
    rank = {"H": 3, "M": 2, "L": 1}
    line, end = [], {}
    t = 0
    while any(left.values()):
        ready = [j for j in left if left[j] and come[j] <= t]
        blocked = "H" in ready and left["L"] > 0                         # the lock is with L
        level = dict(rank)
        if blocked and inherit:
            level["L"] = rank["H"]
        can = [j for j in ready if not (j == "H" and blocked)]
        j = max(can, key=lambda x: level[x])
        left[j] -= 1
        t += 1
        line.append(j)
        if left[j] == 0:
            end[j] = t
    return line, {j: end[j] - come[j] for j in end}


# ---------------------------------------------------------------- following the breathing
AMP, PERIOD = 27.3, 4.0                                                 # mm end to end [kolar2009diaphragm]; s, assumed
SENSOR, EVERY = 0.5, 0.1                                                 # mm of noise, s between readings (assumed)


def position(t):
    return AMP / 2 * np.sin(2 * math.pi * np.asarray(t) / PERIOD)


def follow(delay, way, rng, noise=SENSOR, every=EVERY, n=4000):
    """Error (mm) of the position used at the instant t: the last reading was taken `delay` before it."""
    t = np.arange(10, 10 + n) * every + rng.uniform(0, PERIOD)
    a = position(t) + rng.normal(0, noise, n)
    use = t + delay
    if way == "last":
        guess = a
    else:                                                                # straight line through the last three readings
        b = (a[2:] - a[:-2]) / (2 * every)
        mean = (a[2:] + a[1:-1] + a[:-2]) / 3
        guess = mean + b * (every + delay)
        use = use[2:]
    return guess - position(use)


def chain(parts):
    return sum(p[1] for p in parts)


def main():
    out = []
    use = sum(c / e for _, c, e in JOBS)
    out.append(f"share of the processor in use: {use:.2f}")
    for i, j in enumerate(JOBS):
        out.append(f"{j[0]:18s} longest response with priorities {response(JOBS, i)} ms, allowed {j[2]}")
    r = 30
    steps = [r]
    for _ in range(6):
        r = 30 + math.ceil(r / 10) * 2 + math.ceil(r / 20) * 5
        steps.append(r)
    out.append("   third job, step by step: " + ", ".join(map(str, steps)))
    line, longest = run_jobs(JOBS)
    out.append(f"played, all asked at 0: longest {longest}")
    out.append("   " + "".join("-" if x is None else "ABC"[x] for x in line))
    worst = [0, 0, 0]
    for a in range(0, 10):
        for b in range(0, 20):
            _, l2 = run_jobs(JOBS, False, 300, [a, b, 0])
            worst = [max(x, y) for x, y in zip(worst, l2)]
    out.append(f"first come, first served, 200 start positions: longest {worst}; by hand for the first job up to 30 + 5 + 2 = 37")
    for inherit in (False, True):
        line, resp = lock_story(inherit)
        out.append(f"lock, inheritance {inherit}: {''.join(line)}   response {resp}")
    for w in (5, 20, 200):
        out.append(f"   middle job of {w} ms: high job waits {lock_story(False, w)[1]['H']} ms without, {lock_story(True, w)[1]['H']} ms with inheritance")
    late = read("ch38", "computer_delay_largest")
    out.append(f"buffer: largest lateness seen {1e3 * late:.1f} ms; a row of the bench has 2193 lines in 9.0 ms, 8192 lines hold {8192 / 2193:.2f} rows = {8192 // 2193 * .5:.1f} s at a row every 0.5 s")
    write_output(__file__, "f_tasks", out)

    v, acc = math.pi * AMP / PERIOD, 2 * math.pi**2 * AMP / PERIOD**2
    out = [f"breathing {AMP} mm end to end in {PERIOD} s: largest speed {v:.1f} mm/s, largest acceleration {acc:.1f} mm/s2"]
    a = [("reading ends", 5), ("transfer", 1), ("calculation", 5), ("operating system, worst", 44), ("table already in the buffer", 50), ("wait for the next row", 6)]
    b = [("reading ends", 5), ("transfer", 1), ("calculation", 5), ("operating system, worst", .16), ("table already in the buffer", 2), ("wait for the next row", 6)]
    for name, c in (("ordinary", a), ("tuned", b)):
        out.append(f"chain {name}: " + " + ".join(f"{x:g}" for _, x in c) + f" = {chain(c):.1f} ms; error at the largest speed {v * chain(c) * 1e-3:.2f} mm")
    d = 5 + 1 + 5 + 50 + 6
    out.append(f"whole computer stands still, the buffer empties meanwhile: {d} ms, {v * d * 1e-3:.2f} mm")
    x = np.linspace(0, PERIOD, 400001)
    rest = AMP * np.cos(math.pi * x / PERIOD) ** 4
    vr = np.abs(np.gradient(rest, x)).max()
    out.append(f"same way with a rest at the end of expiration (cosine to the fourth): {vr:.1f} mm/s, {vr * .111:.2f} mm at 111 ms; 15 mm in 4 s as a sine {math.pi * 15 / 4:.1f} mm/s; 37.5 mm in 3 s {math.pi * 37.5 / 3:.1f} mm/s")
    rng = np.random.default_rng(41)
    rows = []
    for d in (0.0, .02, .05, .08, .111, .15, .2, .3, .4):
        e = {w: follow(d, w, rng) for w in ("last", "line")}
        z = {w: follow(d, w, rng, noise=0.0) for w in ("last", "line")}
        rows.append((1e3 * d, np.std(e["last"]), np.std(e["line"])))
        out.append(f"delay {1e3 * d:4.0f} ms: last reading usual {np.std(e['last']):.2f}, 95 % {np.quantile(abs(e['last']), .95):.2f}, by hand {v * d:.2f}; line usual {np.std(e['line']):.2f}, 95 % "
                   f"{np.quantile(abs(e['line']), .95):.2f}; without noise at most {abs(z['last']).max():.2f} and {abs(z['line']).max():.2f}")
    for s in (0.1, 1.0, 2.0):
        for d in (.02, .111):
            out.append(f"   noise {s} mm, delay {1e3 * d:.0f} ms: last {np.std(follow(d, 'last', rng, noise=s)):.2f}, line {np.std(follow(d, 'line', rng, noise=s)):.2f}")
    # a breath held: the line runs on
    t = np.arange(0, 8, EVERY)
    p = np.where(t < 4, position(t), position(4.0))
    write_csv("ch41-breath.csv", ("d", "last", "line"), rows)
    x = np.linspace(0, 4, 161)
    write_csv("ch41-breath-path.csv", ("t", "true", "late"), [(u, float(position(u)), float(position(u - .111))) for u in x])
    out.append(f"path figure: the late curve differs by up to {max(abs(position(x) - position(x - .111))):.2f} mm")
    write_output(__file__, "g_breath", out)
    for work, block in (((2, 5, 30), 3), ((3, 8, 30), 0)):
        jobs = [(j[0], w, j[2]) for j, w in zip(JOBS, work)]
        jobs2 = [(j[0], w + block, j[2]) for j, w in zip(JOBS, work)]
        print(work, block, [response(jobs, i) for i in range(3)], [response(jobs[:i] + [jobs2[i]], i) for i in range(3)])
    import json
    with open(os.path.join(HERE, "expected", "orders.json"), encoding="utf-8") as f:
        orders = json.load(f)
    rec = lambda v_, u, n, t_="computed": dict(value=v_, unit=u, note=n, tag=t_, source="companion/ch41/tasks.py", retrieved="2026-12-24")      # noqa: E731
    publish("ch41", {
        "calibration_series": rec([2000, 32000, 2000], "", "numbers tried on the bench console: first, last, step; block pulse of 300 us, one each 1.5 s", "assumed"),
        "calibration_number_fit_error": rec(0.008, "", "usual error of the 90 degree number, sine through 16 signals with noise 0.02 of the largest"),
        "calibration_order": rec(["frequency", "shim", "frequency again", "transmitter", "receiver gain", "noise scan"], "", "what is found first; a change of one makes all later ones invalid", "assumed"),
        "control_states": rec(["idle", "calibrating", "ready", "running", "stopping", "fault"], "", "states of the control program", "assumed"),
        "answer_label": rec(["run number", "row number"], "", "stored with every message of the console (answer of a pulse, table ended, outputs off); a message of another run is not used; a new object starts a new run", "assumed"),
        "table_rows_per_image_row": rec(2193, "", "with the end row; bench gradient echo, one pulse number each us, gradient number each 10 us"),
        "dark_image_brightness": rec(0.474, "", "answer of the chapter: 24.5 instead of 90 degrees, gradient echo, TR 0.5 s, T1 0.25 s, centre of the slice"),
        "dark_image_brightness_slice": rec(round(slice_signal(6 / 22) / slice_signal(1), 3), "", "the same for the sum over the whole slice"),
        "control_state_table": rec([list(k) + [v] for k, v in NEXT.items()], "", "state, event, next state; an interlock leads to fault from every state; every other pair changes nothing and is written down", "assumed"),
        "control_orders_searched": rec({k: [v["table"][-1][0], v["table"][-1][1], v["table"][-1][2]] for k, v in orders.items() if isinstance(v, dict)}, "", "greatest length, orders without and orders with a broken rule: program of the scene, only top checked, states with run number on answers only, complete repair; 4 pulses, all ten kinds of events, late, overtaking, lost and doubled messages"),
        "breathing_speed": rec(round(v / 1e3, 4), "m/s", "largest speed of a sine of 27.3 mm end to end in 4 s"),
        "reaction_time_ordinary": rec(0.111, "s", "worst sum with an ordinary computer and a buffer of 50 ms, paper design"),
        "reaction_time_tuned": rec(round(chain(b) / 1e3, 5), "s", "worst sum with a real-time kernel and a buffer of 2 ms, paper design"),
    })


if __name__ == "__main__":
    main()
