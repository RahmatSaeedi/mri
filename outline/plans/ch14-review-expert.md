# Chapter 14: review of the subject expert

Counts: **WRONG 2, MISLEADING 6, UNCLEAR 5, WISH 5.** Own programs: `_render/review-ch14-expert/` (`sim.py`, `sim2.py`, `verse.py`, `last.py`,
`extra.py`; spinor propagation, own SLR, own VERSE, extended phase graphs; nothing imported from the companion). Sources: `_render/review-ch14-expert/src/`.
Lines are of the files in `chapters/14/`. The printed numbers I recomputed all agree (list at the end); the faults are in what the numbers are said to mean.

## WRONG

**W1 (WRONG)** `_14-e-large.qmd:32`. Now: «زاویه فقط در مرکز ۱۸۰ درجه است. نزدیک لبه، زاویه کمتر است و سهم وارون‌شده، که با $\sin^2(\alpha/2)$ تغییر می‌کند، به سرعت کم می‌شود. پهنای ناحیه وارون‌شده ۳٫۳ میلی‌متر است، نه ۵.»
Problem: the named cause does not give the named result. If the angle at each place were the sum of the small rotations (the Fourier profile times 180) and
the flipped fraction were $\sin^2$ of half of it, the width would be **4.96 mm**, not 3.32: at half the profile the angle is 90 degrees and $\sin^2 45^\circ=0.5$.
The narrowing comes from rotations about DIFFERENT axes, which do not add. How I know (`extra.py`, same sinc):

| z (mm) | sum of the angles | flipped, if they added | flipped, Bloch |
|---|---|---|---|
| 0 | 180 | 1.00 | 1.00 |
| 1.0 | 169 | 0.99 | 0.81 |
| 1.66 | 143 | 0.90 | 0.50 |
| 2.5 | 89 | 0.49 | 0.13 |

The answer to self-test 2 of this lesson («در لبه، محور چرخش در زمان پالس تغییر می‌کند») already has the right cause.
Paste: «در ۱۸۰ درجه وضع فرق می‌کند. در مرکز، همه چرخش‌ها به دور یک محورند و زاویه‌ها با هم جمع می‌شوند. دور از مرکز، گرادیان در زمان پالس مغناطش را می‌چرخاند؛ پس چرخش‌های پی‌درپی به دور محورهای متفاوت‌اند و زاویه‌ها جمع نمی‌شوند. برای نمونه در $z=1.66$ میلی‌متر، جمع زاویه‌ها ۱۴۳ درجه است و باید ۹۰ درصد مغناطش را وارون کند، ولی معادله بلاخ فقط ۵۰ درصد می‌دهد. پهنای ناحیه وارون‌شده ۳٫۳ میلی‌متر است، نه ۵.»

**W2 (WRONG)** `_14-g-refocus.qmd:17`. Now: «فاز بخش بازکانونی در گرادیان نخست قرینه می‌شود و گرادیان دوم آن را حذف می‌کند».
Problem: the first gradient GIVES the phase; the PULSE reverses it ($M^{*}$ in @eq-ch14-refocus). As printed, the pulse has no part in it.
Paste: «گرادیان نخست به مغناطش فازی می‌دهد که با مکان تغییر می‌کند. پالس این فاز را در بخش بازکانونی قرینه می‌کند و گرادیان دوم، با همان سطح، آن را به صفر می‌رساند.»

## MISLEADING

**M1 (MISLEADING), the opening puzzle** `14-rf-excitation-pulse-design.qmd:5`; `_14-c-rephase.qmd:49`; `_14-z-closing.qmd:3`.
Now: «توپی این حذف را ناقص کرد؛ پس لوله توپی‌دار سیگنال بیشتری داشت: $0.94$ در برابر $0.83$».
Problem: 0.83 and 0.94 are right, but only with the falling ramp of 30 T/m/s, which the scene never mentions. "More signal in the plugged tube" is an accident of that ramp,
not a consequence of the missing rephaser. A reader who simulates the scene as written (pulse and gradient end together) gets the opposite order:

| end of the gradient | full tube | plugged tube (mm of water) |
|---|---|---|
| no ramp | 2.97 | 0.59 |
| 100 T/m/s | 1.66 | 2.87 |
| 50 T/m/s | 1.16 | 0.54 |
| **30 T/m/s (book)** | **0.83** | **0.94** |
| 20 T/m/s | 0.09 | 1.22 |

