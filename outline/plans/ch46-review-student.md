# Chapter 46, review by the STUDENT

Read once in order from the page images `_render/accept-ch46/p-p08.png` to `p-p47.png` (files of 24 Dec, 13:17). Page numbers below are the
**printed** ones (image number minus 1). No plan, source, companion program or other review was opened. Guesses and exercises were done before
their answers. Hand checks use only numbers printed in the chapter.

**Counts: WRONG 2, MISLEADING 4, UNCLEAR 9, WISH 4.**

The opening question carries to lesson 10 without a break. It is a good chapter: I can now do something new (the added-spot test).
The weak point is that numbers for the same thing differ between pages, without a word on why.

## WRONG

**W1 (WRONG)** p. 28, second point under table 46.10. Now: «از لکه‌های کم‌عمق 0.28 و از لکه عمیق 0.37 را برمی‌گرداند. جریمه مقداری تقریباً ثابت کم می‌کند، نه کسری ثابت.»
Problem: the table directly above contradicts both sentences. How I know, from the four rows of B:

| added | shown | returned share | lost amount |
|---|---|---|---|
| 0.07 | 0.012 | 0.17 | 0.058 |
| 0.13 | 0.028 | 0.22 | 0.102 |
| 0.20 | 0.049 | 0.25 | 0.151 |
| 0.30 | 0.101 | 0.34 | 0.199 |

The lost amount more than triples, so it is not "almost constant". The shares 0.28 and 0.37 cannot be obtained from the table (perhaps a
value without a spot was subtracted; not said). Answer 8 on p. 40 gives a third share, 0.26, for the 0.13 spot. Ready to paste:
«**روش $B$ نسبت ثابتی ندارد.** از لکه‌ای با عمق 0.07 فقط 0.17 آن را نشان می‌دهد و از لکه‌ای با عمق 0.30 حدود 0.34 آن را. پس با لکه‌ای پررنگ نمی‌توان روش را برای لکه کم‌رنگ تأیید کرد.»
If 0.28 and 0.37 stay, say how they were calculated. The "constant amount" belongs only to equation 46.3 (all samples present).

**W2 (WRONG)** p. 11 with figure 46.3, p. 10. Now: «در شکل 46.3 هر دو مسیر عمود بر خط سیاه‌اند.»
Problem: in the printed figure they are visibly not perpendicular. One unit is about 132 image pixels on the horizontal axis and 69 on the
vertical one. This is the one place where I was asked to *see* the idea. Best correction: redraw with equal scales. Otherwise paste:
«هر دو مسیر در راستای $(2, 1)$ و عمود بر خط سیاه‌اند. در شکل 46.3 این زاویه قائمه دیده نمی‌شود، چون مقیاس دو محور یکی نیست.»

## MISLEADING

**M1 (MISLEADING)** p. 20, before equation 46.3. Now: «سود آن با محیط لکه متناسب است و زیان آن … با مساحت. … از برابری این دو:»
Problem: I set gain equal to loss, as told: β·2πr·c = ½c²·πr², and got 4β/r, twice the printed result. What is equal is the change of the two
for a little *more* reduction (p. 42 does it so). Ready to paste:
«عمق را کمی دیگر کم کنید. جریمه به اندازه $\beta$ ضرب در محیط ضرب در این کاهش کم می‌شود. جمله داده به اندازه عمق ازدست‌رفته ضرب در مساحت ضرب در همین کاهش زیاد می‌شود. کاهش عمق جایی می‌ایستد که این دو تغییر برابر شوند:»

**M2 (MISLEADING)** p. 18, the step to check by hand. Now: «رفت و برگشت، هر پیکسل را در 0.6 و همسایه‌اش را در 0.324 ضرب می‌کند.»
Problem: enough for pixel 2 only. For pixel 1, I got 1.22; the table has 1.29. The second neighbour also counts, with −0.124, and pixels 1 and 5
are neighbours. With both I get the whole row (1.30, 3.40, 1.30, −0.50, −0.50, within rounding). Ready to paste:
«رفت و برگشت، هر پیکسل را در 0.6، دو همسایه‌اش را در 0.324 و دو پیکسل دورتر را در $-0.124$ ضرب و جمع می‌کند. پیکسل‌های ۱ و ۵ هم همسایه‌اند. در پیکسل دوم، دو پیکسل دورتر صفرند:»

