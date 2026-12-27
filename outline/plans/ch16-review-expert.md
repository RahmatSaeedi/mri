# Chapter 16: expert review (24 Dec 2026)

**Counts:** WRONG 4, MISLEADING 11, UNCLEAR 5, WISH 4.
Own programs (isochromats only, nothing imported from the companion): `_render/review-ch16-expert/sim.py`, `answer.py`, `extra.py`, `last.py`; each under a minute. "sd" = standard deviations of the noise.

**In one paragraph.** The arithmetic is right for its inputs: every sequence model I rebuilt agrees with the print. One input is wrong: white matter T2 at 3 T is 80 ms here, but 70 ms in chapter 12, which the chapter names as its source. This breaks image «ب», the zero-contrast line, example 1 and the FLAIR column. The 3 T answer survives. The 50 mT answer does not survive as printed: the noise unit 0.7 is above the physical limit of the coil it is taken from, the reading time breaks the gradient condition of chapter 20, and the four pairs pass the criterion without any inversion.

## WRONG

**W1 (WRONG)** `_16-a-weight.qmd` l. 24, 28, 39, 41, 61; `_16-b-time.qmd` l. 94-112; `_16-c` table FLAIR; `_16-f` table; `_16-g` tables; `_16-j` tables; `_16-k`; `_16-m` example 1; `_16-z` exercise 9 and summary; `contrast.py` `T3["W"]`.
Now: «ماده سفید $T_1=840$ و $T_2=80$ میلی‌ثانیه دارد» and the table captioned «زمان‌های واهلش @sec-ch12» with $T_2$ (3 T) = 80.
Problem: chapter 12 (closed) prints 70 ms at 3 T and 80 ms at 1.5 T (`_12-j-tissue.qmd`, table T2; `_12-e` l. 78 «۸۴۰ و ۷۰»; closing l. 355 «۷۰ و ۹۰ … مقدارهای انتخابی این کتاب‌اند»), and so do `facts/physics-clinical.md` 1.2 and `story.md` ("ONLY the table"). Chapter 12 uses the same lesion and the same person. In the program the 1.5 T value is also wrong (90 instead of 80), though that number is not printed.
How I know: read in chapter 12; recalculated:

| Quantity | Print (T2 = 80) | With 70 |
|---|---|---|
| lesion / white at 800/30 | 0.989, 1 sd: invisible | **1.043, 3.6 sd: slightly bright** |
| 400/15; 4000/100; 4000/15 | 0.87; 1.71; 1.20 | 0.89; 2.04; 1.23 |
| zero line, TR at TE 0, 20, 30, 40 | 1854, 1151, 874, 628 | 1854, 903, 549, 242 |
| white-grey, TE 10: best TR, per root time, zero | 670, 380, 1830 | 620, 360, 1670 |
| best TE lesion/white, equal water; with water | 97; 59 | 91; 64 |
| CSF share that imitates the lesion, T2 train | 43 % | 48 % |
| FLAIR white; lesion/white; white-grey | 0.181; 1.30; 0.6 sd (1 %) | 0.156; 1.51; **8.4 sd (15 %)** |
| same, no inversion, white | 0.205 | 0.176 |
| T2 train: white; white-grey; lesion-white | 0.202; 17 sd 21 %; 38 sd 38 % | 0.174; 25 sd 32 %; 46 sd 46 % |
| FLAIR lesion-white | 17 sd 23 % | 25 sd 34 % |
| other lesions in FLAIR (1066/105, 1578/170, 2500/400) | 1.35, 1.34, 0.86 | 1.57, 1.55, 1.00 |
| gradient only: white, difference | 0.0742, +0.0007 | 0.0718, **−0.0017** (sign turns) |
| 117°: white, difference | 0.0383, 0.0087 | 0.0385, 0.0089 |
| train of 120°: apparent T2; echo 10 | 93; 0.292 | 82; 0.252 |
| point width, 16 echoes; 32 echoes; linear | 1.66; 2.52; 1.41 | 1.75; 2.84; 1.47 |
| balanced, TR 5, 45°: centre, 60 Hz; maximum; best angle | 0.103, 0.079; 0.108; 34° | 0.095, 0.071; 0.101; 32° |
| white, 500/10 | 0.273 | 0.268 |

