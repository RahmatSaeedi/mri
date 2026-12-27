# Chapter 8, student review

Read once, in order, from the page images p-p08 to p-p50. Page numbers below are the **printed** ones (image number minus 1).

**Counts: WRONG 0, MISLEADING 2, UNCLEAR 12, WISH 5.**

## 1. The story in six sentences

1. Zohreh wants a 5 mm aluminium bore wall, because a magnet does not stick to it, and concludes that it does not change the field.
2. In a static field matter is magnetised (M), B counts all currents, H only the free ones, and the proton follows B.
3. How much the proton frequency changes depends on χ and on the shape; for the wall this is only 0.04 ppm, so Zohreh is right for the static field.
4. In a changing field conductivity decides; Hadi finds that the field crosses the thickness in 0.08 ms and is relieved.
5. But the current runs *around* the tube and lasts 35.5 ms, 447 times longer.
6. With the real gradient geometry only 50 % of the gradient is there after 1 ms with aluminium and 91 % with 3 mm steel, so the group takes thin steel plus active shielding.

No contradiction in the story. One detour: section 8.7 (muscle, skin, E at the boundary) leaves the wall for three pages.

**Did the question of the bore wall carry me to the last main lesson?** Yes. The false relief on p. 27 and its reversal on pp. 28-29 are the best part of the chapter; I wanted to go on. The thread was thin in 8.4 to 8.5 (pp. 13-18) and lost in 8.7 (pp. 21-24). At the very end the answer for aluminium came as one bare number (U1).

## 2. Lessons

| Lesson | Idea as I understood it | Opening question answered? | First stop | New use, or only repeat? |
|---|---|---|---|---|
| 8.2 B, H, M | Tiny loops add up to a surface current; H is B without the share of the matter | Yes | p. 9, «49 آمپر بر متر» comes from the next lesson | New use |
| 8.3 χ | One number per material, M = χH | Yes | p. 11, 1/T | New use |
| 8.4 Boundary | B normal and H tangential go through unchanged | Yes | p. 15, copper at RF: needs a lesson that comes later | New use |
| 8.5 Shape | Frequency shift is (1/3 − N)Δχ | Yes, clearly | p. 17, Lorentz sphere, read three times | Formula yes, reason only repeat |
| 8.6 Outside | A sphere makes a dipole field outside; the wall gives 0.04 ppm | Yes, both | p. 19, step to Eq. 8.14 | New use |
| 8.7 σ, ε | Conductor or insulator depends on frequency | Yes | p. 22, normal E at the skin | Ratio yes, Eq. 8.20 only repeat |
| 8.8 Skin depth | Field diffuses into metal; time goes with thickness squared | Yes | none | New use |
| 8.9 Tube | Current around the tube is an L/R circuit | Yes | none; the best lesson | New use |
| 8.10 Pulse | Geometry gives the size of the shortfall, metal gives its duration | Yes | p. 31, where α comes from | Eq. 8.28 yes; α only believed |
| 8.11 Pre-emphasis | Send more current at first, but the extra makes its own eddy current | Yes | p. 34, step 1 | New use |
| 8.12 Wire | RF current uses only the skin | Yes | p. 36, 5.8 in the table | New use |
| 8.13 Tissue | Loss and interference together | **No**, see U7 | p. 37, Eq. 8.32 | Only repeat |

## 3. Guesses, self-tests and exercises: what I got

- **Guess p. 15** (tube turned): I said "yes, it changes", from the surface currents. No size, no sign. Fair.
- **Guess p. 27** (tube against thickness): I said "ten times". Wrong, and usefully so.
- **Self-tests:** 8.2, 8.4, 8.6, 8.8, 8.9, 8.10 (1 and 3), 8.12 all right. Failed or only half:
  - 8.3 no. 2: the answer uses «نیرو با χ متناسب است» (p. 43). The lesson never says anything about force. I only said "M is small".
  - 8.7 no. 2: right only because I went back to Table 8.5.
  - 8.10 no. 2: I could only repeat "geometry decides" (U2).
  - 8.11 no. 2: I had the algebra, not the physical reason.
  - 8.13 no. 3: I said "yes, uniform", because I had taken loss as the main cause. The text on p. 38 did contain the answer.
