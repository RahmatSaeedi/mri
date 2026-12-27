# Chapter 27, review: student

Read: every page image p08 to p49, in order, once. Pages below are PRINTED pages (image number minus 1).
Not read: plan, sources, other reviews, web. By mistake I opened `readability-standard.md` together with the review
brief, so I knew the standard; the findings come from the pages. After reading I searched the chapter files once, only to confirm
that the derivations are not linked (U3), and ran one small dipole calculation (W1).

**Counts: WRONG 2, MISLEADING 5, UNCLEAR 10, WISH 5.**

## 1. The story in six sentences

1. The tabletop magnet (not yet built) deviates 3300 ppm over a 20 cm ball, and 1600 is allowed.
2. The field is measured on the surface of the ball, because that fixes the field inside, and it is written as a list of terms of order 0, 1, 2, …
3. Each small magnet acts on all points, so the program solves for all pockets together, with a penalty so that it does not correct noise.
4. In the 3 T magnet the pieces are iron: it cannot be reversed, its place sets the sign, and tray capacity sets a limit.
5. Coils correct low orders again for each person; the field in the head comes from the phase of two echoes, and probes follow it in time.
6. In simulation the tabletop magnet comes to about 660 ppm; the map and the temperature drift decide, not the shim cubes.

Breaks: (a) lessons 27.7 to 27.9 leave the tabletop magnet for hospital machines and heads for about 8 pages; the bridges are there, but the
opening question sleeps. (b) The same published experiment has two different pairs of numbers (M3). (c) The conditions of the
noise experiment change without a reason (M2).

**Does the opening question carry to the last main lesson? Yes.** Zohreh's "300" and Maryam's "which error decides" are both answered, for the same quantity.

## 2. The special questions, in my own words

| Question | Could I explain it? | My answer |
|---|---|---|
| 1 field map, surface | Yes, except the word itself | A list of field values at known points. With no source inside, each value is the average of its surroundings, so there is no peak inside, and the surface fixes everything. «نقشه میدان» is never defined here; it is first defined 20 pages later, for something else (U1) |
| 2 orders | Half | Order 1 is a slope, order 2 rises along one direction and falls across it. For order 3 and more I had no picture (U2). Why a far piece corrects only low orders: yes, eq. 27.6 is very good |
| 3 small magnets, program | Yes | The best part. The hand calculation with one and two cubes made the matrix obvious |
| 4 more shims, noise | Yes, but the demonstration is weaker than the claim (M2) | The program also "corrects" the noise. The held-out points show it |
| 5 random or regular error | Yes, very clear | 8900 ppm in one order-2 term goes to 570; random errors spread over orders the trays cannot reach |
| 6 active shims, patient | Yes | Currents change for each person; air near tissue makes a local field; far coils cannot make a local shape |
| 7 watching in the scan | Yes | One probe for a uniform drift, at least 9 for orders 0 to 2; a source inside the ring of probes is not seen correctly |

**One correction by hand, new numbers.** +z = +300, −z = −600 ppm: w1 = −0.139, w2 = +0.405. Check: 1392(−0.139) − 264(0.405) = −300. I could do it from
the page alone, and could also predict the side points: −146 × 0.266 = −39 ppm.

**Is the answer clear or buried?** Clear at the bold sentence on p33: about 660 ppm, 490 to 900 in 90 % of cases, 40 of 40 under 1600. It then loses
strength: p33 to p36 also give 590, 580, 570, 640 to 2240, 940, 790 and 1020, and I could not say at once which belongs to the sample magnet, which to a
median, and which to a perfect map (U6). "With which chance" is answered for the simulation only (M1).

## 3. What I answered before looking

- Guesses: 27.2 surface (right); 27.5 decreases (right); 27.10 "every minute" (wrong, and the calculation convinced me).
- Self-tests, 11 lessons, 33 questions: all answered in substance; weak on 27.2 no. 3 (I said "Laplace is broken", but the answer also allows order 4 and above).
- Unfinished step of example 27.2: −157 + 435 = 278 Hz; long spacing has less noise. Right.
- Exercises: 1: 98. 2: 150 and 37.5. 3: 3406 Hz, 26.7 ppm. 4: −0.46, −0.16. 5: 0.33 and 3.6. 6: +0.89 ppm. 7: 3.3 Hz. 8: noise, fit first. 9: 18 µT/m, 11.5 Hz.
  10: 8.3 s. 11: open and inspect. 12: larger. All agree with the printed answers; for exercise 5 see W2.

## 4. Lessons

