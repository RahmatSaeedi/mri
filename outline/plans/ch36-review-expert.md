# Chapter 36, expert review (24 Dec 2026)

**Counts: WRONG 4, MISLEADING 5, UNCLEAR 4, WISH 3.** The arithmetic of the chapter is right: every number of the chain that I
recalculated agrees (list at the end). The faults are in inputs, in what a number is said to mean, and in the handover.
The answer (bench yes; 3 T human: chip barely, drawer board no; ball: no single gain) stands, but its deciding source must be replaced.

Own programs: `_render/review-ch36-expert/calc.py`, `ddc.py`; opened sources in `_render/review-ch36-expert/src/`.

## WRONG

**W1 (WRONG, decides the answer)** `_36-j-choice.qmd`, «انسان در ۳ تسلا»; also summary, `tbl-ch36-data`, «آنچه این وارسی نشان نمی‌دهد», ledger A-727, `human_range_3t`.
Now: «در تصویرهای دوبعدی انسان کمتر از ۷۵ و در سه‌بعدی کمتر از ۸۰ دسی‌بل بود. در آرایه‌های قلب و ستون فقرات کمتر از ۶۰ دسی‌بل بود … مقاله پهنای باند را نمی‌نویسد».
Problem: this is a one-page conference abstract of 2008. The same group published the full paper: Gabr et al., "MRI dynamic range and its
compatibility with signal transmission media", J Magn Reson 2009;198:137 (volume and page from memory; DOI 10.1016/j.jmr.2009.01.037, PMC2873084, opened). It has other, larger numbers
and it does give the bandwidths (table 1, 1806 images): 2D human below 82 dB, 3D up to 88 dB; head array (8 loops, 17.2 x 10 cm)
at most **87.6 dB, bandwidth 29 to 200 kHz**; birdcage 83.0 (44 to 75 kHz); spine 74.5; heart 72.4.
**Do not paste 87.6 into the table.** Their DR is 20 log(2 S0/σ), with σ the noise "in the real and imaginary channels". The chapter's D is a ratio of powers,
20 log(S0/(√2 σ)). So D = DR − 6.0 − 3.0 = **78.6 dB** (81.6 if their σ were that of the complex number; eq. 8 speaks for the first).
At a fixed echo the window does not depend on the bandwidth, because D and G_p fall together; what matters is the band at which D was measured. If 80 dB held at 50, 100, 200, 500 kHz, the
14-bit window is 10.4, 7.4, 4.4, 0.4 dB. The head array was measured at 200 kHz or less, so D at 200 kHz is 78.6 dB at most. Hence 80 dB is a sound upper value, for a better
reason than the one printed. The 75 dB row (2D) has the same definition problem: 82 − 9 = 73.
The paper also says: larger persons add "a few dB", and a margin of 10 dB is advisable. With D = 88.6 the 14-bit chip is 4.2 dB short, 16 bits keep 2.8 dB (sheet value 80.1) or lack 2.3 dB (75.0).
And it says that the scanner itself, a commercial 3 T machine, used a **14-bit converter at 80 MHz with extra attenuation near the centre of k-space**. That is the best evidence
the chapter could have for lesson e, and it corrects «آنچه کنار گذاشته شد», which presents this as a weak option.
Paste: «در یک دستگاه ۳ تسلای تجاری، ۱۸۰۶ تصویر و حجم را سنجیدند [@gabr2009range]. بزرگ‌ترین نسبت انسان، در آرایه هشت‌حلقه‌ای سر و با باندهای ۲۹ تا ۲۰۰ کیلوهرتز، ۸۷٫۶ دسی‌بل بود. ولی تعریف آن‌ها دو برابر قله را بر نوفه یک کانال تقسیم می‌کند. با تعریف این فصل، که نسبت دو توان است، ۹ دسی‌بل کمتر می‌شود: حدود ۷۹. ما ۸۰ دسی‌بل را می‌گیریم. نویسندگان برای آدم‌های بزرگ‌تر و توالی‌های دیگر ۱۰ دسی‌بل ذخیره پیشنهاد می‌کنند. با چنین ذخیره‌ای، ۱۴ بیت با یک بهره بس نیست.»
And in «آنچه کنار گذاشته شد»: «تراشه ۱۴ بیتی با بهره کمتر در مرکز فضای $k$: کار می‌کند و دستگاه تجاری آن اندازه‌گیری همین کار را با ۱۴ بیت و ۸۰ میلیون نمونه در ثانیه می‌کرد [@gabr2009range]؛ ولی هر اسکن به کالیبراسیون دو بهره وابسته می‌شود.»
Self-test 2 of j («در آرایه قلب، $D$ کمتر از ۶۰»): 72.4 − 9 = 63; write «حدود ۶۳» (drawer board: window +11 dB, the answer stays).

