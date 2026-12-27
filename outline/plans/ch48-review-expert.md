# Chapter 48: expert review (2026-12-24)

**Counts:** WRONG 4, MISLEADING 9, UNCLEAR 2, WISH 5.
Own programs: `_render/review-ch48-expert/` (`cacheinfo.py`, `cols.py`, `calls.py`, `lru.py`, `age.py`, `recalc.py`, `gates.py`). Printed page numbers.

**Sound:** the arithmetic of the puzzle, Amdahl, Little, roofline, both examples' numbers, all six exercises, the table of bits, the field model's operation count, and the circuit. The 1177, 861, 233 and 183 ms were rebuilt from the stored clock values. The 20 ms by which the tube looks older came out as 21 ms in my own simulation (own unfolding and own place finder). Noise 2.7 / 3.3 agrees.

## WRONG

**W1 (WRONG)** `_48-c-memory.qmd`, p. 13, «بسته ۶۴ بایتی», @tbl-ch48-orders. Now: «وقتی به ستون بعد می‌رسیم، بسته‌های پیشین از حافظه نهان بیرون رفته‌اند، چون ۶۴ مگابایت در ۳۲ مگابایت حافظه نهان این رایانه جا نمی‌شود.»
The other reader is right on both points.

*Cause.* One column touches 4096 bundles = 0.26 MB, so the size of the whole table is not the reason. Processor, from the Windows call `GetLogicalProcessorInformationEx`: L1 32 KB 8-way 64 sets; L2 512 KB 8-way 1024 sets; L3 **four separate parts of 8 MB**, 16-way, 8192 sets each. My timing, 14 rounds, cases and orders shuffled, one thread, computer loaded; ratio = column order / row order, median of pairs (quartiles):

| used numbers | row length in memory | ratio |
|---|---|---|
| 4096 x 4096 | 4096 | 12.6 (12.0-13.3) |
| 4096 x 4096 | 4100 | 3.2 (2.9-3.8) |
| 4096 x 4096 | 4112 | 3.4 (3.1-3.7) |
| 4096 x 4096 | 4160 / 4224 / 4352 | 2.9 / 2.8 / 2.8 |
| 4096 x 4096 | 4608 / 5120 / 6144 | 4.0 / 5.5 / 5.4 |
| 1024 x 16384 | 16384 | 66 (54-76) |
| 1024 x 16384 | 16400 | 2.0 (1.8-2.2) |

Every table here has the same 16.8 million additions and at least 64 MB, yet the ratio goes from 2 to 66. The printed cause predicts the same ratio for all. A least-recently-used model of the three levels (random pages of 4 KB) gives the reason: with row length 4096 every bundle is fetched 16 times from beyond L3, with 4112 once. So the main cause is **set conflicts from a row length that is a power of two**. The remaining factor of about 3 is not separated: candidates are address translation (each number lies in another page), weaker prefetching, no vector instructions for spaced numbers, and L1 misses (in the model L1 misses at every step for both lengths).

*Small table.* It measures function calls. On this machine `sum()` of ONE number takes 1.8 µs; a row of 64 takes 2.2 and a column of 64 takes 2.0. So roughly 80-90 % of the 35 and 41 ms is call overhead. The ratio 1.2 would come out near 1 whatever the memory did: the control cannot fail. Remove it.

*What may be printed.* 4096: «حدود ده برابر» (stored run 8.9, mine 12.6, the other reader 13). 4112: «حدود سه برابر» (3.4 and 2.4). Always with: this computer, numpy, one thread, under load. No decimals. Heading: «حافظه: همان جمع، حدود ده برابر زمان». `measure.py` needs the case 4096 x 4112 in place of 64 x 64.

Corrected, ready to paste (table, then text):

> | طول ردیف در حافظه | تعداد جمع | ترتیب ستون نسبت به ترتیب ردیف |
> |:--|:--:|:--:|
> | ۴۰۹۶ عدد | یکسان | حدود ۱۰ برابر |
> | ۴۱۱۲ عدد (۱۶ عدد آخر خوانده نمی‌شود) | یکسان | حدود ۳ برابر |
>
> : نسبت زمان‌ها با یک رشته، روی همین رایانه مشغول. در اجراهای جداگانه، نسبت نخست میان ۹ و ۱۳ و نسبت دوم میان ۲ و ۴ بود.

