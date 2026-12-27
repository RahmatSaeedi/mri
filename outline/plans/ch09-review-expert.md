# Chapter 9: subject expert review (2026-12-24)

**Counts: WRONG 1, MISLEADING 4, UNCLEAR 5, WISH 5.** The signs, formulas and printed numbers are right (list below). Files are in
`chapters/09/` and are named by their letter. My programs: `_render/review-ch09-expert/check.py`, `check2.py`, `check3.py`; nothing
is imported from the companion.

## Findings

**W1 (WRONG)** `_09-f-density.qmd:61` (also `:54` and the caption `:59`).
Now: «پس هیچ آزمایشی که اسپین‌ها را جداجدا اندازه بگیرد، این دو مخلوط را از هم جدا نمی‌کند. … دو مخلوط در همه پیش‌بینی‌های مکانیک کوانتومی یکسان‌اند.»
Problem: the mixtures are defined by exact shares («سه‌چهارم اسپین‌ها»), after a jar with exactly 500 and 500. Then the count of results does
separate them. Measure z on every spin of 1000: mixture A gives exactly 750 plus results every time; mixture B gives 750 with a random
scatter of about 14. The claim holds for one spin taken at random, for every mean, and for groups in which each spin is drawn
independently (thermal equilibrium, so Ch 11 is right).
How I know: binomial scatter √(1000·¾·¼) = 13.7; simulation of 4000 groups gives 0 and 13.9. The state of N spins with fixed shares is
not the product ρ⊗ρ⊗….
Corrected:
- `:54` «مخلوط الف: حالت هر اسپین، جدا از بقیه، با احتمال سه‌چهارم $\lvert{\uparrow}\rangle$ و با احتمال یک‌چهارم $\lvert{\downarrow}\rangle$ است. مخلوط ب: هر اسپین جهتی با زاویه ۶۰ درجه نسبت به $z$ دارد، با احتمال نصف به سوی $x$ مثبت و با احتمال نصف به سوی $x$ منفی. آیا آزمایشی هست که دو مخلوط را از هم جدا کند؟»
- `:61` «میانگین هر کمیت و احتمال هر نتیجه برای هر اسپین فقط از $\boldsymbol\rho$ به دست می‌آید. چون حالت هر اسپین مستقل از بقیه انتخاب شده است، هیچ آزمایشی این دو مخلوط را از هم جدا نمی‌کند. این ضعف اندازه‌گیری ما نیست؛ دو مخلوط در همه پیش‌بینی‌های مکانیک کوانتومی یکسان‌اند. شرط استقلال لازم است: اگر از ۱۰۰۰ اسپین **درست** ۷۵۰ اسپین بالا باشد، شمار نتیجه‌های مثبت $z$ همیشه ۷۵۰ است، ولی در مخلوط ب این شمار از آزمایشی به آزمایش دیگر حدود ۱۴ تا کم و زیاد می‌شود. در آب در تعادل گرمایی، پروتون‌ها با دقت بسیار بالا مستقل‌اند.»
- The line after it, «دو برچسب روی ظرف‌ها فقط درباره روش ساختن آن‌هاست», would be read as the two jars of line 3, which ARE different. Write «تفاوت دو مخلوط فقط در روش ساختن آن‌هاست.»

**M1 (MISLEADING)** `_09-i-coupling.qmd:11-17, 31, 41`. Now: «هامیلتونی آن … چنین است: $2\pi\hbar J\hat S_{1z}\hat S_{2z}$» and «به میدان آهنربا بستگی ندارد».
Problem: $J$ does not depend on the field, but this form of the energy does. It needs $J$ much smaller than the frequency
difference of the two groups. The condition is only in the scope section, without a number, and the reader has just spent eight lessons at
50 mT. There the difference is 5.9 Hz, below J, and **the line does not turn over**.
How I know: full four-proton calculation (three methyl protons and the CH proton, $2\pi J\,\mathbf S_1\cdot\mathbf S_2$, 4.10 and 1.31 ppm, J = 6.93 Hz,
TE = 1/J, ideal pulses). Methyl signal relative to the start: +0.70 at 50 mT, +0.50 at 64 mT, −0.95 at 0.55 T, −0.99 at 1.5 T, −0.998 at 3 T.
The shifts are from memory; Edden and Barker give the CH line at 4.1 ppm, the methyl line at 1.3 ppm and 360 Hz at 3 T.
Corrected, `:11`: «… این **برهم‌کنش J** ([J-coupling]{.ltr}) است. اگر $J$ بسیار کوچک‌تر از اختلاف بسامد دو گروه باشد، هامیلتونی آن، با ماتریس‌های اسپین بدون یکا ($\hat S/\hbar$)، چنین است:»
and after `:17`: «شرط بالا به میدان بستگی دارد. اختلاف بسامد متیل و همسایه آن در لاکتات در ۳ تسلا حدود ۳۶۰ هرتز است، یعنی ۵۰ برابر $J$. در ۵۰ میلی‌تسلا این اختلاف فقط حدود ۶ هرتز است؛ رابطه‌های این درس در آنجا درست نیست و خط در $T_E=1/J$ وارونه نمی‌شود.»
In `:3` name the machine: «طیف مغز یک بیمار را، که با یک اسکنر ۳ تسلا گرفته شده است، …». In self-test answer (۱) (`_09-z-closing.qmd:96`): «هیچ؛ ولی اختلاف بسامد دو گروه دو برابر می‌شود.»

