# Chapter 62, expert review (2026-12-24)

**Counts:** WRONG 4, MISLEADING 9, UNCLEAR 4, WISH 5. Own program: `_render/review-ch62-expert/calc.py`; opened sources in `_render/review-ch62-expert/dl/`.

The structure, warnings and most numbers hold. The answer lesson has an error of logic (W1), and its last step rests on an assumption that the chapter's own tables contradict (W2, M1).

## WRONG

**W1 (WRONG)** `_62-j-answer.qmd`, steps one and two, @tbl-ch62-answer; echoed in the summary.
Now: «هر کانال منبع جدا، حلقه جدا، … می‌گیرد. خرابی‌هایی که مانده‌اند خرابی خود کانال‌هایند: ۱ و ۲ صبح از ۵۰۰» and «**جدا کردن منبع‌ها به‌تنهایی کافی نیست**» with 3.1e-4; table rows «دو منبع، ضرب ساده 0.000008» and «دو منبع، سهم مشترک یک‌دهم 0.00031».
Problem: a second supply does not remove supply trips. It gives each channel its own supply that still trips on 4 of 500 mornings. With the old line, where silence reads as health, each trip still makes its channel dead.
How I know (own calculation):

| Design | Channel A, B dead per morning | Both dead |
|---|---|---|
| two supplies, old line, nothing shared | 0.0100, 0.0120 | 1.2e-4 = 1 in 8400: the number of the opening again, goal missed |
| same, common share 0.1 | same | 1.2e-3 = 1 in 840, not 3.1e-4 |
| two supplies **and** permission loop, share 0.1 | 0.002, 0.004 (loss of supply is now a stop) | 3.1e-4 |
| same, 90 % of the rest revealed | 0.0003 mean | 3.0e-5 |
| 90 % applied to all failures, trips included | 0.0011 mean | 1.1e-4: goal just missed |

So 3.1e-4 and 3.0e-5 are right only if the loop comes in step one. The loop, not the second supply, removes the four mornings. This also makes the story better: separate supplies at best give back Hadi's 1 in 8300.
Corrected, ready to paste (replaces step one up to the guess):

> ##### گام اول: منبع جدا، و حلقه اجازه {.unnumbered}
>
> هر کانال منبع خود را می‌گیرد. ولی منبع دوم هم گاهی قطع می‌شود. اگر خط توقف همان خط پیشین بماند، هر کانال به سبب منبع خودش باز هم در حدود ۴ صبح از ۵۰۰ ساکت می‌شود. کانال‌ها مانند پیش در ۵ و ۶ صبح از ۵۰۰ بی‌پاسخ‌اند، و حتی اگر هیچ چیز دیگری مشترک نباشد، به همان یک صبح از ۸۳۰۰ آغاز فصل می‌رسیم. این هنوز به هدف نمی‌رسد.
>
> تغییر اصلی حلقه اجازه است. در آن، قطع منبع هر کانال بهره را قطع می‌کند و دیگر خرابی ساکت نیست. اکنون فقط خرابی‌های دیگر خود کانال‌ها می‌مانند: ۱ و ۲ صبح از ۵۰۰. وسوسه می‌شویم آن‌ها را ضرب کنیم:

End of step two: «**جدا کردن منبع‌ها و حلقه اجازه هم به‌تنهایی کافی نیست.**»
Table:

> | امروز: منبع مشترک | 0.0080 | نه |
> | دو منبع با خط پیشین، بدون هیچ اشتراک دیگر | 0.00012 | نه |
> | دو منبع و حلقه اجازه، ضرب ساده | 0.000008 | عدد گمراه‌کننده |
> | همان، سهم مشترک یک‌دهم | 0.00031 | نه |
> | همان، ۶۰ درصد بقیه خرابی‌ها آشکار | 0.00012 | نه، نزدیک |
> | همان، ۹۰ درصد بقیه خرابی‌ها آشکار | 0.000030 | بله، در مدل |

Say once that partial loss (24 to 17 V, @tbl-ch62-loop) is not covered by the loop. Add the two-supply case to `safety.py`.

