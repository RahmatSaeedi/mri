# Chapter 41, expert review

Counts: WRONG 5, MISLEADING 8, UNCLEAR 3, WISH 2. Own programs: `_render/review-ch41-expert/` (`phys.py`, `slice.py`, `orders.py`, `count.py`, `misc.py`; nothing imported from the companion).
The answer of the puzzle stands. Two things around it do not: the repair is not complete for the printed state table (W1, W2), and one row of the bank table contradicts chapter 31 (W3).

## WRONG

**W1 (WRONG)** `_41-h-states.qmd:48`, `_41-i-orders.qmd:64-70`, `states.py`. Now: «پس حالت «آماده» معنایی دقیق دارد: سری کامل برای همین جسم تمام شده و از آن پس جسم عوض نشده».
Problem: false for the program's own table. (CALIB, "new object") and (RUN, "new object") are dots: ignored and written down. If the object is changed during calibration, the series ends, the state becomes READY and the scan starts with the number of the old or a mixed object. The companion never sees it: `possible()` offers `new_object` only in READY and IDLE, and the object counter does not advance.
How I know: my search over the printed table (5 pulses, all orders to 20 events, object change allowed at any time) finds: start, 5 pulses, **new object (ignored)**, 5 answers, start: 13 events. The answers all have the right run number. If "new object" leads from CALIB and RUN to STOPPING, no broken order is left (1154 distinct conditions).
Also: the code compares only `run`, never `obj`, although `_41-j-answer.qmd:31` and the summary say that the object number is on every answer.
Repair: add (CALIB, "new object"): STOPPING and (RUN, "new object"): STOPPING to `NEXT`; advance the object number in every state; allow the event everywhere in `possible()`; rerun the table; 13 arrows, 19 decided cells, 41 dots. Exercise 7 («جسم تازه پذیرفته نمی‌شود») must follow: from the pause it leads to «در حال توقف». Text, after line 48, ready to paste: «عوض شدن جسم در هر حالتی باید اثر داشته باشد. اگر جسم هنگام کالیبراسیون یا اسکن عوض شود، برنامه به «در حال توقف» می‌رود. اگر این رویداد فقط ثبت می‌شد، سری با شماره اجرای درست تمام می‌شد، ولی با سیگنال دو جسم. برنامه فقط تغییری را می‌داند که به آن خبر داده‌اند.»

**W2 (WRONG)** `_41-h-states.qmd:37-39`, figure `ch41-states`, `NEXT`. Now: «در حال توقف» فقط با پاسخ کنسول تمام می‌شود، and «خطا» → «بی‌کار» by «علت برطرف شد».
Problem: (a) "cause removed" leads to IDLE without any report that the outputs are off, just what the lesson calls a lie on the screen. (b) Only answers carry a run number; the reports «خروجی‌ها خاموش‌اند» and «پایان جدول» do not, so the fault of the story returns one level higher.
How I know: shortest broken order, 7 events, even when messages keep their order: start, stop, no reply, cause removed, start, stop, **late "outputs off" of the FIRST stop** → «بی‌کار» while the outputs of the second run are on. If messages can overtake, a late «پایان جدول» of scan 1 also makes scan 2 «آماده» while it runs (16 events). With the run number on ALL reports, no broken order remains (timeout, interlock, object change; 14 events).
Repair: (FAULT, "cause removed") → STOPPING, which then waits for the console; run number on every report. Ready to paste: «شماره اجرا فقط برای پاسخ پالس‌ها نیست. «خروجی‌ها خاموش‌اند» و «پایان جدول» هم باید بگویند به کدام اجرا تعلق دارند؛ وگرنه گزارش دیررسیده توقف اول، توقف دوم را تمام‌شده نشان می‌دهد. پس از خطا هم برنامه مستقیم به «بی‌کار» نمی‌رود: ابتدا دوباره از کنسول می‌پرسد که خروجی‌ها خاموش‌اند.»

**W3 (WRONG)** `_41-b-limits.qmd:30,33,35`, `compiler.py store()`. Now: 600 ms «رد: جریان مؤثر»; «ولتاژ کافی است، ولی گرما نه».
Problem: chapter 31 (`_31-j-sheet.qmd:109`) says the opposite about the same pair: «حداکثر هر ۰٫۶ ثانیه یک بار تکرار می‌شود». The 280 A is not a heat limit of the coil. It is the CONTINUOUS current that the same 20 kW can feed, with the switches working all the time (5.1 kW). In the train the switches work only 7 % of the time, so 315 A rms needs 11.8/0.6 = 19.7 kW, less than 20. One limit is asked twice, the second time with the wrong loss.
How I know: loss divided by I² is 0.198 ohm in the train and 0.255 ohm for the 280 A.
Corrected: replace the column by «گرمای میانگین (کیلووات)»: 14.8, 19.7, 39.3; verdicts «مجاز», «مجاز، بدون حاشیه», «رد»; caption «حدها: دست‌کم ۲۳۹۰ ولت و گرمای میانگین حداکثر ۲۰ کیلووات». Text for the last two sentences of line 35: «ردیف وسط درست روی مرز است: گرمای میانگین ۱۹٫۷ کیلووات است و منبع ۲۰ کیلووات می‌دهد. دمای خود سیم‌پیچ پرسش دیگری است و وارسی جدا می‌خواهد.» Change also the row «ولتاژ بانک و جریان مؤثر» of the list, the data row in the closing, and the test. All voltages (2414, 2205, 1711; 2280 in exercise 3) are right.

