# Chapter 12, student review

Read as page images p-p08 to p-p55. Page numbers below are the **printed** ones (image number minus 1). "Lesson 1" is section 12.2, "Lesson 12" is section 12.13.

**Counts: WRONG 0, MISLEADING 4, UNCLEAR 11, WISH 5.**
Guesses: 4 of 5 right. Self-tests: 35 of 36 answered (I missed the sign change in lesson 6, question 3). Exercises: 11 of 16 without help; 12.6 and 12.12 failed; 12.10, 12.14 and 12.16 only in part (details in section 4).

Verdict: lessons 1 to 5 and 7 teach me something I can use. The opening question gets a clear answer on p. 21. After that the chapter has no question of its own that pulls me on, and lessons 9 and 10 are where I would close the book.

## 1. The story in six sentences

1. After a 90° pulse the loop voltage vanishes in 40 ms, and Hadi concludes that the water is back in equilibrium.
2. It is not: the longitudinal part needs 3 s (T1), so a second 90° pulse at 100 ms gives only 3 %.
3. The transverse part also lives 3 s (T2), but parts of the sample precess at different frequencies, so their sum dies in 7.5 ms (T2*).
4. A 180° pulse at 50 ms mirrors the phases, and at 100 ms 97 % comes back: Maryam wins, 0.56 against 0.019 microvolt.
5. The same equation gives the null of inversion recovery and the best angle for fast repeated pulses.
6. T1 and T2 come from tumbling molecules, T1 of tissue depends on the field, and molecules that move in a gradient cause a loss that the echo cannot undo.

Breaks:
- **p. 21.** The story is over. Hadi and Maryam return only for a paragraph on p. 38, exercises and the summary. Lessons 6 to 12 have separate small openings (Niloufar, Zohreh).
- **p. 28 to 31.** The question «چرا T1 ماده سفید کمتر از یک ثانیه و T1 آب خالص ۳ ثانیه است؟» is asked, but never answered in a sentence (U1).

## 2. Lesson by lesson

| Lesson, pages | Idea as I understood it | Opening question answered? | First stop or re-read | New ability or repetition |
|---|---|---|---|---|
| 1. T1, 8–11 | Mz returns at a rate proportional to its distance from M0 | yes, 3 % | none | New: any starting value (60° pulse) |
| 2. T2, 11–13 | Moments lose step, so their sum shrinks although none shrinks | yes | p. 13, «سهم این سازوکار ... 1/2T1 است» | New: reject an impossible T1/T2 pair |
| 3. Bloch, 13–16 | Three small changes added: turn, transverse loss, longitudinal return | yes | p. 15, 0.986 from nowhere | New: length of M is not constant. Matrix box: nothing |
| 4. T2*, 16–19 | Many frequencies, so the sum dies faster than each part | yes | p. 17 (M1), then the integral on p. 18 | New: ppm to T2* |
| 5. Echo, 19–21 | Mirroring the phase makes a constant difference cancel at 2τ | yes, best lesson | p. 21, sin²(150°/2) | New: separate the two losses |
| 6. CPMG, 22–23 | With the pulse axis along M, the errors cancel in pairs | in part | p. 22, second bullet, three times | Repeat only |
| 7. Inversion, 23–26 | A tissue is silent when half the distance 2M0 is gone | yes | p. 24, 2480 ms | New: choose TI |
| 8. Steady state, 26–28 | Small angles spend little, so more is left for the next pulse | yes | p. 28, Mxy/√TR | New: Ernst angle, number of dummy pulses |
| 9. Motion, 28–31 | Fast motion averages the local field away | «چرا حرکت سریع‌تر» yes; white matter no | p. 29, J(ω) | Repeat only, except warm liquid |
| 10. Tissues, 31–34 | A T1 without its field is not a complete number | yes, first line | p. 32, n = 0.34 / 0.38 | New: TI for 1.5 T is wrong at 3 T |
| 11. Diffusion, 35–38 | A molecule that moves has another frequency in the second half | yes, 70 % lost | p. 37, last term of 12.21 | New: scale b with G and TE |
| 12. Gradient pair, 38–41 | Two gradient pulses cancel for still molecules only | yes | none; the three-step area is clear | New: calculate b and the loss |

## 3. Findings

### MISLEADING

**M1 p. 11 against p. 17.** Lesson 2 says the neighbour proton makes a field «تا حدود ۰٫۴ میلی‌تسلا». Maryam's magnet is 50 mT, so this is about 8000 ppm. Lesson 4 then says that 20 ppm destroys the signal in milliseconds while the 8000 ppm field needs 3 s. I believed I had misunderstood one of the lessons. The answer (fast change averages out) comes 11 pages later. Add on p. 17: «میدان همسایه بسیار بزرگ‌تر از این اختلاف است، ولی آن‌قدر سریع تغییر می‌کند که اثرش تقریباً حذف می‌شود (درس نهم). اختلاف میدان آهنربا ثابت می‌ماند و فاز آن پیوسته جمع می‌شود.»

