# Chapter 15: review of the subject expert

Counts: **WRONG 4, MISLEADING 8, UNCLEAR 5, WISH 5.** Own programs: `_render/review-ch15-expert/calc.py`, `sim.py` (nothing imported
from the companion). Sources: `_render/review-ch15-expert/src/`. Lines are of the files in `chapters/15/`.

## WRONG

**W1 (WRONG)** `_15-d-bandwidth.qmd:44`. Now: «چهار برابر کردن آن، نسبت را از مقدار فعلی کمتر می‌کند.»
Problem: this is the answer to the guess in line 31, and it is false. Four times 3.2 ms is 12.8 ms: 0.900 of the best value against
0.883 now, 2 % MORE, not less. How I know: sqrt(T) exp(-T/2T2*) with T2* = 7.12 ms. The companion computed 14.24 ms (2 T2*, 0.858), which
is not four times 3.2 ms. No test covers the sentence.
Paste: «چهار برابر کردن آن تقریباً هیچ سودی ندارد: نسبت به ۹۰ درصد بهترین مقدار می‌رسد، فقط ۲ درصد بیشتر از مقدار فعلی و نه دو برابر.»

**W2 (WRONG)** `_15-h-paths.qmd:35`. Now: «با گرادیان قوی‌تر، خط‌های شعاعی در جهت‌های مختلف جابه‌جا می‌شوند و از مرکز نمی‌گذرند.»
Problem: with one common delay, which is what the lesson and its program use, dk = gamma-bar G tau points ALONG the spoke. Each line still
passes through the centre; only its samples slide. A line misses the centre when the delays of the axes DIFFER. How I know: vector of
G(t - tau); the program itself shifts along the spoke; Speier and Trautwein (ISMRM 2006, 2379, opened) use a separate delay per physical
axis, after Peters et al. 2003.
Paste: «با گرادیان قوی‌تر، نمونه‌های هر خط شعاعی در راستای همان خط بیشتر جابه‌جا می‌شوند و مرکز فضای $k$ در زمان نادرستی ثبت می‌شود. اگر تأخیر محورهای $x$ و $y$ برابر نباشد، خط‌های مورب دیگر از مرکز هم نمی‌گذرند.»

**W3 (WRONG)** `_15-z-closing.qmd:152` (answer 11). Now: «افزایش نرخ در حالت عادی ممکن نیست، مگر آنکه برگشت بخش کمتری از بدن را در بر بگیرد.»
Problem: it contradicts @eq-ch15-nerveline. For ±30 left-right, 60 <= 100 (ts + 0.36) gives ts >= 0.24 ms, that is up to 250 T/m/s.
Below a swing of 36 mT/m the formula allows any rate. The true statement is stronger: even with no machine limit on the rate, the
shortest normal-mode train is 21.6 ms (peak 25.9 mT/m, 328 T/m/s), so 20 ms cannot be reached with a higher rate.
Paste: «افزایش نرخ به تنهایی کافی نیست: با شعاع ۲۰ سانتی‌متر و خوانش چپ به راست، حد عصب اجازه نمی‌دهد ۶۴ سطر این تصویر در کمتر از ۲۱٫۶ میلی‌ثانیه پیموده شود، حتی اگر دستگاه حد نرخ نداشته باشد.»

**W4 (WRONG)** `_15-f-nerve.qmd:71`. Now: «در آزمایشی با چنین سیم‌پیچی، از ۲۴ داوطلب فقط دو نفر در ۸۰ میلی‌تسلا بر متر و ۵۰۰ تسلا بر متر در ثانیه تحریک حس کردند»
Problem: the abstract says this of the **y (front-back) gradient only**, and that the x threshold was markedly lower. As printed it holds for
the coil as a whole. The omitted part is also the best lesson: in this head coil the order of the axes is the REVERSE of the weights just taught
(front-back is the best readout direction). Source: PubMed 26628078, opened.
Paste: «در آزمایشی با چنین سیم‌پیچی، از ۲۴ داوطلب فقط دو نفر با گرادیان **جلو به عقب** در ۸۰ میلی‌تسلا بر متر و ۵۰۰ تسلا بر متر در ثانیه تحریک حس کردند. آستانه گرادیان چپ به راست به وضوح پایین‌تر بود، یعنی برعکس ترتیب سیم‌پیچ‌های تمام‌بدن [@lee2016pns].»

