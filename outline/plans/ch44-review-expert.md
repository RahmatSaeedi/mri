# Chapter 44: review by the subject expert

Counts: **WRONG 4, MISLEADING 7, UNCLEAR 5, WISH 3.** Own programs: `_render/review-ch44-expert/r1.py` to `r7.py`, `api.py` (nothing imported from the companion).

Verdict: the method is right. My reconstruction from the definition of chapters 4 and 13 agrees with the FFT to 3e-15, and signs, shifts, half pixel and mirrored axes are correct. The answer 1.5 stands. The faults are in what is said ABOUT the answer (its uncertainty), in one demonstration that does not show what it says (two tubes), and in two weighting rules stated without their limits.

## WRONG

**X1 (WRONG)** `_44-j-answer.qmd:32, 34, 36`; `_44-z-closing.qmd:3`; `recon.py`, `k_answer`; plan. Now: «$1.509\pm0.006$».
Problem: the error is (noise of a pixel) x sqrt(1/46 + 1.5²/107), which takes the pixels as independent. That holds for the 64 lines. With density weights it does not: the weight grows with |k|, so the noise is weak at low k, and a mean over a region is much quieter than independent pixels would give. Lesson d warns of exactly this trap (there in the other direction).
How I know: weight of every sample in the ratio, summed exactly, and 150 noisy files:

| File | Companion | Exact sum | 150 files |
|---|---|---|---|
| 64 lines | 0.008 | 0.0083 | 0.0077 |
| 101 spokes | 0.006 | **0.0034** | 0.0034 |

The difference between the files: 1.509 - 1.496 = 0.013 against sqrt(0.0083² + 0.0034²) = 0.009, that is 1.4 standard deviations (1.6 after subtracting the noise-free difference of -0.0015). So it is compatible with noise; the conclusion survives. But 1.509 is 2.6 standard deviations from 1.5, and only 1.5 from its own noise-free value 1.504: the bias must stand beside the answer (X5).
Corrected: in the table and the summary «$1.509\pm0.003$». Paragraph:
«دو نسبت $0.013$ تفاوت دارند. نوفه به تنهایی تفاوتی با انحراف معیار $0.009$ می‌سازد. تفاوت مشاهده‌شده حدود $1.5$ برابر آن است، پس نمی‌توان گفت دو فایل با هم ناسازگارند. در فایل دوم خطای نسبت را نمی‌توان از نوفه یک پیکسل و تعداد پیکسل‌ها حساب کرد، چون نوفه پیکسل‌ها مستقل نیست. وزن‌ها نوفه نزدیک مرکز فضای $k$ را ضعیف می‌کنند و میانگین یک ناحیه بیشتر به همان بخش بستگی دارد. برای همین، خطا را از پخش نسبت در بازسازی‌های تکراری با نوفه‌های تازه به دست آوردیم.»
The companion must then really do so (or sum the weights exactly) and a test must hold it.

**X2 (WRONG)** `_44-d-zeros.qmd:14, 16`, figure `ch44-pair` (label «۱۲۸ سطر»), `d_zeros`. Now: «با ۱۲۸ سطر واقعی، پیکسل یک میلی‌متر است و دو قله جدا دیده می‌شوند.»
Problem: the two tubes lie beside each other in x (centres at x = ±1.25 mm, y = -30 mm). By @tbl-ch44-fov x is the READOUT; the lines encode y. More lines cannot separate them. The program doubled k_max in both directions; the text names only the lines. It teaches the reader to pay double time for nothing.
How I know (value at the middle / at the tube centre):

| Data | Middle | Tube centre | Two peaks? |
|---|---|---|---|
| file 1 | 3.60 | 3.25 | no |
| 128 lines, k_x to 250 | 4.90 | 4.36 | **no** |
| 64 lines, k_x to 500 | 1.66 | 4.88 | yes |
| both to 500 (the printed curve) | 2.34 | 6.49 | yes |

