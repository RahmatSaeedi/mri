# Chapter 72: expert review (spare parts, reliability, field service, decommissioning), 2026-12-24

**Counts:** WRONG 6, MISLEADING 11, UNCLEAR 6, WISH 4. Own programs: `_render/review-ch72-expert/calc.py`, `common.py` (nothing imported from the companion). All printed numbers were
reproduced except the one threshold in U1. The arithmetic is sound; the faults are in law, in the story, in what is left out at the end of life, and in how firmly the fifth part is recommended.

## WRONG

**W1 (WRONG)** `_72-k-moving.qmd:30` (and `@iran1394devices`). Now: «ورود تجهیزات پزشکی مستعمل ممنوع است، ماده ۵۶ … آیین‌نامه ۱۳۹۴».
Problem: an older regulation. The book itself (`_75-f-iran.qmd`) uses the regulation of 1 Dey 1397, whose last article cancels all earlier rules that conflict with it. There the ban is **Article 47**, and **Article 48** allows import of refurbished or remanufactured equipment under conditions; the row hides this.
How I know: full text of 1397 opened at solh.ir (the source of `iran1397regulation`); 1394 text opened at imed.iums.ac.ir (Articles 56 and 57 say the same two things). A later directive on renting equipment (same university) cites the ban as "Article 74", so the numbering in some other version differs: give the date with the number.
Corrected: «| ایران، دستگاه کارکرده | ورود تجهیزات پزشکی مستعمل برای عرضه و مصرف ممنوع است (ماده ۴۷). دستگاه نوسازی‌شده حساب جدا دارد و فقط با شرط‌های ماده ۴۸ و تصویب کمیته فنی وارد می‌شود [@iran1397regulation] | آیین‌نامه ۱ دی ۱۳۹۷؛ ویرایش بعدی را بپرسید |»

**W2 (WRONG)** `_72-h-worth.qmd`, against the opening, lesson f and lesson j. Now: «سازنده نوشته است که قطعه این دستگاه سیزده ساله را فقط یک سال دیگر می‌دهد».
Problem: the chapter opens with eight scanners «از یک مدل». If parts for this model end in one year, they end for the other seven too; but lesson f plans six more years and lesson j buys parts for the seven. The decision t = 1 therefore destroys the main answer.
Corrected: «در داستان ما این دستگاه قدیمی‌ترین ویرایش همان مدل است. رایانه و سیم‌پیچ گرادیان آن با هفت دستگاه دیگر فرق دارد، و سازنده نوشته است که پشتیبانی همین ویرایش یک سال دیگر پایان می‌یابد.» Then in lesson j keep the condition «ویرایش یکسان»: it now has a real meaning (gradient module and receive coil must be checked one by one).

**W3 (WRONG)** `_72-k-moving.qmd:7`, caption and drawing `ch72-air`, `shelf.py` line 4.6. Now: «مقررات آمریکا بسته‌ای را که میدانش در ۴٫۶ متری (۱۵ فوت) …».
Problem: **49 CFR 173.21(d) prints "0.00525 gauss measured at 4.5 m (15 feet) from any surface of the package".** Chapter 26 is right. 4.6 m is the figure of the international air rule: IATA packing instruction 953 prints "4.6 m (15 ft)", 0.418 A/m (0.00525 gauss), or a compass deflection of at most 2 degrees.
How I know: Cornell copy opened 24 Dec 2026, and the official annual editions of 2024 and 2025 (govinfo.gov PDF). The current eCFR page refused automated access. IATA: a university reprint of October 2008 (research.columbia.edu, `IATAPackingInstruction954.pdf`, which also contains 953); the ICAO paper DGP-WG/05-WP/52 also has 4.6 m. The 2026 IATA and ICAO texts are sold and I did not see them.
Numbers: dipole of 5803 A m²: 12.7 µT at 4.5 m = 24 limits; 11.9 µT at 4.6 m = 23 limits. The rule counts from the surface, the dipole from the centre: with 0.3 m more, 20 limits. So write «بیش از بیست برابر» in both chapters; the 23 of chapter 26 belongs to 4.6 m and stands there beside 4.5 m.
Corrected: «مقررات آمریکا بسته‌ای را که میدانش در ۴٫۵ متری سطح آن (۱۵ فوت) از ۰٫۵۲۵ میکروتسلا بیشتر باشد در هواپیما ممنوع می‌کند [@cfr49_173_21]. قاعده بین‌المللی حمل هوایی همین حد را در ۴٫۶ متری می‌نویسد؛ هر دو عدد گردشده ۱۵ فوت‌اند. در @sec-ch26 دیدید که مکعب‌های دستگاه رومیزی، اگر هم‌جهت بسته شوند، بیش از بیست برابر این حد میدان می‌سازند.»

