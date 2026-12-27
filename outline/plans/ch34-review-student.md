# Chapter 34: student review

Read: `_render/accept-ch34/p-p08.png` to `p-p43.png`, in order, once. Page numbers are the printed ones (7 to 42).
**Counts: WRONG 1, MISLEADING 2, UNCLEAR 7, WISH 3.**

## 1. The story in six sentences

1. Going from 32 to 64 loops at 3 T gave 1.27 times the SNR at 2 cm depth and nothing at the centre; Hadi therefore wants eight channels on the 50 mT bench machine, Maryam wants two.
2. The sum of small loops is the large loop, so with body noise nothing is lost at depth and much is gained near the surface; with wire noise the inner wires cost SNR.
3. Each channel is weighted by its sensitivity, after whitening, because loops over one body share noise; root sum of squares is the cheap version, with a bias.
4. Loops are separated by critical overlap (near neighbours) and by a low-resistance preamplifier input (the others); the preamplifier must sit on the loop, and the loop must be detuned during transmission.
5. At 3 T the centre is already at 95 % of the ultimate limit with 8 loops; with the 20 % rule at 2 cm the answer is 64.
6. At 50 mT the wire makes the noise, so separate channels that see a point alike equal one series coil; lower wire resistance and a second perpendicular coil come first.

**Does the opening question carry?** Yes, to p. 29: first half answered on p. 26, second half on p. 28. The circuit part (pp. 16-24) is held by "make the loops really separate". After p. 29 the question is finished and the pull is gone; the text says so honestly.
**Breaks:** M1 (the "measurement" is the model) and M2 (is the bench comparison fair?).

## 2. The three questions of the coordinator, in my own words

**Why a 1.5 Ω preamplifier costs no SNR.** *Half understood.* The matching network is lossless. Seen from the amplifier the loop is still a 50 Ω source; seen from the loop the amplifier is a large resistance, so little current flows. The input voltage gets smaller, but the loop's signal and the loop's noise get smaller together. For the amplifier's own noise p. 19 only tells me that it depends on the source and not on the input resistance. That I believed. My objection stayed: if the signal at the input is smaller and the amplifier's noise is not, SNR must fall. I could answer it only after p. 21, by putting the two noise sources *before* R_in myself, so that they are divided too. The chapter never says this (U1).

**Why overlap removes inductive coupling but not common noise.** *Understood; the best explained point.* M is a net flux: positive through the common area, negative outside, and one distance makes the sum zero. The common noise is no current of one loop acting on the other. It is a current in the water that induces a voltage in both, and it would be there with M = 0. Figure 34.5 shows this: the two curves cross zero at different distances. Only the negative values of the lower curve are unexplained (U5).

**Why the answers for 3 T and the bench are opposite.** *Understood.* Between small loops the inner currents cancel. At 3 T the noise comes from the body and the inner wires add almost nothing, so small loops are free at depth and win near the surface, until they are so small that their own noise takes over (Q_u/Q_l 8.0 to 1.6). At 50 mT the wire makes the noise from the start, so every inner wire costs. I could use it on a new case (exercises 8 to 10). Not settled for me: how much of "two beats eight" is more copper (M2), and that at 50 mT more loops do help at 2 cm depth in the 9 cm sphere (U7).

## 3. Lesson by lesson

| Lesson | Idea as I understood it | First stop or re-read | New, or repetition? |
|---|---|---|---|
| 34.2 | Four small loops contain the large one | none | New: 16 loops |
| 34.3 | Weight by sensitivity; SNRs add as squares | p. 11, eq. 34.1 (U6) | New |
| 34.4 | One body current, two voltages | p. 12, two values of R11 (W1) | New |
| 34.5 | RSS is fine only for strong signal and equal independent noise | p. 15, factor 0.6 (U3) | New |
| 34.6 | Net flux zero; x = ωM/R sets the tolerance | p. 16, negative correlation (U5) | New |
| 34.7 | Same network, two views | p. 19 (U1, U2) | Numbers new, reason only repeated |
| 34.8 | Loss before gain counts fully | none | New: found 2.26 before p. 21 |
| 34.9 | A tuned loop in a pulse carries amperes | p. 22, 40 μT (U4) | New |
| 34.10 | Limit at the centre, wire noise near the surface | none | New |
| 34.11 | Equal views: channels = turns | p. 28, table 34.7 (M2) | Partly |
| 34.12 | Gain only as far as needed | p. 29, dBm paragraph | New |
| 34.13 | Each test shows one thing | p. 31, how decoupling is measured (S1) | Mostly repetition |

**Guesses, self-tests, own steps.** Guess on p. 8: at least equal (right). All 36 self-test questions (pp. 10-32) and your-steps 34.1 and 34.2 were answered before seeing p. 36, and agree with it. Exercises 3-8 agree. Exercise 9: I proposed about 16 loops of 4-5 cm radius, the book 24-28 of 4 cm; same reasons. Exercise 10: direction right, numbers not possible without the program. **Not blind:** your-step 34.3 and exercises 1 and 2; I had opened their answer page together with the questions.

