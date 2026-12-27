# Chapter 13, student review

Read once from the page images p-p08 to p-p41 (printed pages 7 to 40). Page numbers below are printed numbers.

**Counts: WRONG 2, MISLEADING 6, UNCLEAR 12, WISH 5.**

## 1. The story in six sentences

1. Zohreh hides two tubes; Hadi reads along x and along y, and two arrangements give the same two readings.
2. The coil gives one number per moment, a sum with no label of place, so the label must be put in before the sum.
3. A gradient does this by turning each point in proportion to its position; k counts the turns per metre, and the signal is the Fourier transform of the object at k.
4. One readout gives one line of k-space; one point off the two axes separates the arrangements, and a whole grid is needed for an unknown box.
5. Less data, symmetry and faster readout each save something and each cost something (detail, phase risk and noise, noise).
6. The way through the whole plane takes 53 to 117 ms and the signal lasts 7 ms, so the box needs 64 excitations, one line each.

Breaks: (a) p. 20, Zohreh confirms arrangement 2 although no measured value was given (M1). (b) From "we have the data" to "we have an image" there is no step (U1). (c) p. 22 asks about 16 lines, the experiment drops both directions (U7). (d) p. 33 calls the clinical path "similar" (W2).

## 2. Lessons

| Lesson | The idea as I understood it | Opening question answered? | First stop | Something new? |
|---|---|---|---|---|
| 13.2 Voltage | The coil adds all transverse magnetisation, weighted by sensitivity | yes | p. 9, "slow part": believed, then found in 13.16 | yes, self-test 3 |
| 13.3 Gradient, k | k is turns per metre, the signed area under the gradient | yes | p. 10, the guess has no gradient strength | yes, all three |
| 13.4 Signal equation | Signal = Fourier transform of the object at k(t), if decay and field error are small | yes | p. 13, "this is the Fourier transform": **first place I could only believe** what it means for a picture | repeat only |
| 13.5 Motion | Gradient is velocity; 180° sends k to −k; echo is the passage through 0 | yes | p. 15, why does an excitation bring us to the origin? | yes |
| 13.6 Readout | Step gives field of view, range gives pixel, G·Δt gives the step | yes | p. 18, why 50 µs? | **yes, I can design one** |
| 13.7 Second direction | One line per excitation; Gy selects the line | half | p. 21, why do 64 separate excitations reveal y? | partly |
| 13.8 Centre, edges | Centre: large areas; edges: borders and small things | yes | p. 22, "97% of the energy" | yes |
| 13.9 Symmetry | Real object: half of k-space gives the other half; phase breaks it | yes | p. 24, numbers of the table | yes |
| 13.10 Bandwidth | Slow readout: less noise, more displacement | yes | none; the clearest lesson | yes |
| 13.11 Path | Path length over speed against T2* | yes | p. 29, turn time; fat 15 pixels | yes, exercise 9 |

## 3. My answers before reading the printed ones

- Guess p. 10: "something between, I am not told how strong the gradient is". Printed: 2, sign changed. I could not do it (U2).
- Guess p. 16: positive. Right. Guess p. 22: small details. Right. Guess p. 26: noise better, displacement worse. Right.
- Self-tests: all as printed, except 13.6 no. 3 (I also said "more noise per pixel", which the answer omits) and 13.11 no. 3 (I said "just", as printed).
- My step in example 13.2: 18.35 µs, 1.17 ms, 54.5 kHz. Right.
- Example 13.3: I got 25.9 mT/m and 0.518 ms, but only after finding for myself that the turn takes 2G/S.
- Exercises 1, 2, 3, 5, 7, 8, 9: my numbers agree with the printed ones.

**Can I say it in my own words?** k: how many turns the phase makes per metre of the object. A point of k-space: one complex number, the sum over the *whole* object after the arrows were wound by that k. Why the data are not an image: because every point holds a sum over all places. **I had to build this last sentence myself; the chapter never says it.**

