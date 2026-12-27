"""Chapter 43: every result by a second route."""
import io
import itertools
import os
import sys

import numpy as np
import pytest

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import archive as a  # noqa: E402
import studio as st  # noqa: E402

M = np.array(a.MARKER)


def test_samples_against_sum_over_points():
    h = .5
    g = np.arange(-64, 64, h) + h / 2
    x, y = np.meshgrid(g, g)
    rho = sum(v * (np.hypot(x - p, y - q) < r) for p, q, r, v in a.OBJECT)
    s = a.readouts()
    for n, m in ((32, 32), (33, 30), (27, 35)):
        d = (rho * np.exp(-2j * np.pi * ((n - 32) * x + (m - 32) * y) / a.FOV)).sum() * h * h
        assert abs(d - s[n, m]) < 3e-3 * abs(s[32, 32])


def test_place_by_hand():
    assert np.allclose(a.place((-3, -5, 20), (1, 0, 0, 0, 1, 0), (5, 2), 3, 2), (3, 5, 20))
    assert np.allclose(a.place((-3, -5, 20), (1, 0, 0, 0, 1, 0), (2, 5), 3, 2), (12, -1, 20))


def test_marker_survives_the_file():
    seen, ok = a.through_file(a.readouts(), "HFS", 20.)
    assert ok and np.abs(seen - M).max() < .1


def test_every_single_error_is_found():
    for name, how in a.errors()[1:]:
        assert not a.through_file(**how)[1], name


def test_story_and_its_two_repairs():
    s = a.readouts("FFS")
    assert np.allclose(a.through_file(s, "HFS", -20.)[0], M * (-1, 1, -1), atol=.1)
    assert a.through_file(s, "FFS", -20.)[1]


def test_lying_codes_are_rotations_and_marker_tells_all_axes():
    assert all(np.prod(f) == 1 for f in a.LYING.values())                    # nobody becomes a mirror image
    seen = {tuple(np.array(g) * M[list(p)]) for p in itertools.permutations(range(3)) for g in itertools.product((1, -1), repeat=3)}
    assert len(seen) == 48
    flat = np.array((30., 0., 20.))
    assert len({tuple(np.array(g) * flat[list(p)] + 0.) for p in itertools.permutations(range(3)) for g in itertools.product((1, -1), repeat=3)}) < 48


def test_all_eight_positions():
    codes = [p + q for p in ("HF", "FF") for q in ("S", "P", "DR", "DL")]
    for c, f in a.LYING.items():
        assert (a.turn(c) == np.diag(f)).all()
    assert all(round(np.linalg.det(a.turn(c) @ a.turn(d).T)) == 1 for c in codes for d in codes)
    # machine Y points to the floor: what is down when somebody lies on the right or left side (x > 0 is left)
    assert (a.turn("HFDR") @ (0, 1, 0))[0] == -1 and (a.turn("HFDL") @ (0, 1, 0))[0] == 1
    assert (a.turn("FFDR") @ (0, 1, 0))[0] == -1 and (a.turn("FFDL") @ (0, 1, 0))[0] == 1
    assert (a.turn("HFDR") @ (0, 0, 1))[2] == 1 and (a.turn("FFDL") @ (0, 0, 1))[2] == -1


def test_turning_pixels_and_labels_together():
    im = abs(a.image(a.readouts("FFS")))[:, ::-1]
    buf = io.BytesIO()
    a.save(buf, im, [-62., -64., 20.], [1., 0, 0, 0, 1., 0], (2., 2.), "FFS"); buf.seek(0)
    assert a.check(buf, M)[1]


def test_phantom_without_capsule_hides_the_turn_but_not_face_down():
    s = a.OBJECT[:-1]
    right = a.readouts("HFS", s)
    assert a.difference(right, a.readouts("FFS", s)) < 1e-12
    assert a.difference(a.image(right), a.image(a.readouts("HFP", s))) > .05


