# Chapter 74, student review

Counts: WRONG 2, MISLEADING 4, UNCLEAR 7, WISH 3. Pages are image numbers (printed page = image minus 1).

Limit of this reading: my task message already said that the answer drops the series with the highest contrast-to-noise.
My first choice is therefore not an honest blind guess, and I mark below what the pages alone would have given.

## Findings

**S1 (WRONG)** p21 table 74.7 and text, repeated on p23 (self-test 1) and p28 (table 74.10). Now: shares «0.17، 0.28، 0.42، 0.83» and
«وکسل میانی 0.56 پر می‌شود». Problem: a sphere of 8 mm centred on the border of two slices reaches 4 mm into a 5 mm slice, so no voxel
can be filled more than 4/5 = 0.80; for 4 mm the most is 2/5 = 0.40. The printed 0.83 and 0.42 are impossible.
How I know: integrating the sphere over a 1 × 1 × 5 mm voxel (sphere centred on the pixel) gives 0.18, 0.29, 0.39, 0.80 on the border,
and 0.58 for 3 mm in mid-slice. The bends in the FLAIR line of figure 74.6 between 1.5 and 2.5 mm look like the same cause, a coarse
grid (my guess; I did not open the program). Corrected, with 96 %:

| قطر لکه (mm) | سهم لکه در پرترین وکسل | اختلاف سیگنال با زمینه (%) |
|---|---|---|
| 2 | 0.18 | 17 |
| 3 | 0.29 | 28 |
| 4 | 0.39 | 38 |
| 8 | 0.80 | 76 |

Text: «وکسل میانی 0.58 پر می‌شود … هر برش فقط 0.29 می‌گیرد.» Self-test p23: «از ۵۸ درصد مقدار کامل به ۲۹ درصد». Table 74.10: «سهم ۰٫۲۹».
Recompute with a fine grid: the last column, figure 74.6, «قطر 1.2 میلی‌متر» (p22) and «۲۳ برابر» (p23; the exact shares give me about 20).

**S2 (WRONG, small)** p14-15. Now: «نسبت سهم آب و T1: 1.12» and «1.12 × 1.87 × 0.47 = 0.99». The printed product is 0.984, that is 0.98.
The first factor is 1.13: p15 prints 0.486 and 0.231, and 0.486/0.231/1.868 = 1.126. Table 74.16 with T_R = 4 s also gives 1.126.
Corrected: «نسبت سهم آب و T1: 1.13» and «1.13 × 1.87 × 0.47 = 0.99».

**S3 (MISLEADING, most important for the story)** p13 table 74.3 against p29 table 74.11. By the rule of p10, table 74.3 lets me drop
FLAIR as well: W and P differ in the map (1.71 and 3.41) and in the diffusion picture (1.54 and 0.47). I concluded on p13 «T2 or FLAIR».
P29 then says that without FLAIR the pair W, P is lost with margin 0.16. The reason, that fluid may fill 15 to 80 % of the voxel in P,
is printed only in the caption of table 74.16 on p38. Paste after table 74.3:
«در این جدول، نقشه دیفیوژن هم W را از P جدا می‌کند. ولی این فقط یک نمونه از P است. مایع می‌تواند از ۱۵ تا ۸۰ درصد وکسل را بگیرد، و با سهم
کمتر، ضریب دیفیوژن P به W می‌رسد. به همین دلیل در بخش 74.10 به جای یک نمونه، همه بازه را می‌سنجیم.»
On p30, FLAIR bullet, add: «چون نقشه، وقتی مایع فقط بخشی از وکسل را گرفته باشد، عددی مانند W نشان می‌دهد.»

**S4 (MISLEADING)** p19 figure 74.5 gives the answer away. Its third row says «بی سری T2: ۳۱۶ ثانیه», ten pages before «سری‌ای که حذف شد»,
in a lesson about time. Paste in the figure: «بی یک سری ۵۶ ثانیه‌ای: ۳۱۶ ثانیه», with an unnamed gap (T2 and diffusion both last 56 s, so
the reader still has to choose). Table 74.6 on p20 can then be the real clue.

**S5 (MISLEADING)** p8 figure 74.1. The text calls T2 «از همه بهتر», 76 times the noise. In the print the spot stands out most in FLAIR; in T2
it is light grey beside white fluid. I believed the number, not my eyes. Paste after «و در سه سری دیگر کمتر»:
«چشم شاید FLAIR را بهتر بداند، چون مایع روشن کنار لکه نیست. این عدد فقط لکه را با ماده سفید می‌سنجد.»

