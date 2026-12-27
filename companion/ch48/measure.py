"""Chapter 48: the clock. Run by hand; the text reads only what is stored in expected/measured.json.

    python measure.py programs|threads|orders|parts|memory|live     # numpy and scipy
    python measure.py card|live_card                   # needs pyopencl and a graphics processor

Every entry: smallest, median, largest and mean of n repetitions, in ms. A second run gives other numbers: the
computer was busy with other work. The tests compare the stored numbers with each other, never with a clock.
"""
from __future__ import annotations

import json
import os
import socket
import struct
import subprocess
import sys
import threading
import time

os.environ["OPENBLAS_NUM_THREADS"] = "1"
import numpy as np  # noqa: E402
import scipy.fft as sf  # noqa: E402

from chain import (BYTES, COILS, LINES, SAMPLES, SPEED, TR, Prepared, first_program, order, scan, sensitivity,  # noqa: E402
                   tube_place, unfold, weights)

HERE = os.path.dirname(os.path.abspath(__file__))
STORE = os.path.join(HERE, "expected", "measured.json")
CABLE = 1e9 / 8 / 1000                                   # bytes per ms of a cable with 1 Gbit/s, no overhead
SCREEN = 1000 / 60                                       # ms between two pictures of the screen
now = lambda: time.perf_counter() * 1e3                  # noqa: E731


def three(values):
    v = np.sort(np.asarray(values, float))
    return {"min": round(float(v[0]), 3), "median": round(float(np.median(v)), 3), "max": round(float(v[-1]), 3),
            "mean": round(float(v.mean()), 3), "n": len(v)}


def clock(f, n, skip=2):
    out = []
    for _ in range(n + skip):
        t = now(); f(); out.append(now() - t)
    return three(out[skip:])


def store(part):
    data = {}
    if os.path.exists(STORE):
        with open(STORE, encoding="utf-8") as fh:
            data = json.load(fh)
    data.update(part)
    with open(STORE, "w", encoding="utf-8", newline="\n") as fh:
        json.dump(dict(sorted(data.items())), fh, indent=1); fh.write("\n")
    print(json.dumps(part, indent=1))


def programs():
    s, out = sensitivity(), {}
    for r in (1, 4):
        raw, _ = scan(0, r, s=s)
        p = Prepared(s, r)
        line = raw[0].T.copy()
        out[f"first_r{r}"] = clock(lambda: first_program(raw, s, r), 21)
        out[f"weights_r{r}"] = clock(lambda: weights(s, r), 21)
        out[f"prepared_all_r{r}"] = clock(lambda: p(raw), 61)
        out[f"prepared_finish_r{r}"] = clock(p.finish, 101)
        out[f"prepared_line_r{r}"] = clock(lambda: p.line(0, line), 201)
    return out


