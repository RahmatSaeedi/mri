# Chapter 58, student review

Read once, in order, from `_render/accept-ch58/p-p08` to `p-p40` (images of 2026-12-24, 15:23). Page numbers are **image numbers**; printed page = image minus 1.
Guesses, self-tests and exercises were answered before I opened the answer pages (p36, p37). An AI in the student's role: this finds gaps, it does not prove that people learn.
Persian quotations were typed from the images; small spelling differences from the source are possible.

**Counts:** WRONG 1, MISLEADING 5, UNCLEAR 9, WISH 5.

## Findings

**W1 (WRONG, small)** p17. Now: «رانش می‌تواند ۰٫۵۴ ppm در هر ثانیه باشد. جابه‌جا کردن پراب ۲ دقیقه طول می‌کشد و در این مدت میدان همه‌جا ۶۴ ppm کم شده است.» Problem: 0.54 × 120 = 64.8, so 65. Everything after it (−158, −128, −94, the answer 32) uses 64. How I know: pencil. Simplest correction, because nothing else then changes: «رانش می‌تواند حدود ۰٫۵۳ ppm در هر ثانیه باشد» (0.533 × 120 = 64). If 0.54 is the settled value of Ch 27, write «حدود ۶۴ ppm» and give the unrounded rate in the data section.