| Lesson | Idea as I understood it | First stop | New use? |
|---|---|---|---|
| 27.2 sphere | surface fixes the inside | p9, «ضریب‌ها را می‌دهد»: how? | yes, number of points |
| 27.3 list | order stays, name depends on the axis | p12, coefficients appear with no example | only after example 27.1 on p39 |
| 27.4 probe | reading = field + noise + place + drift | p14, 2881 and 2213 | yes |
| 27.5 hand | shims are a linear system | none | yes, done above |
| 27.6 program | do not fit the noise | p18 to p20, conditions change | yes |
| 27.7 iron | place sets sign, capacity sets limit | p24, "our 200 ppm sample" | yes |
| 27.8 coils | one coil per low-order term | p25, Z3 is the largest row | yes |
| 27.9 body | phase over time gives frequency | p28, 435 | yes |
| 27.10 monitoring | probes at least equal to terms | p31, product paragraph | yes |
| 27.11 answer | 660 in simulation, map decides | p33, 580: of which magnet? | yes |
| 27.12 slices | smaller volume, nearer loops | none | yes |

**First place where I could only believe:** p9, the step from "extremes are on the surface" to "the surface fixes everything inside". The proof exists (p44, three easy lines) but the lesson does not say so.

## 5. Findings

### WRONG

**W1 (WRONG)** p19, «چرا بیرون، نه درون تونل؟». Now: «همان مکعب در ۱۴ سانتی‌متری محور، درون تونل، ۱۰٬۷۰۰ ppm می‌سازد». Problem: with the formula of p16 I get
much more. How I know: 6 mm cube, m = 1.856/8 = 0.232 A m²; nearest point 4 cm away: 2×10⁻⁷ × 0.232 / 0.04³ = 725 µT = 14,500 ppm; centre 340 ppm; far point 70 ppm; so
peak to peak about 14,400 on the z axis. With the trays 11.25° from the axis, as in Fig. 27.7, 14,100. The same calculation gives 207 and 199 for the outside tray, so the "200" is right. With only 200 to 400 points
on the ball I get 11,600 to 13,400, so the printed value may come from a map whose points miss the peak; I did not see how it was made. Coordinator: check the program. Corrected, if confirmed:
«همان مکعب در ۱۴ سانتی‌متری محور، درون تونل، حدود ۱۴٬۰۰۰ ppm می‌سازد، چون فقط ۴ سانتی‌متر از سطح کره فاصله دارد.»

**W2 (WRONG)** p41 exercise 27.5 and its answer p43. Now: «۰٫۳۳ در برابر ۳٫۶، یعنی ۱۱ برابر». Problem: eq. 27.6 is in units of the dipole's own field at the centre, and that
field is itself 6 times larger at 14.3 cm. The question asks for the effect, so 11 is not the ratio of the effects. How I know: (26/14.3)⁴ = 10.9; the ratio in ppm is (26/14.3)⁷ = 66. Corrected answer:
«نسبت به میدان خود دوقطبی در مرکز، ۰٫۳۳ در برابر ۳٫۶ است، یعنی ۱۱ برابر. میدان مرکز نیز $(26/14.3)^3=6$ برابر است، پس اثر مرتبه ۴ همان قطعه بر حسب ppm حدود ۶۶ برابر می‌شود. شیم درون تونل مرتبه‌های بالا را بهتر می‌سازد، ولی خطای قدرت و جای آن نیز به همان مرتبه‌ها می‌رود و جای سیم‌پیچ گرادیان را می‌گیرد.»

### MISLEADING

**M1** p40 summary, p36 key idea, p35 «حد شروع مطمئن». Now: «حد ۱۶۰۰ رعایت می‌شود» and «بنابراین حد شروع مطمئن در این طرح حدود ۷۰۰۰ ppm است». Problem: the chance is known only inside the
simulation, and from few cases. 20 successes in 20 still allow about 14 % failures, and 40 in 40 about 7 % (0.86²⁰ = 0.05; 0.93⁴⁰ = 0.05). p35 honestly says that only one of four built magnets is clearly
under the limit, but the summary, the page people remember, leaves this out. The text also does not say that those magnets started much worse (Fig. 27.15: about 9 to 34 thousand). Corrected:
- p40, after the bold sentence: «در شبیه‌سازی، هر ۴۰ آهنربا زیر حد ۱۶۰۰ قرار گرفتند. این نتیجه هنوز با آهنربای واقعی آزموده نشده است: از چهار آهنربای هالباخ ساخته‌شده در شکل ۲۷٫۱۵، فقط یکی آشکارا زیر این حد رسید، هرچند همه آن‌ها از انحراف بزرگ‌تری آغاز کرده بودند.»
- p33, after «همه ۴۰ آهنربا به حد ۱۶۰۰ می‌رسند»: «۴۰ موفقیت در ۴۰ نمونه یعنی احتمال شکست در همین مدل احتمالاً کمتر از حدود ۷ درصد است، نه اینکه صفر باشد.»
- p35: «بنابراین **در این شبیه‌سازی، شروع از کمتر از حدود ۷۰۰۰ ppm برای رسیدن به حد کافی بود.**»

