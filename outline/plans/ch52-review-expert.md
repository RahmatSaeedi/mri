# Chapter 52: expert review

Counts: WRONG 5, MISLEADING 5, UNCLEAR 3, WISH 3; bibliography 8 entries to correct, none invented.
Own programs: `_render/review-ch52-expert/` (`vlm2.py`, `vlm3.py`, `small.py`, `gl.py`, `misc.py`; `conv.py` is only a mesh test of the companion's class).

## Verdict on the puzzle (question 1)

The explanation and the number hold. My route: stream function per cell, condition on the normal field (Biot-Savart, point matching), filament traces **with vias**, no resistance.

| | chapter | my route |
|---|---|---|
| A, M | 79 pH | 72.5 pH for finite traces with vias over an infinite plane (images, exact); 94 pH (1 mm cells), 85 pH (0.5 mm, mean of two line positions that differ by 500 pH, so only a rough check) |
| B, M | 4061 pH | 4550 pH (1 mm), 4470 pH (0.5 mm: 4288 and 4658) |
| B, reactance | 54.4 mohm | 57 to 62 mohm |
| slot of 30 mm, M | 858 pH | 570 pH (1 mm), 660 pH (0.5 mm: 422 and 892). Weak agreement: do not lean on this row |
| direct current, A / B | 0.34 / 1.90 mohm | 0.34 / 1.90 mohm (separate resistor lattice) |
| noise of a column | 18.4 nV | 18.4 nV |

The companion's own class with 0.5 mm cells gives 3.7 to 3.9 nH for B. So B is 4.1 nH with about ±15 %, the line is 7 to 9 times the noise and the ratio of the boards roughly 45 to 60. Three digits are too many, the conclusion is safe.

**5 dB against Iida.** I re-read figure 3(b): -72, -80.5, -81, -78 dB are read correctly, and 5 dB is stated twice in the text. But 5 dB is a factor 1.8, and in that board no trace crosses a slot. It supports the program for a *whole or parallel-divided* plane, not the 54 mohm. The text must say this (M3).

**Place of the line.** 5 x 425.3 = 2126.5 kHz is right and lies in the band. The frequency was chosen so; that is honest in the ledger. But it lies between two columns (W1).

## WRONG

**W1 (WRONG)** `_52-j-answer.qmd`, after the noise formula; also the opening («هشت برابر نوفه یک ستون»). Now: «بسامد خط ثابت است، پس همه آن در یک ستون می‌نشیند». Problem: the line is at (2126.5 − 2128.874)/0.3125 = −7.60 columns. With 64 samples it is shared: 0.75 of the amplitude in column −8 (6.0 times the noise), 0.51 in column −7 (4.1 times). How I know: sinc(0.40) and sinc(0.60). Best repair: converter of 425.28 kHz; the harmonic is 2126.4 kHz, −7.92 columns, 0.99 of the amplitude, all other numbers stay. Replace 425.3, 2126.5 and «۲٫۴ کیلوهرتز پایین‌تر» (now 2.5) everywhere, also in the program and figure text. Then: «بسامد خط ثابت است و تقریباً در وسط یک ستون می‌افتد، پس نزدیک به همه آن در همان ستون می‌نشیند: $148/18.4=8$ برابر نوفه. خطی که میان دو ستون بیفتد، میان آن‌ها پخش می‌شود و در هر کدام ضعیف‌تر است.»

**W2 (WRONG)** `_52-c-slot.qmd`, before fig-ch52-slot. Now: «انتهای شیار درست زیر مسیر ورودی است.» Problem: the slot ends at 37 mm, the input trace is at 31.5 mm. The slot passes under the trace and ends 5.5 mm beyond it; the figure shows it. If the end were at the trace the coupling would be near the 30 mm row. Corrected: «شیار از زیر مسیر ورودی هم می‌گذرد و ۵٫۵ میلی‌متر آن‌سوتر تمام می‌شود. پس جریان بازگشت هر دو مسیر باید از همان نوار ۳ میلی‌متری مس در بالای شیار بگذرد.»

**W3 (WRONG)** `_52-f-shield.qmd`, tbl-ch52-shell, last cell: 62 dB for 0.2 mm at 2.129 MHz. Problem: the formula is stated for a wall thinner than the skin depth; 0.2 mm is 4.4 skin depths (45 um). How I know: exact solution of the spherical shell, |cosh kt + (ka/3 + 2/(3ka)) sinh kt|, gives 78.7 dB; the other cells agree within 0.1 dB. Corrected: put 79 in the cell and add under the table: «عدد آخر با رابطه کامل پوسته حساب شده است، چون ۰٫۲ میلی‌متر در این بسامد بیش از چهار برابر عمق پوستی است و رابطه بالا دیگر درست نیست.»

**W4 (WRONG, safety)** `_52-h-safe.qmd`, self-test 1, its answer in `_52-z-closing.qmd`, and the caption of fig-ch52-distance. Now: «شیار بریده میان دو مسیر، کدام فاصله را **حتماً** بیشتر می‌کند؟» with the answer «فاصله خزشی». Problem: a narrow groove does not count. The chapter's own source (SLUP421, page 22, from IEC 60664-1 section 6.2) gives a least width of 0.25, 1.0 and 1.5 mm for pollution degrees 1, 2 and 3. A reader could cut a thin slot and trust it. Corrected question: «شیاری پهن در عایق، میان دو مسیر، کدام فاصله را بیشتر می‌کند؟ آیا هر شیار باریکی هم به حساب می‌آید؟» Answer: «فاصله خزشی. شیار باریک به حساب نمی‌آید، چون آلودگی روی آن پل می‌زند. منبع این درس برای محیط معمولی آزمایشگاه دست‌کم ۱ میلی‌متر پهنا می‌خواهد.» Add the last two sentences to the lesson, with [@ti_slup421].

**W5 (WRONG)** `_52-i-make.qmd`, tbl-ch52-checks row 3, and self-test 3 with its answer. Now: «مقایسه دو نقشه | آیا همه اتصال‌ها در مس هستند؟» and «مقایسه دو نقشه: زمین دو تکه جدا می‌شد و اتصالی کم بود». Problem: in KiCad 10 an unconnected net is a result of the rules check itself. Schematic parity compares parts and nets of the two drawings (missing, extra or duplicate footprints, net conflicts). How I know: PCB Editor manual 10.0, section on the design rules check: rule violations, unconnected items, and differences between schematic and board are three separate tabs. Corrected rows: «وارسی قواعد طراحی | آیا پهنا، فاصله و سوراخ از حد کارخانه کوچک‌ترند؟ آیا اتصالی در مس کم است؟ | راه جریان بازگشت، شیار زیر مسیر» and «مقایسه دو نقشه | آیا قطعه‌ها و اتصال‌های تعریف‌شده در هر دو نقشه یکی هستند؟ | طول حلقه خازن، قطعه مغناطیسی». Answer 3: «وارسی قواعد طراحی: زمین دو تکه جدا می‌شد و نرم‌افزار یک اتصال کم را گزارش می‌کرد.»

## MISLEADING

**M1 (MISLEADING)** `_52-e-loops.qmd`, «حلقه زمین». Now: 0.6 A times 0.34 or 1.9 mohm. Problem: these are the transfer resistances for current that enters at 3 and leaves at 4 (the supply trace). The ground-loop current goes between the shield of the *output* cable and the supply connector, and the board has no output connector in fig-ch52-layout. How I know: resistor lattice: output connector at the right edge, 0.42 to 0.55 (A) and 1.94 to 2.02 mohm (B); connector at the upper left corner, −0.49 (A) and −0.41 (B), where the slot makes no difference. Repair: draw connector 5 (output, right edge) and write «اگر اتصال خروجی در لبه راست باشد، مقاومت مشترک با مدار ورودی حدود ۰٫۵ میلی‌اهم در برد «الف» و ۲ میلی‌اهم در برد «ب» است؛ یعنی حدود ۰٫۳ و ۱٫۲ میلی‌ولت. جای اتصال‌ها این عدد را عوض می‌کند.»

**M2 (MISLEADING)** `_52-j-answer.qmd`, tbl-ch52-cases and «در بدترین سطر». The table changes only capacitors and the choke. The converter decides as much: duty cycle 0.50 gives 1.62 mA (A 0.22, B 11), duty 0.40 gives **no fifth harmonic at all**; a ripple of 0.3 A gives A 0.47, B 24. With 10 nH, 0.3 A and the choke, board A has 0.45, above the group's own limit of one third. Add the rows «ضریب کار ۰٫۵ به جای ۰٫۴۵ | 0.22 | 11», «ضریب کار ۰٫۴ | 0 | 0», «تموج ۰٫۳ آمپر | 0.47 | 24» and write: «نسبت دو برد در همه سطرهایی که خط دارند حدود ۵۱ است. خود خط به مبدل وابسته است: با ضریب کار ۰٫۴ هارمونیک پنجم وجود ندارد و برد «ب» بی‌عیب به نظر می‌رسد. اگر تموج سه برابر و حلقه خازن هم بد باشد، برد «الف» با القاگر به ۰٫۴۵ می‌رسد و هدف برآورده نمی‌شود. پس تموج مبدل را باید سنجید.»

**M3 (MISLEADING)** `_52-c-slot.qmd`, end of «آیا اندازه‌گیری هم همین را می‌گوید؟», and the last check in `_52-z-closing.qmd`. The reader takes the 5 dB as a test of the 54 mohm. Add: «۵ دسی‌بل یعنی ضریب ۱٫۸. این مقایسه فقط برنامه را برای دو مسیر موازی می‌آزماید؛ در آن برد هیچ مسیری از روی شکاف نمی‌گذرد. برای شیار برد «ب» محاسبه‌ای جدا با روشی دیگر ۵۷ تا ۶۲ میلی‌اهم داد. پس عدد ۵۴ را با حدود ۱۵ درصد عدم قطعیت بخوانید.» In the text use «حدود ۵۰ برابر» rather than ۵۱.

**M4 (MISLEADING)** `_52-d-cap.qmd`. Two inputs do not belong to the same part. 8 of 10 uF at 12 V needs a large part (the source: 0805 keeps 33 %, 1206 73 %, 1210 89 %), but the 1.1 to 2.5 nH are for size 0603 and planes 10 to 50 mil deep. This board has 59 mil: the same table gives 2.7 nH for 0603 and 3.1 nH for 0805 at 60 mil, plus about 0.5 nH of the part. With 5 nH the impedance is 58 instead of 31 mohm. Corrected: «برای صفحه‌ای در عمق ۱٫۵ میلی‌متر، محاسبه‌ای منتشرشده ۲٫۷ نانوهانری برای قطعه [0603]{.ltr} و ۳٫۱ برای [0805]{.ltr} می‌دهد [@archambeault2009decap]؛ القاوری خود قطعه به آن افزوده می‌شود. ما ۳ نانوهانری می‌گیریم که برای قطعه بزرگ خوش‌بینانه است. با ۵ نانوهانری، امپدانس ۵۸ میلی‌اهم می‌شود.» Correct the row in tbl-ch52-data too.

**M5 (MISLEADING)** `_52-g-magnet.qmd`, «نیکل زیر طلا». The 3 to 6 um come from the 2012 edition. A revision B of 2021 exists; I could not open its nickel value. Write «در ویرایش ۲۰۱۲ استاندارد آن ۳ تا ۶ میکرومتر نیکل دارد [@ipc4552_amend]؛ ویرایش ۲۰۲۱ را نخوانده‌ایم».

## UNCLEAR

**U1** `_52-a-trace.qmd`: the fit is for a trace without a plane, while this board has one. That is the safe side; the same source gives 69 to 54 °C for a plane on the far side. Say it here, not only in the example: «برد ما صفحه مسی دارد، پس گرم شدن واقعی کمتر است.» The equation is right (I opened its image: 215.3, −1.15, −1.0). The source claims it for all outer traces over a wide range; 39 to 118 mil and 1 to 4 A are ordinary values.

**U2** `_52-e-loops.qmd`, converter on the board: with images I get 2.7 pH and 7.6 times the noise (chapter 3.7 pH, 10 times; the board edge is near). Write «حدود ده برابر» and call it an estimate.

**U3** `_52-c-slot.qmd`: the floating command line inside the slot is left out, which is right for the disconnected test. Add one clause for the connected line: it can carry noise of its own.

## WISH

**S1** Question 2: the bridge is treated, a change of layer is not. One sentence after the bridges: «اگر مسیری به لایه‌ای برود که صفحه زمین دیگری دارد، جریان بازگشت هم باید صفحه عوض کند. پس کنار آن یک سوراخ رابط میان دو صفحه زمین لازم است؛ اگر یکی از صفحه‌ها تغذیه باشد، یک خازن.»

**S2** The clinical magnet is absent. The same 60 x 40 mm plane across 60 T/s (200 T/m/s at 0.3 m) dissipates about 1 W during the ramp and feels up to about 0.05 N m at 3 T; on the bench it is 2 mW. Suggested: «در دستگاه ۳ تسلا همین صفحه در شیب گرادیان حدود ۱ وات گرم می‌شود و در هر شیب تکان می‌خورد. آنجا صفحه را شیار می‌زنند، ولی نه زیر مسیرها، و برد و اتصال‌ها را در برابر لرزش محکم می‌کنند.» (Numbers mine, ellipse formula, no field of the eddy current itself.)

**S3** Flux and its residue were in the old chapter and are lost. One sentence in «لحیم‌کاری»: «روان‌ساز خمیر، اکسید فلز را برمی‌دارد. باقی‌مانده آن را طبق برگه داده خمیر پاک کنید، چون می‌تواند سطح برد را کمی رسانا کند.» Cost and number of layers are not discussed; I do not miss prices, which age quickly.

## References: every entry opened

Right as they stand: `xiao2007split` and `iida2012split` (publisher's record at Crossref: title, authors, volume, number, pages, year), `brooks2019ipc2152`, `archambeault2009decap`, `ti_slup421`, `ferroxcube_3c90`, `janik2023nickel`, `iec60601_1_2020`, `nbs1966copper`, `nasonov2026lna`. To correct:

| Key | Fault | Right entry |
|---|---|---|
| `ipc4552_amend` | title is a description | title: Specification for Electroless Nickel/Immersion Gold (ENIG) Plating for Printed Circuit Boards; number IPC-4552 with Amendments 1 and 2; December 2012; "preview pages" into the note |
| `kicad2026` | title is a description | title: Blog; better the post itself, "KiCad 10.0.9 Release", 12 December 2026 |
| `kicad10cli` | title not exact | KiCad Command-Line Interface, version 10.0 |
| `compuphase_reflow` | no author, wrong year | Riemersma, Thiadmer; Reflow soldering profiles; CompuPhase; updated 24 November 2024 |
| `giordano2023ferrite` | "CERN and CAEN poster" | all four authors are given under CAEN S.p.A.; "CAEN poster, TWEPP 2023, 3 October 2023" |
| `brooks2018internal` | place missing; dash in the title | "Brooks' Bits: Internal Trace Temperatures—More Complicated Than You Think"; I-Connect007, 6 December 2018; column of Design007 Magazine, October 2018 |
| `adi_dcbias` | year not that of the page | the page only says that a similar version appeared in EDN on 26 November 2012; put this into the note |
| `hubing_paths` | 2026 is only the copyright year of the site | no date; "accessed 24 December 2026" |

What the sources say agrees with the text, except M4 and M5. `xiao2007split`: the abstract supports each of the three statements (strong even far apart, inductive, less with stitching capacitors); only the abstract was read. `nasonov2026lna` says *below* 1.3 dB at 3 MHz: write «کمتر از ۱٫۳».

## Other questions

- **Return current against frequency.** 0.74 from the image formula is right; crossover 27 kHz follows from the table; Hubing's page says the same two limits.
- **Two capacitors.** Peak at 6.5 MHz is right (1/2π√(100 nF x 6 nH)). Leaving out target impedance is right for this board.
- **Voltage distances.** All values of tbl-ch52-distance agree with SLUP421 (1.5/1.8, 3.0/3.8, 1.14, 4.0/8.0 mm). The text says that they are second-hand and not for design. No claim about IPC-2221. No instruction for a mains or 1 kV circuit. Only W4 is dangerous.
- **Magnetic parts.** Dipole values, ferrite in 50 mT (N, 95 to 460 mT) and the tuning shift (my estimate 1.0 kHz at 5 cm, chapter 1.1) are confirmed.
- **Making.** KiCad 10.0.9 of 12 December and 11.0 RC1 of 16 December 2026 confirmed; every printed option exists in the manual of 10.0. SAC305 and the oven profile agree with the source.
- **Dropped from the old text.** Rightly dropped: factor one half for inner traces, λ/20 rule, pcbnew script. Lost without need: S3.

## Not checked

IPC-2152, IEC 60664-1, IEC 60601-1 and IPC-4552B themselves (not free). The electric coupling of 1.4 fF only by repeating the formula. The added resistance of the coil table not by a separate program. Values with bridges (1.7, 0.24) and exercise 9 not by my route. KiCad commands not run. No measurement on a real board exists.
