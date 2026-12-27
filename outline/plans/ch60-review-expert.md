# Chapter 60: review by the expert (statistical process control, MRI medical physics)

Counts: WRONG 4, MISLEADING 7, UNCLEAR 4, WISH 5. My programs (nothing imported from the companion): `_render/review-ch60-expert/own.py`, `cover.py`, `sel.py`, `rate.py`. Sources opened on 2026-12-24 are in `dl/` there.

## Verdict on the arithmetic
Recomputed by simulation and confirmed: scatter 1.96 %; limits 94 and 106; running sums 6.4 (day 26), 0 (day 36), 11.5 (day 42); all of @tbl-ch60-rules within simulation error; @tbl-ch60-baseline; @tbl-ch60-repeat; @tbl-ch60-many; fixed against moving baseline (36 against 95 days, 14 % without an alarm; printed 35, 94, 14 %); @tbl-ch60-adjust (all 12 cells within 0.01); drop 3.1 %; cable test 2.3 ± 0.56; delay 7.4 readings, 80 % between 3 and 11; autocorrelation 0.5 gives 5.0 false alarms a year. Independent check of the day: a likelihood for one change point, with free means and all 60 days, gives day 37 as most probable and 98 % for days 34 to 42. The answer of the story is sound. The faults are in what some numbers are said to mean, in the test of the cause, and in safety.

## WRONG

**W1 (WRONG)** `_60-z-closing.qmd:138` and ledger A-1202. Now: «از حدود ۳۷۰ هزار سری یکی چنین است».
Problem: 372,590 is the waiting time until the FIRST hit, one single draw. It is not the rate.
How I know: `rate.py`, same conditions, 2 million baselines and 4 million remainders (3412 hits): one in about **106,000** (statistical error about 2 %, and somewhat more from the baseline part). The first hit came late by chance; that happens in about 3 % of searches. In a chapter about chance this is the kind of slip readers should learn to see. My programs also show where the rarity comes from: rounded baseline 1.1 %; one lone point in the wanted days 0.2 %. The two conditions that favour the METHOD (alarm on days 41 to 47, estimate within 4 days) are met together by 36 % of series.
Paste: «برنامه سری‌ها را یکی پس از دیگری ساخت و سری شماره ۳۷۲٬۵۹۰ نخستین سری با همه این شرط‌ها بود. این عدد طول یک جست‌وجوست، نه احتمال. شمارش جداگانه نشان می‌دهد از هر حدود ۱۰۰ هزار سری یکی چنین است. بیشتر این کمیابی از گرد بودن مبنا و جای نقطه تنها می‌آید. دو شرطی که به سود روش‌اند، یعنی هشدار بین روز ۴۱ و ۴۷ و خطای حداکثر چهار روز، با هم در حدود ۳۶ درصد سری‌ها برقرارند.»
Correct the ledger and the line printed by `scene.py` («one in about»).

**W2 (WRONG)** `_60-z-closing.qmd:82`, answer 1 of lesson j. Now: «کابل علت نیست، یا سهم آن کوچک است».
Problem: it contradicts answer 1 of lesson i («جدا کردن کابل می‌تواند خرابی را موقتاً درست کند و نشانه را از بین ببرد»). The first unplugging can heal the contact. A difference near zero then acquits a cable that WAS the cause. With a healed contact the rule (more than 1.1) finds the cable in only 2.5 % of tests.
Paste: «پاسخ ۱: در زمان آزمایش، دو کابل فرق مهمی نداشتند. دو توضیح می‌ماند: کابل علت نبود، یا جدا و وصل کردن، تماس بد را درست کرد. عدد کابل قدیم این دو را جدا می‌کند: اگر هنوز حدود ۹۷ است، علت جای دیگری است و گام بعد، آزمایش با بطری دوم است. اگر به ۱۰۰ برگشته است، تماس همچنان مظنون است.»

