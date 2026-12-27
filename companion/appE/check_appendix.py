"""Appendix E: compare the numbers of the printed tables with the chapters.

    python companion/appE/check_appendix.py            # prints one line per checked number

The text itself is read: appendices/E-reference-designs-bom.qmd is split into its tables by label.
  handover  a printed number equals the value its owner chapter published
            (companion/chNN/expected/handover.json), rounded to the printed digits
  lesson    every number of a table with a column of lessons is found in the text of the lesson
            that its row names (a change of unit by 100 or by 1000 is allowed)
  kind      a row marked as assumed, computed or published agrees with the tag of the handover file
  links     every label in the appendix exists; no table cell carries a price
What it does not show: that the chapters themselves are right.
"""
from __future__ import annotations

import glob
import json
import os
import re
import sys

sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from bookdata import ROOT, read  # noqa: E402

PAGE = os.path.join(ROOT, "appendices", "E-reference-designs-bom.qmd")
DIGITS = str.maketrans("۰۱۲۳۴۵۶۷۸۹٫", "0123456789.")
KINDS = {"محاسبه": "computed", "فرض": "assumed", "منتشرشده": "document"}
# table: [(start of the row's name, column, place in the cell, chapter, key, scale)]
HANDOVER = {
    "bench-magnet": [
        ("میدان مرکز", 1, 0, 26, "bench_magnet_field_centre", 1e3),
        ("همان، با رواداری", 1, 0, 26, "bench_magnet_field_centre_least", 1e3),
        ("همان، با رواداری", 1, 1, 26, "bench_magnet_field_centre_largest", 1e3),
        ("بسامد لارمور", 1, 0, 11, "larmor_frequency_bench", 1e-6),
        ("قطر آزاد", 1, 0, 26, "bench_magnet_clear_bore", 1),
        ("طول، بدون قاب", 1, 0, 26, "bench_magnet_length", 1),
        ("قطر بیرونی", 1, 0, 26, "bench_magnet_outer_diameter", 1),
        ("قطر بیرونی", 1, 1, 27, "bench_outer_diameter_with_trays", 1),
        ("حلقه‌های دولایه", 1, 0, 26, "bench_magnet_rings", 1),
        ("تعداد مکعب", 1, 0, 26, "bench_magnet_cubes", 1),
        ("ضلع مکعب", 1, 0, 26, "bench_magnet_cube_side", 1e3),
        ("پسماند اسمی", 1, 0, 26, "bench_magnet_remanence", 1),
        ("بیشترین اصلاح", 1, 0, 26, "bench_magnet_pocket_turn_back_largest", 1),
        ("جرم مکعب", 1, 0, 26, "bench_magnet_mass", 1),
        ("جرم با قاب", 1, 0, 26, "bench_magnet_total_mass_estimate", 1),
        ("ضریب دمایی", 1, 0, 26, "bench_magnet_temperature_coefficient", 1e6),
        ("بیشترین دمای", 1, 0, 26, "bench_magnet_warmest", 1),
        ("ثابت زمانی", 1, 0, 26, "bench_magnet_time_constant", 1),
        ("دورترین نقطه خط ۰٫۹", 1, 0, 26, "bench_magnet_stray_09mT_largest", 1),
        ("دورترین نقطه خط ۰٫۵", 1, 0, 26, "bench_magnet_stray_05mT_largest", 1),
        ("نیروی دو مکعب", 1, 0, 26, "bench_magnet_cube_pair_force", 1),
        ("بزرگ‌ترین نیرو", 1, 0, 26, "bench_magnet_largest_cut_force", 1)],
    "bench-homogeneity": [
        ("بیشترین مقدار", 1, 0, 20, "bench_required_deviation", 1),
        ("طرح روی", 1, 0, 26, "bench_magnet_design_homogeneity_20cm", 1),
        ("پس از ساخت", 1, 0, 26, "bench_magnet_built_homogeneity_20cm", 1),
        ("همان، با مکعب", 1, 0, 26, "bench_magnet_loose_homogeneity_20cm", 1),
        ("پس از دو دور", 1, 0, 27, "bench_shimmed_homogeneity_20cm", 1),
        ("همان، بازه", 1, 0, 27, "bench_shimmed_homogeneity_20cm_p5", 1),
        ("همان، بازه", 1, 1, 27, "bench_shimmed_homogeneity_20cm_p95", 1)],
    "bench-shim": [
        ("شعاع مرکز", 1, 0, 27, "bench_shim_tray_radius", 1),
        ("جرم مکعب", 1, 0, 27, "bench_shim_mass", 1),
        ("نقطه‌های", 1, 0, 27, "bench_map_points", 1),
        ("نوفه یک", 1, 0, 27, "bench_map_noise", 1),
        ("تغییر دمای", 1, 0, 20, "bench_required_temperature_drift", 1),
        ("فاصله دو تنظیم", 1, 0, 27, "bench_frequency_update_interval", 1)],
    "bench-gradient": [
        (row, col, 0, 29, f"bench_{axis}_{key}", scale)
        for col, axis in ((1, "bore"), (2, "b0"), (3, "up"))
        for row, key, scale in (("شعاع سیم", "radius", 1e3), ("کارایی", "efficiency", 1e3),
                                ("القاوری", "inductance", 1e6), ("مقاومت", "resistance", 1),
                                ("جریان", "current", 1), ("ولتاژ", "voltage", 1),
                                ("گرما", "power_10mT", 1))],
    "bench-amplifier": [
        ("گرادیان هر", 1, 0, 29, "bench_gradient", 1e3), ("نرخ", 1, 0, 29, "bench_slew", 1),
        ("طول هر سه", 1, 0, 29, "bench_coil_length", 1),
        ("شعاع آزاد", 1, 0, 29, "bench_inner_radius", 1e3),
        ("خطای گرادیان", 1, 0, 29, "bench_nonlinearity", 100),
        ("حد میانگین", 1, 0, 29, "bench_mean_power_limit", 1),
        ("تقویت‌کننده خطی", 1, 0, 31, "bench_amplifier_supply", 1),
        ("حد جریان", 1, 0, 31, "bench_amplifier_rms_limit", 1)],
    "bench-transmit": [
        ("بازده", 1, 0, 33, "bench_b1_per_root_watt", 1e6),
        ("توان قله", 1, 0, 33, "bench_peak_power_20uT", 1),
        ("ولتاژ قله", 1, 0, 33, "bench_coil_voltage_20uT", 1),
        ("پالس برش", 1, 0, 14, "bench_slice_pulse_peak", 1e6),
        ("پالس برش", 1, 1, 14, "bench_slice_pulse_duration", 1e3),
        ("وصل بهره", 1, 0, 35, "unblank_lead_time", 1e6),
        ("کلید", 1, 0, 35, "bench_line_inductance", 1e6),
        ("کلید", 1, 1, 35, "bench_line_capacitance", 1e9),
        ("نشت", 1, 0, 35, "bench_preamp_leak", 1e3),
        ("زمان مرده", 1, 0, 35, "dead_time_bench", 1e6),
        ("نخستین نمونه", 1, 0, 35, "first_clean_sample_bench", 1e6)],
    "bench-receive": [
        ("بهره تا", 1, 0, 36, "bench_gain_total", 1),
        ("بزرگ‌ترین سیگنال", 1, 0, 36, "bench_largest_signal", 1),
        ("نوفه در", 1, 0, 36, "bench_noise", 1),
        ("بیت مبدل", 1, 0, 36, "bench_converter_bits", 1),
        ("نسبت بیشینه", 1, 0, 36, "bench_converter_snr", 1),
        ("نرخ", 1, 0, 36, "bench_sampling_rate", 1e-6),
        ("پهنای باند", 1, 0, 36, "bench_image_bandwidth", 1e-3),
        ("تأخیر", 1, 0, 36, "bench_filter_delay", 1e6),
        ("جریان برد", 1, 0, 52, "board_supply_current", 1),
        ("فاصله برد", 1, 0, 52, "board_coil_distance", 100),
        ("سیگنال", 1, 0, 55, "bench_bottle_snr", 1)],
    "bench-console": [
        ("گام ساعت", 1, 0, 38, "bench_tick", 1e9),
        ("خطای فاز", 1, 0, 38, "phase_criterion", 1),
        ("خطای لحظه خوانش", 1, 0, 38, "bench_readout_tolerance", 1e6),
        ("بلندترین", 1, 0, 38, "max_wait", 1e3)],
    "bench-rest": [
        ("میدان بیرونی", 1, 0, 54, "bench_field_equal_to_noise", 1),
        ("بسامد طبیعی", 1, 1, 53, "bench_stand_frequency", 1),
        ("خیز", 1, 0, 53, "bench_stand_deflection_20kg", 1),
        ("جریان نشتی", 1, 0, 64, "bench_leakage_current", 1)],
    "clinical-magnet": [
        ("میدان مرکز", 1, 0, 20, "clinical_required_field", 1),
        ("بسامد", 1, 0, 11, "larmor_frequency_clinical", 1e-6),
        ("قطر تونل بیمار", 1, 0, 20, "clinical_patient_bore", 1),
        ("قطر تونل گرم", 1, 0, 22, "clinical_warm_bore", 1),
        ("طول سیم‌پیچ", 1, 0, 22, "clinical_winding_length", 1),
        ("طول کرایوستات", 1, 0, 22, "clinical_cryostat_length", 1),
        ("انحراف", 1, 0, 22, "clinical_homogeneity_45cm", 1),
        ("بیشترین رانش", 1, 0, 20, "clinical_required_drift", 1),
        ("خط ۰٫۹", 1, 0, 22, "clinical_stray_axial_09mT", 1),
        ("خط ۰٫۹", 1, 1, 22, "clinical_stray_radial_09mT", 1),
        ("خط ۰٫۵", 1, 0, 22, "clinical_stray_axial_05mT", 1),
        ("خط ۰٫۵", 1, 1, 22, "clinical_stray_radial_05mT", 1),
        ("جریان کار", 1, 0, 22, "clinical_current", 1),
        ("القاوری", 1, 0, 22, "clinical_inductance", 1),
        ("انرژی", 1, 0, 22, "clinical_energy", 1e-6),
        ("بیشینه میدان", 1, 0, 22, "clinical_peak_field", 1),
        ("نسبت جریان", 1, 0, 22, "clinical_load_line", 1),
        ("سیم [NbTi]", 1, 0, 22, "clinical_conductor_length", 1e-3),
        ("سیم [NbTi]", 1, 1, 22, "clinical_conductor_mass", 1e-3),
        ("نسبت مس", 1, 0, 22, "clinical_copper_ratio", 1),
        ("جرم سرد", 1, 0, 22, "clinical_cold_mass_estimate", 1e-3),
        ("تنش", 1, 0, 22, "clinical_hoop_stress_metal", 1e-6),
        ("نیروی محوری", 1, 0, 22, "clinical_end_coil_force", 1e-6),
        ("اتصال", 1, 0, 23, "clinical_joint_count", 1)],
    "clinical-cryo": [
        ("داغ‌ترین", 1, 0, 24, "hot_spot_temperature", 1),
        ("بیشترین ولتاژ", 1, 0, 24, "highest_inner_voltage", 1),
        ("از دکمه", 1, 0, 24, "time_to_20mT_button", 1),
        ("بیشترین جریان", 1, 0, 24, "gas_flow", 1), ("بیشترین جریان", 1, 1, 24, "gas_flow_low", 1),
        ("بیشترین جریان", 1, 2, 24, "gas_flow_high", 1),
        ("خط ۰٫۹", 1, 0, 24, "stray_09mT_quench_axial", 1),
        ("بار گرمایی", 1, 0, 25, "load_4K", 1), ("بار سپر", 1, 0, 25, "load_shield", 1),
        ("بار سپر", 1, 1, 25, "shield_temperature", 1),
        ("حاشیه", 1, 0, 25, "cooler_margin_aged", 1), ("زمان ماندگاری", 1, 0, 25, "hold_days", 1),
        ("زمان ماندگاری", 1, 1, 25, "hold_days_low", 1), ("زمان ماندگاری", 1, 2, 25, "hold_days_high", 1),
        ("تبخیر", 1, 0, 25, "boiloff_cooler_off", 1)],
    "clinical-axes": [
        (row, col, 0, 29, f"clinical_{axis}_{key}", scale)
        for col, axis in ((1, "x"), (2, "y"), (3, "z"))
        for row, key, scale in (("جریان", "current", 1), ("القاوری", "inductance", 1e6),
                                ("مقاومت", "resistance_built", 1), ("خطای", "nonlinearity", 100))],
    "clinical-gradient": [
        ("گرادیان هر", 1, 0, 29, "clinical_gradient", 1e3), ("نرخ", 1, 0, 29, "clinical_slew", 1),
        ("فاصله لایه", 1, 0, 30, "clinical_layer_gap", 1e3),
        ("ولتاژ طراحی", 1, 0, 30, "clinical_insulation_design_voltage", 1),
        ("گرمای", 1, 0, 30, "clinical_heat_load", 1e-3), ("آب", 1, 0, 30, "clinical_water_flow", 1),
        ("جرم", 1, 0, 30, "clinical_coil_mass", 1),
        ("تقویت‌کننده", 1, 0, 31, "clinical_amplifier_voltage", 1),
        ("تقویت‌کننده", 1, 1, 31, "clinical_amplifier_current", 1),
        ("بانک", 1, 0, 31, "clinical_amplifier_bank", 1e3),
        ("بانک", 1, 1, 31, "clinical_amplifier_supply", 1e-3)],
    "clinical-rf": [
        ("سیم‌پیچ تنه", 1, 1, 33, "ring_capacitor", 1e12),
        ("درگاه", 1, 0, 33, "channels_body_coil", 1),
        ("بیشترین $B_1", 1, 0, 33, "transmit_peak_limit", 1e6),
        ("بازده", 1, 0, 33, "body_coil_b1_per_root_watt_loaded", 1e6),
        ("توان لازم", 1, 0, 33, "peak_power_15uT_amplifier", 1e-3),
        ("توان لازم", 1, 1, 35, "amplifier_need_15uT_poor_coil", 1e-3),
        ("توان قله", 1, 0, 35, "amplifier_peak_power", 1e-3),
        ("جداسازی", 1, 0, 35, "switch_isolation_required", 1),
        ("کانال", 1, 0, 34, "channels_head_3t", 1),
        ("پیش‌تقویت‌کننده", 1, 0, 34, "preamp_noise_figure", 1),
        ("پیش‌تقویت‌کننده", 1, 1, 34, "preamp_gain", 1),
        ("عدد نوفه زنجیره", 1, 0, 34, "chain_noise_figure", 1),
        ("بیت مبدل", 1, 0, 36, "clinical_converter_bits", 1),
        ("نرخ", 1, 0, 36, "clinical_sampling_rate", 1e-6),
        ("بیشترین بهره", 1, 0, 36, "clinical_gain_human", 1),
        ("اختلاف", 1, 0, 36, "clinical_gain_step", 1),
        ("داده", 1, 0, 38, "clinical_data_rate", 1e-6)],
    "clinical-room": [
        ("تضعیف", 1, 0, 54, "clinical_required_attenuation", 1),
        ("فاصله", 1, 0, 20, "clinical_lift_distance", 1),
        ("بیشترین فشار", 1, 0, 65, "vent_peak_pressure", 1),
        ("بار طراحی", 1, 0, 53, "clinical_table_design_load", 1),
        ("بسامد", 1, 0, 53, "clinical_strip_frequency_250kg", 1)],
    "both": [
        ("میدان", 1, 0, 20, "clinical_required_field", 1),
        ("خاموش", 1, 0, 24, "time_to_20mT_button", 1),
        ("قطر", 1, 0, 22, "clinical_warm_bore", 1), ("قطر", 2, 0, 26, "bench_magnet_clear_bore", 1),
        ("انحراف", 1, 0, 20, "clinical_required_deviation", 1),
        ("انحراف", 2, 0, 20, "bench_required_deviation", 1),
        ("خط", 1, 0, 22, "clinical_stray_axial_09mT", 1),
        ("خط", 2, 0, 26, "bench_magnet_stray_09mT_largest", 1),
        ("گرادیان", 1, 0, 29, "clinical_gradient", 1e3), ("گرادیان", 2, 0, 29, "bench_gradient", 1e3),
        ("جریان", 1, 0, 29, "clinical_y_current", 1), ("جریان", 2, 0, 29, "bench_bore_current", 1),
        ("خنک", 1, 0, 30, "clinical_water_flow", 1), ("خنک", 3, 0, 30, "clinical_heat_load", 1e-3),
        ("توان", 1, 0, 33, "peak_power_15uT_amplifier", 1e-3),
        ("توان", 1, 1, 35, "amplifier_need_15uT_poor_coil", 1e-3),
        ("توان", 2, 0, 33, "bench_peak_power_20uT", 1), ("کانال", 1, 0, 34, "channels_head_3t", 1)],
}
# tables with a column of lessons
LESSON_TABLES = ("bench-magnet", "bench-homogeneity", "bench-shim", "bench-amplifier", "bench-transmit",
                 "bench-receive", "bench-console", "bench-rest", "clinical-magnet", "clinical-cryo",
                 "clinical-gradient", "clinical-rf", "clinical-room", "order")


