"""Chapter 43: from the receiver to the archive. Every number and every plot of the chapter.

    python companion/ch43/archive.py                      # all tables and plots, about 10 s
    python companion/ch43/archive.py --buffer 10 4 50     # interval, save time, pause (ms): places needed
    python companion/ch43/archive.py --check FILE.dcm 30 -12 20
        # marker of the test object in a file of this program: read from the file, compared with the drawing (mm)

All data are simulated: a test object, no person. Patient coordinates (mm): x to the left hand, y to the back,
z to the head, as in DICOM. Machine coordinates: the same for somebody who lies face up, head first.
"""
from __future__ import annotations

import io
import math
import os
import sys

import numpy as np
from scipy.special import j1

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import ROOT, publish, read, write_csv, write_output  # noqa: E402

PI = math.pi
N, FOV = 64, 128.0                                # pixels and field of view (mm) of the bench image
D = FOV / N                                       # mm
MARKER = (30.0, -12.0, 20.0)                      # the capsule in the drawing of the test object, patient mm
# x, y, radius (mm), value: water, two pairs of tubes on either side, the capsule
OBJECT = [(0, 0, 50, 1.0), (22, 24, 7, -.5), (-22, 24, 7, -.5), (16, -30, 5, -.5), (-16, -30, 5, -.5), (30, -12, 5, .8)]

# how somebody lies: machine coordinates -> patient coordinates (DICOM code, PS3.3 C.7.3.1.1.2)
LYING = {"HFS": (1, 1, 1), "FFS": (-1, 1, -1), "HFP": (-1, -1, 1), "FFP": (1, -1, -1)}


def turn(code):
    """The same as a matrix, patient = matrix @ machine, for all eight codes: head/feet first and which side is up
    (S face up, P face down, DR right side down, DL left side down)."""
    up = {"S": 0, "DL": 90, "P": 180, "DR": 270}[code[2:]]              # the body is rolled about its long axis
    c, s = round(math.cos(math.radians(up))), round(math.sin(math.radians(up)))
    roll = np.array([[c, s, 0], [-s, c, 0], [0, 0, 1]])
    return roll @ np.diag((1, 1, 1) if code[0] == "H" else (-1, 1, -1))


