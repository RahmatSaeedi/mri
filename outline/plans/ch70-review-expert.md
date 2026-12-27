# Chapter 70: expert review

Counts: WRONG 4, MISLEADING 9, UNCLEAR 5, WISH 4.

My programs: `_render/review-ch70-expert/calc.py`, `calc2.py`, `calc3.py` (nothing imported from the companion).

**Verdict.** The answer of the chapter survives: read signal and noise from the two files first. With the tables as printed I
reproduce every number of the plans (14.95, 22.9, 53.9, 65.3 minutes; paths of 18, 3, 12, 16, 10, 14 minutes; best start at a count of
200) and all Bayes, exercise and water numbers. But one entry of the table is physically impossible (W1). When it is corrected, the
answer becomes stronger and the tie that made the writer change 3 to 2 minutes disappears.

## WRONG

**W1 (WRONG)** `_70-j-answer.qmd`, @tbl-ch70-ten row 10; also `fig-ch70-plane`, `fig-ch70-ten`, self-tests 1 and 2, `_70-z-closing.qmd`
(summary, table, derivation 2, solutions), `suspects.py` (`CHAIN[10]`, `TESTS["two files"]`).
Now: «10 یک میانگین از چهار | 1 | 2».
Problem: suspect 10 is the **reconstruction program**, which uses one of four averages. The test reads the **raw file**, and the chapter
itself places the raw file before reconstruction (`fig-ch70-chain`, lesson e). All four averages are in the file. A fault after the file
cannot change what is in the file: the prediction is signal 1, noise 1. The companion contradicts itself: the three "noise" tests already
give suspect 10 the answer "normal".
How I know: logic of the chain; recomputed with 10 as a fourth answer («هر دو معمول»):

| | printed | corrected |
|---|---|---|
| pieces of the first test | 6, 12, 2 | 6, 11, 2, 1 |
| $H$; per minute | 1.30; 0.65 | 1.54; 0.77 |
| best mean | 14.95 | 13.95 (one-step rule 14.15) |
| repeat / analyser / preamplifier first, then best order | 22.9 / 53.8 / 65.3 | 22.0 / 52.9 / 64.5 |
| noise with both amplifiers off first | 15.45 | 14.85 |
| path for suspect 10 | 14 min | 2 min |
| the two files are the best start up to | 2.9 min | 3.6 min |

The path of the story (18 minutes, weights 1, 1, 4; seven suspects of weight 14 go) and the 88.5 do not change. Since the one-step rule
is now 0.2 minutes worse than the best order, the companion must say which of the two each bar shows. The random check must be run
again (my 600 draws: best start in 73 %, within 10 % in 96 %, worst loss 23 %).
Corrected row: «| 10 برنامه بازسازی | 1 | 1 | خرابی پس از پرونده خام است؛ هر چهار میانگین در پرونده هست |»
Caption: «سیگنال و نوفه **در پرونده خام**، نسبت به هفته پیش، برای هر مظنون به‌تنهایی. در همه ردیف‌ها جز ۱۰ نسبت دو ستون نصف است. در ردیف ۱۰ پرونده سالم است و نسبت در بازسازی نصف می‌شود.»
After `fig-ch70-plane`: «مظنون ۱۰ روی خط نیست: نقطه آن همان مربع هفته پیش است. اگر هر دو عدد معمول باشند، خرابی پس از پرونده خام است.»
Text: «خواندن سیگنال و نوفه نوار را به ۶، ۱۱، ۲ و ۱ می‌بُرد: $H=1.54$ در ۲ دقیقه.»
Self-test 1: «۵، ۶، ۷ و ۸، با وزن‌های ۶، ۳، ۱ و ۱: روی هم ۱۱.» Self-test 2: «۵ و ۶ «زیاد»، بقیه «معمول»: ۹ و ۲ در ۴ دقیقه.»
Summary: «... بیست خرابی دفتر را به ۶، ۱۱، ۲ و ۱ تقسیم می‌کند»; mean «از ۱۴ به ۶۵ دقیقه» (64.5: print one decimal or «حدود ۶۵»).
Derivation 2, last item: «چهار میانگین: نوفه **تصویر** با یک خوانش $\sqrt4=2$ برابر نوفه میانگین چهار خوانش است؛ پرونده خام عوض نمی‌شود.»

