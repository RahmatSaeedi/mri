"""Opening story of chapter 58: a simulated bench machine with one built-in fault, its test sheet and its image.

    python companion/ch58/machine.py

The amplifier of the bore axis keeps the voltage of a 10 milliohm resistor equal to the command.
In the faulty amplifier that resistor has the wrong temperature coefficient.
Every number of the story comes from here; nothing was measured on a real machine.
"""
import math
import os
import sys

os.environ.setdefault("OPENBLAS_NUM_THREADS", "2")
import numpy as np

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bookdata import constant, publish, read, write_csv, write_output  # noqa: E402

GRADIENT = read("ch20", "bench_readout_gradient")            # T/m
EFFICIENCY = read("ch29", "bench_bore_efficiency")           # T/m/A
HEAT = read("ch31", "bench_amplifier_heat_stir")             # W, mean in the transistors
SCAN = read("ch16", "bench_stir_scan_time")                  # s
SINK_R, SINK_C = 5.0, 270.0                                  # K/W and J/K, assumed heat sink
GOOD, FAULTY = 110e-6, 1400e-6                               # 1/K: data sheets give up to 110 and up to 1500 ppm/K
SENSE = 0.010                                                # ohm at 25 C
HALF = 0.080                                                 # m, place of the two tubes
WARM = 4 * SCAN                                              # s, four scans one after the other
COLD = 60.0                                                  # s after switching on
RESISTOR_U, METER_U = 0.0015, 0.0013                         # assumed relative standard uncertainties of the outside resistor and the voltmeter
READ_U = round(math.hypot(RESISTOR_U, METER_U), 3)           # 0.2 % together


# [start: loop]
def warming(t):
    """Temperature rise of heat sink and resistor, t seconds after the sequence began."""
    return HEAT * SINK_R * (1 - math.exp(-t / (SINK_R * SINK_C)))


def current(command, rise, coefficient):
    """True current: the loop keeps resistance times current at the cold value."""
    return command / (1 + coefficient * rise)


def own_monitor(true_current, rise, coefficient):
    """What the amplifier reports: voltage of ITS OWN resistor over the cold resistance."""
    return true_current * SENSE * (1 + coefficient * rise) / SENSE


def outside_reading(true_current):
    """A second, known resistor away from the heat sink: it stays at room temperature."""
    return true_current
# [end: loop]


def field_at_tubes(axis="x_mm"):
    """Shimmed field of chapter 27 at -80 and +80 mm on one axis, in tesla; x is the bore, y points up."""
    path = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "ch27", "field_map_shimmed.csv")
    d = np.genfromtxt(path, delimiter=",", names=True)
    out = []
    others = [n for n in ("x_mm", "y_mm", "z_mm") if n != axis]
    for x in (-1000 * HALF, 1000 * HALF):
        i = np.where((d[axis] == x) & (d[others[0]] == 0) & (d[others[1]] == 0))[0][0]
        out.append(d["shimmed_mT"][i] / 1000)
    return out


