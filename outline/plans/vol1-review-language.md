# Volume 1 (chapters 1 to 10): do the ten chapters speak one language?

Read-only review, 2026-12-24. Paths are relative to `chapters/`. The line numbers were looked up by script when this report was written; the
chapter files changed during the review (24 Dec, 07:49), so search for the quoted text if a line has moved.

## Counts

| Severity | Findings |
|---|---|
| WRONG | 1 |
| MISLEADING | 5 |
| UNCLEAR | 9 |
| WISH | 9 |

The base is sound. Settled words, precession sense, transform sign, $\gamma$, $k_B$, the machine values and the order of the closing sections agree
(last section). The faults sit where one chapter uses a quantity that another has defined: copper, bandwidth, thermal conductivity, skin depth.

## WRONG

| # | Place | Present | Problem | Corrected text |
|---|---|---|---|---|
| R1 | `05/_05-z-closing.qmd:70` (exr-ch05-12); answer `05/_05-z-closing.qmd:118`; `companion/ch05/steps.py:418-419` | `$5.96\times10^7\ \mathrm{S/m}$`; answer `0.0134` | Copper is $5.80\times10^7$ in Ch 8 (`_08-f-electric`, `_08-m-examples`, data table) and $1.7241\times10^{-8}\ \Omega\,$m, the same value, in Ch 7. Both cite `nbs1966copper`. No source for 5.96 in the Ch 5 ledger. | `$5.80\times10^7\ \mathrm{S/m}$`; in the answer `$D=1/(\mu_0\sigma)=0.0137\ \mathrm{m^2/s}$`. The time stays 3.0 ms (2.95; it was 3.04). Change 5.96e7 to 5.80e7 in both lines of the program. |

## MISLEADING

| # | Place | Present | Problem | Corrected text |
|---|---|---|---|---|
| M1 | `10/_10-j-noise.qmd:23`, `10/_10-j-noise.qmd:26`, `10/_10-j-noise.qmd:48`, `10/_10-j-noise.qmd:55`, `10/_10-z-closing.qmd:19` | bandwidth `\Delta f` | $\Delta f$ is the signed offset $f_0-f_{ref}$ in Ch 2, 4, 5, 9 and in `story.md`. The same formula has $B$ in Ch 6. One law, two forms. | In all 5 places `\Delta f` → `B`. First place: «مربع ولتاژ مؤثر در پهنای باند $B$ ($B$ در این درس میدان مغناطیسی نیست) چنین است:». Pattern `\\Delta f` in `10/*.qmd`: 5 hits, all to change. Do not touch any other chapter. |
| M2 | `10/_10-f-conduction.qmd:12` | «در @sec-ch05 دیدیم که … ضریب آن رسانندگی گرمایی $k$ است.» | Ch 5 writes $\kappa$ for it (`05/_05-h-diffusion.qmd:9`, and $k$ there is a spring constant). The sentence sends the reader to a symbol that is not there. | «… ضریب آن رسانندگی گرمایی است. آن را در @sec-ch05 با $\kappa$ نشان دادیم؛ از اینجا به بعد، مانند جدول‌های مواد، $k$ می‌نویسیم. ($k_B$ ثابت بولتزمان است.)» Keep the $k$ formulas. |
| M3 | `10/_10-s-studio.qmd:38`, `10/_10-s-studio.qmd:60`, `10/_10-s-studio.qmd:92` | «پوسته‌ای به ضخامت»، «ضخامت پوسته» | The term is «عمق پوستی» (glossary, Ch 8). A reader cannot find it in Ch 8 under the new name. | 1: «جریان در لایه‌ای به ضخامت عمق پوستی، $\delta=\sqrt{2\rho/\omega\mu_0}$، می‌گذرد». 2: «عمق پوستی در ۲۹۳ کلوین». 3: «مقایسه عمق پوستی با شعاع سیم». Pattern `ضخامت پوسته\|پوسته‌ای به ضخامت`: 3 hits. NOT the shell around the cold mass (`_10-g-radiation`) or the spheres of Ch 1 and 7. |
| M4 | `10/_10-s-studio.qmd:37` | «میدان در مرکز به ازای هر آمپر $b=\mu_0/2a$ است (…)» | The cited chapter writes $\mu_0I/(2R)$. In the studio $R$ is the resistance of the same loop, so a reader who compares meets $R$ with two meanings. | «میدان در مرکز به ازای هر آمپر $b=\mu_0/(2a)$ است (همان رابطه @eq-ch07-loop در $z=0$؛ آنجا شعاع حلقه $R$ بود و اینجا $R$ مقاومت است).» |
| M5 | `10/_10-s-studio.qmd:9` | «دو سیم‌پیچ جداگانه لازم است: …» | "The receive coil of the bench machine" has 1 Ω in Ch 2 (10 µH) and in Ch 6; here it is a single loop of a few milliohms. It reads as a contradiction. | Add at the end of the paragraph: «این دو حلقه یک‌دور برای همین تمرین فرض شده‌اند؛ سیم‌پیچ ۱ اهمی @sec-ch02 و @sec-ch06 چیز دیگری است.» |

