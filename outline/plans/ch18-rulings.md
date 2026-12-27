# Chapter 18: rulings of the coordinator (2026-12-24)

Sources: `ch18-review-student.md` (S), `ch18-review-expert.md` (E), `ch18-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it. Where two correct the same sentence, the physics is E's and the wording L's.

## The three biggest items

1. **A better plan for the head examination (E-M1, M2, M4, M5).** The plan with 1.5 mm needs kappa of at least 59 at the centre, inside the honest range 55 to 100, leaves no room for a head wider than 150 mm, and is nearly out of time with one dummy repetition. The design of the group becomes:
   **MPRAGE R = 2, voxel 1 x 1 x 2 mm, field of view 168 mm left to right: 84 values of k, 42 inversions, about 97 s; FLAIR R = 3, 45 s; calibration 4.1 s: about 146 s, with one dummy repetition each about 157 s.** By scaling I get white-grey about 6.7 at the centre, lesion-white about 6.0, needed kappa about 48: calculate all of it with your program.
   The 1.5 mm version is told as the first attempt that is refused, with its three reasons (kappa, width, time); this is a good story: the criterion must hold over the whole range of an uncertain number. Name the cost openly: borders are blurred in one direction; who needs 1 mm in all directions needs more time or a measured kappa. All later numbers (total time, summary, figure, table of assumptions, exercises, handover) follow. If your calculation contradicts mine, tell me before you write.
   The answer, key idea and summary carry the condition (model, kappa range, one set of maps, head up to 168 mm). Deep grey matter (E-M3): one sentence.
2. **Four wrong statements (E-W1 to W4).** Exercise 9; the measured 1.2 is front-back; Setsompop's numbers are simulated noise; the GRAPPA example gets the column k = -3 (table, text, program, test).
3. **Two reasons that carry the chapter come first (S-U1, S-U3):** why the image folds (four lines with the phase), and why fewer lines mean sqrt(R), at the place where they are used. Then S-U6: one worked line for the noise number before the table, with kappa's origin moved to the data section.

## Decisions

- **Title** «شتاب‌دهی: کوتاه کردن زمان تصویربرداری و بهای آن». Glossary is changed: «تصویربرداری چندبرشی هم‌زمان», «روش تکرار شبیه‌سازی‌شده», «زیرنمونه‌برداری پس از ثبت کامل», new row «تنک», new notes.
- **«Does not depend on the array»:** E-M6 with L's sentence order.
- **Image and head (L-M1), promises (L-M3, M4, M5, M12):** accepted. **Verb of the omitted lines (L-M8):** «ثبت نکردن».
- **«پله»** as a step of k (L-R13): «مقدار k». **«خوانش»** only for the readout (L-M18). **«سطر»** (L-M19): matrix rows always «سطر ماتریس».
- **ESPIRiT (S-U4, S-M5, L-M23, E-U3):** the lesson becomes shorter, with a permission to skip to GRAPPA. The dip of the eigenvalue at the centre: find the cause with your program (small signal, cut of the singular values, window size); say it, or say that it was not found.
- **Compressed sensing (E-M7, E-M8, L-R3):** converged table; choice of the threshold; no guarantee; sigma defined (S-U5).
- **S-U7** (partial Fourier 4.3 against 4.5), **E-U5** (partial Fourier and corners in the 3 T decision, one bullet): accepted.
- **S-S2:** a table SENSE against GRAPPA with four rows: yes, it replaces scattered sentences.
- **Program:** E's cuts, after the test that the curves move by less than 3 points. The programs of the chapter read the values of 16 by name where they exist.
- **Handover:** E's list, with the new plan. Nobody reads chapter 18 yet: values may change; names stay where they fit.
- **How sources were read:** only in the data table, three words.
- **Chapter 16** gets its sentence on kappa from me; chapter 34 stays.

## Refused

- L-S2 to S4: where the sentence is touched anyway. E-S3: one clause at most.
- No market survey beyond what stands; dates as they are, with the K numbers of E.

## Frame

At most 42 pages with references. Program and numbers first, then figures, then text. End with `accept.py 18`, view every page, write the log below.

## Log of round two (writer)

**Done**
- The plan was calculated first and agrees with the ruling. MPRAGE R = 2, 2 mm, 168 mm: 84 values, 42 inversions, 97 s; white-grey 6.8 at the centre, 5.8 at kappa 55, least kappa 48. MPRAGE and FLAIR R = 3 end at 146 s (157 s with idle repetitions); the whole program takes 211 s. The 1.5 mm plan is the refused first attempt (least kappa 59, head width, 175 to 189 s).
- The four wrong statements: exercise 9 (0.64 and 0.37 against 0.71), the direction of the measured 1.2 (front-back), simulated against measured, the GRAPPA example (line 3 is outside the calibration; targets -2 to 1).
- Why the image folds and why sqrt(R): both explained at the start; sqrt(R) also in the derivations.
- The accepted S, E and L corrections, the SENSE/GRAPPA table, the origin of kappa in the data section, program and figures, handover names, plan and ledger.
- `accept.py 18`: all steps exit 0, 10 tests, 0 overflows, 0 lost glyphs, 42 pages.

**Done differently, and why**
- E's program cuts: four noise seeds stay, because two seeds move the curves by up to 6 points (limit 3). Only the number of contrasts is smaller (five). The program takes about 71 s.
- The table of the firm plan became a column "least kappa" in the MPRAGE table.
- For the page limit: the `sparse` code is named but not printed, several figures are narrower, fig-ch18-lost has a lower graph and stands later in its lesson, some sentences in the derivations and the tools section are gone (among them the formula of g for columns (1,p), (p,1)).
- The share of the 3 mm spot that returns is 0.58 (42 % lost) everywhere.

**Not done**
- L-S2 to S4 only where the sentence was touched. No market survey. The kappa sentence of chapter 16 is the coordinator's.

**Not checked**
- The kappa range 178 to 438 comes from the expert's calculation on Triantafyllou 2011; I did not repeat it from the paper.
- T1 of the deep nuclei is from memory; the text only says that their contrast is smaller.
- Coil coupling is not modelled; compressed sensing was tried with one wavelet and one pattern.
- Wiesinger 2004 and Setsompop 2012 were read as abstracts only (so marked in the data table).
- Pages were viewed in the PDF only, not in the HTML or EPUB form. After the last views, one word on p. 44 changed; the layout measure stayed the same.
