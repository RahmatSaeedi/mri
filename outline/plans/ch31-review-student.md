# Ch 31, student review

Read: every page image p08 to p41, once, in order; printed page = image minus 1, and all page numbers below are printed
pages. Also `outline/decisions.md` and the closing pages of Ch 7, 8, 15 and 29 (Ch 7 only its first part; of Ch 8 and 15
the summary, exercises and part of the answers). Not read: plan, ledger, chapter source, sources, other reviews.
"How I know" is hand arithmetic from the printed numbers, unless stated otherwise.

**Counts: WRONG 2, MISLEADING 4, UNCLEAR 12, WISH 4.**

## The four special questions

1. **Energy store, not plate.** From **page 10**. Table 31.1 (flat part takes 3260 J) next to 8.9 kJ in the bank (page 9)
   was enough to predict the answer: about 5.6 kJ left, so about 1.8 kV instead of 2250. Page 20 gave me the word
   «حاشیه ولتاژ»; pages 27 and 28 confirmed it with numbers. Good: the reader can solve the riddle before the text does.
2. **Switching, averaging, ripple.** Averaging and ripple: yes, from Table 31.2 alone. Not the bridge: the diode is used without
   explanation, and why "in turn" gives half the step twice per period has to be believed (U3, U4).
3. **The loop and the hidden fault.** What the loop does: yes (Table 31.5, Figs 31.6 and 31.7). Why it hid the fault: only from the
   words on pages 20 and 28. No figure shows the on-fraction rising while the current stays right (U1).
4. **Build or open.** No sentence invites it, and the two boxes are strong. Three places are weaker than the boxes: M4, U11, U12.

## Story in six sentences

Two equal pulses are sent; the second rise is late although the plate looks sufficient. Current is stored energy, lent by a
capacitor bank and mostly returned, but the flat part turns 3.3 kJ into heat. Switches make any average voltage, and bridges in
turn make the ripple harmless to the image. A loop corrects the current, but delay limits its gain and it cannot make voltage that
the bank lacks. Switch heat, eddy currents and faults add their own demands. The second rise found 1783 V instead of 2180 V, so the
order sheet must name the voltage left at the last rise, bank energy, supply power and the test pulses.

Breaks: the bank changes from 2250 to 2500 V without notice (M1); pages 21 to 26 (field, heat, faults) leave the riddle for six pages.

## Lessons

| Lesson | What I understood | Question answered | First stop | New ability |
|---|---|---|---|---|
| 31.2 energy | Current is stored energy; the mains only replaces heat | yes | «از دید سیم‌پیچ» | yes: predicted the riddle |
| 31.3 switch | On-fraction sets the average, the coil smooths | yes | diode, page 12 | yes: ripple for other values |
| 31.4 steps | Smaller, more frequent steps, same switches | yes | "twice per period" | yes: three bridges |
| 31.5 tolerance | Area of the error counts, not height | yes | $\Delta I/(16f)$ | yes |
| 31.6 loop | Late correction overshoots | yes | the phase paragraph | by steps yes, by phase only repeat |
| 31.7 forward | Compute the known voltage, correct the rest | yes | windup | yes |
| 31.8 field | Right current is not right field | yes | −2.43 percent | partly |
| 31.9 heat | Conduction and switching loss | yes | "21 times" | yes |
| 31.10 fault | The 275 J must go somewhere | yes | 12 mF appears | yes |
| 31.11 sheet | Choose by the voltage left at the last rise | yes | energy sum, page 29 | yes: did exercise 9 |
| 31.12 bench | Heat is small there, noise decides | yes | decibel line | partly |

## What I answered before looking

- Guesses. Page 11: no jump, slow rise and fall: right. Page 17: I expected zero after two steps: wrong, useful. Page 21: no: right.
- Self-tests: 31 of 33 agree with the printed answers. Different: 31.6 no. 3 (W1), and 31.9 no. 2, where I said "about half" for silicon and the answer is 35 percent.
- "Your turn": 31.1 gave 1105 V, 17 V margin; 31.2 gave 0.005 rad. Both agree.
- Exercises 1 to 6 and 8 agree. 7: I named an empty bank and hot copper. 9: 3.5 mF, agrees. 10: 2131 V by hand, agrees.

