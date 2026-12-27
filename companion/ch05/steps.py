"""Chapter 5: differential equations and step methods.
Run it to write every number and every plot of the chapter:

    python companion/ch05/steps.py

Only the standard library is used. Precession is clockwise seen from +z: rate -i 2 pi df.
"""
from __future__ import annotations

import cmath
import math
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import constant, read, write_csv, write_output  # noqa: E402

TWO_PI = 2 * math.pi
POWER, LOSS, CAP = 20.0, 0.5, 200.0            # W, W/K, J/K: small gradient coil (A-100)
TAU, U_END = CAP / LOSS, POWER / LOSS          # 400 s, 40 K
MASS, SPRING, FORCE = 50.0, 50e3, 5.0          # kg, N/m, N: sprung platform and shaker (A-101)
W0 = math.sqrt(SPRING / MASS)
SENSOR = 0.5                                   # s, time constant of the glued sensor (A-102)
D, THICK, U_COIL = 1.1e-7, 0.010, 20.0         # m2/s, m, K: plastic plate (A-103)
ALPHA_CU = 0.0039                              # 1/K, of the value at 20 C (A-104)
AIR, KAPPA = 10.0, 0.193                       # W/(m2 K), W/(m K): loss of the sensor side, plastic (A-105)
SIGMA_CU = 5.80e7                              # S/m at 20 C, nbs1966copper, as in chapters 7 and 8 (A-104)
COPPER = 396 / (8890 * 389)                    # m2/s, heat diffusivity from the values of NIST and NBS


# [start: method]
def euler(f, t, u, h):
    return u + h * f(t, u)


def midpoint(f, t, u, h):
    return u + h * f(t + h / 2, u + h / 2 * f(t, u))


def rk4(f, t, u, h):
    k1 = f(t, u)
    k2 = f(t + h / 2, u + h / 2 * k1)
    k3 = f(t + h / 2, u + h / 2 * k2)
    k4 = f(t + h, u + h * k3)
    return u + h / 6 * (k1 + 2 * k2 + 2 * k3 + k4)

# [end: method]


def run(method, f, u, h, n):
    """n steps of length h from t = 0; returns all n + 1 values."""
    out = [u]
    for k in range(n):
        out.append(method(f, k * h, out[-1], h))
    return out


def coil_slope(t, u):
    return (POWER - LOSS * u) / CAP


def coil(t, u0=0.0):
    return U_END + (u0 - U_END) * math.exp(-t / TAU)


def damped(z, s):
    """Free motion from y = 1 at rest; s = w0 t. Closed form for every damping ratio."""
    if z < 1:
        q = math.sqrt(1 - z * z)
        return math.exp(-z * s) * (math.cos(q * s) + z / q * math.sin(q * s))
    if z == 1:
        return math.exp(-s) * (1 + s)
    q = math.sqrt(z * z - 1)
    a, b = -z + q, -z - q
    return (b * math.exp(a * s) - a * math.exp(b * s)) / (b - a)


def damped_by_steps(z, s, n=4000):
    """Second route: the two first-order equations y' = v, v' = -y - 2 z v, by RK4."""
    y, v, h = 1.0, 0.0, s / n
    g = lambda y, v: (v, -y - 2 * z * v)  # noqa: E731
    for _ in range(n):
        a = g(y, v)
        b = g(y + h / 2 * a[0], v + h / 2 * a[1])
        c = g(y + h / 2 * b[0], v + h / 2 * b[1])
        d = g(y + h * c[0], v + h * c[1])
        y += h / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0])
        v += h / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1])
    return y


def settle(z, level=0.02, top=300.0, n=150000):
    """Last time (in w0 t) at which |y| is still above the level."""
    last = 0.0
    for k in range(n):
        s = top * k / n
        if abs(damped(z, s)) > level:
            last = s
    return last


def gain(x, z):
    """Amplitude at frequency x = w / w0, in units of the static displacement."""
    return 1 / complex(1 - x * x, 2 * z * x)


