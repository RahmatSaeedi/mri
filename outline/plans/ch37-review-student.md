# Chapter 37, student review

Print read: `_render/accept-ch37/` p08 to p44, once, in order. Pages below are **printed** page numbers.
**Counts: WRONG 3, MISLEADING 5, UNCLEAR 9, WISH 4.**

## Findings

### WRONG

**W1 (WRONG)** p. 19, idea box (`_37-e-body.qmd:47`). Now: «تماسی دو در دو سانتی‌متری داغ‌ترین ده گرم را پنج برابر گرم‌تر می‌کند.»
Problem: five is the ratio of W/kg, not of warming. How I know: p. 22 says the temperature rise is 3.7 times (18.4/5.0). This is the box a reader remembers, just before the lesson that separates watts from degrees.
Paste: «در مدل ما، با یک عدد برای کل بدن، تماسی دو در دو سانتی‌متری SAR پرجذب‌ترین ده گرم را پنج برابر می‌کند. افزایش دما را درس بعد جداگانه حساب می‌کند. میانگین کل بدن حالت دست‌ها را نشان نمی‌دهد.»

**W2 (WRONG)** p. 35, «وارسی» of the studio (`_37-s-studio.qmd:52`). Now: «درگاه ۱، درگاه ۲، و هر دو با دو فاز مخالف. این چهار اندازه‌گیری Q آن نقطه را، از جمله بخش حقیقی درایه بیرون قطر، می‌دهد».
Problem: opposite phases give the real part twice and never the imaginary part, so they do not give Q. The heat term is 2|w1||w2|(Re Q12 cos φ − Im Q12 sin φ). Quadrature (90°) depends only on the missing part, and the proposed drive (80°) depends on it strongly.
How I know: algebra from eq. 37.8. With the hip values of p. 25 (0.41 and 0.07) the two terms at 80° are about equal: 0.41×0.17 = 0.07 and 0.07×0.98 = 0.07.
Paste: «درگاه ۱، درگاه ۲، و هر دو با اختلاف فاز صفر و ۹۰ درجه. این چهار اندازه‌گیری $\mathbf Q$ آن نقطه را می‌دهد: دو درایه قطر، و بخش حقیقی و موهومی درایه بیرون قطر. نتیجه می‌تواند با مدل مخالفت کند. اندازه‌گیری توان به‌تنهایی این کار را نمی‌کند.»

**W3 (WRONG, small number, repeated three times)** pp. 30, 36, 38 (`_37-j-answer.qmd:17`, `_37-z-closing.qmd:3` and `:66`). Now: «تماس کمتر از یک وات».
Problem: 0.7 W belongs to the hand calculation (83 W/kg). These places give the model's 116 W/kg, and 116 × 0.0087 kg = 1.0 W. The conclusion stays: under 1 % of 135 W.
Paste, all three: «تماس حدود یک وات از ۱۳۵ وات را می‌گیرد، کمتر از یک درصد.» (p. 14 is right as it stands.)

### MISLEADING

**M1 (MISLEADING, safety)** p. 20. Now: «به همین سبب ۱۰ ثانیه با دو برابر حد، بافت را چندان گرم نمی‌کند: 4×10/3421 = 0.012 کلوین.»
Problem: it uses the whole-body average for "tissue", the very error the chapter warns about. It reads as "10 seconds never matter".
How I know: at the contact, 2×116×10/3421 = 0.68 K, 58 times more.
Paste: «ده ثانیه با دو برابر حد، **میانگین** کل بدن را فقط $4\times10/3421=0.012$ کلوین گرم می‌کند. ولی نقطه تماس در همین ده ثانیه $2\times116\times10/3421=0.7$ کلوین گرم می‌شود. پس این عدد کوچک درباره نقطه داغ چیزی نمی‌گوید.»

