# Chapter 49, student review

Read in page order from `_render/accept-ch49/` (printed page = image number minus 1). My answer to the opening question was written to
`_render/review-ch49-student/my-answer-before-lesson-9.txt` before I opened the answer lesson. The companion was opened only after the last page.

**Counts: WRONG 4, MISLEADING 7, UNCLEAR 9, WISH 5.** (W4 disappears if W1 is repaired in the best way.)

## WRONG

**W1 (WRONG)** `_49-h-answer.qmd`, table 49.9 and the paragraph at line 39; `_49-g-repeat.qmd:54`; p. 27, 25. Now: the limits 2.3 and 3.5 are used as «95 % of unchanged pairs lie below», but
only 2 % of 200 pairs **with a real change of 1 %** exceed 3.5.
Problem: without any change about 5 % should exceed the limit; with a change the share cannot be smaller. A careful reader sees that something does not fit, and the text is silent.
How I know: `expected/one_year.txt`: s.d. of the change over 200 pairs is 1.04 and 1.31 %. Limits from these: 1.96×1.04 = 2.0 and 1.96×1.31 = 2.6 %. The 20 same-day pairs gave 2.3 and 3.5 by chance
(for the second, a value this high has a chance of about 1 %). Volume scatter still does not fall with noise reduction (σ_w 0.74 against 0.93), so that lesson survives.
Best: take the limits from many same-day pairs and change 2.3 / 3.5 everywhere (opening, eq. 49.8, table 49.8, figure 49.12, summary, answers). Smallest repair, after line 39:
«شاید بپرسید چرا سهم ردیف آخر از ۵ درصد هم کمتر است، با این که ژل واقعاً کوچک شده بود. علت، خود حد است: ۲٫۳ و ۳٫۵ درصد فقط از ۲۰ جفت به دست آمده‌اند و هر دو زیادند. پراکندگی همین ۲۰۰ جفت حدهای ۲٫۰ و ۲٫۶ درصد را می‌دهد. نتیجه این جفت اسکن عوض نمی‌شود: ۰٫۸ و ۱٫۰ درصد از این حدها هم کمترند.»

**W2 (WRONG)** `_49-z-closing.qmd:70`, answer to self-test 49.8 (1), p. 35. Now: «کوچک‌ترین اختلافی که با احتمال ۹۵ درصد از پراکندگی تکرار بزرگ‌تر است.»
Problem: this turns the statement round. The limit says how unchanged pairs behave, not how probable it is that a difference is real. The opening (p. 7) has it right.
Corrected: «(۱) حدی که، اگر جسم تغییر نکرده باشد و روش یکسان بماند، در ۹۵ درصد موارد اختلاف دو اندازه‌گیری از آن کمتر است. اختلاف بزرگ‌تر از این حد را به پراکندگی تنها نسبت نمی‌دهیم.»

**W3 (WRONG)** `_49-z-closing.qmd:157`, table 49.14, p. 38. Now: «خطای صاف با انحراف معیار حدود ۰٫۷۵ پیکسل».
Problem: 0.75 pixel = 1.5 mm gives a mean distance near 1.2 mm, hence (with 1−D ≈ Se/2V) an overlap near 0.90, not the printed 0.94.
How I know: in `by_hand` the sum has variance 1+4 = 5 and is multiplied by 0.75/3, so the s.d. is 0.56 pixel (40 000 draws: 0.558). The docstring has the same error.
Corrected: «خطای صاف با انحراف معیار حدود ۰٫۵۶ پیکسل»

**W4 (WRONG, last digit)** `_49-g-repeat.qmd:54`, p. 25. Now: «میان ۱٫۷ و ۳٫۴». Equation 49.8 divides by all 20 pairs and subtracts no mean, so there are 20 degrees of freedom: 1.8 to 3.3. (1.7 and 3.4 belong to 19.)
Corrected, if 2.3 stays: «با اطمینان ۹۵ درصد میان ۱٫۸ و ۳٫۳ است.»

## MISLEADING

**M1 (MISLEADING)** `49-ai-beyond-recon.qmd:14` (p. 7) and `_49-c-overlap.qmd:84` (p. 14). Now: «فقط یک چیز در میان این دو تاریخ عوض شده است» and «تنها چیزی … که در این یک سال عوض شد».
Problem: taken literally, the gel did not change, so the bold question right after it is answered «no», and wrongly (it lost 1 %).
Corrected, p. 7: «از خود ژل خبر نداریم. در روش کار، فقط یک چیز میان این دو تاریخ عوض شده است: هادی به برنامه مرحله‌ای برای کم کردن نوفه افزوده است.»
Corrected, p. 14: «به سراغ تنها چیزی برویم که می‌دانیم در روش کار عوض شده است.»