**W3 (WRONG)** `_60-j-answer.qmd:55`. Now: «عدم قطعیت این مانده حدود ۰٫۷ درصد است».
Problem: 0.7 is $\sqrt{0.41^2+0.56^2}$. The drop is measured against the baseline mean, which has its own uncertainty $2/\sqrt{20}=0.45$. All three give **0.8**. The conclusion stands (0.5 is less than 0.8).
Paste: «عدم قطعیت این مانده حدود ۰٫۸ درصد است: ۰٫۴۱ از میانگین روزهای ۳۷ تا ۶۰، ۰٫۴۵ از میانگین مبنا و ۰٫۵۶ از آزمایش کابل. پس دلیلی برای جست‌وجوی علت دوم نداریم.»
Same omission in line 11: against the baseline, the uncertainty for the 18 later days is $\sqrt{0.47^2+0.45^2}=0.65$, not 0.5; the drop is still almost 5 times that. Paste there: «میانگین آن‌ها ۹۶٫۹ است، یعنی ۳٫۱ کمتر از مبنا. عدم قطعیت این اختلاف، با سهم مبنا، $\sqrt{4/18+4/20}=0.65$ است.»

**W4 (WRONG)** `_60-h-few.qmd:31`. Now: «تعدادی از عنصرها را از کار انداختند و فانتوم کالج رادیولوژی آمریکا را آزمودند».
Problem: the authors switched nothing off. They removed elements from the raw data during reconstruction with the maker's software, and name this as a limitation (full text, sections 2 and 4). Even with 4 of 18 removed, uniformity and SNR failed in only 66.7 % of the images (their table 4). The bib note «coil elements switched off» is wrong too.
Paste: «پژوهشگران داده خام یک سیم‌پیچ ۱۸ عنصری را گرفتند و هنگام بازسازی، داده بعضی عنصرها را کنار گذاشتند تا خرابی آن‌ها را شبیه‌سازی کنند. آزمون‌های فانتوم کالج رادیولوژی آمریکا فقط وقتی خرابی را نشان دادند که دست‌کم ۴ عنصر حذف شده بود؛ آن هم با اصلاح روشنایی خاموش، و نه در همه تصویرها [@adjeiwaah2020sensitivity].»

## MISLEADING

**M1 (MISLEADING, safety)** `_60-b-limits.qmd:28` and `_60-i-alarm.qmd:36`. Now: «دستگاه عوض شده است و هنوز برای کارش کافی است؛ وقت جست‌وجو هست»; the use of the machine «به حد پذیرش … برمی‌گردد، نه به حد هشدار».
Problem: the cause found at the end is a bad contact in a RECEIVE COIL CABLE. In a clinical array the current that takes the loop out of resonance during transmission depends on the same cable and connectors (@sec-ch34-h-protect: the active trap depends on cable, connection and machine; a resonant loop can burn). An SNR 10 above the acceptance limit says nothing about that. A technologist who carries the table over keeps scanning people with a suspect coil. Ch 68 already forbids use of a cable with a cracked jacket or bent pin.
Paste at the end of the section «دستگاه در این مدت کار کند؟», as a warning box:
«**نسبت سیگنال به نوفه خوب، سیم‌پیچ مشکوک را ایمن نمی‌کند.** در دستگاه بالینی، حفاظت سیم‌پیچ گیرنده هنگام پالس هم به کابل و اتصال آن وابسته است (@sec-ch34-h-protect). تماس بد ممکن است هم سیگنال را کم کند و هم این حفاظت را، و سیم‌پیچ می‌تواند بیمار را بسوزاند. پس وقتی سیم‌پیچ، کابل یا اتصال آن مظنون است، همان لحظه از کار با انسان کنار گذاشته و برچسب زده می‌شود، حتی اگر همه عددها بالای حد پذیرش باشند. فقط فرد مجاز، پس از بررسی، آن را برمی‌گرداند.»
Row 2 of the table: «دستگاه عوض شده است. این عدد هنوز برای کارش کافی است؛ اگر علت احتمالی به ایمنی مربوط نیست، وقت جست‌وجو هست».