Corrected, keeping the figure: «دو لوله در راستای خوانش کنار هم‌اند. پس برای جدا دیدن آن‌ها باید $k_{\max}$ در راستای $x$ بزرگ‌تر شود. سطرهای بیشتر، که فقط $k_{\max}$ راستای $y$ را بزرگ می‌کنند، آن‌ها را جدا نمی‌کنند. اگر داده واقعی در هر دو راستا تا ۵۰۰ دور بر متر برسد، پیکسل یک میلی‌متر است و دو قله جدا دیده می‌شوند.» Label: «$k_{\max}=500$»; the other label «$k_{\max}=250$ با افزودن صفر» (both directions). Better still: plot the third row. It needs no extra excitation, only a readout of twice the area, and is a stronger lesson. «با ۶۴ سطر، در وسط دو لوله بیشینه است» becomes «با داده فایل نخست، …».

**X3 (WRONG)** `_44-f-density.qmd:51`. Now: «برای مسیر مارپیچی، سطح هر نمونه برابر است با فاصله آن از نمونه بعدی ضرب در فاصله دو دور کنار هم.»
Problem: true only where the path runs along the circle. Near the centre a spiral runs outward, and the full distance to the next sample is much too large. The program does not use this rule either: it uses the part along the circle, r Δφ.
How I know: the rule taken literally on the chapter's own spiral gives a difference of 63 % and water 1.86; with r Δφ I get the printed 4.8 % and 1.505. In this spiral all weights are then equal.
Corrected: «برای مسیر مارپیچی، سطح هر نمونه تقریباً برابر است با $\lvert k\rvert\,\Delta\varphi$ ضرب در فاصله دو دور کنار هم؛ $\Delta\varphi$ تغییر زاویه تا نمونه بعدی است. کل فاصله تا نمونه بعدی را نباید به کار برد، چون مسیر نزدیک مرکز بیشتر رو به بیرون می‌رود.»

**X4 (WRONG as a promise of the book)** `chapters/13/_13-h-hermitian.qmd:40` says of partial Fourier «بازسازی آن در @sec-ch44 است». `_44-k-volume.qmd:25` sends the reader back to 13 and 18; 18 only counts its noise. Homodyne was taught in the first draft (lines 231-239) and is now nowhere; the plan's inventory calls it "13, 18". A circle of references.
Fix here (it is a method on the regular grid; it needs one derivation, not a lesson), after lesson d or in k:
«**اگر فقط بخشی از سطرها خوانده شده باشد.** برای مثال ۴۰ سطر از ۶۴ سطر را داریم. سه گام لازم است. ۱. از سطرهای متقارن وسط، تصویری تار بسازید و فاز آن، $\hat\phi$، را نگه دارید. ۲. سطرهایی را که قرینه آن‌ها خوانده نشده است در ۲ ضرب کنید؛ سطرهای متقارن وسط ضریب ۱ دارند و جای سطرهای نخوانده صفر می‌ماند. تبدیل وارون بگیرید. ۳. هر پیکسل را در $e^{-i\hat\phi}$ ضرب کنید و بخش حقیقی را نگه دارید. این روش **هموداین** ([homodyne]{.ltr}) نام دارد و فقط وقتی درست است که فاز جسم با مکان به‌آرامی تغییر کند.»
The old text gave «مرکز ×1، ناحیه متقارن دوبار‑اکتسابی ×2»: that is wrong (the symmetric rows get 1, the unpaired rows 2); do not copy it. One test of mine (phase rising to 90 degrees at the edge, 40 of 64 rows): difference in magnitude from the full picture 7.5 % with zeros, 5.4 % with homodyne; a smooth transition instead of a step gave 8.5 %, so the writer should calculate a case before printing a number. Alternative: chapter 46 takes it, and then 13 must be changed.

## MISLEADING

**X5** `_44-j-answer.qmd:42` and the answer. The bias is stated («1.505 و 1.504»), which is honest, but not as part of the uncertainty. It depends on the region chosen (no noise):

| Radius of the region in the tube (mm) | 4 | 6 | 8 (used) | 10 | 11 |
|---|---|---|---|---|---|
| lines | 1.506 | 1.497 | 1.505 | 1.499 | 1.508 |
| spokes | 1.512 | 1.500 | 1.504 | 1.501 | 1.509 |