**M2 (MISLEADING)** p. 36, proposed decision. Now: if the phantom measurement does not match the model's Q, «به راندن ربعی با T_R دست‌کم ۶٫۰ ثانیه برمی‌گردیم».
Problem: the 6.0 s comes from the same model that has just failed. Quadrature also has the highest 10 g heat of the four drives (table 37.11) and needs 16.6 kW in the weak-efficiency case.
Paste: «اگر اندازه‌گیری فانتوم با $\mathbf Q$ مدل نخواند، هیچ راندنی را برنمی‌گزینیم: $T_R$ برابر ۶٫۰ ثانیه برای راندن ربعی هم از همین مدل آمده است. نخست علت اختلاف را می‌یابیم و حساب را تکرار می‌کنیم.»

**M3 (MISLEADING)** pp. 35 and 36. The answer says the 2 to 3 % margin of «کمترین گرما» is smaller than the model's error. Then the decision uses exactly that margin as its reason, at T_R = 4 s. The power is also at the edge: 11.8 of 12 kW. The student learns that a pass by 2 % is a pass.
Paste, into the decision: «چون فاصله ۱٫۹۵ تا ۲ از خطای مدل کوچک‌تر است، $T_R$ را ۴٫۵ ثانیه می‌گیریم؛ SAR در بدترین مدل ۱٫۷ می‌شود و بهای آن ۱۲ درصد زمان است. توان ۱۱٫۸ کیلووات هم در لبه ۱۲ است و باید با اندازه‌گیری بازده تأیید شود.» (1.95×4/4.5 = 1.73.)

**M4 (MISLEADING, safety)** pp. 25 and 26. «درگاه ۲ تقریباً هیچ جریانی از تماس نمی‌گذراند» and 0.9 W/kg in table 37.6. I concluded "port 2 makes contact harmless". The correction comes ten pages later (p. 35).
Paste after table 37.6: «این نتیجه فقط برای حلقه‌ای است که در صفحه بازو و تنه قرار دارد. حلقه‌ای با راستای دیگر، مانند دو ساق روی هم، می‌تواند با درگاه ۲ گرم شود. هیچ راندنی جای برداشتن تماس را نمی‌گیرد.»

**M5 (MISLEADING)** p. 12, idea box (`_37-b-averages.qmd:52`). Now: «میانگین کوچک‌تر همیشه می‌تواند جایی را پنهان کند». Read plainly it says that a *smaller* average hides more, the reverse of fig. 37.4.
Paste: «هر میانگینی می‌تواند جایی کوچک‌تر را پنهان کند که SAR آن بسیار بیشتر است.»

### UNCLEAR

**U1** pp. 18 and 23. The same protocol (B1rms 1.82) gives 2.0 W/kg in the body model and 1.1 W/kg in the console lesson. I went back to look for my mistake. Paste on p. 23: «همین پروتکل در مدل بخش ۳۷.۶ به بدن ۱۳۵ وات می‌داد و اینجا ۸۴ وات می‌دهد. آنجا بدن مدل بود و اینجا فانتوم @sec-ch33 است. پس $B_1$ یکسان، SAR یکسان نمی‌دهد.» The expert should confirm that this is the whole reason.

**U2** pp. 11 to 36, «داغ‌ترین ده گرم». "Hottest" is used for W/kg, and in table 37.4 «داغ‌ترین نقطه» is used for temperature. Paste at the first use (p. 11): «در این فصل «داغ‌ترین ده گرم» یعنی ده گرمی که بیشترین SAR را دارد. دما را بخش ۳۷.۷ جدا حساب می‌کند.»

**U3** p. 28. Fig. 37.13 shows zero current at the wire ends, but the text says «همه این جریان باید از سطحی کوچک وارد بافت شود». Which current? Paste: «شکل، سیمی را نشان می‌دهد که سر آن آزاد است. اگر سر سیم به پوست برسد، جریان در آن سر دیگر صفر نیست: بخشی از آن از سطحی کوچک وارد بافت می‌شود؛ همان تنگی بخش ۳۷.۴.»

**U4** p. 13, step 4. 1/(4σa) is given without reason or source, and the four derivations of 37.18 do not contain it. **This is the first place where I could only believe.** It is a quarter of the total resistance (89 of 364 Ω). Add a derivation or at least: «این رابطه را بدون اثبات می‌آوریم: مقاومت میان دایره‌ای به شعاع $a$ روی سطح و بافتی بسیار بزرگ. کوچک‌تر شدن $a$ آن را زیاد می‌کند.»