**M3 (MISLEADING)** p. 22. Now: «در این آزمایش برای بازیافتن مطمئن، سه تا چهار نمونه برای هر پیکسل غیرصفر لازم بود.»
Problem: true for 4 and 8 non-zero pixels. In figure 46.10 the curve for 2 needs 12 samples (6 each), and the curve for 16 needs 40 (2.5 each). Ready to paste:
«در این آزمایش، برای ۴ و ۸ پیکسل غیرصفر، سه تا چهار نمونه برای هر پیکسل غیرصفر لازم بود؛ برای ۲ پیکسل این نسبت بیشتر و برای ۱۶ پیکسل کمتر بود.»

**M4 (MISLEADING)** p. 30 against p. 43. Now p. 30: «در این ۴۰۰ پرونده فقط ۸ بار چنین کم شد.» p. 43: «در ۳۵ پرونده از ۲۰۰ پرونده عمق $B$ به اندازه پرونده هادی یا کمتر بود.»
Problem: 2 % and 17.5 % for what a reader takes to be the same event. I think the first uses B plus an added spot, the second Hadi's own drawing.
Nobody says so, and it matters: it shows how far the test object B is from the real one. Ready to paste on p. 30, after the sentence:
«این شمارش با جسم آزمون است، یعنی $B$ به اضافه لکه. با نقشه خود هادی، چنین عمق کمی در ۳۵ پرونده از ۲۰۰ پرونده پیدا شد (بخش 46.20)؛ جسم آزمون با جسم واقعی یکی نیست.»
(The coordinator should confirm the reading of the two counts.)

## UNCLEAR

**U1 (UNCLEAR)** p. 12, equation 46.2. The central formula of the chapter has no number beside it and no word on β too small or too large. The
two-pixel answer with β comes only in example 46.1, p. 36. I had to do it myself: x = 4/(5+β)·(2, 1). Ready to paste after the paragraph on β:
«در مثال دو پیکسل با جریمه $\frac{1}{2}(x_1^2+x_2^2)$، جواب $\frac{4}{5+\beta}(2,\,1)$ است. با $\beta$ نزدیک صفر، تصویر $(1.6,\,0.8)$ و داده آن ۴ است. با $\beta=1$ تصویر $(1.33,\,0.67)$ و داده آن 3.33 است. با $\beta=5$ تصویر $(0.8,\,0.4)$ و داده آن فقط ۲ است. ضریب خیلی کم، نوفه را هم بازتولید می‌کند و ضریب خیلی زیاد، داده را نادیده می‌گیرد (محاسبه در مثال 46.1).»

**U2 (UNCLEAR)** p. 13, figures 46.5 and 46.6. I took these rounds for the step just learned (equation 46.1). Only on p. 15 do I learn that the simple
step needs 23 rounds, so the figures come from another method. Ready to paste in the caption of 46.5:
«این دورها با روش سریع‌تر درس بعد، گرادیان مزدوج، حساب شده‌اند؛ گام ساده همین شکل را با دورهای بیشتر می‌دهد.» (Please check the last clause.)

**U3 (UNCLEAR)** p. 31, table 46.12. With 1.5 times the noise, detections fall from 156 to 9 of 200. The threshold only rises from 0.061 to 0.081, and table 46.10
gives a mean depth of 0.068 with a spread of 0.020, so I expected at least a quarter to pass. My guess: program A stops earlier with more noise and blurs the
spot. The chapter must say it, or give the mean depth. There is also no row "nothing changed" to compare with. Ready to paste, if a test confirms it:
«چون نوفه بیشتر است، قاعده نوفه برنامه $A$ را زودتر متوقف می‌کند و لکه تارتر می‌ماند. پس مرز بالا می‌رود و عمق دیده‌شده هم کم می‌شود.» Add the unchanged row.

**U4 (UNCLEAR)** p. 29. Now: «برنامه $A$ در این جا حتی از جسم $B$ … عمق 0.027 نشان می‌دهد، چون $B$ خود اثر ضعیفی با عمق 0.017 دارد.» By the chapter's own ratio
0.017 × 0.52 = 0.009, not 0.027. Two thirds have no explanation. Say what the rest is (neighbouring membranes? the sampling pattern?).

