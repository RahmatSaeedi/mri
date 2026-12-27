"""Chapter 65: cold helium in the air of the room: density of the mixture, jet, layers, sensor.

Ideal gases at the pressure of the atmosphere; no water vapour, no liquid air.
"""
import math
import os

os.environ.setdefault("OPENBLAS_NUM_THREADS", "4")
import numpy as np  # noqa: E402

P0, RU = 101325.0, 8.314463
MH, MA = 4.0026e-3, 28.964e-3                      # kg/mol
CH, CA = 2.5 * RU, 3.5 * RU                        # J/(mol K)
T0, O2 = 293.15, 20.9                              # K, per cent
ROOM = (7.0, 7.0, 2.9)                             # m, chapter 54
VOLUME = ROOM[0] * ROOM[1] * ROOM[2]
AIR = P0 * MA / (RU * T0)                          # kg/m3
WARM = P0 * MH / (RU * T0)


def mixture(kg, t_he, air=1.0):
    """kg of helium at t_he mixed with `air` kg of room air, no heat from outside:
    (oxygen per cent, temperature, density)."""
    h, a = kg / MH, air / MA
    T = (h * CH * t_he + a * CA * T0) / (h * CH + a * CA)
    return O2 * a / (a + h), T, (kg + air) * P0 / (RU * T * (h + a))


def volume_added(t_he):
    """m3 that 1 kg of helium adds to a large room before the walls give heat: enthalpy is kept,
    and at constant pressure the volume follows the enthalpy of the moles."""
    n = 1 / MH
    return n * RU * T0 / P0 * (1 - CH * (T0 - t_he) / (CA * T0))


def equal_density():
    """Temperature at which pure helium is as heavy as air at 20 degrees C."""
    return P0 * MH / (RU * AIR)


def mean_oxygen(volume, room=VOLUME):
    """Full mixing, mixture pushed out; volume of gas at 20 degrees C (chapter 54)."""
    return O2 * np.exp(-np.asarray(volume) / room)


JET, NOZZLE = 0.31, 0.24                           # 1/Y = JET x / D_eff: opening in the wall of a pipe; nozzle 0.21 to 0.27


def jet(x, area, t_he, slope=JET):
    """Oxygen (per cent), temperature and density on the centre line, x metres from an opening."""
    d = math.sqrt(4 * area / math.pi) * math.sqrt(P0 * MH / (RU * t_he) / AIR)
    y = min(1.0, d / (slope * x))
    if y >= 1:
        return 0.0, t_he, P0 * MH / (RU * t_he)
    return mixture(y / (1 - y), t_he)


def reach(level, area, t_he, slope=JET):
    a, b = 0.01, 200.0
    for _ in range(60):
        m = (a + b) / 2
        a, b = (m, b) if jet(m, area, t_he, slope)[0] < level else (a, m)
    return a


def layers(leak, t_leak, mixing, end=60.0, n=29, height=2.6, width=0.25, film=5.0, outlet="top", dt=0.01,
           floor=ROOM[0] * ROOM[1], wall=2 * (ROOM[0] + ROOM[1]), top=ROOM[2], after=None, down=False, out=None):
    """Horizontally mean air in n layers. leak(t) kg/s and t_leak(t) K from the opening; `mixing` m2/s
    between neighbours while the jet blows, `after` m2/s later. down: the jet points to the floor and
    leaves its gas evenly between floor and opening. out: list that receives the outflow (m3/s). Returns t, z and oxygen[t, z], T[t, z]."""
    dz = top / n
    z = (np.arange(n) + 0.5) * dz
    share = np.exp(-0.5 * ((z - height) / width) ** 2)
    if down:
        share = (z < height).astype(float)
    share /= share.sum()
    vol, surface = floor * dz, np.full(n, wall * dz)
    surface[[0, -1]] += floor
    he, air = np.zeros(n), np.full(n, P0 * vol / (RU * T0))
    H = CA * air * T0
    order = range(n) if outlet == "top" else range(n - 1, -1, -1)
    step = 1 if outlet == "top" else -1
    times, ox, temp = [], [], []
    for k in range(round(end / dt) + 1):
        T = H / (CH * he + CA * air)
        if k % round(0.25 / dt) == 0:
            times.append(k * dt); ox.append(O2 * air / (air + he)); temp.append(T.copy())
        t = k * dt
        m = leak(t)
        rho = (he * MH + air * MA) / vol
        K = np.full(n - 1, mixing if (m > 0 or after is None) else after)
        K = np.where(rho[1:] > rho[:-1] + 1e-3, max(0.5, mixing), K)      # heavy above light: turns over
        g = np.minimum(K * dt / dz**2, 0.45)
        for q in (he, air, H):
            f = g * (q[1:] - q[:-1])
            q[:-1] += f; q[1:] -= f
        if m > 0:
            dn = m * dt / MH * share
            he += dn; H += CH * dn * t_leak(t)
        H += film * surface * (T0 - H / (CH * he + CA * air)) * dt
        # constant pressure: the excess volume moves towards the outlet, layer by layer
        gone = 0.0
        size = (he + air) * RU * (H / (CH * he + CA * air)) / P0
        for i in order:
            r = (size[i] - vol) / size[i]
            j = i + step
            if r > 0:
                for q in (he, air, H):
                    d = q[i] * r
                    q[i] -= d
                    if 0 <= j < n:
                        q[j] += d
                if 0 <= j < n:
                    size[j] += r * size[i]
                else:
                    gone = r * size[i] / dt
            elif 0 <= j < n:
                s = -r * size[i] / size[j]
                for q in (he, air, H):
                    d = q[j] * s
                    q[j] -= d; q[i] += d
                size[j] *= 1 - s
            else:
                dn = -r * size[i] * P0 / (RU * T0)
                air[i] += dn; H[i] += CA * dn * T0
        if out is not None:
            out.append(gone)
    return np.array(times), z, np.array(ox), np.array(temp)


def lagged(t, x, tau):
    """Reading of a sensor of first order."""
    y, dt = np.empty(len(x)), t[1] - t[0]
    y[0] = x[0]
    for i in range(1, len(x)):
        y[i] = x[i] + (y[i - 1] - x[i]) * math.exp(-dt / tau)
    return y


def first_below(t, x, level):
    low = np.nonzero(np.asarray(x) < level)[0]
    return float(t[low[0]]) if len(low) else math.nan


def entrained(z, thrust):
    """Air (kg/s) that a round jet of momentum flow `thrust` (N) carries with it at z metres."""
    return 0.282 * z * math.sqrt(AIR * thrust)


def push(flow, gaps, cd=0.6):
    """Pressure (Pa) that drives `flow` m3/s of room air through openings of `gaps` m2."""
    return AIR / 2 * (flow / (cd * gaps)) ** 2


def capillary(true, power=0.5):
    """Reading of a capillary (diffusion limited) sensor set in air, in a mixture with helium:
    the signal goes with 1/sqrt of the mean molar mass (RAE Systems TN-152);
    power 0.65: measured at Jefferson Lab (2001)."""
    y = 1 - np.asarray(true, float) / O2
    return true * (MA / (MA + (MH - MA) * y)) ** power
