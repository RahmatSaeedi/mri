# Chapter 55, expert review

**Counts: WRONG 6, MISLEADING 9, UNCLEAR 5, WISH 3.** Own programs: `_render/review-ch55-expert/calc.py` (nothing imported from the companion; own
filters, own Biot-Savart, own spin rotation), `ext.py` (reads the downloaded sources). Page numbers are printed ones (image number minus 1).

Verdict: the physics of the puzzle holds and nearly every number is reproduced. The weak places are (a) the phase test is presented as stronger than it is,
(b) two simpler proofs that already lie in the data are not mentioned, (c) the time-ordering example is not optimal, (d) one sentence asks for a hand
in the bore, (e) the premise contradicts the printed sheet of chapter 26.

## WRONG

**W1** `_55-f-halving.qmd`, table 55.4 and the paragraph after it (p. 22); derivation 4, step 4. Now: «اگر هر آزمون فقط یک مشکوک را بررسی کند، به ترتیب احتمال تقسیم بر زمان پیش بروید. … با این ترتیب میانگین زمان ۶٫۲ دقیقه است.»
Problem: the text says that the last suspect needs no test. Under that rule the printed order is not the best: frequency, cable, **preamplifier, pulse** takes **3.9 min**, not 6.2, because the 10-minute test is never done. How I know: all 24 orders by brute force (3.90; 4.05; 4.80; …; printed order 6.15). The chapter's test compares the rule with all orders for *other* numbers and *with* the last test counted, so it could not see this. Corrected:
«اگر هر آزمون فقط یک مشکوک را بررسی کند و همه مشکوک‌ها آزموده شوند، به ترتیب احتمال تقسیم بر زمان پیش بروید. اینجا یک استثنا هست: اگر سه مشکوک اول سالم باشند، چهارمی آزمون نمی‌خواهد. پس بهتر است آزمون ده‌دقیقه‌ای پالس آخر بماند. با ترتیب بسامد، کابل، پیش‌تقویت‌کننده و پالس میانگین زمان ۳٫۹ دقیقه است؛ با ترتیب ستون آخر جدول ۶٫۲، و اگر از پالس شروع کنیم ۱۱ دقیقه.»
Derivation 4, step 4: «… اگر آخرین مشکوک بدون آزمون پذیرفته شود، قاعده فقط برای ردیف‌های پیش از آن درست است؛ هر مشکوک را یک بار در جای آخر بگذارید و میانگین‌ها را مقایسه کنید.» Add this case to the test.

**W2 (safety)** `_55-d-noise.qmd`, after eq. 55.3 (p. 16). Now: «حلقه را می‌چرخانیم و بزرگ‌ترین مقدار را می‌خوانیم.» Problem: turning the loop while reading the pulse means a hand in the bore during the pulse, which the warning of p. 12 forbids. Corrected:
«حلقه روی نگه‌دارنده‌ای عایق ثابت می‌شود. میان دو اندازه‌گیری، وقتی بهره فرستنده قطع و خروجی آن بی‌پالس است، زاویه آن را عوض می‌کنند و بزرگ‌ترین مقدار را نگه می‌دارند. هنگام پالس هیچ دستی در تونل نیست.» Same addition to answer 2 of exercise 2: «اول، با فرستنده قطع‌شده، زاویه حلقه را عوض کنید.»

**W3** `_55-i-answer.qmd`, table 55.8 (p. 30), row «نوفه مبدل», column «شب اول»: 0.60. Problem: with the thermometer cable in place the unwanted wave is itself in the record. A line of 25 in a spectrum of 320 points has an amplitude of 1.98 against a noise of 1.41 per sample, so the rms of the record is $\sqrt{1+25^2/320}=1.72$ times the healthy one in 40 kHz (2.2 times in 20 kHz): about 1.0 step, not 0.60. This is the height of «بهره فرستنده روشن مانده» in figure 55.6. The value 0.60 is right only without the cable. The order of events is also contradictory: the cable is taken out before this table, stands again in the search (−2.5 kHz, 23) and is taken out once more in «تا تصویر».
Corrected: column head «شب اول، بدون کابل دماسنج», and before the search: «برای آزمودن روش، کابل دماسنج را دوباره سر جایش می‌گذارند.» Use the number for M2.