# ---------------------------------------------------------------- the object and its readouts
def readouts(lying="HFS", things=OBJECT):
    """Exact samples s[n, m]: readout n has kx = (n - 32)/FOV, sample m has ky = (m - 32)/FOV. Machine coordinates."""
    k = (np.arange(N) - N // 2) / FOV
    ky, kx = np.meshgrid(k, k)
    kr = np.maximum(np.hypot(kx, ky), 1e-12)
    s = np.zeros((N, N), complex)
    for x, y, r, v in things:
        x, y = x * LYING[lying][0], y * LYING[lying][1]
        s += v * r * j1(2 * PI * kr * r) / kr * np.exp(-2j * PI * (kx * x + ky * y))
    return s


def image(s, sign=1):
    """Pixel [row j, column i]: X = -64 + 2 i grows with the column, Y = -64 + 2 j with the row. sign=-1: wrong exponent."""
    k, r = (np.arange(N) - N // 2) / FOV, (np.arange(N) - N // 2) * D
    e = np.exp(sign * 2j * PI * np.outer(r, k))
    return (e @ s @ e.T).T / FOV**2


def find_marker(pixels):
    """Column and row (from 0, with fractions) of the brightest spot: centre of the pixels above 1.4 water."""
    level = np.where(pixels > 1.4 * np.median(pixels[pixels > .5 * pixels.max()]), pixels, 0)
    j, i = np.indices(pixels.shape)
    return float((i * level).sum() / level.sum()), float((j * level).sum() / level.sum())


# [start: place]
def place(first, orientation, spacing, column, row):
    """Centre of a pixel in patient axes (mm), counted from 0.
    spacing = (distance of rows, distance of columns), as in DICOM."""
    u = np.array(orientation[:3], float)          # direction of a row
    v = np.array(orientation[3:], float)          # direction of a column
    p0 = np.array(first, float)
    return p0 + u * spacing[1] * column + v * spacing[0] * row
# [end: place]


def first_pixel(lying, z_machine):
    """Centre of the first pixel and directions of the image, if the person is said to lie like this."""
    f = np.array(LYING[lying], float)
    first = f * (-FOV / 2, -FOV / 2, z_machine)
    return [float(v) for v in first], [float(f[0]), 0., 0., 0., float(f[1]), 0.]


# ---------------------------------------------------------------- the file
# [start: save]
def save(path, pixels, first, orientation, spacing, lying, thickness=5.0, comment=""):
    """One slice of a TEST OBJECT as a classic DICOM MR image. Returns the data set."""
    from pydicom.dataset import Dataset, FileMetaDataset
    from pydicom.uid import ExplicitVRLittleEndian, MRImageStorage, generate_uid

    slope = float(f"{pixels.max() / 4000:.6g}")                       # one step of the stored whole numbers
    d = Dataset()
    d.file_meta = FileMetaDataset()
    d.file_meta.TransferSyntaxUID = ExplicitVRLittleEndian
    d.SOPClassUID, d.SOPInstanceUID = MRImageStorage, generate_uid()
    d.file_meta.MediaStorageSOPClassUID, d.file_meta.MediaStorageSOPInstanceUID = d.SOPClassUID, d.SOPInstanceUID
    d.StudyInstanceUID, d.SeriesInstanceUID, d.FrameOfReferenceUID = generate_uid(), generate_uid(), generate_uid()
    d.PatientName, d.PatientID, d.Modality = "TEST^OBJECT", "SIMULATED-1", "MR"
    d.QualityControlImage, d.ImageComments = "YES", comment
    d.ImagePositionPatient, d.ImageOrientationPatient = first, orientation
    d.PixelSpacing, d.SliceThickness, d.PatientPosition = list(spacing), thickness, lying
    d.Rows, d.Columns = pixels.shape
    d.SamplesPerPixel, d.PhotometricInterpretation = 1, "MONOCHROME2"
    d.BitsAllocated, d.BitsStored, d.HighBit, d.PixelRepresentation = 16, 16, 15, 0
    d.RescaleSlope, d.RescaleIntercept, d.RescaleType = slope, 0, "US"
    d.PixelData = np.round(pixels / slope).astype("<u2").tobytes()     # first row first, left to right
    d.save_as(path, enforce_file_format=True)
    return d
# [end: save]


# [start: check]
def check(path, drawing, limit=0.5):
    """Marker position from the file alone, against the drawing. Every axis must agree within `limit` mm."""
    import pydicom
    d = pydicom.dcmread(path)
    values = d.pixel_array * float(d.RescaleSlope) + float(d.RescaleIntercept)
    column, row = find_marker(values)
    seen = place(d.ImagePositionPatient, d.ImageOrientationPatient, d.PixelSpacing, column, row)
    return seen, bool(np.all(np.abs(seen - drawing) < limit))
# [end: check]


def through_file(s, lying, z, sign=1, first=None, orientation=None, spacing=(D, D)):
    """Samples -> image -> file in memory -> marker position."""
    f, o = first_pixel(lying, z)
    buf = io.BytesIO()
    save(buf, abs(image(s, sign)), first or f, orientation or o, spacing, lying)
    buf.seek(0)
    return check(buf, MARKER)


# ---------------------------------------------------------------- buffer
def buffer_run(places, count, interval, save_time, pause_start, pause):
    """Readout n (from 1) arrives at n*interval. One program saves them in order and stands still during the pause.
    A place is free again when its readout is saved. Returns rows (time, number, waiting after arrival, lost)."""
    busy, free_at, rows = [], 0.0, []
    for n in range(1, count + 1):
        t = n * interval
        busy = [e for e in busy if e > t + 1e-9]
        if len(busy) >= places:
            rows.append((t, n, len(busy), True))
            continue
        begin = max(t, free_at)
        end = begin + save_time
        if begin >= pause_start - 1e-9 and begin < pause_start + pause:
            end = pause_start + pause + save_time
        elif begin < pause_start < end:
            end += pause
        free_at = end
        busy.append(end)
        rows.append((t, n, len(busy), False))
    return rows


# [start: places]
def places_needed(interval, save_time, pause):
    """Smallest number of places that loses nothing in ONE pause of this length, wherever it falls,
    if the buffer was empty before. All times in the same unit."""
    return math.ceil((pause + save_time) / interval)
# [end: places]


def difference(a, b):
    """Root mean square of the difference of two magnitude images over that of the first."""
    a, b = abs(a), abs(b)
    return float(np.sqrt(((a - b)**2).sum() / (a**2).sum()))


# ---------------------------------------------------------------- output
def png(name, img, top=1.9):
    from PIL import Image
    im = Image.fromarray((255 * np.clip(abs(img) / top, 0, 1)).astype("uint8")).resize((512, 512), Image.BICUBIC)
    buf = io.BytesIO()
    im.save(buf, "PNG")
    path = os.path.join(ROOT, "diagrams", "data", name)
    if not os.path.exists(path) or open(path, "rb").read() != buf.getvalue():
        with open(path, "wb") as fh:
            fh.write(buf.getvalue())


hand = {}


def keep(name, value, unit, note, tag="computed"):
    hand[name] = dict(value=value, unit=unit, note=note, tag=tag, source="companion/ch43/archive.py", retrieved="2026-12-24")


def show(v):
    return "(" + ", ".join(f"{x:.1f}" for x in v) + ")"


def a_labels():
    s = readouts()
    ref = image(s)
    out = []
    png("ch43-right.png", ref)
    for name, order, text in (("reversed", np.arange(N)[::-1], "numbers counted from the other end"),
                              ("shifted", np.roll(np.arange(N), 1), "every number one too large (last one becomes 0)"),
                              ("mixed", np.random.default_rng(43).permutation(N), "numbers lost, random order")):
        im = image(s[order])
        png(f"ch43-{name}.png", im)
        out.append(f"{text}: magnitude differs by {100 * difference(ref, im):.0f} %; from the mirrored image by {100 * difference(np.roll(abs(ref)[:, ::-1], 1, axis=1), im):.1f} %")
    write_output(__file__, "a_labels", out)


def b_buffer():
    out = ["readout every 10 ms, 4 ms to save one, pause from 25 to 75 ms, 4 places", "time  readout  in the buffer after arrival  lost"]
    out += [f"{t:4.0f} {n:6d} {q:12d} {'LOST' if x else ''}" for t, n, q, x in buffer_run(4, 11, 10, 4, 25, 50)]
    out.append(f"places needed for one pause of 50 ms: {places_needed(10, 4, 50)}; to empty 5 waiting readouts: {5 / (1 / 4 - 1 / 10):.0f} ms")
    # curve of the level, continuous model, 3 T while reading
    rate = read("ch38", "clinical_data_rate")
    worst = read("ch38", "computer_delay_largest")
    train = 2 * 224 * 64 * 8 / read("ch16", "clinic_mprage_echo_spacing")
    scan = read("ch44", "volume_raw_bytes")
    out.append(f"3 T while reading {rate / 1e6:.0f} MB/s; {1e3 * worst:.0f} ms: {rate * worst / 1e6:.1f} MB; 2 s: {2 * rate / 1e6:.0f} MB; whole MPRAGE {scan / 1e9:.2f} GB; during its train {train / 1e6:.1f} MB/s")
    out.append(f"bench 0.32 MB/s: 2 s {2 * read('ch36', 'bench_data_rate_per_channel') / 1e6:.2f} MB")
    single = read("ch16", "clinic_mprage_echo_spacing")
    out.append(f"3 T during the train: one readout every {1e3 * single:.0f} ms, one pause of 1.7 s alone would need {1.7 * train / 1e6:.0f} MB")
    for mu in (300, 250, 220):
        out.append(f"emptying after 2 s with {mu} MB/s against {rate / 1e6:.0f}: {2 * rate / (mu * 1e6 - rate):.1f} s")
    for name, size in (("disk-one", 1), ("disk-many", 64)):
        w = np.loadtxt(os.path.join(HERE, "data", name + ".txt"))
        out.append(f"measured: {len(w)} blocks of {size} readout(s) of 64 channels, forced to the disk one by one: median {1e3 * np.median(w):.0f} ms, largest {1e3 * w.max():.0f} ms, on average {size * 229376 * len(w) / w.sum() / 1e6:.0f} MB/s")
        keep(name.replace("-", "_") + "_largest", round(float(w.max()), 3), "s", f"largest of {len(w)} forced writes of {size} readout(s) of 229376 bytes on one busy server; not an upper limit", "data")
    write_output(__file__, "b_buffer", out)
    steps, q = [], 0
    ev = []
    for t, n, k, x in buffer_run(4, 11, 10, 4, 25, 50):
        if not x:
            ev.append((t, 1))
    ends, free = [], 0
    for t, _ in ev:                                                    # saved at: same rule as buffer_run
        b = max(t, free); e = 79 if 25 <= b < 75 else b + 4
        ends.append((e, -1)); free = e
    for t, d in sorted(ev + ends):
        steps += [(t, q), (t, q + d)]; q += d
    write_csv("ch43-level.csv", ("t", "q"), [(0, 0)] + steps + [(115, q)])
    keep("buffer_example", dict(interval_ms=10, save_ms=4, pause_ms=50, places=places_needed(10, 4, 50)), "", "teaching values", "assumed")
    keep("clinical_buffer_choice", "the whole scan in memory", "", "one-by-one writing (47 ms) is slower than the readouts (7 ms); the longest pause seen is no upper limit", "assumed")
    keep("write_order", ["temporary name", "after the last readout: number of readouts and hash", "force to the disk", "read back and compare", "final name", "free the memory"], "", "a file with its final name is never half written", "assumed")
    keep("buffer_rule", "places = (pause + save time)/interval, rounded up", "", "loses nothing in one pause, buffer empty before")
    keep("overflow_rule", ["mark the readout as invalid", "never fill silently", "tell the operator", "write it into the image file"], "", "what has to happen when the buffer is full", "assumed")


def c_lost():
    s = readouts()
    ref = image(s)
    out = []
    for n in (0, 16, 28, 31, 32):
        a = s.copy(); a[n] = 0
        out.append(f"readout {n:2d} (kx = {n - 32:+d} steps) replaced by zero: {100 * difference(ref, image(a)):.1f} %")
        if n in (0, 28):
            png(f"ch43-lost{n}.png", image(a))
    a = s.copy(); a[20:-1] = s[21:]; a[-1] = 0
    out.append(f"readout 20 lost, the rest numbered by arrival: {100 * difference(ref, image(a)):.0f} %")
    png("ch43-arrival.png", image(a))
    a = s.copy(); a[28] = s[27]
    out.append(f"readout 28 lost, old content of the memory (readout 27) used: {100 * difference(ref, image(a)):.1f} %")
    a = s.copy(); a[28] = 0
    out.append(f"values at the marker: right {abs(ref)[26, 47]:.2f}, readout 28 zero {abs(image(a))[26, 47]:.2f}")
    write_output(__file__, "c_lost", out)


def e_file():
    s = readouts()
    buf = io.BytesIO()
    f, o = first_pixel("HFS", 20.)
    d = save(buf, abs(image(s)), f, o, (D, D), "HFS")
    raw = buf.getvalue()
    k = raw.index(bytes((0x28, 0, 0x10, 0)))
    out = [f"file {len(raw)} B, pixels {len(d.PixelData)} B, the rest {len(raw) - len(d.PixelData)} B; starts with 128 bytes and {raw[128:132]}",
           "element Rows: " + " ".join(f"{b:02X}" for b in raw[k:k + 10]),
           f"UID example {len(d.SOPInstanceUID)} characters, root 2.25 or registered: {str(d.SOPInstanceUID)[:16]}..."]
    write_output(__file__, "e_file", out)


def f_values():
    a, b = abs(image(readouts())), abs(image(readouts(things=OBJECT[:-1])))
    out, water = [], []
    for name, top in (("slice with the capsule", a.max()), ("slice without it", b.max())):
        slope = float(f"{top / 4000:.6g}")
        out.append(f"{name}: largest {top:.3f}, slope {slope:.6g}; water 1.00 is stored as {round(1 / slope)}; rounding error at most {slope / 2:.6f}")
        water.append(round(1 / slope))
    out.append(f"stored numbers of the same water differ by {100 * (water[1] / water[0] - 1):.0f} %; a faulty pixel 100 times as bright as water leaves water {4000 // 100} steps")
    write_output(__file__, "f_values", out)


def g_place():
    f, o, sp = (-3, -5, 20), (1, 0, 0, 0, 1, 0), (5, 2)
    p = place(f, o, sp, 3, 2)
    q = place(f, o, sp[::-1], 3, 2)
    out = [f"3 x 4 image, bright pixel column 3 row 2: {show(p)}; spacing exchanged: {show(q)}",
           f"row directed to the right hand: {show(place(f, (-1, 0, 0, 0, 1, 0), sp, 3, 2))}",
           f"bench: column 47 row 26: {show(place((-64, -64, 20), o, (2, 2), 47, 26))}; column 17: {show(place((-64, -64, 20), o, (2, 2), 17, 26))}"]
    s30, c30 = math.sin(PI / 6), math.cos(PI / 6)
    tilt = (1, 0, 0, 0, c30, s30)
    out.append(f"tilted by 30 degree, centre (0, 0, 40), 64 pixels of 2 mm: first {show(place((0, 0, 40), tilt, (2, 2), -32, -32))}, marker column 40 row 20 {show(place((0, 0, 40), tilt, (2, 2), 8, -12))}, normal {np.round(np.cross(tilt[:3], tilt[3:]), 3)}")
    out.append(f"sagittal (0,1,0,0,0,-1): normal {np.cross((0, 1, 0), (0, 0, -1))}")
    out.append(f"256 pixels, 240 mm: N/2 {-120.0}, (N-1)/2 {-127.5 * .9375:.3f}")
    write_output(__file__, "g_place", out)


def errors():
    """Name -> (samples, how the file is written). One fault at a time; the object lies head first, face up."""
    good = readouts()
    f, o = first_pixel("HFS", 20.)
    return [
        ("no error", dict(s=good, lying="HFS", z=20.)),
        ("readouts numbered from the other end", dict(s=good[::-1], lying="HFS", z=20.)),
        ("wrong sign in the exponent", dict(s=good, lying="HFS", z=20., sign=-1)),
        ("first pixel at the centre", dict(s=good, lying="HFS", z=20., first=[0., 0., 20.])),
        ("first pixel at the corner of the frame", dict(s=good, lying="HFS", z=20., first=[-65., -65., 20.])),
        ("x and y with the other sign (NIfTI numbers copied)", dict(s=good, lying="HFS", z=20., first=[64., 64., 20.], orientation=[-1., 0, 0, 0, -1., 0])),
        ("row and column direction exchanged", dict(s=good, lying="HFS", z=20., orientation=o[3:] + o[:3])),
        ("lies face down, sheet says face up", dict(s=readouts("HFP"), lying="HFS", z=20.)),
        ("lies feet first, sheet says head first", dict(s=readouts("FFS"), lying="HFS", z=-20.)),
    ]


def i_answer():
    out = [f"drawing {show(MARKER)}"]
    for name, how in errors():
        p, ok = through_file(**how)
        out.append(f"{name}: {show(p)} {'pass' if ok else 'FAIL'}")
    s = readouts("FFS")
    im = abs(image(s))
    png("ch43-story.png", im)
    c, r = find_marker(im)
    out.append(f"story: marker at column {c:.2f}, row {r:.2f}")
    p, ok = through_file(s, "FFS", -20.)
    out.append(f"story, sheet corrected to feet first: {show(p)} {'pass' if ok else 'FAIL'}; first pixel and directions {first_pixel('FFS', -20.)}")
    buf = io.BytesIO()
    f, o = first_pixel("HFS", -20.)
    save(buf, im[:, ::-1], f, o, (D, D), "HFS"); buf.seek(0)
    out.append(f"story, pixels turned left to right instead: {show(check(buf, MARKER)[0])}")
    f = [-FOV / 2 + D, -FOV / 2, 20.]
    buf = io.BytesIO()
    save(buf, im[:, ::-1], f, [1., 0., 0., 0., 1., 0.], (D, D), "FFS"); buf.seek(0)
    out.append(f"story, pixels, first pixel {show(f)} and row direction turned together: {show(check(buf, MARKER)[0])}")
    codes = [a + b for a in ("HF", "FF") for b in ("S", "P", "DR", "DL")]
    out.append("true position against written position, marker read at:")
    for code in codes[1:]:
        out.append(f"  {code} against HFS: {show(turn('HFS') @ turn(code).T @ np.array(MARKER))}")
    import itertools
    seen = {tuple(np.array(sg) * np.array(MARKER)[list(p)]) for p in itertools.permutations(range(3)) for sg in itertools.product((1, -1), repeat=3)}
    out.append(f"axes exchanged or turned round in all ways: {len(seen)} different positions of the marker")
    write_output(__file__, "i_answer", out)
    keep("position_codes", {c: list(v) for c, v in LYING.items()}, "", "signs of (x, y, z) of the patient against (X, Y, Z) of the machine; X, Y, Z: the axes of somebody head first, face up", "computed")
    keep("position_error_is_rotation", True, "", "a wrong position code never gives a mirror image: determinant +1 for all 64 pairs of eight codes")
    keep("patient_axes", "x to the left hand, y to the back, z to the head", "", "DICOM PS3.3 2026e, C.7.6.2.1.1", "document")
    keep("marker_position", list(MARKER), "mm", "capsule of the simulated test object, patient coordinates", "assumed")
    keep("marker_rule", "a marker on one side; none of its three coordinates is zero, no two have the same size", "", "every exchange or reversal of axes changes its position (48 cases)")
    keep("pixel_to_patient", "first + row direction * column spacing * column + column direction * row spacing * row", "", "columns and rows from 0; Pixel Spacing gives the distance of the rows first", "document")


def m_store():
    tr, ex = 224 * 224, 20 * 250
    vol, cut = read("ch44", "volume_raw_bytes"), 224 * 224 * 120 * 2
    raw2d = 3 * 20 * 224 * 448 * 64 * 8
    img2d = 3 * 20 * tr * 2
    raw, img = vol + raw2d, cut + img2d
    out = [f"MPRAGE: raw {vol / 1e9:.2f} GB, images {cut / 1e6:.1f} MB, ratio {vol / cut:.0f}",
           f"exam MPRAGE + 3 x 20 slices: raw {raw / 1e9:.2f} GB, images {img / 1e6:.1f} MB",
           f"5000 exams a year: raw {raw * ex / 1e12:.1f} TB, images {img * ex / 1e9:.0f} GB = {img * ex / 1e12:.3f} TB; one fifth of raw {raw * ex / 5e12:.1f} TB",
           f"46 TB through 1 Gbit/s (125 MB/s): {raw * ex / 125e6 / 86400:.1f} days",
           f"two disks, 1 million hours each, 24 h to copy: {1e12 / 48 / 8766:.2e} years"]
    write_output(__file__, "m_store", out)
    keep("exam_raw_bytes", raw, "byte", "MPRAGE and three 20-slice protocols of chapter 16, 64 channels, 8 bytes per number")
    keep("exam_image_bytes", img, "byte", "the same exam as images, 2 bytes per pixel, one image per slice")


def main():
    for f in (a_labels, b_buffer, c_lost, e_file, f_values, g_place, i_answer, m_store):
        f()
    keep("row_labels", ["number in k-space from the sequencer", "running number", "time in the body", "valid or not", "channel", "slice, echo, average", "purpose: image, noise, calibration"], "", "stored with each readout", "assumed")
    publish("ch43", hand)


if __name__ == "__main__":
    a = sys.argv[1:]
    if a[:1] == ["--buffer"] and len(a) == 4:
        t, c, p = map(float, a[1:])
        print(f"places needed: {places_needed(t, c, p)}")
    elif a[:1] == ["--check"] and len(a) == 5:
        seen, ok = check(a[1], np.array([float(v) for v in a[2:]]))
        print("marker in the file (mm):", show(seen), "agrees with the drawing" if ok else "DOES NOT AGREE with the drawing")
    elif a:
        sys.exit(__doc__)
    else:
        main()
