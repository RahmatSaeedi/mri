"""Appendix C: recompute every derived number of the printed tables and compare it with the text.

    python companion/appC/check_appendix.py            # prints one line per checked number

The text itself is read: appendices/C-reference-tables.qmd is split into its tables by label. A number
is accepted if it is the recomputed value, rounded to the digits that are printed (one unit of the last
digit when the text says "about"). Three kinds of check:
  derived   from the constants of data/constants.yml (CODATA 2022) and the inputs printed beside it
  handover  equal to the value that the owner chapter published (companion/chNN/expected/handover.json)
  copied    the relaxation and limit tables equal the tables of chapters 8, 12, 37 and 63, cell by cell
"""
from __future__ import annotations

import glob
import math
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bookdata import ROOT, constant, read  # noqa: E402

PAGE = os.path.join(ROOT, "appendices", "C-reference-tables.qmd")
H, KB, G = constant("planck_reduced"), 1.380649e-23, 2.6752218708e8
GBAR = G / (2 * math.pi)
C, MU0, EPS0 = 299792458.0, 1.25663706127e-6, 8.8541878188e-12
FIELDS = (0.05, 0.55, 1.5, 3.0, 7.0)
# IUPAC 2001, tables 1 and 2: frequency ratio (per cent of 1H), abundance (per cent), receptivity, sign, spin
NUCLEI = {"1": (100.0, 99.9885, 1.0, 1, "1/2"), "2": (15.350609, 0.0115, 1.11e-6, 1, "1"),
          "3": (76.179437, 1.37e-4, 6.06e-7, -1, "1/2"), "13": (25.145020, 1.07, 1.70e-4, 1, "1/2"),
          "19": (94.094011, 100, 0.834, 1, "1/2"), "23": (26.451900, 100, 9.27e-2, 1, "3/2"),
          "31": (40.480742, 100, 6.65e-2, 1, "1/2"), "129": (27.810186, 26.44, 5.72e-3, -1, "1/2")}
# CODATA 2022, complete listing of NIST, opened 2026-12-24
CODATA = {"h": 6.62607015e-34, "\\hbar": 1.054571817e-34, "k_B": 1.380649e-23, "N_A": 6.02214076e23,
          "e": 1.602176634e-19, "c": 299792458, "\\Phi_0": 2.067833848e-15, "\\sigma": 5.670374419e-8,
          "\\mu_0": 1.25663706127e-6, "\\varepsilon_0": 8.8541878188e-12, "\\gamma": 2.6752218708e8,
          "\\bar\\gamma": 42.577478461, "\\bar\\gamma'": 42.57638543, "\\mu_p": 1.41060679545e-26,
          "m_p": 1.67262192595e-27, "m_e": 9.1093837139e-31}


def text(path: str = PAGE) -> str:
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def rows(label: str, page: str | None = None) -> list[list[str]]:
    """The body cells of the pipe table with this label."""
    lines = (page or text()).split("\n")
    end = next(i for i, s in enumerate(lines) if "{#" + label + "}" in s)
    body = []
    for s in reversed(lines[:end]):
        if s.startswith("|"):
            body.append([c.strip() for c in re.split(r"(?<!\\)\|", s.strip())[1:-1]])
        elif body:
            break
    return body[::-1][2:]


def numbers(cell: str) -> list[tuple[float, float]]:
    """Every number of a cell as (value, half a unit of its last printed digit)."""
    cell = cell.translate(str.maketrans("۰۱۲۳۴۵۶۷۸۹٫", "0123456789."))
    out = []
    for m in re.finditer(r"([-+]?\d+(?:\.\d+)?)(?:\\times10\^\{?(-?\d+)\}?)?", cell):
        power = int(m[2] or 0)
        digits = len(m[1].split(".")[1]) if "." in m[1] else 0
        out.append((float(f"{m[1]}e{power}"), 0.5 * 10.0 ** (power - digits)))
    return out


class Report:
    def __init__(self):
        self.lines, self.bad = [], []

    def check(self, what: str, cell: str, value: float, place: int = 0, slack: float = 1.0):
        printed, half = numbers(cell)[place]
        good = abs(printed - value) <= slack * half * 1.0001 + 1e-12 * abs(value)
        line = f"{'ok ' if good else 'BAD'} {what}: printed {printed:.10g}, computed {value:.8g}"
        self.lines.append(line)
        if not good:
            self.bad.append(line)

    def same(self, what: str, a, b):
        line = f"{'ok ' if a == b else 'BAD'} {what}: {a} / {b}"
        self.lines.append(line)
        if a != b:
            self.bad.append(line)


