# Chapter 42: review of the subject expert (2026-12-24)

**Counts: WRONG 4, MISLEADING 9, UNCLEAR 2, WISH 5.** The answer of the puzzle is right and its numbers are reproduced by my own route.
Programs: `_render/review-ch42-expert/own/` (`bloch.py`, `run1.py`, `run2.py`, `run3.py` use nothing of the companion; `blind.py` imports it on purpose, because there the TEST is what is tested). Sources opened: `_render/review-ch42-expert/dl/`.

## Answers to the seven questions

**1. Puzzle: confirmed.** Own Bloch program (10 us steps, 961 places, waveforms typed in from the file):

| slice (mm) | error of refocusing pulse 2z/7.5 (turns) | echoes 1, 2, 4, 8, healthy | the same, counted from the centre | image, own phantom |
|---|---|---|---|---|
| 0 | 0 | 0.78 0.87 0.77 0.63 | same | 1.00 |
| 5 | 1.333 | same | 0.78 0.54 0.40 0.31 | 0.515 |
| 10 | 2.667 | same | 0.78 0.55 0.41 0.33 | 0.529 |
| 15 | 4 | same | same as healthy | 0.996 |
| 20 | 5.333 | same | 0.78 0.53 0.38 0.30 | 0.490 |

- First echo: size unchanged, phase turned by 2 psi (120 and -119 degrees). A single echo loses no signal, only its phase: the text is right.
- Both pulses are miscounted. The 90 pulse is wrong by 2z/5 turns, whole for contiguous 5 mm slices, so here only the refocusing pulses do damage. At 3 mm the 90 pulse alone gives a second echo of 0.45. At 7.5 mm nothing is lost.
- Half a turn is healthy (exercise 4 right).
- An experienced person would name first: the CPMG condition (phase of refocusing against excitation), then gradient delay or an unbalanced slice gradient, eddy currents, an offset oscillator that is not reset. "Counted from the start of the block or of the gate" is another near rival; at 15 mm it gives 2.17 and 0.37 turns, so it is excluded. The exclusion of the gradient delay needs repair: M1.

**2. Origin of the phase: the START of the pulse shape** (delay not included, shape begins at the edge of its first step). Specification 1.5.2 (28 Apr 2026): the column table says only "Phase offset, rad". Its RF example (offset -3.35 ppm, centre 4000 us, 0.0841 rad/MHz) is said to give "the phase at the RF pulse center of 0": 2 pi x 3.35 x 0.004 = 0.0842, true only for counting from the start. The project's own code says it outright: `simRf.m` and `Sequence.m` use exp(i(phase + 2 pi f t)) with t from the start of the shape; the help of `mr.calcRfCenter` prints the compensation `-2*pi*freqOffset*calcRfCenter(rf)`; `writeTSE.m` lines 204-205 do it for both pulses; PyPulseq `sequence.py` has the same expression. The writer's inference is right and can be printed more firmly (U1). The source of the Siemens interpreter is not public: not checked. Chapter 38: valid convention, not an error, and its lesson i already says that Pulseq counts from the start. Only the SIGN needs a sentence (M5).

**3. Receive delay: both right.** From the impulse response of four stages plus 61 taps: 159.984 + 7 = 167.0 us (dwell 50) and 63.984 + 7 = 71.0 us (dwell 20); 76.784 (24) and 31.984 (10).

**4. Not independent enough, and narrower than the text says:** W1.

**5.** Format, units, rasters, columns, extensions, quaternion, signature, soft delay: right. State table: W2, W3, M2, M3. No advertising found.

**6.** No sentence permits a run on a person or calls a checked file safe. Agrees with 29, 31, 37, 41. One wish (S1).

**7.** References: list at the end. "Not run" is said clearly enough (caption of the state table, tools section).

## WRONG