- **Your step, example 8.2, and example 8.3:** right (6 mm; 4.7 ms, 0.42 mm).
- **Exercises right:** 8.1 to 8.4, 8.6, 8.8 to 8.10, 8.12, 8.13. **Half:** 8.5 (numbers right; the 434 Hz reason not, U10), 8.7 (1.27 mm right; «کمانش» was never mentioned). **Failed:** 8.11 (U6). **Not run:** 8.14, I did not open the companion code.

## 4. Findings

**M1 (MISLEADING)** p. 14, caption of Fig. 8.4. Now: «خط میدان، با هر زاویه‌ای درون آهن، تقریباً عمود بر سطح وارد هوا می‌شود». Problem: not for every angle, and Zohreh's drawing is exactly the case «نزدیک به موازی سطح». How I know: with Eq. 8.9, 89.9° in the iron gives tan θ₁ = 573/1000, so θ₁ ≈ 30°. Corrected: «خط میدان، حتی با زاویه ۸۰ درجه درون آهن، تقریباً عمود بر سطح وارد هوا می‌شود.» On p. 15, after «پس خط میدان تقریباً عمود بر سطح از آهن بیرون می‌آید», add: «فقط اگر خط میدان درون آهن تقریباً موازی سطح باشد، زاویه در هوا بزرگ می‌شود.»

**M2 (MISLEADING)** p. 32. Now: gradient «۰٫۹۱۵», bold «۹۱ درصد», then «۹ درصد کمتر» and «۱۷ میلی‌متر». Problem: 0.915 looks like 92 %, and 9 % of 20 cm is 18 mm; I thought I had made an error. How I know: 17 mm comes from 8.5 %. Corrected: «جمع سه سهم ۰٫۰۸۵۱ است و گرادیان ۰٫۹۱۴۹ مقدار فرمان، یعنی ۹۱ درصد.» and «اگر گرادیان هنگام خواندن سیگنال ۸٫۵ درصد کمتر از فرمان باشد، …».

**U1 (UNCLEAR)** p. 32. Now: «برای آلومینیوم، با همه الگوها، پاسخ ۰٫۵۰ است.» Problem: this *is* the answer to the chapter question, and it is the only one not worked out; the full calculation is spent on steel. «با همه الگوها» also makes me think that the three patterns are not enough. They are: 0.299 + 0.220 − 0.017 = 0.503. Corrected: «برای آلومینیوم، سه سهم ۰٫۲۹۹ و ۰٫۲۲۰ و ۰٫۰۱۷− است. جمع آن‌ها ۰٫۵۰ است، پس نیمی از گرادیان فرمان برقرار است.» Better still: work out aluminium first and give steel in one line.

**U2 (UNCLEAR)** p. 31. Now: «ضریب‌ها را هندسه سیم‌پیچ و لوله تعیین می‌کند و جنس دیواره فقط زمان‌ها را.» Problem: the main new claim of the main lesson comes from a computer and has no reason. Suggested, after it: «درست پس از پله، مقاومت هنوز اثری نکرده است. در هر حلقه دیواره جریانی به راه می‌افتد که شار آن حلقه را ثابت نگه می‌دارد. اندازه این جریان به جای حلقه‌ها و سیم‌پیچ بستگی دارد، نه به جنس فلز. سپس مقاومت این جریان را کم می‌کند.» This would also prepare step 4 on p. 34.

**U3 (UNCLEAR)** p. 17, Lorentz sphere. Problem: the hardest idea of the chapter in two bullets, with no picture. I did not see why the average is wrong for the proton, nor why the far molecules equal "matter with a hole". Suggestion: a small figure (proton in the centre, imaginary sphere, near molecules inside, continuous matter outside), and one sentence first: «سهم مولکول‌های دور را با ماده پیوسته حساب می‌کنیم و سهم مولکول‌های نزدیک را جداگانه.»

