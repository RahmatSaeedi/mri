# Chapter 51: expert review (2026-12-24)

**Counts:** WRONG 3, MISLEADING 9, UNCLEAR 3, WISH 5.
Own programs: `_render/review-ch51-expert/own/` (`m.py`, `s.py`, `w.py`, `c23.py`); nothing imported from the companion. Only the
table of radii and numbers of cubes was copied from chapter 26. Sources as opened: `_render/review-ch51-expert/web/`.

## Answers to the seven questions

**1. The puzzle is safe.** My model: 3126 cubes with their exact field, my own recoil and pocket correction, 1200 points, and the cubes *really moved* (the chapter uses a linear response of point magnets).

| Case (ppm) | Chapter | Mine, exact cubes moved | Mine, point dipoles, no recoil |
|---|---|---|---|
| design | 280 (282) | 284 (279 on 400 points, 286 on 5000) | 317 |
| set A | 1690 | 1669 | 1734 |
| set B | 570 | 583 | 532 |
| all +0.1 / all -0.1 mm | 375 / 409 | 397 / 427 | 346 / 496 |
| half and half | 5160 | 5063 | 5059 |

- *Point magnets:* no matter (2 to 3 %, at most 9 % for a poorer model).
- *Sign:* B with all signs reversed 651, A reversed 1711, A mirrored 1669. The order never changes.
- *Random draw* (4000 new sets, 5 % / median / 95 %): A 813 / 1685 / 2956, B 387 / 572 / 848. A is better in 1.4 % of pairs (chapter 1.2). A uniform law, or +-0.1 only, or a free total length changes the median of A by less than 3 %.
- *The assumption that decides B* is its scatter: 0.01 mm 455, 0.02 572, 0.03 700, 0.05 980, 0.07 1240. B wins on the median for every scatter up to 0.07.
- *All other errors:* A 3339, B 2938 (12 %; chapter 3320, 2950, 11 %). But B is then better in only 77 % of magnets with the same other errors, and in 68 % of random pairs. See M3.
- *The title question* ("all else perfect") is therefore safe as asked.

**2. The writer is right.** See the section on chapters 23 and 26 below: one sentence of chapter 23 should be limited, chapter 26 is correct.

**3.** Worst case, r.s.s., split into m and sigma, C_p and C_pk: formulas and numbers right. Three conditions are missing (M4, M8, U1).

**4.** ISO against ASME is told correctly, and the slides say it. States of the standards: table below. ISO 2768-1 has just been replaced.

**5.** The two-parameter model is a sound teaching model, but the cited study does not show it (M5).

**6.** Nothing dangerous is recommended, but the list of hazards has gaps (M6).

**7.** Reference table below.

All other numbers I recalculated agree: 0.16 uT, 3 and 140 ppm, 21 ppm; chain 0.17, 0.50, 6.25, 4.6 %; zone 1.57; corner 0.29 r; printer 0.9963, 0.083, 12.07, 200.65, 12.25; layers; judge table (0.62/0.47, 1.90/0.98, 3.69/1.31, 17.3/1.85); 115/41 and 4/3 cubes; roughness table; image 8.4 and 2.8 mm; exercises 1 to 7. The 3 T table with my own loops: 9.8 (dimensions rounded to 0.01 mm), 12.9, 94, and 54 / 140 / 295.

## WRONG

**W1** `_51-d-drawing.qmd`, @tbl-ch51-gdt, against `_51-l-batch.qmd`. Now: «محل چهار سوراخ میله | position | قطر 0.28» and, for the same holes, «رواداری موقعیت ۰٫۱۰ میلی‌متر است».
Problem: two tolerances for one feature, and the first does not assemble. With a hole of 10.20 mm and a zone of 0.28 mm the free passage is 10.20 - 0.28 = 9.92 mm, smaller than the rod of 10.00 mm.
How I know: arithmetic of lesson l itself (it obtains 10.10 with 0.10).
Corrected. Either write 0.10 in the table and add after it: «عدد ۰٫۲۸ در مثال بالا فقط برای مقایسه مربع و دایره بود. برای سوراخ ۱۰٫۲۰ میلی‌متری و میله ۱۰٫۰۰ میلی‌متری، محدوده موقعیت باید حداکثر ۰٫۲۰ میلی‌متر باشد؛ زهره ۰٫۱۰ می‌نویسد (@sec-ch51-l-batch).» Or make the smallest hole 10.40 in lesson l and recalculate everything there. The first is simpler.

