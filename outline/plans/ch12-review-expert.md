# Chapter 12: review of the subject expert (NMR relaxation, MR physics)

**Counts:** WRONG 4, MISLEADING 7, UNCLEAR 6, WISH 1. All signs, all derivations and all displayed equations are right.
One printed number is wrong (14 pulses, W4) and two inputs are wrong or unsupported (W2, W3).

## Findings

**W1 (WRONG)** `_12-f-train.qmd:3`. Now: «پالس‌ها قرار بود ۱۸۰ درجه باشند ولی در عمل حدود ۱۷۱ درجه بودند.»
Problem: the 171 degrees were not a fault of the apparatus. The authors made the pulses too weak on purpose, as a test.
How I know: full text, p. 690: "180° pulses" intentionally shortened so as to give an actual flip of about 171°; caption of Fig. 4 says the same.
Corrected, ready to paste (replaces the first four sentences of the lesson, up to the citation):
«در سال ۱۹۵۸ شاول مایبوم و دیوید گیل، $T_2$ مایع‌ها را با زنجیره‌ای از پالس‌ها اندازه می‌گرفتند. برای آزمودن روش خود، پالس‌های ۱۸۰ درجه را **عمداً** ضعیف کردند تا مغناطش را فقط حدود ۱۷۱ درجه بچرخانند. وقتی فاز همه پالس‌ها یکسان بود، خطای پالس‌ها روی هم جمع می‌شد و افت اکوها دیگر $T_2$ را نشان نمی‌داد. سپس فاز پالس نخست را ۹۰ درجه تغییر دادند و با **همان پالس‌های ناقص** خطا دیگر جمع نشد [@meiboomgill1958].»
Also the plan's "a failed measurement of 1958" and the row «زاویه پالس‌های زنجیره اکو» of @tbl-ch12-data: add «(عمداً کمتر از ۱۸۰)».

**W2 (WRONG)** `_12-c-bloch.qmd:57`. Now: «در بافتی مانند تاندون که $T_2$ آن کمتر از خود پالس است … با $T_2=0.4$ میلی‌ثانیه … فقط ۲۳ درصد».
Problem: 0.4 ms is not the T2 of tendon. The number 23 % is right for the input 0.4 ms, but the input belongs to no tendon source I found.
How I know: Achilles tendon at 3 T, mean T2* 2.18 ms in six specimens (abstract, doi 10.2214/AJR.07.3990); T2 cannot be shorter than T2*. Search
extracts of other papers give 0.5 to 2.8 ms for T2* and 1.2 ms in vivo. Cortical bone fits the sentence: T2 0.45 ms at 1.5 T in table 1 of [@more2024ute]
(secondary source; preprint opened). My own solution with 0.45 ms gives 0.250.
Corrected, ready to paste: «در استخوان متراکم که $T_2$ آن کمتر از خود پالس است، این تقریب نادرست می‌شود: با $T_2=0.45$ میلی‌ثانیه [@more2024ute]، همان پالس ۲ میلی‌ثانیه‌ای فقط ۲۵ درصد مغناطش عرضی را به دست می‌دهد.»

**W3 (WRONG)** `_12-j-tissue.qmd:14, 20, 43`: labels and sources of both tables.
(a) Row «خون شریانی», 7 T: 2100 ms is **venous** blood (sagittal sinus; abstract of `zhang2013blood`). The facts file, section 1.5, gives arterial 2.29 s [@rane2013blood].
The fault is in table 1.1 of the facts file: coordinator, please correct there too. Corrected cell: **2300**, or an empty cell.
(b) Caption «در بدن انسان»: the 3 T blood value and the coefficient of 22 ms per degree come from blood in a circulation system, indexed under "Cattle" (`lu2004blood`), not from a person.
(c) The captions do not name the sources of several cells. T1: muscle and cartilage at 1.5 T (`itis2025v5`), blood at 1.5, 3 and 7 T (`alsop2015asl`, `lu2004blood`, `rane2013blood`).
T2: fat and liver at 3 T (`bazelaire2004`).
Corrected T1 caption: «زمان واهلش طولی بافت‌ها، بر حسب میلی‌ثانیه. همه مقدارها «حدود» هستند. بیشتر آن‌ها در بدن انسان اندازه‌گیری شده‌اند؛ مقدار خون در ۳ تسلا از خون در یک مدار آزمایشگاهی است [@oreilly2022invivo; @lena2025t1; @campbell2019ismrm; @wright2008t1; @rooney2007t1; @bazelaire2004; @jordan2013; @garrido2026knee; @itis2025v5; @alsop2015asl; @lu2004blood; @rane2013blood].»
T2 caption: add `@bazelaire2004`.
Line 49: «$T_1$ خون در آزمایشگاه به ازای هر درجه حدود ۲۲ میلی‌ثانیه بلندتر می‌شود [@lu2004blood].»

