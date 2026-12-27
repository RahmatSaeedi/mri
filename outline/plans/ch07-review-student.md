# Chapter 7, student review

Read: printed pages 7–56 (images p-p08 to p-p57), once, in order. Page numbers below are the **printed** ones.
Knowledge used: school mathematics and physics, chapter 1.

**Counts:** WRONG 1, MISLEADING 2, UNCLEAR 13, WISH 4.

**How the questions were worked.** Pages were opened in groups. The answers to the guesses, and to exercises 1–4, were therefore
sometimes in view with the question; I worked those as a check, not blind. Exercises 5–14 were worked before their answers were opened.

## 1. The story in six sentences

1. Hadi has two 10 cm loops with 10 mA at 2.129 MHz and a 1 cm receiver loop between them, and wants the receiver voltage.
2. A changing current makes a changing magnetic field, the field makes flux, and changing flux makes voltage.
3. One loop gives 45 nT at the receiver, the Helmholtz pair 90 nT, nearly uniform.
4. Faraday's law gives 0.38 mV; a still loop in 3 T gives nothing.
5. The generator needs about 0.19 V, and exchanging transmitter and receiver leaves the 0.38 mV unchanged, which also gives the water signal (0.58 µV).
6. Maxwell's extra term gives waves; the wavelength is 141 m, so Biot–Savart at each instant is good enough here.

The line is clear and the numbers agree from page to page. Breaks:

- p. 21 contradicts p. 22 about the edge of the receiver (W1).
- The answer comes on p. 28. Page 41 says «پرسش هادی پاسخ کامل گرفت». Pages 29–41 are refinements, and the map (p. 7) promises them in one sentence only. My motivation fell after p. 28.
- The question of p. 38, «آیا میدان حلقه‌های هادی هم با تأخیر به گیرنده می‌رسد؟», is never answered with a delay (U6).
- Lesson 9 leans on chapter 11, which I have not read (U5).

## 2. Lessons

| Lesson | Idea as I understood it | Opening question answered? | First stop | New ability or repetition |
|---|---|---|---|---|
| 7.2 Voltage | Voltage is work of the field per unit charge, independent of the path for charges at rest | Yes | p. 10: why φ(r) has no added constant | New: potential of several charges |
| 7.3 Gauss | Flux out of a closed surface counts the charge inside | Yes | p. 12, steps 2–3, solid angle | New: field between plates |
| 7.4 Magnetic force | A current in a field feels a force across both; a loop turns | Yes | p. 15, left figure (U1) | New: force and torque in numbers |
| 7.5 Biot–Savart | Add the pieces of a loop; only the axial part survives | Yes | p. 19, equation 7.13, given without use | New: field of any loop on its axis |
| 7.6 Helmholtz | Distance = radius removes the curvature | Yes, very well | p. 22, grey box | New: I could do exercise 13 with it |
| 7.7 Ampère | Circulation counts current; solenoid; no magnetic charge; gradient has a companion | Yes (Zohreh) | p. 25, equation 7.20 | New: solenoid design (exercise 6). Five ideas in one lesson |
| 7.8 Faraday | Only change of flux gives voltage | Yes, the best lesson | p. 27, open loop (U2) | New: loop voltage, ECG loop |
| 7.9 Inductance | Changing a current costs L dI/dt; energy is in the field | Yes | p. 30, remark on L/R (U7) | New: gradient amplifier voltage |
| 7.10 Reciprocity | M is the same both ways, so receive sensitivity = field per ampere | Yes | p. 32, step 2 | New: exercise 12; the ball I only repeat |
| 7.11 Maxwell | Changing electric flux counts as a current | Yes | p. 36–37, «دلیل عمیق‌تر» | New: capacitor current |
| 7.12 Waves | The two laws feed each other; compare size with wavelength | Speed yes, delay no | p. 38, step 2 (U3) | New: choose the law |
| 7.13 Vector potential | A on the wire gives the flux, even where B = 0 | Yes | p. 42, «چون ∇·B = 0 … می‌توان» | Puzzle new; the rest I only repeat |
| 7.14 Poynting | E grows with radius, heat with its square | How much and where: yes | p. 46, step 1 | SAR new; Poynting only repeat |

