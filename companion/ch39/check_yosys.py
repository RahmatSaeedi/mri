"""Chapter 39, optional: the printed circuits in an open synthesis tool, Yosys (about four minutes).

    pip install yowasp-yosys                       # once, in an environment of your own
    python companion/ch39/check_yosys.py           # or: YOSYS=path/to/yosys python ...

1. Yosys reads every file; no warning, no latch, no loop.
2. It turns sequencer.v and gate.v into single gates and registers. This program evaluates ONLY these gates
   and compares the outputs with model.py. minisim.py is not used here; the expected instants are the same.
3. It proves named properties for every table, every wait and every instant of a stop.
Not checked by any of this: the time a signal needs, the place on the chip, the board, metastability.
"""
from __future__ import annotations

import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)
sys.path.insert(0, os.path.dirname(HERE))
from model import END, SAFE, expected, merged  # noqa: E402

FILES = {"counter3.v": ("counter3", "counter3_safe"), "player.v": ("player_stale", "player"), "sequencer.v": ("sequencer",),
         "ramp.v": ("ramp",), "gate.v": ("gate",), "nco.v": ("nco",), "swap.v": ("swap",), "first_start.v": ("first_start",)}

PROOFS = """
module after_stop(input clk, input start, stop, clear, write, input [127:0] row);   // from ANY state, one stop
 wire run, empty, late; wire [95:0] out; sequencer dut(clk, start, stop, clear, write, row, run, out, empty, late);
 reg [1:0] n = 0; reg was = 0; always @(posedge clk) begin if (n != 3) n <= n + 1; was <= stop; end
 always @* begin
  if (n == 0) assume(stop);
  if (n != 0 && !run) assert(out == 96'h2);
  if (n != 0 && out[0]) assert(run);
  if (n >= 2 && was) assert(!run && out == 96'h2);
 end
endmodule
module after_loading(input clk, input start, stop, clear, write, input [127:0] row);   // initial values, no stop
 wire run, empty, late; wire [95:0] out; sequencer dut(clk, start, stop, clear, write, row, run, out, empty, late);
 always @* begin if (!run) assert(out == 96'h2); if (out[0]) assert(run); end
endmodule
module start_length(input clk, input pin, arm, input [31:0] delay, ignore, limit);
 wire start, lost; gate dut(clk, pin, arm, delay, ignore, limit, start, lost);
 reg was = 0, n = 0; always @(posedge clk) begin was <= start; n <= 1; end
 always @* if (n) assert(!(was && start));
endmodule
"""


def tool():
    """Path of the tool, or None."""
    return os.environ.get("YOSYS") or shutil.which("yowasp-yosys") or shutil.which("yosys")


def yosys(script, where):
    p = subprocess.run([tool(), "-p", script], cwd=where, capture_output=True, text=True)
    if p.returncode:
        raise RuntimeError(p.stdout[-1500:] + p.stderr[-1500:])
    return p.stdout + p.stderr


