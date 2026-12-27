# Chapter 20, student review

Print read: `_render/accept-ch20/p-p08.png` to `p-p41.png`, once, in order. Page = printed page number.

**Counts: 1 WRONG, 7 MISLEADING, 9 UNCLEAR, 4 WISH.**

## Findings

### WRONG

**W1 (WRONG)** p. 32, table 20.8, row «فاصله از آسانسور». Now, desktop column: «بدون حد».
Problem: figure 20.7 (p. 23) draws a limit for the 50 mT device («حد ۵۰ میلی‌تسلا», about 4000 nT). The sheet says there is none.
How I know: 0.1 pixel = 170 Hz = 4.0 µT; from 1000 nT at 5 m, r = 5 × (1000/4000)^(1/3) = 3.15 m. The table on p. 22 stops at 5 m, so nothing there shows "no limit". (At 3 m the 1/r³ law itself is doubtful, so a round number is honest.)
Corrected, ready to paste (cell): «حداقل ۵»
and one sentence after table 20.4: «برای دستگاه رومیزی همان حد ۰٫۱ پیکسل، ۱۷۰ هرتز یا ۴ میکروتسلا است. در ۵ متری، تغییر میدان چهار برابر کمتر از این حد است؛ نزدیک‌تر از آن اندازه‌گیری نداریم.»

### MISLEADING

**M1 (MISLEADING, safety)** p. 27. Now: «رهگذر آن طبقه پایین‌تر از این لایه است، ولی کسی که روی نردبان لامپ را عوض می‌کند نه.»
Problem: this tells me a person with a pacemaker is safe walking below. The ceiling height of the lower floor is never given. With a 2.7 m ceiling the layer reaches down to 2.7 − 1.26 = 1.44 m above that floor, which is chest height of a tall person; with 3 m it is 1.74 m, still head height.
Corrected, ready to paste: «اگر ارتفاع سقف آن طبقه ۲٫۷ متر باشد، این لایه تا ۱٫۴ متری کف پایین می‌آید؛ یعنی سر و شاید سینه یک رهگذر ایستاده هم در آن است. پس بخشی از طبقه پایین نیز باید جزو ناحیه با دسترسی کنترل‌شده باشد.»

**M2 (MISLEADING)** p. 30. Now: «خواسته‌های گران همان‌هایی هستند که بعداً اصلاح نمی‌شوند… سخت‌گیری اضافه را برای خواسته‌های ارزان می‌گذاریم.» (repeated p. 32)
Problem: table 20.7 just above says the sphere diameter is «تقریباً ممکن نیست», and it is one of the *cheap* lines (7.5 %). So "dear = not correctable" is not what the table shows. The real lesson is better: the sphere is cheap AND not correctable, so margin belongs there first.
Corrected, ready to paste: «سه خواسته گران بعداً اصلاح نمی‌شوند. پس این سه عدد را نه با احتیاط، بلکه از کار دستگاه انتخاب می‌کنیم: زمان تصویربرداری، بدن بیمار و اتاق. قطر کره هم تقریباً اصلاح‌پذیر نیست، ولی ارزان است: ۱۰ درصد آن ۷٫۵ درصد انرژی می‌خواهد. پس اگر جایی برای احتیاط هست، نخست همین جا است.»

**M3 (MISLEADING)** p. 19, «ایده اصلی». Now: «حد انحراف میدان برابر است با جابه‌جایی مجاز ضرب در ضعیف‌ترین گرادیان خوانش، تقسیم بر میدان ایستا».
Problem: this gives 5 ppm, not the 10 ppm of the sheet; and 800, not 1600. The factor 2 is lost in the one sentence I will remember. With the box alone I answer self-test 3 of 20.5 with 27; the answer is 54. The chapter itself teaches that a ppm number without its measure means nothing.
Corrected, ready to paste: «انحراف مجاز در هر سو برابر است با جابه‌جایی مجاز ضرب در ضعیف‌ترین گرادیان خوانش، تقسیم بر میدان ایستا؛ حد قله‌به‌قله دو برابر آن است. حذف چربی و گرادیان اکو با $T_E$ بلند به میدان یکنواخت‌تر از این حد نیاز دارند.»

