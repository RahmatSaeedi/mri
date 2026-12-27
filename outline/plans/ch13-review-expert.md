# Chapter 13: review by the subject expert (2026-12-24)

**Counts:** WRONG 2, MISLEADING 5, UNCLEAR 6, WISH 6. Own programs: `_render/review-ch13-expert/check1.py`, `check2.py`
(nothing imported from the companion). Line numbers are those of the files in `chapters/13/`.

The derivation, the signs and nearly all printed numbers are right. The faults are in what some numbers are said to mean.

## WRONG

**W1 (WRONG)** `_13-h-hermitian.qmd:40`. Now: «داده کمتر، نوفه بیشتر دارد: نسبت سیگنال به نوفه تقریباً $\sqrt{40/64}=0.79$ مقدار پیشین می‌شود.»
Problem: a calculated line is a copy, noise included, of a measured line. The 24 missing lines therefore do not simply drop out: 24 measured lines count twice. For N lines with M missing, the noise variance of the real image rises from N to (N−2M)+4M = N+2M.
How I know: that formula gives 1/√(1+48/64) = 0.756; a Monte Carlo run (20 000 noise records) gives 0.756. The two rules agree only at exactly one half (33 lines: 0.713 against 0.718), which is why √(fraction) looks right.
Same rule: 36 lines 0.730, 48 lines 0.816. This is for filling by symmetry as the lesson describes it, with the phase known. `companion/ch13/kspace.py` (`h_hermitian`, last line) prints the same wrong figure.
Corrected: «داده کمتر، نوفه بیشتر دارد. ۲۴ سطر محاسبه‌شده اندازه‌گیری تازه نیستند و نوفه سطرهای قرینه خود را تکرار می‌کنند. نسبت سیگنال به نوفه در این مثال به $1/\sqrt{1+2\times24/64}=0.76$ مقدار پیشین می‌رسد.»

**W2 (WRONG)** `_13-j-coverage.qmd:23`, `:75`; `_13-z-closing.qmd:5`. Now: «با گرادیان‌های رومیزی، پیمودن راه لازم دست‌کم ۵۳ میلی‌ثانیه می‌برد».
Problem: 53 ms is not a lower bound. It is the time of the full **square** at √2 times the speed. The same lesson (line 71) says that a spiral has a path 21 % shorter, and line 23 says that symmetry halves the time.
How I know: path length = area × FOV: square 32 000 /m, disc 25 133 /m. At √2 × 425.8 /m per ms: 53.1 and 41.7 ms; half the disc 20.9 ms. The conclusion survives (21 ms is still three times 7 ms), but «دست‌کم ۵۳» does not.
Corrected, line 23: «آیا مسیر هوشمندانه‌تری هست؟ اگر هر دو گرادیان همیشه با تمام توان روشن باشند، سرعت $\sqrt2$ برابر و زمان ۵۳ میلی‌ثانیه می‌شود. اگر گوشه‌های مربع را هم نخوانیم، زمان به ۴۲ میلی‌ثانیه می‌رسد، و با تقارن هرمیتی در بهترین حالت به ۲۱ میلی‌ثانیه. این عددها زمان چرخش‌ها را ندارند و باز سه برابر $T_2^{*}$ یا بیشترند.»
Corrected, line 75: «**با این گرادیان‌ها و بدون پالس ۱۸۰ درجه، یک برانگیزش کافی نیست.** پیمودن همه $64\times64$ نقطه، حتی با تمام توان هر دو گرادیان، ۵۳ میلی‌ثانیه می‌برد، در حالی که سیگنال حدود ۷ میلی‌ثانیه دوام دارد.»
Corrected, closing line 5: «راه همه نقطه‌ها، بسته به مسیر، ۵۳ تا ۱۱۷ میلی‌ثانیه طول می‌کشد و سیگنال ۷ میلی‌ثانیه دوام دارد.»

## MISLEADING

