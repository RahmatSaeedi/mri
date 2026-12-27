# Chapter 12: rulings on the three reviews

## Coordinator, from the printed pages (2026-12-24)

- The title prints the asterisk on the wrong side («(*T1/T2/T2)»). New title without symbols: «معادلات بلاخ و واهلش؛ معادله بلاخ–توری»
  (main file and `outline/chapters.yml`, the coordinator changes the second).
- Table 12.2, first row: "0.000001 µV" → «کمتر از یک پیکوولت» or $10^{-6}$.

## Teaching and language: student (S), language review (L)

Do every item of this file. If you disagree, show the calculation. Ready texts are in `ch12-review-expert.md` (E),
`ch12-review-student.md` (S), `ch12-review-language.md` (L). After pasting, read the paragraph as a whole.

1. **Definitions.** L's rows on the map caption, T2, T2*, TI, FID, half-width, b, correlation time: accepted. The glossary row of
   correlation time is corrected (time constant of the decrease). «اکو» everywhere («زمان اکو»).
2. **S-M1** say on the page of 20 ppm why 0.4 mT does less: it changes fast. **S-M2** for the water of the story half of 1/T2 is
   1/(2T1): text and key idea. **S-M3** caption of the figure with the turning phase. **S-M4 = E-U1**: the figure stays, and E's sentence explains why the CP echoes return.
3. **Lesson on motion (S-U1, U2, U3).** Main path: averaging, the figure, one sentence that answers the lesson's own question
   (water near large molecules turns more slowly, hence shorter T1 of tissue). Eq. 12.19 with its factors goes to a box
   «عمیق‌تر», the water test becomes one sentence, "7 s" appears only there.
4. **Tissue tables.** In the lesson four tissues at three fields; the full tables stand in the data section (Ch 16, 17 read them there).
   T2* becomes a row, not a sentence.
5. **A question for the second half (S-8).** Niloufar's image: why is this lesion bright here and dark there? Opened after the
   answer to Hadi, carried through lessons 7 to 10, closed in the summary; diffusion gets its own opening (the ink drop).
6. **S section 5** (what to leave out): accepted, one TR throughout lesson 8; the 37 % only twice; field cycling stays, magnetization
   transfer gets two sentences.
7. **S-U4 to U11, S1 to S5**: accepted. Lessons are named by section link, never «درس نهم».
8. **L**: every row accepted in its context, except rows on text that leaves by rulings 3, 4, 6.

## Science: expert (E)

9. **E-W1** to **W4**: all. W3: the table of the facts file is corrected (arterial blood at 7 T: 2300). The program rounds the number
   of pulses up, and a test checks it.
10. **E-M1** to **M7**: all. M1 also in the summary and in the shorter lesson on motion (ruling 3); M3 in lesson, answer and
    program (contrast with and without the water content); M5 = L's row on the clapping scene: E's text.
11. **E-U2** goes with eq. 12.19 into the box; **E-U3 = S-M3**: one caption, E's text; **E-U4, U5, U6**: all. U6: say in the
    data section too that 70 and 90 ms are the values chosen for this book.
12. **E-Wish 1**: add Lowe and Norberg 1957 through `add_ref.py` after opening its abstract page.
13. First names: Saul Meiboom, David Gill, Erwin Hahn and Herman Carr where needed; Torrey without a first name unless you open
    a page that prints it.
14. Length: after the cuts the chapter should be shorter than 48 pages. Correct plan and coverage.

## Round-two log (writer of chapter 12, 2026-12-24)

| ruling | result |
|---|---|
| coordinator: title, Table 12.2 | done; the row prints 10^-6 |
| 1 definitions | done |
| 2 S-M1..M4, E-U1 | done |
| 3 lesson on motion | rewritten; equations and "7 s" only in the box; program listing of BPP taken out of the tools section |
| 4 tissue tables | done; four tissues at three fields in the lesson, full tables in `sec-ch12-data`, T2* as rows |
| 5 second question | opened at the end of the echo lesson; answered in the lessons on inversion (0.41 against 0.30) and repeated pulses (0.048 against 0.067); continued in motion and tissue; closed in the summary. T1 1300 and T2 120 ms of the lesion are teaching assumptions (ledger A-245) |
| 6 S section 5 | done; TR 10 ms throughout lesson 8; new figure `ch12-repeat` |
| 7 S-U4..U11, S1..S5 | done |
| 8 L | done, except rows on text that left |
| 9 E-W1..W4 | done; the test for rounding up is in `test_relax.py`. W2: its text stands in key derivation 2, because the matrix form left the lesson |
| 10 E-M1..M7 | done. M3 recomputed for TR 10 ms: largest contrast at 14 degrees with equal M0, 17 with the water contents (E: about 15 for TR 8 ms) |
| 11 E-U2..U6 | done; averaging of rates moved to key derivation 6 |
| 12 Lowe and Norberg | added through the tool; abstract page opened |
| 13 first names | done; "Henry Torrey" was found on a Wikipedia page about Purcell, no better page was opened |
| 14 length, plan, coverage | plan and coverage corrected. **Length not reached: 51 pages**, of which about 3.3 are the reference list. The second question, one more figure, the small tables beside the full ones and the reviewers' added conditions cost more than the cuts gave |

Handed to chapter 17: diffusion tensor, restricted diffusion, and the phase error by head motion (37 degrees at 0.1 mm/s).

Checks: `accept.py 12`: 21 tests pass; 0 figure errors; coverage 12/12; 0 lost glyphs; 0 overflows; no sentence above 40 words.
Lint gives only the "Latin outside LTR" warnings. `check_terms` reports one picture word in running text. `check_numbers` lists 34 numbers
it cannot find among the known values; they were not traced one by one.
Not checked: HTML; full texts of Bloch 1946, BPP, Ernst-Anderson, Lowe-Norberg (abstracts only); the abstract behind 2300 ms for blood at 7 T
(value from the facts file); the source of the bone value 0.45 ms (from the expert's reading).