**M4 (MISLEADING)** p. 20 and figure 20.6, p. 21. Text: «میانگین آهنگ … ۰٫۴۳ هرتز در دقیقه بود». Figure: «میانه تغییر … در ۳۰ دقیقه ۳٫۲ هرتز».
Problem: 0.43 × 30 = 13 Hz, four times the dot in the figure and above the half-pixel line. In the text the average scanner breaks our limit (0.21 Hz/min) twice over; in the figure the typical scanner is comfortably below it. I re-read three times. Mean and median, or two different conditions, are mixed without a word. Which one is right only the source can say.
Corrected (coordinator: confirm the conditions in Hui 2021, then paste): «این دو عدد با هم فرق دارند: ۰٫۴۳ هرتز در دقیقه **میانگین** آهنگ، درست پس از کار سنگین گرادیان است و چند دستگاه با رانش زیاد آن را بالا می‌برند. ۳٫۲ هرتز در ۳۰ دقیقه **میانه** است، یعنی نیمی از دستگاه‌ها کمتر از آن تغییر کردند.»

**M5 (MISLEADING)** p. 29, last paragraph. Now: «این دو حد کار را سخت‌تر می‌کنند، پس افزایش واقعی از این کمتر نیست.»
Problem: does not follow. The two extra limits raise the energy of the *base* sheet too, so the *percentage* may go either way. Also the program minimises wire, not energy. What does follow is that a real magnet needs at least as much wire.
Corrected, ready to paste: «برنامه بیشینه میدان روی سیم و تنش را بررسی نمی‌کند. این دو حد هم برگه پایه و هم برگه سخت‌گیرانه را گران‌تر می‌کنند. پس درصدها ترتیب خواسته‌ها را نشان می‌دهند، نه افزایش دقیق یک آهنربای ساختنی را.»

**M6 (MISLEADING)** p. 32, table 20.8 against promises in the text. The finished sheet lacks lines the text said would be on it:
p. 18 «دستگاه باید برای هر بیمار شیم داشته باشد و این هم یک خط از برگه مشخصات است»; p. 20 «خط دیگری لازم است: … بسامد را پیوسته بسنجد و اصلاح کند»; p. 25 «ما نیز هر دو را در برگه می‌نویسیم» (0.5 **and** 0.9 mT; only 0.5 is there). The tighter need for fat suppression (3.3 ppm over 40 cm) is missing too.
Corrected, ready to paste (rows: خواسته | بالینی | رومیزی | از کجا):
«خط ۰٫۹ میلی‌تسلا روی محور و در صفحه میانی (m) | در نقشه رسم شود؛ طرح: ۴٫۲ و ۲٫۶ | در نقشه رسم شود | ناحیه خطر»
«انحراف قله‌به‌قله در کره ۴۰ سانتی‌متری (ppm) | حداکثر ۳٫۴ | — | حذف چربی»
«شیم برای هر بیمار | لازم | — | پذیرفتاری بدن»
«سنجش پیوسته بسامد در آزمون بلند | لازم | — | گرم شدن آهن شیم»

**M7 (MISLEADING)** p. 14. Now: RMS «اختلاف هر نقطه با میانگین», while eq. 20.4, ten lines earlier, measures every deviation from $B_{ref}$, «برای نمونه میدان مرکز».
Problem: two different zeros. The example −4, 0, 0, +4 has mean zero, so it hides the difference.
Corrected, ready to paste, after the example: «در این نمونه میانگین صفر بود. اگر چهار انحراف ۰، ۴، ۴ و ۸ باشند، نخست میانگین ۴ را کم می‌کنیم و باز به ۲٫۸ می‌رسیم. پس جابه‌جا شدن همه میدان، RMS و قله‌به‌قله را تغییر نمی‌دهد.»

### UNCLEAR

**U1 (UNCLEAR, the most important of these)** p. 28, «آزمایش روی کاغذ». I could not say what the program may change and what is fixed. The fixed outer radius (95 cm) is only in the table caption; that the inner radius goes from 50 to 53.5 cm for the 77 cm bore I had to infer from «۳٫۵ سانتی‌متر» on p. 29; «مقدار مجاز» of the current is never given; why the inequalities are *linear* is not said; "least wire" becomes "energy" without a bridge.
Corrected, ready to paste (coordinator: check the third item against the program): «**چه چیزی ثابت است؟** شعاع بیرونی ۹۵ سانتی‌متر، فاصله ۱۵ سانتی‌متری دیواره تونل تا نخستین لایه سیم، و بیشترین جریان مجاز هر خانه. **برنامه چه چیزی را انتخاب می‌کند؟** فقط جریان هر خانه را؛ خانه‌ای با جریان صفر یعنی آنجا سیم نیست. میدان هر نقطه جمع سهم خانه‌ها است و سهم هر خانه با جریان آن متناسب است. پس هر خط برگه یک نامساوی خطی برای جریان‌ها می‌شود. از میان همه انتخاب‌هایی که برگه را برآورده می‌کنند، برنامه انتخابی را برمی‌دارد که کمترین سیم را دارد. سپس انرژی همان آهنربا را حساب می‌کنیم.»

