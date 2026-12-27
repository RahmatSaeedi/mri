# Chapter 46: expert review (2026-12-24)

Counts: **WRONG 4, MISLEADING 8, UNCLEAR 5, WISH 5.** Own programs: `_render/review-ch46-expert/` (`own.py`: object on a fine grid instead of
polygons, own conjugate gradients, edge penalty by a primal-dual method instead of splitting). The companion was imported only in `t7.py`, to test its convergence.

**Main verdict.** The central test is right and the picture pair is reproduced exactly (depth 0.086 and 0.017, misfit 0.82 and 1.01, error 11.3 and 10.1 %).
Program A made no spot of 0.086 in 400 files from B nor in 400 from the true spotless orange; B hides the spot. What needs work: two sources reported the wrong
way (E1, E2), a statement about SURE that fails exactly for undersampled data (E3), the rarity of the chosen file (E5) and the size of the bias (E6).

## WRONG

**E1 (WRONG)** `_46-m-market.qmd:7` and `:13`. Now: «درستی تشخیص 0.87 در برابر 0.86؛ حساسیت 0.57 در برابر 0.73» and «پروتکل کوتاه حساسیت **بیشتری** نشان داد».
Problem: reversed. Abstract: accuracy 0.87 (short) against 0.86 (standard), "while the **standard** method exhibited a higher sensitivity (0.73 vs. 0.57)"; the short one found 24 of 40
pathologies, the standard 26. The row also lists the two numbers of accuracy in the order short, standard under a comparison written standard, short. Both arms used compressed sensing with a network; the short one
also had lower resolution. The true result supports the lesson of the chapter. How I know: Crossref and Europe PMC abstract, 10.3390/diagnostics15101206.
Corrected, row: «| زانو، ۲۰ داوطلب، ۳ تسلا [@hahnfeldt2025knee] | پروتکل ۱۱ دقیقه‌ای در برابر پروتکل ۳ دقیقه و ۳۶ ثانیه‌ای با وضوح ثبت کمتر؛ هر دو حس‌گری فشرده با شبکه عصبی | بلند در برابر کوتاه: درستی تشخیص 0.86 و 0.87؛ حساسیت 0.73 و 0.57 |»
Corrected, paragraph: «در مطالعه زانو، درستی تشخیص دو پروتکل تقریباً یکی بود، ولی حساسیت پروتکل کوتاه **کمتر** بود: 0.57 در برابر 0.73. پس یک عدد کلی می‌تواند افت حساسیت را پنهان کند. فقط ۴۰ آسیب در ۲۰ نفر بود و چند تنظیم هم‌زمان عوض شده بود. پس این مطالعه علت اختلاف را نشان نمی‌دهد.»

**E2 (WRONG)** `_46-d-fast.qmd:54`. Now: «با شش سیم‌پیچ و خوانش مارپیچ، زمان ثبت هر تصویر قلب از ۱۱۲ به ۵۶ میلی‌ثانیه رسید». Abstract: **four** coils for the heart; six coils belong to the brain images.
Corrected: «با چهار سیم‌پیچ و خوانش مارپیچ، زمان ثبت هر تصویر قلب از ۱۱۲ به ۵۶ میلی‌ثانیه رسید».

**E3 (WRONG)** `_46-h-weight.qmd:55`, SURE. Now: it estimates «میانگین مربع خطا» from the data. Problem: not when A has a null space, which is the subject of this chapter. Ramani et al. 2012 say that with a
nontrivial null space information on that part of x is not accessible from y and the mean squared error is impossible to estimate; they use Predicted-SURE and Projected-SURE. Read in the authors' preprint; record: IEEE Trans Image Process 2012;21(8):3659-3672, 10.1109/TIP.2012.2195015 (please add to the references).
Corrected: «**برآورد استاین** ([SURE]{.ltr}) برای نوفه گاوسی، از داده و از حساسیت تصویر به تغییر داده، میانگین مربع خطا را برآورد می‌کند. مرجع نمی‌خواهد، ولی مقدار نوفه را می‌خواهد. با نمونه‌های کم فقط خطای بخش اندازه‌گیری‌شده را می‌توان چنین برآورد کرد؛ درباره خطای فضای پوچ، داده چیزی نمی‌گوید. و این هم خطای کل است، نه دیده شدن یک لکه.»