**M2 (MISLEADING, safety)** `_60-i-alarm.qmd:5-8`. The stop box is right and stands before the steps. Three gaps. (a) It comes in the ninth lesson, although danger can appear on any morning; the warning at the start of the chapter does not mention it. (b) Signs of the daily test itself are missing: warm cable or coil, tingling on touch, water, oxygen alarm. (c) It says step away, but not first stop the scan, nor who may allow use again. ACR's page says that if use poses imminent danger, the physicist must act immediately to preclude use.
Paste: «بوی سوختگی، دود، جرقه، صدای نامعمول، سیم‌پیچ یا کابل داغ، عایق شکسته، حس برق‌گرفتگی هنگام دست زدن، آب روی زمین، بخار یا نشت گاز، یا هشدار اکسیژن: آزمون همان لحظه متوقف می‌شود، هر عددی که روی نمودار باشد. به چیزی دست نزنید، دور شوید و طبق دستور همان مرکز عمل کنید. با بخار یا هشدار اکسیژن، همه بی‌درنگ اتاق را ترک می‌کنند. دستگاه تا اجازه فرد مسئول دوباره به کار نمی‌رود. تکرار آزمون برای «مطمئن شدن» درست نیست.»
Add to the first warning box of the chapter: «اگر در آزمون روزانه نشانه خطر دیدید، عدد مهم نیست: کار را متوقف کنید (@sec-ch60-i-alarm).»
(Signs in (b) are from my professional knowledge, not from an opened document; compare with chapters 64 and 65.)

**M3 (MISLEADING)** `_60-d-sum.qmd:56`, `_60-j-answer.qmd:9`. Now: «در ۹۰ درصد سری‌ها … پس اگر برآورد ۳۷ باشد، روز درست بین ۳۴ و ۴۴ است».
Problem: the 90 % holds only when mean and scatter are known exactly, the drop is exactly 2.5 %, and series with an earlier false alarm are left out. The group knows none of these. Unselected series, 40,000 each:

| Case | Interval contains the true day |
|---|---|
| known baseline, valid alarm | 91 % |
| 20-day baseline, valid alarm | 87 % |
| 20-day baseline, every alarm counted | 82 % |
| the same with day-to-day correlation 0.3, every alarm counted | 69 % |
| drop 2 % or 1.5 % instead of 2.5 %, 20-day baseline, valid alarm | 74 %, 57 % |

With a 20-day baseline the error runs from 9 days early to 4 days late, not from 7 to 3. In the printed series the alarm follows the estimate by 5 days; for such series the interval holds in 93 %. So the printed answer may stay; the claimed confidence needs its conditions.
Paste after the interval: «این ۹۰ درصد سه شرط دارد: مبنا دقیق معلوم باشد، افت همان ۲٫۵ درصد باشد و هشدار بی‌دلیلی پیش از تغییر نیامده باشد. با مبنای ۲۰ روزه و شمردن همه هشدارها، بازه در حدود ۸۲ درصد سری‌ها روز درست را در بر دارد. برای افت کوچک‌تر، این درصد کمتر است. پس بازه را «به احتمال زیاد» بخوانید، نه «حتماً».»

**M4 (MISLEADING)** `_60-j-answer.qmd:11` (and `:7`). Now: «مجموع انباشته در دستگاه سالم به طور میانگین هر ۴۶۵ خواندن یک بار هشدار می‌دهد».
Problem: this holds for an exactly known baseline; the group has 20 days. Chance of at least one false alarm within the 40 healthy readings: running sums 7 % (known) but **25 %** (20-day baseline); both rules together 16 % and **35 %**. The text answers «can this be a false alarm?» with the favourable number. The argument that follows (18 later days) is good and carries the conclusion.
Paste: «با مبنای دقیق، مجموع انباشته در دستگاه سالم هر ۴۶۵ خواندن یک بار هشدار می‌دهد. مبنای ما از ۲۰ روز آمده و دقیق نیست. با چنین مبنایی، در حدود یک‌چهارم دستگاه‌های سالم ظرف ۴۰ روز دست‌کم یک هشدار بی‌دلیل می‌آید. پس این هشدار به‌تنهایی کافی نیست. ولی پس از هشدار هم روزهای بیشتری داریم.»