## UNCLEAR

| # | Place | Present | Problem | Corrected text |
|---|---|---|---|---|
| U1 | `10/_10-s-studio.qmd:23`; `10/_10-f-conduction.qmd:38` | 16.9 nΩ·m at 293 K | Ch 7 has 17.24 at 20 °C, from a standard. The 2 % lies inside the stated 15 %, but nobody says so. Hence also $\delta=44.9$ µm here and 45.3 µm in Ch 8. | Add to the caption of tbl-ch10-copper: «در ۲۹۳ کلوین، این رابطه حدود ۲ درصد کمتر از مقدار سند @sec-ch07 ($17.24$) می‌دهد.» Do not change the numbers. |
| U2 | `02/_02-h-phasor.qmd:3` | «خودالقایی $L=10$ میکروهانری» | Settled word: القاوری. This is also its first use in the book, before the definition in Ch 7. | «القاوری $L=10$ میکروهانری (@sec-ch07-h-inductance)» |
| U3 | `10/_10-j-noise.qmd:19` (twice in the line) | «از صافی مقاومت و خازن … این صافی» | The word is «فیلتر» in Ch 4 (31 hits) and in the glossary. | «از فیلتر مقاومت و خازن می‌گذرد. مربع بهره این فیلتر» |
| U4 | `01/_01-j-potential.qmd:59`; glossary row "Helmholtz theorem" | «هلمهولتز» | One man, two spellings: «هلمهولتس» in Ch 7 and in the glossary row "Helmholtz pair". | «هلمهولتس» in both (the glossary row by the coordinator). |
| U5 | `02/_02-j-residue.qmd:76` | «در طیف‌سنجی» | The glossary and Ch 9 have «طیف‌نگاری». | «در طیف‌نگاری» |
| U6 | `08/_08-m-examples.qmd:10` | «تخمین می‌زنیم» | A calculation with a formula; decisions.md keeps «تخمین» for a rough guess. | «برآورد می‌کنیم». The two hits in Ch 7 (`_07-m-power`, `_07-z-closing`) are orders of magnitude: leave them. |
| U7 | `02/_02-f-sum.qmd:53` | «زاویه بردارها در طول نمونه یکنواخت تغییر می‌کند» | «یکنواخت» is only for "the same everywhere"; here the angle is not the same everywhere. | «زاویه بردارها در طول نمونه به صورت خطی تغییر می‌کند» |
| U8 | `02/_02-g-image.qmd:37`; `06-probability-noise-estimation.qmd:25` | «نوفه» is used from Ch 1 on and never introduced; only «نوفه گرمایی» and others get bold and English | Writer brief: each term once in bold with its English name. | Ch 2: «نوفه، یعنی تغییر تصادفی و ناخواسته سیگنال (@sec-ch06)، به فاز خطایی می‌دهد که …». Ch 6: «چهار درس نخست درباره خود **نوفه** ([noise]{.ltr}) است، یعنی بخش تصادفی و ناخواسته سیگنال: …» |
| U9 | `03/_03-z-closing.qmd:75`; `04/_04-j-alias.qmd:68`; `08/_08-h-tube.qmd:56`; `08/_08-i-gradient.qmd:65` | «انحراف معیار»، «کرایوستات»، «سپر گرمایی» | Used before the bold introduction (Ch 6 and Ch 10), without a pointer. | Ch 3 and 4: «انحراف معیار (@sec-ch06-a-readings)». Ch 8: «کرایوستات، یعنی ظرف عایق آهنربا (@sec-ch10)»; «سپر گرمایی، یعنی پوسته‌ای سرد که جلوی تابش گرما را می‌گیرد (@sec-ch10-g-radiation)،» |

## WISH