**M2 (MISLEADING)** `_09-i-coupling.qmd:31`. Now: «… و خط وارونه ضعیف شود [@edden2006lactate].»
Problem: weaker than the source, and it changes the decision. The abstract says that with the usual low-bandwidth pulse at 3 T the
lactate signal is «reduced in amplitude and is **not inverted**»: in 52 % of the volume neither refocusing pulse reaches the partner
(their table 1). So a missing inversion does not prove missing lactate. That is the rule the technologist needs.
Corrected: «در عمل، به‌ویژه در ۳ تسلا، پالس‌های انتخابی ۱۸۰ درجه برای متیل و همسایه آن ناحیه‌هایی کمی متفاوت را می‌پوشانند. در بخشی از حجم فقط متیل وارونه می‌شود و اثر $J$ در آنجا جبران می‌شود. اگر پهنای باند پالس کم باشد، خط ضعیف می‌شود یا اصلاً وارونه نمی‌شود [@edden2006lactate]. پس وارونه نبودن خط به تنهایی نبود لاکتات را نشان نمی‌دهد.»

**M3 (MISLEADING)** `_09-j-higher.qmd:35`. Now: «در آب آزاد اثر آن میانگین می‌گیرد و خط‌های جدا دیده نمی‌شود. آنچه می‌ماند، واهلش تند سدیم است که دو خط کناری در آن می‌تواند تندتر از خط میانی فروبنشیند.»
Problem: the two sentences join free water and tissue. In free water the outer and middle parts decay **equally**; only where the
motion is slow (tissue) is the decay two-part. No source is given.
How I know: relaxation theory of spin 3/2 (from memory). Zaric et al., J Magn Reson Imaging, doi 10.1002/jmri.27326 (PMC8246730, full
text opened): «²³Na in tissue has a biexponential relaxation behavior»; two-part decay is «typical of sodium nuclei in slow motion»; the
fast rate is that of the satellite transitions; heart: fast 0.5 to 4 ms, slow 12 to 32 ms. That review gives the fast share in heart as
about 40 %, not 60 %: do not present 60/40 as a measured tissue value. In this chapter it is the ideal share of the lines, and it is right.
Corrected: «در آب آزاد، مولکول‌ها چنان تند می‌چرخند که اثر $\omega_Q$ میانگین می‌گیرد: خط‌های جدا دیده نمی‌شود و هر سه انسجام با یک آهنگ فرومی‌نشیند. در بافت، حرکت بخشی از سدیم کندتر است. آنجا هم معمولاً خط‌های جدا دیده نمی‌شود، ولی انسجام‌های کناری تندتر از انسجام میانی فرومی‌نشیند. در ماهیچه قلب، زمان بخش تند حدود ۰٫۵ تا ۴ و زمان بخش کند ۱۲ تا ۳۲ میلی‌ثانیه است [@zaric2021sodium].» (the key must be added with `tools/add_ref.py`)

**M4 (MISLEADING)** `chapters/09-quantum-spin-density-matrix.qmd:3` against `:13, :19, :21`.
Now: line 3 «سیگنال به بیشترین مقدار خود می‌رسد», then a column «سیگنال نسبت به بیشترین سیگنال ممکن».
Problem: with line 3 in mind the answer for sample 1 is 1, not $1.74\times10^{-7}$. The meaning of "largest possible" comes only in
`_09-g-ensemble.qmd:59`. The central number of the chapter depends on it.
Corrected caption: «ستون نخست در هر سه نمونه یکسان است. «بیشترین سیگنال ممکن» سیگنالی است که اگر همه پروتون‌های همان نمونه در یک حالت عرضی یکسان بودند، دیده می‌شد. جای خالی‌ها در پایان فصل پر می‌شود.»
Line 3: «… سیگنال به بیشترین مقداری می‌رسد که با این آب و این میدان می‌توان گرفت.» Repeat the definition under `@tbl-ch09-answer`.

