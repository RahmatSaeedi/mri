# Chapter 40, expert review (2026-12-24)

**Counts: WRONG 4, MISLEADING 7, UNCLEAR 3, WISH 5.** All arithmetic printed in the chapter was recalculated (`_render/review-ch40-expert/calc.py`) and agrees; the faults are in facts about the boards and projects, and in what the tests are said to prove.
Files: `chapters/40/_40-*.qmd`. Web pages opened 2026-12-24.

## WRONG

**W1 (WRONG) The named 14-bit board does not have a 50-ohm output. `_40-i-answer`, first two sections, fig-ch40-load, exercise answers; `A-840`.**
Now: «تنظیم را به ۱ مگااهم برمی‌گرداند. ۱۱۵ می‌بیند.» and «درون هر خروجی رادیویی معمولاً ۵۰ اهم با منبع سری است».
Problem: the maker measured the output impedance of the *original* STEMlab 125-14, the generation of tbl-ch40-boards (its source is the ORIG_GEN page). Around 2 MHz it is only a few ohm to a little above ten: about 13 ohm in the page of the original board, about 3 ohm (curve "Gen1") in the comparison on the Gen 2 page. The two curves disagree with each other; neither is near 50. The network-analyser picture on the same page (0.933 at 170 degrees, 1 MHz) gives 1.7 + 4.2j ohm. The Gen 2 board does have 50 ohm (±1 V at 50 ohm, ±2 V open).
Pages: `…/ORIG_GEN/measurements/STEMlab-125-14/fast_analog_outputs.html` (fig. 4.13) and `…/GEN2/measurements/STEMlab-125-14_Gen2/fast_analog_outputs.html`.
Consequence, own calculation for 13 ohm: a scope *directly* on the output goes from 57 (50 ohm) to 59 to 72 mV (1 Mohm; reactive to resistive source), not to 115.

**The puzzle survives.** The doubling happens at the open far end of the 20 dB attenuator, whose own output resistance is 49 to 50 ohm whatever drives it:

| Output resistance of the console | direct: open / 50 ohm | behind the 20 dB attenuator: open / 50 ohm |
|---|---|---|
| 50 ohm | 2.00 | 2.00 |
| 13 ohm resistive | 1.26 | 1.99 |
| 13 ohm reactive | 1.03 | 1.98 |

So 115 and 57 mV, a quarter of the power and 45 degrees all stay. Only the demonstration and the explanation must move from the output to the end of the attenuator. The chapter says this itself in «انتهای دیگر تضعیف‌کننده…» and derivation 1; make it the main line.

Corrected, ready to paste (replaces the first paragraph and «خروجی یک منبع ولتاژ ساده نیست» up to eq-ch40-load):

«هادی کنسول را دوباره روی میز می‌گذارد. این بار اسیلوسکوپ را، با ورودی ۵۰ اهمی، مستقیم به خروجی وصل می‌کند. ۱۱۵ میلی‌ولت خواسته است و ۵۷ می‌بیند. سپس تضعیف‌کننده ۲۰ دسی‌بلی را برمی‌گرداند و اسیلوسکوپ را به انتهای آن وصل می‌کند. با ورودی ۵۰ اهمی ۵٫۷ میلی‌ولت می‌بیند، یعنی یک‌دهم ۵۷. تنظیم اسیلوسکوپ را به ۱ مگااهم برمی‌گرداند: ۱۱٫۵ میلی‌ولت. کنسول، کابل و پالس همان‌اند. فقط مقاومتی که به انتهای تضعیف‌کننده وصل است عوض شده است.

هر خروجی را می‌توان با یک منبع ولتاژ و یک مقاومت سری جایگزین کرد. این **مقاومت خروجی** ([output resistance]{.ltr}) نام دارد. انتهای تضعیف‌کننده ۵۰ اهمی هم یک خروجی است و مقاومت آن ۵۰ اهم است. ولتاژ منبع میان این مقاومت و هر چه به آن وصل است تقسیم می‌شود:»

and after the equation: «همه خروجی‌ها ۵۰ اهم ندارند. سازنده برد ۱۴ بیتی نسل اول در نزدیکی ۲ مگاهرتز فقط چند اهم تا کمی بیش از ده اهم سنجیده است؛ خروجی نسل دوم ۵۰ اهم است. پس اگر اسیلوسکوپ مستقیم به خروجی نسل اول وصل شود، عوض کردن ۵۰ اهم با ۱ مگااهم ولتاژ را دو برابر نمی‌کند. دو برابر شدن در آزمون هادی از انتهای باز تضعیف‌کننده بود.»

