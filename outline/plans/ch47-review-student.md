# Chapter 47, student review

Read once, in order, from `_render/accept-ch47/p-p08.png` to `p-p46.png` (printed pages 7–45). Page numbers below are the printed ones.
Guesses and self-tests were answered before the answer page, except the guess on p. 11: I had opened p. 12 in the same call and wrote my guess after it.

**Counts:** WRONG 0, MISLEADING 6, UNCLEAR 8, WISH 4.
All hand calculations I tried agree with the print (list under question 4).

## The special questions

**1. Is the pip there?**

| Page | My belief | Reason |
|---|---|---|
| 7 (after the opening) | about 60 % "C invented it" | C also shows other faint dark spots; no real evidence |
| 18 | changed: 60–70 % "it IS there" | Table 47.6: C draws 94 % of real pips and 30 % of false ones, D misses 87 %. "C yes, D no" is then about 2.7 times likelier with a pip (0.94 × 0.87 against 0.30) |
| 22 | changed back: 80–85 % "not there" | only 0.013 of the depth 0.124 is in the recorded part; Table 47.2 had said 43 % of a real pip is recorded |
| 28 | about 95 % "not there" | the depths: 4 and 9 of 400 with a pip, 86 and 282 without |
| 30 | certain | 48 lines with program A; four lines later the map is shown |

It was found by clues, not given away; the map on p. 30 only confirms. Two weaknesses: the clue of p. 22 is not pointed out (W1), and the
last clue uses the orange's map (M1).

**2. From memory.** Twelve lines fix only some patterns of the picture (663 of 2304). Any amount of the other patterns can be added and no
sample changes. The network fills them with what usually stood beside such a blurred shadow in its training pictures. The data step then
corrects only the recorded patterns and leaves the others as the network said. Agreement with the data is therefore a check of the first
part only: a right filling and a wrong filling agree equally well. This lesson works; I could explain it after p. 13.

**3. The words**

| Word | Understood or believed |
|---|---|
| training, training step | understood, p. 9, by hand |
| loss («هدف آموزش») | understood, p. 9 |
| training data; tuning data; test data | understood, pp. 9 and 17 |
| data step | understood, p. 13, by hand; the best page of the chapter |
| weights | understood on p. 15, but used on p. 14 before that (U4) |
| epoch | not used; not missed |
| slope for 4950 numbers | **first place where I could only believe: p. 16**, «محاسبه از آخر به اول انجام می‌شود…» (U5) |
| diffusion, steps 3 and 4 | believed, p. 26 (U6) |

**4. Recalculated by hand**

- p. 9: slope −1.44; w = 0.144, 0.211, 0.243, end 2.16/8 = 0.27; objective 0.032. Right.
- p. 13: all four rows of Table 47.3. Right.
- pp. 15–16: 0.6, −0.6, 0.3, −0.1; weights 160 + 2 × 2320 + 145 = 4945. Right.
- p. 23: w = 1.52/3.08 = 0.494. Right. p. 27: 5 % is 2/41. Right, but not explained.
- p. 28: 332/400 = 83 %, standard deviation 1.9 %, so about 83 ± 4 % at 95 %. 0/400: below 3/400 = 0.75 %. Right.
- p. 30: (0.136 + 0.004)/0.019 = 7.4 standard deviations. Right.
- pp. 35–38: all worked examples and exercises 1–6. Right.
- **Error in per cent: cannot be recalculated.** The definition is missing (U1). An uncertainty for 332 is also not printed, only for 0.

**5. The pictures.** Fig. 47.1: yes, a dark spot of about one pixel in C and none in D, but it is weak and I found it only because of the
circle. Fig. 47.7: the spot is visible in the lower row of C, small; the septa match as the text says. Fig. 47.8: yes, septa are missing
in both samples. Fig. 47.4: the pip is visible in the left picture. Fig. 47.9 does not show what the text says about D (M4).

**6. The failures.** The failure of G (p. 27: 52 pips missed unanimously) helped most: it taught me that small spread is not truth. The
failure of S (p. 24) is honest, but I lost the thread there: the conclusion drawn from it does not follow (M3). The most useful failure is
hidden on p. 41 (W2).

