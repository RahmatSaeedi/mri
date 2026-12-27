# Chapter 43: rulings of the coordinator (2026-12-24)

Sources: `ch43-review-student.md` (S), `ch43-review-expert.md` (E), `ch43-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it. Where two correct the same sentence, the physics is E's and the wording L's.

## The five biggest items

1. **Whose left (S-W1, S-W2, S-M1, S-M4, E-M3, L-W1, L-W2, L-M1 to M4).** L's rule stands after the first paragraph; every place in L's table is changed; pictures in this chapter are named, not called «راست» and «چپ» (exception to the rule for captions). Niloofar's pixel is in column 17; 47 is what the drawing leads one to expect IF the label is right. After the cure the picture stays as it is, only the letters change, and it then stands against the convention: E's paragraph with the safe way to turn it round (pixels, first pixel and direction in one step).
2. **What a calculation can find (E-W1, S-M3, L-M8).** The cited paper finds wrong position codes from the head itself: 50 of 50, 2 false alarms in 146 people. The sentence is limited to checks of labels and bytes, and to an object that looks the same after the turn. Neither marker nor program is a promise.
3. **Images already sent (E-M2).** The list goes into the lesson as a separate box with three marks: it is our synthesis, not a procedure; the facts quoted from the standard carry their source; a department follows its own written procedure. First item: warn at once, no decision on the side of the body based on these images. Keep it to six short items.
4. **Signs (E-M1, E-M4, L-W5).** "Two signs" only between the four positions; lying on the side exchanges x and y; one sign alone is a mirror. The row for the NIfTI convention enters the table: three rows with the same signature. E-W2: the reader of nibabel needs no change.
5. **The studio (E-W5, E-U3, E-U4, S-M2, S-U3 to U6, L-W4, L-M24).** Every condition the checker tests is printed; order of counting given, or better the checker tests the PLACE of the marker so that another sound geometry passes; gyromagnetic ratio in the data; start of the ramp defined; key to the names; signs; task 6 has points; the checker refuses times off the grid and gradients left on. «سطح» = area, «اندازه» = strength.

## Decisions

- **Title:** «مسیر داده: از خوانش تا پرونده DICOM و بایگانی» (in `chapters.yml`). Glossary done.
- **1.05 (E-W3):** calculate; 1.092, 3663, 77 % if your program confirms.
- **Faces (E-W4):** direction corrected.
- **1.7 s (E-M5):** E's reasons; the buffer is the whole scan. The measured value stays an example.
- **Order of writing (E-U2), transfer syntax (E-M7), private blocks (E-M8), bright faulty pixel (E-H1), free text (E-H2):** short, as E writes them.
- **MRD (E-U1):** successor confirmed; add the reference to version 2 with `tools/add_ref.py`.
- **Deleting and keeping (L-M9 to M11):** as L writes; nothing in the chapter may be read as permission.
- **Words (L-M15 to M20):** «نشانه» only the marker, «نوع خوانش», «ویرایش» / «رونوشت», «معاینه», «تصویر اندازه».
- **Machine not built (L-M23), «کارشناس» (L-W9, E-H4):** accepted.
- **S-S1** (table before the answer) and **S-S2** (one sentence of method): accepted; they help most for learning.
- **S on the pixel lesson:** drop 0.00024 and 0.0076, one sentence instead.
- **Handover:** what chapters 42, 55, 56, 61 and 73 need: position codes with signs, marker rule, buffer values, order of writing. Do not rename a key that is read.

## Refused

- The steps for images already sent are NOT presented as the content of a standard.

## Frame

At most 40 pages with references. Order: programs and checker, handover, figures, then text. At most 8 processes, programs about a minute. If your calculation contradicts a ruling or a reviewer, tell me with the numbers. End with `accept.py 43`, view every page, write the log below.

## Log of round two (writer, 2026-12-24)

- **Programs:** `archive.py` calculates the second slice (1.092, slope 0.000273, 3663, 77 %), the eight positions, the safe turn (−62, −64, 20) and Hadi's flip (28, −12, −20). All numbers of the reviewers that I recalculated were confirmed.
- **Studio checker:** 8 ns grid, nothing on more than 500 µs beyond need (A-865), marker tested by its place. Accepted: the answer and five other plans; refused: 16 faulty plans. Task 6 and the behaviour of a full buffer are not tested by the program, and the text says so.
- **Handover:** new `position_codes`, `position_error_is_rotation`, `buffer_example`, `clinical_buffer_choice`, `write_order`; no key renamed; text of `marker_rule` changed. No program reads a ch43 key yet.
- **Figures:** all 12 rebuilt with the names of the pictures and "left/right of the object"; some printed smaller to stay within 40 pages.
- **Text:** lesson i rewritten (signatures first, scan form, axes, calculation, rule and limit, correction, box on images already sent, tests); studio and closing rewritten; whose left is stated in the opening and used throughout. The listing of `place` was removed (it repeated the equation).
- **References added:** `mrdv2repo`, `dicom2026ps316`.
- **Checks:** `accept.py 43`: every step exit 0, 40 pages, 0 overflows. Tests: 15 passed, 1 skipped (nibabel) in the system Python; 16 passed in `_render/venv-ch43`. All pages viewed.
- **Not applied:** «نگه‌داری» (the settled glossary rows have «نگهداری»).
- **Not checked:** M5's replay of the disk pauses; the page of the standard for C.12.1.1.9 did not open (404), so nothing rests on it; no scanner, viewer or hospital archive was tested. The two surgeries are quoted by Christensen from an earlier report that I did not open.
- **Known blemish:** white space at the foot of printed pages 13 and 32, before a figure and a table that do not split.
