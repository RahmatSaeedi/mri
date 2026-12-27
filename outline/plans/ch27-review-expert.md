# Chapter 27, review by the subject expert (shimming, field monitoring)

**Counts: WRONG 3, MISLEADING 9, UNCLEAR 6, WISH 5.**
The main answer (3400 to 660 ppm; 490 to 900) stands: my own model gives 480 / 640 / 850. What does not stand is the row "noise 1000 ppm: 5 %",
the ranking of the reference probe, and the 3 T capacity table when it is applied to the magnet of this book.

Method: own programs in `_render/review-ch27-expert/`: `own.py`, `more.py`, `last.py` (bench magnet: direct sum over 3126 displaced dipoles, no
linearization, own choice program; only the ring table and the maps of Ch 26 are taken over), `small2.py` (forces, iron, published map), `iron.py`, `iron2.py`
(3 T: coils of Ch 22 by elliptic integrals, linear program for the iron). Sources: downloads in `_render/review-ch27-expert/dl/`. `own.py` leaves out the
answer of the main cubes to building errors and to shims.

## 1. Recalculated

| Quantity | Chapter | My route |
|---|---|---|
| Before shimming, median | 3400 (40) | 3300 (16) |
| After, 5 % / median / 95 % | 490 / 660 / 900 | 480 / 640 / 850, worst 960 (60 magnets) |
| Filled pockets, mass | 190, 0.6 kg | 180, 0.5 kg |
| Trays at 0.30 m | 800 ppm, 0.9 kg | 750 ppm, 0.8 kg |
| Loose cubes, all turned 0.95° | 18,400 to 940 | 18,150 to 990 (worst of 12: 1340) |
| Loose cubes, each turned a random part of 0.95° | not calculated | 9800 to 700 (worst 1150) |
| All errors doubled | 100 % reach 1600 | 95 % (60 magnets), worst 1730 (M3) |
| Noise 1000 ppm, beta 30 | 2240, 5 % | 2300, 0 % (W1) |
| 1 K drift, points in spiral order | 1510, 95 % | 1440, 100 % (M1) |
| Force on a 12 mm cube; stray field at the trays | 0.8 N, up to 9 mT | 0.75 N, 9.6 mT |
| Two cubes by hand | 2664 ppm | 2663 ppm |
| `field_map_shimmed.csv` | 590 ppm | 588 (400 points), 574 (5000 points); mean 50.015 mT |

Also right: eq. 27.3 and both signs, (N+1)^2, eq. 27.6 (0.89, 0.005, ratio 190), 10 g of iron (−0.91 and −8.4 ppm, 54.7°), the T^1.5 arithmetic, 486 µT/m², the shift
of the Z2 coil, 81 Hz, the table of echo spacings (2.30 ms), 1.14 Hz/s and 1.2 s, all three worked examples and exercises 1 to 7, 9 and 10. The sphere of the map is the imaging sphere
(20 cm). Laplace is used for the component along B0, which is right for both magnets.

Honestly small, no change needed: answer of the main cubes to the shims (0.2 %), demagnetization of the shims (they stand in under 10 mT), different temperature of the shims
(they correct about 3000 ppm, so 1 K gives about 4 ppm), transverse field components (second order, about 5 ppm).

## 2. WRONG

**W1 (WRONG)** `_27-j-answer.qmd`, tbl-ch27-alone, row «نوفه پراب ۱۰۰۰ ppm: 2240, 5», and the paragraph after it; the same claim in the summary.
Problem: the row keeps beta = 30, the weight for a 20 ppm probe. Lesson e has just taught that beta must follow the noise and how held-out points choose it.
So the row shows a wrong weight, not only a bad probe. The text changes beta only when it also takes 1000 points and gives the credit to the points.
How I know: same 200 points, 16 magnets: beta 30: 2300 ppm, 0 %; beta 100: 1740, 38 %; beta 200: 1550, 62 %; beta 300: 1460, 69 %; beta chosen by held-out points: **1460 ppm, 69 %**.
With 1000 points and chosen beta: 1130 ppm, 94 %. A probe of 200 ppm costs only about 100 ppm. Corrected: run all noise rows with beta chosen by held-out points. My values, to be replaced by the
chapter's own run: row «نوفه پراب ۱۰۰۰ ppm، با $\beta$ مناسب آن | 1460 | 70». Text:
«نقشه مهم‌تر از مکعب‌هاست. تا نوفه ۲۰۰ ppm نتیجه فقط حدود ۱۰۰ ppm بدتر می‌شود. با نوفه ۱۰۰۰ ppm باید $\beta$ را بزرگ‌تر گرفت (درس @sec-ch27-e-program). آن وقت میانه حدود ۱۵۰۰ ppm است و نزدیک یک‌سوم آهنرباها به حد نمی‌رسند. اگر $\beta$ همان ۳۰ بماند، برنامه نوفه را اصلاح می‌کند و تقریباً هیچ آهنربایی به حد نمی‌رسد.»