**M1 (MISLEADING)** `_13-j-coverage.qmd:3` and the whole argument of lesson j; also `_13-i-bandwidth.qmd:46`, `_13-z-closing.qmd:167`. Now: «پس از هر برانگیزش، سیگنال جعبه حدود ۷ میلی‌ثانیه دوام دارد.»
Problem: the 7.1 ms comes from the spread of frequencies over the **whole box**. For an image the spread **inside one pixel** decides. A field error that varies smoothly from pixel to pixel does not destroy the data; it displaces and distorts (this is what lesson i says about the same 21 Hz). The chapter uses one spread both as decay and as displacement and never says which is assumed. The deciding fact of the chapter hangs on this.
How I know: `check2.py`, single excitation, 117 ms, two 8 mm tubes. Same spread inside every pixel (T2* 7.12 ms): peak 2 % of the ideal. A smooth error of ±21.3 Hz at the tubes and T2 150 ms: the sum without gradients falls to 1/e in 8.9 ms, yet the peak is 58 % and the tubes are only displaced by about 5 mm.
The assumption can be defended here, because without slice selection each pixel adds up the whole tube. It must be said. Chapter 12 already says that T2* depends on the voxel.
Corrected, add after line 3: «این ۷ میلی‌ثانیه از پهنای بسامد در همه جعبه حساب شده است. برای تصویر، پهنای بسامد **درون هر پیکسل** مهم است. چون برش انتخاب نکرده‌ایم، هر پیکسل سیگنال همه طول لوله را جمع می‌کند؛ فرض می‌کنیم میدان در طول لوله همین اندازه تغییر می‌کند. اگر خطای میدان فقط از پیکسلی به پیکسل دیگر تغییر می‌کرد، سیگنال هر پیکسل بیشتر دوام داشت و تصویر به جای تار شدن، جابه‌جا و کج می‌شد.»
Row 4 of table `tbl-ch13-data`: «محاسبه از دو ردیف پیش؛ فرض: همین پهنا درون هر پیکسل نیز هست».

**M2 (MISLEADING)** `_13-c-equation.qmd:47`, table `:53`; derivation 3. Now: «اندازه آن در فاصله $r$ از مرکز حدود $Gr$ است.»
Problem: for the $x$ and $y$ gradients, the only ones used here, the field that comes with them grows only along $\mathbf B_0$: $B_x=G_xz$, $B_y=G_yz$. At 5 cm along $x$ or $y$ in the middle plane it is zero. The reader will take $r$ as the distance in the image. Derivation 3 has it right (a point with $x=0$, field $Gz$); the lesson lost it.
Bench Halbach magnet: the formula does **not** change for $G_x$ and $G_y$. Curl-free holds for every coil shape, with $z$ along $\mathbf B_0$, that is **across** the bore. Here it is the length of the tubes, so the 14 Hz is a spread inside each pixel. What changes is the gradient along $\mathbf B_0$: a cylindrical coil around $\mathbf B_0$ gives $G_z\rho/2$, a coil whose cylinder is across $\mathbf B_0$ can give the full $G_z$ times the distance in one direction, so four times the frequency error. Not needed here; Ch 29 needs it. (Derived by me from curl = 0 and divergence = 0.)
Corrected line 47: «طبق @eq-ch07-concomitant، سیم‌پیچ گرادیان $x$ یا $y$ میدانی عمود بر $\mathbf B_0$ نیز می‌سازد. اندازه آن $G\lvert z\rvert$ است، که $z$ فاصله از صفحه میانی **در راستای $\mathbf B_0$** است. در دستگاه رومیزی این راستا بر محور تونل عمود است و در جعبه ما همان طول لوله‌هاست. این میدان عمود بر میدان اصلی است، پس طول بردار میدان را فقط اندکی زیاد می‌کند:» Put $z$ for $r$ in the equation and in the table head, and «فاصله در راستای $\mathbf B_0$ نصف است» in line 60.
Numbers: 106.4, 143.7 and 14.3 Hz, 0.046 turn: right. The prephasing pulse (5.87 mT/m, 1 ms) adds 0.037 turn, and $G_y$ up to as much again; still small.

**M3 (MISLEADING)** `_13-j-coverage.qmd:73-81`. The bold answer «یک برانگیزش کافی نیست» is unconditional, and its condition (no 180° pulses) comes eight lines later as an afterthought.
Problem: trains are not a special case at this field; they are the normal way. The very paper cited for the bench gradients [@oreilly2021invivo] reports echo trains of 3 to 40 (opened: PMC7689769; brain T2-weighted: 40), at 20 kHz. With T2 = 150 ms, 16 echoes at 8 ms (my example) keep 43 % at the end.
Corrected: the conditional bold sentence of W2, and lines 81: «این پاسخ به یک قید وابسته است: فقط از گرادیان استفاده کرده‌ایم. $T_2$ آب جعبه ۱۵۰ میلی‌ثانیه است، نه ۷. زنجیره‌ای از پالس‌های ۱۸۰ درجه افت ناشی از ناهمگنی را بارها جبران می‌کند و هر اکو می‌تواند سطر دیگری بدهد. دستگاه‌های ۵۰ میلی‌تسلایی ساخته‌شده نیز همین کار را می‌کنند، برای نمونه با ۳ تا ۴۰ اکو در هر برانگیزش [@oreilly2021invivo]. این راه در @sec-ch16 می‌آید.»
The summary (`_13-z-closing.qmd:5`) needs «و بدون پالس ۱۸۰ درجه» too.