**W2** `_51-l-batch.qmd`, «سنجه برو», last sentence. Now: «این اجازه را برای سوراخ میله می‌دهیم، چون وظیفه آن فقط عبور میله است؛ برای محل حلقه، که میدان را تعیین می‌کند، نباید داد.»
Problem: in this magnet the rods are the only thing that places a holder **across** the bore. The play of the hole *is* the error of the place of the ring in two directions, and chapter 26 finds this the most harmful random error of its table (0.2 mm: 1620 ppm, against 1490 along the bore).
How I know, own calculation, no other error: holes 10.20 to 10.40 on a rod of 10.00, each holder resting on a random side: median 1030 ppm (5 to 95 %: 610 to 1690). All holders resting on the same side: 285 ppm, because a common shift moves the whole magnet. With the position zone of 0.10 mm added: 430.
Corrected: «این اجازه اضافه برای سوار شدن درست است، ولی رایگان نیست. میله‌ها محل حلقه را در عرض تونل هم تعیین می‌کنند. اگر هر نگه‌دارنده در سویی دیگر به میله تکیه کند، لقی سوراخ‌ها به تنهایی میانه انحراف را به حدود ۱۰۰۰ [ppm]{.ltr} می‌رساند. اگر همه نگه‌دارنده‌ها هنگام بستن در یک سو به میله‌ها فشرده شوند، همه آهنربا با هم جابه‌جا می‌شود و انحراف تقریباً همان انحراف طرح می‌ماند. پس زهره دو کار را جدا می‌کند: سوراخ راه می‌دهد، و تکیه دادن همه نگه‌دارنده‌ها به یک سوی میله‌ها محل را تعیین می‌کند.»
This is lesson e (pocket admits, wall places) used a second time, and it fits the chapter well. Answer 2 of the self-test must follow: «چون محل حلقه میدان را تعیین می‌کند. برای سوراخ میله هم فقط وقتی می‌توان آن را داد که همه نگه‌دارنده‌ها به یک سوی میله تکیه کنند.» The companion should get this case.

**W3** `_51-h-measure.qmd`, after @eq-ch51-heat. Now: «این خطا بیش از سه برابر حد خطای آن کولیس است».
Problem: the ring is 300 mm. The caliper with +-0.02 mm reads to 200 mm; the 300 mm model of the same catalogue has +-0.03 mm, as the chapter itself says in the data section. 0.07/0.03 = 2.3.
Corrected: «این خطا بیش از دو برابر حد خطای کولیس ۳۰۰ میلی‌متری همان سازنده، یعنی $\pm0.03$ میلی‌متر، است».

## MISLEADING

**M1** `_51-b-budget.qmd`, @tbl-ch51-decide, first row, and «نصف کردن خطای محل حلقه‌ها آن را ۲۰ درصد کم می‌کند». Problem: the 20 % belongs to *three* directions of the ring, but the row names the thickness of the holder. Thickness acts along the bore only.
How I know (400 magnets, all errors of chapter 26, median): start 3289; error along the bore halved 3063 (-7 %); across the bore halved 2944 (-10 %); both 2702 (-18 %). Even perfect thickness gives only -11 %.
Corrected rows: «ضخامت نگه‌دارنده: محل حلقه در امتداد تونل | مهم | نصف کردن خطا: حدود ۷ درصد کمتر» and «سوراخ‌های میله: محل حلقه در عرض تونل | مهم | نصف کردن خطا: حدود ۱۰ درصد کمتر». The two exact numbers from the companion's own draw. The figure may keep one bar, called «محل حلقه، هر سه راستا». Together with W2 this closes a real gap: the chapter never says what controls the place across the bore.