**W4 (WRONG)** `_12-m-examples.qmd:41`. Now: «اگر زاویه ۴۰ درجه باشد، ۱۴ پالس کافی است.»
Problem: $0.7632^{14}=0.0227$, still above 2 %. The equation gives $n=14.47$, so 15 pulses are needed. The program rounds to the nearest integer;
it must round up (the 60 pulses for 20 degrees are right: 59.3).
Corrected: «اگر زاویه ۴۰ درجه باشد، ۱۵ پالس کافی است.»

**M1 (MISLEADING)** `_12-i-motion.qmd:60`, `_12-j-tissue.qmd:22`, `_12-z-closing.qmd:151`. Now: «با یک $\tau_c$، زمان $T_1$ یا به میدان بستگی ندارد یا در حرکت کند با مربع میدان افزایش می‌یابد.»
Problem: false between the two limits. Near the minimum one correlation time gives every exponent between 0 and 2. A reader who knows this
will say that tissue simply sits there. The conclusion is right, but the proof must be another: the exponent does not **stay** near 0.35.
How I know: local exponent of T1 from the chapter's own formula: 0.07 at $\omega_0\tau_c=0.1$, 0.23 at 0.2, 0.44 at 0.3, 0.83 at 0.5, 1.37 at 1, 1.95 at 5.
From 0.2 to 0.8 the field changes by less than a factor of 3; the table spans a factor of 13. The best single $\tau_c$ (0.32 ns, free amplitude)
gives white matter 581, 610, 706, 1230 ms against 490, 650, 840, 1150.
Corrected, box in i: «با یک $\tau_c$، زمان $T_1$ در حرکت سریع به میدان بستگی ندارد و در حرکت کند با مربع میدان افزایش می‌یابد. میان این دو، وابستگی به میدان به سرعت از یکی به دیگری تغییر می‌کند. $T_1$ بافت‌ها چنین نیست: در بازه‌ای که میدان بیش از ده برابر می‌شود، با نمایی تقریباً ثابت و کوچک افزایش می‌یابد. در بافت، …» (the last sentence stays).
Corrected, j line 22: «یک زمان همبستگی، در حرکت سریع $n=0$ و در حرکت کند $n=2$ می‌دهد و هیچ $\tau_c$ای نمای ثابت ۰٫۳۴ را در همه این بازه نمی‌سازد.»
Corrected, answer 2: «یک زمان همبستگی، نمای ۰ در میدان کم و ۲ در میدان زیاد می‌دهد و میان آن‌ها نما به سرعت تغییر می‌کند. نمای اندازه‌گیری شده در همه بازه تقریباً ثابت و حدود ۰٫۳ تا ۰٫۴ است.»

**M2 (MISLEADING)** `_12-g-inversion.qmd:36`. Now: «برای مایع مغزی–نخاعی باید بیش از ۱۲ ثانیه صبر کرد.»
Problem: it is offered as the time that makes $T_1\ln2$ valid. After 12 s, 6 % is still missing and the null is at 2724 ms, not 2980.
How I know: the chapter's own formula of derivation 8 with $T_R=12$ s; with 20 s it gives 2940 ms.
Corrected: «برای مایع مغزی–نخاعی، رسیدن به ۹۹ درصد تعادل حدود ۲۰ ثانیه ($4.6\,T_1$) زمان می‌برد.»