def text(path: str = PAGE) -> str:
    with open(path, encoding="utf-8") as fh:
        return fh.read()


def rows(short: str) -> list[list[str]]:
    """The body cells of the pipe table tbl-app-e-<short>."""
    lines = text().split("\n")
    end = next(i for i, s in enumerate(lines) if "{#tbl-app-e-" + short + "}" in s)
    body = []
    for s in reversed(lines[:end]):
        if s.startswith("|"):
            body.append([c.strip() for c in s.strip()[1:-1].split("|")])
        elif body:
            break
    return body[::-1][2:]


def numbers(cell: str) -> list[tuple[float, float]]:
    """Every number of a cell as (value, half a unit of its last printed digit)."""
    cell = re.sub(r"\[[^\]]*\]\{\.ltr\}|@[\w-]+", " ", cell).translate(DIGITS).replace("٬", "").replace("{,}", "")
    out = []
    for m in re.finditer(r"([-+]?\d+(?:\.\d+)?)(?:\\times10\^\{?(-?\d+)\}?)?", cell):
        power = int(m[2] or 0)
        digits = len(m[1].split(".")[1]) if "." in m[1] else 0
        out.append((float(f"{m[1]}e{power}"), 0.5 * 10.0 ** (power - digits)))
    return out


def tag(chapter: int, key: str) -> str:
    with open(os.path.join(ROOT, "companion", f"ch{chapter:02d}", "expected", "handover.json"),
              encoding="utf-8") as fh:
        return json.load(fh)[key]["tag"]


