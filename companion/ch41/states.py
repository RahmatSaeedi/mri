"""Chapter 41: the control program as a table of states, a simulated console, and the search through all orders of events.

OldControl    the program of the opening scene
CheckTop      its first repair: a series whose largest signal stands at the end is refused
FirstStates   its second repair: named states, run number on the answers of pulses only
Control       the complete repair: run number on every message of the console, object change in every state

A message is what the console sends: the answer of a pulse, "table ended", "outputs off". Every message carries the number
of the run it belongs to, may come late, may be overtaken, may never come, and may come twice.

    python companion/ch41/states.py             the afternoon, once with each program, and the stored results of the search
    python companion/ch41/states.py --short     shortest order that breaks a rule of Control, up to 9 events (seconds)
    python companion/ch41/states.py --search    the search itself (some minutes), writes expected/e_orders.txt and orders.json
"""
from __future__ import annotations

import json
import math
import os
import sys
import time
from functools import lru_cache

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
sys.path.insert(0, HERE)
from bookdata import write_output  # noqa: E402

SERIES = tuple(range(2000, 32001, 2000))


# [start: table]
IDLE, CALIB, READY, RUN, STOPPING, FAULT = (
    "idle", "calibrating", "ready", "running", "stopping", "fault")

NEXT = {                                   # (state, event): next state
    (IDLE, "start"): CALIB,                (READY, "start"): RUN,
    (CALIB, "series good"): READY,         (CALIB, "series bad"): FAULT,
    (RUN, "table ended"): READY,           (READY, "new object"): IDLE,
    (CALIB, "new object"): STOPPING,       (RUN, "new object"): STOPPING,
    (CALIB, "stop"): STOPPING,             (RUN, "stop"): STOPPING,
    (CALIB, "no message"): FAULT,          (RUN, "no message"): FAULT,
    (STOPPING, "outputs off"): IDLE,       (STOPPING, "no message"): FAULT,
    (FAULT, "cause removed"): STOPPING,
}

def step(state, event):
    """Next state, and whether the program knows this pair.
    An interlock leads to the fault state from everywhere."""
    if event == "interlock":
        return FAULT, True
    return NEXT.get((state, event), state), (state, event) in NEXT
# [end: table]


EVENTS = ("start", "new object", "stop", "series good", "series bad", "table ended", "outputs off", "no message", "interlock", "cause removed")
STATES = (IDLE, CALIB, READY, RUN, STOPPING, FAULT)


@lru_cache(maxsize=None)
def fitted(points):
    import numpy as np
    from prescan import sine_fit
    n, s = zip(*points)
    n90 = sine_fit(n, s, np.arange(n[0], 2 * n[-1] + n[0] / 160, n[0] / 80))
    return n90 if n[0] < n90 < n[-1] else None


def calibration_number(points):
    """Sine through all points {number: signal}; None if its top is not inside the series."""
    return fitted(tuple(sorted(points.items())))