**W2 (WRONG)** `_27-f-iron.qmd`, «ظرفیت سینی‌ها» and the last sentences of it: «۰٫۲ میلی‌متر خطای جای سیم‌پیچ‌ها حدود ۳۵۰ ppm می‌سازد و این نزدیک مرز ظرفیت است»، «عددهای جدول به گنجایش فرضی ما وابسته‌اند، ولی نتیجه کلی نه».
Problem: the lesson asks about a coil 2 mm out of place in the magnet of Ch 22/23, but answers with random harmonics that have the same weight in all directions. A displaced
coil makes mostly orders 1 and 2, which iron does well. How I know (real field of the coils, same trays, 100 g):

| Error in the magnet of Ch 22 | Before | Best, 100 g | 200 g | 300 g | 100 g, order 1 removed by other means |
|---|---|---|---|---|---|
| end coil 0.5 mm | 407 | 7 | 6 | 5 | 7 |
| end coil 1 mm | 807 | 28 | 6 | 5 | 7 |
| end coil 2 mm | 1608 | **620** | 49 | 6 | **9** |
| all coils 0.2 mm, axial and radius, 6 magnets | 200 to 530 | 7 to 8 | | | |
| the same and 0.2 mm sideways, 8 magnets | 290 to 1000 | 8 to 11, one 110 | | | |

So "no" for 2 mm is right only for 100 g pockets, and 350 ppm is well inside the capacity. This also agrees better with Ch 23 (several hundred ppm is normal; Iseult with 30 kg).
The table of random fields may stay as a second case (error spread over all shapes). Corrected:
«برای خطای ۲ میلی‌متری سیم‌پیچ انتهایی، با سینی‌های ۱۰۰ گرمی حدود ۶۰۰ ppm می‌ماند؛ پاسخ منفی است. بخش بزرگ این خطا از مرتبه ۱ است. اگر مرتبه ۱ را سیم‌پیچ شیم ابررسانا حذف کند، یا هر حفره ۳۰۰ گرم جا داشته باشد، همان خطا به حد ۱۰ ppm می‌رسد. پس ظرفیت به گنجایش حفره‌ها و به شکل خطا بستگی دارد. خطای ۰٫۲ میلی‌متری همه سیم‌پیچ‌ها، با میانه حدود ۳۵۰ ppm، معمولاً در ظرفیت این سینی‌ها جا می‌شود.»

**W3 (WRONG)** `_27-z-closing.qmd`, tbl-ch27-data, row «خطاهای ساخت آهنربا: ۰٫۵ درصد، ۰٫۲ درجه، ۰٫۱ میلی‌متر و چرخش منظم ۰٫۱ درجه».
Problem: the largest error is missing. The program (and tbl-ch26-random) also moves every ring by 0.2 mm in three directions; alone this gives 1490 and 1620 ppm, the other random errors 620 to 810.
Corrected: «۰٫۵ درصد، ۰٫۲ درجه در دو راستا، ۰٫۱ میلی‌متر برای هر مکعب، ۰٫۲ میلی‌متر برای هر حلقه در سه راستا، و چرخش منظم ۰٫۱ درجه»

## 3. MISLEADING

