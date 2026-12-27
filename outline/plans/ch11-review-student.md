# Chapter 11, student review (round one)

Page numbers are the printed ones (image number minus 1). Read once, in order, images p08 to p46.

**Counts: WRONG 0, MISLEADING 3, UNCLEAR 10, WISH 5.**

Verdict: I learned the subject. I can now compute a pulse and defend it to زهره. The places where I lost the
thread are few and mostly one missing line each.

## 1. The story in six sentences

1. مریم wants to know the voltage in a wire loop around a ball of water just after a weak, short radio pulse.
2. Only the two hydrogen nuclei of a water molecule count; each precesses about the magnet's field at a frequency proportional to it.
3. Heat spreads the moments over all directions, so the water's magnetization is only a tiny average, 1.64×10⁻⁴ A/m.
4. A weak field turning in step with the precession adds 0.144° per turn and reaches 90° after 625 turns; seen from the rotating frame this is one plain rotation about B₁.
5. A frequency error leaves part of B₀ over, tilts the axis and costs signal: 0.1 % too low leaves 60 %.
6. The transverse magnetization then induces 0.58 µV, and the receiver removes the fast oscillation.

Breaks in it:
- The group decides to measure the Larmor frequency first (p. 27, p. 37), but nobody says how (U1).
- The map promises a product of three factors; the final formula has a fourth, the loop (M3).
- No contradiction in the numbers of the main path: 0.58 µV, 294 µs, 625, 0.603 agree everywhere they return.

## 2. Lesson by lesson

| Lesson | The idea as I understood it | Opening question answered? | First stop or re-read | Something new, or repeat? |
|---|---|---|---|---|
| 11.2 moment, γ | Paired particles cancel; the lone proton has a moment γ times its spin | Yes, p. 8 | p. 10, γ³I(I+1) | New: moment of ¹⁹F |
| 11.3 precession | The torque is sideways, so the angle stays and the direction circles | Yes, p. 13 | None; the best derivation of the chapter | New: any nucleus, any field |
| 11.4 polarization | Magnetization is a tiny average over all directions, not a few aligned protons | Yes, pp. 14, 16 | p. 15, from "all directions" to "two results" (U2) | New: P at any field and temperature |
| 11.5 resonance | Small turns add up only if the field keeps step | Yes, p. 18 | p. 19, the discarded component | New: turns needed at 3 T, 5 µT |
| 11.6 rotating frame | Riding along, the big field drops out on resonance | Yes, p. 22 | p. 21, step 1 (U3) | New: leftover field for 1 kHz |
| 11.7 flip angle | Angle = γ × area under B₁; double time gives zero signal | Yes, p. 23 | None | New: triangular pulse |
| 11.8 off resonance | Compare the error with the Rabi frequency, not with the Larmor frequency | Yes, p. 27 | p. 26, eq. 11.16 (U4) | New: Δω = 2ω₁ |
| 11.9 signal | Changing flux gives voltage; the receiver is a rotating frame in a circuit | Yes, p. 30 | p. 30, noise (U5) | New for voltage; only repeat for noise |
| 11.10 chemical shift | Electrons shield in a fixed ratio, so hertz grow with field | Yes, p. 32 | p. 33, sign (M2) | New: 7 T |
| 11.11 adiabatic | Magnetization follows an axis that tilts slowly enough | Yes, p. 35 | p. 34, dθ/dt (U6) | New: scaling of duration; the numbers only repeat |

## 3. Guesses, self-tests, exercises: where the text did not prepare me

- Guesses: all four could be reasoned out. The one on p. 11 is half given away (W1); the one on p. 25 can be read off figure 11.5 (W2).
- Self-tests: all 30 can be done from the lesson. The third question is always a real new application. Very good.
- 11.4: needs electron-volt and ionization energy, not in the chapter; school chemistry is enough.
- 11.11, last part («چرا سیم‌پیچ تنظیم‌شده پروتون …»): failed. That a coil is tuned to one frequency is not said before the answer on p. 40.
- 11.12: solvable, but its formula contradicts the text if you test it (M1).
- 11.13: failed to start. No step size, no method, no pointer to a starting program (U8).
- 11.14, last part: I could only repeat p. 30, not explain it (U5).
- The others (11.1 to 11.3, 11.5 to 11.10) are solvable, and the printed answers agree with mine.

## 4. Findings

### MISLEADING

