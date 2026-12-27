# Chapter 21: review of the subject expert

**Counts:** WRONG 6, MISLEADING 7, UNCLEAR 4, WISH 5.

**Verdict.** The decision (NbTi) is right and stands under every plausible input I tried. The core calculations are right: fit, load line
0.672, 6.04 K, losses, joints, prices. The faults are mostly in how sources about the *other* conductors are used.

Recalculated by an own program (`_render/review-ch21-expert/calc.py`, nothing imported). All agree with the print unless listed below:
Ic 1514 A; load line 0.6717 at 744 A and 7.62 T; sharing 6.039 K; Tc(5.12 T) 7.12 K; Jc 2500: 0.708 and 1.64 K; 4.0 K bath: 1626 A;
2 K: 2636 A, 0.524; copper 4 to 1: 2724 A, 0.588, 6.50 K; example 1; example 3 (321, 1723 A/mm², 0.783); hysteresis 19.9 kJ; coupling
0.32 s; Stekly 1.25; joints; index fractions; Godeke strain (0.868 at +0.25 %, 12 T). Agreement with `handover.json` of Ch 22: complete.

## WRONG

**W1 (WRONG)** `_21-h-compare.qmd`, main-idea box («نوار سال ۲۰۱۸»), figure 21.10, caption of table five.
Now: «سیم NbTi با مس کم از نوار سال ۲۰۱۸ در میدان عمود عقب نمی‌ماند».
Problem: 2018 is the date of the *collection*, not of the tape. The tape curve belongs to SuperPower SP26, whose reference is
doi 10.1088/0953-2048/24/3/035001, a paper of volume 24, that is **2011**. The NbTi strand is of 2006, the MgB₂ of 2012, the Nb₃Sn of
2003/04. The text then quotes tapes of 2019 to 2025 with 1.4 to 2.9 times this current. So the main idea of the lesson rests on a tape
about 15 years old: not fair to tapes, and not needed for the argument.
How I know: sheet «References» and the chart data of the MagLab workbook itself.
A fair and stronger argument, calculated: give the best plotted tape (1360 A at 5 T, perpendicular, 4 mm) the same 4.25 mm² of copper as
our wire. The whole is then 4.49 mm² and Je = **303** A/mm², against **316** of our wire. The factor of ten disappears.
Corrected box: «مقایسه چگالی جریان دو رسانا فقط با میدان، دما، جهت میدان و مقدار مس یکسان معنا دارد. نوارهای امروز در ۵ تسلا و میدان عمود ۱٫۴ تا
حدود ۳ برابر سیم NbTi با مس کم جریان می‌برند؛ ولی اگر به نوار هم به اندازه سیم ما مس بیفزاییم، این برتری تقریباً از میان می‌رود.»
Add after the 2025 data: «اگر نواری با جریان بحرانی ۱۳۶۰ آمپر را با ۴٫۲۵ میلی‌متر مربع مس همراه کنیم، سطح مقطع کل ۴٫۴۹ میلی‌متر مربع و $J_e$ حدود
۳۰۰ آمپر بر میلی‌متر مربع می‌شود؛ تقریباً برابر سیم ما، ۳۱۶.»
Replace «نتیجه غافلگیرکننده است. در ۵ تسلا…» by: «در این مجموعه داده، نوار (اندازه‌گیری منتشرشده در ۲۰۱۱) و سیم نایوبیوم–تیتانیوم (۲۰۰۶) در ۵ تسلا و
میدان عمود هر دو ۱۱۹۰ آمپر بر میلی‌متر مربع می‌برند [@maglab2018je].» Caption: «داده‌های ۲۰۰۳ تا ۲۰۱۳، گردآوری ۲۰۱۸؛ منحنی نوار از ۲۰۱۱ است.»