**W4 (WRONG)** `_72-k-moving.qmd:17`. Now: «کمبود هلیوم در ۲۰۲۶ و آهنرباهایی که هلیوم کمی دارند در @sec-ch25 و @sec-ch76 آمده‌اند.»
Problem: no chapter speaks of a helium shortage in 2026 (searched all `chapters/`); chapter 25 has only the low-helium magnets, chapter 76 neither. The claim also has no source.
Corrected: «آهنرباهایی که هلیوم کمی دارند در @sec-ch25 آمده‌اند. برای انبار، هلیوم هم زمان تحویل دارد.» Then: «مرکزی که آهنربای پر از هلیوم دارد، این زمان را هم مثل زمان یک قطعه می‌پرسد. …»

**W5 (WRONG)** `_72-k-moving.qmd:11`. Now: «شرکت فرستنده محکوم شد».
Problem: the circular says "The **freight forwarder** responsible for the consignment was later convicted"; shipper and forwarder are two parties in it. Also «له شد» is more than "seriously injured".
Corrected: «انگشت شست یک کارمند میان دو قطعه به‌شدت آسیب دید و شرکتی که حمل بار را ترتیب داده بود محکوم شد [@hkcad2025magnets].»

**W6 (WRONG)** `_72-f-last.qmd`, the count of six boards. Problem: it breaks two rules of the same chapter.
(a) Lesson e gives this very board a failure rate of 0.05 a year **on the shelf**; lesson f forgets it for a stock that lies six years. With it (my simulation, bad boards found and removed at once): 6 boards suffice with 91 %, not 97 %; with the uncertain rate 77 %, not 84 %; ten boards 93 %, not 96 %; 95 % needs 7 and 11.
(b) Lesson h removes one of the eight. For seven machines (mean 2.6) the known rate needs 6 for 95 % (5 give 94.9 %), the uncertain rate 9.
Corrected (after «برای ۹۵ درصد ۱۰ برد لازم است»): «این حساب فرض می‌کند بردها روی قفسه خراب نمی‌شوند. اگر همان نرخ ۰٫۰۵ در سال @sec-ch72-e-shelf درست باشد، شش برد با احتمال ۷۷ درصد کافی است، نه ۸۴ درصد، و برای ۹۵ درصد ۱۱ برد لازم است. آزمون سالانه بردهای انبار هم بخشی از سفارش آخر است.»

## MISLEADING

