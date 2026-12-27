# Chapter 24, student review

Read: page images p08 to p41 (printed pages 7 to 40), once, in order. Page numbers below are the printed ones.
Counts: WRONG 0, MISLEADING 4, UNCLEAR 9, WISH 4.

## The five questions of the coordinator

| Question | Can I? | My own words, and what is missing |
|---|---|---|
| Why can a closed magnet not send its energy to an outside resistor? | Partly | The leads are taken off after charging, and even a resistor that is connected sits beside a switch with zero resistance, so no current goes through it. The second half is my own inference: the chapter never says it (U1). |
| Why does heating all coils on purpose protect the wire? | Yes | Same energy, eight coils instead of one: every metre gets less. The resistance also grows faster, so the current stays for a shorter time and the hot spot collects less ∫I²dt. The voltage falls too, because resistance and induced voltage are now in the same places. |
| Where are the kilovolts, if the terminals read zero? | Yes | Resistance is in one coil, induced voltage in all eight. In the normal coil only its share s is cancelled; IR(1−s) is left between its two ends. Figure 24.6 made this clear. |
| When to press the button, when not? | Mostly | Press: a person is pinned or in immediate danger. Do not press: a chair on an empty magnet. Fire with nobody inside: the text and the key-idea box give opposite answers (M2). |
| Hot spot of another wire, by myself? | Only a scaled copy | Same copper fraction: yes, allowed integral goes as (area)². Another copper fraction, another field, or REBCO: no. c(T) and ρ(T) are given at one temperature only (U2). |

## The story in six sentences

A quench starts in a few centimetres and the field holds 11 MJ. Spread over all wire this gives 64 K, left in the small
central coil 281 K on average. The hot spot depends on ∫I²dt, so the current must fall within seconds. An outside resistor
would need about 4 kV; the coil's own resistance is enough, but then one coil takes everything (344 K, up to 3.5 kV inside).
So the quench's own voltage feeds heaters on all coils: 89 to 109 K and 740 V. The helium leaves through the vent, and the
button starts the same process on purpose.

The opening question carries me to the last lesson; Table 24.8 answers each part. Two breaks: Zohreh's objection of page 7 is
never answered directly (U1), and the resistor choice of page 22 does not follow from its table (M1).

## Findings

**M1 (MISLEADING)** p. 22, Table 24.5. Now: «گروه ۱۰۰ اهم را انتخاب می‌کند: زیر ۱۵۰ کلوین و زیر ۱ کیلوولت می‌ماند و میدان بیرون را نزدیک مرز نگه می‌دارد.»
Problem: 300 Ω meets all three reasons, and the field reason better: 117 K, 880 V, 2.8 m, which is *inside* the 3 m limit; 100 Ω
gives 3.3 m, outside it. How I know: the table itself. If the real reason is the worst starting point, or half the heaters failing,
that number must be printed. I do not know it, so the bracket is for the writer. Corrected:
«۳۰۰ اهم هم زیر ۱۵۰ کلوین و ۱ کیلوولت است و میدان بیرون را بهتر نگه می‌دارد. گروه با این حال ۱۰۰ اهم را انتخاب می‌کند، چون [دلیل با عدد: ولتاژ ۳۰۰ اهم در بدترین نقطه آغاز یا با خرابی نیمی از گرم‌کن‌ها].»
If there is no such reason, the choice should be 300 Ω.

**M2 (MISLEADING, safety)** p. 30 key idea, against p. 29 and Exercise 24.11(پ). Now: «وقتی جان یا اندام کسی در خطر فوری است باید زده شود، و در غیر آن خاموش کردن کنترل‌شده مناسب است.»
Problem: in the fire of the exercise everybody is outside, so this rule says "do not press"; the answer on p. 35 says "yes". Corrected:
«وقتی جان یا اندام کسی در خطر فوری است، یا نیروهای امدادی باید بی‌درنگ با تجهیزات فولادی وارد شوند، دکمه زده می‌شود. در غیر این دو حالت، خاموش کردن کنترل‌شده مناسب است.»

**M3 (MISLEADING)** p. 17. Now: «ولی هیچ یک از چهار حالت به هدف ۱۵۰ کلوین نمی‌رسد.» Problem: I first read "none gets as high as 150 K", the
opposite of the table (181 to 344 K). Corrected: «ولی در هر چهار حالت، داغ‌ترین نقطه از حد ۱۵۰ کلوین بالاتر می‌رود.»

