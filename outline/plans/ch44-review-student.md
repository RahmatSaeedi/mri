# Chapter 44, review by the student

Read: p08 to p48 (printed pages 7 to 47), once, in order. Page numbers below are printed ones.
**Counts: WRONG 2, MISLEADING 4, UNCLEAR 6, WISH 4.**

## Findings

**S1 (WRONG)** p. 22-23, «مرکز». Now: «علت آن است که $s$ درون دایره مرکزی ثابت نیست و از مرکز به بیرون کم می‌شود. اگر این تغییر را در نظر بگیریم، سهم مرکز πh²/6 است».
Problem: the result πh²/6 is right (derivation 2, p. 42), the cause is not. The fall of $s$ inside the central disc is far too small to turn 1/4 into 1/6; the missing part is in the rings outside.
How I know: own calculation, uniform disc of 100 mm, h = 3.906 m⁻¹. True integral over the central disc = 0.977 of πh²/4·s(0), but 0.667 is needed. The error of taking $s$ constant across each ring, summed over 64 rings, is −0.36 of πh²/4·s(0) (it oscillates; the formula gives −0.33).
Corrected: «علت در خود دایره مرکزی نیست؛ $s$ درون آن فقط حدود ۲ درصد از سهم را کم می‌کند. علت در حلقه‌هاست: در هر حلقه یک مقدار $s$ را به جای همه پهنای حلقه گذاشته‌ایم، ولی $s$ در این پهنا تغییر می‌کند. جمع این خطاهای کوچک در همه حلقه‌ها برابر $-\pi h^2 s(0)/12$ است. ساده‌ترین اصلاح آن است که همین مقدار را از سهم مرکز کم کنیم: $\pi h^2/4-\pi h^2/12=\pi h^2/6$ (بخش ۴۴.۱۷). این سهم میان $N_s$ نمونه مرکزی تقسیم می‌شود.»

**S2 (WRONG)** p. 16-17, text, labels and caption of figure 44.7. Now: «با ۱۲۸ سطر واقعی، پیکسل یک میلی‌متر است و دو قله جدا دیده می‌شوند»; labels «128 سطر», «64 سطر با افزودن صفر».
Problem: the axis of the figure is $x$ and the tubes lie side by side along $x$, the readout direction (figures 44.6, 44.13). By table 44.1 the number of rows governs $y$ only. More rows would not separate these tubes; and file 1 already has 128 samples along $x$, so «128» confuses twice.
How I know: table 44.1 against the axis of figure 44.7.
Corrected: «شکل ۴۴.۷ برشی در راستای $x$ است که از دو لوله می‌گذرد. با $k_{max}=250$ دور بر متر، در وسط دو لوله بیشینه است: … اگر گستره خوانش را دو برابر کنیم، یعنی $k_{max}=500$، پیکسل یک میلی‌متر است و دو قله جدا دیده می‌شوند.» Labels: «$k_{max}=500$» and «$k_{max}=250$ با افزودن صفر».

**S3 (MISLEADING)** p. 12, «فقط جابه‌جایی دوم نباشد: … این همان تصویر نخست مریم است».
Problem: on p. 7 Maryam only ran the transform, so BOTH shifts are missing. The example on p. 11 (0, −1, 0, 0) also shows both faults.
Corrected: «… هر تکه در یک گوشه است. مریم هیچ یک از دو جابه‌جایی را انجام نداده بود. نبود دومی فانتوم را چهار تکه کرد؛ اثر نبود اولی در تصویر اندازه دیده نمی‌شود.»

**S4 (MISLEADING)** p. 7, bold question «… و آن نسبت چقدر است؟».
Problem: four lines above, file 1 already gives «حدود ۱٫۵». I guessed 1.5 on the first page; tables 44.4 and 44.5 and p. 24 confirm it long before lesson ten. The real tension is a disagreement between two files.
Corrected: «دو فایل از یک فانتوم‌اند، ولی یکی ۱٫۵ می‌گوید و دیگری ۱٫۰۴. **با عددهای هر فایل چه باید کرد تا هر دو، تصویری با اندازه و جهت درست بدهند، و کدام نسبت درست است؟**»