What holds in every row is that both signals are small remainders and that their order says nothing about the amount of water.
- Opening, after «گرادیان ۱۰ میلی‌تسلا بر متر», paste: «پس از پالس، گرادیان در ۰٫۳۳ میلی‌ثانیه خاموش می‌شود.»
- c:49 paste: «هادی گرادیان بازفازساز نداشت. در هر دو لوله، پیکان‌ها در عرض برش یکدیگر را تقریباً حذف کردند و فقط باقی‌مانده‌ای کوچک ماند. اندازه این باقی‌مانده به فاز پیکان‌ها بستگی دارد، نه به مقدار آب: با این گرادیان، $0.94$ برای لوله توپی‌دار و $0.83$ برای لوله کامل. اگر گرادیان در زمان دیگری خاموش شود، ترتیب این دو عدد ممکن است برعکس شود.»
- z:3, last sentence, paste: «در هر دو لوله، پیکان‌ها یکدیگر را تقریباً حذف کردند و باقی‌مانده کوچک، مقدار آب را نشان نمی‌داد.»

**M2 (MISLEADING)** `_14-c-rephase.qmd:49`. Now: «نسبت آن‌ها ۱۲ درصد است … این بخش باقی‌مانده به شکل پالس مربوط است.»
Problem: the conclusion is right, the evidence is weak: 12 % is itself a partly cancelled sum. With 1.37 times the half area the same short pulse gives 0.2 %, so by this test the
"wrong" pulse would look good. The honest measure is the share of the arrows (sizes, without phase) outside the plug: **54 %** for the hard pulse, 2.6 % for the final SLR pulse.
Paste after «ترتیب درست شد، ولی لوله هنوز تاریک نیست»: «حتی این ۱۲ درصد هم گمراه‌کننده است، چون پیکان‌های دو سوی توپی یکدیگر را تا حدی حذف می‌کنند. اگر فقط اندازه پیکان‌ها را جمع کنیم، ۵۴ درصد آن‌ها بیرون توپی‌اند. علت این، شکل پالس است.»
In `_14-j-final.qmd` after «لوله تاریک است» the matching number may be given: «جمع اندازه پیکان‌های بیرون توپی نیز فقط ۲٫۶ درصد است».

**M3 (MISLEADING)** `_14-i-sar.qmd:57`. Now: «در شبیه‌سازی یک گروه پژوهشی با چند مدل بدن و سیم‌پیچ، … هیچ مدل و مکانی از حد حالت عادی نگذشت».
Problem: Yao 2021 (full text opened) has **two** bodies, an obese adult and a child. The limits used are whole-body, head and partial-body SAR; not local SAR, and no implant.
Its 2 and 3.5 µT are the smallest values at which one of these limits is reached (caption of its figure 3), so the direction of the sentence is right. The paper is about patients WITH implants,
and MHRA 2.4.1 says local heating can be dangerous within the displayed SAR and B1+rms. The reader must not carry 2 µT to a person with an implant.
Paste: «در شبیه‌سازی یک گروه پژوهشی با دو مدل بدن (یک بزرگسال چاق و یک کودک) و چند سیم‌پیچ بدن، اگر این مقدار در ۳ تسلا از ۲ میکروتسلا بیشتر نبود، در هیچ مکانی SAR کل بدن، سر یا بخشی از بدن از حد حالت عادی نگذشت؛ در ۱٫۵ تسلا این عدد ۳٫۵ میکروتسلا بود [@yao2021induced].» and after «نه مجوز آزمودن روی انسان»: «این عدد درباره بیمار دارای ایمپلنت و درباره سوختگی موضعی، برای نمونه در محل تماس پوست با کابل، چیزی نمی‌گوید؛ سوختگی حتی در محدوده مجاز SAR نیز رخ می‌دهد [@mhra2026mri].»
Also change the row «$B_{1,\text{rms}}$ معیار» in @tbl-ch14-data: «به دو مدل بدن و سیم‌پیچ‌های آن پژوهش محدود است».

**M4 (MISLEADING)** `_14-i-sar.qmd:34, 43`: limits. The table is right (MHRA table A2.3). Two things are missing.
(a) MHRA 3.3.3: SAR averaged over any 10 s must not exceed twice the 6-minute limit. It is stated there for SAR in general; appendix A2.1.7 repeats it for local coils. The plan («for LOCAL transmit coils only») is therefore too narrow.
(b) Core temperature. The guidance prints 0.5 and 1 °C in section 3.3.3 and table 3, and there cites its reference 87, which is **ICNIRP**. Table A2.6 has two columns: IEC 0.7 and 1.3, ICNIRP 0.5 and 1. So **0.7 is right for a sentence about the IEC standard**, but the text must name IEC.
Paste for line 43, first sentence: «میانگین هر ۱۰ ثانیه نیز نباید از دو برابر این حدها بگذرد. در حالت عادی، استاندارد IEC افزایش دمای مرکزی بدن را به ۰٫۷ درجه محدود می‌کند؛ توصیه ICNIRP سخت‌گیرانه‌تر است: ۰٫۵ درجه [@mhra2026mri].»

