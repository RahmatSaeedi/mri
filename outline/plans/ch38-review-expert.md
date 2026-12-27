# Chapter 38: review of the subject expert (2026-12-24)

Counts: WRONG 4, MISLEADING 8, UNCLEAR 4, WISH 4. Own programs: `_render/review-ch38-expert/sim.py`, `sim2.py`, `sim3.py` (nothing imported from the companion; only the measured delays are read). Sources in `dl/` there.

**Verdict on the opening.** The answer is right. Own k-space (0.5 mm grid, direct sums) and own Bloch steps, slice at +20 mm, 8515.5 Hz, 0.5 s:

| Phase of the rows | Energy out of place | Object |
|---|---|---|
| the same in every row | 0 | in its place |
| linear, 0.748 turn per row (exact starts, free oscillator) | 0.751 | sharp, −32.28 mm |
| measured late starts, free oscillator | 0.424 | smeared |
| only random, 0.1 rad (3000 images) | mean 0.0067, 99th percentile 0.025 | |

So 32 mm is confirmed. It belongs only to this TR and this slice: 0.1 ms more TR moves the image by another 0.85 field of view. The same rule holds for refocusing pulses (there the error counts twice) and for the receiver's own offset; the chapter does not say either (M2, M3).

## WRONG

**W1 (WRONG)** `_38-n-examples.qmd`, example 1, «تفسیر». Now: «خطای یک در صد هزار در گرادیان، نتیجه را ۰٫۲ میدان دید عوض می‌کند. پس این جابه‌جایی را نمی‌توان با محاسبه پس از اسکن مطمئن درست کرد». Problem: the phase is −2πδt with δ the NUMBER set in the oscillator. A wrong gradient moves the slice, not this phase. δ and TR come from one clock and are known exactly, so the shift CAN be calculated afterwards, if the rounded tuning word and the played times are used. What cannot be repaired without a record is the irregular start. How I know: equation 38.3 contains no gradient. 32 bits at 125 MHz: steps of 0.029 Hz, rounding error at most 0.012 turn per 0.8 s, but 0.47 turn over 32 s.
Paste: «**تفسیر.** جابه‌جایی را فقط کسر آخر از نوزده هزار دور تعیین می‌کند. اگر $T_R$ فقط ۱۰ میکروثانیه عوض شود، تصویر ۰٫۲۴ میدان دید دیگر جابه‌جا می‌شود. وقتی بسامد واقعی نوسان‌ساز و زمان واقعی هر پالس ثبت شده باشد، می‌توان این فاز را پس از اسکن هم حساب و حذف کرد. ولی هر برش و هر $T_R$ تصحیح دیگری می‌خواهد، و اگر زمان پالس‌ها ثبت نشده باشد، راهی نمی‌ماند. شمردن فاز از مرکز پالس این کار را بی‌نیاز می‌کند.»

**W2 (WRONG)** `_38-i-phase.qmd`, «مظنون‌ها». Now: «اگر جریان آن از سطر به سطر کمی تغییر کند … یک درصد خطا ۲۹ درجه می‌سازد.» Problem: if the current of the slice axis is 1 % too large, the rephasing lobe is 1 % too large as well, and the phase cancels. Own Bloch sum over the 5 mm slice: selection lobe alone +1 %: −28.5°; rephaser alone: +28.8°; BOTH lobes +1 %: 0.0° (signal −1 %). The program computes one lobe only.
Paste: «**گرادیان برش؟** گرادیان برش دو بخش دارد: بخش زمان پالس و بخش بازفازساز (@sec-ch14). اگر هر دو به یک نسبت خطا داشته باشند، فازها یکدیگر را حذف می‌کنند. ولی اگر سطح فقط یکی از آن‌ها در یک سطر یک درصد عوض شود، فاز در ۲۰ میلی‌متری ۲۹ درجه تغییر می‌کند و در مرکز نه. مظنون خوبی است، ولی در شبیه‌سازی مریم گرادیان همه سطرها دقیقاً یکی بود.»