**W4** `_55-f-halving.qmd` (p. 21-22). Now: «بیش از ۶۰ هزار ثبت … بیش از یک شبانه‌روز». The number comes from the rounded 0.02. The companion's own share, 1.202e-5, gives a height of 0.0228, hence 48,000 records and 20 hours. My filter gives 0.0207, 59,000 and 24 hours: the result depends on the stop band. Corrected: «برای رسیدن به ۵ باید بیش از ۲۰۰ برابر بهتر شود: حدود ۵۰ هزار ثبت. با هر ثبت ۱٫۵ ثانیه، این حدود یک شبانه‌روز است؛ و در این مدت بسامد آب هم ثابت نمی‌ماند.»

**W5** `_55-j-notes.qmd`, New York. Now: «یک منبع تغذیه نامناسب». The source does not say that a supply was unsuitable. It says that building noise was a major factor and that this was solved "by placing the scanner in a shielded room and using a high-quality synthetic power supply". Also missing: several weeks of remote preparation, which the facts file asks for. Corrected:
«در اکتبر ۲۰۲۳ بیش از ۵۰ داوطلب، پس از چند هفته آماده‌سازی از راه دور، در کمتر از یک هفته قطعه‌های اسکنری کوچک را ساختند و کنار هم گذاشتند. … مزاحمت الکترومغناطیسی ساختمان را با اتاق پوشش‌دار و یک منبع تغذیه باکیفیت چاره کردند و یک لحیم شل را هم اصلاح کردند.»

**W6** `references/refs.bib`, `mri4all2023`. Title, date and author are wrong. Page: *We Hosted a Hackathon to Build a Low-Field MRI. Here's What Happened.*, Pawel Slabiak, 22 January **2024**, Center for Advanced Imaging Innovation and Research. "(the Zeugmatron Z1)" is not in the title; it is a web page, not an `@article`. The link is right.

## MISLEADING

**M1 The phase test has a hole: a steady wave.** `_55-e-peak.qmd`; figure 55.7; eq. 55.4; self-test 2. The text knows two kinds of foreign wave: same phase each time, or random phase. The commonest third kind is missing: a stable wave (radio station, supply with a crystal) not locked to the console. With a constant repetition time its phase advances by a **constant** step per record. If this step is near 90°, it follows the pulse. My simulation with the chapter's threshold (0.8, eight records): random phase passes in 0.3 %, a steady wave of arbitrary frequency in **9 %**. The model gives the station a random phase, so its matrix could not show this. Two cures: zero voltage (no such hole), or an irregular order. With 0, 270, 0, 90, 270, 180, 90, 180 no steady wave reaches more than 0.50. Add after eq. 55.4:
«یک حالت می‌تواند فریب دهد. موجی بسیار پایدار، مانند موج یک ایستگاه، با ساعت کنسول همگام نیست ولی فازش از هر ثبت تا ثبت بعد به یک اندازه جلو می‌رود. اگر این اندازه اتفاقاً نزدیک ۹۰ درجه باشد، موج الگوی پالس را تقلید می‌کند. برای همین ترتیب فازها را نامنظم می‌گیریم، مثلاً ۰، ۲۷۰، ۰، ۹۰، ۲۷۰، ۱۸۰، ۹۰، ۱۸۰، یا یک ثبت هم با ولتاژ صفر می‌گیریم.»
If the regular table 55.7 stays, its conclusion (records 1 and 5 differ by 262°) still holds: no water signal does that.

**M2 An experienced person would first look at what is already there.** Two proofs need no phase programming:
1. *The same record, cut in two.* Water decays in about 2 ms here; a steady wave does not. Simulated at equal height 25: first and second 4 ms give **17 and 17** for the wave, **35 and 2.4** for water. One record is enough.
2. *One record without a pulse, with everything in place.* Hadi recorded noise before that evening (lesson d), but without bottle and cable. Repeated in the final arrangement it shows the peak before the first pulse, and an rms of 1.7 instead of 1 (W3).

The text calls zero voltage «ساده‌ترین تغییر» but then uses the harder variant and does not say why. It should say that the test is one of several and what phase cycling adds: it runs during every average and separates two peaks in one record. Add in lesson e, before «فقط علت ادعاشده را عوض کنید»:
«پیش از هر آزمون تازه، همان ثبت را دو نیم کنید. سیگنال آب ما در حدود ۲ میلی‌ثانیه از میان می‌رود؛ پس تقریباً همه آن در نیمه اول ۸ میلی‌ثانیه است. موجی پیوسته در هر دو نیمه یک اندازه دارد. در قله صحنه، هر دو نیمه ۱۷ برابر نوفه‌اند.»
And in lesson d: «این ثبت بدون پالس را پس از گذاشتن فانتوم و همه کابل‌ها، و پیش از اولین پالس، تکرار کنید. هر قله‌ای که در آن باشد از آب نیست.»
The answer then reads: «ساده‌ترین شکل آزمون یک ثبت با ولتاژ صفر است. گرداندن فاز همان پرسش را هنگام میانگین‌گیری پاسخ می‌دهد.»