## MISLEADING

**M1 (MISLEADING), the most important finding** `_15-f-nerve.qmd:14-20, 65`; `_15-i-field.qmd:50, 58`; `_15-z-closing.qmd:3, 208`.
Now: «در این فصل فرض می‌کنیم بیشترین مقدار آن در بدن مانند نقطه‌ای در ۲۰ سانتی‌متری مرکز است», and then the answer of the chapter, «کوتاه‌ترین خوانش مجاز ۲۳٫۵ میلی‌ثانیه است», without the assumption.
Problem: the radius decides the answer, and 20 cm is optimistic for a whole-body coil.
- The chapter's own source, MHRA 2026, section 2.3: along the bore the largest dB/dt is "typically … about 30 to 50 cm from isocentre".
- Measured whole-body coil (GE BRM, y axis; quoted in the full text of Lee 2016 from Zhang et al.): threshold swing = 20.9 mT/m + 59.5 T/m/s x ts.
  At 0.30 ms this is 38.8 mT/m, against 66 mT/m from the chapter's formula with w = 1 and r = 0.20. Its rate 59.5 T/m/s equals 20 T/s at **r = 0.34 m**.
- Lee 2016, introduction: whole-body coils of 50 mT/m and 200 T/m/s "are routinely operated below their maximum concurrent strength and slew rate because of PNS".
- `facts/hardware-software.md`: echo spacing about 600 to 800 us on a whole-body scanner (maker); the chapter has 374.

| r (m) | ±30 at 200, left-right | shortest train left-right (ms; peak; rate) | front-back (ms) |
|---|---|---|---|
| 0.20 | 0.91 | 23.5; 36; 200 | 25.6 |
| 0.25 | 1.14 | 25.6; 24; 200 | 29.9 |
| 0.30 | 1.36 | 29.1; 21.6; 150 | 33.9 |
| 0.34 | 1.53 | 31.5; 20; 128 | 36.5 |

So with 25 cm the chosen readout is already not allowed. The usability test survives: 25 Hz moves 0.79 pixel at 31.5 ms.
Ruling needed. **Option A (small):** keep 0.20 m and say what it means everywhere the answer is given. **Option B (better physics, new numbers in
e, f, h, i and closing):** use about 0.34 m. Text for A:
- f:14-20, replace the last sentence: «این فرض خوش‌بینانه است. راهنمای بریتانیا می‌گوید بیشترین $dB/dt$ در طول تونل معمولاً ۳۰ تا ۵۰ سانتی‌متر از مرکز فاصله دارد [@mhra2026mri]. مقدار و محل واقعی را سازنده اعلام می‌کند.»
- f, after line 65: «این پاسخ به شعاع فرضی بسیار حساس است. اگر به جای ۲۰، ۲۵ سانتی‌متر بگذاریم، نسبت برگشت $\pm30$ در راستای چپ به راست از ۹۱ به ۱۱۴ درصد می‌رسد و کوتاه‌ترین خوانش مجاز ۲۵٫۶ میلی‌ثانیه می‌شود. با ۳۰ سانتی‌متر، ۲۹٫۱ میلی‌ثانیه است. در بسیاری از دستگاه‌های تمام‌بدن، حد عصب پیش از حد دستگاه می‌رسد.»
- i:58, start: «**پاسخ:** اگر بیشترین $dB/dt$ در بدن برابر مقدار ۲۰ سانتی‌متری باشد، کوتاه‌ترین خوانش مجاز $23.5$ میلی‌ثانیه است، …»; the same condition in z:3.