So the systematic part is up to about 0.01, larger than the noise of file 2. Add after the sentence on Gibbs: «با تغییر شعاع ناحیه از ۴ تا ۱۱ میلی‌متر، نسبت بدون نوفه میان $1.497$ و $1.512$ تغییر می‌کند. پس خطای انتخاب ناحیه حدود $0.01$ است و با تکرار اندازه‌گیری کم نمی‌شود. پاسخ را $1.50$ می‌نویسیم، نه $1.509$.»

**X6 The centre weight** `_44-f-density.qmd:37`; `_44-z-closing.qmd:13, 115-128`. The derivation is right: Euler-Maclaurin gives pi h²/6 for all spokes together, for ANY number of spokes that samples each ring well. But it is the first term of a series in h, valid when the object is small against 1/h (here 100 mm against 256 mm). It is not a general rule. Best centre share for this phantom, 202 spokes, ends included:

| 1/h (mm) | 512 | 256 | 160 | 128 | 112 |
|---|---|---|---|---|---|
| best share / (pi h²) | 0.169 | 0.174 | 0.190 | 0.211 | 0.242 |
| difference with 1/6 (%) | 0.7 | 0.8 | 2.7 | 7.9 | 18 |
| difference with 1/4 (%) | 1.1 | 3.2 | 6.4 | 7.2 | 9.3 |

Without the doubled sampling of the receiver (1/h = 128 mm) 1/6 is no better than 1/4. Joseph 1998 (abstract) says the same: a suitable filter must be derived, and interpolation is needed up to the Nyquist limit. It also requires a sample exactly at k = 0: with samples at half steps and |k| alone I get 3.7 %.
Add after the table: «این مقدار تقریبی است و به دو شرط بستگی دارد: یک نمونه درست در $k=0$ باشد و $1/h$ از قطر جسم بسیار بزرگ‌تر باشد. در فایل دوم $1/h=256$ و قطر جسم ۱۰۰ میلی‌متر است. اگر گیرنده دو برابر نمونه نمی‌گرفت و $1/h$ برابر ۱۲۸ میلی‌متر بود، اختلاف با $\pi h^2/6$ حدود ۸ درصد می‌شد و بهتر از $\pi h^2/4$ نبود.» In the summary table the condition becomes «خط‌ها با فاصله یکسان، $1/h$ بسیار بزرگ‌تر از جسم». The derivation, step 3, adds: «جمله‌های بعدی کنار گذاشته شده‌اند؛ آن‌ها وقتی کوچک‌اند که $h$ در برابر وارون اندازه جسم کوچک باشد.»

**X7** `_44-h-spokes.qmd:60, 64`; `_44-z-closing.qmd:84` (answer 2). "At equal time the noise is slightly higher" is true of one PIXEL. For the quantity the chapter asks about, a mean over a region, the opposite holds: at equal time the ratio has 0.0043 with spokes and 0.0083 with lines. Add in h after line 60: «این مقایسه برای یک پیکسل است. نوفه تصویر شعاعی در بسامدهای پایین فضایی ضعیف‌تر است، پس میانگین یک ناحیه بزرگ در آن دقیق‌تر است.» Answer 2: «نوفه هر پیکسل آن کمی بیشتر … است، ولی میانگین ناحیه‌های بزرگ در آن دقیق‌تر است. پس پاسخ به پرسش بستگی دارد.»

**X8** `_44-f-density.qmd:55`. Now: «اگر حاصل در نمونه‌ای بیشتر از ۱ بود، وزن آن را بر حاصل تقسیم کنید». Pipe and Menon's step divides ALWAYS, also below 1; so does the program. Corrected: «وزن هر نمونه را بر مقداری که در جای همان نمونه خوانده‌اید تقسیم کنید و کار را تکرار کنید تا این مقدارها به ۱ نزدیک شوند».