class Program:
    """What all programs and the simulated console share.
    truth: the right calibration number of object 0, 1, 0, 1, ...; on: run whose outputs the console has switched on (None: off)."""

    def __init__(self, series, truth):
        self.series, self.truth = tuple(series), truth
        self.object, self.on, self.messages = 0, None, ()
        self.run, self.queue, self.points, self.number = 0, (), {}, None
        self.log, self.scan = [], None

    def copy(self):
        c = object.__new__(type(self))
        c.__dict__.update(self.__dict__)
        c.points, c.log, c.scan = dict(self.points), [], None
        return c

    def signal(self, n):
        return round(abs(math.sin(math.pi / 2 * n / self.truth[self.object])), 6)

    # ---- the console
    def send(self):
        """The console plays the next pulse; its answer is under way."""
        n, self.queue = self.queue[0], self.queue[1:]
        self.messages += (("answer", self.run, n, self.signal(n), False),)
        if not self.queue:
            self.on = None

    def table_end(self):
        """The console has played the whole table of the scan."""
        self.messages += (("table ended", self.on),)
        self.on = None

    def arrive(self, i, twice=False):
        m = self.messages[i]
        self.messages = self.messages[:i] + ((m[:-1] + (True,),) if twice else ()) + self.messages[i + 1:]
        if m[0] == "answer":
            self.answer(m[1], m[2], m[3])
        else:
            if m[0] == "outputs off" and self.on == m[1]:
                self.on = None
            self.report(m[0], m[1])

    def console_stop(self):
        self.queue = ()
        self.messages += (("outputs off", self.run),)

    # ---- what the operator does
    def new_object(self):
        self.object = 1 - self.object

    def shows_off(self):
        """True if the screen says that nothing is switched on."""
        raise NotImplementedError

    def operator(self):
        return ["start", "stop", "new object"]

    def events(self, room):
        """Everything that can happen next. room: largest number of messages under way."""
        out = [(e,) for e in self.operator()]
        full = len(self.messages) >= room
        if self.queue and self.sending() and not full:
            out.append(("send",))
        if self.playing() and not full:
            out.append(("table end",))
        for i, m in enumerate(self.messages):
            if m not in self.messages[:i]:
                out.append(("arrives", i))
                if m[0] == "answer" and not m[-1]:
                    out.append(("arrives and will come again", i))
        return out

    def do(self, e):
        if e[0] == "send":
            self.send()
        elif e[0] == "table end":
            self.table_end()
        elif e[0].startswith("arrives"):
            self.arrive(e[1], e[0] != "arrives")
        else:
            getattr(self, e[0].replace(" ", "_"))()

    def key(self):
        """Condition without the absolute run number: only 'this run' and 'an older run' matter."""
        new = lambda r: r == self.run                                                   # noqa: E731
        return (getattr(self, "state", None), getattr(self, "calibrated", None), getattr(self, "scanning", None), self.object,
                None if self.on is None else new(self.on), self.queue, tuple(sorted(self.points.items())), getattr(self, "count", None), self.number,
                tuple(sorted((m[0], new(m[1])) + m[2:] for m in self.messages)))


class OldControl(Program):
    """No name for its state: a list of pulses still to send, the number of answers under way and a mark `calibrated`."""

    def __init__(self, *a):
        super().__init__(*a)
        self.calibrated = self.scanning = False

    def playing(self):
        return self.scanning and self.on is not None

    def sending(self):
        return True

    def shows_off(self):
        return False                                            # it never says so

    def start(self):
        if self.scanning or self.queue:
            return
        self.run += 1
        self.on = self.run
        if self.calibrated:
            self.scanning, self.scan = True, self.number
            self.log.append(f"scan started, number {self.number}")
        else:
            self.queue, self.points = self.series, {}
            self.log.append("calibration started")

    def new_object(self):
        super().new_object()
        if not (self.scanning or self.queue):
            self.calibrated = False

    def stop(self):
        self.queue, self.scanning, self.on = (), False, None
        self.log.append("stopped")

    def under_way(self):
        return any(m[0] == "answer" for m in self.messages)

    def good(self):
        return True

    def answer(self, run, n, signal):
        self.points[n] = signal
        if not self.queue and not self.under_way() and not self.scanning:      # nothing left: so the series is finished
            self.number = max(self.points, key=self.points.get)
            self.calibrated = self.good()
            self.log.append(f"calibration finished, number {self.number}")

    def report(self, event, run):
        if event == "table ended" and self.scanning:
            self.scanning = False
            self.log.append("scan finished")


class CheckTop(OldControl):
    def good(self):
        return self.number != max(self.points)