**M1 (MISLEADING, safety)** `_72-i-end.qmd`, «یک» and «پنج». The ideas «who» and «which evidence» are right, and I found **no sentence that instructs an untrained person**. But things that can injure the buyer of the scrap are absent, and the lesson says «پنج چیز»:
- **Stored charge.** The capacitor banks of the gradient amplifier (chapter 67: 2600 V, 41 kJ) stay charged after the cable is off. The certificate has only «برق … جدا شده».
- **Gas under pressure in cold head, hoses and compressor**, also with zero field and an empty vessel (a Sumitomo RDK/CSW-71D table gives a static pressure of about 1.6 MPa; seen as a search extract only).
- **Beryllium oxide** in some RF power transistors and ceramics: harmless whole, dangerous as dust. Source opened: UK Merchant Shipping Notice M.646 (assets.publishing.service.gov.uk/media/5a7cd414e5274a2c9a4845c5/msn646.pdf). Chapter 50 has only the copper alloy.
- **Phantom liquids** (nickel; MHRA 2026, section on phantoms), **old oil with PCB and metals with mercury** (MHRA 6.7.2 names both), lead-acid or lithium batteries of the uninterruptible supply, refrigerant of the chiller.
- **The cold vessel.** «ظرف هلیوم خالی» is wrong for a magnet that goes to another hospital: it may travel cold, with helium. Then the open gas path and the transport rule for a cryogenic load matter.
Corrected, second paragraph of «مالک چه چیزی را بررسی می‌کند؟»: «گواهی نوشته سرویس مجاز، با نام و تاریخ، که پنج جمله دارد: میدان پایین آمده و با سنجش تأیید شده است؛ ظرف هلیوم خالی و گرم است، یا اگر سرد حمل می‌شود، مقدار هلیوم و باز بودن راه گاز نوشته شده است؛ برق و آب جدا شده و نبود بار در همه بانک‌های خازن سنجیده شده است؛ گاز پرفشار سر سرد، شیلنگ‌ها و کمپرسور تخلیه شده یا روی آن‌ها نوشته شده است که پرفشارند؛ دستگاه برای حمل آماده است.» (then «چهار جمله» becomes «پنج جمله» in self-test 1 too)
Corrected, new paragraph in «پنج»: «بعضی ماده‌ها فقط وقتی خطرناک می‌شوند که کسی آن‌ها را بشکند، ببرد یا باز کند. در بعضی ترانزیستورهای توان [RF]{.ltr} سرامیک اکسید بریلیوم هست که گرد آن به ریه آسیب جدی می‌زند. مایع بعضی فانتوم‌ها نیکل دارد. در دستگاه‌های قدیمی شاید روغن خازن یا ترانسفورماتور [PCB]{.ltr} داشته باشد. باتری و مایع سردکننده چیلر هم راه جدا دارند. مالک از سازنده فهرست این ماده‌ها را می‌خواهد و آن را پیش از هر بریدن به بازیافت‌کننده می‌دهد. هیچ کس در مرکز چیزی را باز نمی‌کند.»

**M2 (MISLEADING, safety)** `_72-k-moving.qmd:7`. Now: «آرایه کامل … در همین فاصله بسیار پایین‌تر از حد است.»
Problem: a reader concludes that the finished bench magnet is an ordinary parcel. The IATA rule has a **second, lower** line: only below 0.159 A/m (0.002 gauss) at 2.1 m is an article "not restricted as a magnetized material". With the 24 A m² of chapter 26, the array gives 0.0052 gauss at 2.1 m from its centre and 0.0035 at 2.4 m: above it. It may fly, but as declared UN 2807; and the built magnet will not be better than the paper one.
Corrected: «آرایه کامل در این فاصله بسیار پایین‌تر از حد است، ولی بسته‌ای معمولی نیست. قاعده بین‌المللی (متن ۲۰۰۸ را خواندیم) مرز دومی هم دارد: فقط اگر میدان در ۲٫۱ متری از ۰٫۲ میکروتسلا کمتر باشد، بسته ماده مغناطیده به شمار نمی‌آید. میدان دور طرح ما از این مرز بیشتر است. پس باید اعلام شود.»

**M3 (MISLEADING)** `_72-j-answer.qmd`, the bold answer. It is stated without the 66 per cent, which follows a page later; the closing repeats it with «پنجمی نه همیشه». Four parts (19 units, 899 h) are firm, the fifth is a preference.
Corrected bold text: «**فن، منبع تغذیه، پمپ چیلر و برد کنترل، از هر یک یک عدد: این چهار خرید محکم است و با ۱۹ واحد ۸۹۹ ساعت کم می‌کند. با نرخ‌های شمرده‌شده، ۲۵ واحد بعدی برای ماژول [RF]{.ltr} است: روی هم ۴۴ واحد، و انتظار هشت دستگاه از ۱۳۰۱ به ۲۲۴ ساعت در سال می‌رسد، ۱۰۷۷ ساعت کمتر. قطعه پنجم به شمارش‌های کم حساس است.**»