MPRAGE does not change. The scene can be saved without changing the story: image «ب» with **TR = 800, TE = 23** gives white 0.604 × 0.720 × 0.70 = 0.304 and lesion 0.450 × 0.826 × 0.82 = 0.305 (0.1 %, 0.1 sd).
Consequences to rewrite:
- `_16-c` «سفید و خاکستری تقریباً برابر شده‌اند» is no longer true, and FLAIR alone then passes all four pairs. MPRAGE is needed only for the 1 mm³ condition.
- Self-test 1 and the idea of exercise 11 change with it.

Ready text:
- a: «حالا تصویر «ب» را حساب می‌کنیم. در ۳ تسلا، ماده سفید $T_1=840$ و $T_2=70$ میلی‌ثانیه دارد.» Row white: 0.70, 0.604, 0.720, 0.304; row lesion: 0.82, 0.450, 0.826, 0.305; caption $T_E=23$; «اختلاف نهایی کمتر از ۱ درصد است.»
- c: «هزینه آن هم روشن است. تفاوت سفید و خاکستری از ۳۵ به ۱۵ درصد رسیده است، چون $T_1$ طولانی‌تر خاکستری بخشی از اثر آب و $T_2$ آن را جبران می‌کند.»
- end of c: «FLAIR ضایعه را جدا کرد، ولی با برش ۵ میلی‌متری. برای مرز دقیق سفید و خاکستری به تصویری سه‌بعدی با $T_R$ خیلی کوتاه نیاز داریم.»
- j: «FLAIR به‌تنهایی اختلاف سیگنال هر چهار جفت را نشان می‌دهد. MPRAGE برای شرط دیگر لازم است: ثبت مرز سفید و خاکستری با وکسلی نزدیک یک میلی‌متر مکعب.»
- example 1 (600/15): recovery 0.502 and 0.362, decay 0.807 and 0.882, signals 0.283 and 0.262, ratio 0.93; $\Delta T_E\approx\ln(1.08)/0.00595=13$, zero near TE = 28.
- exercise 9: «$\cos\alpha=770/910$، پس ۳۲ درجه، و $0.35\sqrt{0.083}=0.101$». The grey maximum is 0.107, so «تقریباً یکسان» stays.

**W2 (WRONG)** `_16-j-answer.qmd` l. 250-252; data section on κ; A-324; `bench_snr_unit`.
Now: «$\kappa=0.7$ را از یک تصویر منتشرشده زانو … تخمین زده‌ایم … اگر این عدد ۰٫۵۷ باشد، نسبت به ۴٫۴ می‌رسد».
Problem: 0.7 is above the Johnson noise limit of that very coil, so the printed case is the impossible one and the "bad case" is the best possible one. The source (full text opened) gives a solenoid 15 cm long, 15 cm wide, Q 54 empty and 47 with the knee.
How I know: water at 50 mT, field of a finite solenoid, inductance with the Nagaoka factor 0.688, noise $4kTR$ only: κ ≤ 0.60 (293 K, Q 47), 0.57 (sample 310 K), 0.65 (Q 54). No preamplifier loss, no interference. The published image passed a sine-bell squared filter, which raises SNR and lowers resolution (the authors call 2 mm nominal, about 3 × 2 × 2 mm true), so 0.96 cannot be a property of the coil. White-grey needs κ ≥ 0.647. With 0.58 the margin is **4.5, below the chapter's own 5**.
Corrected: κ = 0.55 to 0.58 as the base, and a larger voxel. 2 × 2 × 7.5 mm at κ = 0.58 gives 6.7 if the reading stays 3.2 ms; see W3 for the honest reading.
«برای میز کار $\kappa=0.58$ می‌گیریم. این عدد حد نوفه گرمایی سیم‌پیچی به قطر و طول ۱۵ سانتی‌متر با ضریب کیفیت ۴۷ در ۵۰ میلی‌تسلاست. تخمین ما از تصویر زانو [@oreilly2021invivo] میان ۰٫۵۷ و ۰٫۹۶ است، ولی آن تصویر فیلتر شده بود. نوفه تقویت‌کننده و تداخل، $\kappa$ واقعی را کوچک‌تر می‌کنند.»

