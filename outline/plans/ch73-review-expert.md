# Chapter 73: expert review (MR physics of tissue, physiology, radiology)

**Counts: 6 WRONG, 11 MISLEADING, 3 UNCLEAR, 7 WISH.** Own programs: `_render/review-ch73-expert/calc.py`, `metal.py` (Monte Carlo), `abs.py`, `ft.py` (records and full texts). Nothing was imported from the companion.

**Verdict on the opening.** With the chapter's assumptions the arithmetic is right (my 26.4 and 10.0). The choice of answer (angle) holds. The number 26 is the top of a wide range: in vivo two-component data give about 4 to 6 (M1). Three tests of the angle rule are for another relaxation time, and the chapter's own third source contradicts the rule by a factor of two (M2, M3).

## WRONG

**W1 (WRONG)** `_73-i-person.qmd:3`. Now: «دستگاه خاموش است.» Problem: the field of a superconducting magnet is always there. This is the one sentence of the chapter that can hurt somebody: a mechanical engineer lies down in a "switched off" scanner, and no screening is mentioned. Contradicts 63 (the first four lessons are about the field that is always present) and 24. How I know: 63, 24. Paste:
«نیلوفر از زهره می‌خواهد روی تخت بیمار دراز بکشد. تصویری گرفته نمی‌شود، ولی میدان آهنربا مثل همیشه برقرار است. پس زهره هم پیش از ورود مانند هر بیمار غربالگری شده و هیچ جسم فلزی همراه ندارد (@sec-ch63).»

**W2 (WRONG)** `_73-a-water.qmd:15-24` and the closing line 54. Now: muscle $T_2$ = 36 ms, «زمان‌ها در ۳ تسلا از @sec-ch12 می‌آیند». Chapter 12, the facts table and `companion/ch12/expected` give **29 ms at 3 T; 36 is the 1.5 T value**. With 29 the signals are 0.277 and 0.124, against 0.398 and 0.171 for liver: **liver is brighter in both pictures, so the reversal, the point of the lesson, disappears.** Do not repair by keeping 36. Use spleen and liver, both from one study of six volunteers at 3 T [@bazelaire2004] (abstract opened: spleen 1328/61, liver 809/34 ms):

| بافت | $T_1$ | $T_2$ | $T_R=500$، $T_E=5$ | $T_R=5000$، $T_E=60$ |
|---|---|---|---|---|
| طحال | 1328 | 61 | 0.289 | 0.365 |
| کبد | 810 | 34 | 0.398 | 0.171 |

«در تصویر اول کبد ۳۸ درصد روشن‌تر است. در تصویر دوم طحال ۲٫۱ برابر روشن‌تر است.» Self-test 2 (TR 5000, TE 5): «$0.900$ برای طحال و $0.861$ برای کبد؛ تقریباً برابر». The water content of spleen must be read from IT'IS V5.0 before «دو بافت با یک مقدار آب» is kept (I expect 77 to 79 %, from memory). «طحال» needs half a sentence: «اندامی پرخون در سمت چپ شکم».

**W3 (WRONG)** Everything built on 36 ms. Recalculated with 29 ms:

| Place | Now | Correct |
|---|---|---|
| a:54 | 36 میلی‌ثانیه | 29 |
| b:23, 26 | 27.8; 273 | 34.5; **340** s⁻¹ |
| b:29 | ۳٫۷ میلی‌ثانیه | ۲٫۹ |
| b:35 | نسبت ۴۶ (دو بار) | about ۵۸ (59, 58, 56 for p = 0.05, 0.1, 0.2) |
| answer b(3) | 22.3; 45 ms | $0.92\times0.5+0.08\times340=27.7$; ۳۶ ms |
| m, example 1 | 273; 25.3; 39.5 against 36; 1.28; 1.11; «۲۸ درصد» | 340; 31.4; 31.9 against 29; 1.32; 1.12; «۳۲ درصد» |
| step of example 1 | 23.2; 43; 1.58 | 28.8; 34.7; 1.69 |

Also `body.py` (`t2`, `exchange`) and `c_water.txt`.

