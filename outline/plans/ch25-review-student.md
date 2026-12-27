# Chapter 25: student review

All page numbers are the **printed** ones (image number minus 1). Read in order, pages 7 to 46.

**Counts:** WRONG 2 · MISLEADING 4 · UNCLEAR 11 · WISH 4.

**Verdict:** The opening question carries me to the last main lesson, and the answer (about 10 days, no margin) is understood and
used for a decision. Best lessons: 25.3 (tension against buckling), 25.6 (leak), 25.7 (current lead). Weakest: 25.5 (the figure
seems to contradict the scene), reading the capacity map in 25.8, and the last step from 29 to 10 days, which I had to build myself.

## 1. The story in six sentences

1. If the cooler stops, how long does the 3 T magnet last? Hadi says 29 days, from 1.5 W and 1500 L.
2. The cryostat is three shells; everything that crosses them must be tied to the shield, because the cooler takes far more heat there.
3. The outer wall is set by buckling, the straps by fatigue and shock, the blanket by contact, the vacuum by helium leaks.
4. The sum is about 1 W on the cold mass and 26 W on the shield; an aged 1.5 W cooler has no margin, so the 1.8 W model is chosen.
5. A sealed magnet carries heat as well as a bath but has a reserve of hours; gradients use up the margin.
6. Without the cooler the shield warms from 43 to 72 K, the leak triples, only 1000 L are usable: 10 days.

Breaks: M1 (is 10 days cautious or not?), U1 (29 to 10 is not shown as a chain), U2 (chapter 10 gave 22.8 days for the same failure).

## 2. Lessons

| Lesson | Idea as I understood it | Opening question answered? | First stop | New use, or repeat? |
|---|---|---|---|---|
| 25.2 Layers | Three shells, three bridges, tie each bridge to the shield | Yes; I could redraw it | p. 8: the wires are not in the drawing | New |
| 25.3 Vacuum vessel | Same pressure, but one wall is pulled and the other pushed | Yes, very clear | p. 11: 0.605Et/r | New: I got self-test 3 right |
| 25.4 Straps | Small section for heat, large for load; the shield takes the heat half-way | Yes | p. 14: where do 0.6 m fit? | New, but see W1 |
| 25.5 Blanket | Radiation plus contact | Half: the word "tighter" yes, the size of the effect no | p. 17: figure 25.5 | Repeat only |
| 25.6 Vacuum | Air freezes, helium does not; a tiny leak wins over years | Yes | p. 18: the balloon | New |
| 25.7 Current lead | Eliminate dx, then ρk depends on T only | Yes | none in steps 1 to 4; then "why is Q_h = 0 the minimum" | New |
| 25.8 Cooler | Two loads give two temperatures; age both | Yes | p. 25: "read the map" without showing how | New only after example 25.2 |
| 25.9 Bath or sealed | Transport needs grams, reserve needs litres | Yes | p. 27: dp/dT | New |
| 25.10 Gradients | Eddy heat, multiplied by vibration at resonances | Yes | p. 31: the slit "has two edges" | New for the duty cycle, otherwise belief |
| 25.11 Days | Shield warms, vapour limits it | Yes | p. 33: "three terms become equal" | New |

## 3. My answers before the solutions

- Guesses: outer wall (right); fatigue doubt about 4.4 (right direction, no number); 10 layers on the shiny surface "less" (**wrong**, a good
  surprise); lead 30 times (right, suggested by the question); 7 L about 5 h (right); main field matters (right).
- Guess of 25.11: **not a clean test**. I opened that page together with the next ones and saw the answer.
- Self-tests: all right except 25.4 (3): I said "pressure rises", the answer is the heater power. The heater comes only on p. 28 (U8).
- Example 25.2, my step: 44.8 K and 3.62 K, as printed. Exercises 1, 2, 3, 4, 6, 7: as printed. Exercise 5: I extrapolated to 68 K, the answer is 73 K (U9).

## 4. Findings

### WRONG