**M4 (MISLEADING)** `_13-d-journey.qmd:30-34` and the summary row «اثر پالس ۱۸۰ درجه».
Now: «پالس ۱۸۰ درجه فاز همه نقطه‌ها را قرینه می‌کند … $\mathbf k\to-\mathbf k$», condition «پالس کامل».
Problem: true for a pulse about $x'$ and a real starting magnetization. A pulse along an axis at angle θ gives $m\to\overline m\,e^{i2\theta}$: the gradient phase is mirrored for every θ, but there is a constant phase 2θ, and the starting phase of the object is mirrored as well. Ch 12 uses a pulse along $y'$ (factor −1), so a careful reader finds a sign conflict: φ→−φ here, φ→180°−φ there.
Corrected, add after the equation: «این نتیجه به راستای $\mathbf B_1$ در پالس بستگی ندارد. راستای پالس فقط فازی ثابت می‌افزاید که برای همه نقطه‌ها یکسان است: با پالسی در راستای $x'$ صفر و در راستای $y'$، مانند @sec-ch12، ۱۸۰ درجه. اگر $\rho$ از پیش فازی داشته باشد، آن فاز نیز قرینه می‌شود.»

**M5 (MISLEADING)** `_13-f-second.qmd:46`, `_13-map` (main file, line 26) and `_13-i-bandwidth.qmd:5`.
Now: three ways to save time are weighed (less data, symmetry, faster reading), with $T_R=1$ s as if given.
Problem: $T_{\text{scan}}=N_yT_R$ has two factors and the chapter never touches the second. The reader has just learned small flip angles and the Ernst angle in Ch 12 and will ask. The 64 s is a choice, not a limit: with $T_R=100$ ms the same 64 lines take 6.4 s.
Corrected, after line 46: «این ۱ ثانیه یک انتخاب است، نه یک حد. با $T_R$ کوتاه‌تر و زاویه چرخش کوچک‌تر (@sec-ch12) همین سطرها زودتر خوانده می‌شوند، ولی سیگنال هر سطر کمتر می‌شود و کنتراست تغییر می‌کند. این راه در @sec-ch16 می‌آید. در این فصل $T_R$ را ثابت می‌گیریم و فقط تعداد سطرها و مسیر را تغییر می‌دهیم.»

## UNCLEAR

**U1** `_13-j-coverage.qmd:31`. Now: «در راستای $k_y$، فاصله دو نمونه پیاپی دیگر چند ده میکروثانیه نیست و ۰٫۵۲ میلی‌ثانیه است.» It never was tens of microseconds along $k_y$: before, it was one $T_R$, at the same time after excitation. In this readout neighbours along $k_x$ are 3.5 µs apart (0.224 ms / 64).
Corrected: «در راستای $k_x$، دو نمونه پیاپی فقط ۳٫۵ میکروثانیه فاصله دارند، ولی در راستای $k_y$ این فاصله ۰٫۵۲ میلی‌ثانیه است. فاز ناشی از خطای بسامد در این فاصله ۱۵۰ برابر بیشتر می‌شود.»

**U2** `_13-j-coverage.qmd:21`. «همه راه ۱۱۷ میلی‌ثانیه است» holds only if no data are taken on the ramps (with ramp sampling I get 96.5 ms). The condition appears first in example 3.
Corrected: «اگر داده فقط در بخش ثابت گرادیان گرفته شود، با نرخ تغییر ۳۰ تسلا بر متر در ثانیه هر چرخش ۰٫۶۷ میلی‌ثانیه و همه راه ۱۱۷ میلی‌ثانیه است.»

**U3** `_13-e-readout.qmd:50`. «پس طیف سیگنال همان توزیع جسم در راستای $x$ است.» With the book's signs, a point at $+x$ gives $e^{-i2\pi ft}$, whose line stands at $-f$ under the kernel $e^{-i\omega t}$. `story.md` asks this chapter for one sentence.
Corrected, add: «در این فصل بسامد هر نقطه را نسبت به مرجع می‌نویسیم: بسامد بالاتر، مثبت. چون سیگنال چنین نقطه‌ای $e^{-i2\pi ft}$ است، تصویر را با هسته $e^{+i2\pi kx}$ می‌سازیم. اگر همین داده را با هسته $e^{-i\omega t}$ به طیف ببریم، خط آن در $-f$ می‌افتد و تصویر قرینه می‌شود.»