**U5** p. 34, table 37.11. The columns «بدن پهن‌تر» and «بافت ماهیچه» do not say whether there is contact. Task 4 does not say which body to use; the answer uses the main model only (the muscle model with quadrature gives 2.96×15.6 = 46, not 23). Paste, caption: «دو ستون آخر بدون تماس‌اند.» Task 4: «… در مدل اصلی، بدون تماس و با تماس، بیابید.»

**U6** p. 35, task 5. «چند برابر» has two right answers: 2.7 without contact and 81.9/25.0 = 3.3 with contact. The marking accepts only 2.7. Paste, marking: «عدد ۲٫۷ (یا با تماس ۳٫۳) و پایش هر درگاه.»

**U7** p. 27, self-test 2. With a constant sum of squared currents the contact doubles (16.2 to 32.3); with constant absorbed power it rises from 116 to 164. I answered "doubles" and was marked wrong. Paste: «پایشگری فقط جمع توان **جذب‌شده** از دو درگاه را می‌بیند. …»

**U8** p. 37, exercise 6. The answer uses skin density 1109, which the exercise does not give. Add «چگالی ۱۱۰۹ کیلوگرم بر متر مکعب».

**U9** p. 11, table 37.1. «کنترل‌شده سطح یک» heads a column one page before it is explained. Move that bullet above the table. In table 37.3 (p. 18) say what the dashes mean: «– : حساب نشده است.», if that is so.

### WISH

**H1** p. 14 or 29. The rule I take away is "thick insulating pad", but nothing explains why cloth is not enough. Eq. 37.3 alone suggests that any insulator opens the circuit. One line is enough: «پارچه نازک مدار را باز نمی‌کند. دو سطح ۴ سانتی‌متر مربعی با نیم میلی‌متر فاصله هوا خازنی حدود ۷ پیکوفارادند و امپدانس آن در ۱۲۷٫۷ مگاهرتز حدود ۱۸۰ اهم است، کمتر از ۳۶۴ اهم بقیه مدار. پس جریان همچنان می‌گذرد.» (My arithmetic: C = 7.1 pF, X = 176 Ω. The expert should check it.)

**H2** p. 11, fig. 37.4. Bars on a logarithmic axis that starts at 1: 57 looks only about six times 2. The idea is a ratio of 28. Use dots, or write «۲۸ برابر» on the figure.

**H3** p. 21. After SAR/W, say why the contact does not reach 116/2.32 = 50 K: conduction to the cold surroundings leaves about 23 K at 30 minutes. That makes eq. 37.6 useful. Also say why the first minute is 2.3 K when p. 20 gives 2: the point absorbs more than the average of its ten grams.

**H4** p. 35. The studio answers start under the tasks, on the same page. Start them on a new page.

## The five special questions

1. **Why the console shows the same number.** After printed p. 14, partly: 0.7 W of 135 W. After p. 23, fully: no input of eq. 37.7 knows the hand. One doubt stayed: on p. 18 *we* scale both scans to 2.0, so the equality looks imposed. The 2 % on p. 23 answers it and belongs in the final answer, p. 30: «با همان جریان سیم‌پیچ، تماس توان جذب‌شده را فقط ۲ درصد عوض می‌کند.»
2. **Power, whole body, 10 g, temperature.** Clear to p. 18 and clear again from p. 20 on. It breaks at W1, M1 and U2. The end table (37.9) separates all of them well.
3. **"Below this nothing happens", or advice for a patient.** M1 and M4 do read that way. The 43 °C sentences say «می‌تواند … آغاز شود», which is careful, but the number returns on pp. 20, 21, 30 and 31 and becomes a line in the mind; the armpit (5 K) then seems fine. Add once on p. 20: «۴۳ مرز ایمنی نیست؛ آسیب به مدت گرم ماندن هم بستگی دارد.» The warnings on pp. 8, 12, 14, 29 and 32 are good. I found no advice for a real patient; table 37.8 is marked as a summary of the guidance.
4. **The studio.** All numbers for tasks 1 to 5 are given, except for the ambiguities U5 and U6. I recalculated every printed result of tasks 1 to 5 and all agree. It is about 40 calculator operations; my guess is an hour or a little more for a reader. A different valid plan passes: «یکنواخت‌ترین» with 4.3 s and quadrature with 6.0 s are both accepted. My own plan (least heat, longer T_R for margin) also earns full marks, but the model answer has no margin (M3). The studio tests only the whole-body limit; it should say that the exposed-part and 10 s limits are not checked.
5. **My rule for positioning.** "No skin touches skin or the bore, no cable forms a loop or touches skin; separate them with the maker's thick pad, before the scan, whatever the console says." The text supports removing the contact by calculation, for one hand-thigh loop. Pad thickness, bore wall and cable crossing rest on the guidance and cited work, not on the chapter's own calculation (H1). It gives no rule for the armpit, which warms 5 K without contact, and it should say so.