def driven(z, x, s_end, n):
    """Displacement from rest under cos(x s), in units of the static one, by RK4."""
    y = v = 0.0
    h, out = s_end / n, [(0.0, 0.0)]
    g = lambda s, y, v: (v, math.cos(x * s) - y - 2 * z * v)  # noqa: E731
    for k in range(n):
        s = k * h
        a = g(s, y, v)
        b = g(s + h / 2, y + h / 2 * a[0], v + h / 2 * a[1])
        c = g(s + h / 2, y + h / 2 * b[0], v + h / 2 * b[1])
        d = g(s + h, y + h * c[0], v + h * c[1])
        y += h / 6 * (a[0] + 2 * b[0] + 2 * c[0] + d[0])
        v += h / 6 * (a[1] + 2 * b[1] + 2 * c[1] + d[1])
        out.append((s + h, y))
    return out


R = {"euler": lambda z: 1 + z, "midpoint": lambda z: 1 + z + z * z / 2,
     "rk4": lambda z: 1 + z + z ** 2 / 2 + z ** 3 / 6 + z ** 4 / 24,
     "implicit": lambda z: 1 / (1 - z), "trapezoid": lambda z: (1 + z / 2) / (1 - z / 2)}


def limit(name, direction, top=10.0):
    """Largest x with |R(x direction)| <= 1, all smaller x included (scan, then bisection)."""
    f, x = R[name], 0.0
    while x < top and abs(f((x + 1e-3) * direction)) <= 1 + 1e-12:
        x += 1e-3
    a, b = x, x + 1e-3
    for _ in range(50):
        m = (a + b) / 2
        a, b = (m, b) if abs(f(m * direction)) <= 1 + 1e-13 else (a, m)
    return a


def boundary(name, n=360):
    """Closed curve |R| = 1 round the region: outermost crossing on rays from a point inside."""
    centre = {"euler": -1.0, "rk4": -1.0}[name]
    pts = []
    for k in range(n + 1):
        d, a = cmath.exp(1j * TWO_PI * k / n), 0.0
        b = next(r for r in (0.002 * i for i in range(5000)) if abs(R[name](centre + r * d)) > 1)
        a = b - 0.002
        for _ in range(40):
            m = (a + b) / 2
            a, b = (m, b) if abs(R[name](centre + m * d)) <= 1 else (a, m)
        pts.append(centre + a * d)
    return pts


# [start: plate]
def plate(slices, dt, t_end, held=1.0):
    """Plate from cold; x = 0 is held at `held`, no heat leaves at x = THICK."""
    dx = THICK / slices
    r = D * dt / dx ** 2
    u = [held] + [0.0] * slices
    rows = [(0.0, u)]
    for k in range(round(t_end / dt)):
        new = u[:]
        for j in range(1, slices):
            new[j] = u[j] + r * (u[j - 1] - 2 * u[j] + u[j + 1])
        new[-1] = u[-1] + 2 * r * (u[-2] - u[-1])
        u = new
        rows.append(((k + 1) * dt, u))
    return r, rows
# [end: plate]


def plate_with(slices, dt, t_end, left=lambda t: 1.0, loss=0.0):
    """The same grid with a coil side that changes in time and heat loss `loss` (W/m2K) at the far side."""
    dx = THICK / slices
    r, bi = D * dt / dx ** 2, loss * dx / KAPPA
    u = [left(0.0)] + [0.0] * slices
    rows = [(0.0, u)]
    for k in range(round(t_end / dt)):
        new = [left((k + 1) * dt)] + u[1:]
        for j in range(1, slices):
            new[j] = u[j] + r * (u[j - 1] - 2 * u[j] + u[j + 1])
        new[-1] = u[-1] + 2 * r * (u[-2] - u[-1] - bi * u[-1])
        u = new
        rows.append(((k + 1) * dt, u))
    return rows


def floor_gain(x, z):
    """Amplitude of the platform over that of a shaking floor."""
    return abs(complex(1, 2 * z * x) * gain(x, z))


def euler_steps(error):
    """Smallest number of Euler steps to 400 s with at most this error."""
    n = 1
    while abs(U_END * (1 - 1 / n) ** n - U_END / math.e) > error:
        n += 1
    return n