**S5 (MISLEADING)** p. 24, «این کاهش به جای نمونه بستگی زیادی ندارد و از پیش معلوم است».
Problem: I tried a sample exactly on a grid point: size 1, not 0.936. Midway between two points it is 0.924. Dividing by 0.950 then gives 1.05 and 0.97. The text shows only the good case, so the reader does not see that division is right only on average with this kernel.
Corrected: «این کاهش کمی به جای نمونه بستگی دارد: روی نقطه شبکه ۱ و در نیمه راه ۰٫۹۲۴ است. مقدار میانه آن از پیش معلوم است. … پس تقسیم بر 0.950 خطا را به حداکثر ۵ درصد می‌رساند. هسته بهتر این باقی‌مانده را بسیار کوچک‌تر می‌کند.»

**S6 (MISLEADING)** p. 30, «نوفه تصویر شعاعی فقط 2.5 درصد بیشتر … 1.155/√(4/π) = 1.02».
Problem: the printed formula gives 1.1547/1.1284 = 1.023, so 2.3 percent. If 2.5 is the program's value, the text must say so.
Corrected: «… فقط حدود ۲ درصد بیشتر …»

**S7 (UNCLEAR)** p. 19, «نقطه مرکز ۳۰۳ نمونه گرفت».
Problem: I expected 101. The spacing along a spoke (half a grid step) is never given for file 2, and the worked sample and figure 44.8 both use a whole step.
Corrected: «گام نمونه‌ها در طول خط نیم گام شبکه است. پس از هر خط سه نمونه به نقطه مرکز می‌رسد و این نقطه $3\times101=303$ نمونه گرفت.» Add to the caption of figure 44.8: «برای سادگی فقط نمونه‌های با گام کامل کشیده شده‌اند.»

**S8 (UNCLEAR)** p. 28, equation 44.12: «حذف تا وقتی کامل می‌ماند که تعداد نمونه‌های دایره از این عدد کمتر نباشد».
Problem: no reason in the lesson; section 44.17 answers with Bessel functions, which this reader does not have.
Corrected, to add: «در مرز این شرط، در جایی که فاز از همه تندتر تغییر می‌کند، فاز از یک نمونه تا نمونه بعد درست یک دور می‌چرخد. آنگاه نمونه‌های همسایه هم‌فازند و به جای حذف کردن یکدیگر با هم جمع می‌شوند: رگه پدید می‌آید.» (Check: rate $2\pi k_{max}R=2N_s$ times spacing $2\pi/2N_s$ is $2\pi$.)

**S9 (UNCLEAR)** p. 25, equations 44.9 to 44.11 come one after another with no number put into the first two. The picture that explains them (figure 44.10) is on the next page.
Fix: figure first, then the formulas; after 44.10 one value read from the figure, for example: «در لبه تصویر، $x=1/4$، مقدار $c$ حدود 0.61 مقدار وسط است؛ پس آنجا پیکسل بر عددی کوچک‌تر تقسیم می‌شود.»

**S10 (UNCLEAR)** p. 16, «از هر چهار پیکسل تازه یکی با پیکسل قدیمی برابر است». True along one direction; in the 256 by 256 picture it is one in sixteen.
Corrected: «در هر راستا، از هر چهار پیکسل تازه یکی …»

**S11 (UNCLEAR)** p. 37 and 46: BART is version 1.0.01 in table 44.12 and 1.0.00 in the reference list. One must be corrected; I cannot tell which.

**S12 (UNCLEAR)** p. 44, `exact_sum`: the comment says «right», but no weight appears, while equation 44.7 has $w_j$ and p. 21 shows that without it the ratio is 1.02.
Corrected comment: `data already carries its density weights.` (as in `gridding`).

**S13 (WISH)** p. 17-18: Hamming, Kaiser, Blackman, a table of five windows, then library scaling. None is used for either file. This is where I would have stopped. Keep one paragraph and the table; introduce $I_0$ in 44.8, where it is needed.

**S14 (WISH)** p. 15, table 44.2 has no row for left-right mirroring, though self-test 3 asks for it. Add: «قرینه چپ به راست | جهت گرادیان خوانش یا ترتیب نمونه‌ها وارونه است | وارونه کردن ستون‌ها، پس از آزمون با فانتوم».

