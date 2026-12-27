# Chapter 32: student review

Read: `_render/accept-ch32/p-p08.png` to `p-p44.png`, once, in order. Page numbers are the printed ones (7 to 43).
**Counts: WRONG 2, MISLEADING 3, UNCLEAR 14, WISH 4.**

## 1. The story in six sentences

1. Hadi's tube loop beats the wire loop 1.88 times at 50 mT but only 1.01 times at 3 T, and the chapter asks why, and which radius, turns and segments each machine needs.
2. A capacitor cancels the inductance and multiplies signal and loop noise alike; a second capacitor brings the loop to 50 Ω.
3. The field per ampere, β, gives the transmit field and, by reciprocity, the signal; so SNR goes as β/√R.
4. The conductive water adds its own resistance and noise: 36 % of the variance at 50 mT and 98 % at 3 T for the tube. This explains the opening numbers.
5. Two Q measurements give the two shares on the bench, and the shares set the growth with field and the best radius (about d or 0.45d).
6. Turns change voltage and impedance and segments lower the electric field, so the answer is about 4 cm, several turns, one or two segments at 50 mT, and about 2 cm, one turn, two segments at 3 T.

**Does the opening question carry?** Yes, to p. 31. The first half is answered on p. 22, and pp. 27-28 give a real second surprise (at 3 T the radius gains 1.5 times, the tube only 1 %).

**Breaks:** the secret of the extra resistance is told before it is asked (U1); the 50 mT column of the final table does not follow from the lesson on turns (M2, M3); lesson 32.6 is a side road for this question, since the target point is on the axis.

**A third machine (my test: 0.3 T, 12.8 MHz, same point).** I got R_b ≈ 36 × 5 mΩ ≈ 0.18 Ω, tube R_c ≈ 0.03 Ω, wire R_c ≈ 0.12 Ω: mostly body noise, the tube still useful, radius between 0.45d and d and nearer the first. So source, conductor and radius: yes. Turns and segments: no, I could only copy the table (U2).

## 2. Lesson by lesson

| Lesson | The idea as I understood it | Opening question answered? | First stop or re-read | Something new, or repetition? |
|---|---|---|---|---|
| 32.2 | The capacitor enlarges signal and loop noise equally; R sets their ratio | Yes; my guess was right | p. 9, 2.129/275 = 7.7; p. 10, where 6.4 mΩ comes from | New: L, C, bandwidth. Not R of the conductor |
| 32.3 | Leave some inductive reactance, then cancel the rest in parallel | Yes | p. 11, "15 pV" of which loop? p. 12, which "real part"? | New: calculated both capacitors twice |
| 32.4 | β is geometry; β/√(2R) is field per root watt | Yes | p. 15, self-test 3 | New |
| 32.5 | The same β gives the signal; SNR goes as β/√R | Yes | p. 16, "best fit" and t_s | New |
| 32.6 | One rotating component transmits, the other receives | Only partly (W1) | p. 18, step 3 | Could calculate with it, could not explain it |
| 32.7 | Currents in the water take power, so they are a resistance and a noise source | Yes, the clearest lesson | p. 21, why the field does not depend on a | New |
| 32.8 | Two widths give the share of the body | Yes | p. 24, last paragraph | New |
| 32.9 | 7/4 or 1, and real loops lie between | Yes | p. 26, exponent 1.94 | New |
| 32.10 | The best radius depends on who makes the noise | Yes | p. 28, 1.8 cm is below the "limit" | New: did the second derivative myself before p. 28 |
| 32.11 | Turns cancel; segments lower the voltage | Yes, but see M2 | p. 30, first two paragraphs | Partly |
| 32.12 | Two equal circuits have two frequencies | Yes | none | New |
| 32.13 | Two perpendicular loops gain √2 | Yes | p. 34, "net overlap of electric fields" | Partly |

**Guesses and self-tests, answered before turning the page.** All agreed with pp. 37-38 except self-test 3 of the field lesson (U5). My "your step" gave 1.026 (book 1.03). All ten exercises agreed as far as I answered them; for turns and segments in 32.9 I only copied the table. For exercise 10 I had the direction, not the numbers.