**7. "Bad" or "safe"?** A reader leaves with "networks are risky for small things", not with "safe". Responsible sentences: p. 18 «خطای کل
تقریباً چیزی نمی‌گوید», p. 28 «هر کدام پرتقال‌های آموزش خودش را نشان می‌دهد», p. 30 «C حتی با ۹۶ خط در نیمی از پرونده‌ها دانه کاذب می‌کشد». The balance
comes from p. 23 («اگر جسم همان ساختار را داشته باشد، تصویر بهتر می‌شود»), p. 32 (main idea) and p. 43. It would tip toward "bad" less if p. 41's
remark that the training was chosen to be extreme stood in the main text (W2). I found no promise about patients; p. 43, last sentence, and
p. 34 («مجوز درستی هر جزء هر تصویر را تضمین نمی‌کند») exclude it. The nearest is Table 47.17, row 4, «یافتن ناهنجاری هم‌ارز روش معمول», which p. 32 limits.

**8. Where I would have stopped.** p. 33–34 (47.13): after the answer, a list of data sets and product files. I would miss 47.13 least. In the
main part the weakest pull is 47.9: it does not help to answer the opening question, and its own experiment fails.

## Findings

### MISLEADING

**M1** p. 30, Table 47.16. Now: «۱۰۰ پرونده برای هر خانه، جسم: نقشه پرتقال». Problem: p. 27 says Maryam and Hadi do not have the map, and p. 30
closes with «آزمونی که بدون دیدن پرتقال جواب را معلوم کرد». The decisive table, the one that says what A shows with and without a pip at 48
lines, was made with the map. So the chapter's promise ("without seeing the orange") is not kept in its last step. How I know: the two
texts side by side. Best repair: recount the table with picture D as the object, as in questions 2 and 3, and give the map version as the
check. If it is not recounted, say it: «این جدول را ما با نقشه پرتقال ساختیم. مریم نقشه را ندارد و باید همین شمارش را با تصویر D به جای جسم انجام دهد.»

**M2** p. 28 against pp. 18, 30 and 41. For "C draws a pip where there is none" I read 304 of 1000 (p. 18), 332 of 400 and 220 of 400 (p. 28) and
64 of 100 (p. 30). Nothing on p. 28 says why 30 % became 83 %. Only p. 41 says that the circle was put on the wedge where C drew its
deepest spot. That choice belongs beside the count, since it also changes how surprising 0.124 is. Paste on p. 28 after the 332:
«این عدد از ۳۰ درصد جدول 47.6 بسیار بیشتر است. آنجا همه پره‌ها شمرده شدند؛ اینجا فقط پره‌ای که C در آن تیره‌ترین نقطه را کشیده بود. جسم آزمون هم فرق دارد: با نقشه درست، ۲۲۰ از ۴۰۰ می‌شود.»

**M3** p. 24. Now: «ولی نشان می‌دهد دو شرط بالا لازم‌اند و کافی نیستند». Problem: five lines earlier the lines recorded together only 75 % of the
directions, so the first condition was not fully met. A failure with a condition unmet cannot show that the conditions are insufficient, and no
experiment here shows that they are necessary. Corrected: «در این آزمایش شرط اول هم فقط برای ۷۵ درصد راستاها برقرار بود. پس نمی‌دانیم کمبود راستاها سبب شکست بود یا چیز دیگر.»

**M4** p. 28 and Fig. 47.9 (p. 29), network D. Text: «با دانه فقط در ۹ پرونده دیده شد و بی دانه در ۲۸۲». In the figure the blue curve (with a pip) crosses
the red line at about 27 %, which a reader takes as about 110 of 400 files. The counts are of files *at or below* −0.016, the figure shows
wide bins joined by lines. Corrected text: «در D هم عمق −0.016 یا کمتر، با دانه فقط در ۹ پرونده از ۴۰۰ پیش آمد و بی دانه در ۲۸۲ پرونده.» Figure: narrower bins, or
steps instead of joined points.

**M5** p. 23. Now: «در هر پرونده هر دو پیکسل با نوفه ثبت شده است». Table 47.11 gives noise to x₂ only, and the true x₂ is exactly half of the *recorded* x₁. With
noise in x₁ the calculation would not aim at 0.5. Corrected: «در هر پرونده هر دو پیکسل ثبت شده است. برای سادگی فقط پیکسل دوم نوفه دارد.»

**M6** p. 18. Now: «خطای کل تقریباً چیزی نمی‌گوید.» The next sentence uses the same error to say that the networks draw septa and peel much better. Corrected:
«خطای کل درباره دانه تقریباً چیزی نمی‌گوید.»

### UNCLEAR

**U1** p. 17 on. «خطای کل» in per cent is never defined here. Table 47.2 gives the unrecorded part of the orange as 1.6 %, Table 47.12 gives it as
12.7 %. I found the bridge myself: √0.016 = 0.127. Paste on p. 17: «خطای کل، ریشه جمع مربع خطاها تقسیم بر ریشه جمع مربع پیکسل‌های تصویر کامل است.» and on
p. 24: «سهم 1.6 درصدی جدول 47.2 با مربع پیکسل‌ها بود؛ ریشه آن 12.7 درصد است.» (Please check the definition against the program.)