**M5 (MISLEADING)** `_14-z-closing.qmd:82` (answer 3 of «خطای مکان»). Now: «تداخل برش‌ها: برش‌های زوج پس از همسایه‌های خود برانگیخته می‌شوند.»
Problem: in the repeating state of this very chapter (excitations equally spaced in $T_R$) the odd slices ALSO follow their neighbours, half a period later. My simulation, 9 slices, no gap, $T_R=3$ s: first and second group both 0.985.
Even slices are darker only if there is a pause at the end of $T_R$: all excitations in the first 1.5 s gives 0.994 and 0.963.
Paste: «۳) تداخل برش‌ها. اگر پس از برانگیزش همه برش‌ها تا پایان $T_R$ مکثی باشد، برش‌های فرد در این مکث بازمی‌گردند، ولی برش‌های زوج کمی پس از همسایه‌های خود برانگیخته می‌شوند. اگر برانگیزش‌ها در همه $T_R$ یکنواخت پخش باشند، این اختلاف پس از چند دوره از بین می‌رود. فاصله برش‌ها یا $T_R$ را زیاد کنید؛ اگر علت همین باشد، اختلاف کم می‌شود.»

**M6 (MISLEADING)** `_14-g-refocus.qmd:23-32`, also `_14-f-slr.qmd:49`. The allowed error of the profile is never printed, yet it decides 41.4 µT, 3.89 ms, 5.19 ms and the energy 156.
All SLR pulses use 1 % inside and outside. Same 1.88 ms, TBW 4, my own design:

| inside, outside | peak (µT) | width of $\lvert b\rvert^2$ (mm) | shortest at 15 µT (ms) |
|---|---|---|---|
| 1 %, 1 % (book) | 41.2 | 4.76 | 5.2 |
| 0.1 %, 1 % | 47.2 | 4.98 | 5.9 |
| 5 %, 1 % | 35.3 | 4.56 | 4.4 |
| 1 %, 0.1 % | 36.7 | 4.26 | 4.6 |

The decision (too strong for both machines; 180 degrees fails the budget) survives every row.
Paste in f:49: «خطای مجاز نیم‌رخ را در همه پالس‌های SLR این فصل، درون و بیرون برش، ۱ درصد گرفته‌ایم.» and in g after «هیچ یک از دو دستگاه این دامنه را ندارد»: «با خطای مجاز دیگر، از ۰٫۱ تا ۵ درصد، دامنه میان ۳۵ و ۴۷ میکروتسلا تغییر می‌کند؛ نتیجه همان است.» Add the row to @tbl-ch14-data.

## UNCLEAR

**U1 (UNCLEAR)** `_14-z-closing.qmd:78` (answer 1 of «دو چندجمله‌ای»). Now: «سینوس نصف زاویه چرخش در هر مکان». True only if the axis of the net rotation lies in the transverse plane; off centre it does not.
Paste: «۱) $\lvert B\rvert^2$ سهمی از مغناطش طولی است که در هر مکان وارون می‌شود. در تشدید، $\lvert B\rvert$ سینوس نصف زاویه چرخش است؛ درون برش ۱۸۰ درجه، ۱.»

**U2 (UNCLEAR)** `_14-k-adiabatic.qmd:19-34`. @eq-ch14-hsthreshold is given as «شرط وارونگی» with 11.7 µT, but the table shows $-0.97$ at 8 and $-1.00$ at 10 µT. The formula is right (exact solution: above it, $M_z/M_0$ stays within $2/\cosh^2(\pi\mu/2)$ of $-1$ for every amplitude); with $\mu=5$ the inversion is nearly complete below it.
Paste after the table: «با $\mu=5$، وارونگی حتی کمی پایین‌تر از آستانه تقریباً کامل است. آستانه مرزی است که بالاتر از آن، نتیجه برای هر دامنه‌ای پایدار می‌ماند.»

**U3 (UNCLEAR)** `_14-e-large.qmd:7, 32`. The plan of 5 mm is a width of $\lvert M_{xy}\rvert$; 3.3 mm is a width of the flipped fraction. For a 10 degree pulse of this shape the width of $\lvert b\rvert^2$ is already 3.9 mm, only because it is a square. The comparison with 5 is fair only for 180 degrees with adding angles (W1).
Paste, end of W1's text: «اگر زاویه‌ها جمع می‌شدند، این پهنا ۵ میلی‌متر بود.»

**U4 (UNCLEAR)** `_14-j-final.qmd`, answer for the bench. The rephaser is «حدود $-11.1$», the half area; the simulation of the dark tube used 1.04 times the half area (11.4 with the ramp). Both give under 0.1 % (0.016 % and 0.008 %).
Paste: «سطح حدود $-11.1$ میلی‌تسلا بر متر ضرب در میلی‌ثانیه، که در دستگاه تا چند درصد بیشتر تنظیم می‌شود.»