**W4 (WRONG)** `_41-g-order.qmd:19`. Now: «هیچ وارسی‌ای روی خود این سری آن را پیدا نمی‌کند.»
Problem: each pulse of the series gives a signal recorded in time. With a 1000 Hz error it turns 1000 times a second against the reference, and its spectrum shows that directly. Only the 16 HEIGHTS hide it (and the sine misfit at 1000 Hz is only 0.010 of the largest signal, half the noise). The self-test answer «منحنی فقط کشیده شده است» is also not exact: it is a different curve, not a stretched sine.
Corrected: «اندازه سیگنال‌ها این خطا را نشان نمی‌دهد. ولی اگر خود سیگنال‌ها ذخیره شده باشند، بسامدشان ۱۰۰۰ هرتز از بسامد مرجع دور است. پس بسامد باید **پیش از** عدد ۹۰ درجه درست شده باشد، و هر پالس سری می‌تواند آن را دوباره وارسی کند.» Answer: «(۱) اندازه سیگنال‌ها هنوز بالا می‌رود، به قله می‌رسد و پایین می‌آید؛ فقط جای قله عوض شده است.» With the sine fit that the chapter recommends the error is +21 % (26,675), not +25 %: say that the table is for the place of the top.

**W5 (WRONG)** `_41-g-order.qmd:25`. Now: «اکوی ۹۰ درجه ۲٫۴ برابر بزرگ‌تر است».
Problem: 2.4 = 1/sin 24.5° holds after full recovery. The table two pages earlier gives this sequence 0.47, so its echo is 1/0.474 = 2.1 times larger. The receiver gain is set on «بزرگ‌ترین اکوی همان توالی». Corrected: «۲٫۱ برابر» (6.5 dB); also `prescan.py`.

## MISLEADING

**M1** `_41-f-ninety.qmd:17-34`: conditions of the sine model are missing (special question 2). The table itself is right: I get 7.3 %, 6.1 % and 0.8 %. But one pulse each 1.5 s is enough only because T1 is 0.25 s. Fit of the same series, no noise: T1 0.5 s: 21,450 (−2.5 %); 1 s: 19,775 (−10 %); 2.5 s, about plain water: 17,250 (−22 %). Transmit field uneven by 10, 20, 30 % (standard deviation): −0.9, −3.4, −7.2 %. So the fit then has a wrong value with a small scatter. Ready to paste after line 36: «این خطای کوچک فقط تصادفی است و دو شرط دارد. مغناطش باید میان پالس‌ها تقریباً کامل برگردد: با $T_1=0.25$ ثانیه، ۱٫۵ ثانیه کافی است، ولی با $T_1=1$ ثانیه همین برازش عدد را ۱۰ درصد کم می‌دهد. میدان پالس هم باید در جسم تقریباً یکنواخت باشد. تکرار سری هیچ‌یک از این دو خطا را نشان نمی‌دهد؛ اختلاف منظم نقطه‌ها با منحنی، یا سری دیگری با فاصله بلندتر، نشان می‌دهد.» The main-idea box should say «سینوس، اگر مغناطش کامل برگردد».

**M2** 0.47 and "one per cent brighter" (`_41-f-ninety.qmd:49-65`, `_41-j-answer.qmd:13`, summary). 24.5° and 0.474 are right for ONE pulse per row, full spoiling, T1 0.25 s, TR 0.5 s, at the centre of the slice. (a) The lesson never says the sequence is a gradient echo; only `closing:172` does. With an excitation and a refocusing pulse, both scaled, I get **0.08**, not 0.47. (b) The slice pulse of the chapter does not give one angle in the whole slice. Bloch sum over the slice: **0.41 to 0.42** for 24.5° and **0.98** for 80.2°. So the morning number would make the image about 2 % darker, not 1 % brighter. The exclusion stands («not dark»), its sign does not. (c) With T1 0.5 s the ratio is 0.62.
Paste before the equation: «توالی این فصل اکوی گرادیانی است: هر سطر فقط یک پالس دارد. در توالی با پالس ۱۸۰ درجه، آن پالس هم به همان نسبت کوچک می‌شد و تصویر بسیار تیره‌تر بود.» After the table: «این حساب برای مرکز برش است. لبه‌های برش زاویه کمتری دارند؛ با جمع زدن روی همه برش، دو عدد آخر جدول کمی کوچک‌تر می‌شوند (برای ۲۴٫۵ درجه حدود ۰٫۴۲).» Replace «حتی یک درصد روشن‌تر بود» with «روشنایی آن فقط یکی دو درصد فرق می‌کرد»; the same in self-test «بعدازظهر» 3.

