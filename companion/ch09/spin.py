"""Chapter 9: one spin 1/2, many spins, two spins, and a spin 3/2.
Run it to write every number and every plot of the chapter:

    python companion/ch09/spin.py

A state is a column (a, b): a belongs to the result +hbar/2 along z ("up"), b to -hbar/2.
Energy: H = -gamma B.S, so for a proton "up" is the LOWER level. A field along the unit vector n
for a time t turns the state with exp(+i angle/2 n.sigma), angle = gamma B t; the mean direction then
turns clockwise about n, seen from the tip of n, as in the whole book.
"""
from __future__ import annotations

import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import constant, read, write_csv, write_output  # noqa: E402

HBAR, KB, GAMMA = constant("planck_reduced"), constant("boltzmann"), constant("proton_gyromagnetic_ratio")
MU0, C = constant("vacuum_permeability"), constant("speed_of_light")
P_BENCH = read("ch11", "polarization_bench_room")          # owner: chapter 11
F0_BENCH = read("ch11", "larmor_frequency_bench")          # Hz
B1 = 20e-6                                                 # T, pulse of the bench machine (A-220 of chapter 11)
SILVER = dict(gradient=1000.0, length=0.035, speed=660.0, splitting=0.2e-3)   # 1922, Friedrich and Herschbach
SILVER_MASS = 107.8682 * 1.66053907e-27                    # kg
LACTATE_PPM = (1.3, 4.1)                                   # methyl and its neighbour (Edden and Barker 2006)
J_LACTATE = 7.0                                            # Hz, rounded (Edden and Barker 2006)

UP, DOWN = np.array([1, 0], complex), np.array([0, 1], complex)
ONE = np.eye(2, dtype=complex)
SX = np.array([[0, 1], [1, 0]], complex)
SY = np.array([[0, -1j], [1j, 0]], complex)
SZ = np.array([[1, 0], [0, -1]], complex)
SIGMA = (SX, SY, SZ)


def direction(theta, phi=0.0):
    """Unit vector with polar angle theta and azimuth phi (radian)."""
    return np.array([math.sin(theta) * math.cos(phi), math.sin(theta) * math.sin(phi), math.cos(theta)])


def state(theta, phi=0.0):
    """The state whose measurement along direction(theta, phi) gives + with certainty."""
    return np.array([math.cos(theta / 2), np.exp(1j * phi) * math.sin(theta / 2)], complex)


def dot_sigma(n):
    return n[0] * SX + n[1] * SY + n[2] * SZ


def probability(n, rho):
    """Probability of + when the component along the unit vector n is measured."""
    return float(np.trace(rho @ (ONE + dot_sigma(n)) / 2).real)


# [start: density]
def density(states, weights=None):
    """Average of the matrices psi psi^H over the spins; default: equal weights."""
    weights = weights if weights is not None else [1 / len(states)] * len(states)
    return sum(w * np.outer(s, s.conj()) for w, s in zip(weights, states))


def vector(rho):
    """Polarization vector: the three means Tr(rho sigma_k)."""
    return np.array([np.trace(rho @ s).real for s in SIGMA])


# [end: density]


def turn(n, angle):
    """Matrix of a field along the unit vector n with angle = gamma B t."""
    return math.cos(angle / 2) * ONE + 1j * math.sin(angle / 2) * dot_sigma(n)


def after(u, rho):
    """Density matrix after every spin has gone through the same u."""
    return u @ rho @ u.conj().T


def thermal(p):
    """Two-level matrix with polarization p along the field."""
    return (ONE + p * SZ) / 2


def purity(rho):
    return float(np.trace(rho @ rho).real)


def all_directions(p, n_theta=200, n_phi=16):
    """Density matrix when the directions have density (1 + 3 p cos theta) / (4 pi)."""
    rho, total = np.zeros((2, 2), complex), 0.0
    for i in range(n_theta):
        th = (i + 0.5) * math.pi / n_theta
        for k in range(n_phi):
            w = math.sin(th) * (1 + 3 * p * math.cos(th))
            s = state(th, 2 * math.pi * k / n_phi)
            rho, total = rho + w * np.outer(s, s.conj()), total + w
    return rho / total


def classical(p, field, duration, steps):
    """dP/dt = gamma P x B, turned about the field at the middle of each short step (no spin matrices)."""
    p, dt = np.array(p, float), duration / steps
    for k in range(steps):
        b = field((k + 0.5) * dt)
        size = np.linalg.norm(b)
        n, c, s = b / size, math.cos(GAMMA * size * dt), -math.sin(GAMMA * size * dt)
        p = c * p + s * np.cross(n, p) + (1 - c) * (n @ p) * n
    return p


