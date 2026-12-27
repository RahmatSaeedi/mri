# Ch 1, student review

Read: printed pages 7 to 55 (`_render/accept-ch01/p-p08.png` to `p-p56.png`), once, in order. Page numbers below are the
**printed** ones (image number minus 1). Guesses, self-tests and exercises were worked before the answers were opened.

**Counts: WRONG 2, MISLEADING 3, UNCLEAR 12, WISH 5.**

**Verdict.** Yes, I would go on reading the book. The question on p7 is concrete, I believed Hadi at first, and on p37 I got
a number for a place no sensor had reached, checked in a second way. Lessons 1 to 3, the search coil and the imaginary box
(p29-31) are the best parts. The risk is pages 33-36 (circulation), and pages 42-45, which are much denser than the rest.

## 1. The story in six sentences

1. Hadi has measured the field of a coil on its axis only; Zohreh's water vessel is 3 cm beside the axis, and Hadi says "write the same 1.11 mT".
2. The derivative tells how fast the axial field falls, the second derivative how that rate itself changes.
3. A search coil and the integral of its voltage confirm the sensor in an independent way.
4. No net flux can leave a closed box, so the flux that is lost along the axis must leave through the side wall: this gives the radial component, 0.250 mT.
5. No current passes through a rectangle in the air, so the circulation around it is zero: this gives the axial component, 1.054 mT.
6. The field at the vessel is 1.08 mT at 13°, so Hadi was 3 % wrong in size but clearly wrong in direction, and Zohreh moves the vessel to the middle plane.

Breaks:
- Lesson 1.6 (cable) leaves the vessel. It is well motivated by itself, but I did not know why I needed the gradient for the puzzle, and the map on p8 does not show it either: the word «گرادیان» is not in Figure 1.2.
- In lesson 1.9 the unlabelled coil in the store is a second puzzle; its algebra (p34-35) stands between me and the second law I was waiting for.
- One apparent contradiction (M1 below): the centre is a maximum on p14 and smaller than its surroundings on p38. It is resolved only on p42, in an optional lesson.

## 2. Lesson by lesson

| Lesson | The idea as I understood it | Opening question answered? | First stop or re-reading | Something new, or repetition? |
|---|---|---|---|---|
| 1.2 Derivative | The value the average rate approaches as the step shrinks | Yes: 1 mm costs 1.5 % | p9, first calculation: my number differs (W1) | New: slope at 9 cm from the table |
| 1.3 Rules | Few basic derivatives plus the chain rule give all others | Half: the student's mistake is corrected by the power rule | p12, the quotient rule has no reason and no example | New: `ln(1+x²)`, damped cosine (Ex 1.2) |
| 1.4 Taylor | Value, slope and curvature predict the neighbourhood; the error is the first term left out | Yes | p17, Eq 1.10 | New: field 1 cm from the centre |
| 1.5 Integral | Adding small changes gives the total change, whatever the speed | Yes, very well | p22, Eq 1.18 | New: there-and-back pull; not integration by parts |
| 1.6 Gradient | A vector to the fastest increase; other directions get its projection | Yes | p23, `∂r/∂x = x/r` | New: Ex 1.10 |
| 1.7 Flux | Only the perpendicular component counts; cut an uneven surface in strips | Yes | p27, cross product | New: loop in a tilted field |
| 1.8 Divergence | Net outflow of a tiny volume per volume; always zero for **B** | Yes, the best lesson | none in the box; p32 the volume symbol `d³r` | New: tests whether a field is possible |
| 1.9 Circulation | The sum along a closed path counts the current through it | Yes | p34, the half circle | Self-tests yes; the turn count I could only repeat |
| 1.10 Curl | Circulation of a tiny loop per area; zero in air | Yes, puzzle solved | p38, the paragraph that builds curl | New: field at 5 cm, 2 cm |
| 1.11 Potential (optional) | In air one function holds all three components | Yes | p42, from «دو اتحاد» on | Laplacian test yes; vector potential no |
| 1.12 Coordinates (optional) | An angle must be multiplied by a distance to become a length | Yes, nice trap (1.092 or 1.083) | p45, Eq 1.52 | Cylindrical yes; Eq 1.53 only repeated |

