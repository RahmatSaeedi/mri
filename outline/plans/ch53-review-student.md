# Chapter 53, student review

Pages are image numbers (`p-pNN.png`; printed page = NN minus 1). Read once in order, p08 to p47. Plan, sources, standard and other reviews not opened.

**Counts: WRONG 2, MISLEADING 5, UNCLEAR 9, WISH 4.**

How far "before the answer" holds: pages were opened singly or in pairs. For three of the guesses (1.3/2/6 on p12, 15 µm on p22,
the thin rubber on p29) the answer was already in front of me when I wrote mine: p12 because I opened p13 with it, p22 because the text answers on the same page,
p29 because I opened p28 and p29 together (I still calculated the rubber before p30). All self-tests and exercises were answered before p40 and p41.

## Findings

**1 (WRONG)** p20, step 3. Now: «ضربدر ۱٫۱۳: ۱۰٫۹ هرتز.» Problem: 9.7 x 1.13 = 10.96, so I got 11.0 and thought I had erred. The 10.9 is the answer
with core shear (program p45; eq. 53.11), where the factor is a little below 1.13. Paste: «ضربدر ۱٫۱۳: حدود ۱۱ هرتز. محاسبه‌ای که لغزش هسته را هم در بسامد حساب می‌کند ۱۰٫۹ هرتز می‌دهد.»