**U2 (UNCLEAR)** p. 29, «چرا همین سه خواسته؟». The three dear lines get a reason; of the cheap ones the sphere gets none, and it surprised me: p. 15 taught that deviation grows as r^11.6, so I expected a larger sphere to be very dear. The two facts belong together and explain the 0.7 %.
How I know: 1.1^(1/11.6) = 1.008, so 10 % in ppm is worth 0.8 % in diameter; 10 % of diameter costs 7.5 %, so 0.8 % costs about 0.6 %. The table says 0.7 %.
Corrected, ready to paste: «چرا سخت‌گیری در انحراف این قدر ارزان است؟ انحراف تقریباً با توان ۱۱٫۶ قطر زیاد می‌شود. پس ۱۰ درصد انحراف کمتر در همان کره، هم‌ارز کره‌ای است که فقط ۰٫۸ درصد بزرگ‌تر است. ۱۰ درصد قطر ۷٫۵ درصد انرژی می‌خواهد و ۰٫۸ درصد قطر حدود ۰٫۶ درصد؛ جدول هم ۰٫۷ درصد را نشان می‌دهد.»

**U3 (UNCLEAR)** p. 28 to 29, last three rows of table 20.6. 44, 148 and «جواب ندارد» are the real answer to Hadi, and get one sentence. The single costs do not add: 42 + 24 + 7.5 + 1.7 + 0.7 = 76, not 148. And why is there no solution at all?
Corrected, ready to paste (the cause is my inference from the text; coordinator: verify): «هزینه‌ها با هم جمع نمی‌شوند. جمع پنج افزایش جداگانه ۷۶ درصد است، ولی پنج خواسته با هم ۱۴۸ درصد انرژی می‌افزایند، چون همه برای یک فضای محدود رقابت می‌کنند: تونل بزرگ‌تر جای سیم را از درون می‌گیرد و شعاع بیرونی ثابت است. اگر طول هم کوتاه شود، جای کافی برای سیم نمی‌ماند و برنامه هیچ جوابی پیدا نمی‌کند.»

**U4 (UNCLEAR)** p. 18, eq. 20.6. «چنین است» and a formula. **This is the first place in the main text where I could only believe**: no step, no reference to an appendix or chapter (eq. 20.2 at least names its derivation).
Corrected, ready to paste, before the equation: «فاز نقطه‌های وکسل در زمان $T_E$ به طور یکنواخت از $-\pi\Delta f T_E$ تا $+\pi\Delta f T_E$ پخش است. سیگنال میانگین $\cos\varphi$ در این بازه است؛ انتگرال آن سینوس است و تقسیم بر پهنای بازه این را می‌دهد:»

**U5 (UNCLEAR)** p. 19. Now: «در جهت کدگذاری فازی، پهنای بسامدی هر پیکسل عکس این زمان است». I know the pixel width in the *readout* direction only. Why does the phase direction have a bandwidth here?
Corrected, ready to paste: «در این توالی خط‌های فضای $k$ یکی پس از دیگری در زمان خوانده می‌شوند. خطای بسامد $\Delta f$ از خط اول تا آخر به اندازه $\Delta f \times 64\,\text{ms}$ دور فاز می‌افزاید. یک دور کامل فاز در سراسر فضای $k$ یعنی یک پیکسل جابه‌جایی. پس پهنای هر پیکسل عکس این زمان است:»

**U6 (UNCLEAR)** p. 14. «این دو نقطه همیشه روی سطح کره‌اند»: stated as a fact with no reason and no reference. And that volume RMS is smaller than surface RMS is explained only in the answers (p. 34), after table 20.3 has used it.
Corrected, ready to paste, after table 20.3: «RMS حجمی کوچک‌تر است، چون نقطه‌های درونی را هم به حساب می‌آورد و انحراف نزدیک مرکز کم است.» For the first sentence add: «(دلیل در @sec-ch22)» if chapter 22 does show it.

**U7 (UNCLEAR)** p. 20. «برای آهنربای ما $L$ برابر ۸۸٫۵ هانری است». The number comes from nowhere; I also lack the current, so I cannot compare it with 11.1 MJ.
Corrected, ready to paste: «طرح @sec-ch22 با جریان ۵۰۰ آمپر ۱۱٫۱ مگاژول انرژی دارد؛ پس از $W=\tfrac12LI^2$، القاوری آن ۸۸٫۵ هانری است.» (500 A is my value from the two printed numbers; check it.)