Also to change: «برای خواسته ۱۱۵، ولتاژ $E$ برابر ۲۳۰ میلی‌ولت می‌ساخت» → «برای خواسته ۱۱۵، در ۵۰ اهم ۱۱۵ میلی‌ولت می‌ساخت. ولی در نخستین اجرا انتهای باز تضعیف‌کننده، با حساب کردن تضعیف، ۲۳۰ نشان داد»; the caption and drawing of fig-ch40-load (source = end of the attenuator); lesson question 1 (100-ohm input: 1.33 only «اگر مقاومت خروجی کنسول ۵۰ اهم باشد»); summary («خروجی به ورودی ۱ مگااهمی وصل بود» → «انتهای تضعیف‌کننده به ورودی ۱ مگااهمی باز بود»); derivation 1 step 2: with a source of 0 to 50 ohm the output resistance of the attenuator is 49 to 50 ohm; ledger A-840.
Alternative: let the group own a Gen 2 board. Not advised: the 63 dB of ch 36 and the ready OCRA files are for the original board.

**A published real case exists, better than any invented one.** Nexus, page Hardware setup: its outputs have 50 ohm in series, the programmed amplitude is for 50 ohm, and "the output voltage is double the programmed value" at a high-impedance load; the software compensates from the configuration file. Paste under «خطا در جهت دیگر»: «این تله واقعی است. راهنمای [Nexus]{.ltr} هشدار می‌دهد که خروجی‌های آن ۵۰ اهم سری دارند و روی ورودی پرمقاومت دو برابر عدد خواسته‌شده می‌سازند؛ برنامه این ضریب را از پرونده تنظیم حساب می‌کند [@nexusrepo2026].»

**W2 (WRONG) `_40-d-open`, tbl-ch40-projects: licence of GPA-FHDO «پیدا نشد».**
The repository has two licence files at its top level: `LICENSE for hardware.txt` (CERN Open Hardware Licence v1.2) and `LICENSE for software.txt` (GPL v3). GitHub's automatic label is empty because of the file names. The note in `gpafhdo2023` ("no licence file found") is wrong too.
Corrected cell: «[CERN-OHL 1.2]{.ltr} برای نقشه، [GPL-3.0]{.ltr} برای برنامه». A useful sentence: «نقشه سخت‌افزار می‌تواند پروانه جداگانه‌ای داشته باشد. در این مخزن دو پرونده پروانه هست، ولی برچسب خودکار صفحه خالی است؛ خود پرونده‌ها را باز کنید.»

**W3 (WRONG) `ltc2185` in refs.bib: year 2012.** The last page of the data sheet prints "LT 0111" and "LINEAR TECHNOLOGY CORPORATION 2011". Year = **2011**. (76.8 dB is the typical value at a 5 MHz input: correct.)

**W4 (WRONG) `margerepo2026` has the author "MRILab".** There is a paper: José M. Algarín, Teresa Guallart-Naval, José Borreguero, Fernando Galve, Joseba Alonso, *MaRGE: A graphical environment for MaRCoS*, J. Magn. Reson. 361 (2024) 107662, doi 10.1016/j.jmr.2024.107662 (Crossref record; full text not opened). Cite it beside the repository; repository author "Algarín, José M. and others" (the two most active accounts are josalggui and jmalgarin86). MIT and the last change of 18 November 2026 on the main branch: confirmed.

## MISLEADING

**M1 The terminator already existed. `_40-b-receive` against ch 36.** `_36-j-choice.qmd:52` prints: «برای رومیزی همان برد ۱۴ بیتی به کار می‌رود، با مقاومت ۵۰ اهم در ورودی». Here the table says 1 Mohm, the gain limits 51 to 68 dB silently use 50 ohm, and the scene has no terminator. Without it the echo is 0.54 V, not 0.27 V, and the range is about 45 to 62 dB. Paste after the limits: «این حساب برای ورودی‌ای است که با ۵۰ اهم بسته شده است. ورودی برد ۱۴ بیتی ۱ مگااهم است، پس در زنجیره گیرنده یک مقاومت ۵۰ اهمی کنار آن می‌گذاریم (@sec-ch36).» And in the answer: «این مقاومت در زنجیره گیرنده بود. هادی برای آزمون روی میز کابل را از آن جدا کرده و دوباره نگذاشته بود.»