### Guesses, self-tests, exercises

- **Guesses (3).** Balloon: no change, right. 3 T or 90 nT: the 90 nT, right. Exchanged cables: equal, but only by knowing the result already; nothing before it lets a student decide, so many will say «less». It is the most useful guess of the three.
- **Self-tests (39).** Prepared by the text except: 7.6 no. 3, second half (use of the reversed pair: what a gradient coil does has not been said); 7.3 no. 3, unit misread (M1).
- **Exercises.** 5, 6, 7, 9, 10, 12 and 13 came out as printed. Three where the text did not prepare me:
  - **11:** needs proton frequency proportional to field. The chapter never says so. I scaled 2.129 MHz at 50 mT as a guess.
  - **8:** needs cos near 90° ≈ the small tilt angle. The answer writes «شار B₀Sθ» with no step, and θ is not the θ of equation 7.21 (there it is measured from the normal).
  - **14:** I got 9.7 mm and 12.3 mm from the formulas in the grey box, not from the program. The listing on p. 55 has no imports, no `MU0`, no points for a circle and no word on where the full file is.

## 3. Derivation lines I could not get from the one before

1. p. 27: from emf round the loop to «ولتاژ دو سر آن» (U2).
2. p. 38, step 2: the sign in 7.37 (U3).
3. p. 42: ∇·B = 0, therefore B is a curl. Chapter 1 gives the other direction (the curl has no divergence).
4. p. 42, step 1: ∇×(J/r) = ∇(1/r)×J. A product rule for the curl is used without being named.
5. p. 43, equation 7.45: J dV has become I dℓ, unsaid.
6. p. 45: «میانگین r² روی سطح دایره a²/2 است», no line of integral.
7. p. 53, part 2, step 3: «تنها جواب معادله لاپلاس …». I must believe it.
8. p. 53, part 5, step 1: the delayed potential e^{ikr}/r. I must believe it, and it needs complex numbers.
9. p. 51, exercise 3: the limits −∞ to ∞ that give 2/r are not written.

## 4. Used before explained

- **«شبه‌ایستایی» and «طول موج»**: box on p. 35; explained on p. 39–40.
- **«گرادیان» as a coil**: p. 14, p. 15, p. 25. Never said what the coil is for. In lesson 1 «گرادیان» is a vector.
- **مغناطش, پالس, «سیگنال تشدید مغناطیسی»**: p. 34, one clause only.
- **RF**: p. 7, never expanded.
- **نیلوفر, مریم**: appear on p. 25 and p. 41 without a role (perhaps introduced earlier in the book).
- **α₁, α₂**: p. 24, words only, in no figure.
- **One letter, two meanings, no warning:** L is solenoid length (p. 24) and inductance (p. 29); M is mutual inductance (p. 33) and magnetisation (p. 34), one page apart; ρ is charge density (p. 13) and distance from the axis (p. 22). For R, B₀ and S the text does warn, and that helped.

## 5. Findings

**W1 (WRONG)** p. 21. Now: «در لبه گیرنده z/R = 0.1 است و خطای میدان حدود ۱۱۵ قسمت در میلیون (ppm) می‌شود.» Problem: the receiver is parallel to the big loops and in the middle plane (p. 8, p. 27). Its edge is 1 cm **from the axis**, at z = 0. How I know: the grey box on p. 22 says so and gives 43 ppm for that same edge. Corrected: «در فاصله ۱ سانتی‌متر از وسط، روی محور، z/R = 0.1 است و خطای میدان حدود ۱۱۵ قسمت در میلیون (ppm) می‌شود. لبه گیرنده در صفحه وسط است و خطای آن‌جا کمتر است: ۴۳ ppm.»

**M1 (MISLEADING)** p. 14 and p. 51. Now: «شار از یک وجه مکعب چند ولت‌متر است؟» Problem: «ولت‌متر» is the measuring instrument, so the question reads as "how many voltmeters". Corrected: «شار از یک وجه مکعب چند V·m (ولت ضرب در متر) است؟», and the same in the answer.

