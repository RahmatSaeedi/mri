"""Five published claims, and what the calculations of this book say about each.

    python companion/ch77/claims.py                          all numbers of chapter 77
    python companion/ch77/claims.py --right 36 --of 79       95 per cent interval of a published share
    python companion/ch77/claims.py --none-in 20             upper limit when nothing happened in 20 cases

Measured numbers are those printed in the opened papers. The money, the hours and the spot test of
the group are assumptions of the story; its pictures are simulated. No person is imaged.
"""
import argparse
import math
import os
import sys

import numpy as np

sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
from bookdata import constant, publish, read, write_csv, write_output  # noqa: E402

DAY = "2026-12-24"
Z = 1.959964
T2_WHITE = 0.080                    # s at 3 T, as in the Connectome 2.0 paper
REFOCUS, READOUT = 0.008, 0.010     # s: gap between the lobes; from the last lobe to the echo (chosen)
LATENT = 2564.0                     # J per litre of liquid helium, chapter 25
SEED = 77


# [start: wilson]
def wilson(right, n):
    """95 per cent interval of a share, usable for small n."""
    p, w = right / n, Z * Z / n
    middle = (p + w / 2) / (1 + w)
    half = Z * math.sqrt(p * (1 - p) / n + w / (4 * n)) / (1 + w)
    return middle - half, middle + half


def none_in(n):
    """Largest rate that still leaves n cases without an event in 5 of 100 series."""
    return 1 - 0.05 ** (1 / n)
# [end: wilson]


def equal_time(volume_ratio):
    """Longer acquisition for a voxel smaller by volume_ratio at the same field and noise."""
    return volume_ratio ** 2


def temporal(snr, share):
    """Signal over fluctuation in time: thermal noise plus fluctuations proportional to the signal."""
    return snr / math.sqrt(1 + (share * snr) ** 2)


# [start: echo]
def lobe(b, g, slew, gap=REFOCUS):
    """Length d (s, half height to half height) of two lobes with peak g (T/m) that give b (s/m2)."""
    gamma, low, high, r = constant("proton_gyromagnetic_ratio"), 0.0, 0.2, g / slew
    low = r                                                  # the peak must be reached
    for _ in range(80):
        d = (low + high) / 2
        value = (gamma * g) ** 2 * (d * d * (d + r + gap - d / 3) + r ** 3 / 30 - d * r * r / 6)
        low, high = (d, high) if value < b else (low, d)
    return d


def echo(b, machine):
    g, slew = machine
    return 2 * (lobe(b, g, slew) + g / slew) + REFOCUS + 2 * READOUT
# [end: echo]


CLINIC, FIRST, SECOND = (0.08, 80), (0.3, 80), (0.5, 600)   # T/m, T/m/s used for diffusion in the paper


def gain(b, new, old):
    """Signal gain by the shorter echo time only."""
    return math.exp((echo(b, old) - echo(b, new)) / T2_WHITE)


# [start: spots]
def spots(trials=20000, contrast=0.62, seed=SEED, noise=1.0):
    """Four places, a spot in one: three pictures and the best reader."""
    rng = np.random.default_rng(seed)
    y, x = np.mgrid[-10:11, -10:11]
    disc = (x * x + y * y <= 5.0).astype(float)                      # 21 pixels
    k = np.exp(-np.fft.fftfreq(21)[:, None] ** 2 * 2 * (np.pi * 1.5) ** 2)
    kernel = k * k.T                                # width 1.5 pixels
    truth = rng.integers(0, 4, trials)
    raw = rng.normal(0, noise, (trials, 4, 21, 21))
    raw[np.arange(trials), truth] += contrast * disc
    smooth = np.fft.ifft2(np.fft.fft2(raw) * kernel).real
    level = 4.5 * noise * math.sqrt((kernel ** 2).mean())  # weaker = noise
    drawn = np.where(np.abs(smooth) > level, smooth, 0.0)
    guess = rng.random((trials, 4)) * 1e-9       # a tie: draw lots
    seen = lambda p: (p.max(axis=(2, 3)) + guess).argmax(1) == truth
    best = ((raw * disc).sum(axis=(2, 3))).argmax(1) == truth
    empty = np.arange(4)[None] != truth[:, None]
    return {"plain": (raw[empty].std(), seen(raw).mean()), "smooth": (smooth[empty].std(), seen(smooth).mean()),
            "drawn": (drawn[empty].std(), seen(drawn).mean()), "best": best.mean(),
            "blank": (drawn.max(axis=(1, 2, 3)) <= 0).mean(), "invented": (drawn[empty].max(axis=(1, 2)) > 0).mean(),
            "ratio": contrast / noise * math.sqrt(disc.sum()), "example": (raw[0], smooth[0], drawn[0], int(truth[0]))}