class Control(Program):
    """The complete repair."""
    table = staticmethod(step)

    def __init__(self, *a):
        super().__init__(*a)
        self.state = IDLE

    def playing(self):
        return self.state == RUN and self.on == self.run

    def sending(self):
        return self.state == CALIB

    def shows_off(self):
        return self.state in (IDLE, READY)

    def operator(self):
        out = super().operator() + ["interlock"]
        if self.state in (CALIB, RUN, STOPPING):
            out.append("no message")
        if self.state == FAULT:
            out.append("cause removed")
        return out

    # [start: go]
    def go(self, event):
        self.state, known = self.table(self.state, event)
        self.log.append((event, self.state) if known else (event, "ignored"))
        if known and self.state in (IDLE, STOPPING, FAULT):
            self.number = None                       # no calibration is valid here
        if known and self.state in (STOPPING, FAULT):
            self.console_stop()                      # again after a fault
        return known

    def start(self):
        if self.go("start"):
            self.run += 1                            # calibration or scan: a new run
            self.begin()

    def report(self, event, run):                    # "outputs off", "table ended"
        if run == self.run:
            self.go(event)
    # [end: go]

    def begin(self):
        self.on = self.run
        if self.state == CALIB:
            self.queue, self.points = self.series, {}
        else:
            self.scan = self.number

    def stop(self):
        self.go("stop")

    def new_object(self):
        super().new_object()
        self.go("new object")

    def interlock(self):
        self.go("interlock")

    def no_message(self):
        self.go("no message")

    def cause_removed(self):
        self.go("cause removed")

    # [start: answer]
    def answer(self, run, n, signal):
        if self.state != CALIB or run != self.run:
            self.log.append(("answer of run", run, "thrown away"))
            return
        self.points[n] = signal                      # the same answer twice: no harm
        if len(self.points) == len(self.series):
            self.number = calibration_number(self.points)      # sine, all points
            self.go("series good" if self.number else "series bad")
    # [end: answer]


OLD_NEXT = {k: v for k, v in NEXT.items() if k not in ((CALIB, "new object"), (RUN, "new object"), (CALIB, "no message"), (RUN, "no message"))}
OLD_NEXT[(FAULT, "cause removed")] = IDLE


def first_step(state, event):
    if event == "interlock":
        return FAULT, True
    return OLD_NEXT.get((state, event), state), (state, event) in OLD_NEXT


class FirstStates(Control):
    """States, and a run number that is compared for the answers of pulses only; answers are counted."""
    table = staticmethod(first_step)

    def __init__(self, *a):
        super().__init__(*a)
        self.count = 0

    def operator(self):
        return [e for e in super().operator() if e != "no message" or self.state == STOPPING]

    def begin(self):
        super().begin()
        self.count = 0

    def report(self, event, run):
        self.go(event)

    def answer(self, run, n, signal):
        if self.state != CALIB or run != self.run:
            return
        self.points[n] = signal
        self.count += 1
        if self.count == len(self.series):
            self.number = calibration_number(self.points)
            self.go("series good" if self.number else "series bad")


def broken(c):
    """Rule 1: a scan starts only with the calibration number of THIS object. Rule 2: 'idle' and 'ready' only while the outputs are off."""
    if c.scan is not None and abs(c.scan - c.truth[c.object]) > .02:
        return "number"
    if c.shows_off() and c.on is not None:
        return "outputs"
    return None


def name(e, c):
    if e[0].startswith("arrives"):
        m = c.messages[e[1]]
        return f"{m[0]}{' ' + str(m[2]) if m[0] == 'answer' else ''} (run {m[1]}) {e[0]}"
    return e[0]


SMALL, TRUTH = (1, 2, 3, 4), (2, 3)


def search(cls, length, room, seconds=1e9, series=SMALL, truth=TRUTH, skip=()):
    """All orders of events up to `length`. Orders that lead to the same condition are followed once and counted with their number.
    An order ends at its first broken rule. Returns a list of (length, orders kept, orders broken so far, conditions) and the shortest broken orders."""
    t0 = time.time()
    c = cls(series, truth)
    layer, seen = {c.key(): [c, 1, ()]}, {c.key()}
    bad, short, table = 0, {}, []
    for k in range(1, length + 1):
        new = {}
        for c, many, path in layer.values():
            for e in c.events(room):
                if e[0] in skip:
                    continue
                d = c.copy()
                d.do(e)
                if len(d.messages) > room:
                    continue
                rule = broken(d)
                if rule:
                    bad += many
                    if rule not in short:
                        short[rule] = path + (name(e, c),)
                    continue
                q = d.key()
                if q in new:
                    new[q][1] += many
                else:
                    new[q] = [d, many, path + (name(e, c),)]
        layer = new
        fresh = len(layer.keys() - seen)
        seen |= layer.keys()
        table.append((k, sum(x[1] for x in layer.values()), bad, len(seen), fresh))
        if time.time() - t0 > seconds:
            break
    return table, short