**The two capacitors.** Yes, I could do it again: R = 4 Ω, ωL = 120 Ω at 63.9 MHz gave 23.4 and 169 pF.

**Two Q values as a recipe.** Yes, it makes sense. That only a ratio is needed is convincing, and steps 3, 5 and 7 tell me how to notice an error. Missing: why −3 dB in S21 is the 0.71 of the figure (U9).

**Where the resistance of the body comes from.** Clear: heat, then power, then R_b, then noise. One link is missing (U7).

## 3. Lines I could not get from the one before

1. p. 12: Γ = (Z − Z₀)/(Z + Z₀). **This is the first place where I could only believe.**
2. p. 12: "all the power arrives" → voltage times √(Z₀/R).
3. p. 16: standard deviation √(4k_BTR/t_s) of the "best fit".
4. p. 18, step 3: the flux as a product of two phasors. **This is the first place in the main argument where I could not follow** (U3).
5. p. 21: "E is proportional to ω and μ₀", and nothing about a.
6. p. 30: 9.1 percent (U10).
7. p. 34: the condition for independent noise.
Section 32.18, parts 2 and 3, is above my level (Bessel functions); as an appendix that is fine.

## 4. Used before explained

- p. 8, figure 32.2: ω, k_B, T_c, T_b are not in the caption. The words come before the other figures; no other figure is too early.
- p. 11-12: 15 pV and 0.0138 Ω, explained on p. 16 and p. 22 (U4).
- p. 12: «عدد نوفه». p. 24: «سیم لیتز». p. 34: «حلقه‌ای به شکل عدد 8 با میدان مماسی».

## 5. Repetition, too thin, too dense

- **Too thin:** resistance of the conductor (p. 10); why reception uses the opposite component (p. 18); how to choose turns and segments (pp. 30-31); figure-of-eight loop (p. 34).
- **Numbers hide the idea:** p. 24 last paragraph; p. 30 second paragraph; p. 26 the three measured results.
- **Repetition:** no disturbing one.
- **Supplementary lessons:** 32.13 belongs to the story, because it uses the two rotating components. 32.12 starts without a reason (S1).

## 6. Where I would have stopped

At p. 18. Three numbered steps end in "transmit with one, receive with the other", and I do not see why nature does this. The bold sentence after it asks me to remember, not to understand. Second place: p. 24, last paragraph.

## 7. The ten changes that would help most

1. W1, why the picture is lopsided. 2. U3, why reception takes the other component. 3. M1, which real part. 4. M2 and M3, the turns. 5. U2, a rule for a third machine. 6. U1, keep the secret. 7. U4, the 15 pV. 8. U6, calculate one conductor resistance. 9. U8 and U11, the two unexplained surprises (0.0050; 1.8 cm). 10. W2, the units.

## Findings

### WRONG

**W1 (WRONG)** p. 19. Now: «تصویر نیلوفر نامتقارن می‌شود چون سیگنال به هر دو بستگی دارد: زاویه چرخش از $B_1^+$ و وزن دریافت از $B_1^-$.»
Problem: the two maps are mirror images, so with a small flip angle the signal follows the product $B_1^+B_1^-$, and that product is **symmetric**. Dependence on both is then the reason for symmetry. The lopsided picture needs the sine of a flip angle that is not small.
How I know: table 32.4 gives 2.67 × 1.59 at y = +3 and 1.59 × 2.67 at y = −3. With 90° on the axis the angles are 96.9° and 57.7°, and sin × receive gives 1.58 and 2.26.
Corrected: «دو نقشه تصویر آینه‌ای هم‌اند. اگر زاویه چرخش کوچک باشد، سیگنال با حاصل‌ضرب $B_1^+B_1^-$ متناسب است و این حاصل‌ضرب در دو سو یکی است: $2.67\times1.59$. پس تصویر تقریباً متقارن می‌ماند. ولی سیگنال با سینوس زاویه چرخش متناسب است، نه با خود زاویه. نیلوفر روی محور پالس ۹۰ درجه داده است. در $y=+3$ زاویه ۹۷ درجه و در $y=-3$ زاویه ۵۸ درجه است. سینوس‌ها $0.99$ و $0.84$ هستند و پس از ضرب در حساسیت دریافت، $1.58$ و $2.26$ به دست می‌آید: سوی $y=-3$ حدود ۱٫۴ برابر روشن‌تر است.» The scene on p. 17 must then say that the pulse is 90° on the axis.