# [end: spots]


def four_choice(d):
    """Share right of the best reader with four places, from the ratio d of chapter 74."""
    t = np.linspace(-8, 8 + d, 40001)
    phi = np.exp(-(t - d) ** 2 / 2) / math.sqrt(2 * math.pi)
    below = np.array([0.5 * math.erfc(-v / math.sqrt(2)) for v in t])
    return float(np.sum(phi * below ** 3) * (t[1] - t[0]))


def pairs(better, worse, power_z=0.8416):
    """Pictures judged twice, so that better-worse is found in 80 of 100 tests (paired comparison)."""
    d, s = better - worse, better + worse
    return math.ceil((Z * math.sqrt(s) + power_z * math.sqrt(s - d * d)) ** 2 / d ** 2)


# the test of the group: assumptions of the story
BUDGET, WAGE = 30000, 40
TEST = {"hours": 300, "phantom": 5000, "statistics": 3000, "second": 2000}
SCANS, BLANK, MINUTES = 240, 60, 6      # with a spot, without, minutes for one scan


def test_cost():
    return TEST["hours"] * WAGE + TEST["phantom"] + TEST["statistics"] + TEST["second"]


def binomial(n, k, p):
    return math.comb(n, k) * p ** k * (1 - p) ** (n - k)


def first_condition(better, worse, points=0.07, n=SCANS):
    """Chance that the network leads by at least so many points; better, worse: shares of scans."""
    need, out = math.ceil(points * n - 1e-9), 0.0
    for m in range(need, n + 1):                                  # m scans in which the two differ
        w = math.floor((m - need) / 2)                            # at most w of them against the network
        out += binomial(n, m, better + worse) * sum(binomial(m, k, worse / (better + worse)) for k in range(w + 1))
    return out


def second_condition(rate, blank=BLANK):
    """Chance of at most one false spot in the blank scans."""
    return binomial(blank, 0, rate) + binomial(blank, 1, rate)


def majority(p):
    """Four independent viewers, each right with p; the place with most votes, a tie counts as wrong."""
    wrong, right = (1 - p) / 3, 0.0
    for votes in np.ndindex(4, 4, 4, 4):
        count = [votes.count(i) for i in range(4)]
        if count[0] > max(count[1:]):
            right += p ** count[0] * wrong ** (4 - count[0])
    return right


# studio of volume 11: every number invented
STUDIO = {"visits": 600, "ill": 0.10, "year": 90000, "referral": 300, "study": 400000, "patient": 500, "join": 0.60}


def least_right(n, wanted):
    """Smallest number of right answers whose lower limit reaches the wanted share."""
    return next(k for k in range(n + 1) if wilson(k, n)[0] >= wanted)


def at_least(n, k, p):
    return sum(math.comb(n, j) * p ** j * (1 - p) ** (n - j) for j in range(k, n + 1))


def studio_plan(people, ill=0.10, sick=75, p=28 / 30):
    """Enrol until enough sick are found, at most so many people: chance of enough sick, chance of success."""
    share = [binomial(people, k, ill) for k in range(people + 1)]
    win = [at_least(k, least_right(k, 0.80), p) if k >= 16 else 0.0 for k in range(sick + 1)]
    return sum(share[sick:]), sum(s * win[min(k, sick)] for k, s in enumerate(share))


def studio_exam(visits, ill, sens, spec, yearly, referral):
    sent = ill * sens + (1 - ill) * (1 - spec)
    return yearly / visits + sent * referral, sent