**M2 (MISLEADING)** `_15-h-paths.qmd:11` (also the table, lines 28 to 30, and the published `clinical_spiral_time`). Now: «ولی خروجی آن ۳۴ درصد بالاتر از حد حالت عادی است، زیرا دو محور هم‌زمان کار می‌کنند.»
Problem: the program gives EACH axis 200 T/m/s and adds. In a spiral 200 is the length of the vector: when dGx/dt is at its peak, dGy/dt is zero.
The largest weighted sum at one instant is 1.0 x S x r, not 1.28 x S x r (checked on the integrated spiral: 133.0 for S = 133, while the sum of the
separate maxima is 170.3). MHRA says only that the outputs of the units are combined in quadrature. ISH1 (2023) of the standard speaks of one waveform realized by
"simultaneous activation of multiple gradient units". Combined at each instant, the excess at 200 is **5 %**, the allowed rate about 187 T/m/s and the spiral **18.0 ms**,
5.9 ms (not 2.6) shorter than the echo-planar train. The chapter's value is a cautious upper estimate. It weakens the case for the spiral without saying so.
At 18.0 ms the table reads: 50 Hz 19 %, 2 us 4 %. The full text of IEC is not open, so I cannot say which way a scanner computes; name the choice.
Paste (keeping the numbers): «اگر بیشترین خروجی دو محور را، محتاطانه، هم‌زمان فرض کنیم، خروجی مارپیچ ۳۴ درصد بالاتر از حد حالت عادی است. برای رعایت این برآورد، نرخ به ۱۳۳ تسلا بر متر در ثانیه می‌رسد و مدت مارپیچ ۲۱٫۳ میلی‌ثانیه است. در واقع دو محور در لحظه‌های متفاوت به بیشینه می‌رسند. اگر خروجی‌ها را در هر لحظه ترکیب کنیم، نرخ حدود ۱۸۷ مجاز است و مارپیچ ۱۸٫۰ میلی‌ثانیه طول می‌کشد.»

**M3 (MISLEADING)** `_15-c-spoil.qmd:35, 44`. Now: «از مغناطش طولی سیگنال تازه‌ای به اندازه $\sin170^\circ=0.17$ می‌سازد»; «بدون کراشر، سهم سیگنال تازه $0.17$ است … اندازه اکو $0.99$».
Problem: the program gives a voxel transverse magnetization 1 AND longitudinal magnetization 1 at once, which is impossible. After a 90 degree pulse the longitudinal part is nearly
zero: for white matter (T1 832 ms), 40 ms later it is 0.047 and the new signal 0.008. The 0.17 belongs to spins the first pulse did not tip, for instance at the slice edges, and that is why crushers are needed.
Paste (35): «اگر زاویه واقعی آن ۱۷۰ درجه باشد، مغناطش طولی را هم کمی می‌چرخاند و سیگنال تازه‌ای می‌سازد. این سیگنال حداکثر $\sin170^\circ=0.17$ مغناطش طولی است. در وسط برش، پس از پالس ۹۰ درجه مغناطش طولی کمی مانده است. ولی در لبه‌های برش، اسپین‌هایی هستند که پالس اول آن‌ها را به‌خوبی نچرخانده و مغناطش طولی بزرگی دارند.»
Paste (44): «محاسبه عددی با پالس ۱۷۰ درجه همین را نشان می‌دهد. برای مغناطش طولی کامل، سیگنال تازه بدون کراشر $0.17$ است و با ۴ دور در هر طرف به صفر می‌رسد. اکوی مغناطش عرضی $0.99$ می‌ماند.»

**M4 (MISLEADING)** `_15-g-delay.qmd:52`. Now: «سهم ۲ درصدی با ثابت زمانی ۱۰۰ میکروثانیه، ۲ میکروثانیه تأخیر می‌سازد.»
Problem: alpha x tau_e needs a flat part much LONGER than tau_e. In this train the flat part is 74 us and the ramp 150 us. I integrated the train of 40 lines: at the line centres
the shift is that of a delay of **1.15 us**. The stated condition (tau_e shorter than the ramp) is the wrong one.
Paste: «اگر سهم آن $\alpha$ و ثابت زمانی آن $\tau_e$ باشد و بخش ثابت پالس چند برابر $\tau_e$ طول بکشد، اثر آن مانند تأخیر $\alpha\tau_e$ است. سهم ۲ درصدی با ثابت زمانی ۱۰۰ میکروثانیه در پالس بلند ۲ میکروثانیه تأخیر می‌سازد. در برگشت‌های سریع این فصل، میدان گردابی فرصت کافی ندارد و اثر آن حدود ۱٫۱ میکروثانیه است.»

