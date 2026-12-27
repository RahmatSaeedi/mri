# Chapter 67: review by the expert (reliability, maintenance, MRI service)

**Counts: WRONG 2, MISLEADING 8, UNCLEAR 4, WISH 4.** Own programs: `_render/review-ch67-expert/m.py`, `cal.py` (nothing imported from
the companion); downloads in `_render/review-ch67-expert/dl/`.

**All printed numbers of the model are reproduced**: 2226.5 h and 1145.5 h (92.8 and 47.7 days), 40 and 46 failures, 750 / 404 / 132 / 67 / 65 / 15 h,
1089 h, 3.1 days, table 67.11, n* = 6.84 and both boundary tables, one-year and ten-year comparison (31 % and 3 %), 80 / 20 % of the random
assumptions, all examples and exercises. The faults are in what the numbers are said to mean, and in published data that was missed.

## WRONG

**W1** `_67-d-tail.qmd` «برای MRI داده‌ای نیافتیم که مدت تک‌تک خرابی‌ها را بدهد» and `_67-z-closing.qmd` «آنچه نیافتیم. نرخ خرابی یا مدت تعمیر زیرسامانه‌های MRI را در هیچ منبعی …».
Such data exists and opens freely: Chu C., Ji Z., Li B., *Research on Maintenance Management of Equipment of MRI Based on RAM*, Chinese Journal of
Medical Instrumentation 2022; 46(3): 350-354, doi 10.3969/j.issn.1671-7104.2022.03.024, PMID 35678451 (Chinese, English abstract; PDF opened and read,
https://zgylqxzz.xml-journal.net/cn/article/pdf/preview/10.3969/j.issn.1671-7104.2022.03.024.pdf). One MRI system of one hospital, January 2016 to December 2018,
99 failures, by subsystem:

| Subsystem | Failures in 3 years | Printed mean repair time, h | Median, h (I calculate it from the printed Weibull parameters) | Mean / median |
|---|---|---|---|---|
| RF coils | 29 | 50 (parameters give 57) | 25 | 2.3 |
| RF module | 10 | 137 | 34 | 4.0 |
| communication module | 13 | 50 | 10.5 | 4.7 |
| software | 25 | 13 | 6 | 2.1 |
| human factors | 7 | 95 | 25 | 3.9 |
| water cooling | 15 | 21 | 8 | 2.6 |

So the long tail does not have to be borrowed from radiotherapy: it is there in MRI, in all six groups. Keep the accelerators as the second, larger set.
**Two cautions.** (a) Do NOT copy the paper's MTBF values (12 911 to 15 378 h) or its availability 97.42 %. 99 failures in 26 304 h are one per 266 h, for RF coils one per
907 h, not 15 222 h. The note under its figure 3 says that time is counted from 1 January 2016, so the authors seem to have fitted the DATE of each failure, not the interval between two (my inference).
(b) The paper does not say that each failure stopped the machine, nor exactly which waits are in the "repair time"; the records hold failure, arrival of the engineer and end of service.
Gradient is not a separate group in it. The best fit there is Weibull, not lognormal.
Paste in d-tail, before «داده واقعی، از دستگاهی دیگر»:
> «برای [MRI]{.ltr} یک گزارش از یک دستگاه یک بیمارستان در شانگهای داریم: ۹۹ خرابی در سه سال [@chu2022mriram]. میانگین زمان تعمیر ماژول [RF]{.ltr} در آن ۱۳۷ ساعت است. از توزیعی که نویسندگان برازش داده‌اند، میانه را حساب کردیم: حدود ۳۴ ساعت. میانگین چهار برابر میانه است. مقاله نمی‌گوید کدام خرابی‌ها کل دستگاه را از کار انداخته‌اند.»

Paste in the closing:
> «**آنچه نیافتیم.** نرخ خرابی و مدت تعمیر زیرسامانه‌ها را فقط برای یک دستگاه [MRI]{.ltr} یافتیم [@chu2022mriram]. تعداد خرابی‌ها و زمان‌های تعمیر آن را به کار بردیم، ولی نه میانگین زمان میان خرابی‌ها و دسترس‌پذیری چاپ‌شده را، چون با تعداد خرابی‌های همان مقاله نمی‌خوانند. برای ماژول گرادیان عددی نیافتیم.»

Change «برای MRI داده‌ای نیافتیم …» to «داده بزرگ‌تری از دستگاهی دیگر هم داریم: شتاب‌دهنده‌های پرتودرمانی». Also plan section «Sources» and self-tests if they repeat the claim.

**W2** `_67-i-spare.qmd` «هر سه ماژول باید برای سخت‌ترین محور طراحی شوند. دو تای دیگر قوی‌تر از نیاز و گران‌ترند.» For OUR machine this price hardly exists. Ch 31, table of the voltage budget:
2300, 2390 and 2250 V for x, y, z; ch 29: 369, 382, 366 µH. The hardest axis asks only 4 to 6 % more voltage, and the sheet of ch 31 (2600 V, 1300 A) serves all three. One kind is therefore not a sacrifice but
the natural choice; the reader should also learn that drawing A is the odd one. (That commercial cabinets commonly use equal axis amplifiers is from my memory, no source opened.) Paste:
> «- هر سه ماژول باید برای سخت‌ترین محور طراحی شوند. در دستگاه کاغذی ما این بها کوچک است: ولتاژ لازم سه محور ۲۳۰۰، ۲۳۹۰ و ۲۲۵۰ ولت است (@tbl-ch31-budget). اگر یک محور بسیار سخت‌تر از دو محور دیگر باشد، بها بزرگ می‌شود.»

## MISLEADING

**M1 The limit "about three days" and the 404 h hold only for a message that is never wrong.** `_67-j-answer.qmd` table 67.11 and the sentence after it, summary «اگر قطعه زودتر از حدود سه روز برسد …», ledger A-1344. The chapter itself says in e-name that messages can be wrong,
and that a wrong name for the gradient module is very expensive (132.5 h lost at a wait of 144 h). My values for all parts together:

| Message right | Naming recovers, h | Factory wait at which both are equal, days |
|---|---|---|
| 100 % | 404 | 3.1 |
| 95 % | 333 | 2.7 |
| 90 % | 261 | 2.3 |
| 80 % | 119 | 1.6 |

With 90 % the row «2 خرابی در ده سال» also changes its winner: one kind 300 h, naming 257 h. Paste after the table:
> «ستون «نام ماژول» پیامی را فرض می‌کند که هیچ‌گاه نادرست نیست. اگر فقط ۹۰ درصد پیام‌ها درست باشند، سود آن از ۴۰۴ به ۲۶۱ ساعت می‌رسد و مرز از ۳٫۱ به ۲٫۳ روز.»

Summary: «اگر قطعه زودتر از حدود سه روز برسد **و پیام خودآزمایی همیشه درست باشد**، نام بردن ماژول خراب پیش از سفر بهتر است.»

**M2 The model works around the clock, and this decides who is second.** A gradient failure needs 19 h of hands-on work after the part arrives; the model does it without a night. Travel and parts run on calendar time, but people work shifts: one maker's premium plan covers Monday to Friday, 8 to 21 h, response on site
"2 hours upon customer request where available" (Philips RightFit Uptime, dl/ph.pdf). Same hours, with hands-on work only in the shift (`cal.py`, failures at a random hour between 8 and 18 h, all days):

| Shift | A, h in ten years | one kind | naming (right / 90 %) | fans | access | settings | fast exchange |
|---|---|---|---|---|---|---|---|
| 24 h, 7 days (chapter) | 2226 | 750 | 404 / 259 | 132 | 67 | 65 | 15 |
| 8 to 21, Mon to Fri | 3384 | 755 | 496 / 315 | 263 | 90 | 65 | 15 |
| 8 to 18, every day | 2938 | 820 | 502 / 326 | 180 | 221 | 219 | 15 |
| 8 to 17, Mon to Fri | 3679 | 865 | 310 / 100 | 263 | 309 | 229 | 47 |

**The first place survives everywhere. «بهترین کار مکانیکی من فقط ۳ درصد شد» does not**: with one shift free access is 8 % and equal to a perfect self-test, because hours that push the work into the next day cost a whole night or weekend. Paste in `_67-j-answer.qmd` after the sensitivity table:
> «یک فرض دیگر هم هست: در حساب ما کار شب و آخر هفته متوقف نمی‌شود. اگر سرویس‌کار فقط از ۸ تا ۱۷ روزهای کاری کار کند، در محاسبه جداگانه‌ای «یک نوع ماژول» همچنان اول است (حدود ۸۷۰ ساعت)، ولی سود دسترسی آزاد از ۶۷ به حدود ۳۱۰ ساعت می‌رسد. چند ساعت کار کمتر گاهی یک شب یا یک آخر هفته انتظار را حذف می‌کند.»

(The coordinator should add this case to the companion before it is printed.) In f-reach add to the 3 %: «این سهم برای کار پیوسته و بدون شب است؛ @sec-ch67-j-answer نشان می‌دهد با یک شیفت کاری بیشتر می‌شود.»

**M3 «one change of the drawing» is three changes and a purchase; the strongest rival is not shown.** The 750 h need: one shape, settings in the module, one spare bought. The purchase alone, three spares for the three kinds without any new drawing, gives 725 h. A contract that delivers the gradient module in 30 h instead of 144 h gives **570 h**, more than naming, again without a new drawing.
Spares of supply, RF and board on the shelf give 589 h. «بیش از هر تغییر دیگر این فهرست» is true of the list only. Paste under the bar chart:
> «دو راه دیگر نقشه را عوض نمی‌کنند. خرید سه قطعه یدکی، یکی از هر نوع، ۷۲۵ ساعت برمی‌گرداند. قراردادی که ماژول گرادیان را در ۳۰ ساعت برساند، ۵۷۰ ساعت. سود نقشه این است که با یک خرید به جای سه خرید به همین ساعت‌ها می‌رسیم.»

**M4 `_67-h-plug.qmd` «پس تنظیم دوباره لازم نیست».** Derived from one criterion only, a length in a phantom. For a new gradient module other quantities decide: zero of the current sensor (ch 31: 0.3 A during 0.2 ms uses the whole limit of the ghost; the zero is measured and subtracted during tuning), delay of the axis, and the pre-emphasis, whose settings belong to the
coil and cryostat but are tuned with the amplifier in the chain. In diffusion the weighting goes with the square of the gradient: 0.2 % gives 0.4 % (small, but it is another criterion). Paste:
> «خطای ۰٫۲ درصدی فقط ۰٫۴ میلی‌متر می‌سازد. پس **برای این خواسته** بهره را دوباره تنظیم نمی‌کنیم، ولی باید آن را دوباره بسنجیم. این آزمون درباره صفر حسگر، تأخیر محور و پیش‌تأکید چیزی نمی‌گوید. هر کدام حد و سنجش خود را دارد (@sec-ch31-d-tolerance و @sec-ch31-g-field).»

**M5 Table 67.8 (what travels with the module) is too short for the claim «tuning in 1 h».** Add two rows:
> «| تأخیر ماژول | خود ماژول | در حافظه ماژول؛ پس از نصب روی محور سنجیده شود |»
> «| پیش‌تأکید و اثر آن بر محورهای دیگر | سیم‌پیچ و کرایوستات | در کابینت؛ پس از نصب سنجیده شود |»

And one sentence on what must be tested after an exchange between axes: «پس از تعویض، دست‌کم پاسخ حلقه جریان با سیم‌پیچ همان محور، صفر، بهره و علامت، تأخیر، پیش‌تأکید، زنجیره توقف و نشت آب آزموده می‌شود. فهرست کامل نیست.» With this the exchange is technically honest: the loop gain of ch 31 is set for 382 µH; at 366 µH g is 0.365 instead of 0.35, still far from the limit, so one module can serve all axes with stored L and R.

**M6 Accelerator data, two places.** `_67-d-tail.qmd`. (a) «همان پژوهش، در مرکزهای نیجریه، … بیشتر به انتظار برای قطعه و سرویس‌کار نسبت می‌دهد»: the paper discusses ONE machine (Enugu) and gives waiting for parts, waiting for engineers AND administration as reasons "including"; that history also holds vandalism, a fire and a change of ownership. It never says "mostly". Paste:
> «همان پژوهش برای یک دستگاه در نیجریه، انتظار برای قطعه، انتظار برای متخصص و کارهای اداری را از علت‌های ازکارافتادگی‌های بلند می‌شمارد.»

(b) The table is the group "LINAC" only; faults of the multileaf collimator stand in a second group of the same table (588 / 408 / 23 faults; 21.7 / 96.6 / 104.0 h), and imaging and positioning systems were left out. With the collimator: 3.2 % of the faults, 70 % of the hours. The message stays, the caption must say it: «خرابی‌های شش شتاب‌دهنده، بدون موازی‌ساز چندبرگی و سامانه‌های تصویربرداری». The rest agrees
with the preprint (4122, 666, 171; 119.1, 210.4, 965.4 h; means and medians; six machines, 7.5 years), and the transfer to MRI is honestly named as such.

**M7 Lesson g and the drawings are two different models.** Lesson g says tuning costs 13.7 h a year with 7 modules. The table of assumptions gives drawing A 7.5 h a year (9·1 + 6·4 + 5·6 + 4·3 = 75 h in ten years) and drawing B 1.0. Lesson g also ties the six connector failures to the number of modules, but A has the same modules and none of these failures. With B's stored settings the
tuning of the whole cabinet is far below 40 h, and the best number falls (10 h gives 3.4, as in the self-test): the two measures of the chapter compete, and the text does not say so. The argument (square root, flat minimum) is right, and 0.02 / 0.1 / 0.3 is an honest range; 0.1 a year per connector is high for a good power connector (engineering judgement). Paste at the end of the lesson:
> «این مدل جدا از @tbl-ch67-inputs است و ۴۰ ساعت تنظیم آن فقط برای نشان دادن دو روند برگزیده شده است. اگر عددهای تنظیم درون هر ماژول بماند، $a$ کوچک‌تر و بهترین تعداد ماژول کمتر می‌شود.»

**M8 Definition of maintainability is narrower than IEC.** `_67-a-parts.qmd`: «خرابی با چه سرعتی پیدا، برطرف و آزموده می‌شود». IEV 192-01-27: ability to be **retained in**, or restored to, a state to perform as required, under given conditions. Easy preventive work belongs to it, and ch 68 needs that. Paste:
> «**قابلیت نگه‌داری** ([maintainability]{.ltr}) این ویژگی نقشه است: در شرایط معین، دستگاه را چقدر آسان می‌توان آماده نگه داشت، یا پس از خرابی دوباره آماده کرد.»

## UNCLEAR

**U1 «فقط میانگین‌ها مهم‌اند» needs its conditions.** `_67-b-share.qmd`. The derivation is right (three very different distributions in my program: 0.9745, 0.9746, 0.9746). For the past it is an identity. For the future it needs finite, constant means AND many cycles; in one year with four failures the share scatters widely (next lesson: 43 to 457 h). Replace «یک شرط لازم است: میانگین‌ها ثابت بمانند» by
> «دو شرط لازم است: میانگین‌ها ثابت بمانند، و زمان آن‌قدر بلند باشد که خرابی‌های زیادی در آن جا بگیرد.»

**U2 One failure hides another.** The series formula assumes that a failure is seen at once. A bad connector or a dead spare that shows itself only at the re-test makes one long down time out of two failures. The scope section only says that failures do not happen together. Add after @eq-ch67-series:
> «خرابی نهفته هم در این حساب نیست: اگر خرابی دوم تا آزمون دوباره پنهان بماند، دو خرابی در یک ازکارافتادگی بلند جمع می‌شوند.»

**U3 Planned down time and the counting rule can now be given with sources.** The same Canadian report gives **28.9 h a year planned** (4 to 120 h, 115 sites), against 102.5 unplanned; the chapter leaves it out. A real contract text shows the rule in use: Philips, *Additional terms and conditions for uptime guarantee* (https://www.documents.philips.com/assets/20250519/b926d318d35a43328c5fb2e200b3e140.pdf): base hours are the contracted hours,
e.g. 9 h × 5 days × 52 weeks = 2340 h; down time starts when the customer reports; planned maintenance and cryogen filling do not count. In that basis the 223 h a year of A cannot be compared with a "99 %" at all. Paste in b-share, «عدد منتشرشده»:
> «همان گزارش برای نگه‌داری برنامه‌ریزی‌شده ۲۸٫۹ ساعت در سال می‌نویسد. قرارداد یک سازنده نمونه‌ای از قاعده شمارش است: فقط ساعت‌های زیر پوشش قرارداد، مثلاً ۲۳۴۰ ساعت در سال، شمرده می‌شود؛ شمارش با خبر دادن مرکز آغاز می‌شود و نگه‌داری برنامه‌ریزی‌شده جزو آن نیست [@philips2025uptime].»

It also gives exercise 4 its real answer.

**U4 «متن استانداردهای واژگان را نداشتیم».** The vocabulary IEC 60050-192 is free on Electropedia. The site refused my program (403), so I saw only search extracts: 192-01-27 (above), 192-06-01 maintenance = technical and management actions to retain in or restore to a state to perform as required, 192-05-13 = expectation of the operating time between failures, for repairable items only. The Persian «نگه‌داری» and «میانگین زمان کار میان دو خرابی» agree.
A fan that is thrown away is not a repairable item: IEC would say mean operating time TO failure. One clause in c-mean is enough: «برای قطعه‌ای که تعمیر نمی‌شود، نام دقیق‌تر «میانگین زمان کار تا خرابی» است.» From memory, not checked: IEC down time also includes preventive maintenance; the chapter excludes it openly, so say «در این فصل». IEC 60300-3-10 has a new edition 2.0 (July 2025); only its contents page is free. Reword: «تعریف‌ها را به زبان خود نوشته‌ایم؛ واژه‌نامه رسمی [IEC 60050-192]{.ltr} در [Electropedia]{.ltr} رایگان است.»

## WISH

**H1 Safety list in f-reach.** The section agrees with 31, 63 and 64: 2600 V, 41 kJ, isolation by reference, second person, no removal of guards, no waiting time given. Three lines are thinner than ch 64: the machine has TWO banks in series, which can stay charged separately; a big cabinet has more than one input; and a gradient water hose can carry voltage (@ge2011hoses in ch 64). Paste:
> «- جای قفل برای **هر** ورودی انرژی، نه فقط کلید اصلی؛
> - نقطه‌ای برای سنجیدن ولتاژ **هر** بانک خازن به‌تنهایی، بدون دست بردن به شینه‌ها؛ دو بانک سری ممکن است جداگانه پر بمانند (@sec-ch64-f-stored)؛»

Also: does the bank travel with the module? If yes, a module on the shelf or in a box is itself a capacitor that must be kept short-circuited by the maker's means. One question in the list is enough. Helium (ch 65) is not touched by work on this cabinet; one clause may say so.

**H2 Plausibility.** Four stops a year of one cabinet are not absurd beside 33 reported failures a year of the whole Shanghai machine; the 59 h of the RF module are modest beside its 137 h. A mean of 6 days for the gradient module fits a remote centre; where a maker has regional depots and expedited delivery it is long, and then naming wins (visit 4 h, parts 18 h, gradient 48 h: 270 against 212 h, so still one kind, but narrowly). Remote diagnosis is already sold with service contracts, so drawing A is a weak starting point. One sentence in the closing would do.

**H3 `_67-z-closing.qmd`, «چهار تغییر دیگر هیچ‌گاه … اول نشدند».** In my own 20 000 draws the better fans won once. «تقریباً هیچ‌گاه» is safe.

**H4 `_67-k-life.qmd`, demand «میانگین حداکثر ۷ ساعت».** A mean with long tails cannot be shown with one trial on the prototype. Add: «و با چند بار تکرار و به دست چند نفر سنجیده می‌شود.»

## References opened

| Key | Record | Claim |
|---|---|---|
| cadth2024cmiimri | right, full text | 102.5 h, 1 to 1500, 103 of 296 sites, "for all units", recall bias, 97.4 h a week, site over 1000 h (old unit, short staff): all right. Without the 1500 h site the mean is 89 h; Ontario 46, British Columbia 225: a ready example for d-tail |
| wroe2020linac | right, preprint v2 | table right; see M6 |
| bovaird1961lognormal | right, abstract (IDEAS) | «توصیف می‌شوند» right; the paper speaks of DOWN times of electronic equipment, the text of repair times: write «زمان‌های ازکارافتادگی» |
| fda2010gradientcables | right, Z-1424-2011, started 9 November 2010, 3105 units | right. The reason really is cut off in the database ("images m"); the text rightly does not complete it |
| fda2015spacer | right, Z-2339-2015 | right: 82 units, X amplifier, left-right flip, wrong annotation |
| fda2018reinstall | right, Z-0110-2019, started 7 June 2018, 5200 units | right |

More data on MRI down time: CADTH/CDA-AMC 2022, *The Relationship Between Equipment Downtime and Types of Maintenance Service Agreements* (cda-amc.ca, opened): 88 MRI sites, 81 h a year with full vendor contract (52 h without five sites that share one mobile unit), 85 h with in-house service; also 50 h a year per CT and MRI unit in 2019-2020. It supports the sentence that averages are pulled by a few.
Web pages of maintenance-software sellers with shares per subsystem give no source: do not use.

## What was dropped from the old chapter

Rightly dropped: prices, "10 to 15 years", the mixed fleet and machine optimum, (m+1)/2, "5 gauss". Found in the old text of 68 to 72: Weibull and intervals (68), failure trees and RPN (70), repair entry (71), Poisson stock, service level, obsolescence, decommissioning (72). 72 still has the three kinds of availability (inherent, operational). **Not found in 68 to 72, by a word search:**
1. **Tolerances for interchange**: a module fits every place only if the chain of dimensions is controlled (ch 51). One sentence with that reference belongs to i-spare.
2. **Human factors as such** (light, posture, weight, reading a label): only two lines remain in f-reach. Enough if 71 takes it over; put it on the list for 71.
3. **Budget of down time**: dividing an allowed number of hours among the parts. The demand in k-life almost does it; one worked line would close it.

## Not checked

Definitions of down time, repair and mean down time on Electropedia (403); the texts of IEC 60300; full text of Bovaird; the published version of Wroe (I read the preprint). The Shanghai medians are my calculation from printed parameters, not printed values. The shift model is a simple one (random start, no holidays). I did not run the companion program or its tests. Of the neighbours I read parts of 31, 62, 63 and 64 and searched 29, 30, 35, 50, 51, 52, 54, 55, 57 and 65; the new versions of 68 to 72 do not exist yet, so the search was in their old text. I looked at the printed pages 19 to 42 only as contact sheets.