**M2 Three rows of the chapter's own list of needs have no test.** tbl-ch40-needs asks for gradient amplitude, gradient time (10 µs) and gain on 20 µs before the pulse. None of the seven tests measures them; `_40-h-quiet` looks at these wires only at switch-on and stop. Swapped axes, a reversed sign, a wrong scale (A per number), a late gradient and a gate that opens after the pulse pass all seven. The claim «برای بقیه، هفت آزمون را … انجام دهید» is therefore too strong. Best: an eighth test, a row in fig-ch40-tests for each fault, and «هشت آزمون» everywhere. Paste:
«**خروجی‌های آهسته.** سه خروجی گرادیان به مقاومت و فرمان بهره به کانال دیگر اسیلوسکوپ وصل است. برای هر محور پله‌ای با اندازه و علامت متفاوت می‌فرستیم. پنج چیز را می‌خوانیم: آیا محور درست حرکت کرد؛ علامت؛ ولتاژ به ازای هر عدد؛ فاصله پله گرادیان از پالس؛ و اینکه بهره دست‌کم ۲۰ میکروثانیه پیش از پالس وصل و پس از پایان آن قطع می‌شود.»
If the author prefers to keep seven, the paragraph «هنوز چیزهایی نمی‌دانیم» must name these faults.

**M3 The test «پس از یک پالس قوی» cannot find the fault it names. `_40-h-quiet`.** With the 20 dB attenuator the strong wave is 0.1 V, a tenth of the range. An input that recovers slowly from *overload* passes. The test shows only filter and firmware. Paste: «با تضعیف‌کننده ۲۰ دسی‌بلی، موج قوی فقط یک‌دهم گستره ورودی است. پس این آزمون فیلتر و سفت‌افزار را می‌سنجد، نه بازگشت ورودی از اشباع را. برای نزدیک شدن به بیشینه، تضعیف کمتری با حساب تازه و مقاومت پایانی لازم است؛ از حد مجاز ورودی نباید گذشت. رفتار پیش‌تقویت‌کننده پس از پالس را هم این آزمون نشان نمی‌دهد.»