**W2 (WRONG)** `_70-c-table.qmd`, first paragraph.
Now: «تصویر آزمون کاملاً تاریک شد: فقط نوفه، با اندازه همیشگی. چهار مظنون بود: ... کابل گیرنده قطع است ...»
Problem: with an open cable before the preamplifier the coil's noise is missing. Chapter 55 (`sec-ch55-d-noise` and its figure) prints
0.52 of the healthy noise and teaches that noise of the right height proves that the receiver is connected to the coil. "Usual size"
therefore excludes the cable before any test, and the whole small example (weights 4, 2, 1, 1) falls. A reader who has learned chapter
55 will notice. If noise could be read in 2 minutes, the best order would be look, noise, frequency: 9.0 instead of 17.9 minutes.
Corrected: «چند ماه پیش، تصویر آزمون کاملاً تاریک شد: فقط نوفه. برنامه روشنایی تصویر را خودش تنظیم می‌کند و آن روزها پرونده خام ذخیره نمی‌شد؛ پس نمی‌دانیم نوفه به اندازه همیشگی بود یا نه.»
And after the table: «اگر اندازه نوفه را می‌دانستیم، کابل قطع را با آن می‌شناختیم: نوفه حدود نصف می‌شد (@sec-ch55-d-noise). به همین درس در @sec-ch70-j-answer برمی‌گردیم.»

**W3 (WRONG)** `_70-l-published.qmd`, Gach paragraph.
Now: «شایع‌ترین علت توقف، قطع ارتباط نرم‌افزاری میان دو نیمه دستگاه بود، نه شکستن قطعه.»
Problem: the abstract says the disconnects were "caused by patient table, gantry, and multi-leaf collimator (MLC) faults"; its table 2
names sensor failures and a stuck collimator. The disconnect is the symptom, the part is the cause: exactly the lesson of this chapter.
Corrected: «شایع‌ترین توقف، قطع ارتباط نرم‌افزاری میان دو نیمه دستگاه بود. ولی این پیام هم علت را نام نمی‌برد: نویسندگان منشأ آن را خرابی تخت، بازوی چرخان و تیغه‌های شکل‌دهنده پرتو می‌دانند.»

**W4 (WRONG)** `_70-k-catalogue.qmd`, @tbl-ch70-console, row «زمینه روشن و تضاد کم».
Now: one suspect, «بریدن قله نمونه‌ها». Problem: the lesson promises several suspects for every sign, and its main idea condemns a table
with one part per sign. The second test (lower gain) also needs a rival to separate.
Corrected row: «| زمینه روشن و تضاد کم | بریدن قله نمونه‌ها؛ پنجره یا مقیاس نمایش؛ نوفه یا مزاحم زیاد | بیشینه داده خام در برابر حد مبدل؛ همان داده با مقیاس ثابت؛ نوفه بیرون جسم | @sec-ch36 |»

## MISLEADING

**M1** `_70-a-sign.qmd` row 5, `_70-j-answer.qmd` step 1. «هفت مظنون با وزن ۱۴ کنار می‌روند، از جمله پیش‌تقویت‌کننده».
What is cleared is one failure mode (more noise at the same gain), not the part. A preamplifier damaged by the transmitter usually
loses gain **and** gets noisier (experience, from memory). Gain 0.44 with four times the noise power at the input gives signal 0.44 and noise 0.88: the
same point as the bad contact, and the known signal is low as well. Only the exchange of the cable alone, there and back, separates them.
Paste after step 1: «دقیق‌تر: فقط این حالت کنار می‌رود که نوفه پیش‌تقویت‌کننده زیاد شده و بهره آن همان مانده باشد. پیش‌تقویت‌کننده‌ای که بهره‌اش هم افتاده است می‌تواند همین دو عدد را بسازد. مظنون‌های جدول «حالت خرابی»اند، نه قطعه؛ برای همین تأیید پایانی لازم است.»
Table row 5: «نوفه خود آن زیاد شده و بهره همان است».

**M2** `_70-z-closing.qmd`, derivation 1, last paragraph; table @tbl-ch70-ten rows 3 and 4.
Now: «... نوفه کمتر پایین می‌آید و مقاومت لازم کمی کمتر است؛ گروه ردیف ۴ عوض نمی‌شود.»
The direction is right and the verdict survives, but «کمی» hides the size, and the coil row is worse. Calculation, noise figure 1.3 dB
of the bench (chapters 34, 36, 55), with chapter 55's own model (amplifier noise constant, 26 % of the healthy power):

