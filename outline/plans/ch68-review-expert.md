# Chapter 68: review by the expert (reliability, cryogenics, service of MRI magnets)

**Counts: WRONG 4, MISLEADING 8, UNCLEAR 3, WISH 5.** Own programs: `_render/review-ch68-expert/m.py`, `c.py` (nothing imported from the companion); downloads in
`_render/review-ch68-expert/dl/`.

**The model is right.** By incomplete gamma function instead of numerical integration, and by the renewal of parts one by one, I get every printed number that I tried: 52 / 8 / 55 / 127
failures, 28.1 / 10.2 / 34.4 h, best age 12.9 months (10.15 h), 56.2 / 44.6 / 38.3 / 22.2 h, all rows of @tbl-ch68-other, @tbl-ch68-ten, @tbl-ch68-window, 0.5 W, 18 mW a month, 30 months,
34 days, 33.7 L, all examples and exercises. The faults are in what is made of the numbers around cooling, in the safety rows of the table, and in published material that was missed.

## WRONG

**W1 The race against the factory part starts from a full tank; the tank of the story is at 70 %.** `_68-h-stop.qmd` table race, the paragraph after it; summary «10 روز یا 3.5 h».
Lesson g says the level is «۷۰ درصد، مثل سال پیش», example 3 says 72 to 70 %. 70 % of 1500 L is 1050 L; with the 500 L floor of ch 25 only 550 L are usable, not 1000. With the same 98 L a day:
**5.6 days, less than the 6.5 days (156 h) of the factory part.** So for the magnet of this very chapter the answer is not «شاید» but «نه», with the middle assumption, not only at the low end. Ch 25 says it
itself («۱۰۰۰ لیتر … ۵ روز می‌ماند»). The five-day contract of ch 25 then has only half a day to spare, without the hours of the work. Paste after «این شرط را باید پیش از خرابی، در قرارداد، تأمین کرد.»:
> «این ده روز از مخزن **پر** آغاز می‌شود. مخزن ما در ۷۰ درصد است: ۱۰۵۰ لیتر، که ۵۵۰ لیتر آن قابل استفاده است. با همان ۹۸ لیتر در روز، ۵٫۶ روز می‌ماند و قطعه کارخانه، پس از ۶٫۵ روز، دیر می‌رسد. پس سطح هلیوم نشانه سلامت سردساز نیست، ولی می‌گوید پس از خرابی چقدر زمان داریم. اگر قطعه به‌موقع نرسد، متخصص سازنده جریان آهنربا را پیش از رسیدن به کمترین سطح، کنترل‌شده پایین می‌آورد (@sec-ch25-j-hold).»

Table row: «حمام پر، 1000 لیتر قابل استفاده»; new row: «همان حمام در ۷۰ درصد، 550 لیتر قابل استفاده | حدود 5.6 روز | می‌رسد | نمی‌رسد». Self-test 2 and summary: name the level. Fig. wait: caption «حمام پر».

**W2 «فاصله هر ردیف را سازنده همان دستگاه می‌نویسد» is false for the row where it matters most.** `_68-i-calendar.qmd`, caption of tbl-ch68-calendar. MHRA 2026, 6.2.4 (opened): "MRI vendors are not usually responsible for the maintenance of
quench pipes and do not routinely check them during planned preventive maintenance"; the external part "should be visually checked annually as part of the MR safety audit". A reader who trusts the caption believes that the maker looks after the pipe: exactly the hidden failure of ch 65.
Same guide, 6.2.6: oxygen monitors "labelled and checked annually". Paste in the caption: «… فاصله‌ها در آن نیامده است: برای قطعه‌های دستگاه، سازنده آن‌ها را می‌نویسد؛ برای لوله تخلیه و اکسیژن‌سنج، خود مرکز مسئول است.»
Paste below the table:
> «دو ردیف را معمولاً هیچ سرویس‌کاری خودبه‌خود نمی‌بیند. راهنمای بریتانیا می‌نویسد سازندگان [MRI]{.ltr} معمولاً مسئول نگه‌داری لوله تخلیه نیستند و در بازدیدهای دوره‌ای خود آن را وارسی نمی‌کنند [@mhra2026mri]. همان راهنما می‌خواهد بیرون لوله هر سال دیده و اکسیژن‌سنج هر سال وارسی شود. مرکز باید برای هر کدام یک مسئول با نام و یک تاریخ داشته باشد. آنچه باید دیده شود در @tbl-ch65-new است؛ خود بازدید کار خدمه صلاحیت‌دار است.»

