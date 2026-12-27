# Chapter 58, expert review (2026-12-24)

Counts: WRONG 4, MISLEADING 8, UNCLEAR 5, WISH 4. The central story is sound: my program gives 154.13 mm, and the answer (condition AND instrument) follows.
My programs: `_render/review-ch58-expert/check.py` (own calculations; it takes only the wire shapes of chapter 29 from `dump.py`).

## Answers to the special questions

1. **Hidden fault: right in mechanism, sign and size, for a bad shunt only.** 6.1 W x 5 K/W x (1 - e^(-2304/1350)) = 24.97 K; 1/(1 + 0.0014 x 24.97) = 0.9662, -3.38 %; 160 x 0.9662 - 0.47 = **154.13 mm**.
   The loop holds V = I R_s, so I falls as R_s rises and the monitor stays at the command.
   A real tabletop amplifier has this circuit: a 0.1 ohm series resistor closes the loop and is also the monitor (Martinos tabletop wiki, Hardware:GPA, page read through a fetch tool).
   With a heat sink of 3 or 8 K/W the error is -2.4 or -4.3 %. Other sensors: see M1.
   Any direction coded by the bore gradient shows it: readout and phase direction shrink by 3.4 %; a slice along the bore becomes 3.5 % thicker and its offset 3.5 % larger.
   A magnet that warms evenly cancels; an uneven one appears in the half difference; a crystal clock is wrong by ppm, not 3.4 %. Eddy currents do not grow over 38 minutes (judgement, not calculated). All four original tests would pass.
2. **Budget:** 4.00 and 2.285 mm, factor 1.751; outside 4 mm: 0 / 8.3 / 26.3 %. Independence is used only where it is stated. The 8 % depends on "all values equally likely": triangular 1.1 %, normal with limit = 2 sigma 4.6 %, all parts at their limit with random sign 37.5 %. See U1.
3. **Guard band:** agrees with chapters 51 and 57 and JCGM 106 clauses 3.3.11 and 8.3.2 (w = U = 2u). 251 ppm, 3.6 %, 0.6 % are right as arithmetic. The gradient one leaves out an uncertainty (M2).
4. **Steady state:** right. 0.2/(e^(120/4470) - 1) = 7.35 K; factors 6.96 and 1.79; 4.22 h. One number beside it has no origin (W3).
5. **Two groups:** confirmed with my own field integral. One turn 0.026 to 2.95 %; good 0.51 %, faulty -1.05 +/- 1.01 % (printed 0.47; -1.1, 1.1). Resistance at 1 %: 1.7 and 3.7 % (printed 2, 3.8). After acceptance 2.5 and 0.2 % (printed 2.3, 0.2). Differences are sampling scatter (U2).
6. **Tables j:** 1200 ppm/K, 1600 ppm, 0.9 mT, 0.57 dB, 5 % agree with their owners. Faults: M6, M7, U4.
7. **Compression lowers the angle:** right. 0.907 gives 163.3 degrees, Mz -0.958. But chapter 35 also has LOW gain at low level (M4), and the ceiling and cable are not those of chapter 35 (M5).
8. **Safety:** see M3; the rest agrees with 31, 35, 62 and 64 as far as I read them.
9. **Sources:** all six opened. Hubble, ILAC, JCGM and WSL support the text; ADNI and Yageo need a correction (M8, U3).
10. **Old content:** one useful item lost, the calibration record of the instrument (X1).

## WRONG

**W1** `_58-f-rows.qmd`, «شمردن». Now: «در چهار اسکن داستان ما ۱۲۸۰ خط در هر اسکن خوانده می‌شود، پس آزمون از یک روز کار دستگاه بسیار کوتاه‌تر است.»
Problem: the sequence has 1280 lines AND 6 averages. How I know: chapter 16 handover (`bench_stir_lines` 1280, `bench_stir_averages` 6); 576/1.2 x 16 = 7680 rows per scan. 3000 rows take 225 s.
Corrected: «در توالی @sec-ch16 هر اسکن ۱۲۸۰ خط را ۶ بار می‌خواند، یعنی ۷۶۸۰ سطر. پس ۳۰۰۰ سطر کمتر از ۴ دقیقه طول می‌کشد.»