**S6 (MISLEADING)** p30 «لکه صفحه اول». «پس خون هم نیست»، «پس حفره مایع نیست» reads as a recipe for one's own scan. The limit «این مدل» stands
only in the first step. Paste after «آب میان سلول‌ها می‌ماند»: «این حذف کردن فقط به این دلیل کار می‌کند که می‌دانیم علت یکی از همین چهار تاست.
در بیمار چنین فهرست بسته‌ای وجود ندارد و همین سه تصویر علت را ثابت نمی‌کنند.»

**S7 (UNCLEAR)** p29, margin 1.24. The table names neither the pair, nor the picture, nor which of the two limits decides. I could find it
only with p38-39 (see question 3). Paste under table 74.11: «کمترین حاشیه، 1.24، از جفت H و F در تصویر دیفیوژن می‌آید. در بدترین حالت،
ایسکمی D = 0.55 و T1 = 1100 دارد و سیگنال سالم 12.4 درصد کمتر از آن است: 12.4 تقسیم بر حد ۱۰ درصد.» (The writer should confirm the pair with the program.)

**S8 (UNCLEAR)** p24 and p31, D of 0.62. I tested it: 0.08/0.70 = 11 %, above the 10 % limit, so I expected H and F to stay separate. Only the
noise of the map can make them fail, and that noise is never printed. Paste: «در نقشه، اختلاف ۱۱ درصد است و از حد ۱۰ درصد می‌گذرد، ولی به ۵ برابر
نوفه نقشه نمی‌رسد. در تصویر دیفیوژن اختلاف فقط ۶ درصد است.» and print the standard deviation of the map.

**S9 (UNCLEAR)** p10 table 74.1, row B says only «T2* کوتاه می‌شود». On p12 the blood is dark in the diffusion map too, and the reason comes on p17.
For five pages I thought the picture was wrong. Paste in the row: «T2* کوتاه می‌شود؛ دیفیوژن هم کم است (بخش 74.5)».

**S10 (UNCLEAR)** p24-26. «ویژگی» is specificity here, but tissue property on p13, p20 and p29. «حساسیت» and «ویژگی» are used without a definition.
Paste at first use: «حساسیت، سهم بیمارانی است که آزمون مثبت نشان می‌دهد، و ویژگی (specificity)، سهم افراد سالمی که آزمون منفی نشان می‌دهد.
این «ویژگی» با ویژگی‌های بافت فرق دارد.»

**S11 (UNCLEAR)** p31 «ولی آن ۵۰ ثانیه برای همین پرسش چیزی نمی‌خرید». No 50 s has appeared. It is 56 × 0.89.
Paste: «ولی ۵۰ ثانیه از آن به تصویر وزن T2 می‌رسید، که برای این پرسش جفت تازه‌ای جدا نمی‌کند.»

**S12 (UNCLEAR)** p11. The guess box is answered in the first line below it. Move «در هر سه تقریباً به یک اندازه» after figure 74.3.
The figure stands alone on p12, so I had read its result before I could cover its columns.

**S13 (UNCLEAR)** p22 figure 74.6. The label «FLAIR، پیکسل ۱ میلی‌متر» lies on the 1 % grid line, far from its blue curve; I first took the grid line for FLAIR.
Put it beside the solid curve.

**S14 (WISH)** p8. The stretched front of the head is hard to see and the caption does not say that the front is at the top.
Paste: «جلوی سر، بالای تصویر، در آن کشیده شده است.»

**S15 (WISH)** p31. Nothing speaks to a patient. Paste after «اجازه کنار گذاشتن پروتکل کامل بیمارستان نیست»:
«بیمار هم نباید با تکیه بر این حساب از سری‌ای بگذرد. اگر ماندن در دستگاه سخت است، باید به کارشناس بگوید.»

**S16 (WISH)** p31 table 74.12 tests only noise and D of ischemia. The need for FLAIR rests on the range of P, which is not tested. Add one row for it.

## The special questions

1. **Opening.** Written down after p8: T2, but the task message had told me. From the page alone I would have dropped T2*: longest, spot faint.
   P13 (table 74.3) moved me to «T2 or FLAIR». P19 named T2 in a figure: given away. P20 (table 74.6, fourth series adds 0) made me sure,
   and that was a real clue. P29 only confirmed it, except for FLAIR (S3).