| # | Place | Fault and proposal |
|---|---|---|
| W1 | Parts per million has five forms: «۰٫۱ در میلیون» `01/_01-z-closing.qmd:53`; «میلیونیم» `02/_02-z-closing.qmd:5`, `02/_02-z-closing.qmd:54`, `02/_02-z-closing.qmd:107`; «قسمت در میلیون» Ch 4, 5, 7; [ppm] Ch 8 | «۰٫۱ قسمت در میلیون» and «۰٫۰۵ قسمت در میلیون»; «۱۱۷ قسمت در میلیون میدان»; «بر حسب میکروتسلا و قسمت در میلیون»; «۱٫۱ قسمت در میلیون». NOT plain fractions: `_03-z-closing` («یک‌میلیونیم»), `_05-g-stiff` («دو میلیونیم مقدار آغازین»), `_07-z-closing` («یک میلیونیم»), `_08-b` (definition). |
| W2 | Table captions without a full stop: 33 of 82 (Ch 2: 4, Ch 3: 4, Ch 4: 7, Ch 5: 2, Ch 6: 11, Ch 7: 1, Ch 8: 3, Ch 10: 1). All 133 figure captions end with a stop or a question mark. | Pattern `^(: .*[^.؟ ]) +(\{#tbl-)` → `\1. \2`: 33 hits in Ch 1 to 10, all to change. |
| W3 | Titles of supplementary lessons: «درس تکمیلی: …» in Ch 1 to 6 and 8 | `07/_07-l-potential.qmd:1` → «درس تکمیلی: پتانسیل برداری»; `07/_07-m-power.qmd:1` → «درس تکمیلی: بردار پوینتینگ و گرمای بافت»; `09/_09-i-coupling.qmd:1` and `09/_09-j-higher.qmd:1`: «تکمیلی:» → «درس تکمیلی:». The three of Ch 10 have no mark: `10/_10-i-statistics.qmd:1`, `10/_10-j-noise.qmd:1`, `10/_10-k-below.qmd:1` → put «درس تکمیلی: » before each title. Also Ch 9 «مثال‌ها» → «مثال‌های حل‌شده». |
| W4 | Two-part figure captions: «راست: … چپ: …» in Ch 5 (4) and Ch 6 (2); «چپ: … راست: …» in Ch 2 (1), Ch 7 (5), Ch 8 (5) | Persian is read from the right. Exchange the two halves in the 11 captions; the pictures stay. Places: `_02-j-residue`, `_07-b-gauss`, `_07-c-force`, `_07-d-loop`, `_07-f-ampere`, `_07-g-faraday` (first figure), `_08-a`, `_08-b`, `_08-c`, `_08-h`, `_08-k`. NOT the figures whose content runs in time or space from right to left. |
| W5 | Form of answers | Ch 1 to 8: one list under «**خودآزمایی‌ها.**», each item with the lesson title. Ch 9 (10 items) and Ch 10 (11): «**خودآزمایی، @sec-…:**». Exercises are a numbered list everywhere, but «**@exr-ch09-N.**» in Ch 9. Bring Ch 9 and 10 to the common form. |
| W6 | Ch 9 closing | `09/_09-z-closing.qmd:205`: «عدد» → «کمیت». `09/_09-z-closing.qmd:211`: «۲۵٪ (اتاق)؛ دست‌کم ۹۹٪» → «۲۵ درصد (اتاق)؛ دست‌کم ۹۹ درصد» (the only «٪» of the volume). The tools section lacks the two bold openings of the other nine: «**وارسی با راهی دیگر.**» and «**آنچه این وارسی نشان نمی‌دهد.**». |
| W7 | Bold with English name in two chapters: شار مغناطیسی, گردش, قانون آمپر, چگالی جریان, پتانسیل برداری (Ch 1 and 7); فراجهش (Ch 4 and 5) | Keep the second explanation, drop the bold and the English name, and point back as `_05-b-first-order` does with «همان **ثابت زمانی** فصل ۱». Example, `07/_07-g-faraday.qmd:12`: «شار مغناطیسی (@sec-ch01-f-flux) مانند شار الکتریکی تعریف می‌شود: …». Others: `07/_07-f-ampere.qmd:13`, `07/_07-f-ampere.qmd:68`, `07/_07-l-potential.qmd:15`, `05/_05-c-damping.qmd:48`. Glossary: فضای هیلبرت has first_chapter 9 but stands in bold in Ch 4 (`_04-k-functional`) without English. |
| W8 | Single words | `02/_02-i-analytic.qmd:47` «میدان ایستا» → «میدان ساکن» (Ch 7, 8). `01/_01-c-taylor.qmd:75` «نگهدارنده‌ای» → «نگه‌دارنده‌ای» (8 hits elsewhere). `01/_01-z-closing.qmd:285` «بیو و ساوار» → «بیو–ساوار». `01/_01-i-curl.qmd:105` «واحد سطح» → «یکای سطح» (16 hits of the form «یکای …»). `10/_10-s-studio.qmd:73` «جذر» → «ریشه دوم»; the same in `01/_01-e-gradient.qmd:21`. `08/_08-e-cavity.qmd:9` «با $1/r^3$ کم می‌شود» → «با $1/r^3$ متناسب است». `07/_07-i-reciprocity.qmd:62` «گویی از آب» (first words, read "as if") → «یک گوی آب». `10/_10-a-first-law.qmd:32` «تنها کار، کار انبساط باشد» → «یگانه کار، کار انبساط باشد». |
| W9 | `10/_10-z-closing.qmd:103` | $T_1$, $T_2$ are temperatures here and relaxation times in the rest of the book: write $T_a$, $T_b$. In the summary `10/_10-z-closing.qmd:12` $R$ is the gas constant and, seven rows on, a resistance: add «$R$ ثابت گازها» to the condition cell. |