> به ترتیب ردیف، همه عددهای بسته پیاپی مصرف می‌شوند (@fig-ch48-memory). به ترتیب ستون، عدد بعدی یک ردیف پایین‌تر و در بسته‌ای دیگر است. یک ستون به ۴۰۹۶ بسته نیاز دارد، یعنی فقط ۰٫۲۶ مگابایت. این مقدار در حافظه نهان جا می‌شود و ستون بعد می‌توانست همان بسته‌ها را دوباره به کار ببرد. پس چرا چنین نشد؟
>
> هر بسته نمی‌تواند هر جای حافظه نهان بنشیند. نشانی بسته در حافظه، چند جای مجاز آن را تعیین می‌کند. وقتی طول ردیف توانی از دو است، مانند ۴۰۹۶، نشانی بسته‌های یک ستون فاصله‌ای دارد که همه را به تعداد کمی از این جاها می‌فرستد. بسته‌ها یکدیگر را بیرون می‌کنند، در حالی که بقیه حافظه نهان به کار نمی‌آید. در ستون بعد، همان بسته باید دوباره بیاید: تا ۱۶ بار به جای یک بار. اگر هر ردیف فقط ۱۶ عدد درازتر شود، بسته‌ها پخش می‌شوند و نسبت از حدود ده به حدود سه می‌رسد، با همان تعداد جمع.
>
> سه برابر باقی‌مانده چند علت ممکن دارد: پردازنده عددهای پراکنده را کمتر از پیش می‌آورد، نمی‌تواند چند عدد مجاور را با یک دستور جمع کند، و باید نشانی صفحه‌های بیشتری از حافظه را پیدا کند. سهم هر یک را جدا نکرده‌ایم.

Follow-ups:
- Self-test 1: «چرا درازتر کردن هر ردیف به اندازه ۱۶ عدد، ترتیب ستونی را سریع‌تر می‌کند؟» Answer: «بسته‌های یک ستون دیگر بر سر همان چند جای حافظه نهان رقابت نمی‌کنند.»
- Sentence below the table: delete «برای جدول کوچک ترتیب تقریباً بی‌اثر است».
- Delete «جدول ۱۶ کیلوبایتی همیشه در حافظه نهان می‌ماند».
- Main idea: «وقتی داده در حافظه نهان جا نمی‌شود، یا ترتیب خواندن بسته‌ها را پیش از مصرف کامل بیرون می‌کند، ...».
- `handover.json`: `memory_order_ratio_in_cache` must go.

**W2 (WRONG)** `_48-i-order.qmd`, p. 27, sliding window, and self-test 1 with its answer. Now: «سه تصویر از هر چهار تصویر، مرکز فضای $k$ قدیمی را دوباره نشان می‌دهند. جای لوله در آن‌ها تازه نمی‌شود»; self-test: «چرا پنجره لغزان با ترتیب خطی، لوله را به جای واقعی‌اش نزدیک‌تر نمی‌کند؟»
It does bring the tube closer. The middle line is the first line of the third quarter, so the image built after line 96 already holds it: 31 x 4 + 2 = **126 ms** after the middle line, not 254. My simulation: that image shows the tube at an age of 124 ms; the full image after line 128 gives 254. The greatest age with zero calculation falls from 783 to 655 ms (33 instead of 39 mm). The goal is still missed, because the middle line comes only every 512 ms. Corrected:

> صفحه چهار برابر تندتر تازه می‌شود. سطر میانی در آغاز دسته سوم است. پس تصویری که پس از دسته سوم ساخته می‌شود، جای تازه لوله را ۱۲۶ میلی‌ثانیه پس از ثبت سطر میانی نشان می‌دهد، نه ۲۵۴ میلی‌ثانیه. این سود واقعی است. ولی سطر میانی هنوز هر ۵۱۲ میلی‌ثانیه یک بار ثبت می‌شود و سه تصویر بعدی همان جای لوله را تکرار می‌کنند. حتی با محاسبه در زمان صفر، بیشترین سن از ۷۸۳ فقط به ۶۵۵ میلی‌ثانیه می‌رسد. تصویرهای بیشتر در ثانیه، به معنای تصویرهای به همان نسبت تازه‌تر نیست.

Self-test 1: «چرا پنجره لغزان با ترتیب خطی، با چهار برابر تصویر، بیشترین سن را یک‌چهارم نمی‌کند؟» Answer: «سطر میانی فقط یک بار در هر ۱۲۸ سطر تازه می‌شود.»

**W3 (WRONG)** `_48-l-today.qmd`, first paragraph. Now: «ثبت حدود نیمی از کل را می‌گرفت.»
The abstract (Crossref, 10.1088/1361-6560/ab3e99) says something else: the total latency is about equal to **half of the acquisition time** of the golden-angle radial scan; half the acquisition time is the expected share of the acquisition alone; the acquisition is "the major contributor". So the acquisition makes nearly all of the delay, which also fits the lesson better. Corrected:

> تأخیر کل تقریباً برابر نصف مدت ثبت هر تصویر بود، و در این ثبت شعاعی، سهم مورد انتظار خود ثبت همین نصف است. پس بیشترین بخش تأخیر از ثبت می‌آمد، نه از بازسازی.

**W4 (WRONG)** `_48-z-closing.qmd`, «رایانه.» (and `_48-c`: «۳۲ مگابایت حافظه نهان این رایانه»). Now: «پردازنده ۱۶ هسته‌ای با ۳۲ مگابایت حافظه نهان مشترک». The system reports four parts of 8 MB, one for each group of four cores; one thread fills only its own part. Corrected: «پردازنده ۱۶ هسته‌ای؛ حافظه نهان آخر آن چهار بخش ۸ مگابایتی است و هر بخش به چهار هسته تعلق دارد».

## MISLEADING

**M1 (MISLEADING)** `_48-j-answer.qmd`, pp. 28-29: is 9.2 mm robust? It is not pure luck, but it is not «همیشه» either. My variants of the largest age:

| case | ms | mm |
|---|---|---|
| printed: largest of 70 images | 183 | 9.2 |
| longest measured calculation (25.9) together with the longest screen wait (16.7) | 193 | 9.6 |
| tube moves along the phase-encoding direction (looks 31 ms older, not 21) | about 193 | 9.7 |
| both of these | about 204 | 10.2, missed |
| printed case and one computer delay of 44 ms, the value printed in Ch 38 and 41 | 227 | 11.4, missed |

Noise of 0.06 moves the place by only 1 ms. The direction of motion (along the readout, `chain.py`) is stated nowhere. By the definition of Ch 41 the chain is not proved real-time: 183 is a largest value **seen** in 9 seconds. Replace «عددها هم برای ۷۰ تصویر روی یک رایانه است. تصویر بعدی ممکن است دیرتر برسد.» with:

> این عدد بیشترین مقدار **دیده‌شده** در ۷۰ تصویر است، نه حد اثبات‌شده (@sec-ch41). در @sec-ch41 دیرکرد رایانه‌ای پرکار تا ۴۴ میلی‌ثانیه هم دیده شد؛ یک دیرکرد مانند آن، فاصله را به حدود ۱۱ میلی‌متر می‌رساند. جهت حرکت هم اثر دارد: لوله اینجا در راستای خوانش پیش می‌رود. در راستای کدگذاری فازی، لوله حدود ۱۰ میلی‌ثانیه پیرتر دیده می‌شود. پس هدف در این آزمایش برآورده شد، ولی «همیشه» اثبات نشد.

Add to the conditions in the opening: «لوله در راستای خوانش حرکت می‌کند.»

**M2 (MISLEADING)** `_48-i`, p. 27: «این روش وقتی سود دارد که هر دسته سطر خودش از مرکز بگذرد، مثل خط‌های شعاعی». Then the centre is averaged over the whole window. The chapter's own source says so: for radial scans the latency is half the acquisition time, and falls to a quarter only with a filter that suppresses the centre of the older spokes (abstract of borman2018latency). In my run with four interleaved Cartesian sets the tube looked 140 to 260 ms older than the middle of the newest set. Corrected:

> اگر هر دسته خودش از مرکز بگذرد، مثل خط‌های شعاعی (@sec-ch13)، هر تصویر داده تازه‌ای از مرکز دارد. ولی مرکز دسته‌های پیشین هم در آن است و جسم در جایی میان جای تازه و جاهای قدیمی دیده می‌شود. برای تصویر تازه‌تر باید سهم مرکز خط‌های قدیمی را کم کرد. در کار بورمان و همکاران، چنین صافی‌ای تأخیر ثبت شعاعی را از نصف مدت ثبت به یک‌چهارم آن رساند [@borman2018latency].

**M3 (MISLEADING)** `_48-i`, p. 27, @tbl-ch48-lines: «حتی با یک‌چهارم سطرها و رایانه‌ای بی‌نهایت سریع، هدف برآورده نمی‌شود». This hangs on the 60 Hz screen: 207 ms holds its longest wait, 16.7. With 120 Hz it is 199 ms = 9.9 mm. Corrected: «با این صفحه ۶۰ هرتزی، حتی با یک‌چهارم سطرها و رایانه‌ای بی‌نهایت سریع، هدف برآورده نمی‌شود؛ صفحه‌ای دو برابر تندتر هم آن را فقط با یک میلی‌ثانیه حاشیه برآورده می‌کند.»