**The first place where I could only believe:** p. 11, that the conjugate weights are the best (U6). In the main argument: p. 19, the noise figure sentence (U1).
**Figures before words:** no; every figure comes with or after its words. The exception is `Q_u/Q_l` in table 34.6, explained after the page turn.
**Where numbers hide the idea:** p. 19, second paragraph (30.7, 24.7, 18, 3.4 with two references); p. 26, comparison with built arrays (about ten numbers in four lines).
**Too dense:** p. 19, p. 24 (cable), p. 29 (dBm). **Too thin:** the measurement of preamplifier decoupling.
**Where I would have stopped:** p. 32, the market section; next p. 29, after the answer.

## 4. Findings

**W1 (WRONG)** p. 12, eq. 34.2 and the formula for ρ. Now: «توان گرمای بدن سه جمله دارد», then ρ = R₁₂/R₁₁ = 3.75/(12.97 + 0.51). Problem: by the first sentence R₁₁ is the body part, 12.97 Ω; in the ratio it is body plus wire, 13.48 Ω. With the definition as printed, ρ would be 0.29. How I know: I divided. Corrected: «اگر در دو حلقه جریان‌های I₁ و I₂ بگذاریم، توان گرمای بدن و سیم‌ها با هم سه جمله دارد: یکی از هر جریان، و یکی از هر دو با هم». Before the ratio: «پس R₁₁، جمع مقاومت بدن و سیم، ۱۳٫۴۸ اهم است، ولی R₁₂ فقط از بدن می‌آید».

**M1 (MISLEADING)** p. 7 and p. 24. Now: «نیلوفر ... از بیمارستان دو اندازه‌گیری آورده است ... ۱٫۲۷ برابر شده» and «مریم مدلی از اندازه‌گیری او می‌سازد». Problem: the model on p. 25 then gives exactly 1.27, and I took this as a strong confirmation by experiment. Only p. 40 says «عددهای نیلوفر و هادی نتیجه همین مدل است». Hadi's 0.28 on p. 11 has the same fault. Corrected, for p. 7 after the first paragraph: «این داستان ساختگی است و عددهای آن از مدل همین فصل می‌آیند؛ مقایسه با آرایه‌های واقعی در بخش 34.10 است.» For p. 24: «مریم مدلی را نشان می‌دهد که عددهای آغاز فصل از آن آمده‌اند:»

**M2 (MISLEADING)** p. 28, table 34.7. Problem: two coils of five turns are compared with eight single loops, and the amount of wire is not given. The lesson has just said that with wire noise SNR grows as the root of the number of loops, so more copper alone wins. My rough estimate: the loop radius of table 34.6 follows 2.5·R/√N, so about 4.5 cm for 8 loops on the 5 cm sphere, about 2.2 m of wire. Ten turns of at most 5 cm radius have up to 3.1 m. For equal wire 1.41 would fall to about 1.2 to 1.3, near the 1.18 and 1.26 of the eight loops, and below their 1.36 at 3 cm. This is an estimate, not a calculation with the program. Needed: a column with wire length and, if possible, a row with equal wire. Sentence to add, L₁ and L₂ from the program: «دو سیم‌پیچ پنج‌دوری روی هم L₁ متر سیم دارند و هشت حلقه L₂ متر؛ بخشی از برتری دو سیم‌پیچ از سیم بیشتر است.» If the order changes with equal wire, the bold question on p. 7 and the summary on p. 34 need the same condition.

**U1 (UNCLEAR)** p. 19, «چرا نسبت سیگنال به نوفه کم نمی‌شود». Now: «عدد نوفه تقویت‌کننده به امپدانس منبعی بستگی دارد ... نه به مقاومت ورودی خودش.» Problem: this is the claim to be explained, not its reason; the two noise sources come two pages later, and even there not where they sit. Corrected, after «آن منبع هنوز ۵۰ اهم است.»: «چرا مقاومت ورودی اثری ندارد؟ نوفه تقویت‌کننده را با دو منبع نشان می‌دهند که پیش از مقاومت ورودی قرار دارند (بخش 34.8). نوفه خود ورودی هم در همین دو منبع به حساب آمده است. پس مقاومت ورودی کم، سیگنال حلقه، نوفه حلقه و نوفه تقویت‌کننده را به یک نسبت کوچک می‌کند.»