**M5 (MISLEADING)** `_60-h-few.qmd:19`. Now: «پنج عدد، با حد سه انحراف معیار، سالی ۳٫۴ هشدار بی‌دلیل دارند».
Problem: the group does not use that rule; it uses the double rule of lesson e, 1.1 a year per number. Five numbers: about **5.6** a year with an exact baseline. With 20-day baselines the mean is 3.8 per number (median 2.1), so about **19** a year for five. That is more than the «سیزده» with which lesson c condemns the plan of twenty numbers.
Paste: «گروه برای هر عدد قاعده دوگانه را به کار می‌برد. پنج عدد، با مبنای دقیق، سالی حدود ۵٫۵ هشدار بی‌دلیل دارند. با مبنای ۲۰ روزه، میانگین به حدود ۱۹ می‌رسد، چون بعضی مبناها حدی بیش از اندازه تنگ می‌سازند. پس گروه پس از ۴۰ روز سالم، مبنا را یک بار با همه این روزها از نو می‌سازد و تاریخ آن را می‌نویسد.»
The last sentence is a proposal. It also needs one clause in lesson a, which now allows a new baseline only after a known change: «یک استثنا هست: کامل کردن مبنای نخست، با تاریخی که از پیش تعیین شده باشد.»

**M6 (MISLEADING)** Independence. The condition appears only in exercise 8, the scope list and one table cell. Lessons c, d and e build all prices on it; a reader of the main text never learns what fails.
Real data exist among the chapter's own references: Poojar et al. did NOT move phantom or scanner, and SNR still fell through the day, with session means 22.4, 22.05 and 21.6 as the room warmed. Their 5 % is therefore neither independent nor caused by placing the phantom. Two running sums, exact baseline: 0.54 false alarms a year at correlation 0; 1.0 at 0.1; 1.7 at 0.2; 2.6 at 0.3; 5.0 at 0.5. Twenty days cannot settle it: the correlation of successive baseline days in the story is 0.17, with an uncertainty of about 0.22. I found no published daily MR series with a stated autocorrelation; do not claim one.
Paste at the end of lesson e, before the key idea: «**شرط پنهان: روزها مستقل باشند.** همه عددهای این درس فرض می‌کنند خواندن امروز از خواندن دیروز خبر ندارد. اگر اتاق چند روز پیاپی گرم بماند، عددهای این روزها با هم کم می‌شوند و مجموع بالا می‌رود، بی‌آنکه دستگاه عوض شده باشد. اگر هر روز ۳۰ درصد انحراف روز پیش را نگه دارد، هشدار بی‌دلیل مجموع از ۰٫۵ به ۲٫۶ در سال می‌رسد؛ با ۵۰ درصد به ۵. این خیالی نیست: در یک دستگاه ۰٫۰۵ تسلا، با فانتومی که جابه‌جا نشد، نسبت سیگنال به نوفه از صبح تا عصر و با گرم شدن اتاق کم می‌شد [@poojar2023repeatability]. پس آزمون را هر روز در یک ساعت انجام دهید و دما را هم بنویسید.»

**M7 (MISLEADING)** `_60-j-answer.qmd:39-51`, the test of the cause.
Separated well: bottle and its place (untouched), room temperature and slow drift (alternation), person and software (the same throughout). Not separated: (a) cable from its two connectors, which the text admits; (b) the contacts on the coil and preamplifier side, which are remade at every exchange; (c) a new cable that is simply better than the old one ever was; (d) the act of reconnecting. The simulation gives the old cable exactly 2.5 % loss in all 20 connections. A real bad contact changes at every connection, or heals. If its loss scatters by 2 points, the uncertainty of the difference grows from 0.56 to 0.7.
Order: strict alternation removes slow drift; a random order also removes any effect with the same rhythm. Forty connections also wear the connector.
The level of the old cable (97.8, still low) and of the new one (100.1, as the baseline) rejects (c) and (d). The text prints both and does not use them.
Paste after the table: «اختلاف به‌تنهایی کافی نیست؛ شاید کابل تازه فقط از کابل قدیمِ سالم هم بهتر باشد. دو عدد جدول این را روشن می‌کنند: کابل قدیم هنوز نزدیک ۹۷ است، همان سطح پایین روزهای آخر، و کابل تازه به ۱۰۰، سطح مبنا، رسیده است. آنچه این آزمایش جدا نمی‌کند خود کابل از دو سر آن است. تماس بد واقعی هم در هر بار وصل کردن مقدار دیگری دارد و ممکن است با همان بار اول درست شود. به همین دلیل پیش از جدا کردن کابل، چند خواندن در همان وضع می‌گیریم.»