**W2 (WRONG)** `_62-g-loop.qmd` @tbl-ch62-loop row 2 and list item 2; `_62-j-answer.qmd` step three.
Now: «حلقه اجازه و مقایسه‌ها بسیاری از خرابی‌ها را همان لحظه به توقف تبدیل می‌کنند … کابل جدا، برد بی‌تغذیه و خروجی اتصال کوتاه اکنون خود را نشان می‌دهند».
Problem: in normal work both contacts are closed and current flows. A loop shorted to the supply, or a welded contact, also gives «contact closed, current flows», so the comparison sees no contradiction. It can speak only when a contact is asked to open: at a real stop or at a test. «Output shorted» is therefore still hidden, not revealed at once. Of the four silent rows of @tbl-ch62-fmea only two (cable, board without supply) reveal themselves. The assumed 90 % has no support in the chapter.
How I know: truth table of contact state against loop current.
Repair: a short opening test of each contact in the pauses between pulses. Paste into the list of g:

> 5. در نبود درخواست توقف، هر دو کنتاکت وصل‌اند و جریان برقرار است؛ پس مقایسه، اتصال به تغذیه و کنتاکت جوش‌خورده را نمی‌بیند. برای همین در مکث میان پالس‌ها، هر کانال کنتاکت خود را یک لحظه و به نوبت قطع می‌کند. جریان همان حلقه باید صفر شود؛ وگرنه حلقه دیگر بهره را قطع می‌کند و دستگاه متوقف می‌ماند.

Row 2, last cell: «مقایسه جریان با وضع کنتاکت، فقط وقتی کنتاکت قطع می‌شود». Step three: «کابل جدا در نخستین پالس و برد بی‌تغذیه بی‌درنگ آشکار می‌شوند؛ خروجی اتصال کوتاه در نخستین آزمون کوتاه میان پالس‌ها.»

**W3 (WRONG)** `_62-d-common.qmd`. Now: «هر دو به یک دلیل و با فاصله ۷۲ میلی‌ثانیه از کار افتادند [@ariane501]».
How I know: the report says the back-up stopped at 36.7 s and the active unit «approx. 0.05 seconds later». The 72 ms is the length of the data cycle in which the back-up had already stopped.
Corrected: «هر دو به یک دلیل و با فاصله حدود ۰٫۰۵ ثانیه از کار افتادند».

**W4 (WRONG)** `_62-a-words.qmd`. Now: «استاندارد … این نام‌ها را تعریف می‌کند» before four names.
How I know: the preview defines harm (3.3), hazard (3.4), hazardous situation (3.5). The list is alphabetical; «sequence of events» is not a defined term (its absence after 3.15 is from memory). The other printed definitions (harm, hazard, hazardous situation, benefit, foreseeable misuse) match the preview in substance.
Corrected: «استاندارد … سه نام نخست را تعریف می‌کند [@iso14971_preview]؛ چهارمی راهی است که از خطر به موقعیت خطرناک می‌رسد:» and move the sequence bullet to the end (it already is).

## MISLEADING

**M1** `_62-j-answer.qmd` step three. Now: «فرض کنیم ۹۰ درصد خرابی‌های ساکت چنین آشکار شوند», then 90 % is also taken off the **common** part.
Problem: that is the decisive assumption. With share 0.1 the common part is 99.8 % of the result. The common causes the chapter names (one person, one power meter, heat, a wrong threshold) are the ones the comparisons do not see; the text itself says a shifted threshold stays hidden.

| Common failures revealed | Both dead | Goal |
|---|---|---|
| 90 % | 3.0e-5 | yes |
| 67 % | 1.0e-4 | on the line |
| 50 % | 1.5e-4 | no |
| 0 % | 3.0e-4 = 1 in 3300 | no |

IEC 61508 practice also gives detected and undetected common failures separate factors (secondary sources only; the standard was not opened).
Paste after «سه برابر بهتر از هدف»:

> این نتیجه به فرضی پنهان تکیه دارد: خرابی‌های مشترک هم به همان اندازه آشکار می‌شوند. ولی اگر یک نفر با توان‌سنجی نادرست آستانه هر دو کانال را جابه‌جا کند، هیچ مقایسه‌ای آن را نشان نمی‌دهد. اگر هیچ خرابی مشترکی خود را آشکار نکند، دوباره به یک صبح از ۳۳۰۰ می‌رسیم. برای رسیدن به هدف باید دست‌کم دو سوم خرابی‌های مشترک آشکار شوند. پس آستانه دو کانال را دو نفر با دو ابزار تنظیم می‌کنند و آزمون صبح نزدیک حد انجام می‌شود.