**M4 (MISLEADING)** `_48-h-circuit.qmd`, p. 25: «پس یک نسخه از مدار سریع‌تر از کارت نیست». It compares the circuit with 0.5 ms, the bare calculation, against the main idea of lesson f. The whole way through the card takes 5.0 ms (quarter of the lines) to 8.9 ms (all). Corrected:

> کارت همین جمع را همراه با همه تبدیل‌ها در ۰٫۵ میلی‌ثانیه حساب کرد، ولی کل راه آن، با کپی و راه‌اندازی، ۵ تا ۹ میلی‌ثانیه بود. مدار ۴٫۲ میلی‌ثانیه فقط برای جمع می‌خواهد و تبدیل دوم هنوز مانده است. پس یک نسخه از مدار، سود روشنی در سرعت ندارد.

**M5 (MISLEADING)** `_48-h`, pp. 24-25: that the circuit never ran on a chip stands only in the tools section. In the lesson 125 MHz reads as achieved. The last tick holds a 38-bit sum of three numbers, rounding, a range test and a selection; whether it fits in 8 ns was not tested. Add after the time formula: «این زمان حساب شده است، نه سنجیده. مدار را شبیه‌سازی کردیم و ابزار آن را به قطعه‌های تراشه تبدیل کرد، ولی روی هیچ تراشه‌ای اجرا نشده است و نمی‌دانیم با ۱۲۵ مگاهرتز درست کار می‌کند یا نه.»

**M6 (MISLEADING)** `_48-h`, p. 25, memory. The weights are missing: 128 x 128 x 32 x 4 bytes = 2.1 MB, for **every** number of recorded lines. The reader concludes that a quarter of the lines needs 0.5 MB. Add: «وزن‌ها هم ۲٫۱ مگابایت می‌خواهند و با کم شدن سطرها کوچک نمی‌شوند.» And «زمان مدار پراکندگی ندارد» needs «به شرط آن که نمونه و وزن در هر گام آماده باشند؛ حافظه بیرونی گاهی انتظار می‌آورد».

**M7 (MISLEADING)** `_48-f-card.qmd`, p. 21, 16 against 470 ms: one processor thread against the whole card. The same chapter shows that four threads halve the time. Add: «این عدد برای یک رشته است؛ با چند رشته کوتاه‌تر می‌شود.» Also, 0.18 ms per reconstruction assumes that nothing has to be started or copied inside the loop.

**M8 (MISLEADING)** `_48-f`, p. 21, «چهار کارت». Table 5 of schaetz2017realtime (matrix 128: 8.3, 13.1, 13.5, 13.8) is only for dividing the **receivers** among cards. The paper's result is that it also gives different images to different cards, and so reaches up to 30 images per second. Corrected, after the numbers: «این عددها برای تقسیم گیرنده‌ها میان کارت‌هاست. همان گروه تصویرهای پیاپی را هم میان کارت‌ها تقسیم کرد و تا ۳۰ تصویر در ثانیه رسید.» Also «تصویرهای بی‌درنگ قلب»: Table 5 is a speed test by matrix size; write «تصویرهای بی‌درنگ».

**M9 (MISLEADING)** heading `_48-j`, p. 28: «زنجیره‌ای که دست را دنبال می‌کند». Nothing followed a hand, and the warning on the next pages says so. Heading: «پاسخ: زنجیره‌ای که لوله را دنبال می‌کند». No other sentence suggests that use on a person is safe or permitted; the warning box is clear.

## UNCLEAR

**U1 (UNCLEAR)** `_48-i`, p. 27: «با $R=8$ نوفه از این هم بیشتر می‌شود» hides the reason why 16 lines are no way out. With this array my mean is about 31 times the noise of the full image (at R=4 2.7). Text: «با $R=8$ و همین گیرنده‌ها نوفه ده‌ها برابر می‌شود؛ این راه بسته است.» Say also that the pixel size stays the same with 32 lines: «اندازه پیکسل عوض نمی‌شود؛ بها نوفه است، به شرط آن که نقشه حساسیت درست باشد.»

**U2 (UNCLEAR)** `_48-h`, @tbl-ch48-three, «پراکندگی زمان: بزرگ» for the card. The calculation itself was very steady (0.172 to 0.179 ms); the scatter comes from collecting, copying and starting (whole way 2.9 to 14.7 ms). Write «بزرگ، در کپی و راه‌اندازی».

## WISH