**W1 (WRONG)** `_42-g-record.qmd:26-30, 54` and `_42-z-closing.qmd:191`. Now: «سپس هر رویداد ثبت‌شده را با خواسته‌اش مقایسه می‌کنند» and «دامنه‌ها، لحظه‌ها و گرادیان‌ها درست‌اند». Problem: `compare.windows()` and `wish()` contain only the pulses and the SLICE gradient. Read gradient, phase gradient, receive window and gain command are never compared.
How I know: `blind.py`. NOT seen by the test nor by the limits: read and phase outputs swapped; read gradient reversed; phase gradient missing; read gradient 13 us late; receive window 96 us late; no gain command; shared parser doubling frequency and phase.
Best repair: extend `wish()` and `report()` to all three gradients, the receive window and gain; then the sentences become true. If not, paste:
«در برنامه همراه، پالس‌ها و گرادیان **برش** مقایسه می‌شوند. گرادیان خوانش، گرادیان فاز، پنجره دریافت و فرمان بهره در این مقایسه نیستند. اگر دو خروجی خوانش و فاز جابه‌جا وصل شده باشند، این آزمون چیزی نشان نمی‌دهد. برای یک کنسول واقعی باید همه خروجی‌ها را مقایسه کرد.»
and at line 54: «دامنه‌ها، لحظه‌ها و گرادیان برش درست‌اند.»
In both cases add after line 28 what stays hidden:
«هر دو خواننده یک فهرست از عددهای دستگاه دارند. پس بازده نادرست سیم‌پیچ، سیم‌های وارونه، محورهای جابه‌جا پس از کنسول، کالیبراسیون کهنه و تأخیر نادرست هم دیده نمی‌شود.»

**W2 (WRONG)** `_42-j-state.qmd:15` and answer 1 of that lesson (`_42-z-closing.qmd:79`). Now: «برای نسخه بالاتر فقط هشدار می‌داد» and «توالی اجرا می‌شود و کسی که پیام را نخواند نمی‌فهمد». Problem: after the warning marga_pulseq 0.2.2 keeps its readers for formats up to 1.3, and the file does not run.
How I know: source, and I ran it on `train.seq`: warning, then a `ValueError` while reading the shapes. Corrected table row:
«قالب ۱٫۴ را می‌خواند؛ برای ۱٫۵ هشدار می‌داد و سپس با خواننده قالب‌های قدیمی‌تر ادامه می‌داد. پرونده مریم با خطایی نامفهوم متوقف شد»
Answer 1: «برنامه پس از هشدار با ستون‌های نسخه دیگری ادامه می‌دهد. اگر بخت یار باشد با خطایی نامفهوم می‌ایستد؛ اگر نباشد، عددی را از ستون نادرست برمی‌دارد و توالی دیگری اجرا می‌کند.»
If «پرونده مریم متوقف شد» is printed, the caption must say that this one interpreter was run on a computer, without a console.

**W3 (WRONG)** `_42-c-clock.qmd:29`. Now: «سیصد گام گرادیان ۳۰۰۰٫۵ میکروثانیه … ۲٫۴ میکروثانیه از هم دور شده‌اند». Problem: for a trapezoid the program does not step through the flat part; it keeps the flat time of the file and rounds only the ramps.
How I know: run with this block in format 1.4: pulse from 4780.0 to 7782.93 (3002.93 us), gradient begins to fall at 7780.0 (3000.0 us). Each block starts anew from the file's durations, so the difference does not grow from block to block. Corrected:
«در پالس بازکانونی مریم، که ۳ میلی‌ثانیه است، سه هزار گام پالس ۳۰۰۲٫۹ میکروثانیه طول می‌کشد. بخش ثابت گرادیان ذوزنقه‌ای همان ۳۰۰۰ میکروثانیه می‌ماند، چون برنامه فقط بالاروی و پایین‌روی را گام‌به‌گام می‌سازد. در پایان پالس ۲٫۹ میکروثانیه از هم دور شده‌اند. بلوک بعد دوباره از لحظه درست آغاز می‌شود.»

**W4 (WRONG)** `_42-n-examples.qmd`, example «فاصله نمونه‌ای که در ساعت نمی‌گنجد». Now: «این عدد صحیح نیست، پس نمی‌شود». Problem: only "two numbers in one dwell" fails. 25 us is 3125 ticks; five numbers in one dwell are 625 ticks each = 125 x 5, exactly the setting for a dwell of 10 us. No change of the sequence is needed. Corrected answer:
«با قاعده دو عدد در هر فاصله نمونه، نه: ۱۵۶۲٫۵ گام صحیح نیست. ولی این قاعده انتخاب ماست، نه حد ساعت. ۲۵ میکروثانیه درست ۳۱۲۵ گام است. اگر کنسول در هر فاصله پنج عدد بدهد، هر عدد ۶۲۵ گام می‌شود، با ضریب‌های ۱۲۵ و ۵. بازسازی پنج عدد را به یکی کم می‌کند و پرونده دست نمی‌خورد.»
The interpretation about 24.96 us can stay as «اگر مفسّر فقط قاعده دو عدد را بلد باشد».