## WRONG

**W1 (WRONG)** page 18, self-test 3, and its answer on page 35. Now: «چرا عوض کردن سیم‌پیچ با نیمی از القاوری، بی‌تغییر $K$، می‌تواند حلقه را ناپایدار کند؟»
Answer: «چون $g=KT/L$ دو برابر می‌شود». Problem: the design has $g=0.35$; doubled it is 0.70, still below the limit $g=1$ given on the same page,
so this loop does not become unstable. How I know: 0.35 × 2 = 0.70; derivation 2 on page 37 says the error vanishes for $g<1$. Ready to paste, question:
«القاوری سیم‌پیچ نصف می‌شود و $K$ تغییر نمی‌کند. $g$ طرح چقدر می‌شود؟ آیا حلقه هنوز پایدار است؟ با یک‌سوم القاوری چطور؟»
Answer: «$g=KT/L$ از ۰٫۳۵ به ۰٫۷۰ می‌رسد؛ هنوز پایدار است، ولی نوسان دیرتر از میان می‌رود. با یک‌سوم القاوری $g=1.05$ است و حلقه ناپایدار می‌شود.»

**W2 (WRONG)** pages 28 and 29, sums that do not close. (a) Table 31.10, column x: 1968+153+59+7+23+39 = 2249, printed total 2260 "rounded up"; y gives 2335 (2340)
and z 2198 (2200), so x should print 2250. (b) $2(299)+(208+18-20)\times20-267-200=4251$, printed 4240. (c) Table 31.9: $\sqrt{2\times5550/0.0035}=1781$, printed 1783.
Perhaps all three come from unrounded inputs; I did not check the program. The reader is asked to do these sums by hand. Ready to paste for (b): «$\approx4250\ \mathrm{J}$» ($C$ stays 11 mF).
For (a): «2250», or if the unrounded sum is above 2250, under the table: «جمع با عددهای گردنشده حساب شده است.» Exercise 9 uses 2260 and must follow. For (c) the same note under Table 31.9.

## MISLEADING

**M1 (MISLEADING)** page 11, first paragraph of 31.3. Now: «از ۲۵۰۰ ولت خازن فقط ۱۳۶ ولت به سیم‌پیچ می‌رسد». Problem: two pages earlier the bank has 2250 V. The 2500 V design is chosen
only on page 29, but it is used on pages 11, 13, 14, 24, 25 and 26, and page 26 adds a 12 mF bank. I thought I had missed a page. Ready to paste, before that sentence:
«از اینجا تا بخش @sec-ch31-j-sheet با بانکی کار می‌کنیم که هادی در پایان فصل برمی‌گزیند: ۲۵۰۰ ولت و ۱۲ میلی‌فاراد. بانک صحنه آغاز ۲۲۵۰ ولت و ۳٫۵ میلی‌فاراد بود.»

**M2 (MISLEADING)** page 30, "third way". Now: «با نرخ ۱۴۰ … همان پلاک ۲۲۵۰ ولت و ۳٫۵ میلی‌فاراد کافی است … با نرخ ۱۶۰ دیگر کافی نیست (۶۱ آمپر)». Problem: with the only leftover voltage
I remember, 1783 V, rate 160 should work: 0.8 × 2037 + 136 = 1766 V. The numbers make sense only with hot copper and cable (Table 31.11: 1650 V), which is not said.
Ready to paste (if the runs were hot): «با مس داغ و کابل، نرخ ۱۴۰ …».

**M3 (MISLEADING)** page 24, Fig 31.9 and the text under it. The figure is for 382 A; the next sentence, «در سیلیسیم، دو اتلاف در ۲ کیلوهرتز برابر می‌شوند و در کاربید سیلیسیم در ۳۲ کیلوهرتز»,
follows from the 1200 A numbers (12.6 and 9.0 kW). «این مقایسه ۲۱ برابری» was never stated, and in the figure the ratio near 31 kHz is about 10. Ready to paste:
«در ۱۲۰۰ آمپر، دو اتلاف در سیلیسیم در ۲ کیلوهرتز …» and «در ۱۲۰۰ آمپر، اتلاف کلیدزنی این سیلیسیم ۲۱ برابر کاربید سیلیسیم است ($183/8.8$). این نسبت را نباید به همه تقویت‌کننده‌ها تعمیم داد.»

