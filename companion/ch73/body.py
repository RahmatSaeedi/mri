"""Chapter 73: the body as an engineering problem. A numerical ankle and the sums of the lessons.

    python companion/ch73/body.py            all numbers and all data of the figures
No picture here comes from a person.
"""
import os
os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import math
import sys
from dataclasses import dataclass, replace

import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bookdata import ROOT, publish, read, write_csv, write_output  # noqa: E402

GAMMA = 42.577e6                    # Hz/T
B3 = 3.0
MAGIC = math.degrees(math.acos(1 / math.sqrt(3)))
DU = (1.94, 15.25)                  # tendon T2* (ms) along the field and at 55 deg, five ankles
WU = (2.9, 35.8)                    # the same, five other tendons
SLOW = {"healthy": (.795, 1.5, 23.1), "tendinopathy": (.755, 1.9, 22.3)}     # living people: fast share, two T2* (ms)
T1RHO = {0: 13.6, 30: 22.7, 55: 48.4, 70: 37.5, 90: 29.3}   # ms, same five tendons as WU


# [start: angle]
def order(theta):
    """Share of the dipolar broadening that is left at the angle theta (degrees)."""
    return (3 * np.cos(np.radians(theta)) ** 2 - 1) ** 2 / 4


def time_constant(theta, ends=DU):
    """Two measured ends (0 and 55 degrees) give the time constant (ms)."""
    fixed = 1 / ends[1]
    return 1 / (fixed + (1 / ends[0] - fixed) * order(theta))
# [end: angle]


@dataclass(frozen=True)
class Scan:
    te: float = 10.0                # ms
    foot: float = 25.0              # direction of the foot part of the tendon against the field
    fluid: float = 0.0              # share of added free fluid at the changed piece
    coil: float = 1.0               # gain of the receiver there
    noise: float = 0.012


FIRST, SECOND = Scan(), Scan(foot=75.0)
ARC = 45.0                          # mm, bent part of the tendon
PIECE = MAGIC / 75.0                # the piece that lies at the magic angle in the second position
TENDON = 0.60                       # signal of the tendon at zero echo time (muscle 0.76)
FLUID_T2STAR = 100.0                # ms


def piece_signal(s, ends=DU):
    """Signal of that piece, in units of the tendon signal at zero echo time."""
    return s.coil * (math.exp(-s.te / time_constant(s.foot * PIECE, ends))
                     + s.fluid * math.exp(-s.te / FLUID_T2STAR))


# ------------------------------------------------------------------ the numerical ankle
N, PIX = 150, 1.0                   # picture 150 mm


def path(foot, n=400):
    """Tendon: straight in the leg, a bend of fixed length, straight in the foot."""
    s = np.linspace(-62, ARC + 40, n)
    a = np.radians(foot) * np.clip(s / ARC, 0, 1)
    ds = s[1] - s[0]
    x = np.cumsum(np.sin(a)) * ds
    y = -np.cumsum(np.cos(a)) * ds
    i = np.argmin(abs(s))
    return s, x - x[i], y - y[i], np.degrees(a)


def ankle(s, ends=DU, seed=73):
    """Picture of the numerical ankle; field along the leg (vertical)."""
    ax = (np.arange(N) + .5) * PIX - 45
    ay = 62 - (np.arange(N) + .5) * PIX
    x, y = np.meshgrid(ax, ay)
    im = np.zeros((N, N))
    f = lambda t: math.exp(-s.te / t)
    sp, xp, yp, ang = path(s.foot)
    d = np.sqrt((x[..., None] - xp) ** 2 + (y[..., None] - yp) ** 2)
    k = d.argmin(-1)
    near = d.min(-1)
    # body of leg and foot: everything within a distance of a line in front of the tendon
    a = np.radians(ang)
    front = 17.0
    d2 = np.sqrt((x[..., None] - xp - front * np.cos(a)) ** 2 + (y[..., None] - yp - front * np.sin(a)) ** 2).min(-1)
    im[d2 < 30] = .85 * f(50)                           # fat below the skin
    im[d2 < 26] = .76 * f(28)                           # muscle and other soft tissue
    for lo, hi, r in ((-62, -6, 9.0), (0, 24, 10.5), (31, 52, 9.0), (58, 85, 7.5)):    # bones
        w = (sp > lo) & (sp < hi)
        cx, cy = xp[w] + (front + 2) * np.cos(a[w]), yp[w] + (front + 2) * np.sin(a[w])
        db = np.sqrt((x[..., None] - cx) ** 2 + (y[..., None] - cy) ** 2).min(-1)
        im[db < r] = .15 * f(.45)
        im[db < r - 2] = .80 * f(50)
    t = near < 3.2
    tt = time_constant(ang, ends)[k]
    im[t] = TENDON * np.exp(-s.te / tt[t])
    w = t & (abs(sp[k] - PIECE * ARC) < 6)
    im[w] = s.coil * (im[w] + TENDON * s.fluid * f(FLUID_T2STAR))
    rng = np.random.default_rng(seed)
    n = rng.normal(0, s.noise, (2, N, N))
    return np.hypot(im + n[0], n[1])


