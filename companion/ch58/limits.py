"""Lessons of chapter 58: error budget, good and faulty coils, conditions of the magnet, RF and timing tests, waiting.

    python companion/ch58/limits.py
"""
import math
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bookdata import constant, read, write_csv, write_output  # noqa: E402
from ch29 import coils  # noqa: E402
from ch29.design import biot_savart  # noqa: E402

G = read("ch20", "bench_readout_gradient")
HALF = 0.080
SPAN = 2 * HALF
FIELD = 0.050                                                # T, nominal field for ppm
LIMITS = {"magnet": 1.5, "gradient": 1.6, "shape": 0.5, "reading": 0.4}      # mm


def phi(z):
    return 0.5 * math.erfc(-z / math.sqrt(2))


# ---- from the image to the part, and the budget
def shift(field_error):
    """Displacement in metres of a point whose field is wrong by field_error tesla."""
    return field_error / G


# [start: budget]
def signed_sum(limits):
    return sum(limits)


def root_of_squares(limits):
    return math.sqrt(sum(a * a for a in limits))


def share_outside(limits, demand, together=False, n=400_000, seed=58, shape="flat"):
    """Share of machines beyond the demand; every part obeys its limit.

    shape: flat (all values inside equally likely), peak (triangle, mostly near zero), edge (always at the limit).
    """
    rng = np.random.default_rng(seed)
    size = (n, len(limits))
    e = {"flat": lambda: rng.uniform(-1, 1, size), "peak": lambda: rng.triangular(-1, 0, 1, size),
         "edge": lambda: rng.choice([-1.0, 1.0], size)}[shape]()
    if together:                                             # one cause moves the first two parts alike
        e[:, 1] = e[:, 0]
    return float(np.mean(abs(e @ np.array(limits)) > demand))
# [end: budget]


# ---- good and faulty gradient coil
BUNCH, TURN = 0.5e-3, 0.25e-3                                # m, placing errors of a bunch and of a turn, each axis
PROBE_U = 0.003                                              # relative uncertainty of the measured efficiency
WIRE, OHM_U = 0.003, 0.001                                   # scatter of the resistance of a bunch, reading


def bunches(loops):
    """Number 0 to 3 of the bunch of each loop: side of the cylinder and end of the coil."""
    return np.array([2 * (w[:, 2].mean() > 0) + (w[:, 0].mean() > 0) for _, w in loops])


def length(w):
    return float(np.linalg.norm(np.diff(w, axis=0), axis=1).sum())


def coil_series(n=400, seed=58):
    """n simulated good coils and n with one shorted turn: efficiency, straightness and resistance comparison."""
    loops, amp = coils.bench_coil("bore").wires(G, coils.BENCH["bore"]["turns"])
    group = bunches(loops)
    p = np.array([[0, 0, -.01], [0, 0, .01], [0, 0, -HALF], [0, 0, HALF]])
    ohm = np.array([length(w) for _, w in loops])

    def per_turn(ls):
        b = np.array([biot_savart([q], p, amp)[:, 0] for q in ls])
        return (b[:, 1] - b[:, 0]) / .02, (b[:, 3] - b[:, 2]) / SPAN

    c0, w0 = per_turn(loops)
    rng = np.random.default_rng(seed)
    out = []
    for _ in range(n):
        move = rng.normal(0, BUNCH, (4, 3))
        ls = [(i, w + move[g] + rng.normal(0, TURN, 3)) for (i, w), g in zip(loops, group)]
        c, w = per_turn(ls)
        gain = rng.normal(0, PROBE_U)
        r = ohm * (1 + rng.normal(0, WIRE, 4))[group]
        read_r = 1 + rng.normal(0, OHM_U, 4)
        k = rng.integers(len(loops))
        keep = np.arange(len(loops)) != k
        res = [np.bincount(group, r) * read_r, np.bincount(group[keep], r[keep], 4) * read_r]
        low = [min(x[i] / np.median(np.delete(x, i)) - 1 for i in range(4)) for x in res]
        out.append((c.sum() / c0.sum() - 1 + gain, c[keep].sum() / c0.sum() - 1 + gain,
                    (w.sum() / c.sum()) / (w0.sum() / c0.sum()) - 1, *low))
    share = c0 / c0.sum()
    ohm_share = ohm / np.bincount(group, ohm)[group]
    return np.array(out), share, ohm_share


