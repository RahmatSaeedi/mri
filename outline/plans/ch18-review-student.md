# Chapter 18, review: student

Counts: WRONG 1, MISLEADING 5, UNCLEAR 9, WISH 3. Pages are the printed numbers (image = page + 1).
Read once, p. 7 to 48, without plan, sources or web. Printed numbers that a student can check were checked by hand or with a few lines of Python; apart from W1, all of those agree.

## Findings

**W1 (WRONG)** p. 21, Table 18.2 and the paragraph «با هدف‌های −1، 0، 1 و 2». Now: «سطرهای کامل از −2 تا 3 در ناحیه کالیبراسیون به کار می‌روند … اینجا سطر ۳ را پنهان کرده‌ایم».
Problem: the equation for target 2 needs its neighbours, lines 1 and **3**. Line 3 is «؟» in the table, and it is the line to be predicted. A reader has only three equations for four weights, and the test uses its own answer. The program on p. 45 does the same (`fit` = k −1…2, then the test at k = 3).
How I know: I tried to write the four equations; the fourth needs $d_1(3)=3.5$ and $d_2(3)=0.5$.
Repair: add the column k = −3 with $d_1=1$, $d_2=1$ (this is $M(-4)=0$, $M(-3)=1$; the other columns do not change) and use targets −2, −1, 0, 1. I solved this system: determinant 286, weights exactly (0.25, 0.25, 1, −1). The program needs the same change.
Caption: «داده دو سیم‌پیچ. سطرهای −3 تا 2 ناحیه کالیبراسیون‌اند و کامل ثبت شده‌اند؛ وزن‌ها فقط از آن‌ها به دست می‌آیند. سطر 3 حذف شده است و باید ساخته شود.»
Text: «با هدف‌های −2، −1، 0 و 1 چهار معادله داریم و جواب همان (0.25, 0.25, 1, −1) است. سطر 3 در هیچ‌کدام از این معادله‌ها نیست.»

**M1 (MISLEADING)** p. 12. Now: «پس نسبت سیگنال به نوفه **دست‌کم** به $1/\sqrt2$ می‌رسد.»
Problem: this reads as a floor (it stays at 0.71 or higher). The meaning is the opposite: 0.71 is the best case.
Corrected: «پس نسبت سیگنال به نوفه در **بهترین حالت** $1/\sqrt2$ برابر مقدار پیشین است و می‌تواند از این هم کمتر شود.»

**M2 (MISLEADING)** p. 33, bold: «این حد به آرایه بستگی ندارد.»
Problem: the limit $R\le2.07$ comes from 7.2, and 7.2 is proportional to κ, a property of the array and the place. Table 18.9 shows it: κ = 80 gives 8.9, so $R\le3.2$. Self-test 3 on p. 36 also lets 2×2 pass with κ = 100.
Corrected: «**این حد به ضریب هندسه بستگی ندارد.** فقط κ، وکسل و زمان خوانش آن را جابه‌جا می‌کنند، و در مدل ما رفتن از ۳۲ به ۶۴ حلقه κ مرکز را تغییر نمی‌دهد.»

**M3 (MISLEADING)** p. 30, caption of Fig. 18.13. Now: «هر چه اختلاف لکه با اطراف کمتر … باشد، بخش کمتری از اختلاف بازمی‌گردد.»
Problem: the curves are flat below about 20 percent, and the 6 mm curve even rises slightly from 10 to 5 percent. The threshold used is not named either, so the figure cannot be joined to Table 18.6.
Corrected: «پایین: از لکه کوچک‌تر یا با نمونه‌های کمتر، بخش کمتری از اختلاف بازمی‌گردد. با اختلاف کمتر از حدود ۲۰ درصد این بخش تقریباً ثابت و کم است و با اختلاف بیشتر زیاد می‌شود.» Add the threshold of the pictures and of the curves.

**M4 (MISLEADING)** p. 7, Fig. 18.1. The caption says «با ۶۴ حلقه». Only p. 44 says that the pictures were made with 16 compressed channels, so that g in the middle is 2.1 and not 1.8. This is the picture that carries the opening question.
Add to the caption: «برای محاسبه، ۶۴ کانال به ۱۶ کانال فشرده شده‌اند؛ نوفه وسط تصویر سمت چپ به همین سبب کمی بیشتر از نوفه ۶۴ کانال است.»