**M2** `_51-i-answer.qmd`, @tbl-ch51-patterns and «دوم، شیم‌بندی». The pattern half-and-half (5160) is called the worst. But most of it is a linear gradient. After removal of the first order, which the text allows for A and B, it is **1250 ppm**, the same as the median of A (1175 in my draw, 1190 in the chapter).
Add after «ترتیب عوض نمی‌شود»: «الگوی دو نیمه بیشتر از همه سود می‌برد: ۵۱۶۰ آن تقریباً یک گرادیان خطی است و پس از کم کردن این بخش حدود ۱۲۵۰ [ppm]{.ltr} می‌ماند، نزدیک به میانه نوع الف. پس بدترین الگو پیش از شیم لزوماً بدترین الگو پس از شیم نیست.»

**M3** Same lesson, «یکم، بقیه خطاها», and the summary («برتری نوع ب به ۱۱ درصد می‌رسد»). A difference of medians reads as if B always wins by 11 %. In my simulation B is better in about 7 of 10 random pairs.
Add: «این برتری میانه‌هاست، نه هر آهنربا: از هر ده جفت تصادفی، تقریباً در سه جفت آهنربای نوع الف بهتر درمی‌آید.» (Count it in the companion.)

**M4** `_51-h-measure.qmd`, the rule of ten. «ابزار باید ده برابر دقیق‌تر از **رواداری** باشد», then the table uses the ratio to the *limit*, which is half the tolerance by the chapter's own definition. So "one tenth" in the table is one twentieth of the tolerance, and the reader draws the wrong line.
Sources: NISTIR 5170 says ratio "of part tolerance to measurement uncertainty", tolerance being the *total* amount. Schuetz says that the instrument should *resolve* to about 1/10 of the tolerance: resolution, which the same lesson warns not to take for the error. Read literally, with tolerance as the whole width, 10:1 is ratio 0.20 (1.4 % and 0.8 % wrong decisions) and 4:1 is ratio 0.50 (5.2 % and 1.5 %).
Corrected: «قاعده‌ای قدیمی می‌گوید خطای ابزار حدود یک‌دهم رواداری باشد؛ نسبت یک به چهار نیز رایج است [@phillips1993cmm]. به گفته یک راهنمای اندازه‌گیری، این قاعده از استانداردهای نظامی آمده و درباره گام نمایش ابزار بوده است [@schuetz2010gages]. در هر متن ببینید نسبت به کل رواداری گرفته شده یا به نصف آن. ما حد خطای ابزار را بر حد نقشه، یعنی نصف رواداری، تقسیم می‌کنیم؛ یک‌دهم کل رواداری در جدول ما نسبت ۰٫۲۰ است.» Add the row 0.20 | 1.4 | 0.8 to the table.
Guard band: right. A little more is worth saying: «این کار را گذاشتن حاشیه پذیرش می‌نامند؛ سازنده‌ای که می‌خواهد خوب بودن قطعه را ثابت کند، حد را تنگ‌تر می‌گیرد.» That ISO 14253-1 does this by default is from memory; the page opened gives only the scope, and the present sentence claims no more.

**M5** `_51-g-print.qmd`, the study. (a) The text quotes only the small steps (-0.02 to -0.03 mm). In the same paper the cylinders were smaller by 0.13 mm (vertical) and 0.11 mm (horizontal) on average, four to five times more. (b) The paper contains **no holes**: the authors exclude them and only *expect* holes to be too small. The note in `refs.bib` ("holes too small") must be corrected. (c) An outside size that is too small by the same amount at every diameter means c < 0. The chapter's test part has c > 0 and lets the reader think that this is the rule. The paper does support a dependence on size for its larger steps (large ones shrink, small ones grow slightly).
Corrected: «در یک پژوهش روی قطعه‌های [PLA]{.ltr}، میانگین انحراف پله‌های ۳ تا ۳۶ میلی‌متری در سه راستا $-0.02$ تا $-0.03$ میلی‌متر بود، ولی استوانه‌های ۱۰ تا ۵۰ میلی‌متری همان پرینتر به طور میانگین ۰٫۱۱ تا ۰٫۱۳ میلی‌متر کوچک‌تر شدند، تقریباً مستقل از قطر [@gebre2026fdm]. در مدل ما این یعنی $c$ منفی. پس نه اندازه و نه علامت $c$ را از پیش نمی‌دانیم، و شکل قطعه هم مهم است. در آن پژوهش سوراخ اندازه گرفته نشد.» Also say beside @eq-ch51-printer: «فرض کرده‌ایم $c$ برای بیرون و حفره یکی است و $k$ در هر دو راستای صفحه یکی. حفره قطعه آزمایشی همین فرض را می‌آزماید؛ برای راستای دیگر و برای ارتفاع باید جداگانه اندازه گرفت.» The direction dependence is otherwise missing. A pocket and a round hole need not share c either.

