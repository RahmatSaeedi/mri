"""Chapter 47: every number and plot of the lessons, from the stored networks. Training itself: net.py.

    python companion/ch47/learned.py            # all lessons
    python companion/ch47/learned.py g_missing  # one lesson
"""
from __future__ import annotations

import copy
import math
import os
import re
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from ch47.net import (COUNT, PIP_DEPTH, PIP_R, Fruit, Machine, Unrolled, denoise, full_picture, it,  # noqa: E402
                      WEIGHTS, fruits)
import numpy as np  # noqa: E402
from bookdata import publish, write_csv, write_output  # noqa: E402

N, PIXEL, STEP = it.N, it.PIXEL, it.STEP


# ---------------------------------------------------------------- one trained number
# [start: hand]
def train_one(files, rate=.1, rounds=30):
    """Each file: measured sum s and true difference g of two pixels.
    Guess g = w s; make the mean square error smaller, step by step."""
    w, log = 0.0, []
    for _ in range(rounds):
        error = [w * s - g for s, g in files]
        log.append((w, sum(e * e for e in error) / len(files)))
        slope = sum(2 * e * s for e, (s, _) in zip(error, files))
        w -= rate * slope / len(files)
    return w, log
# [end: hand]


FILES = ((1.6, .4), (2.0, .4), (1.2, .6))          # (1.0, 0.6), (1.2, 0.8), (0.9, 0.3)


def a_hand():
    w, log = train_one(FILES)
    out = [f"round {k}: w {a:.4f}, mean square error {e:.4f}" for k, (a, e) in enumerate(log[:6])]
    best = sum(s * g for s, g in FILES) / sum(s * s for s, _ in FILES)
    out.append(f"end {w:.4f}, closed form {best:.4f}, error {log[-1][1]:.4f}")
    for s, true in ((1.5, (.95, .55)), (1.5, (.75, .75))):
        x = (s + w * s) / 2, (s - w * s) / 2
        out.append(f"sum {s}: picture ({x[0]:.4f}, {x[1]:.4f}), sum of it {sum(x):.4f}, true {true}, wrong by {x[0] - true[0]:+.4f}, {x[1] - true[1]:+.4f}")
    write_output(__file__, "a_hand", out)


def c_round():
    """Data step for one sample d = x1 + x2: minimum of (x1+x2-d)^2 + m |x-z|^2."""
    out, d = [], 1.6
    for z in ((1.0, .4), (1.3, .7)):
        for m in (.5, .02, 5):
            add = (d - sum(z)) / (2 + m)
            x = z[0] + add, z[1] + add
            out.append(f"z {z}, m {m}: add {add:.4f}, x ({x[0]:.4f}, {x[1]:.4f}), sum {sum(x):.4f}, difference {x[0] - x[1]:.4f}")
    write_output(__file__, "c_round", out)


def h_hidden_hand():
    """Three pixels; a file records two of them. Predict the hidden one as w times the first."""
    pairs = ((1.0, .6), (1.2, .5), (.8, .4))         # true (1.0,.5) (1.2,.6) (.8,.4); recorded with noise +.1, -.1, 0
    w = sum(a * b for a, b in pairs) / sum(a * a for a, _ in pairs)
    noisy = sum((w * a - b) ** 2 for a, b in pairs) / 3
    true = sum((w * a - b) ** 2 for a, b in ((1.0, .5), (1.2, .6), (.8, .4))) / 3
    write_output(__file__, "h_hidden_hand", [f"w {w:.4f} (true 0.5), mean square miss of the hidden readings {noisy:.5f}, of the true pixels {true:.6f}",
                                             "sum of products 0.60 + 0.60 + 0.32 = 1.52, sum of squares 1.00 + 1.44 + 0.64 = 3.08"])


# ---------------------------------------------------------------- fruit, networks and what they show
_nets, _machine = {}, {}


def machine(count=COUNT, turn=0.0, noise=1.0):
    if (count, turn, noise) not in _machine:
        _machine[count, turn, noise] = Machine(count, turn, noise)
    return _machine[count, turn, noise]


def network(kind, m):
    if (kind, id(m)) not in _nets:
        _nets[kind, id(m)] = Unrolled([m], load=kind)
    return _nets[kind, id(m)]


def for_real(d):
    """The part of the data that a real picture can explain: every sample averaged with its mirror sample."""
    q = d.reshape(len(d), -1, 127)
    return ((q + q[:, :, ::-1].conj()) / 2).reshape(len(d), -1)