def quantum(psi, field, duration, steps):
    """The same field acting on the two amplitudes."""
    dt = duration / steps
    for k in range(steps):
        b = field((k + 0.5) * dt)
        size = np.linalg.norm(b)
        psi = turn(b / size, GAMMA * size * dt) @ psi
    return psi


# ---- pairs of spins: order up-up, up-down, down-up, down-down -------------------------------------
SINGLET = (np.kron(UP, DOWN) - np.kron(DOWN, UP)) / math.sqrt(2)


def opposite(n, rho2):
    """Probability that the two spins give opposite results along n."""
    plus, minus = (ONE + dot_sigma(n)) / 2, (ONE - dot_sigma(n)) / 2
    return float(np.trace(rho2 @ (np.kron(plus, minus) + np.kron(minus, plus))).real)


def opposite_vectors(n_theta=400, n_phi=8):
    """Every pair has opposite directions, and these are spread over all directions: density matrix."""
    rho, total = np.zeros((4, 4), complex), 0.0
    for i in range(n_theta):
        th = (i + 0.5) * math.pi / n_theta
        for k in range(n_phi):
            ph = 2 * math.pi * k / n_phi
            s = np.kron(state(th, ph), state(math.pi - th, ph + math.pi))
            rho, total = rho + math.sin(th) * np.outer(s, s.conj()), total + math.sin(th)
    return rho / total


def j_echo(j, te, offset=0.0, flip_partner=True):
    """Transverse mean of spin 1 (part of its start value, along the start axis) at the end of a spin echo.
    Start: spin 1 along +y', partner unpolarized. H/hbar = 2 pi J S1z S2z, offset of spin 1 in Hz; ideal 180 about y'."""
    zz = np.kron(SZ, SZ) / 4
    h = 2 * math.pi * (j * zz - offset * np.kron(SZ, ONE) / 2)
    u = np.diag(np.exp(-1j * np.diag(h) * te / 2))
    pi1 = turn(np.array([0.0, 1.0, 0.0]), math.pi)
    p180 = np.kron(pi1, pi1 if flip_partner else ONE)
    rho = np.kron((ONE + SY) / 2, ONE / 2)
    u = u @ p180 @ u
    rho = u @ rho @ u.conj().T
    return float(np.trace(rho @ np.kron(SY, ONE)).real)


def lactate_echo(b0, j=J_LACTATE, te=None, methyl=LACTATE_PPM[0], partner=LACTATE_PPM[1]):
    """Methyl signal at the echo, part of its start value along the start axis: three methyl protons and the one
    neighbour, with the FULL interaction 2 pi J S1.S4 (no weak-coupling limit), ideal pulses, no relaxation."""
    te = 1 / j if te is None else te
    def op(m, k):
        out = np.eye(1, dtype=complex)
        for q in range(4):
            out = np.kron(out, m if q == k else ONE)
        return out
    s = [[op(m / 2, k) for m in SIGMA] for k in range(4)]
    f = GAMMA * b0 / (2 * math.pi) * (partner - methyl) * 1e-6         # Hz, frequency difference of the two groups
    h = -2 * math.pi * f * s[3][2] + 2 * math.pi * j * sum(s[k][c] @ s[3][c] for k in range(3) for c in range(3))
    e, v = np.linalg.eigh(h)
    u = v @ np.diag(np.exp(-1j * e * te / 2)) @ v.conj().T
    pulse = np.eye(1, dtype=complex)
    for _ in range(4):
        pulse = np.kron(pulse, turn(np.array([0.0, 1.0, 0.0]), math.pi))
    u = u @ pulse @ u
    start, see = sum(s[k][1] for k in range(4)), sum(s[k][1] for k in range(3))
    return float(np.trace(u @ start @ u.conj().T @ see).real / np.trace(see @ see).real)


def spin_matrices(i):
    """Sx, Sy, Sz in units of hbar for the spin quantum number i, from the raising matrix."""
    m = [i - k for k in range(int(2 * i) + 1)]
    up = np.diag([math.sqrt(i * (i + 1) - q * (q + 1)) for q in m[1:]], 1).astype(complex)
    return (up + up.conj().T) / 2, (up - up.conj().T) / 2j, np.diag(m).astype(complex)


