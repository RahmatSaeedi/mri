"""Every number and every curve of chapter 28. Run:  python -m ch28.numbers   (from companion/), about three minutes."""
from __future__ import annotations

import numpy as np

from bookdata import publish, read, write_csv, write_output
from ch28 import heat as H
from ch28 import room as R
from ch28 import sheet as S
from ch28 import tube as T
from ch28.fem import Mesh, bar, bar_exact, lines, triangle

LIMIT = read("ch20", "clinical_required_deviation")
LIMIT40 = read("ch20", "clinical_required_deviation_40cm")
KEYS = {}


def key(name, value, unit, note):
    KEYS[name] = {"value": float(value), "unit": unit, "note": note, "tag": "computed", "source": "companion/ch28", "retrieved": "2026-12-24"}


def out_bar():
    exact, mean = bar_exact()
    out = [f"exact: centre {exact:.4f}, mean {mean:.4f} (units mu0 J a^2)", "n   unknowns   centre   error %   mean   error %"]
    rows = []
    for n in (1, 2, 4, 8, 16, 32, 64):
        u, m, k = bar(n)
        out.append(f"{n:3d} {k:6d} {u:9.4f} {100 * (u / exact - 1):8.2f} {m:9.4f} {100 * (m / mean - 1):8.2f}")
        rows.append((1 / n, 100 * (u / exact - 1)))
    K, f = triangle([(0, 0), (1, 0), (1, 1)], 1.0, 1.0)
    out += ["triangle (0,0) (1,0) (1,1):", *("  ".join(f"{v:5.2f}" for v in r) for r in K), "load " + " ".join(f"{v:.4f}" for v in f)]
    write_output(__file__, "b_bar", out)
    write_csv("ch28-bar.csv", ("h", "error"), rows)


def simple_coil(z=0.0):
    a, b, half = 0.50, 0.55, 0.50
    from ch28.steel import MU0
    return MU0 * R.J * half * np.log((b + np.hypot(b, half)) / (a + np.hypot(a, half)))


def out_axis():
    turns = 2 * sum((c[1] - c[0]) * (c[3] - c[2]) * c[4] for c in R.COILS)
    out = [f"ampere-turns of the coils {turns / 1e6:.3f} MA"]
    coil = [(0.50, 0.55, 0.0, 0.50, R.J)]
    zero = np.array([0.0])
    m = Mesh(lines([.5, .55], .02, 1, 15), lines([.5], .02, 1, 15))
    a = R.magnet(m, coils=coil)
    a_simple, right = a.psi, m.read(R.field(m, a.psi)[1], zero, zero)[0]
    f = R.magnet(m, coils=coil, flat=True)
    out.append(f"simple coil: formula {simple_coil():.4f} T, program {right:.4f} T, straight-wire formula by mistake {m.read(m.slope(f.psi)[0], zero, zero)[0]:.4f} T; "
               f"ampere-turns {2 * (R.current(m, coil) * m.area).sum() / 1e6:.4f} of {2 * .05 * .5 * R.J / 1e6:.4f} MA")
    even = np.r_[np.arange(0, 2.41, .04), lines([], .04, 0.0, 12.6)[1:] + 2.4]
    for name, mm in (("lines through the coil edges", R.mesh(.04)), ("even lines, 4 cm", Mesh(even, even))):
        a, q = R.magnet(mm), R.current(mm, R.COILS)
        out.append(f"{name}: ampere-turns {2 * (q * mm.area).sum() / 1e6:.3f} MA, centre {R.on_sphere(mm, a.psi).mean():.3f} T")
    each = [((R.current(mm, [c]) * mm.area).sum() / ((c[1] - c[0]) * (c[3] - c[2]) * c[4]) - 1) * 100 for c in R.COILS]
    out.append("even lines, current of each coil against the right one, %: " + " ".join(f"{v:+.0f}" for v in each))
    g = Mesh(m.x, m.y)
    g.mid = m.p[m.t].mean(1)                                                   # radius of the centroid instead
    h = (m.x[1:5] + m.x[:4]) / 2
    c = m.read(R.field(g, R.magnet(g, coils=coil).psi)[1], h, 0 * h) / m.read(R.field(m, a_simple)[1], h, 0 * h)
    out.append("radius of the centroid in place of the middle: Bz in the cells next to the axis, error %: " + " ".join(f"{100 * (v - 1):.1f}" for v in c))
    write_output(__file__, "c_axis", out)