**M3** `_41-i-orders.qmd:57-70`: «همه ترتیب‌های ممکن ۱۴ رویداد» after a lesson with ten named events. The model leaves out «پاسخی نیامد», «اینترلاک», «علت برطرف شد», the bad series and the object change in other states: just those that break the repair (W1, W2). The disclaimer names only the network failure. My count: old program 383,884 broken of 26.0 million, "refuse the top" 46,847 (small differences come from ties between equal signals); without run number exactly **23** in 21,663,282; repaired **0** in 21,663,291, and 0 to length 18. A doubled answer also completes a series too early, because answers are counted. Paste: «مدل فقط هفت نوع رویداد دارد. رویدادهای «پاسخی نیامد»، «اینترلاک» و «علت برطرف شد» در آن نیستند.» Better: put them in and print the new counts.

**M4** `_41-e-react.qmd:17-32`: adding 44 ms and 50 ms. If the whole computer stands still for 44 ms, the buffer empties during that time, which is its purpose. A new number put at the end of the 50 ms buffer comes out about 50 ms after the last filling: 44 ms late with 6 ms left, not 94. The full 94 occurs only if the buffer is refilled first, or if only the reaction job is late. So 111 ms is an upper bound (67 ms in the other case, 1.4 mm). Paste under the table: «این مجموع حد بالاست. اگر همه رایانه با هم بایستد، بافر در همان مدت خالی‌تر می‌شود و دو ردیف ۴۴ و ۵۰ کامل با هم جمع نمی‌شوند.» Change «بیشترین» to «بیشترین دیده‌شده».

**M5** `_41-e-react.qmd:7-11`: 27.3 ± 10.2 mm, 16 subjects is right (abstract). The sine gives the smallest peak speed of the usual models. With the same 27.3 mm in 4 s and a longer rest at the end of expiration (cos⁴) it is 28 mm/s and 3.1 mm at 111 ms; mean plus one deviation, 37.5 mm in 3 s: 39 mm/s by a sine. 15 mm in 4 s: 12 mm/s. Paste: «این سرعت یک نمونه است، نه حد بالا. اگر دیافراگم در پایان بازدم مکث کند و همان راه را در زمان کوتاه‌تری برود، سرعت حدود ۲۸ میلی‌متر بر ثانیه می‌شود؛ نفس کم‌عمق ۱۵ میلی‌متری ۱۲ می‌دهد.»

**M6** `_41-d-deadline.qmd:32-51`: the assumptions of the formula. 2, 7, 57; 18; 55; 37 and 18.5 are all right (my time-line search gives 36.9 for turns). Missing: «مدت» must be the LONGEST duration; jobs independent; deadline not beyond the next request; blocking. Blocking of 3 ms gives 5 and 10 instead of 2 and 7; with 3, 8 and 30 ms the drawing needs exactly 100. Rename the column «بیشترین مدت» and paste after line 51: «این رابطه چهار شرط دارد: $C$ بیشترین مدت هر کار است، نه مدت معمول آن؛ مهلت از درخواست بعدی دیرتر نیست؛ کار مهم‌تر بی‌درنگ قطع می‌کند؛ و هیچ کاری منتظر قفل کار دیگر نمی‌ماند. اگر کاری حداکثر $B$ میلی‌ثانیه منتظر قفل بماند، $B$ هم به $R$ آن اضافه می‌شود (@sec-ch41-k-lock).» That a measured maximum is no bound is said well (line 59, self-test 2).

**M7** `_41-d-deadline.qmd:57` real-time Linux. True but incomplete: 6.12 added the choice for **x86, 64-bit ARM and RISC-V** together (I read `arch/*/Kconfig`: none in 6.11, all three in 6.12); LoongArch from 6.13; 32-bit ARM only from **7.1** (absent in 7.0). PowerPC and s390 do not have it in 7.4. The reader would think that a small ARM board is excluded, and the two boards of the next paragraph are ARM. Paste: «از نسخه ۶٫۱۲ در هسته اصلی برای پردازنده‌های [x86]{.ltr}، [ARM]{.ltr} شصت‌وچهاربیتی و [RISC-V]{.ltr} انتخاب‌پذیر است؛ برای [ARM]{.ltr} سی‌ودوبیتی از نسخه ۷٫۱ [@linux2026rt].» Extend the note of the reference. Locks, threaded interrupts and priority inheritance agree with the kernel's document. The Adam numbers are right (user space, one million samples); the source describes no added load, so add «بدون بار اضافی گزارش‌شده».

