# Chapter 17: student review

Read: `_render/accept-ch17/p-p08.png` to `p-p49.png`, in order. Page numbers are the printed ones (7 to 48).
**Counts: WRONG 1, MISLEADING 3, UNCLEAR 9, WISH 4.**

## 1. The story in six sentences

1. One healthy volunteer has three numbers from two 3 T hospitals; they differ by 16, 16 and 20 percent, and the size does not tell the cause.
2. Every number is the answer of a model: a ratio of two images removes what is common and keeps every wrong assumption.
3. T1 from two angles was low because the true angle was 0.90 of the nominal one, partly hidden by residual transverse magnetization; a B1 map and a simulated table bring 709 to 840.
4. The diffusion numbers are both correct, but tissue does not decay as one exponential, so b belongs to the definition; blood flow fell because of coffee.
5. Velocity, BOLD and spectra follow the same pattern but do not touch the three numbers.
6. One changes one condition at a time, compares the change with the repeatability limit, and writes a report another hospital can repeat.

**Does the opening question carry?** Yes from p. 7 to p. 17 and again on pp. 23-25 and 32-33. No on pp. 21-23 and 26-32. The answer on p. 32 is for the same three quantities, and it is good.
**Break:** the lesson that says "change one thing at a time" does not do so for coffee (M1).

## 2. The seven questions, in my own words

1. **Body, machine, definition: understood.** T1 is machine and model: the *same two images*, recomputed with the measured angle and the simulated table, give 840. Diffusion is definition: both hospitals measure both b values and both get 0.70 and 0.59. Flow is body: one machine gives 60 before and 48 after coffee, and hospital B without coffee gives 60. My doubt about the last one is M1.
2. **T1 and the true angle: result understood, reason half believed.** T1 enters only as α²T1, so a wrong α is paid for by a wrong T1, and the left-over f hides in ρ. I can use f², but I could not get eq. 17.6 (U1).
3. **Diffusion coefficient in tissue: half understood.** I can say "slope of ln S against b; the line is bent in tissue, so the slope depends on where I measure". I cannot say from this chapter what the water does that bends the line (U2).
4. **Tensor and crossing fibres: half understood.** It has one ellipsoid, so two equal perpendicular bundles give a circle in their plane and a low FA without damage. Why the *true* curve has its maxima between the bundles was a surprise that nobody explains (U3).
5. **Blood flow from a difference: understood.** Label the arterial water in one image, not in the other; still tissue cancels; the rest is new blood, corrected for the decay of the label. It is under 1 percent, and late arrival looks like low flow.
6. **BOLD: understood from the text, contradicted by the box.** It measures a small change of T2* from deoxygenated blood in step with the task, not neural activity and not a physical unit. The key-idea box forgets that a coloured voxel can be a false positive (M2).
7. **Real change in one patient: mostly.** Larger than 2.77 σw, on the same machine and method. I do not know *which* σw to use when the examinations are a month apart (U4).

## 3. Guesses, self-tests, exercises, before opening the answers

**Limit of this test:** I opened the pages three at a time, so for the guesses of 17.2, 17.3, 17.5, 17.8, 17.9, 17.10 and 17.12 the page with the answer was already open; agreement there proves little. The guesses of 17.4 and 17.6, table 17.4, the self-tests and the exercises were answered before their answers were opened.

| Item | My answer | Printed |
|---|---|---|
| Guess 17.2 | more than true | same |
| Guess 17.3 | less, ln 1.95/ln 2: 3.7 % | same |
| Guess 17.4 | about 20 %, but only because I already knew the square rule; a real student will probably say 10 % | about 20 % (good guess box) |
| Guess 17.5 | equal | same |
| Guess 17.6 | more than half; proved only after solving table 17.4 | same |
| Guess 17.8 | under 1 % | same |
| Guess 17.9 | 100 | same |
| Guess 17.10 | 111/0.042, about 2600 | same |
| Guess 17.12 | no | same |
| Tests with numbers | 58 and 85 ms; 0.59; 1466; 0.65; MD 0.70, no single direction; −30 cm/s; 22; 100; 0.56; 3.6 % is inside the limit; 155 800 | all same |
| Table 17.4, stopped at p. 18 | Dxx 1.088, Dyy 0.662, Dzz 0.350, Dxy 0.368; eigenvalues 1.30, 0.45, 0.35; angle 30° | all same |
| Ex. 17.1 to 17.6 | 7.4 % low; 1.90 and 1.98; 0.92, 0.71, 0.75; 17 per s, 60, 48 (or 80, see U9); 5.9e-4 and 3.1 times; 2.3 % | same |
| Ex. 17.7 | 5.5 % for one measurement is too coarse; four repeats | same |