**U5 (UNCLEAR)** p. 30, «0.108 + 0.017 = 0.125 ± 0.026». Where ± 0.026 comes from is not said; it stands on one side only of an equality. From figure 46.12 I guess: spread
of the depth in A (about 0.014) divided by 0.54. If so, ready to paste: «پراکندگی عمق در $A$ میان ۴۰۰ پرونده حدود 0.014 است؛ تقسیم بر 0.54 عدم قطعیت 0.026 را می‌دهد.»

**U6 (UNCLEAR)** pp. 28 to 31. The "same" spot in A is found in 68 of 100 (0.13), 385 of 400 (0.11 added) and 156 of 200 (0.13). A shallower spot is found more often!
I could explain it only after a second reading: ten segments in the first, one fixed place on B's own weak dark area in the second, Hadi's drawing in the third.
A small table is needed at the start of 46.11: object, place, depth, what is new in each repetition (only the noise), number of files.

**U7 (UNCLEAR)** p. 21, «اینجا با آستانه ۲». The penalty weight was just said to be 1. The 2 (and the 0.5 in step 1) come from ρ = 0.5, named only on p. 42.
This is the first place where I could **only believe**. Ready to paste: «آستانه برابر ضریب جریمه تقسیم بر $\rho$ است؛ اینجا $\rho = 0.5$ و آستانه $1/0.5 = 2$ است.»

**U8 (UNCLEAR)** «کمبود» has three meanings: data still missing, p. 10 (there called «باقی‌مانده»); **b** − **Hx**, p. 16; true value minus shown value, p. 19. On p. 16 I
first took it for the residual. Ready to paste on p. 16: «کمبود اینجا $\mathbf{b}-\mathbf{Hx}$ است، یعنی باقی‌مانده پس از برگشت به تصویر.» On p. 19 use «مقدار ازدست‌رفته».

**U9 (UNCLEAR)** "Third lesson", "sixth lesson", "ninth lesson" (pp. 12, 29, 34, 35). The headings carry only 46.2, 46.3, …, so lesson 3 is 46.4. I turned to the wrong section
twice. Use section numbers with links.

## WISH

**S1** p. 13: the heading «خطا کم می‌شود و دوباره زیاد» and the map on p. 8 give the answer before the guess box asks for it. Heading: «آیا دور بیشتر همیشه بهتر است؟»
**S2** p. 16: the second step length, 2.6, has no calculation. Add: «$0.148/0.057 = 2.6$، با همان قاعده: مربع کمبود تقسیم بر ضرب داخلی جهت در $\mathbf{H}$ ضرب در جهت.»
**S3** p. 25: the rule for "seen" is in one hard sentence, and is explained well only on p. 27. Move the paragraph «مرز هشدار نادرست» before table 46.9.
**S4** p. 30: 385 of 400 and 390 of 400 stand close together with opposite meanings (found by A; hidden by B). Write both as "found": 385 and 10.

## Answers to the seven special questions

1. **Opening.** On p. 7, before turning, I wrote: "cannot decide; I lean to *real*, because B looks smoothed; test: erase the spot in A and see if the misfit grows".
   So I expected "yes", mostly because a story like this rewards the ugly picture. I changed the *reason* on p. 9 (agreement with the data proves nothing about the chosen
   part) and p. 21 (B removes small spots). I was convinced only on p. 29: none in 400. In general I now believe a spot **less by looking and more after a
   count**; also the absence of a spot much less. The admission that the file was chosen (p. 30) is honest and did not hurt, except for M4.
2. **What is minimized.** Half the squared misfit to the data, plus β times a number that grows as the picture departs from what we expect. The first term wants the
   recorded data reproduced, the second a small, sparse or flat picture. β too small: noise is copied into the picture; too large: the data are
   ignored (orange without segments, p. 24). By hand: (1.6, 0.8), (1.33, 0.67), (0.8, 0.4) for β = 0, 1, 5. I could do it, but the lesson itself does not show it (U1).
3. **By hand.** Conjugate gradient: yes, both steps, and exercise 46.4 (I got (1, 2)). Only believed: why the share g is the ratio of squares, and the length 2.6
   (S2). Threshold: pixel 2 yes, pixel 1 no (M2). Splitting: I could repeat the rows of table 46.6 but believed the 2 (U7).
