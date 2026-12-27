# Chapter 4: review of the subject expert

**Counts:** WRONG 5, MISLEADING 8, UNCLEAR 2, WISH 5.

All printed numbers were recalculated with `_render/review-ch04-expert/check.py` and `extra.py` (own code, nothing imported from
the chapter). No printed number is wrong. The faults are in what some results are said to mean.

## WRONG

**W1 (WRONG)** `_04-j-alias.qmd`, warning box «ترتیب دو گام مهم است».
Now: «همین فیلتر پس از کنار گذاشتن عددها کمکی نمی‌کند. … فیلتر پایین‌گذر آن را مانند سیگنال آب عبور می‌دهد.»
Problem: "this same filter" is a list of 81 numbers. Its cut-off is one tenth of the rate, so at 1000 values a second it cuts at
100 Hz, not at 500 Hz. It then removes the line at 180 Hz, and the water line at −120 Hz with it.
How I know: direct sum of the 81 numbers at 1000/s gives 0.998 at 80 Hz, 0.50 at 100 Hz, 0.0016 at 120 Hz and 0.000004 at 180 Hz.
The chapter's test does not see this: it builds another filter, `lowpass(400, 81, 1000.0)`. The sentence also seems to contradict
the bullet above it (a line where there is no signal can be removed).
Corrected, ready to paste:
«پس از کنار گذاشتن عددها، خط دوم در ۱۸۰ هرتز نشسته است، یعنی درون همان بازه‌ای که می‌خواهیم نگه داریم. فیلتری که بازه $\pm500$ هرتز را عبور دهد، این خط را هم مانند سیگنال آب عبور می‌دهد. همان ۸۱ عدد نیز دیگر همان فیلتر نیست: با ۱۰۰۰ عدد در ثانیه، مرز آن از ۵۰۰ به ۱۰۰ هرتز می‌رسد و خط آب را هم حذف می‌کند.»