**W3 (WRONG: contradicts chapter 20)** `_16-j-answer.qmd` l. 250 and `_16-h-fat.qmd` l. 105; `contrast.py` `3.2e-3`.
Now: the chapter uses the allowed deviation 1600 ppm (3400 Hz) of @sec-ch20 and reads each line in 3.2 ms (not printed).
Problem: chapter 20 allows 1600 ppm **only** with a readout gradient of 10 mT/m («این حد فقط با گرادیان خوانش ۱۰ میلی‌تسلا بر متر درست است») and says the price is noise. 3.2 ms for a 2 mm pixel is 312 Hz per pixel, that is 3.7 mT/m; 3400 Hz then shifts points by 11 pixels, 22 mm peak to peak. With 10 mT/m the reading is 1.17 ms, and white-grey falls from 5.4 to **3.3** (κ = 0.7) or 2.7 (κ = 0.58).
How I know: `_20-d-image.qmd` l. 60-62; own calculation.
A protocol that meets both conditions: voxel 2.5 × 2.5 × 7.5 mm, 10 mT/m, 0.94 ms reading, same 1280 lines and 6 averages, 9.6 min, κ = 0.58: white-grey **5.7**.
«گرادیان خوانش ۱۰ میلی‌تسلا بر متر است، همان مقداری که حد یکنواختی @sec-ch20 به آن وابسته است. خوانش هر سطر با پیکسل ۲٫۵ میلی‌متر فقط ۰٫۹۴ میلی‌ثانیه طول می‌کشد. به همین دلیل وکسل باید بزرگ باشد: $2.5\times2.5\times7.5$ میلی‌متر، ۱۲۸۰ سطر و ۶ تکرار، در ۹٫۶ دقیقه. نسبت کنتراست به نوفه سفید و خاکستری ۵٫۷ است.»
Example 3 follows: half the time gives 4.0; the voxel must grow 1.25 times.

**W4 (WRONG)** `_16-l-agent.qmd` l. 354. Now: «در مروری بر ۴۹۳۱ **بیمار** با نارسایی شدید کلیه … هیچ موردی دیده نشد؛ حد بالای خطر ۰٫۰۷ درصد بود».
Problem: the abstract says 4931 **administrations** (eGFR below 30). 0.07 % is the overall upper bound; it gives 0.2 % for stage 5 with dialysis and 0.5 % for stage 5 without. The text prints only the most favourable number, for the reader who most needs the other.
Corrected: «در ۴۹۳۱ تزریق عامل‌های گروه کم‌خطر به بیماران با نارسایی شدید کلیه، هیچ موردی گزارش نشد. این، خطر صفر را ثابت نمی‌کند: حد بالای بازه اطمینان ۹۵ درصدی در کل ۰٫۰۷ درصد بود و در شدیدترین مرحله بدون دیالیز ۰٫۵ درصد [@weinreb2021].»

## MISLEADING

**M1** `_16-j-answer.qmd` l. 242, key idea l. 256, summary: «یک وارونگی … پنج لوله را جدا می‌کند، چون در سمت منفی، اثر آب و $T_1$ هم‌جهت‌اند».
Tested by removing the inversion alone (same TR 1200, TE 10, train, time, κ = 0.7): white-grey 6.5 sd (13 %), lesion-white 5.3 (11 %), lesion-CSF 31 (65 %), lesion-fat 7.9 (14 %), no imitation by a mixture. **All four pairs pass without inversion, and white-grey is better than with it (5.4).** CSF is dark because TR is short, not because of the inversion. In the inversion image white-grey is also mostly water: with equal water it is 1.8 sd, not 5.4. What the inversion really buys is lesion-white 10.6 instead of 5.3, lesion-grey 5.2 instead of 1.3, and fat at zero.
Corrected: «همان توالی بدون وارونگی هم چهار جفت را به‌زحمت جدا می‌کند، چون $T_R$ کوتاه مایع را تاریک کرده است. ولی ضایعه و خاکستری در آن تقریباً یکسان‌اند. وارونگی تفاوت ضایعه و سفید را دو برابر، ضایعه را از خاکستری جدا و چربی را صفر می‌کند. بهای آن، تفاوت کمتر سفید و خاکستری است.» In the key idea replace «هر پنج لوله را جدا می‌کند» by «با نوفه فرض‌شده، تفاوت هر پنج لوله را نشان می‌دهد».