**W3 (WRONG)** `_38-d-clock.qmd`, «ریز بودن و تکرارپذیر بودن», last sentence. Now: «چنین کنسولی در ۳ تسلا کار می‌کند، چون رویدادها در هر سطر روی همان گام می‌افتند». Problem: wrong cause, and it contradicts the final answer, where late rows do no harm to the phase. With transmitter and receiver both counted from one uninterrupted f0, the tick on which a pulse starts does not enter the carrier phase at all. «Same tick» would matter only if an oscillator were restarted with the event.
Paste: «با این حال، چنین کنسولی در ۳ تسلا کار می‌کند. لحظه روشن شدن پالس فاز موج را تعیین نمی‌کند: نوسان‌ساز عددی فرستنده و گیرنده بی‌وقفه و با یک ساعت می‌شمارند، و جدول فقط عددی به فاز فرستنده می‌افزاید. اگر نوسان‌سازی همراه هر رویداد از صفر شروع شود، این استدلال درست نیست و یک گام خطا بیش از یک دور فاز است.»

**W4 (WRONG)** `tbl-ch38-event`, `tbl-ch38-axis`, `fig-ch38-axis`, example 2. The gain is switched on and never off. As printed, the amplifier is on while the echo is received. This is the fault the plan reproaches the old table with. Chapter 35 now fixes the order: diodes on, current checked, gain on, pulse, gain off, diodes off, receive (`sequence_order`); the bench needs gain off too (`bench_blanking_needed`).
Change the row «پالس پایان می‌یابد» in both tables to «پالس پایان می‌یابد؛ بهره قطع» (same tick 278154: ONE line of the table, because two lines would need the waiting time zero of lesson h). Paste after the paragraph on 20 µs:
«پس از پالس ترتیب برعکس است. در طرح ۳ تسلا، اگر صفر را آغاز پالس بگیریم، فرمان دیودها در $-52$ و بهره در $-20$ میکروثانیه وصل می‌شود. در پایان پالس، نخست بهره قطع می‌شود و در طرحی کند تا ۲۵ میکروثانیه طول می‌کشد. فقط پس از آن دیودها خاموش می‌شوند، که ۱۰ میکروثانیه دیگر می‌خواهد. پس گیرنده حدود ۱۱ تا ۳۵ میکروثانیه پس از پالس آماده است (@sec-ch35-d-wait). در دستگاه رومیزی دیود فرمان‌پذیر نداریم، ولی بهره باید در پایان پالس قطع شود، وگرنه نوفه تقویت‌کننده به گیرنده می‌رسد.»

## MISLEADING

**M1** `_38-b-tolerance.qmd` («حداکثر حدود ۱ درصد انرژی»), exercise 2, answers 2 and 9, derivation 1. $1-e^{-\sigma^2}$ bounds the AVERAGE over many scans, not one image. In 3000 own images with 0.1 rad: mean 0.67 %, 17 % of the images above 1 %, one in a hundred above 2.5 %. With 0.3 rad: mean 5.8 %, one in ten above 10.6 %.
Paste: «… به طور میانگین حداکثر حدود ۱ درصد انرژی تصویر در راستای کدگذاری فازی پخش می‌شود. در شبیه‌سازی جسم ما میانگین ۰٫۷ درصد بود؛ در یک تصویر تنها ممکن است دو یا سه برابر آن شود، چون خطای چند سطر مرکزی سهم بزرگی دارد.» Exercise 2: «به طور میانگین، حداکثر چند درصد …». Derivation 1, step 3: add «این میانگین اسکن‌های بسیار است، نه حد بالای یک اسکن.»

