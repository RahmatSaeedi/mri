"""What the sequencer has to do, written without looking at the Verilog: no ticks are simulated here,
only the instants of the events are calculated. minisim.py plays the Verilog; both must agree."""
from __future__ import annotations

SAFE = 0x2
END = 1 << 15


# [start: spec]
def expected(table, start, written=None, stop=None):
    """Changes of the outputs: (tick, value, reason). Rows: (wait, outputs).
    written[k]: tick in which row k is handed over (None: long before)."""
    written = written or [-9] * len(table)
    changes, last = [], None
    for k in range(len(table) + 1):
        ready = (start if k == 0 else last) + 1    # the row must be there now
        if k == len(table) or written[k] + 2 > ready:
            changes.append((ready + 1, SAFE, "empty"))
            break
        wait, out = table[k]
        last = ready + wait if k == 0 else last + max(wait, 1)
        if out & END:
            changes.append((last + 1, SAFE, "end"))
            break
        changes.append((last + 1, out, "row"))
    if stop is not None and stop + 1 <= changes[-1][0]:
        changes = [c for c in changes if c[0] <= stop] + [(stop + 1, SAFE, "stop")]
    return changes
# [end: spec]


def merged(changes):
    """Only what a wire shows: a row that repeats the old outputs is no change."""
    out, now = [], SAFE
    for t, v, _ in changes:
        if v != now:
            out.append((t, v)); now = v
    return out


# ---------------------------------------------------------------- hesitation of a register
def failures_per_start(window, tick, settle, tau):
    """Probability that an edge at a random instant leaves the register undecided after `settle`."""
    import math
    return window / tick * math.exp(-settle / tau)