**M2** `_16-j` «این پاسخ چقدر محکم است». It tests only one channel and other lesions. What decides, with my results (white T2 = 70 unless said):

| Change | MPRAGE white-grey | FLAIR lesion-white |
|---|---|---|
| base | 7.2 sd | 25 sd |
| κ 28 / 45 / 100 | 3.1 / 5.0 / 11 | 11 / 17 / 38 |
| white T1 900, grey 1300 | 5.0 | 26 |
| white T1 1000 (inside the published spread 699 to 1735) | **3.0, fails** | 28 |
| grey 1607 (Wright 2008) | 10.9 | 25 |
| white T2 110 (Wansapura 1999, cited in ch 12) | 7.2 | **1.7 sd, 2 %, fails** |
| lesion T2 90, water 0.75 | 7.2 | **4.5 sd, 9 %, fails** |
| lesion 2500/400, water 0.90 | 7.2 | 4.8 sd, 9 %, fails |
| criterion 3 or 5 sd, 5 to 10 % | same pairs pass | same pairs pass |
| criterion 8 sd | fails | passes |
| criterion 20 % | passes | passes |

So the choice of the two sequences rests on T2 of white matter and of the lesion, not on the criterion. κ = 65 is a value for the **cortex**, near the loops; the lesion lies beside the ventricle, where the SNR of an array is lower (κ below 45 fails MPRAGE).
Add: «این نتیجه به دو عدد حساس است. $\kappa=65$ برای قشر مغز، نزدیک سیم‌پیچ‌هاست و در عمق سر کوچک‌تر است؛ با $\kappa$ کمتر از ۴۵، MPRAGE دیگر سفید و خاکستری را با معیار ما جدا نمی‌کند. $T_2$ ماده سفید نیز در پژوهش‌ها یکسان نیست (@sec-ch12). اگر به جای ۷۰ برابر ۱۱۰ میلی‌ثانیه باشد، تفاوت ضایعه و ماده سفید در FLAIR به ۲ درصد می‌رسد.»

**M3** `_16-j` l. 211, l. 256. Slices: 20 slices of 5 mm cover 10 cm, less than an adult brain from top to bottom (about 12 to 14 cm, from memory). A lesion outside the stack is not in FLAIR at all. MPRAGE covers 15 cm.
Add: «۲۰ برش ۵ میلی‌متری فقط ۱۰ سانتی‌متر را می‌پوشاند. اگر همه مغز لازم باشد، برش‌ها یا زمان باید بیشتر شوند. آنچه بیرون از برش‌هاست بررسی نشده است.»

**M4** `_16-h-fat.qmd` key idea: «سه روش چربی را از بسامدش می‌شناسند و به میدان قوی و یکنواخت نیاز دارند. STIR … در هر میدانی کار می‌کند».
Dixon is the frequency method that tolerates a non-uniform field, as the same lesson says in l. 86; that is why it is used where saturation fails. STIR needs a uniform **inversion**: on the bench, fat inverted by 0.8 leaves 0.08 of water signal, 7.5 sd above noise for the pair white-fat instead of 19.
Corrected: «سه روش چربی را از بسامدش می‌شناسند. اشباع طیفی و برانگیزش فقط آب به میدان یکنواخت نیاز دارند. دیکسون خطای میدان را تحمل می‌کند، اگر بتوان آن را برآورد کرد. STIR چربی را از $T_1$ می‌شناسد و به بسامد وابسته نیست، ولی به وارونگی یکنواخت نیاز دارد و هر چیز دیگری با همان $T_1$ را هم حذف می‌کند.»