class Report:
    def __init__(self):
        self.lines, self.bad = [], []

    def add(self, good: bool, line: str):
        self.lines.append(("ok  " if good else "BAD ") + line)
        if not good:
            self.bad.append(line)


def handover(r: Report):
    for short, wanted in HANDOVER.items():
        table = rows(short)
        for name, column, place, chapter, key, scale in wanted:
            found = [line for line in table if line[0].startswith(name)]
            if len(found) != 1:
                r.add(False, f"{short}: {len(found)} rows start with «{name}»")
                continue
            printed, half = numbers(found[0][column])[place]
            value = read(f"ch{chapter:02d}", key) * scale
            slack = half * 1.0001
            if printed % 10 == 0 and abs(printed) >= 100:
                slack = max(slack, 5)                  # 290 for 287: the chapter rounds to tens too
            r.add(abs(printed - value) <= slack, f"{short}, «{name}»: printed {printed:g}, ch{chapter} {value:.6g}")
            kind = found[0][-2] if short in LESSON_TABLES else (found[0][-1] if short.endswith(
                ("gradient", "axes")) else "")
            if place == 0 and kind in KINDS:
                r.add(KINDS[kind] == tag(chapter, key), f"{short}, «{name}»: kind {kind}, tag {tag(chapter, key)}")