def decide(good, bad, limit):
    """Refused good parts and accepted faulty parts if a value below -limit is refused."""
    return float(np.mean(good < -limit)), float(np.mean(bad >= -limit))


def still_faulty(before, miss, refused_good):
    """Probability that an accepted part is faulty; before the test it was `before`."""
    return before * miss / (before * miss + (1 - before) * (1 - refused_good))


# ---- magnet: field difference of two places
def aba(first, middle, last):
    """Difference middle minus outer place, free of a steady drift."""
    return middle - (first + last) / 2


def magnet_test():
    drift = read("ch27", "bench_drift_rate") / 2.129         # ppm per second
    noise = read("ch27", "bench_map_noise")
    per_kelvin = read("ch26", "bench_magnet_extra_ppm_per_kelvin_bore") * SPAN / 0.2
    step = 120.0                                             # s between two readings
    a, d = 0.0, -94.0
    t = -drift * step                                        # the field falls while the magnet warms
    readings = (a, d + t, a + 2 * t)
    u = noise * math.sqrt(1.5)
    return {"per_kelvin": per_kelvin, "drift": drift, "two": readings[1] - readings[0], "aba": aba(*readings), "u": u,
            "accept": 300 - 2 * u, "kelvin": (300 - 2 * u - 94) / per_kelvin}


# ---- transmit amplifier: a fault that only a strong pulse shows
def output(command, ceiling, p=3):
    """Output voltage of an amplifier with gain 1 and a ceiling (Rapp's curve)."""
    return command / (1 + (command / ceiling)**(2 * p))**(1 / (2 * p))


def level_ratio(peak, ceiling):
    """Output at the working level over twice the output at half of it; 1 for a straight amplifier."""
    return output(peak, ceiling) / (2 * output(peak / 2, ceiling))


# ---- rare events, waiting
def seen(p, n):
    """Probability that n independent rows contain at least one event of probability p."""
    return 1 - (1 - p)**n


def remaining(last_change, interval, tau):
    """What is still missing to the final value after a last change measured over one interval."""
    return last_change / (math.exp(interval / tau) - 1)