**M5** `_16-j` bench inversion taken as perfect (A-326), not said beside the result. Over ±1700 Hz a hard 180° pulse of 0.1 ms leaves $M_z=-0.78$ at the edges (own calculation). White-grey 5.4 becomes 4.8 at q = 0.9 and 4.2 at q = 0.8; fat is no longer zero. Add: «وارونگی کامل فرض شده است. پالس مستطیلی ۰٫۱ میلی‌ثانیه‌ای در لبه‌های بازه ۳۴۰۰ هرتزی فقط حدود ۷۸ درصد وارونه می‌کند؛ آنجا چربی کاملاً صفر نمی‌شود.»

**M6** `_16-j` l. 252: «همان گروه برای مغز وارونگی با $T_I=100$ میلی‌ثانیه را به کار برد و کنتراست خوبی گزارش کرد.» True but not support for our numbers. Their sequence: TI/TR/echo spacing 100/3000/20 ms, 40 echoes, **4 × 4 × 4 mm (64 mm³)**, 1 min 48 s; line width 600 Hz over the brain; aim: CSF. They wanted measurable CSF; ours suppresses it by TR 1200. No SNR or white-grey contrast is given there. Commercial 64 mT protocols (search summary of an ISMRM 2021 abstract, not opened): T1 weighted TR 1500, TI 300, 1.5 × 1.5 × 5 mm. So TI 90 is realistic as an inversion time, 20 mm³ with 5 sd is optimistic.
Corrected: «همان گروه برای مغز، وارونگی با $T_I=100$ و $T_R=3000$ میلی‌ثانیه را با وکسل ۴ میلی‌متری، یعنی ۶۴ میلی‌متر مکعب، به کار برد و از کنتراست خوب گزارش داد. عددی برای نسبت کنتراست به نوفه نداد.»

**M7** `_16-l` l. 347-352: the list is introduced by «برچسب رسمی … چنین می‌گوید». I opened the label (Ambelvist, 6/2026). Differences:
- Retention: exact. But the label adds that consequences in skin and other organs **are established** in patients with impaired kidneys, and asks to minimise repeated studies.
- Kidney: the label says «screen» all patients, laboratory GFR for those at risk (age over 60, hypertension, diabetes); acute kidney injury has the same highest risk; avoid unless the information is essential and not available otherwise. The chapter omits acute injury and the avoidance rule.
- Hypersensitivity, the label's only contraindication, is missing.
- Intrathecal: «not approved»; can cause death, coma, encephalopathy, seizures.

Corrected items:
«- پیامد ماندن آن در مغز ثابت نشده است. در نارسایی کلیه، آسیب پوست و اندام‌های دیگر ثابت شده است.
- در نارسایی شدید مزمن کلیه (GFR کمتر از ۳۰) و در آسیب حاد کلیه، خطر بیماری نادر و جدی فیبروز سیستمیک نفروژنیک بیشترین است. باید همه بیماران از این نظر غربال شوند و در این گروه‌ها دارو فقط وقتی به کار می‌رود که اطلاعات ضروری باشد و از راه دیگری به دست نیاید.
- واکنش حساسیتی شدید ممکن است؛ سابقه آن مانع تزریق همان داروست.
- تزریق در فضای مایع نخاعی تأیید نشده است و می‌تواند به مرگ، کما یا تشنج بینجامد.»

**M8** `_16-l`, frontier box: «تأیید شده‌اند» without saying by whom. The two sources are FDA documents. Write «سازمان غذا و داروی آمریکا … تأیید کرده است». Also: the 2022 gadopiclenol label is no longer current; FDA letter of 20 Feb 2026 (NDA 216986/S-009, opened) extends it to patients under 2 years including term neonates. The text prints no age, so nothing is false, but fix `facts` section 7. For «اندازه‌گیری نشده است» the label itself is exact: «برچسب گادوکواتران می‌گوید معلوم نیست مقدار توصیه‌شده آن، گادولینیوم کمتری در بدن باقی می‌گذارد یا نه.»

**M9** `_16-l` l. 339: «این داروها در مغز سالم از رگ خارج نمی‌شوند.» Not true for regions without a blood-brain barrier (pituitary, choroid plexus, area postrema; textbook knowledge, from memory). A reader may take normal enhancement for disease. «در بیشتر بخش‌های مغز سالم این داروها از رگ خارج نمی‌شوند. چند ناحیه طبیعی، مانند غده هیپوفیز و شبکه کوروئید، استثنا هستند و روشن می‌شوند.»