- **S1** p. 20, languages: the statement on CUDA is right (NVIDIA's guide 13.5). Add: «[HIP]{.ltr} زبان مشابهی برای کارت‌های [AMD]{.ltr} است و [SYCL]{.ltr} لایه‌ای است که می‌تواند روی [OpenCL]{.ltr} یا [CUDA]{.ltr} کار کند.» Sources opened: rocm.docs.amd.com "What is HIP" (7.17.0, "for AMD GPUs"), khronos.org/sycl (SYCL 2020 rev 11).
- **S2** Lesson i does not name two usual next steps: recording only part of the outer lines, and prediction of the motion (Ch 41, lesson e, has it). One sentence with a reference is enough.
- **S3** @tbl-ch48-today: the maker's document is dated 3 September 2022; say so beside «دیده شد». It also advises against large reconstructions.
- **S4** Gadgetron: the repository is not archived, last change August 2026, last numbered version 4.1 of 2019.
- **S5** `combine.v` has no reset: if a pixel is broken off before `last`, the next one starts from a wrong sum. One comment line is enough.

## Which times are fragile

| Place | Printed | Print instead |
|---|---|---|
| orders of the sum | 8.9 and 1.2 | «حدود ۱۰» and «حدود ۳», new control (W1) |
| threads | 1.41, 2.07, 1.80 | «حدود ۱٫۵»، «حدود ۲»، «حدود ۲»; all ranges overlap. Say «هشت رشته سود روشنی بر چهار رشته نداشت» |
| three products | 127 and 98 ms | «حدود یک‌چهارم کمتر»; ranges 111-157 and 76-118 overlap |
| card, line of @eq-ch48-card | 3.8 + 1.3 b | keep, but say that the smallest times give 2.0 + 0.8 b: half as long on a free computer |
| card against processor | 5.0 and 7.8 ms | «چند میلی‌ثانیه»; ranges overlap |
| P, B, 4.8 | 25, 5.3 | «حدود ۲۵»، «حدود ۵»، «حدود ۵»; B counts only the bytes asked for: a write may first fetch the bundle |
| tail | «گاهی تا ۲٫۷ برابر میانه» | true for a quarter of the lines; with all lines the same function reached 4.6 times (108 against 24 ms). Print both |

Solid (ranges do not overlap): 347 to 24 ms, 223 to 7.8 ms, 48 to 12 ms, and the chain 1177 / 861 / 210.

## Answers to the special questions
1. Correct: age from the echo of the middle line; largest age = age at display + image interval (this also holds when the display times vary). 4 ms per line, 2 mm and 32 receivers are realistic. Robustness: M1. The delay inside a real screen is not counted; the chapter says so.
2. W2, M2, U1.
3. W1, W4, table above. False sharing is not in the chapter.
4. M4, M7, M8, S1.
5. The circuit is right. I let Yosys turn `combine.v` into single gates (240 registers) and evaluated them with my own program: 80 pixels, pauses in the input, 26 results at the ends of the scale, **0 wrong**, 2 ticks. The check can fail: with a 32-bit sum 8 wrong, without rounding 50 wrong. 38 bits are needed exactly (largest sum 2^36). 4 multipliers and 112 registers confirmed for the Xilinx target. The old circuit did take the wrong bits.
6. The definition agrees with Ch 41; the 44 ms seen there is missing here (M1).
7. W3, S3, S4. BART: the streaming page says what the text says.
8. M9 only.
9. Below.

## References
Title, authors, year, volume and pages agree with Crossref or DataCite for all six articles and BART 1.0.00.

| Key | Opened | Claim |
|---|---|---|
| mackenzie1993lag | author's page | agrees (8.3 / 75 / 225 ms; 911 / 1059 / 1493 ms; 3.6 / 11.3 %) |
| borman2018latency | abstract | "three times lower ... with our sampling parameters": add «با پارامترهای آن‌ها»; see M2 |
| borman2019reconsocket | abstract | 221, 21, 3889, 300 agree; **W3** |
| stone2008gpu | abstract | agrees |
| sutton2003field | abstract | agrees; the factor 60 belongs to the interpolator **together with** the nonuniform fast transform |
| schaetz2017realtime | full text stored by the writer | numbers agree; **M8** |
| hansen2013gadgetron | abstract | agrees |
| bart2026, bart2026streaming | DOI record; page | agree |
| siemens2022openrecon | page | agrees; S3 |

## Not checked
- Times of the graphics processor: `pyopencl` is not installed here, so that test was skipped and I could not repeat them. The other 18 tests of the companion pass.
- The live chain was not run again; I used the stored values.
- Timing of the circuit on a chip.
- The field model was checked by formula and operation count only; I did not repeat the errors of @tbl-ch48-segments or the 28 % and 1 %.
- Full texts of both Borman papers, Stone, Sutton and Hansen.
- The causes of the factor of about 3 that remains in W1, one by one. The cache model assumes simple indexing of the last level.
- The old chapter: only its headings, circuit and transpose section were compared.