**M4 (MISLEADING)** same file, table of three purchases. The service manager's purchase stops with 5 units in the pocket, while هادی spends to the end. Going on down the price list with what still fits buys supply and fan: 45 units, **440 h**, not 107.
Corrected: change the row to «مسئول سرویس: ماژول گرادیان، سپس آنچه هنوز جا می‌شود (منبع و فن) | 45 | 440» and the sentence to «ماژول گرادیان با ۴۰ واحد فقط ۱۰۷ ساعت می‌دهد؛ منبع و فن با ۵ واحد ۳۳۳ ساعت.» This is also the better lesson. (Closing, handover and `test_printed_answer` follow.) If 107 stays, say «فقط ماژول گرادیان؛ ۵ واحد می‌ماند».

**M5 (MISLEADING)** `_72-f-last.qmd:43`. Now: «اگر در دو سال اول سه برد مصرف شود، نرخ بیش از چیزی است که فرض کرده‌ایم». With the assumed rate this happens by chance in 8 % of cases. The chapter's own lesson d forbids this conclusion.
Corrected: «اگر در دو سال اول سه برد مصرف شود، که با نرخ ۰٫۵ فقط ۸ درصد احتمال دارد، نرخ را دوباره برآورد می‌کنیم؛ هنوز زمان برای راه سوم هست.»

**M6 (MISLEADING)** `_72-k-moving.qmd`, row on permanent magnets. Now: «برای MRI از ۲۴ مه ۲۰۲۹». Article 28(10) says so, but 28(1) and (3) start only two years after an implementing act on the label. It was due on 24 Nov 2026; I found no sign that it was adopted. If it comes after May 2027, the label comes later. A change of the same regulation, 2025/0385(COD), is open: Parliament voted on 20 Oct 2026, talks with the Council followed. Also a data carrier, not the label, holds the removal steps.
Corrected: «برچسبی که می‌گوید دستگاه آهنربای دائمی دارد یا نه و از چه نوع، و پیوندی به راه بیرون آوردن آن … | برای [MRI]{.ltr} نه زودتر از ۲۴ مه ۲۰۲۹، و دو سال پس از مصوبه شکل برچسب که هنوز آن را نیافتیم؛ تغییر متن در پارلمان و شورا در جریان است»

**M7 (MISLEADING)** `_72-i-end.qmd`, data. «همین راهنما می‌گوید بازنویسی چندباره دیگر لازم نیست» is true (appendix on changes), but alone it says that one overwriting is enough. Section 3.1.1 of the same guide warns that overwriting cannot reach all cells of flash memory and asks for a stronger method there. Consoles and boards have flash.
Corrected: «همین راهنما می‌گوید بازنویسی چندباره لازم نیست، ولی در حافظه‌های فلش، مانند [SSD]{.ltr}، بازنویسی به همه خانه‌ها نمی‌رسد و درجه دوم یا سوم لازم است [@nist2025sp80088r2].» Add: «گذرواژه‌ها و راه دسترسی از دور سازنده هم همان روز بسته می‌شود.»

**M8 (MISLEADING)** `_72-e-shelf.qmd:19`. Now: «بهترین آزمون برد آن است که سرویس‌کار مجاز آن را … در دستگاه بگذارد». «بهترین» has no source, and chapter 68 (lesson e) charges every exchange with a 4 % chance of a new failure. A yearly trial is two exchanges. The gain here (23 h a year) must pay for that, for the hours of work and for the risk to a healthy board.
Corrected: «یک راه آزمون آن است که سرویس‌کار مجاز برد را در سرویس برنامه‌ریزی‌شده، طبق رویه سازنده، در دستگاه بگذارد. این کار هم بی‌زیان نیست: هر باز و بسته کردن می‌تواند خرابی تازه‌ای بسازد (@sec-ch68). اگر سازنده آزمون بیرون از دستگاه دارد، آن را بپرسید.»