**M1 (MISLEADING)** p. 35 and p. 39, exercise 11.12. Now (p. 35): «اگر همین تغییر در یک میلی‌ثانیه انجام شود، M_z فقط به −0.59M₀ می‌رسد.»
Problem: exercise 11.12 gives M_z/M₀ = 2e^(−πω₁²/2r) − 1. I tested it on this very case and got −0.25, not −0.59. I decided I had made a mistake.
How I know: ω₁² = 3.95×10⁷ and r = 6.28×10⁷ give an exponent of 0.987. A step-by-step rotation of my own gives −0.590 for the finite 10 kHz sweep, so p. 35 is right and the formula simply does not apply there.
The phrase «برای تغییر بسامد بسیار گسترده» is too quiet a warning. Also, −0.59 is by chance the hard-pulse value of p. 34, and I first took it for the same thing.
Ready to paste after the formula in 11.12: «این رابطه برای گستره بی‌پایان است. برای تغییر ۱۰ کیلوهرتز در یک میلی‌ثانیه، که در درس دیدیم، −0.25 می‌دهد، ولی مقدار درست −0.59 است؛ پس آن را فقط برای برآورد به کار ببرید.»

**M2 (MISLEADING)** p. 32, eq. 11.20 against p. 33, figure 11.12. Now: «Δf = 3.4×10⁻⁶ × 127.73×10⁶ = 434 Hz»; the figure shows −434.
Problem: fat is lower, the axis says so, but the equation gives plus. In lesson 11.8 the sign of a frequency difference had a meaning, so I looked for my error.
Ready to paste after eq. 11.20: «در این رابطه δ و Δf اندازه تفاوت‌اند. چون بسامد چربی پایین‌تر است، در شکل 11.12 جای چربی نسبت به آب منفی است.»

**M3 (MISLEADING)** p. 7. Now: «ولتاژ حلقه از ضرب سه عامل به دست می‌آید».
Problem: eq. 11.17 also has πR² and ⅔μ₀, and example 11.3 is entirely about R. The caption of figure 11.1 («متناسب») is right; the text is not.
Ready to paste: «ولتاژ یک حلقه معین با حاصل‌ضرب سه عامل متناسب است (شکل 11.1). ضریب این تناسب را اندازه حلقه تعیین می‌کند.»

### UNCLEAR

**U1 (UNCLEAR)** p. 27, p. 37. Now: «پیش از هر آزمایش، نخست بسامد لارمور آب را اندازه بگیرد».
Problem: how? I need the frequency to make the pulse, and the pulse to see the frequency. This is the group's decision, and it looks circular.
The chapter already has the answer (60 % signal survives, and eq. 11.18 shows Δω), but never joins the two.
Ready to paste on p. 31, after «۱۰۰ دور منفی می‌زند»: «هادی بسامد لارمور را از همین راه اندازه می‌گیرد. یک پالس با بسامد برگه می‌فرستد. حتی با خطای ۲۱۲۹ هرتز، ۶۰ درصد سیگنال باقی است. تعداد دورهای سیگنال مختلط در ثانیه، خطای بسامد است و او فرستنده را به همان اندازه جابه‌جا می‌کند.»

**U2 (UNCLEAR)** p. 14 to p. 15. Now p. 14: «گشتاورها در همه راستاها پراکنده‌اند»; p. 15 then counts only two results, + and −.
Problem: the lesson opens by calling the half-up, half-down picture misleading, and one page later computes with exactly two values. The reconciliation is on p. 16, inside an optional «عمیق‌تر» box that uses the density matrix. This was my longest stop in the chapter.
Ready to paste before step 1 on p. 15: «پیش از اندازه‌گیری، گشتاور می‌تواند هر راستایی داشته باشد. ولی اندازه‌گیری μ_z فقط یکی از دو نتیجه را می‌دهد. راستای نزدیک‌تر به میدان، نتیجه + را محتمل‌تر می‌کند. پس برای یافتن میانگین، احتمال این دو نتیجه کافی است.»

**U3 (UNCLEAR)** p. 21, step 1. Now: «آهنگ تغییر آن Ω × M است.»
Problem: the central lesson rests on this, and Ω as a vector is new to me. The proof in 11.16 (p. 41) uses the same fact for the unit axes, so it does not help, and p. 21 does not mention it.
Ready to paste: «Ω برداری در راستای محور چرخش است و اندازه آن سرعت زاویه‌ای است. در درس حرکت تقدیمی دیدیم که dμ/dt = γ μ×B یعنی چرخش به دور B با بسامد γB. همین رابطه با Ω = −γB به شکل dμ/dt = Ω×μ درمی‌آید. پس Ω×M آهنگ تغییر هر برداری است که با سرعت زاویه‌ای Ω می‌چرخد.»

