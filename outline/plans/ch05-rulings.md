# Chapter 5: rulings on the three reviews (2026-12-24)

Do every item. If you disagree, show the calculation. Ready texts are in `ch05-review-expert.md` (E), `ch05-review-student.md` (S),
`ch05-review-language.md` (L). After pasting, read the paragraph as a whole. Where E and L touch one place: E's facts in L's words.

## Science

1. **E-W1 (= S-W1)**: about 12 500; take the RK4 error from the run, not a typed threshold; add a test. **E-W2, W3, W4**: accepted.
2. **E-M1** (platform): accepted in c and d; the two goals (settle fast, block the floor) stand side by side, so that the choice of
   0.78 is a choice for one goal. Recalculate 2 % and 16 %.
3. **E-M2, M3, M4, M6, U1 (= S-M2), U2, U3, U4**: accepted. M4: the number of the copper's limit is from memory: write only that 88 s is
   far too slow, and point to Ch 24. **E-M5 with S-M1**: one text that gives both facts: 11 s with plastic around the sensor (heat goes
   on into the cold plastic behind it, therefore not the square rule), near 8 s with an open wide groove.
4. **E-S1, S2**: accepted, one sentence each. **S3**: only if it fits in the data section. The delay «حدود ۹۰ ثانیه» stands; the
   range 77 to 105 s goes to the data section and in half a sentence to the summary.
5. Sources of E-U4: add with `tools/add_ref.py` (Baccoli 2022, NBS Handbook 100 is already in `refs.bib` from Ch 8, NIST copper); open
   each once yourself; ledger entries closed.

## Teaching

6. **S-U1 to U9, M3**: accepted. U3: other letters where two meanings meet within one lesson. U5: panels next to their words. U6: section
   references by label, never «درس پنجم» by count.
7. **The motivation on the platform** (S 7): lesson c opens with one sentence on why the plate needs it (S change 4). Lesson d becomes
   shorter: Q and the receive coil in a box of a few lines or a pointer to Ch 2.
8. **S-S1, S2**: out of the lesson. **S-S3**: accepted, a guess before the explanation of the failed program. **S-S4**: accepted. **S-S5**:
   one small picture of a triangle, or the lesson keeps only the idea and points to Ch 28; choose the shorter.
9. Numbers that hide the idea (S 5): accepted. Von Neumann (supplementary): short. Target: at most 43 pages.

## Language

10. **L**: every row, read in its context, except rows on text that leaves by the rulings above; the print faults P1 to P6.
11. Settled for the whole book (glossary changed by the coordinator): conductivity «رسانندگی» (electrical and thermal), conductance
    «رسانایی»; steady state «حالت پایا»; thermal diffusivity «ضریب دیفیوژن گرما»; mode «مد»; underdamped «کم‌میرا»; overdamped «بیش‌میرا»;
    damper «میراگر»; settling time «زمان نشست»; implicit Euler «روش اویلر ضمنی»; Poisson's equation «معادله پواسون»; von Neumann
    «فون‌نویمان»; initial condition «شرط آغازین».

## At the end

`python tools/accept.py 05`, view every page, a log at the end of this file: item, done / not done, why.

## Log of round two (writer, 2026-12-24)

Result: 43 pages, 25 tests pass, 0 lost glyphs, 0 overflows.

| Item | State | Note |
|---|---|---|
| 1 four numbers | done | Euler needs 12 464 steps for the error of RK4, now computed from the run and tested; 2.06 mm, rounded down to 2 mm (4.73 s; 2.1 mm gives 5.22 s); 2.78 and 2.82; 1.107 |
| 2 damping (E-M1) | done, one addition | two goals side by side; floor transmissibility 0.0228 and 0.157 at 50 Hz, tested against a motion in time. Added by the writer: at 5 Hz itself the floor is amplified 5.1 times with 0.1, so the choice holds only if the floor does not shake there |
| 3 M2, M3, M4, M6, U1-U4, M5 with S-M1 | done | delay with heat loss 93.0 s (+2.8 %), printed as about 3 %; final rise 13.2 K |
| 4 S1, S2, S3 | done | S1 is an inline term, not a displayed equation. S3 (170 s, 13.9 K) is in "tools and checks" |
| 5 sources | done | baccoli2022diffusivity, nist_ofhc_copper added; A-103, A-104 closed; new A-105 (heat loss, teaching value). Exercise 11 now has the sourced copper values: 1.15e-4 instead of 1.16e-4 |
| 6 S-U1 to U9, M3 | done | U3: platform speed is V. The error-against-step panel was removed, not moved: the table beside it says the same, and it cost most of a page |
| 7 lessons c, d | done | Q and the receive coil are in one box |
| 8 S-S1 to S5 | done | S5: idea and pointer to Ch 28, no picture |
| 9 fewer numbers | done | tbl-ch05-settle has 3 rows; tbl-ch05-implicit became two sentences; the row on the width of the peak left tbl-ch05-summary |
| 10 language rows | done | M11: the text of E-M2 replaces it. U16: its sentence left the lesson with S-S1. P3: no longer applies, the table is gone |
| 11 settled words | done | |

Not checked: the comparison of eleven laboratories was read in Baccoli et al. (their ref. 46), not in the original; the result for the slowly
heated coil has one route only; HTML output; links to other chapters (they print as unresolved in a one-chapter render). The year of
nist_ofhc_copper is the year the page was opened, because no date of publication was found.
Print: the listing in "tools" still breaks over two pages.