**W1 (WRONG, unless the slanted straps are meant to help)** p. 14. Now: «برای سادگی، چهار تسمه محوری نیز همین مقطع را دارند.»
Problem: the group assumes 3g **in every direction** (p. 13) and says that a strap only pulls. Of the four axial straps only the two at one end can
hold a push along the axis. How I know: 144/2 = 72 kN; 72 000/260 mm² = 277 MPa, above the allowed 200. Needed: 360 mm². Then all 12 straps have
8 × 260 + 4 × 360 = 3520 mm², heat 0.093 W and 2.1 W, still below the 0.1 W wanted. Corrected, ready to paste (numbers downstream move by about 0.01 W):
«در راستای محور، در هر تکان فقط دو تسمه از چهار تسمه کشیده می‌شوند. پس هر کدام ۷۲ کیلونیوتن می‌برد و ۳۶۰ میلی‌متر مربع مقطع می‌خواهد.»
If the 8 slanted straps share this load, the text must say so with the angle.

**W2 (WRONG)** p. 18. Now: «با این آهنگ، پر شدن یک بادکنک چند سال طول می‌کشد!» Problem: read as "a few years". How I know: a 3 L balloon at
atmospheric pressure is about 300 Pa m³; divided by 10⁻¹⁰ this is 3 × 10¹² s, about 95 000 years. The truth makes the surprise larger.
Corrected: «با این آهنگ، پر شدن یک بادکنک سه‌لیتری نزدیک صد هزار سال طول می‌کشد!»

### MISLEADING

**M1** p. 35. Now: «پس ۱۰ روز عددی محتاطانه است، نه یک حد اثبات‌شده؛ اتصال ضعیف بخار به سپر آن را کوتاه‌تر می‌کند.» Problem: "cautious" and "may be shorter"
together. The cold blanket is a cautious input, but η = 0.5 is only assumed, and table 25.6 gives 3.7 days at η = 0. Corrected:
«پس ۱۰ روز یک برآورد است، نه حد پایین. مقدار عایق سمت سرد محتاطانه است، ولی η = 0.5 فقط فرض است: اگر اتصال بخار به سپر ضعیف باشد، زمان تا کمتر از ۴ روز کوتاه می‌شود.»

**M2** p. 17, figure 25.5. Problem: the dashed curve is called «فقط تابش», and the caption lets me think that the gap is contact. But the first term of equation 25.4
alone gives 27.5/31 = 0.89 W/m² at 30 layers, and the dashed curve shows about 0.4. By the equation contact is only 17 % of the heat. The dashed curve seems
to be the ideal formula of chapter 10. Corrected label: «رابطه آرمانی فصل ۱۰»; the other curve: «معادله 25.4». Caption, second sentence:
«منحنی خط‌چین رابطه آرمانی فصل ۱۰ است. پتوی واقعی بیش از آن گرما می‌رساند، چون هم تابش آن بیشتر است و هم لایه‌ها تماس دارند.»

**M3** p. 16 and 17: the scene says 60 layers are worse, the figure falls all the way to 60. A reader who trusts the figure believes that Maryam is right. The
size of the effect is also missing. How I know: 60 layers beat 30 loose ones unless (27.5 + x)/61 > 1.08, so x > 38 instead of 5.8. Add to the text:
«۶۰ لایه شل باید 0.55 وات بر متر مربع برساند. برای اینکه از ۳۰ لایه شل بدتر شود، تماس باید بیش از شش برابر شود؛ فشردن پتو چنین اثری داشته است.»
(The last clause needs the expert.) Add to the caption: «هر دو منحنی برای پتویی با چگالی ثابت‌اند؛ پتوی فشرده روی آن‌ها نیست.»

**M4** p. 17. Now: «دلیل آن را در معادله 25.4 ببینید: …». Problem: the equation with N = 10, 50 K and 4.2 K gives 18 mW/m², not 50. So it explains why the blanket
is no better than the shiny foil (14), but not the 50. Corrected: «معادله 25.4 برای این پتو ۱۸ میلی‌وات بر متر مربع می‌دهد که بیشتر آن تماس است: تابش با T⁴ ولی تماس تقریباً با T² کم می‌شود. بقیه تا ۵۰ میلی‌وات سهم درزها و سوراخ‌هاست.»

