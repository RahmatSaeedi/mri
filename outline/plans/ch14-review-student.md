# Chapter 14, student review

**Counts: WRONG 2, MISLEADING 3, UNCLEAR 11, WISH 4.**
Page = printed number (image number minus 1). "Computed" = my own short script or hand calculation, not the companion.

## Findings

**W1 (WRONG)** p. 38, answer 3 of «زاویه‌های کوچک» (question on p. 13).
Now: «فاصله تکرار باید از ۱۰۰ میلی‌متر بیشتر باشد؛ پس فاصله پالس‌ها کمتر از 0.1 × 23.49/100 = 0.023 میلی‌ثانیه است.»
Problem: the slice of table 14.1 is at z = 0 and the tube runs from −50 to +50 mm. The copy leaves the tube when it is 50 mm away, not 100. I answered 0.047 ms and was marked wrong.
How I know: 0.1 × 23.49/50 = 0.047 ms. For the whole copy, not only its centre: the first zero is at one third of the repeat distance D, so the copy starts at 2D/3; 2D/3 > 50 gives D > 75 mm, 0.031 ms. The 100 mm is needed only if the slice may lie anywhere in the tube, which the question does not say.
Corrected: «۳) برش در z = 0 است و لوله در ۵۰ میلی‌متری آن تمام می‌شود. مرکز تکرار وقتی بیرون می‌رود که فاصله پالس‌ها کمتر از 0.1 × 23.49/50 = 0.047 میلی‌ثانیه باشد. برای بیرون رفتن همه تکرار، نه فقط مرکز آن، فاصله تکرار باید ۷۵ میلی‌متر شود: 0.031 میلی‌ثانیه.»

**W2 (WRONG)** p. 33, opening of the supplementary lesson.
Now: «B1 نزدیک آن سه برابر B1 در عمق است. پالسی که در عمق ۱۸۰ درجه می‌دهد، نزدیک سطح ۵۴۰ درجه می‌دهد. آیا پالسی هست که در هر دو جا وارونگی کامل بدهد؟»
Problem: 540 = 360 + 180. In resonance the ordinary pulse already inverts completely in both places, so the example answers its own question with "yes, this one".
Corrected (factor two): «B1 نزدیک آن دو برابر B1 در عمق است. پالسی که در عمق ۱۸۰ درجه می‌دهد، نزدیک سطح ۳۶۰ درجه می‌دهد و مغناطش را به جای نخست برمی‌گرداند. آیا پالسی هست که در هر دو جا وارونگی کامل بدهد؟»

**M1 (MISLEADING)** p. 16, «دو علت آزمایش آغاز فصل»; also the summary on p. 37.
Now: «هادی گرادیان بازفازساز نداشت. در لوله کامل، پیکان‌ها در عرض برش یکدیگر را حذف کردند. توپی این حذف را ناقص کرد؛ پس لوله توپی‌دار سیگنال بیشتری داشت: 0.94 در برابر 0.83.»
Problem: this is the puzzle of the chapter and I can only believe the answer. "Incomplete cancellation" does not say why the rest is larger. The numbers also need the falling ramp of the gradient, which is not mentioned.
How I know (computed, rectangular pulse, 294 µs, 10 mT/m):

| signal, mm of water | full tube | outside the plug | the 10 mm in the middle |
|---|---|---|---|
| after the falling ramp (1.67 mT ms/m) | 0.83 | 0.94 | 1.77, opposite direction |
| at the end of the pulse, no ramp | 2.97 | 0.60 | 3.57, opposite direction |

Without the ramp the order is the other way round. A reader who repeats it with `bloch` and stops at the end of the pulse finds that the tube with the plug has LESS signal.
Corrected: «هادی گرادیان بازفازساز نداشت. فاز در نیمه دوم پالس و در بخش پایین‌رونده گرادیان (1.67 میلی‌تسلا بر متر ضرب در میلی‌ثانیه) تغییر کرد. در پایان، جمع پیکان‌های ۱۰ میلی‌متر میانی 1.77 است و جمع پیکان‌های آب دو سوی آن 0.94، در جهت مخالف. لوله کامل تفاضل این دو را می‌دهد: 1.77 − 0.94 = 0.83. توپی پیکان‌های میانی را برمی‌دارد و 0.94 می‌ماند، که بیشتر است.»
A small figure with these two opposite arrows would settle it.