**X9** `_44-g-kernel.qmd:3`; `_44-k-volume.qmd:37, 60`. «۱۱ ساعت طول می‌کشد», «عملی نیست». The count 4.0e14 is right, but 11 h follows only from the ASSUMED 1e10 per second (A-883). In lesson g the assumption is not named. A graphics processor does 1e12 or more such operations per second (from memory): minutes per channel. Only the ratio 115,000 is independent of the machine. In g: «با رایانه‌ای که $10^{10}$ ضرب در ثانیه انجام دهد، … ۱۱ ساعت». Key idea in k: «جمع مستقیم برای حجم شعاعی حدود صدهزار برابر گریدینگ ضرب لازم دارد؛ برای همین گریدینگ به کار می‌رود.»

**X10** `_44-h-spokes.qmd:20`, derivation 4. «خط‌ها روی دایره بیرونی … $2N_s$ نمونه دارند». In file 2 a spoke runs from -64h to +63h, so the outermost ring has 101 samples, all on one half. The effect is an imaginary part of up to 0.029 in the noise-free picture (zero when both ends are present), and the difference from the reference falls from 0.96 % to 0.78 % with both ends. One sentence: «در فایل دوم آخرین دایره فقط در یک سر هر خط نمونه دارد، چون تعداد نمونه‌ها زوج است. اثر آن بخش موهومی کوچکی در تصویر است و در این برآورد مهم نیست.» The weight itself is right: at the end of the range the ring should count half.

**X11** `_44-g-kernel.qmd:79`, @tbl-ch44-error. Column 5 is the relative root mean square over the WHOLE 64 x 64 frame against the direct sum with the same weights; the caption does not say so, and @tbl-ch44-weights uses another region («درون فانتوم», in fact a circle of 55 mm radius, while the phantom has 50). All eight values are confirmed with my own gridding. For W = 4, alpha = 2: 0.024 % frame, 0.014 % inside, largest pixel 0.062 % of water. Line 81 compares the rms error with the noise: correct. Add: «ستون پنجم ریشه میانگین مجذور اختلاف در همه قاب، نسبت به جمع مستقیم با همان وزن‌هاست؛ بزرگ‌ترین خطای یک پیکسل برای $W=4$ و $\alpha=2$ برابر $0.06$ درصد آب است.» In the caption of the weights table: «درون دایره‌ای به شعاع ۵۵ میلی‌متر».

## UNCLEAR

**X12 The raw files cannot be used by a reader.** They exist only in memory (`noisy_files()`); no file is written. The book does not give: positions and signals of all tubes (only the big one), the noise per sample (1.82e-3 of s(0) per part), the seed, the order of the array (first index k_y), the first sample of a spoke (-64 h, h = 3.906 per metre), the angles (n 180/101, from the x axis). Write both files with k_x, k_y, data and a short text file, and add a table to «داده‌ها و منشأ عددها» with the content of A-880 plus these lines.

**X13** `_44-k-volume.qmd:51`, `refs.bib` `bart2026`. The table prints 1.0.01, July 2026; the citation is the record of 1.0.00 (Zenodo, 17 Feb 2026). 1.0.01 is a tag of 4 July 2026 at Codeberg; the newest RELEASE there and at Zenodo is 1.0.00. Change the reference to the tag page, or print «[1.0.00]{.ltr}، فوریه ۲۰۲۶ (برچسب [1.0.01]{.ltr} در ژوئیه)».

**X14** `_44-k-volume.qmd:56`. «اختلاف FINUFFT با جمع مستقیم $1.5\times10^{-10}$ بود»: confirmed, but the requested tolerance (1e-9) decides it; say so: «با خطای درخواستی $10^{-9}$». Its default is larger (from memory 1e-6). SigPy confirmed: 0.0726 % and 0.0235 %, after a free scale factor; the text should say that the scale was adjusted.

**X15** `_44-e-direct.qmd:16-21`, `_44-c-place.qmd:55`. Both correct, but «اندازه نادرست در یک راستا» has a second cause that the reader has just met: a wrong k step in the file or program. Add it to the cell.

**X16** `_44-f-density.qmd:57`. "Rings with 1/6 slightly better than iteration" holds for this file (1.0 against 1.2 %) and comes from the doubled sampling (X6). Add «در این فایل».

## WISH

