# Chapter 57: expert review (2026-12-24)

**Counts: WRONG 5, MISLEADING 9, UNCLEAR 4, WISH 6.** Own programs: `_render/review-ch57-expert/a.py`, `b.py` (own route), `c.py` (diagnosis of the
chapter's own seed 145; it must call the chapter's generator), `refs.py` (DOI records). Every printed number was recalculated; apart from W2 all agree.
In the pasted texts I write «فیلتر», as `outline/decisions.md` asks; the chapter has «صافی» throughout (also «پخش» for «دیفیوژن», «تاخوردگی» for «آلیاسینگ»).

## Answers to the eight questions

1. **Puzzle.** My simulation (60 series, other seeds): 100, 50, 1.73 %, tube 98. The numbers are right. "Both right, different measurands" is the best answer,
   **but the opening defines both as the same quantity** (M1). Drift, chance, magnitude bias: really excluded. Correlated noise: excluded by the size of 1.70, but the text
   does not say so (M6). Ghosting: not treated (M6). Receiver gain: named as first suspect, while the chapter's own images speak against it (W3).
   The scene is fair: the two means and "receiver gain set anew" let an expert see it at once, which is acceptable. Weisskoff is credited, but the test is not given its usual name (U1).
2. **Tube.** Sound: noise of 69 pixels adds 0.7 % to the noise of the ratio, expected 99.3; position and local change are covered by the condition; phase is irrelevant for magnitude
   images. Two gaps: same data for idea and acceptance (M5), and a change of the tube looks like a change of the sample. The guard band (2u) agrees with JCGM 106, 8.3.2, and does not contradict Ch 51.
3. **Doubling of the variance** needs noise independent between the images; with correlation rho it is 2(1-rho) (M6).
4. **Instruments.** Numbers right. Missing cautions: input power (M2), probe compensation (M3), detector (M9).
5. **Probe, camera, phantoms.** Numbers right (droplet 0.94/0.77/0.30/-0.08, 0.42 ms, 111 ms, 109 s, 8 min, 2.4 h). One source is misread (W4).
6. **Standards.** See the table at the end. What is printed is true.
7. **Safety box.** Agrees with 26, 31, 35, 63, 64; earth never lifted: present; no permission given. Missing: the right alternative, common grounds of the channels, input power (M4, M2).
8. **References.** Table at the end. One text says more than its source (W4), one internal reference is empty (W1).

## WRONG

**W1** `_57-m-examples.qmd`, example 2, p. 34. Now: «روش دو حالت را در @sec-ch34 دیدیم.» and «منبعی که در حالت روشن ۱۵ دسی‌بل نوفه بیشتر از نوفه گرمایی دارد».
Problems: (a) Ch 34 has no such method (searched all its files): the reader meets the formula underived. (b) The usual figure of a noise source is the **excess** ratio, (Th - 290)/290 = 31.6.
"15 dB more than thermal noise" reads as Th/290 = 31.6; then F = 30.6/24.1 = 1.27 = 1.04 dB, not 1.18. Ready to paste:
«منبع نوفه دو حالت دارد. در حالت خاموش مانند مقاومتی در ۲۹۰ کلوین است. در حالت روشن، نوفه **اضافه** آن ۳۱٫۶ برابر نوفه همان مقاومت است؛ این نسبت، ۱۵ دسی‌بل، روی منبع نوشته شده است. نوفه خود تقویت‌کننده، بازگردانده به ورودی، در هر دو حالت $F-1$ برابر نوفه همان مقاومت است. پس نسبت دو توان خروجی چنین است:
$$Y=\frac{1+31.6+(F-1)}{1+(F-1)}=1+\frac{31.6}{F}\quad\Rightarrow\quad F=\frac{31.6}{Y-1}$$
در اینجا $Y=10^{1.4}=25.1$ است.» Then the present line with 1.31 and 1.18 dB.

**W2** Same example. Now: $\sqrt{0.20^2+0.10^2}=0.23$. This is 0.224, so 0.22. The program used 0.104. Paste: «$\sqrt{0.20^2+0.10^2}=0.22$ دسی‌بل» (or print 0.104 as the part; then 0.23).