**W2 (WRONG)** `_21-h-compare.qmd`: «برگه روی میز بهترین نوار بود»; same in the data table of `_21-z` («بهترین نوار اندازه‌گیری‌شده»).
Problem: 3400 A/cm is the Fujikura tape. On the same slide (11) SuperPower SCS4050-HM is higher everywhere it overlaps up to about 14 T:
about 3750 against 3100 A/cm at 6 T. It has no point at 5 T, so the program missed it; at 5 T it must be above 3750.
Corrected: «عدد برگه، ۳۴۰۰، به یکی از بهترین نوارهای این مجموعه تعلق دارد.» In the range: «دست‌کم ۱۷۰۰ تا ۳۴۰۰». Data table: «یکی از بهترین نوارهای اندازه‌گیری‌شده».
Also say «نوارهای ساخت ۲۰۱۹ تا ۲۰۲۵» where the text says «نوارهای تازه».

**W3 (WRONG)** `_21-h-compare.qmd`, two places: «بقیه نوار فولاد ویژه و مس است», «روی نواری فولادی».
Problem: the substrate of all the tapes used here is Hastelloy, a **nickel** alloy, not steel (every line of the legend in Senatore says so;
that it is Ni–Mo–Cr is from memory).
Corrected: «بقیه نوار آلیاژ محکمی از نیکل و لایه‌های مس و نقره است» and «روی نواری از آلیاژ نیکل».

**W4 (WRONG)** `_21-e-copper.qmd`, caption of figure 21.7: «بالاتر از ۶٫۸ کلوین گرما از خنک‌سازی بیشتر است.»
Problem: the figure itself shows a second crossing. I find 6.78 K and **7.86 K**; above 7.9 K cooling wins again. The caption contradicts its
picture, and the physics is lost: the wire does not heat without limit in this model, it settles in the normal state at 7.9 K and never returns.
Corrected caption: «گرمای تولیدشده در مس و کمترین خنک‌سازی هلیوم، برای سیم ۳ تسلا که همه سطحش در هلیوم باشد. میان ۶٫۸ و ۷٫۹ کلوین گرما از خنک‌سازی بیشتر است.»
Add after the definition of cryostability: «اگر سیم از ۶٫۸ کلوین بگذرد، در این مدل تا حدود ۷٫۹ کلوین گرم می‌شود. در آنجا گرما و خنک‌سازی برابرند، ولی سیم دیگر ابررسانا نیست و بازنمی‌گردد.»

**W5 (WRONG)** `_21-h-compare.qmd`, table of five, last row: MgB₂ «بله» under «اتصال ابررسانای جاافتاده در ۲۰۱۷».
Problem: Parizh 2017 has «Y» in the table, but its text says that MgB₂ joints «still require significant development to be acceptable for
commercial production». «جاافتاده» is not true. For Nb₃Sn the text says «routinely available» (NMR magnets).
Corrected: row «اتصال ابررسانا در ۲۰۱۷»; cells: NbTi «جاافتاده», Nb₃Sn «جاافتاده در آهنرباهای NMR», MgB₂ «ساخته شده، نه آماده تولید», Bi-2223 and REBCO «تکرارپذیر نبود».

**W6 (WRONG)** `_21-i-choice.qmd`: «گزارشی در سال ۲۰۲۵ گستره آن روز را ۱۵۰ تا ۲۰۰ دلار… نوشت، ولی شرط آن مقایسه ۱۲ تسلا بود».
Problem: the source gives 150 to 200 USD/kA m in a paragraph on raw material, **without field and temperature**. The 12 T belongs to another
comparison (its figure 3, in arbitrary units).
Corrected: «گزارشی در سال ۲۰۲۵ گستره قیمت آن روز را ۱۵۰ تا ۲۰۰ دلار بر کیلوآمپر متر نوشت، ولی میدان و دمای مرجع را کنار آن نیاورد [@bottura2025hts]. پس نمی‌توان
آن را مستقیم با ۸۰ دلار جدول مقایسه کرد؛ همین نشان می‌دهد چرا شرط باید همراه قیمت باشد.»

## MISLEADING

