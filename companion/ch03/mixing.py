"""Chapter 3: matrices, orthogonal bases, eigenvalues, least squares, singular values, conditioning.
Run it to write every number and every plot of the chapter:

    python companion/ch03/mixing.py

The running case: two receive coils, two tubes of water. Each coil reads a mixture of both tubes (millivolt per
millilitre, invented for teaching), and every reading may be wrong by up to 0.1 mV.
Rotations: rot_x, rot_y, rot_z turn counter-clockwise for a positive angle, seen from the positive end of the axis.
A magnetization with gamma > 0 turns CLOCKWISE about the field, so a field needs the negative angle.
"""
from __future__ import annotations

import itertools
import math
import os
import sys

import numpy as np

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.dirname(HERE))
from bookdata import ROOT, write_csv, write_output  # noqa: E402

NEAR = np.array([[1.0, 0.9], [0.9, 1.0]])                  # mV per ml, coils side by side (A-060)
APART = np.array([[1.0, 0.2], [0.2, 1.0]])                 # coils on the two outer sides (A-060)
EIGHT = np.array([0.5, -0.5])                              # a figure-of-eight coil between the tubes (A-060)
THREE = np.vstack([NEAR, EIGHT])
RUN1, RUN2 = np.array([9.6, 9.4]), np.array([9.5, 9.5])    # two runs, mV (A-061)
RUN3 = np.array([9.6, 9.4, 0.6])                           # with the third coil (A-061)
MOVED = np.array([6.5, 5.5])                               # after moving the coils (A-061)
WEIGHED = np.array([5.6, 4.4])                             # ml, tubes on the scale (A-061)
ERR = 0.1                                                  # mV, largest error of one reading (A-061)
SKEW = np.array([[3.0, 0.0], [4.0, 5.0]])


# [start: solve]
def least_squares(a, b, beta=0.0):
    """x with the smallest |a x - b|^2 + beta^2 |x|^2, from the singular values.
    Directions with singular value zero get the answer zero (shortest solution)."""
    u, s, vh = np.linalg.svd(a, full_matrices=False)
    keep = s > 1e-12 * s[0]
    factor = np.zeros_like(s)
    factor[keep] = s[keep] / (s[keep] ** 2 + beta ** 2)
    return vh.conj().T @ (factor * (u.conj().T @ b))


def worst_error(a, err):
    """Largest error of each unknown if every reading may be off by +-err."""
    return err * np.abs(np.linalg.pinv(a)).sum(axis=1)
# [end: solve]


def worst_by_trying(a, err):
    """Second route to worst_error: try all combinations of signs."""
    p = np.linalg.solve(a.T @ a, a.T)
    return np.max([np.abs(p @ (err * np.array(s))) for s in itertools.product((-1, 1), repeat=a.shape[0])], axis=0)


def matrix_error(a, x, off, share=None):
    """Largest error of a volume if the entries of the matrix a are wrong by up to `off` (mV per ml) and the readings
    a @ x are exact. share: only one entry is wrong, by this fraction of itself."""
    out = 0.0
    if share is not None:
        for j, k, s in itertools.product(range(a.shape[0]), range(a.shape[1]), (-1, 1)):
            b = a.copy()
            b[j, k] *= 1 + s * share
            out = max(out, np.abs(np.linalg.pinv(b) @ (a @ x) - x).max())
        return out
    for s in itertools.product((-1, 1), repeat=a.size):
        b = a + off * np.reshape(s, a.shape)
        if np.linalg.svd(b, compute_uv=False)[-1] < 1e-9:
            return math.inf
        out = max(out, np.abs(np.linalg.pinv(b) @ (a @ x) - x).max())
    return out


def total_error(x, beta):
    """Largest error of a volume, coils side by side, true volumes x, penalty beta: all signs of the reading errors."""
    x = np.asarray(x, float)
    return max(np.abs(least_squares(NEAR, NEAR @ x + ERR * np.array(s), beta) - x).max()
               for s in itertools.product((-1, 1), repeat=2))


def rot_x(t):
    c, s = math.cos(t), math.sin(t)
    return np.array([[1, 0, 0], [0, c, -s], [0, s, c]])