| | without preamplifier noise (printed) | with it |
|---|---|---|
| contact | R 150 Ω, S 0.40, N 0.80 | R 129 Ω, S 0.44, N 0.88 |
| coil off resonance | S 0.17, N 0.33 | S 0.33, N 0.65 |

With separate voltage and current noise sources of equal share, R is 115 Ω, S 0.46, N 0.93. If all of the amplifier's noise were a series
voltage, R would be larger, 202 Ω; so «کمتر» holds for an amplifier noise-matched at 50 Ω, not for every one. At 3 dB, noise is 1.0
and the contact cannot be told from a weak pulse by the noise. Hence noise 0.82 "in favour of 4" is really weak evidence; the
text rightly does not use it. The gap that separates row 3 from row 4 is 0.65 against 0.88, not 0.33 against 0.80: a limit must be written before the test.
Best: print the values with preamplifier noise (3: «0.33 | 0.65»; 4: «0.44 | 0.88») and let today's numbers be 0.44 and 0.88 and the known signal 0.44.
Paste in derivation 1: «با نوفه پیش‌تقویت‌کننده رومیزی، عدد نوفه ۱٫۳ دسی‌بل، نوفه‌ای ثابت به مجموع افزوده می‌شود که ۲۶ درصد توان نوفه سالم است. آنگاه $R\approx130$ اهم، $s=0.44$ و $n=0.88$ است. نوفه پیش‌تقویت‌کننده افت نوفه را می‌پوشاند؛ پس نوفه به‌تنهایی اتصال بد را از پالس ضعیف جدا نمی‌کند.»
Paste before the table: «پیش از خواندن، حد را می‌نویسیم: نوفه کمتر از ۰٫۷۵ «کم»، میان ۰٫۷۵ و ۱٫۳ «معمول» و بیشتر از آن «زیاد» است.»

**M3** `_70-j-answer.qmd`, «آیا این پاسخ به عددهای داستان بستگی دارد؟». (Question 2 of the coordinator.)
The writer's change from 3 to 2 minutes is not told. With the printed table the order flips at 2.9 minutes: at 3 minutes the noise
record is better by 0.05 minutes; at 5 minutes by 1.25. With W1 corrected the flip is at 3.6 minutes. Among the 57 % the noise family is the rival
(first test one that reads noise by itself or beside the signal: 86 to 88 %). So the exact first place is a story number; the large ratio is not.
What the chapter may claim, ready to paste (values with W1 corrected):
«جای اول به عددهای داستان بستگی دارد: اگر خواندن دو پرونده به جای ۲ دقیقه بیش از ۳٫۶ دقیقه طول بکشد، ثبت نوفه با تقویت‌کننده‌های خاموش از آن جلو می‌افتد. اگر این خواندن ۲ تا ۵ دقیقه طول بکشد، اختلاف میانگین این دو آغاز کمتر از یک دقیقه است. آنچه به این جزئیات بستگی ندارد این است: آغاز با آزمونی کوتاه که سیگنال یا نوفه را **جدا** می‌خواند، در این مثال چند برابر زودتر از آغاز با تعویض یک‌ساعته به یک مظنون می‌رسد. این نتیجه برای این فهرست و این زمان‌هاست، نه قانونی برای هر دستگاه.»

**M4** `_70-j-answer.qmd` and the summary: 15 against 65 minutes. The clock stops when one suspect is left. The exchange is test **and** repair, so its hour
is not lost when the preamplifier is really bad (6 of 20). Counting only the repairs whose times the chapter gives (preamplifier 60, cable
20 minutes), I get 36 against 65 to 69 minutes: the verdict stays, the ratio falls from more than four to about two. A service engineer will raise this at once.
Paste under `fig-ch70-minutes`: «این زمان فقط تا یافتن است. تعویض، تعمیر هم هست. اگر زمان تعویض پیش‌تقویت‌کننده یا کابل خراب را هم بیفزاییم، میانگین حدود ۳۶ دقیقه در برابر ۶۵ تا ۶۹ دقیقه می‌شود: ترتیب همان است، فاصله کمتر.»