**M9 (MISLEADING)** `_72-b-second.qmd`, conditions. The text says that dependent failures are «بسیار محتمل‌تر», but the bold answer is never tested against them. My test: a share q of the events takes two parts of one kind at once, same mean rate. A second supply is worth 2.6 h (q = 0), 21 h (q = 0.1), 51 h (q = 0.3). Up to q = 0.15 the purchase stays; **at q = 0.2 the RF module falls out** in favour of second copies and the receive coil. The five parts then save 900 h, not 1077.
Corrected, new row of the robustness table: «| از هر پنج رویداد خرابی، یکی دو قطعه هم‌نوع را با هم بگیرد | فن و منبع و پمپ دوم و سیم‌پیچ گیرنده به جای ماژول [RF]{.ltr}؛ پنج قطعه فقط ۹۰۰ ساعت |»

**M10 (MISLEADING)** `_72-j-answer.qmd`, «در ۶۶ درصد». The number depends on the half failure added to each count: I get 65 % (0.5), 49 % (1), 77 % (nearly 0). With delivery times uncertain by about 30 % as well: 59 %. Prices are not in the table at all, though the margin is **one unit**: at a price of 27 the module no longer fits (then 1004 h with coil, second fan and second board).
Corrected: «ماژول [RF]{.ltr} در حدود دوسوم موردها؛ با فرض‌های آغازین دیگر، از نیمی تا سه‌چهارم.» and a row «| قیمت ماژول [RF]{.ltr} ۲۷ واحد شود | دیگر جا نمی‌شود؛ سیم‌پیچ گیرنده به جای آن، ۱۰۰۴ ساعت |»

**M11 (MISLEADING)** `_72-h-worth.qmd`. The method (cost per year on both sides) is right. But a contains the loss by downtime and b is defined only as «هزینه سالانه دستگاه تازه … با سهم سالانه قیمت»: not visibly the same quantity. Interest is excluded without its effect: new machine 130 (0 %), 160 (5 %), 179 (8 %), 193 (10 %) a year; repair for one year 180, 186, 190, 192. The decision «کنار می‌رود» holds to about 8 % and is a tie at 10 %. Break-even falls from 1.7 to 1.0 years.
Corrected: «$b$ همان جمع برای دستگاه تازه است: سرویس، برق و زیان ازکارافتادگی، به اضافه سهم سالانه قیمت، نصب و آماده‌سازی اتاق.» and «بهره پول دستگاه تازه را گران‌تر می‌کند: با بهره واقعی ۱۰ درصد در سال، دو راه در همین مثال تقریباً برابر می‌شوند. هزینه برچیدن در هر دو راه می‌آید، فقط در زمانی دیگر.»

## UNCLEAR

**U1** `tbl-ch72-robust`: «بیش از ۳۶ درصد». At 0.36 the coil already wins (1082 against 1078 h), at 0.35 not. Write «بیش از ۳۵ درصد».
**U2** Greedy rule. It is optimal at 45 units (I tried all purchases up to four of each), and the text claims no more; self-test 2 is right. A number would help: greedy loses more than 1 h for 29 of the budgets 1 to 120, most at 9 units (333 against 449 h). Paste in answer 2: «با ۹ واحد، این راه ۳۳۳ ساعت می‌دهد و بهترین خرید ۴۴۹ ساعت.»
**U3** `_72-k-moving.qmd`, 49 CFR 173.320. «گزارش حادثه و آموزش سر جای خود است» is incomplete: shipping papers, marking and emergency information (part 172, subparts C, D, G) also remain. Write «سند حمل، نشانه‌گذاری، آموزش و گزارش حادثه سر جای خود است».
**U4** `_72-f-last.qmd`, Red Pitaya. The letter names four variants (Low Noise kit, Low Noise OEM, Z7020 Low Noise, External clock) and says "**some** STEMlab 125-14 products". The plain STEMlab 125-14, named in chapter 40, is not in the list. Add: «برد ساده [STEMlab 125-14]{.ltr} که در @sec-ch40 دیدید در این فهرست نبود.»
**U5** `tbl-ch72-last`, 75 units. Three adapters cover exactly the mean demand, which the page before calls insufficient (65 %). Say «سه رابط به طور میانگین؛ رابط بعدی را هر وقت لازم شد می‌سازند».
**U6** Two citations. RAND (`feeney1966inventory`): the abstract page describes the method but never names Palm; write «پایه این روش …» and take the name out of the cited clause. MHRA on resale: source says "both parties should be clear about their legal liabilities", not that an agreement must be written: «دو طرف باید مسئولیت‌های قانونی خود را روشن کنند». In the data section, `gach2019igrt` is the torso **receive** coil: write «سیم‌پیچ گیرنده تنه» (with a reader, «سیم‌پیچ تنه» is the body coil).