**M2 p. 12–13.** «افت Mxy به انتقال انرژی نیاز ندارد» and the main idea (only dephasing) come before equation 12.4, where 1/2T1 is part of 1/T2. The text gives this share for white matter (4 %). For the water of the story, T1 = T2 = 3 s, it is **half**. So for our own sample the main idea tells half of the matter. Say so, or limit the sentence: «پراکنده شدن فاز به انتقال انرژی نیاز ندارد».

**M3 p. 35–37, figure 12.12.** In lesson 5 the 180° pulse makes the phase jump from −Δωτ to +Δωτ, and then it runs on in the same direction. In figure 12.12 there is no jump: the phase rises, turns at 50 ms and falls. I thought that the pulse reverses the precession. The explanation («معادل آن، قرینه کردن علامت G») is on the next page and does not mention the figure. Add to the caption: «برای سادگی، به جای قرینه کردن فاز در لحظه پالس، علامت آهنگ تغییر فاز پس از پالس برعکس رسم شده است؛ فاز نهایی همان است.»

**M4 p. 22–23, figure 12.7.** The text says «در پالس‌های بعدی، این خطا افزایش می‌یابد». With 9° per pulse I predicted zero at echo 10. The figure has 0.33 at echo 10, zero at 13, and then the CP echoes **grow again** to 0.55. Neither the text nor the caption mentions this. Explain in one sentence, or cut the figure at echo 12.

### UNCLEAR

**U1 p. 28, 31.** Why T1 of tissue is shorter than that of water, and why it grows with the field, is never said positively. The orange box says only that one correlation time is not enough. Then comes «پیش‌بینی مهم این درس وابستگی T1 به میدان است», directly after the box that says the prediction does not fit. Needed: one sentence such as «آب نزدیک پروتئین‌ها کندتر می‌چرخد، پس T1 بافت کوتاه‌تر از آب خالص است.»

**U2 p. 29–31.** Three values for water in a row: estimate 40 s, «محاسبه کامل» 7 s, then half of a measured rate. «۷ ثانیه» stands beside a known 3 s with no warning until two pages later. I lost trust here. Keep the estimate as an order of magnitude and move the 7 s to the test on p. 31.

**U3 p. 29–30, equations 12.18 and 12.19.** J(ω), C, ħ, μ0 and the factors 1, 4, 3, 5, 2 are stated. I cannot use or check them. The picture (slow, matched and fast motion) is enough for me, and figure 12.10 carries it. Move 12.19 to a «عمیق‌تر» box.

**U4 p. 30, figure 12.10.** The label «T2 در 3 T» stands under the minimum of the dotted 50 mT curve, so I first read that curve as T2. Put the label at the dashed line.