**M3 (MISLEADING)** `_12-h-steady.qmd:44` and answer 9, `_12-z-closing.qmd:184`. Now: «اختلاف سیگنال ماده سفید و خاکستری در حدود ۱۲ درجه بیشینه می‌شود»; «۲۳ درصد»، «۸۵ درصد».
Problem: these are differences of $M_{xy}/M_0$. The two tissues have different $M_0$ (water content 0.70 and 0.82, facts file 1.4), and
grey matter has the larger one, which works against the T1 difference. With it the difference at the Ernst angle is 9 % of the white-matter signal, not 23 %, and the maximum
lies near 15 degrees, not 12. So the old sentence "about zero" is less wrong for a real image than the answer suggests.
How I know: own calculation, both cases. For equal $M_0$ all printed values are right (12.2 degrees, 9 %, 18 %, 85 %).
Corrected, h (add after «بیشینه می‌شود»): «(با فرض $M_0$ یکسان برای دو بافت)».
Corrected, end of answer 9: «این حساب فقط اثر $T_1$ را نشان می‌دهد و $M_0$ دو بافت را یکسان می‌گیرد. ماده خاکستری آب بیشتری دارد (۰٫۸۲ در برابر ۰٫۷۰). با این تفاوت، اختلاف سیگنال در زاویه ارنست به ۹ درصد سیگنال ماده سفید می‌رسد و بیشینه آن نزدیک ۱۵ درجه است.»

**M4 (MISLEADING)** `_12-b-transverse.qmd:7`, `_12-i-motion.qmd:3`. Now: «میدانی **تا** حدود ۰٫۴ میلی‌تسلا می‌سازد».
Problem: 0.385 mT is $\mu_0\mu/4\pi r^3$, the size at right angles to the moment. On the axis the field is twice that. "Up to" is wrong; "about" is right.
How I know: dipole field with $\mu=\gamma\hbar/2$, $r=154.1$ pm: 0.385 and 0.771 mT. The estimates of 10 µs and 40 s use 0.385 and stay.
Corrected, b: «میدانی در حدود ۰٫۴ میلی‌تسلا می‌سازد (بسته به راستا، حداکثر دو برابر آن).» Corrected, i: «میدانی در حدود ۰٫۴ میلی‌تسلا می‌سازد.»

**M5 (MISLEADING)** `_12-b-transverse.qmd:3`. Now: two people clap, «هر کدام با آهنگی که خود درست می‌داند».
Problem: two constant, different rates are the picture of **T2'** (lessons d and e), the loss that the echo undoes. This lesson assumes a uniform
field and random changes. Lesson e itself separates the two with the runner who changes speed at random.
Corrected: «چند نفر با هم و با یک آهنگ شروع به کف زدن می‌کنند. دست هر کدام گاهی کمی زودتر و گاهی کمی دیرتر به هم می‌خورد. در آغاز یک صدا می‌شنوید. کمی بعد صداها پراکنده می‌شوند، با اینکه هیچ‌کس آرام‌تر کف نمی‌زند.»

**M6 (MISLEADING)** `_12-c-bloch.qmd:49`. Now: «در این فاصله، گشتاورها تقریباً هیچ جهت ترجیحی ندارند، نه عرضی و نه طولی.»
Problem: 20 % of $M_0$ is not "almost none", and at equilibrium the preference is itself only a few parts in a million (Ch 11, lesson c). The sentence suggests that equilibrium is strongly ordered.
Corrected: «در کمترین نقطه، برتری جهت‌ها میان گشتاورها، که در تعادل نیز بسیار اندک است، فقط یک‌پنجم مقدار تعادلی است.»

**M7 (MISLEADING)** `_12-i-motion.qmd:52` and @fig-ch12-bpp. Now: «پروتون‌های درشت‌مولکول‌ها و جامدها اینجایند.»
Problem: no limit of validity stands beside @eq-ch12-bpp. The formula holds only while $\gamma B_{loc}\tau_c\ll1$. For a rigid solid it would
give $T_2\to0$, while the real decay stops shortening at about 10 µs, the "frozen" time that opens this same lesson. The figure runs to 3 µs, where the formula gives 17 µs, at the edge of its validity.
How I know: $\gamma B_{loc}\tau_c=0.1$ at 1 µs and 1 at 10 µs; own evaluation of the formula.
Corrected, add after the bullet: «این رابطه‌ها فقط وقتی درست‌اند که فاز در یک $\tau_c$ بسیار کمتر از یک رادیان تغییر کند. در جامد سخت این شرط برقرار نیست: $T_2$ در حدود ده میکروثانیه می‌ماند و کوتاه‌تر نمی‌شود، و افت نیز نمایی نیست.»

