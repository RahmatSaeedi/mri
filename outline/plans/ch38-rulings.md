# Chapter 38: rulings of the coordinator (2026-12-24)

Sources: `ch38-review-student.md` (S), `ch38-review-expert.md` (E), `ch38-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it. Where two correct the same sentence, the physics is E's and the wording L's.

## The three biggest items

1. **The answer applied to everything that has an offset (E-M2, E-M3, E-W1, E-W3, S-W1, L-W3, L-W4).** The opening answer is confirmed by two own routes of the expert. Complete it: Pulseq counts from the START of the pulse shape and the author adds the correction; the refocusing pulse passes on twice the error; the receiver offset obeys the same rule. Example 1 puts the cause where it is (the number set in the oscillator, not the gradient) and says that the shift can be calculated afterwards if times were recorded. The chosen cure gets one worked line with numbers (S). The phase of line 4 is calculated with all terms.
2. **The order around the pulse (E-W4, E-M4, E-M5).** Gain on, pulse, gain off, then diodes off; in both tables, the figure and the example, with the names of chapter 35's handover (closed; read `sequence_order`, `diode_lead_time`, `unblank_lead_time`, `dead_time_*`, `first_clean_sample_*`). Receiver on 160 us early.
3. **What stops the machine and what that is worth (L-W2, L-W7, E-M6, E-M7, E-M8, E-U1).** Not three independent layers but two supervisors, a button and one common stop line; the figure shows that the gain is removed and the gradient ramped down; a missing power probe reads zero watts; long pauses are cut into pieces for the watchdog. No sentence promises safety.

## Decisions

- **«برش دور از مرکز»** as L writes it; a position is never «برش N میلی‌متری».
- **Title** «کنسول: از جدول رویداد تا اجرای به‌موقع پالس و گرادیان». Glossary, new rows and terms of volume 5 are done.
- **E-W2:** both lobes; the suspect remains, only for one lobe.
- **E-M1:** averages; exercise, derivation and answers follow.
- **S-M1 (steady drift between two clocks):** S is right: a random-error limit does not judge a drift. Give the shift in pixels, calculated by your program.
- **S-U1, U2, U5, S-M2, S's stopping point at table 38.5:** accepted; the table becomes smaller or moves behind an example.
- **E-U2, U3, U4; E-S1** (one paragraph, chapter 41 continues), **S2** (two sentences, with a time limit), **S3, S4** (one sentence each): accepted.
- **Handover:** E's table completely. Remove what nobody reads.
- **Chapter 36** (condition on line 42) and the row of chapter 14 in the status file: I change them.

## Refused

- Nothing on how commercial consoles count the offset (no open document).

## Frame

At most 38 pages with references. Order: program and handover, figures, then text. If your calculation contradicts a ruling or a reviewer, tell me with the numbers. End with `accept.py 38`, view every page, write the log below.

## Log of the writer, round two (2026-12-24)

**Done:** all rulings and all WRONG, MISLEADING and UNCLEAR rows; wishes E-S1 to S4, S-S1 to S5, L-S1 to S3. Title, terms of volume 5, «برش دور از مرکز». Order: program and handover, figures, text.

**Own checks against the reviews**
- Fourth row: 1.504381 s, 12810.55 turns, 163 degrees (S and L agree).
- Slice gradient +1 %, own Bloch over 5 mm: selection lobe -29.2 degrees (E: -28.5), rephasing lobe +28.8, both -0.5 (E: 0.0). Same conclusion; the text names the rephasing lobe, 29 degrees.
- 0.1 rad, 2000 images: mean 0.69 %, one in a hundred above 2.4 % (E: 0.67 and 2.5).
- Drift of 1 ppm: 0.005 turn per row, 0.32 pixel at the edge, opposite at the other edge; 300 us = 6 samples after 5 minutes.
- Receiver moved by 20 mm: 3125 Hz, 1562.5 turns per row, half a field of view, 5.1 us. Refocusing: twice.
- No contradiction with a ruling.

**Decided by the writer**
- Interface table: one line (permission for the gain) worked before it; seven rows instead of eight. Gone as rows: measured gradient current, stop chain (next lesson). New: power probe.
- Self-test 3 of h asks for the common fault of the stop line (instead of the doubled power).
- `max_wait` 50 ms and `buffer_time_min` 50 ms are assumptions, marked so in the handover.

**Handover:** E's table complete. Removed, read by nobody: `bench_slice_offset_20mm` (now `loopback_test_offset`), `bench_carrier_tolerance`, `clinical_carrier_tolerance`, `bench_amplifier_lead` (is `unblank_lead_time` of 35).

**Not checked:** no hardware; loopback test not carried out; the interface table is a paper choice.
