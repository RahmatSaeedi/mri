import math
import os
import re
import sys

import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path[:0] = [HERE, os.path.join(HERE, "..")]
import program as P  # noqa: E402
from bookdata import read  # noqa: E402

ROOT = os.path.join(HERE, "..", "..")
printed = lambda n: " ".join(open(os.path.join(HERE, "expected", n + ".txt"), encoding="utf-8").read().split())  # noqa: E731


def test_small_network_by_hand():
    plan = {"a": (3, (), "x"), "b": (4, ("a",), "x"), "c": (9, ("a",), "y"), "d": (2, ("b", "c"), "x")}
    assert P.ends(plan) == {"a": 3, "b": 7, "c": 12, "d": 14}
    assert P.chain(plan, "d") == ["a", "c", "d"]
    assert P.slack(plan, "d") == {"d": 0, "c": 0, "b": 5, "a": 0}


@pytest.mark.parametrize("plan", [P.OLD, P.NEW, P.PHONE_FIRST, P.NIGHT])
def test_nobody_does_two_things_at_once(plan):
    t = P.schedule(plan)
    for person in "NCST":
        mine = sorted(t[k] for k in plan if person in plan[k][2])
        assert all(a[1] <= b[0] for a, b in zip(mine, mine[1:])), person


@pytest.mark.parametrize("plan", [P.OLD, P.NEW])
def test_slack_is_what_it_says(plan):
    """A task made longer by its slack does not move the end; one second more does."""
    end = P.ends(plan)["out"]
    for name, s in P.slack(plan, "out").items():
        assert P.ends(plan, **{name: plan[name][0] + s})["out"] == end
        assert P.ends(plan, **{name: plan[name][0] + s + 1})["out"] == end + 1


def test_both_ways_give_the_longest_chain():
    """Sum along the chain = end time, and no other chain is longer (all chains listed)."""
    def chains(plan, n):
        return [c + [n] for b in plan[n][1] for c in chains(plan, b)] or [[n]]
    for plan in (P.OLD, P.NEW, P.PHONE_FIRST, P.NIGHT):
        sums = [sum(plan[k][0] for k in c) for c in chains(plan, "out")]
        assert max(sums) == P.ends(plan)["out"] == sum(plan[k][0] for k in P.chain(plan, "out"))


def test_printed_story():
    h = lambda k: read("ch66", k)  # noqa: E731
    assert [h(k) for k in ("old_out", "new_out", "old_connect", "new_connect", "new_lock", "team_arrival", "phone_first_out")] == [157, 52, 172, 70, 57, 100, 72]
    assert h("share_within_60") == .36 and h("field_at_18_percent") == .28 and h("bench_nut_torque") == .09 and h("bench_nut_torque_repulsion") == .6
    out = lambda plan, **s: P.ends(plan, **s)["out"]  # noqa: E731
    assert out(P.OLD, table=5) == 157 and out(P.OLD, trolley=5) == 137 and out(P.OLD, travel=45) == 127
    assert out(P.NEW, trolley=8) == 50 and out(P.NEW, travel=200) == 52 and out(P.OLD, travel=200) == 282
    assert "out 5/50/95 % 53 62 73" in printed("h_random") and "new, trolley 8 s: median 58, up to 60 s 63 %" in printed("h_random")
    assert "out 5/50/95 % 154 181 218" in printed("h_random")


def test_values_of_other_chapters():
    assert read("ch24", "time_to_20mT_button") == 23 and read("ch65", "story_time_18_nose") == 13 and read("ch65", "story_time_alarm") == 17
    assert read("ch31", "clinical_hard_stop")[1] == pytest.approx(1.7e-4, abs=2e-6)
    assert read("ch31", "clinical_soft_stop")[1] == pytest.approx(2.45e-3, abs=2e-5)
    assert 60 * math.log(2600 / 50) == pytest.approx(237, abs=.5)
    assert read("ch26", "bench_magnet_largest_cut_force") == pytest.approx(614, abs=.5)
    assert P.screw(614) == pytest.approx(.61, abs=.005) and P.screw(87) == pytest.approx(.087, abs=.001)


def test_ring_force_changes_sign():
    """The table is read again from the output of chapter 26, where + = repulsion."""
    text = open(os.path.join(HERE, "..", "ch26", "expected", "g_forces.txt"), encoding="utf-8").read()
    row = [int(x) for x in re.search(r"^\s+-154 +(.*)$", text, re.M)[1].split()]
    assert row == [-P.PULL[g] for g in (50, 20, 10, 5, 0)] and row[0] > 0 > row[-1]
    assert "+ = repulsion" in text and "9/10: 614" in " ".join(text.split())


def test_what_survives_other_spreads():
    rows = re.findall(r"factor (.*?): old (\d+), new (\d+) \(\d+ to \d+\), ratio ([\d.]+), new up to 60 s (\d+) %", printed("h_random"))
    assert len(rows) == 6 and min(float(x[3]) for x in rows) > 2.5
    assert {(x[2], x[4]) for x in rows} >= {("62", "36"), ("53", "99"), ("77", "3")}
    assert "night, nothing: median 84; near+fixed: median 64, later than 72 s 12 %" in printed("h_random")