**2 (WRONG by the lesson's own model; expert to confirm)** p16 self-test 3, answer p40. Now: «قطعه‌ها نرم‌تر می‌شوند، پس بخش بیشتری از بار متغیر به پیچ می‌رسد.»
Problem: on p15 the outside force pulls the two *plates* apart. A washer under the bolt *head* is then in series with the bolt: when the gap opens the washer is squeezed
more, not less. It makes the bolt branch softer and its share smaller. What gets worse is the preload (rubber creeps). The printed answer is right for a soft layer *between* the plates. Paste, question:
«واشر لاستیکی میان دو صفحه می‌گذاریم تا شل نشود. چه چیزی بدتر می‌شود؟» Answer: «قطعه‌های فشرده نرم‌تر می‌شوند، پس بخش بیشتری از بار متغیر به پیچ می‌رسد. لاستیک با زمان هم وا می‌رود و پیش‌بار کم می‌شود.»

**3 (MISLEADING, the most important)** p33, p34. Now: «نشانه چپ–راست، دلیل نوار مایل است.» Problem: the reports speak of a left-right motion. Every frequency of the first table
(6.3 to 18.6 Hz) is for *up-down* bending. Sideways the same board is very stiff: I = 2 x 3 x 450³/12 = 4.6e7 mm⁴, 31 times the vertical I, so with rigid supports
its bending frequency is about 5.5 x 12.8 = 70 Hz, above the target. The model as computed does not explain the clue the chapter opened with; the text calls the answer
"compatible with all four signs". Either compute a sideways case with elastic end supports (Table 53.8 shows how much they matter) or say so. Paste into «آنچه این پاسخ نمی‌گوید»:
«بسامدهای تخته نخست برای خمش رو به بالا و پایین حساب شده‌اند، ولی گزارش‌ها از راستای چپ–راست می‌گویند. تخته در پهلو بسیار سخت‌تر است. پس لرزش پهلو را باید از نرمی پایه‌ها، اتصال‌ها و بدن بیمار انتظار داشت، و مدل ما آن را حساب نکرده است.»
And p34: «این پاسخ با سه نشانه سازگار است: … نشانه چهارم، راستای چپ–راست، را مدل خمش توضیح نمی‌دهد؛ نوار مایل را برای نگه داشتن تخته در همین راستا انتخاب کردیم.»

**4 (MISLEADING)** p33, p34, p38: «حرکت مجاز پایه» 3.2 → 60 µm. Problem: 36 µm holds for a 22 Hz wave (62 mm). It is then divided by ratios for tables at 7.5 to 18.6 Hz and at 67 Hz.
With the chapter's own formula and the same wave speed the limit is about 79 µm at 10 Hz and 12 µm at 67 Hz; the gain is then nearer 7 → 20 µm than 3 → 60 µm. The decision survives, the factor 19 does not.
(Speed changes with frequency; I only kept it constant.) Paste after Table 53.11: «حد ۳۶ میکرومتر برای موجی ۲۲ هرتزی است. در بسامد بالاتر طول موج کوتاه‌تر و حد کوچک‌تر است؛ پس ۳٫۲ و ۶۰ میکرومتر فقط برای مقایسه دو تخته با یک حد یکسان‌اند، نه مقدار مجاز واقعی.»

**5 (MISLEADING)** p34: which limit does the design use? The table uses only 36 µm; 0.47 is repeated in the answer but the new table is never tested against it. By hand: first table 0.47/11.4 = 0.04 µm of support motion;
new table 0.47/0.6 = 0.8 µm (4 µm with 0.11). So with the text's own 1 µm and the cautious 0.6 the new table *fails*. Paste, new row of Table 53.11:
«حرکت مجاز پایه، چند برانگیزش بدون اصلاح (µm)» | 0.04 | 0.8 — and: «طرح را با حد تصویر یک‌برانگیزشی سنجیدیم. برای چند برانگیزش، حتی تخته تازه با ۱ میکرومتر حرکت پایه در برآورد محتاطانه از حد می‌گذرد؛ اکوی راهنما همچنان لازم است.»

**6 (MISLEADING)** p34: the new design is not taken back to the demands of p10 and p11. Checked: frequency, gradient noise, global bending, liner as a tube. Not mentioned: (a) pulling a person out by hand
with 130 N assumed friction 0.05; the board now lies on *rubber* strips along its whole length; (b) the seated person at the edge (Example 53.1), now the largest stress; (c) the load path, which now goes through the liner;
(d) space in the 70 cm bore. Paste, before «آنچه این پاسخ نمی‌گوید»:
«طرح تازه را با فهرست بار نخست هم بسنجیم. مسیر وزن اکنون از آستر می‌گذرد، پس آستر باید ۲۵۰ کیلوگرم را تحمل کند؛ خم شدن موضعی آن حساب نشده است. اصطکاک ۰٫۰۵ برای تخته‌ای که مستقیم روی لاستیک بلغزد درست نیست؛ بیرون کشیدن شخص با دست به سطح لغزنده یا غلتک جداگانه نیاز دارد. نشستن شخص بر لب تخته بیرون از تونل رخ می‌دهد و نوار آن را عوض نمی‌کند.»

**7 (MISLEADING)** p08, p11, p38: the number 33. p10 defines the safety factor with the *full* load including its dynamic part, and Example 53.1 finds 26.6 MPa: 310/26.6 = 11.7, not 33. Still above 4, but "1/33 of its strength" is only the everyday case. Paste at the result of Example 53.1:
«در این حالت استحکام فقط ۱۲ برابر تنش است، نه ۳۳ برابر. عدد ۳۳ برای بار پخش‌شده روی دو پایه بود. حد لازم، ۴، هنوز برآورده است.»

**8 (UNCLEAR)** p08, the opening. Text excludes patient motion and the static sag only. Gradient heating is *not* excluded by the longer repetition time (it also halves the heating), and a wrong pulse is not mentioned. The gel clue does exclude both, but nobody says it. Paste after «پس حرکت شخص علت لازم نیست»:
«همان دستگاه با همان پالس‌ها، وقتی ژل به تخت وصل نبود، عدد دیگری داد؛ پس پالس نادرست یا گرم شدن گرادیان هم به تنهایی توضیح کافی نیست.»

**9 (UNCLEAR)** p23, densest page. Two limits, a guide echo, a shear wave, a k-space shift, three-quarter coverage, storage and loss modulus, wave speed and wavelength; its picture (Fig. 53.8) comes one page later. «مدول ذخیره و اتلاف» are not explained.
Put Fig. 53.8 before «دامنه موج», move the two moduli to 53.17, and start the second limit with: «اگر همه سر با هم جابه‌جا شود، همه وکسل‌ها یک فاز می‌گیرند و تصویر اندازه عوض نمی‌شود. سیگنال وقتی کم می‌شود که وکسل‌های همسایه فازهای متفاوت بگیرند.»

**10 (UNCLEAR)** p18: «گشتاور خمشی … برابر WL/8 است.» First line I could only believe. 53.17 starts from M(x), so it is never derived. Paste: «هر پایه W/2 را نگه می‌دارد. نیمه چپ تخته را در نظر بگیرید: پایه در فاصله L/2 از وسط گشتاور WL/4 می‌سازد و بار این نیمه، W/2 در فاصله L/4، گشتاور WL/8 در جهت مخالف. می‌ماند WL/8.»

**11 (UNCLEAR)** p34: strip numbers cannot be reproduced. Two strips 50 x 10 mm at 7 MPa give 2 x 7e6 x 0.05/0.01 = 70 MN/m², not 35 (the missing half is presumably the 45°). And 35 MN/m² with 67 Hz needs about 200 kg per metre, while 250 kg over 1.8 m is 145.
Paste: «دو نوار … در راستای فشردن خود ۷۰ مگانیوتن بر متر مربع سختی دارند. با زاویه ۴۵ درجه، سهم راستای بالا نصف آن است: ۳۵.» and «جرم هر متر در زیر تنه بیشتر از میانگین است؛ به همین دلیل ۶۷ هرتز کمتر از عددی است که از جرم میانگین به دست می‌آید.»

**12 (UNCLEAR)** p26: «به ۴۵ برابر نیاز داریم.» (50/7.5)² = 44. Paste: «حدود ۴۵ برابر» with «بسامد … ۷٫۵ هرتز» shown as the calculation (50/7.5)² ≈ 44, or print 7.45.

**13 (UNCLEAR)** p32 says the ratio reaches «۹ برابر», p33 uses 11.4. Paste p33: «شکل 53.12 برای یک جرم روی یک فنر است. سر در وسط تخته است و در مد نخست بیشتر از میانگین تخته حرکت می‌کند؛ محاسبه کامل ۱۱٫۴ می‌دهد.» (Reason is my reading; writer to confirm.) Fig. 53.12 also shows «تخته روی نوار» before the strip exists.

**14 (UNCLEAR)** p27: «برنامه کوچکی می‌نویسیم که هر خط آن را می‌فهمیم»; then 16 coefficients with `s`, `h`, `p` unnamed. I understood none of the matrix. Paste: «برنامه کوچکی می‌نویسیم که بتوان آن را وارسی کرد» and «`ei` سختی خمشی، `s` سختی برشی و `h` طول تکه است.»

**15 (UNCLEAR)** One letter, several quantities: M is magnetization (p12), bending moment (p17), mass matrix (p27); T is torque (p15) and transmissibility (p29); k is stiffness, k-space and wavenumber (p42).
Write the mass matrix as bold **M** with its name, and add at p17: «در این درس M گشتاور خمشی است، نه مغناطش درس پیش.»

**16 (UNCLEAR)** p08 to p11: «تنش» and «استحکام» carry the opening and the safety factor, but strength is explained only on p19 and stress never. Paste at p10: «**تنش** نیرو تقسیم بر سطحی است که آن را تحمل می‌کند؛ استحکام تنشی است که ماده در آن می‌شکند.»

**17 (WISH)** p20: no vibration to do by hand. Paste at the start of 53.6: «خط‌کش را روی لبه میز نگه دارید تا ۲۰ سانتی‌متر آن بیرون باشد و سر آن را رها کنید. سپس فقط ۱۰ سانتی‌متر بیرون بگذارید: بسیار تندتر می‌لرزد، حدود چهار برابر. ماده عوض نشد؛ طول آزاد عوض شد.» It prepares 1/L² on p26, the main turn of the design.

**18 (WISH)** p21, p25: the numbers jump 9.7, 10.9, 12.8 (75 kg) and 6.3, 7.5 (250 kg). One line at Table 53.7 would help: even load gives 10.9 and 6.3; a person with the legs outside gives 12.8 and 7.5.

**19 (WISH)** p22: the answer 15 µm stands under its guess box on the same page. Put the calculation after «حد نخست», or ask for a written guess with a reason.

**20 (WISH)** p38, Example 53.3 ends at "check again". Finish it: the target 83 Hz excludes the chosen strip (67) and strip 50 (80), and strip 100 passes 0.39 of the noise. No row of the table remains. That is a stronger ending.

## Special questions

1. **Opening.** Guess on p08: the table shakes, the head is elsewhere at the second pulse, so stiffness matters and strength does not. Reason in words from the bold question; in numbers at p22 (12° per µm); for *lost* signal, not just phase, at p23. Rivals: see 8. The question carried me to p34; bolts and iron are side roads.
2. **Strength, stiffness, frequency.** Strength: the stress at which it breaks. Stiffness: force per displacement. Frequency: stiffness against mass. The ruler on two books teaches shape and stiffness well; «۱ میلی‌متر یعنی ۱۶ هرتز» is the best tool in the chapter and I used it four times unaided. The vibrating ruler is missing (17).
3. **Two limits.** Yes, on second reading. 0.47 µm: whole-head motion between excitations, lines of k-space disagree. 36 µm: one excitation, neighbouring voxels disagree. The design uses 36, silently (5), and the actual design rule is a third one, 50 Hz.
4. **15 and 45.** Calculated 15.3 and 44.4. The turn "no material gives this, change the support" is convincing and I had predicted extra supports from p26. The check against earlier demands is incomplete (3 to 6).
5. **Bolts, factors, rubber.** Bolts: taught (two springs, a number, a graph), except finding 2. Rubber: taught best of all; the thin rubber that makes it 3.6 times worse stays with me. Safety factors: Table 53.2 is a list, but the paragraph on what the factor does *not* measure teaches. Table 53.3 (hazards) is a list.
6. **A table I have never seen; my questions from memory.** Where does each force go, to the ground or to an opposite force? What is the worst position of the load, not only the heaviest person? What is the stress against the strength, and does it include sudden load? How far apart are the supports? What is the sag under its own load, and so the frequency, for the lightest and the heaviest person? How long is the diffusion pulse, so what is the target? In which direction does it shake, and in which is it held? How stiff are supports and joints, measured or assumed? Which frequencies does the gradient send, and does the rubber lie below or above √2? Is anything conducting or magnetic? Do the bolts have preload, and is plastic between them? Can a person be pulled out without power? Which number was written down before the hammer test? — I could do this, so the chapter works.
7. **Least missed.** 53.9 as it stands: keep its checks and Table 53.8 (supports), drop the matrix. Next: the torque-coefficient paragraph in 53.4.

## The story and the lessons

A strong table loses signal. Forces are listed; iron and bolts are added. Bending gives sag, sag gives frequency. A pulse pair turns micrometres into phase, so the table must exceed 50 Hz. No material does it; supports along the whole length do. The strip must be stiff for diffusion and soft for gradient noise. Breaks: vertical model against left-right clue (3); limit at 22 Hz used at all frequencies (4).

| Lesson | Idea as I understood it | First stop | New use? |
|---|---|---|---|
| 53.2 | every force has a path; a factor covers only listed loads | «تنش» undefined | yes, 5 mm drop: factor 2.9 |
| 53.3 | field slope pulls, not field | none | yes, 0.31 and 9.3 |
| 53.4 | preload lowers the change in bolt force | washer question | yes, 10 MPa, 3600 N |
| 53.5 | far material makes it stiff | WL/8 | yes |
| 53.6 | sag gives frequency | 10.9 | yes |
| 53.7 | phase measures the difference of mean positions | whole of p23 | yes, 31 µm, 40 Hz |
| 53.8 | supports beat material | 12.8 against 10.9 | yes |
| 53.9 | a fine mesh does not test the model | the matrix | only the idea |
| 53.10 | isolation only above √2 | none | yes, 1.1 mm, 0.42 |
| 53.11 | a stiffness window | 35 MN/m², 11.4 | partly |
| 53.12 | write the expected number first | none | yes |

Self-tests and exercises: all my answers agreed with the printed ones except 53.4 question 3 (finding 2). Exercise 53.7 (4 spans; 3 without shear) is the best exercise.

Figures: 53.8 and 53.4 come after their words; 53.12 and 53.13 are placed well. Numbers hide the idea on p23 and p34. Too thin: how a pulse pair shakes the support (p32). I would have stopped reading at p23, and skimmed at p27.

**Ten changes, in order:** 3, 5, 6, 4, 9, 2, 17, 10, 11, 8.

## Not checked

Sources and citations; the curve of Fig. 53.12, 11.4, 0.6, 0.11 and the noise column (program needed); field values of 53.3 at 1.5 m; references to other chapters (they print as `?@sec-…`); Persian style.
Findings 2, 3 and 4 rest on my hand calculations with the chapter's own formulas; the expert should confirm them.