**M1** `_27-j-answer.qmd`: «یک درجه رانش بدون پراب مرجع: 1510» and «پس از پراب، پراب مرجع مهم‌ترین چیز است»؛ summary: «همه ذخیره را مصرف می‌کند».
Problem: 1510 follows from the reading order. The points run along the bore from one end to the other, so the drift looks like a gradient along x. How I know: same drift, points read in random order: 1060 ppm;
spiral order, first point read again at the end and a straight line subtracted: **660 ppm**, no loss at all (this works because the simulated drift is a straight line in time). Lesson c (self-test 2) already has this remedy.
Corrected: «یک درجه رانش که اصلاح نشود میانه را به حدود ۱۵۰۰ ppm می‌رساند، چون نقطه‌ها از یک سر تونل تا سر دیگر خوانده می‌شوند و رانش مانند گرادیان دیده می‌شود. چاره فقط پراب مرجع نیست: خواندن دوباره نقطه اول، رانش یکنواخت را آشکار می‌کند و خواندن نقطه‌ها به ترتیب تصادفی اثر آن را کم می‌کند. پراب مرجع رانش نایکنواخت را هم اصلاح می‌کند.»

**M2** `_27-c-probe.qmd`: «نوفه آن در ۵۰ میلی‌تسلا حدود ۱۰۰۰ ppm بود» and the row «نوفه پراب هال در ۵۰ میلی‌تسلا» in tbl-ch27-data; exercise 8; self-test 2 of lesson j.
Problem: Kulikov writes "**quantization** noise of the Hall-effect magnetometer **used**" (Model 460): the last digit of one instrument, not a property of Hall probes. A search result for the maker's page of its F71 gives
about ±3.5 µT per axis, near 70 ppm at 50 mT (page itself not opened; that noise is given at zero field). Galve mapped with a Hall instrument and 1000 averages per point. Rounding is also not Gaussian noise: a step of 1000 ppm has a standard deviation of about 290 ppm.
Corrected: «در آن آزمایش، گام خوانش دستگاه هال در ۵۰ میلی‌تسلا حدود ۱۰۰۰ ppm بود. این ویژگی همان دستگاه است، نه همه پراب‌های هال؛ دستگاه‌های دقیق‌تر هم هست.» Table: «گام خوانش یک دستگاه هال در ۵۰ میلی‌تسلا».

**M3** `_27-j-answer.qmd`, summary, exercise 11: «حد شروع مطمئن در این طرح حدود ۷۰۰۰ ppm است».
Problem: 20 of 20 successes prove only that at least about 86 % succeed (95 % confidence). My 60 magnets with doubled errors (median 6400 ppm): 95 % reach 1600, worst 1730. And the model holds only errors of one kind:
**one** main cube put in reversed raises the median from 3300 to 4000 ppm before shimming; after it 88 % of 16 magnets reach the limit, worst 3040; with three reversed cubes 44 %. So a map far under 7000 can already hide a fault that shims do not repair.
Corrected: «تا حدود ۶۵۰۰ ppm تقریباً همه آهنرباهای شبیه‌سازی‌شده به حد می‌رسند. این مرز فقط برای خطاهای تصادفی همین مدل است. حتی یک مکعب وارونه، با انحراف آغازین حدود ۴۰۰۰ ppm، می‌تواند پس از شیم بیش از ۱۶۰۰ ppm باقی بگذارد. پس باقی‌مانده بزرگ در یک گوشه کره نشانه قطعه معیوب است، هر قدر هم انحراف کل کم باشد.» Drop the word «مطمئن» everywhere.

**M4** Opening and `_27-j`: «۳۶۰۰ پیش‌بینی کرد و ۵۱۰۰ اندازه گرفت» [@galve2024elliptical].
Problem: true, but it is the better of two published cases. That set had **no reversed magnets** and stood **inside** the central rings. Their set with reversed magnets, the kind Zohreh plans, was predicted at **2200 and measured at 6900 ppm**. The authors suspect coercivity effects in pairs of
opposite sign. Outside the array the shims stand in under 10 mT, so that cause should be weak here, but the reader must be told. Add in lesson j:
«همان گروه مجموعه دیگری هم ساخت که مکعب وارونه نیز داشت: پیش‌بینی ۲۲۰۰ و اندازه‌گیری ۶۹۰۰ ppm. شیم‌های آن‌ها درون حلقه‌های اصلی بود و نویسندگان به اثر میدان وارونه بر آهنربا گمان می‌برند. سینی‌های ما در میدان کمتر از ۱۰ میلی‌تسلا هستند، ولی ما هم مکعب وارونه داریم و این را فقط آزمایش نشان می‌دهد.»