**U4 (UNCLEAR)** pp. 17-18. N = 0, 1/2 and 1 appear in Fig. 8.5 and Table 8.3 without origin; only 1/3 was derived. I could find 0 from p. 10 and 1 from self-test 8.4 no. 3, but not 1/2. Corrected, before Fig. 8.5: «در میله بلند موازی، H درون و بیرون یکسان است، پس N = 0. در ورق پهن عمود، B یکسان است، پس N = 1. برای استوانه عمود N = 1/2 است؛ آن را در تمرین 8.3 به دست می‌آورید.»

**U5 (UNCLEAR)** p. 19, Eq. 8.14. Three silent steps: (a) the sphere was in vacuum, now it is air in tissue, and χ becomes Δχ; (b) «میدان دوقطبی با 1/r³ کم می‌شود، پس» does not give (3cos²θ − 1), I knew only pole and equator; (c) the lesson before said that average B is not enough for a proton, here it is used without a word. Suggested: «وابستگی به زاویه، 3cos²θ − 1، همان میدان دوقطبی در ‎@sec-ch07‎ است.» and «تصحیح لورنتس در همه نقطه‌های بافت یکسان است و اختلاف بسامد میان آن‌ها را تغییر نمی‌دهد.» (Check that chapter 7 really gives this formula.)

**U6 (UNCLEAR)** p. 37, Eq. 8.32, and exercise 8.11. γ² is given, and γ is split into 1/δp and 2π/λ, but nobody shows how to get the two from γ². Table 8.11 cannot be recomputed and the answer to 8.11 gives results only. Corrected, after Eq. 8.32: «اگر γ = p + iq باشد، p² − q² بخش حقیقی γ² و 2pq بخش موهومی آن است. همچنین p² + q² = |γ²| است. از این‌ها p = 1/δp و q = 2π/λ به دست می‌آید.» And in the answer: «|γ²| = 510 و بخش حقیقی 377− است؛ پس p = 8.2 و q = 21.1 بر متر.»

**U7 (UNCLEAR)** pp. 37-39. The lesson opens with images at 1.5 T and 3 T, but Table 8.11 and Fig. 8.13 have 50 mT, 3 T and 7 T. The 1.5 T image is never explained. Add the 63.9 MHz row and curve (the point is already in Fig. 8.7), or let Niloufar compare 3 T with the tabletop machine.

**U8 (UNCLEAR)** p. 36, Table 8.10. Eq. 8.31 gives a/2δ = 5.5, the table says 5.8. The missing 1/4 is only in the figure caption. Corrected, before the table: «در جدول، نسبت مقاومت‌ها با رابطه دقیق‌تر a/(2δ) + 1/4 حساب شده است.»

**U9 (UNCLEAR)** p. 29, Table 8.7. Column «مقاومت یک مربع از ورق» is not used in the main lessons, and "the resistance of a square" is explained only on p. 35. Delete the column.

**U10 (UNCLEAR)** words and symbols before their explanation: T as temperature on p. 11 (tesla until then, ramp time on p. 31): write «با وارون دمای مطلق متناسب است»; «۴۳۴ هرتزی چربی و آب» in exercise 8.5, a number I had never seen; «ضریب کیفیت» p. 35, its formula comes one page later; «کانال Q گیرنده» p. 36, unknown, and the warning confused me more than the letter; «پد دی‌الکتریک» and «ارسال موازی» p. 39; why welding could make the sheet magnetic, p. 33.

**U11 (UNCLEAR)** pp. 22-23, Eq. 8.20. «ساده‌تر است که بگوییم جمع جریان رسانش و جابه‌جایی عمود بر مرز، در دو سو یکسان است»: no reason given. Add: «زیرا جریان کل هیچ‌جا آغاز یا پایان ندارد (‎@sec-ch07‎).»

**U12 (UNCLEAR)** p. 29. The guess of p. 27 is never answered by name, as the one on p. 18 is. Corrected: «پاسخ حدس: صدها برابر. این مقدار ۴۴۷ برابر ۰٫۰۸ میلی‌ثانیه است.»