def main():
    gamma = constant("proton_gyromagnetic_ratio") / (2 * math.pi)
    a = list(LIMITS.values())
    s, q = signed_sum(a), root_of_squares(a)
    k = 4 / q
    wide = [k * x for x in a]
    dwell = 1 / (gamma * G * 0.256)
    lines = [f"1 % gradient: {10 * SPAN:.2f} mm; 100 ppm between the places: {1000 * shift(100e-6 * FIELD):.2f} mm; clock 50 ppm: {1000 * SPAN * 50e-6:.3f} mm",
             f"1.5 mm is {1e6 * 1.5e-3 * G:.0f} uT or {1.5e-3 * G / FIELD * 1e6:.0f} ppm; 0.1 K everywhere {1000 * shift(1200e-6 * .1 * FIELD):.2f} mm for both tubes",
             f"budget: sum {s:.2f} mm, root of squares {q:.2f} mm; limits may be {k:.2f} times wider: " + ", ".join(f"{x:.2f}" for x in wide) + f", sum {sum(wide):.2f}",
             f"without the smallest: root of squares {root_of_squares(a[:3]):.2f}; gradient halved {root_of_squares([1.5, .8, .5, .4]):.2f}; reading halved {root_of_squares([1.5, 1.6, .5, .2]):.2f}",
             f"share beyond 4 mm: narrow {share_outside(a, 4):.4f}, wide {share_outside(wide, 4):.3f}, wide and one cause for two parts {share_outside(wide, 4, True):.3f}",
             f"wide limits, other spreads: mostly near zero {share_outside(wide, 4, shape='peak'):.3f}, all at the limit {share_outside(wide, 4, shape='edge'):.3f}",
             f"shape: 0.3 % at 80 mm {0.003 * 80:.2f} mm for one tube, {0.003 * 160:.2f} mm for the distance; share 0.5 mm over scatter 0.20 mm {0.5 / 0.20:.1f}",
             f"sampling step {1e6 * dwell:.2f} us for 128 points over 256 mm"]
    write_output(__file__, "b_budget", lines)

    d, share, ohm = coil_series()
    np.set_printoptions(precision=2)
    lines = [f"one turn: {100 * share.min():.2f} to {100 * share.max():.2f} % of the gradient, mean {100 * share.mean():.2f}; {100 * ohm.min():.1f} to {100 * ohm.max():.1f} % of the resistance of its bunch",
             f"efficiency, good: mean {100 * d[:, 0].mean():+.2f} scatter {100 * d[:, 0].std(ddof=1):.2f} %; shorted: mean {100 * d[:, 1].mean():+.2f} scatter {100 * d[:, 1].std(ddof=1):.2f} %",
             f"straightness at 80 mm: scatter {100 * d[:, 2].std(ddof=1):.2f} %, {1000 * SPAN * d[:, 2].std(ddof=1):.2f} mm of the length, largest of 400: {1000 * SPAN * abs(d[:, 2]).max():.2f} mm",
             "limit %: efficiency refused good, accepted faulty | resistance refused good, accepted faulty (percent)"]
    rows = []
    for lim in (.0025, .005, .0075, .01, .015, .02):
        e, r = decide(d[:, 0], d[:, 1], lim), decide(d[:, 3], d[:, 4], lim)
        lines.append(f"  {100 * lim:.2f}: {100 * e[0]:.0f} {100 * e[1]:.0f} | {100 * r[0]:.1f} {100 * r[1]:.1f}")
        rows.append((100 * lim, *e, *r))
    e, r = decide(d[:, 0], d[:, 1], .0075), decide(d[:, 3], d[:, 4], .01)
    lines.append(f"5 % faulty before; among the accepted: efficiency at 0.75 % {100 * still_faulty(.05, e[1], e[0]):.1f} %, resistance at 1 % {100 * still_faulty(.05, r[1], r[0]):.1f} %, blind test {100 * still_faulty(.05, 1, 0):.1f} %")
    write_output(__file__, "c_coil", lines)
    for name, i, lo, hi, w in (("eff", 0, -5, 2, .25), ("ohm", 3, -9, 1, .25)):
        edge = np.arange(lo, hi + w / 2, w)
        h = [np.histogram(100 * d[:, i + j], edge)[0] / 4 for j in (0, 1)]
        write_csv(f"ch58-{name}.csv", ("x", "good", "bad"), [(round(float(x), 3), *map(float, v)) for x, *v in zip(edge, *[np.append(z, 0) for z in h])])

    m = magnet_test()
    lines = [f"end to end {m['per_kelvin']:.0f} ppm per kelvin; drift {m['drift']:.2f} ppm/s, {120 * m['drift']:.0f} ppm in 2 min",
             f"true difference -94: two readings give {m['two']:.0f}, three readings A-B-A {m['aba']:.0f}; uncertainty {m['u']:.0f} ppm",
             f"acceptance limit {m['accept']:.0f} ppm; allowed difference of end temperatures {m['kelvin']:.2f} K; at 1 K the pair shows {-94 - m['per_kelvin']:.0f} ppm, {5e-3 * (94 + m['per_kelvin']):.1f} mm"]
    write_output(__file__, "d_magnet", lines)

    peak = math.sqrt(2 * 50 * read("ch33", "bench_peak_power_20uT"))
    b1 = 1 / (2 * gamma * 600e-6)
    ur = 0.005 * math.sqrt(2)
    lines = [f"180 degrees in 600 us: {1e6 * b1:.1f} uT; {peak:.2f} V peak in 50 ohm for 0.66 W; 1 mW is {math.sqrt(.1):.3f} V",
             f"uncertainty of the ratio {100 * ur:.2f} %, acceptance {100 * (0.05 - 2 * ur):.1f} %"]
    for n, c in (("good", 16.0), ("supply too low", 8.4)):
        r = level_ratio(peak, c)
        g = output(peak / 2, c) / (peak / 2)
        lines.append(f"  {n}: gain at 1 mW {output(.316, c) / .316:.4f}, at half level {g:.4f}, ratio {r:.3f}; pulse of 180 becomes {180 * r:.0f} degrees, Mz {math.cos(math.pi * r):+.3f}")
    hide = level_ratio(peak, 8.4) / 0.95
    lines += [f"gain 5 % low at half level as well: ratio {hide:.3f}", f"1 dB of cable: {0.66 * 10**.1:.2f} W, {peak * 10**.05:.1f} V at the amplifier; ceiling 16 V is {16**2 / 100:.1f} W"]
    lines.append(f"5 % short: {180 * .95:.0f} degrees, Mz {math.cos(math.pi * .95):+.3f}")
    write_output(__file__, "e_rf", lines)
    write_csv("ch58-level.csv", ("v", "good", "low"), [(round(v, 2), round(output(v, 16.), 3), round(output(v, 8.4), 3)) for v in np.linspace(0, 10, 41)])

    rows_scan = read("ch16", "bench_stir_lines") * read("ch16", "bench_stir_averages")
    lines = [f"rows in one scan {rows_scan:.0f}; 3000 rows take {3000 / rows_scan * read('ch16', 'bench_stir_scan_time'):.0f} s; pulses in one repetition {read('ch16', 'bench_stir_echoes') + 2:.0f}",
             f"1 late row in 1000: 100 rows show none with probability {1 - seen(1e-3, 100):.3f}; 1000: {1 - seen(1e-3, 1000):.3f}; 3000: {1 - seen(1e-3, 3000):.3f}",
             f"one row 20 us late among 1000: mean {20 / 1000:.2f} us; phase at the edge x = 80 mm {360 * gamma * G * HALF * 20e-6:.0f} degrees",
             f"limit 1.59 us: phase at 80 mm {360 * gamma * G * HALF * 1.59e-6:.0f} degrees; at 100 mm {360 * gamma * G * .1 * 1.59e-6:.0f}"]
    write_output(__file__, "f_rows", lines)
    write_csv("ch58-rows.csv", ("n", "p"), [(n, round(1 - seen(1e-3, n), 4)) for n in range(0, 4001, 50)])

    tau = read("ch26", "bench_magnet_time_constant")
    lines = [f"magnet, last change 0.05 K in 10 min: still {remaining(.05, 600, tau):.2f} K; factor {remaining(1, 600, tau):.1f}; amplifier {remaining(1, 600, 1350):.1f}",
             f"0.2 K within 2 min: still up to {remaining(.2, 120, tau):.1f} K",
             f"heat exchange doubled: time constant {tau / 2:.0f} s, factor {remaining(1, 600, tau / 2):.1f}",
             f"to leave 0.05 K of 3 K: {tau * math.log(3 / .05) / 3600:.1f} h; remaining 0.1 K needs a last change in 10 min of {.1 / remaining(1, 600, tau):.3f} K"]
    write_output(__file__, "g_wait", lines)
    write_csv("ch58-wait.csv", ("m", "rise"), [(t, round(3 * (1 - math.exp(-60 * t / tau)), 4)) for t in range(0, 361, 5)])


if __name__ == "__main__":
    main()