def spot(im, foot):
    s, x, y, _ = path(foot)
    i = np.argmin(abs(s - PIECE * ARC))
    c, r = int((x[i] + 45) / PIX), int((62 - y[i]) / PIX)
    return im[r - 1:r + 2, c - 1:c + 2].mean()


# ------------------------------------------------------------------ causes in the numbers
def needed_fluid(te=10.0):
    """Free fluid (in units of the tendon signal) that would make the same change at the first position."""
    gain = piece_signal(SECOND) - piece_signal(FIRST)
    return gain / math.exp(-te / FLUID_T2STAR)


def exchange(rate_free, rate_seen, share):
    """Rate of the bound share when two exchanging waters show one mean rate."""
    return (rate_seen - (1 - share) * rate_free) / share


def one_motion(t1, t2, b0=B3, apart=158e-12):
    """Share and correlation time of bound water if ONE isotropic motion had to give both times."""
    from scipy.optimize import brentq
    ratio = lambda tau: pair_rates(tau, b0, apart)[1] / pair_rates(tau, b0, apart)[0]
    r1, r2 = 1 / t1 - 1 / 4.3, 1 / t2 - 1 / 2.0
    tau = brentq(lambda q: ratio(q) - r2 / r1, 1e-9, 1e-6)
    return r1 / pair_rates(tau, b0, apart)[0], tau


def pair_rates(tau, b0, apart=158e-12):
    """1/T1 and 1/T2 (1/s) of two protons that turn together with one correlation time."""
    g = 2 * math.pi * GAMMA
    w = g * b0
    k = 3 / 10 * (1e-7 * g * g * 1.054572e-34) ** 2 / apart ** 6
    j = lambda x: tau / (1 + (x * tau) ** 2)
    return k * (j(w) + 4 * j(2 * w)), k / 2 * (3 * j(0) + 5 * j(w) + 2 * j(2 * w))


def deoxy_shift(hct, sat, dchi_do=0.273e-6 * 4 * math.pi):
    """Susceptibility of blood above that of fully oxygenated blood (SI)."""
    return dchi_do * hct * (1 - sat)


def vein_hz(dchi, theta, b0=B3):
    """Shift inside a long straight vessel against the tissue around it."""
    return GAMMA * b0 * dchi / 6 * (3 * math.cos(math.radians(theta)) ** 2 - 1)


def blood_t2(sat, k=41.0, t2o=.260):
    return 1 / (1 / t2o + k * (1 - sat) ** 2)


def sphere_hz(dchi, radius, r, cos=1.0, b0=B3):
    """Shift outside a sphere, r from the centre; dchi small against 1."""
    return GAMMA * b0 * dchi / 3 * (radius / r) ** 3 * (3 * cos ** 2 - 1)


def breath_at_foot(litre=.5, metre=1.3):
    """Shift at the foot when the lungs hold half a litre of air more: dipole on its axis."""
    return GAMMA * B3 * 9.41e-6 * litre * 1e-3 * 2 / (4 * math.pi * metre ** 3)


