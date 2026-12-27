# Chapter 20: review of the subject expert (2026-12-24)

**Counts: WRONG 5, MISLEADING 8, UNCLEAR 5, WISH 4.** The central experiment is right: my own program gives the same
percentages within about 1 point. Every printed number was reproduced except those named below.
Own programs: `_render/review-ch20-expert/` (`lpmag.py`, `run_lp.py`, `run_qp.py`, `run2.py`, `magnet.py`, `small.py`).
Files are in `chapters/20/` unless a path is given.

## WRONG

**W1 (WRONG)** `_20-e-drift.qmd:39` (caption), `diagrams/ch20-drift.tex` (point at 30 min, 3.15 Hz).
Now: «میانه تغییر اندازه‌گیری‌شده در ۳۰ دقیقه ۳٫۲ هرتز بود».
Problem: 3.15 Hz is not the change after 30 min. How I know: Hui 2021, methods: "The median drift is the median across the
95 datasets, of the **mean offset throughout each measurement**". A straight drift that has a mean offset of 3.2 Hz ends
at 6.4 Hz, which is the blue line itself. The figure says that a typical scanner drifts half of the limit; like for like,
the median scanner is at about our 0.1 ppm/h. Also 0.43 Hz/min is the average rate over the first 5 min 20 s after the
functional run only (the authors refused a rate for 30 min, "non-linear drift behavior").
Corrected caption: «رانش ۰٫۱ ppm در ساعت پس از ۳۰ دقیقه بسامد را ۶٫۴ هرتز تغییر می‌دهد که از حد نیم پیکسل کمتر است. میانگین تغییر آن در این ۳۰ دقیقه ۳٫۲ هرتز است؛ میانه همین میانگین در ۹۵ دستگاه اندازه‌گیری‌شده نیز ۳٫۲ هرتز بود، با پراکندگی زیاد.»
Figure: draw the measurement as a short horizontal mark at 3.15 Hz over 0 to 30 min, label «میانگین ۳۰ دقیقه، میانه ۹۵ دستگاه», not as a point at 30 min.
Line 37, corrected: «میانگین آهنگ آن در پنج دقیقه نخست پس از یک آزمون فعالیت مغز ۰٫۴۳ هرتز در دقیقه بود، دو برابر حد ما که ۰٫۲۱ هرتز در دقیقه است.» (then delete the later sentence «حد ما برابر …»).

**W2 (WRONG)** `_20-g-fringe.qmd:49`, with `diagrams/ch20-fringe.tex` and ledger A-404.
Now: «رهگذر آن طبقه پایین‌تر از این لایه است، ولی کسی که روی نردبان لامپ را عوض می‌کند نه.»
Problem: a safety statement without its input. The height of the lower storey is never given. A-404 says 2.9 m; the figure
draws the scanner room 3.9 m high (floor at −1.0, ceiling at +2.9). With 2.9 m the 0.9 mT line is 2.9 − 1.26 = **1.64 m**
above the lower floor and the 0.5 mT line 1.46 m: the head of most adults is inside, and a pacemaker is close to the 0.5 mT
line. Only a storey of 3.9 m makes the sentence true (2.6 m).
Corrected: «پس لایه‌ای ۱٫۳ متری زیر سقف طبقه پایین در ناحیه خطر است. اگر ارتفاع آن طبقه ۲٫۹ متر باشد، مرز ناحیه در ۱٫۶ متری کف است و سر یک رهگذر ایستاده درون آن قرار می‌گیرد. پس آن بخش از طبقه پایین هم باید بسته یا کنترل‌شده باشد، یا آهنربا بالاتر نصب شود. میدان پراکنده سه‌بعدی است و نقشه یک طبقه کافی نیست.»
Correct A-404 and state the height in @tbl-ch20-data.

