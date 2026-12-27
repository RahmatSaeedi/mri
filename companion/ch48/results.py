"""Chapter 48: everything the text prints. The clock values come from expected/measured.json (see measure.py)."""
from __future__ import annotations

import json
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.dirname(HERE), os.path.join(os.path.dirname(HERE), "ch39")]
from bookdata import publish, write_csv, write_output  # noqa: E402
import numpy as np  # noqa: E402
from chain import (BYTES, COILS, DISH, LINES, PIXELS, SAMPLES, SPEED, TR, Prepared, after_middle, axis,  # noqa: E402
                   disc, one_line, order, picture, scan, sensitivity, tube_place, unfold, weights)
from minisim import load  # noqa: E402

DAY = "2026-12-24"
RAW = LINES * SAMPLES * COILS * BYTES                    # bytes of one image
CABLE = RAW * 8 / 1e9 * 1000                             # ms at 1 Gbit/s
GOAL = 200.0                                             # ms: the tube, 10 mm, at 50 mm/s
CLOCK = 125.0                                            # MHz, circuit of chapter 39


def measured():
    with open(os.path.join(HERE, "expected", "measured.json"), encoding="utf-8") as fh:
        return json.load(fh)


def timeline(m, name, r, kind, at_end):
    """Mean lengths of the five steps, ms: rest of the scan, cable, calculation, screen, until the next image."""
    after = m[f"live_{name}_after_last_sample"]["mean"]
    cable = CABLE / r if at_end else CABLE / LINES
    return [after_middle(r, kind), cable, after - cable, m[f"live_{name}_screen"]["mean"], LINES / r * TR]


def a_timeline(m):
    out, rows = [], {}
    out.append("chain            scan  cable  calc  screen | appears | until next | oldest | mm at 50 mm/s")
    for name, r, kind, end in (("scene", 1, "linear", True), ("scene_card", 1, "linear", True),
                               ("quarter_linear", 4, "linear", False), ("quarter_last", 4, "last", False)):
        p = timeline(m, name, r, kind, end)
        rows[name] = p
        a = sum(p[:4])
        out.append(f"{name:15s} {p[0]:5.0f} {p[1]:6.1f} {p[2]:6.1f} {p[3]:6.1f} | {a:7.1f} | {p[4]:6.0f}     | {a + p[4]:6.1f} | {(a + p[4]) * SPEED / 1000:5.1f}")
        out.append(f"   by the place of the tube: mean {m[f'live_{name}_age_place']['mean']:.1f}, largest "
                   f"{m[f'live_{name}_age_place']['max']:.1f}; oldest {m[f'live_{name}_age_place']['mean'] + p[4]:.1f}, largest "
                   f"{m[f'live_{name}_age_place']['max'] + p[4]:.1f}")
    old, new = sum(rows["scene"]), sum(rows["scene_card"])
    out.append(f"calculation shorter by {rows['scene'][2] / rows['scene_card'][2]:.1f}, whole {old / new:.2f}; calculation zero: {old / (old - rows['scene'][2]):.2f}")
    s = rows["scene"]
    out.append(f"share of the calculation {s[2] / old:.3f}; each step alone to zero: " + ", ".join(f"{old - x:.0f}" for x in s))
    write_output(__file__, "a_timeline", out)
    write_csv("ch48-queue.csv", ("n", "age"), [(i + 1, v / 1000) for i, v in enumerate(m["live_quarter_first_series"])])
    write_csv("ch48-noqueue.csv", ("n", "age"), [(i + 1, v / 1000) for i, v in enumerate(m["live_quarter_last_series"])])
    q = m["live_quarter_first_series"]
    k = np.arange(len(q)); slope = np.polyfit(k[5:], q[5:], 1)[0]
    write_output(__file__, "f_queue", [
        f"image every 128 ms, program 1: age grows {slope:.0f} ms per image, so it needs about {128 + slope:.0f} ms",
        f"first {q[0]:.0f} ms, image 30: {q[29]:.0f}, last ({len(q)}): {q[-1]:.0f} ms; after a minute ({60000 / 128:.0f} images) {60000 / 128 * slope / 1000:.0f} s",
        *[f"batch {b}: all {m[f'card_r4_b{b}_all']['median']:.1f} ms, per image {m[f'card_r4_b{b}_all']['median'] / b:.2f}, images per s "
          f"{1000 * b / m[f'card_r4_b{b}_all']['median']:.0f}, first image waits {(b - 1) * 128} ms, calculate {m[f'card_r4_b{b}_calculate']['median']:.2f}" for b in (1, 2, 4, 8)]])
    return rows, slope


