# Chapter 3: rulings on the three reviews (2026-12-24)

Do every item. If you disagree, show the calculation. Ready texts are in `ch03-review-expert.md` (E), `ch03-review-student.md` (S),
`ch03-review-language.md` (L). After pasting, read the paragraph as a whole. Where E and L give different texts for one place, take
E's facts in L's words.

## Science

1. **E-W1** (calibration): accepted, all three texts. The hundred readings per entry also go into the data table; add the calculation
   (1.25 ml, 1.68 ml, unlimited) to `companion/ch03` with a test.
2. **E-M1 = S-M1 = L22** (repetition): E's version. Usual error 0.35 ml in one run, 0.07 ml after 25 runs, so more than 0.2 ml is rare.
   Say once, clearly, that "usual error" and "largest error" are two things, and why the group asks for the second (S's point: for a
   usual error of 0.2, 3 or 4 runs are enough). The table keeps E's cell; the plan's answer line follows.
3. **E-M2 with S-M2** (0.73 ml belongs to volumes that nobody knows yet, and it gives the weighing away). My ruling: 5.6 and 4.4 ml
   appear nowhere before the three-coil answer and the scale.
   - Fig. 3.10: axes are the ERRORS of the two volumes, centred on zero.
   - Fig. 3.4, left panel: the readings that 6 and 4 ml would give (6.8 and 5.2); label the point.
   - Regularization, text and Fig. 3.11: total error against β for true volumes 5/5 and 6/4 (two curves, E's worst-case search with all
     signs, E-S2): the smallest worst error is 0.22 ml and 1.0 ml. The lesson: the method is as good as its hidden assumption that
     the volumes are nearly equal, and that is exactly what Hadi wanted to measure. The best β is known only to one who knows the
     answer. Table cell: «از 0.22 تا 1، بسته به خود حجم‌ها».
   - Lesson f finds 5.6/4.4 from three coils before the weighing: that is a prediction to be tested, keep it, and let the scale decide.
4. **E-M3, M4, M5, M6 (= L-W3), M7, M8, M9 (= L-W1), U1 to U7**: accepted. M7: check the wording against the last sentence on Ch 29.
   M8: with the calculation in `companion/ch03` and a test; replace, do not add. U7 = L30: E's label if it fits, otherwise L's.
5. **E-S1a**: one sentence with «نیمه‌معین مثبت» and «معین مثبت»; Cholesky goes to Ch 6. **E-S1b, S2, S3**: accepted.
6. **S-M3** (two "largest errors") = E-U2, E-U3: S's sentence before the table, E's in the caption. Not three times.

## Teaching

7. **S-U1**: the most important item. Multiply two 2 × 2 matrices with numbers, column by column, then in the other order, in lesson c
   before the general formula. Then compute AᵀA for the three coils once in full.
8. **S-U2, U3, U4, U5, U6, U7, U8 (= L38), U9 (= L39), U10, U12 (= L10, L11; example first), U13**: accepted. U6: entries of the
   general matrix become $p,q,r,s$ (or another set that is not used in the chapter). U7: draw the parallelogram in Fig. 3.3.
9. **S-U11**: Fourier basis with N = 4, a small drawing or the four vectors written out, half a page at most; Ch 4 needs only that
   the vectors are orthonormal and that the coordinates are $\mathbf f_k^H\mathbf x$.
10. **S-W1**: exercise 3.14 says at its start that it uses derivation 8; T₁ and T₂ with one half-sentence each. **S-W2**: say that a
    computer is needed. **S-W3**: a guess before Table 3.2. **S-W4, W5**: accepted (percentages out; trace, complex roots and powers
    shorter or in the key derivations).
11. **Shorter**: Tables 3.2 and 3.3 say the same thing twice: 3.2 keeps σ, κ and error of the arrangements; 3.3 gives remedy, error and
    price without repeating the explanation. Three ways of choosing β: two sentences. Target: not longer than the 42 pages now.

## Language

12. **L**: every row, read in its context, except rows on text that leaves by the rulings above.
13. Settled for the whole book (glossary already changed): ill-conditioned «بدحالت» (ill-posed «بدوضع»); matrix exponential «نمایی
    ماتریس»; orthogonal projection «تصویر قائم»; linearly independent «مستقل خطی»; linear combination «ترکیب خطی»; dimension «بُعد».
14. Title of the chapter: «جبر خطی: ماتریس، تجزیه ویژه و SVD» (`outline/chapters.yml` is done; change the main file).

## At the end

`python tools/accept.py 03`, view every page, a log at the end of this file: item, done / not done, why.

## Log of round two (writer, 2026-12-24)

| Item | Done | Remark |
|---|---|---|
| 1 E-W1 | done | a, f, h, i, main file, data table; `matrix_error` with test: 1.25, 1.68, unlimited (determinant can be 0); one entry off by 1 %: 0.31 and 0.059 ml |
| 2 repetition | done | usual 0.35 and 0.07 ml; 4 runs for a usual error below 0.2; why the group limits the largest error |
| 3 true volumes | done | Fig. 3.10 errors around zero; Fig. 3.4 left (6, 4) from 6.8 and 5.2 mV; Fig. 3.11 two curves (`total_error`, all signs): 0.22 and 1.0 ml. 5.6/4.4 first appear as the prediction of three coils, then on the scale |
| 4 M3 to M9, U1 to U7 | done | M8: `noise_increase` with test: 8 channels 0.28 %, 4 channels 40 % at speed 4 (mean). U7: L's label. M7: kept to the reconstruction chapters; Ch 29 is not named there |
| 5 E-S1a, S1b, S2, S3 | done | S2: the old curve is gone, the new ones use all signs. Cholesky is for Ch 6 |
| 6 S-M3 | done | S before Table 3.2 (shortened), E in the caption of Fig. 3.10 |
| 7 S-U1 | done | BA and AB with numbers before the formula; A^T A and A^T b for three coils in full |
| 8 S-U2 to U13 | done | entries p, q, r, s; parallelogram 6a1, 4a2 in Fig. 3.3, with a reason for the area; one coil before null space and rank |
| 9 S-U11 | done | four vectors for N = 4; exercise 12 changed to fit |
| 10 S-W1 to W5 | done | trace, complex roots: derivation 1; powers: derivation 8 |
| 11 shorter | **partly** | 44 pages, not 42. The additions of 1, 7, 8, 9 made 46; cut: table of ranks (now a sentence), Gram-Schmidt and diagonal-exponential displays, derivation 3, L-curve, figures 6 to 25 % smaller, wider table columns. Not tried: removing a derivation, exercise or worked example; that is a choice for the coordinator. Table 3.4 now breaks over two pages (header repeated) |
| 12 L | done | except: 25 (the sentence left the text by ruling 3); 46: «اصل مغایرت مروزوف» (glossary) instead of «اصل اختلاف»; 22: E's facts. 48: the direction is written «راستایی که کامل نمونه‌برداری شده است», as in the abstract |
| 13, 14 | done | |

For the coordinator: the glossary has «معین‌مثبت» with a joiner, the chapter writes «معین مثبت» as in ruling 5; row «positive semidefinite» added in the same form.