### UNCLEAR

**U1** p. 33 and 34: Hadi's 29 days is refuted by three causes, but no line shows what each costs. Neat fact not used: with the right load (1.04 W) and the right volume
(1000 L) his method gives 29 days **again**. So the whole difference is the shield. Add after table 25.6:
«حساب هادی را با عددهای درست تکرار کنید: ۱۰۰۰ لیتر با ۱٫۰۴ وات باز هم حدود ۲۹ روز می‌دهد. دو خطای او یکدیگر را پوشانده بودند: حجم را زیاد گرفته بود و بار را هم زیاد. آنچه ۲۹ را به ۱۰ می‌رساند، گرم شدن سپر است که نشت را نزدیک سه برابر می‌کند.»

**U2** p. 34: do the numbers of chapter 10 disturb? **0.49 W: no**, p. 27 explains it. **The three weeks: a little.** The worked example of chapter 10 has the same
failure and the same 1500 to 500 L, and answers 22.8 days. Here the «۲۲ روز» appears without a word that I have seen it before. Add:
«این همان ۳ درصدی است که در مثال فصل ۱۰ به حدود سه هفته رسید. آنجا آهنگ یک دستگاه ساخته‌شده را گرفتیم؛ اینجا گرمای طرح خودمان را.»

**U3** p. 35: which assumptions decide the answer? I found η (table), the start level and the cold surface, but spread over two pages, and the 500 L limit is not tested.
Add: «سه فرض پاسخ را تعیین می‌کنند: سهم سپر از سرمای بخار (۳٫۷ تا ۱۵ روز)، شار عایق سمت سرد (با سطح براق ۱۴ تا ۲۰ روز) و مایع قابل استفاده (هر ۱۰۰ لیتر حدود یک روز).»

**U4** p. 25, reading the map: the text gives 43 K without showing how. Example 25.2 does this well, ten pages later. Add before «طبقه اول به ۴۳ کلوین می‌رسد»:
«میان خط‌چین ۲۰ و خط‌چین ۴۰ وات، حدود یک‌سوم راه را بروید؛ سپس میان خط آبی ۰ و خط آبی ۱٫۵ وات، حدود دوسوم راه بالا بروید. زیر این نقطه دمای طبقه اول و سمت چپ آن دمای طبقه دوم را بخوانید.»
Write 0, 20, 40, 60 on the dashed lines; now only the caption has them.

**U5** p. 14, figure 25.4: the strap is 0.6 m long, but the coils end at 0.95 m and the wall is at 1.05 m, a gap of 10 cm. In the drawing the straps run into the blue vessel.
I could not see how they fit, and self-test 2 depends on it. Say how, for example (expert to confirm): «تسمه‌ها در دو سر آهنربا مورب کشیده می‌شوند؛ به همین دلیل از فاصله ۱۰ سانتی‌متری دو پوسته بلندترند.»

**U6** p. 33. Now: «در حالت پایا سه جمله با هم برابر می‌شوند.» They are not equal, they balance. Corrected: «در حالت پایا گرمایی که در سپر می‌ماند با گرمایی که بخار از سپر می‌برد برابر است.»

**U7** p. 31. Now: «به همین دلیل شکاف سپر، که در بخش 25.5 دیدیم، دو لبه دارد: …» On p. 18 the slit really has two edges that overlap, so I read this literally.
Corrected: «به همین دلیل شکاف سپر هم سود دارد و هم زیان: جریان سپر را کم می‌کند، ولی میدان بیشتری را به مخزن می‌رساند.»

**U8** Used before explained: «حاشیه سردساز» p. 19 (explained p. 25); heater as the sign of health, needed in self-test 25.4 (3) on p. 15 (explained p. 28).
Add to that question: «(راهنما: سردساز کمی بیش از نیاز توان دارد و یک گرمکن اضافه آن را مصرف می‌کند.)»