def b_threads(m):
    one, tot = m["threads_sum"]["median"], m["threads_1"]["median"]
    f = one / tot
    out = [f"undivided sum {one:.1f} of {tot:.1f} ms: share {f:.3f}, limit {1 / f:.0f}"]
    for k in (1, 2, 4, 8):
        out.append(f"{k} threads: median {m[f'threads_{k}']['median']:.1f}, min {m[f'threads_{k}']['min']:.1f}, max {m[f'threads_{k}']['max']:.1f};"
                   f" faster {tot / m[f'threads_{k}']['median']:.2f}, rule {1 / (f + (1 - f) / k):.2f}")
    write_output(__file__, "b_threads", out)


def c_memory(m):
    med = lambda k: m[k]["median"]                       # noqa: E731
    band = 2 * 64 * 2 ** 20 / med("copy_64MB") / 1e6     # GB/s, read and written
    peak = 2 * 1024 ** 3 / med("matrix_1024") / 1e6      # G operations per s
    mul = 6 * 2 ** 23 / med("multiply_8M_complex") / 1e6
    mulc = 6 * 2 ** 23 / med("multiply_8M_in_cache") / 1e6
    write_output(__file__, "c_memory", [
        *[f"row length {n}: rows {med(f'by_rows_{n}'):.0f}, columns {med(f'by_columns_{n}'):.0f} ms; ratio of pairs {med(f'ratio_{n}'):.1f} "
          f"({m[f'ratio_{n}']['min']:.1f} to {m[f'ratio_{n}']['max']:.1f})" for n in (4096, 4112)],
        f"transform along distant samples {med('parts_transform_far'):.0f}, side by side {med('parts_transform_close'):.0f} ms; "
        f"all at once {med('parts_all_at_once'):.0f}, line by line {med('parts_line_by_line'):.0f} + end {med('parts_finish'):.0f} ms",
        f"copy: {band:.1f} GB/s; matrix product {peak:.0f} G operations/s; balance {peak / band:.1f} operations per byte",
        f"product of complex numbers: 6 operations for 24 bytes = 0.25; limit {0.25 * band:.2f}, measured {mul:.2f} G operations/s; in the cache {mulc:.2f}",
        f"times: {med('multiply_8M_complex'):.1f} and {med('multiply_8M_in_cache'):.1f} ms, ratio {med('multiply_8M_complex') / med('multiply_8M_in_cache'):.1f}",
        f"three steps one after the other {med('three_steps_separate'):.0f}, together in pieces {med('three_steps_together'):.0f} ms"])
    return band, peak