**W2 (WRONG)** Opening, and `_36-a-levels.qmd` after table 36.1.
Now: «در لبه فضای $k$ سیگنال از نوفه همان حلقه هم کوچک‌تر است»; «نوفه باند تصویر فقط ۰٫۰۳ پله است. اکوهای لبه فضای $k$ از این هم کوچک‌ترند.»
Problem: false for this ball, by the chapter's own table and figure 36.6: line 127 is at −91 dB, coil noise at −103 dB; the curve never reaches the noise line. The edge echo is
6200/35 000 = 0.17 step in amplitude, larger than 0.03. (Only the zeros of the oscillation go below.)
Paste (opening): «در لبه فضای $k$ سیگنال ده‌ها هزار بار کوچک‌تر است، و جزئیات تصویر را همین اکوهای ضعیف می‌سازند.»
Paste (a): «نوفه باند تصویر فقط ۰٫۰۳ پله است. اکوهای لبه فضای $k$ هم کمتر از یک‌پنجم پله‌اند. به نظر می‌رسد که مبدل هیچ کدام را نمی‌بیند.»

**W3 (WRONG)** `_36-e-centre.qmd`, table 36.4, figure 36.6, «بیرون از آن‌ها هر اکو دست‌کم ۴۰ دسی‌بل کوچک‌تر», self-test 1 and its answer.
Problem: the formula is that of a ball seen with **uniform** sensitivity. The signal here comes from **one of 32 loops**, which sees mainly the near surface; its echoes fall more slowly.
How I know: ball of 9 cm times the quasi-static field of a loop of 4.7 cm radius, 1.5 cm from the surface, 3-D Fourier transform, grids of 96 and 160 (same result to 0.3 dB; no wave effects). Largest echo of the lines at a distance, dB below the centre,
readout across the loop axis / along it:

| distance | 1 | 2 | 3 | 4 | 8 | 16 | 32 |
|---|---|---|---|---|---|---|---|
| chapter (uniform) | −6 | −18 | | −31 | −43 | −55 | |
| one loop | +1 / +1 | −6 / −6 | −11 / −21 | −14 / −24 | **−22** / −37 | −35 / −50 | −49 / −57 |

Consequences: the design survives, narrowly: with radius 8 a step of 20 dB leaves 2 dB, 12 dB is comfortable; 33 → 95 % and 62 → 95 % stay. But the answer to self-test 1 (18 dB
for radius 2) would overload the converter by 7 to 12 dB. A neighbouring line can also be about 1 dB larger than the centre, so «همان توالی بدون کدگذاری فاز … بزرگ‌ترین اکوی تصویربرداری است» holds only approximately; the 3 dB cover it.
Correction: calculate table and figure with the loop, or say openly that they hold for uniform sensitivity and print the loop value where the step is chosen. Paste: «این جدول برای سیم‌پیچی است که همه گوی را یکسان می‌بیند. یک حلقه کوچک بیشتر آبِ نزدیک خود را می‌بیند و اکوهای آن آهسته‌تر کم می‌شوند: در مدل ساده ما، در فاصله ۸ سطر فقط ۲۲ دسی‌بل. پس ۲۰ دسی‌بل بهره بیشتر هنوز ممکن است، ولی جای زیادی نمی‌ماند.»
Self-test 1, answer with the loop: «سطر سوم حدود ۱۱ دسی‌بل پایین‌تر است؛ حداکثر حدود ۱۱».

**W4 (WRONG as an argument)** `_36-g-clock.qmd`. Now: «اگر گیرنده در هر سطر یک نمونه ۸ نانوثانیه‌ای زودتر یا دیرتر شروع کند، فاز در دستگاه رومیزی ۶ درجه و در ۳ تسلا یک دور کامل عوض می‌شود.»
Problem: a full turn is no change of phase. 368° is 8°, almost harmless: the opposite of the intended lesson. The 3 T receiver also has samples of 10 ns, not 8.
Paste: «اگر گیرنده در هر سطر یک نمونه زودتر یا دیرتر شروع کند، فاز در دستگاه رومیزی (۸ نانوثانیه) ۶ درجه و در ۳ تسلا (۱۰ نانوثانیه) ۴۶۰ درجه، یعنی یک دور و ۱۰۰ درجه، عوض می‌شود. در ۳ تسلا حتی ۱ نانوثانیه ۴۶ درجه است.»

## MISLEADING