def rot_y(t):
    c, s = math.cos(t), math.sin(t)
    return np.array([[c, 0, s], [0, 1, 0], [-s, 0, c]])


def rot_z(t):
    c, s = math.cos(t), math.sin(t)
    return np.array([[c, -s, 0], [s, c, 0], [0, 0, 1]])


def about(n, t):
    """Counter-clockwise turn by t about the unit vector n (Rodrigues)."""
    n = np.asarray(n, float)
    k = np.array([[0, -n[2], n[1]], [n[2], 0, -n[0]], [-n[1], n[0], 0]])
    return math.cos(t) * np.eye(3) + math.sin(t) * k + (1 - math.cos(t)) * np.outer(n, n)


def fourier(n):
    m = np.arange(n)
    return np.exp(-2j * np.pi * np.outer(m, m) / n) / math.sqrt(n)


def gram_schmidt(a):
    q = np.zeros_like(a)
    r = np.zeros((a.shape[1],) * 2, a.dtype)
    for k in range(a.shape[1]):
        w = a[:, k].copy()
        for j in range(k):
            r[j, k] = np.vdot(q[:, j], a[:, k])
            w = w - r[j, k] * q[:, j]
        r[k, k] = np.linalg.norm(w)
        q[:, k] = w / r[k, k]
    return q, r


def on_resonance(w1, t1, t2):
    """Matrix of the Bloch equations for (M_y, M_z) during a pulse along x', on resonance."""
    return np.array([[-1 / t2, w1], [-w1, -1 / t1]])


def exp_matrix(a, t):
    lam, v = np.linalg.eig(a)
    return (v * np.exp(lam * t)) @ np.linalg.inv(v)


def exp_steps(a, t, n=20000):
    """Second route: the equation dx/dt = a x stepped in time (fourth order)."""
    x, h = np.eye(a.shape[0]), t / n
    for _ in range(n):
        k1 = a @ x
        k2 = a @ (x + h / 2 * k1)
        k3 = a @ (x + h / 2 * k2)
        x = x + h / 6 * (k1 + 2 * k2 + 2 * k3 + a @ (x + h * k3))
    return x


def ring_array(channels=16, ring=0.14, radius=0.09, step=0.006, width=0.9):
    """Sensitivity of `channels` coils around a disk (points x channels). Each coil is a pair of long wires with
    opposite currents, field per ampere B_x - i B_y ~ 1/(p - p1) - 1/(p - p2), an analytic function of p = x + iy."""
    g = np.arange(-radius, radius + step / 2, step)
    p = np.array([x + 1j * y for x in g for y in g if x * x + y * y <= radius ** 2])
    out = []
    for k in range(channels):
        mid, half = 2 * math.pi * k / channels, width * math.pi / channels
        p1, p2 = ring * np.exp(1j * (mid - half)), ring * np.exp(1j * (mid + half))
        out.append(1 / (p - p1) - 1 / (p - p2))
    s = np.array(out).T
    return s / np.linalg.norm(s) * math.sqrt(s.shape[0])


def array_data(noise=0.004, seed=3, **kw):
    """Readings of the ring for a disk of uniform signal: one row per point, one column per channel."""
    s = ring_array(**kw)
    rng = np.random.default_rng(seed)
    n = noise * (rng.standard_normal(s.shape) + 1j * rng.standard_normal(s.shape)) / math.sqrt(2)
    return s, s + n


def noise_increase(p, speed, step=0.006, radius=0.09):
    """Mean and largest relative increase of the image noise if 16 channels are compressed to p virtual ones, for an
    image reconstructed with the equally compressed sensitivities from every `speed`-th line (aliased points unfolded)."""
    s, data = array_data()
    v = np.linalg.svd(data, full_matrices=False)[2][:p].conj().T
    g = np.arange(-radius, radius + step / 2, step)
    where = [(i, j) for i, x in enumerate(g) for j, y in enumerate(g) if x * x + y * y <= radius ** 2]
    shift = (len(g) + 1) // speed
    folded = {}
    for row, (i, j) in enumerate(where):
        folded.setdefault((i, j % shift), []).append(row)
    out = []
    for rows in folded.values():
        full = np.linalg.inv((s[rows] @ s[rows].conj().T))
        less = np.linalg.inv((s[rows] @ v) @ (s[rows] @ v).conj().T)
        out += list(np.sqrt(np.diag(less).real / np.diag(full).real) - 1)
    return float(np.mean(out)), float(np.max(out))