**M2 (MISLEADING)** pp. 33, 37, 41: «از این معیار می‌گذرند».
Now, p. 33: «پالس‌های ۱۸۰ درجه با گرادیان ثابت از این معیار می‌گذرند.»
Problem: «از معیار گذشتن» also means "to pass the test". I first read that the 180° pulses are acceptable, the opposite of what table 14.10 says. It is a heat limit, so the sentence must have one reading only.
Corrected, p. 33: «با پالس‌های ۱۸۰ درجه و گرادیان ثابت، B1,rms به 3.58 میکروتسلا می‌رسد که بیشتر از معیار است؛ این پالس‌ها پذیرفتنی نیستند.»
P. 37: «در طرح بالینی، گرمای پالس‌های بازکانونی ۱۸۰ درجه بیشتر از معیار است.»
P. 41: «انرژی VERSE می‌تواند کمتر از این حد باشد، چون گرادیان آن ثابت نیست.»

**M3 (MISLEADING)** pp. 34–35, condition 14.20 and table 14.11.
Now: «شرط وارونگی در مرکز باند» and «آستانه 11.7 میکروتسلاست»; the table under it shows −0.97 at 8 µT and −1.00 at 10 µT.
Problem: inversion is practically complete well below the "threshold". I took the formula or the table for wrong.
How I know: the exact answer at the centre of the band gives −0.78, −0.970, −0.999, −1.000 for 6, 8, 10 and 11.7 µT. It agrees with the table, and nothing abrupt happens at 11.7.
Corrected, after table 14.11: «این شرط مرزی تیز نیست: در ۸ میکروتسلا نیز وارونگی ۹۷ درصد است. معادله 14.20 مقداری را می‌دهد که از آن به بعد نتیجه، با هر دامنه‌ای، عملاً کامل است.»

**U1 (UNCLEAR)** p. 21, equation 14.12: **the first place where I could only believe.**
Now: «پس از دو پالس داریم: A(w) = …, B(w) = …». No line says where they come from, nor that A and B are the a and b of 14.11 apart from a common phase. The rule is on p. 40 and is not announced here.
Corrected, before 14.12: «پس از پالس نخست، a = c و b = is است. چرخش میان دو پالس b را در w ضرب می‌کند (عامل فاز مشترک را کنار گذاشته‌ایم). پالس دوم این دو را ترکیب می‌کند: a تازه برابر c·a − s·(b/i)·w و b تازه برابر is·a + c·b·w است. A و B همین a و b تازه‌اند. قاعده کلی در بخش 14.17 است.»

**U2 (UNCLEAR)** p. 21, «نسبت ضریب‌های ثابت B و A فقط به آخرین پالس بستگی دارد … tan 22.5°».
Problem: both pulses are 45°, so the example cannot show WHICH pulse was read. This is the whole trick of SLR.
How I know: with 60° and then 30°, A0 = 0.837, |B0| = 0.224, ratio 0.268 = tan 15°, the half angle of the last pulse.
Corrected, to add: «با دو پالس نابرابر، نخست ۶۰ و سپس ۳۰ درجه، ضریب‌های ثابت 0.837 و 0.224 می‌شوند و نسبت آن‌ها 0.268 = tan 15° است: نیم‌زاویه پالس آخر، نه پالس نخست.»

**U3 (UNCLEAR)** p. 14, why half the area.
Now: «تقریباً می‌توان گفت همه مغناطش عرضی در لحظه tp/2 ساخته می‌شود.»
Problem: a claim about a pulse that clearly lasts 1.88 ms. The arrows of lesson 14.3 give the reason, and it is not used.
Corrected: «دو بازه را در نظر بگیرید که به یک اندازه پیش و پس از میانه پالس‌اند. دامنه آن‌ها برابر است. پیکان یکی به همان اندازه از پیکان میانه جلوتر است که دیگری عقب‌تر؛ پس جمع آن دو در راستای پیکان میانه است. این برای هر جفت درست است. پس فاز کل، در زاویه کوچک، همان فاز پیکانی است که در tp/2 ساخته شده است.»

**U4 (UNCLEAR)** p. 31, why 120° is enough.
Now: «پالس‌های بعدی بخشی از آن را بازمی‌گردانند … 0.75، 0.94 و سپس نزدیک 0.87».
Problem: how can the second echo be larger than the first? The idea is right but only stated.
How I know: my own echo-train calculation gives 0.750, 0.938, 0.844, 0.855, 0.885 … 0.865. The second is 0.75² + sin²120°/2 = 0.5625 + 0.375.
Corrected, to add: «برای نمونه، اکوی دوم از دو سهم ساخته می‌شود. سهم نخست دو بار بازکانونی شده است: 0.75² = 0.56. سهم دوم را پالس نخست در راستای z نگه داشته و پالس دوم به صفحه عرضی برگردانده است: 0.38. جمع آن‌ها 0.94 است.»