**W2 (WRONG)** `_04-e-record.qmd`, «نشانه‌ای درباره خط دوم»; repeated in the summary («پهنای ۶ هرتزی خط نشان داد …»).
Now: «سیگنال هر ماده‌ای در این لوله، در همین میدان نایکنواخت پدید می‌آید و باید دست‌کم به همین تندی واپاشی کند. … پس خط دوم از مغناطش درون لوله نیست.»
Problem: $T_2^*=7.46$ ms comes from the spread of the field over the WHOLE sample (Ch 12: it "also depends on the size of the
volume"). A small drop in one place sees a small part of that spread and can give a much narrower line. The conclusion is right, the
reason is not. A sound reason is available: the distance between the lines. The nearest of all candidates is 200 Hz from the water,
which is 94 ppm at 2.129 MHz; proton shifts cover roughly 15 ppm (32 Hz), and the field of this magnet varies by about 20 ppm (43 Hz).
How I know: Ch 12, equation of the sum over isochromats; candidates −1820 … 2180 and −1570 … 2180 against −120.
Corrected, ready to paste:
«خط دوم در تمام ثبت بدون افت محسوس نوسان کرده است. سیگنالی که از همه لوله بیاید، در این میدان نایکنواخت چنین دوام نمی‌آورد. ولی قطره‌ای کوچک در یک گوشه لوله، تغییر میدان کمتری می‌بیند و خط باریک‌تری دارد. پس پهنا به تنهایی کافی نیست و فاصله را هم می‌سنجیم. خط دوم در دو فایل ۳۰۰ و ۲۰۰ هرتز از خط آب دور است، یعنی دست‌کم ۹۴ قسمت در میلیون. بسامد پروتون در ترکیب‌های گوناگون فقط حدود ۱۵ قسمت در میلیون تفاوت می‌کند و میدان این آهنربا در نمونه حدود ۲۰ قسمت در میلیون. **این دو نشانه با هم می‌گویند خط دوم از مغناطش درون لوله نیست.**»
Then add, so that the reader does not object that the place of the line may be false: «در @sec-ch04-j-alias می‌بینیم که جای درست خط شاید جای دیگری باشد؛ آن جاها هم به خط آب نزدیک‌تر نیستند.»
Summary: «پهنای ۶ هرتزی خط و فاصله زیاد آن از خط آب نشان داد که سرچشمه آن در لوله نیست.»

**W3 (WRONG)** `_04-e-record.qmd`, after @fig-ch04-record. Now: «فاز آغازین دیگر، مرز را اندکی جابه‌جا می‌کند.»
Problem: the shift is not small. With $T=1/\delta f$ and opposite starting phases the magnitude shows ONE peak. With a phase difference of
270° a record of only $0.5/\delta f$ shows two peaks, but at ±1.33 δf instead of ±0.5 δf. Of 72 starting phases, 43 % give two peaks near
the right places at $T=1/\delta f$, 75 % at 1.4 and all of them at 1.5. This also explains an apparent contradiction with
`_04-f-ringing`, where two points at a distance $1/(2k_{\max})$ are one patch: the same condition, another phase.
Corrected, ready to paste:
«این شکل برای دو سیگنالی است که در آغاز هم‌فازند. با فاز آغازین دیگر، ثبتی به طول $1/\delta f$ شاید فقط یک برآمدگی نشان دهد، یا دو برآمدگی در جای نادرست. اگر فازها را نمی‌دانید، حدود $1.5/\delta f$ ثبت کنید: در این طول، دو خط با هر فاز آغازینی جدا دیده می‌شوند.»
In the main idea keep «دست‌کم حدود وارون فاصله آن‌ها».

**W4 (WRONG)** `_04-g-sampling.qmd`, «بنابراین نرخ باید از دو برابر بزرگ‌ترین قدر مطلق بسامد سیگنال بیشتر باشد.»
Problem: the theorem gives a sufficient condition, and this sentence turns it into a necessary one. Self-test 3 of the same lesson
(−200 to 700 Hz at 1000/s, not 1400/s), @exm-ch04-bandpass and the summary table («کافی، نه همیشه لازم») contradict it.
Corrected, ready to paste:
«بنابراین نرخی بیش از دو برابر بزرگ‌ترین قدر مطلق بسامد سیگنال **کافی** است. همیشه لازم نیست: اگر بدانیم طیف در کدام بازه است، نرخ کمتری هم شاید بس باشد (@exm-ch04-bandpass). برای آب و موادی که همه در فاصله ۳۰۰ هرتزی بسامد مرجع‌اند، نرخی بیش از ۶۰۰ نمونه در ثانیه کافی است. خود دو برابر کافی نیست: نوسان …»

**W5 (WRONG)** `_04-k-functional.qmd`, Hilbert space. Now: «… و حد هر دنباله همگرایی در خود آن است».
Problem: a convergent sequence has its limit in the space by definition, so this condition excludes nothing. Completeness is about
Cauchy sequences. «کامل» is also used two lines earlier for the set of harmonics, in another sense.
Corrected, ready to paste:
«فضایی که ضرب داخلی دارد و هر دنباله‌ای از عضوهایش که جمله‌های آن بی‌اندازه به هم نزدیک می‌شوند، حدی در خود فضا دارد، **فضای هیلبرت** نامیده می‌شود. این شرط درباره خود فضاست و با کامل بودن فهرست هماهنگ‌ها یکی نیست.»

## MISLEADING

**M1** `_04-k-functional.qmd`, «نوفه سفید». Now: «اگر داده را پیش از تبدیل در پنجره ضرب کنید، این دیگر درست نیست و نوفه پیکسل‌های همسایه به هم وابسته می‌شود».
Problem: «این» points to "uniform noise in the image", and that stays true. After a window every pixel still has the same variance; it is
smaller, and neighbours are correlated. Ch 6 and Ch 44 need exactly this distinction.
How I know: 20 000 trials, $N=256$, Hann: variance 0.375 in every pixel (0.368 to 0.382); correlation 0.667 with the next pixel and 0.167
with the second.
Corrected: «اگر داده را پیش از تبدیل در پنجره ضرب کنید، واریانس نوفه در همه پیکسل‌ها هنوز یکسان است، ولی کمتر می‌شود؛ برای پنجره هَن به ۰٫۳۷۵ مقدار پیشین می‌رسد. در عوض نوفه پیکسل‌های همسایه دیگر مستقل نیست: ضریب همبستگی دو پیکسل کنار هم ۰٫۶۷ است (@sec-ch06).»

**M2** `_04-h-dft.qmd`, «تعداد ضرب‌ها»: «یعنی ۸۲۰۰ بار کمتر ضرب.»
Problem: the factor 8192 is the product of two savings. Rows first and then columns, still by the plain definition, needs $2\times256^3=3.4\times10^7$
products: 128 times fewer. The FFT itself gives the other factor, 64. The text credits everything to the FFT.
Corrected: «یعنی ۸۲۰۰ بار کمتر ضرب. این صرفه‌جویی دو بخش دارد: جدا کردن سطرها و ستون‌ها، حتی با تعریف مستقیم، تعداد ضرب‌ها را به $2\times256^3=3.4\times10^7$ می‌رساند، یعنی ۱۲۸ بار کمتر. تبدیل سریع آن را ۶۴ بار دیگر کم می‌کند.»

**M3** `_04-j-alias.qmd`, «فیلتر پیش از کنار گذاشتن». Now: "everything outside ±500 Hz must be removed", then a filter whose edge ends at 600 Hz.
Problem: what lies between 500 and 600 Hz passes in part (34 % at 520 Hz, 14 % at 550 Hz) and folds into −500 to −400 Hz. So the clean band
is ±400 Hz, not ±500 Hz. The reader needs this when choosing a rate, and Ch 36 builds on it.
Corrected, after «… کمتر از یک صدهزارم.»: «آنچه میان ۵۰۰ و ۶۰۰ هرتز است تا اندازه‌ای می‌گذرد و پس از کنار گذاشتن عددها میان $-500$ و $-400$ هرتز دیده می‌شود. پس بازه قابل اعتماد $\pm400$ هرتز است، نه $\pm500$. خط آب در این بازه است.»

**M4** `_04-e-record.qmd`, «هیچ محاسبه‌ای این دو را به‌روشنی از یک بردار جدا نمی‌کند».
Problem: true only when the frequencies are unknown. If the 7.2 Hz are known, readings that span less than one turn separate water and fat;
that is the principle of the Dixon methods, and the example here IS water and fat.
Corrected: «اگر بسامدها را از پیش ندانیم، نوفه اجازه نمی‌دهد این دو را به‌روشنی از یک بردار جدا کنیم.» And after the bold rule: «اگر هر دو بسامد از پیش معلوم باشند، فقط دو دامنه مجهول است و زمان کمتری هم کافی است؛ روش‌های جدا کردن آب و چربی از همین استفاده می‌کنند.»

**M5** `04-fourier-sampling.qmd`, opening, and `_04-j-alias.qmd`. Is the experiment believable? The signs, the sizes and the harmonic are.
Two things an engineer will not accept: (a) 0.2 s at 5000/s is 1000 numbers, about 8 kB, so nobody discards data «برای کوچک شدن فایل»;
(b) the receiver delivers all 5000 values, so the first idea is to draw THEIR spectrum, where the line stands at 2180 Hz. The text never says so.
Corrected (a): «آزمایش هزاران بار تکرار خواهد شد. او برای کوچک شدن فایل‌ها، از هر پنج عدد …»
Corrected (b), after «تنها عضو مشترک **۲۱۸۰ هرتز** است.»: «هادی عددهای کنارگذاشته را دیگر ندارد. در آزمایش بعدی همه ۵۰۰۰ عدد در ثانیه را نگه می‌دارد و طیف آن‌ها را رسم می‌کند: خط در ۲۱۸۰ هرتز است.»

**M6** `_04-j-alias.qmd`, «سرچشمه». The reference is calculated from the Larmor frequency: $2128.874-0.120$.
Problem: this is backwards. The reference is a setting of the receiver and is known exactly; the Larmor frequency is what is measured. The
magnet drifts about 2.6 kHz per °C (`story.md`), so a Larmor frequency "from 50 mT" is not known to 9 Hz, and the agreement of 9 Hz would be worthless.
Corrected: «بسامد مرجع را هادی خودش در گیرنده تنظیم کرده است و آن را دقیق می‌داند: $2128.754$ کیلوهرتز. در محور ما بسامد مثبت یعنی پایین‌تر از بسامد مرجع. پس بسامد نوسان مزاحم چنین است: $2128.754-2.180=2126.574\ \mathrm{kHz}$.» (Check: water at $2128.754+0.120=2128.874$ kHz.) In the data table add a row for the reference, «تنظیم گیرنده؛ فرض آموزشی».

**M7** `_04-c-rules.qmd`, «پس سیگنالی که هم در زمان بسیار کوتاه و هم در بسامد بسیار باریک باشد، وجود ندارد.»
Problem: the scaling rule compares one shape with itself. It cannot exclude that ANOTHER shape is short and narrow; only the bound does.
Corrected: «پس با فشردن یک سیگنال نمی‌توان طیف آن را باریک کرد. آیا شکل دیگری هست که هم در زمان بسیار کوتاه و هم در بسامد بسیار باریک باشد؟ نه؛ کران حاصل‌ضرب دو پهنا در @sec-ch04-derivations ثابت می‌شود.»

**M8** `_04-f-ringing.qmd`, the citation of Smith for "far side lobes of Hann fall faster than those of Hamming".
The statement is true, but the page in `refs.bib` gives only Hann (−31.5 dB, 18 dB per octave). The −6 dB per octave of Hamming stands on another
page of the same book, `https://ccrma.stanford.edu/~jos/sasp/Hamming_Window.html` (opened 2026-12-24; it gives −41 dB for the worst side lobe,
against the calculated −42.7 dB). Add that address to the note of the reference. Text: no change.

## UNCLEAR

**U1** `_04-j-alias.qmd`, step 3 of the filter. The filter spans 16 ms, and half of it (8 ms) is longer than $T_2^*$ of the water. If one keeps only
the outputs for which all 81 inputs exist, as many programs do, the first output comes 8 ms late and the height of the water line falls
from 7.6 to 2.7 ms. The program avoids this by putting zeros before the start; the text does not say so, and a reader who repeats it gets another figure.
Add: «پیش از آغاز سیگنال ۴۰ صفر می‌گذاریم. اگر به جای این کار ۴۰ عدد نخست را دور بریزیم، ۸ میلی‌ثانیه از سیگنال آب از دست می‌رود و ارتفاع خط آن به حدود یک‌سوم می‌رسد.»

**U2** `_04-d-convolution.qmd`, caption of @fig-ch04-blur: «دو نوار باریک برای همین در تصویر به هم می‌پیوندند». The figure shows two humps with
a valley (0.200 between maxima of 0.262). Corrected: «دو نوار باریک برای همین در تصویر کم‌رنگ می‌شوند و مرز میانشان محو می‌شود».

## WISH (the first two are needed by other chapters)

**H1** Ch 12 says twice that it takes "exponential decay ↔ Lorentzian line" from this chapter (`_12-d-t2star`, data section). Ch 4 has only the
sentence «خط لورنتسی دارد (@sec-ch02)», for the one-sided decay. The two-sided pair is missing. Checked numerically: half width 21.3 Hz, $t=5$ ms gives
0.5121 by both routes. Add to `_04-b-transform` or the derivations:
«**افت نمایی و خط لورنتسی.** برای $s(t)=e^{-a\lvert t\rvert}$ با $a>0$، دو نیمه زمان را جدا انتگرال بگیرید:

$$
S(f)=\frac1{a+i2\pi f}+\frac1{a-i2\pi f}=\frac{2a}{a^2+(2\pi f)^2}
$$

با $a=2\pi\Delta f_{1/2}$ این تابع $\frac1\pi\,\frac{\Delta f_{1/2}}{\Delta f_{1/2}^2+f^2}$ است: خطی لورنتسی با سطح ۱ و نیم‌پهنای $\Delta f_{1/2}$. پس اگر بسامدهای نمونه چنین توزیعی داشته باشند، سیگنال با $e^{-2\pi\Delta f_{1/2}t}$ افت می‌کند.»

**H2** The transform in two dimensions is used (256 × 256 pixels, exercise 14, the orange) but never defined; the old chapter had it with vectors.
Ch 13, 18 and 44 need it. Add to `_04-i-space`:
«در تصویر دوبعدی، هر داده دو شماره $k_x$ و $k_y$ دارد: $S(k_x,k_y)=\iint\rho(x,y)\,e^{-i2\pi(k_xx+k_yy)}\,dx\,dy$. نما حاصل‌ضرب دو نماست. پس می‌توان اول در راستای $x$ و سپس در راستای $y$ تبدیل گرفت و همه قاعده‌های این درس در هر راستا جداگانه برقرار است.»

**H3** `_04-h-dft`: `fftshift` is explained only for the output. MRI data have $k=0$ in the MIDDLE of the array; without a shift of the INPUT
the sign of every second pixel is reversed (checked with $N=8$). The old chapter called this one of the most frequent errors of reconstruction. Add:
«اگر داده با $k=0$ در وسط آرایه ذخیره شده باشد، پیش از تبدیل هم باید دو نیمه را جابه‌جا کرد (`ifftshift`). وگرنه علامت پیکسل‌ها یکی در میان وارونه می‌شود.»

**H4** `_04-j-alias`, "if the filter were not there, −2820 Hz would also be possible". −2820 is only 13 % beyond the edge, where a real filter still lets a
part through. Add: «فیلتر واقعی لبه تیز ندارد و $-2820$ هرتز نزدیک لبه آن است؛ اندازه‌گیری منبع تغذیه این نامزد را هم کنار می‌گذارد.» (It would need $101.503$ kHz.)

**H5** `_04-e-record` and the data table: 3.4 ppm belongs to 37 °C; the cited paper gives −0.0109 ppm per °C. At 20 °C the shift is 3.6 ppm,
that is 7.6 Hz instead of 7.2 Hz. Enough: in the table «3.4 (در ۳۷ درجه؛ در ۲۰ درجه حدود 3.6)».

## Checked and found right

- **Signs:** kernel; line at $-\Delta f$; a real cosine at 2126.574 kHz multiplied by $2e^{+i\omega_{\text{ref}}t}$ gives ONE line at +2180 Hz (1.000 against 0.002 at −2180 Hz);
  agreement with Ch 2, 11 and 12. 2180 Hz is the only solution within ±2500 Hz; the next are −2820 and 7180 Hz. Harmonic 21: 2126.565 kHz, 9 Hz away.
- **Series and transform:** $c_n$ of the square wave, triangle, decay rule with its condition, value at a jump, both directions of the transform, all five rules, Hermitian symmetry.
- **Convolution:** proof, conditions, blur table, 0.94 / 0.64 / 0 / 0.21. Circular convolution.
- **Widths:** 1.207/T for the magnitude; 42.7 Hz real part, 73.9 Hz magnitude (73 to 74 Hz in the plotted data); 26°, 138 ms, 44 ms, 1.8 %.
- **Gibbs:** 1.0895, 0.951, 1.033; position $1/(2k_{\max})$. Window table by integrating the windows themselves: 1.21, 1.82, 2.00, 2.30; −13.3, −42.7, −31.5, −58.1 dB; 8.95, 0.20, 0.64, 0.02 %.
- **Sampling, DFT:** folding, strict inequality, Shannon series (0.999734), numbers 36, 176, 186, leakage 0.638, zero filling, field of view and pixel.
- **Filter of 81 values:** 0.62 % below 400 Hz, 0.63 % above 600 Hz, 6e-7 at 2180 Hz, noise 0.436; mean of five 0.109.
- **Conditions table, Parseval and completeness of the harmonics, delta, Gauss, width bound, comb, Poisson, FFT count, band-pass condition.**
- **Examples, self-tests and all 14 exercises** with their answers. Example 1 really shows two lines (valley 54 % of the peaks).
- **The table «corrected» of the plan:** every row that I recalculated holds; the row on 8192 needs M2.
- **Sources:** Shannon 1949 (Theorem 1, "common knowledge in the communication art") and Hernando 2014 (3.4 ppm) say what the text says; Smith: see M8.
- **Later chapters:** 6 needs M1; 13, 18 and 44 need H2; 36 needs M3; 44 needs H3; 14, 45 and 46 find what they use. The Kaiser formula is on the carry list.

## Not checked

The printed pages were seen only as contact sheets, not one by one. The behaviour of a real 50 mT receiver (dead time, true filter edge) and of a real supply
was judged from general knowledge, not from a source; so was the range of proton shifts in W2.