**W2 (WRONG)** p. 9 and p. 37. Now: «$2.129/275 = 7.7$ کیلوهرتز» and «$2.129/90 = 24$ کیلوهرتز».
Problem: 2.129/275 is 0.0077. The megahertz became kilohertz inside the equation.
Corrected: «$2129/275 = 7.7$ کیلوهرتز» and «$2129/90 = 24$ کیلوهرتز».

### MISLEADING

**M1 (MISLEADING)** p. 12 and the key idea on p. 13. Now: «$C_t$ مقدار $X$ و از راه آن **بخش حقیقی** را تعیین می‌کند. $C_m$ بخش موهومی را صفر می‌کند.» and «$C_t$ مقاومت دیده‌شده در ورودی را به ۵۰ اهم می‌رساند».
Problem: figure 32.3 shows the opposite. There $C_t$ moves the point vertically at a real part of 13.2 Ω, and $C_m$ carries it to 50 Ω. The sentences are true only for the real part of the **inverse** of the impedance, and that word is missing.
Corrected, p. 12: «$C_t$ مقدار $X$ را تعیین می‌کند و با آن بخش حقیقی **وارون امپدانس** را به $1/Z_0$ می‌رساند. $C_m$ بخش موهومی همین وارون را حذف می‌کند. در نمودار امپدانس (شکل 32.3)، بخش حقیقی فقط در گام دوم از ۱۳٫۲ به ۵۰ می‌رسد، ولی مقصد آن را $C_t$ از پیش تعیین کرده است.»
Corrected, p. 13: «در این مدار، $C_t$ بخش حقیقی وارون امپدانس را به $1/50$ می‌رساند و $C_m$ بخش موهومی آن را حذف می‌کند.»

**M2 (MISLEADING)** p. 31, table 32.9, column 50 mT. Now: «لوله یا لیتز»، «چند دور، در حد ده»، «سود ۱٫۹۷».
Problem: 1.97 is the result for **one** turn of 6 mm tube. Ten turns of that tube are not "the same copper surface". The table reads as if ten turns give 1.97. It also does not say why several turns, although the lesson has just shown that N cancels.
Corrected note under the table: «سود ۱٫۹۷ برای لوله تک‌دور حساب شده است. چند دور با همان سطح مس این عدد را بهتر نمی‌کند؛ فقط مقاومت لحیم را بی‌اهمیت و خازن را کوچک می‌کند.»

**M3 (MISLEADING)** pp. 29-30. Now: «تعداد دور حذف می‌شود» and then «نسبت سیگنال به نوفه با افزایش تعداد دور نخست زیاد و سپس کم شد».
Problem: the first says that turns do not matter, the measurement says that they do. The fixed copper surface is the condition, but the reader is not told what happens without it.
Corrected, before the measurement (the writer should check in the source that the wire was the same): «اگر سیم را عوض نکنیم و فقط دور بیفزاییم، سطح مس هم زیاد می‌شود: $R_c$ حدود $N$ برابر است، نه $N^2$ برابر. پس تا وقتی نوفه سیم‌پیچ غالب است، نسبت سیگنال به نوفه با $\sqrt N$ بهتر می‌شود. این سود از مس بیشتر است، نه از خود دورها، و اثر مجاورت سرانجام آن را از میان می‌برد.»

### UNCLEAR