**U2 (UNCLEAR)** p. 19. Now: «برای دو حلقه مماس، منبع از ۵۰ به ۱۹ اهم می‌رسد». Problem: 19 appears from nowhere, and the reader is not told that the low input cures this too. I got it with 17.5²/13.5 = 22.7 Ω added to the loop, then 675/36.2 = 18.6 Ω. With the neighbour at 463 Ω: 0.66 Ω added, source 47.7 Ω. Corrected: «حلقه همسایه، اگر فقط مقاومت خودش را داشته باشد، ‎(ωM)²/R = 23‎ اهم به حلقه می‌افزاید و منبع از ۵۰ به X²/(R+23) = 19 اهم می‌رسد. ... اگر همسایه هم ورودی ۱٫۵ اهمی داشته باشد، مقاومت افزوده فقط ۰٫۷ اهم است و منبع ۴۸ اهم می‌ماند.»

**U3 (UNCLEAR)** p. 15. Now: «اگر در تصویر ۳۲ کاناله نسبت ۱۳ خوانده شود، ... باید آن را در حدود ۰٫۶ ضرب کرد». Problem: with the rule of p. 14 I get √(13² − 8²) = 10.2, a factor 0.79. So "ratio" must be defined in another way here, and it is not said how. Corrected: name what is divided by what (signal mean over which noise measure), or drop the number: «نسبت خوانده‌شده در تصویر ۳۲ کاناله کم‌سیگنال از مقدار درست بزرگ‌تر است و باید تصحیح شود».

**U4 (UNCLEAR)** p. 22. Now: «میدان این جریان در مرکز حلقه نیز، ۴۰ میکروتسلا». Problem: μ₀I/(2a) with 6.3 A and 5 cm gives 79 μT. The factor of two is probably the rotating half of a linear field, but it is not said. Corrected: «میدان این جریان در مرکز حلقه ۷۹ میکروتسلا نوسان می‌کند و نیمه چرخان آن، ۴۰ میکروتسلا، از خود میدان فرستنده بزرگ‌تر است».

**U5 (UNCLEAR)** p. 16, figure 34.5, lower panel. Problem: the correlation passes zero near 10.5 cm and becomes negative; "common noise" alone cannot be negative. Also the natural question, why not place the loops there, is not answered. To add (expert to check the first sentence): «در فاصله زیاد، جریان‌های میان دو حلقه در آن دو ولتاژهایی با علامت مخالف القا می‌کنند و همبستگی منفی می‌شود. در ۱۰٫۵ سانتی‌متر همبستگی صفر است، ولی آنجا M صفر نیست.»

**U6 (UNCLEAR)** pp. 10-11. Problem: three trial weights are shown and then «بهترین وزن ۰٫۳ است»; the proof exists (34.18) but the first pointer to it is on p. 13. The derivative takes one line. To add on p. 10: «مشتق ‎(10+3w)/√(1+w²)‎ وقتی صفر است که ‎3(1+w²) = w(10+3w)‎ باشد؛ پس w = 0.3.» On p. 11 after eq. 34.1: «اثبات برای هر تعداد کانال در بخش 34.18 است.»

**U7 (UNCLEAR)** p. 27, figure 34.10, left. Problem: at 2 cm depth the 50 mT curve rises to about 1.6 at 64 loops, so more loops help there; the text speaks only of the centre and goes on to the apple. To add: «در عمق ۲ سانتی‌متر، حتی در ۵۰ میلی‌تسلا، حلقه بیشتر تا حدود ۶۴ عدد مفید است، چون حلقه‌ها آن نقطه را متفاوت می‌بینند. ولی این بهبود از ۳ تسلا بسیار کمتر است: ۱٫۶ برابر در برابر ۳٫۱ برابر.»

**S1 (WISH)** p. 31. «واهم‌بندی با پیش‌تقویت‌کننده ... جداگانه آزموده می‌شود»: how? Table 34.8 asks for it, and I could not do it. Two sentences on the set-up are enough (expert to supply).

**S2 (WISH)** p. 19, second paragraph: give one reference (the tuned loop without preamplifier) in the main text and move the comparison of 24.7, 18 and 3.4 to a note or an exercise.

**S3 (WISH)** p. 32, market section: a list of permits with no question. Start with its conclusion: «سازنده‌ها هم به یک عدد نرسیده‌اند: برای سر، ۳۲ و ۴۸ و ۶۴ حلقه در کنار هم وجود دارد.»

## 5. The ten changes that help most, in order

1. U1. 2. M1. 3. M2. 4. W1. 5. U2. 6. U7. 7. U6. 8. U3. 9. U5. 10. U4.

**Keep:** the figure of four loops with table 34.1; the table with Zohreh's and Hadi's weights; figure 34.5 with two panels; "N channels = N turns"; the two orders of the noise chain; «این قانون طبیعت نیست».

## 6. What I did not check

- Citations, products and all values from papers; no web, no sources, no plan.
- Model results (tables 34.1, 34.6 and 34.7, figures 34.5, 34.9 and 34.10): I did not run the program. My wire lengths in M2 are estimates.
- The definition behind the factor 0.6 in U3, and the cause of the negative correlation in U5.
- References to other chapters, which print as `?@sec-…`.