**M5** `_70-h-rare.qmd`, «چند تصویر خوب لازم است تا بگوییم خرابی رفته است؟ ... چهارده». 0.044 is the chance of 14 good pictures if
the repair did **nothing**; it is not the chance that the fault is still there. By the chapter's own rule of weights: if half of such repairs
work, one good picture gives 0.56, fourteen give 0.96; if one in five works, fourteen give 0.85. The share 0.2 must also be known: if it
comes from one bad picture in five, the chance of 14 good ones without repair is 8 % (uniform prior), not 4 %.
Paste: «این ۴ درصد احتمال دیدن ۱۴ تصویر خوب است **اگر تعمیر هیچ اثری نکرده باشد**؛ احتمال ماندن خرابی نیست. آن را با وزن‌ها حساب کنید: اگر پیش از آزمون، اثر کردن و نکردن تعمیر را برابر بدانیم، پس از ۱۴ تصویر خوب سهم «اثر کرد» $1/(1+0.044)=0.96$ است. سه شرط دارد: سهم خرابی را از تصویرهای زیاد شمرده باشیم، تصویرها در همان شرط بد گرفته شوند، و خرابی‌ها دسته‌ای نیایند.»

**M6** `_70-g-swap.qmd`. The danger of the **new** part is missing. The text warns against carrying the suspect module to a healthy machine, but not of the
reverse, common in a receive chain: a leaking T/R switch or a wrong supply destroys the new preamplifier as it destroyed the
old one. Nor are electrostatic discharge and plugging with the supply on mentioned (no chapter mentions discharge: searched).
Paste in the warning box: «ماژول تازه هم ممکن است بسوزد. اگر چیزی بیرون از ماژول آن را خراب کرده باشد، مانند تغذیه نادرست یا کلیدی که پالس فرستنده را به پیش‌تقویت‌کننده می‌رساند، ماژول دوم هم به همان سرنوشت دچار می‌شود. پیش از تعویض بپرسید: چه چیزی می‌توانست این ماژول را خراب کند؟ تغذیه هر ماژول پیش از جدا کردن خاموش می‌شود و قطعه حساس فقط با حفاظت در برابر تخلیه الکتریسیته ساکن دست زده می‌شود.»

**M7** `_70-g-swap.qmd`, 0.90 and «اگر برنگشت، ماژول پیشین در این مثال سالم است». Both hold only if (a) the bad contact is not in the plug half fixed to the
old module, which would travel with it, (b) the module's fault is not intermittent or thermal, (c) no other cause was healed by the
restart. The cable of the story is of kind (a): fault goes with the part, and the bad half is a connector.
Paste: «سه شرط لازم است: اتصال بد در نیمه‌ای نباشد که به خود ماژول چسبیده است، خرابی ماژول گهگاهی یا وابسته به گرما نباشد، و خاموش و روشن شدن خرابی دیگری را پنهان نکرده باشد. اگر شرط دوم روشن نیست، «برنگشت» وزن ماژول را کم می‌کند، ولی به صفر نمی‌رساند.»

**M8** `_70-l-published.qmd`, frontier box: no published test «که در آن مدلی آموخته علت تأییدشده خرابی‌های واقعی یک دستگاه [MRI]{.ltr} را پیش از تعمیر گفته باشد».
Chapter 69 (`_69-k-learned.qmd`) already cites such a case for one part: 11 head-and-neck coils that really failed on 68 scanners, 81 % of
their sequences found [@ruecker2021hardware] (opened: PMC7887121). The two chapters collide.
Corrected: «و آزمونی منتشرشده که در آن مدلی آموخته، **میان زیرسامانه‌های مختلف** یک دستگاه [MRI]{.ltr}، علت تأییدشده خرابی‌های واقعی را پیش از تعمیر گفته باشد. برای یک بخش، آرایه گیرنده، مدل‌هایی هست که خراب را از سالم جدا می‌کنند (@sec-ch69-k-learned).»