**M5** `_27-j`: «آهنربای کوچک‌تری با انحراف پیش‌بینی‌شده ۵۶۰ ppm، در برشی ۴ سانتی‌متری ۶۸۲ ppm داد» [@wenzel2021shim].
Problem: this is the favourable case. For the **sphere** of 4 cm the same paper predicts 2500 to 2600 and measures 3760 to 3930 ppm (its text and table disagree on which method gave which value). Our question is a sphere. Corrected:
«آهنربای کوچک‌تری در یک برش ۴ سانتی‌متری به ۶۸۲ ppm رسید (پیش‌بینی ۵۶۰)، ولی در کره ۴ سانتی‌متری به حدود ۳۸۰۰ (پیش‌بینی حدود ۲۵۰۰).»

**M6** `_27-f-iron.qmd`, «آهن گرم می‌شود»: «۱۰ درجه … ۱۶ هرتز … یک پیکسل»، then [@hui2021drift].
Problem: the reader takes 16 Hz as what was measured. The abstract gives a median of 0.83 Hz in the first 5 minutes after the heavy scan, 3.15 Hz for the 30-minute run and 0.43 Hz per minute; only extreme scanners drift much more. The 10 K is an assumption and is not
marked. Corrected: «اگر آهن ۱۰ درجه گرم شود (فرض ما)، رانش حدود ۱۶ هرتز است. در ۹۵ دستگاه ۳ تسلا، میانه رانش در ۳۰ دقیقه پس از اسکن سنگین فقط حدود ۳ هرتز بود، ولی در چند دستگاه بسیار بیشتر [@hui2021drift].» Also say the direction: warm iron takes away less field, so the frequency **rises**.