Signs: the clockwise rotation, the minus in the phase and k → −k were consistent everywhere I checked (tables 13.1, 13.4, 13.6, figures 13.4, 13.6, 13.8, 13.9). The only gap is M5.

## 4. Findings

### WRONG

**W1 (WRONG)** p. 30, caption of figure 13.14. Now: «در شکل اول و سوم، هر پیکان یک برانگیزش است.» Problem: a Persian reader counts from the right. The first is then the spiral and the third is the back-and-forth path, exactly the two for which the sentence is false. Corrected: «در مسیرهای سطر به سطر و شعاعی، هر پیکان یک برانگیزش است. مسیرهای رفت‌وبرگشتی و مارپیچی را می‌توان با یک یا چند برانگیزش پیمود.»

**W2 (WRONG)** p. 33. Now: «در دستگاه بالینی، راه مشابه ۳۳ میلی‌ثانیه است و یک برانگیزش کافی است.» Problem: the path is not similar. It is 64 × 286 = 18 300 against 32 000 turns per metre, because the clinical pixel is 3.5 mm and not 2 mm. The reader credits the gradients alone. With 500 turns per metre per line the same clinical gradients need 64 × 0.39 + 63 × 0.3 = 44 ms, just under 46 ms. Corrected: «در دستگاه بالینی، ۶۴ سطر با پیکسل درشت‌تر ۳٫۵ میلی‌متری ۳۳ میلی‌ثانیه می‌برد و یک برانگیزش کافی است.» On p. 29 add after «پس یک برانگیزش کافی است»: «دو چیز کمک کرده است: گرادیان قوی‌تر و پیکسل درشت‌تر. با پیکسل ۲ میلی‌متری، همین ۶۴ سطر حدود ۴۴ میلی‌ثانیه می‌برد.»

### MISLEADING

**M1** p. 20. Now: «علامت سیگنال پاسخ را می‌دهد … زهره اکنون می‌گوید: چینش ۲.» Problem: the table gives the *expected* signal of both arrangements. Nobody says what was measured, so the solution of the opening puzzle is announced, not found. Corrected, before «زهره اکنون می‌گوید»: «هادی همین نقطه را در جعبه زهره می‌خواند و سیگنال مثبت است. پس لوله‌ها چینش ۲ را دارند. زهره در جعبه را باز می‌کند و تأیید می‌کند.» Then: «یک عدد کافی بود، چون …».

**M2** p. 11. Now: «بسامد هر لوله ثابت مانده است. آنچه تغییر کرده **فاز** است». Problem: one page earlier the frequency was raised by 852 Hz. Corrected: «پس از خاموش شدن گرادیان، بسامد هر دو لوله دوباره همان بسامد مرجع است. آنچه از گرادیان به جا مانده **فاز** است: هر نقطه به اندازه‌ای متناسب با مکان خود چرخیده است».

**M3** p. 9 against p. 37. Now: «سهم واهلش هزار بار کوچک‌تر است.» Problem: p. 37 gives 10⁻² for the gradient, 10⁻⁵ for the field error and 5×10⁻⁷ for relaxation. A thousand times belongs to the field error; relaxation is 20 000 times smaller. Corrected: «سهم خطای میدان هزار بار و سهم واهلش بیست هزار بار کوچک‌تر است.»

**M4** p. 31. Now: «پیمودن راه لازم دست‌کم ۵۳ میلی‌ثانیه می‌برد». Problem: p. 29 says symmetry halves this time, and p. 31 says the spiral is shorter. So 53 is not the least. Corrected: «با گرادیان‌های رومیزی، پیمودن همه سطرها حتی با هر دو گرادیان در تمام توان ۵۳ میلی‌ثانیه می‌برد. با نصف داده‌ها نیز حدود ۲۷ میلی‌ثانیه لازم است، در حالی که سیگنال حدود ۷ میلی‌ثانیه دوام دارد».