class Gates:
    """Evaluates the netlist: single gates, registers, one memory."""

    def __init__(self, where, file, top, seed=None):
        yosys(f"read_verilog {file}; hierarchy -check -top {top}; proc; opt; memory_collect; opt; simplemap; techmap; "
              f"dfflegalize -cell $_DFF_P_ 01; simplemap; opt_clean; write_json {top}.json", where)
        with open(os.path.join(where, top + ".json"), encoding="utf-8") as fh:
            m = json.load(fh)["modules"][top]
        self.names = {k: x["bits"] for k, x in list(m["netnames"].items()) + list(m["ports"].items())}
        every = [b for x in self.names.values() for b in x] + [b for c in m["cells"].values() for x in c["connections"].values() for b in x]
        self.v = [0] * (1 + max(b for b in every if isinstance(b, int)))
        self.random = random.Random(seed)
        term = lambda b: f"v[{b}]" if isinstance(b, int) else "1" if b == "1" else "0"    # noqa: E731
        comb, regs, self.mem, self.store = [], [], None, {}
        rule = {"AND": "{A}&{B}", "OR": "{A}|{B}", "XOR": "{A}^{B}", "XNOR": "1^{A}^{B}", "NOT": "1^{A}", "MUX": "({B} if {S} else {A})",
                "NAND": "1^({A}&{B})", "NOR": "1^({A}|{B})", "ANDNOT": "{A}&(1^{B})", "ORNOT": "{A}|(1^{B})"}
        for c in m["cells"].values():
            w = c["connections"]
            if c["type"] == "$_DFF_P_":
                regs.append((w["Q"][0], term(w["D"][0])))
            elif c["type"] == "$mem_v2":
                assert int(c["parameters"]["RD_CLK_ENABLE"], 2) == 0 and self.mem is None
                self.mem = w
                comb.append((w["RD_DATA"], "read(v)", [b for b in w["RD_ADDR"] if isinstance(b, int)]))
            else:
                text = rule[c["type"].strip("$_")].format(**{p: term(b[0]) for p, b in w.items() if p != "Y"})
                comb.append((w["Y"], f"v[{w['Y'][0]}] = {text}", [b[0] for p, b in w.items() if p != "Y" and isinstance(b[0], int)]))
        source = {b: i for i, (outs, _t, _u) in enumerate(comb) for b in outs}
        need = [{source[b] for b in uses if b in source} for _o, _t, uses in comb]
        order, done, left = [], set(), set(range(len(comb)))
        while left:
            free = [i for i in left if need[i] <= done]
            if not free: raise RuntimeError("combinational loop")
            order += free; done |= set(free); left -= set(free)
        space = {"read": self.read}
        exec("def wires(v):\n pass\n" + "".join(f" {comb[i][1]}\n" for i in order) + "def new(v):\n return [" + ", ".join(d for _q, d in regs) + "]", space)
        self.wires, self.new, self.regs = space["wires"], space["new"], [q for q, _d in regs]
        for q in self.regs:                                # what a register holds before anything: random, or as written
            self.v[q] = self.random.randint(0, 1) if seed is not None else 0
        if seed is None:
            for x in m["netnames"].values():
                for b, i in zip(x["bits"], reversed(x.get("attributes", {}).get("init", ""))):
                    if i in "01": self.v[b] = int(i)
        self.wires(self.v)

    def number(self, bits): return sum((self.v[b] if isinstance(b, int) else int(b == "1")) << i for i, b in enumerate(bits))
    def __getitem__(self, n): return self.number(self.names[n])

    def read(self, v):
        x = self.store.setdefault(self.number(self.mem["RD_ADDR"]), self.random.getrandbits(128))
        for i, b in enumerate(self.mem["RD_DATA"]): v[b] = x >> i & 1

    def put(self, **inputs):
        for n, x in inputs.items():
            for i, b in enumerate(self.names[n]):
                if isinstance(b, int): self.v[b] = x >> i & 1
        self.wires(self.v)

    def tick(self, **inputs):
        self.put(**inputs)
        new, write = self.new(self.v), None
        if self.mem and self.number(self.mem["WR_EN"][:1]): write = self.number(self.mem["WR_ADDR"]), self.number(self.mem["WR_DATA"])
        for q, d in zip(self.regs, new): self.v[q] = d
        if write: self.store[write[0]] = write[1]
        self.wires(self.v)


A, B, C = 0x10002, 0x20003, 0x30006
DESK = [(0, A), (5, B), (4, C), (6, A), (3, END | SAFE)]


def runs():
    """(table, tick at which each row is written or None, tick of the stop or None); start at tick 4."""
    named = [DESK, [(0, A), (1, B), (1, C), (4, A), (3, END | SAFE)], [(0, A), (5, B), (0, C), (4, A), (3, END | SAFE)], [], DESK[:3],
             DESK[:4] + [(3, END | B)], DESK, DESK, [(7, B), (2, A), (1, END)], [(0, END | B)]]
    out = [(t, None, None) for t in named] + [(DESK, None, s) for s in (4, 5, 11)]
    rng = random.Random(77)
    for _ in range(150):
        t = [(rng.randint(0, 7), rng.choice((A, B, C))) for _ in range(rng.randint(0, 9))]
        if rng.random() < .7: t.append((rng.randint(0, 5), END | rng.choice((SAFE, B))))
        out.append((t, None, rng.randint(4, 40) if rng.random() < .4 else None))
    for _ in range(80):
        t = [(rng.randint(1, 6), rng.choice((A, B, C))) for _ in range(8)] + [(2, END | SAFE)]
        due, last = [5], 5 + t[0][0]
        for w, _o in t[1:]: due.append(last + 1); last += w
        written, p = [], -1
        for d in due: p = max(p + 1, d - rng.choice((1, 2, 2, 2, 3, 4))); written.append(p)
        out.append((t, written, None))
    return out


def play(g, table, written, stop, long=False):
    """One run on the gates; the changes of `out`."""
    g.tick(start=0, stop=0, write=0, clear=1, row=0); g.put(clear=0)
    for w, o in table if written is None else []: g.tick(write=1, row=w << 96 | o)
    for _ in range(3): g.tick(write=0)
    when, seen, now = {t: k for k, t in enumerate(written or [])}, [], g["out"]
    for t in range(sum(max(1, w) for w, _o in table) + 60):
        if g["out"] != now: now = g["out"]; seen.append((t, now))
        k = when.get(t)
        g.tick(start=int(t == 4), stop=int(t == stop), write=int(k is not None), row=0 if k is None else table[k][0] << 96 | table[k][1])
    return seen