**W4 (WRONG)** `_73-f-abdomen.qmd:26`, figure of four organs, `ORGANS`, `e_organs.txt`. Now: liver $T_2^*$ «۴۳ میلی‌ثانیه در ۱٫۵ تسلا و ۳۱ میلی‌ثانیه در ۳ تسلا». The row is shifted by one column: 43 is **0.55 T**, 31 is **1.5 T** (facts 1.3, `companion/ch12/expected`), and 3 T is an empty cell. Source for the missing value: Storey et al. 2007, doi 10.1002/jmri.20816, 20 controls: R2* 39.2 ± 9.0 s⁻¹ at 1.5 T and 69.1 ± 21.9 s⁻¹ at 3 T, that is 26 and 14.5 ms (abstract opened). The advantage falls from «۱٫۸» to **1.5**, which strengthens the lesson. Paste:
«کبد $T_2^*$ کوتاه‌تری از ماده سفید دارد. در ۲۰ نفر سالم حدود ۲۶ میلی‌ثانیه در ۱٫۵ تسلا و ۱۴ تا ۱۵ میلی‌ثانیه در ۳ تسلا بود [@storey2007liver]. پس از ۱۰ میلی‌ثانیه، ۰٫۶۸ و ۰٫۵۰ سیگنال آغازین می‌ماند. اگر نوفه تقریباً فقط از بدن بیاید، سیگنال به نوفه در آغاز دو برابر است و پس از ۱۰ میلی‌ثانیه $2\times0.50/0.68=1.5$ برابر.»
The point in the figure moves from 31 to 14.5 ms. Correct the sentence for 1.5 T against 12 (31, another study): «پژوهش دیگری ۳۱ داده است».

**W5 (WRONG)** `_73-g-joint.qmd:29`. Now: «دو گروه در عدد فرق دارند ولی در شکل یکی‌اند.» The chapter has only **two** angles (0 and 55) for each group. Two points have no shape. Paste: «عدد دو گروه فرق دارد، ولی در هر دو، زمان در ۵۵ درجه چند برابر زاویه صفر است.»

**W6 (WRONG)** `_73-z-closing.qmd`, exercise 1. Now: «$T_2^*$ استخوان متراکم را ۰٫۴۵…». In the source's table [@more2024ute] 0.45 ms is **$T_2$ at 1.5 T**; $T_2^*$ is 1.16 ms at 3 T and 0.55 ms at 7 T. Paste: «$T_2$ استخوان متراکم را در ۱٫۵ تسلا ۰٫۴۵ میلی‌ثانیه بگیرید و واهلش دیگری را حساب نکنید.» The label in the figure of organs should name 1.5 T; the caption of the figure has no field at all.

## MISLEADING

**M1 (MISLEADING)** The ratio 26, `_73-j-answer.qmd:47` and `z:157`. The chapter admits in the tools section that tendon does not relax with one exponential, but not what this does to its main number. At 18° and 10 ms the fast part is gone and whatever relaxes slowly is all that is left. Kijowski et al. 2017 (doi 10.1002/jmri.25689, abstract), patellar tendon of 10 healthy people in vivo at 3 T: 79.5 % with 1.5 ms and 20.5 % with 23.1 ms. The signal at 10 ms is then 0.13, not 0.02.

| Assumption | Ratio at 10 ms |
|---|---|
| Du, one exponential | 26.4 (15 to 52 when the two published standard deviations are used in opposite senses) |
| Wu, one exponential | 10.0 |
| dark state from Kijowski, bright state Du / Wu | **3.9 / 5.6** |
| 5 % / 10 % slow part of 20 ms added to Du | 11 / 7 |
| Du, first angle 10° / 25° / 30° | 60 / 11 / 6 |
| Du, echo 5 / 15 ms | 5 / 136 |

The signs of the three measurements do not change. Paste after «پس عدد ۲۶ به نمونه بستگی دارد»: «مدل ما یک نمای تنها دارد. در تاندون زیر کشکک ده نفر سالم، حدود یک‌پنجم سیگنال با ثابت ۲۳ میلی‌ثانیه افت می‌کرد [@kijowski2017tendon]. چنین بخشی تصویر نخست را روشن‌تر می‌کند و نسبت را به حدود ۴ تا ۶ می‌رساند. در بدن انتظار ۲۶ برابر را نداشته باشید.»