**U4** `_13-e-readout.qmd:26-32`. The bandwidth here is the **whole** width (−10 to +10 kHz). Some scanners and papers give the half width with ±. A reader who copies a protocol is wrong by a factor of 2 (from memory; common knowledge in the field).
Corrected, add: «این عدد همه پهناست، از $-10$ تا $+10$ کیلوهرتز. بعضی سازندگان نصف آن را می‌نویسند: $\pm10$ کیلوهرتز. عدد هرتز بر پیکسل این ابهام را ندارد.»

**U5** `_13-e-readout.qmd:46`. «باید نیمی از سطح خوانش را … داشته باشد» is exact only for ideal rectangles. The rising ramp of the readout also moves $k$: 3.67 mT/m at 30 T/m/s takes 0.12 ms and adds 0.22 mT·ms/m, 4 % of 5.87, or 1.2 samples of shift.
Corrected, add: «سطح بخش بالارونده گرادیان خوانش، پیش از نخستین نمونه، نیز باید در گرادیان پیش‌فاز جبران شود؛ در اینجا حدود ۰٫۲۲ میلی‌تسلا بر متر در میلی‌ثانیه.»
Same point in `diagrams/ch13-grid.tex`: the drawn prephasing area is 7.6 units and the readout area up to the dashed echo line 8.4. Draw the first pulse to −12.8 instead of −12.

**U6** `_13-h-hermitian.qmd:34`. «خطای تصویر به ۵۲ درصد رسید»: of what? It is the root mean square of the difference of the **magnitude** images over the root mean square of the true image, for a phase quadratic in radius. I get 51.9 %; the complex difference is 67 %.
Corrected: «خطای اندازه تصویر (جذر میانگین مربعات، نسبت به تصویر درست) به ۵۲ درصد رسید.»

## WISH

**H1** Knowledge that is missing. Ch 6 (`_06-z-closing.qmd:249`) sends the reader here for "SNR in the signal equation"; this chapter gives only the dependence on bandwidth. The pixel is absent, and lesson g cuts the lines without saying what is gained. One sentence at `_13-i-bandwidth.qmd:16`: «به‌طور کلی، سیگنال هر پیکسل با حجم آن و نوفه با وارون جذر زمان کل دریافت متناسب است: $\mathrm{SNR}\propto\Delta x\,\Delta y\,\ell\,\sqrt{N_yT_{\text{read}}}$، که $\ell$ ضخامت جسم در راستای $z$ است. پس نصف کردن پیکسل در یک راستا، با زمان دریافت ثابت، نسبت سیگنال به نوفه را نصف می‌کند.»

**H2** `_13-c-equation.qmd:28`, who introduced k-space. Naming only Twieg is one-sided. Ljunggren published the same picture in the same year (J. Magn. Reson. 54:338–343, 1983, doi 10.1016/0022-2364(83)90060-4: record confirmed), and Likes has a US patent (4 307 343, issued 1981; secondary source). Corrected: «این بیان را یونگرن و تویگ در سال ۱۹۸۳ جداگانه منتشر کردند [@ljunggren1983; @twieg1983ktrajectory].» A new reference must be added through `tools/add_ref.py`; check the spelling of the name.

**H3** `_13-j-coverage.qmd:7`. Every second line is read backwards; it must be reversed before the transform, and a small delay between the two directions gives a ghost shifted by half the field of view. Ch 45 needs the hook. Add: «پیش از بازسازی باید ترتیب نمونه‌های سطرهای برگشت را وارونه کرد. کوچک‌ترین ناهماهنگی زمانی میان رفت و برگشت، سایه‌ای با جابه‌جایی نصف میدان دید می‌سازد (@sec-ch45).»

**H4** `_13-j-coverage.qmd:27`. The clinical example is realistic: 0.52 ms between lines and 33 ms for 64 lines are ordinary for a head at 3.5 mm (from memory). But «یک برانگیزش کافی است» rests on 49 % of the signal at the end and on nerve stimulation, which was not checked. Suggested: «پس یک برانگیزش کافی است؛ در پایان خوانش هنوز حدود نیمی از سیگنال مانده است».

