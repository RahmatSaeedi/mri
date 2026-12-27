"""Second routes for chapter 48. No test compares with a clock: stored measurements are compared with each other."""
import json
import os
import random
import re
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "4")
import numpy as np  # noqa: E402
import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(os.path.dirname(HERE), "ch39")]
import chain  # noqa: E402
import results  # noqa: E402
from chain import COILS, LINES, Prepared, after_middle, first_program, order, picture, scan, sensitivity, tube_place, weights  # noqa: E402
from minisim import load  # noqa: E402


@pytest.fixture(scope="module")
def s():
    return sensitivity()


@pytest.fixture(scope="module")
def m():
    return results.measured()


@pytest.mark.parametrize("r", [1, 2, 4])
def test_two_programs_give_the_picture(s, r):
    raw, lines = scan(7.0, r, s=s, speed=0)
    a, b = first_program(raw, s, r), Prepared(s, r)(raw, lines)
    assert abs(a - picture(7.0)).max() < 1e-6            # against the drawing, not against a program
    assert abs(a - b).max() < 3e-6


def test_line_by_line_is_the_same(s):
    raw, lines = scan(0, 4, "last", s)
    p, q = Prepared(s, 4), Prepared(s, 4)
    for i in range(len(lines)):
        p.line(lines[i] // 4, raw[i].T)
    assert abs(p.finish() - q(raw, lines)).max() < 1e-6


def test_weights_undo_the_folding(s):
    w = weights(s.astype(complex), 4)
    a = s.reshape(COILS, 4, LINES // 4, 128)
    for y, x in ((0, 0), (5, 64), (31, 100)):
        assert np.allclose(w[:, :, y, x] @ a[:, :, y, x], np.eye(4), atol=1e-9)


def test_order_and_waiting():
    assert after_middle(1, "linear") == 63 * 4 + 2 == 254
    assert after_middle(4, "linear") == 15 * 4 + 2 == 62
    assert after_middle(4, "last") == 2 and order(4, "last")[-1] == 64
    assert sorted(order(4, "last")) == sorted(order(4, "linear"))


def test_tube_place(s):
    assert tube_place(picture(13.0), 10) == pytest.approx(13, abs=0.2)
    raw, lines = scan(0, 4, "last", s)
    assert -1.3 < tube_place(Prepared(s, 4)(raw, lines)) < -0.7


def test_cable_and_share_by_hand():
    assert results.RAW == 128 * 256 * 32 * 8 == 8388608
    assert results.CABLE == pytest.approx(67.1, abs=0.02)


def test_story_numbers(m):
    """The conclusions of the text, from the stored measurement."""
    t = {k: results.timeline(m, *a) for k, a in {"scene": ("scene", 1, "linear", True), "card": ("scene_card", 1, "linear", True),
         "linear": ("quarter_linear", 4, "linear", False), "last": ("quarter_last", 4, "last", False)}.items()}
    assert round(sum(t["scene"])) == 1177 and round(sum(t["card"])) == 861
    assert 16.5 < t["scene"][2] / t["card"][2] < 17.5
    share = t["scene"][2] / sum(t["scene"])
    assert sum(t["scene"]) / sum(t["card"]) == pytest.approx(1 / (1 - share + share / 16.8), rel=.01)
    # goal 200 ms for the largest age, by the place of the tube
    assert m["live_quarter_linear_age_place"]["max"] + 128 > 200 > m["live_quarter_last_age_place"]["max"] + 128
    assert 62 + 0.5 + 1000 / 60 + 128 > 200              # middle line in the middle: too late without any calculation
    # clock and place agree when the middle line lies in the middle of the scan
    for k in ("scene", "scene_card", "quarter_linear"):
        assert abs(m[f"live_{k}_age_clock"]["mean"] - m[f"live_{k}_age_place"]["mean"]) < 1
    assert 18 < m["live_quarter_last_age_place"]["mean"] - m["live_quarter_last_age_clock"]["mean"] < 22


def test_queue(m):
    q = m["live_quarter_first_series"]
    slope = np.polyfit(range(len(q) - 5), q[5:], 1)[0]
    assert 100 < slope < 125 and q[-1] > 8000
    # a queue by hand: service 240, arrival 128
    free, ages = 0, []
    for i in range(75):
        free = max(free, i * 128) + 240; ages.append(free - i * 128)
    assert ages[-1] - ages[0] == 74 * 112


def test_memory_and_threads(m):
    med = lambda k: m[k]["median"]  # noqa: E731
    assert 9 < med("ratio_4096") < 13 and 2 < med("ratio_4112") < 4
    assert m["ratio_4096"]["min"] > m["ratio_4112"]["max"]           # outside the scatter
    assert 1.5 < med("parts_transform_far") / med("parts_transform_close") < 2.5
    f = med("threads_sum") / med("threads_1")
    for k in (2, 4, 8):
        assert med("threads_1") / med(f"threads_{k}") < 1 / (f + (1 - f) / k)
    a = np.ones((64, 64), np.float32)
    import measure
    assert measure.by_rows(a) == measure.by_columns(a) == 4096


def test_columns_share_few_places():
    """Why 4096 is special: places (sets) of the cache used by the 4096 bundles of one column. 512 KB, 8 per set."""
    def sets(row): return len({(i * row * 4 // 64) % 1024 for i in range(4096)})
    assert sets(4096) == 4 and sets(4112) == 1024        # 32 bundles of 4096 fit, or all


def test_sliding_window(s):
    raw = np.array([chain.one_line(k, picture(50 * ((k - 64) * 4 - (512 if k >= 96 else 0)) / 1000), s) for k in range(128)])
    assert 126 - tube_place(Prepared(s, 1)(raw)) / 50 * 1000 == pytest.approx(126, abs=6)
    raw = np.array([chain.one_line(k, picture(50 * (k - 64) * 4 / 1000), s) for k in range(128)])
    assert np.allclose(raw, scan(0, 1, s=s)[0], atol=1e-4)


def test_later_than_seen(m):
    """What one late image does to the goal of 200 ms."""
    last = m["live_quarter_last_age_place"]["max"] + 128
    calc = m["live_quarter_last_after_last_sample"]
    assert last < 200 < last + 44
    assert 2 + calc["max"] + 1000 / 60 + 20 + 128 == pytest.approx(193, abs=1)


def test_batch_line(m):
    b = np.array([1, 2, 4, 8]); t = np.array([m[f"card_r4_b{k}_all"]["median"] for k in b])
    slope, start = np.polyfit(b, t, 1)
    assert slope == pytest.approx(1.3, abs=.05) and start == pytest.approx(3.7, abs=.2)
    assert abs(start + slope * b - t).max() < 0.8


def test_single_precision_swallows_one():
    assert np.float32(16777216) + np.float32(1) == np.float32(16777216)
    assert np.float64(16777216) + 1 == 16777217


def test_circuit_against_whole_numbers():
    c, rnd = load(os.path.join(HERE, "combine.v")), random.Random(48)
    for size in (900, 6000, 32767):
        for n in (1, 2, 7, 32):
            a = [(rnd.randint(-size, size), rnd.randint(-size, size)) for _ in range(n)]
            w = [(rnd.randint(-size, size), rnd.randint(-size, size)) for _ in range(n)]
            got, ticks = results.pixel(c, a, w)
            assert got == results.rule(a, w) and ticks == 2
    low = [(-32768, -32768)] * 32                        # the ends of the scale
    assert results.pixel(c, low, low)[0] == results.rule(low, low) == (0, 32767)
    mixed = [(-32768, 32767)] * 32
    assert results.pixel(c, low, mixed)[0] == results.rule(low, mixed)


def test_circuit_without_a_pause():
    """Two pixels directly one after the other: the second starts from zero."""
    c, seen = load(os.path.join(HERE, "combine.v")), []
    for a, last in ((8192, 0), (8192, 1), (4096, 0), (4096, 1), (0, None), (0, None)):
        c.tick(valid=int(last is not None), last=last or 0, a_re=a, a_im=0, w_re=16384, w_im=0)
        if c["done"]:
            seen.append(c["re"])
    assert seen == [8192, 4096]


def test_old_circuit_took_the_wrong_bits():
    """Old module: 16 highest of 40 bits. Sixteen products 0.5 * 0.0625 (mean of 0.5) should give 0.5."""
    acc = 16 * 16384 * 2048
    assert acc / 2 ** 30 == 0.5 and acc >> 24 == 32      # 32 of 32768: a five-hundredth of the right value


def test_transforms_against_the_exact_sum():
    f = results.field(16); t = (np.arange(256) + .5) * results.READ / 256
    b, c = results.table(12, f, t)
    exact = np.exp(-2j * np.pi * t[:, None, None] * f[None] / 1000)
    e = abs(np.einsum("lt,lyx->tyx", b, c) - exact)
    assert np.sqrt((e ** 2).mean()) < 1e-3 and e.max() < 1e-2      # largest at the ends of the readout
    assert 1e-4 < results.h_field()[3][12] < 3e-4 and results.h_field()[3][10] < 3e-3


def test_card_against_processor(s):
    pytest.importorskip("pyopencl")
    from card import Card
    for r in (1, 4):
        raw = np.stack([scan(x, r, s=s)[0] for x in (0, 20)])
        got = Card(s, r, 2)(raw)
        for k in range(2):
            assert abs(got[k] - Prepared(s, r)(raw[k])).max() < 3e-6


def test_handover_and_stored_file(m):
    with open(os.path.join(HERE, "expected", "handover.json"), encoding="utf-8") as fh:
        h = json.load(fh)
    h = h.get("values", h)
    assert h["chain_oldest_image"]["value"] == [1177, 861, 210, 169]
    assert not re.search("gfx|radeon|ryzen", json.dumps(m).lower())
