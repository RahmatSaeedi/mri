"""Chapter 69: from a noisy reading to a date, an alarm limit, and a cause that was tested.

    python companion/ch69/signs.py                                    # all outputs, curves, handover
    python companion/ch69/signs.py --limit 30 20.4 22.1 22.9 24.0 25.3   # your own weekly readings
"""
import argparse
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, ".."))
from bookdata import publish, read, write_csv, write_output  # noqa: E402

# ---- story: how the contact layer of the supply module wears (invented) --------------------------
START, STEP = 20.0, 32.0            # K: rise of a new module in the morning test; growth feeds itself
FAST, SLOW = 1.08, 0.04             # K a week: output off between scans, output kept on
NOISE = 0.5                         # K, scatter of one morning reading
LIMIT = 30.0                        # K, action limit of the group
ENDS = (35.2, 36.6, 35.9)           # K, true rise at the three failures
BEFORE = 62.0                       # weeks with the old version
SEED = 69
TEST_POWER, IDLE_POWER, CONTACT = 40.0, 28.0, 0.5       # W, W, K/W
TAU = 2.0                           # min, time constant of a sound module
DAYS = (0, 1, 2, 3, 4)              # working days of a week


def grow(rise, weeks, pace):
    """True rise after some weeks: d(rise)/dt = pace (1 + (rise - START)/STEP)."""
    return START + STEP * ((1 + (rise - START) / STEP) * math.exp(pace * weeks / STEP) - 1)


def weeks_to(rise, end, pace):
    return STEP / pace * math.log((1 + (end - START) / STEP) / (1 + (rise - START) / STEP))


def line(x, y):
    """Least squares: mean of x, mean of y, slope, sum of squares of x."""
    n = len(x)
    mx, my = sum(x) / n, sum(y) / n
    sxx = sum((a - mx) ** 2 for a in x)
    slope = sum((a - mx) * (b - my) for a, b in zip(x, y)) / sxx
    return mx, my, slope, sxx


def date(x, y, limit, sigma, k=2.0):
    """Crossing of the limit: middle, early end, late end of the band."""
    n, (mx, my, slope, sxx) = len(x), line(x, y)

    def height(t, side):
        spread = sigma * math.sqrt(1 / n + (t - mx) ** 2 / sxx)
        return my + slope * (t - mx) + side * k * spread

    out = [mx + (limit - my) / slope]
    for side in (+1, -1):
        t = x[-1]
        while height(t, side) < limit and t < 400:
            t += 0.005
        out.append(t)
    return out


def tail(z):
    """Probability that a Gaussian value lies more than z standard deviations above its mean."""
    return 0.5 * math.erfc(z / math.sqrt(2))


def trade(limit, shift=3.0, bad=10, good=990, visit=2.0, missed=48.0):
    """1000 machine-weeks: true alarms, false alarms, missed ones and the hours they cost."""
    found, false = bad * tail(limit - shift), good * tail(limit)
    return found, false, bad - found, false * visit + (bad - found) * missed


def right_share(base, seen, false):
    return base * seen / (base * seen + (1 - base) * false)


def week_means(rng, rise, weeks, pace):
    """Mean of five mornings for each week; time counted from the start of the module."""
    out = []
    for w in range(weeks):
        out.append(np.mean([grow(rise, w + d / 7, pace) + rng.normal(0, NOISE) for d in DAYS]))
    return out


PLAN = (("new", "off"), ("old", "on"), ("old", "off"), ("new", "on"))        # software, oven


def experiment(rng, rise=START, weeks=2, plan=PLAN):
    """Slope of the morning reading in each period, K a week, on one module that keeps its wear."""
    rows, points, t0 = [], [], 0.0
    for soft, oven in plan:
        pace = FAST if soft == "new" else SLOW                # the oven changes nothing in the model
        x = [w + d / 7 for w in range(weeks) for d in DAYS]
        y = [grow(rise, t, pace) + rng.normal(0, NOISE) for t in x]
        rows.append((soft, oven, line(x, y)[2]))
        points += [(t0 + a, b) for a, b in zip(x, y)]
        rise, t0 = grow(rise, weeks, pace), t0 + weeks
    return rows, points, rise