**U1 (UNCLEAR)** `_12-f-train.qmd:18, 20`. The figure shows the CP amplitude falling to zero at echo 13 and **rising again** to 0.5. The text speaks only of a fast fall.
Cause: the error adds 9 degrees per pulse, so in-phase magnetization is about 90 degrees out of the plane after ten pulses and then returns with the opposite sign.
Corrected, add after «عددی حدود یک‌سی‌ام مقدار واقعی به دست می‌آورد» (which holds for the first ten echoes only): «پس از حدود ۱۳ اکو، دامنه دوباره زیاد می‌شود، چون خطاهای جمع‌شده مغناطش را از سوی دیگر به صفحه بازمی‌گردانند. افتی که چنین رفتار کند، اصلاً $T_2$ را نشان نمی‌دهد.»

**U2 (UNCLEAR)** `_12-i-motion.qmd:25, 42, 66`. The text says that only fields near $\omega_0$ change $M_z$; the formula and the key idea then have $2\omega_0$ with weight 4, without a word.
Corrected, add after @eq-ch12-bpp: «جمله $J(2\omega_0)$ از آنجا می‌آید که دو پروتون می‌توانند **هم‌زمان** نسبت به میدان برگردند. انرژی این تغییر دو برابر و بسامد لازم برای آن $2\omega_0$ است.»

**U3 (UNCLEAR)** `_12-k-diffusion.qmd:24`, @fig-ch12-walk. Lesson e taught that the phase jumps to its opposite at the 180 degree pulse. Here no curve jumps; each only turns back. The phases are also drawn positive, although $M_+\propto e^{-i\Delta\omega t}$.
Corrected, add to the caption: «برای سادگی، به جای قرینه شدن فاز در لحظه پالس، علامت گرادیان پس از پالس قرینه شده است؛ فاز در زمان اکو یکسان به دست می‌آید. فقط اندازه فاز رسم شده و علامت چرخش در نظر گرفته نشده است.»

**U4 (UNCLEAR)** `_12-z-closing.qmd:193`, answer 12. Now: «اختلاف دو مخزن با $1/T_1+2+18$ از میان می‌رود.» The plain difference $M_a-M_b$ goes to 0.8, not to zero. The quantity that decays with 21 per second is $M_a/M_{0a}-M_b/M_{0b}$ (left eigenvector, own calculation).
Corrected: «اختلاف $M_a/M_{0a}-M_b/M_{0b}$ با آهنگ $1/T_1+2+18$ از میان می‌رود.»

**U5 (UNCLEAR)** `_12-b-transverse.qmd:27`, `_12-i-motion.qmd:56`, exercise 11. The sources of water disagree and the reader is not told: $T_2=3.39$ s (21 °C) is **longer** than $T_1=2.95$ s (20 °C), and 0.280 per second is 3.57 s, against 3.37 s at the same 25 °C in the exercise.
How I know: Simpson and Carr used a tube 3 mm wide, report values lower than others, and themselves suspect relaxation at the glass.
Corrected, add in b after «تقریباً برابرند»: «(دو عدد بالا از دو آزمایش جداگانه‌اند؛ اختلاف ۱۵ درصدی آن‌ها از دما، ظرف و روش اندازه‌گیری می‌آید، نه از بلندتر بودن $T_2$)».

**U6 (UNCLEAR)** `_12-j-tissue.qmd:30–43`. The table puts T2 of white matter (70) below grey (90) at 3 T and cites `wansapura1999t1`, whose abstract gives the **opposite**: grey 80, white 110 ms. `bartha2002` also finds grey shorter than white at 4 and 7 T in the occipital lobe. The survey `more2024ute` appears to give 56 ms for white matter at 3 T (its table is damaged in the text layer).
The teaching value may stay, but 70 ms carries most examples of this chapter, so its spread must be stated.
Corrected, add after the T2 table: «برای $T_2$ مغز، منابع حتی در ترتیب دو بافت هم‌نظر نیستند: یک پژوهش در ۳ تسلا برای ماده خاکستری ۸۰ و برای ماده سفید ۱۱۰ میلی‌ثانیه گزارش کرد [@wansapura1999t1]. ۷۰ و ۹۰ میلی‌ثانیه مقدارهای انتخابی این کتاب‌اند.»