def lesson_text() -> dict[str, str]:
    """Label of a chapter or lesson -> its text (a chapter label gives the whole chapter)."""
    out: dict[str, str] = {}
    for path in glob.glob(os.path.join(ROOT, "chapters", "**", "*.qmd"), recursive=True):
        page = text(path)
        for label in re.findall(r"\{#(sec-[\w-]+)", page):
            out[label] = page
    for path in glob.glob(os.path.join(ROOT, "chapters", "*", "*.qmd")):
        label = "sec-ch" + os.path.basename(os.path.dirname(path))
        out[label] = out.get(label, "") + "\n" + text(path)
    return out


def lessons(r: Report):
    pages, seen = lesson_text(), {}
    for short in LESSON_TABLES:
        for line in rows(short):
            labels = re.findall(r"@(sec-[\w-]+)", line[-1])
            cell = line[2] if short == "order" else line[1]
            for printed, half in numbers(cell):
                values = []
                for label in labels:
                    if label not in seen:
                        seen[label] = [v for v, _ in numbers(pages[label])]
                    values += seen[label]
                good = any(abs(abs(printed) - abs(v) * 10.0 ** k) <= half * 1.0001 for v in values
                           for k in (-6, -3, -2, 0, 2, 3, 6))
                r.add(good, f"{short}, «{line[0]}»: {printed:g} is in {' '.join(labels)}")


def links(r: Report):
    page, labels = text(), set()
    for folder in ("chapters", "appendices"):
        for path in glob.glob(os.path.join(ROOT, folder, "**", "*.qmd"), recursive=True):
            labels |= set(re.findall(r"\{#([\w-]+)", text(path)))
    for label in sorted(set(re.findall(r"@((?:sec|tbl|eq|fig)-[\w-]+)", page))):
        r.add(label in labels, f"label {label} exists")
    cells = [s for s in page.split("\n") if s.startswith("|")]
    r.add(not any(w in s for s in cells for w in ("دلار", "یورو", "تومان", "\\$/")), "no price in a table")


def run() -> Report:
    r = Report()
    for part in (handover, lessons, links):
        part(r)
    return r


if __name__ == "__main__":
    sys.stdout.reconfigure(encoding="utf-8")
    report = run()
    print("\n".join(report.lines))
    print(f"{len(report.lines)} checks, {len(report.bad)} wrong")
    sys.exit(bool(report.bad))
