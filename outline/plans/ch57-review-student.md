# Chapter 57, student review

Read once, in order, from `_render/accept-ch57/p-p08` to `p-p44`. Page numbers are **image numbers**; printed page = image minus 1.
Every guess, self-test and exercise was done before its answer page. An AI in the student's role: this finds gaps, it does not prove that people learn.
Persian quotations were typed from the page images; small spelling differences from the source are possible.

**Counts:** WRONG 1, MISLEADING 2, UNCLEAR 8, WISH 5.

## Findings

**W1 (WRONG)** p36, example 57.2. Now: «√(0.20² + 0.10²) = 0.23 دسی‌بل». Problem: with the printed numbers the root is 0.224, so 0.22. How I know: pencil. (With unrounded shares, 0.200 and 0.104, it is 0.225, which is probably where 0.23 comes from.) A student who checks this line, in a chapter about doubt, thinks they made a mistake. Corrected: «روی هم √(0.200² + 0.104²) = 0.23 دسی‌بل», and in the sentence before it «سهم ۰٫۱۰۴».

**M1 (MISLEADING, safety)** p21, test of the cable. Now: «آزمون آن ساده است: سیم‌پیچ را بردارید و انتهای کابل را باز بگذارید. همه موج باید برگردد.» Problem: one page earlier the danger box says that an RF amplifier must never feed an open output or a disconnected cable. Here I am told to do just that, and the sentence does not say with which source. How I know: this was the only place where the book itself told me to do something it had just forbidden. Corrected: «آزمون آن، فقط با موج بسیار ضعیف خود تحلیلگر، ساده است: سیم‌پیچ را بردارید و انتهای کابل را باز بگذارید. همه موج باید برگردد. این کار را هرگز با تقویت‌کننده فرستنده نکنید.»

**M2 (MISLEADING)** p28, equation 57.14. Now: «فرض کنید همه تصویر t در ضریب g_t ضرب شده باشد», then `I₂ − I₁ = S(g₂ − g₁) + (n₂ − n₁)`. Problem: if the whole image is multiplied, the noise is multiplied too, but the equation multiplies only S. The answer on p39 (57.10, no. 1) says that the noise of the second image grows by 5 percent, so the equation and the answer disagree. Corrected, after the equation: «نوفه هم در همان ضریب ضرب می‌شود، ولی ضریب فقط یکی دو درصد با ۱ فرق دارد؛ پس تغییر نوفه را در این رابطه کنار گذاشته‌ایم.»

**U1 (UNCLEAR, the most important for the story)** p30, second prediction. Now: «نوسان نزدیک ۱٫۷ درصد می‌ماند», then «نتیجه ۱٫۷۰ درصد است». Problem: the chapter promises predictions written before looking, but nothing says where 1.7 comes from. I expected "stays near 1.96". It looks copied from the result, exactly at the decisive step. It can be had from Maryam's number: √(1.96² − 1.01²) = 1.68. Corrected: «اگر همه پیکسل‌های یک تصویر با هم بالا و پایین بروند، میانگین‌گیری فقط نوفه مستقل را کم می‌کند. مریم این نوفه را 1/99، یعنی ۱٫۰۱ درصد، یافته است. پس باید √(1.96² − 1.01²) = 1.68، یعنی حدود ۱٫۷ درصد، بماند.»

**U2** p30 against p31 and p34. "Independent" gives 0.10 percent on p30 and 0.05 percent on p31 and p34. I went back to look for an error. Reason: the first divides all of Niloofar's 1.96 percent by 20, the second only the 1 percent noise. Add on p31: «این عدد نصف ۰٫۱۰ درصد پیش‌بینی قبلی است: آنجا همه نوسان ۱٫۹۶ درصدی را مستقل فرض کرده بودیم، اینجا فقط نوفه یک درصدی مانده است.»

**U3** p12, budget table, repeat reading. Ten readings are mentioned, but the share uses 0.50 percent and not 0.5/√10. The lesson just before taught me to divide by √n, so I thought the table was wrong. If 8.1 V is a single reading, say so: «۸٫۱ ولت یک خواندن است؛ ده خواندن پیشین فقط پراکندگی را نشان داده‌اند. پس اینجا بر √10 تقسیم نمی‌کنیم.»

**U4** p15, `1/√(2(n−1))`. The first formula I could only believe. The derivation is on p40 but p15 does not point to it (p12 does this for a/√3). Same for `0.35/B` on p17. Add «(اشتقاق در بخش 57.18)» to both.