**M1** Criterion against calculation, opening and `_36-d-gain.qmd`. The criterion is «همه نوفه‌ای که پس از پیش‌تقویت‌کننده افزوده می‌شود»; the calculation charges **only the converter**. Cable (3 dB) and receiver
(8 dB) of chapter 34 raise 0.5 to 0.571 dB and use 0.8 % of the 5 %. Then the 9.7 becomes 10.4 dB at 3 T: windows 3.7 (chip), 10.7 (16 bits), −6.4 (board). Bench: lowest gain 52.0 instead of 51.5, loss at 60 dB 1.4 % instead of 0.7 %.
No decision changes. At the low gain of the ball the variable stage works as an attenuator and is noisier still (not calculated).
Paste (d-gain): «این ۹٫۷ همه سهم ۵ درصد را به مبدل می‌دهد. کابل و تقویت‌کننده‌های میانی @sec-ch34 خود حدود ۰٫۸ درصد می‌گیرند؛ با آن‌ها هر پنجره حدود ۰٫۷ دسی‌بل باریک‌تر می‌شود.» And change the claim at 60 dB to «نوفه مبدل فقط ۰٫۷ درصد …».

**M2** Handover: `clinical_gain_total` = 27.3 dB **is a trap**. It is the low gain for the ball, not the gain of a human scan (50.4 dB), and it already contains preamplifier and cable (+25 dB). A chapter that reads it by name puts human images 23 dB too low
(SNR left 62 %), or adds 28 dB a second time. Rename to `clinical_gain_ball_centre` and add `clinical_gain_human` 50.4, `clinical_variable_gain_min/max` 2.3 and 25.4, note "includes +25 dB of preamplifier and cable". No program reads the key yet.
Missing for 38 to 45: `*_converter_full_scale` (10.0 / 12.9 dBm), `*_converter_snr` (63.0 / 80.1), `*_seen_frequency` (2.128874 / 27.732 MHz, zone 1 / 3, not reversed), `*_register_bits` (52 / 39), `*_fir_taps` 61,
`*_filter_fill_time` (about 0.31 ms / 31 µs; a late start of the window is needed in 39, 41, 42), `clinical_channels` 64. The note "chosen on paper" is wrong for the bench board, which exists.

**M3** «هر بیت کمتر چه بهایی دارد؟» The question speaks of the bits on the box; the answer (6 dB of window) holds for **effective** bits. For the chapter's converters the two are very different: with all other noise unchanged,
14 → 13 → 12 nominal bits costs the drawer board 0.06 and 0.3 dB in all, the bare chip 0.6 and 2.5 dB. 6 dB per bit is right only where rounding dominates. This is the real punch line and is not said.
Paste after table 36.9: «این بیت‌ها بیت مؤثرند. اگر از برد کشو دو بیت روی جعبه کم کنیم و بقیه نوفه آن همان بماند، نسبت فقط ۰٫۳ دسی‌بل بدتر می‌شود: آن دو بیت از پیش زیر نوفه بودند.»

**M4 (safety)** The story starts with a hospital machine and a board from a drawer and asks whether the board suffices "for the 3 T machine". Nowhere is it said that nobody connects it. The scope section speaks only of proof.
Paste, opening after the question: «این پرسش روی کاغذ است. هیچ گیرنده یا برد دست‌سازی به سیم‌پیچ یا دستگاه بیمارستان وصل نمی‌شود، نه با گوی آب و نه با انسان: چنین اتصالی می‌تواند مدارهای محافظ سیم‌پیچ را از کار بیندازد و به بیمار و دستگاه آسیب بزند.» Repeat the first half in the scope section and in lesson l.

**M5** Table 36.8 takes the 16-bit converter at 80.1 dB, which the sheet gives at 9.7 MHz; at 128 MHz it prints 75 (opened). The text uses the smaller value only in a half sentence. The column should show both: human 3D 11.4 / **6.3**, 85 dB 6.4 / **1.3**, ball −11.7 / −16.8. The argument that small echoes see
the smaller noise is sound for jitter, but 135 fs explains only 76.7 dB; the rest is unexplained. «دلیل اصلی … پنجره ۱۱ دسی‌بلی است» → «پنجره‌ای میان ۶ و ۱۱ دسی‌بل است».

## UNCLEAR

**U1** `eq-ch36-enob`: the data sheets calculate effective bits from SINAD, noise **and distortion** (AD9656 prints 12.9 bits; the chapter 13.0). Paste: «برگه‌های داده در این رابطه اعوجاج را هم به نوفه می‌افزایند؛ ما فقط نوفه را گرفته‌ایم.»