**M1 (MISLEADING, against the chapter's own lesson)** p32, table 58.15, row «شرط», the sample sheet of the magnet. Now: «تقویت‌کننده روشن؛ الف، ب، الف». Problem: no waiting time, no temperatures, no interval. This is the vague sentence that p23–24 warns about: Niloofar would read after one minute and Zohre after five hours. The amplifier-on test then hides the 413 ppm fault. This row is what a reader will copy. Corrected: «تقویت‌کننده با توان ثابت، سپس ۴٫۲ ساعت انتظار؛ دمای دو سر آهنربا ثبت شود؛ ترتیب الف، ب، الف، هر ۲ دقیقه». (The coordinator should check whether 4.2 hours is also the right wait for the temperature **difference** of the two ends; p18 says «پس از یک ساعت کار».)

**M2 (MISLEADING, safety)** p29, table 58.11, row «آماده‌سازی», and p26. Now: «نصب و جدا کردن مقاومت فقط با تقویت‌کننده خاموش، تخلیه‌شده و قفل‌شده». Problem: the voltmeter and its leads are not named. A reader can think that the resistor needs a dead circuit but the meter may be clipped on during the scan. The resistor is in the coil's current path, and nothing says that its ends can be at the amplifier's output voltage with respect to earth although only 141 mV stands across it. How I know: «141 میلی‌ولت» is the only voltage on the page, and it sounds harmless. Corrected: «نصب و جدا کردن مقاومت **و سیم‌های ولت‌متر** فقط با تقویت‌کننده خاموش، تخلیه‌شده و قفل‌شده». And below the table: «۱۴۱ میلی‌ولت فقط ولتاژ میان دو سر مقاومت است. خود مقاومت در مسیر خروجی تقویت‌کننده است و ممکن است نسبت به زمین ولتاژ خطرناکی داشته باشد؛ ولت‌متر باید برای چنین اتصالی مجاز باشد.» (Expert to confirm the wording for this amplifier.)

**M3 (MISLEADING, safety)** p33–34, example 58.2. Now: «اتصالی ضعیف … در یک پالس از هر ۴۰۰ پالس جرقه می‌زند», then a calculation of how long to let it run. Problem: it reads as "keep pulsing at full level until you have seen the spark". Nothing says how it is watched or that the test ends at the first spark. Add to «تفسیر»: «این حساب روی کاغذ است. در دستگاه واقعی، جرقه با ثبت خروجی دیده می‌شود، نه با نگاه کردن از نزدیک؛ با نخستین جرقه آزمون متوقف و دستگاه خاموش می‌شود.»

**M4 (MISLEADING)** p14–16. Two different ways to set a limit are never joined. Lesson 58.2 says the limit comes from the image; lesson 58.4 places it between two groups. The lesson even begins from «گرادیان حدی یک‌درصدی گرفت», and then 1 % appears with three meanings: the share in the budget, the effect of one turn (1/96), and the chosen limit on the resistance. I believed for a page that the 1 % resistance limit was the budget's 1 %. It is not: a shorted turn is rejected because it is a **fault**, even if the distance would survive it. Add before «دو گروه»: «این حد با حد بودجه فرق دارد. حد بودجه می‌پرسد تصویر چقدر خطا را تحمل می‌کند. اینجا می‌پرسیم سیم‌پیچ سالم است یا معیوب؛ پس جای حد را فاصله میان دو گروه تعیین می‌کند. برابر بودن هر دو عدد با ۱ درصد تصادفی است.»

**M5 (MISLEADING)** p29, the bold answer, and p34. Now: «حد تنگ‌تر و تکرار بیشتر هیچ کمکی نمی‌کنند.» Problem: true for the old test only. Lesson 58.4 has just shown that a tighter limit does trade one wrong decision for the other, and lesson 58.7 that more lines do find a rare fault. As a sentence to remember it contradicts both. Corrected: «در آزمون قدیم، حد تنگ‌تر و تکرار بیشتر هیچ کمکی نمی‌کردند، چون قطعه سالم و معیوب یک عدد نشان می‌دادند.»

**U1 (UNCLEAR, the story)** p27–28: how the other suspects are excluded.
- The **transmitter** is never excluded. p27 begins «فاصله کوتاه می‌تواند از آهنربا، گرادیان یا ساعت کنسول باشد»; the fourth part of table 58.1 disappears without a word.
- The **late line** of lesson 58.7 is not mentioned either.
- The **clock** needs no extra scan: p10 gives 0.008 mm for 50 ppm. A 3.4 % error would be 34 000 ppm, 680 times as much.
- For the rotated phantom no number is given, only «درست می‌ماند».

Insert before «جهت گرادیان خواندن را وارونه می‌کنیم»: «خطای فرستنده زاویه پالس و روشنایی تصویر را عوض می‌کند، نه بسامد را؛ پس فاصله را کوتاه نمی‌کند. یک سطر دیر هم نوار یا شبح می‌سازد، نه فاصله کوتاه.» And at the rotation, the other axis's distance from the program.

**U2** p9, figure 58.2 (with table 58.1 on p8). The last box of the map says «پاسخ: آزمون گرادیان». The answer to the bold question stands one page after the question, before any lesson. Change the label to «پاسخ: کدام آزمون و چرا؟».

**U3** p29, equation 58.11. «مقاومت بیرونی و ولت‌متر روی هم ۰٫۲ درصد عدم قطعیت دارند» comes from nowhere, and I did not find it in the data section on p38 either, although it decides the 0.6 %. The same holds for «نوفه هر خواندن ۲۰ ppm» (p18) and «۰٫۵ درصد پراکندگی» (p20). Say «فرض» in the sentence and list the three on p38; for the 0.2 % one line of budget would be best, since the reader learned this in chapter 57.

**U4** p29, table 58.11. The quantity is «**تغییر** نسبی جریان», but the limit is «هر دو خواندن، **انحراف** حداکثر ۰٫۶ درصد». Change since the first minute, or deviation from the command? For the faulty part −3.2 or −3.4. The table's −3.4 and 136 mV fit the second. Corrected quantity: «انحراف نسبی جریان محور لوله از فرمان، در فرمان ۱۰ میلی‌تسلا بر متر، ۱۴٫۱ آمپر».

**U5** p12, third row of the budget. The first place where I could only believe. Three numbers (3 mm, 0.20 mm, 400 coils) follow each other, but not how the share 0.5 is made from them. I found by trial: 0.5 is 2.5 standard deviations, and 2 × 80 mm × 0.3 % = 0.48 mm. Add: «سهم ۰٫۵ میلی‌متر، ۲٫۵ برابر این انحراف معیار است. هر لوله در ۸۰ میلی‌متری مرکز است؛ ۰٫۳ درصد خطا هر کدام را ۰٫۲۴ میلی‌متر و فاصله را حدود ۰٫۵ میلی‌متر عوض می‌کند.»

**U6** p10 and p12. The main field, 50 mT, is not printed before p33 (example 58.1). «15 µT، یعنی ۳۰۰ ppm» can only be had backwards from «۵ میکروتسلا، یعنی ۱۰۰ ppm». Add at the first ppm on p10: «میدان این آهنربا ۵۰ میلی‌تسلا است؛ پس ۵ میکروتسلا یعنی ۱۰۰ ppm.»

**U7** p23 and p38. The lesson uses 4470 s. The data section says that the built magnet can have 2500 to 4200 s, a range that does not contain 4470. I thought one of them was a misprint. Say on p38 why the two differ, for example «۴۴۷۰ ثانیه مقدار مدل ساده ?@sec-ch26 است؛ …» (the coordinator knows the reason).

**U8** p26 and p34. Table 58.8 uses 25 degrees and 1400 ppm/K without a reason; just above, the data sheet says up to 1500. Example 58.3 then uses 30.5 degrees as the final value, printed there for the first time, and 0.0101 without a word (it is 1/0.99 − 1). Add on p26: «در این توالی گرماگیر پس از چهار اسکن ۲۵ درجه و در پایان ۳۰٫۵ درجه گرم می‌شود (بخش 58.18).» And on p34: «برای ۱ درصد جریان کمتر، مقاومت باید 1/0.99 − 1 = 0.0101 بیشتر شود».

**U9** p21. Now: «در چهار اسکن داستان ما ۱۲۸۰ خط در هر اسکن خوانده می‌شود، پس آزمون از یک روز کار دستگاه بسیار کوتاه‌تر است.» I read 1280 lines in four scans, and the conclusion does not follow from the number. Corrected: «هر اسکن داستان ما ۱۲۸۰ خط دارد. پس ۳۰۰۰ سطر کمتر از سه اسکن طول می‌کشد.»

**S1 (WISH)** p30–31, three tables with 14 rows. A list to look things up in. Shorten to the two or three rows with a surprise (Q measured only with a phantom; one clock for both generator and measurement; heating test shorter than the time constant) or move it behind the exercises.

**S2 (WISH)** p35, exercises. None asks for a complete new test, although this is the promise of the chapter. Add one: «برای پیش‌تقویت‌کننده گیرنده برگه‌ای مانند جدول 58.15 بنویسید: خواسته، کمیت، شرط، ابزار، حد، عدد قطعه سالم و عدد قطعه معیوب.»

**S3 (WISH)** p15, figure 58.5. The two dashed lines are 0.75 % (right) and 1 % (left), but neither the caption nor the picture says so. Add «حد: ۰٫۷۵ درصد (راست) و ۱ درصد (چپ)». Also say that the left picture cannot be above zero because it shows the **lowest** of four groups; I wondered why the healthy group is not centred at zero.

**S4 (WISH)** p22, equation 58.8. 245 and 19 degrees need γ/2π = 42.58 MHz/T, which is not printed there. One line with the numbers would do.

**S5 (WISH)** p15, table 58.5. Five columns with four percentages, two of "false rejection" and two of "false acceptance". I needed the 1.00 row three times. Two small tables, or only the rows 0.75 and 1.00, carry the same idea.

## The special questions

**1. The opening.** On p08 I suspected the gradient that gets weaker while warming: the table says «در دقیقه اول» and «از خروجی پایش تقویت‌کننده», and the distance shrinks with time. On p09 the map told me (U2). I *knew* it, with a reason, on p27.

Is there a fair clue in the scene? For "something that warms", yes. For excluding the others, only in part:
- **Magnet: no.** Figure 58.1 shows both tubes moving inwards by the same amount, and I first took this as proof for the gradient. It is not: one end of the magnet warmer than the other gives the same picture. With the chapter's own numbers 5.1 mm is 51 µT, 1020 ppm, about 3.2 degrees between the ends (319 ppm per degree). p14 even names such a cause. The reversal of the gradient on p27 settles it honestly, and this is the best page of the chapter.
- **Console:** possible after p10 (0.008 mm), but the text never uses it.
- **Transmitter:** no sentence anywhere (U1).

The opening question carries me to the last main lesson (58.10). The magnet, transmitter and timing lessons feel like detours until p24, where «گرم، در سطح کار، به تعداد کافی» gathers them; that sentence could stand earlier.

**2. By hand.**

| Limit | My calculation | Result | Not printed where I needed it |
|---|---|---|---|
| Magnet | 1.5 mm × 10 µT/mm = 15 µT; /50 mT | 300 ppm, agrees | 50 mT (p33 only) |
| Magnet, acceptance | 20√1.5 = 24.5; 300 − 49 | 251 ppm, agrees | origin of 20 ppm |
| Gradient | 1.6/160 | 1 %, agrees | – |
| Gradient, acceptance | 1 − 2 × 0.2 | 0.6 %, agrees | origin of 0.2 % |
| Shape | 0.5/160 | 0.31 %, agrees | how 0.20 mm becomes 0.5 mm |
| Transmitter | 5 − 2 × 0.71 | 3.6 %, agrees | why 5 of the 6.4 % |
| Console | – | 1.59 µs, only a reference | everything: it is Ch 38's |

The last two do not come from the 4 mm, but from inversion and from timing. That is right, but the opening table puts all four side by side. One sentence on p10 («دو حد دیگر جدول 58.1 از دو خواسته دیگر می‌آیند») would prevent the search. Also agreed: 159.7, 154.6 and 3.4 %; 159.1 for the good part; 141 and 136 mV; 8 % and 26 % (own short simulation: 8.3 and 26.3); 364 s; 4.2 hours; 0.905; 0.2 % after Bayes.

**3. A test of my own.** Receive preamplifier. *Demand:* signal-to-noise at most 5 % lower. *Quantity:* output noise divided by gain, with 50 ohm at the input. *Condition:* warm after four scans, at the gain used in the image. *Instrument:* a separate analyzer, not the console's own receiver. *Limit:* 5 % minus twice the uncertainty. *Faulty part:* same gain, more noise.
I got stuck at two places: the **uncertainty** (I could not estimate it, because the chapter always gives it ready, U3) and the **number of the faulty part** (in the chapter the program supplies it; how does one get it for a part nobody has simulated? A data-sheet worst case, or a deliberate fault?). One sentence about this second point would help more than the tables of 58.11. Condition and instrument came easily; there the chapter succeeds.

**4. The two distributions, from memory.** "Healthy coils scatter, faulty ones too. If the two hills overlap, moving the limit only exchanges good parts thrown away for bad ones accepted. A quantity that separates the hills reduces both." Correct. What I got wrong:
- I thought the faulty group is wide because measurement is poor; it is wide because a turn counts 0.03 to 3 % depending on its place.
- I first took the limit for the budget's 1 % (M4).
- I read «پذیرش نادرست ۳٫۸» as "3.8 % of the accepted coils are faulty". It is 3.8 % of the faulty ones; of the accepted ones it is 0.2 % (p16). The two numbers stand on one page. One warning there is worthwhile: «۳٫۸ درصد، سهم پذیرفته‌شده‌ها از میان معیوب‌هاست؛ ۰٫۲ درصد، سهم معیوب‌ها از میان پذیرفته‌شده‌ها.»

**5. "Tighter limits or repeats do not help".** Convinced, by two things: table 58.10 with 10.00 in both cells of the monitor, and the equation on p25 (the loop holds the voltage, not the current). «هر چه حلقه بهتر کار کند، این ابزار با اطمینان بیشتری خطا را پنهان می‌کند» made it click. The four cells also convinced me that both changes are needed. Only the general form of the sentence is too strong (M5).

**6. Measured or calculated?** Clear at the start (p08), in the captions of the first tables and on p39. Two weak places. p23: «نیلوفر سه بار، هر یک دقیقه، دماسنج آهنربا را می‌خواند» sounds like a real magnet, although the machine is not built; add «در دستگاه شبیه‌سازی‌شده». p29: directly after the solved story comes a real study (0.2 % steps); «در دستگاه‌های واقعی» makes the change clear, so this is only just enough. The real sources (Hubble, two data sheets) are recognisable by their citations.

**7. Safety.** M2 (voltmeter leads and the voltage to earth) and M3 (letting a spark repeat). The boxes on p10 and p20 are good and clear; 530 V «با توان کمتر از یک وات هم سوزاننده است» is the sentence I will remember. The rotation of the phantom on p28 has its condition in the same sentence, as it should.

**8. Stopping.** At table 58.13 (p31), after the answer on p29. Before that I was slow on p12 (row three) and p15 (table 58.5), but the question carried me. I would miss **58.11** least. I would not give up 58.12, because of the 270 ppm between the two limits.

## Lessons

| Lesson | The idea as I understood it | New use? |
|---|---|---|
| 58.2 | First ask how much each error moves the wanted quantity; what cancels needs no tight limit. | Yes, exercise 58.1 |
| 58.3 | Worst-case sum guarantees, the root of squares only makes probable, and only for independent errors. | Yes, exercise 58.2 |
| 58.4 | A limit cannot separate what the quantity does not separate. | Yes, exercise 58.3 |
| 58.5 | A, B, A removes a steady drift; test at working temperature. | Yes, exercise 58.4 |
| 58.6 | A small signal says nothing about full level. | Yes, exercise 58.5 |
| 58.7 | Rare faults need about 3/p events, and the maximum, not the mean. | Yes |
| 58.8 | Slow is not settled; the wait needs the time constant. | Yes, exercise 58.6 |
| 58.9 | An instrument inside the part repeats the part's error. | Yes, exercise 58.7 |
| 58.10 | Only warm **and** outside shows the fault. | Yes, exercise 58.8 predicted correctly for both changes together |
| 58.11 | A list. | No, only look up |
| 58.12 | A sheet states both expected numbers and what happens in between. | Partly, see question 3 |

Self-tests: all answered in the sense of p36. Not foreseen: 58.11 no. 3, a safe artificial fault for eddy currents.

## The changes that help most, in order

1. Waiting time and temperatures in the sample sheet (M1).
2. Voltmeter leads and voltage to earth (M2); the spark (M3).
3. Exclude transmitter, late line and clock in one paragraph (U1).
4. Say that the limit of 58.4 is of another kind than the budget's (M4).
5. "In the old test" in the bold answer (M5).
6. Remove the answer from the map on p09 (U2).
7. Where the 0.2 %, 0.5 % and 20 ppm come from (U3); deviation, not change (U4).
8. 50 mT at the first ppm (U6); how 0.20 mm becomes 0.5 mm (U5).
9. An exercise "write a whole sheet", with one sentence on how to get the number of a faulty part (S2).
10. Shorten 58.11 (S1).

## Not checked

Sources and citations (Hubble, data sheets, ILAC, Gunter), agreement with other chapters (Ch 20, 26, 27, 29, 31, 33, 38 are only references here), the companion programs, the percentages of table 58.5 and the coil simulation. M2 is a reader's worry, not an electrical assessment. The language only where it stopped me.