**M2** p18 to p20, Hadi's proposal. Now: «درس نشان می‌دهد چرا آهنربا با این کار بدتر می‌شود». Problem: (a) the figure never shows his proposal: he has 200 readings and makes the residual zero; the figure has 120 points, noise 200 instead of 20, and at
β = 1 a residual of 120. (b) At β = 1 the true deviation is 1090, far below both 3300 and 1600, so the magnet is not worse than before. The real loss is 1090 against 860 and more than 10 kg against 330 g. Corrected:
- p18: «درس نشان می‌دهد چرا این کار نتیجه را از انتخاب محتاطانه بدتر می‌کند و ده‌ها برابر مکعب بیشتر می‌خواهد.»
- p20: «برای آنکه اثر نوفه آشکار باشد، نقشه‌ای بدتر از نقشه مریم برمی‌داریم: ۱۲۰ نقطه با نوفه ۲۰۰ ppm. هر چه $\beta$ کوچک‌تر شود، به پیشنهاد هادی نزدیک‌تر می‌شویم.»
- p20, after β = 50: «باقی‌مانده نقطه‌های برازش در این حالت حدود ۲۰۰ ppm است، یعنی تقریباً برابر نوفه پراب.» (read from Fig. 27.9; this one sentence makes the key idea visible).

**M3** p13 and p14. Now: the lesson opens with 821 and 316 ppm for one magnet and two probes; p14 says «در آزمایش آغاز درس … نقشه بدون اصلاح دما ۲۸۸۱ ppm و با اصلاح ۲۲۱۳ ppm نشان داد». Problem: for the reader the same magnet now has
four deviations. Another ball, before shimming, another magnet? Corrected, the blank to be filled from the source: «همان گروه در نقشه‌برداری دیگری، [کره و مرحله آن]، …», or delete the two numbers; the 1200 ppm example already makes the point.

**M4** p33. Now: «حتی با نقشه و مکعب‌های بی‌خطا، انحراف حدود ۵۸۰ ppm می‌ماند». Problem: the sentence before is about the sample magnet, which reached 590 with all its errors. So it reads as if errors cost 10 ppm, and two pages later "the map decides". Probably 580 is a median, to compare with 660. Corrected, if so:
«حتی با نقشه و مکعب‌های بی‌خطا، میانه انحراف آهنرباها حدود ۵۸۰ ppm می‌ماند، در برابر ۶۶۰ با همه خطاها؛ …»

**M5** p34. Now: «نقشه تعیین‌کننده است، نه مکعب‌ها». Problem: at the planned values neither decides; 50 points or ten times the noise only gives 750 to 760, and "only 10 mm cubes" (950) is worse than both. What decides is a Hall probe or a missing reference probe. Corrected:
«دو خطا می‌توانند کار را خراب کنند و هر دو از نقشه‌اند: پراب با نوفه ۱۰۰۰ ppm و رانش دما بدون پراب مرجع. خطای جای و زاویه مکعب‌ها در این گستره اثر کوچکی دارد.»

### UNCLEAR

**U1** p7, p8. «نقشه میدان» is used from the first paragraph but is bold and defined only on p28, for the two-echo map. Add on p8, before the guess: «**نقشه میدان** (field map) فهرست مقدار میدان در نقطه‌هایی است که جای هر کدام را می‌دانیم.» and on p28: «نتیجه برای همه وکسل‌ها، نقشه میدان درون بدن است.»

**U2** p9, p11. The word "order" never gets a picture beyond 2. Add after eq. 27.1: «مرتبه نشان می‌دهد میدان روی سطح کره چقدر تند تغییر می‌کند: جمله مرتبه ۱ در یک سو مثبت و در سوی دیگر منفی است؛ جمله مرتبه $n$ روی یک دایره بزرگ کره حداکثر $2n$ بار تغییر علامت می‌دهد.» One extra circle with an order-4 or order-6 pattern in Fig. 27.3 would do even more.

**U3** Derivations 1, 2 and 3 on p44 are never mentioned in the lessons that need them (p9, p19, p28); only the iron lesson has a link. I believed three results that I could have understood. Paste: p9 «اثبات سه‌خطی آن در بخش ۲۷٫۱۷ است.»; p19 «این رابطه از بسط $1/(d-r)^3$ به دست می‌آید (بخش ۲۷٫۱۷).»; p28 «اشتقاق در بخش ۲۷٫۱۷ است.»

**U4** p12. Eight coefficients appear with no example of how one comes from readings. Example 27.1 (p39) does exactly this and is excellent, but 27 pages late. A curious reader who tries Table 27.1 gets 292 for x, not 357, and thinks the book is wrong. Add under Fig. 27.4: «نصف تفاوت دو نقطه $\pm x$ در جدول ۲۷٫۱ برابر ۲۹۲ است، نه ۳۵۷، چون جمله‌های مرتبه ۳ و بالاتر هم در آن دو نقطه سهم دارند. مثال ۲۷٫۱ روش را برای میدانی ساده نشان می‌دهد.»