**U5 (UNCLEAR)** pp. 17–18, η = 0.253 and «دامنه را پهنای باند تعیین می‌کند».
Problem: η falls from the sky, and why the amplitude does not depend on TBW stays a table result.
How I know: the area of a sinc is about Bmax/BW, so Bmax ≈ ᾱ·BW/γ̄ = 0.25 × 2129/42.577×10⁶ = 12.5 µT (table: 12.3 and 12.5).
Corrected, after 14.10: «عدد 0.253 تصادفی نیست: سطح زیر سینک تقریباً Bmax/BW است، پس η ≈ 1/TBW و Bmax ≈ 0.25 BW/γ̄ = 12.5 میکروتسلا. مدت پالس در این رابطه نیست.»

**U6 (UNCLEAR)** p. 29, what the SAR limit protects.
Problem: 0.21 K in 6 minutes beside a limit of 0.7: is 2 W/kg then far too strict? «بخشی از بدن ۲ تا ۱۰» and «کنترل‌شده سطح یک» are not explained at all.
How I know: 2 × 1200/3500 = 0.69 K after 20 minutes without cooling.
Corrected, after the calculation: «اگر بدن خنک نمی‌شد، پس از ۲۰ دقیقه این افزایش به 0.69 درجه می‌رسید، نزدیک حد ۰٫۷ درجه. جریان خون و پوست بخشی از گرما را بیرون می‌برند. پس حد SAR از بالا رفتن دمای بدن جلوگیری می‌کند.» Add one line each for the two table terms (the expert should give the wording from the source).

**U7 (UNCLEAR)** p. 18, «دو برابر کردن TBW … پهنای لبه را نصف … می‌کند».
Problem: the table gives 3.31 → 1.98 (0.60) for TBW 2 → 4 and 1.98 → 0.97 (0.49) for 4 → 8.
Corrected: «دو برابر کردن TBW با پهنای باند ثابت، پهنای لبه را تقریباً نصف (از ۲ به ۴ کمتر: 0.6 برابر) و مدت پالس را دو برابر می‌کند.»

**U8 (UNCLEAR)** p. 18, «پس TBW = 4 را نگه می‌داریم».
Problem: two times are given, not what they cost, so the decision does not follow for me.
How I know: exp(−2.7/7.1) = 0.68, exp(−4.6/7.1) = 0.52.
Corrected, to add: «در این زمان‌ها ۶۸ و ۵۲ درصد سیگنال می‌ماند. لبه تیزتر با TBW = 8 حدود یک‌چهارم سیگنال را می‌گیرد.»

**U9 (UNCLEAR)** p. 19, Hadi doubles the amplitude «تا به 24.7 میکروتسلا برسد».
Problem: two pages earlier the bench transmitter's limit was 20 µT. I stopped to look for my mistake.
Corrected, to add: «این دامنه از حد ۲۰ میکروتسلای فرستنده بیشتر است؛ فعلاً در شبیه‌سازی فقط شکل برش را می‌سنجیم.»

**U10 (UNCLEAR)** p. 40, recurrence 14.21: «A1 = c1 و B1 = s1».
Problem: B1 has been the RF field for forty pages; here it is the first polynomial.
Corrected: name the polynomials A⁽ʲ⁾ and B⁽ʲ⁾ here, and write «با A⁽¹⁾ = c₁ و B⁽¹⁾ = s₁ (چندجمله‌ای شماره ۱، نه میدان B1)».

**U11 (UNCLEAR)** p. 23, equation 14.13.
Problem: given without origin or a test; I can only believe the two terms.
Corrected, to add: «وارسی: بدون پالس a = 1 و b = 0 است و M تغییر نمی‌کند. با ۱۸۰ درجه a = 0 و |b| = 1 است و فقط M* می‌ماند: فاز قرینه شده است.»

**S1 (WISH)** p. 33, the final answer. It is two dense paragraphs. The question asks the same things of two machines; a table (90° pulse, duration, amplitude, gradient, rephasing area, refocusing pulse, what sets the limit) would let me compare. The rephasing area of the clinical 90° pulse is missing: by 14.7, −(9.4 × 1 + 9.4²/400) = −9.6 mT ms/m. The clinical slice thickness obtained is not printed either.

**S2 (WISH)** p. 12, figure 14.4. Say which arrow is which: «آخرین پیکان عمودی است؛ پیکان‌های قدیمی‌تر بیشتر چرخیده‌اند.» Without this the step to "remaining area" in 14.4 comes one paragraph late.

**S3 (WISH)** p. 17, figure 14.6. The legend «4، پنجره هن» does not say that 4 is TBW. Add to the caption: «عدد کنار هر منحنی TBW آن است.»