**M9** `_70-k-catalogue.qmd`, three "separating" tests do not separate all named suspects.
(a) Heater power falling: a weaker cooler and a larger heat leak both warm the shield (chapter 68); only the warm water is separated.
Text: «دمای آب کمپرسور، گرم بودن آب را جدا می‌کند؛ سردساز ضعیف و نشت گرمایی هر دو سپر را گرم می‌کنند و جدا کردن آن‌ها کار سرویس‌کار است».
(b) Length wrong in one direction: cold against warm separates only the warming sensor. Add: «مقدار مقیاس ثبت‌شده در برابر مقدار امروز».
(c) Row of the narrow line: the most ordinary suspect, the **door of the shielded room** (contact strips, or left ajar), is missing.
Text of suspects: «موج بیرونی، مثلاً از درز در اتاق؛ منبع تغذیه خود دستگاه؛ مبدل»; first test: «در بسته و باز فرق می‌کند؟».

## UNCLEAR

**U1** `_70-f-prior.qmd`. «پاسخ معمول وزن را کم می‌کند، ولی به صفر نمی‌رساند» is true only if the chance written in the table is not 0. The danger is not said.
Paste after @eq-ch70-bayes: «اگر برای مظنونی احتمال صفر بنویسید، وزن آن برای همیشه صفر می‌ماند و هیچ آزمون بعدی آن را برنمی‌گرداند. صفر را فقط برای چیزی بگذارید که واقعاً ناممکن است.»

**U2** `_70-f-prior.qmd`, repeated tests. The same loop, badly placed twice, is only in self-test 2. The rule belongs in the text:
«ضرب کردن دو پاسخ فقط وقتی مجاز است که خطای آن‌ها مستقل باشد. دو بار اندازه گرفتن با همان حلقه، در همان جای کج، یک پاسخ است که دو بار نوشته شده؛ آزمونی از نوع دیگر بیشتر می‌آموزد.»

**U3** `_70-b-safe.qmd`, rule 2 against the exchange of the preamplifier (lessons g, j). The board normally sits in a shielding box: is opening it "opening an enclosure"?
Paste: «جعبه محافظ کم‌ولتاژ پیش‌تقویت‌کننده رومیزی، با تغذیه ۱۲ ولت خاموش و جدا، در این قاعده نیست؛ کابینت برق شهر، تقویت‌کننده‌ها و بانک خازن هستند.»

**U4** Tests of the pickup loop (lessons c, e, j) send pulses. Chapter 55 forbids hands in the bore meanwhile; here nothing is said. The confirmation (three connections) should also say that the
preamplifier's supply is off. Paste in rule 3: «هنگام پالس هیچ دستی در تونل نیست؛ جای حلقه آزمون فقط پس از توقف پالس‌ها و قطع بهره فرستنده عوض می‌شود (@sec-ch55-d-noise). تغذیه پیش‌تقویت‌کننده هم پیش از جدا کردن کابل خاموش می‌شود.»

**U5** Row 2 of the suspects and derivation 2: 0.50 for the bottle without salt compares with a bottle whose signal is fully recovered in 2 s. Add «نسبت به فانتوم معمول، که $T_1$ آن بسیار کوتاه‌تر از ۲ ثانیه است».

## WISH

**S1** "When not to search" (`_70-b-safe.qmd`) lacks five signs. Paste into the list:
«- سوزن‌سوزن یا شوک هنگام دست زدن به بدنه، یا کلید و فیوزی که قطع شده است: دوباره وصل نمی‌شود تا علت آن معلوم شود (@sec-ch64)؛
- دکمه توقف، زنگ بیمار، گفت‌وگو با اتاق یا اکسیژن‌سنج که کار نمی‌کند؛
- پایش توان رادیویی که عددی نامعقول یا هیچ عددی نشان نمی‌دهد (@sec-ch37)؛
- تختی که بی‌فرمان حرکت می‌کند یا در اضطرار بیرون نمی‌آید؛
- صدا، لرزش یا جابه‌جایی تازه گرادیان همراه با بو یا گرما.»
Otherwise I found no step that needs live measurement or a defeated interlock.

**S2** Missing common faults in the catalogue: a dead or weak element of the array, the detuning circuit (PIN diode or its direct current), and the T/R switch in receive.
Row to paste in @tbl-ch70-rf: «| کاهش محلی روشنایی با یک سیم‌پیچ | حلقه خراب؛ جریان مستقیم تله یا دیود آن؛ دوشاخه یا درگاه | تصویر جداگانه هر کانال؛ همان فانتوم با سیم‌پیچ دیگر. اگر تله مظنون است، سیم‌پیچ روی هیچ‌کس به کار نمی‌رود | @sec-ch34 |»
In the main story, loss in the receive branch of the T/R switch predicts exactly what suspect 4 predicts. It deserves one sentence as an example of «علت ناشناخته»: «اتلاف در کلید فرستنده و گیرنده هم همین پاسخ‌ها را می‌داد؛ اگر تعویض کابل اثر نمی‌کرد، مظنون بعدی همین بود.» A loose shield contact, on the other hand, can raise the noise by letting interference in.