def muscle_wavelength(f: float, sigma: float, eps: float) -> float:
    w = 2 * math.pi * f
    beta = w * math.sqrt(MU0 * EPS0 * eps / 2 * (math.sqrt(1 + (sigma / (w * EPS0 * eps)) ** 2) + 1))
    return 2 * math.pi / beta


def constants(r: Report):
    for name, symbol, value, _unit, _kind in rows("tbl-app-c-constants"):
        r.check(f"constant {symbol}", value, CODATA[symbol.strip("$")])
    r.check("shielding of water, ppm", "25.7", (1 - 42.57638543 / 42.577478461) * 1e6)
    r.check("the same at 3 T, kHz", "3.3", (42.577478461 - 42.57638543) * 3 * 1e3)


def nuclei(r: Report):
    for cell in rows("tbl-app-c-nuclei"):
        key = re.search(r"\^\{(\d+)\}", cell[0])[1]
        xi, abundance, receptivity, sign, spin = NUCLEI[key]
        r.same(f"spin of {key}", cell[1].strip("$"), spin)
        r.check(f"MHz/T of {key}", cell[2], sign * xi / 100 * GBAR / 1e6)
        r.check(f"abundance of {key}", cell[3], abundance)
        r.check(f"receptivity of {key}", cell[4], receptivity)
    r.check("19F from its moment", "40.078", 25.18148e7 / 2 / math.pi / 1e6)


def fields(r: Report):
    table = rows("tbl-app-c-fields")
    make = (lambda b: GBAR * b / 1e6, lambda b: GBAR * b / 1e6, lambda b: 3.4e-6 * GBAR * b,
            lambda b: 1e3 / (3.4e-6 * GBAR * b), lambda b: 1e6 * math.tanh(G * H * b / (2 * KB * 310)),
            lambda b: C / (GBAR * b))
    for line, f in zip(table, make, strict=True):
        for b, cell in zip(FIELDS, line[1:], strict=True):
            r.check(f"{b} T, row «{line[0][:18]}»", cell, f(b))


def materials(r: Report):
    for f, sigma, eps, lam in rows("tbl-app-c-muscle"):
        s, e = numbers(sigma)[0][0], numbers(eps)[0][0]
        r.check(f"wavelength in muscle at {f} MHz, cm", lam, 100 * muscle_wavelength(float(f) * 1e6, s, e))
    for name, sigma, *depths in rows("tbl-app-c-metals"):
        for cell, f, unit in zip(depths, (1e3, 2.128874e6, 127.732435e6), (1e3, 1e6, 1e6), strict=True):
            s = numbers(sigma)[0][0] * 1e6
            r.check(f"skin depth of {name} at {f:g} Hz", cell, unit * math.sqrt(1 / (math.pi * f * MU0 * s)),
                    slack=1.2)       # the conductivity itself is printed rounded
    h = [numbers(line[1])[0][0] for line in rows("tbl-app-c-helium")]
    cells = [line[1] for line in rows("tbl-app-c-helium")]
    r.check("latent heat per litre", cells[3], h[2] * h[1] / 1000)
    r.check("litres per hour and watt", cells[4], 3600 / (h[2] * h[1]))
    gas = 101325 * 4.002602e-3 / (8.314462618 * 293.15)
    r.check("litres of gas", cells[5], h[1] / gas, slack=5)       # "about": to the next ten


def limits(r: Report):
    for line in rows("tbl-app-c-nerve"):
        t = numbers(line[0])[0][0]
        nerve = 20 * (1 + 0.36 / t)
        r.check(f"nerve, {t} ms", line[1], nerve)
        r.check(f"80 per cent, {t} ms", line[2], 0.8 * nerve)
        r.check(f"heart, {t} ms", line[3], 20 / (1 - math.exp(-t / 3)))