**U9** p. 38, exercise 5: 71 W lies outside the lines of figure 25.8 (last one 60 W), so "read" is not possible. I got 68 K, the answer is 73 K. Add: «خط ۶۰ وات را به اندازه نیم فاصله ادامه دهید؛ پاسخ تقریبی است.»

**U10** One load, several values: 0.95 (p. 28), 1.02 (p. 29), 1.0, 1.04 and 1.06. Only table 25.4 lets me guess why. p. 29: say where 1.02 comes from, or use 1.04 (4.8 h).
Also table 25.3: the printed rows add up to 1.28 and 26.1, the sums say 1.29 and 26.0. Add: «جمع‌ها پیش از گرد کردن حساب شده‌اند.»
And p. 27 says 0.49 W needs a shiny surface **and** closed gaps, while table 25.11 gives 0.49 for the shiny surface alone.

**U11** p. 22: the trick itself is clear; I could follow every line and see section and length vanish. Two gaps: the minus sign in step 2, and why Q_h = 0 is the least when Q_h can also be
negative. Add: «علامت منفی از آنجاست که x به سوی سر گرم زیاد می‌شود و Q در آن جهت کم.» and «Q_h به توان دو آمده است؛ پس چه گرما از اتاق وارد شود و چه به اتاق برگردد، Q_c بزرگ‌تر می‌شود.»

### WISH

**S1** p. 23, figure 25.7: the axis is relative, so I still cannot choose a wire. Print the best L/A for 500 A in copper once.
**S2** p. 15: 107 MN/m comes from nowhere. Give the elastic modulus used (I find about 62 GPa backwards) and the formula.
**S3** p. 8, figure 25.2: the text names straps, neck and wires as bridges; the drawing and its caption have no wires. Add one thin line, or a word in the caption.
**S4** p. 36, example 25.1: "needs a separate check" hides a failure. At 2.5g sideways I get 36.8 kN per strap and 347 MPa, above 200. Make it the reader's step.

## 5. Lines I could not get from the one before

- p. 11: 0.605Et/r, given without source or reason. **This is the first place where I could only believe.**
- p. 12: equation 25.3 (it is honestly presented as a cited formula). p. 41, step 2: the bending equation of a ring.
- p. 27: dp/dT; I do not remember it from chapter 10. One sentence on its origin is enough.
- p. 25: how the load falls from 1.29 to 1.06 W between 50 and 45 K.

## 6. Pace, figures, numbers

- Figures come at the right place, except the right part of figure 25.3: «فشار کمانش» stands there before buckling is explained below it.
- Numbers hide the idea on p. 11 (34, 807, 1, 13 MPa in one block) and p. 25 (1.29, 1.06, 1.44, 0.38, 43, 45, 50).
- Too dense: the neck with equation 25.6 (p. 23 and 24), at the end of a lesson about something else. It deserves its own heading and one sentence that it returns in 25.11.
- Too thin to use: vibration (p. 31), the pressure relief path (p. 20, rightly left to specialists).
- **Where I would have stopped:** p. 25 and 26, at the map. Next candidate: p. 11 and 12.

## 7. The ten changes that help most

1. W1 axial straps. 2. U1 the chain from 29 to 10 days. 3. M1 "cautious". 4. M2 and M3 blanket figure and size of the effect. 5. U4 a guided reading of the map.
6. U3 the three deciding assumptions together. 7. U2 the three weeks of chapter 10. 8. W2 balloon. 9. U5 where the strap fits. 10. M4 the 18 mW.

## 8. Not checked, and limits of this reading

- No source was opened; cited values, the maker's maps and the table of products are taken as printed. The companion program was not run, so exercise 10 and tables 25.6 and 25.11 are unchecked except for simple sums.
- The dashed curve of figure 25.5 was read by eye.
- Pages were opened three to eight at a time, so some answers were near; the guess of 25.11 is spoiled.
- After reading, I searched chapter 10 for its 0.49 W and its weeks, and looked at the first part of the student report of chapter 22 for the form only.