**W3 The emergency magnet-off unit is missing from the table and the text says only that nobody may test it.** `_68-f-check.qmd` «دکمه خاموش کردن اضطراری میدان را اما هیچ‌کس نباید برای آزمایش بزند». True for the button, but as it stands the most dangerous hidden failure of the
machine has no check at all. Ch 24 (j-button) and ch 65 (tbl-ch65-new) both demand a periodic test of the unit and its connection by the maker's method, because it was found disconnected at some sites [@medsafe_ge_mru]. Also missing: power-off button, door switches and other interlocks, backup supply of alarms. Replace by:
> «دکمه خاموش کردن اضطراری میدان را هیچ‌کس نباید برای آزمایش بزند. ولی واحد پشت آن هم می‌تواند خرابی نهفته داشته باشد: در برخی مراکز به آهنربا وصل نبود. خدمه سازنده اتصال، باتری و گرم‌کن آن را با روش خود، بدون کوئنچ، می‌آزمایند (@sec-ch24-j-button). تاریخ این آزمون باید در دفتر باشد.»

Two rows for the table: «واحد خاموش کردن اضطراری میدان | آزمون خرابی نهفته، فقط خدمه سازنده | اتصال، باتری، گرم‌کن؛ بدون زدن دکمه | @sec-ch24-j-button» and «دکمه قطع برق، کلید درها، منبع پشتیبان هشدارها | آزمون خرابی نهفته، افراد مجاز | پاسخ واقعی در آزمون دوره‌ای | @sec-ch62-e-interval».

**W4 «آنچه نیافتیم» and «ما پژوهشی نیافتیم …» : published material exists.** `_68-z-closing.qmd`, `_68-e-harm.qmd`, `_68-g-head.qmd`, plan. The narrow sentence (no curve of failure rate of MRI cold heads against age) stays true: I found none either. But:

| Record | What it gives | How far I read it |
|---|---|---|
| Chan P. (GE Medical Systems), *Method and system for modeling of magnet cryogen cooler systems*, US patent 7,515,973 B2, 2009 (filed 2003), https://patents.google.com/patent/US7515973B2/en | **Heater of the vessel as the sign, with a warning time.** In its example model the heater is on about 20 % of the time; when it falls below 10 %, failure of the cold head is likely about one month later. Pressure about 4.0 psi | full text |
| Wang B., Fedele J., Pridgen B. et al., *Evidence-Based Maintenance: Part II: Comparing Maintenance Strategies Using Failure Codes*, J Clin Eng 2010; 35(4): 223-230, doi 10.1097/JCE.0b013e3181f6b80b | **Comparison of maintenance strategies on medical devices.** More than 62 000 work orders, 8 hospitals, almost 2 years, 7 kinds of equipment: "no prominent differences" between different frequencies, sampling and run-to-failure; scheduled replacement of wearable parts was outside the study | record in Crossref; abstract ONLY as quoted by a search engine, page and full text closed to me. Not a before/after study, and I could not see whether imaging is among the 7 |
| Manso Jimeno M. et al., review of MRI magnets, arXiv 2205.08918 (already `manso2022accessible`) | "average cold head lifespan is 4-5 years for a new system and 3-4 years for a refurbished system" | full text; its source is a web page of a parts dealer (Block Imaging, 2020), no data |
| Ultrasound scanners after predictive maintenance, doi 10.4103/JMU.JMU_13_18 (2018), PMC6029188 | 5 scanners, 108 failures, 2013 to 2016; fewer breakdowns each year, not significant against quality-assurance time (P = 0.12); no period before | abstract |
| Ye C. et al., Front Artif Intell 2026; 9: 1791935 | two campuses in parallel, 830 and 849 devices, 2025: fewer failures with a new way of setting priorities | abstract |

