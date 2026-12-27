"""How long does the disk take for one readout of 64 channels?  Run it on your own computer:

    python companion/ch43/measure_disk.py            # up to a minute, prints only
    python companion/ch43/measure_disk.py --keep     # also replaces the stored measurement in data/

First blocks of one readout (229376 bytes), then blocks of 64 readouts. Each block is forced to the disk (fsync)
before the next one, 25 s or 3000 blocks. The temporary file is removed afterwards.
"""
import os
import sys
import tempfile
import time

HERE = os.path.dirname(os.path.abspath(__file__))


def run(size, seconds=25, most=3000):
    block, times = os.urandom(2 * 224 * 64 * 8) * size, []
    with tempfile.TemporaryFile(dir=HERE) as f:
        end = time.perf_counter() + seconds
        while len(times) < most and time.perf_counter() < end:
            a = time.perf_counter()
            f.seek(0)
            f.write(block)
            f.flush()
            os.fsync(f.fileno())
            times.append(time.perf_counter() - a)
    return times


def main():
    for name, size in (("disk-one", 1), ("disk-many", 64)):
        times = run(size)
        s = sorted(times)
        print(f"{size} readouts a block, {len(s)} blocks: median {1e3 * s[len(s) // 2]:.1f} ms, largest {1e3 * s[-1]:.0f} ms, "
              f"{size * 0.229376 * len(s) / sum(s):.0f} MB/s")
        if "--keep" in sys.argv:
            with open(os.path.join(HERE, "data", name + ".txt"), "w", encoding="utf-8", newline="\n") as fh:
                fh.writelines(f"{v:.7f}\n" for v in times)


if __name__ == "__main__":
    main()