**W3 (WRONG)** `_20-z-closing.qmd:16`. Now: bench, «فاصله از آسانسور: بدون حد».
Problem: the chapter's own rule gives a limit. 0.1 pixel of 1703 Hz is 170 Hz or 4000 nT (it is drawn in the figure as «حد ۵۰ میلی‌تسلا»); $5(1000/4000)^{1/3}=3.1$ m. The bench magnet has neither shield nor screening current, and steel at
1 to 2 m also changes its homogeneity. With the readout of the real 50 mT scanner (M1) it is 5.5 m.
Corrected cell: «حداقل ۳٫۲». `_20-f-disturb.qmd:17`, corrected: «پیکسل دستگاه رومیزی ۱۷۰۳ هرتز پهنا دارد؛ همان حد ۰٫۱ پیکسل در آن به فاصله ۳٫۲ متر می‌رسد، نه ۱۵ متر.»

**W4 (WRONG)** `_20-b-field.qmd:23`. Now: «در دیواره سرخرگ گردن». Abstract of Young 2012: "The mean improvement in SNR **in plaque** was 1.9, 2.1 and 2.1". The same abstract gives 2.4 in a phantom, above the 2 of the model; say so.
Corrected: «در مقایسه‌ای با سیم‌پیچ‌های همتا، نسبت سیگنال به نوفه در پلاک سرخرگ گردن از ۱٫۵ به ۳ تسلا بسته به توالی ۱٫۹ تا ۲٫۱ برابر شد و در فانتوم ۲٫۴ برابر [@young2012carotid]. این عددها برای همان بافت، سیم‌پیچ و توالی است.» (also the row in the plan's table «Corrected»).

**W5 (WRONG)** `_20-b-field.qmd:59`. Now: «نسبت باقی‌مانده $90/64=1.4$ است. زمان دو برابر آن را هم جبران می‌کند.»
Problem: this holds only for equal readout bandwidth. Two pages later the chapter gives the bench 10 mT/m with 4 mm
(1703 Hz per pixel) and the clinical machine 5 mT/m with 1 mm (213 Hz). Noise grows with the root of the bandwidth:
$\sqrt{1703/213}=2.8$; the gap is 1.4 × 2.8 = 4.0 and costs **16 times** the time, not 2. With the published 50 mT scanner
(20 kHz over 64 points, 312 Hz per pixel) it is 1.7, or 3 times the time.
Corrected: «سیگنال با حجم وکسل متناسب است. با وکسل ۴ میلی‌متری به جای ۱ میلی‌متری، سیگنال ۶۴ برابر می‌شود و نسبت باقی‌مانده، با پهنای بسامدی یکسان برای هر پیکسل، $90/64=1.4$ است. زمان دو برابر آن را جبران می‌کند. گرادیان خوانش قوی‌تر این پهنا و همراه آن نوفه را زیاد می‌کند؛ این بها را در درس انحراف میدان می‌بینیم.»
And after `_20-d-image.qmd:49`: «گرادیان خوانش قوی این حد را بزرگ کرده است، ولی رایگان نیست: پیکسل ۱۷۰۳ هرتز پهنا دارد، ۸ برابر پیکسل ۱ میلی‌متری دستگاه بالینی با ۵ میلی‌تسلا بر متر، و نوفه $\sqrt8=2.8$ برابر می‌شود.»

## MISLEADING

**M1** `_20-e-drift.qmd:51`. Now: «این حدود ۰٫۰۶ کلوین است و از حد ما بسیار کمتر.»
The 0.33 K rests on our assumed 10 mT/m. The scanner of the cited paper reads 256 mm in 64 points with 20 kHz: 312 Hz per
pixel, about 1.8 mT/m. There 160 Hz **is half a pixel** (limit 0.061 K); the authors give a blur of about 1.9 mm. The same
gradient would turn 1600 ppm into about 290 ppm. The specification is allowed, but it belongs to the gradient.
Corrected: «در یک دستگاه ۵۰ میلی‌تسلا، گرمای زانوی داوطلب در ۱۲ دقیقه بسامد را ۱۶۰ هرتز تغییر داد [@oreilly2021invivo]، یعنی حدود ۰٫۰۶ کلوین. پهنای پیکسل آن دستگاه حدود ۳۱۰ هرتز بود، پس همین تغییر کوچک نیم پیکسل است. حد ۰٫۳ کلوین ما فقط با گرادیان خوانش ۱۰ میلی‌تسلا بر متر درست است.»
Add to @tbl-ch20-sheet, both bench rows: «با گرادیان خوانش ۱۰ میلی‌تسلا بر متر». Ch 29 must confirm that gradient.

**M2** `_20-f-disturb.qmd:17, 27, 60` and the box. The algebra of $S$ is right, but the conclusion «این فرض تقریباً درست است» is
given as the nature of shielded magnets. Commercial ones carry an extra closed superconducting circuit against exactly this.
The two data sheets the chapter already cites say so: Terra, p. 4, "E.I.S. (External Interference Shielding)"; K233673,
"Actively shielded, OIS technology". The elevator abstract also says that only the component along the magnet axis counts
and that this and the flux compensation together reduce the effect "about an order of magnitude"; that is WHY the authors
accept 10 m. With that factor our 37 nT gives 7 m, not 15. On the other side, the cited patent gives about 1000 nT at
20 feet (6.1 m): the same rule then gives **18 m**. So 15 m is a middle value of an uncertain estimate, and the 18 m room is
only just enough on the patent's number.
Corrected, line 27: «پس اتاق ۱۸ متری را انتخاب می‌کنیم. این حساب بدترین حالت است: همه تغییر میدان در راستای محور آهنربا فرض شده و هیچ چیز آن را خنثی نمی‌کند. نویسندگان همان اندازه‌گیری فاصله بیش از ۱۰ متر را معمولاً کافی می‌دانند، چون به نظر آن‌ها این دو اثر روی هم اغتشاش را حدود ده برابر کم می‌کنند. در سند دیگری آسانسور همین ۱۰۰۰ نانوتسلا را در ۶ متری می‌سازد [@shen2005environment]؛ با آن فاصله لازم ۱۸ متر می‌شود. پس عدد ۱۵ متر برآورد است و جای اندازه‌گیری محل را نمی‌گیرد.»
Corrected, end of line 60: «سازندگان این حفاظت را با یک مدار ابررسانای بسته جداگانه بازمی‌گردانند؛ برگه آهنربای ۷ تسلای درس انحراف میدان نیز از آن نام می‌برد [@siemens_terra_datasheet]. طرح کاغذی ما چنین مداری ندارد و جدول آسانسور برای همین طرح است.»
New row of the sheet: «کسر اغتشاش آهسته بیرونی که به مرکز می‌رسد: سازنده باید اعلام کند».

**M3** `_20-f-disturb.qmd:7-17`. The measured 1000 nT belong to a lift magnetised by the Earth (about 50 µT). At 5 m on
the axis our magnet itself gives 381 µT, at 6 m 173 µT (middle plane 32 and 24 µT); at 10 m 25 and at 15 m 6 µT (my
calculation from the coils). A lift near the magnet is therefore magnetised several times more strongly; the row «۵ متر» is too low on the axis, the 15 m limit is not affected.
Add after the table: «این عددها دور از آهنربا اندازه‌گیری شده‌اند، جایی که فقط میدان زمین، حدود ۵۰ میکروتسلا، فولاد را مغناطیده می‌کند. در ۶ متری مرکز، روی محور، میدان پراکنده آهنربای ما ۱۷۰ میکروتسلا است و همان آسانسور چند برابر قوی‌تر مغناطیده می‌شود. در ۱۵ متری این میدان فقط ۶ میکروتسلا است.»

**M4** `_20-g-fringe.qmd:33-35`. Now: «پس آهنربای ۳ تسلا بدون پوشش در ساختمان جا نمی‌شود.» Two lines later iron in the wall is offered as another way. Cosmus 2011 describes passively shielded 7 T magnets with an iron shield of several hundred tons and about 20 t for 1.5 T. The conclusion is "not without shielding", active or iron.
Corrected: «اتاق معمولی بیمارستان ۲۵ متر طول ندارد. پس آهنربای ۳ تسلا بدون هیچ پوششی در بیمارستان جا نمی‌شود.» and «راه دیگر آهن در دیوار است. برای یک آهنربای ۱٫۵ تسلای بدون پوشش حدود ۲۰ تن آهن لازم است [@cosmus2011advances]، و آهن میدان مرکز را هم تغییر می‌دهد.»

**M5** `_20-h-price.qmd:39`, `_20-z-closing.qmd:3`. Now: «در این فضا هیچ آهنربایی وجود ندارد.» It is proved for the current density
95 A/mm² only, which the page does not name. My runs: no solution at 100, 120, 130 and 140 A/mm², nor at 95 A/mm² with an
outer radius up to 1.20 m; but at 150 A/mm² there is one, 55.6 MJ (five times). So the statement is sturdy but conditional.
Bore, length and sphere alone already have no solution. All six 5 % stricter: 17.6 MJ (+63 %). (The runs at 100, 130 and 140 A/mm², at 1.10 and 1.20 m, and the 5 % case used 2 cm cells; bore + length + sphere was confirmed with 1.25 cm cells.)
Corrected: «و اگر هر شش خواسته با هم سخت‌تر شوند، با این فضا و این چگالی جریان، ۹۵ آمپر بر میلی‌متر مربع، هیچ آهنربایی وجود ندارد. سه خواسته قطر تونل، طول و قطر کره برای این بن‌بست کافی‌اند.»

**M6** `_20-h-price.qmd:51`. Now: «این دو حد کار را سخت‌تر می‌کنند، پس افزایش واقعی از این کمتر نیست.» This does not follow in general: a limit
that also raises the base can lower a percentage. It can be shown here. Peak field on the wire in my solutions: base 5.1,
field 5.6, bore 5.7, length **6.3 T**; Ch 22 allows 5.42 T for a load line of 0.70. The base passes, the three dear ones do not.
With a lower density of 76 A/mm² the rises are 48, 40 and 26 %.
Corrected: «برنامه بیشینه میدان روی سیم و تنش را بررسی نمی‌کند. میدان روی سیم در برگه پایه ۵٫۱ تسلا است، ولی با میدان، تونل یا طول سخت‌تر به ۵٫۶، ۵٫۷ و ۶٫۳ تسلا می‌رسد. چنین آهنربایی سیم بیشتر یا چگالی جریان کمتری لازم دارد. با ۷۶ آمپر بر میلی‌متر مربع به جای ۹۵، افزایش انرژی برای تونل، طول و میدان ۴۸، ۴۰ و ۲۶ درصد می‌شود.»

**M7** `_20-a-snr.qmd:41-68` against Ch 32. `companion/ch32/coil.py` counts capacitors (Q 1000) and the exact wire formula; this chapter
counts only the skin effect. The same loop with the loss model of Ch 32: coil 0.037 Ω at 50 mT and 0.82 Ω at 3 T; equal noise at
**0.24 T** instead of 0.16; exponents 1.61, 1.36, 1.06, 1.03; ratio **175** instead of 154, and 103 instead of 90. Two chapters
would give one loop two limits. The uniform-field assumption is harmless (1.6 % in $R_b$ at 50 mT).
Add after line 60: «این حساب فقط سیم را در نظر می‌گیرد. خازن‌های تنظیم هم مقاومت دارند. با مدل کامل‌تر @sec-ch32 مرز برای همین حلقه به ۰٫۲۴ تسلا و نسبت دو دستگاه از ۱۵۴ به ۱۷۵ می‌رسد. نتیجه عوض نمی‌شود: دستگاه رومیزی در ناحیه نوفه سیم‌پیچ است.»

**M8** `_20-z-closing.qmd:63, 111` (exercise 7). The solid-sphere model gives a car 15 A m² and 3 nT at 10 m, «از حد کمتر است». The lift
of the same chapter, 1000 nT at 5 m, needs 625 A m², 40 times more. A reader learns that a car at 10 m is harmless.
Corrected end of the answer: «این مدل بسیار خوش‌بینانه است. همان رابطه برای آسانسور فصل، با ۱۰۰۰ نانوتسلا در ۵ متری، گشتاور ۶۲۵ آمپر متر مربع می‌دهد، ۴۰ برابر این کره. اگر خودرویی چنین گشتاوری داشته باشد، میدان آن در ۱۰ متری ۱۲۵ نانوتسلا و بیش از حد است. فولاد کشیده و مغناطش ماندگار دلیل این تفاوت‌اند؛ پس باید اندازه گرفت.»

## UNCLEAR

**U1** `_20-e-drift.qmd:19-31`. All of 2.5 nΩ is given to the joints. Cosmus 2011: the total loop of a 1.5 T magnet must be below "a fraction of one nano-ohm", each joint below $10^{-11}$ Ω, and the non-linear voltage of the wire itself must be counted.
Replace line 31: «پس مقاومت مؤثر همه مدار باید کمتر از ۲٫۵ نانواهم باشد. این سقف است: خود سیم نزدیک جریان بحرانی ولتاژ کوچکی دارد و سهمی از آن را می‌گیرد. در صنعت برای هر اتصال کمتر از ۰٫۰۱ نانواهم می‌خواهند [@cosmus2011advances]. این عددها به کارگاه می‌رود (@sec-ch23).»

**U2** `_20-b-field.qmd:47`. «میدان‌های به‌کاررفته برای انسان، تا پایان ۲۰۲۶» reads as a full list. Missing: 64 mT (cleared portable), 9.4 T, 10.5 T (humans since 2017), and 0.2 to 1.2 T open magnets.
Corrected: «نمونه‌هایی از میدان‌های به‌کاررفته برای انسان تا پایان ۲۰۲۶ (فهرست کامل نیست)». Add the row: `| 10.5 | 447.1 | 1520 | پژوهشی، تونل آهنربا ۸۸ سانتی‌متر [@cmrr105t] |`.

**U3** `_20-f-disturb.qmd:17`. «تغییر بسامد فقط به تغییر میدان بستگی دارد»: only the component along $B_0$ counts. A transverse 1 µT changes 3 T by $10^{-13}$ T.
Corrected: «تغییر بسامد فقط به مؤلفه تغییر میدان در راستای $B_0$ بستگی دارد و برای هر دو دستگاه یکسان است.»

**U4** `_20-d-image.qmd:39`. The slope 3.4 ppm/m at 10 cm is not a stable property: with the coil dimensions rounded to 0.01 mm I get 5.1 (at 20 cm: 75 against 77). In a built magnet the residue after shimming decides.
Add: «این شیب‌ها از طرح کاغذی است؛ در آهنربای ساخته‌شده، باقی‌مانده پس از شیم‌بندی آن‌ها را تعیین می‌کند.»

**U5** `_20-m-examples.qmd:16`. $2\times8/1.5=10.7$, not 10.6 (a rounded number was doubled). Corrected: «۱۰٫۷». Also 10.3 m (`g-fringe:33`) against 10.4 m in table `tbl-ch22-stray` for the same line: dipole law against full field; add «(با قانون دوقطبی)».

## WISH

**H1. Rows a magnet engineer would miss in `tbl-ch20-sheet`.** Some are named as "consequences" in lesson h, but they are contract lines. Suggested short table after the sheet, «آنچه سازنده هم باید اعلام کند»:

| خط | چرا | فصل |
|---|---|---|
| قطر تونل گرم، ۰٫۹۰ متر | جای سیم‌پیچ گرادیان و RF؛ `clinical_warm_bore` | @sec-ch22 |
| انحراف پیش از شیم‌بندی و ظرفیت شیم | صدها ppm باید در ظرفیت شیم جا شود | @sec-ch27 |
| رواداری میدان مرکز | بسامد باید در پهنای کار فرستنده و گیرنده بماند | @sec-ch36 |
| زمان شارژ، و زمان رسیدن به ۲۰ میلی‌تسلا پس از دکمه اضطراری | سرویس و نجات | @sec-ch24، @sec-ch65 |
| بیشترین دما، ولتاژ و فشار در کوئنچ | سالم ماندن آهنربا | @sec-ch24 |
| حجم هلیوم، مصرف، زمان تحمل قطع برق | بهره‌برداری | @sec-ch25 |
| جرم کل، بار کف، نیروی آهن ساختمان بر آهنربا، بار حمل | ساختمان و تعلیق جرم سرد | @sec-ch22، @sec-ch54 |
| گرمایش و میدان ناشی از جریان گردابی گرادیان در کرایوستات | کار هم‌زمان گرادیان و آهنربا | @sec-ch29 |

**H2. State the sturdiness of the experiment** in `_20-z-closing.qmd` (scope). My runs, rise in % for bore / length / field / sphere / stray / deviation:

| case | base MJ | rises |
|---|---|---|
| cells 1.25 cm (chapter's case) | 10.71 | 41 / 29 / 24 / 7.5 / 1.7 / 0.7 |
| cells 1.0 cm | 10.69 | 41.5 / 29 / 25 / 7.6 / 1.7 / 0.6 |
| outer radius 0.90 m | 11.35 | 45 / 32 / 25 / 8.9 / 0.8 / 0.6 |
| outer radius 1.05 m | 9.88 | 35 / 26 / 24 / 6.5 / 4.2 / 0.5 |
| 76 A/mm² | 11.43 | 48 / 40 / 26 / 8.4 / 2.5 / 0.8 |
| 120 A/mm² | 10.27 | 38 / 22 / 23 / 5.9 / 1.3 / 0.4 |
| least ENERGY instead of least conductor (2 cm cells) | 10.38 | 39 / 24 / 24 / 6.1 / 1.2 / 0.0 |

The two groups never mix. The order of length and field does change. Paste: «با شبکه ریزتر، شعاع بیرونی ۰٫۹۰ تا ۱٫۰۵ متر، چگالی جریان ۷۶ تا ۱۲۰ آمپر بر میلی‌متر مربع، و حتی با کمینه کردن خود انرژی به جای سیم، سه خواسته گران ۲۲ تا ۴۸ درصد و سه خواسته ارزان کمتر از ۹ درصد انرژی می‌افزایند. ترتیب طول و میدان ممکن است عوض شود.» The program minimises the conductor and only reports the energy; the text says so («کم‌سیم‌ترین»), which is correct.

**H3. Is "10 %" a fair common measure?** It answers Hadi's sentence, but 10 % is not equally severe on each line. 10 % on the distance asks for about 40 % less field at a given place; 10 % on ppm is almost nothing, since real choices differ by factors. Halving the deviation to 4 ppm costs about 4 %, 2 ppm about 10 %. Add after `h-price:49`: «۱۰ درصد برای همه خواسته‌ها به یک اندازه سخت نیست: در عمل حد ppm را نصف یا دو برابر می‌کنند، نه ۱۰ درصد. نصف کردن آن هم فقط حدود ۴ درصد انرژی می‌افزاید.»

**H4. Dropped from the old text and not in the inventory:** (a) the $B_0$ shift from eddy currents after gradient switching (old «جریان‌های گردابی باقی‌مانده» and the row of its stability table): send to Ch 29 and 30; (b) the 0.05 ppm/h of research systems (Terra data sheet: "<0.05 ppm/h"): one clause in lesson e; (c) the 0.3 and 0.1 mT lines for sensitive equipment: Ch 54; (d) ramp time and field tolerance of the old sheet: H1.

## Checked and found right

- **Price study:** all energies and percentages of `tbl-ch20-price`; 7.41 MJ without stray limit; 0.8 ppm +19 %; bore with wider outer radius +35 %; bore 60 cm 6.94 MJ; 1.5 T 2.42 MJ. 38 kA km and a factor 2 of conductor for shielding agree with Cosmus table I and its text.
- **Magnet of Ch 22 from its printed dimensions:** 3.000 T, 11.06 MJ, 88.45 H, stray lines 4.71 / 2.74 / 4.16 / 2.56 m. Deviation with dimensions rounded to 0.01 mm: 3.7 and 9.7 ppm (Ch 22 itself warns of 9.8), RMS 3.24 surface, 1.22 volume, 31.1 ppm at 50 cm. Exponent 11.55, printed 11.6.
- **Screening factor:** derivation and sign right; $m$ 4.96e6 and 9.53e4 A m², $W$ 7.68 and 11.06 MJ, $S$ 0.031 and 0.987. A series-connected shielded magnet without an extra circuit really has almost no self-screening in a uniform field.
- **SNR:** 7/4 and 1; body resistance; 0.159 and 0.25 T; 154 and 90 within the stated model.
- **Time:** $t\propto T_1/B_0^2$, 3.9 and 1.0 min, 2.57 T. **SAR:** factors 4 and 22 for the same pulse; example 3.2 W/kg and 142°. Wavelengths 39.7, 24.5, 12.4 cm.
- **Image limits:** 10 and 1600 ppm from their stated inputs, 1.7 ppm for fat, sinc values, 3.4 kHz. **Ghosts:** $\varphi$ and $\varphi/2$, 0.11 Hz, 0.83 ppb.
- **Drift:** 15.6 Hz, 0.12 ppm/h, 2.46 nΩ, 877 ppm per year. **Permanent magnet:** 2555 Hz/K, 0.33 K from its inputs.
- **Stray field:** 12.6 and 10.3 m; $1/r^5$ by mirror symmetry (the old $1/r^4$ was wrong); bench worst case 1.6 m; zero total moment of the ideal Halbach ring. All other exercises and answers.
- **Sources opened and in agreement:** MHRA 2026 (0.9 mT since the 2022 edition, "2024 in the UK"; before it 0.5; reason 1.0 ± 0.1 mT; plots of both lines required; 3 and 8 T; 2 W/kg); foreword of the IEC preview; Directive 2013/35 table B4 (0.5 and 3 mT); Cosmus 2011 (0.1 ppm/h, 10 ppm in about 50 cm, several hundred ppm bare, energies); Terra (0.2 and <2 ppm at 40 cm, 60 cm bore); K233673; Free.Max; O'Reilly; Wright (abstract); elevator abstract (1000, 100, 10 nT). The full abstract opens at `cds.ismrm.org/protected/20MProceedings/PDFfiles/4231.html`; the address in `refs.bib` shows only the synopsis: change it.
- **Handover:** the seven published names suffice for Ch 22, 23 and 27. Ch 54 and 65 read the stray lines from Ch 22. Ch 24, 25 and 59 find no requirement here on ramp, quench, helium or acceptance: see H1.

## Not checked

- The text of IEC 60601-2-33 itself (no access); only MHRA and the foreword.
- The attached ACR guidance (3 mm): only the page around it was opened; the value is taken from `facts/standards-safety.md`.
- Lena 2025 ($T_1$ at 64 mT), the IT'IS database, the Arnold catalogue and the Iseult paper were not read; their values were compared with the facts files or, for the wavelengths, computed from tissue values I know from memory.
- Young 2012: abstract only. Stress and quench of the price-study magnets. How well commercial interference circuits screen: no number found.
- From memory: the Earth's field of 50 µT, and that 0.2 to 1.2 T open magnets are in use.