**W2** `_58-m-examples.qmd`, second example. Now: «در هر ۱٫۲ ثانیه ۱۷ پالس فرستاده می‌شود» and «$1200/17=71$ دوره، یعنی ۸۵ ثانیه».
Problem: the STIR train is one inversion, one excitation and 16 refocusing pulses: 18. (17 fits the 3 T train without inversion.) How I know: chapter 16, inversion plus 16 echoes.
Corrected: «در هر ۱٫۲ ثانیه ۱۸ پالس فرستاده می‌شود: یک وارونگی، یک برانگیزش و ۱۶ پالس بازکانونی» ; «$1200/18=67$ دوره، یعنی ۸۰ ثانیه» ; in «تفسیر»: «۸۰ ثانیه فقط وقتی کافی است…».

**W3** `_58-z-closing.qmd`, data list. Now: «ثابت زمانی آهنربای ساخته‌شده ممکن است از ۲۵۰۰ تا ۴۲۰۰ ثانیه باشد؛ … ضریب ۷ آن‌گاه ۳٫۷ تا ۶٫۵ می‌شود.»
Problem: no such range of time is in chapter 26, 27 or 28, and it does not contain the 4470 s in use. Chapter 26 has «۲۵۰۰ و ۴۲۰۰ **ppm**», the spread of field deviation; probably the two were confused. `test_ch58.py` only repeats the numbers.
What chapter 26 does say: 12 W/K is assumed, and doubling it halves the time. Then tau = 2235 s, factor 1/(e^(600/2235) - 1) = 3.2.
Corrected: «ثابت زمانی ۴۴۷۰ ثانیه از ظرفیت گرمایی و تبادل گرمای فرض‌شده @sec-ch26 حساب شده است. اگر تبادل گرما دو برابر باشد، ثابت زمانی نصف و ضریب ۷ حدود ۳٫۲ می‌شود؛ پس آن را روی آهنربای ساخته‌شده بسنجید.» Change the test line too.

**W4** `_58-f-rows.qmd`, guess box. Now: «یک سطر از هر ۱۰۰۰ سطر را ۲۰ میکروثانیه دیر اجرا می‌کند.»
Problem: if the whole row is late, pulse, gradient and receiver move together. Chapter 38 («اگر کل سطر با هم دیر شود») shows that this is almost harmless in the central slice. The 245 degrees and the limit 1.59 us belong only to a receiver that is late against the readout gradient.
Corrected: «کنسولی معیوب، به طور میانگین در یک سطر از هر ۱۰۰۰ سطر، گیرنده را ۲۰ میکروثانیه دیرتر از گرادیان خواندن روشن می‌کند.» After «سطرهای دیر معمولاً تصادفی نیستند» add: «اگر همه رویدادهای سطر با هم دیر شوند، اثر بسیار کمتر است (@sec-ch38). خطر وقتی است که فقط بخشی از رویدادها دیر برسد.» In self-test 3: «دیرکرد **گیرنده** در **همه** سطرها…».

## MISLEADING

**M1** `_58-h-instrument.qmd`, «چه چیزی مقاومت را عوض می‌کند؟» The text refers to @sec-ch31 for the loop, but chapter 31 describes a current transducer, not a shunt. A reader may think every amplifier can lose 3 %.
At 25 K: thick-film shunt up to about 3.6 %; Hall sensor with 200 ppm/K gain change 0.5 % (LEM HLSR value from a search result; I could not open the sheet); a fluxgate transducer far less (from memory).
Add: «این مدار ساده در تقویت‌کننده‌های کوچک رومیزی به کار می‌رود. تقویت‌کننده بالینی @sec-ch31 حسگر جریان دیگری دارد که با دما بسیار کمتر عوض می‌شود؛ آنجا خطایی به بزرگی ۳ درصد از این راه انتظار نداریم. درس عوض نمی‌شود: خروجی پایش خطای حسگر خودش را نشان نمی‌دهد.»

**M2** `_58-i-answer.qmd`, «آزمون تازه», with @tbl-ch58-budget. The share 1 % is for the gradient «پس از کالیبراسیون», but 0.6 % allows only for resistor and voltmeter (0.2 %). The current test cannot see the error of the calibration itself (mT/m per ampere).
With this chapter's own probe, 0.3 %, u = 0.36 %, the acceptance limit is **0.28 %**, and the good part (-0.27 %) sits on it. With 0.6 % kept, a true 1.0 % error is accepted in 13 % of tests, not 2 %.
Simplest cure is to define the share as change since calibration: in the budget row «تغییر بزرگی گرادیان پس از کالیبراسیون», and after @eq-ch58-accept-gradient: «این حد فقط **تغییر** جریان را می‌سنجد. خطای خود کالیبراسیون در آن نیست و باید سهم جدا بگیرد یا با همان فانتوم حذف شود.» The key idea "all causes in the budget" then needs this row named as missing.