**U4 (UNCLEAR)** p. 26, eq. 11.16. Now: «مؤلفه z′ این دو بخش را جمع می‌کنیم».
Problem: I had M₀cosθ and M₀sinθ, and the result has squares. The second projection is missing, and figure 11.8 does not show θ.
Ready to paste: «بخش موازی با z′ زاویه θ دارد، پس سهم آن در M_z برابر M₀cosθ·cosθ است. سهم بخش عمود در آغاز M₀sinθ·sinθ است و پس از چرخش β در cosβ ضرب می‌شود.» Also mark θ and 2θ in figure 11.8.

**U5 (UNCLEAR)** p. 30, «میدان قوی‌تر چه می‌دهد». Now: «مقاومت سیم به سبب اثر پوستی با √ω₀ متناسب است … یعنی B₀^(7/4)».
Problem: the densest half page. Skin effect, noise from resistance and body resistance ∝ ω₀² arrive in four lines with no reason. Then the box reports an exponent of 1.94, larger than both rules, and does not say why. I could only memorize it.
Fix: keep one message, move the exponents to chapter 32. Ready to paste in place of the list: «نوفه نیز با بسامد بزرگ می‌شود. پس نسبت سیگنال به نوفه کندتر از ولتاژ رشد می‌کند. اینکه چقدر کندتر، به منبع نوفه بستگی دارد: سیم‌پیچ یا بدن. این حساب در فصل ۳۲ می‌آید.» If the box stays, it needs one sentence on why 1.94 is not 1.

**U6 (UNCLEAR)** p. 34. Now: «از tanθ = ω₁/Δω در نزدیکی تشدید به دست می‌آید |dθ/dt| = r/ω₁».
Problem: at resonance Δω = 0 and the tangent is infinite; I could not differentiate it.
Ready to paste: «نزدیک تشدید، θ به اندازه Δω/ω₁ رادیان با ۹۰ درجه تفاوت دارد. چون Δω با آهنگ r تغییر می‌کند، θ با آهنگ r/ω₁ تغییر می‌کند.»

**U7 (UNCLEAR)** p. 15, steps 2 and 3. Problem: two jumps: from the ratio p₋/p₊ to the fraction, and from the fraction to tanh; then tanh u ≈ u without a reason. A school leaver may not know tanh.
Ready to paste: «از p₋ = p₊e^(−x) و p₊ + p₋ = 1 نتیجه می‌شود p₊ = 1/(1+e^(−x)). … صورت و مخرج را در e^(x/2) ضرب می‌کنیم؛ حاصل، تعریف tanh(x/2) است. … برای x کوچک، e^(−x) ≈ 1 − x؛ پس صورت تقریباً x و مخرج تقریباً ۲ است.»

**U8 (UNCLEAR)** p. 39, exercise 11.13, and p. 43. Problem: the only simulation exercise gives no method, and the code shown on p. 43 is the two formulas I could already write. The one worth seeing is the step-by-step rotation behind figure 11.5.
Fix: show that function on p. 43 instead, and add to 11.13: «از تابع گام‌به‌گام بخش 11.18 آغاز کنید و هر دور را به دست‌کم ۱۰۰ گام تقسیم کنید.»

**U9 (UNCLEAR)** p. 16, table 11.3. Problem: I recomputed the 3 T row with the density just given and got 9.31×10⁻³, not 9.26×10⁻³. The table uses the density at 310 K, which appears only on p. 43.
Ready to paste under the table: «در دو ردیف آخر، چگالی آب در ۳۱۰ کلوین، یعنی ۹۹۳٫۴ کیلوگرم بر متر مکعب، به کار رفته است.»