def out_mesh():
    exact, e0 = R.exact_sphere(), read("ch22", "clinical_energy")
    out = [f"sum of loops: {R.spread(exact):.2f} ppm, energy of chapter 22 {e0 / 1e6:.3f} MJ", "cell cm  nodes  energy MJ  end-coil force MN  mean B  ppm (45 cm)  error of the profile ppm"]
    rows = []
    for step in (.08, .04, .02, .01, .005):
        m = R.mesh(step)
        a = R.magnet(m)
        b = R.on_sphere(m, a.psi)
        err = 1e6 * np.ptp(b - exact) / 3
        out.append(f"{100 * step:5.1f} {len(m.p):8d} {R.energy(a) / 1e6:9.3f} {R.end_coil_force(m, a.psi) / 1e6:9.3f} {b.mean():9.5f} {R.spread(b):9.1f} {err:9.1f}")
        rows.append((100 * step, R.energy(a) / 1e6, R.spread(b), err))
    e = [r[1] for r in rows]
    limit = e[-1] + (e[-1] - e[-2]) / 3
    out.append("energy steps " + " ".join(f"{b - a:.3f}" for a, b in zip(e, e[1:])) + ", ratios " + " ".join(f"{(b - a) / (c - b):.1f}" for a, b, c in zip(e, e[1:], e[2:])))
    ratio = [a[3] / b[3] for a, b in zip(rows, rows[1:])]
    order = np.log2(ratio[-1])
    cell = rows[-1][0] * (1 / rows[-1][3]) ** (1 / order)
    out.append("error ratios " + " ".join(f"{v:.2f}" for v in ratio) + f"; if the last one goes on (order {order:.2f}): 1 ppm at {10 * cell:.2f} mm, about {len(m.p) * (rows[-1][0] / cell) ** 2 / 1e6:.0f} million nodes")
    out.append(f"energy continued to cell size zero {limit:.4f} MJ")
    need = [r[0] * np.sqrt(1 / r[3]) for r in rows]
    out.append("cell for 1 ppm by the square law, cm: " + " ".join(f"{v:.2f}" for v in need))
    write_output(__file__, "d_mesh", out)
    write_csv("ch28-mesh.csv", ("h", "energy", "ppm", "limit"), [(r[0], 1e6 * abs(r[1] / limit - 1), r[3], 10) for r in rows])


def out_far():
    exact = R.exact_sphere()
    out, rows = ["boundary m   mean T at 4 cm, at 2 cm   error of the mean ppm   ppm at 2 cm"], []
    base = None
    for far in (30, 15, 10, 7, 5, 4, 3, 2, 1.5):
        b4, b2 = (R.on_sphere(m, R.magnet(m).psi) for m in (R.mesh(.04, far=far), R.mesh(.02, far=far)))
        base = b2 if base is None else base
        out.append(f"{far:5.1f} {b4.mean():9.5f} {b2.mean():9.5f} {1e6 * (b2.mean() - base.mean()) / 3:9.1f} {R.spread(b2):8.1f} {1e6 * np.ptp(b2 - base) / 3:9.3f}")
        if far < 30:
            rows.append((far, 1e6 * abs(b2.mean() - base.mean()) / 3, 1e6 * np.ptp(b2 - base) / 3))
    out.append("corridor on the axis (mT), 2 cm cells up to 4.4 m, the same lines for every boundary:")
    zero, r, z = np.array([0.0]), [v for c in R.COILS for v in c[:2]], [v for c in R.COILS for v in c[2:4]]
    for far in (5, 10, 15, 30):
        m = Mesh(lines(r, .02, 1.0, far), lines(z, .02, 4.4, far))
        out.append(f"{far:5.1f} {1e3 * m.read(R.field(m, R.magnet(m).psi)[1], zero, zero + R.CORRIDOR)[0]:8.3f}")
    out.append(f"loops {1e3 * S.coil_field(np.array([[0, 0, R.CORRIDOR]]))[0, 2]:8.3f}")
    write_output(__file__, "e_far", out)
    write_csv("ch28-far.csv", ("far", "mean", "shape"), rows)


