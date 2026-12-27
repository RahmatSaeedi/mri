# Chapter 5, student review

Read once, printed pages 7–49 (page numbers below are the ones printed at the foot). Guesses, self-tests and exercises were
done before looking at the answers. The simulation exercise and the numbers marked "recomputed" were checked with a short
program of my own.

**Counts:** WRONG 1, MISLEADING 3, UNCLEAR 9, WISH 5.

**Verdict on the opening question.** The warm sheet did carry me to the last main lesson, and the answer (p. 34, «حسگر حدود ۹۰
ثانیه دیر خبر می‌دهد») was worth waiting for. The hook «۷۸۲ درجه کمتر» is excellent, and p. 33 resolves it completely. The thread is lost
once: from p. 14 to p. 19 (platform, damper, shaker) the sheet is absent, and nothing learned there is used to solve it.

## 1. The story in six sentences

A sensor sits behind 10 mm of plastic, and Hadi asks how late it reports a hot coil. Zohreh's finer grid gives nonsense and
her coarser grid gives believable numbers. First we learn to turn "in minus out" into an equation and solve it with a time
constant. When no formula exists we step, and halving the step tells us the error. A step that is too long does not give a
poor answer but a growing one, and the fastest mode sets the limit even when it is invisible. The sheet has many modes, the
finest zigzag of the grid is the fastest, so 10 s was too long for 1 mm layers; the refined answer is about 90 s.

Breaks: (a) the platform, pp. 14–19; (b) the 3 mm result on p. 41 (M1).

## 2. Lessons

| Lesson | The idea as I understood it | Question answered? | First stop or re-read | New use or repetition |
|---|---|---|---|---|
| 5.2 building | Rate = in − out; needs a starting value | yes | none | New: wrote the tank equation |
| 5.3 first order | Distance to the final value decays; τ = C/a | yes | p. 13 «ورودی متغیر» | New: cooling from 60 K, exercise 5.2 |
| 5.4 damping | Roots of a quadratic tell decay and oscillation | yes | p. 15, from roots to motion (U1) | Read roots: yes. Get the curve or table 5.3: no |
| 5.5 resonance | Steady motion has the force's frequency; peak 1/(2ζ) | yes | p. 17 «پس جواب آن جمع دو بخش است» | New: ζ ≥ 0.25, exercise 5.5 |
| 5.6 stepping | Hold the slope; halve the step to see the error | yes | p. 22, eq. 5.13 (U2) | New: exercise 5.7 |
| 5.7 stability | Each step multiplies by g; \|g\| > 1 grows | yes | p. 24, left figure (U5) | New: h = 4 s, τ = 3 s |
| 5.8 stiff | The fastest mode limits the step after it has died | yes | p. 26, two meanings of v (U3) | New: exercise 5.10 |
| 5.9 diffusion | Curvature drives change; time goes as L² | partly, by design | p. 31, why a sine (U4) | New: 20 s → 180 s |
| 5.10 grid | New value is a weighted mean only if r ≤ 1/2 | yes, fully | none | New: could write the program |
| 5.11 implicit | Stable at any step is not the same as right | yes | p. 35, von Neumann | Mostly repetition |
| 5.12 Laplace | Every value is the mean of its neighbours | yes | p. 39, finite elements | Laplace: new. Finite elements: only repeat |

## 3. Guesses, self-tests, exercises

- **Guess p. 14 (three dampers):** «متوسط», right. I expected exactly ζ = 1 to be fastest, so 0.78 was a real surprise.
- **Guess p. 26 (step 1.05 s):** I said "no", but only because h ≤ 2τ was one page back and 1.05 is suspiciously close to 1. A
  step of 5 s would make a truer guess. The answer is not marked as the answer to the guess, as it is on p. 16.
- **Self-tests:** all numerical ones solved from the text. In 5.2 (3) I doubted myself, because the starting volume equals the
  steady one; the answer explains it.
- **«گام شما», p. 41:** got 58 s, but only by trusting eq. 5.4 with a negative u∞ and a positive rate, which the text never permits.
- **Exercises solved without help:** 5.1, 5.2, 5.3, 5.4, 5.5, 5.6, 5.10, 5.11, 5.13, 5.14.
- **Failed or needed something the text had not given:**
  - 5.7: the true value 0.5 needs the formula in the optional box on p. 14; no pointer.
  - 5.8: the step 3.5 ns is already printed on p. 25, so only a division is left; starting from 3 T needs γ̄, which is only in table 5.10.
  - 5.9: \|g\| = 1 solved. The angle 2 arctan(ωh/2) I did not find; nothing in the chapter prepares it.
  - 5.12: μ₀ is not given in the question or in the data table.