**M1 (MISLEADING)** `_21-g-index.qmd` «نتیجه با قاعده‌های منتشرشده می‌خواند» and `_21-z` «تا ۰٫۰۲ می‌خواند».
Problem: Parizh 2017 defines Ic at 1 µV/cm = 10⁻⁴ V/m; the chapter uses 10⁻⁵. With Parizh's own criterion the same formula gives 0.35, 0.59,
0.68 for n = 15, 30, 40 (published 0.40, 0.65, 0.70). The published numbers also belong to «a particular magnet configuration» of 1.5 T where
only a small part is at the peak field. The agreement to 0.02 is partly luck, so it is not a check.
Corrected (g): «قاعده‌های منتشرشده نزدیک همین مقدارها هستند: … این مقایسه فقط تقریبی است، چون آن مرور $I_c$ را با معیار ده برابر بزرگ‌تر، $10^{-4}$ ولت بر متر، تعریف می‌کند و
آهنربای دیگری را در نظر دارد. با آن معیار، رابطه ما برای نمای ۱۵، ۳۰ و ۴۰ به ترتیب ۳۵، ۵۹ و ۶۸ درصد می‌دهد.»
Corrected (z): «کسر مجاز جریان… با معیار این فصل تا ۰٫۰۲ و با معیار خود منبع تا ۰٫۰۶ با قاعده‌های منتشرشده اختلاف دارد.»

**M2 (MISLEADING)** `_21-i-choice.qmd`, the order: «نمای گذار دست‌کم ۴۰».
Problem: lesson g shows the opposite of a need. At I/Ic = 0.33 the wire fits into the voltage budget from **n = 12** on (criterion 10⁻⁵).
Parizh asks for more than 25 guaranteed over the whole length. 40 is a typical value, not a requirement, and it narrows the suppliers.
Corrected: «… با نمای گذار تضمین‌شده دست‌کم ۲۵ در همه طول؛ در $I/I_c=0.33$ نمای ۱۲ هم بودجه ولتاژ را رعایت می‌کند، ولی نمای بزرگ نشانه یکنواختی رشته‌ها است؛»
The order also lacks what the calculations of lesson e and Ch 24 rest on. Add: «- مس با [RRR]{.ltr} دست‌کم ۱۰۰؛» and «- عایق پیوسته با ضخامت معین (@sec-ch23).»

**M3 (MISLEADING)** `_21-h-compare.qmd` with the opening table: Nb₃Sn 1100 A/mm² at **5 T**, but «در ۱۲ تسلا هنوز بیش از ۱۷۰۰».
Problem: the reader sees a current that grows with the field. They are two wires: a bronze-route wire with copper 1:1 calculated from Godeke, and a
high-Jc internal-tin (RRP) wire measured at 12 T. The bronze wire would have about 330 at 12 T.
Corrected: «سیم پرجریان نوع شتاب‌دهنده در ۱۲ تسلا بیش از ۱۷۰۰ آمپر بر میلی‌متر مربع می‌برد [@maglab2018je]. برگه روی میز سیم دیگری است که با روش برنز ساخته می‌شود و در ۱۲ تسلا به
حدود ۳۳۰ می‌رسد؛ «Nb₃Sn» نام یک ماده است، نه یک سیم.»
Consequence to state in the choice: a better Nb₃Sn wire would raise 1100, but does not change the decision.

**M4 (MISLEADING)** `_21-m-examples.qmd`, example 3: a reader concludes that a human 9.4 T magnet cannot run at 4.2 K with NbTi.
Problem: one was designed that way: Wang et al. 2012, 9.4 T, warm bore 800 mm, NbTi wire-in-channel, **4.2 K**, 134 MJ
(doi 10.1109/TASC.2011.2175888; I read the abstract page only). «کافی نیست» follows from the assumed 300 A/mm² and 70 %.
Add: «این نتیجه به فرض ۳۰۰ آمپر بر میلی‌متر مربع و ۷۰ درصد وابسته است. آهنربای انسانی ۹٫۴ تسلایی با نایوبیوم–تیتانیوم در ۴٫۲ کلوین نیز طراحی شده است؛ چنین طرحی جریان کمتری از هر میلی‌متر مربع
ابررسانا می‌گذراند و سیم بیشتری می‌خواهد.»

