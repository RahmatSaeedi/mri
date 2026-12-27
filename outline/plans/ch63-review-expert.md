# Chapter 63, expert review (2026-12-24)

**Counts:** WRONG 4, MISLEADING 8, UNCLEAR 3, WISH 6. Own programs: `_render/review-ch63-expert/` (`mag.py`, `a.py` magnet, bottle and fall; `c.py` limits; `e.py` coil field on the cylinder; `f.py` bench magnet). Opened sources: `_render/review-ch63-expert/dl/`.

The physics of the puzzle, the choice of the cardiac formula and almost all limits are right. The faults that matter: one worked example contradicts the law of lesson a, the torque sentence is wrong after saturation, the gadolinium table leaves out the evidence on the other side, and the sentence on the magnet-off button can be read dangerously.

## Answers to the seven questions

**1. The puzzle: confirmed.** Own field from the winding table of Ch 22 (elliptic integrals), own bottle (60 rings, other iteration), fall by an adaptive solver:

| | 3.0 m | 2.5 m | 2.0 m | 1.5 m | ratio | time from 2.0 m |
|---|---|---|---|---|---|---|
| field mT / gradient T/m | 4.88 / 0.0089 | 13.44 / 0.0304 | 47.95 / 0.137 | 234.8 / 0.817 | 17.5 / 26.9 | |
| bottle, pull over weight | 0.079 | 0.565 | 3.51 | 22.5 | 39.9 | 0.181 s, 27.3 m/s |
| J_s 2.0 T | 0.078 | 0.54 | 3.28 | 21.0 | 39 | 0.188 s |
| slope 300 / 100 | 0.055 / 0.032 | 0.43 / 0.28 | 3.2 / 2.6 | 22.1 / 21.1 | 52 / 77 | 0.187 / 0.200 s |
| ball | 0.001 | 0.013 | 0.20 | 5.9 | 470 | 0.604 s |
| **same main coils, shielding coils removed, rescaled to 3 T** | 0.97 | 2.36 | 7.0 | 26.5 | **11** | 0.141 s |

Largest gradient 4.55 (axis), 5.40 (0.20 m), 8.83 T/m (0.35 m): confirmed. The magnet of Ch 22 is used properly and it **is** actively shielded. The text never says so, nor what shielding does to the answer (M1). Orientation is missing too (M2).

**2. The cardiac limit: no square root. Decided.** The MHRA guide, Equation 2, p. 82, does print a root (page looked at as an image). Two opened **full texts** print the IEC limit without it: Klein 2026, Eqs. 1 and 2 (PMC12746381; read in the MathML, there is no root element), and Klein 2022, Eq. 1 (PMC9420805). Klein 2022 also states the evaluated numbers: at 0.45 ms the IEC limit is **144 T/s** and **14.4 V/m**. Without a root: 143.6 and 14.4. With a root: 53.6 and 5.4. The standard itself was not opened.

Sentence for `outline/facts/standards-safety.md`, section 3:

> - Cardiac limit: dB/dt < 20 / (1 − exp(−ts/3)) T/s, ts in ms, in every mode, all gradient units together, largest value on a cylinder of radius 20 cm; the same as E < 2 / (1 − exp(−ts/3)) V/m in the heart, with a safety factor of 3 inside | IEC 60601-2-33 as quoted in Klein 2026 [@klein2026cardiac] and Klein 2022 [@klein2022pig], full texts; Klein 2022 gives 144 T/s at 0.45 ms | 2026-12-24 | MHRA 2026, Equation 2, prints a square root over the denominator: a misprint, it would give 54 T/s. Do not copy it.

(`ch31-review-expert.md`, U2, says "the square root is right". That was checked against the MHRA page only and is now superseded.)

Recomputed: 0.3629 × 264 = 95.8 T/s; mean nerve threshold 62.1, ratio 1.54; cardiac limit 361, ratio 0.265; electric field 11.56 V/m, 0.32. Coil field recomputed with my own segment formula from the wires of Ch 29: 0.374 (x), 0.363 (y), 0.314 m (z). With the first slew rate, 273 T/m/s and ts = 0.165 ms: 1.56 and 0.265, no change. Within the row of the hard stop, nerve and heart are compared for the same quantity, |B| on the 20 cm cylinder, and the same ts. The row of the head train uses another length (0.34 m), see U1. Three axes at once: see U2.