**M7** `_27-f-iron.qmd` and derivation 4: «حدود ۹۵ قسمت در میلیون»؛ «رقم دوم آن مطمئن نیست».
Problem: the pure T^1.5 law underestimates the slope at room temperature. The usual shape function for iron (Kuz'min, constants from memory) gives about 115 per million per kelvin, 20 % more. Corrected: «حدود ۱۰۰ قسمت در میلیون بر درجه (برآورد ما ۹۵؛ مقدار واقعی احتمالاً ۱۰ تا ۲۰ درصد بیشتر است)». Handover note: "estimate, probably 10 to 20 % too small".

**M8** `_27-k-slices.qmd`: «۳۰ تا ۵۰ درصد کمتر از شیم مرتبه ۲» [@stockmann2016array]; «برش به برش ۳۳ درصد بهتر شد» [@boer2022multicoil].
Problem: both compare slice by slice with **one global** second-order setting, so part of the gain is the slicing, not the loops. Boer: the eight loops (28 Hz) equal dynamic third order (27 Hz); with one setting for the whole brain the gain is 12 %. Stockmann also
paid with signal: SNR −5 % in the centre, −12 % over the slice, −23 % at the edge, and heat sinks up to 70 °C. Corrected: «… در پنج برش از دو داوطلب ۳۰ تا ۵۰ درصد کمتر از یک تنظیم مرتبه ۲ برای کل مغز کرد. بخشی از این سود از خود شیم‌بندی برش به برش است. بهای آن افت نسبت سیگنال به نوفه بود: ۵ درصد در مرکز و ۲۳ درصد در لبه سر [@stockmann2016array]. آرایه‌ای با هشت حلقه در ۷ تسلا، برش به برش، ۳۳ درصد بهتر از تنظیم سراسری مرتبه ۲ و هم‌اندازه شیم پویای مرتبه ۳ بود [@boer2022multicoil].»

**M9** 3 T part: **superconducting shim coils are missing**. The old chapter had them (`_first_draft`, line 408); the inventory of the plan does not list them, so they were dropped without a decision. The lesson now reads as if iron and room-temperature coils were all there is, and W2 shows why they matter:
order 1 of a coil 2 mm out of place is about 840 ppm at the edge of the sphere, that is 11 mT/m, far too much for a constant current in the gradient coil. Source opened: US 6181137 (superconducting correction coils, 10 or more currents, chosen together with iron in 12 drawers with 300 places; "several hundred ppm" to 10 ppm in 45 to 50 cm). It is a patent, not a survey: do not
write "most magnets". Add at the end of «ظرفیت سینی‌ها»: «ابزار سومی هم هست: **سیم‌پیچ شیم ابررسانا**. این سیم‌پیچ درون کرایوستات است، هنگام نصب یک بار تنظیم می‌شود و سپس مانند آهنربای اصلی بدون منبع تغذیه می‌ماند. مرتبه‌های پایین و بزرگ را آن اصلاح می‌کند و باقی‌مانده را آهن. در یک اختراع ثبت‌شده، جریان ده سیم‌پیچ یا بیشتر و جای آهن در ۳۰۰ حفره با هم حساب می‌شود.»

## 4. UNCLEAR

**U1** `_27-e-program.qmd`, trays: the direction of the shim cubes is never given. «یکی از دو جهت»: which? In lesson d the cube points along B0; in the program every pocket follows the Halbach rule (angle 2φ). Without this nobody can rebuild A_ij. Add: «جهت قطعه در هر سینی همان قاعده آهنربای اصلی را دارد: اگر سینی در زاویه $\varphi$ از $B_0$ باشد، گشتاور آن در زاویه $2\varphi$ است، یا درست وارونه آن.» Draw one arrow per tray in `ch27-trays`.

**U2** `_27-d-hand.qmd`: «نیرویی تا ۰٫۸ نیوتون … یک پیچ کوچک آن را نگه می‌دارد». This is the force of the main array alone, on one 12 mm cube. A neighbouring pocket with the same cube (36 mm) adds 0.6 N. For stacks of three, which the list allows: 2.3 N from the array and 5.5 N from an equal neighbour. A line about a
"small screw" can be read as a promise. Corrected: «… نیرویی تا ۰٫۸ نیوتون می‌گیرد و مکعب حفره همسایه تا ۰٫۶ نیوتون دیگر. برای سه مکعب روی هم، این دو عدد حدود ۲٫۳ و ۵٫۵ نیوتون می‌شوند. پس هر حفره باید بسته شود و نگه‌دارنده برای بزرگ‌ترین حالت آزموده شود.»

**U3** `_27-i-monitor.qmd`: probe noise «۲ نانوتسلا» without a measuring time, and nothing on bandwidth. The field error falls with T^1.5: from the numbers in Barmet 2010 (SNR·√BW = 5.4e4 √Hz) I get 0.4 nT in 10 ms but 11 nT in 1 ms. A probe also goes silent (100 ms) and must be excited again. The old chapter had this trade and a budget of the
loop delay; the coverage file claims "loop delay" for this lesson, but it is not in the text. Add: «عدد ۲ نانوتسلا برای خوانش چند میلی‌ثانیه‌ای است. خوانش کوتاه‌تر بسیار پرنوفه‌تر است: با یک‌دهم زمان، خطای میدان حدود ۳۰ برابر می‌شود. سیگنال پراب پس از حدود ۱۰۰ میلی‌ثانیه از بین می‌رود و باید دوباره برانگیخته شود. اگر میدان را در همان لحظه اصلاح کنیم، تأخیر اندازه‌گیری و محاسبه باید از زمان تغییر، مثلاً یک تنفس، بسیار کوتاه‌تر باشد.»

**U4** `_27-g-coils.qmd`, tbl-ch27-clare: the source prints absolute values of mean ± 2 SD, for heads only, with the field of the magnet subtracted, and its largest term, Z4 (25.6 µT), is left out. One sentence is enough. «بیشتر دستگاه‌های بالینی فقط مرتبه ۱ و ۲ دارند» rests on an abstract of 2005: cite [@boer2022multicoil], which says the same for 3 T in 2022.

**U5** `_27-c-probe.qmd`: the temperature correction in Kulikov used a **thermometer** on the magnet, not a fixed field probe, and the map had 16,324 points in 8.2 hours. Say it: «آن گروه به جای پراب مرجع، دمای آهنربا را اندازه گرفت». The assumed 20 ppm has support in the same paper: a repeated map with the same resonance probe agreed within 100 ppm. Use it in the data table.

**U6** `_27-f-iron.qmd`: «در هر دو میدان اشباع است» holds for thin sheets lying along B0. A piece across the field needs up to 2.15 T to saturate, so at 1.5 T it would not be saturated. Add: «این برای ورقی درست است که در راستای $B_0$ خوابیده باشد.»

## 5. WISH

**H1** Publish for Ch 28, 29, 45, 55, 59: mean field after shimming (50.015 mT, against 49.98 of the design), RMS of the shimmed map (91 ppm on the surface; 42 ppm over the inner grid, about 90 Hz: Ch 55 needs this for its line width), the three gradients left after shimming, and the outer diameter with trays (at least 0.54 m against 0.48 m in Ch 26; Ch 54 needs it).
**H2** `field_map_shimmed.csv` is sound: 915 points, axes as in Ch 26, inside and surface agree. Ch 45 must know that it holds B0 only, no gradient errors.
**H3** Add a row «یک مکعب اصلی وارونه» to tbl-ch27-alone (M3): it teaches more than the row «جای پراب ۱ میلی‌متر».
**H4** Safety: cubes of 6 mm are in the drawer. Swallowed small magnets can kill a child: Ch 26, lesson g, says so with a source (`supermagnete2026safety`). Repeat it here. Add «مکعب‌های ۶ میلی‌متری را کودک می‌تواند ببلعد؛ جعبه باید قفل شود.»
**H5** Clinical makers specify the volume RMS (V-RMS). One sentence with the reference to @sec-ch20-c-ppm in lesson f, since 10 ppm there is peak to peak.

## 6. What depends on Chapter 26 (state of 24 Dec, `handover.json` 09:55)

All values agree with the present Ch 26. If its round two changes again, these must follow: 3300/3310 (opening, lessons a, d, j, summary); the six values of tbl-ch27-six and everything calculated from them (−0.85, −0.32, −0.91, 432, 2664, exercise 4); the list 357, 107, −292, 136, 874, −108, 662, −5 and the gradients
0.18 / 0.05 / 0.15; 2900 and 1400 after orders 1 and 2; 8900 and 3971; 287 ppm; 2500 to 4300 for the other permeabilities; radii 23 and 24 cm; 2555 Hz/K and 4470 s (1.14 Hz/s, 1.2 s); 570 ppm for the warm top (790, 1020); 18,000 for loose cubes.

**The claim of Ch 26 that the shims suffice for 18,000 ppm:** true in simulation (theirs 940, mine 990, all under 1600), also when the cubes turn unequally (700). Built magnets that started at 31,700 and 34,100 ppm ended at 1810 and 1600. Both chapters should say «در شبیه‌سازی». `outline/story.md` still has 270 and 2800 ppm (coordinator).

## 7. Sources

Opened in full: Kulikov, Galve, Clare, Barmet, Juchem, Stockmann 2016, Boer, O'Reilly. Searched only for the numbers in question: these eight texts, Povolni. Read through a page summary: Wenzel, Skope (clip-on, NeuroCam), Metrolab, US 6181137. Abstract only: Hui, Vannesjo, Stockmann 2018.
The numbers taken from them are right except for the points above. Juchem 113 / 43 / 30 / 25 Hz and 29 W: right (their calculated value for the loops is 23 Hz).

## 8. Not checked

Behrendt (scan not opened), D'Astous, Skope NYOX, the temperature rise under 5 °C in Juchem. My search also found no cleared clinical product with shared receive and shim loops; it was one search. Not recalculated: tbl-ch27-probes, the model head (27 to 10 Hz), unwrapping, the power of the Z2 coil, figure `ch27-weight`, the least-iron values (128 ppm). The print was seen only on the contact sheets, not page by page.
The shape function of iron is from memory. In W2 a tilt of the coils is not included, and the masses for "best result" are not the least masses.
