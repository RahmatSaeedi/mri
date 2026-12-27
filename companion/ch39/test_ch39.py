"""Chapter 39: the printed Verilog against rules written without it."""
import math
import os
import random
import sys

import numpy as np
import pytest

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
import firmware as f  # noqa: E402
from minisim import Module  # noqa: E402
from model import END, SAFE, expected, failures_per_start, merged  # noqa: E402


def small(body, ports="input wire clk, input wire [3:0] x, output reg [3:0] y"):
    return Module(f"module m ({ports}); {body} endmodule")


def test_reader_registers_change_together():
    s = Module(f.source("swap.v")); s.v.update(a=3, b=9)
    s.tick()
    assert (s["a"], s["b"]) == (9, 3)
    m = small("reg [3:0] z; always @(posedge clk) begin z <= x; y <= z; end")
    m.tick(x=5); assert m["y"] == 0
    m.tick(x=7); assert m["y"] == 5


def test_reader_widths_and_refusals():
    m = small("always @(posedge clk) y <= x + 4'd9;")
    m.tick(x=12); assert m["y"] == 5
    with pytest.raises(SyntaxError):
        small("always @(posedge clk) if (x + 4'd1 > y) y <= x;")
    with pytest.raises(SyntaxError):
        small("wire signed [3:0] g = x; always @(posedge clk) if (g > x) y <= x;")
    with pytest.raises(RuntimeError):
        small("wire a = !b; wire b = !a;")


def test_counter_table_of_the_page():
    c = Module(f.source("counter3.v"), "counter3")
    seen = []
    for _ in range(9):
        seen.append((c["n"], c["hit"], c["lamp"])); c.tick()
    assert seen[4:7] == [(4, 0, 0), (5, 1, 0), (0, 0, 1)]


def test_sequencer_against_rules_random():
    rng = random.Random(1)
    for _ in range(300):
        n = rng.randint(0, 9)
        table = [(rng.randint(0, 7), rng.choice((f.A, f.B, f.C))) for _ in range(n)]
        if rng.random() < .7:
            table.append((rng.randint(0, 5), END | rng.choice((SAFE, f.B))))
        stop = rng.randint(6, 40) if rng.random() < .4 else None
        got, s = f.drive(table, stop=stop)
        assert got == merged(expected(table, 4, None, stop)), (table, stop)
        assert s["out"] == SAFE and not s["run"]


def test_flags():
    assert f.drive([])[1]["empty"] == 1
    _, s = f.drive([(0, f.A), (5, f.B), (0, f.C), (3, END)]); assert s["late"] == 1 and s["empty"] == 0
    _, s = f.drive(f.DESK); assert s["late"] == 0 and s["empty"] == 0


def test_every_fault_is_found_and_the_right_circuit_passes():
    ts = f.tests()
    assert all(t(None) for t in ts.values())
    for k in f.FAULTS:
        assert any(not t(f.broken(k)) for t in ts.values()), k
    missed = [k for k in f.FAULTS if ts["ordinary table"](f.broken(k))]
    assert len(missed) == 6


def test_jump_over_waiting_changes_nothing():
    t = [(3, f.A), (90, f.B), (70, f.C), (40, END)]
    assert f.drive(t)[0] == f.drive(t, leap=True)[0]


def test_old_engine_stops_after_first_event():
    text = open(os.path.join(f.HERE, "expected", "c_memory.txt"), encoding="utf-8").read()
    assert "1 fired" in text


def test_ramp_slope_both_ways():
    r = Module(f.source("ramp.v")); r.set(target=-1000); last = 0
    for _ in range(3000):
        r.tick(); assert abs(r["value"] - last) <= 1; last = r["value"]
    assert last == -1000
    assert abs(51538 / 65536 * (0.01 / 32767) / 8e-9 - 30) < 1e-3


def test_hesitation_by_trying():
    """An undecided voltage grows as exp(t/tau): late decisions counted, against the formula."""
    rng = np.random.default_rng(2)
    tau, tick, window = 47., 8000., 200.                   # ps; a wide window, so that it can be counted
    for settle in (0., 50., 100.):
        x = np.abs(rng.uniform(-tick / 2, tick / 2, 4_000_000))
        late = np.mean(x < window / 2 * np.exp(-settle / tau))
        assert abs(late / failures_per_start(window, tick, settle, tau) - 1) < .03


def test_gate():
    out = " ".join(f.gate_story())
    assert "[33, 33, 33, 33, 33]" in out


def test_part_of_a_changing_number():
    old, new = 7, 8
    mix = {(old & ~m) | (new & m) for m in range(16)}
    assert len(mix) == 16
    gray = lambda n: n ^ n >> 1                            # noqa: E731
    assert all(bin(gray(n) ^ gray((n + 1) % 16)).count("1") == 1 for n in range(16))
    assert math.isclose(2**32 * 8e-9, 34.36, rel_tol=1e-3)


def test_safe_from_the_first_moment():
    s = Module(f.source("sequencer.v"))
    assert s["out"] == SAFE and s["run"] == 0
    s.tick(start=1); s.tick(start=0); s.tick()             # a start before anything was written
    assert s["out"] == SAFE and s["run"] == 0 and s["empty"] == 1


def test_address_at_rest_is_one_past_the_end_row():
    _, s = f.drive(f.DESK)
    assert s["addr"] == len(f.DESK)


def test_phase_of_one_and_of_two_starts():
    rng = random.Random(3)
    same = {round(f.start_phase(f.F_CLIN, 1e-8, rng, "one common start"), 6) for _ in range(300)}
    two = [f.start_phase(f.F_CLIN, 1e-8, rng, "two starts") for _ in range(300)]
    assert len(same) == 1
    assert abs(math.degrees(max(two) - min(two)) - 99.84) < .02


def test_gates_of_a_synthesis_tool():
    """Optional: needs Yosys (check_yosys.py says how); skipped without it."""
    import check_yosys
    if not check_yosys.tool():
        pytest.skip("Yosys is not installed")
    out = "\n".join(check_yosys.main())
    assert out.count("243 runs, 0 differences") == 3 and out.count(": proven") == 3 and "NOT PROVEN" in out