**New numbers, my own.** I could do: T2 from two echoes; T1 from two angles (table 17.2 to the digit); D from two b values; D and K from two reports; the tensor; velocity with aliasing; flow (0.5 % gives 43); BOLD (−0.5 per s at 40 ms gives 2 %); concentration; the repeatability limit.
I could **not** redo: 809 (U5), 877 and 709 (they need a pulse-train simulation, and the text says so), 814 for MP2RAGE.

## 4. Lesson by lesson

| Lesson | Idea as I understood it | First stop or re-read | New, or repetition? |
|---|---|---|---|
| 17.2 | A ratio cancels common factors, not wrong assumptions | none | New |
| 17.3 | Bad inversion moves the start, not the rate | p. 11, 809 from 559 (U5) | New |
| 17.4 | T1 comes with α² | p. 13, eq. 17.6 (U1) | Rule new, reason repeated |
| 17.5 | b is part of the number | p. 16, K and the 6 (U2) | New |
| 17.6 | Eigenvalues do not depend on head position | p. 20, figure 17.6 (U3) | New |
| 17.7 | First moment turns velocity into phase | p. 22, second paragraph (dense) | Velocity new; motion only repeated |
| 17.8 | Flow from a difference under 1 % | p. 24, f and α change meaning (U6) | New |
| 17.9 | A statistical test on a small blood signal | p. 28, GLM paragraph | Partly |
| 17.10 | Count protons against water | p. 30, displaced cube | Concentration new, rest repeated |
| 17.11 | One changed condition finds the cause | p. 32, coffee (M1) | New |
| 17.12 | A good match is not a true model | none | New |
| 17.13 | One direction of the field loses part of the map | p. 37, numbers of the two spheres | Only repeated |

**First place where I could only believe:** the 814 on p. 12 as a number; as an *idea*, eq. 17.6 on p. 13.

## 5. Findings

**W1 (WRONG)** p. 22, last paragraph. Now: «بیرون از بازه مثبت و منفی VENC، سرعت نمایش‌داده‌شده همیشه به اندازه دو برابر VENC جابه‌جا می‌شود.» Problem: true only up to three times VENC. How I know: with VENC 1.5 m/s, 5 m/s minus 3 is 2, still outside; the image shows −1. Example 17.2 (p. 39) says it correctly («مضربی از ۲۰۰»). Corrected: «بیرون از بازه مثبت و منفی VENC، سرعت نمایش‌داده‌شده به اندازه مضرب صحیحی از دو برابر VENC با سرعت واقعی فرق دارد.»

**M1 (MISLEADING)** p. 32, «جریان خون», and p. 33. Now: «بیمارستان «الف» در یک روز، پیش از قهوه و دو ساعت پس از آن اندازه می‌گیرد: ۶۰ و ۴۸.» Problem: the heading is «هر بار فقط یک چیز را عوض کنید», but coffee *and* two hours changed. Flow could fall with the time of day, lunch or lying still. How I know: the opening itself mentions lunch, and p. 34 lists the hour in the report. Corrected (the volunteer is invented, so the coordinator may add the control): «بیمارستان «الف» در یک روز، پیش از قهوه و دو ساعت پس از آن اندازه می‌گیرد: ۶۰ و ۴۸. در روز دیگری همین دو اندازه‌گیری را در همان ساعت‌ها و بدون قهوه تکرار می‌کند: ۶۰ و ۶۰. پس گذشت دو ساعت علت نیست.» Then the middle box of figure 17.12 needs «با قهوه و بدون قهوه».

**M2 (MISLEADING)** p. 28, key-idea box. Now: «لکه رنگی یعنی تغییر کوچک اکسیژن خون در آن وکسل با برنامه کار هماهنگ بوده و از آستانه‌ای گذشته است.» Problem: just above, 100 voxels pass with no effect at all; for them this sentence is false. Corrected: «لکه رنگی یعنی تغییر سیگنال آن وکسل با برنامه کار هماهنگ بوده و از آستانه آماری گذشته است. علت آن می‌تواند تغییر اکسیژن خون یا فقط نوفه باشد. این لکه فعالیت عصبی را مستقیم نشان نمی‌دهد و عددی با یکای فیزیکی نیست.»

**M3 (MISLEADING)** p. 25, heading «چهار علت برای یک عدد کمتر» and «علت پنجم». Problem: table 17.5 has four rows but three causes; two rows are the same cause (late arrival) with two values. Corrected: heading «سه فرض نادرست و یک عدد کمتر»; later «ولی علت چهارمی هم هست، و این یکی در بدن است.»