## WISH

1. Definition of delivery time: add «ساخت، حمل و ترخیص گمرک هم در آن است». This keeps the one useful idea of the old customs lesson; its variance rule is rightly gone, since only the mean counts here.
2. Lithium batteries and boards sensitive to static charge or shock were in the old transport list and are lost. One sentence in `k-moving`: «باتری لیتیومی هم در هواپیما کالای خطرناک است.»
3. Opening of h: old computers and operating systems end support too; one word in the list of t.
4. Lesson g: T is travel only. If the part is not in the shared store, 144 h come on top; the self-test says so, the text should.

## Answers to the special questions

1. **Answer:** 1077 h at 44 units confirmed; full optimum 1078 h with a second fan. هادی 609, gradient module 107 (see M4). No stock 1301. Travel 33 h. Number of machines: at 45 units the same purchase up to 128 machines (mean loss grows, choice does not). Shared use: 6.4 + 2 h against 1.6 h confirmed. Half or double delivery times: same purchase.
2. **Model:** right for several failures during one delivery and for repairable parts (173, 11, 19 % confirmed). A saturated workshop is stated as a limit. Dependent failures: M9.
3. **Formulas** for last order, shelf failure and first visit are right; conditions missing in W6, M8, wish 4.
4. **Repair or replace:** equal periods yes; same quantity not said, M11.
5. **End of life:** M1, M7. 6. **Air:** W3, M2.
7. **Agreement:** 134, 156, 102.5 h, 99/25/7, 11 MJ, 3143 kg and 614 N agree with their owners. Disagreements: chapter 26 (its 23 with 4.5 m), chapter 75 (W1), chapter 65 (says «خدمه صلاحیت‌دار سازنده»; same sense), chapters 25 and 76 (W4). Chapter 71 hands over the two questions that chapter 72 answers. Chapter 76 uses no term of this chapter in another sense.
8. **Dropped:** rightly gone: percentages without source, square-root law, Gaussian last order, ramp-down steps, scrap value. Lost and needed: PCB, batteries, stored charge (M1), wish 1 and 2.

## Sources

Opened and agreeing: 49 CFR 173.320, Hong Kong DGAC 3/2025 (except W5), MHRA v5 6.7, WEEE Articles 2 and 13 (consolidated 2024), COM(2026) 1163 (15 Dec 2026, proposal), EU 2017/745 Articles 2 and 23, NIST page and full text, Red Pitaya letter, IEC 63077 catalogue page, Iranian rules on electronic waste of 1389, Iranian 1394 and 1397 regulations. Gach 2019 and the RAND page were read through a fetching tool, not in full by me.

## Not checked

Current IATA and ICAO texts (sold; only 2008 and 2005 material seen); the live eCFR page; the text of IEC 63077; any Iranian rule newer than 1397 (devices) or 1389 (electronic waste): a search found none, which proves little; the site cited for the 1394 text did not open, I used a university copy; whether the EU label act was adopted in the last weeks. The beryllium oxide source is an old notice; that a given MRI amplifier contains it must be asked of its maker. I saw the pages only as overview sheets, not one by one; ch 56, 60, 62 were searched for terms and formulas, not reread.
