# Chapter 53: expert review (24 December 2026)

Counts: WRONG 5, MISLEADING 9, UNCLEAR 5, WISH 4. Own programs: `_render/review-ch53-expert/calc.py` (influence matrix for the board on two supports, Legendre polynomials for the strip, Fourier sum for the two pulses; nothing imported from the companion), `roll.py`; output `out.txt`.

**Verdict.** The arithmetic is right: nearly every number recalculated agrees. The weak place is the answer lesson. The model bends up and down; the clue is left-right. The strip design was not tested in roll, against the frequency dependence of its own limit, against 0.47 um, or against pulling a person out. "Strength is not stiffness", 0.214 rad/um, 15 and 45 times, and the root-two rule all stand.

## WRONG

**W1. The clue "left-right" is not explained by the first board** (g-material "این دو عدد نزدیک تشدیدی..."; j-answer "این پاسخ با هر چهار نشانه گزارش‌ها سازگار است").
- 7.5 to 19 Hz are up-down bending. Sideways, the same skins stand on edge: EI = 8.5e5 against 2.8e4 N m2, 30 times. With skin shear (G 3 to 5 GPa, assumed): 64 to 68 Hz for 75 kg, 37 to 40 Hz for 250 kg.
- Roll about the long axis, both ends held, is at most about 40 Hz (75 kg) and 23 Hz (250 kg). This is a rough upper bound; the radius of gyration is my guess.
- So a left-right resonance at 20 to 25 Hz must come from supports, rails, rollers or roll, not from this bending. The nearness of 20 and 24 Hz to the published 20 to 25 Hz is a coincidence between two directions, not "small evidence".
- Gallichan's TREMR abstract (ISMRM 2009, 716, opened) saw the skull make a *rotational* movement when the table was driven left-right.

Replace the paragraph in g with:
> این دو عدد به تشدید ۲۰ تا ۲۵ هرتزی تخت واقعی نزدیک‌اند، ولی این نزدیکی چیزی را ثابت نمی‌کند. محاسبه ما خم شدن رو به بالا و پایین است و عیب گزارش‌شده با گرادیان چپ–راست دیده شد. همین تخته در راستای پهلو حدود ۳۰ برابر سخت‌تر است و خمش پهلویی آن با شخص ۷۵ کیلوگرمی حدود ۶۵ هرتز است. پس لرزش چپ–راست تخت واقعی باید بیشتر از پایه‌ها، ریل‌ها یا غلتیدن تخته به پهلو بیاید.

In j replace "این پاسخ با هر چهار نشانه گزارش‌ها سازگار است" with:
> این پاسخ سه نشانه را توضیح می‌دهد: ژل بی‌جان، اثر زمان تکرار، و تختی که نشکسته است. نشانه چپ–راست را توضیح نمی‌دهد. مدل ما فقط خم شدن رو به بالا و پایین را حساب می‌کند؛ لرزش پهلویی و غلتیدن را باید جداگانه حساب کرد.