**E4 (WRONG)** `_46-g-promise.qmd:36` (main idea). Now: «تنک‌ترین تصویر سازگار با داده همان جسم است». The lesson and the theorem speak of the **smallest sum of sizes**, not of the smallest number of nonzero pixels. The step from one to the other is the content of the theorem.
Corrected: «اگر جسم به اندازه کافی تنک باشد و نمونه‌ها پراکنده و کافی باشند، از میان تصویرهای سازگار با داده، آن که جمع اندازه‌هایش کمترین است همان جسم است.»

## MISLEADING

**E5 (MISLEADING)** `_46-z-closing.qmd:208`, `_46-j-answer.qmd:34`, caption of @fig-ch46-scene. The three conditions are honestly listed, but the text says each is ordinary («عمق 0.086 عادی است», 35 of 200). **Together they are rare.**
Depths in A and B are correlated (0.89): when A shows the spot well, B usually shows more of it too. In 2000 own draws, 27 % met the two conditions on A, 27 % the one on B, but only **5 of 2000 (0.25 %)** all three. (The authors' search found one at draw 28 of 40, which was luck.)
The opening picture gives no hint of a selection. The claim "B hides it" stays honest, because it rests on 390 of 400, not on this file.
Caption, add: «این پرونده از میان نوفه‌های تصادفی چنان انتخاب شده که فرق دو تصویر روشن باشد (@sec-ch46-data).»
Data section, after the 35 of 200: «ولی این شرط‌ها با هم کمیاب‌اند، چون عمق در $A$ و $B$ معمولاً با هم کم و زیاد می‌شود. در ۲۰۰۰ پرونده دیگر، فقط ۵ پرونده هر سه شرط را داشت. پس فرق دو تصویر آغاز فصل از معمول بیشتر است. نتیجه فصل بر شمارش‌ها تکیه دارد، نه بر این یک پرونده.»

**E6 (MISLEADING)** `_46-j-answer.qmd`, 0.125 +/- 0.026. The estimate is **not unbiased**. I ran the whole recipe (B of that file as the object, 60 fresh noises, own return share) for 80 ordinary files with a true depth of 0.13: mean **0.113 +/- 0.0025**, scatter 0.023. Of the files that meet the two conditions on A, 60 gave 0.128.
So the close agreement of 0.125 with 0.13 comes partly from the selection. Likely cause (not tested separately): what remains of the spot in B is flat and wide; A shows 0.027 of it, although B's own depth is only 0.017, and more is subtracted than is added back. With no spot in the truth the recipe gives -0.003 +/- 0.026, so it does not invent one. The +/- is the scatter between noises only.
Corrected, after the formula: «عدد پس از $\pm$ فقط پراکندگی نوفه است. این برآورد کمی هم اریب است: وقتی همین کار را برای ۸۰ پرونده معمولی با لکه‌ای به عمق $0.13$ تکرار کردیم، میانگین $0.113$ شد. پس عمق لکه حدود $0.1$ تا $0.15$ است، نه دقیق‌تر.» and «برآورد ما با آن می‌خواند» may stay.

**E7 (MISLEADING)** `_46-j-answer.qmd:57-61`, noise 1.5 times: 9 of 200. The drop is named as an effect of noise. Most of it comes from the **stopping rule**, which then stops at round 4 instead of 5. Own test (100 files): 8 % seen with the rule, **51 %** if A still makes 5 rounds; with noise 1.2 times (still 5 rounds) 80 %.
Corrected: «ولی نوفه مهم است. اگر $1.5$ برابر بود، قاعده ایستادن برنامه $A$ را در دور ۴ متوقف می‌کرد و لکه فقط در ۹ پرونده از ۲۰۰ پرونده از مرز می‌گذشت. بخش بزرگی از این افت از همان یک دور کمتر است: با پنج دور، لکه در حدود نیمی از پرونده‌ها از مرز می‌گذشت.»

**E8 (MISLEADING)** `_46-j-answer.qmd` «لکه در پرتقال هست» and `_46-i-insert.qmd` «این آزمون به چه بستگی دارد؟». The false-alarm count assumes flat segments and an exact A. Neither can be checked by the test itself. Own results, share of **spotless** objects with a place of 0.086 or deeper in A (100 files):

| change | false 0.086 | spot seen |
|---|---|---|
| as in the chapter | 0 % | 92 % |
| pulp texture 5 % (scatter), grain about 1 mm / 2 mm | 1 % / 8 % | 96 % / 95 % |
| texture 10 %, 1 mm | 19 % | 17 % |
| spokes shifted along themselves by 0.1 / 0.25 / 0.5 sample | 2 / 13 / 34 % | 59 / 35 / 15 % |
| uniform field offset 20 / 50 Hz (12.8 ms readout, my assumption) | 0 / 25 % | 83 / 3 % |

From a shift of 0.25 sample, A never reaches the noise level: a visible warning that belongs in the text. One texture pattern per row, so take the sizes as orders of magnitude.
Would the test carry over to an unknown object? Only as "this program, on an object like B". Add to the limits:
«این شمارش دو فرض دارد: پره‌ها یکنواخت‌اند و $\mathbf A$ درست است. اگر بافت پره خود ۱۰ درصد بالا و پایین می‌رفت، یا خط‌ها نیم نمونه جابه‌جا ثبت می‌شدند، برنامه $A$ در حدود یک پنجم تا یک سوم پرتقال‌های بی‌لکه هم جایی به عمق $0.086$ نشان می‌داد. نشانه خطای $\mathbf A$ این است که باقی‌مانده با هیچ تعداد دور به اندازه نوفه نمی‌رسد. برای جسم واقعی باید این خطاها، و با چند گیرنده خطای نقشه حساسیت و حرکت را هم، در داده آزمون گذاشت.»

**E9 (MISLEADING)** `_46-i-insert.qmd`, table and «همان لکه در $A$ دو بار از هر سه بار دیده می‌شود». (a) It is a mean over places that differ greatly: own 100 files per place, depth 0.13: 12 % (segment 1), 17 % (6), 44 % (10), 85 to 92 % (2, 4, 8). (b) The limit from 100 files is itself uncertain: 0.059 here, 0.062 with 400 files two pages later. With 0.062 I get 54 of 100, not 68. The B column is stable (2 to 3 of 100).
Do: take both limits from the 400 files, recount, and add: «این عدد میانگین ده جاست و جاها یکسان نیستند: در بعضی پره‌ها لکه تقریباً همیشه و در بعضی فقط یک یا دو بار از ده بار از مرز می‌گذشت.»

**E10 (MISLEADING)** `_46-m-market.qmd:8,15`, liver. "Same raw data, two reconstructions" is right for 72.4 and 78.6 %, but the study does **not** report this difference as significant. The significant result is the third arm: 87.1 % with a **separate high-resolution acquisition** and a network (P = 0.012 and 0.036). The table omits it and the text says «اختلاف در ضایعه‌های کوچک پیدا شد». Read in the full text (PMC13349936): 45 lesions under 1 cm.
Corrected row result: «حساسیت برای ۴۵ ضایعه زیر ۱ سانتی‌متر: 72.4 و 78.6 درصد؛ با ثبت جداگانه با وضوح بیشتر و شبکه: 87.1 درصد. برای بزرگ‌ترها مشابه»
Corrected text: «دو بازسازی نخست از یک داده خام بودند. اختلاف آن‌ها در ضایعه‌های کوچک، 72.4 در برابر 78.6 درصد، کم است و مقاله آن را معنادار گزارش نکرده است. اختلاف معنادار با روش سومی بود که داده تازه‌ای با وضوح بیشتر ثبت کرده بود. پس اینجا هم نمونه بیشتر مهم بود، نه فقط بازسازی. میانگین گرفتن از همه ضایعه‌ها این اختلاف را پنهان می‌کرد.»

**E11 (MISLEADING)** `_46-h-weight.qmd:47`, O'Neill. Now: four people were asked to **find** a small signal. In the study the signal was known exactly and the observer chose between two pictures. That is easier than the search on which this chapter builds its limit. Corrected: «اونیل و همکاران به چهار نفر جفت تصویرهای [FLAIR]{.ltr} با شتاب ۳٫۴۸ نشان دادند و پرسیدند سیگنال کوچکی که شکلش معلوم بود در کدام یک هست.»

**E12 (MISLEADING)** `_46-g-promise.qmd:13`, «در ۱۰۰ جسم هیچ بار بازیافته نشد». The zero comes from the solver. Both pixels, and every mixture of the two, have the same sum of sizes; the companion's solver returns the mixture. A linear program returns an end point: 31 of 50 correct, by chance. Also the whole count holds for **complex** unknowns. If the program is told the object is real: 8 values, 16 samples: 42 of 50 (complex: 6 of 50; chapter: 7 of 100). `test_ch46.py` compares with the real version, so the tools section's sentence on linear programming does not check the printed count. My second complex solver does agree with the figure (6/50, 45/50, 50/50 for 16, 24, 32 samples).
Corrected: «حتی با **یک** پیکسل غیرصفر، جواب یگانه نیست: آن پیکسل، همتایش و هر ترکیبی از این دو جمع اندازه یکسانی دارند. برنامه ما در هیچ یک از ۱۰۰ جسم خود جسم را برنگرداند؛ برنامه دیگری شاید گاهی اتفاقی درست بگوید.» And in the set-up: «برنامه نمی‌داند که مقدارها حقیقی‌اند. اگر این را هم بداند، نمونه کمتری لازم است؛ این هم یک انتظار است.»

## UNCLEAR

**E13 (UNCLEAR)** `_46-c-turn.qmd`, figure and text, and all later «باقی‌مانده نسبت به نوفه». The printed ratios (1.23, 0.82, 1.01, 0.62 …) are ratios of **sums of squares**; in the tables of lessons b and c «باقی‌مانده» is the plain difference. As an amplitude 0.82 is 0.91. Add at the first use: «اینجا باقی‌مانده یعنی جمع مربع اختلاف‌ها، تقسیم بر مقداری که نوفه به تنهایی به طور میانگین می‌سازد.»

**E14 (UNCLEAR)** `_46-f-edges.qmd:16` and derivation 5. The program takes the length of the pair (right, up) at each pixel. The text says the sum of the sizes of the differences, which reads as |right| + |up|. It matters: with the second form a disc costs 8r, not 2πr, so 2β/r becomes 8β/(πr) and the disc does not stay round.
Add: «در دو بعد، اندازه یعنی طول برداری که دو اختلاف هر پیکسل، راست و بالا، می‌سازند: $\sqrt{(\Delta_x)^2+(\Delta_y)^2}$. بدون این، لبه مایل گران‌تر از لبه راست می‌شد.» Derivation 5, step 4: the threshold acts on this length.

**E15 (UNCLEAR)** `_46-e-soft.qmd:43`, `_46-f-edges.qmd` («فقط سرعت را عوض می‌کند، نه جواب را»). True only when the minimum is unique. For sums of sizes it need not be, as E12 shows. What is always the same is the lowest **value** of the goal. Add once: «اگر چند تصویر کمترین مقدار هدف را داشته باشند، دو روش می‌توانند به تصویرهای متفاوتی برسند؛ مقدار هدف یکی است.»

**E16 (UNCLEAR)** `_46-c-turn.qmd` and `_46-h-weight.qmd`, noise rule. Fairly described, but its known direction is missing: a calculated picture has already taken up part of the noise, so its best misfit lies **below** the noise. The chapter's own table shows it (smallest error at 0.81, not at 1.01). Add after the table: «این تصادفی نیست. هر تصویر حساب‌شده بخشی از نوفه را در خود دارد، پس بهترین باقی‌مانده کمی کمتر از نوفه است. قاعده نوفه معمولاً ضریب را کمی بزرگ انتخاب می‌کند.»

**E17 (UNCLEAR)** `_46-h-weight.qmd`, first rows of @tbl-ch46-weight. 60 rounds of splitting are not enough for small weights: with 1000 rounds the companion itself and my method give 10.8 and 10.1 % at 1/8 and 1/4 (printed 10.5 and 10.0). No conclusion changes. Raise the rounds or correct the numbers.

## WISH

**E18** `_46-g-promise.qmd:7`, «سه تا چهار نمونه برای هر پیکسل غیرصفر»: the figure itself gives 4 to 6 for 2 values and 2.5 for 16. «برای ۸ پیکسل غیرصفر سه تا چهار، و برای ۱۶ پیکسل حدود دو و نیم».
**E19** `_46-k-time.qmd`: table reproduced. The gain of new spokes depends on the noise: at 2 times the noise 9.0 (96×1) against 10.1 % (24×4), at 4 times 12.0 against 12.3 %. "At least as good" stood in every case; «و وقتی خط‌ها کم باشند، بهتر» did not. Add: «با نوفه بسیار زیاد این فرق از میان می‌رود.»
**E20** `_46-m-market.qmd`: no software is named. Versions stand in chapter 44 (BART 1.0.00, SigPy 0.1.27, MRpro), so one pointer is enough: «برنامه‌های متن‌باز آماده برای این روش‌ها، از جمله [BART]{.ltr} و [SigPy]{.ltr}، در @sec-ch44 آمده‌اند.» Learned products of 2022 to 2026 are in chapter 18 and the facts file; the pointer to 47 suffices.
**E21** The plan's inventory promises FISTA **restart** in lesson e and the rates of both methods; neither is there. One sentence: the accelerated method can raise the goal for a few rounds. The 79 and 23 rounds are one problem; over 20 random problems I get medians 60 and 20 (ranges 47 to 100, 17 to 25).
**E22** Wavelets are not named anywhere in the chapter, although chapter 18 and most products use them. One pointer sentence in lesson f.

## Question 1: on what does the statement depend? (own runs, 100 files each, weight by the noise rule)

| case | A limit | A spot | A seen | B seen |
|---|---|---|---|---|
| as printed (depth 0.13, 5 mm, 24 spokes) | 0.058 | 0.080 | 92 % | 8 % |
| depth 0.07 / 0.20 / 0.30 | 0.058 | 0.047 / 0.119 / 0.174 | 20 / 100 / 100 % | 0 / 82 / 100 % |
| diameter 4 / 6 / 8 mm | 0.109 / 0.046 / 0.044 | 0.066 / 0.091 / 0.107 | 2 / 99 / 100 % | 0 / 87 / 100 % |
| noise × 0.5 / 0.8 / 1.2 / 1.5 | 0.048 / 0.051 / 0.068 / 0.083 | 0.084 / 0.079 / 0.081 / 0.057 | 100 / 96 / 80 / 8 % | 97 / 25 / 3 / 0 % |
| spokes 16 / 20 / 32 / 48 / 96 | 0.081 / 0.077 / 0.055 / 0.057 / 0.046 | 0.068 / 0.064 / 0.076 / 0.097 / 0.096 | 28 / 23 / 92 / 99 / 100 % | 0 / 0 / 42 / 97 / 100 % |
| weight of B × 0.25 / 0.5 | | | | 66 / 35 % |
| rounds of A 4 / 6 / 8 | 0.065 / 0.071 / 0.085 | 0.056 / 0.087 / 0.088 | 17 / 82 / 56 % | |

"A never invents such a spot" holds for 5 and 6 rounds and spots of 5 mm or more. At 8 rounds 4 %, and for a 4 mm template 47 %, of spotless files show 0.086. "B hides it" holds for this size and depth at this noise only; at 6 mm or half the noise B shows it. The chapter says that the result is for this case; the size deserves one sentence.

## Question 2
Right test: deepest place anywhere for false alarms, known spot in the data for hits, limit fixed beforehand. Building the null from B is slightly conservative (limit 0.062 against 0.061 for the true spotless orange). Missing: E8.

## Numbers recalculated
Agree: story file; rounds 1 to 60; tables a to f; 275 GB; insertion table (share 0.52; 0.28 to 0.36 for B); answer table (376 and 16 of 400 with other noise; printed 385 and 10); weight table except E17; equal-time table (96, 48, 24 spokes); low rank (18, 34, 46 and 16, 17, 33 %; 0.015); vector shares; exercises 3, 4, 5; worked example 2. By hand: derivations 1 to 6 and the other exercises except 8; no error found. Predicted spokes, six weights: 2.072 1.941 1.858 1.857 1.956 2.046 (printed 2.12, 1.97, 1.87, 1.86, 1.96, 2.05).

## References (all 15 records opened; title, authors, year, volume, pages, DOI agree)
Beck, Boyd, Block, both Candès, Adcock, Herman, Assländer, Otazo, Lee: the text says no more than the abstract. (Lee: white-matter volume was slightly larger with the short scan; worth adding.) Rudin: record only; the text uses it only for the name and purpose, fine. Faults: Hahnfeldt E1, Pruessmann E2, Shan E10, O'Neill E11.

## Removed old claims
Rightly removed or corrected: 275 TB (it is GB); sample counts from the constant C = 3; "the data step prevents hallucination"; SSIM "agrees better with human perception"; the sentence on commercial products. The adjoint test is kept in chapter 44. Not kept anywhere in this chapter: E21, E22.

## Not checked
Exercise 8 (0.26 to 0.55); the 8 % check of the disc law; 12×8 row of the equal-time table; the full text of any paper but Shan 2026 and parts of Ramani 2012; the last page sheet of the print. Statements without a source here (compressed sensing products, wavelets in products) are from memory. The model-error rows use my own choice of error sizes.