def swing(scan, pause, low, tau=TAU, high=TEST_POWER * CONTACT):
    """Steady cycle of scan and pause: highest minus lowest rise, K; low = rise reached in a long pause."""
    a, b = math.exp(-scan / tau), math.exp(-pause / tau)
    return (high - low) * (1 - a) * (1 - b) / (1 - a * b)


def linked(rng, n, rho, sigma=NOISE):
    """Errors of n successive mornings with correlation rho from one to the next."""
    e = [rng.normal(0, sigma)]
    for _ in range(n - 1):
        e.append(rho * e[-1] + rng.normal(0, sigma * math.sqrt(1 - rho * rho)))
    return e


def linked_study(rho, repeats=2000, seed=11):
    """Scatter of an effect, and share of date bands that hold the true date of a straight trend."""
    rng = np.random.default_rng(seed)
    x = [w + d / 7 for w in range(2) for d in DAYS]
    eff, held, xm, sm = [], 0, [i + .5 for i in range(5)], NOISE / math.sqrt(5)
    for _ in range(repeats):
        e = linked(rng, 40, rho)
        eff.append(effects([line(x, e[10 * i:10 * i + 10])[2] for i in range(4)])[0])
        e = linked(rng, 25, rho)
        y = [20 + 1.17 * t + np.mean(e[5 * i:5 * i + 5]) for i, t in enumerate(xm)]
        d = date(xm, y, LIMIT, sm)
        held += d[1] <= 10 / 1.17 <= d[2]
    return float(np.std(eff)), held / repeats


def slope_error(weeks, sigma=NOISE):
    x = [w + d / 7 for w in range(weeks) for d in DAYS]
    return sigma / math.sqrt(line(x, x)[3])


def effects(s):
    return (s[0] + s[3]) / 2 - (s[1] + s[2]) / 2, (s[1] + s[3]) / 2 - (s[0] + s[2]) / 2


def history():
    """Weeks (0 = new version) and true rise of all modules up to today."""
    rise = grow(START, BEFORE, SLOW)
    t, out, falls = 0.0, [], []
    for end in ENDS:
        life = weeks_to(rise, end, FAST)
        out.append((t, rise, life))
        t += life
        falls.append(t)
        rise = START
    out.append((t, START, 5.0))
    return out, falls


def room(week):
    """Afternoon temperature of the room, C; week 0 is the end of autumn."""
    return 23.5 - 4.5 * math.cos(2 * math.pi * (week - 8) / 52)