def d_once(m):
    med = lambda k: m[k]["median"]                       # noqa: E731
    out = []
    for r in (1, 4):
        out.append(f"r {r}: program 1 {med(f'first_r{r}'):.0f}, weights {med(f'weights_r{r}'):.0f}, prepared, all at the end {med(f'prepared_all_r{r}'):.0f}, "
                   f"after the last line {med(f'prepared_finish_r{r}'):.1f}, one line {med(f'prepared_line_r{r}'):.2f} ms")
        out.append(f"      ratio {med(f'first_r{r}') / med(f'prepared_all_r{r}'):.1f}, {med(f'first_r{r}') / med(f'prepared_finish_r{r}'):.1f}")
        out.append("      card: " + ", ".join(f"{k} {med(f'card_r{r}_b1_{k}'):.2f}" for k in ("collect", "in", "start_and_calculate", "out", "calculate", "all")))
    out.append(f"raw bytes per image {RAW}, cable {CABLE:.1f} ms, one line {CABLE / LINES:.3f} ms, R=4 {CABLE / 4:.1f}")
    s = sensitivity()
    y, x = np.meshgrid(axis(), axis(), indexing="ij")
    water = np.hypot(x, y) < DISH - 4
    for r in (2, 4, 8):
        a = s.reshape(COILS, r, LINES // r, PIXELS).transpose(2, 3, 0, 1)
        g = np.sqrt(np.einsum("yxii->iyx", np.linalg.inv(a.conj().swapaxes(-1, -2) @ a)).real.reshape(LINES, PIXELS) * (abs(s) ** 2).sum(0))
        out.append(f"noise against all lines, r {r}: mean {np.sqrt(r) * g[water].mean():.2f}, worst {np.sqrt(r) * g[water].max():.2f}; g {g[water].mean():.2f}; centre, radius 60 mm: {np.sqrt(r) * g[np.hypot(x, y) < 60].mean():.2f}")
    write_output(__file__, "d_once", out)


def e_precision():
    """Same data, same program, other numbers. Noise: 2 % of water in one part of a pixel of the full image."""
    s = sensitivity()
    raw, lines = scan(0, 4, "last", s)
    rng = np.random.default_rng(48)
    w = weights(s, 4)
    sigma = 0.02
    # noise of one part of a pixel after all lines would be sigma * scale; the same receivers, a quarter of the lines
    full = Prepared(s, 1)
    z = rng.normal(size=(128, SAMPLES, COILS)) + 1j * rng.normal(size=(128, SAMPLES, COILS))
    y, x = np.meshgrid(axis(), axis(), indexing="ij")
    mid = np.hypot(x, y) < 60
    unit = full(z.astype(np.complex64)).real[mid].std()
    noise = (rng.normal(size=raw.shape) + 1j * rng.normal(size=raw.shape)) * sigma / unit
    exact = Prepared(s, 4, np.complex128)
    ref = exact(raw.astype(complex), lines)
    real_noise = (exact(raw + noise, lines) - ref).real[mid].std()
    noisy = raw + noise
    dref = exact(noisy, lines)
    folded = np.fft.ifft(exact.rows, axis=1)
    out = [f"noise of one part of a pixel: {real_noise:.4f} of water"]
    e = (Prepared(s, 4)(noisy.astype(np.complex64), lines) - dref)[mid]
    out.append(f"single precision: {np.sqrt((abs(e) ** 2).mean() / 2):.1e}, {real_noise / np.sqrt((abs(e) ** 2).mean() / 2):.0f} times smaller than the noise")
    ow = exact.w
    peak_a = max(abs(folded.real).max(), abs(folded.imag).max())
    peak_w = max(abs(ow.real).max(), abs(ow.imag).max())
    res = {}
    for bits in (16, 12, 10, 8, 6):
        top = 2 ** (bits - 1) - 1

        def cut(v, p):
            return (np.round(v.real / p * top) + 1j * np.round(v.imag / p * top)) * p / top
        e = (unfold(cut(folded, peak_a), cut(ow, peak_w), 4) - dref)[mid]
        q = np.sqrt((abs(e) ** 2).mean() / 2)
        res[bits] = q / real_noise
        out.append(f"{bits:2d} bits: error {q:.1e}, share of the noise {q / real_noise:.4f}, noise grows by {100 * (np.sqrt(1 + (q / real_noise) ** 2) - 1):.2f} %")
    write_output(__file__, "e_precision", out)
    return res


# ---------------------------------------------------------------- the circuit
def pixel(m, a, w):
    """Feeds one pixel, receiver after receiver; returns result and number of ticks after the last receiver."""
    for c in range(len(a)):
        m.tick(valid=1, last=int(c == len(a) - 1), a_re=a[c][0], a_im=a[c][1], w_re=w[c][0], w_im=w[c][1])
    n = 1
    while not m["done"]:
        m.tick(valid=0, last=0); n += 1
    return (m["re"], m["im"]), n


def rule(a, w, bits=None):
    """The same without clock and Verilog: exact sum, rounded, stopped at the ends of 16 bits."""
    def end(x):
        if bits:                                         # an accumulator that is too narrow
            x = (x + 2 ** (bits - 1)) % 2 ** bits - 2 ** (bits - 1)
        return max(-32768, min(32767, (x + 16384) >> 15))
    return (end(sum(p[0] * q[0] - p[1] * q[1] for p, q in zip(a, w))), end(sum(p[1] * q[0] + p[0] * q[1] for p, q in zip(a, w))))


def g_circuit():
    m = load(os.path.join(HERE, "combine.v"))
    a, w = [(16384, 0), (8192, 8192)], [(16384, 0), (0, 16384)]
    r, n = pixel(m, a, w)
    out = [f"0.5*0.5 + (0.25+0.25i)*0.5i = {(0.5 * 0.5 + (0.25 + 0.25j) * 0.5j)}; circuit {r[0] / 32768}, {r[1] / 32768}; result {n} ticks after the last receiver"]
    big, one = [(20000, 0)] * 32, [(4096, 0)] * 32
    out.append(f"32 receivers of 20000 with weight 1/8: exact {20000 * 4}, circuit {pixel(m, big, one)[0][0]}, a sum of 32 bits {rule(big, one, 32)[0]}")
    ticks = LINES * PIXELS * COILS
    out.append(f"one image {ticks} ticks = {ticks / CLOCK / 1000:.2f} ms at {CLOCK:.0f} MHz; eight side by side {ticks / 8 / CLOCK / 1000:.2f} ms")
    out.append(f"memory between the two transforms: all lines {LINES * PIXELS * COILS * 4} bytes, a quarter {LINES * PIXELS * COILS} bytes, 16 + 16 bits each")
    write_output(__file__, "g_circuit", out)


# ---------------------------------------------------------------- field error inside the model
N, READ, HZ = 64, 32.0, 100.0                            # pixels, ms for all samples, largest offset


def field(n=N):
    """Smooth offset with a hill, as beside an air cavity; between -100 and 100 Hz."""
    y, x = np.meshgrid((np.arange(n) - n // 2) / n, (np.arange(n) - n // 2) / n, indexing="ij")
    f = np.exp(-((x + 0.05) ** 2 + (y - 0.15) ** 2) / 0.03) + 0.6 * x
    return (2 * (f - f.min()) / (f.max() - f.min()) - 1) * HZ


def table(segments, f, t):
    """exp(-2 pi i f t) = sum b(t) * c(f): offsets c at `segments` instants, best factors b by least squares."""
    tl = np.linspace(0, READ, segments)
    grid = np.linspace(-HZ, HZ, 201)
    b = np.linalg.lstsq(np.exp(-2j * np.pi * np.outer(grid, tl) / 1000), np.exp(-2j * np.pi * np.outer(grid, t) / 1000), rcond=1e-8)[0]
    return b, np.exp(-2j * np.pi * f[None] * tl[:, None, None] / 1000)


def h_field():
    f = field()
    obj = disc(0, 0, 100, N) - 0.5 * disc(40, 0, 16, N) - 0.7 * disc(-30, 36, 12, N) - 0.4 * disc(-20, -44, 10, N)
    lines, t = np.arange(N), (np.arange(N * N) + 0.5) * READ / (N * N)
    k = np.arange(N) - N // 2
    yy, xx = np.meshgrid(k, k, indexing="ij")
    A = np.empty((N * N, N * N), complex)                # the exact sum, sample after sample, every line in the same direction
    for i in lines:
        for j in range(N):
            m = i * N + j
            A[m] = np.exp(-2j * np.pi * ((k[i] * yy + k[j] * xx) / N + f * t[m] / 1000)).ravel() / N
    d = A @ obj.ravel()
    there = lambda x: np.fft.fftshift(np.fft.fft2(np.fft.ifftshift(x, axes=(-2, -1))), axes=(-2, -1)) / N      # noqa: E731
    back = lambda x: np.fft.fftshift(np.fft.ifft2(np.fft.ifftshift(x, axes=(-2, -1))), axes=(-2, -1)) * N      # noqa: E731
    out, err = [f"turns of the extreme offsets against each other: {2 * HZ * READ / 1000:.1f}"], {}
    for L in (4, 6, 8, 10, 12):
        b, c = table(L, f, t)
        s = (b.reshape(L, N, N) * there(c * obj)).sum(0)
        err[L] = np.linalg.norm(s.ravel() - d) / np.linalg.norm(d)
        out.append(f"{L} transforms: relative difference from the exact sum {err[L]:.1e}")
    n = LINES
    fft = 5 * n * n * np.log2(n * n)
    out.append(f"image 128: exact {8 * n ** 4:.2e} operations, 10 transforms and factors {10 * (fft + 14 * n * n):.2e}, ratio {8 * n ** 4 / (10 * (fft + 14 * n * n)):.0f}")
    b, c = table(10, f, t); b = b.reshape(10, N, N)
    go = lambda x: (b * there(c * x)).sum(0)                                   # noqa: E731
    ret = lambda s: (c.conj() * back(b.conj() * s)).sum(0)                     # noqa: E731
    x, r = np.zeros((N, N), complex), ret(d.reshape(N, N)); p = r.copy()
    for _ in range(15):                                  # conjugate gradients of chapter 46
        q = ret(go(p)); step = np.vdot(r, r) / np.vdot(p, q)
        x += step * p; r2 = r - step * q; p = r2 + np.vdot(r2, r2) / np.vdot(r, r) * p; r = r2
    plain = back(d.reshape(N, N))
    e = lambda im: np.linalg.norm(abs(im) - obj) / np.linalg.norm(obj)         # noqa: E731
    out.append(f"image without the field in the model: difference {100 * e(plain):.0f} %; with it, 15 rounds: {100 * e(x):.1f} %")
    out.append(f"shift along the lines' direction at 100 Hz: {HZ * READ / 1000:.1f} pixels")
    write_output(__file__, "h_field", out)
    return obj, plain, x, err


def i_orders(m):
    s, out = sensitivity(), []
    for r in (1, 4):
        for kind in ("linear", "last"):
            for v in (25.0, 50.0, 100.0):
                raw, lines = scan(0, r, kind, s, speed=v)
                p = tube_place(Prepared(s, r)(raw, lines))
                out.append(f"r {r} {kind:6s} {v:4.0f} mm/s: after the middle {after_middle(r, kind):4.0f} ms, tube at {p:5.2f} mm = {-p / v * 1000:4.0f} ms earlier")
    raw, lines = scan(0, 4, "last", s, along="phase")
    p = tube_place(Prepared(s, 4)(raw, lines).T)
    out.append(f"r 4 last, tube along the phase-encoding direction: at {p:5.2f} mm = {-p / SPEED * 1000:4.0f} ms earlier")
    # sliding window: after every 32 lines an image of the last 128 lines; middle line at t = 0 and x = 0
    far = np.empty((LINES, SAMPLES, COILS), np.complex64)
    for ky in range(LINES):
        t = (ky - 64) * TR - (LINES * TR if ky >= 96 else 0)          # the last quarter is from the scan before
        far[ky] = one_line(ky, picture(SPEED * t / 1000), s)
    p = tube_place(Prepared(s, 1)(far)); wait = 31 * TR + TR / 2
    out.append(f"sliding window, image after line 96: {wait:.0f} ms after the middle line, tube at {p:.2f} mm = age {wait - p / SPEED * 1000:.0f} ms; "
               f"oldest with calculation zero {wait + CABLE / LINES + 1000 / 60 + 512:.0f} ms, without the window {254 + CABLE / LINES + 1000 / 60 + 512:.0f}")
    # another speed, another goal
    for r in (1, 2, 4):
        zero = after_middle(r) + 0.5 + 8.3 + LINES / r * TR
        out.append(f"r {r} linear, calculation zero: oldest {zero:.0f} ms = {zero * .05:.1f} mm")
    write_output(__file__, "i_orders", out)


def pictures():
    """Grey images for the figures -> diagrams/data/ch48-*.png"""
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.image as mi
    folder = os.path.join(os.path.dirname(os.path.dirname(HERE)), "diagrams", "data")
    s, rng = sensitivity(), np.random.default_rng(480)
    unit = None
    for name, r, kind in (("full", 1, "linear"), ("quarter", 4, "linear"), ("last", 4, "last")):
        raw, lines = scan(0, r, kind, s)
        if unit is None:
            z = rng.normal(size=raw.shape) + 1j * rng.normal(size=raw.shape)
            unit = Prepared(s, 1)(z.astype(np.complex64)).real[40:88, 40:88].std()
        raw = raw + (rng.normal(size=raw.shape) + 1j * rng.normal(size=raw.shape)).astype(np.complex64) * 0.02 / unit
        im = abs(Prepared(s, r)(raw, lines))
        mi.imsave(os.path.join(folder, f"ch48-{name}.png"), np.kron(im[44:84, 54:104], np.ones((6, 6))), cmap="gray", vmin=0, vmax=1.15)
    obj, plain, x, _ = h_field()
    for name, im in (("object", obj), ("plain", abs(plain)), ("model", abs(x))):
        mi.imsave(os.path.join(folder, f"ch48-field-{name}.png"), np.kron(im, np.ones((5, 5))), cmap="gray", vmin=0, vmax=1.3)
    f = field()
    mi.imsave(os.path.join(folder, "ch48-field-map.png"), np.kron(f, np.ones((5, 5))), cmap="gray", vmin=-100, vmax=100)


def main():
    m = measured()
    rows, slope = a_timeline(m)
    b_threads(m); band, peak = c_memory(m); d_once(m); bits = e_precision(); g_circuit(); i_orders(m)
    pictures()
    rec = lambda v, u, note, tag="computed", src="companion/ch48/results.py": dict(value=v, unit=u, note=note, tag=tag, source=src, retrieved=DAY)  # noqa: E731
    meas = "companion/ch48/measure.py, one busy computer"
    tot = {k: round(sum(v), 0) for k, v in rows.items()}
    publish("ch48", {
        "chain_scene_steps": rec([round(x, 1) for x in rows["scene"]], "ms", "rest of the scan after the middle line, cable 1 Gbit/s, calculation, screen, until the next image; 128 lines of 4 ms, 32 receivers, simulated scan, measured program", "data", meas),
        "chain_card_steps": rec([round(x, 1) for x in rows["scene_card"]], "ms", "the same with a graphics processor for the calculation", "data", meas),
        "chain_final_steps": rec([round(x, 1) for x in rows["quarter_last"]], "ms", "32 of 128 lines, middle line last, lines sent and transformed at once, weights prepared", "data", meas),
        "chain_oldest_image": rec([tot["scene"], tot["scene_card"], tot["quarter_linear"], round(m["live_quarter_last_age_place"]["mean"] + 128)], "ms", "mean final age, just before the next image: scene, card, quarter of the lines, middle line last (by the place of the tube)", "data", meas),
        "chain_goal": rec(GOAL, "ms", "tube of 10 mm moved at 50 mm/s lags by less than its own diameter; chosen by the story, no medical limit", "assumed", "story of chapter 48"),
        "queue_growth": rec(round(float(slope)), "ms", "age added by every image when a program slower than the image interval of 128 ms treats all images", "data", meas),
        "memory_order_ratio": rec(round(m["ratio_4096"]["median"]), "", "sum of 4096 x 4096 numbers of 4 bytes by columns over by rows, numpy, one thread, row length 4096 (a power of two: conflicts in the cache)", "data", meas),
        "memory_order_ratio_longer_row": rec(round(m["ratio_4112"]["median"]), "", "the same numbers with a row length of 4112", "data", meas),
        "card_calculation": rec(m["card_r1_b1_calculate"]["median"], "ms", "time of the calculation alone on a consumer graphics processor of 2018, 128 lines, 32 receivers", "data", meas),
        "card_whole_step": rec(m["card_r1_b1_all"]["median"], "ms", "the same with collecting, copying, starting and copying back, repeated without pause", "data", meas),
        "fixed_16_bits_share_of_noise": rec(float(f"{bits[16]:.2g}"), "", "rounding error of the weighted sum with 16 bits over the noise of the image", "computed"),
        "raw_bytes_per_image": rec(RAW, "byte", "128 lines, 256 samples, 32 receivers, 8 bytes"),
    })


if __name__ == "__main__":
    main()