def write_path(name, points):
    """Points for a TikZ `plot file`: two columns without a header."""
    with open(os.path.join(ROOT, "diagrams", "data", name), "w", encoding="utf-8", newline="\n") as fh:
        fh.write("\n".join(f"{x:.5f} {y:.5f}" for x, y in points) + "\n")


def vec(v, d=3):
    return "(" + ", ".join(f"{x:.{d}f}" for x in np.asarray(v)) + ")"


def sv(a):
    return np.linalg.svd(a, compute_uv=False)


def main() -> None:
    save = lambda name, lines: write_output(__file__, name, lines)  # noqa: E731
    save("b_solve", [
        f"inverse of NEAR: {vec(np.linalg.inv(NEAR)[0])} / {vec(np.linalg.inv(NEAR)[1])}; det {np.linalg.det(NEAR):.3f}",
        f"run 1 {vec(np.linalg.solve(NEAR, RUN1))}, run 2 {vec(np.linalg.solve(NEAR, RUN2))}",
        f"APART: det {np.linalg.det(APART):.3f}, moved coils {vec(np.linalg.solve(APART, MOVED))}",
        f"weighed tubes would read {vec(NEAR @ WEIGHED)} near, {vec(APART @ WEIGHED)} apart, {vec(THREE @ WEIGHED)} with three"])

    q = math.pi / 2
    z = np.array([0, 0, 1.0])
    save("c_rotation", [
        f"x pulse, then y pulse: {vec(rot_y(-q) @ rot_x(-q) @ z, 1)}; y, then x: {vec(rot_x(-q) @ rot_y(-q) @ z, 1)}",
        f"x pulse alone {vec(rot_x(-q) @ z, 1)}; y pulse alone {vec(rot_y(-q) @ z, 1)}",
        f"field along z, quarter turn of M on x: {vec(rot_z(-q) @ np.array([1.0, 0, 0]), 1)}",
        f"exercise: 90x, half turn about z, 90x: {vec(rot_x(-q) @ rot_z(-2 * q) @ rot_x(-q) @ z, 1)}",
        f"exercise: 90x, quarter turn about z, 90x: {vec(rot_x(-q) @ rot_z(-q) @ rot_x(-q) @ z, 1)}"])

    r2 = math.sqrt(2)
    save("d_basis", [
        f"(6, 4): sum axis {10 / r2:.3f}, difference axis {2 / r2:.3f}; squares {50 + 2} = {36 + 16}",
        f"Fourier N = 4, F x for (6, 4, 6, 4): {np.round(fourier(4) @ np.array([6, 4, 6, 4]), 3)}",
        f"phase coils: sigma {vec(sv(np.array([[1, .9j], [.9j, 1]])))}, worst error {vec(worst_error(np.array([[1, .9j], [.9j, 1]]), ERR))}",
        f"phase 30 deg: sigma {vec(sv(np.array([[1, .9 * np.exp(1j * math.pi / 6)], [.9 * np.exp(1j * math.pi / 6), 1]])))}"])

    save("e_eigen", [f"eigenvalues NEAR {vec(np.linalg.eigvalsh(NEAR))}, APART {vec(np.linalg.eigvalsh(APART))}",
                     f"[[2,1],[0,3]] {vec(np.linalg.eigvals(np.array([[2., 1], [0, 3]])))}"])

    x3 = least_squares(THREE, RUN3)
    save("f_squares", [
        f"A^T A = {(THREE.T @ THREE).round(3).tolist()}, A^T b = {vec(THREE.T @ RUN3, 2)}, det {np.linalg.det(THREE.T @ THREE):.4f}",
        f"x = {vec(x3)}; A x = {vec(THREE @ x3)}; residual {vec(RUN3 - THREE @ x3)}",
        f"length of the residual {np.linalg.norm(RUN3 - THREE @ x3):.4f}; with (9.5, 9.5, 0.6): {vec(least_squares(THREE, np.array([9.5, 9.5, .6])))}",
        f"exact answer of the first two readings: third row {THREE[2] @ np.linalg.solve(NEAR, RUN1):.2f}",
        ])

    u, s, vh = np.linalg.svd(SKEW)
    save("g_svd", [
        f"[[3,0],[4,5]]: sigma {vec(s)}; v {vh.round(3).tolist()}; u {u.T.round(3).tolist()}; ratio {s[0] / s[1]:.3f}",
        f"its eigenvalues {vec(np.linalg.eigvals(SKEW))}",
        f"THREE: sigma {vec(sv(THREE))}, u {np.linalg.svd(THREE)[0].T.round(3).tolist()}",
        f"one coil (1, 1) reads 10: shortest {vec(least_squares(np.array([[1., 1.]]), np.array([10.])))}"])

    save("h_condition", ["case      sigma             ratio   worst error (ml)"] + [
        f"{n:8s} {vec(sv(a))}  {sv(a)[0] / sv(a)[-1]:6.2f}   {vec(worst_error(a, ERR))}"
        for n, a in (("near", NEAR), ("apart", APART), ("three", THREE), ("0.01 I", .01 * np.eye(2)))] + [
        f"usual error of a volume, readings with the usual error 0.05 mV: one run {ERR / 2 * np.linalg.norm(np.linalg.inv(NEAR)[0]):.3f},"
        f" 25 runs {ERR / 10 * np.linalg.norm(np.linalg.inv(NEAR)[0]):.3f}",
        "entries of the matrix wrong by 0.1 mV (one reading each): " + ", ".join(
            f"{n} {matrix_error(a, WEIGHED, ERR):.2f}" for n, a in (("near", NEAR), ("apart", APART), ("three", THREE))),
        "one entry wrong by 1 percent: " + ", ".join(
            f"{n} {matrix_error(a, WEIGHED, 0, .01):.3f}" for n, a in (("near", NEAR), ("apart", APART), ("three", THREE))),
        f"figure-of-eight coil with coil 1 only: {vec(worst_error(THREE[[0, 2]], ERR))}, cond {np.linalg.cond(THREE[[0, 2]]):.2f}",
        f"relative: readings {np.linalg.norm(RUN1 - RUN2) / np.linalg.norm(RUN1):.4f}, answers"
        f" {np.linalg.norm([1, -1]) / np.linalg.norm([6, 4]):.4f},"
        f" quotient {np.linalg.norm([1, -1]) / np.linalg.norm([6, 4]) / (np.linalg.norm(RUN1 - RUN2) / np.linalg.norm(RUN1)):.2f}"])

    save("i_regular", ["beta   run 1            run 2            factors          largest error factor"] + [
        f"{b:4.2f}  {vec(least_squares(NEAR, RUN1, b), 2)}  {vec(least_squares(NEAR, RUN2, b), 2)}  "
        f"{vec([1.9 ** 2 / (1.9 ** 2 + b * b), .01 / (.01 + b * b)])}  {max(k / (k * k + b * b) for k in (1.9, .1)):.2f}"
        for b in (0, .05, .1, .2, .3, 1)] + [
        f"three coils, beta 0.1: {vec(least_squares(THREE, RUN3, .1), 2)}"])

    sig, data = array_data()
    k = sv(data) / math.sqrt(data.shape[0])
    k0 = sv(sig) / math.sqrt(data.shape[0])
    energy = np.cumsum(k ** 2) / np.sum(k ** 2)
    save("j_lowrank", [
        f"{data.shape[0]} points, 16 channels", "k  sigma (data)  sigma (no noise)  share of squares kept"] + [
        f"{i + 1:2d}  {k[i]:.5f}   {k0[i]:.5f}   {energy[i]:.6f}" for i in range(16)] + [
        "error against the noise-free data, rank p: " + ", ".join(
            f"{p}: {np.linalg.norm(cut(data, p) - sig) / np.linalg.norm(sig):.4f}" for p in (2, 4, 5, 6, 7, 8, 9, 10, 12, 16))])

    e = 0.05
    bad = np.array([[1, 1], [1, 1 + e]])
    pos = np.array([-2., -1, 1, 2])
    field = np.array([1.2, 3.1, 6.8, 9.1])
    line = np.column_stack([np.ones(4), pos])
    t1, t2, w1 = .5, .05, 2 * math.pi * 50
    lam = np.linalg.eigvals(on_resonance(w1, t1, t2))
    save("x_examples", [
        f"S(0.05): sigma {vec(sv(bad), 4)}, ratio {sv(bad)[0] / sv(bad)[1]:.1f}, 1/sigma2 {1 / sv(bad)[1]:.1f}",
        "S(eps): " + ", ".join(f"{d}: {np.linalg.cond(np.array([[1, 1], [1, 1 + d]])):.1f}" for d in (.2, .1, .05, .01)),
        f"line through 4 field readings: {vec(least_squares(line, field))}, residual {vec(field - line @ least_squares(line, field))},"
        f" sigma {vec(sv(line))}, cond {np.linalg.cond(line):.2f}",
        f"same with positions 10 to 14: cond {np.linalg.cond(np.column_stack([np.ones(4), pos + 12])):.1f}",
        f"[[1,0],[1,1],[0,1]]: sigma {vec(sv(np.array([[1., 0], [1, 1], [0, 1]])))}",
        f"Bloch, 50 Hz, T1 500 ms, T2 50 ms: {lam}; formula {-.5 * (1 / t1 + 1 / t2):.2f} +- {math.sqrt(w1 ** 2 - .25 * (1 / t2 - 1 / t1) ** 2):.2f} i",
        f"exercise tubes, readings (7.0, 6.6): {vec(np.linalg.solve(NEAR, np.array([7.0, 6.6])))}",
        f"coils (1, .7), (.7, 1): {vec(worst_error(np.array([[1, .7], [.7, 1]]), ERR))}; (1,.5),(.5,1): {vec(worst_error(np.array([[1, .5], [.5, 1]]), ERR))}",
        f"weak apart (.3, .06): {vec(worst_error(.3 * APART, ERR))}, cond {np.linalg.cond(.3 * APART):.2f}",
        f"random errors, near: {vec(random_errors(NEAR))}, three: {vec(random_errors(THREE))}, apart {vec(random_errors(APART))}"])

    # ---- plots ---------------------------------------------------------------
    th = np.linspace(0, 2 * math.pi, 145)
    ring = np.array([np.cos(th), np.sin(th)])
    write_path("ch03-svd.dat", (SKEW @ ring).T)
    for name, a in (("near", NEAR), ("apart", APART), ("three", THREE)):
        # errors of the two volumes for all reading errors of total length ERR: an ellipse with half axes ERR / sigma
        ua, sa, vha = np.linalg.svd(a, full_matrices=False)
        write_path(f"ch03-error-{name}.dat", (vha.T @ (ERR * ring / sa[:, None])).T)
    betas = np.logspace(-3, 1, 161)
    rows = [(b, total_error((5, 5), b), total_error((6, 4), b)) for b in betas]
    write_csv("ch03-tikhonov.csv", ("beta", "equal", "unequal"), rows)
    save("i_best", [f"{x}: smallest largest error {min(total_error(x, b) for b in betas):.3f} ml at beta"
                    f" {min(betas, key=lambda b: total_error(x, b)):.3f}; at 0.3: {total_error(x, .3):.3f}"
                    for x in ((5, 5), (5.1, 4.9), (5.6, 4.4), (6, 4), (7, 3))])
    save("j_noise", [f"{p} virtual channels, speed {r}: mean {noise_increase(p, r)[0]:.2%}, largest {noise_increase(p, r)[1]:.2%}"
                     for p in (4, 6, 8, 12) for r in (1, 2, 4)])
    write_csv("ch03-lowrank.csv", ("k", "sigma"), [(i + 1, k[i] / k[0]) for i in range(16)])


def cut(a, p):
    """Best matrix of rank p."""
    u, s, vh = np.linalg.svd(a, full_matrices=False)
    return (u[:, :p] * s[:p]) @ vh[:p]


def random_errors(a, spread=ERR / 2, trials=20000, seed=1):
    """Spread of the two answers if every reading has a random (Gaussian) error."""
    rng = np.random.default_rng(seed)
    e = spread * rng.standard_normal((a.shape[0], trials))
    return (np.linalg.pinv(a) @ e).std(axis=1)


if __name__ == "__main__":
    main()