def out_steel():
    from ch28.steel import h_of_b, mu_r
    write_csv("ch28-steel.csv", ("b", "h", "mu"), [(b, float(h_of_b(b)), float(mu_r(b))) for b in np.r_[np.geomspace(.0025, .1, 25), np.linspace(.12, 1.8, 43)]])
    out = ["mu_r at 0.0025, 0.05, 0.1, 1.0, 1.5, 1.8 T: " + " ".join(f"{float(mu_r(b)):.0f}" for b in (.0025, .05, .1, 1, 1.5, 1.8)),
           "full model: steel     plate ppm   corridor mT  largest B in the steel T   passes"]
    for name, kw in (("curve", {}), ("mu_r 1000", {"linear": 1000}), ("mu_r 100", {"linear": 100}), ("twice the H", {"scale": 2}), ("half the H", {"scale": .5})):
        m2 = R.mesh(.04, R.PLATE, False)
        a = R.magnet(m2)
        p = R.magnet(m2, R.PLATE, **kw)
        d = R.on_sphere(m2, p.psi) - R.on_sphere(m2, a.psi)
        st = m2.inside(0, R.PLATE[2], *R.PLATE[:2])
        b = R.size(m2, p.psi)[st]
        out.append(f"{name:12s} {1e6 * np.ptp(d) / 3:8.2f} {1e3 * R.corridor(m2, p.psi)[0]:8.3f} {b.max():8.3f} mu {mu_r(np.median(b)):6.0f} {p.iterations:4d}")
        if name == "curve":
            out += [f"   pass {h[0]:2d}: largest change {100 * h[1]:8.3f} %" for h in p.history]
    write_output(__file__, "f_steel", out)


def straight(p, b):
    """b without its linear part, and the slopes (T/m)."""
    A = np.c_[np.ones(len(p)), p]
    k = np.linalg.lstsq(A, b, rcond=None)[0]
    return b - A[:, 1:] @ k[1:], k[1:]


def corridor_points():
    X, Y = np.meshgrid(np.arange(-4.5, 4.51, .15), np.arange(-1, 1.91, .1))
    return np.stack([X.ravel(), Y.ravel(), np.full(X.size, R.CORRIDOR)], 1)


def with_opening(d, x1, x2, y1, y2):
    x, y, _, hx, hy = S.wall_cells(d)
    return x, y, ~((x > x1) & (x < x2) & (y > y1) & (y < y2)), hx, hy