def text():
    out = []
    v = (0.5 / 0.2) ** 2
    out += ["11.7 T against 3 T, T2* images, 4 min 17 s each (Boulant 2024)",
            f"  voxel 0.5x0.5x1 against 0.2x0.2x1 mm: {v:.2f} times; exponent {math.log(v) / math.log(11.7 / 3):.2f}",
            f"  3 T needs {equal_time(v):.1f} times 257 s = {equal_time(v) * 257 / 3600:.2f} h; "
            f"linear signal gain {(11.7 / 3) ** 2:.1f} times = {(11.7 / 3) ** 2 * 257 / 3600:.2f} h; "
            f"exponent 1.94 of chapter 32: {(11.7 / 3) ** 3.88 * 257 / 3600:.0f} h; 1.5 T, linear: {(11.7 / 1.5) ** 2 * 257 / 3600:.1f} h",
            f"  at 7 T, 0.325 mm: {(0.325 / 0.2) ** 2:.2f} times the volume, {equal_time((0.325 / 0.2) ** 2) * 257 / 60:.0f} min"]
    out += ["temporal ratio, fluctuations 1/50 of the signal"]
    out += [f"  image ratio {s:4d} -> {temporal(s, .02):5.1f}" for s in (20, 40, 80, 160)]
    out += ["strong gradient, trapezoids: echo time (ms) at 80, 300, 500 mT/m; gain 500 over 300, over 80"]
    for b in (2500, 5000, 10000, 20000, 40000):
        e = [echo(b * 1e6, g) * 1000 for g in (CLINIC, FIRST, SECOND)]
        out += [f"  b {b:6d} s/mm2: {e[0]:5.1f} {e[1]:5.1f} {e[2]:5.1f}   {gain(b * 1e6, SECOND, FIRST):.2f}  {gain(b * 1e6, SECOND, CLINIC):.2f}"]
    out += [f"  smallest diameter: 3 to 4 um becomes {3 * .6 ** .5:.1f} to {4 * .6 ** .5:.1f} um; for 1 um from 3 um: {300 * 9} mT/m"]
    e = read("ch22", "clinical_energy")
    out += [f"seven litres of helium take {7 * LATENT / 1000:.1f} kJ; the 3 T magnet stores {e / 1e6:.2f} MJ, "
            f"{e / (7 * LATENT):.0f} times; hold {read('ch25', 'hold_hours_7L')} h against {read('ch25', 'hold_days')} days"]
    out += ["weak field"]
    small, large = 2.4 * 2.4 * 6, 0.8 * 0.8 * 3
    for ml in (0.12, 0.27, 1.46):
        out += [f"  {ml} mL: {ml * 1000 / small:.1f} voxels at 64 mT, {ml * 1000 / large:.0f} at 1.5 T, sphere {(6 * ml * 1000 / math.pi) ** (1 / 3):.1f} mm"]
    for name, k, n in (("same class, patients", 115, 125), ("ill found, examinations", 23, 31), ("healthy right", 6, 7),
                       ("lesions found", 36, 79), ("brainstem", 4, 18)):
        lo, hi = wilson(k, n)
        out += [f"  {name}: {k}/{n} = {100 * k / n:.1f} %, {100 * lo:.1f} to {100 * hi:.1f}"]
    out += [f"  {79 / 31:.2f} lesions in one ill examination; one or more found if independent: {100 * (1 - (43 / 79) ** (79 / 31)):.0f} %"]
    r = spots()
    out += [f"hidden spots, ratio d' = {r['ratio']:.2f}: noise of a pixel, share right"]
    out += [f"  {n}: {r[n][0]:.3f}  {100 * r[n][1]:.0f} %" for n in ("plain", "smooth", "drawn")]
    out += [f"  best reader of the raw data: {100 * r['best']:.0f} % (integral {100 * four_choice(r['ratio']):.0f} %); "
            f"redrawn picture empty in {100 * r['blank']:.0f} %"]
    q = spots(noise=0.5, seed=SEED + 1)
    out += [f"  four times the scan time: plain {100 * q['plain'][1]:.0f} %, smooth {100 * q['smooth'][1]:.0f} %, best {100 * q['best']:.0f} %"]
    out += ["nothing happened in N: upper limit " + ", ".join(f"{n}: {100 * none_in(n):.1f} %" for n in (4, 20, 125, 240, 300))]
    out += ["scans judged twice, better and worse in 100: number, hours of the machine"]
    out += [f"  {a:2d} and {b:2d}: {pairs(a / 100, b / 100)}, {pairs(a / 100, b / 100) * MINUTES / 60:.0f} h" for a, b in ((25, 10), (20, 10), (25, 15), (15, 10))]
    out += [f"  half-width with {SCANS}: {100 * Z * math.sqrt((.3 - .01) / SCANS):.1f} points; none in {BLANK} blank scans: {100 * none_in(BLANK):.1f} %",
            f"test: {SCANS}+{BLANK} scans = {(SCANS + BLANK) * MINUTES / 60:.0f} h of the machine, {test_cost()} EUR of {BUDGET}"]
    out += ["rule: 7 points and at most one false spot"]
    a = first_condition(.2, .1)
    out += [f"  20 and 10: first condition {100 * a:.0f} %; with false spots at 1 % {100 * a * second_condition(.01):.0f} %, at 2 % {100 * a * second_condition(.02):.0f} %",
            f"  15 and 15 (no gain): {100 * first_condition(.15, .15):.1f} %; 10 points as the limit: {100 * first_condition(.2, .1, .10):.0f} %",
            f"  four independent viewers, each 60 % right: majority {100 * majority(.6):.0f} % right"]
    out += ["studio"]
    for name, k, n in (("ventricles", 28, 30), ("ventricles, healthy", 57, 60), ("small stroke", 23, 31)):
        lo, hi = wilson(k, n)
        out += [f"  {name}: {k / n:.3f}, {lo:.3f} to {hi:.3f}"]
    for n in (30, 45, 60, 75, 90):
        k = least_right(n, 0.80)
        out += [f"  {n} sick: at least {k} right, chance {at_least(n, k, 28 / 30):.2f}"]
    out += [f"  {n} people: 75 sick or more in {100 * studio_plan(n)[0]:.0f} %, success in {100 * studio_plan(n)[1]:.0f} %" for n in (750, 800)]
    c, sent = studio_exam(600, .1, 28 / 30, 57 / 60, 90000, 300)
    out += [f"  sent on {100 * sent:.2f} %, one visit {c:.1f} EUR; equal to 300 at {90000 / (300 - 300 * sent):.0f} visits; "
            f"missed in 1000: {100 * (2 / 30):.1f}; small stroke at 20 %: {200 * 8 / 31:.0f}"]
    return out