**M10** `_16-l` relaxivity: the opening scene is a **vessel**, but the number is for plasma. The same source gives gadobutrol in **blood** at 3 T: 3.47, against 4.97 in plasma. $r_2=6$ is a pure assumption and it alone fixes the maximum at 1.4 mmol/L; say so in the caption. The curve is for the lesion, not for blood. Add: «در خون کامل، همان پژوهش ۳٫۴۷ به دست آورد.»

**M11** `_16-j` pair table, lesion-fat in the T2 train: «34 (34 %)». The chapter says in `_16-g` l. 49 that its fat signal in a train is too low. If fat is brighter the difference shrinks or changes sign, so the 34 % is not a result. Write «نامطمئن» in the cell, with: «سیگنال واقعی چربی در قطار اکو بیشتر از محاسبه ماست.»

## UNCLEAR

**U1** The protocol cannot be repeated from the print: TE 3 ms and 4 ms reading of MPRAGE, matrix 224, 20 slices, echo spacing 10 ms, 120° pulses, 8 ms reading of the gradient echo, order of the lines, fat saturation, 95 % inversion are only in the program. Add one table under @tbl-ch16-protocol.
**U2** Lesion 0.0245 and grey 0.0238 (table, no T2* decay) against 0.023 and 0.022 (l. 296, with decay). Say «با افت $T_2^{*}$».
**U3** `_16-h` l. 68 «حدود ۱۵ پیکسل»: 434 Hz × 33.28 ms = 14.4. Write «حدود ۱۴». (Chapter 15 also prints 10.4 for another train; name the train.)
**U4** `_16-j` l. 238 «$T_2^{*}$ چند میلی‌ثانیه‌ای»: chapter 20 says the signal of the whole volume is gone in under 1 ms; chapter 12 gives 7.5 ms for a small ball. Say «در یک وکسل».
**U5** B1rms of FLAIR (1.33 µT) uses an invented inversion pulse of 124 µT² ms. Chapter 14 prints 201 (SLR) and 716 (adiabatic): 1.40 and 1.76 µT. The criterion still holds; use a pulse of chapter 14.

## WISH

1. Sentences near diagnosis: `_16-j` l. 213 «اکوی گرادیانی خون مانده و آهن را نشان می‌دهد» → «اکوی گرادیانی به اختلاف پذیرفتاری، از جمله در خون مانده و آهن، حساس است؛ لکه تاریک علت خود را مشخص نمی‌کند.» The rest is good: map, l. 223 and the self-test of lesson l say clearly that not seen is not absent. Add the same half sentence to exercise 11 («توالی حذف‌شده یعنی پرسشی که پاسخ نگرفته، نه یافته‌ای که وجود ندارد»).
2. Lesson f: Preibisch also found that 118.2° and 121.8° give correct T1 but are unstable. One clause would explain «پایدارتر» better.
3. Lesson g: TRAPS shortens the effective TE by a factor of about 0.5 to 0.8 (abstract). Chapters 17 and 42 need this: with small angles «TE مؤثر» is not the time of the central echo.
4. Lesson g: Henkelman names two causes, J coupling and diffusion in susceptibility gradients. The text gives one.

## My simulations against the print (all with the print's T2 = 80)

- RF spoiling, 1500 isochromats, TR 10, 20°, ratio to ideal (white, grey, lesion): 0° 1.872, 2.357, 2.550; 50° 0.951, 0.936, 0.921; 117° 0.966, 0.949, 0.936; 120° 1.372, 1.562, 1.736. Agrees. At the MPRAGE angle (8°, 7 ms) the error of 117° is under 1 %.
- 120° train, 2000 isochromats, no decay: 0.750, 0.937, 0.844, 0.855, 0.885. Agrees with print and chapter 14.
- Balanced: centre 0.103, 60 Hz 0.079, band 0.005. Agrees.
- MPRAGE at line 113: 0.0330, 0.0238, 0.0070, 0.0767, 0.0245. Agrees.
- CSF null: 2981, 2481, 2462, 2377; TR 6000: 2029. Agrees.
- Fat: 434 and 217 Hz, 7.24 Hz at 50 mT, Dixon 1.15 and 2.30 ms, 69 ms, STIR 263, 201, 90. Agree. Sphere by random points: 4, 4, 12, 16 pixels; minima 0.79, 0.59, 0.33, 0.18 (print 0.20).

