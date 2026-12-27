# Chapter 22: student review

Read once, printed pages 7–47 (printed page = image number − 1). All page numbers below are the printed ones.

**Counts:** WRONG 0 · MISLEADING 4 · UNCLEAR 12 · WISH 6.

**Verdict:** I could follow the design as a chain up to the shape of the coils (22.2 → 22.6). The chain weakens in 22.7 and
22.8: I am shown margins and stresses, but never told what value would be good enough, so nothing is *decided* there.
The question about the energy is answered clearly, but its answer is given away six pages early.

## 1. The story in six sentences

1. Hadi needs the stored energy of a 3 T, 500 A magnet, and the answer depends on the coil shape, so we must design the coils first.
2. A plain solenoid of 1.6 m is 4000 times too inhomogeneous, and length alone would need 15 m.
3. The error in the sphere can be written as a few numbers (Z2, Z4, …), and rings at well-chosen places cancel them.
4. A computer turns this into eight real coils with the least wire, including two with opposite current that hold back the stray field but weaken the centre and cost wire and energy.
5. The wire sees 5.1 T, not 3 T, and carries large forces; it works at 67 % of its limit on the load line.
6. The energy is 11.1 MJ, three times Hadi's estimate, because two thirds lies outside the bore; L is 88 H and charging takes 1.2 h at 10 V.

**Breaks in the story**
- p. 23 states 11.1 MJ before Hadi's question is taken up again on p. 29 (M1).
- p. 19 chooses 160 cm because of the peak field, which is defined only on p. 24 (U5).
- The dashed arrow in figure 22.1, «اگر حاشیه کم باشد، شکل عوض می‌شود», is never used or closed (M2).
- The note of 50 H is never explained: 30 is Hadi's kind of error, 40 is a 1.5 T magnet, 50 only gets «هیچ کدام … درست نیست» (p. 38).

## 2. Lessons

| Lesson | Idea as I understood it | Opening question answered? | First stop | Something new, or repeat? |
|---|---|---|---|---|
| 22.2 Solenoid | Ends weaken the field as z²; length helps as the 4th power but not enough | Yes | p. 10: 2.6 % on the axis, then 39 000 ppm in the sphere, no reason yet | New: any length and radius |
| 22.3 Harmonics | In an empty symmetric sphere the field is a sum of fixed shapes; the axis gives all coefficients | Yes | p. 11: why «فقط می‌تواند چنین جمعی باشد» | New: rescale Zn to another sphere |
| 22.4 Rings | Near and far rings have opposite signs in Z2; N pairs cancel 2N−1 terms | Yes | p. 15: first row of table 22.3 | New: example 22.1 |
| 22.5 Optimisation | Unknown currents in fixed cells make a linear problem; the answer is separate blocks | Yes | p. 17: volume called linear although currents can be negative | Mostly repeat; I cannot do it myself |
| 22.6 Shielding | Moment grows as a², centre field falls as 1/a, so a large opposite coil cancels the first and not the second | Yes, the best lesson | p. 21: where m = 4.96×10⁶ comes from | New: example 22.2 |
| 22.7 Load line | The wire sees its own peak field, and that field rises with the current | Yes | p. 26: the temperatures in table 22.7 | New for the load line; no for temperature |
| 22.8 Forces | Bz pulls the wire outward (JBr), Br pushes coils along the axis | Partly: where the force comes from yes, what holds it only «قالب» | p. 28: 243 beside 32 in one row | New: free-turn stress |
| 22.9 Energy | Count the energy in all space; L follows from W and I | Yes | p. 30: M with i = j | New: L and charging time |
| 22.10 Build errors | A millimetre costs hundreds of ppm, so shimming is needed | Yes | p. 33: «یک ستون را نگاه کنیم», but no matrix is printed | Repeat |
| 22.11 Finite elements | A second method that shares nothing with the first; trust the trend with mesh size | Yes | p. 35: equation 22.13 | Repeat |

## 3. Guesses, self-tests, exercises: what happened when I tried

**Guesses (3)**
- p. 8, length of the solenoid: I said 6 m, **wrong**. I had no way to estimate: the radius is not given in the box, and the 4th-power rule comes two pages later. It was a lottery.
- p. 17, distribution of the current: right (separate groups), prepared by lesson 22.4. But I also expected partly filled cells, and why cells are full or empty is never explained.
- p. 29, share of the energy outside: right, but **only because p. 23 had already printed 11.1 MJ** and the line above the box prints 3.85 MJ.