**M5 (MISLEADING)** `_21-f-losses.qmd`: «به همین دلیل نمی‌توان جریان آهنربا را به‌دلخواه سریع تغییر داد».
Problem: a second cause of the same rank is left out. In one minute the charge needs L·I/t = 88.45·500/60 = **740 V** (one hour: 12 V).
Corrected: «این یکی از دو دلیلی است که جریان آهنربا را نمی‌توان به‌دلخواه سریع تغییر داد. دلیل دیگر ولتاژ $L\,dI/dt$ است: برای شارژ یک‌ساعته ۱۲ ولت و برای شارژ یک‌دقیقه‌ای ۷۴۰ ولت لازم است.»

**M6 (MISLEADING)** `_21-h-compare.qmd`: «استثناها این‌ها هستند». The list is not complete (the facts file itself has a 0.7 T REBCO brain scanner, 2026).
Corrected: «چند نمونه شناخته‌شده از رساناهای دیگر این‌هاست». «با منبع دائم» for the 0.5 T machine is in Manso Jimeno 2022, not in the FDA file:
place that citation at that phrase.

**M7 (MISLEADING)** `_21-d-jump.qmd` and figure 21.6: «رشته ۶۰ میکرومتری فقط پایین‌تر از حدود ۱٫۵ تسلا از این حد بزرگ‌تر است».
Problem: the limit is that of a **slab in a parallel field**. For a round filament with the field across it I calculated the released heat numerically:
0.035 instead of 1/12 = 0.083 in μ₀Jc²d²ΔT/(Tc−T). The limit is about **1.5 times** larger (76 µm at 1 T, 136 µm at 3 T), so 60 µm is
already inside it at 1 T. The text calls the limit cautious but not by how much, and presents the crossing as a property of our wire.
Add after «شرطی کافی است، نه لازم»: «افزون بر این، رابطه برای ورقه است. برای رشته گرد در میدان عمود، محاسبه عددی حدی حدود ۱٫۵ برابر بزرگ‌تر می‌دهد؛ با آن، رشته ۶۰ میکرومتری در ۱ تسلا هم زیر حد است.»
Caption: «حد ضخامت برای ورقه…».

## UNCLEAR

**U1 (UNCLEAR)** `_21-a-zero.qmd`: the resistivity 0.155 nΩ·m is that of copper **without field**; lesson e uses 0.34 at 5 T for the same copper.
Corrected: «مقاومت ویژه این مس بدون میدان فقط ۰٫۱۵۵ نانواهم متر است و در میدان بزرگ‌تر می‌شود. حتی با همین مقدار…».

**U2 (UNCLEAR)** `_21-e-copper.qmd`: only wire motion is named as source of sudden heat, while the next lines say that clinical coils are fixed in resin. The same
source (section 6.1.1) names cracking of the resin. Add to point 1: «ترک خوردن خود رزین نیز می‌تواند همین اندازه گرما آزاد کند؛ به همین دلیل به رزین پرکننده یا الیاف می‌افزایند [@bottura2014stability].»

**U3 (UNCLEAR)** `_21-f-losses.qmd`: 0.2 % of the stored energy sounds harmless, but it is 58 mJ per cm³ of wire, about **13 times** the 4.3 mJ/cm³ that take the wire to 6.04 K.
Add: «این گرما، اگر در سیم می‌ماند، ۱۳ برابر گرمایی بود که سیم را به دمای اشتراک جریان می‌رساند. پس هلیوم باید آن را در طول شارژ پیوسته بیرون ببرد.» Useful for Ch 25.

**U4 (UNCLEAR)** table of five: Tc of Bi-2223 «>77» beside exact values. It is about 110 K (from memory; needs a source).

## WISH: missing for MRI wires

**S1. Monolith, wire-in-channel, insulation, cable.** Not in 21 or 22, and «insulation» in 22 only as a thickness. Ch 23 and 24 need the terms. Source: Parizh 2017, sections 4.5 and 5;
Boulant 2023 for the cable. New short part at the end of lesson e:
«##### مس را چگونه به سیم می‌افزایند؟ {.unnumbered}
دو روش رایج است. در روش نخست رشته‌ها از ابتدا در مس فراوان کشیده می‌شوند. در روش دوم، **سیم در کانال** ([wire-in-channel]{.ltr})، سیمی با مس کم را در شیار یک نوار مسی لحیم می‌کنند. سیم بیشتر آهنرباها عایق نیز دارد: لاکی به ضخامت حدود
۴۰ میکرومتر، یا برای سیم در کانال، بافه‌ای حدود ۱۵۰ میکرومتر [@parizh2017conductors]. عایق دورها را از نظر الکتریکی جدا می‌کند، ولی راه گرما را هم می‌بندد. آهنربای ۱۱٫۷ تسلا به جای تک‌سیم، رسانایی چندرشته‌سیمی دارد: القاوری و ولتاژ کوئنچ کمتر می‌شود، ولی
اتصال ابررسانای همه رشته‌سیم‌ها دشوار است؛ به همین دلیل آن آهنربا با منبع دائم کار می‌کند [@boulant2023commissioning].»
(«لحیم» is from memory; Parizh says «embedded in a copper channel».)