**M8** `_41-b-limits.qmd:47`, `_41-e-react.qmd:59-61` safety functions. The chapter says clearly that the watch over RF heating and the emergency stop may not depend on this program: good, and it agrees with chapters 37 and 38. Two gaps: nerve stimulation is sent to chapter 37, which has no lesson on it (only a mention in its closing); it is in chapter 29. And the list is shorter than that of chapter 38, which also names the temperature of the gradient coil, the nerve limit and the protection of the amplifier. Paste, caption: «… گرمای پالس‌ها (@sec-ch37) و تحریک عصب (@sec-ch29) در این فهرست نیستند. هر دو پیش از اسکن پیش‌بینی می‌شوند و هنگام اسکن پایش جدا می‌خواهند.» Line 61: «پایش جذب پالس در بدن، حد تحریک عصب، دمای سیم‌پیچ گرادیان، حفاظت تقویت‌کننده و توقف اضطراری. برنامه این فصل می‌تواند پیش از شروع برآورد کند و جلوی شروع را بگیرد، ولی نباید تنها نگهبان هیچ‌کدام باشد.»

## UNCLEAR

**U1** `_41-k-lock.qmd:28`: «کاری کم‌اهمیت، که داده هواشناسی را می‌فرستاد». In the letter that task RECEIVES its data from the distribution task. «کاری کم‌اهمیت، مربوط به ابزار هواشناسی، قفلی مشترک را …». «چند بار» is not in the letter: write «خودبه‌خود از نو راه‌اندازی شد». Omitted and worth adding: afterwards they reproduced it on Earth in under 18 hours. Seen before landing, not repeatable, cure by inheritance: right.

**U2** `_41-f-ninety.qmd:69`: "about 20 per cent, left kidney, 3 T" is right. «در آن مورد، محاسبه درست بوده است» is not in the abstract. Write: «چنین خطایی می‌تواند رخ دهد حتی اگر محاسبه درست باشد، چون عدد میانگین برای آن محل مناسب نیست.»

**U3** `_41-f-ninety.qmd:40`: the wrong 45,000 is larger than the largest number of the console, 32,767, so the console refuses it. Add «کنسول ما این عدد را نمی‌پذیرد، چون از ۳۲٬۷۶۷ بیشتر است؛ ولی با جسمی که عدد آن کوچک‌تر است، همین خطا از وارسی می‌گذرد.»

## WISH

**S1** After W1 and W2 the three-line lesson is stronger: the reader could find the lost "outputs off" order by hand. Good exercise.
**S2** A calibration that never receives its last answer stays in CALIB for ever; STOPPING has a deadline, CALIB and RUN have none. One sentence is enough.

## Numbers from chapters still in review

| From | Number here | Present text there | Agrees? |
|---|---|---|---|
| 31 | 2600 V, 12 mF, 20 kW, 2390 V, 11.8 kJ, 5587 J | same | yes |
| 31 | 2414 V, first pair | 2415 by simulation, 2414 by hand | yes |
| 31 | 280 A rms as the limit of a train | «حدود 280 آمپر پیوسته»; the pair «هر ۰٫۶ ثانیه» | **no, W3** |
| 37 | no number; measured power, independent cut-off | `_37-g-console` | yes |
| 37 | nerve stimulation | no lesson there | **no, M8** |
| 39 | 8192 rows | same; «چهار سطر» with 1887 rows, here three complete rows of 2192 | yes, the difference is explained |
| 39 | ramps made by the circuit; heart trigger edge | present | yes |

From finished chapters: 44 ms, 7 and 20 µs, 10 ms, 1879 µs (ch 38, 14): agree.

## Recalculated and right
Therac-25 (source opened): two deaths in Tyler, 8 seconds, one day of tests without repeating it, same fault in the Therac-20 with hardware interlocks.
Ramp 340 µs; 30,767; 12,360 and 13,874; 5.29 mT/m; 11.3 and 12.1 mT/m; two pulses 32.7° and 22,000; 45,000 and 25 times; table of frequency errors; 20 %, 0.33, 0.08, 21 tests; 23 and 3 ms; prediction table (0.58/0.52, 1.75/0.92, 2.02/2.05, 2.61/3.23); 1.7 mm at 80 ms; Guenther 50 to 70 and 80 ms; worked examples and exercises 1 to 5.

## Not checked
The event table of 2192 rows and the five built-in faults: read in the code, not rebuilt. Kolar and Breton: abstracts only; Adam: tables through a page reader. Statements about usual breathing models and the T1 of water are from memory. I did not compare the old chapter line by line; I read only the writer's inventory and table of corrections. Pages 31 to 46 of the print were not looked at.