**3. Limits at the end of 2026: right.** Edition 4.0 (2022), corrected copy of 2025 with interpretation sheets 1 and 2 (preview opened). Every value of @tbl-ch63-limits and @tbl-ch63-sound agrees with MHRA, appendix 2. ISO/TS 10974:2018 is still current; F2503-26 is the active edition. Missing: what 0.5 mT is, and the field limit of workers (W-3 below). MHRA prints 0.5/1 °C in its section 3.3 and 0.7/1.3 °C in table A2.6; the chapter follows the table that is labelled IEC, which is right.

**4. Contrast agents:** FDA label and EMA decision are quoted correctly. ACR groups are not given, and two rows are one-sided (M3, M4). Allergic reactions are only named as missing (M5). No advice to a patient was found.

**5. Dangerous sentences:** M6 (magnet-off button), W3 (chain), M7 (emergency). No promise of safety and no layman's rule for an implant found.

**6. References:** table below. Constants of the metals: opened sources found, see there.

**7. Bench lesson:** the numbers are right (own field of 3126 cubes: 50.0 mT in the centre; at the place used 58.0, 16.4, 4.1 mT; ball 20, 0.68, 0.015 weights) and it clearly forbids scanning a person. But its conclusion rests on a ball (M8).

## WRONG

**W1 (WRONG)** `_63-n-examples.qmd`, @exm-ch63-angle.
Now: «قطعه فولادی و اشباع‌شده فرض می‌شود» with a thread at 12° where the gradient is 3.0 T/m.
Problem: by @eq-ch63-saturated saturated steel at 3.0 T/m is pulled with 22.2 × 3 = 67 weights. The thread would stand at 89°, not 12°. A pull of 0.21 weights means that only 0.3 % of the mass is saturated steel. The example teaches a reader that steel gives 12°.
Corrected, ready to paste:

> در آزمونی، قطعه‌ای کوچک از نخ آویزان است و در جایی با شیب مکانی ۳٫۰ تسلا بر متر، نخ ۱۲ درجه از خط قائم کج می‌شود. بیشتر قطعه از ماده‌ای است که کشیده نمی‌شود، ولی اندکی فولاد اشباع‌شده در آن هست. در جایی با شیب ۸٫۸ تسلا بر متر کشش چند برابر وزن است؟ چه سهمی از جرم قطعه فولاد است؟
>
> **حل.** نیروی افقی به وزن، تانژانت زاویه است: $\tan12^\circ=0.21$. کشش بخش اشباع‌شده فقط با شیب متناسب است:
>
> $$
> a_w=0.21\times\frac{8.8}{3.0}=0.62
> $$
>
> اگر همه قطعه فولاد بود، کشش در جای نخست $22\times3.0=67$ برابر وزن می‌شد و نخ تقریباً افقی می‌ایستاد. پس سهم فولاد حدود $0.21/67=0.3$ درصد جرم است. مقدار بسیار کمی فولاد هم در این آزمون دیده می‌شود.

Keep the two sentences after it («زاویه ۴۵ درجه …»).

**W2 (WRONG)** `_63-b-shape.qmd`, «چرخش پیش از پرتاب».
Now: «پس از اشباع، دیگر با میدان زیاد نمی‌شود، مگر آنکه مغناطش از محور میله جدا شود؛ بیشترین مقدار آن حدود».
Problem: once the rod is saturated along its axis, the torque is $J_sBV\sin\theta/\mu_0$: it still grows, linearly with $B$. It stops growing only when the magnetization has turned to the field, for $B$ well above $(N_\perp-N_\parallel)J_s\approx1$ T; then @eq-ch63-torque is the ceiling. MHRA, section 2.2.2, says the same: "the dependence becomes approximately linear with B0". The number 0.86 N m is right.
Corrected:

> پس از اشباع در راستای میله، گشتاور نیرو کندتر، تقریباً متناسب با خود $B$، زیاد می‌شود. در میدان‌های بسیار قوی، مغناطش از محور میله جدا می‌شود و به راستای میدان می‌چرخد. آنگاه گشتاور نیرو به سقفی می‌رسد:

**W3 (WRONG)** `_63-z-closing.qmd`, answer 3 of «پاسخ».
Now: «راهنمای بریتانیا مرگی را نام می‌برد که در آن زنجیری در کار بود.»
Problem: the guide (section 2.2.1) speaks of a relative who came in with a 9 kg weight-training chain **around the neck**. After a question about tying a bottle with a chain, the reader takes it as a case of a chain that failed to hold an object.
Corrected: delete the sentence, or:

> خود زنجیر هم فولاد است. راهنمای بریتانیا مرگ یکی از بستگان بیماری را نقل می‌کند که با زنجیر ورزشی ۹ کیلوگرمی دور گردن وارد اتاق شده بود.

**W4 (WRONG)** `_63-f-nerve.qmd`, box «مرز دانش», and `_63-z-closing.qmd`, «چه چیزی را در خود متن دیدیم؟».
Now: the missing root is only inferred from 1660/144 against 31; «از مقاله‌های آستانه قلب خوک … فقط چکیده را خواندیم».
Problem: the full text of Klein 2022 is open and prints both the equation and its value, 144 T/s. It is no frontier of knowledge but a misprint.
Corrected box, title «یک رابطه، دو چاپ»:

> راهنمای بریتانیا زیر مخرج @eq-ch63-heart ریشه دوم چاپ کرده است. با آن ریشه، حد برای توقف سخت ۸۵ تسلا بر ثانیه می‌شد و توقف سخت از آن می‌گذشت. دو مقاله پژوهشی، حد [IEC]{.ltr} را بدون ریشه می‌نویسند [@klein2022pig; @klein2026cardiac]. یکی از آن‌ها مقدار آن را هم داده است: در ۰٫۴۵ میلی‌ثانیه، ۱۴۴ تسلا بر ثانیه. رابطه بدون ریشه همین عدد را می‌دهد و رابطه ریشه‌دار ۵۴. پس ریشه در آن راهنما خطای چاپ است. خود استاندارد را ندیده‌ایم؛ طراح باید در آن نگاه کند.

And in the data section: «از مقاله‌های بارداری، سرگیجه و زمان واکنش فقط چکیده را خواندیم؛ دو مقاله آستانه قلب را کامل دیدیم.» (once the writer has opened them).

## MISLEADING

**M1 (MISLEADING)** `_63-j-answer.qmd`, after @tbl-ch63-answer. Now: «آهنربای دیگر عددهای دیگری دارد.»
Problem: the direction is the lesson. Without its shielding coils the same magnet pulls the bottle with 2.4 weights at 2.5 m; the ratio is 11, not 40. Active shielding shrinks the far field and so removes the warning. Corrected:

> این آهنربا پوشش فعال دارد (@sec-ch22). اگر سیم‌پیچ‌های پوششی آن نبودند و میدان مرکز همان ۳ تسلا می‌ماند، کشش در ۲٫۵ متری ۲٫۴ برابر وزن و در ۱٫۵ متری ۲۶ برابر بود: ۱۱ برابر، نه ۴۰. پوشش، خطر را به نزدیکی آهنربا محدود می‌کند، ولی هشدار را هم از دست می‌گیرد: کشش دیرتر آغاز می‌شود و تندتر رشد می‌کند. آهنربای واقعی عددهای خود را دارد.

**M2 (MISLEADING)** same place. Now: «برای همه بطری‌ها نسبت میان ۴۰ و ۵۲ … است.»
Problem: true only for a bottle lying along the axis. Held upright, across the field, it is hardly magnetized. My estimate for a long thin tube across the field, $a_w=RBG_s/(\mu_0w\rho g)$, gives 0.07 at 2.5 m and 1.1 at 2.0 m, against 0.56 and 3.5; the ratio is then above 150. It also turns in the hand. Most people carry it upright. Corrected:

> برای همه بطری‌های هم‌راستا با محور، نسبت میان ۴۰ و ۵۲ و زمان حدود ۰٫۲ ثانیه است. بطری ایستاده، عمود بر میدان، در ۲٫۵ متری باز هم کمتر کشیده می‌شود: در برآوردی ساده حدود ۰٫۰۷ برابر وزن. هشدار آن کمتر است، و در نزدیکی آهنربا ناگهان می‌چرخد تا هم‌راستا شود.

The dash in the row of the harder steel can be filled: 0.19 s.

**M3 (MISLEADING)** `_63-k-groups.qmd`, row «بارداری».
Problem: only the study that found a higher ratio is quoted. The label that the writer opened (section 8.1) gives a second one in the same paragraph: more than 11 million pregnancies in the Medicaid database, contrast MRI against MRI **without** contrast, no increase in fetal or neonatal death. It also names the weakness of the first: comparison with women who had no MRI, reason for the scan unknown. Corrected:

> در ۳۹۷ مورد با گادولینیوم، ۷ مرده‌زایی یا مرگ نوزاد دیده شد؛ نسبت ۳٫۷۰ و بازه ۱٫۵۵ تا ۸٫۸۵، در مقایسه با بارداری‌های بدون [MRI]{.ltr} [@ray2016pregnancy]. پژوهش بزرگ‌تری [MRI]{.ltr} با گادولینیوم را با [MRI]{.ltr} بدون آن مقایسه کرد و افزایشی در مرگ جنین یا نوزاد نیافت؛ برچسب گادوبوترول هر دو را نقل و داده‌ها را ناکافی می‌داند [@fda2026gadobutrol]. نهادها پرهیز را توصیه می‌کنند، مگر با ضرورت پزشکی.

**M4 (MISLEADING)** same table, row «نارسایی شدید کلیه».
Problem: it reads as if all agents carry the same risk, and «نهادهای تخصصی گروه‌بندی جداگانه دارند» hides the result of the cited paper: no case in 4931 administrations of group II agents at eGFR below 30, upper bound 0.07 %, and harm from withholding a needed scan may outweigh the risk. A frightened reader could refuse a needed examination. The ACR contrast manual 2026 opened today: group I gadodiamide, gadopentetate, gadoversetamide; group II gadobenate, gadobutrol, gadoterate, gadoteridol, gadoxetate, and gadopiclenol provisionally; group III empty since April 2024. (The abstract of 2021 still puts gadoxetate in group III: do not copy that; its 4931 administrations belong to the group II of that time. The members of 2021 in the text below come from the 2026 manual's list of "traditional" group II agents.) Corrected, last sentence of the cell:

> خطر همه مواد یکی نیست. کالج رادیولوژی آمریکا آن‌ها را گروه‌بندی کرده است. برای گروه دو، به تعریف سال ۲۰۲۱ (سه ماده حلقوی و گادوبنیک اسید)، در ۴۹۳۱ تزریق به بیماران با پالایش کمتر از ۳۰ موردی دیده نشد و حد بالای خطر ۰٫۰۷ درصد برآورد شد؛ زیان عقب انداختن تصویر لازم هم باید سنجیده شود [@weinreb2021].

New reference needed for the present groups: ACR Manual on Contrast Media, 2026, `https://www.acr.org/Clinical-Resources/Contrast-Manual`.

**M5 (MISLEADING)** same table: acute allergic reaction stands only in the caption as "not here". In a chapter on patient safety this danger may not be missing. The label, section 5.3: from mild to fatal, mostly within half an hour; trained people and treatment must be at hand. New row:

> | واکنش حساسیتی | نادر است، ولی ممکن است شدید یا مرگبار باشد و بیشتر در نیم ساعت نخست رخ می‌دهد. برچسب، تزریق را فقط جایی مجاز می‌داند که افراد آموزش‌دیده و وسایل درمان آماده باشند [@fda2026gadobutrol]. |

(«نادر» is from memory; the label gives no single rate in the part I read.)

**M6 (MISLEADING, safety)** `_63-j-answer.qmd`, «زمان انسان». Now: «دکمه تخلیه آهنربا نیز کمکی نمی‌کند».
Problem: true for a bottle in flight; dangerous as a rule. ACR (emergency chapter): the magnet should be quenched when a person is pinned and cannot be freed safely, and "when in doubt". Corrected:

> دکمه تخلیه آهنربا هم جلوی پرتابی را که آغاز شده است نمی‌گیرد: میدان پس از فشردن آن ۲۳ ثانیه بعد به ۲۰ میلی‌تسلا می‌رسد (@sec-ch24). این جمله درباره بطری در راه است. اگر کسی میان جسم و آهنربا گیر کرده باشد، همان دکمه شاید تنها راه آزاد کردن او باشد؛ کارکنان آموزش‌دیده درباره آن تصمیم می‌گیرند (@sec-ch66).

**M7 (MISLEADING, danger missing)** `_63-i-barriers.qmd`, «درخت خطا، دوباره». Emergencies are where the barriers fail, and the chapter gives them three words. MHRA 4.4.2 and 4.4.3: the patient is taken out of the room, resuscitation equipment is not brought in; firefighters with steel only after the field is gone. Add:

> خطرناک‌ترین نمونه، اورژانس است. در ایست قلبی همه می‌خواهند با کپسول و تجهیزات به سوی بیمار بدوند. به همین علت راهنماها می‌گویند بیمار از اتاق بیرون آورده شود و احیا در جایی ادامه یابد که از پیش تعیین شده است. آتش‌نشان با تجهیزات فولادی هم تا میدان هست نباید وارد شود. رویه‌ها در @sec-ch66 می‌آید.

**M8 (MISLEADING)** `_63-l-bench.qmd`, table and «در پنج سانتی‌متری تقریباً چیزی نمانده است».
Problem: the table uses a **ball**, the very test that lesson b calls misleading, and the scene has a wrench. For a long tool ($N\approx0.02$) at the same places I get about 250, 11, 0.25 weights at 1, 2, 5 cm, against 20, 0.7, 0.01 for the ball. Corrected: add a column «میله باریک هم‌راستا»: 250, 11, 0.25, «کمتر از 0.01»; and the sentence:

> ولی این خطر دامنه کوتاهی دارد: در پنج سانتی‌متری، گوی کوچک تقریباً کشیده نمی‌شود و میله باریک با حدود یک‌چهارم وزنش. در دو سانتی‌متری همان میله بیش از ده برابر وزنش کشیده می‌شود.

(The rod is short here, so its ends lie in different fields; these are upper estimates.)

## UNCLEAR

**U1** `_63-f-nerve.qmd`, @tbl-ch63-stop: row 1 uses $r=0.34$ m, rows 2 and 3 use 0.363 m, and nothing says so. Add to the caption: «در ردیف نخست طول $r$ برابر ۰٫۳۴ متر (@sec-ch15) و در دو ردیف دیگر ۰٫۳۶۳ متر است.»

**U2** same file. Now: «$dB/dt$ به ۱۶۱ تسلا بر ثانیه، ۰٫۴۵ حد قلب، می‌رسد.» 161 is the root-sum-square of three maxima that lie at different places. The vector sum of the three coils, largest over the cylinder and all signs, is 0.634 m × 264 = **167 T/s, 0.46**. Corrected: «… حداکثر ۱۶۷ تسلا بر ثانیه، ۰٫۴۶ حد قلب، می‌شود.»

**U3** `_63-j-answer.qmd`, bold sentence. Now: «پشت در، مانعی نیست که از انسان سریع‌تر باشد.» It says that no barrier is faster than a human; meant is that no human is faster than the bottle. Also the ball needs 0.60 s and a slip at 2.2 m leaves 0.27 s, both longer than 0.21 s; «این جزئیات نتیجه را عوض نمی‌کند» is too strong for the comparison with the key press. Corrected: «**پشت در، هیچ انسانی از جسم پرتاب‌شده سریع‌تر نیست.** اگر بطری در ۲٫۲ متری بلغزد ۰٫۲۷ ثانیه می‌ماند. این از زمان فشردن یک دکمه بیشتر است، ولی برای دیدن، فهمیدن و کنار کشیدن یک نفر دیگر بس نیست.»

## WISH

1. `_63-g-sound.qmd`: after the +5 dB rule a reader may think the second protector is not worth it. ACR (March 2026) recommends plugs **and** muffs whenever possible, because muffs can slip. Add: «همین ۵ دسی‌بل تنها سود محافظ دوم نیست: اگر یکی جابه‌جا شود، دیگری می‌ماند. راهنمای آمریکا هر دو را، هر جا ممکن باشد، توصیه می‌کند [@acr2026mrsafety].»
2. @exm-ch63-noise: averaging over a quiet rest of the hour must not become a way below 85. Add: «آستانه ۸۵ برای تراز هنگام آزمایش است؛ دقیقه‌های آرام پس از آن، نیاز به محافظ را از میان نمی‌برد.»
3. `_63-i-barriers.qmd`, after the 0.9 mT line: «تا ویرایش پیشین استاندارد، این مرز ۰٫۵ میلی‌تسلا بود. این عدد هنوز در مقررات کار اروپا و بریتانیا برای ایمپلنت‌های فعال هست. مرز ۰٫۹ برای همه است: بیمار، کارکنان و رهگذر.» And in lesson d, workers: «همان نهاد میدان ایستا را برای سر و تنه کارکنان به ۲ تسلا، و در کار کنترل‌شده به ۸ تسلا، محدود می‌کند.» (MHRA A2.1.3, A2.2.1.)
4. `_63-h-implant.qmd`, active devices: the old chapter said that the device must be set back after the scan; the new one lost it. Add: «حالت ویژه [MRI]{.ltr} دستگاه فعال را متخصص آن پیش از آزمایش برقرار می‌کند و پس از آزمایش باید به حالت درمان برگردانده و وارسی شود.» (The check afterwards: MHRA 5.5.3; the setting back: from memory and the old text.)
5. `_63-h-implant.qmd`, low field: ACR 2026 now names heating within seconds also at 0.55 T. One clause supports the lesson.
6. `_63-d-motion.qmd`: «خطر کوئنچ برای آدم‌ها از گاز هلیوم است» → «خطر کوئنچ برای آدم‌ها از گاز سرد هلیوم است که جای اکسیژن را می‌گیرد، یخ‌زدگی می‌آورد و فشار اتاق را بالا می‌برد». And lesson k, pregnancy: ACR's condition includes «تا ۳ تسلا».

## References

Titles, authors, year and pages checked in Crossref or DataCite; the pages were opened.

| Key | Result |
|---|---|
| mhra2026mri | opens; all quotations found, except as in W3. Its Equation 2 has the misprint. The bib note names only a few sections; the chapter also uses 2.2 to 2.6, 3.3, 5.3, 5.5 and appendix 2 |
| klein2026cardiac, klein2022pig | right; both full texts are open |
| ward2015vestibular, ray2016pregnancy, woods2015reaction | right; the text stays within the abstracts, except M3. That the volunteers had a finger on the button and nothing else to do is plausible but not in the abstract |
| delfino2019 | right; add volume 46, number 12, pages 5562--5571 |
| weinreb2021 | right; the text says too little (M4) |
| winter2021implants, itis2025v5 | right |
| fda2026gadobutrol | right (label of July 2026) |
| ema2017gbca | right: opinion 20 July, decision 23 November 2017. The joint injection of gadopentetate also stayed; may be added |
| acr2026mrsafety | right: zones, 9 gauss, pregnancy, 43 % of infants, unconscious patients, final decision |
| astm_f2503_26, iso10974_2018 | catalogue pages agree. IEC 62570:2025 is the IEC version of an earlier F2503 (MHRA 1.5) |
| iec60601_2_33_preview, _ish2 | agree with the text |

**Constants, opened sources** (so «مقدارهای رایج، فرض» can become «داده»):

- Iron: 217.5 emu/g at 298.9 K, Behrendt and Hegland, *Saturation magnetization of polycrystalline iron*, NASA TM X-2542, 1972, `https://ntrs.nasa.gov/api/citations/19720015089/downloads/19720015089.pdf`. With 7874 kg/m³ (from memory) this is **2.15 T**. It is pure iron; alloyed bottle steel is a little lower, and 2.0 T changes 40 to 39 and 0.181 to 0.188 s.
- Titanium: measured Ti-6Al-4V implants average **194 ppm** (figure from the search result; the text of the page opened, its table is an image), linear up to 5 T: Smith and others, ISMRM 2016, abstract 4309, `https://cds.ismrm.org/protected/16MProceedings/PDFfiles/4309.html`. The 1.8e-4 for the pure metal is supported by this order; 194 gives 0.033 instead of 0.031.
- Aluminium: conductor grade 1350, at least 61 % IACS, that is **3.54e7 S/m**: Aluminum Association, table 16.3, `https://aluminum.org/sites/default/files/2022-12/Table_16.3.pdf`. A tray is usually an alloy with a lower value (from memory 2 to 3e7): write «آلومینیوم تقریباً خالص».
- Not found: an opened source for the initial slope 1000. It stays an assumption; the table above shows that it does not decide the answer.

## Kept from the old text

Dropped and not found elsewhere: the convolution model of nerve stimulation with a leaky membrane, by which scanners predict the output of a real pulse train. A search for its name finds only Ch 39 and the old Ch 58. One paragraph belongs in Ch 15 or 39, not here. The axis weights 1, 0.8, 0.7 are in Ch 15. The other corrections in the plan's table are right.

## Not checked

The texts of IEC, ISO and ASTM standards; the ICNIRP originals; the full texts of Ray, Woods, Ward, Delfino and Weinreb; the state of contrast agents at the EMA after 2017 beyond its referral page; figure sources in `.tex` against the data (pages seen as contact sheets only, sheets 0 and 1); the off-axis path of the bottle; the bone-conduction value of 40 dB (assumed in the text).