**M2** `_38-i-phase.qmd`, Pulseq sentence. «زمان مرکز پالس» will be read as $t_p$ of equation 38.3, counted from the start of the scan. That would be exactly the fault. In `writeTSE.m` (lines 202 to 205) it is `calcRfCenter`: the time from the START OF THE PULSE SHAPE to its centre, for excitation AND refocusing. The specification does not state the origin in words, but its example settles it: −3.35 ppm, centre 4000 µs, `phase_ppm` 0.0841 rad/MHz = 2π·3.35·0.004, «leading to the phase at the RF pulse center of 0».
Paste: «در [Pulseq]{.ltr} زاویه اختلاف بسامد از **آغاز** همان پالس شمرده می‌شود، نه از مرکز آن. پس نویسنده توالی باید فاز آغاز را درست کند. برنامه نمونه آن برای پالس برانگیزش و پالس‌های بازکانونی $-2\pi\delta$ ضرب در فاصله آغاز تا مرکز همان پالس را به فاز می‌افزاید [@pulseqtse2026]. آنگاه فاز در مرکز هر پالس همان فاز خواسته‌شده است. در پالس بازکانونی خطای فاز دو برابر به اکو می‌رسد: ۰٫۱ رادیان خطا، ۰٫۲ رادیان می‌شود.» Own Bloch with crushers: 0.1 gives 0.200 rad. For an echo train a free oscillator is worse still: with 10 ms between echoes the first refocusing pulse stands 0.58 turn away from the wanted phase.

**M3** Same lesson: the receiver is treated as always at f0. Real protocols shift the field of view in the readout direction with a receiver offset, and the same fault returns. 20 mm on the bench is 3125 Hz; with a free receiver oscillator and TR 0.5 s that is 1562.5 turns per row: the image moves by HALF a field of view in the other direction. Tolerance of the start 5.1 µs.
Paste after the remedy: «همین قاعده برای گیرنده هم هست. برای جابه‌جا کردن میدان دید در راستای خوانش، بسامد گیرنده را هنگام خوانش کمی عوض می‌کنند؛ برای ۲۰ میلی‌متر در دستگاه رومیزی ۳۱۲۵ هرتز. اگر این نوسان‌ساز آزاد بچرخد، در هر نیم ثانیه ۱۵۶۲٫۵ دور می‌زند و تصویر در راستای **دیگر**، راستای کدگذاری فازی، نصف میدان دید جابه‌جا می‌شود. زاویه گیرنده را هم باید از مرکز اکوی همان سطر شمرد.»

**M4** `_38-f-axis.qmd`: «ورودی را نمی‌توان زودتر دریافت کرد» and self-test 2. True for the numbers, false for the command. The filters need 320 µs of signal around each output (chapter 36: the converter must be on before the window). For the sample of 4400 the converter must run from $4400+7-160=4247$ µs. A table that opens reception at 4400 loses the first three image samples.
Paste: «ولی گیرنده باید زودتر **روشن** شود. هر عدد خروجی از ۳۲۰ میکروثانیه سیگنال ساخته می‌شود، نیمی پیش از لحظه آن و نیمی پس از آن. برای نمونه ۴۴۰۰، مبدل باید دست‌کم از $4400+7-160=4247$ میکروثانیه کار کند. عددهای پیش از پر شدن فیلتر کنار گذاشته می‌شوند.» Add a row «گیرنده روشن» to the table (4247; 5539.8 µs from the first command).

**M5** `tbl-ch38-axis`, row of the gain, and example 2 («چون هر دو یک مسیر دارند»). The enable line does not pass the tuned coil; the 7 µs are the delay of the pulse envelope IN the coil. The 20 µs must lie between the two signals at the amplifier. The numbers are right by luck of the construction; a reader with another enable delay gets a wrong rule.
Paste in the text: «سیم اجازه از سیم‌پیچ نمی‌گذرد. فرمان آن ۲۰ میکروثانیه پیش از **فرمان** پالس می‌رود، چون هر دو در تقویت‌کننده به هم می‌رسند.» In the table: «در جسم» and «تأخیر مسیر» of this row «—». Example 2: «فاصله وصل شدن بهره تا پالس همان ۳۰ میکروثانیه است، چون هر دو باید در تقویت‌کننده با این فاصله برسند.»

**M6** `_38-h-stop.qmd`: «مهلت آن در @sec-ch35 حدود ۱۰۰ میکروثانیه است», and the data table. Chapter 35 now says: 100 µs is the length of ONE test, an upper bound; built trips aim at a few µs.
Paste: «تنها حفاظت تقویت‌کننده از موج بازتابیده: این کار باید در چند میکروثانیه انجام شود. ۱۰۰ میکروثانیه مدت یک آزمون ترانزیستور و فقط حد بالاست (@sec-ch35).»