**M5** p. 19. Now: «هر x بسامد ثابت γ̄Gₓx دارد. پس طیف سیگنال همان توزیع جسم در راستای x است.» Problem: by equation 13.6 the point at +x turns as e^(−i2π…), so with the transform of chapter 4 the tube at +20 appears at the *negative* frequency. I tried it and got a mirrored picture. Corrected, add: «چون چرخش ساعتگرد است، نقطه x مثبت در s(t) بسامد منفی دارد. تبدیل وارون، با علامت مثبت در نما، آن را در جای درست خود می‌گذارد.»

**M6** p. 25, figure 13.11 and «۳۳ سطر را گرفتیم». Problem: the figure shades 4 of 8 rows and says the lower four are calculated, but the lowest row (−4) has no mirror row in the grid. That is presumably why the text takes 33 and not 32, and nobody says so. Corrected, in the text: «چرا ۳۳ و نه ۳۲؟ سطر صفر قرینه خودش است و سطر ‎−32‎ در شبکه قرینه‌ای ندارد؛ پس هر دو را باید اندازه گرفت.» In the figure, mark the lowest row as measured too. (I cannot see which 33 rows the program took; check.)

### UNCLEAR

**U1 (the most important)** p. 13, after «گیرنده … می‌خواند», and p. 21. Problem: the chapter never says that the data are not an image, never writes the step from data to image, and never shows k-space data as a picture. On p. 22 «سه تصویر ساخته‌ایم» arrives without a how. This is the hardest picture of the chapter and it is missing. Text for the end of «سطر به سطر» on p. 21:

«**داده‌ها تصویر نیستند.** نقطه‌ای از فضای k به نقطه‌ای از جسم مربوط نیست. عدد هر نقطه، جمع همه جسم است، پس از آنکه گرادیان‌ها فاز را به اندازه همان k در جسم پیچانده‌اند. برعکس آن هم درست است: هر نقطه از جسم در همه داده‌ها سهم دارد. برای رسیدن به تصویر، تبدیل فوریه وارون (?@sec-ch04) همه داده‌ها را با هم به کار می‌برد:
ρ(x,y) ≈ Δkₓ Δk_y Σ s(kₓ,k_y) e^{+i2π(kₓx+k_y y)}.
هر داده در این جمع یک نقش نواری در سراسر تصویر می‌سازد، و تصویر جمع این نوارهاست.»

Figure: at the left the magnitude of the 64 × 64 data of the phantom (bright centre, rings), at the right its image, an arrow «تبدیل فوریه وارون» between them. Figure 13.10 could get a second row with the used part of k-space above each image.

**U2** p. 10, guess box. Now: «گرادیان را ۰٫۵۸۷ میلی‌ثانیه روشن و سپس خاموش می‌کنیم.» Problem: the strength is given only after the box, so no guess is possible. Corrected: «گرادیانی به اندازه ۱ میلی‌تسلا بر متر را ۰٫۵۸۷ میلی‌ثانیه روشن و سپس خاموش می‌کنیم.»

**U3** p. 21, phase encoding is too thin. Problem: I can repeat "one step per excitation" but not why the values from 64 separate excitations tell y. Corrected, before «قاعده طراحی همان است»: «یک ستون از داده‌ها را ببینید. از هر برانگیزش تا برانگیزش بعد، k_y به اندازه ۷٫۸۱ دور بر متر بیشتر می‌شود. پس فاز لوله‌ای در y = 20 میلی‌متر هر بار ۰٫۱۶ دور عقب‌تر و فاز لوله‌ای در y = −20 همین اندازه جلوتر می‌رود. در راستای x همین تغییر فاز از یک نمونه تا نمونه بعد رخ می‌داد. پس تبدیل فوریه با ۶۴ عدد این ستون همان کاری را می‌کند که با ۶۴ نمونه یک خوانش کرد؛ فقط نمونه‌ها در برانگیزش‌های جدا گرفته شده‌اند.»