**U1 (UNCLEAR)** `_09-g-ensemble.qmd:21`. Now: «ولی توصیف دوم با حرکت پروتون‌ها در پالس بهتر می‌خواند، چون همه جهت‌ها با هم می‌چرخند».
Problem: contradicts the sentence before it («هر دو پیش‌بینی یکسانی دارد»). In the up/down description all directions also turn together. The advantage
is one of explanation; that is what Williamson says («more helpful») and what Ch 11 says.
Corrected: «ولی توصیف دوم برای فهم پالس مناسب‌تر است: چرخیدن همه جهت‌ها با هم را به آسانی نشان می‌دهد و این گمان را نمی‌سازد که هر پروتون باید بالا یا پایین باشد [@williamson2019spins].»

**U2 (UNCLEAR)** `_09-e-pulse.qmd:7`. Now: «… که با بسامد لارمور به دور $z$ می‌چرخد.» The sense is missing; a field turning the other way does almost nothing.
Corrected: «… که با بسامد لارمور و در همان سوی حرکت تقدیمی، یعنی ساعتگرد، به دور $z$ می‌چرخد.»

**U3 (UNCLEAR)** `_09-i-coupling.qmd:31`. Now: «لاکتات را از موادی با بسامد نزدیک، ولی بدون این برهم‌کنش، جدا می‌کند.»
The neighbour at 1.3 ppm is lipid (named by the source). Its protons also have J couplings (from memory), so «بدون این برهم‌کنش» is not true.
Corrected: «… لاکتات را از چربی، که خطی با بسامد نزدیک دارد ولی در این زمان اکو چنین وارونه نمی‌شود، جدا می‌کند.»

**U4 (UNCLEAR)** `_09-d-field.qmd:59, 65`. Now: «پروتون تنهایی که در تراز بالاتر است، سرانجام با گسیل یک فوتون …». The rate is for empty, cold space. Room-temperature
radiation at 2.1 MHz holds 2.9 million photons per mode and speeds the jump by that factor. The time is still $2.5\times10^{14}$ years, so the
conclusion stands. For the ball, «در هر ۲۲ ساعت یک فوتون» is also valid only without thermal radiation.
Corrected, `:59`: «… آهنگ این گسیل برای اسپین یک‌دوم در فضای آزاد و بدون تابش گرمایی چنین است:» and at the end of `:65`:
«تابش گرمایی محیط در دمای اتاق این آهنگ را حدود سه میلیون برابر می‌کند، ولی زمان متناظر برای یک پروتون باز هم بیش از $10^{14}$ سال است.»
Then the ball sentence begins «حتی اگر، بدون تابش گرمایی، همه …». Give a source for the formula: arXiv 1504.05787, see below.

**U5 (UNCLEAR)** `_09-h-pair.qmd:65-67`. The text says «در هر میدان یکنواخت», so the reader asks what a gradient does. Answer: nothing measurable. At
45 mT/m the two protons, 0.074 nm apart, differ by $1.4\times10^{-4}$ Hz.
Add after «بی‌سیگنال می‌ماند»: «گرادیان هم این را عوض نمی‌کند: فاصله دو پروتون ۰٫۰۷۴ نانومتر است و با گرادیان ۴۵ میلی‌تسلا بر متر، بسامد آن‌ها کمتر از یک‌هزارم هرتز تفاوت دارد.» (distance from memory)

**H1 (WISH)** `_09-z-closing.qmd:12`. The old chapter answered a natural question that is now lost: if each result is random, why is the signal not
noisy? Its number ($3\times10^{-8}$) was wrong; the right one is $1/(P\sqrt N)=1.1\times10^{-5}$ for the ball. Add to `_09-g-ensemble.qmd` after `:61`:
«نتیجه‌های تک‌پروتونی تصادفی‌اند، ولی سیگنال جمع $2.8\times10^{23}$ پروتون است. پراکندگی این جمع فقط حدود یک‌صدهزارم سیگنال است و در برابر نوفه سیم‌پیچ دیده نمی‌شود.»
(the last clause needs the coil noise of Ch 11 or Ch 32)

**H2 (WISH)** `_09-z-closing.qmd:118`. The old laboratory used Euler with 400 steps per turn and said that it agreed with the exact solution. The vector had
grown by 5.1 % after one turn. Add: «با ۴۰۰ گام هنوز ۵ درصد خطا می‌ماند.»

**H3 (WISH)** `_09-a-results.qmd:15`. The 1922 deposit was a split line from a narrow slit, not two round spots (from memory; the source gives the 0.03 mm
slits). «دو نوار باریک جدا» is closer than «دو لکه جدا».