**M2 (MISLEADING)** `_73-g-joint.qmd:31-41`, `z:155`. The table tests **adiabatic $T_{1\rho}$**, not $T_2^*$, and the paper says this quantity has a much **reduced** angle effect (3.6 times against 12.3). The numbers are right (24.2, 38.1, 29.5; the paper's table 22.7, 37.5, 29.3). But «شکل وابستگی به زاویه برای این پنج تاندون درست است» is then carried to $T_2^*$, on which the answer stands. Paste: «این شکل وابستگی را برای $T_{1\rho}$ این پنج تاندون تأیید می‌کند. برای $T_2^*$ فقط دو زاویه داریم و همان شکل را فرض می‌کنیم.»

**M3 (MISLEADING)** `_73-g-joint.qmd:47`. Fullerton is quoted as support, but its own three numbers do **not** follow the chapter's rule. From 0.25 ms at 0° and 22 ms at 55° the rule gives 1.6 ms at 40° and 2.2 ms at 70°; measured: 4 ms at both. Reason: the square law needs a residual coupling that is weak compared with the rate of the motion that averages it; near 0° this fails, and the decay is not one exponential. Paste: «این سه عدد از رابطه ما پیروی نمی‌کنند: رابطه برای ۱۵ درجه دورتر حدود ۲ میلی‌ثانیه می‌دهد، نه ۴. نزدیک زاویه صفر برهم‌کنش باقی‌مانده بزرگ است و قانون مربع دقیق نیست.» Add the same condition to «حد اعتبار» of derivation 2.

**M4 (MISLEADING)** `_73-j-answer.qmd:27-41`: a rival is missing, **damage to the fibres without new water** (longer $T_2^*$ at every angle). It passes measurement 1 (ratio near 1), so measurement 1 does not exclude it; only measurement 2 does. Add the row «آسیب رشته بی آب تازه | نزدیک ۱ | روشن می‌ماند | روشن»; for scale, patients with tendinopathy in the same Kijowski study give 0.16 against 0.13 at 10 ms, not a jump of ten times. Then: «فقط اندازه‌گیری ۲ این علت را کنار می‌گذارد.» The three measurements exclude a **change** by water, coil or damage as the sole cause; they do not show a healthy tendon. The chapter says the latter well (line 53): keep it.

**M5 (MISLEADING)** answer j(3) in `z:70`. Case «1.57, then dark»: the listed explanations miss the likeliest one, water that moves with the posture (fluid in the sheath, or another piece of tissue in the voxel). It also makes measurement 3 bright, so 2 and 3 alone cannot exclude it; measurement 1 does. Paste: «آب این تکه زیاد شده است، ولی روشنایی به وضع پا هم بستگی دارد. شاید مایع با خم شدن پا به این تکه می‌آید، یا برش از جای دیگری می‌گذرد، یا مایع در این فاصله رفته است. اندازه‌گیری ۱ را در هر دو وضع تکرار می‌کنیم.»

**M6 (MISLEADING)** `_73-b-compartments.qmd:35`: $T_1$ against $T_2$. The conclusion (motion is slow **or** directed) survives, but the argument proves less than plan and ledger claim («one correlation time cannot give both rates»): **at one field it can.** For two protons 158 pm apart, $\tau_c\approx11$ ns and a share of 0.19 give 1250 and 30 ms at 3 T. What excludes one time is the field: the same model then gives $T_1$ = 0.41 s at 1.5 T and 3.0 s at 7 T; the book's table has 0.98 and 1.55 s. This is also the argument of 12. Paste:
«نسبت ۵۸ می‌گوید آب کنار مولکول بزرگ بسیار کندتر از آب آزاد می‌چرخد یا حرکتش جهت‌دار است. آیا یک زمان همبستگی بس است؟ در یک میدان بله: حدود ۱۱ نانوثانیه هر دو عدد ۳ تسلا را می‌سازد. ولی همان مدل در ۱٫۵ تسلا $T_1$ را حدود ۴۱۰ میلی‌ثانیه می‌دهد و مقدار جدول ۹۸۰ است. پس چند حرکت با سرعت‌های متفاوت لازم است (@sec-ch12).» Correct the plan's row «bound water explains T1 exactly».

**M7 (MISLEADING)** `_73-c-blood.qmd:42-44`, haemorrhage. Removing the clock is **fair**, but the text gives no source for it, and its only source says that the appearance «depends primarily on the age of the hematoma». Add Alemany Ripoll et al. 2004 (doi 10.1007/s00234-004-1191-5, abstract): 82 haematomas, 1.5 T, «a wide variety of signal patterns, without a clear relationship to the age». What may be said: the order of the chemical forms, the usual sign of T1 and T2 in each (Bradley's abstract), no days. Paste: «در ۸۲ خون‌ریزی مغزی با سن معلوم، در ۱٫۵ تسلا، روشنایی رابطه روشنی با سن نداشت [@alemany2004hematoma].» The sentence on oxygen, temperature and size is not in either abstract: mark it as explanation or drop it. The five forms without dates (from Bradley) should go to 74 as a table, otherwise they are lost.

**M8 (MISLEADING)** `_73-i-person.qmd:7`. «در ۱۹٫۸ درصد … به علت حرکت تکرار شده بود». The abstract says only «the prevalence of repeat sequences was 19.8% of total MRI examinations»; it does not give the cause of each. Paste: «در یک بررسی درباره حرکت بیمار، در ۱۹٫۸ درصد از ۱۹۲ معاینه توالی تکراری دیده شد؛ حرکت آشکار در ۷٫۵ درصد معاینه‌های سرپایی و ۲۹٫۴ درصد معاینه‌های بستری و اورژانس بود.» «دست‌کم یک» is also an interpretation.

**M9 (MISLEADING)** `_73-i-person.qmd:15`. «عدد خام» : the study used logistic regression, so it is not known to be raw. And the same abstract reports that **upright scanners had half the rate**: the best argument for the chapter's own point, left out. Paste: «در همان بررسی، احتمال ناتمام ماندن در دستگاه‌های باز بیش از سه برابر و در دستگاه‌های ایستاده نصف بود. نمی‌دانیم کدام بیماران به کدام دستگاه فرستاده شده بودند. پس این اختلاف را نمی‌توان فقط به شکل دستگاه نسبت داد.»

**M10 (MISLEADING)** `_73-d-brain.qmd:26` and answer d(3). The 11 % is given to the fibres. The abstract: «a static influence of **either fibre or vessel** orientation». Paste: «… ۱۱ درصد بیشتر از رشته‌های عمود بوده است؛ جهت رشته‌ها یا جهت رگ‌های کنار آن‌ها این اختلاف را می‌سازد». Answer: «نه لزوماً؛ … اختلافی تا این اندازه ممکن است از جهت بیاید. نخست با سر در همان وضع تکرار کنید.» A flat «نه» teaches the reader to ignore a real fault.

**M11 (MISLEADING)** `_73-k-implant.qmd:40`. Step 1 recommends more bandwidth and spin echo, and the price is «گرمای بیشتر». Beside an implant this is not only a price: RF power may be a **condition on the label** (63), and the cited review names SAR as the limit. Paste: «پهنای باند بیشتر پالس توان RF را زیاد می‌کند. اگر برچسب ایمپلنت برای SAR یا $B_{1+\text{rms}}$ حدی دارد، آن حد بر کیفیت تصویر مقدم است (@sec-ch63).»

## UNCLEAR

**U1 (UNCLEAR)** Opening figure and scene. In the picture the foot points 25° from the leg (toes far down) and then 75° (almost the usual right angle). A reader who knows the ankle expects the opposite, because «خم شدن» is read as pointing the foot. The tendon «behind the bones» is the Achilles tendon to an anatomist, and that one does not bend into the foot. The bending tendons run behind the ankle bones on both sides. Paste: «در تصویر نخست نوک پا رو به پایین است و در دوم پا نزدیک زاویه قائم با ساق. شکل ساده است و تاندون‌هایی را نشان می‌دهد که از پشت قوزک می‌گذرند و به کف پا خم می‌شوند.» Support: Horn et al. 2015, doi 10.7547/14-068, 3 T: less of this effect with the foot pointed than at the right angle (abstract). Say in g:29 that the data are of the Achilles tendon and are borrowed.

**U2 (UNCLEAR)** Opening: «۲۶ برابر روشن‌تر» of the pictures. The printed pictures contain noise: the piece is 0.016 and 0.302, that is **19 times** (`a_scene.txt`); 26 is the noise-free signal. One sentence in j: «در خود تصویر، نوفه تکه تاریک را کمی روشن می‌کند و نسبت پیکسل‌ها ۱۹ است.» Brightness is otherwise plausible: at 55° the tendon has 0.31 against 0.53 for muscle, a grey piece.

**U3 (UNCLEAR)** `_73-e-heart.qmd:11`. «برای دیگری سه بار حرکت را در خود دارد» has no meaning I can compute, and mixes the coronary rest period (measured by X-ray angiography) with the 45 ms of a film. Paste: «پنجره‌ای به طول میانگین برای کسی با آرامش ۶۶ میلی‌ثانیه بیش از دو برابر بلند است.»

## WISH

**S1 Sources asked for.**
- *R wave 1 mV*: no human study with this number opened. **Drop it.** Oster et al. 2015 (doi 10.1080/10255842.2014.909090, full text): the flow voltage is «of the order of magnitude of the ECG», falls in the repolarisation period, and may exceed the T wave and cause false triggers. Paste: «روی پوست بخش کوچکی از آن می‌رسد. ولی همین بخش هم‌اندازه خود نوار قلب است و ممکن است دستگاه آن را به جای موج R بگیرد [@oster2015mhd].»
- *Breath-hold of 10 to 20 s*: two real protocols: 15 s (Hedderich 2018, doi 10.1055/s-0044-101263) and twice 16 to 20 s (Earls 1999, J Magn Reson Imaging 9:87). Write «۱۵ تا ۲۰ ثانیه در دو بررسی کبد»; do not call it what every patient can do.
- *Children*: Fleming et al. 2011, Lancet 377:1011, doi 10.1016/S0140-6736(10)62226-X (abstract): median 44 breaths per minute at birth, 26 at two years; heart 127 at birth, 145 at one month, 113 at two years. Paste: «میانه تنفس ۴۴ بار در دقیقه در تولد و ۲۶ بار در دوسالگی است؛ میانه ضربان ۱۲۷ و ۱۱۳.»

**S2** `_73-e-heart.qmd:37`. The voltage needs flow across the field. In the descending aorta blood runs along $B_0$ and the voltage is near zero. «درون آئورت» → «در قوس آئورت، جایی که خون عمود بر میدان می‌گذرد».

**S3** Brain fluid is missing from an engineer's list. One bullet in d: «**مایع مغزی–نخاعی.** تقریباً آب آزاد است: $T_1$ حدود ۴۳۰۰ و $T_2$ حدود ۲۰۰۰ میلی‌ثانیه (@sec-ch12). با هر ضربان جابه‌جا می‌شود و در $T_2$ چنان روشن است که ضایعه کنار خود را می‌پوشاند؛ برای همین آن را با وارونی خاموش می‌کنند (@sec-ch16).»

**S4** `_73-c-blood.qmd:12`. «شش زن و مرد سالم»: six additional subjects, three of them men (full text). Fine. But the constant 41 s⁻¹ belongs to a hematocrit of 0.47 and the lesson uses 0.43: say so.

**S5** `_73-j-answer.qmd:15`. The oxygen test uses a spin-echo constant for a gradient echo. The conclusion holds on a second route: random veins filling the whole tendon give at most 158 s⁻¹ (static limit, h = 0.43, saturation 0.6), still half of the needed 327; at 3 % blood it is 5 s⁻¹. One clause is enough.

**S6** New to December 2026, one box in e: free-breathing real-time heart films with learned reconstruction (Klemenz et al. 2026, 56 healthy volunteers, 1.5 T, doi 10.1007/s00330-025-11941-2): agreement good except the ejection fraction of the right ventricle (0.887). Honest sentence: healthy volunteers, one centre.

**S7** The femoral **head** in [@smith2016implantmetals] measured 971.5 ppm, the knee part 910: with 971.5 the pole is 41.7 kHz instead of 38.7. Say «۹۰۰ تا ۹۷۰».

## Answers to the nine questions

1. Ratio: M1. Model: right as a first model (independent part plus square of the residual coupling), wrong near 0° (M3) and unproved for $T_2^*$ (M2). Field: both data sets at 3 T, correct. $T_1$: 598 and 621 ms, an effect of at most 2 %, may be ignored. Tendon at 55° does reach a visible grey at 5 to 15 ms; at 60 ms 0.02 or 0.19, as printed. The clinic agrees: with $T_2$ weighting the effect was seen in 2 of 72 places against 17 of 72 (Ieong 2019, doi 10.1177/1938640018819783), so «قانون نیست» is right. Rivals: M4, M5.
2. S1, S2, S3, W4, U3. Fat, iron, air and bone otherwise correct.
3. M6. 4. M7.
5. The ball is right: my Monte Carlo gives 35.0, 11.4 and 4.3 % against 35, 11 and 3 % (binning differs; write «حدود ۳ تا ۴»). The promise of 45 is kept, 63 agrees (1.81 to 1.89·10⁻⁴), no permission is given. Only M11 is missing.
6. See the table. 7. W1 and M11; also D(3) in M10. Nothing else is dangerous; the warning box is clear, and the text on the healthy tendon is correct.
8. S6. From the old text needed in 74: vasogenic against cytotoxic oedema, the haemorrhage forms without dates, shine-through and the ADC map, the table of lesion against sequence. For 73 itself only S3. The old «supraspinatus in the leg», the clock and «square of the field» were rightly removed. The old statement of the clock must not return in 74.
9. Values: W2, W4, W6. All others agree with 12, 16, 17 and 45: fat 380, white 840, grey 1330, blood 22 ms per degree, 434 Hz, 81 Hz and 2.7 pixels, 276 s, 6.42 rad, air step 9.41 ppm.

## Every citation opened (record and claim)

30 keys. The records of 27 papers were opened and fit the entries; also the NHS page and the ISMRM abstract. IT'IS was checked only through the facts file.

| Result | Keys |
|---|---|
| Claim agrees; **abstract only** | alonsoortiz2015mwi (the slow-exchange sentence is not in the abstract; correct from memory), beattie2008cartilage, bharti2016play, bojorquez2017, case2010liver, du2009achilles, fullerton1985tendon (but M3), henkelman2001mt (mechanism), jain2012blood, kawel2012thickness, lorbergs2015rest, lu2004blood, persson2015iron, soellinger2009brain, wang1999rest |
| Agrees; full text or page | wu2020tendon, hargreaves2011metal (3 to 80 kHz), kramer2020cmr (45 ms, 6–8 mm, real time), wang2026atlas (1379.6, 1349.6, median 67 ms), nhs2026mri («can take longer» is omitted), langham2018blood, more2024ute (but W6), smith2016implantmetals (table read) |
| Text says **more** than the source | andre2015motion (M8), hudson2022claustrophobia (M9), viessmann2022fibre (M10), bradley1993hemorrhage (M7), blackband2020stroke: the authors argue for one cause, the glial cells; it supports «debated since 1990» |
| Agrees; first page read | fischl2000cortex («varies between 1 and 4.5 mm, with an overall average of approximately 2.5 mm») |

## Recalculated and correct

Angles 18.2 and 54.7°, $T_2^*$ 2.55 and 15.25, 327 s⁻¹, fluid 0.55 (0.50 to 0.82 for a fluid $T_2^*$ from 2 s to 20 ms; ratio at 0.1 ms 1.5 to 1.9, so assumption A-2301 decides nothing), 1.57, 1.03, 40 ms values, 40 to 75°, breath 0.044 Hz and 0.16°, vein 22/−11 Hz and 23 ms, 7 T 9.7 ms, blood 259 and 113 ms, 75 mV, air table and bands (0.2, 8.2, 15.5 mm), exercise 4 (7.8 and 12.4 mm), all rows of the metal table, 2.7 kHz, 4.35 and 1.6 kHz, 7 mm, 6.0 mm, 60 / 5 / 21 %, heart sums, fat shifts, diffusion paths.

## Not checked

Water content of spleen; the full texts of the abstract-only sources; page images were seen only as contact sheets plus the first page, so no detailed check of figure labels; the R wave in millivolts; the companion's tests were not run.