For lesson g the patent is the best find: a published warning time for exactly the sign that the lesson teaches. It is an example in a patent, not a measured distribution. Paste in g-head after the reasons for 0.2 W:
> «آیا نشانه واقعاً مهلت می‌دهد؟ یک ثبت اختراع از سال ۲۰۰۹ مثالی دارد: گرم‌کن مخزن به طور معمول ۲۰ درصد زمان روشن است. اگر این نسبت از ۱۰ درصد کمتر شود، خرابی سر سرد حدود یک ماه بعد محتمل است [@chan2009cooler]. این مثال یک مدل است، نه آمار منتشرشده؛ ولی کاهش آن بسیار تندتر از خط یکنواخت ماست.»

Paste in e-harm instead of «ما پژوهشی نیافتیم …» (only if the coordinator can open the abstract):
> «یک پژوهش در ۸ بیمارستان بیش از ۶۲ هزار برگه کار را برای ۷ نوع دستگاه پزشکی بررسی کرد. میان بیمارستان‌هایی که کم یا زیاد بازدید می‌کردند، و حتی آن‌هایی که فقط پس از خرابی تعمیر می‌کردند، تفاوت برجسته‌ای پیدا نشد [@wang2010ebm]. تعویض دوره‌ای قطعه‌های فرسوده‌شونده موضوع آن پژوهش نبود. برای [MRI]{.ltr} شمارش پیش و پس از یک برنامه تعویض نیافتیم.»

In the closing add: «یک مقاله مروری عمر سر سرد را ۴ تا ۵ سال در دستگاه نو می‌نویسد [@manso2022accessible]، ولی منبع آن صفحه یک فروشنده قطعه است و داده‌ای ندارد.» (This is 35 000 to 44 000 h, far above 10 000 h; the reader will meet the number and should know its worth.)

## MISLEADING

**M1 Between heater and level stands the pressure.** `_68-g-head.qmd` «وقتی توان گرم‌کن به صفر رسید، حاشیه تمام شده است. تازه از آن روز سطح پایین می‌آید.» The vessel is closed. When the heater has nothing left to give, heat stays in the bath: first the pressure rises, and only when gas leaves does the level fall. Estimate with the 95 kPa/K of ch 25, 1050 L and about 5 kJ/kg/K for the liquid (from memory): 0.06 W short gives about 0.8 kPa a day, 0.3 W about 4 kPa a day.
So pressure speaks days before a gauge of 1 % (15 L, a week at 0.06 W). This is the second sign and the table of six numbers hides it behind «بیرون از بازه همیشگی». Replace:
> «وقتی توان گرم‌کن به صفر رسید، حاشیه تمام شده است. از آن پس فشار مخزن بالا می‌رود. وقتی گاز راه خروج پیدا کند، سطح هم پایین می‌آید. ترتیب نشانه‌ها چنین است: گرم‌کن، فشار، سطح.»

Row of the table: «فشار مخزن | آهسته بالا می‌رود | حاشیه تمام شده، یا گرم‌کن درست کنترل نمی‌شود؛ پیش از سطح خبر می‌دهد؛ کار افراد مجاز».

**M2 «۳۴ روز» as reason for 0.2 W is comfort from an invented factor of ten.** In the example of the patent (W4) the heater goes from half of its normal power to zero in a month. Scaled to our magnet: 0.375 W to zero in 30 days, 20 times our line; from 0.2 W 16 days are left. That is still more than 6.5 days, so 0.2 W survives, but not by the margin printed. Replace «دوم، …»:
> «دوم، برای کاهش بسیار تندتر هم جا می‌گذارد. اگر توان از نصف مقدار آغازین در یک ماه به صفر برسد، از ۰٫۲ وات ۱۶ روز می‌ماند: بیشتر از ۶٫۵ روز انتظار قطعه کارخانه. اگر تندتر باشد، این مرز کافی نیست.»

**M3 The rule for the interval of a check uses one fixed warning time.** `_68-f-check.qmd`, key idea and tbl-ch68-window. Real warning times scatter. Mean 42 days as before, share found in time:

| Check every | all exactly 42 days | evenly between 0 and 84 | exponential, mean 42 |
|---|---|---|---|
| 13 days | 1.00 | 0.89 | 0.80 |
| 28 days | 1.00 | 0.80 | 0.68 |
| 39 days | 1.00 | 0.73 | 0.61 |
| 365 days | 0.11 | 0.11 | 0.11 |