**S3** Two published studies worth a line in lesson l. (a) FDA reports on MR systems, 2008 to 2017: 1548 reports analysed, 59 % thermal events; they count harm, not
failed parts [Delfino et al., Med. Phys. 46, 5562, 2019, doi 10.1002/mp.13768; abstract opened]. (b) Shielded rooms of 40 systems at acceptance and 11 older ones: 63 %
had at least one value below specification, no artefact was seen, and attenuation at door and window falls with age [Small et al., MAGMA 39, 585, 2026, doi 10.1007/s10334-025-01321-8; abstract opened]. Text for (a):
«گزارش‌های رویداد به سازمان غذا و داروی آمریکا هم این جای خالی را پر نمی‌کنند: از ۱۵۴۸ گزارش ده سال درباره دستگاه‌های [MRI]{.ltr}، ۵۹ درصد به گرما و سوختگی مربوط بود. آن‌ها آسیب را می‌شمارند، نه قطعه خراب را.»

**S4** Chu's paper names the communication module, not the coil with its 29 faults, as the key subsystem for reliability, and the RF module for availability. One sentence shows that a count is not the only weight: «خود نویسندگان، با حساب قابلیت اطمینان، ماژول ارتباط را بخش کلیدی نامیدند، نه سیم‌پیچ را که بیشترین تعداد را داشت.»

## Suspect by suspect (question 1)

| Suspect | My judgement |
|---|---|
| 1 pulse, 2 bottle | right (0.50, 0.498), with U5 |
| 3 coil off resonance | direction right, numbers 0.33 and 0.65 on this bench (M2) |
| 4 contact | without preamplifier noise 150 Ω, 0.40, 0.80: confirmed; with it M2; the group stays |
| 5 preamplifier | only for the mode "same gain, more noise" (M1) |
| 6, 7, 8 added noise | right if the noise is broadband. Chapter 55 gives 1.70 for a transmitter left on, near enough to 2 |
| 9 gain | right: 0.067, −23.5 dB, noise 0.13 (values of chapter 36) |
| 10 reconstruction | wrong in the raw file (W1) |
| detuning circuit, T/R switch | not on the list (S2) |

## References

| Record | Opened | Claim against source |
|---|---|---|
| chu2022mriram | PDF, table 1 seen as image | six counts, 99, three years, one scanner: agree; S4 |
| gach2019igrt | full text | 6 a year per system, two systems, one year, wrong gradient calibration by the vendor: agree; W3 |
| iadanza2019ebm | full text (PMC6791913) | 684 of 3581, 19 %, 2012 to 2016: agree. Record lacks volume 57, pages 2215 to 2230. «اتاق عمل و مراقبت ویژه» also includes telemetry and defibrillators |
| atabonfack2026technicians | PDF of the preprint | 90 of 90 codes, 24 of 30, one ultrasound machine: agree |
| pfaff2025companion | public page | rated more effective and time-efficient, vendor authors: agree |

**Search for more (question 6).** Web and Europe PMC, 24 Dec 2026: no peer-reviewed multi-site count of MRI failures by subsystem, no «no fault found» share for MRI,
no MAUDE study that counts failed MRI parts. A vendor page gives "34 % cooling" with sources I could not verify: rightly not cited. The gap statement stands with M8.

## Not checked
- The full text of the two papers in S3; paywalled biomedical-engineering journals; the individual MAUDE database.
- Rows of the catalogue against every chapter: I read 15, 30, 34, 36, 45, 55, 68, 69 closely, and only searched parts of 25, 31, 35, 38, 58, 64, 65, 67. I did not check the rows for 43 and 46.
- Page images except p20; the figures were checked in their source. The 400 random draws were repeated with my own draws, not the same ones.
- What failing preamplifiers, T/R switches, coils and room doors do in service (M1, M6, M9c, S1, S2) is professional knowledge from memory, without a published count.