**M3** `_58-i-answer.qmd`, new test sheet. An outside resistor means opening the coil circuit. Chapter 31 says that nobody but service staff trained for that device opens the amplifier or approaches the coil terminals. The row «آماده‌سازی» names power-off and lock but not who does it, nor what a loose joint does at 14 A (heat, arc: chapter 31 warns that 30 V and 15 A can ignite material).
Two conditions of measurement are also missing. (a) Four-wire connection: 0.2 % of 10 milliohm is 20 microohm, less than a joint. (b) Common voltage: 0.2 % of 141 mV is 0.28 mV beside about 5 V on the coil, so the resistor belongs at the grounded end.
Replace the row: «مقاومت در جعبه بسته و با اتصال پیچ‌شده، چهارسیمه و در سر زمین‌شده مدار است. نصب و جدا کردن آن فقط کار فرد آموزش‌دیده همان دستگاه است، با تقویت‌کننده خاموش، تخلیه‌شده، قفل‌شده و ولتاژ سنجیده‌شده (@sec-ch31).» Add to «شرط»: «پالس ۲۰ میلی‌ثانیه‌ای؛ خواندن در بخش ثابت».

**M4** `_58-e-level.qmd`, «برای تقویت‌کننده بی‌عیب $r=1$ است.» True only for the assumed Rapp curve. @sec-ch35-g-shape says gain is also LOWER at low power. Then V1 is small, r rises and can hide compression: 5 % low at half level plus 9.3 % compression gives r = 0.955, not 0.907.
Add: «این فقط وقتی درست است که بهره در نصف دامنه کم نشده باشد. در بعضی تقویت‌کننده‌ها بهره در توان کم هم کمتر است (@sec-ch35) و می‌تواند افت سطح کار را در نسبت پنهان کند؛ پس چند سطح را بخوانید، نه فقط دو سطح.»

**M5** Same lesson, «در قله ۰٫۶۶ وات می‌خواهد … ۸٫۱ ولت». 0.66 W is the power **at the coil** (chapters 33 and 35). With the 1 dB cable loss that chapter 33 assumes, the amplifier gives 0.83 W, 9.1 V. The ceiling 16 V (2.6 W) is neither the 5 W amplifier of chapter 35 nor the 50 W one of chapter 62; it is near its later 2 W one.
Add: «تلف کابل را اینجا کنار گذاشته‌ایم؛ با ۱ دسی‌بل تلف، ۹٫۱ ولت لازم است.» And in the data list: «سقف ۱۶ ولت، یعنی حدود ۲٫۶ وات در ۵۰ اهم، برای تقویت‌کننده کوچک کار روزانه فرض شده است (@sec-ch62).»

**M6** `_58-j-table.qmd`, row «نقشه یکنواختی»: «الگویی که با چرخاندن چارچوب، همراه آهنربا می‌ماند». That is true of a GOOD magnet too; it separates magnet from fixture, not good from faulty.
Corrected: «انحراف بیش از حد، با الگویی که با چرخاندن چارچوب عوض نمی‌شود؛ اگر الگو با چارچوب بچرخد، خطا از ابزار است». Same for «میدان فرستنده»: «ضعف یا نایکنواختی بیش از انتظار، که با چرخاندن فانتوم سر جای خود می‌ماند».

**M7** `_58-j-table.qmd`, row «کلید فرستنده و گیرنده»: hidden condition «توان کم، که دیودها در آن روشن نمی‌شوند». True for the passive bench switch only; the 3 T switch is driven by a bias current. As written it also invites a full-power test with the preamplifier connected.
Corrected: «رومیزی: توان کم، که دیودها در آن روشن نمی‌شوند؛ ۳ تسلا: جریان دیود وارسی نشده. در آزمون، به جای پیش‌تقویت‌کننده بار ۵۰ اهمی با تضعیف‌کننده وصل است».