«100» at 28 days is the most fragile number of the lesson. Paste after the table:
> «در این جدول هر خرابی دقیقاً ۴۲ روز مهلت می‌دهد. در عمل مهلت‌ها پراکنده‌اند. اگر میانگین همان ۴۲ روز باشد، ولی مهلت‌ها یکنواخت میان صفر و ۸۴ روز پخش شوند، بازدید هر ۲۸ روز ۸۰ درصد را آشکار می‌کند، نه ۱۰۰ درصد. پس فاصله را از **کوتاه‌ترین** مهلت معقول بسازید، نه از میانگین.»

Key idea: «… از کوتاه‌ترین مهلت معقول نشانه منهای زمان آماده شدن …».

**M4 The story says «every year», the model says «at age 12 months».** Opening, `_68-j-answer.qmd` «تقویم همه چیز سالی یک بار ۴۴٫۶». Exchange on a fixed date also takes out a part that was new last month. My values for a fixed yearly date: pump 8 failures, 10.5 h; board **56** failures, **36.3** h; both 46.8 h. The verdict does not change, and the difference is a lesson (the chapter never says it). In the opening: «هر دو را در یک‌سالگی، پیش از خرابی، تعویض کنیم». Paste in c-same after the name of the rule:
> «سن را از روز نصب همان قطعه می‌شماریم، نه از اول سال. اگر همه در یک روز ثابت تقویم تعویض شوند، برد یک‌ماهه هم دور ریخته می‌شود. در مدل ما این کار برای برد سالی ۳۶٫۳ ساعت می‌گیرد و تعویض در ۱۲ ماهگی ۳۴٫۴ ساعت. برای پمپ تفاوت کوچک است: ۱۰٫۵ در برابر ۱۰٫۲.»

One clause on the unit of age is lost from the old text: «برای قطعه‌ای که فقط هنگام کار فرسوده می‌شود، سن را به ساعت کارکرد بشمارید، نه به ماه.» (cold head 8760 h a year, a pump that rests at night much less).

**M5 Two contracts compared with 76 and 8 sites.** `_68-e-harm.qmd` «گزارش دیگری قراردادهای سرویس ۸۸ مرکز را مقایسه کرد: ۸۱ … ۸۵». The document (opened): full vendor 76 sites, 0 to 496 h; in-house **8** sites. Five of the 76 share one mobile unit with 496 h; without them the mean is **52 h**, not 81. This is the best example in the book for «does a small number of rare cases decide the mean?», and without it the reader takes 81 against 85 as a result. Paste:
> «گزارش دیگری دو نوع قرارداد را مقایسه کرد: ۸۱ ساعت بی‌برنامه در سال در ۷۶ مرکز با قرارداد کامل سازنده، و ۸۵ ساعت در فقط ۸ مرکز با کارکنان خود. پنج مرکز از آن ۷۶ یک دستگاه سیار مشترک با ۴۹۶ ساعت داشتند؛ بدون آن‌ها ۸۱ به ۵۲ می‌رسد. نویسندگان نوشتند که با این داده نتیجه‌گیری دشوار است [@cadth2022service].»

**M6 Philips e-Alert: the reading of 4 h against 24 h is the writer's.** `_68-h-stop.qmd` «نشانه‌ای آهسته‌تر … تفاوت این دو مهلت همان فکر درس پیش است: خرابی‌ای که رخ داده در برابر نشانه‌ای که مهلت می‌دهد». The sheet gives no reason; it calls BOTH "Criticality: High" and says of the 24 h alert "the Coldhead is not functioning properly". The numbers are right. Replace: «برای اختلاف دمای کم میان گاز رفت و برگشت سر سرد، ۲۴ ساعت. سازنده هر دو را «بحرانیت بالا» می‌نامد و دلیل تفاوت را نمی‌نویسد. شاید همان فکر درس پیش باشد: …؛ این تفسیر ماست.»

**M7 The choice picture has no question about harm.** `fig-ch68-choice`: the first «بله» decides, and the last box sends every remaining part to «تعویض پس از خرابی». The sentence that a failure which hurts people is not decided so stands only in the text below. Add box 0: «آیا خرابی آن به انسان آسیب می‌زند، یا قانون یا سازنده فاصله‌ای تعیین کرده است؟ → بله: همان فاصله و @sec-ch62؛ پرسش‌های بعدی فقط برای زودتر اقدام کردن». The cold head then also gets its two ways from the picture. Caption: «نخستین «بله» …» must be changed. Same in the key idea and in exercise 9 («چهار پرسش»).