**M4 (MISLEADING)** page 26, discharge. Now: «رسیدن به ۵۰ ولت ۲۳۵ ثانیه طول می‌کشد.» Problem: it reads as "wait four minutes"; the box that forbids this is overleaf. Ready to paste, directly after it:
«این عدد زمان انتظار ایمن نیست؛ فقط نشان می‌دهد که حتی با مقاومت سالم، ولتاژ دقیقه‌ها می‌ماند.»

## UNCLEAR

**U1 (UNCLEAR)** page 28, Fig 31.10: the hidden fault is told, not shown. Add under the bank voltage, on the same time axis, the on-fraction (bank voltage needed over bank voltage present):
in the flat part it creeps from about 6 to 8 percent (136/2213, 136/1753), in the second rise it reaches 100. Ready to paste, caption: «پایین: نسبت زمان روشن. در بخش تخت آرام زیاد می‌شود و جریان درست می‌ماند؛ در خیز دوم به یک می‌رسد و حلقه دیگر چیزی برای افزودن ندارد.»

**U2 (UNCLEAR)** page 9. Now: «بانک از دید سیم‌پیچ ۳٫۵ میلی‌فاراد است». "Seen from the coil" is explained nowhere before page 29 («۲۴ میلی‌فاراد در هر پل»). Ready to paste:
«هر یک از دو پل بانکی ۷ میلی‌فارادی دارد. دو بانک پشت سر هم‌اند، پس ظرفیتی که سیم‌پیچ می‌بیند نصف است: ۳٫۵ میلی‌فاراد.»

**U3 (UNCLEAR)** page 12: transistor and diode are used as known; the current path in the pause is not in the figure. Ready to paste: «دیود قطعه‌ای است که جریان را فقط در یک جهت عبور می‌دهد.»
And a fourth small picture in Fig 31.4: all switches off, current through two diodes back into the capacitor. Page 25 needs the same picture.

**U4 (UNCLEAR)** page 13, second and third way: why the output pulses twice per period. This is the first place where I could only believe. Ready to paste: «هر نیم‌پل در هر دوره یک بار روشن و یک بار خاموش می‌شود. چون دو نیم‌پل
در زمان‌های جدا عوض می‌شوند، اختلاف ولتاژ دو سر سیم‌پیچ در هر دوره دو بار از صفر به ۲۵۰۰ ولت می‌رود.»

**U5 (UNCLEAR)** page 15. Now: «مساحت دور از میانگین … حداکثر $\Delta I/(16f)$». I got $\Delta I/(8f)$, the area of a half wave; the factor 2 is explained only on page 37. Ready to paste:
«مساحت یک نیم‌موج $\Delta I/(8f)$ است. جابه‌جایی $k$ میان دو حد نوسان می‌کند که به این اندازه فاصله دارند؛ پس از میانگین خود حداکثر $\Delta I/(16f)$ دور می‌شود.»

**U6 (UNCLEAR)** page 17, «همین حرف با فاز»: four new things in six lines (loop gain, crossover, delay phase, margin) and no picture. The densest place of the chapter. The formula also puts the limit at
$g=\pi/3\approx1.05$ while page 18 says 1. Ready to paste, at its start: «گام به گام دیدیم چه رخ می‌دهد. اکنون همان را برای یک موج سینوسی می‌گوییم تا بتوان بهره را بی جدول حساب کرد.» And after eq. 31.6:
«این رابطه تقریبی است: حاشیه صفر را در $g=1.05$ می‌دهد و جدول در $g=1$.»

**U7 (UNCLEAR)** page 18. Now: «زمان این حلقه حدود ۲۳ میکروثانیه است». Not said which time. Ready to paste: «زمان واکنش این حلقه، $1/\omega_c=T/g$، حدود ۲۳ میکروثانیه است».