2. **From memory.** «T2 shows best that there is a spot. Kaveh asks which cause. In T2, watery tissue and a fluid space look alike, and so do
   ischemia and blood. Each pair that T2 separates is also separated by another series.» Table 74.3 made this possible, figure 74.3 made it easy to believe.
3. **By hand.**
   - 56 + 126 + 134 + 56 = 372. Correct. 372 − 56 = 316. Correct; also 238 and 246.
   - B against F in T2*: e^(−20/10)/e^(−20/48) = 0.135/0.659 = 0.21. Correct.
   - 1.24: healthy 0.70 × (1 − e^(−4/0.84)) × e^(−0.70), ischemia at the edge 0.70 × (1 − e^(−4/1.1)) × e^(−0.55), T2 = 70 in both.
     Ratio 0.876, difference 12.4 %, margin 1.24. It agrees, but I had to guess the pair, and T_R = 4 s stands only on p39.
   - **Missing number:** the noise of the diffusion picture and map (or the readout time of that series). Without it I cannot check the
     5-sigma half of any margin, nor the rows «35» and «0.62» of table 74.12.
4. **Pictures after one reading.** FLAIR: long echo with free fluid made dark. Diffusion picture: bright for slow water or long T2.
   Map (ADC): only the diffusion coefficient, dark means slow. «Bright does not prove»: clear from W in 74.4. Confusing: blood dark in the map (S9);
   three names, «نقشه دیفیوژن», «نقشه D», «ADC map», the last explained only on p15; why FLAIR is needed when the map exists (S3).
5. **Print against text.** Yes for figure 74.3 (all three bright; row 2 apart in the map; row 3 dark in T2*; ischemia almost invisible in T2*)
   and for figure 74.9. Not for «T2 is best» (S5), and hardly for the stretched head (S14).
6. **Safety.** Inviting: p30 «تاریک نیست، پس خون هم نیست» and «لکه در هر دو روشن است، پس دیفیوژن آن زیاد است»; p19 «۵۶ ثانیه آن را می‌توان … به خود بیمار داد».
   Preventing: p9 «با آن‌ها درباره تصویر خود یا کس دیگری داوری نکنید»; p13 «روشن یعنی بیمار نیست»; p25 «تصویر سالم بیماری را رد نمی‌کند»;
   p31 «نتیجه آن اجازه کنار گذاشتن پروتکل کامل بیمارستان نیست»; p35 and p40. Reading one's own scan is well prevented except on p30. Leaving out a series is
   forbidden to the hospital, not to the patient (S15).
7. **Assumed values.** The limits 5 and 10 % (p11) and the sizes (p10) are declared where they appear. The ranges appear on p20 as Maryam's
   calculation, and that they are teaching assumptions is said only on p38. After p31 the removal of T2 seems firm; the need for FLAIR seems to hang on the range of P.
8. **Where I would stop.** P21-22: d′, false spots and a logarithmic figure, while the opening question waits. Next p28. I would miss least
   74.11 (other organs), then the iron-oxide part on p18. I would miss 74.4 and 74.8 most.

## The rest of the student task

- **Does the opening carry?** Yes to p20, then it sleeps from p21 to p28. One sentence at the start of 74.7, 74.8 and 74.9 saying what it adds to Nilufar's choice would help.
- **First place where I could only believe:** p14, the factor 1.12. Then table 74.6: counts from ranges I had not seen.
- **Figures before words:** good in 74.1; in 74.3 the words come first (S12).
- **Numbers hide the idea:** p16 (three studies in a row) and p31 (four studies after the answer).
- **Too short:** margin (p29), sensitivity and specificity (p24). **Too dense:** p16, p22, p28.
- **Self-tests:** my answers agreed with the printed ones in 74.2 to 74.11. Exercises 1 to 7 agreed, apart from the condition in 3b that the doctor may rank W, P higher.
  Both «گام شما» agreed (14 %, 0.26). Exercise 8 is open; I did not write a design.

**Ten changes that help most, in order:** S1, S3, S4, S7, S6, S5, S9, S8, S10, S12.

## Not checked

The claims of the cited studies; the reference page p42 (not opened); the program and the source text; the numbers 76, 46 and 16 for contrast to noise;
table 74.9 except the ratio of field strengths; the last column of table 74.7 beyond a rough comparison. P8 to p10 were looked at again after the
print was refreshed at 16:18 and had not changed. For S1 and S7 I used a short calculation of my own.