**M8 Helium crisis: source and date.** `_68-g-head.qmd` «در سال ۲۰۲۶ عرضه جهانی هلیوم هم دچار بحران بود [@usgs2026helium; @ap2026helium]». The USGS sheet describes 2025 and does not speak of a crisis (searched: neither "crisis" nor "shortage"). AP is of 21 March 2026. By July production in Qatar had partly restarted (facts file, `gasworld2026restart`; not reopened by me). Paste: «در مارس ۲۰۲۶ تولید هلیوم قطر، حدود یک‌سوم جهان، متوقف شد و بهای نقدی دو برابر شد [@ap2026helium]؛ پس نمی‌توان فرض کرد هلیوم همیشه به‌موقع می‌رسد.» Remove the USGS citation.

## UNCLEAR

**U1 How many failures are needed?** `_68-b-record.qmd` gives only the zero-failure case and «نمی‌توان … دید یا رد کرد». The number can be given. Likelihood-ratio style test on the Weibull shape, one-sided 5 %, complete lives, my simulation; chance of recognising the rise:

| Failures with known age | shape 1.5 | shape 2 | shape 4 (pump) |
|---|---|---|---|
| 5 | 0.18 | 0.37 | 0.94 |
| 10 | 0.39 | 0.77 | 1.00 |
| 20 | 0.66 | 0.99 | 1.00 |
| 30 | 0.86 | 1.00 | 1.00 |

Paste: «در مدل ما، پنج خرابی با سن معلوم تقریباً همیشه فرسودگی شدید پمپ را نشان می‌دهد. برای فرسودگی ملایم ($\beta=1.5$) ده خرابی فقط در ۴ بار از ۱۰ کافی است و حدود ۳۰ خرابی لازم است.» Only shapes well above 1 pay (gain at the best age: shape 1.2 only 0.7 h, 1.5 5 h, 2 10 h, 4 18 h a year), so where the log is silent the possible gain is small too: a comforting link that the chapter could make in one sentence.

**U2 «سنی هست که مجموع ازکارافتادگی را کمینه می‌کند»** (`_68-d-best.qmd` key idea; derivation 4 step 3). Too strong: the left side of eq-ch68-optimum must also REACH the right side. A rate that rises and then levels off may never do so; with shape 1.1 the minimum is at 65 months and saves 0.1 %. Write «سنی **می‌تواند باشد** …»; derivation: «اگر سمت چپ به مقدار سمت راست برسد، جواب همان سن است؛ اگر نرسد، تعویض زودهنگام سودی ندارد.» In `_68-j-answer.qmd` key idea «سمت اول صفر است» → «صفر یا منفی است» (falling rate: 52 to 127).

**U3 Flatness.** «کف منحنی پهن است» with 12 and 15 months only. Give the range: within 10 % of the best from 9.7 to 16.5 months, within 5 % from 10.6 to 15.4. It is steeper to the right of 18 (12.1) than the word «پهن» suggests. In the handover the note of `best_exchange_age` «9 to 18 months within about 5 h a year» should read «within about 2 h» (11.8 and 12.1 against 10.1).

## WISH

**S1** `_68-a-age.qmd`: the report says two things that fit this chapter exactly and are left out (page 46 with exhibit 2.13 and page 48, read): the pattern "infant mortality, followed by a constant or very slowly increasing failure probability" is "particularly applicable to electronic equipment", and "in many cases scheduled overhaul actually increases the overall failure rate by introducing a high infant-mortality rate in an otherwise stable system". So the constant rate of Hadi's board is the KIND assumption. Paste in e-harm: «همان گزارش هواپیمایی نوشت که بازسازی دوره‌ای در بسیاری موارد نرخ کل خرابی را بالا می‌برد، چون خرابی آغازین را به سامانه‌ای پایدار می‌آورد [@nowlan1978rcm].» This is a published support for the lesson; the 4 % stays an assumption.

**S2** One row for the other assumption that decides: planned exchange 24 h instead of 6 h (no visit that can be shared): best age 19.6 months, 22.0 h against 28.1. And a wrong mean life: if the pump really lives 12 months, exchange at 12 months gives 35.8 h, the best age is 6.5.