def theta_plate(slices, dt, t_end, theta, held=1.0):
    """The same plate; share theta of the new slopes (1 implicit Euler, 1/2 Crank-Nicolson).
    A tridiagonal system is solved in every step (Thomas algorithm)."""
    dx = THICK / slices
    r, n = D * dt / dx ** 2, slices
    u, rows = [0.0] * n, []
    rows.append((0.0, [held] + u))
    for k in range(round(t_end / dt)):
        full = [held] + u
        rhs, a, b, c = [], [], [], []
        for j in range(1, n + 1):
            left = full[j - 1]
            if j < n:
                lap, lo, up = left - 2 * full[j] + full[j + 1], 1.0, 1.0
            else:
                lap, lo, up = 2 * (left - full[j]), 2.0, 0.0
            rhs.append(full[j] + (1 - theta) * r * lap + (theta * r * lo * held if j == 1 else 0.0))
            a.append(-theta * r * lo); b.append(1 + 2 * theta * r); c.append(-theta * r * up)  # noqa: E702
        for j in range(1, n):
            w = a[j] / b[j - 1]
            b[j] -= w * c[j - 1]
            rhs[j] -= w * rhs[j - 1]
        u = [0.0] * n
        u[-1] = rhs[-1] / b[-1]
        for j in range(n - 2, -1, -1):
            u[j] = (rhs[j] - c[j] * u[j + 1]) / b[j]
        rows.append(((k + 1) * dt, [held] + u))
    return r, rows


def series(x, t, thick=THICK, terms=200):
    """Second route: exact solution of the plate as a sum of decaying sine shapes."""
    s = 0.0
    for m in range(terms):
        k = (2 * m + 1) * math.pi / (2 * thick)
        s += 2 / (k * thick) * math.sin(k * x) * math.exp(-D * k * k * t)
    return 1 - s


def delay(x=THICK, level=1 / U_COIL, thick=THICK):
    """Time at which the exact solution reaches the level at x."""
    a, b = 0.5, 1e5
    for _ in range(80):
        m = (a + b) / 2
        a, b = (m, b) if series(x, m, thick) < level else (a, m)
    return a


def crossing(rows, level=1 / U_COIL, j=-1):
    for (t0, u0), (t1, u1) in zip(rows, rows[1:]):
        if u0[j] < level <= u1[j]:
            return t0 + (level - u0[j]) / (u1[j] - u0[j]) * (t1 - t0)
    return math.nan


def laplace(top=100.0, size=4, sweeps=200):
    """Interior points of a square, each the mean of its four neighbours; sides 0, one side `top`."""
    u = [[0.0] * (size + 1) for _ in range(size + 1)]
    for i in range(1, size):
        u[0][i] = top
    for _ in range(sweeps):
        for i in range(1, size):
            for j in range(1, size):
                u[i][j] = (u[i - 1][j] + u[i + 1][j] + u[i][j - 1] + u[i][j + 1]) / 4
    return u


def explicit_pair(h, n):
    """Coil and glued sensor, both from 0, explicit Euler."""
    c = s = 0.0
    out = [(0.0, c, s)]
    for k in range(n):
        c, s = c + h * (U_END - c) / TAU, s + h * (c - s) / SENSOR
        out.append(((k + 1) * h, c, s))
    return out


def implicit_pair(h, n):
    c = s = 0.0
    out = [(0.0, c, s)]
    for k in range(n):
        c = (c + h * U_END / TAU) / (1 + h / TAU)
        s = (s + h * c / SENSOR) / (1 + h / SENSOR)
        out.append(((k + 1) * h, c, s))
    return out


def pair(t):
    """Exact: the sensor is a fast mode plus a slow one."""
    b = TAU / (TAU - SENSOR)
    return coil(t), U_END * (1 - b * math.exp(-t / TAU) + (b - 1) * math.exp(-t / SENSOR))