**U8 (UNCLEAR)** p. 27. «آهنربای هالباخ» is used with no explanation; the same for its total moment being zero.
Corrected, ready to paste: «در آرایش هالباخ قطعه‌های آهنربا چنان می‌چرخند که میدان آن‌ها درون حلقه جمع و بیرون آن تقریباً حذف شود؛ گشتاور دوقطبی کل نمونه آرمانی صفر است (@sec-ch26).»

**U9 (UNCLEAR)** p. 7. «کاربرد فاز و $T_2^*$ در جای خود یادآوری می‌شود». $T_2^*$ never appears again. «سیگنال آزاد نیز در کمتر از یک میلی‌ثانیه از میان می‌رود» (p. 19) is the place.
Corrected, ready to paste (p. 19): «سیگنال آزاد نیز در کمتر از یک میلی‌ثانیه از میان می‌رود، یعنی $T_2^*$ بسیار کوتاه است.»

### WISH

**S1 (WISH)** p. 18, the densest page: fat, patient susceptibility, signal loss and the desktop in one page, with about 25 numbers. In the signal-loss paragraph the idea ("what matters is the slope inside one voxel, and it grows steeply away from the centre") is behind seven numbers. Put the idea first and the two cases in a table of two rows (10 cm: 3.4 ppm/m, 1.3 Hz, 0.3 %; 20 cm: 77 ppm/m, 29 Hz, 87 %). The slope 3.4 ppm/m also looks like the water-fat 3.4 ppm two paragraphs above; I took them for the same quantity at first.

**S2 (WISH)** Figures and tables before or without their words. Figure 20.4 (p. 16) shows «خواسته: ۱۰ ppm» before 20.5 derives it. Figures 20.2, 20.3, 20.4, 20.6, 20.7 and 20.9 are never named in the text; only 20.1, 20.5 and 20.8 are. One pointing sentence for each is enough. Table 20.6 stands directly under its guess box, so the eye reads the answer first.

**S3 (WISH)** p. 28. The two lines that turn out dearest, bore and length, get two short paragraphs in the last lesson, while field and homogeneity get two lessons each. 1.6 m has no derivation at all ("easier access"). One sentence on where 1.6 comes from would help me write my own sheet.

**S4 (WISH)** A last short list "how to write a sheet for another device", because table 20.8 gives results but not the order of work. Ready to paste after it: «برای هر دستگاه تازه به همین ترتیب بپرسید: وکسل و زمان، میدان را می‌دهند؛ بدن، قطر تونل را؛ میدان دید، قطر کره را؛ گرادیان خوانش و جابه‌جایی مجاز، حد انحراف را، مگر حذف چربی حد کوچک‌تری بخواهد؛ حساس‌ترین توالی، رانش و اغتشاش را؛ و اتاق، میدان پراکنده را.»

## 1. The story in six sentences

1. Zohreh needs six numbers before any wire is wound; Hadi proposes the market's numbers, 10 % stricter.
2. Field is chosen from scan time against heating: 3 T; for the desktop the mass decides: 50 mT.
3. Homogeneity must be stated with sphere, measure and shim state; the allowed displacement gives 10 ppm, or 1600 for the desktop.
4. In time, slow drift gives a joint resistance, and moving iron and vibration give a distance and a ghost limit.
5. Outside, the 0.5 and 0.9 mT lines decide the room, in three dimensions.
6. Then a program prices each line: bore, length and field are dear, the other three cheap, and all six together have no solution.

Breaks: the final sheet is not the sum of the lessons (M6); "dear = not correctable" (M2); mean against median drift (M4).
**Does the question carry?** Yes, to the end, and the answer («جواب ندارد») is a real surprise. But between p. 8 and p. 27 Hadi's 10 % is not mentioned once; a one-line reminder at the end of 20.5 would hold it.

## 2. One row per lesson