**M6** `_51-f-machine.qmd`, warning box: incomplete on exactly the materials this book uses. The magnet part is right (brittle, flammable dust, no strong magnet near steel tools).
Add: «براده تیز و داغ است و با دست یا هوای فشرده جمع نمی‌شود. گرد شیشه–اپوکسی و الیاف کربن را نباید تنفس کرد: مکش در محل برش و حفاظ تنفسی مناسب لازم است (@sec-ch50). براده و گرد منیزیم و نئودیمیم آتش می‌گیرد و آب آتش آن را بدتر می‌کند؛ این ماده‌ها فقط در کارگاهی بریده می‌شوند که برای آن‌ها آماده است. مایع خنک‌کننده پوست و ریه را آزار می‌دهد و بعضی پلاستیک‌ها را ترک می‌اندازد؛ نوع آن را با ماده قطعه بسنجید و پیش از چسب زدن قطعه را کامل بشویید.»
And after the list: «پلاستیک گرما را بد هدایت می‌کند: زیر ابزار کند یا تند نرم می‌شود، و قطعه گرم پس از سرد شدن اندازه دیگری دارد.» Source for water: the cited data sheet names water as *unsuitable* and says that the dust can react to hydrogen. Coolant, magnesium and plastic statements: general workshop knowledge, from memory. Also missing: a person with a pacemaker or another active implant must stay away from the cubes; refer to the box of chapter 26.

**M7** `_51-g-print.qmd`: «آب در نازل بخار می‌شود و کیفیت سطح را کم می‌کند [@equbal2024fdm]». The review reports degraded surface and *larger dimensions* at 0.74 % moisture; nothing about steam in the nozzle. Its strength result was "no significant impact".
Corrected: «آب در نازل بخار می‌شود. مروری گزارش می‌کند که رطوبت رشته کیفیت سطح را کم و اندازه قطعه را بزرگ‌تر می‌کند [@equbal2024fdm].» The second half also serves the chapter's own subject.

**M8** `_51-l-batch.qmd`, indices from one delivery. C_p and C_pk describe a *stable process*, with samples taken over time. From 25 parts of one batch one obtains the performance of that batch (P_p, P_pk). "The next order will be good too" does not follow. (From memory: ISO 22514 terminology.)
Add to «دو احتیاط»: «سوم، این شاخص‌ها فقط وقتی درباره سفارش بعدی چیزی می‌گویند که فرایند در طول زمان پایدار باشد. از یک محموله فقط همان محموله را می‌شناسیم.»

**M9** `_51-k-clinical.qmd`: «کشیده شدن در یک راستا دقیقاً چنین نیست، ولی به آن نزدیک است.» The scaling argument is true for *all* lengths; stretching one axis is not near to it for that reason. The small effect (9 to 12) is a result of the calculation, and of the small stretch (0.021 %).
Corrected: «کشیده شدن فقط در یک راستا چنین نیست، چون شعاع‌ها ثابت می‌مانند. این استدلال برای آن کافی نیست؛ کوچک بودن اثر آن را فقط محاسبه نشان می‌دهد.» In the same way, the cooling of a one-piece former is a true scaling (radii included), so that paragraph is right.

## UNCLEAR

**U1** Exercise 3 and @eq-ch51-rss. The exercise combines *limits* by root sum square; the lesson allowed it for *standard deviations*. It holds only if every limit is the same multiple of its sigma and every process is centred. Add to the exercise: «فرض کنید خطاها مستقل و میانگین آن‌ها صفر است و هر حد سه برابر انحراف معیار خود است.» Note also that a sum of 0.27 mm is then a three-sigma value, not a guarantee.