def closure(cls, room, series=SMALL, truth=TRUTH, limit=3_000_000):
    """Every condition that can be reached by any number of events. Returns (conditions, longest shortest way, broken rule or None, complete?)."""
    c = cls(series, truth)
    seen, front, depth = {c.key()}, [c], 0
    while front and len(seen) < limit:
        depth += 1
        new = []
        for c in front:
            for e in c.events(room):
                d = c.copy()
                d.do(e)
                if len(d.messages) > room:
                    continue
                if broken(d):
                    return len(seen), depth, broken(d), False
                q = d.key()
                if q not in seen:
                    seen.add(q)
                    new.append(d)
        front = new
    return len(seen), depth - 1, None, not front


def story(cls, late=.3):
    """The afternoon: object 1, start, three pulses, stop 0.2 s after the third, its answer 0.3 s after it, start."""
    c = cls(SERIES, (19600, 22000))
    c.new_object()
    c.start()
    for k in range(3):
        c.send()
        if k < 2:
            c.arrive(0)
    c.stop()
    c.arrive(0)
    if c.messages:
        c.arrive(0)
    c.start()
    while c.queue:
        c.send()
        c.arrive(0)
    if c.scan is None:
        c.start()
    c.table_end()
    c.arrive(0)
    return c


def run_search():
    from concurrent.futures import ProcessPoolExecutor
    out, store = [f"series of {len(SMALL)} pulses; right numbers {TRUTH[0]} and {TRUTH[1]}, in turn; at most 5 messages under way"], {}
    with ProcessPoolExecutor(6) as pool:
        jobs = [(n, cls, pool.submit(search, cls, 14, 5)) for n, cls in (("old", OldControl), ("top", CheckTop), ("first", FirstStates), ("complete", Control))]
        whole = [(room, pool.submit(closure, Control, room)) for room in (2, 3, 4)]
        for n, cls, j in jobs:
            table, short = j.result()
            store[n] = {"table": table, "short": {k: list(v) for k, v in short.items()}}
            out.append(f"{n}: length, orders without a broken rule, orders stopped at a broken rule, conditions, new ones")
            out += ["   " + "  ".join(f"{x:>14,}" for x in row) for row in table]
            for k, v in short.items():
                out.append(f"   shortest against rule '{k}', {len(v)} events: " + "; ".join(v))
        for room, j in whole:
            store[f"closure {room}"] = j.result()
            n, depth, rule, done = store[f"closure {room}"]
            out.append(f"complete program, any number of events, at most {room} messages under way: {n:,} conditions, the farthest after {depth} events, broken rule {rule}, search complete {done}")
    write_output(__file__, "e_orders", out)
    with open(os.path.join(HERE, "expected", "orders.json"), "w", encoding="utf-8", newline="\n") as f:
        json.dump(store, f, indent=1)


def main():
    out = []
    for cls in (OldControl, CheckTop, FirstStates, Control):
        c = story(cls)
        out += [cls.__name__] + [f"   {x if isinstance(x, str) else ', '.join(map(str, x))}" for x in c.log] + [f"   number of the scan: {c.number if c.scan is None else c.scan}"]
    dots = sum((s, e) not in NEXT and e != "interlock" for s in STATES for e in EVENTS)
    out.append(f"table of states: {len(STATES)} states x {len(EVENTS)} events = {len(STATES) * len(EVENTS)} cells; {len(NEXT)} arrows, the interlock in {len(STATES)}, {dots} without a change")
    write_output(__file__, "d_story", out)


def run_short():
    table, short = search(Control, 9, 4)
    print(f"{table[-1][1]:,} orders of {table[-1][0]} events without a broken rule")
    for rule, order in short.items():
        print(f"broken rule '{rule}', {len(order)} events: " + "; ".join(order))


if __name__ == "__main__":
    run_search() if "--search" in sys.argv else run_short() if "--short" in sys.argv else main()