## 3. Guesses, self-tests, exercises: honest result

- **Guesses.** p16: I got −0.22 mT and called it impossible: right. p19: I chose the area, because the change of the field is the same: right. p29: I chose the side wall: right, but only because Figure 1.2 and the words «رو به بیرون» had prepared me; a good guess.
- **Self-tests.** All 11 sets can be done from the text. The third question of 1.8 (`(2x, −y, −z)`): I said "yes, divergence is zero". The answer on p50 adds that the curl is also zero; at that point of the chapter I had not met curl.
- **«گام شما» (p46).** Done with the hint.
- **Done from the text:** 1.1, 1.2, 1.3, 1.6, 1.8, 1.10, 1.11, 1.13, 1.14, 1.15.
- **Done, with trouble:**
  - 1.4: the lesson has no worked integration by parts and never says what happens to `t e^{-t/τ}` at infinity.
  - 1.7: `γ̄` and «در میلیون» are not explained before use; `γ̄` is first given a value in 1.8.
  - 1.9: I needed to know that "extra turns" is the integral of a frequency difference; the exercise does say so. A good exercise.
  - 1.12: «بسامد لارمور» is unknown to me; I used `ω = 2πf`, which the chapter never states.
- **Failed at first:** 1.5. It needs the box «عمیق‌تر» on p18, which I had skipped as optional, and the trick that the cubic term of cosine is zero.
- **My answer differs from the printed one:** 1.16 and 1.18 (U11, U12).
- **1.17:** computed; slopes near 1, 2 and 4 as printed. A reader who has never programmed cannot start 1.17 or 1.18; the prerequisites on p8 do not mention programming.

## 4. Lines I could not get from the line before

1. p13, Eq 1.5: the chain rule is only stated, though it is called the most important. The product rule gets a picture; this one gets none.
2. p12, Eq 1.4: quotient rule, no reason.
3. p17, Eq 1.10: "differentiate 1.7 once more" hides a product, a quotient and a second use of 1.7. It took me about eight lines. It decides the final answer.
4. p22, Eq 1.19: Simpson's 1, 4, 1 is only stated.
5. p23: `∂r/∂x = x/r`.
6. p34: `dz = a dα/cos²α`. The derivative of the tangent is not in Table 1.3.
7. p35: `z_m/√(a²+z_m²)`; I had to draw a triangle to see that it is `sin α_m`.
8. p34: from a straight cable to "all turns of a coil" (M2).
9. p38: the two pairs of sides, `−(∂F_x/∂y)ΔxΔy` and `+(∂F_y/∂x)ΔxΔy`, with no figure and no step.
10. p39, Eq 1.44: from equal integrals to equal integrands; the reason (true for every small surface) is missing.
11. p40: 4.5 mT beside 3 T gives 3.4 µT. I needed Pythagoras and a Taylor expansion of the root; neither is mentioned.
12. p45, Eqs 1.52 and 1.53: one sentence for the first, none for the second.

## 5. Findings

### WRONG

**W1 (WRONG)** p9. Now: «از ۱۰ تا ۱۲ سانتی‌متر میدان ۰٫۲۸۶ میلی‌تسلا کم شده است». Problem: Table 1.1, directly above, gives 1.111 − 0.824 = 0.287, so −14.35 and not −14.3. This is the first calculation of the book, and the reader who checks it believes the mistake is theirs. The same on p11: from the table the right-hand rate is −15.5, the text says −15.4 and Table 1.2 says −15.45; Eq 1.3 uses 0.9562 and 1.2901, which are not in the table. How I know: subtraction; the unrounded values give 0.2864. Corrected: give Table 1.1 with four decimals (1.4959, 1.2901, 1.1107, 0.9562, 0.8243, 0.5362; the coordinator should take them from the program), or put the rounded numbers of the table in all three places.

**W2 (WRONG)** p22. Now: «از هر دو در تمرین‌ها و در درس گردش استفاده می‌کنیم.» Problem: the circulation lesson uses only substitution; integration by parts occurs only in Exercise 1.4. Corrected, ready to paste: «جای‌گذاری را در درس گردش و انتگرال جزءبه‌جزء را در تمرین 1.4 به کار می‌بریم.»