**W3** `_57-j-answer.qmd`, «آنچه هنوز نمی‌دانیم», and the opening. The first suspect is the receiver gain. A receiver gain multiplies the **noise as well**. The program multiplies only the
signal (`factor*body + noise`), so the shown data contradict the suspect. In seed 145 the correlation between the 400-pixel mean and the mean of 2296 background pixels
is **0.08**; if gain were the cause it would be about **0.83** (0.77 to 0.87 in 20 series). A careful reader with the companion refutes the text with a test that costs nothing.
Proposal: multiply the noise by the factor too (the story's cause is then true; check the printed numbers again, they should hardly change) and add the test. After that change paste:
«یک وارسی دیگر هم تصویر تازه نمی‌خواهد. بهره گیرنده سیگنال و نوفه را با هم بزرگ می‌کند؛ تغییر زاویه پالس یا مغناطش فقط سیگنال را. پس اگر میانگین زمینه خالی هم همراه بطری بالا و پایین برود، گمان به گیرنده می‌رود. اگر زمینه ثابت بماند، باید در فرستنده و توالی جست‌وجو کرد.» plus the correlation the new program gives.
If the program stays as it is, the receiver must go from first suspect to excluded, and the opening sentence about the gain must change.

**W4** `_57-h-phantom.qmd`, «لرزش». Now: «... و فانتوم سفت را تغییر نداد [@ogura2006vibration].» The abstract (Europe PMC) does not say firm: the unaffected one was the **"solution phantom"**
of agarose, the affected one the low-density "jelly phantom" of heated agarose. Paste: «در یک آزمایش، لرزش تخت سیگنال تصویر دیفیوژن را در ژل آگارز کم‌چگالی بیشتر کرد، ولی در فانتوم محلول آگارز تغییری نداد [@ogura2006vibration].» The note in `refs.bib` («firm phantom») needs the same correction.

**W5** Opening. Now: «برنامه ۱۰۰ تصویر یکسان می‌سازد». They are not equal; that is the solution of the puzzle. Paste: «برنامه ۱۰۰ تصویر با تنظیم‌های یکسان می‌سازد».

## MISLEADING

**M1** Opening, after the bold question. Now: «نسبت سیگنال به نوفه در هر دو روش، میانگین سیگنال تقسیم بر انحراف معیار نوفه یک تصویر است.» By this sentence (and by the definition in Ch 6)
99 is right and 51 is simply wrong; the answer later says "two quantities". Paste in the opening: «در هر دو روش، میانگین سیگنال بر یک انحراف معیار تقسیم شده است: مریم آن را میان پیکسل‌ها حساب می‌کند و نیلوفر میان تصویرها.»
And in «پاسخ», the usual names, which Ch 59 needs: «عدد نخست **نسبت سیگنال به نوفه تصویر** است، همان تعریف @sec-ch06-f-snr. عدد دوم را **نسبت سیگنال به نوفه زمانی** ([temporal SNR, tSNR]{.ltr}) می‌نامند. اگر سیگنال میان تصویرها ثابت بماند، دو عدد برابر می‌شوند.»

**M2** `_57-g-spectrum.qmd` and the safety box: **nothing about the largest input power.** The commonest way to destroy a spectrum or network analyser is to connect it to a transmitter; too large an input also
makes lines inside the analyser. (Limits differ by model; from memory, often about 1 W or less.) Paste in g: «پیش از اتصال، بیشترین توان مجاز ورودی را روی ابزار بخوانید. خروجی فرستنده را هرگز مستقیم به تحلیلگر طیف یا شبکه وصل نکنید؛ تضعیف‌کننده‌ای لازم است که خود آن توان را تحمل کند. ورودی بزرگ، حتی کمتر از حد آسیب، خط‌هایی می‌سازد که در مدار نیستند. آزمون: تضعیف ورودی را ۱۰ دسی‌بل بیشتر کنید. اگر ارتفاع اصلاح‌شده خطی عوض شد، بخشی از آن را خود ابزار ساخته است.»

**M3** `_57-e-probe.qmd`: probe **compensation**, a standard step, was in the old chapter and is lost. An uncompensated 10x probe is right at DC and wrong at 2 MHz. Also the bandwidth of a probe and an oscilloscope combine. Paste:
«پراب ده‌به‌یک یک تقسیم‌کننده ولتاژ است و خازن کوچک تنظیم‌پذیری دارد. پیش از کار، آن را به خروجی موج مربعی خود اسیلوسکوپ وصل کنید و خازن را چنان تنظیم کنید که بالای موج تخت شود. پراب تنظیم‌نشده ولتاژ ثابت را درست و ولتاژ ۲ مگاهرتزی را نادرست نشان می‌دهد. پهنای باند پراب هم محدود است و پهنای باند پراب و اسیلوسکوپ با هم از هر کدام کمتر است.»
In the budget (`_57-b`) say that the 2 % is assumed **at 2.129 MHz and with the cable or probe included**; data sheets usually give the vertical error for direct voltage and as a part of full scale. Paste: «سازنده اسیلوسکوپ می‌گوید خطای ضریب عمودی در این بسامد حداکثر ۲ درصد مقدار خوانده‌شده است. (برگه مشخصات واقعی معمولاً این حد را فقط برای ولتاژ ثابت و نسبت به کل صفحه می‌دهد.)»

**M4** `_57-e-probe.qmd`: «پراب اسیلوسکوپ ... به دو سر سیم‌پیچ وصل می‌شود». An ordinary probe then earths one end of the coil; in a coil with no earthed end this alone moves the resonance, and the box four paragraphs later forbids it at voltage.
Paste: «در این تمرین یک سر سیم‌پیچ از پیش به زمین وصل است و گیره زمین پراب به همان سر می‌رود.» And in the box: «همه گیره‌های زمین یک اسیلوسکوپ معمولی درون آن به هم وصل‌اند؛ دو گیره را نباید به دو نقطه با ولتاژ متفاوت وصل کرد. برای نقطه‌های بدون زمین، پراب تفاضلی یا اسیلوسکوپ با ورودی‌های ایزوله لازم است، هر دو با ولتاژ مجاز کافی.» (Tektronix note supports both.)

**M5** `_57-j-answer.qmd`, «چگونه به ۸۰ برسیم؟»: the correction was found on the same 100 images on which it is accepted, against the chapter's own rule (rule before the data). Paste after «خواسته برآورده می‌شود»:
«ولی این اصلاح را پس از دیدن همین داده برگزیدیم. پیش از تصمیم نهایی باید قاعده را نوشت و یک سری تازه گرفت. کمیت هم عوض شده است: اکنون نسبت نمونه به لوله را دنبال می‌کنیم و تغییر لوله مانند تغییر نمونه دیده می‌شود.»

**M6** `_57-i-region.qmd` and `tbl-ch57-rivals`: correlated noise. (a) The variance doubles only for noise independent between the two images; for correlation $\rho$ it is $2\sigma^2(1-\rho)$ and the method reads too high by $1/\sqrt{1-\rho}$ (simulated: $\rho=0.5$ gives s.d. 0.705).
(b) Neighbouring pixels correlated by a filter or by interpolation: my series with a 1-pixel Gaussian filter gives 0.17 % instead of 0.10 for the region and a scatter of 9 % instead of 3.5 % for the difference method. It never gives 1.70: that needs $(1.96/1.70)^2$, only 1.3 independent pixels out of 400.
Paste in i: «این دو برابر شدن وقتی درست است که نوفه دو تصویر مستقل باشد. اگر بخشی از نوفه در هر دو یکی باشد، مثلاً تداخلی که هر بار با همان فاز می‌آید، آن بخش هم حذف می‌شود و نسبت بهتر از واقعیت به دست می‌آید.»
Paste two rows: «| نوفه پیکسل‌های همسایه مستقل نیست | از ۴۰۰ پیکسل باید فقط ۱٫۳ پیکسل مستقل مانده باشد | کنار می‌رود |» and «| شبح تصویر یا جابه‌جایی | در این داده ساخته نشده؛ در دستگاه واقعی باید در زمینه و لبه‌ها جست‌وجو شود | آزموده نشد |».

**M7** `_57-g-spectrum.qmd`: noise figure -1.94 dB. True only when the absolute noise power is read. With the two-state method of example 2, both readings are 2.51 dB low and the error **cancels** in the ratio. Paste: «اگر توان نوفه مستقیم خوانده و با بهره معلوم به ورودی بازگردانده شود، ۲٫۵۱ دسی‌بل کمبود ... $-1.94$ ... . در روش نسبت دو توان (@exm-ch57-nf) همین کمبود در هر دو خواندن هست و حذف می‌شود.»

**M8** `_57-e-probe.qmd`, extrapolation: «۲٫۱۲۵ ...؛ مقدار درست ۲٫۱۲۹ است» suggests an accuracy of 0.2 %. The sensitivities are 4.5 and -3.8: a doubt of 0.01 MHz in each reading becomes **0.06 MHz**, more than the width of the resonance (45 kHz). The good agreement is luck of rounding. Paste:
«این نزدیکی تا اندازه‌ای بخت است. خط را تا بیرون از دو نقطه ادامه داده‌ایم: اگر هر خواندن ۰٫۰۱ مگاهرتز تردید داشته باشد، تردید $f_0$ حدود ۰٫۰۶ مگاهرتز می‌شود. پس قله‌ها را با رقم‌های بیشتر بخوانید، یا پرابی با ظرفیت کمتر به کار ببرید.»

**M9** `_57-g-spectrum.qmd`: the **detector** is missing. A display holding the largest value in each point (peak detector, a common default; from memory) shows noise too **high**, opposite to the 2.51 dB. Paste: «آشکارساز نمایش هم مهم است. اگر هر نقطه صفحه بزرگ‌ترین مقدار را نگه دارد، نوفه بیشتر از میانگین توان آن دیده می‌شود. برای نوفه، آشکارساز میانگین توان را برگزینید.»

## UNCLEAR

**U1** `_57-j`: Add the name in use: «این آزمون به نام او **آزمون وایسکوف** ([Weisskoff test]{.ltr}) شناخته می‌شود.» Ch 59 uses this name. His abstract also compares the fluctuation with "the single image SNR": exactly Maryam against Niloufar; worth half a sentence.

**U2** `_57-j`, angle: 12 % is right for the 90-degree pulse alone. If a refocusing pulse has the same relative error, 7 % is enough (6.8 computed). Also an error around 90 degrees can only **lower** the signal, while the series goes both ways about equally (0.963 to 1.042, skewness -0.04): a better argument. Paste: «خطا در نزدیکی ۹۰ درجه سیگنال را فقط کم می‌کند، ولی نقطه‌های @fig-ch57-answer به هر دو سو رفته‌اند.»

**U3** `tbl-ch57-rivals`, temperature: 5 K counts only the equilibrium magnetization. With a short repetition time, T1 changes too. Paste: «حدود ۵ درجه رفت و برگشت، اگر فقط مغناطش تعادلی عوض شود».

**U4** `_57-d`: «موجک ۲۰ میلی‌ولتی ... دیده نمی‌شود»: with a little noise it can flip one step; write «درست دیده نمی‌شود».

## WISH

1. `_57-f`: real standards are not exactly -1, +1 and 0; their data ("calibration kit") must be chosen in the instrument. Also tighten connectors with the right torque.
2. Example 1: if the line fit is recommended, say its price: for 16 readings the scatter of the start value is 1.9 Hz instead of 1.0, together with the clock 2.3 Hz, still the best.
3. Lost from the old chapter: the current probe (its bandwidth and the direct-current part) and the two-port measurement of coupling. One sentence each, or a pointer to Ch 31 and 34. Correctly dropped: variance factor sqrt(2), one temperature coefficient for all phantoms, 4:1 as a law.
4. `_57-f`: check object of 100 ohm must be known independently of the calibration set. One clause.
5. IEC 62464-1: the scope covers acceptance **and** constancy tests, on phantoms, not above 8 T. Useful for 59 and 60.
6. `refs.bib`, `iec62464_1_2018`: full title is "Magnetic resonance equipment for medical imaging - Part 1: Determination of essential image quality parameters".

## Standards, state on 2026-12-24

| Document | Publisher's page | Text of the chapter |
|---|---|---|
| JCGM 100:2008 | BIPM lists Amd.1:2026 "Nonlinearity in measurement models"; also GUM-5:2026 (Examples), GUM-1:2023, GUM-6:2020 | right; may add GUM-5 |
| JCGM 101:2008 | current (Monte Carlo) | not named, although the tests use the method; may be added |
| JCGM 106:2012 | current; opened: 7.6.4 (4:1 ambiguous), 8.3.2 (w = 2u, at most 2.3 %) | right |
| JCGM 200:2012 | current | right |
| IEC 62464-1:2018 | edition 2.0, 13 Dec 2018, stability date 2028 | right |
| NEMA MS 1 | shop pages refuse (403); a search result of the ANSI shop names MS 1-2008 (R2020), single-channel volume coils | right to quote no edition |
| ISO 14253-1:2017 | ISO page refuses (403); search result: edition 3, confirmed 2023 | not in Ch 57; Ch 51 is enough |

## References

DOI records and abstracts agree with title, authors, year, volume and pages for all nine articles (dietrich2007, martin2023, stupic2021, malyarenko2013, ogura2006, weisskoff1996, dietrich2016, vannesjo2013, greve2011).
Claims checked: 2.7 % (yes), relaxivities 0.59/0.66/20.46/6.97 and signs of temperature (yes, full text, table 1), traceability (yes), below 0.2 % (yes), two flip angles (yes), Ogura (**no**, W4).
LeCroy page: 10 inches, 200 nH, 9.5 pF, 115 MHz (yes; 520 MHz is the chapter's own calculation and is not attributed). Agilent AN 1303: 2.51 dB, 1.128, 0.52 dB (yes; a third-party copy, as is the Tektronix note). Tektronix: ordinary probe not for floating points, never lift the earth (yes).

## Not checked

JCGM 100 itself and its amendment; paid texts of IEC, NEMA and ISO; full texts of the articles other than Martin. The IEC and LeCroy pages and the BIPM list were read through a summarising tool. Figures were seen on the contact sheets only, not page by page at full size.
Whether Ch 29's 0.364 ohm is given at 20 °C. Statements marked "from memory" have no opened source.