## 4. Findings

**W1 (WRONG)** p. 22. Now: «روش اویلر برای رسیدن به همین خطا به حدود ۶۰ هزار شیب نیاز دارد.» Problem: table 5.4, just above it, gives
another number. Euler's error is 0.47 K at h = 25 s and proportional to h, so an error of 5.9×10⁻⁴ K needs h ≈ 0.031 s, that
is 400/0.031 ≈ 12.7 thousand slopes. How I know: recomputed directly, the smallest number of Euler steps with that error is
12 464. Corrected, ready to paste: «روش اویلر برای رسیدن به همین خطا به حدود ۱۲ هزار و ۵۰۰ شیب نیاز دارد.»

**M1 (MISLEADING)** p. 41. Now: «حسگر را در ۳ میلی‌متری سیم‌پیچ می‌گذارد. همان محاسبه برای این عمق ۱۱ ثانیه می‌دهد.» Problem: the next
lines use the square rule for the 5 mm sheet. I used the same rule for 3 mm and got 90.5 × 0.09 = 8.1 s, not 11. The reason
(a point *inside* a thick sheet, with cold plastic behind it, is not the back face of a thin sheet) is missing. How I know:
recomputed, 10.6 s at 3 mm inside the 10 mm sheet. Ready to paste after «۱۱ ثانیه می‌دهد»: «این عدد با قاعده مربع ضخامت از ۹۰ ثانیه به
دست نمی‌آید، چون پشت این نقطه هنوز ۷ میلی‌متر پلاستیک سرد هست که گرما به آن می‌رود.»

**M2 (MISLEADING)** p. 34, table 5.6. Now: «تفاوت‌ها تقریباً هر بار به یک‌چهارم می‌رسند». From the printed numbers the differences are
1.6, 0.3, 0.1: ratios 5.3 and 3. I did the check the text asks for and it seemed to fail. How I know: recomputed 88.44, 89.97,
90.35, 90.44, with differences 1.53, 0.38, 0.09. Print two decimals.

**M3 (MISLEADING)** p. 17. Now: «حرکت آزاد … با ثابت زمانی 1/(ζω₀) میرا می‌شود». This holds only for ζ < 1. For ζ = 5, p. 16 has just shown
a very slow return, while this formula promises a very fast one. Add «برای سکوی کم‌میرا».

**U1 (UNCLEAR)** pp. 15–16. The text goes from the roots p straight to finished curves and to settling times. It never says that
the motion is a sum of the two exponentials with coefficients fixed by starting position and speed, nor where to find this.
It is in 5.17 part 2, but no sentence on pp. 15–16 points there. Ready to paste after eq. 5.7: «حرکت سکو جمع دو جواب نمایی با این دو ریشه
است؛ مکان و سرعت آغازین، ضریب هر کدام را تعیین می‌کنند (بخش 5.17).»

**U2 (UNCLEAR)** p. 22, eq. 5.13. «پس خطای محاسبه دوم … حدوداً چنین است» skips the one line that makes it clear. Ready to paste: «خطای محاسبه
نخست حدود 2^p برابر خطای دوم است. پس اختلاف دو محاسبه، 2^p − 1 برابر خطای دوم است.»

**U3 (UNCLEAR)** p. 26. v is the sensor temperature in eq. 5.16 and, five lines later, the platform speed. I read «dv/dt = −(ky + bv)/m»
as a sensor equation first. Rename one. Further apart but also double: p (root, p. 15; order of accuracy, p. 21), x (frequency
ratio, p. 18; distance, p. 29), q (helper function, p. 11; heat flux, p. 29).

**U4 (UNCLEAR)** p. 31. «تابع سینوس چنین است، چون مشتق دوم آن مضربی از خودش است.» So is the cosine. The missing reason is that w = 0 at the coil.
Ready to paste: «کسینوس هم این ویژگی را دارد، ولی در x = 0 باید w = 0 باشد؛ پس فقط سینوس می‌ماند.»

**U5 (UNCLEAR)** Figures ahead of their words. Fig. 5.7 left (p. 20) shows «نقطه میانی» and «رونگه–کوتا», explained on p. 21. Fig. 5.8 left
(p. 24) shows stability regions in the hλ plane, defined on p. 25. Each time I stopped and searched. Move each left panel to its text.