**H4 (WISH)** `_09-h-pair.qmd:67`. Add that the gas is kept «پس از جدا کردن آن از کاتالیزگر»; with the catalyst it returns to 25 % when warmed.

**H5 (WISH)** Sample 2, signal «0»: a teaching idealization (ledger A-180). Water that has stood in the Earth's field already has about one thousandth
of the polarization of sample 1. One clause in `@tbl-ch09-answer` is enough.

## Checked and right

- **Signs.** I stepped the Schrödinger equation in the laboratory frame with $H=-\gamma\mathbf S\cdot\mathbf B$ and a clockwise $B_1$ along $x'$: ends at
  $+y'$. Free precession takes $+x$ to $-y$, clockwise from $+z$. Lower level is up for γ > 0. $\rho_{\downarrow\uparrow}=(P_x+iP_y)/2$, matrix after the pulse,
  $M_x+iM_y=n\gamma\hbar\rho_{\downarrow\uparrow}$ and $\hat U=e^{+i\varphi\,\mathbf n\cdot\boldsymbol\sigma/2}$ agree with each other and with Ch 2, 11 and 12.
- **Numbers.** P = 1.7435e-7 and 9.887e-6; ΔE 1.41e-27 and 8.46e-26 J; kT ratio 2.87 million; period 470 ns; 4.94, 8.56, 2.47e-6; 13 %; pulse table;
  625 turns; all examples, exercises and self-tests; Euler 1.218 with 100 steps.
- **Stern-Gerlach.** Source opened in full: 1000 °C, 3.5 cm, 10 T/cm, 0.2 mm, about 660 m/s. My splitting is 0.146 mm. (660 m/s is Stern's
  measured mean of 1920; kinetic theory gives 543 to 626 m/s for a beam, which brings the result nearer to 0.2 mm.)
- **Spontaneous emission.** Formula, $4.5\times10^{-29}$ /s, $7\times10^{20}$ years and 22 h are right. Source opened: arXiv 1504.05787, eqs. 23 to 28, magnetic
  dipole decay between Zeeman levels. It averages over an unpolarized spin, so its lifetime is twice that of the upper level. Its example
  (electron g, 10 T) is 1.43 years; the chapter's formula gives 0.717, twice that is 1.435.
- **Photons and coherence.** Hoult's published abstract: «except for the highest field imaging experiments, there is no significant contribution of
  radio waves to the signal». The chapter says the same, neither stronger nor weaker. The three common sentences and their corrections are fair.
- **Parahydrogen.** My rotational sums: 25.1 % at 293 K, 99.8 % at 20 K. Zero signal after any common pulse; opposite along every axis; 2/3 for
  opposite random directions; the bound 2/3 on the mean over three axes holds for every separable state.
- **Classical equation.** Exact for energy linear in the spin, any I, any time-dependent field, no relaxation: stated with its condition.
- **J.** cos(πJT_E), −1.000 at 144 ms, 2 % at 10 ms, both equations of derivation 5: right in the weak-coupling limit (M1).
- **Sodium.** Level formula, spacings, order in the figure, 3:4:3, $0.4+0.6\cos\omega_Qt$. **Uncertainty relation**: right, with equality for up.
- **Figures** agree with the text in numbers and direction.
- **Dropped from the old text.** The table «Corrected statements» of the plan is right in every row I tested. $1/T_2=1/2T_1+1/T_\varphi$ is in Ch 12;
  P, M0 and the nuclei in Ch 11. Only H1 is a loss.
- **Later chapters.** Ch 10: gives the Boltzmann factor used here; same sign. Ch 11: finds the splitting, the two results and the equal
  matrices; its box stays right after W1. Ch 12: finds coherence. Ch 17: finds J and the lactate echo, and needs M1 and M2, because its present
  text gives inversion at 135 ms as a clear sign; spectral editing (MEGA-PRESS) and multiple-quantum coherence are not in Ch 9 and must be
  built there. Ch 46 (iterative reconstruction) needs nothing from Ch 9.

## Not checked

- Barskiy et al. 2017: full text not reachable (PMC asks for a browser check, Europe PMC returned errors). Only its abstract was read, so
  «دست‌کم ۹۹ درصد», the catalyst and the storage time rest on my calculation and memory, not on the page.
- Hoult 2009: abstract only. Williamson 2019: searched and read in parts, not line by line.
- NIST pages for the constants and silver were not opened again; I used the CODATA values from memory and they agree.
- Purcell's 1946 note, the first source for the emission rate, could not be opened.
- Ch 10 and Ch 17 were searched for the shared topics, not read in full. The print was read as overview sheets, not page by page.
