# Chapter 54: review by the subject expert (2026-12-24)

**Counts: WRONG 3, MISLEADING 6, UNCLEAR 4, WISH 4.**

The arithmetic of the chapter is sound. The puzzle was solved again with a different wire method (charge and current pulses, image written out;
nothing imported): 5.12 uA and **16.0 dB** (chapter 5.2 and 16), 30.1 / 30.4 dB, 59.9 dB, 116.6 dB, range **10.3 to 64.2, median 24.7** over the 121 cases.
The faults are in what the numbers are said to cover, in three source statements, and in one safety gap.
Scripts: `_render/review-ch54-expert/` (`wire.py`, `nums.py`, `hose.py`, `hose8.py`, `zip.py`, `sq.py`).

## WRONG

**W1 (WRONG, safety)** `_54-j-people.qmd:24, 47, 56, 60`. Now: the pressure outlet must be independent of the door; nothing says **where it leads**, and the closing list of what is
needed («خروجی فشار، اکسیژن‌سنج، لوله تخلیه گاز و تمرین خروج نیز لازم‌اند») leaves out the emergency exhaust. Problem: an outlet that opens into the corridor or the control
room moves the helium to other people. How I know: ACR Manual on MR Safety, 2024 edition (opened; copy at static.seram.es), siting chapter: all magnet rooms of superconducting magnets should have an emergency exhaust
(unless the vendor says otherwise), its grille in the ceiling opposite the door; passive relief should follow criteria like those of the vent, "including discharge to a protected area", and be
marked; an outward door "is not, by itself, an appropriate means of pressure relief". MHRA 2026, 6.2.3: before a refill, check the vent, the active exhaust fan, and a passive overpressure
relief independent of the RF door. Corrected, line 24, ready to paste:
«خروجی فشار نباید گاز را به راهرو یا اتاق فرمان بفرستد: خود آن باید به محلی حفاظت‌شده و دور از افراد برسد و علامت هشدار داشته باشد. راهنمای آمریکا برای اتاق آهنربای ابررسانا هواکش اضطراری هم می‌خواهد، مگر آنکه سازنده آن را لازم نداند، و دریچه آن را در سقف و روبه‌روی در می‌گذارد تا گاز از راه خروج دور شود. همان راهنما می‌گوید دری که رو به بیرون باز می‌شود به تنهایی راه کم کردن فشار نیست. خروجی فشار و هواکش سوراخ‌هایی در پوسته‌اند؛ پس همان لوله‌های باریک @sec-ch54-e-pipe را می‌خواهند و باید در برابر یخ و گرد باز بمانند.»
Table row 47: «خروجی فشار مستقل از در کجاست و گاز آن به کجا می‌رود؟». Line 56: «خروجی فشار، هواکش اضطراری، اکسیژن‌سنج، لوله تخلیه گاز و تمرین خروج نیز لازم‌اند.» Add «هواکش اضطراری» to the box, line 60.
(ACR's March 2026 edition is already in the bibliography as `acr2026mrsafety`; I did not open that edition. Check these two sentences there before citing it.)

**W2 (WRONG)** `_54-e-pipe.qmd:49`, box line 52 ff., `_54-z-closing.qmd:87`. Now: a plastic hose of salt water or coolant is treated like the metal wire: the attenuation of the pipe «از میان می‌رود».
Problem: water is a poor conductor; the wave in this coaxial line dies slowly, but it dies. Two routes (exact lowest mode of a rod in a pipe, and a line with the impedance of the rod) agree
within 2 dB. Pipe 5 x 30 cm, 127.7 MHz, 192 dB when empty:

| Hose, inner diameter | salt water, 1.5 S/m | tap water, 0.05 S/m |
|---|---|---|
| 8 mm | 37 dB | 74 dB |
| 12 mm | 27 dB | 57 dB |
| 20 mm | 20 dB | 42 dB |

So most of the 192 dB is lost and the room is spoiled (below 85 dB), but not "nothing is left". The opposite case is missing: water that **fills** a narrow metal pipe bonded to the wall. There the pipe of
5 x 30 cm keeps 181 dB with pure water and 184 dB with salt water. This is how water does enter (Nelco planning guide, opened: waveguide usually 4 diameters long, a dielectric coupling outside). Line 55 of `_54-g-answer.qmd`
sends the water hose to "shield or filter", which cannot be done to water. Corrected, ready to paste (line 49):
«رسانا لازم نیست فلز باشد. شلنگ پلاستیکی پر از آب نمک هم با لوله کابل هم‌محور می‌سازد، ولی کابلی پرتلف: برای شلنگی با قطر درونی ۱۲ میلی‌متر، از ۱۹۲ دسی‌بل فقط حدود ۲۷ دسی‌بل می‌ماند و با آب لوله‌کشی حدود ۵۷. هر دو کمتر از ۸۵ است. اگر آب خودِ یک لوله فلزی باریک را پر کند و آن لوله دورتادور به دیوار وصل باشد، وضع فرق دارد: لوله ۵ در ۳۰ سانتی‌متری پر از آب هنوز حدود ۱۸۰ دسی‌بل می‌دهد. ولی قطر مهم است: آب طول موج را حدود ۹ برابر کوتاه می‌کند، بسامد قطع لوله ۱۵ سانتی‌متری را به ۱۳۱ مگاهرتز می‌رساند، و از ۳۰ سانتی‌متر چنین لوله‌ای با آب خالص فقط ۱۴ دسی‌بل می‌ماند.»
Box: after «اگر رسانایی از لوله بگذرد» write «اگر سیم یا رسانای خوب دیگری ...». Exercise 5: «آب نمک رساناست و با لوله کابل هم‌محور پرتلفی می‌سازد؛ از ۱۰۰ دسی‌بل فقط حدود ۱۳ تا ۲۳ دسی‌بل می‌ماند (قطر درونی شلنگ ۲۰ تا ۱۰ میلی‌متر).»
`_54-g-answer.qmd:55`: «آب را از لوله فلزی باریکی می‌گذرانند که دورتادور به دیوار وصل است و بیرون دیوار با قطعه‌ای نارسانا از لوله‌کشی ساختمان جدا می‌شود.»

**W3 (WRONG)** `_54-d-door.qmd:29`, last sentence. Now: «در ۱۱ اتاق کهنه نیز تضعیف در با گذشت سال‌ها کم شده بود.» Problem: no old room was followed over years. Small et al. (full text opened) measured each room once and
correlated attenuation with age over all **51** rooms (door, 128 MHz: r = -0.667; window also falls; panel not significant), and say themselves that repeated measurements were not feasible. Corrected:
«در مقایسه ۵۱ اتاق، درِ اتاق‌های کهنه‌تر تضعیف کمتری داشت. هر اتاق فقط یک بار سنجیده شد؛ پس این مقایسه اتاق‌های مختلف است، نه پیگیری یک اتاق در طول سال‌ها.»

## MISLEADING

**M1 (the puzzle's limit)** `_54-g-answer.qmd:23`; also `_54-a-need.qmd` table, `_54-z-closing.qmd` data and scope. Now: the only named faults of the model are echoes and straight wire, and
«حکم عوض نمی‌شود». Problem: the receive coil lies in the **bore**, and the bore is a pipe below cutoff, as this very chapter teaches. With a shield of 0.65 to 0.70 m inside the bore: cutoff 270 to 251 MHz, 43 to 39 dB per metre;
from the end of the 1.8 m cryostat (chapter 22) to the centre 0.9 m, so **35 to 39 dB** if the bore is empty. 64 + 39 = 103 dB: the case with the best lengths would then pass 85, and «در هیچ یک از ۱۲۱ حالت» is no longer a proof.
With a patient the body is the conductor in the pipe (section h) and much of this is lost. Small et al. laid a 2 m cable on the table in their test to copy exactly that. The story's case stays bad in both limits: 16 to about 55 dB.
In the other direction the room makes it worse: the inner wire radiates 7 nW; in a room of 142 m3 with Q = 100 the echoes alone give 0.8 mV/m, more than the direct 0.54. So the claim about the story's wire is allowed; the claim for all lengths is not. Corrected:
«مدل سه چیز را ندارد. بازتاب دیوارها می‌تواند نتیجه را ده دسی‌بل یا بیشتر به هر سو ببرد. سیم صاف، عمود بر دیوار و در راستای میدان فرض شده است. و سیم‌پیچ در مدل در فضای باز اتاق است، نه درون تونل دستگاه. تونل خالی خودش لوله‌ای پایین‌تر از بسامد قطع است و تا مرکز آن حدود ۳۵ تا ۴۰ دسی‌بل دیگر می‌دهد؛ بدن بیمار، که مانند سیم از دهانه تونل می‌گذرد، بخش زیادی از این تضعیف را از میان می‌برد. پس ۱۶ دسی‌بل برآوردی از مدلی ساده است، نه پیش‌بینی یک اندازه‌گیری. برای سیم داستان حکم عوض نمی‌شود: ۱۶ و ۴۰ دسی‌بل هم با هم ۵۶ است، کمتر از ۸۵. برای بهترین طول‌ها، با ۶۴ دسی‌بل، بدون محاسبه تونل نمی‌توان چنین گفت.»
Scope line: replace «در همه طول‌های آزموده برقرار ماند» by «در مدل بدون تونل، در همه طول‌های آزموده برقرار ماند». This also explains better than now why rooms with 50 or 80 dB gave clean images (section f).

**M2 (would it look like this?)** `_54-g-answer.qmd:15`. 59 dB over the noise of one pixel is an amplitude of about **890** times the noise: far brighter than tissue (tens to a few hundred). Simulated in a 256 image: with the line
between two columns, **all 256** columns get more than one noise unit from its wings; with the story's 127.65 MHz (-105.0 columns from the centre, by luck almost exactly on a column) 73 columns do. A thin
bright line as in the opening belongs to a much weaker wave. Bore, body and hospital walls (free sight is assumed) can supply the difference. Add after «... بالاتر از نوفه یک پیکسل است»:
«یعنی دامنه خط حدود ۹۰۰ برابر نوفه است، پررنگ‌تر از خود بدن، و لبه‌های آن در ستون‌های بسیاری دیده می‌شود. خط باریک داستان از موجی بسیار ضعیف‌تر هم برمی‌آید؛ در بیمارستان دیوارهای ساختمان و تونل دستگاه موج را کم می‌کنند.»

**M3** `_54-h-bench.qmd:19`. Now: head 55, body earthed 25, «وقتی حفاظ‌های قوسی ... افزوده شد، به ۱٫۲ ... این همان قاعده دیوار است: رسانا باید ... وصل باشد». The source (arXiv 2507.07459, opened) also gives the arc shields **without** earthing: **1.8**.
So for the head the arcs did most of it and earthing little; the text leaves this out and draws the opposite lesson. Corrected: «برای سر، ۵۵ برابر بود و با وصل کردن بدن به زمین دستگاه ۲۵ برابر. حفاظ‌های قوسی دور سر، بدون وصل کردن بدن، آن را به ۱٫۸ رساندند و هر دو با هم به ۱٫۲. پس برای دست، وصل کردن رسانا در محل عبور کافی بود؛ برای سر، بستن دهانه حفاظ سهم بزرگ‌تری داشت.»

**M4** `_54-a-need.qmd:58`. (a) Edition: ITU's page (opened) says **P.372-18, approved 8 September 2026, "In force (Main)"**. Its PDF refused my download and is too large for the reader, so I could not compare. The constants 76.8 / 72.5 / 67.2 and 27.7 are the same in edition 9 and in
edition 11 (as printed in the Norwegian report); that later editions keep them is my memory. My recalculation of 8.0, 12.3, 7.5, 4.1 uV/m agrees. (b) The Norwegian sentence follows the **city** number, but for cities the report (opened) says the reduction is not statistically significant and does not challenge the ITU values; clearly lower were residential and rural. Corrected:
«ویرایش جاری این سند ویرایش ۱۸ از سپتامبر ۲۰۲۶ است؛ ما متن ویرایش ۹ از سال ۲۰۰۷ را باز کردیم. اندازه‌گیری نروژی سال‌های ۲۰۱۳ و ۲۰۱۴ در محله‌های مسکونی و روستا نوفه‌ای کمتر از این رابطه یافت؛ در شهر اختلاف در محدوده پراکندگی داده‌ها بود [@skeie2016noise].»

**M5** `_54-f-room.qmd:31`. «گستره آن‌ها به پیش‌بینی ما نزدیک است» compares unlike things: the measurement is the full range of 45 readings, two antennas 2 m apart beside the room, with a strong direct wave; the forecast is the 5 and 95 % points of a field with no direct wave. Delete the sentence, or: «این دو را نمی‌توان مستقیم مقایسه کرد، ولی هر دو نشان می‌دهند که محل آنتن خوانش را ده دسی‌بل یا بیشتر عوض می‌کند.»

**M6** `_54-j-people.qmd:22`. Attribution: that a lock can jam under pressure is not in MHRA; MHRA reports inward doors impeded and one outward door blown open. MHRA 4.4.6 also says what to do, and it is missing: the door should be propped open until the room is evacuated, and people keep low. Corrected end of paragraph:
«راهنمای بریتانیا گزارش‌هایی از هر دو نوع دارد: درهای رو به داخل که باز شدنشان دشوار شد و دری رو به بیرون که ناگهان باز شد. پس می‌خواهد جهت در با سازنده و مسئول ایمنی بررسی شود و **خروجی فشار مستقل از جهت در باشد** [@mhra2026mri]. هنگام تخلیه افراد، در باید باز نگه داشته شود تا گاز بیرون برود.»
On the question of the makers: MHRA and ACR prescribe no direction and leave it to vendor, safety expert and designer. GE's room requirements (5850260-1EN rev. 9, opened) name a "pressure equalization vent" the customer must maintain, and give no direction. Siemens and Philips manuals were not found.

## UNCLEAR

**U1 (earth of the room)** `_54-b-sheet.qmd:35`. True as far as it goes (4.6 uH, 3700 ohm confirmed), but the plan's "single earth point" is not in the text. GE: more than 1000 ohm to earth during construction, then connection to one common stud, at most 1.5 m from the penetrations, 0.1 ohm between any two earthed devices. US building specification UFGS 13 49 21 (opened): earth at a single point. Reason (Nelco): earth loops. Add:
«در اتاق‌های بیمارستانی، پوسته را هنگام ساخت از زمین ساختمان جدا نگه می‌دارند (یک سازنده بیش از ۱۰۰۰ اهم می‌خواهد) و سپس فقط در یک محل، نزدیک صفحه ورودی کابل‌ها، به زمین حفاظتی وصل می‌کنند. اگر پوسته در چند جا به ساختمان وصل باشد، جریان‌های ۵۰ هرتز از خود پوسته می‌گذرند. "یک محل" به معنای حذف زمین حفاظتی نیست.»
The floor belongs here too: it is part of the shell, and bolts and moisture under it make unwanted second connections.

**U2** `_54-g-answer.qmd:3`. The coil is 1 m from the wire, but the result also needs its distance from the wall: 1.5 m in the program. At 0.75 m the answer is 23 dB, at 0.5 m from the wire 11, at 2 m 22. Write «فاصله آن از سیم‌پیچ گیرنده ۱ متر است و سیم‌پیچ ۱٫۵ متر از دیوار فاصله دارد.» The wire of radius 2 mm is also not «سیم باریک»; with 0.25 to 0.5 mm the answer is 20 to 18 dB. State the radius in the lesson, not only in the data table.

**U3** `_54-z-closing.qmd:115, 136, 181` (formulas without a source).
- Square hole: my own solution converges to **0.260** (0.2582, 0.2591, 0.2596, 0.2599 for 20 to 56 cells per side), so 0.259 is right within 0.5 %. I found **no open source** for the value. Drop «شناخته‌شده»: «قطبش‌پذیری روزنه مربعی با خانه‌های ریزتر به ۰٫۲۶۰ برابر مکعب ضلع همگرا شد».
- Ellipse: right, and derivable in one line; no citation needed. Add to step 2: «برای بیضی‌گون رسانا با حجم $V$ و ضریب واقطبش $n$، گشتاور $\varepsilon_0VE/n$ است؛ وقتی نیم‌قطر سوم به صفر می‌رود، $V/n$ به $\frac{4\pi}{3}a^3e^2/(K-\mathcal E)$ می‌رسد.» (integral checked numerically). The circle limit $4a^3/3$ agrees with Kurennoy, arXiv physics/0001065, eq. 42 (opened).
- Net: open source found: Luukkonen et al., arXiv:0705.3548, eq. 4 and the line below it (opened): grid parameter with $\ln\,1/\sin(\pi w/2D)$, approximately $\ln(2D/\pi w)$. Exact logarithm: 55.7 dB instead of 56.0. Cite it at @eq-ch54-grid and replace «رابطه شناخته‌شده». An erratum of the paper exists; not opened.

**U4** `_54-h-bench.qmd:11`. «در محدوده شهری ۱ تا ۲» is the report's suburban and suburban-to-urban part; in its urban part the same station reaches 3 mV/m. Write «۱ تا ۳ میلی‌ولت بر متر در حومه و شهر».

## WISH

**H1** `_54-f-room.qmd`: the installation itself changes the room: median 105 dB when built, 98.7 dB after the scanner was installed, worst loss 63 dB (Small, 18 rooms). It supports the plot: «در ۱۸ اتاقی که عدد زمان ساخت هم موجود بود، میانه از ۱۰۵ به ۹۸٫۷ دسی‌بل رسید و در یک اتاق ۶۳ دسی‌بل کم شد.»
**H2** `_54-f-room.qmd:37`: IEEE 299 statements confirmed for the project page (active project, approved 13 February 2025, nothing published). Add that makers still order tests by the 2006 text (GE rev. 9): «سازنده‌ها هنوز به همین ویرایش ارجاع می‌دهند.»
**H3** `_54-h-bench.qmd:47`: right for end of 2026, but only research is named. Two cleared products exist, already in chapter 26: Swoop (newest clearance K262622, 19 August 2026, use "at the point of care", 63 to 65 mT, opened) and MGNTQv0 (K260616). Add: «دو محصول تجاری @tbl-ch26-machines هم برای کار کنار تخت مجوز دارند؛ این مجوز به معنای کیفیت برابر با ۳ تسلا یا نبودن ناحیه خطر نیست.»
**H4** @tbl-ch54-push: a sealed room gives a feeling for the size: 1 m3 of gas (1.3 litres of liquid) in 142 m3 raises the pressure by 700 Pa. @tbl-ch54-door: 103 dB is for ideal contacts; the median of real doors at 128 MHz was 91.5 dB.

## Answers to the special questions
1. Allowed 0.204 uV/m, 84.6 dB, table 65 / 85 / 92 / 106 / 92 / 109: all confirmed. Claim allowed for the story's wire; see M1, M2, U2.
2. 32 dB per diameter, 27.3, cutoff, honeycomb example: right. Water: W2.
3. U3.
4. Slots, seams, net (56 and 100 dB), door table: confirmed. Direction of every effect right. Earth: U1.
5. IEEE 299: right (H2). ITU: M4. The 0.9 mT line: FDA guidance (opened; 0.9, with 0.5 accepted as more cautious), ACR 2024 (opened) and MHRA agree with the text. IEC text itself not opened.
6. Agrees with chapters 20, 22, 24 and 28: 0.85 and 1.16 mT, the four conditions, 15 m and 5 m, 2.5 nT, 4.56 and 3.00 m. "15 m" is for the lift only; chapter 20 gives no number for vehicles, so say so in @tbl-ch54-site: «برای خودرو و قطار عددی نداریم؛ باید سنجید».
7. W1, M6. Oxygen (18.8 %, 13 litres, 71 m3/s) confirmed; alarm level and monitor seen and heard: as in MHRA.
8. H3.

Dropped from the old text: I compared its headings with the plan's inventory, not every sentence. The one loss I found is the single earth point (U1).

## Not checked
P.372-18 text; IEEE 299 and IEC 60601-2-33 texts; ACR March 2026 edition; the 5500 to 8000 kg of @foo2018compact3t (download failed); Siemens and Philips planning guides; loads of the floor as structure; echoes and bore only estimated, not simulated;
the current-line figure and the simulated two-source cancellation (5.1 and 1.06) were not recomputed. The Q of 100 and the bore shield of 0.65 to 0.70 m are my assumptions. Only 8 of the page images were looked at.