**U5 (UNCLEAR)** `_14-g-refocus.qmd:12`, `_14-z-closing.qmd` derivation 1. The conjugate is $a^{*}$ here and $\bar a$ in chapter 9, while the bar of $\bar\gamma$ means division by $2\pi$ on the same pages. Paste at first use: «ستاره، مزدوج مختلط است؛ در @sec-ch09 آن را با خط بالای نماد نوشتیم.»

## WISH

1. **Saturation pulses are gone.** The old chapter had regional and fat saturation (first draft, «پالس‌های اشباع و وارونگی»); the plan's inventory does not list them. Two sentences in lesson g, or a named home in chapter 16.
2. **Hand-over for 35 and 37.** Published: bench pulse, VERSE energy, limit. Chapter 35 needs peak, duration and share of time with RF on: this protocol transmits $20\times(2+16\times4)=1320$ ms in 4000 ms, **33 %**, which is demanding for an amplifier. Publish the peaks and durations of the 90 degree and VERSE pulses, the energy 62.1, and this share. One sentence in lesson j: «بهای دیگر، زمان روشن بودن فرستنده است: ۳۳ درصد کل زمان. تقویت‌کننده باید این را تحمل کند (@sec-ch35).»
3. **VERSE in a real field.** The text quotes $-434$ Hz only. Signal of water after both pulses, my run: at 200 Hz error 80 % of the on-resonance signal with VERSE, 97 % with the plain pulse; at 100 Hz 95 % and 99 %. One sentence would tell the reader when not to use it.
4. **Choice of 7 mT/m.** Not justified: 10 mT/m gives 31.9 instead of 37.6 and $B_{1,\text{rms}}=1.69$; 6 mT/m gives 43.0 and 1.94. Say that a stronger outer gradient saves heat and makes the middle gradient weaker (1.5 instead of 1.9), so off-resonance worse.
5. **0.21 K.** Add that this is one 6-minute window: without cooling 0.7 °C is reached in about 20 minutes, so the limit relies on the body losing heat. Without this the number sounds like a reassurance.

## Checked and correct

- **Signs:** clockwise, $+y'$, phase $-2\pi kz$, carrier, fat to $+z$, sweep of the secant; @eq-ch14-refocus derived again from the matrices of chapter 9.
- **Scene:** width 10.92 mm, 4649 Hz, 0.83, 0.94, 7.93, 0.96. **Tables:** arrows, sinc (all 20 numbers), large angles, two pulses, SLR 90, refocusing, drift (symmetric for cooling), crosstalk (all ten), secant.
- **Rephasing:** 1.00 at 5 degrees, 1.004 at 30, 1.016 at 60, 1.039 at 90; gain 1.4 %.
- **SLR:** recursion, inverse, all ripple relations. "Minimum phase does not cost less energy for the same size of $b$" is right, and the old 20 to 40 % is wrong.
- **Lower bound:** proof and constant are right. It holds for given $\lvert b(f)\rvert$ at constant gradient, also for a complex $B_1$; both my SLR pulses meet it with equality (4729.2 against 4729.2; 10300.0 against 10299.7).
- **Budget:** 46.1; 3.58, 2.39, 1.82 µT. My own VERSE program: 4.03 µT, 37.6, 1.93 mT/m and the same edges at $-434$ Hz.
- **Echo train:** 0.75, 0.94, 0.84, 0.86, 0.89 …, mean 0.866. **Multiband:** 2.48 for four slices.
- **Exercises and examples:** all recalculated by hand.
- **Drift of 0.3 °C:** holds if the slice was centred. A slice 2 mm off centre gives 1 %, 2.5 mm 5 %.
- **15 µT and 20 µT:** marked as assumptions, plausible (from memory), below the 24 µT of MHRA table A2.5. Nothing in the chapter tells a reader to expose a person.
- **Sources opened:** MHRA 2026 (text), Yao 2021 (full text), Parsa 2023 (full text: 1.1 W/kg head average at 47 mT, 128 echoes, 300 ms; ten times less at 100 µs, from its table of 10 g values), Wong 2012 (abstract). TRAPS (factor 2.5 to 6), Pauly 1991 and Silver 1985: only as quoted by a search service; they support the text.
- **Dropped from the old text:** virtual observation points and parallel transmission go to 33 and 37; correct.

## Not checked

Full texts of Pauly 1989 and 1991, Conolly, Hargreaves, Khaneja, Aigner, Silver, Hennig. The IEC standard itself. The comparison with SigPy was not repeated. Page images were not read; I looked at 12 of the 13 figures from their files (not the map). Chapters 16, 17, 18, 33, 35, 37 and 42 exist only as first drafts, so their needs were judged from those.