**M5 (MISLEADING)** p. 19, Fig. 18.8. The text says the largest eigenvalue shows «نقشه در کجا معتبر است», and the caption says it is near 1 «در سراسر سر». The curve falls to about 0.9 in the centre, exactly the place this chapter worries about. I concluded that the map is less valid there. Nothing says whether that is right.
Repair: one sentence with the cause and the consequence (from the writer; I cannot supply the cause). Caption at least: «… در بیشتر سر نزدیک ۱ است و در مرکز به حدود ۰٫۹ می‌رسد.»

**U1 (UNCLEAR)** p. 9, «دیدیم که فاصله دو برابر میان سطرها، میدان دید را نصف می‌کند». The fold is only recalled, so I could repeat it but not explain it to a friend. One line is enough:
«چرا؟ در سطر $k$، اختلاف فاز دو نقطه با فاصله نصف میدان دید $\pi k$ است. اگر فقط سطرهای زوج ثبت شوند، این اختلاف همیشه مضربی از یک دور کامل است؛ پس هیچ سطری این دو نقطه را از هم فرق نمی‌گذارد و فقط جمع آن‌ها ثبت می‌شود.»

**U2 (UNCLEAR)** p. 9, guess box. Fig. 18.3, just above it, already prints $x_1=4$ and $x_2=2$. There is nothing to guess. In the figure write only $x_1=?$ and $x_2=?$ and the readings 5 and 4; give the check $1\cdot4+0.5\cdot2=5$ after the solution.

**U3 (UNCLEAR)** p. 12, the reason for √R. Hadi's mistake is answered by quoting a rule. The real reason is hidden on p. 42–43, together with the statement that σ of the first lessons is already the noise of the folded image. Add on p. 12:
«هر سطر نوفه‌ای مستقل دارد و تصویر از جمع همه سطرها ساخته می‌شود. با سطرهای کمتر، نوفه‌ها کمتر یکدیگر را خنثی می‌کنند. در دو درس پیش، $\sigma$ نوفه همین تصویر تاخورده بود؛ پس سهم $\sqrt R$ از پیش در آن بود.»

**U4 (UNCLEAR)** p. 19, «این شرط در فضای k … به شرطی جداگانه برای هر پیکسل تبدیل می‌شود». **First place where I could only believe.** The example with P is clear; from the 361 × 288 matrix to one 8 × 8 matrix per pixel there is no step I can take. Add the reason in words:
«شرط برای همه جاهای پنجره یکی است؛ چنین عملی در فضای $k$ یک کانولوشن است، و کانولوشن در تصویر به ضرب در هر نقطه تبدیل می‌شود. پس هر پیکسل ماتریس کوچک خود را دارد: یک سطر و یک ستون برای هر کانال.»

**U5 (UNCLEAR)** p. 31, Table 18.6: thresholds «1σ … 5σ». σ was the noise of one coil reading; here it must be something else, and it is not defined. Say what it is the standard deviation of (wavelet coefficients? of which image?).

**U6 (UNCLEAR)** p. 32–33. The number 7.2, on which the whole decision rests, appears without a calculation, after a dense paragraph with κ = 65, 227, 68–78, 65, 118 and 242. I could not produce 7.2 for another sequence. Put one worked line (κ × signal difference × voxel volume × root of readout time = 7.2, with its numbers) before Table 18.7, and move the derivation of κ = 65 to «داده‌ها».

**U7 (UNCLEAR)** p. 36, Table 18.10, partial Fourier: time 0.63, result 4.3. With the rule of this chapter I get $5.7\sqrt{0.625}=4.5$. Say in one sentence where the rest goes, or correct the number.

**U8 (UNCLEAR)** p. 22, Fig. 18.9. The long arrow from channel 2 starts beside an **empty** circle on the unmeasured line and runs through empty circles. It looks as if channel 2 supplied its own missing line. Start it at the filled purple points above and below.

**U9 (UNCLEAR)** p. 15, Table 18.1: rows «با جابه‌جایی» come two pages before the shift is explained (p. 17). Add to the caption: «معنای «با جابه‌جایی» در شکل 18.7 می‌آید.»

**S1 (WISH)** p. 27, step 1: say that the value subtracted is the measured 10.6, not the true 10: «اثر همین مقدار ۱۰٫۶ را …». Otherwise the 5.5 in step 2 looks odd.

**S2 (WISH)** One table that puts SENSE and GRAPPA side by side (works where; needs what; repeated for what; fails when) at the end of 18.7. The difference is now spread over p. 10, 20, 21 and 23.

**S3 (WISH)** p. 29–30: the guess stands above half an empty page and the figure is alone on the next. Print only.

## The story in six sentences