## UNCLEAR

**U1 (UNCLEAR)** The selected series (question 2). It is an honest teaching example: the seed, all conditions and the true day are printed, and `_60-j-answer.qmd:63` says it was chosen. But the reader meets the result in lesson d and the opening, without a word of this. It is not said that SUCCESS was one of the conditions (estimate within 4 days). Typical unselected series, same machine, own simulation of the full scene: a lone healthy point outside the limits on days 21 to 35 in 11 %; estimate within 3 days in 71 % and within 4 days in 76 % of ALL series; alarm before the change 5 to 6 %.
Paste in lesson d after «بین روز ۳۴ و روز ۴۲»: «این سری را برای آموزش انتخاب کرده‌ایم و یکی از شرط‌ها این بود که روش در آن خوب کار کند. در سری‌های انتخاب‌نشده، برآورد در حدود سه‌چهارم موردها حداکثر چهار روز خطا دارد.»

**U2 (UNCLEAR)** `_60-k-programmes.qmd:7-8`, who does what after a bad result. The row «بازنگری ۲۰۲۵» is right for the page (last entry 21 March 2025, only links). But the page takes its minimum frequencies and methods from the **2015** manual; the reader should know that. The page also gives the action, which the chapter omits.
Paste below the table: «روش و حداقل فاصله آزمون‌ها در این برنامه هنوز از راهنمای کنترل کیفیت ۲۰۱۵ کالج می‌آید. تقسیم کار چنین است: کارشناس تصویربرداری آزمون هفتگی را انجام می‌دهد؛ فیزیک‌دان پزشکی یا متخصص تشدید مغناطیسی مسئول برنامه است و سالانه آن را ارزیابی می‌کند، با فاصله حداکثر ۱۴ ماه؛ عدد بیرون از حد کنترل به اقدام اصلاحی و ثبت آن نیاز دارد؛ و اگر کار با دستگاه خطری فوری دارد، فیزیک‌دان باید بی‌درنگ جلوی استفاده از آن را بگیرد [@acr2025mriqc].»

**U3 (UNCLEAR)** One wording for «هشدار بی‌دلیل» in 60 and 69 (question 9). The two chapters watch for different events: a lasting change (60), a coming failure (69). The same alarm can be right in 60 (cable changed) and false in 69 (no failure near). One definition with a slot:
- Glossary and both chapters: «**هشدار بی‌دلیل**: هشداری که داده می‌شود، در حالی که رویدادی که قاعده برای یافتن آن ساخته شده رخ نداده است.»
- Chapter 60, `_60-c-point.qmd:15`, add: «در این فصل آن رویداد، تغییر دستگاه است.»
- Chapter 69, `_69-b-limit.qmd:13`, add: «در این فصل آن رویداد، خرابی نزدیک است. پس هشداری که تغییری واقعی ولی بی‌خطر را نشان می‌دهد، در @sec-ch60 درست و در اینجا بی‌دلیل است.»

**U4 (UNCLEAR)** `_60-g-adjust.qmd:35` and the key idea. Right as a comparison of «every day» with «never». Missing condition: adjusting by the FULL difference is seldom best. My simulation, true error in mm:

| Daily step | never | every day, full | every day, a part |
|---|---|---|---|
| 0.1 | 0.55 | 0.51 | 0.23 (20 %) |
| 0.3 | 1.67 | 0.58 | 0.45 (50 %) |

