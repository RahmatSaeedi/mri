# Chapter 31, review of the subject expert

**Counts:** WRONG 5, MISLEADING 11, UNCLEAR 4, WISH 4. Own programs: `_render/review-ch31-expert/sim.py`, `nums.py`, `more.py` (nothing imported from the companion). Sources opened are in `src/` there.

**Verdict.** The physics of the opening is right and my own simulation reproduces it. The weak points are what the order sheet is said to prove, the fault lesson (time limit of the switch, soft and hard stop, heart), and the bench harmonic.

## Answers to the seven questions

**1. The opening and the sheet.** Own model (coil, leads, switch drop, bank, limited supply, delayed digital loop, optional inverse eddy terms):

| Case | Mine: lag of ramp 2, bank at its end | Chapter |
|---|---|---|
| Scene, 3.5 mF, 2250 V, 20 kW | 158 A, 1797 V (gain halved or doubled: 158 A) | 158 A, 1783 V |
| Hot + leads: 2250/3.5; 2500/3.5; 2250/12; 2500/12 | 269, 99, 46, 8 A | 269, 99, 46, 8 A |
| Old plate, 140 and 160 T/m/s | 5 and 61 A | 5 and 61 A |

What decides, scene otherwise unchanged:

| Changed input | Lag of ramp 2 |
|---|---|
| Supply 20 / 50 / 100 / 115 kW | 158 / 82 / 9.5 / 8 A |
| Flat top 2 / 5 / 10 / 20 / 30 ms | 8 / 10 / 36 / 158 / 304 A |
| Loop gain | no effect |

So the **20 kW supply** and the **20 ms flat top** make the puzzle; the leads move only the bank size. With hot copper, leads and pre-emphasis the chapter's own criterion (below 10 A) is already met by 8 mF with 20 kW (8.8 A, 2272 V left) or 3.5 mF with 100 kW (8.6 A, 2274 V left). The 2340 V holds a reserve; it is not the limit of failure (M1).

*Plausible?* 2500 V and 1300 A: yes, a prototype had 2700 V, 1300 A [@wang2018sic]. But a product with a 70 cm bore makes the same 45 mT/m and 200 T/m/s with 900 A and 2250 V, 2.0 MVA [@blasche2017gradient]; our budget is 2.8 MVA and the sheet 3.25 MVA. Say so (M3). 12 mF with 20 kW: possible, not the published way. Singh 2019 has 7 mF for each 1250 V port and a dip of only 75 V in a 1300 A flat top, 32 V with synchronised control; their laboratory system has a further 54 mF **in front of** the supply. Holding a 150 V dip for 20 ms at 1300 A with 3.5 mF takes about 200 kW from the supply (the source does not give the length of its flat top). Published practice is therefore the small bank with a strong supply and storage before it.

*Contrived?* The pulse pair is not: two 20 ms lobes of 45 mT/m, 10 ms apart, are a diffusion pair with b = 1405 s/mm² (own calculation). The 20 kW limit is a teaching choice and must be named as one (M2).

**2. Fault.** Both statements are right, for different faults. A Siemens patent (US 11614507 B2, opened) describes both:
- **soft stop:** two switches on the same rail stay on, the current decays with L/R;
- **hard stop:** all switches off, the current charges the capacitor through the diodes. It names power failure as the most common cause, and also failure of the clock or of the modulator. It says that a single nerve stimulus in a one-time hard stop is felt as a brief pinprick, and that machines able to reach the cardiac threshold need the soft stop to be secured. For that the drive circuits keep enough stored energy to finish it.

A second patent (US 10379182 B2, opened) has the same order: freewheeling first, blocking of the drivers within 50 ms. For our coil: soft stop 14 T/m/s at first, 0.28 of the mean threshold, 1 % left after 15 ms; hard stop 252 T/m/s on average, 1.66 of the mean threshold, against 1.53 for the ordinary 200 T/m/s ramp. A crowbar across the coil acts like the soft stop; I found no opened source on crowbars in gradient amplifiers. Texts for 31, 37 and 38: W2 and the last section.