## MISLEADING

**M1** `_42-e-delays.qmd:32, 65` and `_42-h-answer.qmd:106`. Now: «زیان … پیوسته بیشتر می‌شود … پس تأخیر گرادیان نمی‌تواند علت باشد». Problem: true only for small delays. The angle from a delay also comes back after a whole turn: 270 us gives (6383 - 2667) x 270e-6 = 1.00 turn at 15 mm. This is the first objection of an expert.
How I know: `run2.py`, second echo over healthy at 0, 5, 10, 15, 20 mm: 20 us: 0.99 0.98 0.96 0.91 0.86; 130 us: 0.88 0.55 0.48 0.88 0.63; 270 us: 0.66 0.35 0.35 0.66 0.35. A large delay does copy the pattern, but the centre slice is then damaged too, because the angle also changes across the thickness of each slice. That is the real exclusion. Paste after «پیوسته بیشتر می‌شود»:
«این برای تأخیرهای چند ده میکروثانیه‌ای درست است. تأخیر بسیار بزرگ‌تر، حدود ۲۷۰ میکروثانیه، در ۱۵ میلی‌متری یک دور کامل می‌سازد و آن برش دوباره بهتر از همسایه‌هایش می‌شود. ولی آنگاه زاویه در ضخامت خود برش هم عوض می‌شود و اکوی دوم برش مرکز هم به دو سوم می‌رسد. در صحنه برش مرکز کاملاً سالم بود. پس این هم رد می‌شود.»
The same limit belongs to the eddy-current sentence. Main idea, line 65: «هر چه دورتر، بیشتر» -> «برای تأخیرهای کوچک، هر چه دورتر، بیشتر».

**M2** `_42-j-state.qmd:34`. Now: «در مخزن OCRA پرونده‌ای با نام مفسّر Pulseq پیدا نکردیم». Problem: the project page that the chapter cites links to interpreters for OCRA (`lcbMGH/ocra-pulseq`, last change 31 Dec 2020) and FLOCRA (`lcbMGH/flocra-pulseq`, 1 June 2021). The table leaves both out. Corrected:
«هادی از کنسول برد ۱۴ بیتی استفاده می‌کند. صفحه پروژه برای [OCRA]{.ltr} هم مفسّری معرفی می‌کند، ولی آخرین تغییر آن دسامبر ۲۰۲۰ است، پیش از قالب ۱٫۴، و نسخه پرونده را نمی‌خواند [@pulseqsite2026]. به همین دلیل در داستان ما او مفسّر خودش را نوشت.»
Add the table row: «[OCRA، FLOCRA]{.ltr} | صفحه پروژه مفسّر معرفی می‌کرد؛ آخرین تغییر ۲۰۲۰ و ۲۰۲۱». Siemens has no public link there, only a contact address: «برای [Siemens]{.ltr} باید از پروژه خواست».

**M3** `_42-j-state.qmd:32` ([Nexus]). Now: «این همان قاعده پرونده است». Problem: true for the offset, but in Nexus the Larmor carrier ALSO restarts at zero with every pulse (its guide: "the phase of a pulse does not depend on its position in the sequence"; `_calculate_rf`: exp(2 pi i (f0 + offset) t), t from the pulse). Against the turning spins the angle between two pulses then depends on f0 times their distance, which matters for exactly this chapter's train. Calculated from source and guide; not run, effect in their images unknown. Corrected:
«در [Nexus]{.ltr} زمانِ اختلاف بسامد از آغاز هر پالس شمرده می‌شود، مانند قاعده پرونده. ولی به نوشته راهنما، موج اصلی هم با هر پالس از نو آغاز می‌شود [@nexusrepo2026]. پس زاویه میان دو پالس در چارچوب چرخان به حاصل‌ضرب بسامد لارمور و فاصله آن‌ها بستگی دارد. کسی که قطار اکو اجرا می‌کند باید این را با ثبت خروجی بیازماید؛ ما نیازموده‌ایم.»