**M5 (MISLEADING)** `_15-e-zigzag.qmd:19-23`, `_15-f-nerve.qmd:65`, `_15-i-field.qmd:49, 58`. Now: «$64\,T_L=23.9$», «23.5».
Problem: lesson b teaches that ramps and flat parts are rounded to 10 us; lessons e to i drop it, although the question asks for REAL gradient pulses. On the raster: chosen line 0.15 + 0.08 + 0.15 = 0.38 ms (peak 29.2), train **24.3 ms**;
shortest allowed line 0.37 ms, train **23.7 ms**.
Paste, after @eq-ch15-line: «اینجا گام زمانی ۱۰ میکروثانیه‌ای را در نظر نگرفته‌ایم. با گرد کردن بخش ثابت به $0.08$، سطر $0.38$ و همه خوانش $24.3$ میلی‌ثانیه می‌شود، یعنی ۲ درصد بیشتر.»

**M6 (MISLEADING)** `_15-i-field.qmd:58`, `_15-z-closing.qmd:243`. The answer reads as if 23.5 ms were the end of the road. It holds for ALL 64 lines, one excitation, one receiver. The text names only receiver arrays, in the last section; partial Fourier (@sec-ch13-h-hermitian) is not mentioned, and
several excitations only in a self-test and an exercise. These are the usual ways, and 40 to 48 lines take 15 to 18 ms.
Paste, after the answer: «این حد برای خواندن هر ۶۴ سطر پس از یک برانگیزش است. در عمل سه راه دیگر هم هست: خواندن کمی بیش از نیمی از سطرها و محاسبه بقیه (فوریه جزئی، @sec-ch13)، تقسیم سطرها میان چند برانگیزش، و حذف بخشی از سطرها به کمک چند گیرنده (@sec-ch18). هر کدام بهایی دارد: نوفه بیشتر، حساسیت به حرکت یا بازسازی دشوارتر. حذف سطرها با چند گیرنده یا چند برانگیزش، جابه‌جایی را هم کم می‌کند؛ فوریه جزئی چنین نمی‌کند، زیرا زمان میان دو سطر تغییر نمی‌کند.»

**M7 (MISLEADING)** `chapters/15-gradients-spatial-encoding.qmd:3`. Now: «تصویری از همه سر، پس از فقط یک برانگیزش.» Problem: 64 lines of one plane are ONE SLICE; «همه سر» reads as the whole volume, and lesson i then speaks of far slices.
Paste: «تصویری از یک برش کامل سر، پس از فقط یک برانگیزش.» In `_15-i-field.qmd:60`, «همه تصویر» → «تصویر هر برش».

**M8 (MISLEADING)** `_15-e-zigzag.qmd:37`. Now: «این پالس کوتاه … در زمان برگشت جا می‌شود. آن را پهن‌تر هم می‌توان ساخت.»
Problem: with ramp sampling, data are also recorded during the reversal, and lesson b said that Gy must be zero while recording. The shortest blip touches only the last 0.5 step of kx (2.2 turns/m), so it is harmless; a wider blip bends the ends of the lines.
Paste: «در کوتاه‌ترین شکل ۰٫۰۴۶ میلی‌ثانیه طول می‌کشد و در زمان برگشت جا می‌شود. در این مدت $k_x$ فقط نیم گام از دو سر سطر فاصله می‌گیرد، پس ثبت داده تقریباً آسیبی نمی‌بیند. بلیپ پهن‌تر دو سر سطر را کج می‌کند؛ آنگاه یا نمونه‌های دو سر کنار گذاشته می‌شوند یا بازسازی مکان واقعی آن‌ها را به کار می‌برد.»

## UNCLEAR

**U1** `_15-i-field.qmd:15`. Caption: «نقطه، لبه سر را نشان می‌دهد.» The dot is at 10 cm; the head of this chapter has a radius of 8.5 cm (error there 0.77 mm). Paste: «نقطه، فاصله ۱۰ سانتی‌متری را نشان می‌دهد.»