**Wish 1 (WISH)** `_12-z-closing.qmd:321`, `_12-c-bloch.qmd:73`. «در جامدها افت مغناطش عرضی نمایی نیست» is true but has no source. Lowe and Norberg, "Free-Induction Decays in Solids", Phys. Rev. 107, 46 (1957): the abstract reports a beat structure in the decay of rigid lattices. Add the reference through `tools/add_ref.py`.

## The writer's open points

| Point | Result |
|---|---|
| Meiboom, Gill | Saul Meiboom, David Gill: confirmed by Meiboom's own note (Citation Classic, 22 Sept 1980) |
| Hahn | Erwin Louis Hahn: confirmed. His 1950 paper uses identical pulses and draws the echo for the 90 degree condition: the sentence in e is right |
| Torrey | "H. C. Torrey, Rutgers" confirmed on the paper; "Henry" is right from my own knowledge, no page opened that prints it |
| Tendon 0.4 ms | not supported, see W2 |
| Solids | supported, see Wish 1 |
| Stejskal–Tanner | abstract supports a smaller gradient during the RF pulse and a broad echo; "receiver bandwidth" is our wording, and the text gives it to a person of the story: fine |

## Recalculated by my own route, and right

Scripts: `_render/review-ch12-expert/a.py` (matrix exponential, rotation matrices, direct integrals, root finding; no import of the chapter's code).

- Opening answer 0.019, 0.56 µV, 0.87 pV; T2' 7.48, T2* 7.46 ms; 17 ms, 0.47 %; smallest |M| 0.20 at 156 ms; pulse factors 0.986 and 0.227; water loss 0.004 %.
- Signs: rotating frame, matrix $\mathbf A$, echo phase, axis of the refocusing pulse, $k$ and the Bloch–Torrey term.
- $T_2\le2T_1$: the proof is correct for full polarization, and its limit is stated honestly.
- Echo with 150 degrees: 0.902 against $\sin^2 75°\,e^{-1/30}=0.902$. Trains with 171 degrees: CP 0.331, CPMG 0.967 at echo 10; 178 degrees 0.930. The value 0.33 belongs to the Lorentzian line (a Gaussian gives 0.26).
- Inversion: 2981, 201, 263, 132, 2480 ms, 500/673 ms, 0.94. Ernst: 8.82 and 7.89 degrees, 0.0772, factor 6.5; approach 22 and 99 pulses; efficiency constant within 0.26 % to $T_1/4$.
- BPP: factors 3/10 and 3/20; 0.138 per second, 7.3 s; minimum 0.6158, 0.767 and 46.0 ns. Paschek (preprint opened): 0.280, 0.138, 154.1 pm, 2.16 ps.
- Diffusion: 596, 1069, 507 s/mm²; all factors; 36.8 degrees; 20.1 µm; 6.9 h. Source table: 2.02 at 20 °C.
- Exercises 1 to 16 and all self-tests, except the points above. The two-pool equations and their fast limit are right.
- Both tissue tables and the T2* values agree with the facts file, cell by cell.
- Sources opened in full text or abstract and in agreement: Meiboom–Gill (but W1), Torrey, Simpson–Carr, Livo, Paschek, Wansapura, Bojorquez, Bartha, de Bazelaire, Lu, Zhang, field-cycling study (nine participants, 0.2 mT), Stejskal–Tanner.

## Knowledge kept

Checked by the headings of the first draft against the inventory: nothing of substance is missing. The plan's table of corrections holds, except "one correlation time gives exponent 0 or 2" (M1) and the contrast at the Ernst angle, which needs its condition (M3).

## Could not check

- Full texts of Bloch 1946, BPP 1948, Ernst–Anderson: not opened. The BPP factors are checked against the standard dipolar result from my own knowledge and against Paschek's rate, not against the 1948 page.
- `rane2013blood`: value taken from the facts file, abstract not opened by me. Full text of the tendon paper: refused by the site.
- Not reopened: O'Reilly, Lena, Campbell-Washburn, Wright, Rooney, Jordan, Garrido, IT'IS, Caan, Kisel, Pierpaoli (only a summary of its abstract, without the 0.70).
- The figures were checked from their source files, their data and small page images, not at full size.