def quadrupole_lines(i, f0, fq):
    """Frequencies and relative strengths of the lines of a spin i: levels -m f0 + fq/2 (m^2 - i(i+1)/3)."""
    m = [i - k for k in range(int(2 * i) + 1)]
    e = [-q * f0 + fq / 2 * (q * q - i * (i + 1) / 3) for q in m]
    s = [i * (i + 1) - q * (q + 1) for q in m[1:]]
    return [(e[k + 1] - e[k], s[k] / sum(s)) for k in range(len(s))]


def main():
    deg = math.degrees
    # a
    mu_b = constant("bohr_magneton")
    acc = mu_b * SILVER["gradient"] / SILVER_MASS
    t = SILVER["length"] / SILVER["speed"]
    write_output(__file__, "a_results", [
        f"force {mu_b * SILVER['gradient']:.3e} N, mass {SILVER_MASS:.3e} kg, acceleration {acc:.3e} m/s^2",
        f"time in the magnet {t * 1e6:.1f} us; splitting 2 * a t^2 / 2 = {acc * t * t * 1e3:.3f} mm",
        *(f"angle {d:3d} deg: P(+) = {math.cos(math.radians(d) / 2)**2:.4f}" for d in (0, 10, 45, 60, 90, 120, 180)),
        f"proton moment gamma hbar/2 = {GAMMA * HBAR / 2:.4e} J/T"])
    # b, c
    rows = []
    for name, s in (("up", UP), ("+x", state(math.pi / 2)), ("-x", state(math.pi / 2, math.pi)),
                    ("+y", state(math.pi / 2, math.pi / 2)), ("0.8,0.6i", np.array([0.8, 0.6j])),
                    ("60 deg, phi 90", state(math.pi / 3, math.pi / 2))):
        r = density([s])
        v = vector(r)
        rows.append(f"{name:15s} P(+) along x,y,z: " + " ".join(f"{(1 + q) / 2:.3f}" for q in v)
                    + f"  vector {np.round(v, 4)}  theta {deg(math.acos(v[2])):.2f}")
    write_output(__file__, "b_state", rows)
    # d
    w0 = 2 * math.pi * F0_BENCH
    gap = HBAR * w0
    rate = MU0 * w0**3 * (GAMMA * HBAR)**2 / (6 * math.pi * HBAR * C**3)
    n_ball = read("ch11", "proton_density_water_room") * 4 / 3 * math.pi * 1e-6
    write_output(__file__, "d_field", [
        f"level distance at 50 mT {gap:.4e} J, hbar w0/2 = {gap / 2:.3e} J, kT(293 K) = {KB * 293:.3e} J",
        f"at 1.5 T {HBAR * GAMMA * 1.5:.3e} J, at 3 T {HBAR * GAMMA * 3:.3e} J",
        f"period {1e9 / F0_BENCH:.1f} ns",
        f"spontaneous emission of one proton: {rate:.2e} per s, mean time {1 / rate:.1e} s = {1 / rate / 3.156e7:.1e} years",
        f"thermal photons per mode at 293 K: {KB * 293 / gap:.2e}; time then {gap / (KB * 293) / rate / 3.156e7:.1e} years",
        f"wavelength {C / F0_BENCH:.1f} m",
        f"water ball radius 1 cm: {n_ball:.3e} protons, {n_ball * rate:.2e} photons per s, one in {1 / (n_ball * rate) / 3600:.0f} h"])
    # e
    ex = np.array([1.0, 0.0, 0.0])
    lines, curve = [], []
    for d in (5, 10, 30, 45, 90, 180, 270, 360):
        s = turn(ex, math.radians(d)) @ UP
        v = vector(density([s]))
        lines.append(f"flip {d:3d}: state ({s[0]:.4f}, {s[1]:.4f}) P(down) = {abs(s[1])**2:.4f} vector {np.round(v, 4)}")
    for d in range(0, 361, 3):
        curve.append((d, 100 * math.sin(math.radians(d) / 2)**2, 100 * abs(math.sin(math.radians(d)))))
    write_csv("ch09-pulse.csv", ("angle", "down", "transverse"), curve)
    write_output(__file__, "e_pulse", lines)
    # f
    px, mx = state(math.pi / 2), state(math.pi / 2, math.pi)
    show = lambda r: "[" + ", ".join(f"{q:.4g}" for q in np.round(r, 6).ravel()) + "]"
    mixes = {"all +x": density([px]), "up/down": density([UP, DOWN]), "+x/-x": density([px, mx]),
             "3/4 up 1/4 down": density([UP, DOWN], [0.75, 0.25]),
             "half +60, half -60": density([state(math.pi / 3), state(math.pi / 3, math.pi)]),
             "half up, half +x": density([UP, px]), "3/4 +x, 1/4 up": density([px, UP], [0.75, 0.25])}
    write_output(__file__, "f_density", [f"{k:20s} {show(r)} P = {np.round(vector(r), 4)} length "
                                         f"{np.linalg.norm(vector(r)):.4f} purity {purity(r):.4f}" for k, r in mixes.items()])
    # g
    eq = thermal(P_BENCH)
    p90 = after(turn(ex, math.pi / 2), eq)
    p30 = after(turn(ex, math.pi / 6), thermal(read("ch11", "polarization_clinical_body")))
    write_output(__file__, "g_ensemble", [
        f"P = {P_BENCH:.4e}; populations 1/2 +- {P_BENCH / 2:.3e}",
        f"after 90: populations {p90[0, 0].real:.10f} {p90[1, 1].real:.10f}, coherence down-up {p90[1, 0]:.3e}",
        f"vector / P = {np.round(vector(p90) / P_BENCH, 6)}",
        f"3 T, 30 degrees: rho_uu - 1/2 = {p30[0, 0].real - 0.5:.3e}, rho_du = {p30[1, 0]:.3e}",
        f"purity - 1/2 = {P_BENCH**2 / 2:.2e}",
        f"scatter of the sum over the ball, part of the signal: {1 / (P_BENCH * math.sqrt(n_ball)):.2e}"])
    # h
    ez = np.array([0.0, 0.0, 1.0])
    samples = {"water after 90": np.kron(p90, p90), "unpolarized": np.eye(4) / 4, "singlet": np.outer(SINGLET, SINGLET.conj()),
               "half ud half du": np.diag([0, .5, .5, 0]).astype(complex), "opposite vectors": opposite_vectors()}
    out = []
    for k, r in samples.items():
        tz = [opposite(q, r) for q in (ez, ex, direction(1.0, 0.7))]
        first = vector(np.einsum("ikjk->ij", r.reshape(2, 2, 2, 2)))
        out.append(f"{k:18s} opposite along z, x, tilted: " + " ".join(f"{q:.4f}" for q in tz) + f"  |P of one| = {np.linalg.norm(first):.3e}")
    out.append(f"H2, 0.074 nm apart, 45 mT/m: {GAMMA / (2 * math.pi) * 0.045 * 0.074e-9:.2e} Hz")
    write_output(__file__, "h_pair", out)
    scatter = math.sqrt(1000 * 0.75 * 0.25)
    write_output(__file__, "f_fixed_shares", [f"1000 spins, each up with probability 3/4: scatter of the count {scatter:.1f}"])
    # i
    te = np.linspace(0, 0.32, 161)
    write_csv("ch09-lactate.csv", ("te", "coupled", "alone"), [(1000 * q, j_echo(J_LACTATE, q, 40.0), j_echo(0, q, 40.0)) for q in te])
    write_output(__file__, "i_coupling", [
        *(f"TE {1000 * q:6.1f} ms: coupled {j_echo(J_LACTATE, q, 40.0):+.4f} cos {math.cos(math.pi * J_LACTATE * q):+.4f}; partner not turned "
          f"{j_echo(J_LACTATE, q, 40.0, False):+.4f}" for q in (0.01, 0.03, 0.05, 1 / 14, 0.1, 1 / 7, 0.144, 0.288, 2 / 7)),
        *(f"full four-proton calculation, B0 = {b:5.2f} T, difference {GAMMA * b / (2 * math.pi) * 2.8e-6:6.1f} Hz: "
          f"{lactate_echo(b):+.3f}" for b in (0.05, 0.55, 1.5, 3.0)),
        f"1/J = {1000 / J_LACTATE:.1f} ms, 1/2J = {500 / J_LACTATE:.1f} ms"])
    # j
    lines = quadrupole_lines(1.5, 563.13e3, 1000)
    write_output(__file__, "j_higher", [
        *(f"line at {f - 563.13e3:+.0f} Hz from the middle, share {s:.2f}" for f, s in lines),
        *(f"spin {i}: |S| = {math.sqrt(i * (i + 1)):.4f} hbar, largest component {i}" for i in (0.5, 1, 1.5))])


if __name__ == "__main__":
    main()