**U5** p21–22, equation 57.10. D, T and S are each named in half a line, then the formula comes with no reason for its denominator, and it is not in 57.18 either: only solving it is. Suggested: «بخشی از موج برگشته از درگاه دوباره به سوی جسم بازمی‌تابد و باز برمی‌گردد: Γ + SΓ² + S²Γ³ + … = Γ/(1 − SΓ).»

**U6** p32–33, equation 57.16 and table 57.10. The formula is given without a reason or a pointer, and the table goes from pixel size to signal without the link k = 1/(2 × pixel size). Without it I could not make one row. Add: «در لبه فضای k، k = 1/(2Δ) است؛ پس x = πr/Δ.»

**U7** p25, self-test 2 («چرا نمی‌توان همیشه باریک‌ترین پهنا را به کار برد؟»). The lesson never says that a narrow filter is slower. I guessed "it takes longer" without a reason; the answer (p39) brings the slow sweep as new. Add to «پهنای صافی»: «صافی باریک‌تر دیرتر پاسخ می‌دهد، پس جاروب طولانی‌تر می‌شود.»

**U8** p25, table 57.8, column «۳ تسلا (نمونه اولیه)». Prototype of what? It is explained nowhere. Explain it in the caption or drop it.

**S1 (WISH)** p18–20. The probe goes on the coil on p18, 530 V is mentioned on p19, the danger box comes on p20. Move the 530 V bullet, or one sentence of it, to the scene: «این تمرین فقط با توان بسیار کم است؛ در پالس کامل همین نقطه ۵۳۰ ولت دارد و جای پراب معمولی نیست.»

**S2 (WISH)** p26, «صبر، هوا و لرزش». Four subjects with 109 s, 8 minutes, two hours, a gel and wave patterns: a list to believe. Keep the two waiting times and the bubble; shorten the rest.

**S3 (WISH)** p38, exercise 57.5 (coupling β, two values of Q₀). It can be calculated from the given formulas, but the last question («چه چیزی آن‌ها را از هم جدا می‌کند؟») needs the circle on the complex chart, which this chapter does not teach. Point to Ch 32 or move it.

**S4 (WISH)** p22 and p24. Figures 57.8 and 57.9 stand between the sentence ending in «:» and its equation (57.10, 57.12). I looked for the equation. Place the figure after the equation.

**S5 (WISH)** p35, the record line. The best practical item of the chapter, but only one example is given, already filled in. Give an empty line for the reader to fill in for the coil resistance.

## The special questions

**1. The opening.** Guess on p08: the gain changes from image to image, because the text says that the gain is set again before every image and the two means are 976.0 and 1003.7. So I had the suspect on the first page, but not why the difference is blind to it. That reason I could give myself on p28, after the four pixels (subtract 30, the standard deviation stays 9.13). That small table is the best explanation in the chapter. I accepted "both are right": not a trick, because the first sentence of the chapter says that the sample is followed in time, and p31 returns to it and gives a clear "no". The clue about gain is strong; a quick reader will solve half of the puzzle at once. I would keep it: the "why" still carries.

**2. The third measurement.** Before p29 my plan was "follow Maryam's 400-pixel mean through Niloofar's 100 images"; it was the same. After the chapter I can plan it, and exercise 57.8 came out right (0.85, 2.88, 35). What I could not do was predict the 1.7 (U1).

**3. The budget.** Yes, with pencil: exercises 57.1 and 57.2 were right the first time (0.0126 and 0.0116 g; 3.6 percent, current first). Only believed: the uncertainty of a standard deviation (U4), and why "all values equally likely" is a fair choice for a maker's limit. Hesitated: when to divide by √n (U3). The shared-error table on p14 is good, but I needed pencil to get 0.71 and 2.42: one worked line, «√2 × 0.50 = 0.71», would help.

**4. What I would now do differently at the bench.**

| Lesson | One thing |
|---|---|
| Oscilloscope | Compare the frequency with the bandwidth, and shorten the window to see whether the displayed frequency changes. |
| Probe | Compare the 12 pF with the circuit's capacitance first; add a second equal probe and go back to zero. |
| Network analyzer | Write the reference plane; check with a 100 ohm resistor that was not used in calibration. |
| Spectrum analyzer | Change the RBW tenfold to tell a line from noise; write the RBW beside every noise value. |
| Field probe | **None.** I learned why it differs from a current sensor, but no action I could take. |
| Phantom | Write ion, field and temperature in water; let it stand before measuring. |