## Reading record

**Story.** Two scans show 2.0 W/kg, but in one a hand touches the thigh. Heat comes from E, which is zero on the axis and grows outward. The console number is an average over the whole body and hides small places. The contact squeezes the loop current, so its SAR is five times the first scan's highest value. Blood and conduction turn this into 18 K against 5 K in 15 minutes. The console measures only power, so the contact must be removed by a person. Breaks: U1, and the wait during 37.5.

| Lesson | Idea as I understood it | First stop | New use? |
|---|---|---|---|
| 37.2 | E heats, not B1 | «۰٫۶۹» is only stated | yes |
| 37.3 | a limit speaks for its own average | table heading (U9), idea box (M5) | yes |
| 37.4 | same current, small area | 1/(4σa) (U4) | yes, exercise 3 |
| 37.5 | two laws in turn; test on a known case | the code | partly |
| 37.6 | contact: 116 against 23 | idea box (W1) | repeat only |
| 37.7 | watts become degrees through time, blood, size | 0.012 K (M1) | yes |
| 37.8 | SAR is calculated, not measured | 1.1 against 2.0 (U1) | yes |
| 37.9 | ratio and phase decide local heat | Q matrices | yes, with example 3 |
| 37.10 | wire ends burn, no length is safe | current at the end (U3) | partly |
| 37.11 | remove the cause first | none | yes |
| 37.12 | low field is not a permit | none | yes |

**Guesses, before the answer.** Axis: 0 (right). Contact: about 4 times, from 83/23 (book: 5). Ports: about 5 times (book: 164 against 15.5, about 11).
**Self-tests, "your step" and exercises.** All agreed with the book except 37.9 no. 2 (U7). In exercise 6 I used density 1090 because none was given; the rounded result is the same.
**Studio.** Because of H4 I saw the answers to tasks 1 to 4 before working them; I recalculated them afterwards. Tasks 5 and 6 I did before turning the page: 2.7 without and 3.3 with contact; least heat, longer T_R, monitoring per port with phase.

- **Opening question:** yes, it carries to 37.11. It is out of sight in 37.5 and in the second half of 37.9.
- **Figures and words:** figures mostly come beside their words. Fig. 37.13 disagrees with its text (U3).
- **Numbers hide the idea:** the lesson on two ports (three matrices, a table and an eigenvalue in two pages) and studio tables 37.10 and 37.11.
- **Too dense:** p. 26. **Too thin:** why a pad works (H1); time dependence of damage.
- **Where I would have stopped:** p. 15, at the code. The burn question was open and the program does not advance it. A sentence there would keep me: «اگر فقط پاسخ را می‌خواهید، از کد بگذرید و به آزمون استوانه بروید.»

## Ten changes that help most

W1, M1, W2, M4, M3 with M2, U1, U2, M5, H1, U4.

## Not checked

Sources, citations and the guidance text; the programs and the model's own numbers (body maps, temperature curves, Q matrices, fig. 37.12); the chapters referred to, beyond their closing files (07, 08, 14 and 35 only in part). Causes proposed in U1 and H1 are mine and need the expert.
