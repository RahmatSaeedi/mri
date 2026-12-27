# Chapter 41: rulings of the coordinator (2026-12-24)

Sources: `ch41-review-student.md` (S), `ch41-review-expert.md` (E), `ch41-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it. Where two correct the same sentence, the physics is E's and the wording L's.

## The four biggest items

1. **The repair must really be complete (E-W1, E-W2, E-M3, S-M2, L-M19, L-M20).** The chapter teaches "every state meets every event" and then leaves cells empty that break its own rule. An object change during calibration or scan leads to «در حال توقف»; the run number stands on ALL reports of the console; from «خطا» the way goes back over «در حال توقف». All event kinds of the table enter the search (no answer, interlock, cause removed, object change at any time, doubled answer); print the new counts and the greatest length you reached. The two broken orders of E (13 and 7 events) are the best material of the chapter: one goes into the lesson, the other becomes an exercise. One number only: «شماره اجرا» also identifies the object, because a new object starts a new run. The text says what no state can show: an object moved without telling the program.
2. **The scene is taken literally (L-W1, L-M1 to M6, S-S1).** «همه چیز را تکرار می‌کند» goes; the message «کالیبراسیون تمام شد», written before the second start, is quoted in the scene with its place and taken up again in the answer; the fair clue of S (the scan starts at once, though a full series takes 24 s) enters. «پاسخ پالس», «کنسول شبیه‌سازی‌شده», the stop on the screen against the emergency stop: defined at first use.
3. **What 24.5 degrees does to the picture (E-M2, E-W5, S-M4).** Say "gradient echo, one pulse per row" in the lesson. Slice centre 0.47; over the whole slice about 0.42: calculate it with your own program and print both. The morning number changes the brightness by one or two per cent, without a sign. 2.1 times, not 2.4.
4. **The bank before a scan (E-W3).** Chapter 31 is now closed: read `clinical_amplifier_pair_draw` 5587 J, `clinical_amplifier_pair_heat` 11800 J, `clinical_amplifier_bank_usable` 6290 J by name, no typed values. Mean heat against 20 kW: 14.8, 19.7 (allowed, no margin), 39.3. The 280 A does not appear as a limit of this train.

## Decisions

- **Title:** «نرم‌افزار کنترل: از پرونده توالی تا جدول رویداد و حالت‌های اسکن» (in `chapters.yml`). Glossary done: «عدد کالیبراسیون», «شماره اجرا», «قفل», «اولویت».
- **Calibration (E-M1, S-M1, L-W3, S-U3):** the number is defined with its pulse; both numbers (22,000 and 13,874) are connected in one sentence; the two conditions of the sine fit; the listing of the repaired program either fits the sine or says at the line that it does not. Prefer the first if it costs no more than three lines.
- **Frequency (E-W4, S-U1):** the heights hide the error, the recorded signals show it; one sentence excludes frequency for the dark image.
- **Delay (E-M4, E-M5):** upper bound, with E's second case; the speed is an example, not a limit.
- **Response time (E-M6, S-U4, S-U5, L-W6, L-W7, L-M14):** four conditions, longest duration, blocking.
- **Linux (E-M7):** E's sentence; give me the changed note of `linux2026rt` as text, I enter it.
- **Safety (E-M8, L-W2, L-M5, L-M7 to M10):** as written, nerve stimulation to chapter 29. The list equals that of chapter 38.
- **Terms (L-M4, M11, M12, M14 to M18):** accepted; «گذشتن از» gets its four replacements.
- **Pathfinder and kidney (E-U1, U2), 45,000 (E-U3), S1, S2; S-U2, U6 to U8, S3 to S5; L-WISH:** accepted. **S-S2** (6937 instead of 3784): your choice; keep the suspense only if the numbers stay simple.
- **Chapter 39** is in round two: rows 8192 stay, always with an end row; `late` and `empty` make the data invalid.
- **Handover:** the changed table of states, the run number on all reports, the new counts; do not rename a key that is read.

## Refused

- Nothing. If the page limit forces a cut, shorten «ضربان قلب» in the lesson on breathing first (S).

## Frame

At most 40 pages with references. Order: programs and search, handover, figures, then text. At most 8 processes, programs about a minute (a longer search runs once and is stored). If your calculation contradicts a ruling or a reviewer, tell me with the numbers. End with `accept.py 41`, view every page, write the log below.

## Log of round two (writer, 2026-12-24)

- **Programs.** `states.py` is new: table of 6 states and 10 events (60 cells: 21 lead to a state, 39 only record), run number on every console message, fault -> stopping -> idle, new object during calibration or scan -> stopping, points kept by pulse number (a doubled answer is harmless), number from the sine through all points.
- **Search**, all event kinds, late, overtaking, lost and doubled messages, 4 pulses, length 14, at most 5 messages under way (orders kept / orders stopped at a broken rule / shortest): Hadi's program 6.32e9 / 14.1e6 / 5; only "largest signal at the end is refused" 6.37e9 / 5.56e6 / 10; states with the run number only on answers 46.3e9 / 2.12e9 / 3; complete 67.2e9 / 0 / none. Complete program for any number of events: at most 4 messages under way, 477,882 conditions, the farthest after 52 events, no rule broken.
- **The two orders of E** break the third program in my model too; there are shorter ones: 3 events (start, interlock, cause removed) and 11 for a wrong number. The 7 events are in the lesson, the object change is exercise 8; exercise 9 removes the run check (6 events, tried).
- **"No message"** leads to the fault state from calibration and scan too (E-S2 as a cell), hence 21 and 39 cells.
- **Slice:** 0.42 whole slice, 0.47 centre; the image, captions and summary use 0.42. S-S2 followed: 6937 instead of 3784 in the guess, 11,000 in the table of faults.
- **Uneven field**, sine fit: -0.8, -3.2, -6.7 per cent at 10, 20, 30 per cent (E: -0.9, -3.4, -7.2); only the statement is printed.
- **Chapter 39 settled:** 2193 rows with the end row; the check asks for an end row; ring memory is named as an assumption of the lesson on deadlines; `late`/`empty` make the data invalid; no start before `run` is 0; «مقاومت ۵۰ اهمی».
- **Cut for the page limit:** «ضربان قلب» to two sentences, table of the prediction (now in the text), worked example 3 (now exercise 4; the old exercise 4 is gone), derivations 3 and 4, listings of the state table, the two calibration methods and the response time (all in the companion files).
- **Ledger:** A-826 added in `ch41-ledger.yml`.
