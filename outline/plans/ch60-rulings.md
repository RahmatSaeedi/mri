# Chapter 60: rulings of the coordinator (2026-12-24)

Sources: `ch60-review-student.md` (S), `ch60-review-expert.md` (E), `ch60-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it: statistics, safety and sources after E, wording after L. The arithmetic and the answer (day 37, between 34 and 42) were confirmed by two independent methods; series and puzzle stay. A number in a proposed sentence comes from your own program before it is printed.

## The ten biggest items

1. **Safety (E-M1, M2; L-M19).** Warning box "a good number does not make a suspect coil safe"; row 2 of the table; the stop box with E's signs, and a pointer to it in the first warning of the chapter. Compare the signs with 64 and 65.
2. **What is seen, what is asked (L-W1, W2; S-M4).** The numbers have changed; whether the machine has is the question. «عوض» leaves the chapter: «تغییر» or «تعویض».
3. **Clues (S-M1, M2, M3; L-W3, M4, M5, M13).** Lesson f uses separate data, with another number of days, and says so. Nobody knows 2.5 per cent before the end. Five days after day 26, not nine. The row with the ratio alone goes to the end of the table and names several places.
4. **The other quantities (S-U7, L-M5).** Added to the story: voltage, frequency (after correction), length and ghost gave no alarm in these days. The answer says it and uses the table of lesson i.
5. **How sure (E-M3, M4, W3; L-M3).** The interval with its share and conditions; the false alarm with a baseline of 20 days; 0.8 per cent for the rest.
6. **The cable test (E-W2, M7; L-W4).** Reconnecting can heal; the two levels 97.8 and 100.1 decide; "cable or its connection"; bad contact is one explanation, not seen.
7. **Cost of the daily plan (E-M5, L-W8, S-M5).** Seven quantities with the double rule, exact baseline and baseline of 20 days. The group makes its baseline complete once after 40 sound days, with the date fixed beforehand.
8. **Independence (E-M6, S-U10).** Own paragraph in lesson e, not only an exercise.
9. **The chosen series (E-W1, U1).** Said where the reader first sees the result; one in about 100,000; what unselected series show.
10. **Key ideas (L-W5, W6, W7, M8, M10, M11, U4).** d and e were false; the others get their condition. S-U1: what happens with the sum after the repair.

## Decisions

- **Title:** «پایش کیفیت دستگاه: از پراکندگی معمول تا دیدن یک تغییر کوچک» (`chapters.yml` done). Lesson headings after L. Box titles «ایده اصلی» and «پیش از ادامه، حدس بزنید».
- **False alarm:** E-U3, not L's wording: «هشداری که داده می‌شود، در حالی که رویدادی که قاعده برای یافتن آن ساخته شده رخ نداده است.» In 60: «در این فصل آن رویداد، تغییری ماندگار در عددهاست.» 69 and the glossary are already changed. Bold and English name stand here.
- **Reading after the refit (S-W1):** the table is cleaned BEFORE the test of day 36.
- **Weighted mean:** one sentence; the table row may stay (S-H4).
- **S-H2** (numbers of days 33 to 42 beside the figure): accepted; it lets the reader do the real alarm.
- **Glossary:** done (definitions and four new rows).

## Refused

- L-M18: write only «اگر روزی که در آغاز علامت زدید بین ۳۴ و ۴۲ بود، به بازه برآورد افتاده است. علامت تصادفی هم در ۱۵ درصد موردها در آن می‌افتد.»

## Frame

At most 37 pages (33 now). Order: program and handover, figures, text. The computer is shared and at full load: at most 4 processes, `MRI_JOBS=4`. Only your chapter, its companion, its diagrams (`python tools/build_diagrams.py 'ch60-*'`), its ledger; references only through `tools/add_ref.py` (correct your note of `adjeiwaah2020sensitivity` with `--replace`), no other shared files, no other chapters, no git, no agents, no private data in requests. Read the last sections of `outline/writer-brief.md` again. If a calculation contradicts a ruling, follow the calculation and tell me both numbers. Run `tools/accept.py 60` in the background, view every page, write a log at the end of this file. Final message under 250 words: what changed, contradictions, handover values that changed, what you did not check.

## Log of round two (writer, 2026-12-24)

- Program: new `companion/ch60/sure.py` (coverage of the interval, false alarms with a 20- and 40-day baseline, seven quantities, rate of the selected series, second method); frequency lesson on separate data of 80 days, change on day 55; column "half of the difference" in the adjustment table; four new tests, among them the NIST cell (page 30.0, chain 38.0). Series and answer unchanged (37; 34 to 42).
- Handover: new `false_alarms_double` 1.1 a year; the other values are kept.
- Figures: frequency redrawn (three panels, mean lines), adjust in two panels, words in alarm, map, days, sum.
- Text: ten items and decisions done; every section edited; table of days 33 to 42; recipe in six lines; ACR division of work; TG 284 through a comparison paper (`buatti2022tg284`, new); note of `adjeiwaah2020sensitivity` replaced; ledger A-1202 to A-1204 corrected, A-1206 new.
- Own numbers used where they differ from the reviews: interval 86 % and 59 % (E 87 and 57); conditions in favour of the method 42 %, printed "about 40" (E 36); seven quantities 7.8 a year exact, 27 with 20-day and 17 with 40-day baselines.
- Not taken: S-H4 (row of the weighted mean stays, as ruled; third derivation stays); partial adjustment printed only for one half, not 20 %.
- Accept: 14 tests, lint, terms, figures, coverage, ledger, handover without errors; 37 pages, 0 overflows, 0 lost glyphs; all pages viewed. Left: some table introductions stand at the foot of a page (15, 18, 23, 27, 29); the last page holds four lines of one reference; `?@` references belong to other chapters.
- Not checked: ACR manual 2015, IEC 62464-1 and TG 284 themselves; web edition; danger signs rest on chapters 64, 65 and general knowledge.