**U6 (UNCLEAR)** pp. 10, 28, 33, 34. «درس هشتم», «درس پنجم», «درس هفتم»: the headings are numbered 5.2, 5.3, …, so "lesson 5" is section 5.6. I
turned to 5.5 (resonance) first. Use section numbers.

**U7 (UNCLEAR)** p. 17. «معادله خطی است. پس جواب آن جمع دو بخش است.» I accepted this but could not derive it. One line is enough: put
free + forced motion in the left side; the first gives 0, the second gives F cos ωt.

**U8 (UNCLEAR)** p. 34, warning box. «در دو بعد، مرز نصف این مقدار و در سه بعد یک‌سوم آن است» has no reason. The weighted mean of p. 33 gives it
at once: in 2D the weight of the point itself is 1 − 4r.

**U9 (UNCLEAR)** pp. 42–43. Exercises 5.7, 5.9 and 5.12 need what is listed in part 3. Give μ₀, point to the box on p. 14, and give a
hint for the angle.

**S1 (WISH)** p. 13, «ورودی متغیر»: a result in words, no example, not used again in the main path. Leave it to 5.17.

**S2 (WISH)** p. 25, last paragraph (laboratory frame, 3.5 ns): a new topic after the lesson has already ended for me.

**S3 (WISH)** p. 33: ask for a guess before «چرا برنامه نخست خراب شد». By then I had every tool to judge Zohreh's program myself, and the
text did it for me. This is the best place in the chapter for a guess.

**S4 (WISH)** p. 43, exercise 5.14: point to the program on p. 49. I found it only after writing mine.

**S5 (WISH)** p. 39, finite elements: three abstract steps without a picture of one triangle; I can repeat them, not use them.

## 5. Where numbers hide the idea

- p. 16, table 5.3: five settling times to two decimals. The idea (both ends are bad, the best is just under 1) needs three rows.
- p. 27, «۶۳ ثانیه ۲۱ درجه … ۱۰۵ ثانیه ۶۹۹ درجه … ۹٫۲ درجه»: figure 5.9 already says it; one pair is enough.
- p. 28, paragraph «این پایداری رایگان نیست»: seven numbers from two different problems (sensor and Maryam) in one paragraph. The sentence
  that matters, «واپاشی‌ای می‌سازد که در فیزیک نیست», comes last.
- Where numbers help: 22 and −4.4 by hand on p. 33. This was the moment I understood instability.

## 6. Repetition, thin, dense

- Repeated: "stable is not accurate" on pp. 25, 26, 28, 34, 36 and 37.
- Thin: from roots to motion (U1); finite elements (S5).
- Dense: p. 18 (phasor, three regions, Q, bandwidth and time constant on one page); p. 31 (modes of the sheet).

## 7. Motivation

- It fell on pp. 17–19: a second long lesson on the platform, with the sheet forgotten. I would have put the book down on p. 18.
- It rose on p. 23 (74 thousand times too large) and was highest on pp. 32–34.
- It fell again on p. 35: the question was answered, and von Neumann analysis repeats what the zigzag had shown.
- Could be left out or shortened: S1, S2, the Q and receive-coil part of 5.5 (to a box), the derivation on pp. 35–36.

## 8. The ten changes that would help most

1. Correct 60 thousand to about 12.5 thousand (W1).
2. Explain 11 s against the square rule (M1).
3. Say on p. 15 how roots become a motion (U1).
4. One sentence at the start of 5.4 that ties the platform to the sheet: sums of exponentials and complex rates return in 5.7–5.9.
5. Two decimals in table 5.6 (M2).
6. Another letter for the platform speed on p. 26 (U3).
7. The missing line before eq. 5.13 (U2).
8. Why the sine and not the cosine (U4).
9. A guess before the explanation on p. 33 (S3).
10. Section numbers instead of «درس پنجم» (U6), and figure panels next to their text (U5).

## Recomputed and in agreement

782 and 952 degrees; the settling times of table 5.3; 89 s for the second program; 78 s and "thousands of degrees" in 5.14;
10.6 s at 3 mm; the Runge–Kutta error at h = 100 s.

## Could not check

Whether chapters 1–4 really give the reader μ₀, phasors and eigenvectors as this chapter assumes (I took my stated level as
given); 28.6 and 15.8 degrees and the times of table 5.7; the SciPy statements; the sources of table 5.10; cross-references to
other chapters, which print as `?@sec-…`.