**3. Keep 200 T/m/s?** Yes, as a hardware figure for 45 mT/m. Opened: 70 cm bore, 45 mT/m, 200 T/m/s [@blasche2017gradient]; SIGNA Bolt, 70 cm, 80 or 65 mT/m at 200 T/m/s [@fda2026k253780]. The same white paper gives 200 T/m/s as the highest peak slew rate of commercial whole-body machines at that time. Sabate 2007 says that amplifiers are limited "only by physiological constraints". The operating limit is set by stimulation, and differs with axis, swing and person: M4.

**4. Switching.**
- **1/N²** is right for the WORST ripple, with equal bank voltages, exact phase shift, the same total voltage and no filter. At the flat top (136 of 2500 V) one bridge gives 5.4 A and two give 2.5 A: a factor 2.1, not 4 (M8). A phase error of 1 % of the period leaves 1.3 A at 62.5 kHz; 5 % unequal banks leave 0.5 A.
- **Dead time** is not small at the flat top: W5.
- **Loop:** steps, limit g = 1, 21 kHz and 60° are right for the proportional part; with the chapter's integral term the margin is 53° (M7).
- **Pre-emphasis of about 1 % of the voltage:** right for terms much slower than the ramp (58, 105 ms) and an actively shielded coil. Terms as short as the ramp cost voltage in proportion to their share, and the model has only bore wall and cold shield (M9).

**5. Silicon against silicon carbide.** Not comparable as printed. Silicon: 125 °C with gate resistors 1.2 and 1.8 Ω. Silicon carbide: 25 °C with 0 Ω. Temperature hardly matters for the SiC module (Fig. 13: +5 % from 25 to 175 °C); the resistor does (Fig. 15: 13, 21, 29, 50 mJ at 0, 1, 2, 5 Ω). Silicon at 25 °C is 0.65 of its value at 125 °C. With 2 Ω the SiC loss doubles: about 17 kW instead of 8.8, ratio about 11 instead of 21. The conclusion stands, the factor does not (M5).

**6. Bench amplifier.** Linear is a sound choice, but the reason given is wrong as calculated (W1), and a linear stage is not silent either (M10).

**7. Contradictions and handover:** last two sections.

## WRONG

**W1** `_31-k-bench.qmd`, «کلیدزن و نوفه». Now: «هارمونیک یازدهم خروجی ۲۰۰ کیلوهرتزی در ۲٫۲ مگاهرتز است و تا ۱٫۷ ولت دامنه دارد. … کمی نشت از کابل گرادیان به سیم‌پیچ گیرنده کافی است تا تصویر خط روشن بگیرد.» Problem: 2.2 MHz is 71 kHz from 2.129 MHz; the image band of chapter 36 is 20 kHz wide (±10 kHz). That line is outside the image. It would be inside at a switching frequency of 96.8 kHz. The example contradicts the next paragraph, where a group places the harmonics outside the band on purpose. Corrected:
«هارمونیک یازدهم خروجی ۲۰۰ کیلوهرتزی در ۲٫۲ مگاهرتز است: ۷۱ کیلوهرتز بالاتر از بسامد لارمور و بیرون از باند ۲۰ کیلوهرتزی تصویر. ولی اگر بسامد کلیدزنی فقط ۳٫۲ درصد کمتر باشد، ۹۶٫۸ کیلوهرتز، همین هارمونیک درست روی بسامد لارمور می‌افتد. دامنه آن در خروجی پل تا ۱٫۷ ولت است و نوفه ورودی گیرنده @sec-ch36 حدود ۷۳ نانوولت: ۱۴۴ دسی‌بل کمتر. پس نشتی بسیار کوچک هم خط روشنی در تصویر می‌سازد. رانش بسامد کلیدزنی یا میدان می‌تواند هارمونیک را به باند بیاورد؛ لرزش زمانی کلیدها هم نوفه‌ای پهن می‌سازد که با انتخاب بسامد حذف نمی‌شود.»