**M2** `_62-f-time.qmd`, single fault. Now: «منبع مشترک هم یک خرابی است که دو حفاظت را با هم می‌برد؛ طرح هادی از این شرط رد نمی‌شود».
Problem: loss of the supply alone burns nobody; a stuck pulse must follow. The weakness is that the first failure stays **hidden** while the machine works on. Also the bench machine is no medical device, so no verdict after IEC 60601-1 can be given. The definition itself agrees with the quotation at Johner.
Corrected: «منبع مشترک هم یک خرابی است که دو حفاظت را با هم می‌برد. خود آن کسی را نمی‌سوزاند، ولی در طرح نخست پنهان می‌ماند و دستگاه به کار ادامه می‌دهد؛ آنگاه یک پالس گیرکرده کافی است. این سنجش فقط تمرین است؛ دستگاه رومیزی تجهیز پزشکی نیست.»

**M3** chapter opening and `_62-g-loop.qmd` (restart), morning test. Both channels are tested with **one** long strong pulse. The first channel that acts cuts the gain, so the second may never see an excess: its lamp stays dark though healthy, or its broken cut is hidden behind the working one. With two loops this gets worse: «gain went off» no longer says which loop did it.
Paste in the opening: «هر کانال با پالس خودش آزموده می‌شود: پالسی بلند ولی کم‌توان برای کانال زمان، و پالس‌هایی کوتاه ولی پرتوان برای کانال توان» (no bypass needed, so chapter 38's ban on bypassing the chain is kept) and in g: «هر کانال و هر حلقه باید جداگانه آزموده شود؛ وگرنه کانالی که زودتر قطع می‌کند خرابی دیگری را می‌پوشاند. پس از آزمون باید دیده شود که هر دو دوباره وصل‌اند.» Check @tbl-ch62-log against the new wording.

**M4** `_62-f-time.qmd`, agreement with chapters 37 and 38. Now: «کنسول آن دو ناظر دارد: حد مدت پالس … و زمان‌سنج نگهبان».
Problem: chapter 38 has the pulse limit, the watchdog, the **power monitor** and the button, and its figure says that one wire line carries them and that its failure disables all. Chapter 62 teaches that a shared line is a single member cut set, but never says that its own 3 T example has one. A monitor that uses only the 10 s mean trips when 40 J/kg are reached, 0.26 s: also too late here. The 250 ms and 10 ms values agree.
Paste after the comparison: «پایش توان با میانگین ۱۰ ثانیه هم زودتر از همین ۰٫۲۶ ثانیه حد را پرشده نمی‌بیند، مگر حدی جداگانه برای توان لحظه‌ای داشته باشد. در طرح @sec-ch38-h-stop همه این درخواست‌ها از یک خط توقف می‌گذرند: خرابی همان خط همه را بی‌اثر می‌کند. آن طرح هم به راه قطع دوم نیاز دارد (@sec-ch62-g-loop).»

**M5** `_62-g-loop.qmd`: «دیگر خط توقف مشترکی نیست», and `_62-j-answer.qmd`: «هنوز دما، زمین، برق کابینت و دست یک تعمیرکار مشترک‌اند».
Problem: the list of what is still shared is too short for a design with one amplifier. Missing: mains surge that trips two equal supplies together (the very mechanism the chapter proposes), same part number of supply or relay, the comparison circuit (one for both, can die silently), the test load and test pulse, the amplifier itself. @fig-ch62-scene also shows the time channel reading the **command**, not the output: if the amplifier oscillates by itself, only the power channel can see it. For that fault there is one channel, not two.
Paste in j: «هنوز دما، زمین، برق کابینت، دو منبع از یک نوع، مدار مقایسه، پالس آزمون و دست یک تعمیرکار مشترک‌اند. یک جهش برق می‌تواند هر دو منبع را با هم قطع کند. و کانال زمان فرمان را می‌بیند، نه خروجی را: اگر خود تقویت‌کننده بی‌فرمان نوسان کند، فقط کانال توان می‌ماند.»

**M6** `_62-h-judge.qmd`: «هر ورودی را تصادفی در بازه‌اش انتخاب کردیم. ۹۰ درصد … پهنایی دو هزار برابری».
Problem: true only for a draw uniform on a **logarithmic** scale, which is not said. Own draws: logarithmic 5.4e-7 to 1.1e-3 (agrees); uniform on the ordinary scale 8e-5 to 1.1e-2; logarithmic with a peak in the middle 1.7e-6 to 3.7e-4 (200 times). The mean is 10 times the middle value, so «مقدار میانی یک‌چهارم سوختگی» understates the expected number: 2.5 in 1000 machines and ten years.
Corrected: «هر ورودی را در بازه‌اش چنان تصادفی انتخاب کردیم که یک‌دهم تا یک برابر و یک تا ده برابر مقدار میانی، هم‌شانس باشند. … این پهنا به همین انتخاب وابسته است.» and «مقدار میانی یک‌چهارم سوختگی شدید می‌دهد، میانگین همه نتیجه‌ها ۲٫۵ و بالای بازه ۱۱ تا.»

**M7** `_62-h-judge.qmd`, «مرز را چه کسی می‌گذارد؟» and `_62-i-order.qmd`, three measures (no source).
Problem: a reader takes away that the maker writes a limit and may stop below it. Regulation (EU) 2017/745, Annex I, sections 2 and 4 (text opened) asks for reduction «as far as possible» without harming the benefit-risk ratio, and gives the order design, protection, information as an obligation. The old chapter had this contrast; it was dropped with «texts never opened», but the law can be opened.
Paste: «در اتحادیه اروپا قانون از این هم فراتر می‌رود: ریسک باید تا حد ممکن کم شود، بی‌آنکه نسبت فایده به ریسک بدتر شود، و ترتیب اقدام‌ها همین است: نخست طرح، سپس حفاظت، سپس اطلاعات [@eu2017_745]. پس رسیدن به معیار سازنده پایان کار نیست.» New reference needed; opened copies: legislation.gov.uk (text as adopted) and advisera.com. FDA: the chapter makes no claim; leave that to chapter 75.

**M8** `_62-z-closing.qmd`, scope: «امنیت در برابر نفوذ عمدی هم بیرون از این حساب است».
Problem: right for the calculation, but it reads as if security were outside risk management. The scope of ISO 14971:2019 (preview) names «data and systems security» and usability; its definition of foreseeable misuse includes intentional misuse. Software and people as causes are treated in the right places (g, i) but thinly.
Corrected: «نفوذ عمدی هم در این حساب نیست، ولی در مدیریت ریسک هست: دامنه [ISO 14971]{.ltr} امنیت داده و سامانه و کاربردپذیری را هم در بر می‌گیرد [@iso14971_preview]. کسی که از راه شبکه حد توان را عوض کند، هر دو کانال نرم‌افزاری را با هم از کار می‌اندازد.»

**M9** `_62-f-time.qmd`, @tbl-ch62-safe. Directions are right, conditions are missing.
- Gradient: chapter 38 says the ramp works only while the amplifier is healthy. Add to the last column: «ولتاژ بانک خازن؛ اگر خود تقویت‌کننده خراب باشد، جریان تند پایین می‌آید».
- Ventilation «روشن می‌ماند»: in a fire the building's fire plan may ask otherwise (engineering judgement, no source opened). Add «در آتش، طبق طرح آتش‌نشانی ساختمان».
- Table: the drive must also stop, else «آزاد» can crush a hand: «موتور قطع؛ آزاد برای خارج کردن با دست».
- Cooling is only in a self-test. Add a row: «خنک‌سازی گرادیان | پمپ روشن می‌ماند، مگر نشت آب باشد | سیم‌پیچ هنوز گرم است | گرمای ذخیره‌شده».
- Quench as a hazard of its own is treated well and agrees with chapter 24.

## UNCLEAR

**U1** `_62-e-interval.qmd` @tbl-ch62-interval, 30 days. Now 0.12 and 61 days. Here λT = 0.24, not «much smaller than 1». The exact average is 0.113, 56 days. Print «0.11» and «56 روز» with a note, or add «تقریب؛ مقدار دقیق ۵۶ روز». The other rows are right.

**U2** `_62-d-common.qmd`, 0.1 and 0.05 from NUREG/CR-5485. Table 3-1 says exactly this (page image checked). But the shorter exposure of staggered tests is already in λT/4 of the derivation. Using 0.05 **and** λT/4 may count the gain twice. Add to the handover note of `common_share_screening`: «do not combine with the halved exposure of staggered tests».

**U3** `_62-j-answer.qmd`. Say what a channel that reports itself triggers: «آشکار شدن یعنی توقف، نه فقط چراغ: تا وقتی کانال تعمیر و هر دو کانال آزموده نشده‌اند، دستگاه نباید با یک کانال کار کند.» Without this the 90 % brings nothing. With it, repair time adds no exposure; if work went on with one channel, the repair time would have to be added.

**U4** `_62-g-loop.qmd`, cutting the supply of the output stage. Its capacitors still feed a pulse for a while: that is $t_{decay}$ of @eq-ch62-race. Add «قطع تغذیه کندتر است، چون خازن‌های طبقه خروجی باید خالی شوند؛ این زمان را باید سنجید.»

## WISH

1. `_62-i-order.qmd`: with a 2 W amplifier the power threshold set for 50 W may never be reached. Extend answer 2 of the self-test: «حدی که برای ۵۰ وات تنظیم شده شاید هرگز به کار نیفتد؛ باید از نو تنظیم و آزموده شود.»
2. `_62-j-answer.qmd`, 2 W: add «۲ وات پیوسته هم شاید سیم‌پیچ کوچکی را داغ کند؛ باید سنجیده شود.»
3. `_62-h-judge.qmd`: Cox's abstract also says that fewer than 10 % of random pairs can be compared clearly and that two users may give opposite ratings. That supports self-test 3.
4. `_62-i-order.qmd`: the old example of a sealed magnet with little helium (a whole branch of the tree removed) is a good case of the first kind and is now missing.
5. `_62-z-closing.qmd`: ISO/TR 24971:2020 has been marked «to be revised» since 2026-07-06; one clause is enough.

## Answers to the special questions

1. Puzzle numbers confirmed: 1.2e-4; 0.06 mornings; 2.9e-8; share 4/5 and 4/6; 3.1e-4; 3.0e-5 (as formulas, see W1 and M1). λ²T²/3 is allowed: at λT about 0.01 the error is below 1 %; at 0.12 about 4 %. Staggered: 5/24 instead of 1/3 for unrelated failures, half for common ones; confirmed by hand. The beta factor is defined as usual. Goal without self-revealing: beta at most 0.0305, as printed.
2. Diagnostic coverage: U3, W2, M1.
3. Independence: M5, M3.
4. Safe states: M9.
5. Standards: edition 3 (2019), confirmed March 2025; TR 24971 edition 2; both confirmed on the ISO pages. IEC 61508 is named without numbers, correctly.
6. Risk matrix: right, and within Cox's abstract.
7. Software, people, misuse, security: M8.
8. No sentence promises safety or approval; the two warnings are good. The nearest risk is «بله، در مدل» while W1 and M1 stand.
9. Chapters 35, 37, 38: numbers agree (152 W/kg, 0.26 s, 1.5 and 38 J/kg, 0.93 and 1.40 W/kg); the shared line is M4.

## Also confirmed

Votes table; 171 and 22,800 years; 99.95 %; 237 s; 7.9 J/kg, 4.6 W/kg, 6.9 s; 82 years; all three examples and exercises 3 to 6. Sources: Joint Commission, NRC annual report case 92-18 (dates, 94 persons, consultant, ignored alarm), Medsafe, Mean Well, Cox abstract, ISO preview.

## Not checked

- Texts of ISO 14971 after definition 3.15, ISO/TR 24971, IEC 60601-1, IEC 61508: not available. Single fault only through Johner.
- NRC Bulletin 92-03: direct download refused; read only through a summarising tool. ISO/TS 24971-2:2026: page downloaded, only its title seen.
- MHRA 2026 and the NASA handbook were not reopened; the 10 s limit was taken from the facts file and chapter 37.
- EU MDR: read in copies, not at EUR-Lex (empty answer); later amendments not compared.
- Figures were seen on the contact sheets and in their sources, not one by one at full size. Chapter 31 values were compared with its handover only.