**U10 (UNCLEAR)** symbols and words used before, or without, explanation:
- M₀, M_xy, ω₀ in figure 11.1 (p. 8); the words above them are enough, but say that the symbols come later.
- μ_xy is a complex number on p. 12, M_xy is a length on p. 23. Same subscript, no warning.
- Δω is ω₀ − ω on p. 25 and ω₀ − ω_ref on p. 31.
- γ³I(I+1) on p. 10: no reason given, although M₀ and the voltage later explain it. Add «دلیل توان سوم را در درس‌های بعد می‌بینید».
- T₂ on p. 35 and in exercise 11.12: never defined. Add «زمان از میان رفتن مغناطش عرضی».
- «برنامه فصل» on p. 18: which program? It is introduced on p. 43.
- p. 31: «حاصل‌ضرب دو کسینوس» covers s_I only; the minus sign of s_Q comes from cosine times sine, which is not shown.

### WISH

**W1 (WISH)** p. 10 to p. 11. «این پاسخ نادرست است» comes just before the guess box and removes its first option. Move that sentence after the box.

**W2 (WISH)** p. 25. Figure 11.5 already shows this case (37° at 294 µs, sine 0.60). Turn it into a link: «شکل 11.5 را به یاد آورید».

**W3 (WISH)** p. 10 and all self-test boxes. No box says where the answers are; I found them on p. 39. Add «پاسخ‌ها در بخش 11.15». There the three answers of a lesson run together in one paragraph; one line each would be easier to check.

**W4 (WISH)** p. 19, figure 11.5. The two dashed lines are orange and red and nearly the same colour. Give the static field another colour and dash.

**W5 (WISH)** p. 43. «A-220», «data/constants.yml» and «فقط چکیده خوانده شد» are notes for the makers of the book, not for me.

## 5. Repetition, thin, dense

- Repetition: little and mostly useful. زهره's doubt returns three times (pp. 17-18, 22, 37), each time answered more exactly; keep. Exercise 11.2 only repeats the warning box of p. 16.
- Too thin: how the frequency is measured (U1); the vector Ω (U3).
- Too dense: noise on p. 30 (U5); p. 19, where the discarded component, its name and the Bloch–Siegert shift take ten lines.

## 6. Where I would have stopped

- p. 30, the two noise bullets, and after them the box. I had my answer (0.58 µV) and the text became a list of exponents.
- Second risk: p. 21, step 1. I continued only because figure 11.6 had already shown me what would come out.
- p. 42, number 4, needs the commutators of chapter 9; it is clearly set apart, so skipping it cost nothing.

## 7. The ten changes that would help most, in order

1. Say how two results fit «all directions», in the main text (U2).
2. Close the circle of measuring the frequency (U1).
3. Explain Ω × M from the precession lesson (U3).
4. Cut the noise exponents (U5).
5. Show both projections in eq. 11.16 and θ in figure 11.8 (U4).
6. Limit the formula of exercise 11.12 (M1).
7. Fill the steps to tanh (U7).
8. Give the reason for r/ω₁ (U6).
9. Show the stepping function and a start for exercise 11.13 (U8).
10. Sign of the fat shift and the three-factor sentence (M2, M3).

## 8. For the 76 chapters that follow

Repeat:
- One concrete question on the first page, with a number as its answer, answered in bold and again in the summary with its conditions.
- A person with a reasonable wrong argument (زهره). The text first says where the argument is right, then where it stops.
- Counting before formalism: 360°/2500, 625 turns, then the rotating frame, then the same 294 µs. This is the best thing in the chapter.
- «نقشه راه» before a derivation, numbered steps, «وارسی» after it.
- The end of each lesson: one main idea, three questions of which the third is new, one sentence that opens the next lesson.
- Captions that state the result; a section on where each relation fails; a table of relations with conditions.
- Main path and supplementary lessons named as such.

Do not repeat:
- A fact that the main text needs, hidden in a «عمیق‌تر» box.
- «به دست می‌آید» over a step that is not shown (U4, U6, U7).
- Results of a later chapter given as a list of proportionalities.
- A decision of the group without how it is carried out.
- A guess whose answer stands just above it.
- One symbol with two meanings, without a warning.
- Project bookkeeping in the printed text.

## 9. What I could not check

- Whether chapters 2, 7, 9 and 10 really prepare the complex exponential, induction, the two results and Boltzmann; I read only this chapter.
- The sources, the companion program and exercise 11.13 (I compared only its formula, 4.26 Hz).
- Links to other chapters, which print as `?@sec-…`.
- I am not a real school leaver: where I judged a step too large, it is an estimate.
- Recomputed: the main numbers, tables 11.3 and 11.4, the answers, and by my own small simulation the 44° maximum, 0.603, and the adiabatic values −0.59 (1 ms), −0.71 (50 %) and −0.99 (70 %). All agree with the print.