**W2** `_31-i-fault.qmd`, `tbl-ch31-faults` row 1 and the paragraph below. Now: «حداکثر 10 میکروثانیه». Problem: 10 µs is the figure of the SILICON module, at 1000 V. The design uses silicon carbide at 1250 V. For 1.7 kV SiC devices a study gives 4 µs at 1100 V (32 µs at 400 V) (Micromachines 2025, 16, 102, abstract opened; discrete devices). The SiC data sheet used here states no value that I could find. Corrected cell: «چند میکروثانیه». Text:
«سطر اول به نوع کلید بستگی دارد. ماژول سیلیسیم در ۱۰۰۰ ولت، ۴۰۰۰ آمپر می‌گذراند و حداکثر ۱۰ میکروثانیه دوام دارد [@infineon2013fd1000]. کلید کاربید سیلیسیم مهلت کمتری دارد: در آزمایشی با قطعه‌های ۱۷۰۰ ولتی، این مهلت در ۱۱۰۰ ولت فقط ۴ میکروثانیه بود [@REF]. مدار گیت باید زودتر از آن کلید را خاموش کند.» (`tools/add_ref.py`: https://www.mdpi.com/2072-666X/16/1/102)

**W3** `_31-i-fault.qmd`, «پس از قطع برق». Now: «جریان از منبع ۵ کیلوولتی به دستی جهید که به آن **نخورده** بود». Problem: the report says the employee EITHER touched a charged capacitor OR was within 1/4 inch; it does not decide. Corrected: «در حادثه‌ای گزارش‌شده، خازن یک منبع ۵ کیلوولتی به دست کسی تخلیه شد که دستش را درون دستگاه برده بود. گزارش می‌گوید دست یا به خازن خورده بود، یا فقط چند میلی‌متر با آن فاصله داشت [@berkeley2005capacitor].»

**W4** `tbl-ch31-sheet` («350 آمپر مؤثر»), answer «برگه» (3), handover `clinical_amplifier_rms_current` = 360. Problem: calculated with switches taking 10 % of the coil heat. The chapter's own loss model gives 5.2 kW for the switches at 320 A steady: 35 % of the coil heat. 20 kW feeds 320 A for a steady or EPI-like current; about 355 A only for a train of full 1200 A pulses. The text and the handover also differ (350, 360). Corrected cell: «20 کیلووات؛ حدود 320 آمپر مؤثر در خوانش پیوسته». Answer (3): «توان منبع؛ جریان مؤثر قطار ۳۸۲ آمپر است و ۲۰ کیلووات، با اتلاف کلیدها، فقط حدود ۳۲۰ آمپر را پیوسته تغذیه می‌کند. پس قطار پیوسته بانک را خالی می‌کند.» Handover: 320, with the note.

**W5** `_31-b-switch.qmd`. Now: «وقفه، ولتاژ میانگین را کمی تغییر می‌دهد». Problem: each half bridge is wrong by $V\,t_d f_s$. Four half bridges of 1250 V at 31.25 kHz give 78 V for 0.5 µs and 156 V for 1 µs. The flat top needs 136 V. With K = 16.7 V/A, 78 V means almost 5 A of error until the integral term acts: a slow error, which lesson d calls the harmful kind. Corrected:
«وقفه، ولتاژ میانگین را تغییر می‌دهد و علامت این تغییر به علامت جریان وابسته است. در طرح ۳ تسلا، وقفه‌ای نیم‌میکروثانیه‌ای در چهار نیم‌پل ۱۲۵۰ ولتی حدود ۸۰ ولت خطا می‌سازد؛ در خیز ۲۰۰۰ ولتی کم است، ولی در بخش تخت که فقط ۱۳۶ ولت می‌خواهد زیاد است. پس کنترل‌کننده آن را از پیش حساب می‌کند و حلقه باقی‌مانده را تصحیح می‌کند.» (Sabate 2007 compensates it in the feed-forward path: the source is already cited.) The list «آنچه این وارسی نشان نمی‌دهد» names the dead time; add its size there.

## MISLEADING

**M1** `_31-j-sheet.qmd`, table `tbl-ch31-options` and «شبیه‌سازی چهار انتخاب را می‌آزماید». The program tests FIVE; the fifth, 2500 V with 8 mF, also gives 8 A, passes the criterion of the opening, and is not printed. The reader is led to think that 12 mF is necessary. Add the row «2500 | 8 | 2280 | 8» and:
«۸ میلی‌فاراد هم در این شبیه‌سازی از آزمون ۱۰ آمپر می‌گذرد. ما ۱۲ را برمی‌گزینیم، چون می‌خواهیم در پایان خیز دوم همه سهم‌های @tbl-ch31-budget، از جمله ذخیره حلقه، هنوز موجود باشد. حد ۲۳۴۰ ولت مرز خرابی نیست؛ مرز با حاشیه است.»

**M2** `_31-j-sheet.qmd`, before «سه راه دیگر», and the answer. The text never says that the 20 kW supply is the assumption that makes the scene fail. Insert:
«دو فرض این نتیجه را می‌سازد: بخش تخت ۲۰ میلی‌ثانیه‌ای و منبعی که هیچ‌گاه بیش از ۲۰ کیلووات نمی‌دهد. اگر همان دستگاه صحنه آغاز منبع ۱۰۰ کیلوواتی داشت، عقب‌ماندگی خیز دوم به ۹٫۵ آمپر می‌رسید؛ با بخش تخت ۵ میلی‌ثانیه‌ای هم حدود ۱۰ آمپر می‌شد. رشته پالس ساختگی نیست: دو پالس بلند با فاصله کوتاه، همان جفت پالسی است که در تصویربرداری دیفیوژن به کار می‌رود (@sec-ch17). حد ۲۰ کیلوواتی انتخاب ما برای آموزش است.»

And about 24 mF, in place of «۲۴ میلی‌فاراد در هر پل بزرگ است؛ در یک طرح سازنده ۷ میلی‌فاراد بود»:
«۲۴ میلی‌فاراد در هر پل بیش از سه برابر یک طرح منتشرشده است. در شبیه‌سازی آن طرح، هر پل ۷ میلی‌فاراد دارد و ولتاژ ۱۲۵۰ ولتی در بخش تخت ۱۳۰۰ آمپری فقط ۷۵ ولت افت می‌کند، چون منبع تغذیه بخش بزرگ‌تر توان را همان لحظه می‌رساند. در نمونه آزمایشگاهی همان گروه، ۵۴ میلی‌فاراد دیگر پیش از منبع قرار دارد [@singh2019supply]. پس راه معمول‌تر، بانک کوچک کنار پل‌ها با منبع قوی و ذخیره انرژی پیش از آن است. بانک ۱۲ میلی‌فارادی را برای این برگزیدیم که دفتر انرژی آن با دست پر می‌شود.»

In `tbl-ch31-sheet` give both choices equal rank: «3.5 میلی‌فاراد با منبع 115 کیلووات در 30 میلی‌ثانیه، یا 12 میلی‌فاراد با 20 کیلووات». (115 kW: my run with pre-emphasis ends at 2330 V, lag 8 A; write «حدود ۱۲۰».)

**M3** Same lesson: the size of the sheet is not compared with a machine. Chapter 29 already prints that a 70 cm machine does this with 2.0 MVA. Insert after the sheet:
«این برگه ۱۳۰۰ آمپر در ۲۵۰۰ ولت، یعنی ۳٫۳ مگاولت‌آمپر، است. دستگاه ۷۰ سانتی‌متری @tbl-ch29-bores همین گرادیان و نرخ را با ۲٫۰ مگاولت‌آمپر می‌سازد. بخشی از اختلاف از سیم‌پیچ ماست که ۲٫۴ تا ۲٫۶ مگاولت‌آمپر می‌خواهد، و بخشی از حاشیه‌های برگه. پس این برگه اندازه لازم برای سیم‌پیچ کاغذی ماست، نه قاعده‌ای برای همه دستگاه‌ها.»

**M4** `_31-j-sheet.qmd`. Now: «نرخ ۲۰۰ برای گوی آزمون و برای تغییرهای کوچک گرادیان معنا دارد.» Too narrow: published machines all state 200 T/m/s, and other axes, shorter swings and head coils use it. Corrected:
«۲۰۰ تسلا بر متر در ثانیه توان سخت‌افزار است؛ دستگاه‌های منتشرشده با تونل ۷۰ سانتی‌متری هم همین عدد را برای هر محور می‌نویسند [@blasche2017gradient; @fda2026k253780]. نرخ مجاز هر پالس را پایش تحریک تعیین می‌کند و به محور، اندازه تغییر گرادیان و بدن بستگی دارد. در مدل @sec-ch29، سیم‌پیچ $y$ در برگشت از $-9$ تا $+9$ میلی‌تسلا بر متر می‌تواند به ۲۰۰ برسد، ولی در خیز صفر تا ۴۵ فقط تا ۵۹.»

**M5** `_31-h-heat.qmd`. Now: «۲۱ برابری» and «این عددها خوش‌بینانه‌اند: انرژی کلیدزنی برای پیوند ۲۵ درجه و بدون مقاومت گیت بیرونی خوانده شد.» The two curves have different conditions and the reader is not told. Temperature is the smaller reason by far. Corrected (replace that paragraph and move it before the figure):
«دو برگه شرط یکسان ندارند. عدد سیلیسیم برای پیوند ۱۲۵ درجه و با مقاومت گیت ۱٫۲ و ۱٫۸ اهم است؛ عدد کاربید سیلیسیم برای ۲۵ درجه و بدون مقاومت گیت بیرونی. دما در کاربید سیلیسیم اثر کمی دارد: حدود ۵ درصد تا ۱۷۵ درجه. مقاومت گیت اثر بزرگی دارد: با ۲ اهم، انرژی کلیدزنی دو برابر می‌شود. طراح این مقاومت را می‌افزاید تا جهش ولتاژ و نوفه کم شود. پس نسبت ۲۱ در عمل ممکن است به حدود ۱۰ برسد؛ نتیجه عوض نمی‌شود.» Then the junction: with 2 Ω the hottest position takes about 1.8 kW and rises about 140 K if the 1200 A last. Say «این کلید با ۲ اهم نمی‌تواند ۱۲۰۰ آمپر را پیوسته ببرد».

**M6** Same lesson. Only the favourable published comparison is quoted (1/4 to 1/5, 2016). The same group's later test at 1300 A peak and 300 A rms, nearer to our design, found HALF the loss predicted for silicon [@wang2018sic]. Add: «همان گروه دو سال بعد، در ۱۳۰۰ آمپر قله و ۳۰۰ آمپر مؤثر، اتلاف را نصف مقدار پیش‌بینی‌شده برای طرح سیلیسیم یافت [@wang2018sic].»

**M7** `_31-e-loop.qmd`. Now: «حاشیه ۶۰ درجه می‌ماند. ما همین را برمی‌گزینیم». The design of the next lesson adds an integral term with 200 µs, which costs 6.5°: the margin is 53°. An output filter and the sensor cost more. Add in lesson f after $\tau_i$: «این جمله حدود ۷ درجه از حاشیه فاز می‌کاهد و آن را از ۶۰ به ۵۳ درجه می‌رساند. تأخیر حسگر و فیلتر خروجی، که در این مدل نیست، باز هم از آن می‌کاهد.»

**M8** `_31-c-steps.qmd`. After «$1/N^2$ مقدار یک پل» add the range: «این نسبت برای **بیشترین** تموج است و وقتی درست است که ولتاژ بانک‌ها برابر و جابه‌جایی زمان‌ها دقیق باشد. در بخش تخت، با ۱۳۶ ولت، تموج یک پل ۵٫۴ و تموج دو پل نوبتی ۲٫۵ آمپر است: نصف، نه یک‌چهارم.»

**M9** `_31-g-field.qmd`. Now: «قاعده‌ای که ۱۰ تا ۲۰ درصد ولتاژ … ده برابر نیاز است.» True for the modelled terms only. Corrected: «برای جمله‌های کند این مدل، ۱۰ تا ۲۰ درصد حدود ده برابر نیاز است. جمله‌های کند جریان اضافه می‌خواهند و ولتاژ کمی. جریان‌های گردابی تندتر، با ثابت زمانی نزدیک زمان خیز، ولتاژ بیشتری می‌خواهند؛ مدل ما فقط دیواره تونل و سپر گرمایی را دارد. این بخش را باید روی دستگاه اندازه گرفت.»

**M10** `_31-k-bench.qmd`. The linear stage appears noiseless. The cited chip has 70 nV/√Hz at 1 kHz and 0.9 MHz gain-bandwidth; at 2.13 MHz about 30 nV/√Hz can remain at its output, against 0.52 nV/√Hz of the receiver of chapter 36: about 35 dB more (hand estimate, flat noise assumed). And the readout axis cannot be switched off during reception. Add: «تقویت‌کننده خطی هم بی‌نوفه نیست. برآورد ما برای خروجی آن در ۲٫۱۳ مگاهرتز حدود ۳۵ دسی‌بل بالاتر از نوفه گیرنده است؛ در برابر ۱۴۴ دسی‌بل پل کلیدزن کم است، ولی فیلتر کابل باز هم لازم است. محور خوانش هنگام دریافت روشن می‌ماند و فقط فیلتر از آن محافظت می‌کند.»
Also «همان گروه … تا هارمونیک‌ها بیرون از باند گیرنده بیفتند»: the opened abstract gives the choice of frequency and less noise, not this reason. Write «گذاشت تا نوفه کم شود».

**M11** `tbl-ch31-budget`. Chapter 29 names FOUR things not yet counted: pre-emphasis, leads, hot copper and **high-frequency resistance**. The budget drops the fourth without a word. Rough estimate by hand for the 8.4 × 5 mm strip in the 0.225 ms ramp: about 30 V at the mean pitch of the wires, up to 200 V if all wires were as close as the closest. So it can use up the 41 V reserve. Add below the table: «مقاومت بیشتر مس در تغییر تند جریان در این جدول نیست. برآورد دستی ما چند ده ولت است و می‌تواند همه ذخیره حلقه را بگیرد؛ عدد درست را باید روی سیم‌پیچ اندازه گرفت.»

## UNCLEAR

**U1** `_31-i-fault.qmd`, «سه راه پایین آوردن جریان». The three ways stand side by side without order or cause, and «راه اول برای کلیدها امن‌ترین است» reads as a recommendation. Replace from «راه اول برای کلیدها» to the end of the paragraph:
«این سه راه به ترتیب به کار می‌روند. تا وقتی کنترل سالم است، پایین آمدن کنترل‌شده؛ اگر کنترل خراب شود ولی کلیدها و مدار گیت سالم باشند، ولتاژ صفر، که آن را **توقف نرم** ([soft stop]{.ltr}) می‌نامند؛ و فقط اگر این هم ممکن نباشد، خاموش شدن همه کلیدها: **توقف سخت** ([hard stop]{.ltr}). یک سازنده قطع برق را شایع‌ترین علت توقف سخت می‌داند. به همین دلیل مدار گیت باید ذخیره انرژی داشته باشد تا توقف نرم پس از قطع برق هم کامل شود [@REF]. در توقف سخت هیچ مداری نرخ را محدود نمی‌کند. در مدل بدن @sec-ch29 میدان الکتریکی به ۱٫۷ برابر آستانه میانگین عصب می‌رسد. حد تحریک قلب باید حتی در این حالت رعایت شود؛ وارسی آن کار سازنده و آزمون مستقل است (@sec-ch37).» (REF: https://patents.google.com/patent/US11614507B2/en)

**U2** The heart is not named in the chapter. With the formula of `facts/standards-safety.md` (checked on the page of the MHRA guide: the square root is right) and the effective radius 0.34 m of chapter 15, a rough estimate gives: ramp 0 to 45 at 200 T/m/s 68 against 74 T/s; full swing 68 against 54; hard stop 86 against 83. So on y the full hardware swing would pass the cardiac formula, not only the nerve threshold. The radius belongs to another coil: do NOT print these numbers. But the owner of 37 or 63 must calculate it, and U1 must stand in 31.

**U3** `fig-ch31-scene` text: «هر تغییر تندی دیر می‌رسد». In the scene the fall of the first pulse is late too (up to 98 A in the companion). Say it: «پایین آمدن همان پالس اول و خیز دوم هر دو دیر می‌رسند»; it is the best clue for the reader.

**U4** `_31-h-heat.qmd`: the silicon module is a brake chopper (one switch and a diode), and 1250 V is a linear extension from 900 V. Say «انرژی آن را از ۹۰۰ به ۱۲۵۰ ولت با تناسب ساده رسانده‌ایم» in the lesson, not only in the data section.

## WISH

1. Lesson d: Sabate 2007 reports a largest integral error below 15 µA s in a 600 A trapezoid. It supports the limit of 59 µA s with a measurement; the source is already cited.
2. The laboratory amplifier of Singh 2019 fell by 192 V in a long 1300 A flat top: a measured case of the opening.
3. The old chapter's bus overvoltage by returned energy (brake chopper) is gone. For our banks it is harmless (275 J raise a full 3.5 mF bank from 2500 to 2531 V). One sentence is enough.
4. The switch frequency locked to the console clock (lesson d) belongs in the handover to 38 and 39.

## Checked and right

Energy ledger; 74 ms; 620 kW and 20 kW; hand period; 105, 26, 6.5 A (own waveform); 1597 cycles/m per A s; 0.094 per metre; 59 µA s; table of areas; table 31.5 and period of six steps; K = 16.7; 122, 8, 12, 1.2, 85 A; missing area 113 rows; 12.6, 9.0, 8.8, 183 kW from the printed curves; 179 µs, 16 µs, 7.8 kV, 235 s; bank ledger; 4240 J and 11 mF; bench 351, 145, 6.1 W, 85 mA, 144 dB; all three examples; all ten exercises. Table «corrected» of the plan: right, except the row on N bridges, which needs M8.

## Sentences to change in other chapters

| Place | Now | Change to |
|---|---|---|
| `30/_30-e-cold.qmd:45` | «جبران این اثر با تقویت‌کننده در @sec-ch31 …» | «این میدان یکنواخت را تقویت‌کننده همان محور جبران نمی‌کند؛ مرکز بسامد گیرنده یا سیم‌پیچ شیم آن را تصحیح می‌کند (@sec-ch31). اصلاح تصویر در @sec-ch45 می‌آید.» |
| `29/_29-h-wires.qmd:54` | «تقویت‌کننده باید حدود ۱۰ درصد حاشیه داشته باشد، یا نرخ محور $y$ کم شود؛ انتخاب در @sec-ch31 است.» | «با این سهم‌ها محور $y$ در پایان خیز حدود ۲۳۴۰ ولت می‌خواهد، و این ولتاژ باید زیر بار باقی مانده باشد؛ @sec-ch31 آن را حساب می‌کند.» |
| `29/_29-j-nerve.qmd:71` | «حدود **۱۲۰۰ آمپر** …» | add «، پیش از پیش‌تأکید، کابل و گرم شدن مس» |
| `15/_15-z-closing.qmd:57` | «سیم‌پیچ گرادیان با القاوری ۰٫۷ میلی‌هانری …» | «یک سیم‌پیچ گرادیان دیگر، با القاوری ۰٫۷ میلی‌هانری …» (ours is 0.38 mH, 1201 A) |

Searched for the words gradient, amplifier, volt and threshold, not read line by line: 25 and 33 contain nothing that contradicts 31.

## Texts for 37 and 38

**38, `tbl-ch38`, row of the gradient, `_38-g-contract.qmd:23`:** «توقف نرم در خود تقویت‌کننده؛ جریان آرام به صفر می‌رسد».

**38, `_38-g-contract.qmd:38`:** «**گرادیان:** تا وقتی تقویت‌کننده سالم است، جریان را با شیب معین یا با توقف نرم به صفر می‌رساند. سیم‌پیچ انرژی ذخیره دارد. اگر برق مدار گیت قطع شود یا همه کلیدها خاموش شوند، جریان تندتر از هر خیز عادی پایین می‌آید و کنسول نمی‌تواند جلوی آن را بگیرد (@sec-ch31). پس شیب مجاز ویژگی تقویت‌کننده است، نه فرمان کنسول.»

**38, `_38-h-stop.qmd:33`:** after «با شیب مجاز» add: «این خط باید درخواست توقف نرم باشد، نه قطع برق تقویت‌کننده گرادیان.»

**37 (one sentence):** «توقف سخت تقویت‌کننده گرادیان می‌تواند عصب را تحریک کند، و حد تحریک قلب باید در آن هم رعایت شود؛ پایش [SAR]{.ltr} درباره این خطر چیزی نمی‌گوید.»

## Handover: what later chapters need

| For | Missing or to correct |
|---|---|
| 37 | average slew rate of the hard stop 252 T/m/s in 0.179 ms; of the soft stop 14 T/m/s, 3.2 ms; open: cardiac limit (U2) |
| 38 | soft stop as a request line; constant delay 16 µs (published); switching clock locked to the console clock |
| 39 | step 8 µs, 125 kHz output, 16 µs delay; limit of overcurrent 16 µs from 1200 to 1300 A, so in hardware |
| 41 | bank and supply as a check before the scan: energy until the last ramp, 2340 V, 20 kW, 320 A steady (W4) |
| 50 | 125 kHz ripple of up to 6.5 A in copper; insulation for 2500 V |
| 55 | bench: 30 V, 15 A, 3.1 A rms limit from the magnet, 351 W in the transistor during a pulse; publish the 3.1 A |
| 57 | area limit 59 µA s (published); acceptance pair of pulses; bank voltage recorded with the current |

Not yet published by name: hard and soft stop values, supply alternative 3.5 mF with 115 kW, bench rms limit, step of 8 µs.

## From memory, and not checked

- From memory: that a crowbar behaves like the soft stop; that linear stages have flat noise up to their bandwidth.
- Not checked: IEC 60601-2-33 itself; the abstract of Vannesjo 2013 (PubMed refused); the MaRCoS paper (taken from the facts file); Smits and the OPA549 only for the sentences quoted; the length of the flat top in Singh 2019 (not in the text); figures of the ISMRM abstracts; the 41 µs of the opening (only the 158 A were reproduced). The high-frequency resistance (M11) is a hand estimate. Print: pages 7 to 18 and 21 to 26 looked at, no fault of physics in the figures seen; the remaining pages read only as source.