**M4 Dates of MaRCoS hold for one branch only. `_40-d-open`.** Confirmed on `master`: client 9 Aug 2024, server Jan 2023, licence change 13 Apr 2026. But the branch `mimo` of client and `marcos_pack` has code of 19 January 2025, and the author of MaRCoS recommended exactly that branch to a user on 1 September 2026 (marcos_extras, issue 23). That issue, open since 31 August 2026, reports that a fresh install by the standard script on a stock 16-bit board crashes at the first real run; issue 20 (new version of the board's operating system) is also open. This matters more to a buyer than the date. The same holds for OCRA: main branch February 2026, another branch May 2026.
Table heading → «آخرین تغییر برنامه در شاخه اصلی». Paste: «شاخه دیگری از همین برنامه تا ژانویه ۲۰۲۵ تغییر کرده است و سازنده در سپتامبر ۲۰۲۶ همان را به کاربری پیشنهاد کرد که نصب معمول روی برد تازه‌اش از کار افتاده بود. این را فقط در فهرست مشکل‌های باز می‌توان دید.»

**M5 Two cells and one sentence on Nexus. `_40-e-measured`, `_40-f-loop`.** (a) «لرزش زمانی پالس: … حد 0.25 درصد» is not a time: it is the spread of the *amplitude* over ten repetitions. The time in that test is the delay, tolerance ±0.5 sample at 20 MS/s. Cell: «تأخیر، حد ±25 نانوثانیه؛ پراکندگی دامنه، حد 0.25 درصد». (b) Its 0.6 % is the sum of the makers' guaranteed accuracies of two separate cards (0.5 % and 0.1 %), both set to 50 ohm. So it is stronger than Hadi's test. Paste: «تفاوت مهم: آنجا فرستنده و گیرنده دو کارت جدا با دقت تضمین‌شده سازنده‌اند و هر دو سر ۵۰ اهم است. هادی خروجی را با همان ورودی تنظیم کرده بود.» The story of the check of the peak is confirmed (pull request 185).

**M6 Adelpha is not a console. `_40-d-open`.** Its readme calls it a digital-twin platform for developing, monitoring and operating low-field systems. Replace by a real console project: H. Wang, F. Lou, Y. Huang, Y. Gao, X. Zhang, *Extending the MaRCoS: A 4-Rx Open-Source MRI Console for Low-, Mid-, and High-Field Systems*, IEEE J. Electromagn. RF Microw. Med. Biol. 9(3), 351–359 (2025), doi 10.1109/JERM.2025.3530968 (Crossref record; text not opened). Paste: «این فهرست کامل نیست. مثلاً گروه دیگری در ۲۰۲۵ نسخه‌ای از [MaRCoS]{.ltr} با چهار کانال گیرنده منتشر کرده است.»

**M7 A scope does not see the sign of a sine by itself. fig-ch40-tests, row «علامت وارونه در هر دو».** A long sine turned over looks the same. The dot is right only if the scope is triggered by a separate line and the pulse starts at a known phase. Paste: «برای دیدن علامت، اسیلوسکوپ را با فرمان وصل بهره راه می‌اندازیم و پالسی می‌فرستیم که از فاز صفر آغاز می‌شود: نخستین نیم‌موج باید مثبت باشد.»

## UNCLEAR

**U1 Battery.** «باتری ۱ ولتی» is not a common object, and an ordinary 1.5 V cell is above the ±1 V range of this input. It is also a test at zero frequency. Paste: «ولتاژ یک باتری را با دو مقاومت به ۰٫۵ ولت رسانده و با مولتی‌متر سنجیده بود؛ ورودی هم ۰٫۵ خواند.» (scene, `_40-f-loop`, `_40-i-answer`).

**U2 OCRA hardware.** The repository also holds build files for the 16-bit board (`HDL/boards/stemlab_122_16`); the readme offers ready files for its tabletop systems with the 14-bit board. Cell: «برد 14 بیتی؛ پرونده ساخت برای 16 بیتی هم هست». The ready binary files are not in the repository but behind a cloud-drive link.

**U3 «روی برد ۱۴ بیتی … ما اجرا نمی‌شود».** True for the ready version. The author wrote in 2024 (marcos_extras, issue 19) that client and server work on it, but the firmware must be rebuilt and did not yet fit into the smaller chip. Paste: «نسخه آماده روی برد ما اجرا نمی‌شود؛ سازنده در ۲۰۲۴ نوشت که سفت‌افزار باید از نو ساخته و کوچک شود.»

## WISH

**S1 Ch 41 promises something that ch 40 does not give.** `_41-k-lock` and `_41-z-closing` say that ch 40 shows where each console puts the border between computer and counter. Paste into `_40-d-open`, or change ch 41:

| کنسول | رایانه | روی برد یا کارت |
|:---|:---|:---|
| [OCRA]{.ltr} | برنامه کاربر | پردازنده برد مقدارها را تازه می‌کند، مدار برنامه‌پذیر توالی را اجرا می‌کند |
| [MaRCoS]{.ltr} | کل فهرست زمان و مقدار را می‌سازد | برنامه برد حافظه را پر نگه می‌دارد، مدار آن را اجرا می‌کند |
| [Nexus]{.ltr} | همه نمونه‌های توالی را پیش از اجرا حساب می‌کند | کارت‌ها فقط نمونه‌ها را پخش و ثبت می‌کنند |

**S2 Channels** are missing in tbl-ch40-projects: MaRCoS 2 transmit and 2 receive per board, 4 and 4 with several boards; Nexus 1 transmit, 3 gradient, 8 receive.

**S3 Gradient board: voltage as well as current.** The maximum supply of GPA-FHDO is 25 V; ch 29 prints 24 V at the end of the ramp on the bore axis. So the board fails there on both counts; 14 and 15 V on the other axes fit. Also, «کمتر از ۱۰ میکروولت» is the authors' one-line statement without a method, while the board's own documentation gives a "temperature offset error" of up to 1 % (reference not stated). Add: «مستندات خود برد خطای دمایی را تا ۱ درصد می‌نویسد؛ پس این سطر را هم باید سنجید.»

**S4 One safety sentence.** The box at the start is clear and strong. A reader may still object that these groups publish pictures of people. Paste into the box: «تصویرهایی که گروه‌های پژوهشی با چنین کنسول‌هایی از انسان منتشر کرده‌اند، زیر نظر نهادهای اخلاق و با بررسی ایمنی جداگانه گرفته شده‌اند. متن‌باز بودن کنسول جای هیچ‌کدام را نمی‌گیرد.» (The statement on ethics is general knowledge, not checked paper by paper.) GPA-FHDO's own readme says "Not intended for medical use": worth quoting.

**S5 Independent clock.** The figure asks for better than 5 ppm. Many simple bench scopes are specified at 10 to 50 ppm (from memory). Say that a counter with a good reference is needed. Say also that 25 ppm harms nothing in a machine with one clock, because the Larmor frequency is found with the same clock; it matters with a second board or an absolute field value.

## Answers to the special questions

1. **Puzzle.** Numbers right: −8.80 dBm = 114.8 mV, 57.4 mV, 8.12 and 4.06 V, 0.165 W, 45 degrees. Mechanism right at the attenuator, wrong at the output (W1). Another test finds it: a known 50-ohm generator at the same unterminated input reads double, as the figure says. The loop shows only the product as long as both ends are linear and the output was adjusted with the same input.
2. **Tests.** M2, M3, M7. What still passes: *short loop*: level, sign, clock, slow drift; *long loop*: the first three; *scope*: input faults, slow drift; *generator*: output faults; *50 ohm*: gain error together with noise; *strong then weak*: overload; *on/off*: anything while running normally. The phase over repeated starts of the program is not tested; one line would do («آزمون بلند را پس از خاموش و روشن کردن تکرار کنید»). The hardware stop line is correctly left to ch 38, but testing it before the amplifier is connected belongs in the list of five steps.
3. **Projects.** Confirmed: clock 122.88 MHz only (configuration file), OCRA GPL-3.0 and Feb 2026, Nexus Apache-2.0 since 12 Nov 2026 and last change 26 Nov 2026, the −10 V issue of Dec 2020 still open, halting guide, 180 mrad, 1 ns, 10 µV, 90 dBc not measured by the authors, 1.15 at 50 ohm, end of the original board line. OCRA: no measured value found in readmes, project site or search, so «پیدا نشد» stands. Its program Relax 2.0 does contain eight loopback sequences (`RF_Loopback_Test_*.txt`), so the cell «سطح خروجی» should read «توالی خروجی به ورودی هست؛ حدی نیافتیم».
4. **60 dB and the 16-bit board.** Correct but narrow: −1.4 against −2 dBm, 0.269 against 0.251 V, only 0.6 dB over. With 59 dB the largest echo is not cut. Write «کمی بریده می‌شود» and say that the rule with 3 dB of reserve is what excludes 60 dB. Noise and signal agree with ch 36.
5. **Assumptions.** Level against amplifier gain: 30 dB 257 mV (just above the 0.25 V of the 16-bit board), 33 dB 182, 40 dB 81, 43 dB 58, 50 dB 26 mV. The factor of two does not depend on the gain. Output resistance: table in W1.
6. **Gradient.** 14.1 / 8.2 / 8.7 A and 0.71 mT/m/A agree with ch 29; the choice of 15 A and ±30 V agrees with ch 31. 7.1 mT/m correct. See S3.
7. **Safety.** Present and clear; S4 is an addition.

## Checked and correct
Gain ranges 51.4–68.4 and 25.7–56.4 dB (35.7 and 45.7 with a worse board), 93 %, all gradient steps and phases, 0.55 rad, 9.94 mHz, 2.0 rad, 0.54, 11 %, 53 Hz, overflow table, all examples and exercises. Maker's limits of both boards. Noise with 50 ohm 1.23 to 1.26 in table I of `guallart2025noise` (printed 1.2). Sign inversion quotation.

## Dropped material
The deletions in the plan's table are justified as far as I checked them (names of boards, 18-bit chip, 122.88 MHz). I did not compare the whole first draft line by line.

## Not checked
The OCRA thesis (MIT 2018): the server returned a web page instead of the file; it may hold measurements. Full texts of the MaRGE and 4-Rx papers. `tourigny2018pll` (63 dB), `usc301`, `guallart2022bench` and the ADC sheet `ltc2145` were not reopened. No code was run on hardware. Page images: looked at only as overview sheets up to printed page 30.