**M2 (MISLEADING)** `_49-d-noise.qmd:26`, p. 15. Now: «در ژل ما حدود ۸ برش پر داریم: 8×5.3×0.020 = 0.85 میلی‌لیتر، یا ۳٫۸ درصد».
Problem: the gel is 2×18 = 36 mm long and a slice is 5 mm: 7.2 slices, of which the end ones are not full. The 3.8 looks like a perfect match with 3.7, by this rounding.
Corrected: «ژل ما ۳۶ میلی‌متر طول دارد، یعنی به اندازه ۷٫۲ برش: $7.2\times5.3\times0.020=0.76$ میلی‌لیتر، یا ۳٫۴ درصد.»

**M3 (MISLEADING)** `_49-d-noise.qmd:42`, caption of figure 49.6, p. 16. Now: «با کم شدن نوفه، خطای حجم بیشتر می‌شود».
Problem: the hollow circle has the least noise of all and an error of only −0.7 %. The picture contradicts its caption.
Corrected: «هر نقطه توپر یک پهنای میانگین‌گیری است. هرچه میانگین‌گیری پهن‌تر باشد، نوفه کمتر و خطای حجم بیشتر است، و در ژل کوچک بسیار بیشتر. نقطه توخالی شبکه عصبی حذف‌گر نوفه است: کمترین نوفه را دارد، با خطای کم در ژل بزرگ و خطای زیاد در ژل کوچک.»

**M4 (MISLEADING)** `_49-f-learn.qmd:31` and caption of table 49.7, p. 21–22. Now: the second network is trained «این بار با تصویرهایی که …»; the table says only the training data differ.
Problem: in `learn()` it also gets 120 scans instead of 60 and 6000 steps instead of 3000. The reader credits variety alone.
Best: train both alike. Otherwise add after «عوض کرده است»: «تعداد اسکن‌ها (۱۲۰) و گام‌ها (۶۰۰۰) هم دو برابر است، پس همه تفاوت دو شبکه را نمی‌توان فقط به تنوع نسبت داد.»

**M5 (MISLEADING)** `_49-z-closing.qmd:72`, answer to self-test 49.9 (3), p. 35. Now: «در هر نوبت دست‌کم ۶ اسکن».
Problem: six scans bring the **limit** to 1 %. Page 25 says that a change equal to the limit is seen only about half the time. For 80 % the count is (2.8×1.41×0.83/1)² ≈ 11.
Corrected: «(۳) در هر نوبت بیش از ۶ اسکن با جاگذاری دوباره بگیرد: با ۶ اسکن، حد به ۱ درصد می‌رسد و کاهش ۱ درصدی فقط در حدود نیمی از موارد دیده می‌شود؛ با حدود ۱۱ اسکن، در ۸۰ درصد موارد. داده خام و نسخه برنامه‌ها را هم نگه دارد و هر دو نوبت را با یک زنجیره پردازش کند.»

**M6 (MISLEADING)** `_49-c-overlap.qmd:40`, p. 13. Now: «برای هر پیکسل مرزی یکی، فاصله تا نزدیک‌ترین پیکسل مرزی دیگری را بگیرید».
Problem: the direction decides the result. From the reference to the program, the island row gives 0 mm instead of 39.5. The program takes the larger of the two directions, also across slices.
Corrected: «برای هر پیکسل مرزی برنامه، فاصله تا نزدیک‌ترین پیکسل مرزی مرجع را بگیرید، در همان برش یا برش‌های دیگر. عددی را بیابید که ۹۵ درصد این فاصله‌ها از آن بیشتر نیستند. همین کار را از مرجع به برنامه تکرار کنید و عدد بزرگ‌تر را گزارش کنید.»

**M7 (MISLEADING)** Contents page, headings 49.5 and 49.9. «کاهش نوفه: پراکندگی کمتر، خطای منظم بیشتر» and «پاسخ: یک پردازش برای هر دو نوبت» tell the cause and the method before page 6.
The first is also not true of the volume: page 24 shows that volume scatter did **not** fall.
Corrected: «کاهش نوفه و جای مرز» and «پاسخ: آیا ژل کوچک شده است؟». In the map figure replace «پردازش یکسان» by «مقایسه درست».

## UNCLEAR

**U1 (UNCLEAR)** Whole chapter: one quantity has five names: «خطای تکرار», «ضریب تکرارپذیری», «حد تکرار», «حد تکرارپذیری», «کوچک‌ترین تغییر قابل تشخیص», plus RC and SDC, which are never expanded.
Add at `_49-g-repeat.qmd:11`: «در این فصل آن را کوتاه **حد تکرار** می‌نامیم؛ در رابطه‌ها، $\mathrm{RC}$ برای یک اسکن و $\mathrm{SDC}_n$ برای میانگین $n$ اسکن است.» Then use only «حد تکرار».