**X17** Zero filling (lesson d): correct, and nothing is promised that belongs to 45 or 46. One more sentence would help lesson j: correlation raises OR lowers the error of a mean, depending on which spatial frequencies carry the noise.
**X18** Golden angle: 101 spokes, 3.07 % and 1.49 % confirmed with 111.246 degrees; chapter 13 has 111.25. The number is not repeated in this chapter; repeat it, since the old program used 137.5.
**X19** Spokes: condition N_s >= pi k_max D is right and is the same rule as pi N/2 with N = D/pixel; 78.5 rounded to 79. Write «$78.5$، پس ۷۹ خط», because a rounded integer does not stand behind «=» (also 377 and 126).

## Recalculated and confirmed
Lesson a: 0.487, 0.12, 11.8 mm, quarter deleted 1.018/0.987/1.006/0.990. b: all four-number examples, odd case. c: 121.9, 105, frames. d: windows (1.21/1.66/1.82/2.00/2.30; 8.9/0.5/0.2/0.6/0.02 %; 1/0.67/0.63/0.61/0.55), 0.64, 1/64. e: 58, 10, -20, 38 degrees; 1.04/0.88/0.72 and 1.48/0.89/0.18; 303; 1.02. f: 34, 3.2, 1.0 %; spiral 4.8 %. g: 0.936, 13.1, 0.950; beta; the error table; edge/centre 0.606. h: the whole table, 1.155, 1.025. i: 3.28, 2.18, 35 %; 52/3.8/0.9 and 52/17.5/24.6 %. j: 1.505, 1.504, 0.040, 0.029, 46, 107. k: 6.17, 3.08 GB, 48 MB, 78,800, 35 million, 11 h, 0.34 s, 0.72 and 0.18 GB. All examples and exercises 1 to 8.

## Sources opened
Abstracts through Europe PMC: Beatty 2005 (1.125 to 1.375 as said), Joseph 1998, Scheffler 1998, Pipe 1999 (see X8), Rasche 1999, O'Sullivan 1985; Barnett 2018 (arXiv; a paraphrase of the abstract): they support the text. Package records: finufft 2.6.0 (2 Dec 2026), sigpy 0.1.27 (11 Jan 2025), torchkbnufft 1.5.2 (4 Dec 2024), mrpro 0.261214 (15 Dec 2026): table correct. Gadgetron is not named in the chapter; nothing to correct.

## What later chapters need from the handover

| Chapter | Needs | Now |
|---|---|---|
| 45 | both raw files with k; noise per sample; pictures' water, rim and empty values as "no artifact" baseline; the test "half a sample along every spoke" (rim 0.94, 12 %) | missing |
| 46 | matrix A (`sampling`, `gridding`), weights, 25-spoke case: 10.6 % from the reference, 24.6 % data mismatch, 17.5 % after the round trip; homodyne if X4 goes there | functions exist, numbers not published |
| 47 | the same 25-spoke case as the baseline to beat; reference picture | missing |
| 48 | operation counts (3.4e9, 4.0e14), 6.17 / 3.08 GB, 48 MB, 0.72 GB, W and alpha, the assumed 1e10 | missing |
| 49 | noise after a window (0.61 and 0.38 for Hann), correlation 0.64 after zero filling, coloured noise of radial data | missing |

Publish these by name; also `bench_ratio_*_noisy` with the corrected errors of X1. `radial_noise_factor` needs the note "per pixel, not for a mean over a region".

## Finished chapters
- 13, `_13-h-hermitian.qmd:40`: change the reference only if homodyne goes to 46 (X4).
- 15, `_15-h-paths.qmd:47`: 1.15 agrees; add «برای هر پیکسل» (X7).
- 3, 4, 18, 19, 36: nothing must change for this chapter. (4 promises adjustable windows: kept.)

## Not checked
Full texts of the six papers and Fessler 2003 (not opened); the iterated weights (1.51 and 1.2 %, 2.3 % for the spiral), the round kernel (0.45 %), «۱۶ درصد» without division, the 7e-6 and 5e-6 of the operator tests, the best-beta search, the 40 noise files and the 0.046/0.047 comparison: read in the program, not repeated. MPRAGE matrix and 64 channels taken from the handovers of 16 and 34. Pages 32 to 48 of the print were not looked at (the text was read in the source). Speeds of graphics processors are from memory.