**M4 (MISLEADING, please check by calculation)** p. 29. Now: «فلز به حدود ۶۳ کلوین رسیده است.» Problem: 64 K was the result when *all* 11 MJ stays in the
wire. On p. 26 and in Figure 24.10 all the helium evaporates and takes 35 percent. Then about 95 J/m stays, not 146; with the
4.4 J/(m K) printed for 50 K I estimate roughly 50 to 55 K. If 63 K is a deliberate upper limit, say so:
«اگر همه انرژی در فلز بماند، فلز به حدود ۶۳ کلوین می‌رسد؛ این حد بالا است، چون بخشی از انرژی به هلیوم رفته است.» The 900 litres depend on it.

**U1 (UNCLEAR)** pp. 14 to 16. Zohreh asks «به کجا وصلش می‌کنی؟»; section 24.5 leaves the leads on and moves to voltage. Why a closed
loop ignores a resistor is never said. Add at the end of «دو ایراد دیگر»:
«در آهنربای بسته ایراد زهره هم هست: کلید ابررسانا دو سر آهنربا را با مقاومت صفر به هم وصل کرده است. تا کلید باز نشود، جریان از کلید می‌گذرد و نه از مقاومت بیرونی، حتی اگر رابط‌ها وصل باشند.»

**U2 (UNCLEAR)** pp. 12 to 13 and Example 24.2. The hot-spot integral is the main tool, but I can only read its result for this one wire. The
50 K step is excellent; the next step, adding the slices, is not shown. Add a small table from `materials.py` (20, 50, 100, 150, 200, 300 K: ρ of copper at 0 and
5 T, heat capacity per cubic metre of copper, NbTi and resin), one slice by hand, and one exercise with another copper fraction.
Until then add to Example 24.2: «این مقیاس فقط برای سیمی با همان نسبت مس، NbTi و رزین و در همان میدان درست است.»

**U3 (UNCLEAR)** pp. 9 to 10. The lesson opens with a 2 cm piece and asks whether it cools or grows; the limit then comes out as 2 cm, and the question is never answered. In
equation 24.1 I could not get the factor 2 (it needs a gradient of (T_j−T_0)/ℓ at each end) and could not check ℓ because k is not printed. With
k = ℒT/ρ I got 459 W/(m K) and 2.1 cm. Start with 5 cm, and add:
«شیب دما را در هر انتها حدود (T_j−T_0)/ℓ می‌گیریم. پس ρJ²ℓ=2k(T_j−T_0)/ℓ. با k≈۴۶۰ وات بر متر کلوین، ℓ حدود ۲ سانتی‌متر می‌شود؛ تکه ۵ سانتی‌متری رشد می‌کند.»

**U4 (UNCLEAR)** pp. 17, 19, 20, 22. "With heaters" means two designs. Active heaters after 0.5 s: 78 to 88 K, 640 V. Passive 100 Ω: 89 to 109 K, 740 V. Table 24.3 and Figure 24.5 say only «با گرم‌کن», and
page 20 then gives the other numbers, so I thought one was wrong. Write in both captions: «با حفاظت غیرفعال ۱۰۰ اهمی». On p. 20: «در حفاظت فعال، اگر آشکارساز گرم‌کن همه سیم‌پیچ‌ها را ۰٫۵ ثانیه پس از آغاز روشن کند، …».

**U5 (UNCLEAR)** p. 18, equation 24.8. "Row sum of the inductance matrix" is a matrix I have not seen here. The number tells it better. Add before the equation:
«از ۳۸۶۰ ولت القایی، ۳۰ درصد یعنی حدود ۱۱۶۰ ولت در خود این سیم‌پیچ است و ۲۷۰۰ ولت دیگر در هفت سیم‌پیچ ابررسانا.»

**U6 (UNCLEAR, safety)** p. 29. For the 20 to 40 seconds after pressing I do not know what the people do; the pinned person cannot leave. The page 28 box says everybody leaves at once. State what the
guideline says for this case; I have no source, so I give no text.

**U7 (UNCLEAR)** pp. 20 to 21 and Table 24.11. The text says a patent needs 2 W to start a quench; the data table assumes 200 W before the group's heaters work. The factor 100 is not mentioned. At 100 Ω it means about
140 V, which also explains the delay of 1.1 to 1.8 s. Add on p. 21: «در مدل، گرم‌کن هر بخش وقتی اثر می‌کند که توانش به ۲۰۰ وات برسد؛ با ۱۰۰ اهم این یعنی حدود ۱۴۰ ولت.»