**U2 (UNCLEAR)** `_49-c-overlap.qmd:21` and eq. 49.5: r is a volume ratio on p. 12 and a circle's radius on p. 15; both return in 49.16. Call the volume ratio q: «نسبت حجم را $q=|B|/|A|$ بنامید. آنگاه $D=2q/(1+q)$ و برعکس $q=D/(2-D)$.»

**U3 (UNCLEAR)** `_49-b-edge.qmd:46`, p. 11. Maryam «keeps the answer» but now tells the shape; at which date? The volume equals the program's first result exactly, unremarked.
Corrected: «مریم شکل ژل را فقط برای نوبت نخست می‌گوید: بیضی‌گونی با نیم‌قطرهای ۲۰، ۱۵ و ۱۸ میلی‌متر. حجم آن $22620$ میلی‌متر مکعب است، همان عددی که برنامه گزارش داد، و مساحت سطح آن با محاسبه عددی نزدیک به $3910$ میلی‌متر مربع.»

**U4 (UNCLEAR)** `_49-d-noise.qmd:26`, p. 15. The rule is derived for a circle and used for ellipses. I tested it: ellipse with half axes 10 and 7.5 pixels 5.35, square of 16 pixels 5.76, rule 5.31.
Add: «برش‌های ژل ما بیضی‌اند، نه دایره. آزمون عددی نشان می‌دهد که همین عدد برای بیضی هم تقریباً درست است.»

**U5 (UNCLEAR)** `_49-f-learn.qmd:7`, p. 21. The size range of the outliner's training gels is missing, so the reader cannot judge whether the small gel (half axes 10, 7.5, 9) was new to it.
Corrected: «هادی ۶۰ اسکن شبیه‌سازی‌شده از ژل‌هایی با نیم‌قطرهای تصادفی ۸ تا ۲۶ میلی‌متر و جای تصادفی ساخته است.»

**U6 (UNCLEAR)** Table 49.4 (−0.5, −3.2) against table 49.7 (−0.4, −3.1) for the same two conditions. Add under table 49.7: «ردیف‌های نخست و آخر با سی اسکن تازه به دست آمده‌اند؛ به همین دلیل با @tbl-ch49-noise یک‌دهم درصد فرق دارند.»

**U7 (UNCLEAR)** `_49-s-studio.qmd:56`, gel 3. The phantom reading at the first date is not given; without it the sign and size of the correction are a guess.
Corrected: «ژل ۳: $-2.0$ درصد، زنجیره بدون تغییر. فاصله ۱۰۰٫۰ میلی‌متری فانتوم در نوبت نخست درست ۱۰۰٫۰ و در نوبت دوم در هر سه راستا ۱۰۰٫۴ میلی‌متر دیده شده است.»

**U8 (UNCLEAR)** `_49-s-studio.qmd`, condition 3. 20 gels a day at 32 min each are 10.7 hours of scanning, before a 10-hour night. The table never shows this.
Add to condition 3: «دستگاه روزانه تا ۱۲ ساعت در اختیار شماست.»

**U9 (UNCLEAR)** `_49-l-today.qmd`, p. 30: MS, هیپوکامپ and تالاموس appear without a word of explanation. Add at first use: «MS (بیماری‌ای که به پوشش رشته‌های عصبی آسیب می‌زند)»، «تالاموس و هیپوکامپ، دو ساختار کوچک در ژرفای مغز».

## WISH

**H1 (WISH)** After eq. 49.6, join the two halves of the story: «با $s=2.6$ و $r\approx17$ میلی‌متر، جابه‌جایی $2.6^2/34=0.20$ میلی‌متر است: همان یک‌دهم پیکسلی که در @sec-ch49-b-edge لازم بود.» This was the sentence I missed most.

**H2 (WISH)** Table 49.8 says «ندارد» for the mixed pair, while the figure draws a bar with a limit the caption calls invalid. Draw only the point, without a bar.

**H3 (WISH)** Figure 49.1 and 49.7: orange covers blue wherever they agree, so blue looks like loose fragments. Draw blue wide and pale underneath, orange thin on top. In figure 49.1 (left) the dark corners are not explained; crop them away.

**H4 (WISH)** Figure 49.9: show the true layers as pale bands behind the curves (see question 5).