**U1 (UNCLEAR)** p. 13, eq. 17.6. Now: «علت را با زاویه کوچک می‌بینیم. در این حالت سیگنال چنین است:». Problem: this is the reason for the whole lesson and it falls from the sky; it is not in section 17.18 either. ρ is also never named. Ready to paste before the equation: «$\rho$ سیگنالی است که با مغناطش کامل و زاویه ۹۰ درجه به دست می‌آمد. برای زاویه کوچک $\sin\alpha\approx\alpha$ و $\cos\alpha\approx 1-\alpha^2/2$ است. چون $T_R\ll T_1$ است، $1-E_1\approx T_R/T_1$ می‌شود. پس مخرج $1-E_1\cos\alpha$ تقریباً برابر $T_R/T_1+\alpha^2/2$ است. صورت و مخرج را بر $T_R/T_1$ تقسیم می‌کنیم:»

**U2 (UNCLEAR)** p. 16, «خط راستی که راست نیست». Problem: one clause («غشاها و محیط‌های گوناگون … خم می‌کنند») carries the main idea, and the word «ظاهری» is used without a meaning. Ready to paste after «خم می‌کنند»: «علت را با دو گروه مولکول ببینید. سیگنال مولکول‌هایی که آزادتر حرکت می‌کنند با $b$ کوچک از میان می‌رود. در $b$ بزرگ، بیشتر سیگنال باقی‌مانده از مولکول‌هایی است که غشاها حرکتشان را محدود کرده‌اند. پس هرچه $b$ بزرگ‌تر باشد، شیب کمتر می‌شود. به همین دلیل عدد حاصل را **ضریب دیفیوژن ظاهری** می‌نامیم: این عدد هم به بافت بستگی دارد و هم به $b$.» (Bold and English name only if the term is new here.) Also write the unit once: «$D = 0.81\times10^{-3}$ میلی‌متر مربع بر ثانیه»; with $b=1000$ and $D=0.81$ eq. 17.11 gives nonsense until p. 17 says "b in thousands".

**U3 (UNCLEAR)** p. 20, figure 17.6 and its text. Problem: the caption says the true maxima lie along neither bundle; no reason is given, and the reader expects the opposite. How I checked: with 1.7 and 0.3, which give FA 0.80 and match the left lobe, the coefficient along x is 0.77 and at 45° it is 1.00. Ready to paste: «چرا بیشینه میان دو دسته است؟ در راستای $x$، سیگنال دسته نخست تقریباً از میان می‌رود و بیشتر سیگنال باقی‌مانده از دسته دوم است که در این راستا ضریب کوچکی دارد. در ۴۵ درجه، ضریب هر دو دسته متوسط است. پس ضریب ظاهری کل در ۴۵ درجه بزرگ‌تر از ضریب در راستای هر دسته است.» Say also that in the one-bundle panel the dashed curve lies on the solid one.

**U4 (UNCLEAR)** p. 33. Problem: two limits, 6.9 and 16.7 percent, but no rule for choosing. That is the question of every follow-up examination. Ready to paste: «برای مقایسه دو معاینه، ضریب تکرارپذیری‌ای را به کار ببرید که با همان روش و با فاصله زمانی مشابه به دست آمده است. اگر دو معاینه یک هفته فاصله دارند، حد ۱۶٫۷ درصد ملاک است، نه ۶٫۹. در پنج درصد موارد، خطای تکرار به‌تنهایی نیز از این حد می‌گذرد.»

**U5 (UNCLEAR)** p. 11. Now: «اگر وارونگی را کامل فرض کنیم، $T_1 = 809$ به دست می‌آید». Problem: a pencil gives 559/ln 2 = 806, or 4.0 percent. The missing 3 ms come from TR = 5000. Corrected: «اگر وارونگی را کامل فرض کنیم، از شرط $2e^{-559/T_1}=1+e^{-5000/T_1}$ مقدار $T_1 = 809$ به دست می‌آید».

**U6 (UNCLEAR)** pp. 10, 13, 24, 37. Problem: one letter, two meanings. $f$ is the angle ratio (17.4), then blood flow (17.8); $\alpha$ is the flip angle, then labelling efficiency; inversion efficiency is $q$ in 17.3 and $\alpha$ in 17.8; $D$ is diffusion, then the dipole factor (17.13). In 17.8 I read «۰٫۶۸ به جای ۰٫۸۵» as an angle error. Ready to paste in step 1 of p. 24: «در این درس $f$ جریان خون است، نه نسبت زاویه، و $\alpha$ کارایی وارونگی خون است، نه زاویه چرخش.» Better: write $q$ here too.