**U2** `_15-g-delay.qmd:15` and the plan («no opened source gives a number»). There is one: Speier and Trautwein, ISMRM 2006, abstract 2379 (Siemens, five types of system): delay = A t_os + B, A 0.39 to 0.48, B **1.60 to 3.59 us**, t_os the oversampled dwell time; differences between axes smaller than t_os. So 2 us is a realistic size.
Paste after the ledger is changed: «تأخیر اندازه‌گیری‌شده در چند دستگاه بالینی، پس از کم کردن سهم گام نمونه‌برداری، میان ۱٫۶ و ۳٫۶ میکروثانیه بود.» (needs a new reference: https://cds.ismrm.org/protected/06MProceedings/PDFfiles/02379.pdf)

**U3** `_15-f-nerve.qmd:30-34`. Say that the limit applies to the largest value in space, and that the weights too may be measured. MHRA: manufacturers may use direct determination "preferentially", so limits differ between machines and software versions. Now: «سازنده می‌تواند به جای این رابطه از آزمایش روی داوطلبان استفاده کند.»
Paste: «سازنده می‌تواند آستانه و وزن‌ها را به جای این رابطه با آزمایش روی داوطلبان تعیین کند. به همین دلیل حد واقعی در دستگاه‌ها و حتی نسخه‌های مختلف نرم‌افزار یکسان نیست.»

**U4** `_15-d-bandwidth.qmd:46, 50`. «ثبت بی‌درنگ پس از برانگیزش آغاز شود» is stricter than needed. A FIXED dead time (prephasing) multiplies the signal by a constant and leaves the optimum at T = T2*. What matters is that the centre moves later by T/2.
Paste (46): «@eq-ch15-best فرض می‌کند که مرکز سطر در وسط ثبت باشد و ثبت پس از فاصله ثابتی از برانگیزش آغاز شود. این فاصله ثابت همه مقدارها را به یک نسبت کم می‌کند و بهترین مدت را تغییر نمی‌دهد.» The key idea (line 50) needs the same change.

**U5** `_15-i-field.qmd:31`. «برنامه آن را محاسبه و برش را جابه‌جا می‌کند»: can be read as moving the slice along z. Paste: «برنامه آن را محاسبه می‌کند و تصویر هر برش را در راستای فاز به همان اندازه برمی‌گرداند.» Zhou 1998 also reports loss of intensity and, very far from the centre, a ghost; a shift does not repair these. (Here the loss is negligible: 3 Hz across 5 mm at 10 cm.)

## WISH

1. **Lost against the plan's inventory.** (a) Order of the lines (linear, centric, keyhole): the plan says "h (one paragraph)"; it is not there, nor in ch 13. (b) MAGNUS and the strongest whole-body gradient: the plan says "box in f"; missing. Paste for the box: «یک دستگاه ویژه سر با ۳۰۰ میلی‌تسلا بر متر و ۷۵۰ تسلا بر متر در ثانیه مجوز فروش در آمریکا دارد [@fda2024k241242]. در دستگاه‌های تمام‌بدن، گرادیان معمولاً ۴۰ تا ۸۰ میلی‌تسلا بر متر است و قوی‌ترین آن‌ها به ۲۰۰ می‌رسد [@siemens2024cimax].»
2. `_15-c-spoil.qmd:27`: one sentence for ch 16: with several 180 degree pulses, equal crushers everywhere can let unwanted (stimulated) echoes back in phase; their areas are varied. From memory.
3. `_15-h-paths.qmd:39`: the spiral reads the centre of k space first, so it can have a very short echo time; the echo-planar centre comes about 12 ms after the start of the train. This is its main advantage and it is missing.
4. `_15-i-field.qmd:39`: MHRA adds that, unless measured, one should assume the level is above 85 dB(A). Useful for the imaging technologist.
5. `companion/ch15`: `b_timing` prints "echo 65 us late"; the chapter's «زودتر» is right. Add a test for 4 x 3.2 ms (W1) and for the spiral combined at each instant (M2).

## Checked and found right (own route)

- Pulses, by bisection on the area under the three limits: 0.259, 0.669, 2.33, 0.643, 1.27, 0.781, 2.83, 0.551, 0.411, 0.299 ms; critical areas; the proof (it is complete, negative parts only lose area). Hadi's rectangle: 22.4 mT/m, 75 %, 107.
- Bench timing: 0.13, 0.239, 6.11, 9.86, 9.47, 2.69 ms, 10.2 turns/m, 65 us early.
- Spoiler table and bound; T2 remainders; signs of the crusher pair; rewinder. Bandwidth table, 217 Hz, 88 %, 99.7 %; T = T2*.
- Line 0.374 / 23.9, 0.366 / 23.5, 0.524, 0.599 ms; dwell 3.50 us at the plateau (the right place for Nyquist); noise factor 1.14 = rms / mean of G; 0.60 and 10.4 pixels; 42 Hz per pixel.
- Nerve: the formula, 0.8 and 1.0, weights 1.0 / 0.8 / 0.7, quadrature and the definition of ts agree with MHRA 2026, A2.1.5. For a reversal at constant rate ts is the whole reversal, from + to -. All four ratios, lines 72 and 48, 25.6 ms (for r = 0.20). A blip over the whole reversal changes 0.9091 to 0.9093: rightly ignored.
- Ghost: sign, half field, sin and cos, 4 pi gamma-bar G tau, 32.1 rad/m, 73 ns (printed 70). I also delayed the REAL ramp-sampled waveform: slope 32.10, formula good to about 1 % inside the head, so using the plateau gradient is justified.
- Four paths, own simulation: 50 Hz 2.3 / 22.0 / 3.0 / 20.4 %; 2 us 0.1 / 56.1 / 1.6 / 3.4 % (radial printed 2). Spokes 101, turns 32, lengths, 17.4 and 21.3 ms at their rates, t^(2/3), 1.15, 1.03, 17 %. Density compensation is described correctly.
- Nonlinearity 1.25 and 10 mm, 4 %; concomitant term with the FULL field length: 29.7 Hz, 0.71 pixel, 7.4 Hz, 1780 Hz; factor 1/(2 B0) is right for a transverse gradient and z along B0. Sound 1338 Hz; rms 20.5; 59 %; noise 2.6.
- Moments: signs, 0.213 turns, 11.7, the 1, -2, 1 set. Exercises 1 to 10.
- Citations opened (abstracts): Brodsky, Addy, Nejad, Zhou, Glover, Price, Ramos-Llorden: the chapter does not go beyond them, apart from W4 and U5. MHRA: 80, 85 and 99 dB(A) right.
- Dropped old statements in the plan's table «Corrected»: the nerve unit error, the spiral far from the centre, 3.5 ppm and "highest gradient" were really wrong. But "threshold 38 T/s, 150 T/m/s is allowed" rests on r = 0.20 (M1).
- Neighbours: ch 13 (33 ms, 15 pixels, plateau only) agrees. Chapters 16 to 19, 29, 31 and 45 send the reader here for the nerve limit, paths, moments and the design of pulses: present. Ch 29 and 31 must not reuse 20 cm as a property of a coil. Fat suppression must be taught in ch 16.

## Could not check

- The text of IEC 60601-2-33: open are only MHRA's account, the preview of edition 4 and ISH1. Not settled: whether "gradient output" is the full field vector or one component; the volume where its maximum is taken (a figure in the standard); whether axes are combined at each instant (M2).
- Zhang et al. (the BRM coil) was read only as quoted by Lee 2016. The coil is an older one; I found no open thresholds for a present whole-body product.
- Whether the machines on sale use the rule or measured thresholds: MHRA says the second is allowed and may be preferred; no list exists in what I opened.
- Zhou, Brodsky, Addy, Glover, Price, Nejad, Ramos-Llorden: abstracts only. The rewritten chapters 14, 16 to 19, 29 to 31, 42, 44, 45 do not exist yet; I searched the first drafts for references to this chapter and did not read them whole.
- Figures were looked at on contact sheets and in their source, not measured on every page.
