# Chapter 59, student review

Read once, in order, from `_render/accept-ch59/p-p08` to `p-p42` (images of 2026-12-24, 16:04). Page numbers are **image numbers**; printed page = image minus 1.
I answered guesses, self-tests and exercises before opening the answer pages (p37, p38). An AI in the student's role finds gaps; it does not prove that people learn.
Persian quotations were typed from the images; small spelling differences from the source are possible.

**Counts:** WRONG 2, MISLEADING 3, UNCLEAR 8, WISH 5.

## Findings

**W1 (WRONG)** p23, third point under the figure. Now: «۱۰ پاسخ درست از ۲۰ حدس نیست، ولی یعنی نیمی از لکه‌ها دیده نشده‌اند.» Problem: some of the 10 correct answers are lucky guesses, which is the very point of this lesson. If a share s is seen and the rest is guessed among four places, s + (1 − s)/4 = 0.5, so s = 1/3. About **two thirds** were not seen. How I know: pencil. Corrected: «۱۰ پاسخ درست از ۲۰ حدس خالص نیست، ولی یعنی فقط حدود یک‌سوم لکه‌ها دیده شده‌اند. اگر سهم دیده‌شده s باشد و بیننده بقیه را حدس بزند، s + (1 − s)/4 = 0.5 و s = 1/3 است.»

**W2 (WRONG, small)** p15, below figure 59.5. Now: «اختلاف روشن و تاریک در خط‌های میانی از ۰٫۶۸ به ۰٫۱۲ رسید، فقط چون خط‌ها جای دیگری افتادند.» Problem: the figure and its caption go the other way. The first place (right) is the washed-out one, about 0.12; after the 1 mm shift (left) the lines are clear, about 0.85 − 0.16 = 0.68. Corrected: «از ۰٫۱۲ به ۰٫۶۸ رسید».