**M2 (MISLEADING)** p. 7. Now: «پیش‌نیاز: مشتق، انتگرال، ضرب داخلی و ضرب برداری». Problem: the chapter also uses divergence, curl, gradient, partial derivatives, Stokes' theorem and the divergence theorem, and complex numbers on p. 53. A reader who trusts the list is stuck on p. 13. Corrected: «پیش‌نیاز: مشتق، مشتق جزئی، انتگرال، ضرب داخلی و برداری، شار، گردش، دیورژانس و کرل از فصل ۱. فقط بخش ۵ از اشتقاق‌های کلیدی عددهای مختلط می‌خواهد.»

**U1 (UNCLEAR)** p. 15, figure 7.4 left. B is drawn at about 40° to the wire, while the caption says the force is perpendicular to both. Nothing says that B goes into the page. Use ⊗ signs, or add: «میدان به درون صفحه می‌رود».

**U2 (UNCLEAR)** p. 27. Now: «اگر حلقه باز باشد، همین نیروی محرکه به صورت ولتاژ دو سر آن دیده می‌شود.» This is the quantity the whole chapter asks for, and it gets one sentence. Lesson 1 defined voltage only for charges at rest. Add: the induced field pushes charge to the two ends until the field of these charges cancels it inside the wire; the voltage of these charges between the ends is the emf.

**U3 (UNCLEAR)** p. 38. The text sends me to figure 7.12 for «دو قاب کوچک», but the figure shows only the finished wave. Step 2 is «قابی مشابه». The minus sign comes out only if one goes round from z towards x (normal along +y); the text does not say so, and the other way gives the wrong sign. Draw both frames with arrows and write the circulation of the second: [B(x) − B(x+dx)]h.

**U4 (UNCLEAR)** p. 25 and p. 28. «در ۲۰ سانتی‌متری مرکز»: along which axis? For 7.20 it must be z, along the patient. The ECG loop needs a small sketch: patient, y, z, loop, B_y. Corrected: «در ۲۰ سانتی‌متری مرکز در امتداد z».

**U5 (UNCLEAR)** p. 34, «وارسی با گوی آب فصل یازدهم». Magnetisation after a pulse, its value and its rotation all come from a chapter I have not read. It cannot be a check for me. Give one sentence on what magnetisation is and call it a preview, or move it to chapter 11. The summary (p. 49) uses the 0.58 µV, so keep that number.

**U6 (UNCLEAR)** p. 39–40. The question is about delay; the answer is an amplitude factor (7.40) from an appendix with e^{ikr}. The simple answer is missing: 11.2 cm / c = 0.37 ns, against a period of 470 ns. Put that first; it convinced me at once.

**U7 (UNCLEAR)** p. 30. «نسبت L/R … فقط زمان رسیدن جریان به مقدار نهایی را با ولتاژ ثابت نشان می‌دهد و حد سرعت نیست.» Nothing before it showed that L/R is a time. It corrects a mistake I had not made. Delete.

**U8 (UNCLEAR)** p. 24. α₁ and α₂ are not drawn. Add a point, two lines and two angles to figure 7.7. Say also that the curve L = 2.7R is the 1.2 m example.

**U9 (UNCLEAR)** p. 32, steps 2 and 4. Why does the source of coil 1 pay, and coil 2 nothing extra? Add: «چون I₁ ثابت است، شار آن در سیم‌پیچ ۲ تغییر نمی‌کند و ولتاژی نمی‌سازد.» And show the sum: ∫ I₁M₁₂ (dI₂/dt) dt = M₁₂I₁I₂.

**U10 (UNCLEAR)** p. 10. φ(r) appears from a difference; the choice of zero far away is not stated. Add: «صفر پتانسیل را در بی‌نهایت می‌گیریم.»

**U11 (UNCLEAR)** exercise 11, p. 50. Add «بسامد پروتون با میدان متناسب است» or give the frequency.

**U12 (UNCLEAR)** exercise 8, p. 50–52. Add the hint «برای زاویه کوچک θ، sin θ ≈ θ», and use another letter or say from where the angle is measured.

**U13 (UNCLEAR)** p. 31 and figures 7.1, 7.10. That the two big loops are in series is said only on p. 31; in figure 7.10 the join between them is not drawn. Say it on p. 7 and draw it.