**U1** pp. 11, 15, 16. On p. 11 the loop near the tank has 13.2 Ω, and p. 15 says «این توان اضافی در آب نمک … گرما می‌شود». On p. 16 the text then makes a mystery: «چیزی دیگر مقاومت می‌افزاید». The reader already knows. Take the water out of p. 15: «تفاوت از مقاومت است، که حدود هزار برابر شده است. اینکه این مقاومت از کجا می‌آید، پرسش بخش 32.7 است.»

**U2** p. 31. No rule for a third machine. Ready to paste after table 32.9: «**برای دستگاهی دیگر.** (۱) $R_c$ و $R_b$ را حساب کنید یا از دو $Q$ بیابید. (۲) اگر $R_c$ غالب است شعاع را نزدیک $d$ و اگر $R_b$ غالب است نزدیک $0.45d$ بگیرید. (۳) تا وقتی طول کل سیم بسیار کوتاه‌تر از طول موج است و خازن تشدید از ظرفیت ناخواسته بسیار بزرگ‌تر است، می‌توانید دور بیفزایید. (۴) محیط را چنان تقسیم کنید که هر قطعه کوتاه‌تر از حدود یک‌بیستم طول موج باشد؛ آنگاه افت جریان کنار خازن حدود یک درصد یا کمتر است.» Check: 1 − cos(π/20) = 1.2 %; the chapter's own choices are λ/30 and λ/37.

**U3** p. 18, step 3. Now: «هنگام دریافت، شار $B_xM_x + B_yM_y$ است. … پس دامنه شار با $|B_x+iB_y|$ متناسب است.» I could not see why phasors may be multiplied here, nor why reception takes the *other* component. Say that this is reciprocity in phasor form (part 3 of section 32.18), and add a picture with two loops: «دو حلقه عمود بگیرید. برای فرستادن، یک کابل جریان حلقه $y$ را ۹۰ درجه جلو می‌اندازد ($B_y=iB_x$) و میدان با اسپین‌ها می‌چرخد. هنگام دریافت، مغناطش ساعت‌گرد خودش در حلقه $y$ ولتاژی می‌سازد که ۹۰ درجه جلوتر است. همان کابل ۹۰ درجه دیگر می‌افزاید؛ اختلاف ۱۸۰ درجه می‌شود و دو ولتاژ یکدیگر را حذف می‌کنند. پس آرایشی که بهترین فرستنده است، در دریافت چیزی نمی‌شنود.»

**U4** p. 11. Now: «نوفه حلقه ۱۵ پیکوولت در ریشه هرتز است و نوفه پیش‌تقویت‌کننده آن را می‌پوشاند.» Which loop, which machine? Table 32.1 has 8.8 mΩ, which gives 12 pV. The 0.0138 Ω of p. 12 is also unexplained there. The noise of the preamplifier has no number, so "covers" cannot be judged. Corrected: «در دستگاه رومیزی، مقاومت کل حلقه لوله‌ای کنار مخزن ۱۳٫۸ میلی‌اهم است (بخش 32.7) و نوفه آن ۱۵ پیکوولت در ریشه هرتز. نوفه یک پیش‌تقویت‌کننده خوب ۰٫۳ تا ۰٫۵ نانوولت در ریشه هرتز است، یعنی بیش از ۲۰ برابر، و آن را می‌پوشاند.» (0.3 to 0.5 nV is my value from the 0.5 to 1.2 dB on p. 12.) Also define «عدد نوفه» on p. 12 in one clause.

**U5** p. 15, self-test 3. Now: «حلقه را از مخزن ۲ سانتی‌متر دور می‌کنیم.» I read "to a distance of 2 cm" (d = 6) as well as "2 cm further" (d = 7). Corrected: «حلقه را ۲ سانتی‌متر دیگر از مخزن دور می‌کنیم.»

**U6** p. 10. 6.4 mΩ appears without calculation, although everything later depends on R_c. Add: «برای لوله در ۲٫۱۲۹ مگاهرتز عمق پوستی ۴۵ میکرومتر است. جریان از نواری به طول $2\pi a$، پهنای $2\pi r_w$ و ضخامت $\delta$ می‌گذرد: $R=\dfrac{a}{\sigma r_w\delta}=\dfrac{0.05}{(5.8\times10^7)(0.003)(45\times10^{-6})}=6.4$ میلی‌اهم.»