**U7 (UNCLEAR)** p. 17, eq. 17.12. Problem: no source for the formula; I found it by chance on p. 44. Paste: «(اشتقاق در بخش 17.18)» as a live reference, as eq. 17.2 has.

**U8 (UNCLEAR)** p. 34, table 17.6, BOLD row: 0.08 percent needs an echo time that is not printed (0.98 × 0.05/3 per second gives 0.08 percent only with about 49 ms). Write the echo time in the row.

**U9 (UNCLEAR)** p. 41, exercise 17.4. Now: «خطای یک‌ثانیه‌ای در MTT آن را به چه عددی می‌رساند؟» Two answers, 48 and 80. Corrected: «اگر MTT به اشتباه ۵ ثانیه حساب شود، CBF چه عددی می‌شود؟»

**X1 (WISH)** p. 13: the lesson says "draw S/sin α against S/tan α" and never draws it. Two points, two lines and the slopes 0.98816 and 0.98537 would show why a tiny change of slope is a large change of T1.
**X2 (WISH)** p. 18: 17.6 opens with a matrix. A drawing of one bundle at 30° to x and an ellipse should stand before eq. 17.13.
**X3 (WISH)** p. 39, «گام شما»: the answer stands in the same line as the question. Move it to the answers.
**X4 (WISH)** p. 22, figure 17.7: the caption gives phases, not the conclusion. Paste: «فاز متفاوت چهار تحریک، چند نسخه جابه‌جاشده از سر می‌سازد.»

## 6. Where it becomes a list, and what I would shorten

It becomes a list at **17.7 (p. 21)**. Up to there each lesson explains a number on Niloofar's desk. 17.7, 17.9 and 17.10 explain none of them, and 17.8 stands between them. I would have **stopped on p. 30**: displaced cubes, adiabatic pulses, then lactate, with the answer to the puzzle still two pages away and nobody saying so.

- **Reorder:** 17.2 to 17.6, then blood flow, then the two hospitals (17.11). After that velocity, BOLD and spectra as «same rule, other quantities», at least the spectra as a supplementary lesson. In table 17.6 the rows BOLD and NAA then point forward or move with them. If the order must stay, one sentence at the start of 17.7, 17.9 and 17.10 should say why the reader waits.
- **17.10, cut most:** keep the ratio 1/2600, the figure, eq. 17.24. Move the displaced cube, the two lactate conditions, spectral editing and the sodium paragraph to a «عمیق‌تر» box.
- **17.8:** the contrast-agent section (p. 26) has five new names in one paragraph and only exercise 17.4 uses it. Move it to a box together with that exercise's data.
- **17.7:** two lessons in one. The paragraph on echo-planar shift (33 ms, 30 Hz, 0.5 µT, 21 Hz, 0.7 pixel, 2.5 mm) hides one idea: images of different directions do not lie on each other. Keep the sentence, drop four numbers.
- **17.9:** keep t = 5.5 and the 100 false voxels; the correlation factor can go to a box.
- **17.3:** MP2RAGE is one idea too many before the two-angle lesson; a box is enough.
- **17.13:** six values in one paragraph (0.091, 0.031, 0.20, 0.009, 0.081, 0.002). A small table.

**Too thin:** why tissue bends the line (U2); eq. 17.6 (U1); which repeatability limit (U4).
**Figures:** 17.3, 17.5, 17.8 and 17.12 do the teaching and stand close to their words. 17.4 comes a page after the equation, 17.13 a page after its text.

## 7. The ten changes that help most

1. Bring the answer (17.11) directly after blood flow; put the other quantities behind it (section 6).
2. Derive eq. 17.6 in four short sentences (U1).
3. Say what water does in tissue, and what «ظاهری» means (U2).
4. Give the coffee experiment its control (M1).
5. Correct the BOLD key-idea box (M2).
6. Correct the aliasing sentence (W1).
7. Give the rule for choosing the repeatability limit (U4).
8. Explain the maxima between the crossing bundles (U3).
9. Cut spectroscopy and the contrast-agent paragraph.
10. One letter, one meaning: f, α, q, D (U6).

## 8. Not checked

Sources and what they say; the values from simulations (709, 877, 881, 814, FA 0.25 from noise, fingerprinting, susceptibility); whether the biology and the 2026 results are current. References to other chapters print as `?@sec-…`, so I could not see whether they lead to the right place. I checked formulas only with a pencil and one short script for 17.4. While looking for the usual form of this report I saw the first 40 lines of the student review of chapter 34; no review and no plan of chapter 17 was opened. I am an AI playing a student: gaps found here are real gaps, but this does not prove that a person learns from the rest.