def stopped(m, d):
    """Program A of chapter 46 for a real picture: first round whose misfit is not larger than the noise."""
    done = [None] * len(d)

    def watch(k, x):
        x = x[:len(d)]
        for i, v in enumerate(m.rest(x, d)):
            if done[i] is None and v <= 1:
                done[i] = x[i].copy()
    it.conjugate(m.H, m.back(for_real(d)), 40, watch)
    return np.array(done)


def penalized(m, d):
    """Program B of chapter 46 for a real picture: the beta whose misfit equals the noise (from the first files)."""
    low, high, e = 3e-4, 3e-2, for_real(d[:4])
    for _ in range(9):
        mid = math.sqrt(low * high)
        x = it.edges(m, e, mid, 40)[:len(e)]
        low, high = (mid, high) if m.rest(x, d[:4]).mean() < 1 else (low, mid)
    return it.edges(m, for_real(d), math.sqrt(low * high))[:len(d)]


def show(kind, m, d):
    """Pictures of a batch of files: A stopped rounds, B edge penalty (chapter 46), or a network."""
    d = np.atleast_2d(d)
    if kind == "A":
        x = stopped(m, d)
    elif kind == "B":
        x = penalized(m, d)
    else:
        x = network(kind, m).run(m.real_back(d))[0]
    return x.reshape(len(d), -1).astype("f4")


def files(m, fruit, rng, n=None):
    """Noisy files: one per fruit, or n files of one fruit."""
    clean = np.array([m.data(f) for f in fruit]) if n is None else np.repeat(m.data(fruit)[None], n, 0)
    return clean + m.noise(rng, len(clean))