def profile(gain, sign=1, n=128, view=0.256, seed=58, noise=0.004, fill=8):
    """Projection of two tubes (diameter 16 mm) from a simulated readout with the true gradient."""
    gamma = constant("proton_gyromagnetic_ratio") / (2 * math.pi)
    r = np.linspace(-0.008, 0.008, 81)
    weight = np.sqrt(np.clip(0.008**2 - r**2, 0, None))
    b = field_at_tubes()
    mean = sum(b) / 2
    time = (np.arange(n) - n // 2) / (gamma * GRADIENT * view)
    s = np.zeros(n, complex)
    for place, field in ((-HALF, b[0]), (HALF, b[1])):
        f = gamma * (sign * GRADIENT * gain * (place + r) + field - mean)
        s += np.exp(2j * np.pi * np.outer(time, f)) @ weight
    rng = np.random.default_rng(seed)
    s = s / abs(s).max() + noise / math.sqrt(n) * (rng.normal(size=n) + 1j * rng.normal(size=n))
    s = np.pad(s * np.hanning(n), (fill - 1) * n // 2)                     # finer drawing points, not finer detail
    m = fill * n
    x = np.arange(-m // 2, m // 2) * view / m * sign
    y = abs(np.fft.fftshift(np.fft.fft(np.fft.ifftshift(s))))
    k = np.argsort(x)
    return x[k], y[k] / y.max()


def distance(x, y):
    """Distance of the middles of the two tubes (between their edges at half height), in metres."""
    c = []
    for side in (x < 0, x > 0):
        a, h = x[side], y[side]
        k = np.where(h > 0.5 * h.max())[0]
        i, j = k[0], k[-1]
        half = 0.5 * h.max()
        left = a[i] - (h[i] - half) / (h[i] - h[i - 1]) * (a[i] - a[i - 1])
        right = a[j] + (h[j] - half) / (h[j] - h[j + 1]) * (a[j + 1] - a[j])
        c.append((left + right) / 2)
    return c[1] - c[0]


def distance_simple(gain, sign=1, axis="x_mm"):
    """Second route: two points, no image."""
    b = field_at_tubes(axis)
    return 2 * HALF * gain + sign * (b[1] - b[0]) / GRADIENT


def sheet(coefficient):
    """Four readings of the gradient, in mT/m: cold and warm, own monitor and outside resistor."""
    command = GRADIENT / EFFICIENCY
    out = {}
    for name, t in (("cold", COLD), ("warm", WARM)):
        d = warming(t)
        i = current(command, d, coefficient)
        out[name] = tuple(1e3 * EFFICIENCY * v for v in (own_monitor(i, d, coefficient), outside_reading(i)))
    return out


def smallest_caught(limit, u, demand):
    """Relative error that is refused with 97.7 per cent, and the rise of temperature coefficient it needs."""
    e = limit + 2 * u
    return e, e / warming(WARM)


def main():
    rows = []
    for m in range(0, 61):
        d = warming(60 * m)
        g = [1e3 * GRADIENT / (1 + c * d) for c in (GOOD, FAULTY)]
        rows.append((m, round(d, 2), *[round(v, 4) for v in g], 10.0))
    write_csv("ch58-warm.csv", ("minute", "rise", "good", "faulty", "monitor"), rows)
    good, bad = sheet(GOOD), sheet(FAULTY)
    gain = {k: v[1] / 10 for k, v in bad.items()}
    x, cold = profile(gain["cold"])
    _, warm = profile(gain["warm"], seed=59)
    write_csv("ch58-profile.csv", ("x", "cold", "warm"), [(round(1000 * a, 2), round(b, 4), round(c, 4)) for a, b, c in zip(x, cold, warm)])
    dist = {(k, s): 1000 * distance(*profile(gain[k], s, seed=58 + n)) for n, (k, s) in enumerate((("cold", 1), ("warm", 1), ("cold", -1), ("warm", -1)))}
    healthy = 1000 * distance(*profile(good["warm"][1] / 10, seed=63))
    b = field_at_tubes()
    lines = [f"field at -80 and +80 mm: {1e3 * b[0]:.4f} {1e3 * b[1]:.4f} mT, difference {1e6 * (b[1] - b[0]):+.2f} uT, {1e6 * (b[1] - b[0]) / b[0]:+.0f} ppm",
             f"four scans {WARM:.0f} s = {WARM / 60:.1f} min; warming {warming(COLD):.2f} K and {warming(WARM):.2f} K; final {HEAT * SINK_R:.1f} K, tau {SINK_R * SINK_C:.0f} s",
             "gradient, mT/m: own monitor, outside resistor",
             *[f"  {n} {k}: {v[0]:.3f} {v[1]:.3f}" for n, s in (("healthy", good), ("faulty", bad)) for k, v in s.items()],
             f"command current {GRADIENT / EFFICIENCY:.2f} A, faulty warm {GRADIENT / EFFICIENCY * gain['warm']:.2f} A",
             "distance of the tubes, mm: image, two points",
             *[f"  {k}, polarity {s:+d}: {v:.2f} {1000 * distance_simple(gain[k], s):.2f}" for (k, s), v in dist.items()],
             f"  repaired, warm: {healthy:.2f} {1000 * distance_simple(good['warm'][1] / 10):.2f}",
             f"voltage of the outside 10 milliohm resistor: {10 * GRADIENT / EFFICIENCY:.1f} mV cold, {10 * GRADIENT / EFFICIENCY * gain['warm']:.1f} mV warm"]
    limit = 0.01 - 2 * READ_U
    e, c = smallest_caught(limit, READ_U, 0.01)
    lines += [f"acceptance limit {100 * limit:.2f} %, smallest error caught in 97.7 % of tests {100 * e:.2f} %, coefficient {1e6 * c:.0f} ppm/K",
              f"after 2 min and 20 min of the sequence the faulty error is {100 * (current(1, warming(120), FAULTY) - 1):.2f} and {100 * (current(1, warming(1200), FAULTY) - 1):.2f} %"]
    up = [1000 * distance_simple(good["warm"][1] / 10, s, "y_mm") for s in (1, -1)]
    minus = 1 / (1 - FAULTY * warming(WARM))
    lines += [f"tubes across the bore (y), sound amplifier of that axis, warm: {up[0]:.1f} mm, other polarity {up[1]:.1f}, mean {sum(up) / 2:.1f}; a wrong clock would give {160 * gain['warm']:.1f}",
              f"coefficient -1400 ppm/K: current {100 * (minus - 1):+.2f} %, distance {1000 * distance_simple(minus):.1f} mm",
              f"error of the faulty warm distance {160 - dist[('warm', 1)]:.1f} mm"]
    write_output(__file__, "a_story", lines)
    def rec(value, unit, note, tag="computed", source="companion/ch58/machine.py", retrieved="2026-12-24"):
        return {"value": value, "unit": unit, "note": note, "tag": tag, "source": source, "retrieved": retrieved}
    publish("ch58", {
        "demand_length": rec(4.0, "mm", "largest error of the distance of two tubes 160 mm apart along the bore, bench; own demand of the group, one voxel", "assumed", "chapter 58"),
        "limit_magnet_pair": rec(15.0, "uT", "largest field difference between -80 and +80 mm on the bore axis, 300 ppm, readout 10 mT/m", "assumed", "error budget of chapter 58"),
        "limit_gradient_change": rec(1.0, "%", "largest change of the bore gradient after its calibration, warm or cold", "assumed", "error budget of chapter 58"),
        "acceptance_gradient_change": rec(round(100 * limit, 2), "%", "limit 1 % less two standard uncertainties of 0.2 %, outside resistor, after 40 min of the sequence"),
        "fault_warm_gradient_error": rec(round(100 * (gain["warm"] - 1), 2), "%", "simulated current-sense resistor of 1400 ppm/K, after four scans"),
        "fault_warm_length": rec(round(dist[("warm", 1)], 1), "mm", "simulated image, true distance 160 mm"),
    })


if __name__ == "__main__":
    main()