def main() -> None:
    save = lambda name, lines: write_output(__file__, name, lines)  # noqa: E731
    save("a_statement", [f"slope at u = 0, 20, 40, 60: " + ", ".join(f"{coil_slope(0, u):+.3f}" for u in (0, 20, 40, 60)) + " K/s"])
    save("b_first_order", [
        f"tau {TAU:.0f} s, end {U_END:.0f} K; half at {TAU * math.log(2):.1f} s; 39 K at {TAU * math.log(40):.0f} s",
        *[f"  t = {k} tau: {coil(k * TAU):.2f} K, share {coil(k * TAU) / U_END:.3f}" for k in (1, 2, 3, 5)],
        f"100 s: {coil(100):.2f} K; start 60 K, 400 s: {coil(400, 60):.2f} K"])

    lines = [f"w0 {W0:.2f} rad/s, f0 {W0 / TWO_PI:.3f} Hz, period {TWO_PI / W0:.4f} s, critical damper {2 * math.sqrt(MASS * SPRING):.0f} N s/m",
             "zeta  damper   roots / w0               first minimum   2 % after w0 t, s"]
    for z in (0.1, 0.4, 0.7, 0.78, 1.0, 2.0, 5.0):
        r = [-z + cmath.sqrt(z * z - 1), -z - cmath.sqrt(z * z - 1)]
        low = math.exp(-math.pi * z / math.sqrt(1 - z * z)) if z < 1 else 0.0
        s = settle(z)
        lines.append(f"{z:4.2f} {2 * z * math.sqrt(MASS * SPRING):7.0f}  {r[0]:.3f} {r[1]:.3f}  {low:.4f} {s:9.2f} {s / W0:8.3f}")
    x50 = 50 / (W0 / TWO_PI)
    lines.append(f"floor shaking at 50 Hz (x = {x50:.2f}) reaches the platform: zeta 0.1 {floor_gain(x50, .1):.4f}, 0.78 {floor_gain(x50, .78):.4f}; at x = 1: {floor_gain(1, .1):.2f}, {floor_gain(1, .78):.2f}")
    save("c_damping", lines)

    save("d_resonance", [
        f"static displacement {FORCE / SPRING * 1e3:.3f} mm",
        *[f"zeta {z}: Q = {1 / (2 * z):.1f}, at w0 {abs(gain(1, z)):.2f}; largest {1 / (2 * z * math.sqrt(1 - z * z)):.3f} at"
          f" {math.sqrt(1 - 2 * z * z):.4f} w0; time constant {1 / (z * W0):.3f} s" for z in (0.02, 0.1, 0.5)],
        *[f"x = {x:.3f}: gain {abs(gain(x, .1)):.4f}, phase {math.degrees(cmath.phase(gain(x, .1))):.1f}" for x in (0.2, 0.5, 1, 2, 3, 50 / (W0 / TWO_PI))],
        f"50 Hz: {abs(gain(50 / (W0 / TWO_PI), .1)) * FORCE / SPRING * 1e6:.2f} um; 5 Hz: {abs(gain(5 / (W0 / TWO_PI), .1)) * FORCE / SPRING * 1e3:.3f} mm",
        f"half-power width, zeta 0.1: {width(0.1):.4f} w0, estimate 0.2; zeta 0.02: {width(0.02):.5f}, estimate 0.04",
        f"coil of chapter 2: 2 L / R = {2 * 10e-6 / 1.0 * 1e6:.1f} us; to 1 %: {2 * 10e-6 * math.log(100) * 1e6:.1f} us"])

    exact = coil(TAU)
    lines = [f"exact u(400 s) = {exact:.6f}", " h (s)   steps    Euler      error     midpoint error      RK4 error"]
    for h in (200, 100, 50, 25, 12.5):
        n = round(TAU / h)
        v = [run(m, coil_slope, 0.0, h, n)[-1] for m in (euler, midpoint, rk4)]
        lines.append(f"{h:6.1f} {n:6d} {v[0]:10.4f} {v[0] - exact:+9.4f} {v[1]:10.4f} {v[1] - exact:+10.5f} {v[2] - exact:+13.2e}")
    n_e = euler_steps(abs(run(rk4, coil_slope, 0.0, 100, 4)[-1] - exact))
    lines.append(f"Euler needs about {n_e} steps for the error of RK4 with h = 100 s (16 slopes)")
    old = [abs((1 - 6 / n) ** n - math.exp(-6)) for n in (10, 20, 40, 80, 160, 320)]
    lines.append("first draft, lambda -2, T 3: orders from pairs " + ", ".join(f"{math.log2(a / b):.2f}" for a, b in zip(old, old[1:])))
    save("e_steps", lines)

    lines = ["stability limits |h lambda| on the negative real and on the imaginary axis"]
    for name in ("euler", "midpoint", "rk4"):
        lines.append(f"  {name:9s} {limit(name, -1):.4f}  {limit(name, 1j):.4f}")
    lines.append("decay, exact exp(-h/tau), Euler factor 1 - h/tau, after 10 steps")
    for q in (0.1, 0.5, 1.5, 2.0, 2.5):
        lines.append(f"  {q:4.1f} {math.exp(-q):.4f} {1 - q:+.2f} {math.exp(-10 * q):.2e} {(1 - q) ** 10:.3e}")
    for df, h, t2 in ((250, 1e-4, 0.1),):
        g = 1 - h / t2 - 1j * TWO_PI * df * h
        n = round(0.1 / h)
        lam = -1 / t2 - 1j * TWO_PI * df
        lines.append(f"precession {df} Hz, h 0.1 ms, T2 100 ms: |g| {abs(g):.5f}, after 100 ms {abs(g) ** n:.3e}, exact {math.exp(-1):.4f};"
                     f" angle per step {math.degrees(cmath.phase(g)):.3f} against {-360 * df * h:.1f}")
        lines.append(f"  RK4 same step: {abs(R['rk4'](h * lam)) ** n:.5f}; implicit {abs(R['implicit'](h * lam)) ** n:.2e};"
                     f" trapezoid {abs(R['trapezoid'](h * lam)) ** n:.5f}; limit of Euler {2 * t2 / (1 + (TWO_PI * df * t2) ** 2) * 1e6:.2f} us")
        lines.append(f"  trapezoid angle error after 100 ms: {math.degrees(n * (cmath.phase(R['trapezoid'](h * lam)) - (lam * h).imag)):.1f} deg;"
                     f" RK4 {math.degrees(n * (cmath.phase(R['rk4'](h * lam)) - (lam * h).imag)):.2f} deg")
    lines.append(f"12 steps a turn, one turn: {abs(1 - 1j * math.pi / 6):.4f} per step, {abs(1 - 1j * math.pi / 6) ** 12:.3f}")
    gb = constant("proton_gyromagnetic_ratio")
    lines.append(f"laboratory frame: RK4 limit {limit('rk4', 1j) / (gb * 3) * 1e9:.2f} ns at 3 T, {limit('rk4', 1j) / (gb * 1.5) * 1e9:.2f} ns at 1.5 T,"
                 f" {limit('rk4', 1j) / (gb * .05) * 1e9:.0f} ns at 50 mT; 10 ms at 3 T: {0.01 / (limit('rk4', 1j) / (gb * 3)):.3e} steps")
    save("f_stability", lines)

    e = explicit_pair(1.05, 100)
    lines = [f"rates 1/s: {1 / SENSOR:.1f} and {1 / TAU:.4f}, ratio {TAU / SENSOR:.0f}; Euler limit {2 * SENSOR:.1f} s; 2000 s take {2000 / (2 * SENSOR):.0f} steps",
             f"h = 1.05: factor {1 - 1.05 / SENSOR:.2f}; sensor after 40, 60, 100 steps: " + ", ".join(f"{e[k][2]:.1f}" for k in (40, 60, 100)) + f"; coil {e[100][1]:.2f}, exact {pair(105)[1]:.2f}"]
    for h in (100, 50, 25):
        w = implicit_pair(h, round(400 / h))
        lines.append(f"implicit h = {h}: 400 s coil {w[-1][1]:.3f} sensor {w[-1][2]:.3f}; exact {pair(400)[0]:.3f} {pair(400)[1]:.3f}")
    save("g_stiff", lines)

    k1 = math.pi / (2 * THICK)
    lines = [f"L^2/D = {THICK ** 2 / D:.0f} s; slowest shape 1/(D k^2) = {1 / (D * k1 * k1):.1f} s; second {1 / (9 * D * k1 * k1):.1f} s",
             "exact rise (K) at x = 0, 2.5, 5, 7.5, 10 mm"]
    for t in (10, 40, 90, 120, 200, 600, 1200):
        lines.append(f"  {t:5d} s " + " ".join(f"{U_COIL * series(THICK * q, t):7.3f}" for q in (0, .25, .5, .75, 1)))
    lines += [f"delay of 1 K at the far face {delay():.2f} s; 10 K {delay(level=.5):.1f} s",
              *[f"  plate {1e3 * w:.0f} mm: {delay(w, thick=w):.1f} s" for w in (0.003, 0.005, 0.02)],
              *[f"  depth {1e3 * w:.0f} mm in the 10 mm plate: {delay(w):.2f} s" for w in (0.001, 0.002, 0.003, 0.004, 0.005)]]
    lines.append("  2.1 mm depth: " + f"{delay(.0021):.2f} s; delay with D 0.95, 1.13, 1.3e-7: " + ", ".join(f"{delay() * D / d:.1f}" for d in (.95e-7, 1.13e-7, 1.3e-7)) + " s")
    lossy = crossing(plate_with(40, .25, 200, loss=AIR))
    lines.append(f"  loss {AIR:.0f} W/m2K behind the sensor: delay {lossy:.2f} s ({100 * (lossy / delay() - 1):.1f} %), final rise {U_COIL / (1 + AIR * THICK / KAPPA):.1f} K")
    slow = crossing(plate_with(40, .25, 300, left=lambda t: coil(t) / U_COIL))
    lines.append(f"  behind the coil of lesson a (20 W): 1 K after {slow:.0f} s, coil then {coil(slow):.1f} K")
    save("h_plate", lines)

    lines = ["slices dx(mm)  dt(s)    r     delay of 1 K (s)"]
    for n, dt in ((5, 8), (10, 2), (20, 0.5), (40, 0.125), (5, 10), (10, 4), (10, 4.5), (10, 5)):
        r, rows = plate(n, dt, 200)
        lines.append(f"{n:4d} {1e3 * THICK / n:7.2f} {dt:8.3f} {r:6.3f} {crossing(rows):9.2f}   largest {U_COIL * max(max(map(abs, u)) for _, u in rows):.3g} K")
    r, rows = plate(10, 10, 60)
    lines.append(f"10 slices, 10 s, r = {r:.2f}, limit {(THICK / 10) ** 2 / (2 * D):.2f} s; 5 slices limit {(THICK / 5) ** 2 / (2 * D):.1f} s")
    lines += [f"  {t:3.0f} s " + " ".join(f"{U_COIL * v:.4g}" for v in u) for t, u in rows]
    lines.append(f"zigzag factor 1 - 4r = {1 - 4 * r:.2f}; at r = 0.51, 200 steps: {abs(1 - 4 * .51) ** 200:.0f}")
    save("i_grid", lines)

    lines = ["method, 10 slices, step: delay of 1 K; largest value / 20 K"]
    for th, name in ((1.0, "implicit"), (0.5, "Crank-Nicolson")):
        for dt in (10, 5, 2.5, 30):
            r, rows = theta_plate(10, dt, 300, th)
            lines.append(f"  {name:15s} {dt:5.1f} r {r:.2f}: {crossing(rows):7.2f}  {max(max(u) for _, u in rows):.3f}")
    r, rows = theta_plate(40, 10, 300, 0.5)
    lines.append(f"  Crank-Nicolson 40 slices, 10 s, r {r:.1f}: {crossing(rows):.2f}; after one step, first nodes " + ", ".join(f"{20 * v:.1f}" for v in rows[1][1][:5]) + f"; largest {max(max(u) for _, u in rows):.3f}")
    r, rows = theta_plate(40, 10, 300, 1.0)
    lines.append(f"  implicit 40 slices, 10 s: {crossing(rows):.2f}; after one step " + ", ".join(f"{20 * v:.1f}" for v in rows[1][1][:5]))
    save("j_implicit", lines)

    u = laplace()
    save("k_laplace", [" ".join(f"{v:7.2f}" for v in row) for row in u])

    ind, cur = read("ch22", "clinical_inductance"), read("ch22", "clinical_current")
    lam = lambda p: (p * ALPHA_CU - LOSS) / CAP  # noqa: E731
    save("m_examples", [
        f"magnet {ind:.2f} H, {cur:.0f} A, {read('ch22', 'clinical_energy') / 1e6:.2f} MJ; 1 ohm: tau {ind:.1f} s, {cur:.0f} V; to 5 A {ind * math.log(100):.0f} s",
        f"  2 ohm: {ind / 2:.1f} s, {2 * cur:.0f} V; charge with 10 V: {ind * cur / 10:.0f} s = {ind * cur / 600:.1f} min",
        f"  energy left after one tau {math.exp(-2):.3f}",
        f"  0.1 ppm per hour: R = {ind * 1e-7 / 3600:.3e} ohm",
        f"runaway: 20 W tau {-1 / lam(20):.0f} s end {20 / (LOSS - 20 * ALPHA_CU):.1f} K; limit {LOSS / ALPHA_CU:.0f} W; 200 W rate {lam(200):.6f} 1/s, doubling {math.log(2) / lam(200):.0f} s;"
        f" 60 K after {math.log(1 + 60 * lam(200) * CAP / 200) / lam(200):.0f} s; 100 W end {100 / (LOSS - 100 * ALPHA_CU):.0f} K tau {-1 / lam(100):.0f} s",
        f"aluminium-like plate 5 mm, dx 0.5 mm: limit {0.0005 ** 2 / 2 / D:.2f} s; delay {delay(.005, thick=.005):.1f} s",
        f"T1 800 ms, 500 ms: {1 - math.exp(-.625):.3f}; null of 1200 ms: {1.2 * math.log(2):.3f} s",
        f"RLC 100 nH 10 pF 2 ohm: f0 {1 / TWO_PI / math.sqrt(1e-18) / 1e6:.1f} MHz zeta {1 * math.sqrt(1e-11 / 1e-7):.4f} Q {1 / 2 / (math.sqrt(1e-4)):.0f}",
        f"settling 2 kHz, 2 %: " + ", ".join(f"zeta {z}: {settle(z) / (TWO_PI * 2000) * 1e6:.0f} us, overshoot {100 * math.exp(-math.pi * z / math.sqrt(1 - z * z)) if z < 1 else 0:.1f} %" for z in (0.5, 0.7, 1)),
        f"copper, D {COPPER:.3e}, 1 mm: {1e-6 / 2 / COPPER * 1e3:.2f} ms, {60 * 2 * COPPER / 1e-6:.0f} steps a minute; field in copper 1/(mu0 sigma) with {SIGMA_CU:.2e}: {1 / (constant('vacuum_permeability') * SIGMA_CU):.4f} m2/s,"
        f" 10 mm: {4e-4 / math.pi ** 2 * constant('vacuum_permeability') * SIGMA_CU * 1e3:.2f} ms",
        f"radiation, 20 K above 293 K: exact / linear {(313 ** 4 - 293 ** 4) / (4 * 293 ** 3 * 20):.3f}; heated 400 s, then off, at 800 s: {coil(400) / math.e:.2f} K",
        f"groove for 5 s: {3 * math.sqrt(5 / delay(.003)):.2f} mm",
        f"root x: midpoint of y' = -y^2 from 1: exact at 1: 0.5; Euler h=.5: {run(euler, lambda t, u: -u * u, 1., .5, 2)[-1]:.4f}, h=.25: {run(euler, lambda t, u: -u * u, 1., .25, 4)[-1]:.4f},"
        f" h=.125: {run(euler, lambda t, u: -u * u, 1., .125, 8)[-1]:.4f}"])

    # ---- plots ---------------------------------------------------------------
    write_csv("ch05-heating.csv", ("t", "a", "b", "c"), [(t, coil(t), coil(t, 60), coil(t, 20)) for t in range(0, 2001, 20)])
    arrows = []
    for t in range(100, 2000, 200):
        for u in range(5, 66, 10):
            sx, sy = 1 / 2000 * 100, coil_slope(0, u) / 70 * 52                     # mm on paper
            q = 3.2 / math.hypot(sx, sy)
            arrows.append((t, u, q, q * coil_slope(0, u)))
    write_csv("ch05-slopes.csv", ("t", "u", "dt", "du"), arrows)
    write_csv("ch05-damping.csv", ("s", "a", "b", "c", "d"), [(s, *(damped(z, s) for z in (.1, .7, 1., 5.))) for s in (0.1 * k for k in range(251))])
    write_csv("ch05-gain.csv", ("x", "a", "b", "c"), [(x, *(abs(gain(x, z)) for z in (.1, .2, .5))) for x in (0.02 * k for k in range(151))])
    write_csv("ch05-buildup.csv", ("t", "y"), [(s / W0, y * FORCE / SPRING * 1e3) for s, y in driven(0.1, 1.0, 3 * W0, 600)])
    for h in (200, 100, 50):
        write_csv(f"ch05-euler-{h}.csv", ("t", "u"), [(k * h, v) for k, v in enumerate(run(euler, coil_slope, 0., h, 800 // h))])
    p = 1 + 0j
    rows = [(p.real, p.imag)]
    for _ in range(18):
        p *= 1 - 1j * math.pi / 6
        rows.append((p.real, p.imag))
    write_csv("ch05-spiral.csv", ("x", "y"), rows)
    for name in ("euler", "rk4"):
        write_csv(f"ch05-region-{name}.csv", ("x", "y"), [(q.real, q.imag) for q in boundary(name)])
    write_csv("ch05-stiff-explicit.csv", ("t", "u"), [(t, s) for t, _, s in explicit_pair(1.05, 60)])
    write_csv("ch05-stiff-exact.csv", ("t", "u"), [(t, pair(t)[1]) for t in range(0, 1601, 10)])
    write_csv("ch05-stiff-implicit.csv", ("t", "u"), [(t, s) for t, _, s in implicit_pair(100, 16)])
    write_csv("ch05-profiles.csv", ("x", "a", "b", "c", "d"), [
        (0.1 * k, *(U_COIL * series(1e-4 * k, t) for t in (10, 40, 200, 600))) for k in range(101)])
    _, rows = plate(10, 10, 40)
    write_csv("ch05-zigzag.csv", ("x", "a", "b", "c"), [(j, *(U_COIL * rows[n][1][j] for n in (2, 3, 4))) for j in range(11)])
    write_csv("ch05-far.csv", ("t", "u"), [(t, U_COIL * series(THICK, t)) for t in range(2, 161, 2)])
    _, rows = plate(10, 4, 160)
    write_csv("ch05-far-grid.csv", ("t", "u"), [(t, U_COIL * u[-1]) for t, u in rows[::3]])
    write_csv("ch05-factors.csv", ("x", "exact", "explicit", "implicit", "cn"), [
        (x, math.exp(-x), 1 - x if x <= 2.6 else math.nan, 1 / (1 + x), (1 - x / 2) / (1 + x / 2)) for x in (0.05 * k for k in range(161))])


def width(z):
    """Distance of the two frequencies at which |gain|^2 is half its largest value."""
    top = 1 / (2 * z * math.sqrt(1 - z * z))
    xr = math.sqrt(1 - 2 * z * z)

    def edge(a, b):
        for _ in range(80):
            m = (a + b) / 2
            a, b = (m, b) if abs(gain(m, z)) > top / math.sqrt(2) else (a, m)
        return a
    return edge(xr, 3) - edge(xr, 0)


if __name__ == "__main__":
    main()
