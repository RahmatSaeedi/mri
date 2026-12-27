# Chapter 3, student review (accept-ch03, printed pages 7 to 48)

Page numbers are the printed ones (image number minus 1). Read once, in order.

**Counts:** WRONG 0, MISLEADING 3, UNCLEAR 13, WISH 5.

**Verdict:** the question of the two tubes carried me to the end of lesson 3.10. I can say why 0.1 mV became 1 ml and which
change cures it. The weakest places are the product of two matrices (p. 14, no number is ever multiplied), the SVD
(pp. 26–29, three steps missing) and the comparison with «۲۵ بار تکرار» (pp. 32, 35).

## 1. The story in six sentences

1. Hadi measures two tubes with two coils side by side; two runs give 6.0/4.0 and 5.0/5.0 ml although the readings moved by only 0.1 mV.
2. The mixing is a matrix whose columns are the answers to one millilitre, and its inverse turns reading errors into volume errors with factors near 5.
3. Seen along sum and difference, the coils multiply the sum by 1.9 and the difference by only 0.1, so undoing it multiplies the error of the difference by 10.
4. A third, figure-of-eight coil gives three equations for two unknowns; least squares finds the nearest answer, and singular values say how much the coil helped (0.1 to 0.714).
5. Moving the coils to the two ends gives 0.13 ml, the third coil 0.15 ml; regularization only makes the runs agree with each other.
6. The group moves the coils, reads 5.63/4.38, and weighing gives 5.6/4.4, so neither first run was right.

**Breaks**

- The true volumes are given away before the weighing (M2).
- The cost of repetition does not agree with exercise 3.13 (M1).
- Lesson 3.4 (pulses) leaves the tubes for three pages. Its link («آیا ماتریس‌هایی هستند که هرگز خطا را بزرگ نمی‌کنند؟») is good and it held me. The second half of 3.5 has no such link.

## 2. Lesson by lesson

| Lesson | The idea as I understood it | Opening question answered? | First stop or re-read | New use, or repeat only? |
|---|---|---|---|---|
| 3.2 Columns | A column is the answer to one unit of one input | Yes | p. 10, «هر نگاشت خطی، میان بردارهایی با تعداد مؤلفه متناهی» | New: wrote the matrix of the coils at two ends |
| 3.3 Inverse | Undoing the mixing also multiplies the errors | Yes; best lesson with 3.6 | p. 11, the point in the left panel of Fig. 3.4 | New: worst error of another arrangement |
| 3.4 Product, rotation | The right matrix acts first; rotation keeps lengths | Yes, by the picture; not by a product | p. 14, eq. 3.8 | Pulses: new. Product of two matrices: could not start with confidence |
| 3.5 Basis | Coordinates on perpendicular unit axes are dot products | Yes for sum and difference | p. 19, eq. 3.15 | Real: new. Fourier basis: repeat only |
| 3.6 Eigenvalues | Some directions are only stretched; weak ones amplify error | Yes, very clearly (p. 21) | p. 21, (A − λI) | New: two-ends coils 1.2 and 0.8, factor 1.25 |
| 3.7 Least squares | The best answer is the foot of the perpendicular | Yes | p. 24, step 3, once | New: mean of three lengths |
| 3.8 SVD | Perpendicular inputs go to perpendicular outputs | Yes, by «سیم‌پیچ سوم» | p. 27, from 3.21 to 3.22 | Can follow the recipe; could not rebuild it |
| 3.9 Condition number | 1/σ_min for absolute, κ for relative error | Yes; the table decides | p. 31, two kinds of «بزرگ‌ترین خطا» | New: 0.3/0.06 coils, κ = 1.5, 0.42 ml |
| 3.10 Regularization | It suppresses weak directions, true or not | Yes; excellent ending | p. 33, step 3 | New: β = 0.1 halves the difference |
| 3.11 Low rank | Keep the terms above the noise | Yes | p. 36, «فاصله» of two matrices | Mostly repeat |

## 3. Guesses, self-tests and exercises, tried before the answers