**S3** Sealed magnets on sale at the end of 2026: the 3.5 h are OUR paper 3 T magnet with 7 L. Makers of sold 1.5 T magnets state more than 5 h (facts file; ch 25). One clause: «سازندگان آهنرباهای ۱٫۵ تسلای فروخته‌شده بیش از ۵ ساعت می‌نویسند [@ge2026freelium]؛ باز هم ساعت است، نه روز.» MHRA 4.5.7 also names redundancy and response time as points for the purchase.

**S4** Makers' intervals: SHI prints 10 000 h also for its larger head (RDE-418D4 page, opened): the same as the 1.5 W model, and our magnet uses the 1.8 W class, so cite that page rather than «یک سردساز ۱٫۵ واتی». The compressor has its own interval: a service manual of the F-70 family is quoted by a search engine with 30 000 h for the adsorber; I could NOT open the page, so do not print it.

**S5** «چه کسی؟» is missing. The old text had three levels (user / engineer of the hospital / maker). One column «چه کسی» in tbl-ch68-calendar: خواندن: کارکنان مرکز؛ آزمون دوره‌ای: مهندس بیمارستان در حد اجازه سازنده؛ سر سرد، کمپرسور، مخزن، واحد خاموش کردن میدان: فقط خدمه سازنده.

## The special questions, short

1. **Assumptions.** The story is a favourable case for exchange (shape 4, 54 against 6 h). The verdict for the board needs only a rate that does not rise; it holds for every value of theta, also zero. The verdict for the pump falls when a failure costs little (12 h) or, at 12 months, when theta exceeds 0.69. Shape 1.5 leaves 5 h of the 18 h gain.
2. U1, M4. Repair against renewal: named in the scope («مثل نو»), enough.
3. M3. Hidden failure: λT/2 against the exact value 10 % / 9.4 %, 0.83 / 0.83 %, fine.
4. M1, M2, W4, S3, S4. The line beyond 10 000 h is marked as assumption in the text, the caption and the closing: good. The figure should draw it dashed there.
5. **Dealt with honestly, but not far enough**: W1.
6. W4. No failure ages of MRI cold heads or compressors with data; no before/after count on MRI.
7. **Safety: clean.** Nothing in it can be carried out on cold head, compressor, vessel, vent or cabinet; pointers to 65 and 66 are right. Only W2, W3 and M7 are safety faults, all by omission.
9. W2, W3, M7, S5.
10. **Dropped and needed:** hours of running against calendar (M4); who does what (S5); emergency-off, interlocks, backup supply (W3); recurrent electrical safety test (IEC 62353 stands in no finished chapter that I searched: at least one row with a pointer to 64); **chemistry and flow of the cooling water** (Ch 30 has flow and pressure, nobody has quality of the water, and the plan of 69 does not list it): one row «آب خنک‌کننده | نشانه | دبی، اختلاف دما در بار یکسان، کیفیت آب طبق سازنده | @sec-ch30-d-water». Rightly dropped: costs, RPN, steps on the cold head, the invented master table, targets of availability.

## Citations

| Key | Opened | Verdict |
|---|---|---|
| nowlan1978rcm | archived scan, pages with exhibit 2.13 to page 48 | 89 / 6 / 5 % right; S1 |
| wirths2019loadmap | slides | "less than 10 %" within 10 000 h, "max 5 %" at high ambient: right |
| shi2026rdk415 | page | 10 000 h right; the note in refs.bib should name it |
| bluefors2026pt450 | page | 40 000 h right; compressor adsorbers are named there as needed for maintenance |
| philips2025ealert | document | numbers right, reason not in it: M6 |
| kato2010failure | tables 4 and 7 | 65 and 11 (16.9 %, 7:00 to 8:30), nine months: right |
| cadth2022service | document | M5 |
| cadth2024cmiimri | not reopened; the review of ch 67 read it in full | 28.9 and 102.5 h right |
| mhra2026mri | 4.5.7, 6.2.4 to 6.2.6 | right as cited; W2 |
| usgs2026helium, ap2026helium | both | M8 |

## Not checked

Abstract page and full text of Wang 2010 (closed; the coordinator should open the abstract before it is cited); Ridgway 2009 on makers' intervals (closed); manuals of the SHI compressors; heat capacity of liquid helium in M1 (from memory); the page images one by one (I used the sources of the figures and one contact sheet); whether 71 and 72, not yet written, will take over what 68 leaves to them.