**S1 (WISH)** p. 55. Name the file of the program and show a three-line use for one loop, so that exercise 14 can be done.

**S2 (WISH)** p. 28. Mark the answer 0.38 mV more strongly, and say there what the remaining lessons add and that a reader may pause.

**S3 (WISH)** p. 11. The answer to the balloon guess stands directly under the question. Let one line of reasoning come first.

**S4 (WISH)** p. 39, figure 7.12. The slanted blue arrows make B seem to peak at another place than E, although the caption says they peak together. Mark one common point.

## 6. Repetition, too thin, too dense

- **Repetition:** the size of a receive loop (p. 34, again example 7.2, p. 48); the superposition/«جمع تکه‌ها» plan is repeated but short, and useful.
- **Too thin:** open-loop voltage (p. 27), wave step 2 (p. 38), delay (p. 39), what a gradient coil does (p. 14).
- **Too dense:** p. 25 (no magnetic charge, stray field, curl, companion field, in one page); p. 34; p. 42–44; p. 46.

### What to shorten or leave out (about 6–7 pages of 49, by my estimate)

| Place | Proposal | Saves |
|---|---|---|
| p. 46–47, Poynting derivation and solenoid check | Keep E = ½ωBr and SAR in the lesson; move the Poynting vector to the key derivations or to the RF safety chapter | 1 p. |
| p. 42–43, Biot–Savart recovered from A | Move to key derivations; keep Maryam's puzzle, 7.41, 7.42 | ¾ p. |
| p. 44, gauge box | Move to chapter 28, the only place that uses it | ⅓ p. |
| p. 22, spherical harmonics box | Leave to chapter 27; keep only the 43 ppm (W1) | ⅓ p. |
| p. 40, equation 7.40 and figure 7.13 | Replace by the delay in nanoseconds; keep the rule λ/44 in one sentence | ¾ p. |
| p. 36–37, «دلیل عمیق‌تر» | Grey box or key derivations | ½ p. |
| p. 34, «حلقه بزرگ یا کوچک؟» | Merge with example 7.2 | ¼ p. |
| p. 34, water ball | Three lines, or chapter 11 | ⅓ p. |
| p. 19, equation 7.13 | One sentence in words with a reference to chapter 12 | ¼ p. |
| p. 54, key derivation 6 | No page of the lessons refers to it; delete | ¼ p. |
| p. 12, solid-angle proof | Keep the idea in two sentences; five steps are more than the later use needs | ⅓ p. |

Do **not** cut: the Helmholtz derivation and table 7.1, the ECG loop, figure 7.9, table 7.3, example 7.1. These taught me most.

## 7. Where I would have stopped reading

1. **p. 34.** Magnetisation of a chapter not yet read, inside an integral, just after a hard energy argument.
2. **p. 42.** Three curl facts in a row to believe, in a lesson marked «تکمیلی». I would have jumped to the examples.
3. A natural pause at **p. 28**: the question is answered and 27 pages remain.

## 8. The ten changes that help most, in order

1. Correct the edge of the receiver on p. 21 (W1).
2. Explain why the emf appears as a voltage at the ends of an open loop (U2).
3. Draw the two frames of the wave derivation and write step 2 (U3).
4. Answer the delay question with 0.37 ns against 470 ns; remove 7.40 from the main path (U6).
5. Take the Poynting derivation, the Biot–Savart recovery and the gauge box out of the lessons.
6. Make the water ball readable without chapter 11, or move it (U5).
7. Correct the prerequisite list (M2).
8. Sketch the ECG loop with axes and say «در امتداد z» (U4).
9. Repair figure 7.4 left and add α₁, α₂ to figure 7.7 (U1, U8).
10. Prepare exercises 8, 11 and 14 (U11, U12, S1), and replace «ولت‌متر» (M1).

## 9. Not checked

- The sources cited, and the values taken from them (IT'IS, MHRA, Zhang, Maxwell).
- Numbers that come only from the program: 1.45 µH, the three values of M, the rows 0.9 and 1.1 of table 7.1. I recomputed most other numbers in the text and found no arithmetic error.
- Whether chapter 1 really contains the identities p. 36, 42 and 46 refer to, and whether it introduces the characters: I did not open it.