4. **The numbers.** 400: same object, lines, program and stopping rule; new noise each time. Understood. 390 of 400: spot present, B does not pass its threshold. Understood.
   0.125: understood; its ± not (U5). 9 of 200: what was changed is clear, why so few is not (U3).
5. **Questions to the friend, from memory.** (a) Which quarter was measured, and how scattered? (b) Which penalty or stopping rule, which weight, and was it chosen before seeing the
   picture? (c) Is the misfit at the noise level, and how was the noise measured? (d) What is the smallest, faintest thing you must see? (e) Did you add such a thing
   to the *data* and count how often it comes back? (f) How often does the method make one from noise, anywhere in the picture? (g) Was the raw data the
   same in the comparison? (h) If there was time, why not more lines?
6. **Supplementary lessons.** I would miss 46.12 (more lines or more repeats): short, surprising, useful at once. I would miss the four questions of 46.14, not its table of studies.
   46.13 I would miss least: a second subject at high speed; the event that vanishes is its best part.
7. **Main lesson missed least:** 46.5, conjugate gradient. The answer to the spot does not need it; "a faster method reaches the same residual in 5 rounds, not 23" would do. Within 46.7,
   the splitting part (table 46.6) could go to the derivations. 46.8 slows the story too but answers a real objection.

## Story, lessons, reading

**Story in six sentences.** Hadi gives 24 lines, and two programs give two pictures. Both agree with the data, because the data leave a part free and the program chooses it.
More rounds bring noise, so one stops at the noise level. The edge penalty removes noise and also small faint spots. No theorem and no total error
settles one spot, so one adds a known spot to the data and counts. Noise alone never made such a spot in 400 files and B hides it in 390, so the spot is real.

| Lesson | Idea as I understood it | First stop | New use? |
|---|---|---|---|
| 46.2 | data fix one combination, the penalty the other | none | yes, exercise 46.1 |
| 46.3 | send the residual back with the same weights | p. 11, W2 | yes |
| 46.4 | strong directions first, weak ones bring noise | p. 13, U2 | yes, exercise 46.3 |
| 46.5 | choose directions that do not spoil earlier ones | p. 16, g | the recipe only |
| 46.6 | data step, then threshold; values stay too low | p. 18, M2 | yes, exercise 46.5 |
| 46.7 | edges are cheap when long, dear when small | p. 20, M1; p. 21, U7 | the disc yes, splitting no |
| 46.8 | exact only if sparse, scattered and enough | p. 23, multilevel sampling | partly |
| 46.9 | weight from noise or from left-out lines; total error is blind to a spot | p. 25, S3 | yes |
| 46.10 | add a known spot to the data and count | p. 28, W1 | yes, the best lesson |
| 46.11 | two counts decide | p. 29, U4; p. 30, U5 | yes |

- **Figures before words:** mostly good. Figure 46.3 shows paths explained a page later; the caption says so.
- **Numbers hide the idea:** pp. 28 to 31, where four tables or counts and five depths (0.086, 0.046, 0.027, 0.017, 0.11) meet in one lesson.
- **Too dense:** 46.7 (three subjects), 46.11 question 3, 46.13. **Too thin:** β in 46.3; the last paragraph of p. 23. **Repetition:** none that disturbed.
- **Where I would have stopped:** p. 21, at the splitting table; the bridge «اکنون دلیلی برای بدگمانی به تصویر $B$ داریم» on p. 22 brought me back.
- **Exercises:** I solved 46.1 to 46.7 before the answers; all agree with p. 39. 46.8 (direction right) and 46.9 only in words.

## The ten changes that help most

1. W1: correct the shares and the "constant amount". 2. U1: β on two pixels beside equation 46.2. 3. U6: one table of what was repeated and what was fixed.
4. M1: the balance behind 2β/r. 5. U3: explain 9 of 200 and add the unchanged row. 6. M4: 8 of 400 against 35 of 200. 7. W2: equal axes in figure 46.3.
8. M2: the full weights for the hand step. 9. U7: the threshold 2, or move the splitting to 46.19. 10. U4 and U5: the origin of 0.027 and ± 0.026.

## Not checked

The simulations were not rerun, so the causes suggested in U3, U5 and M4 are guesses from the printed text. No citation was opened. The derivations in 46.19 and the code were
read, not tested in full. The images were rendered again at 13:20, during the reading;
the file sizes are the same as in the 13:17 set, so the text is taken to be the same.