**S4 (WISH)** p. 8, «فرستنده همه جعبه را در بر گرفته است». No box has appeared in this chapter. → «فرستنده هر دو لوله را در بر گرفته است». Also say on p. 9 that 10 mT/m is the maximum of the bench machine; p. 18 and exercise 1 depend on it.

## My guesses and self-tests, before the answers

- Guess p. 14 (signal without rephasing): "under 5 %", right. Guess p. 19 (width at 180°): "narrower", right, but from non-linearity in general, not from sin²(α/2). Guess p. 31 (VERSE): "less energy", right.
- Why the plug gives more (p. 7): I answered "phase differs across the slice, so parts cancel". Right direction, but I could not get "more" until I calculated it (M1).
- Self-tests: all agree with the printed answers except 14.3 no. 3 (W1).
- «گام شما»: 2722 and 4522 ms, agree. Exercises 1–8 and 10 by hand, 9 at the centre only: agree.

## The story in six sentences

A short pulse with a gradient gives almost no signal, and the tube with a plug gives more than the full one. A gradient turns place into frequency, so the band of the pulse sets the thickness and the carrier sets the place. For small angles the slice is the sum of small arrows, a Fourier transform; a reversed gradient of about half the area aligns them. For large angles the sum fails, and two polynomials replace it. Fat, temperature and neighbouring slices move or damage the slice, and the energy of the pulses heats the body. A 90° SLR pulse solves the bench case; in the clinical design 120° VERSE pulses stay below the heat criterion.

The opening question carries me to the last main lesson. The one weak link is the plug itself: its explanation (p. 16) is shorter than its puzzle.

## Lesson by lesson

| Lesson | Idea as I understood it | First stop | New use, or repeat? |
|---|---|---|---|
| 14.2 slice selection | band / slope = thickness | none | new: exercises 1 and 7 |
| 14.3 arrows | slice = sum of turned arrows | order of arrows in fig. 14.4 | new: exercise 2 |
| 14.4 rephasing | undo the phase made after the centre | "all made at tp/2" | new: exercise 3 |
| 14.5 windowed sinc | TBW buys edge with time | η = 0.253 | new: exercise 10 |
| 14.6 large angles | Mz changes, the sum fails | 24.7 µT | partly |
| 14.7 polynomials | rotations as two polynomials, reversible | 14.12 | two pulses: yes; design steps 2 and 3: only believe |
| 14.8 inversion, refocusing | both go as \|b\|² | 14.13 | new: 120° gives 0.75 |
| 14.9 place errors | wrong frequency = wrong place | none | new: exercise 6 |
| 14.10 heat | energy ~ α²/tp | the limit table | new: scaling; the limit itself: believe |
| 14.11 final pulse | three ways to save energy | 0.75, 0.94, 0.87 | new: slices against TR |
| 14.12 hyperbolic secant | sweep the frequency, amplitude stops mattering | 540° | repeat only; 14.20 is believed |

**The two polynomials.** I can write A and B for two pulses, find Mz at any place, and read the last pulse back. I only believe that a good B can be found (filter design), that the phase of A gives least energy, and everything about ready programs.

**Derivation lines I could not get from the one before:** 14.12; 14.13; 14.20 from the "exact answer"; section 14.17, part 3, step 2 (Jensen's inequality and "no root inside the circle" are named, not explained).

**Figures before words:** good in general. Exception: p. 28 discusses «منحنی بالای شکل» before figure 14.11 on p. 29.

**Numbers hide the idea:** p. 32, the four fat intervals in one sentence; a two-bar drawing would do it. P. 27, table 14.8, needs its conclusion first.

**Too dense:** p. 22, second half (program inputs, two phase types and optimal control in two paragraphs); p. 27, multiband. **Too thin:** the plug explanation, the limit table.

**Where I would have stopped reading:** p. 21, at 14.12. VERSE, in contrast, is clear: the halving example on p. 31 is the best explanation in the chapter.

## The ten changes that help most

1. M1: plug explained with 1.77 − 0.94 = 0.83, and the ramp named. 2. W1. 3. W2. 4. M2. 5. U1 with U2. 6. U3. 7. U4. 8. M3. 9. U6. 10. U5.

## Not checked

- Sources and citations; the SAR limits; the Yao, Parsa and Hennig numbers.
- The SLR and VERSE pulse numbers, and tables 14.2, 14.3, 14.7 and 14.8: read, not recalculated (I only checked that rms values and scalings agree with the printed energies).
- The program in 14.19: read quickly, not run.
- References to other chapters print as `?@sec-…`; I did not check that those chapters hold what is claimed.