**W2. The strips do not hold the board sideways as claimed** (j-answer "نوار مایل، تخته را هم در راستای بالا و هم در راستای پهلو نگه می‌دارد"; fig-ch53-strip; ledger A-964 "shear ignored").
- The two lines of force meet in one point above the board, near the head. Rotation about that point, a swing of the board to left and right, does not compress the strips. Only rubber shear and strip width resist it. With shear ignored, as the chapter does, the lowest mode is not 67 but about 10 Hz (250 kg) and 16 Hz (75 kg), and it is left-right.
- With shear (rigid cross-section, person's centre 14 cm above the strips):

| Shear modulus of the rubber | 75 kg | 250 kg |
|---|---|---|
| 0.24 MPa | 72 Hz | 44 Hz |
| 0.5 MPa | 100 Hz | 61 Hz |
| 0.8 MPa | 121 Hz | 73 Hz |

- 0.24 MPa is what an apparent modulus of 7 MPa implies for a bonded strip 50 x 10 mm (4G(1+S^2), S = 2.5; formula from memory). With the chapter's own strip the goal of 50 Hz is therefore missed for 250 kg.
- Repair: calculate roll in the companion and choose a harder, thicker rubber (same compression stiffness, more shear) or add side strips. Until then:
> دو نوار مایل جابه‌جایی مستقیم به بالا و به پهلو را می‌گیرند. ولی خط نیروی آن‌ها در نقطه‌ای بالای تخته به هم می‌رسد و تخته می‌تواند حول آن نقطه به چپ و راست تاب بخورد. در این حرکت نوار فشرده نمی‌شود و فقط سختی برشی لاستیک مقاومت می‌کند. در برآوردی ساده، بسامد این حرکت با ۲۵۰ کیلوگرم، بسته به لاستیک، حدود ۴۵ تا ۷۰ هرتز است. پس ۶۷ هرتز فقط بسامد حرکت بالا و پایین است و حرکت پهلویی باید جداگانه حساب و آزموده شود.

**W3. The limit of 36 um is used at every frequency** (f-phase, j-answer, tbl-ch53-answer, plan, `clinical_wave_limit`).
- 36 um belongs to 22 Hz. Wavelength is c/f, so the allowed difference D falls as 1/f (constant c assumed; in tissue c rises slowly with frequency, which softens this).
- Amplitude A of a free vibration and D are different quantities: for the worst phase D = 2A |sinc(f delta) sin(pi f Delta)|.

| f (Hz) | allowed D (um) | D per um of amplitude | allowed amplitude (um) |
|---|---|---|---|
| 7.5 | 106 | 1.25 | 85 |
| 10 | 79 | 1.51 | 52 |
| 12.8 | 62 | 1.67 | 37 |
| 18.6 | 43 | 1.55 | 28 |
| 22 | 36 | 1.25 | 29 |
| 40 | 20 | 0.27 | 72 |
| 50 | 16 | 0 | no limit from this term |
| 60 | 13 | 0.18 | 72 |
| 67 | 12 | 0.01 | very large (near 2/Delta) |

- Allowed motion of the support, with the limit taken at each board's own frequency. First board: 15 (15 kg), 42 (30 kg), 9 (75 kg), 7 (135 kg), 11 um (250 kg); so about **7**, not 3.2. Strip, 250 kg: 12/0.6 = **20** um by the careful value, 12/0.11 = about 107 um by the full board; not 60.
- The conclusion survives, but the careful gain is about 3 times, not 19. The "3 um" also stands in the summary.

Paste in f-phase after eq-ch53-wave:
> این ۳۶ میکرومتر برای ۲۲ هرتز است. طول موج با زیاد شدن بسامد کوتاه می‌شود، پس اختلاف مجاز تقریباً با وارون بسامد کم می‌شود: حدود ۸۰ میکرومتر در ۱۰ هرتز و ۱۲ میکرومتر در ۶۷ هرتز.

In j: replace 36/11.4 by the worst case, 135 kg: $80/11=7$ میکرومتر; in the table 7 and 20 instead of 3.2 and 60.

**W4. Self-test 3 of the bolt lesson has the wrong answer for the usual case** (answer "قطعه‌ها نرم‌تر می‌شوند، پس بخش بیشتری از بار متغیر به پیچ می‌رسد").
- The result depends on where the load enters. In this lesson the load pulls the two *plates* apart. A washer under the head is then in series with the **bolt**: with a washer of 1 MN/m the bolt's share falls from 34 to about 1 per cent. Only if the load acts on the head itself does the washer count with the plates (share 98 per cent). A soft gasket *between* the plates does raise the share.
- What really gets worse is preload lost by creep, and a joint that opens at nearly the preload (4.0 instead of 6.0 kN).

Question:
> ۳. ورقی لاستیکی **میان دو صفحه** می‌گذاریم. سهم پیچ از بار متغیر چه می‌شود؟ همان لاستیک زیر سر پیچ چه عیبی دارد؟

Answer:
> ۳. لاستیک میان صفحه‌ها $k_c$ را کوچک می‌کند، پس بخش بیشتری از بار متغیر به پیچ می‌رسد. زیر سر پیچ، لاستیک با پیچ پشت سر هم است و سهم پیچ را کم می‌کند؛ عیب آن این است که با زمان شل می‌شود و پیش‌بار از دست می‌رود.

**W5. The final design contradicts the load table: pulling out by hand** (a-load, 130 N with friction 0.05; j-answer).
- 0.05 is a roller value. On rubber strips along the whole length at 45 degrees, the force is sqrt(2) mu W: 1.1 kN at mu = 0.3 and 2.2 kN at mu = 0.6 (250 kg; friction values assumed). Nobody pulls that by hand. The power-failure row is therefore not met.

Add to "آنچه این پاسخ نمی‌گوید":
> - تخته‌ای که روی لاستیک نشسته است با دست بیرون نمی‌آید: با اصطکاک فرضی ۰٫۳ تا ۰٫۶ نیروی لازم ۱۱۰۰ تا ۲۲۰۰ نیوتن است، نه ۱۳۰ نیوتن. تخته باید هنگام حرکت روی غلتک باشد و فقط هنگام تصویربرداری روی نوار بنشیند، و باید بدون برق هم از نوار بلند شود. این سازوکار در اینجا طراحی نشده است و بدون آن این طرح پذیرفتنی نیست.

## MISLEADING

**M1. The design is never tested against 0.47 um** (tbl-ch53-answer has only the row "یک برانگیزش"). The companion has the numbers but the chapter does not print them: with the careful 0.6 the support may move 0.78 um; with the full board (0.11, 250 kg) 4.2 um; the first board 0.04 um. Add the row:
> | حرکت مجاز پایه، چند برانگیزش بدون اصلاح ($\mathrm{\mu m}$) | 0.04 | 0.8 |

and one sentence:
> برای چند برانگیزش بدون اصلاح، حتی تخته روی نوار هم فقط وقتی کافی است که پایه کمتر از یک میکرومتر حرکت کند. در این حالت اکوی راهنما لازم است.

**M2. "جای سر ... حداکثر حدود ۳۶ میکرومتر می‌تواند فرق کند" is not a limit on the place of the head** (answer, opening question). A shift of the whole head by any amount gives one common phase and no loss in one excitation; f-phase says so and the answer forgets it. The limit concerns the *difference within the brain*: 7.3 um between neighbours 2 mm apart, or a rotation difference of 3.7 mrad (in the companion, not in the chapter; 0.27 mm at 75 mm from the axis). Tell the three cases:
> سه حالت را جدا کنید. اگر همه سر به یک اندازه جابه‌جا شود، فاز همه وکسل‌ها یکی است و در یک برانگیزش سیگنالی از میان نمی‌رود. اگر سر بچرخد یا موجی در مغز باشد، وکسل‌های همسایه فاز متفاوت دارند و سیگنال از میان می‌رود. ۳۶ میکرومتر حد دامنه این موج است، نه حد جابه‌جایی کل سر.

**M3. The partial k-space argument is incomplete** (f-phase). The phase step counts only along the phase-encoding direction and only towards the side that was not read; Gallichan says "in the anterior-to-posterior direction". The loss at a quarter turn is the *beginning*: in my simulation a voxel keeps about 0.7 at pi/2 and nearly nothing at 3 pi/4. Add:
> این حد فقط برای شیب فاز در راستای کدگذاری فازی و به سوی لبه نزدیک‌تر است. در یک‌چهارم دور، کم شدن سیگنال آغاز می‌شود.

**M4. The rival "take the table off the magnet" is missing** (j-answer). The maker of the reported scanner went this way: US 7,924,008 B2 (Liu and Liu, Siemens, 2011; Google Patents page read through a page-reading tool, so check the wording) lifts the board a few millimetres so that it does not touch the body coil and carries it on frames fixed to the ground. Berl et al. cite this patent, and also a report that the fault persisted after a bed upgrade. A stiff path to the cryostat hands the head the full motion of the cryostat. Add:
> راه دیگری هم هست: تخته هنگام تصویربرداری به هیچ بخش آهنربا تکیه نکند و پایه‌های آن روی کف باشد. سازنده‌ای این راه را ثبت اختراع کرده است. آنگاه لرزش سیم‌پیچ گرادیان راه مستقیمی به تخته ندارد، ولی دهانه میان دو پایه بلندتر می‌شود. ما آن را حساب نکرده‌ایم.

**M5. The head lies on a pad.** The model glues the head to the board. By the chapter's own rule a pad that sinks 3 mm under the head gives 9 Hz, right in the bad region: up to 8.9 um per um at damping 0.036, 1.6 at 0.2, 1.0 at 0.3. The sentence "بدن واقعی نرم است و لرزش را تا حدی می‌گیرد" (h) is the optimistic half. Replace:
> بدن واقعی نرم است. این نرمی گاه لرزش را می‌گیرد و گاه زیاد می‌کند: بالشتکی که زیر سر ۳ میلی‌متر فشرده شود، خود نوسانگری حدود ۹ هرتز می‌سازد. پس سخت کردن تخته به تنهایی کافی نیست؛ تکیه‌گاه سر هم باید سنجیده شود.

**M6. "نیرو وارد می‌کنند و بدنه دستگاه کمی جابه‌جا می‌شود"** (j) conflicts with chapter 30, whose first lesson is that the net force on the coil in a uniform field is zero and the tube bends. Text:
> نیروهای وارد بر سیم‌پیچ گرادیان، در میدان یکنواخت، روی هم صفرند (@sec-ch30)، ولی سیم‌پیچ را خم می‌کنند و بخشی از این حرکت از راه نگه‌دارنده‌ها به بدنه می‌رسد. شکل و اندازه این حرکت را نمی‌دانیم. فرض می‌کنیم پایه تخته با هر پالس ۱ میکرومتر جابه‌جا شود و سپس برگردد.

**M7. Berl et al. is quoted for weight only** (j). The same paper reports that, in one subject, a longer TR did *not* help beyond full k-space, full k-space did not remove the fault completely, and a 45 degree roll of the head did. The opening treats the effect of TR as a firm clue. Add to the bullet:
> در آزمایش آن‌ها روی یک نفر، بلندتر کردن زمان تکرار کمکی نکرد و چرخاندن سر به اندازه ۴۵ درجه عیب را از میان برد. پس اثر زمان تکرار در همه دستگاه‌ها یکسان نیست.

**M8. Standard: "رویه تخته ما ترد است ... ضریب ۴"** (a). The same annex names this very case: patient tables of X-ray, CT and MR systems made of fibre-reinforced plastic may, with sufficient experience and evidence, use situation 1 (2.5) although elongation is below 5 per cent. Factor 4 is cautious and fine; say it is our choice. The standard's factor is *tensile strength* over stress; the chapter divides *flexural* strength (310 MPa). The comparative chart gives tensile 40,000 and 35,000 psi, so 241 MPa crosswise: allowed 60 instead of 77 MPa, ratio 26 instead of 33. Skins of a sandwich are pulled, not bent, so 241 is the better number. The conclusion does not change; "یک‌سی‌وسوم" becomes "یک‌بیست‌وششم" in five or more places, or add:
> ۳۱۰ مگاپاسکال استحکام خمشی ورق است. استحکام کششی همان ورق در راستای ضعیف ۲۴۱ مگاپاسکال است و با آن نسبت ۳۳ به ۲۶ می‌رسد.

**M9. Clamped laminate: wrong direction of the modulus** (c). The bolt squeezes the plates through their *thickness*; 18.6 GPa is an in-plane bending value. With 10 GPa through the thickness (from memory: 7 to 12) the share is 48, not 34 per cent, and the swing 24, not 17 MPa. Either use this or write:
> مدول ورق در راستای ضخامت کمتر از مدول خمشی آن است؛ با ۱۰ گیگاپاسکال، سهم پیچ به ۴۸ درصد می‌رسد.

## UNCLEAR

**U1. Is 50 Hz the right goal?** At 50 Hz the average of a free vibration over one pulse is zero; it is a null, not a threshold. Above it the difference per um of support is at most 0.59 (chapter 0.60), between 30 and 50 Hz 1.4 to 1.65. It is a sound working goal for delta = 20 ms and this support motion only. Say "هدف کار ما", not a general rule; exm-ch53-protocol does this well.

**U2. Published measurements are missing and would strengthen the chapter** (all opened):
- Table 32, 40, 57 Hz with 27, 23, 9 um (Suga et al., ISMRM 2012, 2518; laser on the head coil).
- Shear wave in a 2 kg gel with a 60 kg water tank on the table: peaks at 26, 33, 40, 47 Hz, amplitudes 16, 7, 9, 3 um (Suga et al., ISMRM 2013, 2436).
- Peak displacement in the brain about 90 um near 25 Hz (Gallichan et al., ISMRM 2009, 716), about three times the 29 um allowed above. This is the best check the chapter could have.

These were driven left-right, on other scanners. No published table with a first resonance above 50 Hz was found.

**U3. Siemens Sola vibration limit** (i). The sheet adds "The requirement for a max is depending on the frequency"; the chapter applies 1e-4 g at 10 and 20 Hz as if constant. Add: «همان برگه می‌گوید این حد به بسامد بستگی دارد؛ عددهای زیر با فرض حد ثابت‌اند.»

**U4. VC curves** (z). 12.5 um/s is the *rms* velocity per third-octave band (rms from memory; the table says "velocity max level"), 1 to 80 Hz. The table puts fMRI one class lower, at VC-B, 25 um/s. Add «مؤثر» and the range. No later revision that changes the value was found up to December 2026; this was a search, not proof. The maker's sheet decides, as the chapter says.

**U5. Modulus.** 18.6 GPa is the flexural modulus lengthwise (2,700 kpsi); crosswise it is 2,200 kpsi = 15.2 GPa, while the 310 MPa is crosswise. The two are mixed. With 15.2 GPa: 11.7 instead of 12.8 Hz (75 kg), 6.9 instead of 7.5 (250 kg). Chapter 50's 45 GPa is unidirectional S-2 glass from the Hexcel sheet (6.53 Msi = 45 GPa, confirmed). Both are right for their material, and the note under tbl-ch53-properties is good; add «در راستای طول ورق؛ در راستای دیگر ۱۵٫۲».

## WISH

1. Cite Ogura directly: Jpn J Radiol Technol 2006, 62(4), 565-569. A library record gives a clue the chapter lacks: a *solution* phantom was unaffected, the low-density *jelly* changed. That fits "deformation, not shift". Only the record was seen, not the paper.
2. The opening's gel sentence carries no citation; the origin is told only in the data section.
3. Rubber is stiffer at 833 Hz than at 50 Hz. At 1.5 times, the sound path is 0.11, above the limit of one tenth. One sentence.
4. The scope could name torsion and roll among the things not designed.

## Special questions, short

1. 0.47 and 36 um are reproduced (0.467; 36.1 at 22 Hz). The mechanism is right, but not told completely: M2, M3, W3.
2. 15.3 and 44.7 times; strip 67.2 Hz with 250 kg: all reproduced. Rigid supports, glued person and rigid liner are named in the text; pad, roll and sideways motion are not.
3. Beam, sag, 1.13, sandwich shear, transmissibility, root two and sudden load are right with their conditions. Face wrinkling is far away (about 178 MPa). Buckling and stress concentration are not treated; buckling is declared out of scope, stress concentration at bolt holes in a brittle laminate is not mentioned. Fatigue is right in direction; W4 and M9 concern the bolt.
4. Clause 9: factors, 135 kg and body shares agree with the annex (figures A.17, A.19). Amendment 2 changed the tensile safety factor and the dynamic forces from persons (Intertek summary, seen in a search result only); clause text not opened, and the chapter says so honestly. Better: «اصلاحیه سال ۲۰۲۰ همین بند را تغییر داده است.» Trapping, brake and release agree with the annex to 9.2. The annex also says the dynamic test does not apply while the table is inside the magnet; the edge case outside is right. No sentence promises safety; bench step 5 is guarded by tool and supervisor.
5. See U5.
6. References below.
7. See U4.

## The coordinator's four extra points

1. Correct: W1. The board is 30 times stiffer sideways; the mechanism (shear wave, phase) explains the clue, the board's bending does not. The strips have a left-right mode of their own: W2.
2. Correct: W3, with table.
3. Correct on both: M1 and W5.
4. Correct: W4. Under the head it lowers the alternating load when the plates are loaded; the stated answer holds only for a load on the head or a gasket between the plates.

## References

Crossref records agree with the bibliography (title, authors, volume, pages): gallichan2010vibration, sack2011atrophy, hiltunen2006vibration, jafar2016carbonbed (article number 20160108 missing in the bibliography), berl2015vibration. All eleven links to files and pages answered.

| Source | Result |
|---|---|
| gallichan2010vibration, gallichan2009resonance | Text supported. "Meeting abstract 162" is an addition to the title. Its sequence was twice-refocused; the chapter's pair is simpler: say so. |
| hiltunen2006vibration | 0.5 mm supported by the abstract as reported in a search; the laser by Gallichan. The abstract also calls the level acceptable up to b = 1000, with 5 to 17 per cent loss: worth a clause. |
| berl2015vibration | 484 data sets, lighter children: right; selective, M7. |
| sack2011atrophy | 1.64 and 0.80 kPa taken from the bibliography note, record checked, page not reopened. |
| jafar2016carbonbed | "No heating detected" supported by a search extract; 89 per cent could not be confirmed (page blocked). |
| iec60601_1_2005 | Supported; M8. |
| iec60601_1_2020 | Link answers; edition 3.2 agrees with the facts file. |
| acculam2016g10 | Supported (45,000 psi, 2,700 kpsi); U5, M8. |
| diab2020h | 27 MPa and 1.15 MPa are nominal; the guaranteed minimum is 23 and 0.95. Say "nominal". |
| barrett1990fastener | R = 5.0 for steel supported. It calls 0.15 more realistic than 0.2 for K; the chapter's range covers it. |
| upm2015wisaform | Supported. |
| hexcel8552 | 9.8 Msi and 120 ksi supported. |
| siemens2019sola | Supported; U3. |
| wesolowsky2012human | Supported; U4. |
| asm6061datasheet | Link only; values are the common ones. |

## Recalculated and in agreement

Board: I, EI, S, 9.24 MPa, 6.70 + 0.90 mm; first frequencies 18.6, 15.9, 12.8, 9.9, 7.5 Hz; carbon 21.2, aluminium 20.5, 94 mm core 24.0; soft supports 11.7 and 8.9 Hz. Pulses: worst difference 11.0 (135 kg; chapter 11.4 over more weights), 6.9 (75 kg; 7.1), doubled time 3.4 (3.5). Strips: all six frequencies; sound path within the mode sum used. Hand-checked: load table, stray-field ratios from the printed B and slope, bolt table, isolation table, bench 53 um, exercises 3 to 7.

## Dropped from the old chapter

By headings only: local shell bending of the liner, two-stage and active isolation, moving conductors in the field, docking. The plan names most of these; I did not test whether chapters 25, 27, 51 and 63 hold them. Links from chapters 50 and 51 to this chapter are met.

## Not checked

Clause 9.8 and both amendments; full texts of Hiltunen, Ogura and Jafar; the coil forces, stray field, cold mass and quench pressure of chapters 22, 24 and 26 (taken as printed); the birch and closed-shell boards; the liner's 166 Hz; the bench frequencies 26 to 39 Hz; printed pages one by one (two contact sheets and page 32 seen). The roll and sideways frequencies are estimates with assumed shear moduli and body shape: they show the gap, they are not values to print without a calculation in the companion.