**S15 (WISH)** p. 29, table 44.7: the empty tube stays at 0.07 with 101 lines and no noise. I expected 0. One sentence on the cause is missing.

**S16 (WISH)** p. 9-10: «پس:» ends page 9, then figure 44.3 stands before its formula. Move the figure.

## The questions put to me

**Two files, one ratio.** I always knew which file I was in; the bridges at the ends of the lessons do this well. What was still missing was clear up to 44.8. Lessons 44.9 and 44.10 leave the two files (25 lines, two pixels) and return on p. 33. The ratio could be guessed on p. 7 (S4). Its arrival still satisfies, for another reason: two different programs agree within noise and Zohreh confirms. The pixel-by-pixel check on p. 34 is the best part.

**Naming causes without looking.** I wrote: four pieces = shift after the transform missing; chessboard of signs = shift before it missing, invisible in magnitude; half turn = sign of the exponent; upside down = row zero drawn at the top; oval = unequal fields of view. All correct. Left-right mirroring: I said «one gradient reversed», only because of the self-test (S14).

**Weights and gridding, my words.** "Every spoke passes the centre, so there are as many samples on a tiny disc as on a large ring. Adding them equally counts the mean 101 times over; the picture is mostly mean and the tube drowns. Each sample must count for its own area. Spreading a sample over neighbours is a convolution in k, so the picture is multiplied by a hill, bright in the middle and dark at the edge; dividing by the hill undoes it. What cannot be undone is the copies that overlap; a finer grid moves them away."
Missing from it: how the centre samples share πh²/6 (S1), and why division works for a sample that is already on the grid (S5).

**Direct sum on paper.** Yes. Point of value 1 at x = 1, four pixels, samples at k = −1, 0, 0, 1: data i, 1, 1, −i; weights 1, ½, ½, 1. Sum at x = 1: 1 + 1 + 1 = 3; at x = 0: i + 1 − i = 1; at x = −1: −1 + 1 − 1 = −1. Largest at the right pixel. With equal weights: 4, 2, 0. I could do it because of the example on p. 21.

## Guesses and self-tests, answered before looking

- Guess p. 9 (quarter of the data zero): no black corner, edges suffer. Right.
- Guess p. 16 (zero filling): not separated. Right.
- Guess p. 28 (three quarters of the spokes missing): I said streaks and some blur. Streaks right; blur wrong.
- Self-tests: 30 of the 33 questions answered briefly before the answer pages; no disagreement with the printed answers. The three on p. 37 I only read. Exercises 1 to 7 done before the answers: all agree. Exercise 8 stands on the page of the answers, so I only checked it afterwards: agrees. Not done: 9 (needs the program) and 10.

## The general questions

- **Opening question** carries to lesson ten; weakest in 44.5 (windows) and 44.10.
- **First place where I could only believe:** p. 22-23, πh²/6. Next: equation 44.10 (p. 25), equation 44.12 (p. 28), «۳۵ درصد» for the best pair of weights (p. 31).
- **Figures before words:** figure 44.7 follows its text and uses wrong labels (S2); figure 44.10 comes after three formulas (S9). The others are well placed.
- **Numbers hide the idea:** p. 23 «مسیرهای دیگر» (1.51, 1.2, 4.8, 2.3 in three lines); p. 27, table 44.6, where two rows would show the idea.
- **Too dense:** p. 17, 25, 27. **Too short:** the reason for equation 44.12.
- **Where I would have stopped:** p. 17, at the Kaiser formula; second danger p. 25.

## Ten changes that help most

1. Correct the cause of πh²/6 (S1). 2. $k_{max}$ in place of rows in figure 44.7 and its text (S2). 3. Opening question: which ratio is right (S4). 4. Explain 303 (S7). 5. Maryam missed both shifts (S3). 6. Show the triangle kernel for a sample on the grid (S5). 7. Figure 44.10 before its formulas, with one value (S9). 8. Shorten the windows (S13). 9. One plain sentence for the streak-free radius (S8). 10. Weight note in `exact_sum` (S12).

## Not checked

Table values that need the companion program; the sources and library versions; references to other chapters (they print as `?@sec-…`). My only calculation by program is the one in S1; the rest is by hand.