**U2** `[@lu2017clock]`: «همین آرتیفکت را دیدند» is right, but it was a stored image played from one console to another, not a scan. Paste: «پژوهشگرانی که برای حلقه بی‌سیم کار می‌کنند، داده یک تصویر را میان دو کنسول با دو ساعت فرستادند و همین آرتیفکت را دیدند؛ با فرستادن ساعت از بین رفت».

**U3** `[@marcos2023]`: 0.18 rad is the spread over all echoes of a CPMG train; a fifth of them reached 0.06. It contains every cause, not only the start time. Paste: «پراکندگی فاز اکوها، از همه علت‌ها با هم، حداکثر حدود ۰٫۱۸ رادیان بود».

**U4** Jitter in the bore: 0.3 ps is the test set-up of 2014; the later platform of the same group, which made the images quoted in lesson m, reports 0.54 ps (abstract 2016). Give both. The 2014 abstract calls the clock the limit of its SNR: that is with a large test tone, as the chapter argues.

## WISH

**H1** Promise of chapter 20 («رواداری میدان مرکز … @sec-ch36») is not kept. One sentence in f: «اگر میدان مرکز ۰٫۸ درصد با طرح فرق کند، بسامد ۱ مگاهرتز جابه‌جا می‌شود. نوسان‌ساز عددی آن را دنبال می‌کند و دو مدار تشدید فقط ۰٫۲ دسی‌بل ضعیف‌ترند؛ حلقه‌ها را باید دوباره تنظیم کرد.»
The promises of chapters 2, 4, 6, 10, 11 and 34 are kept.

**H2** Kept from the old version but thinner: sigma-delta converters (for the low field) appear only as a fibre link; half-band filters are "named" according to the plan but not in the text. One line each in m and h. The plan's list «corrected» should add: old process gain 10 log(f_s/B) was 3 dB too large.

**H3** Jitter figure: the fast wave has 10 times, not 60 times, the frequency; add «شکل به مقیاس نیست».

## The answer under other assumptions (window, dB; 3 T human, D = 80 unless said)

| Change | chip, 14 bits | 16 bits |
|---|---|---|
| as printed | 4.4 | 11.4 |
| values near 128 MHz (72.6 / 75.0) | 3.9 | 6.3 |
| cable and receiver of ch. 34 included | 3.7 | 10.7 |
| 2 % loss instead of 5 % | 0.2 | 7.2 |
| 6 dB kept free instead of 3 | 1.4 | 8.4 |
| 10 dB kept free | −2.6 | 4.4 |
| 80 dB measured at 50 kHz / 500 kHz | 10.4 / 0.4 | 17.4 / 7.4 |
| excited volume doubled, same noise (+6 dB) | −1.6 | 5.4 |

"Barely" is therefore the right word for 14 bits, and 16 bits is a robust choice except with 10 dB reserve and the 128 MHz value together (−0.7).

## Recalculated by my own route, agrees

Ball signal: quasi-static dipole −18.6 dBm (chapter 34: −17.4 with wave effects), noise −120.5; bench −61.4 / −129.7 / 68.3 dB, 0.25 and 2 litres; volts and steps; margins 9.66 and 6.30; gains 51.5/68.4, 43.1/24.4; all windows; table of missing bits; Friis example
(33.9, 0.79, 0.967, 2.8 dB); jitter table; zones, aliases, attenuations for 125, 122.88, 100, 80, 50 MS/s; folded noise with the filter only 0.08 % above the wanted zone; tuning word; CIC droop 0.984, folded bands −102 and −77 dB; delay 160.0 and 16.0 µs and largest error below 0.01 % of the peak in both receivers, with my own chain
(ordinary averages, own FIR), also undersampled at 127.7 MHz; phase line −56.3 dB; EPI 12.8 samples; 84° (chapter 85) for 25 µs; derivation 5 and the correction of exercise 6; data rates.

Opened, text agrees with the source: LTC2145 (73.1; 72.6 at 140 MHz; 1.25 LSB; 750 MHz), AD9656, Tourigny-Plante (63 dB, 10.2), Red Pitaya comparison, SDRlab and Gen 2 pages, Otake, Wu (2.1173), Reber 2014 and 2016, Guallart-Naval (tables I and II), Erbrecht (abstract), Fan (81 dB in 200 kHz: directly comparable with D), Nexus (16 bits, 40 MS/s), AMD RFSoC (at most 16).

## Not checked

Reber 2020 and Hogenauer (not opened); the Philips paper only for "conversion in the coil"; LTC2185 only as one line of the LTC2145 sheet; bench B1 per root watt and loop resistance taken from chapters 33 and 34; W3 without wave effects; the overload images only by their logic; print pages p08 to p43 only on the contact sheets, p44 to p49 not looked at (read in the source); no hardware.