**U4** p. 15. Now: «هر برانگیزش شما را به مبدأ برمی‌گرداند.» Problem: no reason, and the whole chapter uses it. Corrected, add: «چون درست پس از برانگیزش، بردارهای همه نقطه‌ها هم‌فازند و هنوز گرادیانی آن‌ها را نچرخانده است؛ این همان k = 0 است.»

**U5** p. 29. Now: «خطای بسامد ۲۵ هرتز در راستای y حدود یک پیکسل و چربی حدود ۱۵ پیکسل جابه‌جا می‌شود.» Problem: two results without a calculation, and self-test 2 depends on them. Corrected: «۶۴ نمونه پیاپی k_y در ۶۴ × ۰٫۵۲ = ۳۳ میلی‌ثانیه گرفته می‌شوند. پس هر پیکسل در راستای y فقط ۱/۰٫۰۳۳ = ۳۰ هرتز پهنا دارد، در حالی که در راستای خوانش صدها هرتز داشت. خطای ۲۵ هرتز حدود یک پیکسل و چربی با ۴۳۴ هرتز حدود ۱۵ پیکسل جابه‌جا می‌شود.»

**U6** p. 29. Now: «با نرخ تغییر ۳۰ تسلا بر متر در ثانیه، هر چرخش ۰٫۶۷ میلی‌ثانیه و همه راه ۱۱۷ میلی‌ثانیه است.» Problem: I could not get either number at reading speed. Corrected: «در هر چرخش، گرادیان از ‎+10‎ به ‎−10‎ می‌رود، یعنی ۲۰ میلی‌تسلا بر متر تغییر می‌کند. با نرخ تغییر ۳۰ تسلا بر متر در ثانیه این کار ۲۰/۳۰ = ۰٫۶۷ میلی‌ثانیه طول می‌کشد. میان ۶۴ سطر ۶۳ چرخش هست، روی هم ۴۲ میلی‌ثانیه. همه راه ۷۵ + ۴۲ = ۱۱۷ میلی‌ثانیه است.»

**U7** p. 22. The lesson asks about «۱۶ سطر وسط» (one direction), the guess and the figure use the 16 × 16 square (both). The 6% then does not fit the 16 s. Corrected, at the start of the experiment: «سطرهای کمتر فقط راستای y را تار می‌کنند. برای آنکه اثر را در هر دو راستا یکسان ببینیم، در این آزمایش kₓ را هم به همان اندازه کوتاه می‌کنیم.»

**U8** p. 24, table 13.6. The numbers fall from the sky. Corrected, before the table: «لوله نخست در k = 12.5 یک ربع دور ساعتگرد می‌چرخد و سهمش ‎−i‎ است. لوله دوم یک هشتم دور پادساعتگرد می‌چرخد و سهمش ‎1.41 + 1.41i‎ است. جمع آن‌ها ‎1.41 + 0.41i‎ است.»

**U9** p. 17, two echoes in four short sentences. Too short, and figure 13.6 shows only kₓ. Add a third row to the figure, the phase of Δf over time: without the pulse it only grows; with the pulse it jumps to its opposite and returns to zero. Text: «فاز ناشی از Δf با گذشت زمان زیاد می‌شود، چه گرادیان روشن باشد چه نباشد. پالس ۱۸۰ درجه این فاز را قرینه می‌کند و پس از زمانی برابر، فاز به صفر می‌رسد.»

**U10** p. 18. Now: «هادی Δt = 50 میکروثانیه برمی‌دارد». Problem: this is the one free choice of the design, and no reason is given until p. 26. Corrected, add: «معیار فعلی او ساده است: خوانش باید از T₂* = 7.1 میلی‌ثانیه کوتاه‌تر بماند. معیارهای دیگر، نوفه و جابه‌جایی، در بخش 13.10 می‌آیند.»

