"""Chapter 42: what the played table does to the object (Bloch equation), and the opening puzzle.

One shot of each slice is simulated: 1201 places through 24 mm, uniform object, T1 0.25 s, T2 0.2 s, equilibrium at
the start (the repetition time is four times T1). Uniform field. The image is made from the k-space of a flat object,
each line multiplied by the size and phase of the echo that reads it. Everything here is SIMULATED.
"""
from __future__ import annotations

import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import write_csv, write_output  # noqa: E402
from interpreter import GBAR, Machine, check, held, read_file, replay, rows, translate, wish  # noqa: E402

T1, T2 = 250e3, 200e3                               # us
FILE = os.path.join(HERE, "expected", "train.seq")
SINGLE = os.path.join(HERE, "expected", "single.seq")
SLICES = (0, 5, 10, 15, 20)                         # mm


def shots(blocks):
    """Lists of blocks, one for each excitation; time starts at zero in each."""
    out = []
    for b in blocks:
        if b["rf"] and b["rf"]["use"] == "e":
            out.append([])
            t0 = b["start"]
        out[-1].append(dict(b, start=b["start"] - t0, at=b["start"]))
    return out


def echo_times(shot):
    return [b["start"] + b["adc"]["delay"] + b["adc"]["n"] * b["adc"]["dwell"] / 2 for b in shot if b["adc"]]


def bloch(field, times, place, step=5.0, half=12.0, n=1201):
    """field(t) -> B1 (complex uT, angle counted like the file), Gz (mT/m). Transverse magnetization of the slice at
    `times`, as a share of a full 5 mm slice; place in mm. Signs of the file: a spin at offset f turns as exp(+i 2 pi f t)."""
    z = place + np.linspace(-half, half, n)
    m, mz = np.zeros(n, complex), np.ones(n)
    out, now = [], 0.0
    for stop in times:
        t = np.arange(round((stop - now) / step)) * step + now + step / 2
        b1, gz = field(t)
        on = np.r_[False, b1 != 0, False]
        edges = np.flatnonzero(on[1:] != on[:-1])                         # limits of the pulses in this stretch
        for a, b in zip(np.r_[0, edges], np.r_[edges, len(t)]):
            if a == b:
                continue
            if b1[a] == 0:                                                # no pulse: only the area of the gradient counts
                m = m * np.exp(2e-6j * math.pi * GBAR * gz[a:b].sum() * step * z - (b - a) * step / T2)
                mz = 1 + (mz - 1) * math.exp(-(b - a) * step / T1)
                continue
            for b1i, g in zip(b1[a:b], gz[a:b]):                          # constant fields: turn about the effective field
                f = GBAR * g * z                                          # Hz: kHz/mT * mT/m * mm
                size = np.sqrt((GBAR * abs(b1i))**2 + f**2)
                nxy, nz = GBAR * b1i / size, f / size
                c, s = np.cos(2e-6 * math.pi * size * step), np.sin(2e-6 * math.pi * size * step)
                along = ((np.conj(nxy) * m).real + nz * mz) * (1 - c)
                m, mz = (m * c + 1j * (nz * m - nxy * mz) * s + nxy * along,
                         mz * c + (np.conj(nxy) * m).imag * s + nz * along)
                m, mz = m * math.exp(-step / T2), 1 + (mz - 1) * math.exp(-step / T1)
        now = stop
        out.append(m.sum() * (z[1] - z[0]) / 5.0)
    return np.array(out)


def played(shot, origin="start", m=Machine(), true=None):
    """Field of the played table. `true`: the machine as it is, if it differs from the one that the interpreter believes."""
    table, zero = translate(shot, m, origin)
    w = replay(table, zero, true or m)
    return lambda t: (held(w["pulse"], t), held(w["slice"], t))


def asked(shot):
    return lambda t: wish(shot, t)


def compensated(shot, sign):
    """The same shot with the author's phase -2 pi offset (start to centre) taken out (sign -1) or put in twice (+1)."""
    out = []
    for b in shot:
        p = b["rf"]
        if p:
            b = dict(b, rf=dict(p, phase=p["phase"] - sign * 2e-6 * math.pi * p["freq"] * p["center"]))
        out.append(b)
    return out


# ------------------------------------------------------------------ the picture
def kspace(n=64, fine=512):
    """k-space of a flat test object, 128 mm: a disc with three holes and a row of bars. Exact sum over small cells."""
    x = (np.arange(fine) + .5) / fine * 128 - 64
    X, Y = np.meshgrid(x, x)
    a = (X**2 + Y**2 < 50**2).astype(float)
    for cx, cy, r in ((-22, 20, 10), (4, 26, 6), (22, 20, 3.5)):
        a[(X - cx)**2 + (Y - cy)**2 < r**2] = 0
    for i in range(5):
        a[(abs(X - (-24 + 12 * i)) < 3) & (abs(Y + 16) < 12)] = 0
    k = (np.arange(n) - n / 2) / 128
    e = np.exp(2j * math.pi * np.outer(k, x))
    return e @ a @ e.T * (128 / fine)**2