**U2** p. 16, Table 47.5: «با پنج عدد m». There are four rounds, one m each (p. 14). Where is the fifth? One clause is missing.

**U3** pp. 12, 18: the pip has depth 0.20, then «نصف عمقی که در تصویر کامل دارد» is 0.07 and the mean should be 0.139. The step from 0.20 to 0.139 is not
explained. If the pixel size is the reason, say so: «دانه ۴ میلی‌متری در پیکسل‌های ۲ میلی‌متری کم‌رنگ‌تر می‌شود: عمق 0.20 به 0.139 می‌رسد.» (Cause is my guess.)

**U4** p. 14: «وزن‌های شبکه» stands in the list, in Fig. 47.5 and in Table 47.4, but is explained on p. 15. Add at its first use: «وزن‌ها همان عددهایی‌اند که آموزش تعیین می‌کند، مانند w.»

**U5** p. 16, «از یک عدد به پنج هزار عدد»: the slope through several layers is one dense sentence. The two-layer row of p. 15 is ready for it: change −0.2 a
little, the middle sum changes by the same amount, the output by −0.5 times that. Two lines with those numbers would do.

**U6** p. 26, steps 3 and 4: noise is added twice, with two reasons, and I could not say why once is not enough.

**U7** p. 26–27: forty pictures are made from Nilufar's file, the circle is still covered, and the text never says in how many of them a pip appears in the
circle. I expected exactly this number. Give it, or say why it would not help.

**U8** p. 17: C was trained for 8000 steps and D for 6000. The opening says only the oranges differ. A reader asks whether the steps make the
difference. One sentence is needed, if it was tested; if not, say so.

### WISH

**W1** p. 22: point out the clue. About 43 % of a real pip is recorded (Table 47.2), but only about 10 % of this spot. The two shares are measured
differently (squares, depth), so compute the depth share of a real pip first.

**W2** p. 41 → p. 30: «با دانه‌های پررنگ‌تر و آموزشی که ۸۰ درصد پره‌ها دانه داشتند، دو شبکه عصبی تقریباً مثل هم رفتار کردند» is the sentence that keeps a reader from "all networks
invent things". Move it to the answer.

**W3** Fig. 47.1: add an enlarged cut of the circle for C and D. The whole chapter rests on about one pixel.

**W4** p. 8: the chapter map already states the main result (the unrecorded part comes from training) before the reader has guessed anything.

## Lessons

| Lesson | Idea as I understood it | Something new I can do |
|---|---|---|
| 47.2 | training = guess, error, slope, change | train one number |
| 47.3 | picture = recorded + unrecorded part | say what 12 lines cannot know |
| 47.4 | the data step never touches the unrecorded part | do one data step |
| 47.5 | a layer = weighted sum, negatives to zero | run and count a small network |
| 47.6 | test with another kind of object | read Table 47.6 for both errors |
| 47.7 | a changed device needs a new test | only repeat |
| 47.8 | "from training" means unchecked, not wrong | split a detail into two shares |
| 47.9 | hold samples back and guess them | only repeat |
| 47.10 | agreement among samples is not truth | read a spread picture with care |
| 47.11 | count with and without the detail | plan the test |
| 47.12 | published evidence shows both sides | ask a vendor six questions |
| 47.13 | product names say little | only repeat |

The opening question carried me from p. 7 to p. 22 and again from p. 28 to p. 30; it is out of sight in 47.9 and most of 47.10.
Too dense: p. 16 (last paragraph), p. 28 (question 4: about fifteen numbers in ten lines). Too thin: p. 26, steps 3 and 4.

## Ten changes that help most, in order

1. M1: make the last test without the map. 2. M2: say on p. 28 that the wedge was selected and why 30 % became 83 %. 3. U1: define the error.
4. M3: correct the conclusion from S. 5. M4: «یا کمتر» and a figure that shows 9 against 282. 6. W2: move the p. 41 sentence. 7. U7: pips in the
forty pictures. 8. U5: the slope through two layers with numbers. 9. W3: enlarged circle. 10. U4, U2, U3: three short clauses.

## Not checked

Sources and citations, product and data-set facts (47.12, 47.13), the programs, every simulated count (only its arithmetic), agreement with
chapters 3, 4, 6, 44 and 46 (references print as `?@sec`), and the derivations of 47.18 beyond their numerical checks. No training was run.
The reading of Fig. 47.9 is by eye. An AI playing a student cannot show that people learn from the chapter.