| Lesson | Idea as I understood it | Opening answered? | First stop | New use or repeat? |
|---|---|---|---|---|
| 20.2 | Signal grows as B², but body noise as B, so SNR about as B | yes | table 20.1, «نمای محلی» | new: finger coil |
| 20.3 | Smallest field that gives voxel and time; heating forbids more | yes | 1/√T1, recalled | new: fat, 3.9 min |
| 20.4 | A ppm number needs sphere, measure, shim state | yes | "always on the surface" | new: compare sheets |
| 20.5 | Displacement = field error / gradient; hence ppm | yes | eq. 20.6 | new, but the factor 2 from the box fails |
| 20.6 | Allowed shift gives drift, drift gives joint resistance | yes, not said aloud | 1/64 ms | new: other L |
| 20.7 | Same nT, different pixel width; alternating phase gives a ghost | yes | "Deeper" box, followed on second reading | new: distance |
| 20.8 | Line distance goes as cube root of moment; think in 3D | corridor yes; floor below, doubtful (M1) | «هالباخ» | new: example 20.3 |
| 20.9 | Bore, length, field dear; the rest cheap on paper | yes | the paper experiment (U1) | only repeat: I cannot price another device |

**Why three are dear and three cheap:** field: understood (B² plus thicker coil). Bore: understood (volume plus squeezed shield). Length: half understood. Sphere: not explained. Stray line: understood once I read that the shield itself costs 44 %. Deviation: "a few cells of wire" is believable, not followed (U2).
**Peak to peak, surface RMS, volume RMS:** clear in use and I can tell the three sheets apart; two gaps: M7, U6.
**Could I write a sheet for another device?** For the baby magnet (exercise 20.9) yes for sphere, ppm, drift and lines; bore and length only by feeling.

## My guesses and answers

Caution: I opened the pages in batches of four to six, so for some guesses (p. 8, p. 15, p. 28, 20.9, example 20.2) the answer was already in
view. Agreement there is weak evidence that a reader would guess the same.

| Where | I answered | Book |
|---|---|---|
| p. 7, energy if all 10 % stricter | about +60 % (1.1² × 1.1³) | no solution; 148 % without length |
| p. 8, SNR ×4? | no, noise grows too | 2 to 3.36 |
| 20.2 | B²; coil noise dominates at 50 mT; higher | same |
| 20.3 | 1/4; less recovery; 3.9 min | same |
| p. 15, 45 to 50 cm | about 1.5 times | 3.4 times: good surprise |
| 20.4 | 298 Hz; inner points; not necessarily | same |
| 20.5 | half; 7 Hz against 3.4 kHz; **27 ppm** from the box, then 54 | 54 |
| 20.6 | 6.4 Hz/h; retuned before each scan; twice | same |
| 20.7 | 3 %; wide pixel; 30 m | same |
| 20.8 | 0.9, formerly 0.5; cube root; 5.2 m | same |
| p. 28, dearest | bore | bore |
| 20.9 | bore; thicker coil; 35 %, large patients | same |
| Example 20.2, my step | 142° | same |
| Example 20.3 | 4.1 m against 1.7 m | same |
| Exercises 1 to 8 | 1/2; p = 0.37; sphere, measure, shim; 1.5c, 0.447c, 3.35; 0.08 ppm; 0.028 nΩ; 3.0 nT; 64 times, 800 ppm | same |

## 3. Derivation lines I could not get

Eq. 20.6 (U4); 1/64 ms (U5); far field 1/r⁵ after shielding, p. 26 (reason in half a sentence, believed); signal ∝ 1/√T1 (reference given, fine). Appendix 20.14 and the "Deeper" box: every line followed.

## 4. Used before explained

«هالباخ» (U8); «۱۰ ppm» in figure 20.4 (S2); inductance 88.5 H (U7); «جریان مجاز» (U1).

## 5. Repetition, thin, dense

Repetition: the 42/30/24 numbers come in table, figure, answer, idea box and summary; acceptable except the figure caption. Thin: the paper experiment, bore and length, the combined rows. Dense: p. 18, p. 20.

## 6. Where I would have stopped

Page 18, at the signal-loss paragraph: a formula without a reason followed by seven numbers. Second: p. 28, because the program is a black box just when the question is to be answered.

## 7. Ten changes that would help most, in order

1. U1 what is fixed and what is free. 2. M1 the lower floor. 3. U2 + U3 why cheap, why no solution. 4. M2 margin goes to the sphere. 5. M6 complete the sheet. 6. M3 the factor 2. 7. M4 mean and median drift. 8. U4 + S1 signal loss. 9. M5 the percentages' meaning. 10. W1 the elevator cell.

## Could not check

The program's results (table 20.6, 44 %, 35 %, 18 %, 19 %) and everything taken from chapter 22; the sources (drift, elevator, standards). References print as `?@sec-…`, so I could not see whether they answer U6. The corrected texts of U1, U3, U7 and M4 contain inferences, marked there. I recalculated most of the printed arithmetic and found no arithmetic error.