**M3 Which rivals are really separated.** My check:

| rival | phase test | what does separate it |
|---|---|---|
| ringing of the coil | no | later start (e^-28 after 200 µs), bottle alone |
| other protons | no | bottle alone, T1 |
| leaking transmitter wave | only if its phase stays when the pulse is turned | in some consoles the phase is set in the oscillator itself and the leak turns too (from memory). Test: zero voltage, reference moved |
| radio station, free converter | yes, except for the 9 % of M1 | zero voltage |
| 19F, 23Na | no, but impossible here | at 48.9 to 51.1 mT they stand 81 to 169 kHz and more than 1.5 MHz below the reference; 2126.4 kHz would need 53.1 and 189 mT |
| echo of earlier pulses | no: with linear 90° steps $2\varphi_n-\varphi_{n-1}=\varphi_{n+1}$, so it also follows | it is water anyway; negligible at 1.5 s |
| aliased signal | aliased water follows; its place is wrong by 40 kHz | the filter leaves 1/1000 at 30.6 kHz; another sampling rate |

Add to the box: «فاز، منشأ را تا "چیزی که پالس ساخته" محدود می‌کند، نه تا آب.» For the leak: «این ردیف کنسولی را فرض می‌کند که فاز موج نشت‌کرده در آن با فاز پالس عوض نمی‌شود.»