**Self-tests (30).** All answerable from the text except one half miss: 22.8 no. 2. I said "large radius"; the answer also
wants «سیم‌پیچ نازک است؛ لایه‌های خارجی آن در میدان مخالف قرار ندارند». The text (p. 28) gives only the radius.
The best questions were 22.8 no. 3 (Newton's third law) and 22.10 no. 3 (uniform shrinkage): both made me think.

**Exercises (14)**
- Solved, and my numbers agree with the answers: 1, 2, 4, 6, 7, 8, 9, 10, 14. "My step" in example 22.2 also agrees (0.54, 0.48, 0.73).
- 3: **half failed**. «امکان خاموش شدن» of iron against a coil, and the energy with iron, are not in the lesson.
- 5: needs 42.58 MHz/T, which is not in this chapter. I needed another chapter.
- 11: needs torque = mB, not recalled here. Also 6.51 − 6.42 = 0.09 gives 4.5 N·m; the answer says «حدود ۵».
- 12: the number yes (8.1 MJ); in the explanation I found the shield being relatively farther, not the relatively longer main coil.
- 13: not run. The printed function has no imports and does not define `MU0` or `TWO_PI`. The hand estimate with c4 agrees (0.0496).

## 4. Findings

### MISLEADING

**M1** p. 23. Now: «انرژی میدان از ۷٫۷ به ۱۱٫۱ مگاژول می‌رسد.» Problem: this is the answer to the question of the whole
chapter, given in a bullet list. The guess on p. 29 is then no guess, and the ending has no tension. Suggested:
«انرژی میدان نیز زیاد می‌شود؛ مقدار آن را در درس هشتم حساب می‌کنیم.» Bring 7.7 → 11.1 in 22.9, after the guess.

**M2** pp. 25–28. The map (p. 7) promises: «بررسی می‌کنند که آیا سیم این میدان و این نیروها را تحمل می‌کند». The results are
67 %, 1.8 K and 80 MPa, but no lesson says what limit they must meet. For stress there is only «معمول ۵۰ تا ۱۰۰ مگاپاسکال»;
for the load line and the temperature nothing. I cannot tell a good design from a bad one, and exercise 14 asks me to
"restore the margin" without a target. Needed: one design limit for each, with its source or marked as an assumption, and one
closing sentence: accepted, the shape stays.

**M3** p. 15, table 22.3, first row. One ring pair with Z2 removed gives 40 900 ppm, **worse** than the plain solenoid of 1.6 m
(39 400, p. 10). I had just learned that removing Z2 is the goal, so I thought I had misunderstood. The text says nothing.
Suggested: «یک جفت حلقه، با آنکه جمله دوم ندارد، از سیملوله زهره بهتر نیست: جمله مرتبه ۴ آن بزرگ است. پس حذف یک جمله کافی نیست.»

**M4** pp. 16–18. Table 22.4 gives the coil space as radius 0.50 to 0.95 m, and p. 17 says the cross-section is cut into 1 cm
cells, 1200 of them. But 45 cm × 80 cm is 3600 cells. So most of the space was apparently closed to the computer
beforehand, and nobody says so. The figure caption «از میان خانه‌های آزاد» makes me believe that the computer *discovered* the two radii.
Say which cells were allowed, and why.

### UNCLEAR

**U1** p. 8, guess box: give the radius (0.55 m) and one hint, for example that at 1.6 m the deviation is 39 000 ppm.

**U2** p. 10. «انحراف قله‌به‌قله به ۳۹ هزار ppm می‌رسد» directly after 2.6 % on the axis. The reason (weaker on the axis, stronger in the
middle plane, factor 1.5) comes on p. 12. Add: «دلیل این اختلاف در درس بعد می‌آید.»

**U3** p. 11, equation 22.3. The sum is stated, not derived; the appendix (p. 44) also just says which solutions exist. I accept
it as a fact, but the text sounds as if I should see it. Say openly that this is a known result, and check P2 once:
r²P2 = z² − (x²+y²)/2, whose Laplacian is 2 − 1 − 1 = 0. That one line would convince me.

**U4** p. 17. «حجم سیم نیز جمع خطی اندازه مجهول‌هاست». An absolute value is not linear. One sentence is missing (each cell gets two
non-negative unknowns, one for each direction). It is also not said why the best answer has full or empty cells.

**U5** p. 19, figure 22.6. The peak field on the conductor is used to choose the length, but is defined on p. 24. I could not judge
whether 5.1 T or 6.2 T matters. Either move the figure to the end of 22.7, where it would use the arrow of figure 22.1, or add one sentence here: more field, less critical current.

**U6** p. 21. m = 4.96×10⁶ appears from nowhere. The product 5.5×10⁶ × π × 0.536² gives it, but 5.5 million is on p. 23 and
0.536 is further down the page. Show the product. «شعاع مؤثر» is not defined.

**U7** p. 21. *m* is the moment in equation 22.6 and the index of the main coil in equation 22.7, a few lines apart; in example 22.1 it is the index of the solenoid. *s* is the shield, a distance (p. 14, p. 15) and the second.

**U8** p. 21, table 22.6. The demand was «درون ۵ × ۳» (table 22.4, five pages back). Nobody says that 4.7 and 2.7 satisfy it. Add the sentence; this is a decision being closed.

**U9** p. 26, table 22.7. I cannot reproduce any temperature: no formula, no curve at a second temperature. Even 6.0 − 4.2 = 1.8 is not
written. A second critical curve, at 6.0 K, through the working point in figure 22.9 would show the idea in one look.

**U10** p. 28, table 22.8. Main coil 3 has the greatest free-turn stress (243) and the smallest mean (32). This is the most interesting row
and is not discussed. One sentence: its outer layers sit in opposite field and are pushed inward.

**U11** p. 33. «یک ستون را نگاه کنیم» but no matrix is shown, and the figure gives peak-to-peak values, which cannot simply be added. Print a small table: one row per harmonic, two or three columns.

**U12** p. 35, equation 22.13. «می‌توان نشان داد» for a quantity I have never seen; why the minus sign? This was my weakest page. Give a
one-variable picture (a spring with a weight: ½kx² − Fx is least at equilibrium), or drop the formula and keep the sentence.

### WISH

**H1** p. 7: 2 × 3.7 / 0.25 gives 29.6, so I got 30, not 29. The 3.65 behind it appears only on p. 29. Write 3.65 here too.

**H2** p. 18: the shield runs from 24 to 80 cm in step one and from 41 to 80 cm in the final design. Say why.

**H3** p. 24: why the *end* coils have the strongest field is not said (most ampere-turns, no neighbour on one side).

**H4** pp. 31, 38: 10 V is chosen without a reason. What charging time does the group accept? With a limit it would be a decision.

**H5** p. 30: say that M with i = j is the self-inductance of a ring.

**H6** pp. 36–37: the self-test box breaks over the page, with one line on the next page. Pages 18 and 22 are half empty.

## 5. Derivation lines I could not get from the one before

- p. 11, equation 22.3 (U3) and p. 35, equation 22.13 (U12).
- p. 21, the value of m (U6); p. 26, the sharing temperatures (U9).
- p. 14, step 4: works, but the missing link is that the z² term of the expansion is g″z²/2. Add it.
- All others I could follow with a pencil: g″ on p. 14, the half-turn on p. 27, and derivations 1, 2, 4 and 5 (pp. 43–45). Derivation 5 (energy from forces) is beautiful.

## 6. Where numbers hide the idea

- **p. 19, table 22.5**: positions to 0.1 mm, while p. 34 says that 0.05 mm errors already spoil the result. Figure 22.5 had already told me the shape. Keep the table for the data section, or keep only turns and kilometres here.
- **pp. 24–25**: 4.785, 0.532, 2847, 1514, 744, 7.62 within one page. The idea is only "one fifth → one third → two thirds". Put these three fractions in one line at the end.
- **p. 28, table 22.8**: four columns, and the text uses two. The column on metal adds only the 80.
- **p. 32, table 22.10**: six magnets for the sentence "11 MJ is reasonable". Three rows would do.
- **p. 12, Zn of the final design**: here the numbers *help*, because Z8 against Z10 shows the compromise.

## 7. Motivation; what could be shorter

- **High**: pp. 7–10 (15 m is a real surprise), 21–23 (shielding), 25 (load line), 29–30.
- **First drop**: p. 17 to p. 20. A method I cannot try, then a long table, then a box with singular values. The box on p. 20 can go or shrink to two sentences.
- **Second drop**: pp. 28–29. Magnetic pressure repeats the force without a new use; it only leads over to 22.9. Shorten to two sentences.
- **Third drop**: pp. 35–36. After «پاسخ هادی آماده است» (p. 32) I felt finished. As a student with little time I would have **stopped reading at p. 35**. The idea of lesson ten (check with a method that can disagree, watch the trend) needs one page, not two.
- Repeated: "two thirds outside the bore" (figure 22.11, p. 30 text, key idea, summary) and the 40 H note (pp. 32, 38).

## 8. Can I follow the design as a chain of decisions?

| Decision | Reason given? | Closed against the demand? |
|---|---|---|
| Several coils, not one solenoid | Yes | Yes |
| Inner radius 50 cm, outer 95 cm | Inner yes; outer only "larger cryostat" | – |
| 500 A, 3 × 1.75 mm wire | No, assumed (said so on p. 45) | – |
| Length 160 cm | Yes, but with a quantity not yet explained | Half |
| Opposite coil outside | Yes, very clear | Not said (U8) |
| One wire type for all coils | Yes, simplicity | No limit given (M2) |
| Stress and axial force | Shown | No limit given (M2) |
| 10 V supply | Result shown | No demand given (H4) |

A small table like this, growing or repeated at the end of 22.8, would make the chain visible. The specification sheet
(table 22.13) lists results without the demands beside them; one more column, «خواسته», would do most of the work.

## 9. The ten changes that would help most

1. Give a limit for load line, temperature margin and stress, and close each decision (M2).
2. Remove 11.1 MJ from p. 23 (M1).
3. Add the column «خواسته» to table 22.13.
4. Explain the first row of table 22.3 (M3).
5. Say which cells were allowed (M4), and repair "linear" for the absolute value (U4).
6. Make the first guess guessable (U1).
7. Move the length trade-off after the load line (U5).
8. Second temperature curve in figure 22.9 (U9).
9. Shorten 22.11 and replace or explain equation 22.13 (U12).
10. Show where m comes from and use another index for the main coil (U6, U7).

## 10. What I could not check

The computed results (final design, stray field, peak field, energy, random errors), the literature values, exercise 13 with the
program, and whether chapters 7 and 21 really contain what is recalled (mutual inductance, Laplace for Bz, the fit for Jc). In the draft these
references print as `?@sec-…`.