**U2** `_51-d-drawing.qmd`, flatness, ISO against ASME: correct, but the example is not used, though it decides the matter. The bent holder is 22.00 thick and 0.3 out of flat, so two parallel planes around it are 22.30 apart, more than 22.25. Add: «نگه‌دارنده خمیده ما با قاعده [ISO]{.ltr} در حد ضخامت پذیرفته می‌شود. با قاعده [ASME]{.ltr} رد می‌شود، چون پوش آن حدود ۲۲٫۳۰ میلی‌متر است و حد بالا ۲۲٫۲۵.» (ASME exempts parts toleranced in the free state as non-rigid: from memory.)

**U3** `_51-l-batch.qmd`, the go gauge. Four pins alone test the holes against *each other*. The drawing asks for their place from the support face and the inner circle, so the gauge must hold these too. Corrected: «پس سنجه برو صفحه‌ای تخت است با یک برآمدگی گرد برای دایره داخلی و چهار میله ۱۰٫۱۰ میلی‌متری در محل دقیق نسبت به آن.»

## WISH

1. **Order of making.** A slow drift of the printer, stacked in the order of making, is the realistic bad pattern: thickness errors rising linearly along the stack with the same r.m.s. 0.10 mm give **4010 ppm**, the total length exactly right. One sentence in l, step 3: «نگه‌دارنده‌ها را به ترتیب ساخت نچینید: اگر ضخامت در طول کار آرام تغییر کرده باشد، یک سوی آهنربا ضخیم‌تر می‌شود و انحراف به چند هزار [ppm]{.ltr} می‌رسد.»
2. **One number for the design.** Chapter 26 prints 290 (its handover value is 287, on another grid of points), this chapter 280. Both are the same design: 279 to 286 with my grids. Say in the data section: «@sec-ch26 برای همین طرح ۲۹۰ می‌نویسد؛ اختلاف از انتخاب نقطه‌های کره است.» Likewise 3390 here and 3290 there are the same assumptions with other draws (mine: 3289).
3. **Size of the holder.** 480 mm does not fit on common desktop printers (from memory: beds of about 250 to 350 mm). Say whether the ring is printed in segments; joints are then one more link of the chain, and flatness is harder. The published groups milled polypropylene.
4. In the data section give the scatter of B as the assumption that decides 570: «با پراکندگی ۰٫۰۵ به جای ۰٫۰۲ میلی‌متر، میانه نوع ب حدود ۹۸۰ می‌شود.»
5. General tolerances (ISO 2768, 22081) are not mentioned. If they are added, use the table below, not the old names.

## Chapters 23 and 26

**Verdict: the writer's rule is right; what counts is the sign of error times the sign of sensitivity.**

*Chapter 23, lesson c.* «پس خطای یک‌سویه حدود ده برابر زیان‌آورتر است» follows a calculation of **length**, where all signs are equal, so it is true there. It also happens to hold for the field of that case: one coil main 3, inner edge fixed, my loops give 361 ppm for +10 um in every turn (chapter: 354) and a median of 39 for random +-10 um. But it is not general. If the same coil grows equally to both sides of its middle, the common error gives 49 ppm instead of 361. Replace the sentence by:
«پس برای طول سیم‌پیچ، خطای یک‌سویه حدود ده برابر خطای تصادفی است. در این سیم‌پیچ که یک لبه آن ثابت است، انحراف میدان نیز بسیار بیشتر می‌شود. این قاعده همیشگی نیست: اگر اثر قطعه‌ها بر نتیجه علامت‌های مخالف داشته باشد، خطای یک‌سویه می‌تواند کم‌زیان‌تر باشد (@sec-ch51).»
The closing «ایده اصلی» there speaks only of the length and stays.

*Chapter 26, lesson i.* No correction needed. It defines a systematic error by its **effect** («اثری با یک علامت دارد») and shows itself that equal turning of all cubes is harmless (303 ppm). Optional pointer after that definition: «علامت اثر مهم است، نه یکسان بودن خود خطا؛ @sec-ch51 نمونه‌ای می‌آورد که در آن خطای یکسان تقریباً بی‌ضرر است.»