def main():
    keep = {}

    def k(name, value, unit, note, tag="computed", source="companion/ch69/signs.py"):
        keep[name] = dict(value=value, unit=unit, note=note, tag=tag, source=source, retrieved="2026-12-24")

    rng = np.random.default_rng(SEED)
    hist, falls = history()
    out = [f"rise after {BEFORE:.0f} weeks with the old version: {hist[0][1]:.1f} K"]
    for i, ((t, r, life), f) in enumerate(zip(hist, falls), 1):
        out.append(f"failure {i}: week {f:.1f}, life since version or exchange {life:.1f} weeks, room {room(f):.1f} C, true rise {ENDS[i - 1]}")
    out.append("from the limit to the failure: " + ", ".join(f"{weeks_to(LIMIT, e, FAST):.1f}" for e in ENDS) + " weeks")
    out.append(f"room one year before failure 3: {room(falls[2] - 52):.1f} C; warmest {max(room(w) for w in range(-62, 0)):.1f}")
    on, idle = TEST_POWER * CONTACT, IDLE_POWER * CONTACT
    out.append(f"scan {on:.0f} K, idle {idle:.0f} K: swing old {on - idle:.0f}, new {on:.0f}; mean old {(on + idle) / 2:.0f}, new {on / 2:.0f}")
    out.append(f"life of module 1: {BEFORE + falls[0]:.1f} weeks; from the new version to today {falls[2] + 5:.1f} weeks; mean between failures {falls[2] / 3:.1f}")
    for scan, pause in ((10, 10), (5, 2), (3, 1)):
        a, b = swing(scan, pause, 0), swing(scan, pause, idle)
        out.append(f"scan {scan} min, pause {pause} min: swing new {a:.1f}, old {b:.1f}, ratio {a / b:.2f}")
    out.append(f"ten minutes reach {1 - math.exp(-10 / TAU):.3f} of the steady rise, worn (0.88 K/W) {1 - math.exp(-10 / (TAU * .88 / .5)):.3f}")
    out.append(f"power that gives 35 K with a sound layer: {35 / CONTACT:.0f} W; ratio of the two paces {FAST / SLOW:.0f}, power of the swing {math.log(FAST / SLOW) / math.log(on / (on - idle)):.1f}")
    write_output(__file__, "a_story", out)
    write_csv("ch69-room.csv", ("week", "room"), [(w, room(w)) for w in np.arange(-62, 39, 1.0)])

    # one life of a module: three readings of the same mornings (module 2)
    r2 = np.random.default_rng(SEED + 1)
    rows = []
    for w in range(12):
        for d in DAYS:
            t = w + d / 7
            if t < hist[1][2]:
                rise = grow(START, t, FAST) + r2.normal(0, NOISE)
                air = room(falls[0] + t) - 2 + r2.normal(0, 2.0)
                rows.append((t, 30 + r2.normal(0, .02), rise + air, rise))
    write_csv("ch69-readings.csv", ("week", "volt", "raw", "rise"), rows)
    write_output(__file__, "b_readings", [f"voltage {min(r[1] for r in rows):.2f} to {max(r[1] for r in rows):.2f} V",
                 f"raw first week {np.mean([r[2] for r in rows[:5]]):.1f}, last {np.mean([r[2] for r in rows[-5:]]):.1f}",
                 f"rise first week {np.mean([r[3] for r in rows[:5]]):.1f}, last {np.mean([r[3] for r in rows[-5:]]):.1f}"])

    # limits
    out = [f"3 sigma, one reading: {tail(3):.5f}; 40 readings, 250 mornings: {10000 * tail(3):.1f} a year; 4 sigma {10000 * tail(4):.2f}"]
    for name, s in (("one reading", NOISE), ("mean of five", NOISE / math.sqrt(5))):
        out.append(f"{name}: scatter {s:.3f} K, limit {START + 3 * s:.2f} K, sees a rise of 1 K with {tail(3 - 1 / s):.3f}")
    for z in (0, 1, 1.5, 2, 2.5, 3, 4):
        a = trade(z)
        out.append(f"limit {z}: true {a[0]:.1f} false {a[1]:.1f} missed {a[2]:.1f} hours {a[3]:.0f}; right {100 * a[0] / (a[0] + a[1]):.0f} %")
    for visit in (0.5, 2, 8):
        zs = np.arange(0, 6, .01)
        out.append(f"   check of {visit} h: best limit {zs[np.argmin([trade(z, visit=visit)[3] for z in zs])]:.1f}")
    out.append(f"count: 10 of 1000, 90 % found, 2 % false: {9 / (9 + 19.8):.2f}")
    out.append(f"1000 weeks are {1000 / 52:.0f} years: {28.8 / (1000 / 52):.1f} alarms a year, a true one every {1000 / 9:.0f} weeks")
    out.append(f"coils 2022-23: false {1 / 888:.4f} of sound examinations; right 4 of 5")
    for base in (.022, 4 / 892):
        out.append(f"learned model, 84.17 % and 1.33 %, share {base:.4f}: right {right_share(base, .8417, .0133):.2f}")
    write_output(__file__, "c_limits", out)
    write_csv("ch69-gauss.csv", ("z", "sound", "worn"), [(z, math.exp(-z * z / 2), math.exp(-(z - 3) ** 2 / 2)) for z in np.arange(-3.5, 7.01, .05)])

    # date
    x = [w + 2 / 7 for w in range(12)]                      # middle of the five mornings
    x = [round(a - 2 / 7 + .5, 1) for a in x]               # printed as 0.5, 1.5, ...
    y = [round(float(v), 1) for v in week_means(rng, START, 8, FAST)]
    s = NOISE / math.sqrt(5)
    out = [f"weekly means {y}, scatter of a mean {s:.3f}"]
    mx, my, b, sxx = line(x[:5], y[:5])
    out.append(f"five weeks: mean {my:.2f}, slope {b:.3f}, sxx {sxx:.0f}, slope error {s / math.sqrt(sxx):.3f}")
    out += [f"   {a:4} {c:5} {a - mx:5.1f} {c - my:6.2f} {(a - mx) * (c - my):6.2f} {(a - mx) ** 2:4.0f}  line {my + b * (a - mx):.2f}" for a, c in zip(x[:5], y[:5])]
    for n in range(3, 8):
        d = date(x[:n], y[:n], LIMIT, s)
        out.append(f"after {n} weeks: {d[0]:.1f} ({d[1]:.1f} to {d[2]:.1f})")
    d5 = date(x[:5], y[:5], LIMIT, s)
    truth = weeks_to(START, LIMIT, FAST)
    out.append(f"model reaches the limit at {truth:.2f} weeks, failure near {weeks_to(START, 35.9, FAST):.1f}")
    # the same rule on the lives that are over: how late is the line?
    late = []
    r3 = np.random.default_rng(SEED + 3)
    past = []
    for i in (1, 2):
        yy = [round(float(v), 1) for v in week_means(r3, START, 11, FAST)]
        past.append(yy)
        d = date(x[:5], yy[:5], LIMIT, s)
        real = next(j for j in range(11) if yy[j] >= LIMIT)
        real = x[real - 1] + (LIMIT - yy[real - 1]) / (yy[real] - yy[real - 1])
        late.append(d[0] - real)
        out.append(f"past module {i + 1}: {yy}; line says {d[0]:.1f}, reached {real:.1f}, late by {d[0] - real:.1f}")
    clean = [grow(START, a, FAST) for a in x[:5]]
    out.append(f"without noise the line is late by {date(x[:5], clean, LIMIT, s)[0] - truth:.2f} weeks")
    inside = np.mean([(lambda q: q[1] <= truth <= q[2])(date(x[:5], [c + e for c, e in zip(clean, r3.normal(0, s, 5))], LIMIT, s)) for _ in range(1000)])
    out.append(f"share of 1000 bands that hold the true date: {inside:.2f}")
    order = d5[1] - max(late)
    wait = (read("ch67", "part_waits")["visit"] + read("ch67", "part_waits")["factory"]) / 168
    out.append(f"early end {d5[1]:.2f} - late {max(late):.2f} = {order:.2f}; wait {wait:.2f} weeks; order before {order - wait:.2f}")
    write_output(__file__, "d_date", out)
    curve = []
    for t in np.arange(0, 11.01, .1):
        half = 2 * s * math.sqrt(1 / 5 + (t - mx) ** 2 / sxx)
        curve.append((t, my + b * (t - mx), my + b * (t - mx) + half, my + b * (t - mx) - half, grow(START, t, FAST)))
    write_csv("ch69-band.csv", ("week", "mid", "high", "low", "true"), curve)
    write_csv("ch69-means.csv", ("week", "rise"), list(zip(x[:5], y[:5])))
    k("sign_line_weeks", [round(v, 1) for v in d5], "week", "story: date of the action limit from five weekly means, middle, early and late end (2 standard uncertainties)")

    # rivals
    out = [f"40 columns, chance .3 each before a failure: {40 * .3 ** 3:.2f} agree with all three; ten failures {40 * .3 ** 10:.5f}",
           f"three failures in one given pair of hours of eight: {(2 / 8) ** 3:.4f}; any of four pairs {4 * (2 / 8) ** 3:.4f}",
           f"Arrhenius 0.7 eV, 47 to 40 C: life longer by {math.exp(.7 / 8.617e-5 * (1 / 313.15 - 1 / 320.15)):.2f}"]
    write_output(__file__, "e_rivals", out)

    # experiment
    ex = np.random.default_rng(SEED + 5)
    rows, points, rise = experiment(ex)
    sl = [round(r[2], 2) for r in rows]
    soft, oven = effects(sl)
    e = slope_error(2)
    out = [f"{r[0]:4} oven {r[1]:4} slope {v:5.2f} K a week" for r, v in zip(rows, sl)]
    out.append(f"error of one slope {e:.2f}, of an effect {e:.2f}; software {soft:.2f}, oven {oven:.2f}; {soft / e:.1f} errors")
    out.append(f"sum of squares of one period {line([w + d / 7 for w in range(2) for d in DAYS], [0] * 10)[3]:.2f} week^2")
    for rho in (0, .5):
        a, h = linked_study(rho)
        out.append(f"correlation {rho} of successive mornings: error of an effect {a:.2f}, bands that hold the date {h:.2f}")
    out.append(f"rise at the end {rise:.1f} K")
    rng2 = np.random.default_rng(7)
    many = np.array([effects([r[2] for r in experiment(rng2)[0]]) for _ in range(2000)])
    out.append(f"2000 repeats: software {many[:, 0].mean():.2f} +- {many[:, 0].std():.2f}, oven {many[:, 1].mean():.2f} +- {many[:, 1].std():.2f}")
    xs = [w + d / 7 for w in range(2) for d in DAYS]
    yy = [grow(rise, t, SLOW) + ex.normal(0, NOISE) for t in xs]
    only = line(xs, yy)[2]
    out.append(f"new version, only the setting changed back: {only:.2f} +- {e:.2f}")
    r5 = grow(rise, 2, SLOW)
    x4 = [w + d / 7 for w in range(4) for d in DAYS]
    y4 = [grow(r5, t, SLOW) + ex.normal(0, NOISE) for t in x4]
    after = line(x4, y4)[2]
    out.append(f"after the correction, four weeks: {after:.2f} +- {slope_error(4):.2f}")
    out.append(f"upper end of this slope, oven on: {after + 2 * slope_error(4):.2f}; from 25 K to the limit {5 / (after + 2 * slope_error(4)):.1f} weeks")
    out.append(f"slope 1.17 +- .07 before: fall {1.17 - after:.2f} +- {math.hypot(.07, slope_error(4)):.2f}, {(1.17 - after) / math.hypot(.07, slope_error(4)):.1f} errors")
    k("oven_upper_limit", {"experiment": round(oven + 2 * e, 1), "four weeks, old setting, oven on": round(after + 2 * slope_error(4), 1)}, "K/week",
      "story: largest effect of the oven that is not excluded, two standard uncertainties; says nothing of oven together with the new setting")
    drift = [.0, .1, .2, .3]
    out.append(f"slow drift of slope 0, .1, .2, .3 gives false effects {effects(drift)[0]:.2f} and {effects(drift)[1]:.2f}")
    write_output(__file__, "f_experiment", out)
    write_csv("ch69-experiment.csv", ("week", "rise"), points)
    fits = []
    for i in range(4):
        px = [p[0] for p in points[10 * i:10 * i + 10]]
        a, c, m, _ = line(px, [p[1] for p in points[10 * i:10 * i + 10]])
        write_csv(f"ch69-fit{i + 1}.csv", ("week", "rise"), [(t, c + m * (t - a)) for t in (px[0], px[-1])])
        fits.append(m)
    k("cause_effects", {"software": round(soft, 2), "oven": round(oven, 2), "uncertainty": round(e, 2)}, "K/week",
      "story, simulated: change of the slope of the morning reading, four periods of two weeks")

    # evidence that it does not come back
    out = [f"mean 12 weeks, constant rate, {t} weeks quiet: {math.exp(-t / 12):.3f}" for t in (12, 24, 36)]
    for w in (1, 2, 3, 4, 6):
        out.append(f"slope from {w} weeks: +- {slope_error(w):.2f} K a week")
    write_output(__file__, "g_evidence", out)
    write_csv("ch69-quiet.csv", ("week", "chance"), [(t, 100 * math.exp(-t / 12)) for t in np.arange(0, 48.1, .5)])

    # whole record
    r4 = np.random.default_rng(SEED + 9)
    rec, t = [], 0.0
    for j, (t0, r0, life) in enumerate(hist):
        for w in np.arange(0, (6 if j == 3 else life), 1.0):
            rec.append((t0 + w, grow(r0, w, FAST) + r4.normal(0, s)))
        rec.append((float("nan"),) * 2)
    t0 = hist[3][0] + 6
    r = START
    write_csv("ch69-old.csv", ("week", "rise"), [(w, grow(START, w + 62, SLOW) + r4.normal(0, s)) for w in np.arange(-20, 0, 1.0)])
    late_rec = []
    for i, w in enumerate(np.arange(0, 22, 1.0)):
        late_rec.append((t0 + w, r + r4.normal(0, s)))
        r = grow(r, 1, FAST if w in (0, 1, 6, 7) else SLOW)
    parts, cur = [], []
    for p in rec:
        if math.isnan(p[0]):
            parts.append(cur)
            cur = []
        else:
            cur.append(p)
    for i, p in enumerate(parts):
        write_csv(f"ch69-life{i + 1}.csv", ("week", "rise"), p)
    write_csv("ch69-life5.csv", ("week", "rise"), late_rec)

    # examples and exercises
    out = []
    fx, fy = [1, 2, 3, 4, 5], [55.0, 54.4, 53.1, 52.6, 51.4]
    a, c, m, q = line(fx, fy)
    out.append(f"flow: mean {c:.2f}, slope {m:.2f}, 48 reached at {a + (48 - c) / m:.1f}; line error at that week {.3 * math.sqrt(1 / 5 + ((a + (48 - c) / m) - a) ** 2 / q):.2f}, date error {.3 * math.sqrt(1 / 5 + ((a + (48 - c) / m) - a) ** 2 / q) / abs(m):.1f}")
    a, c, m, q = line([1, 2, 3, 4], [10, 13, 14, 17])
    out.append(f"exercise line: mean {c}, slope {m:.2f}, 28 at {a + (28 - c) / m:.1f}")
    out.append(f"coil screen: 892 examinations, 4 bad, all found, 2 % false: {.02 * 888:.0f} false, right {4 / (4 + .02 * 888):.2f}")
    out.append(f"telemetry, 32 readings: 20 bytes each second {32 * 20 * 30 * 86400 / 1e9:.2f} GB in 30 days; 60 bytes each minute {32 * 60 * 30 * 1440 / 1e6:.0f} MB")
    out.append(f"peak 10 units, 2 s in 5 min: mean rises by {10 * 2 / 300:.3f}")
    out.append(f"reflected: 160 of 4000 W and 40 of 800 W: {160 / 4000:.3f}, {40 / 800:.3f}")
    out.append(f"twins: each scatter 1, correlation .9: difference has {math.sqrt(2 * (1 - .9)):.2f}; +1 and -1 is {2 / math.sqrt(.2):.1f} of it")
    out.append(f"exercise effects {effects([.9, .8, .1, 1.7])}")
    write_output(__file__, "x_examples", out)

    k("sign_reading", {"start": START, "action limit": LIMIT, "at failure": list(ENDS)}, "K",
      "story: rise of the supply module above the intake air after ten minutes at 40 W; bench machine, invented", "assumed")
    k("module_time_constant", TAU, "min", "story: supply module, case against air; swing 20 K needs pauses of several minutes", "assumed")
    k("sign_noise", NOISE, "K", "story: scatter of one morning reading", "assumed")
    k("failures_story", [round(f, 1) for f in falls], "week", "weeks after the new software version; bench supply module, invented record")
    k("cause_story", "output switched off between two scans by the new version: shown; by way of the temperature swing, 20 K instead of 6 K: likely", "",
      "answer of the chapter; the burnt transistor is a result, the oven runs beside it", "assumed")
    k("alarm_share_right", round(right_share(.01, .9, .02), 2), "", "1 % of the weeks with a failure near, 90 % found, 2 % false")
    k("coil_screen_published", {"examinations": 892, "flags": 5, "confirmed": 4}, "", "one hospital, six scanners, one year; quick scan in each whole-body examination",
      "document", "refs.bib: keaveney2024coilqc")
    k("quiet_weeks_5_percent", round(-12 * math.log(.05)), "week", "without failure, if failures came at random with mean 12 weeks, before chance falls to 5 %")
    publish("ch69", keep)


if __name__ == "__main__":
    if len(sys.argv) > 1:
        q = argparse.ArgumentParser()
        q.add_argument("readings", type=float, nargs="+")
        q.add_argument("--limit", type=float, default=LIMIT)
        q.add_argument("--scatter", type=float, default=NOISE / math.sqrt(5))
        a = q.parse_args()
        weeks = [i + .5 for i in range(len(a.readings))]
        if line(weeks, a.readings)[2] <= 0:
            print("the readings do not rise: no date")
        else:
            print("limit reached after %.1f weeks, between %.1f and %.1f if the trend stays a line"
                  % tuple(date(weeks, a.readings, a.limit, a.scatter)))
    else:
        main()