**U7** p. 21. Now: «$E$ با $\omega$ و $\mu_0$ متناسب است … و حجمی که میدان در آن قوی است با $a^3$.» I expected E to grow with a, too. Add: «$E$ کنار حلقه به شعاع بستگی ندارد: شار با $a$ متناسب است و محیط دایره هم با $a$.» In the same place «هندسه توان را تعیین می‌کند» can mean power; write «هندسه نما را تعیین می‌کند».

**U8** pp. 21-22. R_b is 5.6 mΩ on p. 21 and 5.0 mΩ in table 32.5, and 8.8 + 5.6 is not 13.8. Add under the table: «حتی در ۲٫۱۲۹ مگاهرتز میدان جریان‌های آب مقاومت را حدود ۱۰ درصد کم می‌کند. در عددهای فصل، مقدار کامل به کار رفته است: $8.8+5.0=13.8$ میلی‌اهم.»

**U9** p. 23, step 4. The figure has 0.71 of the current, the recipe has three decibels. Add: «سه دسی‌بل کمتر یعنی $1/\sqrt2$ دامنه، همان ۰٫۷۱ در شکل 32.8.»

**U10** p. 30. «۹٫۱ درصد»: no formula. With a cosine along 31.4 cm and λ = 2.35 m, I get 1 − cos(π × 0.314/2.35) = 8.7 %. The expert should check; print the formula beside the number.

**U11** p. 28, table 32.8. The best radius at 3 T is 1.8 cm, but the "limit" for pure body noise is 0.45 × 5 = 2.2 cm, and the tube still has 10 % coil noise, which should make it larger. No word explains it. My guess is the 1 cm gap or the full field in the water. The writer should test which, and say it in one sentence.

**U12** p. 24, last paragraph. Eight numbers in four lines, and the point disappears. Begin with the point: «حلقه بسیار کوچک حتی در ۳ تسلا هم نوفه خود را حس می‌کند.» Then only the 0.8 dB and the ratio 6. Explain «سیم لیتز» at the first use in the table: «سیم لیتز، دسته‌ای از رشته‌های نازک عایق‌دار».

**U13** p. 25. Two short places. The key idea says «نسبت دو $Q$» and then «اختلاف آن»; write «نسبت آن به $Q$ کنار بدن». Self-test 2 (equal $Q_\ell$) can be answered only if radius and L are given; add «شعاع و القاوری آن‌ها را نمی‌دانیم».

**U14** p. 32 and p. 36. (a) Text 124.4 MHz, figure −3.4 from 127.7, which is 124.3; 127.7/√1.055 is also 124.3. (b) «جنس رسانا اهمیت کمی دارد»: the chapter compared wire with tube, both copper; write «ضخامت رسانا».

### WISH

**S1** p. 32. Give lesson 32.12 a reason from p. 29: «برای دیدن ناحیه‌ای بزرگ‌تر به چند حلقه کوچک نیاز داشتیم. هادی دو حلقه …».
**S2** p. 17. The guess asks «کدام یک», but the answer is two together. Write «کدام یک، یا کدام دو با هم، تقارن را شکسته است؟»
**S3** p. 26. The exponent 1.94 after the lesson of "1" is surprising. One sentence of reason is on the same page for 127.7 MHz; repeat it there.
**S4** p. 19. Table 32.4 has y = +3 on the left, figure 32.5 has it on the right. Use one order.

## What I could not check

- The full Maxwell results (4.96 µT/A, 13.0 Ω, table 32.4, table 32.8), the sources, and the program.
- The conditions of the turns experiment (M3) and the cause of 1.8 cm (U11).
- Whether chapters 6, 7 and 11 really prepare the best-fit noise, the reflection coefficient and phasor reciprocity: I did not open them.
- Pages 38 to 43 (answers, appendix, references) were opened together; they contain no guesses. Exercises and the first self-test answers share p. 37, so my exercise answers were written with that page open; the exercise solutions are on p. 38.