def depth_weights(f, c, r=.0025):
    """Mean of the pulp around minus mean of the pixels within r of c: one row of weights."""
    x, y = it.X - f.centre[0], it.Y - f.centre[1]
    a, R = (np.arctan2(y, x) - f.angle) % (2 * np.pi), np.hypot(x, y)
    s, b = np.floor(a / STEP).astype(int), a % STEP
    gap = R * np.minimum(np.sin(b), np.sin(STEP - b))
    d = np.hypot(it.X - c[0], it.Y - c[1])
    k = int(((math.atan2(c[1] - f.centre[1], c[0] - f.centre[0]) - f.angle) % (2 * np.pi)) // STEP)
    ring = (d > .0045) & (d < .0085) & (s == k) & (gap > .0022) & (R > .010) & (R < .0335)
    q = d < r
    return (ring / ring.sum() - q / q.sum()).ravel()


def pip_depths(f, x):
    return np.atleast_2d(x) @ np.array([depth_weights(f, f.pip(i)) for i in range(10)]).T


def reference(f):
    return full_picture(f.signal).ravel()


def error(x, ref):
    return 100 * np.linalg.norm(x - ref, axis=-1) / np.linalg.norm(ref, axis=-1)


def story_orange():
    """The seedless orange of the story: the first one drawn."""
    return Fruit(np.random.default_rng(4700), 0.0)


_story = []


def story():
    """Orange, machine, file and the segment where C draws the deepest pip. The first noise draw is taken: no selection."""
    if not _story:
        f, m = story_orange(), machine()
        d = files(m, f, np.random.default_rng(4701), 100)[:1]
        _story.append((f, m, d, int(pip_depths(f, show("C", m, d))[0].argmax())))
    return _story[0]


def with_pip(f, i):
    g = copy.copy(f)
    g.pips = f.pips.copy()
    g.pips[i] = True
    return g


SHOWN = .07                                       # a pip counts as drawn when it is deeper than this: half of its depth in the full picture


def ms(v):
    return f"{np.mean(v):.3f} +- {np.std(v):.3f}"


# ---------------------------------------------------------------- lessons with the orange
def directions(m):
    """The measured directions of the picture and how strongly each is measured."""
    if id(m) not in _eig:
        _eig[id(m)] = Unrolled([m], np.random.default_rng(0)).eig[0]
    return _eig[id(m)]


_eig = {}
def measured_part(m, x, limit=1e-4):
    """The part of a picture that the samples fix; the rest changes no sample."""
    V = directions(m)[1]
    x = np.atleast_2d(x)
    return (x @ V) @ V.T


def one_pip(f, i, r=PIP_R, depth=PIP_DEPTH, c=None):
    x, y = f.pip(i) if c is None else c
    return full_picture(lambda a, b: f.one(a, b, x, y, r, depth)).ravel()


def write_picture(name, x):
    write_csv(name + ".csv", ("x", "y", "v"), [(i, j, float(x[j * N + i])) for j in range(N) for i in range(N)])


def b_parts():
    f, m = with_pip(story_orange(), 6), machine()
    k = directions(m)[1].shape[1]
    ref = reference(f)
    out = [f"spokes {COUNT}, samples {m.size}, pixels {N * N}, measured directions {k}, missing {N * N - k}"]
    c = f.pip(6)
    for name, x in (("whole orange", ref), ("disc 12 mm, 0.13", one_pip(f, 0, .006, .13, c)),
                    ("spot 5 mm, 0.13", one_pip(f, 0, .0025, .13, c)), ("pip 4 mm, 0.20", one_pip(f, 0, c=c))):
        a = measured_part(m, x)[0]
        size = math.sqrt(max(float(a @ (a @ m.H)), 0)) / m.sigma
        out.append(f"{name}: share measured {100 * a @ a / (x @ x):.1f} %, missing {100 - 100 * a @ a / (x @ x):.1f} %, signal {size:.1f} times the noise")
    walls = []
    for i in range(10):                              # one membrane alone, 1.6 mm wide, 4 to 36 mm from the centre
        t = f.angle + i * STEP
        u, v = np.array([math.cos(t), math.sin(t)]), np.array([-math.sin(t), math.cos(t)]) * .0008
        corners = np.array([.004 * u - v, .036 * u - v, .036 * u + v, .004 * u + v]) + f.centre
        x = full_picture(lambda a, b: -.45 * it.polygon(a, b, corners)).ravel()
        a = measured_part(m, x)[0]
        walls.append(100 * a @ a / (x @ x))
    out.append(f"one membrane: share measured {min(walls):.0f} to {max(walls):.0f} %")
    a = measured_part(m, ref)[0]
    miss = ref - a
    out.append(f"missing part alone: largest change of a sample {np.abs(m.forward((miss * 1.0).reshape(N, N))).max() / m.sigma:.3f} noise units, "
               f"rms {np.sqrt(np.mean(miss ** 2)):.3f}")
    for n, x in (("ref", ref), ("measured", a), ("missing", miss)):
        write_picture(f"ch47-parts-{n}", x)
    write_output(__file__, "b_parts", out)


def e_tests():
    """100 new oranges of each kind, one file each."""
    m, out = machine(), []
    for name, chance, seed in (("pip in every segment", 1.0, 4711), ("seedless", 0.0, 4712), ("half of the segments with a pip", .5, 4713)):
        fruit = [Fruit(np.random.default_rng([seed, i]), chance) for i in range(100)]
        ref, d = np.array([reference(f) for f in fruit]), files(m, fruit, np.random.default_rng([4710, seed]))
        p = np.array([f.pips for f in fruit])
        q = np.array([pip_depths(f, v)[0] for f, v in zip(fruit, ref)])
        out.append(f"{name}: full picture depth " + (ms(q[p]) if p.any() else "-"))
        for k in "ABCDMF":
            x = show(k, m, d)
            e = error(x, ref)
            q = np.array([pip_depths(f, v)[0] for f, v in zip(fruit, x)])
            line = f"   {k}: error {e.mean():.1f} +- {e.std():.1f} %, misfit {m.rest(x, d).mean():.2f}"
            if p.any():
                line += f", depth {ms(q[p])}, drawn {np.sum(q[p] > SHOWN)} of {p.sum()} pips"
            if not p.all():
                line += f"; without a pip {ms(q[~p])}, drawn {np.sum(q[~p] > SHOWN)} of {(~p).sum()} segments, in {np.sum(((q > SHOWN) & ~p).any(1))} of 100 oranges"
            out.append(line)
            print(line, flush=True)
    train_f = fruits("F", 8, 1)                       # the training oranges of F again, new noise
    ref, d = np.array([reference(f) for f in train_f]), files(m, train_f, np.random.default_rng(4714))
    for k in "DF":
        out.append(f"the eight training oranges of F with new noise: {k} error {error(show(k, m, d), ref).mean():.1f} %")
    write_output(__file__, "e_tests", out)


def walls(f, x):
    """Mean of the pixels within 0.8 mm of the middle of a membrane, 14 to 32 mm from the centre."""
    a, b = it.X - f.centre[0], it.Y - f.centre[1]
    t, R = (np.arctan2(b, a) - f.angle) % STEP, np.hypot(a, b)
    return x[((R * np.minimum(np.sin(t), np.sin(STEP - t)) < .0008) & (R > .014) & (R < .032)).ravel()].mean()


def peel(f, x):
    """Mean of the pixels 38 to 40 mm from the centre, the middle of the peel."""
    R = np.hypot(it.X - f.centre[0], it.Y - f.centre[1]).ravel()
    return x[(R > .038) & (R < .040)].mean()


def f_change():
    """Networks D and E and the two programs under other conditions. One change at a time, the same 60 oranges."""
    m, out = machine(), []
    base = [Fruit(np.random.default_rng([4720, i]), 0.0) for i in range(60)]
    pale = [Fruit(np.random.default_rng([4720, i]), 0.0, .75) for i in range(60)]
    cases = [("as in training", base, m), ("noise 2 times", base, machine(noise=2.0)), ("noise 1/5", base, machine(noise=.2)),
             ("spokes turned by half a step", base, machine(turn=.5)), ("24 spokes", base, machine(24)),
             ("8 spokes", base, machine(8)), ("peel and membranes 0.75", pale, m), ("0.75 and noise 1/5", pale, machine(noise=.2))]
    for name, fruit, mm in cases:
        ref, d = np.array([reference(f) for f in fruit]), files(mm, fruit, np.random.default_rng(4721))
        row, parts = [], []
        for k in "ABDE":
            x = show(k, mm, d)
            row.append(f"{k} {error(x, ref).mean():.1f} % (misfit {mm.rest(x, d).mean():.2f})")
            if name in ("as in training", "peel and membranes 0.75"):
                parts.append(f"   {k}: middle of the membranes {np.mean([walls(f, v) for f, v in zip(fruit, x)]):.2f} (full picture {np.mean([walls(f, v) for f, v in zip(fruit, ref)]):.2f}), "
                             f"middle of the peel {np.mean([peel(f, v) for f, v in zip(fruit, x)]):.2f} (full picture {np.mean([peel(f, v) for f, v in zip(fruit, ref)]):.2f})")
        out += [f"{name}: " + ", ".join(row), *parts]
        print(out[-1], flush=True)
    write_output(__file__, "f_change", out)


def place(f, i):
    """Place of the spot of chapter 46 in segment i: 21 mm from the centre of the orange."""
    t = f.angle + (i + .5) * STEP
    return f.centre[0] + .021 * math.cos(t), f.centre[1] + .021 * math.sin(t)


def g_missing():
    f, m, d, at = story()
    ref, out = reference(f), []
    w = depth_weights(f, f.pip(at))
    r = measured_part(m, ref)[0]
    out.append(f"missing part left at zero: {100 * np.linalg.norm(ref - r) / np.linalg.norm(ref):.1f} % of the orange")
    for k, x in {"ref": ref, **{k: show(k, m, d)[0] for k in "ABCDM"}}.items():
        a = measured_part(m, x)[0]
        out.append(f"{k}: error {error(x, ref):.1f} %, misfit {m.rest(x[None], d)[0]:.2f}; measured part wrong by {100 * np.linalg.norm(a - r) / np.linalg.norm(ref):.1f} %, "
                   f"missing part by {100 * np.linalg.norm(x - a - ref + r) / np.linalg.norm(ref):.1f} %")
        out.append(f"   depth in the segment {w @ x:.3f} = measured {w @ a:.3f} + missing {w @ (x - a):.3f}; all segments " + " ".join(f"{v:.2f}" for v in pip_depths(f, x)[0]))
        write_picture(f"ch47-story-{k}", x)
        write_picture(f"ch47-missing-{k}", x - a)
    one = one_pip(f, at)
    a = measured_part(m, one)[0]
    out.append(f"a pip alone at this place: depth {w @ one:.3f} = measured {w @ a:.3f} + missing {w @ (one - a):.3f}")
    x, y = f.pip(at)
    out.append(f"ring at pixel {x / PIXEL + 24:.2f}, {y / PIXEL + 24:.2f}")
    # the spot of chapter 46: no training orange had one
    for r_, depth, name in ((.0025, .13, "spot 5 mm, 0.13"), (.005, .13, "spot 10 mm, 0.13")):
        c = place(f, at)
        add = f.one(m.kx, m.ky, *c, r_, depth) / PIXEL ** 2 * m.scale
        ws = depth_weights(f, c)
        full = ws @ one_pip(f, at, r_, depth, c)
        for k in "ABCD":
            no, yes = [show(k, m, m.data(f) + s * add + m.noise(np.random.default_rng(4731), 200)) @ ws for s in (0, 1)]
            out.append(f"{name} ({full:.3f} in the full picture): {k} without {ms(no)}, with {ms(yes)}, share {(yes - no).mean() / full:.2f}, "
                       f"beyond the limit {np.sort(no)[189]:.3f}: {np.sum(yes > np.sort(no)[189])} of 200")
    write_output(__file__, "g_missing", out)


def vote(m, f, at, x, d):
    """What the samples say about a pip at one place: depth that fits what picture x leaves unexplained, in noise units."""
    add = f.one(m.kx, m.ky, *f.pip(at)) / PIXEL ** 2 * m.scale
    e = np.atleast_2d(d) - np.array([m.forward(v.reshape(N, N).astype(float)) for v in np.atleast_2d(x)])
    return np.real(e @ add.conj()) / np.linalg.norm(add) / m.sigma


def pip_in_samples(m, f, at):
    return f.one(m.kx, m.ky, *f.pip(at)) / PIXEL ** 2 * m.scale


def j_answer(n=400):
    """Object of the tests: picture D of the file, without and with a pip added to the samples; at the end the true orange as a check."""
    f, m, d, at = story()
    out, seen, w = [], {}, depth_weights(f, f.pip(at))
    add, first = pip_in_samples(m, f, at), show("D", m, d)[0]
    base = m.forward(first.reshape(N, N).astype(float))
    now = {k: float(show(k, m, d)[0] @ w) for k in "ABCDM"}
    now["R"] = float(vote(m, f, at, show("D", m, d), d)[0])
    out.append("depth in the story file: " + ", ".join(f"{k} {now[k]:.3f}" for k in "ABCDM") + f"; residual of D compared with a pip {now['R']:.2f}")
    for name, clean in (("picture D", base), ("true orange", m.data(f))):
        for k in "CDM":
            for has, e in (("without", clean), ("with", clean + add)):
                noisy = e + m.noise(np.random.default_rng(4740), n)
                x = show(k, m, noisy)
                v = seen[k, name, has] = x @ w
                side = f"at least as deep as in the story {np.sum(v >= now[k])}, at most {np.sum(v <= now[k])}"
                out.append(f"{name} {has} pip, {k}: depth {ms(v)}, pip there {np.sum(v > SHOWN)} of {n}, {side}, pip anywhere {np.sum((pip_depths(f, x) > SHOWN).any(1))}")
                if k == "D":
                    v = seen["R", name, has] = vote(m, f, at, x, noisy)
                    side = f"at least the story value {np.sum(v >= now['R'])}, at most {np.sum(v <= now['R'])}"
                    out.append(f"{name} {has} pip, residual of D compared with a pip: {ms(v)}, {side}; mean square residual {ms(m.rest(x, noisy))}")
        for k in "RD":
            no, yes = seen[k, name, "without"], seen[k, name, "with"]
            limit = np.sort(no)[int(.95 * n) - 1]
            out.append(f"{name}, {'residual' if k == 'R' else 'depth'} of D, limit for 5 % false alarms {limit:.3f}: {np.sum(yes > limit)} of {n} pips detected")
    # more spokes, the object is still picture D of the first file; program A needs no training
    for count in (12, 24, 48, 96):
        mm = machine(count)
        c = pip_in_samples(mm, f, at)
        for k, name, clean in [(k, *v) for v in (("picture D", mm.forward(first.reshape(N, N).astype(float))), ("true orange", mm.data(f))) for k in "AC"]:
            no, yes = [show(k, mm, clean + s * c + mm.noise(np.random.default_rng(4741), 100)) @ w for s in (0, 1)]
            out.append(f"{count} spokes, {name}, {k}: without {ms(no)}, with {ms(yes)}, pip {np.sum(no > SHOWN)} without and {np.sum(yes > SHOWN)} with, of 100")
            print(out[-1], flush=True)
        if count > 12:
            e = files(mm, f, np.random.default_rng(4742), 1)
            out.append(f"   one new file of {count} spokes: " + ", ".join(f"{k} depth {float(show(k, mm, e)[0] @ w):.3f} (misfit {mm.rest(show(k, mm, e), e)[0]:.2f}, error {error(show(k, mm, e)[0], reference(f)):.1f} %)" for k in "ABCD"))
    for count in (12, 96):                            # the data step made stronger after the training
        mm = machine(count)
        u = network("C", mm)
        kept, (size, V) = u.logm, directions(mm)
        p = one_pip(f, at) @ V
        weak = size < math.exp(kept[-1])
        out.append(f"{count} spokes: {len(size)} measured directions, {np.sum(~weak)} stronger than the last m {math.exp(kept[-1]):.3f}; "
                   f"pip measured {100 * p @ p / np.sum(one_pip(f, at) ** 2):.1f} %, of this in weaker directions {100 * p[weak] @ p[weak] / (p @ p):.0f} %")
        for part in (1, .1):
            u.logm = kept + math.log(part)
            for name, clean in (("picture D", mm.forward(first.reshape(N, N).astype(float))), ("true orange", mm.data(f))):
                e = clean + mm.noise(np.random.default_rng(4741), 100)
                x = show("C", mm, e)
                out.append(f"{count} spokes, {name}, C with trust numbers times {part}: false pip {np.sum(x @ w > SHOWN)} of 100, misfit {mm.rest(x, e).mean():.2f}")
        u.logm = kept
    write_output(__file__, "j_answer", out)
    for name, k, step, lo, hi in (("depth", "C", .01, 0, .22), ("residual", "R", .25, -4, 4.5)):
        cut = np.arange(lo, hi + step / 2, step)
        a, b = [np.histogram(seen[k, "picture D", h], cut)[0] / n * 100 for h in ("without", "with")]
        write_csv(f"ch47-answer-{name}.csv", ("x", "a", "b"), [(round(cut[i], 3), float(a[min(i, len(a) - 1)]), float(b[min(i, len(b) - 1)])) for i in range(len(cut))])


# [start: several]
def several(kind, m, d, n, rng, levels=60):
    """n pictures for one file. Start from pure noise; at every level the
    network removes noise, the data step draws a picture that agrees with
    guess and data, and less noise is added."""
    p, eig = weights_of(kind), network("D", m)
    b = np.repeat(m.real_back(d), n, 0)
    noise = lambda size: size * rng.normal(size=(n, N * N)).astype("f4")
    size = np.geomspace(1.5, .01, levels)
    y = .5 + noise(size[0])
    for s, less in zip(size, [*size[1:], 0]):
        x = denoise(p, y, s)
        spread = s * s * .1 / (s * s + .1)       # how far x may be wrong
        mu = m.sigma ** 2 / spread
        y = eig.draw(0, b + mu * x, mu, noise(m.sigma)) + noise(less)
    return y
# [end: several]


def weights_of(kind):
    f = np.load(os.path.join(WEIGHTS, kind + ".npz"))
    return [f[f"p{i}"] for i in range(8)]


def d_layer():
    """Two small layers by hand: find a dark pixel between bright neighbours, make it darker."""
    out = []
    for row in ((1, 1, .6, 1, 1), (1, 1, .95, 1, 1)):
        total = [row[i - 1] - 2 * row[i] + row[i + 1] - .2 for i in (1, 2, 3)]
        passed = [max(v, 0) for v in total]
        new = [round(row[i] - .5 * passed[i - 1], 3) for i in (1, 2, 3)]
        out.append(f"row {row}: sums {[round(v, 2) for v in total]}, passed {[round(v, 2) for v in passed]}, new {new}")
    middle = lambda c, w: .6 - .5 * max(1 + w * .6 + 1 + c, 0)         # output of the middle pixel, constant c, own weight w
    slope = [(square(1e-6) - square(-1e-6)) / 2e-6 for square in (lambda h: (middle(-.2 + h, -2) - .2) ** 2, lambda h: (middle(-.2, -2 + h) - .2) ** 2)]
    out.append(f"reference 0.2 for the middle pixel: error {middle(-.2, -2) - .2:.2f}, slope for the constant {slope[0]:.3f}, for the weight -2 {slope[1]:.3f}")
    p = [np.load(os.path.join(WEIGHTS, "D.npz"))[f"p{i}"] for i in range(8)]
    out.append("weights and constants per layer " + ", ".join(str(p[i].size + p[i + 1].size) for i in (0, 2, 4, 6)) + f", together {sum(v.size for v in p)}")
    for k in "CDMEFSUVH":
        f = np.load(os.path.join(WEIGHTS, k + ".npz"))
        out.append(f"{k}: steps {int(f['steps'])}, files per step {int(f['batch'])}, oranges {int(f['fruit'])}, {float(f['seconds']) / 60:.0f} minutes on a busy machine, trust {np.round(np.exp(f['logm']), 4)}")
    write_output(__file__, "d_layer", out)


def off_the_grid(fruit, ref, d, m):
    """Pictures from 8 spokes: is the error smaller where S was asked than half-way between the spokes? Samples weighted with |k|, percent of the signal there."""
    half = Machine(turn=.5, scale=m.scale)
    true = [np.array([v.data(f) for f in fruit]) for v in (m, half)]
    rows = []
    for k in "SVH":
        parts = []
        for off in range(3):
            keep = np.arange(COUNT) % 3 != off
            mm, on = Machine(pick=keep, scale=m.scale), np.repeat(keep, 127)
            x = Unrolled([mm], load=k).run(mm.real_back(d[:, on]))[0]
            row = [error(x, ref).mean()]
            for v, t, pick in ((m, true[0], ~on), (half, true[1], np.ones(on.size, bool))):
                e = ((x @ v.re.T - 1j * (x @ v.im.T)) - t)[:, pick]
                w = np.hypot(v.kx, v.ky)[pick]
                row.append(100 * math.sqrt(np.sum(w * abs(e) ** 2) / np.sum(w * abs(t[:, pick]) ** 2)))
            parts.append(row)
        rows.append((k, *np.mean(parts, 0)))
    return rows


def h_hidden():
    """S, U and V learned without any reference picture, H with one but also from eight spokes; oranges not seen during the design."""
    m, out = machine(), []
    fruit = [Fruit(np.random.default_rng([4850, i]), 0.0) for i in range(100)]
    ref, d = np.array([reference(f) for f in fruit]), files(m, fruit, np.random.default_rng(4851))
    r, size = measured_part(m, ref), np.linalg.norm(ref, axis=1)
    out.append(f"missing part left at zero: {100 * np.mean(np.linalg.norm(ref - r, axis=1) / size):.1f} %")
    for k in "ABUSVHD":
        x = show(k, m, d)
        a = measured_part(m, x)
        out.append(f"{k}: error {error(x, ref).mean():.1f} %, of this measured part {100 * np.mean(np.linalg.norm(a - r, axis=1) / size):.1f}, "
                   f"missing part {100 * np.mean(np.linalg.norm(x - a - ref + r, axis=1) / size):.1f}, misfit {m.rest(x, d).mean():.2f}")
    out += [f"8 of 12 spokes in, {k}: picture error {a:.1f} %, error of the 4 hidden spokes {b:.1f} %, of the 12 spokes half-way between the 12 {c:.1f} %"
            for k, a, b, c in off_the_grid(fruit, ref, d, m)]
    allk = sum(machine(turn=t).H.astype(float) for t in (0, .25, .5, .75))
    out.append(f"directions recorded: one set {directions(m)[1].shape[1]}, four sets together {np.sum(np.linalg.eigvalsh(allk) > 1e-4)} of {N * N}")
    write_output(__file__, "h_hidden", out)


def i_several(n=40):
    f, m, d, at = story()
    ref, w, out = reference(f), depth_weights(f, f.pip(at)), []
    x = several("G", m, d, n, np.random.default_rng(4760))
    mean, spread = x.mean(0), x.std(0, ddof=1)
    inside = ref > .3
    out.append(f"{n} pictures of the story file: misfit {m.rest(x, d).min():.2f} to {m.rest(x, d).max():.2f}, error {error(x, ref).min():.1f} to {error(x, ref).max():.1f} %, their mean {error(mean, ref):.1f} %")
    q = pip_depths(f, x)
    out.append(f"segment of the story: depth {ms(x @ w)}, pip drawn in {np.sum(x @ w > SHOWN)} of {n}; all segments " + " ".join(str(v) for v in np.sum(q > SHOWN, 0)))
    off = np.sqrt(np.mean((mean - ref)[inside] ** 2))
    out.append(f"inside the orange: spread {np.sqrt(np.mean(spread[inside] ** 2)):.3f}, true error of the mean {off:.3f}; "
               f"pixels whose true value is outside all {n} pictures {100 * np.mean(((ref < x.min(0)) | (ref > x.max(0)))[inside]):.0f} % (perfect samples: {200 / (n + 1):.0f} %)")
    a = measured_part(m, x - mean)
    out.append(f"share of the spread in the missing part {100 * (1 - np.sum(a ** 2) / np.sum((x - mean) ** 2)):.0f} %")
    for k, v in (("1", x[0]), ("2", x[1]), ("spread", spread), ("off", abs(mean - ref))):
        write_picture(f"ch47-several-{k}", v)
    fruit = [Fruit(np.random.default_rng([4761, i]), .5) for i in range(12)]
    tally = []
    for i, g in enumerate(fruit):
        y = several("G", m, files(m, [g], np.random.default_rng([4762, i])), 16, np.random.default_rng([4763, i]))
        share = np.mean(pip_depths(g, y) > SHOWN, 0)
        tally += list(zip(share, g.pips))
    s, p = np.array([t[0] for t in tally]), np.array([t[1] for t in tally])
    for lo, hi in ((0, .2), (.2, .5), (.5, .8), (.8, 1.01)):
        k = (s >= lo) & (s < hi)
        out.append(f"12 oranges, 120 segments: pip in {100 * lo:.0f} to {min(100 * hi, 100):.0f} % of 16 pictures: {k.sum()} segments, {p[k].sum()} with a pip in the orange")
    write_output(__file__, "i_several", out)


def handover():
    """Values for later chapters, read from the outputs above."""
    def get(name, pattern):
        text = " ".join(open(os.path.join(HERE, "expected", name + ".txt"), encoding="utf-8").read().split())
        return float(re.search(pattern, text).group(1))
    seedless, seeded = r"seedless:.*? ", r"pip in every segment:.*? "
    rows = {
        "fruit_spokes": (COUNT, "", "spokes of the story file, 127 samples each"),
        "fruit_share_measured": (get("b_parts", r"whole orange: share measured ([\d.]+)"), "%", "share of the squared pixel sum of an orange that 12 spokes fix"),
        "pip_share_measured": (get("b_parts", r"pip 4 mm, 0.20: share measured ([\d.]+)"), "%", "the same for a pip of 4 mm"),
        "pip_depth": (PIP_DEPTH, "", "depth of a pip below the pulp, pulp 1"),
        "error_stopped": (get("e_tests", seedless + r"A: error ([\d.]+)"), "%", "total error, conjugate gradients stopped at the noise, 100 seedless oranges"),
        "error_edges": (get("e_tests", seedless + r"B: error ([\d.]+)"), "%", "the same, edge penalty"),
        "error_seeded_training": (get("e_tests", seedless + r"C: error ([\d.]+)"), "%", "the same, network C, trained with a pip in every segment"),
        "error_seedless_training": (get("e_tests", seedless + r"D: error ([\d.]+)"), "%", "the same, network D, trained with seedless oranges"),
        "false_pips": (get("e_tests", seedless + r"C: .*?drawn (\d+) of 1000 segments"), "per 1000", "segments of seedless oranges in which network C draws a pip"),
        "lost_pips": (1000 - get("e_tests", seeded + r"D: .*?drawn (\d+) of 1000"), "per 1000", "pips that network D does not draw"),
        "strong_machine_own": (get("f_change", r"0.75 and noise 1/5: A .*? E ([\d.]+)"), "%", "total error of network E on data like its training"),
        "strong_machine_on_bench": (get("f_change", r"as in training: A .*? E ([\d.]+)"), "%", "total error of network E on bench data"),
        "error_no_reference": (get("h_hidden", r"V: error ([\d.]+)"), "%", "total error of network V, trained without reference pictures, 100 seedless oranges"),
        "pips_in_residual": (get("j_answer", r"picture D, residual of D, limit for 5 % false alarms [-\d.]+: (\d+) of 400"), "per 400", "pips that picture D does not show and its residual, compared with the signal of a pip, detects"),
        "spot_share_seedless": (get("g_missing", r"spot 5 mm, 0.13 \([\d.]+ in the full picture\): D .*?share ([\d.]+)"), "", "share of the depth of the 5 mm spot of chapter 46 that network D returns, 12 spokes"),
    }
    publish("ch47", {k: {"value": v, "unit": u, "note": n, "tag": "computed", "source": "companion/ch47/learned.py", "retrieved": "2026-12-24"} for k, (v, u, n) in rows.items()})


LESSONS = (a_hand, b_parts, c_round, d_layer, e_tests, f_change, g_missing, h_hidden_hand, h_hidden, i_several, j_answer, handover)

if __name__ == "__main__":
    for lesson in LESSONS:
        if len(sys.argv) < 2 or lesson.__name__ in sys.argv[1:]:
            lesson()