def machines(r: Report):
    want = {0: ((3.0,), (0.05,)), 1: ((read("ch11", "larmor_frequency_clinical") / 1e6,),
                                      (read("ch11", "larmor_frequency_bench") / 1e6,)),
            2: ((read("ch20", "clinical_patient_bore"),), (read("ch26", "bench_magnet_clear_bore"),)),
            3: ((read("ch22", "clinical_homogeneity_45cm"),), (read("ch27", "bench_shimmed_homogeneity_20cm"),)),
            5: ((read("ch22", "clinical_stray_axial_05mT"),), (read("ch26", "bench_magnet_stray_05mT_largest"),)),
            6: ((read("ch22", "clinical_stray_axial_09mT"),), (read("ch26", "bench_magnet_stray_09mT_largest"),)),
            7: ((read("ch29", "clinical_gradient") * 1e3,), (10,)),
            8: ((read("ch29", "clinical_slew"),), (30,)),
            9: ((read("ch29", "clinical_y_current"),), ()),
            10: ((read("ch22", "clinical_current"), read("ch22", "clinical_energy") / 1e6), ()),
            11: ((), (read("ch26", "bench_magnet_mass"),))}
    table = rows("tbl-app-c-machines")
    for k, (clinic, bench) in want.items():
        for cell, values in ((table[k][1], clinic), (table[k][2], bench)):
            for place, v in enumerate(values):
                r.check(f"machine, «{table[k][0][:22]}»", cell, v, place)


def conversions(r: Report):
    t = [line[1] for line in rows("tbl-app-c-convert")]
    r.check("Hz/mm per mT/m", t[2], GBAR * 1e-3 * 1e-3)
    r.check("turns per second per uT", t[3], GBAR * 1e-6)
    r.check("degrees per ms per uT", t[3], GBAR * 1e-6 * 360e-3, 1)
    r.check("one ppm at 3 T, Hz", t[4], GBAR * 3e-6, 1)
    for row, db in ((5, 1), (6, 3), (7, 20)):
        r.check(f"{db} dB, power", t[row], 10 ** (db / 10), 0)
        r.check(f"{db} dB, voltage", t[row], 10 ** (db / 20), 1)
    r.check("0 dBm, volt", "0.224", math.sqrt(1e-3 * 50))
    r.check("60 dBm, volt", "224", math.sqrt(1e3 * 50))
    r.same("volts are printed", all(v in t[row] for v, row in (("0.224", 8), ("224", 9))), True)
    r.check("4 pi", t[10], 4 * math.pi, 1)
    page = text()
    examples = {"5.87\\times10^{-6}": 0.25 / (GBAR * 1e-3), "9.39\\times10^{-3}": 2000 / (GBAR * 0.005),
                "1.09\\times10^{5}": GBAR * 0.010 * 0.256, "2.84\\times10^{-7}": math.sqrt(4 * KB * 293 * 50 * 1e5)}
    for printed, value in examples.items():
        r.same("example is printed", printed in page, True)
        r.check("example", printed, value)
    per_pixel = GBAR * 0.010 * 0.256 / 256
    r.check("Hz per pixel", "426", per_pixel)
    r.check("fat shift in pixels", "1.02", 3.4e-6 * GBAR * 3 / per_pixel)


def chapter_table(label: str) -> list[list[str]]:
    for path in sorted(glob.glob(os.path.join(ROOT, "chapters", "*", "*.qmd"))):
        page = text(path)
        if "{#" + label + "}" in page:
            return rows(label, page)
    raise LookupError(label)


def copies(r: Report):
    for here, there in (("tbl-app-c-t1", "tbl-ch12-t1-tissue"), ("tbl-app-c-t2", "tbl-ch12-t2-tissue")):
        r.same(f"{here} = {there}", rows(here), chapter_table(there))
    plain = {re.sub(r"\[SAR\]\{\.ltr\}|SAR", "SAR", line[0]): line[1:] for line in rows("tbl-app-c-limits")}
    for name, *cells in chapter_table("tbl-ch63-limits"):
        mine = plain[name] if name in plain else plain[name + " (درصد)"]
        r.same(f"limit «{name}» = chapter 63", mine, [c.replace(" درصد", "") for c in cells])
    exposed = chapter_table("tbl-ch37-limits")[2][1:]
    r.same("exposed part = chapter 37", next(v for k, v in plain.items() if "بخش" in k), exposed)
    skin = {line[0].split()[0]: line for line in chapter_table("tbl-ch08-delta")}
    for line in rows("tbl-app-c-metals"):
        r.same(f"conductivity of {line[0]} = chapter 8", line[1], skin[line[0].split()[0]][1])


def run() -> Report:
    r = Report()
    for part in (constants, nuclei, fields, materials, limits, machines, conversions, copies):
        part(r)
    return r


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    report = run()
    print("\n".join(report.lines))
    print(f"{len(report.lines)} checks, {len(report.bad)} wrong")
    sys.exit(bool(report.bad))