**M4 The converter is identified by a coincidence of numbers.** `_55-i-answer.qmd` (p. 29). «هادی این عدد را می‌شناسد … همان خط ناخواسته است» stands a few lines before «نزدیکی ۲٫۴۷ به ۲٫۶ اتفاقی بود». A match of numbers just misled them; now another is taken as proof. The cable test shows the path, not the source. Moving the reference by 500 Hz also moves every aliased wave by 500 Hz. Chapter 52 did it properly: the line moved by five times the change of the converter. Corrected:
«این هنوز فقط هم‌خوانی دو عدد است. پس آن را می‌آزماید: بسامد کلیدزنی منبع را ۰٫۱ کیلوهرتز عوض می‌کند و قله ۰٫۵ کیلوهرتز جابه‌جا می‌شود، پنج برابر آن. همان آزمون @sec-ch52 است.» (Simulated story fact; needs the coordinator's agreement.)

**M5 The premise against chapter 26.** The printed sheet `@tbl-ch26-sheet` says «میدان مرکز در ۲۰ درجه، با رواداری پسماند محموله: 50.0±1.1» and «بسامد: 2.08 تا 2.18 MHz». A reader who remembers it asks why nobody searched there. Chapter 27 shims with a field probe that counts the Larmor frequency (20 ppm = 43 Hz), so the group **had measured** the mean field; only a map in ppm was handed over. The premise is therefore realistic only as a *lost* number, not as an unknown one. This makes the lesson stronger. Corrected, end of «جای آب»:
«این عدد از اول وجود داشت. پراب میدان هنگام نقشه‌برداری بسامد را شمرده بود، ولی برنامه نقشه مقدار میانگین را کم کرده و فقط انحراف‌ها را به ppm نوشته بود. برگه طرح @sec-ch26 هم گستره ۲٫۰۸ تا ۲٫۱۸ مگاهرتز را داده بود؛ کسی آن را کنار بسامد کنسول نگذاشت.»
In lesson c replace «برای پسماند … ۱٫۳۲ تا ۱٫۳۸ تسلا گرفت» with a reference to that table. I did not find 1.32 to 1.38 T printed in chapter 26, only ±1.1 mT.

**M6 49.30 against 50.015 mT.** `_27-z-closing.qmd` prints 50.02 mT as mean of the example map and says later chapters read that file. Chapter 55 takes its spread (42 ppm) from it and another mean. A careful reader sees two values. Add in `@sec-ch55-data`: «نقشه نمونه @sec-ch27 میدان میانگین ۵۰٫۰۲ میلی‌تسلا دارد، چون با پسماند اسمی حساب شده است. آهنربای این داستان از محموله‌ای با پسماند ۱٫۴ درصد کمتر است؛ فقط پراکندگی میدان را از آن نقشه گرفته‌ایم.»
**Text for chapter 27** (after the group's decision in `_27-j-answer.qmd`): «نقشه فقط انحراف از میانگین را نشان می‌دهد. پس برگه پذیرش باید پنج عدد داشته باشد: میدان میانگین یا بسامد آن، دمای آهنربا هنگام نقشه‌برداری، انحراف قله‌به‌قله، قطر کره، و جهت میدان. دو عدد اول را کنسول لازم دارد: آهنربایی که حد ۱۶۰۰ ppm را برآورده کرده است، ممکن است تا ۲ درصد با میدان اسمی اختلاف داشته باشد (@sec-ch26).» And beside 50.02 in `_27-z-closing.qmd`: «این مقدار از پسماند اسمی ۱٫۳۵ تسلا می‌آید؛ آهنربای ساخته‌شده مقدار خود را دارد.»

**M7 Sign of the gradient** (`_55-h-ladder.qmd`, p. 28; table 55.6; exercise 6). «اگر … دو انتها جابه‌جا باشند، علامت گرادیان وارونه است». The profile shows only the product of two signs: gradient and frequency axis (exchanged real and imaginary channels, or the other sign of the transform). Corrected: «… یا علامت گرادیان وارونه است یا علامت محور بسامد. دومی را بدون گرادیان می‌آزماییم: بسامد مرجع را بالا می‌بریم؛ قله باید پایین برود.» The +500 Hz step of the answer already is that test. In exercise 6 add «علامت محور بسامد پیش‌تر آزموده شده است».

**M8 The profile does not fit the receiver of this chapter.** The profile is 39.0 kHz wide, but the chapter gives the console 40 kS/s, flat to ±14 kHz. At ±19.5 kHz my filter leaves 54 %, so the ends of the bottle would be cut. Chapters 19 and 42 use 20 µs per sample and 100,000 numbers per second for this gradient, and the receiver delay is then 71 µs, not 167. Add: «برای این خوانش، کنسول هر ۱۰ میکروثانیه یک عدد می‌دهد، نه هر ۲۵ (@sec-ch42)؛ وگرنه فیلتر دو سر فانتوم را ضعیف می‌کند. با این تغییر، تأخیر گیرنده هم از ۱۶۷ به ۷۱ میکروثانیه می‌رسد.»

**M9 Safety sentences that can be read as an instruction.**
- Table 55.2, stop chain: «کشیدن هر کابل» → «قطع هر رابط به دست فرد مجاز، وقتی تقویت‌کننده‌ها خاموش و جدا هستند (@sec-ch62)».
- Lesson d, self-test 3: «کابل سیم‌پیچ را که می‌کشید» → «وقتی فرستنده خاموش و جداست، کابل سیم‌پیچ را از گیرنده جدا می‌کنید». As it stands it ends in an amplifier without a load.
- Table 55.2, 79 mW: in chapter 35 this is the absolute maximum of one 3 T preamplifier, not a contract of the bench part. Write «حد نمونه @sec-ch35: ۷۹».

No sentence permits or suggests a person in the bore; both warnings and the scope are clear on this.

## UNCLEAR

**U1** Table 55.1 against lesson d and `bringup_order` in the handover. The table tests the receiver noise before the coil; lesson d explains it with the noise *of the coil*; the handover puts it after the coil. Write in the row: «ارتفاع نوفه، با مقاومت ۵۰ اهمی روی ورودی؛ پس از وصل سیم‌پیچ دوباره», and make the handover agree.

**U2** Tuning and matching of the coil, a step of its own in the old chapter, is now only presupposed («سیم‌پیچ را دوباره تنظیم می‌کنند»). A 5 % detuned coil leaves 12 % of the signal by the chapter's own figure. Add to the coil row: «تشدید در ۲٫۱۲۹ مگاهرتز و تطبیق با ۵۰ اهم، سنجیده در تونل و با توان کم (@sec-ch32)».

**U3** Lesson e: «هیچ آزمونی … به اندازه "فقط فانتوم" آب را تنها نمی‌گذارد» is the better test if only one is allowed, but lesson f chooses the pulse by information (1 against 0.65 bit). Say why both are right: «آزمون پالس در همه حالت‌ها بیشتر می‌آموزد؛ آزمون فانتوم اگر "آری" بدهد کار را تمام می‌کند.» The six equal chances are an assumption; say so there. With water at 80 % and the five others at 4 %, bottle alone gives 0.72 bit and the pulse 0.53, so the order reverses.

**U4** Two faults: «پس از پیدا کردن عیب اول آزمون پایانی را از نو انجام دهید» is right, but halving itself can point to a wrong place if a test asks about one link only. Add: «نصف کردن با دو عیب نزدیک‌ترین عیب به ابتدای زنجیره را پیدا می‌کند، به شرط آنکه هر آزمون همه راه از ابتدا تا آن نقطه را بیازماید.»

**U5** Intermittent fault: 34 % and 4 % are right for independent trials. Faults from heat or a loose contact are not independent. Add: «اگر عیب با گرما یا تکان می‌آید، تکرار در همان شرایط کمک نمی‌کند؛ شرط را عوض کنید.»

## WISH

**H1** Valencia: the preprint was published in 2024: *MaRGE: A graphical environment for MaRCoS*, J. Magn. Reson. 361, 107662, doi 10.1016/j.jmr.2024.107662, same five authors (Crossref). Cite it beside the preprint.
**H2** The drift during 64 records is 37 Hz (0.38 Hz/s × 96 s), much less than the 210 Hz width: water would not have been lost by averaging. One half-sentence closes this way out.
**H3** Exercise: give the two halves of a record and ask for the source.

## Second route for the coil field away from the axis (question 8)

Two routes, both independent of the elliptic integrals of `first.py`: direct Biot-Savart sum (57 loops, 400 elements each), and the expansion from the axis $B(\rho,z)=B-\frac{\rho^2}{4}B''+\frac{\rho^4}{64}B''''$.

| $\rho$, $z$ (mm) | Biot-Savart | expansion |
|---|---|---|
| 28, 0 | 1.0258 | 1.0259 |
| 28, 50 | 0.8551 | 0.8549 |
| 15, 30 | 0.9471 | 0.9471 |
| 0, 50 | 0.8300 | (axis) |

Whole bottle 0.9521 (chapter 0.952), least value 0.842 (chapter 0.84), second top 0.973. For the list of checks: «میدان سیم‌پیچ بیرون از محور با جمع مستقیم بیو-ساوار و با بسط از روی محور دوباره حساب شد؛ اختلاف کمتر از ۰٫۰۵ درصد.» The coordinator should put one of the routes into `test_ch55.py` before this is printed.

## Recalculated and confirmed

−73.4 dBm, 650, 551 and 0.60 steps; 1 litre by reciprocity from the magnetization and 24.57 µT/√W: −61.36 dBm (chapter 36: −61.4); noise −129.6. 0.634 W, 7.96 V, 113 mV, 41.1 mV, 84 mV. Line 1900. Fault bars 1306, 238, 227, 193, 433. Offset −30.66 kHz, 49.28 mT; harmonic 2126.4 kHz, −2.47 kHz, inside the band. Window ±25.25 kHz, 52 %. Filter 0.92, 0.50, 0.001. Search height 129 (128). 50.4 mT: 28; 49.8 mT: 145; 6.6 kHz: 8.7. Flip 1.04 and 3.12, thirds 0.50 and 1.03. Halving 6.4, 3.7, 2.8. Echo 10.15 ms. Drift 566 Hz (558 printed as 560). T1 0.081 s. The search table was checked for its first and last points, not row by row; the picture ratio of 18 only by estimate.

## Citations

| key | record | text against source |
|---|---|---|
| obungoloch2023onsite | Crossref: title, 22 authors, 36(7), e4917, 2023 all right | 11 days "from delivery to first image", about two months of preparation, "multiple independent quality checks", bell pepper, zipper "to illustrate that the data are real": all in the open full text. Fair |
| mri4all2023 | **wrong**, see W6 | see W5; toughest part, synthetic source, two-week break, early November, loose joint: confirmed |
| algarin2023marga | arXiv 2312.08711, title and authors right | −24 and 7 kHz from the oscillator module of the gradient amplifier; second scanner "twice the expected Johnson noise level": confirmed. The journal version exists (H1) |

The closing sentence «در هر سه، بخش سخت در اتصال بخش‌ها بوده یا مزاحم‌ها کنار سیگنال دیده شده‌اند» is supported. Only New York says that joining the parts was the hardest.

## Old text

The removal of the 66 pairs at 5 %, the kilowatt levels and the PyPulseq code is right. Missing rather than wrong: tuning and matching (U2).

## Not checked

The journal text of MaRGE (record only). Chapters 53, 64 and 65 against this chapter; 31, 41, 62 and 63 only by searching for the relevant sentences, not read through. The amplifier noise with the gain on (1.7) and «بدون پوشش» (2.5): their inputs are assumptions of the chapter, and I did not recalculate them. The behaviour of leaking oscillators in consoles is from memory. Pages 32 to 41 were read as source text, not as page images. Nothing here was measured on hardware.