**5. The two wrong decisions.** Yes. To a friend: "A machine that is really 76 sometimes reads above 80 and we take it: false acceptance. One that is really 84 sometimes reads below the limit and we send it back: false rejection. A stricter limit exchanges the first for the second; only a better measurement reduces both." The sentence about 82 («نه پذیرفته می‌شود و نه نشان داده‌ایم که دستگاه بد است») is very good. The four-to-one rule gave me nothing to use.

**6. Touching or connecting.** Three places: the open cable (M1), the probe on the coil two pages before its warning (S1), and «سیم زمین را کوتاه کنیم» on p19, which made me want to move the ground clip on a live circuit; add «با مدار خاموش». The danger box itself is clear and did not read as a permission.

**7. Where I stopped.** Slowed on p22 (three errors of the analyzer), re-read p24–25 (2.51 dB, then 1.128, then 0.52 the other way), and would have put the book down on **p26**, the list about phantoms: far from the question, nothing to calculate. The four pixels on p27 brought me back. Least missed: **57.12, the field probe**. It comes after the answer, its formula is only believed, and it gives no action. Next: the four-to-one rule, and the filter-width correction on p25.

**8. The plan from memory** (written after reading): question (which quantity, where, under which conditions); limit and the need it comes from; allowed doubt, with the decision rule before the data; instrument and method and what it cannot see; test on a case with a known answer that the method could fail; record. All six, in order, matching table 57.11.

## The story in six sentences

Two people measure SNR on the same simulated images and get 99 and 51. A number needs a stated quantity, and repeating does not remove a constant error. Each doubt becomes a share, and near a limit two wrong decisions are possible. Each instrument adds its own hidden error to the reading. Subtracting two images removes whatever moves all pixels together, so the 400-pixel mean followed in time shows a shared 1.70 percent. Both numbers are right for different quantities, the requirement concerns time, so the answer is "no" until each image is divided by the reference tube.

No contradiction in the story apart from M2 and U2. The question carries me to 57.11, but sections 57.5–57.8 (p16–25) hardly mention Maryam and Niloofar. One sentence at the start of 57.5 would help: which of these errors could have produced 99 and 51?

## Lessons

| Lesson | Idea as I understood it | First stop | New use? |
|---|---|---|---|
| 57.2 | Define the quantity; averaging keeps the constant error | none | yes |
| 57.3 | Turn limits into shares; shared errors add with sign | p12, √10 | yes |
| 57.4 | Near a limit, margin trades one mistake for the other | p15, formula | yes |
| 57.5 | A clean trace can be false | none | yes |
| 57.6 | The probe is part of the circuit | none | yes (57.4 right) |
| 57.7 | A reflection belongs to a place | p22, 57.10 | cable yes; calibration only repeat |
| 57.8 | Noise height depends on filter width; average power, not dB | p25 | yes (57.6 right) |
| 57.9 | A phantom's label holds for one field and temperature | p26 | partly |
| 57.10 | The difference cannot see a shared change | p28, noise not multiplied | yes |
| 57.11 | Region mean in time separates the two | p30, 1.7 | yes |
| 57.12 | Current sensor and field probe answer different questions | p32 | no |
| 57.13 | Question first, instrument fourth | none | yes |

Figures and words: 57.3, 57.5, 57.7 and 57.11 help before or beside their words. Numbers hide the idea on p25 (four dB corrections in two paragraphs) and p26. Too thin: 57.10, 57.16. Too dense: p25, p26.
Guesses: 100 readings, "no, 0.565" (right); true 80 with limit 80, "50 percent" (right); cable removed, "larger" (right); the 30 units, "no share" (right). Self-tests right except the RBW one, answered without a reason (U7). Exercises 57.1–57.8 right except the last part of 57.5; 57.9 predicted, not run.

## The ten changes that help most

1. Show where the predicted 1.7 comes from (U1).
2. Say that the open-cable test is only for the analyzer (M1).
3. Explain the noise missing from 57.14 (M2).
4. Correct 0.23 (W1).
5. Say why √10 is not used (U3).
6. Explain 0.10 against 0.05 (U2).
7. Put the 530 V sentence in the probe scene (S1).
8. Point to the derivations from p15 and p17; give a reason for 57.10 (U4, U5).
9. Shorten p26 and 57.12, and give 57.12 one bench action.
10. Tie the instrument lessons to 99 and 51 with one sentence at the start of 57.5.

## Not checked

Sources and citations, the companion programs, numbers that need data from other chapters (530 V, 0.118 A, 1.14 Hz/s), the relaxivity values, and references to other chapters (they print as `?@sec-…`). Exercise 57.9 was not run. Whether real readers feel the same.