## Symbols by chapter

Only letters that carry more than one meaning in the volume. "said" = the text warns the reader.

| Symbol | Meanings (chapter) | Judgement |
|---|---|---|
| $\Delta f$ | signed offset (2, 4, 5, 9); bandwidth (10) | M1 |
| $B$ | field (all); bandwidth (6, said) | good |
| $k$ | spatial frequency (2, 4); spring constant (5); thermal conductivity (10) | M2 |
| $\kappa$ | condition number (3); thermal conductivity (5) | far apart, defined at use |
| $R$ | radius (1 sphere, 7 loop); resistance (2, 5, 6, 7 said, 8, 10); gas constant (10) | M4, W9 |
| $a$ | radius of coil (1), of loop (10), of wire, tube or cavity (8), of body (7); heat loss coefficient (5) | defined at use |
| $\sigma$ | singular value (3); standard deviation (6); conductivity (5, 7, 8); Pauli matrices (9); Stefan–Boltzmann (10) | defined at use |
| $\rho$ | distance from axis (1); proton density (4); mass density (5; $\rho_m$ in 7); correlation (6); charge density (7); density matrix (9, said); resistivity (10) | defined at use |
| $N$ | turns (1, 7); number of samples (4, 6); demagnetizing factor (8); noise sum (10 studio) | defined at use |
| $Q$ | receiver channel (2); quality factor (2, 5, said); heat (10, with $\mathcal Q$ for quality) | good |
| $\gamma$ | gyromagnetic ratio; propagation constant (8, said) | good |
| $T_1$, $T_2$ | relaxation times; temperatures (10) | W9 |
| mean square voltage | $\overline{v_n^2}$ (6); $\langle v^2\rangle$ (10) | same quantity; the text of Ch 10 refers to Ch 6; leave |

## Rules that should enter decisions.md

1. Copper at 20 °C: $1.724\times10^{-8}\ \Omega\,$m $=5.80\times10^7$ S/m [@nbs1966copper]. A fit for low temperature may differ by 2 % if the text says so.
2. $\Delta f$ is only the signed offset $f_0-f_{ref}$. Bandwidth is $B$ in noise formulas, with a warning at the first use.
3. Thermal conductivity is $k$ from Ch 10 on; Ch 5 keeps $\kappa$.
4. Loop radius $R$ in field formulas; $a$ where the loop also has a resistance, and the text says so.
5. Words: عمق پوستی (not ضخامت پوسته); فیلتر (not صافی); هلمهولتس; طیف‌نگاری; میدان ساکن (not ایستا); ریشه دوم (not جذر); نگه‌دارنده; یکای سطح.
6. Field and frequency deviations: «قسمت در میلیون» in prose, [ppm] in tables and in lessons with many such values (Ch 8). «میلیونیم» only for a plain fraction.
7. Every table caption ends with a full stop.
8. A caption with two pictures begins with «راست:».
9. «درس تکمیلی: » stands in the title of every supplementary lesson.
10. One form of answers: the list of Ch 1 to 8.
11. A term is bold with its English name once in the book. A later chapter repeats the meaning with a reference, without the English name.