**M4** `_42-j-state.qmd:24-30` (marga_pulseq). Two facts are missing. (a) The offset goes into the reference frequency of the console, and no angle is counted from the start of a pulse (`_compile_tx_data` uses only the phase column): this is the free oscillator of chapter 38, so the author's compensation does not fit it. (b) Default 500 us between gate and pulse; Maryam's delays are 340 and 140 us, so the program stops until `tx_warmup` is lowered (seen in my run). Add:
«۴. اختلاف بسامد به بسامد مرجع اضافه می‌شود و زاویه از آغاز پالس شمرده نمی‌شود. پس جبران فازی که نویسنده برای قاعده [Pulseq]{.ltr} گذاشته است، اینجا درست درنمی‌آید.
۵. در تنظیم اولیه، بهره باید ۵۰۰ میکروثانیه پیش از پالس وصل شود. تأخیر پالس‌های مریم کمتر است و برنامه خطا می‌دهد تا این عدد عوض شود.»

**M5** `_42-b-line.qmd:53-59`, and chapter 38 `_38-i-phase.qmd:78`. Chapter 38 defines Q = +A sin(phi), v = A cos(wt - phi); chapter 42 has Q = -A sin(phi), v = A cos(wt + phi), and refers to 38 as if nothing had changed. In 38 itself, «$-2\pi\delta$ ضرب در فاصله» is in the sign of Pulseq, while its equation of the cure has the other sign. Add in 42 after the equation:
«در @sec-ch38 زاویه را با علامت دیگر نوشتیم، $A\cos(\omega t-\varphi)$، و $Q$ در آنجا مثبت بود. مدار همان است؛ فقط نام زاویه وارونه شده است. اینجا از علامت قالب پرونده پیروی می‌کنیم.»
Add in 38 at the end of the paragraph «نرم‌افزار توالی»:
«علامت فاز در [Pulseq]{.ltr} وارونه علامت این فصل است: در آنجا بسامد بالاتر یعنی فازی که با زمان زیاد می‌شود. شمردن از مرکز و شمردن از آغاز هر دو درست‌اند، اگر نویسنده و خواننده جدول یک قاعده را به کار ببرند؛ @sec-ch42-h-answer نشان می‌دهد وگرنه چه می‌شود.»

**M6** `_42-h-answer.qmd:3`. Hadi says chapter 38 led him to count from the centre. The same lesson of 38 also printed that Pulseq counts from the start; an attentive reader will notice. Let Maryam say it:
«مریم همان درس را باز می‌کند: «چند خط پایین‌تر نوشته است که [Pulseq]{.ltr} از **آغاز** پالس می‌شمارد. جدول خودت را از مرکز بشمار؛ پرونده من را نه.»»