def main():
    p = argparse.ArgumentParser()
    p.add_argument("--right", type=int)
    p.add_argument("--of", type=int)
    p.add_argument("--none-in", type=int)
    a = p.parse_args()
    if a.of:
        lo, hi = wilson(a.right, a.of)
        print(f"{a.right}/{a.of} = {100 * a.right / a.of:.1f} %; 95 % interval {100 * lo:.1f} to {100 * hi:.1f} %")
        return
    if a.none_in:
        print(f"nothing in {a.none_in}: the rate may still be {100 * none_in(a.none_in):.1f} %")
        return
    write_output(__file__, "claims", text())
    write_csv("ch77-temporal.csv", ("snr", "all", "thermal"), [(s, temporal(s, .02), s) for s in range(0, 201, 4)])
    write_csv("ch77-echo.csv", ("b", "g80", "g300", "g500"),
              [(b / 1000, *(1000 * echo(b * 1e6, g) for g in (CLINIC, FIRST, SECOND))) for b in range(2000, 40001, 500)])
    best = None
    for s in range(400):                      # the printed example: found in neither of the first two
        r = spots(trials=1, seed=s)
        if r["plain"][1] == 0 and r["best"] == 1 and r["blank"] == 1:
            best = r["example"]
            break
    for name, pic in zip(("plain", "smooth", "drawn"), best[:3]):
        big = np.vstack([np.hstack([pic[1], pic[0]]), np.hstack([pic[3], pic[2]])])
        write_csv(f"ch77-spot-{name}.csv", ("x", "y", "v"), [(i, -j, big[j, i]) for j in range(42) for i in range(42)])
    print("printed example: place", best[3], "seed", s)
    rec = lambda v, unit, note, tag="computed": {"value": v, "unit": unit, "note": note, "tag": tag,
                                                 "source": "companion/ch77/claims.py", "retrieved": DAY}
    publish("ch77", {
        "spot_test_scans": rec(SCANS, "1", "phantom scans with a hidden spot, several pictures from each", "assumed"),
        "spot_test_cost": rec(test_cost(), "EUR", "cost of the spot test; hours and prices assumed", "assumed"),
        "hours_at_3T": rec(round(equal_time(6.25) * 257 / 3600, 2), "h", "3 T time for the voxel shown at 11.7 T in 257 s, same field and contrast")})


if __name__ == "__main__":
    main()