**H5 (WISH)** Give S/V for a cylinder in lesson 49.3: «برای استوانه‌ای با شعاع $R$ و طول $h$، نسبت $S/V$ برابر $2/R+2/h$ است.»

## Special questions

**1. What I believed, and what changed it**

| After | Belief | Sentence that did it |
|---|---|---|
| Contents page | Noise reduction adds a systematic error; the cure is one processing for both dates | headings 49.5 and 49.9 |
| Opening | Probably the new step, not the gel | «فقط یک چیز … عوض شده است» |
| 49.2 | A volume is a count of decisions; 42 pixels | the warning box |
| 49.3 | A tenth of a pixel is enough; gel and program look the same in the number | «از خود عدد نمی‌توان این دو را از هم جدا کرد» |
| 49.4 | The first check proves nothing; Nilufar's own outlines say +3 % | «درباره علامت تغییر هم توافق ندارند» |
| 49.5 | About 2.7 of the 3.7 come from the step. **Here I knew the answer** | result 1 under figure 49.6 |
| 49.6 | No change | none; for the question this lesson is a detour |
| 49.7 | No change; any change of the picture needs a new test | last row of table 49.7 |
| 49.8 | The limit does not cover this comparison; rest −1.0 %, inside it | eq. 49.9 |
| 49.9 | Confirmed: not shown, not excluded; truth −1 % | table 49.8 |

My written answer: about −1 % ± 3 %, no shrinkage shown, «unchanged» not shown either. It agrees with the chapter. It could be reasoned out by p. 16, but the contents page gives it away earlier (M7), and M1 pushes towards a wrong «no».

**2. Numbers.** Every result within reach of a calculator agrees except W4 and M2: volumes, tables 49.1, 49.2, 49.6 and 49.10, overlaps, 817 weights, all examples, exercises and studio tables. The means in figure 49.11, read off the
plot, also agree. Out of reach: the surface 3910 (not said, see U3), σ_w (the d_i are not printed), tables 49.3, 49.4, 49.7 and 49.9, the 63 %, the 0.5 / 0.7 split. For the tables the text does say that they are simulated.

**3. My own object:** an upright gel cylinder, radius 8 mm, length 20 mm, 4.02 mL. S/V = 2/8 + 2/20 = 0.35 per mm, so 0.2 mm costs 7 %. Hadi's averaging: π×2.6²×20 = 425 mm³, 10.6 %. An overlap of 0.94 allows −11 to +13 %.
Missing: S/V for anything but a sphere; that the averaging acts inside a slice only, so the flat ends do not move (the text of 49.5 never says «در همان برش»); the program's own error at 4 mL (table 49.4 has only 22.6 and 2.8 mL); the limit for this size.
So I can give the error of the step, but not «how wrong my volume may be». One sentence should say so: «برای جسمی با اندازه دیگر، خطای خود برنامه و حد تکرار را باید دوباره اندازه گرفت؛ از عددهای این فصل به دست نمی‌آیند.»

**4. Paper studio,** done from the printed pages before the answer: 2, 2, 4, 3 scans; 36, 36, 32, 26 min; 26.4, 26.4, 19.2, 14.4 GB; chain ج; tests 1 to 5 and 7 in 400 min; gel 1 shrank, gel 2 no result, gel 3 −3.2 %. All agree with the printed answer.
Ambiguous: U7 and U8. Also, test 6 does not say which gel its twenty pairs use.

**5. Hardest picture:** figure 49.9. The left panel has two outlines that must be compared with objects drawn in another figure (49.8), and «two peaks» on the right are 0.46 against a valley of 0.36.
I would draw two rows, object الف and object ب, each with its true layer as a pale band; left column one stack, right column five stacks. The same curve in both rows of the left column then shows the point at a glance.
Captions against pictures: the pixel counts 17, 14, 6 and 10 in figure 49.7 are right (I counted). Only the caption of figure 49.6 claims what the picture does not show (M3).

**6. Terms:** U1, U2, U9. Also «زنجیره» is used from p. 27 on without a definition; at first use: «زنجیره، یعنی همه گام‌ها از ثبت تا حجم».

**7. Self-tests and exercises:** all done first. Disagreements only with 49.8 (1) (W2) and 49.9 (3) (M5).

**8. Could be cut without loss:** the in-plane-shift paragraph of 49.6 shortened to two sentences; part 4 of 49.16 (overlap as a training goal, used nowhere); half of table 49.12 and the SAM paragraph, which repeat «test it yourself»; the list of five beliefs in 49.1, which announces the results.

## Not checked

The sources of lesson 49.11 and all other citations; I did not run the companion again, only read it and its stored output. The dark corners in figure 49.1 are probably the bottle wall (my guess). References to other chapters were not followed.