**U5** p24. «در نمونه ۲۰۰ ppm ما» does not exist: Table 27.3 has 100, 350, 900 and 1600. Corrected: «در نمونه‌ای دیگر از همین شبیه‌سازی، با خطای ساخت ۲۰۰ ppm، …» (if that is what it is).

**U6** p33 to p36. Many results, each of a different kind. One small table after the bold answer would keep it clear: rows «آهنربای نمونه، با همه خطاها: ۵۹۰»، «میانه ۴۰ آهنربا، با همه خطاها: ۶۶۰»، «میانه، بدون خطا: ۵۸۰» (see M4)، «میانه، بالای آهنربا یک درجه گرم‌تر: ۷۹۰». Then remove these numbers from the prose.

**U7** p25, p26. In Table 27.4 the largest need is Z3 (24.1 µT), but p26 says most clinical machines stop at order 2. I asked at once: why leave out the largest? The text explains only orders 5 and 6. Add: «Z3 در این جدول بزرگ‌ترین عدد است، ولی مرتبه ۳ هفت سیم‌پیچ دیگر می‌خواهد؛ بیشتر دستگاه‌ها این هزینه را نمی‌پذیرند و بخشی از انحراف را باقی می‌گذارند.» Expert to confirm.

**U8** Numbers a pencil does not reproduce: p16 90.6 µT over 50 mT = 1812, printed 1815 (423 becomes 422); p26 19.4/0.04 = 485, printed 486. Say once: «میدان دقیق این آهنربا اندکی با ۵۰ میلی‌تسلا تفاوت دارد» (if so), and for Z2 print the unrounded input or 485.

**U9** p28. «۳۰۰ − ۴۳۵»: just above, fat is 434 Hz, so 435 looks like a misprint. It is one full turn. Corrected: «یک دور کامل در ۲٫۳۰ میلی‌ثانیه برابر $1/0.0023=435$ هرتز است؛ پس ۳۰۰ هرتز با $300-435=-135$ هرتز یک فاز دارد.»

**U10** p10, Fig. 27.2. The error goes up between 64 and 100 points in both curves, while the text says more points help. Add: «افزایش کوچک در ۱۰۰ نقطه از بالا رفتن مرتبه برازش است» only if that is the reason; I cannot tell from the page.

### WISH

- **H1** Fig. 27.8 starts at 180 g, so the largest fall (3300 to 890) that the caption describes is not in the picture. Add the point (0, 3300) or a note.
- **H2** p27, p28: z₁ and z₂ are complex signals while z has been the axis for 20 pages; use S₁ and S₂.
- **H3** Fig. 27.3 shows yz, Fig. 27.4 shows 2yz; one half-sentence is needed. The heading «هشت شکل ساده» stands over four shapes.
- **H4** p31, «ابزارهای موجود در پایان ۲۰۲۶»: four products in six lines, no idea. Move to «مرز دانش» or shorten to one sentence.
- **H5** p33: the value of β used for the final result is not stated, although the lesson taught that it matters.

## 6. Density, figures, stopping

- Figures come before or beside their words almost everywhere. Best: 27.6, 27.9, 27.14. Fig. 27.15 is the hardest (three kinds of marker, two lines, one limit) but worth it.
- Numbers hide the idea: p31 (products), p33 to p36 (results), p35 (list of built magnets).
- Too short: "order" (p9 to p11), how coefficients are found (p12), iron shimming in rounds (p23).
- Too dense: p35, p38 (combined loops).
- I would have stopped at p31, the product paragraph, and perhaps at p9, eq. 27.1, if ch. 22 were not fresh.
- Repetition: little; 660 in lesson, key idea, summary and table is right.

## 7. The ten changes that help most

1. Summary and p33/p35: say that the chance is a simulated chance, and what built magnets reached (M1).
2. Hadi's proposal: say why the test map is worse, and what is really lost (M2).
3. A picture and a sentence for "order" (U2).
4. Example 27.1, or a pointer to it, in lesson 27.3 (U4).
5. One small table for the final results (U6, M4).
6. Define «نقشه میدان» on p8 (U1).
7. Link the three derivations (U3).
8. Repair the four numbers of one experiment (M3).
9. Check 10,700 ppm and exercise 27.5 (W1, W2).
10. Answer the Z3 question; shorten the product paragraph (U7, H4).

## 8. Not checked

Any citation; the simulation results (660, 490 to 900, Tables 27.3, 27.6, 27.8); the content of recalled chapters (printed as `?@sec-…`); the code; whether my guesses about the cause in W1, M4, U8 and U10 are right. An AI reader in the role of a student cannot prove that people learn.