**M7** `fig-ch38-stop` and its caption. The stop line opens the COMMAND between counter and amplifiers. An amplifier without input still has its gain on, and a gradient command that vanishes is not a ramp. The text («قطع بهره»، «شیب مجاز») is right, the figure is not. Move the end of the red arrow to the box of the amplifiers, with two labels: «قطع بهره» and «گرادیان با شیب به صفر». Caption: «… هر کدام به تنهایی و با سیم، بهره تقویت‌کننده را قطع و جریان گرادیان را با شیب مجاز صفر می‌کند.»

**M8** `tbl-ch38-contract` lacks the interface on which layer 2 rests: the probe of the power monitor. With its cable out it reads zero watts, which looks perfectly safe. No row covers this, and the lesson says «absence must be seen».
Paste (row): «پایش توان | نمونه‌ای از توان رفت و بازگشت پس از تقویت‌کننده | پیوسته | «صفر وات» هنگام پالس خطاست: قطع بهره». And one sentence: «پایشی که کابلش جدا شده است، صفر وات نشان می‌دهد و بی‌خطر به نظر می‌رسد. پس باید در هر پالس وارسی شود که توانی دیده شده است.» The source (Prier 2021) reports averages, watchdog, latch and blanking; it does not report such a test, so do not cite it here.

## UNCLEAR

**U1** `_38-h-stop.qmd`, watchdog. «پیام باید از پیشرفت واقعی جدول ساخته شود» and example 3 with 250 ms do not fit together: a bench row has a pause of almost half a second in which the table does not advance, so a healthy scan would be stopped. Paste: «انتظارهای طولانی را در جدول به تکه‌های کوتاه‌تر از مهلت تقسیم می‌کنیم تا شمارنده در مکث‌های عادی هم پیام بدهد.»

**U2** Opening and title of lesson a say «رایانه معمولی»; measured was one busy server with a Python program. The limits in the text are honest and sufficient. Add that late starts came in groups (starts 287 to 295 and 602 to 616 of the second method): «دیرکردها دسته‌دسته می‌آیند، پس «شش سطر از ۶۴» فقط میانگین است.» May be concluded: such a program gives no guarantee. May not: a rate for other computers, an upper limit, or the delay at a cable.

**U3** `_38-j-data.qmd`, MaRCoS: «از یک اجرا تا اجرای دیگر». The paper says that the jitter between a pair of pulses 100 ms apart was below the 1 ns resolution of a 1 GS/s oscilloscope. It does not say «run». Paste: «در [MaRCoS]{.ltr} لرزش زمانی میان دو پالس با ۱۰۰ میلی‌ثانیه فاصله کمتر از یک نانوثانیه بود، یعنی کمتر از دقت ابزار اندازه‌گیری [@marcos2023].»

**U4** `_38-i-phase.qmd`, remedy 1 and the 32 mm: say once that the number belongs to this TR: «این ۳۲ میلی‌متر فقط برای $T_R$ دقیقاً نیم ثانیه است؛ با ۰٫۱ میلی‌ثانیه تغییر، جابه‌جایی ۰٫۸۵ میدان دید دیگر عوض می‌شود.»

## WISH (dropped from the old chapter, not found in finished chapters)

- **S1** Transmit calibration (which number in the table gives 90°, repeated for each patient): only in the old 42. One paragraph in lesson e or a place in 41.
- **S2** Waiting for an external trigger (heartbeat, breathing): a table line whose waiting time is not known in advance; needs a time limit, or the counter waits for ever. Lesson c, two sentences; circuit in 39.
- **S3** Several transmit channels must keep their RELATIVE phase (chapter 33 has two ports): one sentence in lesson d.
- **S4** Spurious lines and the tuning word are in chapter 36 (32 bits, 6 dB per phase bit). One reference in lesson e is enough: a spurious line at a slice frequency excites that slice.

## Old faults named in the plan: tested against the old text