def main(print=print):
    where = tempfile.mkdtemp(prefix="ch39-")
    for f in FILES: shutil.copy(os.path.join(HERE, f), where)
    with open(os.path.join(where, "proofs.v"), "w", encoding="utf-8") as fh: fh.write(PROOFS)
    out = [re.search(r"Yosys \d\S*", yosys("help", where)).group()]
    warned = 0
    for f, tops in FILES.items():
        for top in tops:
            log = yosys(f"read_verilog {f}; hierarchy -check -top {top}; proc; opt; check -assert; select -assert-none t:$dlatch* t:$adlatch* t:$_DLATCH*", where)
            warned += log.count("Warning")
    out.append(f"{sum(map(len, FILES.values()))} modules read, warnings {warned}, no latch, no loop")
    log = yosys("read_verilog sequencer.v; synth_xilinx -family xc7 -flatten -noiopad -noclkbuf -top sequencer; tee -o stat.txt stat", where)
    counts = {}
    with open(os.path.join(where, "stat.txt"), encoding="utf-8") as fh:
        for line in fh:
            w = line.split()
            if len(w) >= 2 and w[0].isdigit() and w[1][:3] in ("LUT", "FDR", "FDS", "FDC", "RAM", "CAR"): w = [w[1], w[0]]
            if len(w) >= 2 and w[1].isdigit() and w[0][:3] in ("LUT", "FDR", "FDS", "FDC", "RAM", "CAR"):
                kind = {"LUT": "logic tables", "FDR": "registers", "FDS": "registers", "FDC": "registers", "RAM": "memory blocks", "CAR": "carry cells"}[w[0][:3]]
                counts[kind] = counts.get(kind, 0) + int(w[1])
    out.append("sequencer on a chip of series 7: " + ", ".join(f"{n} {k}" for k, n in sorted(counts.items())))
    todo = runs()
    for seed in (None, 1, 2):                              # as written in the file; two random states before the first stop
        g = Gates(where, "sequencer.v", "sequencer", seed)
        first = (g["out"], g["run"])
        if seed is not None: g.tick(start=0, stop=1, clear=0, write=0, row=0)
        bad = sum(play(g, t, w, s) != merged(expected(t, 4, w, s)) for t, w, s in todo)
        out.append(f"gates, {'initial values' if seed is None else 'random state ' + str(seed)}: before any tick out {first[0]:x}"[:90] + f"; {len(todo)} runs, {bad} differences")
    table = [(int(k > 0), A if k % 2 else B) for k in range(8192)]
    g.tick(stop=1); g.put(stop=0)
    same = play(g, table, None, None) == merged(expected(table, 4))
    out.append(f"full memory without end row: as the rules say {same}; run {g['run']}, empty {g['empty']}, address at rest {g['addr']}")
    g = Gates(where, "gate.v", "gate")
    out.append(f"gate.v: starts and lost flag as in h_gate: {gate(g)}")
    with open(os.path.join(where, "sequencer.v"), encoding="utf-8") as fh: text = fh.read()
    assert text.count("out <= SAFE;") == 1
    with open(os.path.join(where, "broken.v"), "w", encoding="utf-8") as fh: fh.write(text.replace("out <= SAFE;", "out <= q[95:0];"))
    any_state = "setattr -unset init sequencer/w:*; "          # forget the initial values: every state may come first
    for top, files, extra in (("after_stop", "sequencer.v", any_state), ("after_stop", "broken.v", any_state),
                              ("after_loading", "sequencer.v", ""), ("start_length", "gate.v", "")):
        log = yosys(f"read_verilog -formal proofs.v {files}; hierarchy -check -top {top}; proc; {extra}memory_collect; opt; flatten; opt; "
                    f"delete t:$mem_v2; opt_clean; async2sync; chformal -lower; opt; sat -tempinduct -prove-asserts -set-assumes -maxsteps 8", where)
        out.append(f"proof {top}, {files}: " + ("proven" if "SUCCESS!" in log else "NOT PROVEN"))
    shutil.rmtree(where, ignore_errors=True)
    return out


def gate(g):
    edges = [50, 53, 200, 350, 700, 850]
    high = {t for e in edges for t in range(e, e + (2 if e == 50 else 20))}
    g.put(pin=0, arm=0, delay=30, ignore=100, limit=300)
    for _ in range(130): g.tick()
    for i, b in enumerate(g.names["since"]): g.v[b] = 100 >> i & 1
    g.put(arm=1); starts, lost = [], []
    for t in range(1000):
        if g["start"]: starts.append(t)
        if g["lost"]: lost.append(t)
        g.tick(pin=int(t in high))
    return starts == [83, 233, 383, 733, 883] and (lost[0], lost[-1]) == (653, 703)


if __name__ == "__main__":
    if not tool():
        sys.exit("Yosys not found: pip install yowasp-yosys (in an environment of your own), or set YOSYS")
    lines = main()
    print("\n".join(lines))
    if "--write" in sys.argv:
        from bookdata import write_output
        write_output(__file__, "k_yosys", lines)