**U8 (UNCLEAR)** page 21 and Fig 31.8: the gradient gets slightly worse during the flat part, but Ch 8 taught me that eddy currents die out and the field recovers. The reason (a negative term with 58 ms fades before the positive one with 105 ms) is not said.
Ready to paste: «جمله منفی به میدان کمک می‌کند و زودتر از میان می‌رود؛ پس در این ۲۰ میلی‌ثانیه کمبود کمی بیشتر می‌شود، نه کمتر.»

**U9 (UNCLEAR)** pages 7, 9 and 28: the voltage at the end of the rise is 2180, 2170 and 2180; from the two parts on page 9 I get 2037+136 = 2173. Use one number, or say what the extra few volts are.

**U10 (UNCLEAR)** page 31: «۱٫۷ ولت … ۷۳ نانوولت: ۱۴۴ دسی‌بل کمتر». I get 147 from the printed numbers; 144 only if the amplitude is first divided by $\sqrt2$. Ready to paste: «مقدار مؤثر آن ۱٫۲ ولت است».

**U11 (UNCLEAR)** page 25, safety. Now: «هنگام آزمون ایمنی هر سه راه باید سنجیده شود». Who tests is not said. Ready to paste: «سازنده باید در آزمون ایمنی هر سه راه را بسنجد».

**U12 (UNCLEAR)** page 32, safety. Now: «این طرح هنوز ساخته و آزموده نشده است». «هنوز» sounds like "your turn", against the ban on page 8. Ready to paste:
«این طرح فقط محاسبه است؛ ساخته و آزموده نشده و دستور ساخت نیست.»

## WISH

- **S1** pages 11 and 17: the answer stands directly under the guess box. Put one line of text or a page break between them.
- **S2** page 14, self-test 3: say where $D=0.11$ comes from: «($136/1250$)». With the whole bank I got 0.054.
- **S3** page 23: three long names with English in two lines. State first what differs for the reader: one is slow and carries much current, the other is fast.
- **S4** page 29: the energy sum in one line. Set it as a ledger like Table 31.9, which I followed at once.

## The other questions of the task

- **Does the opening carry to the last main lesson?** Yes. Self-test 3 on page 21 and Table 31.9 bring it back. It is weakest in 31.8 and 31.9.
- **Figures before words:** good in 31.1, 31.6 and 31.10. Fig 31.4 comes after the words but is needed for them. Fig 31.5 comes after three paragraphs that are hard without it.
- **Numbers hiding the idea:** page 23 to 24 (heat) and page 31 to 32 (bench).
- **Too thin:** diode; the hidden fault in a picture. **Too dense:** page 17 below, page 24 «دمای پیوند», page 31 «کلیدزن و نوفه».
- **Repetition:** the "plate is the full bank" sentence on pages 28, 30 and 33 is useful, not tiring.
- **Where I would have stopped:** page 17, the phase paragraph; second, page 24.
- **Derivation lines I could not get:** $\Delta I/(16f)$ (U5) and "1100 W per module" on page 24, where the share of the busiest switch is not shown.

## Ten changes that help most, in order

1. Announce the change from 2250 V to 2500 V and 12 mF (M1).
2. Show the on-fraction under the bank voltage (U1).
3. Correct self-test 3 of 31.6 (W1).
4. Make the sums of pages 27 to 29 close (W2).
5. "Not a safe waiting time" beside the 235 seconds (M4).
6. One sentence on the diode and a fourth bridge picture (U3).
7. Why the output pulses twice per period (U4).
8. Introduce the phase paragraph and say it is approximate (U6).
9. State the current for Fig 31.9 and the origin of "21 times" (M3).
10. Say "hot copper" at rates 140 and 160 (M2).

## Not checked

Sources and citations; data-sheet values; simulated numbers (158 A, 41 µs, Tables 31.11 and 31.12, eddy-current terms); the companion program; whether W2 comes from rounding;
nerve ratios; language in detail. An AI reader finds gaps, but does not prove that people learn from the page.