Right: zero wait gives $2^{32}-1$ (34.4 s at 8 ns); outputs keep the last event; reset leaves amplitude, phase and gradients; rephaser four times too large; echo 280 µs early; tuning word above $2^{32}$; 16 bytes, not 12; 122.88 MHz; CIC is symmetric.
**Not right:** «gate bit off in the pulse, on in reception = amplifier gain on while receiving». In the old text `unblank` is the line of the T/R switch and the protection of the PREAMPLIFIER, and `tx_gate` is the amplifier. The old table was consistent; the name was ambiguous. Correct the plan's row; the text of the chapter does not repeat it.

## Recalculated, agrees

All tolerances of table 38.2 (0.125 and 7.5 ns; 0.074, 0.16, 0.58, 1.6 µs) and 1.87 µs; 10 % of TR = 50 ms; both time tables and ticks; 2.7 µs of rounding; 1 ppm = 32 µs; 115° per 2.5 ns, 230° per metre; I/Q values and turning sense; mirror 1.0 %, 0.9°, 1.6 %; DAC steps; second slice −190 and −440 mm, amplitude ratio 0.316 (0.44 from sin 26°); phases of the rows; 27 pixels; SAR 76 and 152 W/kg, 0.53 and 0.26 s; data rates, 9 MB, 2.1 MB, 33 kB; examples 2 and 3; exercises 1, 3 to 9. A 14-bit converter does not decide; the update time does: agreed.

## Sources opened

Agree: Microsoft (Sleep), Adam 2021 (tables 1, 2), Stang 2005, Compton 1987, Frank 1995, de Vos 2021 (20 µs, gain off immediately after the pulse), Prier 2021, Nexus, MaRCoS (preprint on arXiv; except U3), AMD, MHRA 2026. MHRA states the factor 2 for 10 s twice: in the main text (page 23) for SAR in general, and in the appendix for local coils. The use here is supported. RFSoC: my search in Europe PMC and Crossref also found no MRI console; the careful sentence may stay.

## What the handover must give

| For | Keys to add |
|---|---|
| 39 | `table_rule`: round times, not waits; events of one tick are ONE line; wait 0 is forbidden or must be handled; `end_state` and `reset_state`: gain off, pulse 0, gradient ramp to 0; `max_wait` below the watchdog's time; `external_trigger_timeout`; `pulse_time_limit` as a separate circuit; oscillators never restarted |
| 40 | `phase_reference_rule`: reference at f0, offset from the pulse centre; the loopback test at 20 mm offset as a comparison test for consoles |
| 41 | `computer_delay_*` (exist), `buffer_time_min` above 44 ms for that computer, buffer-empty event marks the data; what software must not supervise alone |
| 42 | origin of the phase in Pulseq = START of the shape, for pulse and reception; correction −2πδ·centre; path delays 20 / 7 / 167 µs; receiver on 160 µs early |
| 43 | row number and validity mark with each row; label time minus 167 µs; 205 MB/s, 9 MB buffer; start time of each row stored |

Read from 35 by name instead of typing: `sequence_order`, `diode_lead_time`, `unblank_lead_time`, `dead_time_*`, `first_clean_sample_*`, `mismatch_trip_time`. Remove the unused `RING` line.

## What finished chapters must change

- **36**, `_36-g-clock.qmd` line 42 («فاز آن سطر عوض می‌شود»): true only if the receiver's oscillator restarts with reception. With one that never stops, as in 38, the phase stays. Add: «اگر نوسان‌ساز عددی گیرنده همراه دریافت از صفر شروع شود».
- **35**: nothing; 38 follows it.
- `outline/status.md`, row of Ch 14 («MHRA states it only for local transmit coils»): not right, see above; matters for 37 and 63.

## Not checked

No hardware. MaRCoS in the journal version. Whether commercial consoles count the offset from start or centre: no open document found, so say nothing about them. Prices and current products are not in the chapter. The images of my simulation were compared by numbers, not by eye. Print: contact sheets of p07 to p30 and six single pages; the rest read in the source. Values of 35 are those of its present handover, in revision.