**M7** `_42-g-record.qmd:65, 75`, free oscillator 0.99. This is chance of one slice and one starting time. Own run: 10 mm, scan starting at that slice: 0.63; 15 mm: 0.54 (also in the companion's own output, `b_compare.txt`). Corrected:
«در ردیف دوم اکوی این سطر فقط از بخت سالم است؛ در برش ۱۵ میلی‌متری همین خطا اکوی دوم را به ۰٫۵۴ می‌رساند. فاز سطرها هم با هم نمی‌خواند.»
For the row of the reversed Q add to the caption: «صفر یعنی این برش برانگیخته نشده است؛ در جسم واقعی برش قرینه سیگنال می‌دهد» (now only in exercise 7).

**M8** `chapters/42-pulseq-end-to-end.qmd`, second clue: «با همان برنامه و همان کنسول، هر پنج تصویر خوب است». `single.seq` contains only the first eight lines of each slice (`shots=8`, `ky = shot - 32`): no image can be made from it, and the companion calculates only its echo. Repair in `make_files.py`: `build(echoes=1, shots=LINES)`, and calculate the five images. The statement itself is right (size of the echo unchanged, one phase for all lines).

**M9** `_42-j-state.qmd:3`. Now: «ایده Pulseq در ۲۰۱۷ منتشر شد». The specification's own history begins with a draft of 26 June 2014; the paper was online on 7 June 2016 and in print in 2017. Corrected: «نخستین پیش‌نویس قالب [Pulseq]{.ltr} از ۲۰۱۴ است [@pulseqspec] و مقاله آن در ۲۰۱۷ چاپ شد [@layton2017pulseq]».

## UNCLEAR

**U1** `_42-h-answer.qmd:17`. Sentence that may be printed about the rule:
«در [Pulseq]{.ltr} قاعده $t_0=0$ است: زاویه از آغاز شکل پالس شمرده می‌شود و تأخیر پیش از پالس در آن نیست. جدول ستون‌ها در نسخه ۱٫۵٫۲ این را نمی‌گوید و فقط «رادیان» نوشته است. ولی مثال همان سند فازی را می‌نویسد که، به گفته خود سند، زاویه مرکز را صفر می‌کند، و این فقط با شمارش از آغاز درست درمی‌آید [@pulseqspec]. برنامه نمونه قطار اکو در همان مجموعه هم همین جبران را برای هر دو نوع پالس می‌گذارد [@pulseqtse2026].»
A new reference to `simRf.m` or `calcRfCenter.m` would make it stronger still.

**U2** `_42-d-units.qmd:44`. «کوتاه‌ترین $T_R$ … ۴۳۳» is the shortest for the heat of ONE axis. Add «از نظر این یک حد».

## WISH

**S1** `_42-d-units.qmd`, after the 300 ms paragraph. The mean power of the pulses grows by the same factor, 3.3. «با همین کار توان میانگین پالس‌ها هم ۳٫۳ برابر می‌شود. این حد در جدول ما نیست و پیش‌بینی و پایش جدا می‌خواهد (@sec-ch37).»

**S2** Reader (`read_file`), text «آنچه را نمی‌شناسید نپذیرید». Tested: it accepts an unknown section, a `RequiredExtensions` line, revision 9, and an event longer than its block. For the last the specification demands an error. Add these four refusals or say that they are missing.

**S3** `_42-h-answer.qmd`, list for a new interpreter: add polarity and axis order of each gradient, receive window, and an asymmetric object.

**S4** Receiver with a frequency offset: the chapter leaves open where its angle is counted from. One sentence «این فصل درباره اختلاف بسامد گیرنده چیزی نمی‌گوید؛ خواننده ما چنین پرونده‌ای را رد می‌کند» is enough.

**S5** `_42-d-units.qmd:9`: other direction checked. At 101 degrees (1/0.89) the first echo is 0.94, later ones 0.97 to 0.98 of healthy: «تقریباً عادی» is right.

## Numbers recalculated and right
9.1745 mT/m, 7.5200 A, 16427, 20945, 17277, 265/795/16162; 12.336 and 15.46 uT; 10330 us, tick 1291250; 13.0 us, 3072, 2457.6, 6144 ticks; 45 degrees; rms 2.04, 2.63, 3.72 A, 433 ms, 72 per cent; 30 and 12.5 degrees; samples 31 and 32; 4.8 samples; all tables of turns, examples 1 and 2, exercises 1 to 5 and 8. Table of the 13 us delay: bracketed by my runs at 10 and 20 us.

## References
| Key | Result |
|---|---|
| layton2017pulseq | Crossref: title, 77(4), 1544-1552, DOI right. Authors end with "and others" although only ONE name is missing: add Zaitsev, Maxim |
| ravi2019pypulseq | Crossref: right |
| pulseqspec | 1.5.2, 28 Apr 2026; 1.5.0 14 Feb 2025; 1.5.1 14 Aug 2025: right |
| pulseqtse2026 | lines 202-205 say what the text says |
| pypulseq2026 | README and version right |
| pulseqsite2026 | Bruker, Philips, GE, United Imaging right; OCRA and FLOCRA omitted (M2) |
| margapulseq2024 | version, date, authors right; content W2, W3, M4 |
| nexusrepo2026 | claims about triggers, soft delay, output limit right; M3; add the page "Sequence calculation" to the note |
| pge2repo2026 | three generations, pge2 current: right |

## Not checked
No console, amplifier or magnet. Siemens, GE, United Imaging, Philips and Bruker interpreters not opened. Of the published interpreters only marga_pulseq was run, on a computer; my format 1.4 files for it were converted by hand, not with PyPulseq. PyPulseq is not installed here, so its three tests were not repeated. The memory count of 7190 rows and the delay scatter of 0.3 us were not recalculated. The Layton and Ravi papers: record only. Page images seen only as overview sheets for printed pages 7 to 30; pages after 30 read as source text. Old text: headings and the plan's inventory compared, not line by line.