def out_plate():
    exact, out, prof = R.exact_sphere(), ["mirror  cell  without  with   difference pp  mean   true + difference   orders 1..4"], {}
    for mirror in (True, False):
        for step in (.04, .02, .01) if mirror else (.04, .02):
            m = R.mesh(step, R.PLATE, mirror)
            a, p = R.magnet(m), R.magnet(m, R.PLATE)
            A, P = R.on_sphere(m, a.psi), R.on_sphere(m, p.psi)
            prof[mirror, step] = A, P
            out.append(f"{mirror!s:6s} {100 * step:4.0f} {R.spread(A):8.1f} {R.spread(P):8.1f} {1e6 * np.ptp(P - A) / 3:8.3f} {1e6 * (P - A).mean() / 3:8.2f} "
                       f"{R.spread(exact + P - A):8.2f}   " + " ".join(f"{v:6.3f}" for v in R.orders(P - A)[1:]) + f"  corridor {1e3 * R.corridor(m, a.psi)[0]:.3f} {1e3 * R.corridor(m, p.psi)[0]:.3f}")
    key("clinical_plate_fe_wrong", R.spread(prof[True, .04][1]), "ppm", "what the 4 cm mesh with a mirror shows, with plate")
    P45, P40, C = S.sphere_points(.225), S.sphere_points(.2), corridor_points()
    c45, c40, cc = S.coil_field(P45)[:, 2], S.coil_field(P40)[:, 2], S.coil_field(C)
    out.append(f"coils alone {S.ppm(c45):.2f} ppm, 40 cm {S.ppm(c40):.2f}, corridor {1e3 * np.linalg.norm(cc, axis=1).max():.3f} mT")
    out.append("second route:            plate pp  mean  total  without slope | 40 cm total, without slope | slope uT/m | corridor mT at x, y")
    keep = {}
    for name, grid, t, z, sc in (("disc 10 mm", S.disc_cells(R.PLATE[2], .12), .01, 3.5, 1), ("wall 10 mm", S.wall_cells(.12), .01, 3.5, 1),
                                 ("wall 5 mm", S.wall_cells(.12), .005, 3.5, 1), ("wall 20 mm", S.wall_cells(.12), .02, 3.5, 1),
                                 ("wall 10, poor steel", S.wall_cells(.12), .01, 3.5, 2), ("wall 20, poor steel", S.wall_cells(.12), .02, 3.5, 2),
                                 ("wall 10, better steel", S.wall_cells(.12), .01, 3.5, .5), ("wall 10, 10 mm off", S.wall_cells(.12), .01, 3.51, 1),
                                 ("wall 10 at 4.7 m", S.wall_cells(.12), .01, 4.7, 1),
                                 ("0.2 m above floor", S.cells(-3.5, 3.5, R.FLOOR + .2, R.FLOOR + 2.9, .12), .01, 3.5, 1),
                                 ("open door 1.0 x 2.1", with_opening(.1, -.5, .5, R.FLOOR, R.FLOOR + 2.1), .01, 3.5, 1)):
        s = S.magnetize(grid, z + t / 2, t, sc)
        d, d4 = S.plate_field(s, P45)[:, 2], S.plate_field(s, P40)[:, 2]
        r, k = straight(P45, c45 + d)
        r4, _ = straight(P40, c40 + d4)
        f = np.linalg.norm(cc + S.plate_field(s, C), axis=1)
        keep[name] = d, s, f, S.ppm(c45 + d), S.ppm(r), S.ppm(r4), abs(k[2])
        out.append(f"{name:22s} {S.ppm(d):7.3f} {1e6 * d.mean() / 3:7.2f} {S.ppm(c45 + d):7.2f} {S.ppm(r):7.2f} | {S.ppm(c40 + d4):6.2f} {S.ppm(r4):6.2f} | {1e6 * np.hypot(*k[1:]):6.1f} | "
                   f"{1e3 * f.max():6.3f} {C[f.argmax()][0]:5.2f} {C[f.argmax()][1]:5.2f} | force {S.force(s):6.1f} N")
    d = keep["wall 10, 10 mm off"][0] - keep["wall 10 mm"][0]
    out.append(f"moving the plate by 10 mm: {S.ppm(d):.3f} ppm peak to peak, mean {1e6 * d.mean() / 3:.2f} ppm")
    write_output(__file__, "g_plate", out)
    w = keep["wall 10 mm"]
    key("clinical_wall_plate_ppm", S.ppm(w[0]), "ppm", "steel plate 7.0 x 2.9 m, 10 mm, 3.5 m from the centre: its own field in the 45 cm sphere, peak to peak")
    key("clinical_wall_plate_added_deviation_ppm", w[3] - S.ppm(c45), "ppm", "rise of the deviation of the 45 cm sphere, from the design of chapter 22 to the design with the plate")
    key("clinical_wall_plate_gradient", w[6], "T/m", "slope of the plate's field along the axis")
    key("clinical_wall_plate_force", abs(S.force(w[1])), "N", "axial pull between plate and magnet")
    key("clinical_wall_plate_total_ppm", w[3], "ppm", "design of chapter 22 with that plate, before shimming, 45 cm")
    key("clinical_wall_plate_after_linear_ppm", w[4], "ppm", "the same after the linear part is removed")
    key("clinical_wall_plate_shift_ppm", 1e6 * w[0].mean() / 3, "ppm", "rise of the mean field")
    key("clinical_wall_plate_corridor", w[2].max(), "T", "largest field 0.10 m behind the inner face of the plate, steel of TEAM 13")
    key("clinical_wall_plate_corridor_poor_steel", keep["wall 10, poor steel"][2].max(), "T", "the same, steel that needs twice the H")
    # curves on the sphere, from the +z pole to the -z pole
    disc = keep["disc 10 mm"][1]
    pts = np.stack([.225 * np.sin(R.ANGLES), 0 * R.ANGLES, .225 * np.cos(R.ANGLES)], 1)
    dz = S.plate_field(disc, pts)[:, 2]
    n = lambda v: 1e6 * (v - v.mean()) / 3                                       # noqa: E731
    A, B = prof[True, .04]
    D = prof[False, .02][1] - prof[False, .02][0]
    write_csv("ch28-sphere.csv", ("a", "exact", "bare", "plate", "mirror", "full", "charges"),
              list(zip(np.degrees(R.ANGLES), n(exact), n(A), n(B), n(B - A), n(D), n(dz)))[::3])