Paste below the table: «راه میانه‌ای هم هست: تنظیم به اندازه بخشی از اختلاف. برای قدم ۰٫۳ میلی‌متر، نصف اختلاف خطا را به ۰٫۴۵ می‌رساند، کمتر از هر سه ستون جدول. برای دستگاه ثابت، هر تنظیمی خطا می‌سازد.»
The lesson on temperature correction is right and has its conditions (relation from healthy data, thermometer at the right place, keep the raw number). Over 3000 repeats the fit on all days gives a slope of −2764 ± 20 and leaves 204 ± 37 of the 600 Hz, so the printed 180 is typical.

## WISH

**S1** Two running sums and a likelihood agree on the day. One sentence in the section on tools: a second method, which uses all 60 days and no allowance $k$, also gives day 37.

**S2** `_60-z-closing.qmd:139`: the NIST table (page 6.3.2.3.1) prints 30.0 for a change of $0.5s$ with $h=5s$. The correct value is 38.0 (my simulation 38.9 ± 0.4, the companion's exact chain 38.0). `test_ch60.py` silently skips this row. Paste: «یک خانه آن جدول، تغییر $0.5s$ با $h=5s$، عدد ۳۰٫۰ را دارد؛ حساب ما ۳۸ می‌دهد و آن را غلط چاپی می‌دانیم.»

**S3** Table of programmes, state at the end of 2026: IEC 62464-2 (2010, only names of pulse sequences, no quality test) was **withdrawn on 2022-12-30** (IEC webstore). IEC 62464-1:2018 is in force, stability date 2028; its scope explicitly wants frequent, quick, automated tests of a few sensitive parameters with trend analysis, and prescribes no preferred constancy method. That supports this chapter; paste: «این استاندارد برای آزمون پایداری روش واحدی را ترجیح نمی‌دهد. بر آزمون‌های سریع، پرتکرار و خودکار چند کمیت حساس و بر دنبال کردن روند تأکید می‌کند.» NEMA MS standards are methods without a schedule; chapter 59 says so.

**S4** One line for radiotherapy: AAPM Task Group 284 has daily, monthly and annual tests for MR simulators (seen through a comparison paper, PMC9359023, not the report itself). Without it the reader may think weekly is the densest published plan.

**S5** `_60-b-limits.qmd:40`: Peltonen et al. is open access; the authors say daily OR weekly phantom checks. «شش ماه آزمون» is right.

## References: record against claim
| Reference | Opened | Result |
|---|---|---|
| nist_ehandbook_cusum | pages 6.3.1, 6.3.2, 6.3.2.3, 6.3.2.3.1 | Shewhart in the 1920s, $k$ half the shift, $h$ 4 or 5: supported. Table: see S2 |
| peltonen2020variations | abstract | supported |
| poojar2023repeatability | full preprint | CV 4.9 % and 10.6 %, ten days, three sessions: supported; phantom not moved: see M6 |
| adjeiwaah2020sensitivity | full text | see W4. Its 3 s limits come from two sessions of six scans, the practice lesson a warns against |
| ljungberg2025unity | full text | 17 sites, −0.0014 MHz/°C with one intercept per site, p = 0.244 when pooled, software effect, internal thermometer: supported |
| acr2025mriqc | full page | weekly and annual lists supported; see U2 |
| acraapm2024performance | text searched, not read through | annual evaluation, documented analysis for trends: supported |
| aapm100_2010 | text searched, not read through | daily centre frequency during acceptance: supported |
| iec62464_1_2018 | catalogue page | supported |
| zhang2021hcmr | abstract | 49 % over 40 months: supported. The clause «علت، پیر شدن خود فانتوم بود» matches the abstract |

## Not checked
- The 2015 ACR manual, IEC 62464-1 itself, AAPM TG 284 and the full text of Peltonen and Zhang were not opened. Whether AAPM has replaced Report 100: one search found no successor; that is not proof.
- No published daily SNR series with autocorrelation or normality was found; one MR-Linac paper (PMC12145638) reports normality tests only in a supplement I did not open.
- The daily scatter caused by placing the bottle (0.8 %) is an assumption of the book; I have no measurement to compare it with.
- Effect of non-Gaussian tails on the run lengths was not simulated.
- Print: only 8 of the chapter's pages were looked at, for figures. Chapters 57, 59, 68 and 69 only where chapter 60 leans on them.
- `_first_draft` was not compared item by item.