def threads():
    """The image of all 128 lines: the receivers are divided among 1 to 8 threads, the sum over them is not."""
    from concurrent.futures import ThreadPoolExecutor
    s = sensitivity(); raw, _ = scan(0, 1, s=s)
    p, out = Prepared(s, 1), {}
    data = np.ascontiguousarray(raw.transpose(2, 0, 1))
    folded = np.empty_like(p.rows)

    def some(c):
        x = sf.ifft(data[c] * p.sign_sample, axis=2)[:, :, 64:192] * p.sign_line[:, None]
        folded[c] = sf.ifft(x, axis=1)
    out["threads_sum"] = clock(lambda: unfold(folded, p.w, 1), 101)
    for k in (1, 2, 4, 8):
        parts = [slice(i * COILS // k, (i + 1) * COILS // k) for i in range(k)]
        with ThreadPoolExecutor(k) as pool:
            def image():
                list(pool.map(some, parts))
                return unfold(folded, p.w, 1)
            out[f"threads_{k}"] = clock(image, 101)
    return out


# [start: orders]
def by_rows(a):
    total = 0.0
    for i in range(len(a)):
        total += a[i].sum()          # neighbours in memory
    return total


def by_columns(a):
    total = 0.0
    for j in range(len(a)):
        total += a[:, j].sum()       # each number one row further on
    return total
# [end: orders]


def orders():
    """Always 4096 x 4096 numbers are added; only the length of a row in memory differs. Mixed order of the cases."""
    big = {n: np.ones((4096, n), np.float32) for n in (4096, 4112)}
    rng, t = np.random.default_rng(48), {}
    for _ in range(21):
        cases = [(n, f) for n in big for f in (by_rows, by_columns)]
        for k in rng.permutation(4):
            n, f = cases[k]
            a = now(); f(big[n][:, :4096]); t.setdefault((n, f.__name__), []).append(now() - a)
    out = {f"{f}_{n}": three(v) for (n, f), v in t.items()}
    for n in big:
        out[f"ratio_{n}"] = three(np.array(t[n, "by_columns"]) / np.array(t[n, "by_rows"]))
    return out


def parts():
    """Where the prepared program spends its time when all lines come at once, all 128 lines."""
    s = sensitivity(); raw, _ = scan(0, 1, s=s); p = Prepared(s, 1)
    turned = raw.transpose(2, 0, 1) * p.sign_sample      # samples of a line are far apart in memory
    close = np.ascontiguousarray(turned)                 # the same numbers, samples of a line side by side
    lines = raw.transpose(0, 2, 1).copy()

    def one_by_one():
        for i in range(LINES):
            p.line(i, lines[i])
    return {"parts_transform_far": clock(lambda: sf.ifft(turned, axis=2), 41),
            "parts_transform_close": clock(lambda: sf.ifft(close, axis=2), 41),
            "parts_line_by_line": clock(one_by_one, 41), "parts_all_at_once": clock(lambda: p(raw), 41),
            "parts_finish": clock(p.finish, 41)}


def memory():
    out = {}
    m = 2 ** 23                                          # 64 MB per array of complex numbers
    x, y = np.ones(m, np.complex64), np.full(m, 1.5 - 0.5j, np.complex64)
    z = np.empty_like(x)
    out["copy_64MB"] = clock(lambda: np.copyto(z, x), 31)
    out["multiply_8M_complex"] = clock(lambda: np.multiply(x, y, out=z), 31)
    small = 2 ** 11                                      # the same number of products, always the same 2048 places
    u, v, w = x[:small].copy(), y[:small].copy(), z[:small].copy()
    out["multiply_8M_in_cache"] = clock(lambda: [np.multiply(u, v, out=w) for _ in range(m // small)], 15)
    q = np.ones((1024, 1024), np.float32)
    out["matrix_1024"] = clock(lambda: q @ q, 21)        # 2 * 1024^3 operations, one thread

    def separate():
        np.multiply(x, y, out=z); np.multiply(z, y, out=z); np.multiply(z, y, out=z)

    def together():
        for i in range(0, m, small):
            c = z[i:i + small]
            np.multiply(x[i:i + small], y[i:i + small], out=c)
            np.multiply(c, y[i:i + small], out=c); np.multiply(c, y[i:i + small], out=c)
    out["three_steps_separate"] = clock(separate, 15)
    out["three_steps_together"] = clock(together, 15)
    return out


def card():
    from card import Card
    s, out = sensitivity(), {}
    for r in (1, 4):
        raw, _ = scan(0, r, s=s)
        for b in (1, 2, 4, 8):
            if r == 1 and b > 1:
                continue
            c, t = Card(s, r, b), []
            many = np.broadcast_to(raw, (b,) + raw.shape)
            for _ in range(105):
                c(many); t.append(c.t + [sum(c.t[:4])])
            t = np.array(t[5:])
            for i, name in enumerate(("collect", "in", "start_and_calculate", "out", "calculate", "all")):
                out[f"card_r{r}_b{b}_{name}"] = three(t[:, i])
    return out


# ---------------------------------------------------------------- the chain with a clock
def positions(r, kind, seconds):
    """Images of a tube that goes from -50 mm to +50 mm in 2 s and begins again."""
    n = LINES // r
    images = int(seconds * 1000 / (n * TR))
    mid = np.where(order(r, kind) == LINES // 2)[0][0]
    return [(-50 + SPEED * ((i * n + mid) * TR / 1000)) for i in range(images)]


def source(port, r, kind, at_end, passes):
    """Its own process: sends the lines at their instants. Line number, instant of its echo, samples."""
    s = sensitivity()
    n = LINES // r
    data = [scan(x, r, kind, s)[0].transpose(0, 2, 1).copy() for x in positions(r, kind, 2.0)]
    c = socket.create_connection(("127.0.0.1", port))
    c.setsockopt(socket.IPPROTO_TCP, socket.TCP_NODELAY, 1)
    per_line = SAMPLES * COILS * BYTES / CABLE           # ms on the cable
    t0 = now() + 300

    def send(image, line, echo, at):
        while now() < at:
            time.sleep(0 if at - now() < 3 else 0.001)
        c.sendall(struct.pack("<iid", image, line, echo) + data[image % len(data)][line].tobytes())

    for i in range(len(data) * passes):
        start = t0 + i * n * TR
        for j in range(n):
            echo = start + j * TR
            if at_end:                                   # the whole image after its last sample, line after line on the cable
                if j == n - 1:
                    end = echo + TR / 2
                    for k in range(n):
                        send(i, k, start + k * TR, end + (k + 1) * per_line)
            else:
                send(i, j, echo, echo + TR / 2 + per_line)
    c.sendall(struct.pack("<iid", -1, 0, 0.0))
    time.sleep(1)
    c.close()


def run(r, kind, at_end, program, passes):
    """One chain. Returns for each image: age when it appears, by the clock and by the place of the tube."""
    listen = socket.socket(); listen.bind(("127.0.0.1", 0)); listen.listen(1)
    child = subprocess.Popen([sys.executable, os.path.abspath(__file__), "source", str(listen.getsockname()[1]),
                              str(r), kind, str(int(at_end)), str(passes)])
    c, _ = listen.accept()
    s, n = sensitivity(), LINES // r
    lines = order(r, kind)
    mid = np.where(lines == LINES // 2)[0][0]
    size = SAMPLES * COILS * BYTES
    whole, ready, stop = {}, [], [False]
    prepared = Prepared(s, r)
    cardrun = None
    if program == "card":
        from card import Card
        cardrun = Card(s, r); cardrun(np.zeros((1, n, SAMPLES, COILS), np.complex64))
    first_program(np.zeros((n, SAMPLES, COILS), np.complex64), s, r)
    news = threading.Condition()

    def receive():
        f = c.makefile("rb", buffering=1 << 20)
        while True:
            image, line, echo = struct.unpack("<iid", f.read(16))
            if image < 0:
                break
            x = np.frombuffer(f.read(size), np.complex64).reshape(COILS, SAMPLES)
            if program == "prepared":
                prepared.line(lines[line] // r, x)       # work that is done while the scan goes on
            else:
                whole.setdefault(image, np.empty((n, SAMPLES, COILS), np.complex64))[lines[line] // r] = x.T
            if line == mid:
                middle = echo
            if line == n - 1:
                if program == "prepared":
                    img = prepared.finish(); done = now()
                    ready.append((image, middle, echo + TR / 2, now(), done, img))
                else:
                    with news:
                        ready.append((image, middle, echo + TR / 2, now(), None, None)); news.notify()
        with news:
            stop[0] = True; news.notify()
    th = threading.Thread(target=receive); th.start()
    out = []
    if program == "prepared":
        th.join(); results = ready
    else:
        results = []
        while True:
            with news:
                while not ready and not stop[0]:
                    news.wait()
                if not ready:
                    break
                image, middle, last, came, _, _ = ready.pop(0)
            raw = whole.pop(image)
            img = first_program(raw, s, r) if program == "first" else cardrun(raw[None])
            results.append((image, middle, last, came, now(), img.copy()))
        th.join()
    child.wait()
    per_pass = len(positions(r, kind, 2.0))
    for image, middle, last, came, done, img in results:
        shown = (done // SCREEN + 1) * SCREEN            # the next picture of a screen with 60 pictures per second
        there = positions(r, kind, 2.0)[image % per_pass]
        place = tube_place(img, near=there, reach=8)
        true_when_shown = there + SPEED * (shown - middle) / 1000
        out.append((shown - middle, (true_when_shown - place) / SPEED * 1000, done - last, shown - done))
    return np.array(out)


CHAINS = {"scene": (1, "linear", True, "first"), "scene_card": (1, "linear", True, "card"),
          "quarter_first": (4, "linear", True, "first"), "quarter_linear": (4, "linear", False, "prepared"),
          "quarter_last": (4, "last", False, "prepared")}


def live(names):
    out = {}
    for name in names:
        r = CHAINS[name][0]
        every = run(*CHAINS[name], passes=8 if r == 1 else 5)
        got = every[5:]                                  # the first five images are slower: the programs start
        for i, what in enumerate(("age_clock", "age_place", "after_last_sample", "screen")):
            out[f"live_{name}_{what}"] = three(got[:, i])
        out[f"live_{name}_series"] = [round(float(x), 1) for x in every[:, 0]]
    return out


if __name__ == "__main__":
    what = sys.argv[1] if len(sys.argv) > 1 else ""
    if what == "source":
        source(int(sys.argv[2]), int(sys.argv[3]), sys.argv[4], bool(int(sys.argv[5])), int(sys.argv[6]))
    elif what == "live":
        store(live([n for n in CHAINS if n != "scene_card"]))
    elif what == "live_card":
        store(live(["scene_card"]))
    elif what in ("programs", "threads", "orders", "parts", "memory", "card"):
        store(globals()[what]())
    else:
        print(__doc__)