def out_picture():
    """Field lines for the scene: contours of psi, right half of the room, both sides of the axis."""
    import contourpy
    m = R.mesh(.04, R.PLATE)
    for name, plate in (("bare", None), ("plate", R.PLATE)):
        a = R.magnet(m, plate)
        psi = a.psi.reshape(m.nx, m.ny)
        gen = contourpy.contour_generator(m.y, m.x, psi)
        rows = []
        for level in (.002, .004, .007, .011, .016, .024, .04, .08, .16, .28):
            for line in gen.lines(level):
                pts = [(z, r) for z, r in line if z <= 4.6 and r <= 2.9]
                last = None
                for z, r in pts:
                    if last and np.hypot(z - last[0], r - last[1]) > .6:
                        rows.append((np.nan, np.nan))
                    if last is None or np.hypot(z - last[0], r - last[1]) > .03 or abs(z - 3.5) < .1:
                        rows.append((round(z, 3), round(r, 3)))
                        last = z, r
                rows.append((np.nan, np.nan))
        write_csv(f"ch28-lines-{name}.csv", ("z", "r"), rows)


def out_heat():
    out = [f"length {H.LENGTH} m, {H.POWER} W, loss {H.LOSS} W/K, h = {H.Body().h:.1f} W/(m2 K), Biot number h d/k = {H.Body().h * (H.R2 - H.R1) / H.K_BODY:.2f}",
           "aluminium mm, where        top-bottom K   x 571 ppm/K   mean K   heat out W"]
    for inside in (True, False):
        for s in (0, .001, .002, .003, .005):
            b = H.Body(s, inside)
            u = b.steady()
            d = b.top_minus_bottom(u)
            out.append(f"{1e3 * s:4.0f} {'bore' if inside else 'outside':8s} {d:8.2f} {H.PPM_PER_KELVIN * d:8.0f} {b.mean(u):8.2f} {b.lost(u):8.3f}")
    f = H.Body(0, nr=48, na=144)
    out.append(f"finer mesh {f.top_minus_bottom(f.steady()):.3f} K")
    for a, b_ in ((H.Body(0, whole_power_in_half=True), "whole power put into the half model"),
                  (H.Body(0, nr=48, na=144, whole_power_in_half=True), "the same, finer mesh")):
        u = a.steady()
        out.append(f"{b_}: {a.top_minus_bottom(u):.3f} K, heat out {a.lost(u):.2f} W")
    out.append("direct, every cube of chapter 26 with its own temperature: top-bottom K, ppm, ppm without the linear part, slope mT/m")
    for name, kw in (("3.6 W, no metal", {}), ("1.1 W, no metal", {"power": 1.1}), ("3.6 W, 1 mm", {"sleeve": .001, "inside": True}), ("3.6 W, 3 mm", {"sleeve": .003, "inside": True}),
                     ("8 W/(m2 K) on the outer face only", {"h": H.FACE}), ("the same, 1 mm", {"h": H.FACE, "sleeve": .001, "inside": True})):
        b = H.Body(**kw)
        u = b.steady()
        p = H.cube_ppm(b, u)
        out.append(f"{name:34s} {b.top_minus_bottom(u):6.2f} {p[0]:7.0f} {p[1]:6.0f} {1e3 * p[2]:7.3f}")
        if not kw:
            key("bench_top_bottom_ppm", p[0], "ppm", "field of the 20 cm sphere for that heat, every cube with its own temperature, peak to peak")
            key("bench_top_bottom_ppm_after_linear", p[1], "ppm", "the same after the linear part is removed")
    out.append("other assumptions, no aluminium | 3 mm in the bore")
    for name, kw in (("k 0.2", dict(k_body=.2)), ("k 1", dict(k_body=1.)), ("k 2", dict(k_body=2.)), ("entry 30", dict(entry=30)), ("entry 90", dict(entry=90))):
        v = [q.top_minus_bottom(q.steady()) for q in (H.Body(0, **kw), H.Body(.003, True, **kw))]
        out.append(f"{name:9s} {v[0]:6.2f} {v[1]:6.2f}   ring model {H.ring_model(0, kw.get('k_body', .5), entry=kw.get('entry', 60)):6.2f}")
    out.append(f"ring model, one temperature through the thickness: {H.ring_model(0):.2f} K")
    rows = {}
    for name, s in (("plain", 0), ("alu", .003)):
        b = H.Body(s, True)
        o, e, l, st = b.run(8 * 3600, 60)
        o2 = H.Body(s, True).run(3600, 600)[0]
        rows[name] = o
        out.append(f"{name}: after 1, 2, 4, 8 h {[round(float(np.interp(3600 * t, o[:, 0], o[:, 2])), 2) for t in (1, 2, 4, 8)]} K; entered {e / 1e3:.2f} kJ, left {l / 1e3:.2f}, stored {st / 1e3:.2f}; 1 h with steps of 600 s {o2[-1][2]:.3f}, of 60 s {np.interp(3600, o[:, 0], o[:, 2]):.3f}")
    write_output(__file__, "h_heat", out)
    write_csv("ch28-heat-time.csv", ("t", "plain", "alu"), [(a[0] / 3600, a[2], c[2]) for a, c in zip(rows["plain"][::10], rows["alu"][::10])])
    prof = []
    for s in (0, .003):
        b = H.Body(s, True)
        u = b.steady().reshape(b.m.nx, b.m.ny)
        prof.append((np.degrees(b.m.y), u[0], u[-1]))
    write_csv("ch28-heat-angle.csv", ("a", "in", "out", "inalu", "outalu"), list(zip(prof[0][0], *prof[0][1:], *prof[1][1:])))
    b = H.Body(0)
    key("bench_top_bottom_difference", b.top_minus_bottom(b.steady()), "K", "3.6 W without pause, all of it entering the upper 120 degrees of the bore, plastic holder 0.5 W/(m K); assumed")
    b = H.Body(.003, True)
    key("bench_top_bottom_difference_aluminium", b.top_minus_bottom(b.steady()), "K", "the same with 3 mm of aluminium on the bore face")