In chapter 51 the sentence «چون الگوی آن با علامت حساسیت‌ها هماهنگ بود» is correct.

## Standards at the end of 2026

| Standard | State found | Where |
|---|---|---|
| ASME Y14.5-2018 | reaffirmed 2024, **stabilized maintenance**; no successor found. Concentricity and symmetry removed | ASME page, slides |
| 12 characteristics | right, but the slides give only the two removals; 14 - 2 = 12. A web article found by search states 12 | secondary |
| ISO 1101:2017 | current (BSI). A preliminary work item for a revision since March 2025 | BSI; search result only for the second |
| ISO 8015:2011 | valid (EVS); no new edition found | EVS |
| ISO 14405-1 | **new edition August 2025**, the standard with the default two-point size | AFNOR |
| ISO 286-1:2010 | current | AFNOR |
| ISO 5459:2024 | current, replaces 2011 | AFNOR |
| ISO 21920-2:2021 | current, replaces ISO 4287 | AFNOR |
| ISO 14253-1:2017 | valid | EVS |
| ISO 2768-2:1989 | withdrawn 2021, replaced by ISO 22081:2021 | search result |
| ISO 2768-1:1989 | **replaced by ISO 2768:2026, November 2026** | AFNOR; the same page still labels the old part "current", so check once more before printing |

The last two rows belong in `outline/facts/standards-safety.md`.

## References

| Key | Result |
|---|---|
| gebre2026fdm | title, authors, DOI, article number right (volume 2026, issue 1). Note wrong: no holes measured (M5). IT table is a picture in appendix B; the 0.070 mm for grade 10 agrees with my memory of ISO 286, not read by me |
| equbal2024fdm | right; steam not supported (M7) |
| zanovello2025real | right; +-0.05 mm quoted from a seller, small effect of ring place and large effect of turning confirmed; pockets up to 0.235 mm too large |
| phillips2016iso1 | right; page 498 can be added. Record checked, article not reread |
| phillips1993cmm, schuetz2010gages | exist and say it; meaning of "tolerance" and "resolve" (M4) |
| salsbury2019y145 | supports removal, its reason, and ISO against ASME |
| schote2026reference | 408 and 34 143 ppm, milled polypropylene, three axes, brass rods, causes: confirmed |
| sunderland2009machining | confirmed; the abstract gives a rise "by up to an order of magnitude", worth printing. Key says 2009, entry 2008 (arXiv v2, January 2008) |
| allstar2024ndfebsds | flammable dust; water unsuitable: confirmed |
| polymaker2024petg | 81 and 75 (1.8 MPa): confirmed |
| epa2026printing | advice confirmed, and it is the advice of **NIOSH**, quoted by EPA |
| mitutoyo2026caliper | 0.01 step, +-0.02 to 200 mm, +-0.03 at 300 mm: confirmed |
| mitutoyo2026micrometer | +-1 um for 0 to 25 mm: confirmed |
| nist2010cryomaterials | slope 22.6e-6 at 293 K recalculated |
| polar2026roughness | formula, triangular model, fit to Morgan: confirmed |
| parker2007oring | 32 and 16 (rms), direction of the marks: confirmed |
| asme, iso1101, iso8015, iso286, iso5459, iso21920, iso14253 | pages open and agree; texts not read |

## Old text

Dropped with reason: the cost law and the table of process tolerances (no source), the news section. Lost without a new home here: the comparison of printing methods (named only), and shot or cutting contamination of metal powder parts. Both are acceptable for this chapter's length.

## Not checked

- Texts of the sold standards; iso.org refuses automated reading.
- ISO 2768:2026 rests on one catalogue page.
- The simulated exchange of holders (1690 to 910) was checked for logic only, not recalculated. (The table of D was: 132, 663, 2768 and all five group sums agree.)
- Student and language matters. Print: only the overview sheets of pages 19 to 42 and page 14 were seen.
- Statements marked "from memory" need a source before they are printed as facts.