def picture(echoes, k=None):
    """Magnitude image; line number = 8 * (echo number) + shot, so eight neighbouring lines share one echo."""
    k = kspace() if k is None else k
    k = k * np.repeat(echoes, len(k) // len(echoes))[:, None]
    n = len(k)
    r = (np.arange(n) - n / 2 + .5) * 128 / n
    e = np.exp(-2j * math.pi * np.outer(r, (np.arange(n) - n / 2) / 128)) / 128
    return np.abs(e @ k @ e.T)


def judge(image, healthy):
    """Mean brightness inside the object, and mean brightness outside it, both as a share of the healthy inside."""
    n = len(image)
    r = (np.arange(n) - n / 2 + .5) * 128 / n
    d = np.hypot(*np.meshgrid(r, r))
    inside, outside = d < 46, d > 56
    return image[inside].mean() / healthy[inside].mean(), image[outside].mean() / healthy[inside].mean()


def grey(path, image, top):
    from PIL import Image
    a = np.clip(image / top, 0, 1)[::-1]                                  # y upwards
    Image.fromarray(np.uint8(255 * a)).resize((512, 512), Image.NEAREST).save(path)


def main():
    out, box = [], {}
    train, single = shots(read_file(FILE)), shots(read_file(SINGLE))
    times, one = echo_times(train[0]), echo_times(single[0])
    centre = train[0][0]["rf"]["delay"] + train[0][0]["rf"]["center"]
    out.append(f"centre of the 90 pulse {centre:.0f} us, echoes at {[round(t - centre) for t in times]} us after it")
    k, pics = kspace(), {}
    data = os.path.join(os.path.dirname(os.path.dirname(HERE)), "diagrams", "data")
    healthy = picture(bloch(asked(train[0]), times, 0), k)
    for i, z in enumerate(SLICES):
        s = train[8 * i]
        for p in (s[0]["rf"], s[2]["rf"]):
            turns = p["freq"] * p["center"] * 1e-6
            out.append(f"slice {z:2d} mm, pulse {p['use']}: offset {p['freq']:8.2f} Hz, start to centre {p['center']:.0f} us = {turns:.4f} turns; "
                       f"phase in the file {p['phase']:9.4f} rad, at the centre {math.degrees(angle_at_centre(p)):7.2f} degree")
        res = {"file": bloch(asked(s), times, z), "start": bloch(played(s), times, z), "center": bloch(played(s, "center"), times, z)}
        lone = single[len(single) // 5 * i]                                # all lines of a slice have the same pulses
        res["first echo only, file"] = bloch(asked(lone), one, z)
        res["first echo only, center"] = bloch(played(lone, "center"), one, z)
        b, g = judge(picture(res["first echo only, center"], k), picture(res["first echo only, file"], k))
        out.append(f"   image, one echo for each excitation, center over file: inside {b:.3f}, outside {g:.3f}")
        for n, a in res.items():
            out.append(f"   {n:24s} size {' '.join(f'{v:.2f}' for v in abs(a))}")
            out.append(f"   {'':24s} deg  {' '.join(f'{v:4.0f}' for v in np.degrees(np.angle(a)))}")
        for n in ("file", "center"):
            pics[z, n] = picture(res[n], k)
            b, g = judge(pics[z, n], healthy)
            out.append(f"   image {n:18s} brightness inside {b:.2f}, outside {g:.3f}")
        box[z] = (res, judge(pics[z, "center"], healthy))
    top = np.percentile(healthy, 97)
    for (z, n), im in pics.items():
        grey(os.path.join(data, f"ch42-im-{z}-{n}.png"), im, top)
    a, b = box[10][0]["file"], box[10][0]["center"]
    write_csv("ch42-echoes.csv", ("n", "file", "center"), [(i + 1, abs(x), abs(y)) for i, (x, y) in enumerate(zip(a, b))])
    s = train[16]
    for name, blocks, origin in (("author's phase taken out, count from the start", compensated(s, -1), "start"),
                                 ("author's phase taken out, count from the centre", compensated(s, -1), "center")):
        a = bloch(played(blocks, origin), times, 10)
        out.append(f"10 mm, {name}: size {' '.join(f'{v:.2f}' for v in abs(a))}")
    write_output(__file__, "a_train", out)
    note = "slice 10 mm from the centre, share of a full 5 mm slice, Bloch equation, T1 0.25 s, T2 0.2 s"
    rec = {}
    for key, n, i in (("train_second_echo_healthy", "file", 1), ("train_second_echo_wrong_origin", "center", 1),
                      ("train_first_echo_healthy", "file", 0), ("train_first_echo_wrong_origin", "center", 0)):
        rec[key] = (round(float(abs(box[10][0][n][i])), 3), "", note)
    rec["train_image_wrong_origin"] = ({str(z): [round(float(x), 3) for x in box[z][1]] for z in SLICES}, "",
                                       "brightness inside and outside the object over the healthy inside, for each slice position in mm")
    return rec


def angle_at_centre(p):
    a = p["phase"] + 2e-6 * math.pi * p["freq"] * p["center"]
    return math.remainder(a, 2 * math.pi)


if __name__ == "__main__":
    main()