**H5** `_13-d-journey.qmd:3`. «هر برانگیزش شما را به مبدأ برمی‌گرداند» is true for freshly tipped magnetization. If $T_R$ is not much longer than $T_2$, older transverse magnetization keeps its own $k$; Ch 16 will need this. Here 1 s against 150 ms is safe. Half a sentence is enough: «(اگر از برانگیزش پیشین مغناطش عرضی نمانده باشد)».

**H6** Length. What could go: example 2 up to «گام شما» (repeats self-test 1 of lesson b and equation 13.e); exercise 2 (the same formula as example 1); row 1 of the assumptions table can stay as one clause. What is missing is short: M1, M5, H1.

## Checked and found right

- **Signs.** Faraday with reciprocity gives Re[iω₀(βx−iβy) m e^{−iω₀t}]; the receiver 2e^{+iω₀t} leaves C·m. Agrees with Ch 2 and 11 (clockwise, e^{−iω₀t}, demodulation with e^{+i}), Ch 4 (kernel), Ch 7 (reciprocity, curl), Ch 12 ($k$ and the 180° pulse, apart from M4). δx = +Δf/(γ̄G), and fat moves to the other side: right.
- **Neglected term:** 21.3 kHz of 2.129 MHz = 1.00 %; clinical 0.38 %; relaxation about 1000 times smaller with T2*; Δf/f₀ 1e-5; 1/(ω₀T2) 5e-7. The factor f/f₀ is right.
- **Lessons b, d, e:** 852 Hz; 0.294, 0.587, 1.174 ms; 426 and 1916 /m per ms; 69 %; Δk 7.81; −250 to +242; 3.67 mT/m; 64 %; 5.87; 312.5 Hz. The sample on zero stands at 1.6 ms after the first.
- **Lesson f:** −2 and +2; tube factor 0.976; step 0.184 mT/m; 64 s with 5 T1 (99.3 % recovery); 0.2 s of receiving.
- **Lesson g:** transform of the phantom checked against a direct sum over 2.25 million points. 97.4 % energy (95.1 % without the point k = 0); table 13.5 to all digits (1.56/1.69, 1.86/1.37, 2.09/1.19); 0.73 and 0.30. The limit placed on "centre = contrast" is fair and well said.
- **Lesson h:** all four complex numbers; zero error with real ρ; which phases do harm.
- **Lesson i:** the whole table; 434 Hz, 1.7 pixels; 7 Hz; 0.07 pixel.
- **Lesson j:** 75.2 ms, 10.6 T2*, 0.67 ms, 117.2 ms; table 13.8; 33.2 ms; 25 Hz gives 0.84 pixel, fat 14.5; 101 lines; 111.25°; spiral 21.5 % shorter.
- **Examples and exercises 1 to 12:** all results, including 25.9 mT/m, 0.518 and 0.599 ms, +0.17 turn, 11 lines and 6 excitations, about 9 pixels (width at half maximum of the magnitude: 9.2), 38 %. The test in exercise 12 does separate the two causes.
- **Figures** (from the source): turns, stripes, area, path, band, readout, coverage and times agree with the text; only `ch13-grid` is off (U5).
- **O'Reilly 2021** (opened): 30 T/m/s measured; 0.59, 0.95, 1.02 mT/m/A; 10 A used. "Close to a built system" is fair, though its axis along the bore reaches only about 6 mT/m at 10 A. Its magnet has 2400 ppm over 20 cm; 10 ppm in our box is a teaching assumption, as the data table says.
- **Dropped from the old text:** the corrections listed in the plan are right. Flow (exercise 5), projection and slice (derivation 4) and radial spacing (derivation 5) are kept. Density compensation, gridding, partial Fourier algorithms and the spiral formula go to 15 and 44 as planned. Ch 14 to 18, 29, 44 and 45 find $k$, slew rate, $C(\mathbf r)$, the displacement formula and the line spacing here; gaps are H1, H3 and the note on $G_z$ in M2.

## Could not check

- **Twieg 1983:** PubMed and the publisher's mirror gave no text; seen only as a search summary (imaging methods described as sampling the object in the spatial-frequency domain). That supports the sentence only loosely.
- **Winkelmann 2007:** only a search summary of the abstract (111.246°, "arbitrary number of profiles"). It supports the claim; the full paper was not opened.
- **Ljunggren 1983:** bibliographic record only. **Likes:** secondary source only.
- Nerve stimulation in the clinical example was not calculated. U4 and the "ordinary" values of H4 are from memory.
- I looked at 4 of the 44 page images; the figures were otherwise checked from their source. The companion's tests were read, not run.