**M1 (MISLEADING, against the chapter's own rule)** p29 step 3 and p30, table 59.12. Now: «داده تازه گرفته می‌شود.» and then «پنج ردیف نخست B از برگه پیشین‌اند، چون B عوض نشده است.» Problem: the rule is that data already seen cannot test a new sheet (also p38, answer 59.10, 3). On the next page five of B's six numbers are old. The decision does not change, because B fails row six, but the reader learns that the exception is allowed. Best: measure the five rows of B afresh and delete the sentence. If they stay, add: «این استثنا فقط اینجا بی‌خطر است: B در ردیف ششم، که داده تازه دارد، پذیرفته نمی‌شود. برای پذیرفتن یک بسته، هر شش ردیف داده تازه می‌خواهد.»

**M2 (MISLEADING)** p22, p29, p34: the uniformity limit. p22 says that 87.5 was copied from a clinical programme, that it was not written for this machine and this disc, and that uniformity does not answer the group's question. p34 says that copying it made the fifth row «بی‌ربط». Yet p29 keeps the row, and with the same 87.5 it decides again. The new reason (one display window for the whole phantom) supports a row, not this number. Add on p29: «عدد ۸۷٫۵ را گروه این بار خودش می‌پذیرد: با این حد، تاریک‌ترین ناحیه دست‌کم ۷۸ درصد روشن‌ترین ناحیه است و هر دو در یک پنجره جا می‌شوند.» (From equation 59.5: (1 − 0.125)/(1 + 0.125) = 0.78.) And on p34, instead of «بی‌ربط کرد»: «بی‌دلیل کرد».

**M3 (MISLEADING)** p29, step 1. The group's rule on p08 is: a package that meets **all** limits is accepted. B meets them all and is refused; Zohre wants to drop one row and is told that this is changing the rule after the data. I asked at once: why may Maryam break the rule and not Zohre? Half a sentence («برگه برای خواسته نوشته شده بود») is too little for the most important decision of the chapter. Corrected, after it: «این هم تغییر قاعده پس از دیدن داده است، ولی چیزی با آن پذیرفته نمی‌شود: گروه فقط می‌پذیرد که برگه‌اش ناقص بوده و خرید را عقب می‌اندازد. زهره می‌خواهد با همان داده بسته‌ای را بپذیرد.»

**U1 (UNCLEAR)** p19. My guess was √(0.050² + 0.030²) = 0.058, difference 0.8 per cent. The page says 0.057 and 0.7, and then says that the two add «مثل دو ضلع عمود». With that rule one gets 0.058, so I looked for my mistake. (A quick simulation gives 0.0570: the printed number is right, the rule is approximate for means and exact for mean squares.) Corrected: «تقریباً مثل دو ضلع عمود جمع می‌شود (حساب دو ضلع ۰٫۰۵۸ می‌دهد). این قاعده برای میانگین مربع‌ها دقیق است.» This also prepares equation 59.4.

**U2** p14 and p15. The width of a point without a window is 1.21 pixels, that is 2.4 mm; the edge width of the same image is 1.7 mm. An edge sharper than a point? With Hann it is 4.0 and 4.2, nearly equal. Nobody says that the two widths are defined differently. Add after the definition of the edge width: «این عدد با پهنای نقطه یکی نیست: پهنای نقطه در نیمه بلندی خوانده می‌شود و پهنای لبه میان ۱۰ و ۹۰ درصد. پس فقط لبه را با لبه مقایسه کنید.» (Coordinator: check that chapter 44 uses half height.)

**U3** p08, p14, p29. Why is B's edge (1.2 mm) **sharper** than A's (1.7 mm), from the same data? It is Zohre's main argument, and 1.7 is the value without any window. p29 explains only that the edge «تیز می‌ماند». Add there: «حتی تیزتر می‌شود: پیکسل نیمه‌روشن کنار لبه با همسایه‌های شبیه خود میانگین گرفته و به یکی از دو سو کشیده می‌شود. جزء تازه‌ای پیدا نشده است.» (Expert to confirm the mechanism for this model.)

**U4** p13, equation 59.3. The first place where I could only believe: «از این دو، روی هم ۰٫۷۱ اختلاف می‌ماند». It decides the limit of 20. How much is spreading and how much is the coil? Table 59.11 on p28 shows it as a result, fifteen pages later. Give the two factors, or say: «این عدد از شبیه‌سازی آمده است؛ در جدول 59.11 آن را برای چند کنتراست می‌بینید.»

**U5** p08, p12, p28, p30: how many discs does B find? 13 per cent (p08), about 16 in figure 59.11, 16 of 100 (p30). And **13 per cent is also the value of picture Q** (p12), so I thought for a page that Q was B. The explanation (300, 120 and 100 discs) comes only on p40. Add under figure 59.11: «اینجا B در کنتراست ۱۲ درصد حدود ۱۶ درصد است و در آغاز فصل ۱۳ درصد بود: تصویرها تازه‌اند و سهمی که از ۱۰۰ تا ۳۰۰ لکه به دست آید چند درصد بالا و پایین می‌رود.» And on p12: «برابری با ۱۳ درصد بسته B تصادفی است.»

**U6** p23–24. The detection limit is defined but its value is never printed, for A or for B. So the central pair 98 and 13 cannot be followed even roughly (see question 3). Print the limit and the scatter of the depth for both packages in one line below table 59.8 or 59.11.

**U7** p20 and p21. At the edge the signal is 0.72 on one page and 0.64 on the next, both for package A. The data section (p40, «۳۶ درصد کمتر») fits 0.64. Add on p20: «۰٫۷۲ میانگین تاریک‌ترین ناحیه کوچک است که کمی درون‌تر از لبه است؛ خود لبه ۰٫۶۴ است.»

**U8** p32, last row of table 59.13. Limit: «حداکثر مقداری که ۵ روز ماندگاری بدهد»; design value: 98 L/day. I could compare the two only after the paragraph below gave 1000 litres. Print the limit as a number: «۲۰۰ لیتر در روز (۱۰۰۰ لیتر قابل مصرف در ۵ روز)», and in the text: «طرح ما با ۹۸ لیتر در روز حدود ۱۰ روز می‌ماند.» The condition «بی‌میدان» also has no reason.

**S1 (WISH)** p09, figure 59.1. Without the circle I would not have found the disc in A. The 98 per cent belongs to the program, not to my eye, and p08 says so only in passing. Add to the caption: «در A لکه بدون دایره به سختی پیدا می‌شود؛ ۹۸ درصد سهم برنامه جست‌وجو است، نه چشم.»

**S2 (WISH)** p33–34, two tables with 14 rows, the most list-like part. Keep the question «چه کسی حد می‌گذارد؟» and table 59.15; move table 59.14 behind the exercises or cut it to slice thickness and array elements.

**S3 (WISH)** p21, figure 59.8. The right picture, which a Persian reader sees first, is the ratio; the text treats the signal first. Inside each picture «پیش» is on the left. Exchange the pictures.

**S4 (WISH)** p36–37. No exercise on edge, pixel and bars, the pair of ideas I confused most, and none on repeating until accepted. Add: «تصویری با پیکسل ۱ میلی‌متری لبه ۴ میلی‌متری دارد و تصویری با پیکسل ۲ میلی‌متری لبه ۱٫۷ میلی‌متری. کدام دو خط نزدیک را بهتر جدا می‌کند و چرا؟»

**S5 (WISH, safety)** p32, the warning box. «خاموش کردن سردساز گاز هلیوم آزاد می‌کند» does not say why this is dangerous. Add: «هلیوم جای اکسیژن هوا را می‌گیرد و می‌تواند خفه کند.»

## The special questions

**1. The opening.** On p08 I suspected averaging that keeps strong edges.
- *Blurring*: excluded on p08 itself by Zohre's edge argument. *Better receiver*: Hadi's factor of ten; I also thought that less noise should make the disc clearer. *One unlucky image*: the 100 images. *Display window or brightness correction*: I could not exclude this before p27.
- I was nearly sure on p15: «اگر برنامه با تغییر بزرگ و کوچک رفتار متفاوتی داشته باشد». That is a clue, not a gift. Table 59.3 (p11, last row) and pictures P and Q (p12) are fair clues too. The proof is table 59.11 (p28), and the mechanism follows it. Nothing gives the answer away; the map on p09 stays silent. This opening works.

**2. The pictures.** p08 had already told me what to expect, and the caption is on the same page, so this was not a blind look.
- *A, p09*: grainy, bright in the middle, dark at the rim. In the circle a small darker patch, about 3 by 3 pixels, faint but there. Outside the circle there are single dark pixels and a broad dark rim, no other patch as clear.
- *B, p09*: a smooth plate with sharp steps at the rim. In the circle at most a very broad, very faint shade, no disc.
- *P, p12*: I found all three discs: in the circle, at the same height on the right, and at the bottom centre. *Q*: a dark blob in the circle, but the long dark streak at the bottom is stronger and is no disc. The best picture pair of the chapter.

**3. By hand.**
- Ratio: 66 × 20/45 × √(4/5) = 26.2, agrees. Limit: 5/(3 × 0.085) = 19.6, agrees.
- Distance: 50 × 1.02 = 51; 51 + 2.5 = 53.5 and −51 + 2.5 = −48.5; length 102, agrees. The 2.5 mm itself needs the main field, 50 mT (183 ppm = 9.15 µT; divided by 3.67 mT/m = 2.5 mm). **The 50 mT is not printed in this chapter**; add it on p16.
- Ghost: √(0.0041 − 0.0032) = 0.03, 3 per cent, agrees. The scatter 0.00035 also comes out: 0.0032/√170 × √2.
- 98 against 13: for A the depth is 0.085 and the scatter 0.0133 (0.0141 with the ring), so about 6 scatters. For B the remaining depth is 0.05 × 0.12 = 0.006. To get percentages I miss the **detection limit** and, for B, the **scatter of the depth** (U6).
- B's ratio: 24.5 × 9 = 220, near 237. Good.

**4. Why averaging similar neighbours raises the number (from memory).** The noise of a pixel is as often up as down, so in the mean of many pixels it cancels, while the water signal, equal in all of them, stays. The ratio divides that signal by the scatter of a single pixel, so it rises. But a weak disc differs from water by less than the program's step, so it counts as "similar" and is averaged away with the noise. Yes, I could explain it; equation 59.7 is what made it possible.

**5. Resolution.** Pixel against edge is clear after p14. I confused **point width and edge width** (U2). With the bars, W2 made me read the figure twice. That a slanted edge contains all positions I could repeat.

**6. Ten tests.** Yes: 1 − 0.95¹⁰ = 0.40; for 20 tests 64 per cent. Also 1 − 0.8³ = 0.49. The clearest lesson of the chapter. The condition "independent" is well placed in the self-test.

**7. The magnet lesson.** The table (p31–32) is a list. «دو روز خاموش» is a real lesson: the right number for the wrong question. «عدد عمومی و عدد قرارداد» is useful. I skimmed the rows for the 0.9 mT line and for the 40 cm sphere. Begin the section with the two silent days and put the table after them.

**8. Safety and clinical quality.** I found no sentence that permits a person in the bench machine, and none that claims clinical quality. The box on p10, «فانتوم بیمار نیست» on p24, the box on p32 and p41 say the opposite clearly. Only the bold «بسته A با نقشه روشنایی پذیرفته می‌شود» (p30), read alone, could be quoted without its limits; put «برای این لکه و این فانتوم» inside the bold sentence.

**9. Where I would have stopped.** At table 59.14 (p33), after the answer on p30 had closed the story. Before that the only heavy place is p19. I would miss section 59.12 least, except the paragraph on the three kinds of documents.

## The lessons in one line each

| Lesson | What I took from it | New use, or repetition? |
|---|---|---|
| 59.2 | A ratio needs its conditions; convert with volume and root of time | new use |
| 59.3 | The noise that matters is that of the mean over the disc | new use; 0.71 believed |
| 59.4 | Pixel is not resolution; a strong edge speaks for weak detail only if linear | pixel yes, widths confused |
| 59.5 | A right length can hide a wrong shape; invert the gradient | new use |
| 59.6 | Subtract squares, not means | new use after U1 |
| 59.7 | Uniformity improves by correction, the ratio at the edge does not | new use |
| 59.8 | Random place, known share of guessing | new use; W1 disturbs |
| 59.9 | Many tests refuse good machines; repeating accepts bad ones | new use |
| 59.10 | Test the wish itself, at its own contrast | new use |
| 59.11, 59.12 | Conditions of magnet tests; who sets limits | mostly to look up |

The opening question carries through to 59.10; every lesson ends with a sentence that leads to the next. Figures come before their words in 59.3 and 59.4. Numbers hide the idea only on p19, last paragraph of the method.

## The ten changes that help most, in order

1. W1, the share of discs seen. 2. W2, the reversed numbers. 3. M3, why B may be refused and A not accepted. 4. M1, fresh data for B. 5. M2, a reason for 87.5.
6. U6, print the detection limit and scatter. 7. U3, why B's edge is sharper. 8. U2, point width against edge width. 9. U5, the 13 and 16 per cent. 10. U1, 0.057 against 0.058.

## Not checked

- The sources, the companion programs, the plan, the diagrams' source files, chapters referred to as `?@sec-…`.
- The simulated values (percentages found, table 59.7, table 59.11, 24.1, 96 and 97 per cent near the rim) and the two studies in the box on p30.
- The magnet values taken from other chapters. The binomial values (10, 1.4, 5.8, 6 per cent) and 0.057 I did check with a short calculation; they agree.
- For the format of this report I opened the first part of the student review of chapter 58. It says nothing about chapter 59, but it is an older review.