def out_tube():
    C, out, rows = T.C8, ["wall mm   ring model   elements 8, 1 through the wall   (1 ms after the ramp)"], []
    for name in ("aluminium", "steel"):
        d, s = C.WALL[name], C.SIG[name]
        out.append(f"{name} {1e3 * d:.0f} mm: ring {C.fraction(C.wall_modes(s, d), 1e-3):.4f}, elements {T.response(d, s, 4):.4f}, finer {T.response(d, s, 4, .01, 1.25e-5):.4f}")
    for d in (.0025, .005, .01, .015, .02, .03, .04):
        s = C.SIG["aluminium"]
        ring, many, one = C.fraction(C.wall_modes(s, d), 1e-3), T.response(d, s, 8, .02, 1.25e-5), T.response(d, s, 1, .02, 1.25e-5)
        out.append(f"{1e3 * d:5.1f} {ring:8.4f} {many:8.4f} {one:8.4f}   crossing time {1e3 * C.crossing_time(d, s):.3f} ms")
        rows.append((1e3 * d, 100 * ring, 100 * many, 100 * one))
    write_output(__file__, "i_tube", out)
    write_csv("ch28-tube.csv", ("d", "ring", "many", "one"), rows)


def main():
    for f in (out_bar, out_axis, out_mesh, out_far, out_steel, out_plate, out_picture, out_heat, out_tube):
        f()
    publish("ch28", KEYS)


if __name__ == "__main__":
    main()