**U8 (UNCLEAR)** p. 27, equation 24.10. 1.5 and 0.3 come from nowhere, L and A already mean inductance and copper area, and the pressure used for the gas density is not given. The text rejects only 150 mm, although 200 mm at
20 K gives 139 kPa, practically the 140 kPa of the rupture disc. Add: «۱٫۵ سهم ورود و خروج گاز و ۰٫۳ سهم هر زانو است.» (writer to confirm) and the gas pressure.

**U9 (UNCLEAR)** p. 16. «با سه سرعت درس پیش»: the previous lesson is the outside resistor. Corrected: «با سه سرعت بخش ۲۴٫۳: در طول سیم، در راستای شعاع و در راستای محور».

**W1 (WISH)** p. 11, Figure 24.3: the front is at 75 cm after 0.12 s, about 6.2 m/s, but the text says 5.7. Say in the caption that the piece had a starting length, if that is the reason.
**W2 (WISH)** p. 11: print the unit of c = 0.0167 J/(m K).
**W3 (WISH)** p. 21, Figure 24.7: the label says diodes in both directions, the symbol shows one.
**W4 (WISH)** p. 17, Figure 24.5, right: the label «با گرم‌کن» touches the blue curve.

## Lessons

| Section | Idea as I understood it | Something new, or only repeat? |
|---|---|---|
| 24.2 | The danger is energy that is not shared | New: energy per metre for another magnet |
| 24.3 | Heat made against heat lost at two ends; then a wave | Speed yes; minimum length only believed (U3). First place I could only believe |
| 24.4 | Temperature follows ∫I²dt | Same wire yes, other wire no (U2) |
| 24.5 | Fast dump needs V = 2E/(I₀τ) | New, fully; the best worked lesson |
| 24.6 | The coil is its own resistor, but one small coil takes all | Understood; the model itself I believe |
| 24.7 | Resistance in one place, induction everywhere | New: Exercise 24.6 solved before its answer |
| 24.8 | Share the quench; its own voltage drives the heaters | Idea yes; choice of R no (M1) |
| 24.9 | A bridge removes the induced voltage | New: Exercise 24.5 solved |
| 24.10 | Enough energy for all helium; vent and oxygen decide | Oxygen yes; pipe formula only used |
| 24.11 | The button is a deliberate quench | Yes, except fire (M2) |

## What I answered before the answers (pp. 34 to 35)

- Guess p. 8: the result is on the same page, so I saw it; not a real guess. Guess p. 16: central coil, right, from Figure 24.2.
- Self-tests: all agree with the printed answers in substance. 24.6 question 3: I offered the comparison of rows in Table 24.2, which changes size and field
  together; the printed answer (equal spreading, no field) is better. 24.7 question 2: I said exactly zero; the printed "nearly" is better.
- Your-turn steps: 16.5 s, 3.0 Ω, 1200 V; 1.9 s; 12 L. All agree.
- Exercises 1 to 8: all agree (5.4 kV and 7.7 Ω; 1 s and 0.06 million; 1400 and 800 V; 1.2 A and 14 W; 1.4). 9: right with the hint, but the fall from 1 to 20 Ω is not explained. 10: right causes.
  11: right only because p. 29 mentions rescuers. 12: guessed "up", right; not run.

## Pace

- Figures come before or beside their words, except Figure 24.7, which arrives in the middle of a long argument. Best: 24.6, 24.4, 24.2.
- Numbers hide the idea on pp. 21 to 23: heater circuit, cold diodes, stray field, axial force, switch, sensitivity and CLIQ in one lesson. This is where I would have stopped reading.
- Too dense also: REBCO on p. 25 (one paragraph) and pressure on p. 27. Too thin: the hot-spot integral (U2).
- Derivations 24.16: speed followed line by line. Minimum length: I could not see why the ends at T_s may be used, when heat still flows outside; the check says so only afterwards.

## The ten changes that help most

1. Justify 100 Ω, or choose 300 Ω (M1). 2. One rule for the button, with fire (M2). 3. Say why a closed loop ignores the outside resistor (U1).
4. Small property table and one slice by hand (U2). 5. Split 24.8: heaters first, then choice of R and field, then switch and failures; CLIQ to the end. 6. Correct the 150 K sentence (M3).
7. Name the active and the passive design everywhere (U4). 8. Settle 63 K against 35 percent (M4). 9. Finish the 2 cm question and show the factor 2 (U3). 10. The 1160 + 2700 V split (U5).

## Not checked

Sources, the companion programs, the model results (tables 24.2 to 24.6), the property fits and all safety statements against their guidelines. M4 is my estimate, not a calculation with the chapter's
data. `?@sec-…` marks were ignored as draft marks. Of `outline/decisions.md` I read only the lines on the reader's level.
