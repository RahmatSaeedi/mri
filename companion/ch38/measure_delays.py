"""How late does an ordinary program wake up?  Run it on your own computer:

    python companion/ch38/measure_delays.py                # about 50 s, prints only
    python companion/ch38/measure_delays.py --keep         # also replaces the stored measurement in data/

Start times are planned from ONE zero (row n at n * period), so errors do not add up. The program notes how late
it is when it runs again. It does not see the further way to a cable: driver, card, output.
"""
import os
import platform
import sys
import time

now = time.perf_counter


def by_sleep(target):
    """Ask the operating system to wake us at the planned time."""
    left = target - now()
    if left > 0:
        time.sleep(left)
    return now() - target


def by_watching(target):
    """Sleep until 2 ms before, then look at the clock without a pause."""
    left = target - now() - 2e-3
    if left > 0:
        time.sleep(left)
    while now() < target:
        pass
    return now() - target


def run(wait, count, period):
    zero = now() + period
    return [wait(zero + n * period) for n in range(count)]


def main():
    here = os.path.dirname(os.path.abspath(__file__))
    out = {"rows_sleep": run(by_sleep, 64, 0.5), "sleep": run(by_sleep, 1500, 5e-3), "watch": run(by_watching, 1500, 5e-3)}
    for name, late in out.items():
        s = sorted(late)
        print(name, len(s), "microseconds: median %.1f  95%% %.1f  99%% %.1f  largest %.1f" % tuple(
            1e6 * s[min(len(s) - 1, int(q * len(s)))] for q in (.5, .95, .99, 1)))
    print(platform.system(), platform.release(), "Python", platform.python_version(), "clock step %g s" % time.get_clock_info("perf_counter").resolution)
    if "--keep" in sys.argv:
        for name, late in out.items():
            with open(os.path.join(here, "data", f"late-{name}.txt"), "w", encoding="utf-8", newline="\n") as fh:
                fh.write("".join(f"{1e6 * x:.1f}\n" for x in late))


if __name__ == "__main__":
    main()