**S1 (WISH)** p. 22, Table 8.5: the wall is aluminium, but aluminium is missing, and all rows are at RF. Add aluminium at 1 kHz; then the table serves the chapter question.

**S2 (WISH)** p. 15, «سطح رسانا در بسامد بالا»: it depends on skin depth, which is taught only four lessons later, in 8.8. Move it to 8.8 or delete it.

**S3 (WISH)** pp. 22-24: move E at the skin, Fig. 8.7 left, and the charge relaxation paragraph to the supplementary lesson 8.13. The main road needs only J = σE, D, the ratio, and "displacement current in metal is negligible".

**S4 (WISH)** p. 18: the sentence on the review of ultra-low-field NMR, «همین سه ضریب … ‎+1/3 μ₀M‎ … ‎−1/6 μ₀M‎», repeats Table 8.3 in other symbols. Delete it, or move the source to 8.19.

**S5 (WISH)** p. 7: «۴۵ میلی‌تسلا بر متر» is in the question, but the answer is a fraction and never uses it. Say on p. 32 what it means: about 22 instead of 45 mT/m.

## 5. Derivation lines I could not get

- p. 19: Eq. 8.14 (angle). p. 22: equal total normal current. p. 31: Eq. 8.27, the α values (computer). p. 37: from γ² to δp and λ.
- With pencil, but without trouble: H = H₀ − M/3 on p. 16 (three lines are skipped), the second derivative on p. 25, Eq. 8.28.
- p. 34 step 1 is stated, not derived; I accepted it after checking it against Eq. 8.27.
- p. 35: «خطای گرادیان تا ۰٫۱۸ درصد» I could not reproduce from the text.

## 6. Where numbers hide the idea

- p. 13, list after Table 8.2: three unrelated remarks; the factor 2300 stopped me and is not used again.
- p. 18: after a clear table, a paragraph with 601, Δχ/2, −6.27, +1/3 and −1/6.
- p. 20, last paragraph: 9.3, 4 to 8, 0.3 to 0.6 ppm and three lengths, directly after the bold verdict «حق با زهره است». The verdict should stand last.
- p. 31: three lines of numbers for steel, while the answer for aluminium has none (U1).

## 7. Repetition, too thin, too dense

- Repeated: 0.08 ms against 35.5 ms is said on p. 29 in the text, again in the caption, again in the table, again on p. 40. Twice is enough.
- Too thin: Lorentz sphere, origin of α, Eq. 8.32.
- Too dense: pp. 16-18 and 22-24.
- Can go without loss: Q-channel remark, square-resistance column, anisotropic χ of myelin (p. 13), the paragraph on the electron collision time (p. 24).

## 8. Where I would have stopped

1. **p. 17**, Lorentz sphere: I went on only because Table 8.3 gave me the numbers.
2. **pp. 22-24**: I had been promised the wall and got muscle, skin and charge in metal. The largest drop in motivation.
3. **p. 37**, Eq. 8.32; it is supplementary, so I would have skipped it without harm.

From p. 24 (skin depth) to p. 33 I would not have stopped.

## 9. The ten changes that would help most

1. Work out the aluminium answer on the page (U1).
2. Give the physical reason for α (U2).
3. Lighten 8.7 and keep it on the wall (S3, S1).
4. Figure and one more sentence for the Lorentz sphere (U3).
5. Say where N = 0, 1/2, 1 come from (U4).
6. One consistent number for steel: 91 %, 8.5 %, 17 mm (M2).
7. Fill the three gaps before Eq. 8.14 (U5).
8. Show how δp and λ come from γ² (U6).
9. Correct «با هر زاویه‌ای» (M1).
10. Answer the 1.5 T question of 8.13 (U7).

## 10. Not checked

- Whether chapters 1 to 7 really contain what is cited: references print as `?@sec-…` and I did not open those chapters.
- The computer results: α and τ of Table 8.8, the 0.3 to 0.6 ppm on the axis, the 0.18 % on p. 35, exercise 8.14. I did recompute by hand the steel sum, the aluminium sum, Tables 8.3, 8.4 and 8.7, the example numbers and most exercise answers; they agree within rounding.
- Material values and the literature.