**S2. Coils without insulation.** Dropped from the old text, although the REBCO brain magnet cited here is of this family. One sentence in «کوئنچ در دمای بالاتر»: «در برخی سیم‌پیچ‌های نوار، دورها را بدون عایق می‌پیچند تا جریان بتواند ناحیه گرم را
دور بزند. این روش برای انرژی کمتر از ۱ مگاژول موفق بوده است، ولی شارژ را کند می‌کند [@parizh2017conductors].»

**S3. HTS joints, box «مرز دانش».** The only source is of 2017. Persistent 400 MHz (9.39 T) NMR magnets with REBCO and with Bi-2223 joints have since been reported by the Japanese group (search summary: drift
0.03 to 0.4 ppb/h, joint below 10⁻¹² Ω). I could not open the paper (NIMS repository did not answer). Coordinator: open it, then add one sentence; «در آزمایشگاه» stays true.

**S4. Ratio 1 : 5 : 47.** Correct from the source (1.7, 8, 80 $/kA m at 6 T, 4.2 K, 2021 costs). It is a fusion study and gives no field direction for the tape. With 150 to 200 $ the last number would be 90 to 120. Say once «دست‌کم حدود ۵۰ برابر»
in the summary, instead of the precise «یک‌چهل‌وهفتم». The decision does not change.

**S5. Tc and strain.** Fine as they are; «کرنش کششی ۰٫۲۵ درصد» should add «در یک سیم با روش برنز» (Godeke Table 1 is one wire).

## Assumptions that decide the answer

- Jc 3000 A/mm² (5 T, 4.2 K): 2750 gives 0.688 and 1.75 K (passes), 2500 gives 0.708 and 1.64 K (fails 70 %). The chapter says so. Good.
- Film boiling 600 W/m²K: the source gives 400 to 600; with 400, α = 1.9. The conclusion holds.
- Zone length and energy: factor 2 stated. Good. `wire_smallest_zone_energy` must carry this warning into Ch 24.
- Transport current neglected in hysteresis: at most +11 % at the end of the ramp; all wire at peak field overestimates by more. Good.
- «Changes near 12 T» is right (fit: Bc2 = 13.5 T at 1.9 K; magnets to 11.7 T).

## Do later chapters find what they need?

22: yes (fit, margins, all agree). 23: joints yes; insulation, wire-in-channel, cable no (S1). 24: sharing, zone, copper at 5 T yes; the word RRR appears only in the data table.
25: ramp heat yes, with U3. 28: fit as program yes.

## Sources opened

Full text: Parizh 2017, Bottura 2014, Gömöry 2014, Chislett-McDonald 2022, Bottura 2025, Boulant 2023, Parkinson 2024, Manso Jimeno 2022, Patel 2019, NASA SP-240 (niobium–zirconium solenoid, «greater than 100 000 years»: correct), MagLab workbook, Senatore slides 11 and 12.
Page or abstract: Salunin 1996, Chen 2017, Radboud 2026, FDA K190524. Flükiger and Godeke: searched, not read in full.

## Not checked

SuperPower slides 2025 (the conference site refuses automated access): 100 nΩ·cm², 300 m, copper 20 µm. Bottura 2000 itself (constants taken from the facts file). Boulant 2024 (Iseult images). The sensitivity of the tape to field direction in the
end coils beyond 5.0 T axial and 1.0 T radial. Language and print: only pages 7 to 30 were looked at, many at small size.