### MISLEADING

**M1 (MISLEADING)** p14 and p38. p14: «میدان در مرکز بیشینه است»; p38: at 3 cm from the axis in the same plane the field is 3.35 mT, «۷ درصد بزرگ‌تر از میدان مرکز». Problem: I had learned that the centre is the largest value. The explanation is on p42, in a lesson I may skip. Corrected, p14: «میدان **روی محور** در مرکز بیشینه است»; p38, after the 7 percent: «مرکز فقط در راستای محور بیشینه است؛ در راستای عمود بر محور، میدان به سوی سیم‌ها زیاد می‌شود.»

**M2 (MISLEADING)** p34. Now: «به این ترتیب قانون آمپر … به دست می‌آید». Problem: only a long straight cable was treated, and then the law is used for a round coil. p8 says that both laws are accepted in this chapter, so this reads as a proof that is not one. Corrected, ready to paste: «این حساب فقط برای یک کابل راست بود. آزمایش نشان می‌دهد که همین نتیجه برای سیم به هر شکلی درست است. این قانون آمپر است و آن را در این فصل می‌پذیریم:»

**M3 (MISLEADING)** p38. Now: «معادله 1.41 در ۳ سانتی‌متری محور ۳٫۳۵ میلی‌تسلا می‌دهد … زهره … همین عدد را می‌نویسد.» Problem: the lesson has just taught that this equation is an approximation, but Zohreh writes its result down as the value. How I know: my own sum over pieces of the wire gives 3.373 mT, against 3.354 from Eq 1.41. Corrected: add «جمع مستقیم تکه‌های سیم ۳٫۳۷ میلی‌تسلا می‌دهد» and let Zohreh write 3.37, or write «حدود ۳٫۴ میلی‌تسلا».

### UNCLEAR

**U1** p34, «شمردن دورها»: no picture of the axis closed by a large half circle, and why every turn passes through it exactly once. This is the hardest picture of the chapter and the only one that is not drawn. Also, `1/r³` is known to me only on the axis (Eq 1.6), not along the half circle.

**U2** p17, Eq 1.10: see 4.3. Give the three steps, or put them in section 1.17 and refer to it.

**U3** p36: Eq 1.33 was derived with `B_z` uniform over each end of the box; now it is used to show that `B_z` is not uniform. I stopped and suspected a circle in the argument. p38 says "first terms" but not why the step is allowed. One sentence is enough: «تغییر B_z در عرض قوطی با ρ² متناسب است و فقط جمله‌های بعدی B_ρ را عوض می‌کند.»

**U4** p38, the paragraph that builds curl: the densest of the main path. The rectangle of Figure 1.11 had four numbered steps; the general case has two sentences.

**U5** Words and symbols used before, or without, an explanation:
- p13 `ω` and «ولتاژ القایی» (induction comes on p19); `μ₀` only as "a constant of nature";
- p12 and p14 `e` and `ln`: the number e is explained only on p52;
- p25 `B₀` in Eq 1.27;
- p27 «دستگاه رومیزی» of 50 mT, never introduced;
- p32 `d³r`;
- p39 «چگالی جریان **J**»: no meaning, no unit, though Eq 1.44 and Example 1.2 depend on it;
- p45 the unit vectors `ρ̂`, `φ̂`;
- p46 «کدگذاری می‌کند»; p48-49 `γ̄`, «اسپین», «لارمور», «در میلیون».

**U6** Letters with several meanings: `r` is the distance from the cable (p23-34), then the distance from the origin (p44), while the distance from an axis has become `ρ` and the cable is rewritten with `ρ` on p45; `A` is area, start of a path, vector potential and, in the program, the radius; `θ` is the angle between two vectors, the angle of the field and the spherical angle. One sentence on p30 would solve the worst case (`r` and `ρ`).

**U7** p22, Eq 1.18: two rules, no example. Too thin to use. One line, `∫ z(1+z²)^{-3/2} dz`, or the integral of Exercise 1.4 done here, would make it usable.

**U8** p13, Eq 1.5: give one sentence of reason, for example two gears, or «اگر w سه برابر x و y دو برابر w تغییر کند، y شش برابر x تغییر می‌کند».