def test_threshold_and_drills():
    p = P.threshold(20)
    assert (1 - p) == pytest.approx(20 * p) and p == pytest.approx(.048, abs=.001)
    for n in (3, 14, 30, 59):
        assert P.upper(n) == pytest.approx(1 - .05 ** (1 / n), abs=1e-9)
    p = P.upper(14, 1)
    assert (1 - p) ** 14 + 14 * p * (1 - p) ** 13 == pytest.approx(.05)
    assert .77**7 == pytest.approx(.16, abs=.001) and .94**7 == pytest.approx(.65, abs=.003)


def test_night_table():
    rows = {(): (72, 77, 100, 122), ("third",): (52, 57, 100, 70), ("alarm", "near"): (50, 55, 83, 100),
            ("alarm", "fixed"): (55, 60, 83, 78), ("near", "fixed"): (55, 60, 100, 78)}
    for c, want in rows.items():
        e = P.night(c)
        assert (e["out"], e["lock"], e["travel"], e["connect"]) == want


@pytest.mark.parametrize("name", ["ch66-answer", "ch66-net"])
def test_figures_show_the_program(name):
    tex = open(os.path.join(ROOT, "diagrams", name + ".tex"), encoding="utf-8").read()
    if name == "ch66-net":
        t = P.ends(P.OLD)
        got = {m[0]: tuple(map(int, m[1:])) for m in re.findall(r"\\job\{\w\}\{(\w+)\}\{\d+\}\{\d+\}\{[^}]*\}\{(\d+)\+(\d+)=(\d+)\}", tex)}
        assert set(got) == set(P.OLD)
        assert all(got[k] == (t[k] - P.OLD[k][0], P.OLD[k][0], t[k]) for k in got)
        return
    lanes = {33: ("N", P.OLD), 23: ("C", P.OLD), 13: ("S", P.OLD), 3: ("T", P.OLD), -14: ("N", P.NEW), -24: ("C", P.NEW), -34: ("S", P.NEW), -44: ("T", P.NEW)}
    got = {}
    for lane, a, b, style in re.findall(r"^  \\task\{(-?\d+)\}\{(\d+)\}\{(\d+)\}\{(\w+)\}", tex, re.M):
        got.setdefault(int(lane), []).append((float(a), float(b), style == "crit"))
    for lane, (person, plan) in lanes.items():
        t, c = P.schedule(plan), P.chain(plan, "out")
        want = sorted((*t[k], k in c) for k in plan if person in plan[k][2] and not (k == "meet" and person == "T"))
        assert sorted(got[lane]) == want, lane


def test_examples_and_exercises():
    power = {"call": (5, (), "N"), "free": (10, ("call",), "N"), "light": (30, ("call",), "C"), "pull": (20, ("free", "light"), "N"), "out": (15, ("pull",), "NC")}
    out = lambda **s: P.ends(power, **s)["out"]  # noqa: E731
    assert (out(), out(light=8), out(light=8, free=4)) == (70, 50, 48)
    fire = lambda expert: max(420, max(30 + 23, expert) + 60)  # noqa: E731
    assert fire(600) == 660 and fire(120) == 420
    child = {"call": (4, (), "N"), "with": (10, ("call",), "C"), "table": (15, ("call",), "N"), "carry": (12, ("table",), "N"), "door": (5, ("with", "carry"), "N")}
    assert P.ends(child) == {"call": 4, "with": 14, "table": 19, "carry": 31, "door": 36} and P.slack(child, "door")["with"] == 17
    assert P.ends(P.OLD, trolley=5, travel=45)["out"] == 107 and P.ends(P.OLD, travel=0)["out"] == 82
    assert P.upper(12) == pytest.approx(.22, abs=.002) and P.upper(59) == pytest.approx(.05, abs=.001) and .94**14 == pytest.approx(.42, abs=.001)
    # one failure for every choice of the studio
    f = lambda plan=P.NIGHT, **s: tuple(P.ends(plan, **s)[k] for k in ("out", "connect"))  # noqa: E731
    assert f() == (72, 122) and f(P.NEW, bag=60) == (52, 100)                                # third: absent, dead defibrillator
    assert f(phone=43, trolley=8) == (78, 128) and f(phone=3) == (55, 105)                   # alarm+near
    assert f(phone=43, bag=3) == (95, 118) and P.ends(P.NIGHT, phone=43)["travel"] == 123    # alarm+fixed
    assert f(bag=3) == (72, 95) and f(trolley=8) == (55, 105)                                # near+fixed


def test_night_leaves_nobody_without_compressions():
    """After the exit N has no other task: free to press without a break."""
    assert all("N" not in v[2] for k, v in P.NIGHT.items() if v[1] and P.schedule(P.NIGHT)[k][0] >= P.ends(P.NIGHT)["out"])