**U5 p. 18, equations 12.8 and 12.9.** Fourier transform (chapter 4) is not among the prerequisites on p. 7, and the result e^(−t/T2') is only stated. Say «این نتیجه را از فصل ۴ می‌پذیریم». Also say that half-width 10 ppm means full width 20 ppm, the number of the guess on p. 17: I had to find this link alone.

**U6 p. 13, 15, 21, 27.** Results without origin: the share 1/2T1, 0.986, sin²(β/2), and the best contrast at 12°. A few words («با حل عددی») would tell me not to search for the missing step. Only the first has a pointer.

**U7 whole chapter.** The text says «درس نهم», «درس ششم», «درس یازدهم», but the headings are 12.10, 12.7, 12.12. I went to 12.9 for lesson 9 and found repeated pulses. Use section links.

**U8 p. 25, 26.** «گرادیان» destroys transverse magnetization in lessons 7 and 8, but the gradient is defined on p. 35. «اشباع» (p. 25) is never defined. Add half a sentence to each.

**U9 p. 37, equation 12.21.** The term D∂²M/∂x² has one sentence of reason. I know the derivative, not ∂ and not why the **second** derivative appears. The second way on p. 49 (random phases) suits lesson 11's own picture better.

**U10 p. 28.** «کمیت مناسب برای مقایسه Mxy/√TR است» comes in one line, from a noise rule of chapter 6. «روبش آهسته بسامد» is not explained at all. Exercises 12.8 and 12.10 depend on this paragraph.

**U11 p. 43, exercises.** 12.12 needs the two-pool equations of p. 49 and does not say so. 12.9 does not say **whose** Ernst angle is meant. 12.10 leads to e^u = 1 + 2u and 12.14 to a cubic: tell the reader to solve them by trial.

### WISH

**S1** p. 7: Maryam already says «تقریباً هیچ سیگنالی نمی‌دهد», so the guess on p. 8 (3 %, half, all) is given away. Let Maryam only disagree.
**S2** p. 20: draw Hadi's plan beside the echo in figure 12.6 (Mz at 3 %).
**S3** p. 21: a guess before lesson 5 («کدام بخش افت بازمی‌گردد؟»); the central lesson has none.
**S4** p. 27: figure 12.9 is excellent; a small drawing of "spent and regained" for one repetition would make equation 12.14 visible.
**S5** p. 42: mark in table 12.6 the four relations to remember.

## 4. Guesses, self-tests and exercises, honestly

- Guess p. 8: right, but given away. p. 17: right, with 2.129 MHz from chapter 11. p. 24: right, by calculation from 12.2. p. 26: **wrong**, I chose 45°; the best guess of the chapter, because the explanation then changed my mind. p. 35: right that it changes; I expected a few percent, not 70 %.
- Exercises done alone: 1, 2, 3, 4, 5, 7, 8, 9, 11, 13, 15.
- 6 failed: needs the Fourier transform of a Gaussian. 12 failed: see U11. 10: equation found, not solved. 14: solved only by trial. 16: first part done, general case only with the answer.

## 5. What to shorten or leave out

| Where | Proposal |
|---|---|
| p. 15 «واهلش در طول پالس» | Keep one case (2 ms, 1.4 %). Leave out 2.8 %, 294 µs and tendon 23 %: five numbers for «معمولاً ناچیز است» |
| p. 16 matrix box | To chapter 19, or only to 12.18 |
| p. 19 «پهنای خط طیفی» | Leave out; it repeats 12.9 the other way round |
| p. 22 | Leave out the 178° case and «یک‌سی‌ام» |
| p. 24 | Fat at two fields repeats in lesson 10 and example 12.2. Keep it once. The 9 s / 2480 ms case only in 12.18 |
| p. 27–28 | TR changes from 10 to 8 to 5 ms; use one value throughout. The Ernst–Anderson history can go |
| p. 31 «آزمون نظریه با آب» | One sentence: the pair inside the molecule gives about half of the measured rate |
| p. 32–33 | Lessons need four tissues at three fields. Full tables to 12.19. The eight T2* values in one sentence are unreadable: a table row or nothing. n = 0.34 / 0.38 becomes «حدود یک‌سوم» |
| p. 34 | Field-cycling box and magnetization transfer interrupt the main point; keep one |
| p. 40 | Tensor box and the 37° motion example: leave for chapter 17 |

**Where numbers hide the idea:** p. 15 (bottom), p. 24 (bottom), p. 31 (water test), p. 32 (below the table), p. 33 (last paragraph). In each I remembered no number and lost the sentence that mattered.

**Repetition:** the 37 % meaning of T1 appears four times on p. 9–11 (definition, table, main idea, self-test); two are enough. 0.4 mT is introduced twice (p. 11, 28).
**Too thin:** second derivative in 12.21, noise and √TR, reason for tissue T1. **Too dense:** p. 18, 22, 29–30, 32–33.

## 6. Where motivation fell

1. p. 18: first drop, integral with unknown tools; the numbers for Maryam's magnet brought me back.
2. p. 22: lesson 6. I took the offered exit to 12.8 and came back only for this review. The exit is a good idea.
3. **p. 29–30: here I would have stopped.** Three new quantities and two formulas in two pages, and none of them gives me a task.
4. p. 32–33: two tables of 40 cells; I skipped them.
5. p. 35: the ink drop and the 70 % brought me back. Lessons 11 and 12 are better than their place after 9 and 10 suggests.

## 7. The ten changes that would help most, in order

1. Lesson 9: keep the averaging argument and the figure, move 12.19 and the water test out of the main line, and answer the white-matter question in one sentence (U1, U2, U3).
2. Say on p. 17 why 20 ppm wins over 0.4 mT (M1).
3. Lesson 10: small table in the lesson, full tables at the end.
4. Caption of figure 12.12: the sign convention (M3).
5. T2 of water: half of the rate is 1/2T1 (M2).
6. CPMG: explain why the CP echoes return, or cut the figure (M4).
7. Remove the extra numbers of section 5; one TR in lesson 8.
8. After p. 21, give the second half its own leading question, for example Niloufar's image from lesson 7 to lesson 12.
9. Mark every result that is only accepted: «می‌پذیریم» or «با حل عددی» (U5, U6).
10. Section links instead of lesson numbers; hints in exercises 12.10, 12.12, 12.14 (U7, U11).

## 8. Not checked

Tissue values, sources and history (expert's work); whether chapter 11 already defines the gradient or chapter 2 the Lorentzian line; the code on p. 50–51, which I read but could not judge. The simple formulas I recalculated (tables 12.1, 12.2 and 12.5, the examples and most exercise answers) agreed with the print.