def test_public_reader_agrees():
    """nibabel is a program of other people; its DICOM reader keeps the patient axes of DICOM (left, back, head)."""
    nib = pytest.importorskip("nibabel.nicom.dicomwrappers")
    import pydicom
    buf = io.BytesIO()
    f, o = a.first_pixel("HFS", 20.)
    a.save(buf, abs(a.image(a.readouts())), f, o, (2., 2.), "HFS")
    buf.seek(0)
    w = nib.wrapper_from_data(pydicom.dcmread(buf))
    assert np.allclose((w.affine @ (26, 47, 0, 1))[:3], M, atol=1e-6)


def test_buffer_rule_against_simulation():
    rng = np.random.default_rng(3)
    for _ in range(300):
        interval, pause = rng.integers(5, 20), rng.integers(1, 200)
        save = rng.integers(1, interval)
        need = a.places_needed(interval, save, pause)
        losses = {places: any(r[3] for start in np.arange(10 * interval, 11 * interval + .01, .25)
                              for r in a.buffer_run(places, 90, interval, save, start, pause)) for places in (need, need - 1) if places}
        assert not losses[need]
        assert need == 1 or losses[need - 1]


def test_shifted_numbers_leave_no_trace_in_the_magnitude():
    s = a.readouts()
    b = abs(a.image(np.roll(s, 1, axis=0)))
    assert a.difference(a.image(s), b) < 1e-9


def test_reversed_numbers_give_the_mirror_image():
    s = a.readouts()
    r, m = abs(a.image(s)), abs(a.image(s[::-1]))
    assert np.allclose(m[:, 1:], r[:, 1:][:, ::-1])


def test_lost_readout_energy():
    s = a.readouts(); b = s.copy(); b[28] = 0
    share = (abs(s[28])**2).sum() / (abs(s)**2).sum()
    d = a.image(s) - a.image(b)
    assert abs((abs(d)**2).sum() / (abs(a.image(s))**2).sum() - share) < 1e-12


def test_values_come_back():
    import pydicom
    p = abs(a.image(a.readouts())); buf = io.BytesIO()
    f, o = a.first_pixel("HFS", 20.)
    a.save(buf, p, f, o, (2., 2.), "HFS"); buf.seek(0)
    d = pydicom.dcmread(buf)
    assert np.abs(d.pixel_array * float(d.RescaleSlope) - p).max() <= float(d.RescaleSlope) / 2 * 1.001
    assert d.pixel_array.max() == 4000


def test_studio():
    p = st.read_plan(os.path.join(os.path.dirname(st.__file__), "data", "studio-answer.csv"))
    assert all(x[3] for x in st.tests(p))
    assert all(w >= 0 for _, _, w in st.table(p))
    ok = lambda **k: all(x[3] for x in st.tests(dict(p, **k)))
    assert ok(slice_up=-900, slice_down=500, lobes_up=900, lobes_down=2100, receiver_on=6000, receiver_off=9900, places=8,
              rephase=9.39 * 630 / 1200, prephase=3.67 * 1710 / 1200)
    assert ok(rephase=-5.73, prephase=-6.28)                                  # sign of the opposite direction is accepted
    assert ok(first_x=-64, row_x=1, column=44)                                # columns to the patient's left, pixel 32 at the centre
    assert ok(first_x=-62, row_x=1, column=43)                                # the stored columns turned round
    assert ok(first_y=62, col_y=-1, row=26)
    for bad in (dict(gain_off=600), dict(receiver_on=6400), dict(read_up=6200), dict(places=3), dict(first_x=-64), dict(pulse_start=-500), dict(prephase=6.4),
                dict(lobes_up=700.003), dict(read_down=200000), dict(receiver_off=200000), dict(slice_up=-5000), dict(first_z=15), dict(places=4.5),
                dict(first_x=-64, first_z=15, row_x=1, column=20), dict(first_x=24, column=0), dict(row_x=0, first_x=24)):
        assert not ok(**bad), bad