Leaving out lines saves time only when they decide the number of repetitions. It adds distant points together, and coils that see them differently give enough equations to separate them. The noise grows by √R everywhere and by g where the columns are alike, which is the middle of the head because all loops are far from it. Missing lines can also be filled in k-space, slices can be excited together without √R, and scattered samples can be completed if the picture is sparse. A nonlinear picture can be clean and still have lost a spot, so it needs a known object and an error map. For the scan plan the noise in the centre decides: half the MPRAGE lines with a thicker voxel, a third of the FLAIR lines, both ready at 164 s.

The opening question carried me to 18.11 and is answered there fully. Only contradiction: M2.

## Lessons

| Lesson | Idea as I understood it | First stop | New use possible? |
|---|---|---|---|
| 18.2 | two sums, two unknowns | why it folds (U1) | yes |
| 18.3 | R unknowns, one equation per coil, weighted | none | yes, for small cases |
| 18.4 | g = length over perpendicular part | «دست‌کم» (M1) | yes |
| 18.5 | distance FOV/R decides g | table rows (U9) | yes |
| 18.6 | the ratio of sensitivities is what the data leave unchanged | U4 | only repeat |
| 18.7 | neighbours in all channels give the missing line | W1 | yes after repair |
| 18.8 | slices together: no √R, but short TR, RF power, leakage | none | yes |
| 18.9 | scattered error is low, large values can be picked out | none | partly |
| 18.10 | total error does not see a small spot | σ (U5) | yes |
| 18.11 | first noise in the worst place, then distance | κ (U6) | yes, if the full ratio is given |
| 18.12 | clearance is not proof for each question | none | not needed |

## The special questions

1. Folding: only by quoting Ch 4 (U1). Unfolding: yes.
2. Yes. Fig. 18.4 is the best picture of the chapter; the reason for the middle (p. 16) is clear.
3. The rule yes, the reason only after p. 42 (U3).
4. Yes, but I had to collect it (S2).
5. Yes: no √R and time only where the number of slices sets TR; not gained: FLAIR time, and only 20 percent efficiency, not √3.
6. Yes. Removes: small, low contrast. Invents: steps and square blocks, noise that passes the threshold.
7. Yes, the five tests are usable as a list.

**Two pixels, new numbers:** weights (1, 0.2) and (0.4, 1), readings 4 and 6.2. Determinant 0.92; $x_1=3$, $x_2=5$; cos θ = 0.546, g = 1.19. Done without looking back.
**R for another sequence:** invented full ratio 9 at the centre, criterion 5, 224 mm front to back, 32 loops. Noise allows 3.24, so R = 3; distance 75 mm, g ≈ 1.03; result 5.04, just enough. The six steps on p. 35 are sufficient once the full ratio is known.

## My answers before opening the solutions

- Guesses: $x_1$ larger (already printed, U2); middle point worst, right; front to back better, right; slices together ratio 1, right; error rises by less than a tenth, right; 2×2 fails (3.6), right.
- Self-tests: all agree with p. 41–42. The child's head (18.5, no. 3) I left open, because I did not know whether the array shrinks too; the answer says it does not. Put «با همان آرایه» in the question.
- «گام شما»: 1.21 and 0.14 ms, right. Exercises 1 to 7: all right (4 and 6; 2.13 and 0.33; 88 and 2.9; 1.08 s and 4 times; 55, 40, 80, 97; step below 0.5; (0.4, 0.8) and (0, 1)). Exercises 8 to 10 I saw together with their answers, so they are not tested.

## Density, figures, stopping

- Figures come with or before their words, except the shift (U9). Good order: numbers first, then matrix.
- Numbers hide the idea: κ paragraph p. 33 (worst); «۳۲ یا ۶۴ حلقه؟» p. 16, five percentages in one paragraph.
- Too dense: second half of 18.6. Too short: the fold (U1), the reason for √R (U3).
- I would have stopped at p. 19 (ESPIRiT). A line «در خواندن نخست می‌توان به ۱۸.۷ رفت» would keep the reader; nothing later needs it.

## The ten changes that help most

1. W1 table and equations. 2. M1 «دست‌کم». 3. M2 bold sentence. 4. U1 why it folds. 5. U3 why √R. 6. U6 show how 7.2 arises. 7. U4 bridge or permission to skip. 8. M5 centre of the eigenvalue map. 9. M3 and U5: thresholds named, caption true. 10. U2 remove the answer from Fig. 18.3.

## Not checked

Citations, market table, all simulated values (g maps, errors, κ, eigenvalues), agreement with Chapters 3, 4, 6, 14, 15, 16 and 34 (their references print as «?@»), and the programs beyond reading `tiny()`. The causes behind M5 and U7 are unknown to me.