def beats(lines=160, tr=3.5, window=45.0, accel=1):
    """Heartbeats for one slice when each beat gives window/tr lines."""
    per = int(window // tr)
    return per, math.ceil(lines / accel / per)


# rows of the figure of four organs: (row, from, to) in ms at 3 T; bone: T2 at 1.5 T
ORGANS = {
    "brain": [(4, 46, 46), (4, 840, 840), (4, 276e3, 276e3)],            # T2*, T1, one T1-weighted scan
    "heart": [(3, 45, 45), (3, 66, 333), (3, 1000, 1000)],               # frame, rest period, beat at 60 per min
    "liver": [(2, 14.5, 14.5), (2, 810, 810), (2, 4000, 4000)],              # T2*, T1, breath of the example
    "joint": [(1, .45, .45), (1, 1.94, 15.25), (1, 39, 39), (1, 1200, 1200)],   # bone, tendon, cartilage T2 and T1
}


def normal_tail(z):
    return .5 * math.erfc(z / math.sqrt(2))


# ------------------------------------------------------------------ metal beside tissue
CENTRE = -9.05
METAL = {"cobalt": 900 - CENTRE, "titanium": 182 - CENTRE}      # ppm against tissue
BALL = 14.0                         # mm
RF, SLICE, READ = 2000.0, 4.0, 1000.0       # Hz, mm, Hz per 1 mm pixel


def shaded(x, z):
    """Tissue beside the metal: a grid of dark lines, 10 mm apart."""
    return np.where((np.mod(x + 5, 10) < 2) | (np.mod(z + 5, 10) < 2), .25, 1.0)


def beside_metal(metal="cobalt", b0=1.5, bins=None, n=100, step=.25, source=False):
    """Slice through the centre of the ball. bins=None: ordinary spin echo; else centres in Hz, with
    phase encoding through the slice. source=True: distance (mm) of the seen tissue from the plane instead."""
    out, weight = np.zeros((n, n)), np.zeros((n, n))
    c = (np.arange(int(n / step)) + .5) * step - n / 2
    x, z = np.meshgrid(c, c)
    dchi = METAL.get(metal, 0) * 1e-6
    far = SLICE / 2 if bins is not None else 90             # tissue that can reach this picture
    ys = np.arange(-far + step, far, 2 * step)
    t = shaded(x, z)
    for y in ys:
        r = np.sqrt(x ** 2 + y ** 2 + z ** 2)
        ok = r > BALL
        f = np.where(ok, sphere_hz(dchi, BALL, np.maximum(r, BALL), z / np.maximum(r, 1e-9), b0), 0)
        if bins is None:
            jobs = [(0.0, ok & (abs(y * RF / SLICE + f) < RF / 2))]
        else:                       # overlapping bands whose weights add up to one
            jobs = [(b, ok & (abs(f - b) < RF / 2)) for b in bins]
        for b, w in jobs:
            if not w.any():
                continue
            v = t[w] * (1 if bins is None else np.cos(np.pi * (f[w] - b) / RF) ** 2)
            p = x[w] + (f[w] - b) / READ + n / 2 - .5
            i, j = np.floor(p).astype(int), np.floor(z[w] + n / 2).astype(int)
            for q, u in ((i, 1 - (p - i)), (i + 1, p - i)):         # share between two pixels
                k = (q >= 0) & (q < n)
                np.add.at(out, (j[k], q[k]), (v * u)[k] * (abs(y) if source else 1))
                if source:
                    np.add.at(weight, (j[k], q[k]), (v * u)[k])
    if source:
        return out / np.maximum(weight, 1e-9)
    return out * 2 * step ** 3 / SLICE


def reach(metal, hz, b0):
    """Distance from the centre, on the axis of the field, where the shift falls to hz (mm)."""
    return BALL * (sphere_hz(METAL[metal] * 1e-6, 1, 1, 1, b0) / hz) ** (1 / 3)


def save_png(name, im, top):
    from PIL import Image
    a = np.uint8(np.clip(im / top, 0, 1) * 255)
    Image.fromarray(np.kron(a, np.ones((4, 4), np.uint8))).save(os.path.join(ROOT, "diagrams", "data", name))


def main():
    L = ["The opening scene (tendon piece, units of its signal at zero echo time)"]
    a1, a2 = FIRST.foot * PIECE, SECOND.foot * PIECE
    L.append(f"magic angle {MAGIC:.1f} deg; angle of the piece {a1:.1f} -> {a2:.1f} deg")
    for name, e in (("Du", DU), ("Wu", WU)):
        p, q = piece_signal(FIRST, e), piece_signal(SECOND, e)
        L.append(f"{name}: T2* {time_constant(a1, e):.2f} -> {time_constant(a2, e):.2f} ms; signal at 10 ms "
                 f"{p:.3f} -> {q:.3f}, ratio {q / p:.1f}")
    p, q = piece_signal(FIRST), piece_signal(SECOND)
    fl = needed_fluid()
    rate = math.log(q / p) / .010
    L.append(f"rate change needed {rate:.0f} 1/s; fluid needed {fl:.2f} of tendon signal; coil gain needed {q / p:.0f}")
    foot = [time_constant(x) for x in (FIRST.foot, SECOND.foot)]
    L.append(f"foot part of the tendon: {FIRST.foot:.0f} -> {SECOND.foot:.0f} deg, T2* {foot[0]:.1f} -> {foot[1]:.1f} ms, "
             f"signal {math.exp(-10 / foot[0]):.3f} -> {math.exp(-10 / foot[1]):.2f}")
    slow = {k: f * math.exp(-10 / a) + (1 - f) * math.exp(-10 / b) for k, (f, a, b) in SLOW.items()}
    L.append(f"living people, two waters, 10 ms: healthy {slow['healthy']:.3f}, tendinopathy {slow['tendinopathy']:.3f}; "
             f"ratio to the bright state {q / slow['healthy']:.1f} (Du), {piece_signal(SECOND, WU) / slow['healthy']:.1f} (Wu)")
    short = replace(SECOND, te=.1)
    base = piece_signal(replace(FIRST, te=.1))
    L.append(f"echo 0.1 ms, after/before: angle {piece_signal(short) / base:.2f}, fluid "
             f"{piece_signal(replace(FIRST, te=.1, fluid=fl)) / base:.2f}, coil {q / p:.0f}")
    for te in (40.0,):
        L.append(f"echo {te:.0f} ms: angle Du {piece_signal(replace(SECOND, te=te)):.2f} Wu "
                 f"{piece_signal(replace(SECOND, te=te), WU):.2f}, fluid {piece_signal(replace(FIRST, te=te, fluid=fl)):.2f}")
    allblood = 41 * (.4 ** 2) * 4
    L.append(f"oxygen: blood only, saturation 1.0 -> 0.6, 4 times the 1.5 T constant: {allblood:.0f} 1/s")
    veins = 4 * math.pi / 3 * 2 * math.pi * GAMMA * B3 * deoxy_shift(.43, .6) / (4 * math.pi)
    L.append(f"oxygen, gradient echo: veins of random direction filling everything, static limit: {veins:.0f} 1/s")
    L.append(f"breath at the foot: {breath_at_foot():.3f} Hz, phase in 10 ms {360 * breath_at_foot() * .01:.2f} deg")
    bright = {}
    ims = {"first": ankle(FIRST), "second": ankle(SECOND), "short1": ankle(replace(FIRST, te=.1)), "short": ankle(short),
           "back": ankle(FIRST, seed=74), "again": ankle(SECOND, seed=75)}
    for k, im in ims.items():
        save_png(f"ch73-ankle-{k}.png", im, .95 if k.startswith("short") else .65)
        bright[k] = spot(im, SECOND.foot if k in ('second', 'short', 'again') else FIRST.foot)
        L.append(f"picture {k}: piece {bright[k]:.3f}")
    L.append(f"in the pictures, with noise: second/first {bright['second'] / bright['first']:.0f}; "
             f"short after/before {bright['short'] / bright['short1']:.2f}, without noise {piece_signal(short) / base:.2f}")
    write_output(__file__, "a_scene", L)

    L = ["Angle rule: two ends fitted, three angles predicted (T1rho, five tendons)"]
    e = (T1RHO[0], T1RHO[55])
    for t, v in T1RHO.items():
        L.append(f"{t:3d} deg: measured {v:.1f} ms, rule {time_constant(t, e):.1f} ms")
    L.append("T2* by the rule (Du): " + ", ".join(f"{t}: {time_constant(t):.1f}" for t in (0, 15, 30, 40, 55, 70, 90)))
    g = np.arange(0, 91, 1.0)
    write_csv("ch73-angle.csv", ["angle", "du", "wu", "rho"],
              zip(g, time_constant(g), time_constant(g, WU), time_constant(g, e)))
    lo = g[np.exp(-10 / time_constant(g)) > .25]
    L.append(f"signal at 10 ms above 0.25 between {lo[0]:.0f} and {lo[-1]:.0f} deg")
    old = (.25, 22.0)
    L.append("older measurement, ends 0.25 and 22 ms: rule at 40 and 70 deg "
             f"{time_constant(40, old):.1f} and {time_constant(70, old):.1f} ms, measured 4 and 4")
    write_output(__file__, "b_angle", L)

    L = ["Water, compartments and exchange"]
    pd = {"white": .70, "grey": .82, "csf": 1.0}
    echo = lambda w, a, b, tr, te: w * (1 - math.exp(-tr / a)) * math.exp(-te / b)
    pair = {"spleen": (.793, 1328, 61), "liver": (.763, 810, 34)}       # water by mass, T1, T2 (ms) at 3 T
    for name, tr, te in (("T1w", 500, 5), ("T2w", 5000, 60), ("short echo", 5000, 5)):
        a, b = (echo(*pair[k], tr, te) for k in ("spleen", "liver"))
        L.append(f"{name} (TR {tr}, TE {te}): spleen {a:.3f}, liver {b:.3f}; liver/spleen {b / a:.2f}, spleen/liver {a / b:.2f}")
    L.append(f"grey/white: water {pd['grey'] / pd['white']:.2f}")
    for s in (.05, .1, .2):
        r1, r2 = exchange(1 / 4.3, 1 / 1.25, s), exchange(1 / 2.0, 1 / .029, s)
        L.append(f"muscle, share {s:.2f} near large molecules: rates {r1:.1f} and {r2:.0f} 1/s, ratio {r2 / r1:.0f}")
    near = exchange(1 / 2.0, 1 / .029, .1)
    for add in (.1, .2):
        s = .1 / (1 + add)
        t = 1 / ((1 - s) / 2 + s * near)
        L.append(f"muscle, {100 * add:.0f} % water added: rate {1 / t:.1f} 1/s, T2 {t * 1e3:.1f} ms; TE 60: "
                 f"{(1 + add) * math.exp(-.06 / t + .06 / .029):.2f}, TE 5: {(1 + add) * math.exp(-.005 / t + .005 / .029):.2f}")
    L.append(f"share 0.08: rate {.92 * .5 + .08 * near:.1f} 1/s, T2 {1e3 / (.92 * .5 + .08 * near):.0f} ms")
    s, tau = one_motion(1.25, .029)
    L.append(f"one motion for both times at 3 T: tau {tau * 1e9:.0f} ns, share {s:.2f}; the same water gives T1 "
             + ", ".join(f"{1 / (1 / 4.3 + s * pair_rates(tau, b)[0]):.2f} s at {b} T" for b in (1.5, 7)))
    for d, n in ((3.0, "free"), (.70, "brain")):
        L.append(f"{n}: rms path in 50 ms {math.sqrt(2 * d * 1e-3 * .05) * 1000:.1f} um")
    write_output(__file__, "c_water", L)

    L = ["Blood"]
    dv, da = deoxy_shift(.43, .65), deoxy_shift(.43, .98)
    L.append(f"above fully oxygenated blood: vein {dv * 1e6:.2f} ppm, artery {da * 1e6:.2f} ppm")
    for t in (0, 30, MAGIC, 90):
        L.append(f"vein at {t:.1f} deg: {vein_hz(dv, t):+.1f} Hz at 3 T")
    half = 1 / (2 * vein_hz(dv, 0))
    L.append(f"phase of half a turn after {half * 1e3:.1f} ms")
    L.append(f"blood T2 at 1.5 T: {blood_t2(.98) * 1e3:.0f} ms at 0.98, {blood_t2(.65) * 1e3:.0f} ms at 0.65")
    write_output(__file__, "d_blood", L)

    L = ["Organs"]
    for ac in (1, 2):
        per, n = beats(accel=ac)
        L.append(f"heart: {per} lines per beat, acceleration {ac}: {n} beats, {n * 60 / 60:.0f} s at 60, {n * .6:.0f} s at 100 per min")
    L.append(f"heart: window of the mean rest of 161 ms against the shortest rest of 66 ms: {161 / 66:.1f} times; "
             f"longest against shortest {333 / 66:.1f}")
    L.append(f"heart voltage across 25 mm at 1 m/s and 3 T: {1e3 * 1.0 * 3 * .025:.0f} mV")
    for b in (.55, 1.5, 3.0):
        L.append(f"air ball 20 mm, 10 mm beyond its wall, {b} T: {sphere_hz(9.41e-6, 20, 30, 1, b):.0f} Hz")
    L.append(f"balanced sequence TR 3.5 ms: dark band at {1 / (2 * .0035):.0f} Hz")
    for b, l, m in ((1.5, 1e3 / 39.2, 50), (3.0, 1e3 / 69.1, 46)):
        L.append(f"{b} T: liver T2* {l:.1f} ms; liver at TE 10 ms {math.exp(-10 / l):.2f}, white matter {math.exp(-10 / m):.2f}")
    keep = [math.exp(-10 * x / 1e3) for x in (39.2, 69.1)]
    L.append(f"liver, advantage of 3 T over 1.5 T after 10 ms: {2 * keep[1] / keep[0]:.2f}")
    fat = 3.4e-6 * GAMMA * 3
    for bw in (100, 400):
        L.append(f"joint: fat shift {fat:.0f} Hz, {bw} Hz/pixel of 0.4 mm: {fat / bw * .4:.2f} mm")
    L.append(f"cortical bone, T2 0.45 ms: TE 2 ms {math.exp(-2 / .45):.3f}, TE 0.1 ms {math.exp(-.1 / .45):.2f}")
    L.append(f"sinus: {81 / read('ch45', 'head_epi_phase_bandwidth'):.1f} pixels for 81 Hz in the head EPI")
    write_output(__file__, "e_organs", L)

    write_csv("ch73-organs.csv", ["row", "low", "high"], [r for rows in ORGANS.values() for r in rows])

    r = np.arange(20, 61, 1.0)
    write_csv("ch73-air.csv", ["wall", "low", "mid", "high"],
              [(q - 20, *(sphere_hz(9.41e-6, 20, q, 1, b) for b in (.55, 1.5, 3.0))) for q in r])
    g = np.arange(0, 91, 1.0)
    write_csv("ch73-vein.csv", ["angle", "shift"], [(t, vein_hz(dv, t)) for t in g])

    L = ["Spread among people"]
    for z in (1, 2, 3):
        q = normal_tail(z)
        L.append(f"mean + {z} sd: {100 * q:.2f} % of healthy people above; of 40 regions {40 * q:.1f}, "
                 f"at least one {100 * (1 - (1 - q) ** 40):.0f} %")
    L.append(f"blood 22 ms per degree: 0.5 degree gives {22 * .5:.0f} ms")
    L.append(f"{(1379.6 - 1349.6):.0f} ms between the youngest and the middle group; {67 / 30:.1f} times smaller than 67 ms")
    L.append(f"unfinished 0.76 %: {5000 * .0076:.0f} of 5000 visits")
    write_output(__file__, "f_people", L)

    L = ["Metal ball, 28 mm diameter, shift on the axis of the field"]
    for m in METAL:
        for b in (.55, 1.5, 3.0):
            f = sphere_hz(METAL[m] * 1e-6, 1, 1, 1, b)
            L.append(f"{m} {b} T: {f / 1e3:.1f} kHz at the surface; falls to 1 kHz at {reach(m, 1000, b):.0f} mm, "
                     f"to 220 Hz at {reach(m, 220, b):.0f} mm from the centre")
    f = sphere_hz(METAL["cobalt"] * 1e-6, 14, 34, 1, 1.5)
    L.append(f"cobalt, 1.5 T, 20 mm from the surface: {f:.0f} Hz; read shift {f / READ:.1f} mm, slice shift {f / RF * SLICE:.1f} mm")
    bins = np.arange(-12, 13, 1) * 1e3
    pics = {"cobalt": beside_metal(), "titanium": beside_metal("titanium"), "bins": beside_metal(bins=bins)}
    c = np.arange(100) + .5 - 50
    x, z = np.meshgrid(c, c)
    r = np.hypot(x, z)
    zone = (r > 16) & (r < 40)
    fine = (np.arange(400) + .5) * .25 - 50
    X, Z = np.meshgrid(fine, fine)
    truth = (shaded(X, Z) * (np.hypot(X, Z) > BALL)).reshape(100, 4, 100, 4).mean((1, 3))
    save_png("ch73-metal-true.png", truth, 1.4)
    for k, im in pics.items():
        save_png(f"ch73-metal-{k}.png", im, 1.4)
        bad = np.mean(abs(im - truth)[zone] > .3)
        L.append(f"{k}: {100 * bad:.0f} % of the ring 16-40 mm is wrong by more than 0.3")
    L.append(f"{len(bins)} frequency bands reach 12 kHz: up to {reach('cobalt', 12000, 1.5) - BALL:.0f} mm from the metal on the axis is missing")
    lone = beside_metal(source=True)
    inside = np.hypot(x, z) < 12
    L.append(f"cobalt, spin echo, place of the ball: mean signal {pics['cobalt'][inside].mean():.2f} of undisturbed tissue "
             f"(titanium {pics['titanium'][inside].mean():.2f}, bands {pics['bins'][inside].mean():.2f}); "
             f"this tissue lies on average {lone[inside].mean():.0f} mm from the plane of the slice")
    L.append(f"susceptibility against tissue: titanium {METAL['titanium']:.0f}, cobalt {METAL['cobalt']:.0f} ppm")
    write_output(__file__, "g_metal", L)

    today = "2026-12-24"
    me = "companion/ch73/body.py"
    rec = lambda v, u, n, t="computed": dict(value=v, unit=u, note=n, tag=t, source=me, retrieved=today)
    publish("ch73", {
        "tendon_t2star_along_field": dict(value=1.94, unit="ms", note="Achilles tendon, 3 T, five specimens, 0 degrees",
                                          tag="document", source="10.1016/j.mri.2008.09.003", retrieved=today),
        "tendon_t2star_magic_angle": dict(value=15.25, unit="ms", note="the same at 55 degrees",
                                          tag="document", source="10.1016/j.mri.2008.09.003", retrieved=today),
        "vein_shift_parallel_3t": rec(round(vein_hz(dv, 0), 1), "Hz", "vein along the field, hematocrit 0.43, saturation 0.65"),
        "cobalt_ball_pole_1p5t": rec(round(sphere_hz(METAL['cobalt'] * 1e-6, 1, 1, 1, 1.5) / 1e3, 1), "kHz",
                                     "shift at the pole of a cobalt-chromium ball in tissue"),
        "liver_motion_mean": dict(value=8.0, unit="mm", note="head-foot, 29 patients, range 0.1-18.8", tag="document",
                                  source="10.1016/j.ijrobp.2009.09.008", retrieved=today),
        "liver_t2star_1p5t": dict(value=25.5, unit="ms", note="R2* 39.2 +/- 9.0 1/s, 20 healthy people", tag="document",
                                  source="10.1002/jmri.20816", retrieved=today),
        "liver_t2star_3t": dict(value=14.5, unit="ms", note="R2* 69.1 +/- 21.9 1/s, 20 healthy people", tag="document",
                                source="10.1002/jmri.20816", retrieved=today),
        "false_alarm_two_sd": rec(round(normal_tail(2), 4), "", "share of a normal spread above mean + 2 sd"),
    })


if __name__ == "__main__":
    main()