## Checked and in agreement

- **Rotation and sign:** clockwise seen from $+z$, $e^{-i\omega_0t}$, $\mathbf R_z(-\omega_0t)$, kernel $e^{-i2\pi ft}$, line at $-\Delta f$ (Ch 2, 3, 4, 5, 9). Ch 2 warns that circuit phasors use $e^{+i\omega t}$. Amplitude and r.m.s. are named where they occur; the coil examples of Ch 7 use amplitude, the noise of Ch 6 and 10 r.m.s.
- **Values:** $\gamma/2\pi$ 42.577; $k_B$; 2.129 and 127.7 MHz; 88.45 H, 500 A, 11.06 MJ; helium 1.40 L/h, about 750, 1500 L; muscle 0.719 S/m and 1090 kg/m³; water signal 0.58 µV; polarization $1.74\times10^{-7}$; fat–water 3.4 ppm (Ch 4 gives 3.6 at 20 °C with its source); $T_2^*$ 7.46 ms (Ch 4 and 12); brain $T_2$ about 100 ms at 50 mT (facts file: 102). Other $T_1$, $T_2$ values are marked as assumptions.
- **Settled words:** no hit for the rejected forms (نویز, اندوکتانس, سولنوئید, حرارت, رزونانس, آلایش, شرط اولیه and others). «فرکانس» only in «رادیوفرکانس». «هم‌پوشانی» (3) means overlap: leave.
- **Form:** same names and order of the closing sections in all ten chapters; same names of the boxes; no Latin digits found in prose.

## Not checked

- Most lessons were searched by script, not read from beginning to end; an idea named by an ordinary phrase can have escaped.
- The first draft, the ledgers (except for the copper value) and the web were not used. Numbers were compared between chapters, not recalculated, apart from R1.
- Figures: words in the `.tex` files were searched, the pictures were not looked at. So W4 rests on the captions alone. Programs: only the copper value of Ch 5.
- Data tables mix Persian and Latin digits in cells with words. The writer brief does not decide this case, so no edits are proposed.

## Log of the corrections (2026-12-24)

| Item | Result | Remark |
|---|---|---|
| R1 | done | Text, answer (0.0137; 3.0 ms), `steps.py` (constant `SIGMA_CU`), expected file written by the program, new test by hand calculation, ledger entry A-104, new row in the data table of Ch 5. |
| M1 | done | All 5 places. The key idea and the summary row also say that $B$ is the bandwidth, because they are read alone. |
| M2 | done | "in Ch 5" became "there": the sentence already names the lesson. |
| M3 | done | First place changed further: «برای حساب مقاومت، جریان را در لایه‌ای به ضخامت عمق پوستی … می‌گیریم». The real current is not confined to one skin depth (Ch 8). |
| M4 | done | |
| M5 | done | Wording: each coil of the exercise is taken as a loop of one turn; the coil of 1 ohm is another coil. |
| U1 | done, changed | "about 2 %" holds for RRR 100 only (RRR 50: 0.8 %, RRR 300: 2.6 %); the caption names RRR 100. |
| U2, U3, U5, U6, U7, U8 | done | |
| U4 | done | Text and glossary row. |
| U9 | done, changed | Ch 3: pointer after the number. Ch 8: both words are explained at their first use (`_08-h-tube`); `_08-i-gradient` points back to it. |
| W1 | done | |
| W2 | done | 33 captions. |
| W3 | done | Also deleted: «این درس تکمیلی است.» in `_10-i`, `_10-k` (the title says it now). |
| W4 | done | All 11 pictures were looked at; right and left were correct in each. Ch 8 boundary: right, middle, left. |
| W5 | done | Form only; no answer changed. |
| W6 | done | |
| W7 | done | Hilbert space: English name now in Ch 4, plain word with pointer in Ch 9; glossary row: first_chapter 4 and a general definition (the old one covered quantum states only). |
| W8, first item | refused | By the coordinator: «میدان ایستا» stays. |
| W8, other items | done | |
| W9 | done | $T_1$ in the rows on helium stays: it is defined there and in `_10-d-helium`. |
| Extra | done | Ch 2: English name added to «ضریب کیفیت» (reported by `check_terms`). |
| Ch 25 review, section 3 | done | The five ready texts for Ch 10 (`_10-f`, `_10-g` twice, `_10-m` twice); the values were compared with the present text of Ch 25. |