**M8** `_58-i-answer.qmd`, ADNI. Now: «ضریب مقیاس یک محور … رانش داشت و پله‌هایی حدود ۰٫۲ درصد در آن دیده شد». The paper: the A/P factor drifts between calibrations in 2006; the discrete steps, about 1/512, came **with recalibration** by service. They are not a fault of the amplifier.
Corrected: «ضریب مقیاس یک محور در یکی از دستگاه‌ها میان دو کالیبراسیون آهسته تغییر کرد. خود کالیبراسیون‌های دوباره هم پله‌هایی حدود ۰٫۲ درصد ساختند [@gunter2009adni]. مقاله علت آن تغییر آهسته را نمی‌گوید.» How I know: the scale-factor passages, and a search of the full text for «heating», «temperature», «resistor» and «gradient amplifier», which gives no cause.

## UNCLEAR

**U1** @tbl-ch58-outside. Say that 8 % is a result of the assumed distribution: «اگر خطاها بیشتر نزدیک صفر باشند، این عدد به حدود ۱ درصد می‌رسد؛ اگر همه قطعه‌ها درست روی حد باشند، به ۳۸ درصد.»

**U2** @tbl-ch58-decide comes from 400 coils per group. At 1 % and 1.5 % my larger run gives 3 and 0.3 for refused good parts (printed 1 and 0). Add to the caption: «از ۴۰۰ سیم‌پیچ در هر گروه؛ عددها چند درصد خطای نمونه‌گیری دارند». Also say that the four bunches need separate taps and four-wire reading (0.1 % of 91 milliohm).

**U3** `_58-h-instrument.qmd`: both data sheets give the coefficient with a sign, ±1500 and ±75/±110. Write «تا $\pm1500$» and add: «اگر ضریب منفی باشد، جریان زیاد و فاصله بلندتر می‌شود.» With -1400 the distance is 165.3 mm.

**U4** `_58-j-table.qmd`: the drift limit 0.1 ppm per hour is set in @sec-ch20 (`clinical_required_drift`), not in chapter 22. The word «رانش» does not occur in chapter 22.

**U5** Opening: «۴ میلی‌متر، یعنی یک وکسل» is the voxel of chapter 20; the scan used for time and heat (chapter 16) has pixels of 2.5 mm. Write «یعنی یک وکسل طرح @sec-ch20». In lesson i, turning the phantom takes time while the amplifier cools (22-minute constant), and the other axis must first be warmed by its own readout. Add: «پیش از اسکن دوم، محور تازه را هم با همان چهار اسکن گرم کنید.»

## WISH

**X1** Sheet, row «ابزار»: add «شماره دستگاه، تاریخ و اعتبار کالیبراسیون». The old chapter required it; the new sheet lost it.
**X2** Sheet, or lesson j: one sentence on order, kept from the old chapter: component, then subsystem, then whole machine, because each result is the reference of the next.
**X3** Lesson k: ILAC-G8 calls a result between the two limits «conditional pass» in its rule with more than two answers, and plain «fail» in the two-answer rule. One clause would stop a reader from thinking the group's rule is the only one.
**X4** `_58-i-answer.qmd`: the half difference collects every field that does not reverse with the readout, including a constant offset of the amplifier, not only the magnet.

## Sources opened

| Source | Result |
|---|---|
| Hubble report | Supports all: 1.3 mm, two other tests discounted as flawed, complete reliance on one test |
| ILAC-G8:09/2019 | Supports guard band and rule agreed before measuring. One search showed no newer edition; not checked on the ILAC site |
| JCGM 106:2012 | Supports; 2u is its example from ISO 14253-1 |
| Gunter 2009 | Drift yes; steps are recalibrations (M8) |
| Yageo RL 2010 | ±1500 ppm/K at 10 milliohm for most sizes, ±2000 for size 1218 at 10 milliohm. A 2010 edition; I did not look for a newer one |
| Vishay WSL | ±110 (size 0603) or ±75 (larger) at 10 milliohm; revision 20-Nov-2026 confirmed |

One search for newer work (2024 to 2026) on warm drift of gradient strength found nothing usable; that does not show there is none.

## Not checked

- The image reconstruction: I recalculated the distance from two points, not from a simulated image.
- Chapters 26 to 42 were compared through their published values and searches, not read in full; the qualitative cells of tables j rest on my own knowledge.
- Print: I looked at only two page images (p23, p27); I read the figure `ch58-loop` as source and no other figure.
- No measurement supports the thermal values of the heat sink; they are assumptions of the chapter.