**U9** p7 and p13: 100 turns appears only inside Figure 1.1. On p13 `NI = 500` made me turn back. The text of p7 says 5 A and 10 cm; add «۱۰۰ دور».

**U10** Exercise 1.5 depends on an optional box; say so: «(به کادر «خطای تضمین‌شده» نیاز دارد)».

**U11** Exercise 1.16 (p49, answer p51): the quadratic has two roots, 0.020 m and 0.494 m. The answer gives only the first and says nothing about the second, which is real: far from the coil the angle is below 5° again. Corrected, ready to paste: «ریشه دیگر، ۰٫۴۹ متر، نیز درست است: دور از سیم‌پیچ زاویه دوباره کم می‌شود، ولی آنجا میدان بسیار ضعیف است.»

**U12** Exercise 1.18 (p49, answer p51 «حدود ۴ سانتی‌متر»): "the error of the two relations" can mean the length of the difference vector or the error of the size. With the first I get 1 % at 4.0 cm, with the second at about 4.5 cm. Say in the exercise which one is meant.

### WISH

**H1** Example 1.3 (p47) is the self-test of p40 again: the same `z = 5 cm`, 3 cm in place of 2 cm. By then I had done it. Another coil radius or the opposite question (where is the angle 10°?) would be new.

**H2** Show the gradient in the map on p8, or say in one sentence in 1.6 where it returns.

**H3** p53, Eqs 1.55 and 1.56, belong where they are used (Ch 7). As a first-chapter reader I skipped them.

**H4** p15, automatic differentiation: a chapter 47 matter; I gained nothing from it here.

**H5** Say on p8 that Exercises 1.17 and 1.18 need a little programming and may be left for later.

## 6. Repetition, too thin, too dense, what can go

- **Repetition:** the solution of the puzzle is told on p37 and again on p47; as a summary that is fine. H1 is the only real repetition.
- **Too thin:** Eq 1.18, Eq 1.19, chain rule, current density, Eqs 1.52 and 1.53.
- **Too dense:** p34-35, the curl paragraph on p38, p42-43 (Laplace, two identities, vector potential, regions with holes and Helmholtz in less than two pages).
- **Can be left out without loss for a first reader:** the automatic differentiation box (p15), Helmholtz (p43), Eq 1.53 (p45), Eqs 1.55 and 1.56 (p53). The remark on cable coordinates and the disc average should stay.

## 7. Where I would have stopped reading

- Not in lessons 1.2 to 1.8.
- p34-35: the most likely place. Half circle, tangent substitution and the 97 % correction come together. What kept me going was the sentence on p35, «این همان قانون دومی است که کم داشتیم».
- p42: I would have closed the optional lesson after the 7 percent paragraph. Because p8 says that it is optional, this did no harm.

## 8. The ten changes that would help most, in order

1. A figure for the half circle and the turns (U1), with the tangent substitution in smaller steps or moved to 1.17.
2. Make Table 1.1 agree with the first calculations (W1).
3. Curl in numbered steps like Figure 1.11 (U4).
4. Say honestly that Ampère's law is accepted for a coil (M2).
5. The steps of Eq 1.10 (U2).
6. "Maximum along the axis only" (M1), and 3.37 or "about 3.4" on p38 (M3).
7. One sentence on why Eq 1.33 may be used in lesson 1.10 (U3).
8. A reason for the chain rule and one example for Eq 1.18 (U7, U8).
9. Explain **J**, `B₀`, `ω`, `γ̄`, and announce the change from `r` to `ρ` (U5, U6).
10. Repair Exercises 1.5, 1.16 and 1.18 (U10-U12).

## 9. What I could not check

- The reviewer is a language model reading as a school leaver. "Failed" and "stopped" mark places where the text does not supply what is needed; they are not observations of a real student.
- The companion program was not opened. My numbers for M3, U11, U12, Table 1.5 (agrees), Table 1.6 (agrees) and Exercise 1.17 (agrees) come from my own short calculation, partly after the listing on p55.
- References to other chapters print as `?@sec-…`; not counted. The two sources on p55 were not opened.