**U11** Used before they are explained: k on the axis of figure 13.4 (p. 11, defined on p. 12); k_max (p. 15, never defined in words); readout 3.67 mT/m and 3.2 ms (p. 14, designed on p. 18); «انرژی داده‌ها» (p. 22). Corrected: label the rows of figure 13.4 with the times 0, 0.294 and 0.587 ms and give k in the text after the definition; p. 15: «تا به لبه داده‌ها، ‎−k_max‎، برسیم»; p. 14: «در خوانشی که در بخش 13.6 طراحی می‌کنیم»; p. 22: «۹۷ درصد انرژی داده‌ها، یعنی جمع مربع اندازه آن‌ها».

**U12** p. 27, figure 13.12. The caption does not say where the point really is, so I first read 1.28 mm as its position. Corrected, add: «نقطه در واقع در x = 0 است.»

### WISH

**S1** p. 28, before «آیا به همه صفحه می‌رسیم؟»: a guess box. The last main question is worked out in front of me although I can do it. Text: «راه همه سطرها ۶۴ × ۵۰۰ دور بر متر و بیشترین سرعت ۴۲۶ دور بر متر در میلی‌ثانیه است. پیش از ادامه حساب کنید: پیمودن این راه چند برابر دوام سیگنال طول می‌کشد؟»

**S2** p. 33, example 13.3 stands among «مثال‌های حل‌شده» but only the plan and the answer are printed. Add: «T = W/(γ̄G) + 2G/S. مشتق را صفر بگذارید: G = √(WS/2γ̄).»

**S3** p. 31, the angle 111.25° is a number without an idea. Add: «این زاویه از نسبت طلایی می‌آید: ۱۸۰ درجه تقسیم بر ۱٫۶۱۸.» The radial formula there needs a pointer to section 13.16.

**S4** p. 38: 21 Hz with T2 = 150 ms gives 7.2 ms, not the printed 7.1. Print «۲۱٫۳ هرتز» if that is the value used.

**S5** p. 33, table 13.10: the bar over s(k) touches the row above and looks like an underline of N_y T_R. More row height.

## 5. Derivation lines I could not get from the line before

p. 24 table 13.6 (U8); p. 29 turn time and 117 ms (U6); p. 29 displacement along y (U5); p. 31 formula 13.16 (found in 13.16, no pointer); p. 14 formula 13.7 (found in 13.16, no pointer).

## 6. Too thin, too dense, repeated

- Too thin: from data to image (U1), phase encoding (U3), two echoes (U9), the last lesson from p. 28 to p. 31.
- Too dense: p. 29, about fifteen numbers in three paragraphs; the idea "path over speed against the life of the signal" nearly disappears. p. 14, concomitant field: correct and useful, but it stands between the signal equation and its meaning; I would put it after 13.6.
- Repetition: none that disturbed me.
- Where I would have stopped reading: p. 14, because right after "this is the Fourier transform" come six assumptions and a new field, and not a picture of what was gained. The second place is p. 29.

## 7. The ten changes that help most, in order

1. U1: data are not an image; the inverse transform; a picture of the data.
2. U3: why 64 excitations give y.
3. M1: a measured value closes the puzzle.
4. W1: caption of figure 13.14.
5. U5 and U6: the calculations on p. 29.
6. W2: the clinical path is not similar.
7. U4: why excitation means k = 0.
8. U2: gradient strength in the first guess.
9. M4: 53 ms is not the least.
10. M5: the sign of the frequency.

## 8. Could not check

- The image error of 52%, the 97% energy, the values of table 13.5 and the 10⁻¹³ comparison: they need the programs.
- The three citations and the clinical values (T2* 46 ms, 434 Hz), and whether the earlier chapters say what the references claim; those print as `?@…`.
- Which 33 lines were used (M6).