**Guesses.** p. 20 (circle to ellipse): right, because Fig. 3.3 had shown two nearly parallel columns. p. 32 (Hadi's new program):
right, from «هیچ داده تازه‌ای ندارد» and lesson 3.6. Both are good questions. The second is weakened because p. 30 has already printed the true volumes.

**Self-tests.** All ten sets done. Not solid from the text:

- 3.8 no. 3 (singular values of a rotation): got «همه ۱» from "lengths do not change", not from the method.
- 3.11 no. 1 (rank of uv^H): only because p. 36 says it; I did not know what a column times a row is (U3).
- 3.11 no. 3: the count 8 × (1000 + 16) needs the same missing picture.

**Your step, example 3.2:** right (1.9 and 0.1, sum and difference exchanged). Good step.

| Exercise | Result | Comment |
|---|---|---|
| 3.1 | right, unsure | First time I multiply two matrices, after the whole chapter |
| 3.2, 3.3, 3.4, 3.5 | right | Well prepared; 3.2 is the best test of the main idea |
| 3.6 | right with the hint | Needed det(AᵀA) worked out by hand; det(BA) = det B · det A is not in the text |
| 3.7, 3.8 | right | 3.8: did not find the geometric meaning of λ = 0 alone |
| 3.9 | one case of two | Found "very precise data"; missed «به مؤلفه‌ای نیاز نداشته باشیم» |
| 3.10, 3.11 | right | 3.11 is a real design task, very good |
| 3.12 | right | Did more for eq. 3.15 than the lesson |
| 3.13 | by formula only | Needs a program; got 0.35, 0.053, 0.053 from square roots of sums of squares, which the chapter does not teach |
| 3.14 | failed | Needs eq. 3.35, printed five pages later, and T₁, T₂ and Rabi frequency; I could only substitute, not explain |

## 4. Findings

### MISLEADING

**M1** pp. 32 and 35 (Table 3.3), against exercise 3.13, p. 43. Now: «برای رسیدن از ۱ به ۰٫۲ میلی‌لیتر باید √N = 5 باشد، یعنی ۲۵ بار تکرار».
Problem: the √N rule is for the usual (خطای معمول) random error, but 1 ml is the worst case. Exercise 3.13, with random errors of
0.05 mV, gives a usual error of 0.35 ml for one run; then about 3 or 4 runs give 0.2, not 25. The column is headed
«بزرگ‌ترین خطای هر حجم», but its first row is another quantity, as the caption admits. A student concludes that averaging is far worse
than it is. How I know: (0.35/0.2)² ≈ 3.1.
Suggestion: compare all four remedies with one kind of error, or take the number out of that row and say in words that
averaging lowers only random error, by √N, and does not cure the weak direction.

**M2** p. 11 (Fig. 3.4 left), p. 30 (Fig. 3.10 caption), p. 34 (text and Fig. 3.11), against p. 35. The left panel of Fig. 3.4 has
its point near (5.6, 4.4), without a label. I had just computed 6.8 and 5.2 for 6 and 4 ml, so I expected (6, 4) and thought that I
had made a mistake. Pages 30 and 34 then say «لوله‌هایی با ۵٫۶ و ۴٫۴ میلی‌لیتر آب», so the weighing on p. 35, the best scene of the
chapter, reveals nothing. Suggestion: centre the earlier figures on another, openly chosen example (for instance 6 and 4), or on
zero error; keep 5.6 and 4.4 for the scale.

**M3** pp. 29–32. Two different "largest errors" are used without saying so: Fig. 3.10 and 1/σ_min take an error vector of
**length** 0.1 mV; Table 3.2 takes **each** reading up to 0.1 mV. For the first arrangement both give 1.0 ml, so I believed they were the
same; then 0.1/0.714 = 0.14 did not match 0.15 in the table. One sentence before eq. 3.27 is enough. Ready to paste:
«تا اینجا طول بردار خطا ۰٫۱ میلی‌ولت بود. اکنون هر خوانش جداگانه تا ۰٫۱ میلی‌ولت خطا دارد؛ به همین دلیل عددها کمی فرق می‌کنند.»

### UNCLEAR

**U1** p. 14, eq. 3.8. I had never multiplied two matrices, and the chapter never does it with numbers: only a formula with three
indices. Later AᵀA appears finished (p. 25: 2.06, 1.55; p. 28: 25, 20). This is the largest gap. Show one 2 × 2 product column by
column, then in the other order; exercise 3.1 has the right matrices.

**U2** p. 27, eq. 3.21 to 3.22. «همه این رابطه‌ها با هم … را می‌سازند» hides the step AV = UΣ, then multiplying by V^H. For the 3 × 2
matrix I also did not know the shapes of U and Σ. Missing: one line and the sizes.

**U3** p. 29, eq. 3.24, and p. 36, eq. 3.31. v_k u_k^H is a column times a row. Until here a row times a column was a number.
Nobody says that this one is a matrix. The sentence below 3.24 explains the action well; put it first and add a 2 × 2 example.

**U4** p. 33, step 3. «طرف راست در همین محورها σ_k(u_k^H b) است» needs A^H = VΣ^H U^H, which is not mentioned. Step 2 also jumps:
why placing βI below A gives A^H A + β²I.

**U5** p. 21, (A − λI). Adding and subtracting matrices was never defined, and the matrix itself is not shown. Writing it once for **S**, with
1 − λ on the diagonal, makes step 3 obvious.

**U6** p. 12, step 1. «d b₁ − b b₂»: b is an entry of the matrix and b₁, b₂ are readings. I re-read it three times. Use other letters
for one of them.

**U7** p. 12, determinant as area. «قدر مطلق دترمینان مساحت متوازی‌الاضلاعی است» comes without a reason or a picture, and «هر شکلی را در
همین عدد ضرب می‌کند» follows from it with «پس». Fig. 3.3 already has the two columns; the parallelogram could be drawn there.

**U8** p. 13, main idea. «این ضریب‌ها در مقایسه با وارون درایه‌های ماتریس بزرگ‌اند»: I did not understand this until the third reading.
The lesson itself is clear; its summary is not. Simple version: «اگر دو ستون تقریباً هم‌راستا باشند، این ضریب‌ها بزرگ می‌شوند.»

**U9** p. 15, eq. 3.9. «دو محور دیگر نیز همین‌طورند», but the minus sign of R_y is in the other corner. I thought it was a misprint.
One sentence is needed (turning about y carries z towards x).

**U10** p. 16, eq. 3.11. (Rx)ᵀ = xᵀRᵀ uses the rule for matrices on a vector. Nobody said that a vector is a matrix with one column, or
that brackets can be moved in a product.

**U11** p. 19, eq. 3.15. The Fourier basis comes with new indices k, m, N and no example or drawing, and does nothing for the
tubes. With N = 4 (exercise 3.12) I understood it at once.

**U12** p. 28. «بردارهای مستقل» is used in the rank–nullity rule (and on pp. 40, 45) but independence is never explained. The example
with one coil, (5,5), (6,4), (10,0), is excellent and should come before the definitions.

**U13** p. 30, step 2. «از b = Ax داریم |b| ≤ σ_max|x|»: true from the ellipse, but the text does not say so; the reason is on p. 44 without a pointer.

### WISH

**W1** p. 41, exercise 3.14: move it to chapter 12, or mark it as depending on section 3.16.

**W2** p. 41, exercise 3.13: say that it needs a computer, or give the rule for adding independent errors.

**W3** Only two guesses in ten lessons, both good. Two more natural places: before Table 3.2 («کدام آرایش؟») and before the third coil's σ₂ on p. 28.

**W4** p. 31: the paragraph with 1.1, 19.6 and 18.6 percent is a check for the author. For me 19 against 18.6 hid the idea; «در راستای جمع خوانده‌ایم و در راستای تفاضل خطا کرده‌ایم» is the idea.

**W5** p. 22: the trace rule, complex roots, powers A^p and the matrix without a basis come within one page, after the question has been answered. Too dense.

## 5. Where numbers hide the idea

- p. 25: two fractions with five numbers each. With sum and difference (36.1/3.61 and 0.62/0.51) the same answer is almost mental arithmetic and shows why the third coil helps.
- p. 31: the percentages (W4) and the row (0.361, 0.165, 0.980), whose origin is 13 pages later.
- p. 37: Table 3.4 is good; the 99.8 percent beside it needed two readings.
- Where numbers **helped**: p. 13 (5.263 ± 4.737), p. 21 (0.2 to zero, 2 to zero), p. 34 (0.976 and 0.1).

## 6. Motivation, and what could go

- **Fell:** p. 19 (complex product, unitary, Fourier in one page), p. 22 (second half), pp. 27–29 (SVD to pseudoinverse).
- **I would have stopped at p. 27–29**, without the tubes. «سیم‌پیچ سوم» on p. 28 brought me back; it could come earlier.
- **Rose:** pp. 7, 11, 20–21, 32–35.
- **Could be shortened or left out on a first reading:** the Fourier basis (chapter 4 does it), the rank–nullity name, the three ways of choosing β (p. 35), and in 3.16 items 5 to 8. They are not bad, but no main lesson needs Eckart–Young, QR or the matrix exponential.
- **Repetition:** «تفاضل ضعیف دیده می‌شود» is said on pp. 21, 28, 30, 34 and 39. It helped me; keep it. The remedies are compared twice (Tables 3.2 and 3.3) with the same numbers; one table could do.
- **Too thin:** product of matrices, column times row, independence.

## 7. The ten changes that would help most, in order

1. Multiply two matrices with numbers, in both orders (U1).
2. Make the cost of repetition agree with exercise 3.13 (M1).
3. Keep 5.6 and 4.4 secret until the scale (M2).
4. Add AV = UΣ and the sizes of the three matrices (U2).
5. Say that a column times a row is a matrix, with an example (U3).
6. Separate the two meanings of "largest error" (M3).
7. Show S − λI written out (U5).
8. Replace the letter b in the general 2 × 2 matrix (U6).
9. Draw the determinant as an area (U7).
10. Move the Fourier basis to chapter 4, or show it with N = 4 (U11).

## 8. Not checked

- Exercise 3.13 as a simulation (formula only), the 16-channel numbers of pp. 37–38, and the cited paper.
- Whether chapters 1 and 2 really introduce T₁, T₂, resonance and Rabi frequency; I did not open them.
- Section 3.16 was read once; I followed items 1 to 4 and 7, and did not verify items 5, 6 and 8 line by line.