## Citations

| Source | Opened by me | Does it carry the text? |
|---|---|---|
| fda2026gadoquatrane | full label | dose, r1, retention yes; see M7 |
| ema2017gbca | page | yes, all three statements |
| weinreb2021 | abstract | no: W4 |
| fda2022gadopiclenol | not the label; 2026 letter instead | M8 |
| oreilly2021invivo | full text | SNR about 20, 2 mm nominal, 12 min yes; see W2, M6 |
| triantafyllou2011 | abstract only (site refused) | the abstract states the method; 1.20, 105 and 27.9 ms not confirmed by me. The formula SNR₀ = (ratio) × (largest tSNR) is right for the noise model it names |
| decoene1992 | abstract | yes: 40 adults, 48, 42 better, 1 worse (cystic) |
| zur1991, preibisch2009 | abstracts | yes |
| badve2017 | abstract | T1 yes; the means are for white matter around low-grade gliomas and glioblastomas. The T2 pair 105 and 170 is called assumed: keep that, because the abstract has 105 and 172 for **solid** tumours, in the other order |
| hamilton2011fat | abstract | 8.6 % is a model of **liver** fat; say «در چربی کبد» |
| wan2026, kazimuddin2026 | abstracts | yes |
| hennig2003traps, henkelman1992, scheffler2003, szomolanyi2019 | abstracts | yes; see wishes 3, 4 and M10 |
| hennig1986, mugler1990, bydder1985stir, dixon1984 | abstracts | cited for origin only: fine |

## Neighbouring chapters

- Chapter 12: no change needed; chapter 16 must follow it (W1). Its best angle «حدود ۱۴ درجه» for equal water agrees with 13.7 here.
- Chapter 13: old magnetization keeps its $k$: agrees. Its bench reading (3.67 mT/m, 3.2 ms) is what chapter 16 copied; chapter 20 later asked for 10 mT/m. Chapter 13 is not wrong for its box, but add there, if touched: «با این گرادیان ضعیف، یکنواختی میدان باید بهتر از حد @sec-ch20 باشد.»
- Chapter 14: echoes and criterion agree; U5. Chapter 15: 33 ms agrees; U3.

## What later chapters need by name (`handover.json`)

All values with a white signal in FLAIR and T2 change after W1; `bench_*` after W2 and W3.
- 19, 42: `clinic_mprage_first_pulse` (116 ms), `_readout` (4 ms), `_voxel`, `clinic_flair_slices` (20), `_shots` (14), `_train_time` (170 ms), `clinic_inversion_quality` (0.95), `clinic_gre_readout` (8 ms), `rf_spoil_increment` (117), `bench_stir_readout`, `_gradient`, `_voxel`, `_lines`. None is there now.
- 18: reading time and lines of each sequence, `clinic_snr_unit` with its place (cortex).
- 17: two-angle T1, MP2RAGE and the name DESS/FISP/PSIF were dropped here with "chapter 17"; the text of chapter 16 promises only T1 and T2 maps. Put it on the carry list. The deviation of 117° (3 to 6 % at 20°) is needed there.
- 45: fat shift, line time of the EPI used, blur table, banding.

## Dropped from the old text

Correctly dropped: T1 table, 3.5 ppm, «T2 nearly constant», makers' increments. Lost without a home: the names FISP/GRASS/FFE and PSIF, needed to read a scanner's menu (one sentence in lesson f), and iron-oxide agents (one sentence in lesson l or chapter 74).

## Not checked

Full text of Triantafyllou 2011 and of all sources marked "abstract"; the current gadopiclenol label; ACR manual 2026; EMA status of gadoquatrane (a search found no decision). No page-by-page look at the print beyond three images. The brain height in M3 and the list in M9 are from memory. My noise limit in W2 assumes a uniform coil field and no loss except the stated Q.
