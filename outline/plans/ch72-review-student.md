# Chapter 72, student review

Read from the print `_render/accept-ch72/` (p07 to p41, once, in order). "p26" is the image number; the printed page is one less.
The folder was written again while I was at p31; all file sizes were the same as before, so I went on.
All self-tests, "your step" parts, the studio and the exercises were answered before the page with the answers was opened.

**Counts: WRONG 2, MISLEADING 6, UNCLEAR 9, WISH 6.** No printed result that I recalculated was wrong.

## Findings

### WRONG

**W1 (WRONG)** p15, section 72.5. Now: «برای d = 0.25 این احتمال ۳۷ درصد است. پس قطعه‌ای که هر چهار سال یک بار خراب می‌شود هم اغلب چنین دفتری می‌سازد.»
Problem: «اغلب» means more often than not; 37 % is less than half. How I know: e^−1 = 0.37, printed in the sentence before.
Corrected: «برای $d = 0.25$ این احتمال ۳۷ درصد است. پس قطعه‌ای که به طور میانگین هر چهار سال یک بار خراب می‌شود هم در بیش از یک‌سوم موردها چنین دفتری می‌سازد.»

**W2 (WRONG)** p20, main idea of 72.7. Now: «خرید به اندازه میانگین تقاضا اغلب کافی نیست».
Problem: the chapter itself says on p19 that three boards for a mean of 3 are enough with 65 %; with the uncertain rate it is 56 % (Figure 72.8). So it is enough more often than not; the risk is only too large.
Corrected: «خرید به اندازه میانگین تقاضا با احتمالی حدود یک‌سوم یا بیشتر کم می‌آید، و نرخی که از چند خرابی به دست آمده است تعداد لازم را بیشتر می‌کند.»

### MISLEADING

**M1 (MISLEADING)** p16, «آیا این عدم قطعیت تصمیم را تغییر می‌دهد؟». The board at its **lowest** rate (5 h per unit) is compared with the gradient module at its **counted** rate (2.7), then «پس برد جلوتر از ماژول گرادیان می‌ماند».
Problem: the gradient module also has only three failures. At the upper end of its own interval (about 2.2 per year) it gives about 7.8 h per unit, more than 5. Also at 5 the board falls below the coil (6.5) and the RF module (7.1), which the reader has just learned to compare. The conclusion is only shown for one end.
Corrected: «برای برد حتی در سر پایین، $41/8 = 5$ ساعت با هر واحد پول می‌ماند؛ ماژول گرادیان با نرخ شمرده‌شده ۲٫۷ ساعت می‌دهد. ولی نرخ ماژول گرادیان هم فقط از سه خرابی آمده است. پس یک مقایسه کافی نیست: باید همه نرخ‌ها را با هم در بازه‌های خود تغییر داد و دید خرید همان می‌ماند یا نه. در بخش ۷۲٫۱۱ همین کار را می‌کنیم.»

**M2 (MISLEADING)** p13 against p27. Section 72.4 says of the fan «قطعه ارزان را نزدیک دستگاه بگذارید», with 26 h saved from the shared store against 30 h beside the machine. The answer then puts **one** fan in the shared store and says the second is worth «فقط ۰٫۸ ساعت».
Problem: 0.8 h is only true for a second fan on the same shelf. A fan kept in one centre saves the 4 h trip for that centre: about one fan failure a year, so about 4 h. The reader who followed 72.4 has an unspent unit and a better use for it.
Corrected, p27: «یک واحد باقی‌مانده فن دوم می‌خرد. اگر هر دو فن در انبار مشترک باشند، دومی فقط ۰٫۸ ساعت می‌ارزد. اگر آن را در یکی از مرکزها بگذاریم، راه ۴ ساعته همان مرکز هم حذف می‌شود: نزدیک ۴ ساعت در سال.»

**M3 (MISLEADING)** p20 against p27. «پول این سفارش از ۴۵ واحد انبار جداست. ولی یک برد از همین سفارش برای قفسه امسال کافی است.» The answer nevertheless spends 8 of the 45 units on a board.
Problem: I did not know which was true, and had to do the purchase twice. If the board comes from the last order, 8 units are free. With 9 units left the coil (15) still does not fit, so the other four parts stay; the reader should be told.
Corrected, end of «آنچه از ۱۰۷۷ کم می‌شود»: «اگر سفارش آخر بخش ۷۲٫۷ انجام شود، برد از آنجا می‌آید و خرید از این پول ۳۶ واحد می‌شود. ۹ واحد مانده برای سیم‌پیچ گیرنده کافی نیست؛ چهار قطعه دیگر همان می‌مانند.»

**M4 (MISLEADING)** p26, Figure 72.12: «کنترل‌کننده تخت: ۰ ساعت». Ten pages earlier the text says that a zero rate «معقول نیست» and gives 125 h per year.
Problem: a reader who only looks at the picture unlearns 72.5. Fix: draw a hatched bar of 125 h with the label «۰ با نرخ شمرده‌شده؛ ۱۲۵ با نیم خرابی», and add to the caption: «میله هاشورخورده، کنترل‌کننده تخت با نرخ نیم خرابی است؛ دفتر برای آن صفر خرابی دارد.»

**M5 (MISLEADING, safety)** p25, the tabletop magnet. Now: «باز کردن حلقه‌ها همان خطر بستن آن‌ها را دارد: … این کار با همان قید و همان گروهی انجام می‌شود که آن را بسته بود.»
Problem: the reader of this book is «همان گروهی که آن را بسته بود». The sentence reads as permission to take it apart. The studio answer (p34) says something else and safer: the magnet is **not** opened, it goes whole.
Corrected: «آهنربای دائمی دستگاه رومیزی میدانی دارد که هیچ کس نمی‌تواند خاموش کند. در پایان عمر آن را باز نکنید؛ یکجا و با اعلام محتوا به سازنده یا بازیافت‌کننده‌ای می‌رود که کار با آهنربای قوی را بلد است. باز کردن حلقه‌ها همان خطر بستن آن‌ها را دارد: نیرویی تا حدود ۶۰۰ نیوتن میان حلقه‌ها، ناگهانی (?@sec-ch26). این جمله‌ها دستور باز کردن نیستند.»

**M6 (MISLEADING, safety)** p29, «آرایه کامل، که میدان بیرونی مکعب‌ها در آن تقریباً حذف می‌شود، در همین فاصله بسیار پایین‌تر از حد است.»
Problem: a member of a student group can conclude «پس آرایه کامل را می‌توان با هواپیما فرستاد». The main idea, two pages later, forbids it, but not here.
Corrected, add after it: «این حساب اجازه فرستادن نیست: میدان نزدیک آرایه هنوز بسیار قوی است، و تصمیم و اعلام محتوا با فرستنده آموزش‌دیده و شرکت حمل است.»

### UNCLEAR

**U1 (UNCLEAR)** p13: the first place where I could only believe. «با معادله ۷۲٫۳ کمبود هر چهار مرکز روی هم ۱٫۶ ساعت در سال می‌ماند.» Equation 72.3 gives hours **saved**, not hours **missing**; the link is only in 72.18.
How I got it: missing = H₀ − G₁ = 336.0 − 329.6 = 6.4 h. Add before the list: «کمبود، آن بخش از انتظار است که قطعه‌های انبار حذف نمی‌کنند: با یک برد، $H_0 - G_1 = 336 - 329.6 = 6.4$ ساعت.»

**U2 (UNCLEAR)** p11: G₂ = 3.2 cannot be found with a school calculator without care, because 1 − 0.973 − 0.0267 loses all its digits. The useful form is hidden in 72.18.
Add under Equation 72.3: «وقتی $\mu$ کوچک است، $P(X\ge 1)\approx\mu$ و $P(X\ge 2)\approx\mu^2/2$. برای پمپ: $8760\times 0.0274^2/2 = 3.3$ ساعت.» It also gives the guess on p14 (ten times longer, a hundred times worse) at once.

**U3 (UNCLEAR)** p12: «در شکل ۷۲٫۴ سه منحنی در سمت راست به هم نزدیک می‌شوند.» Read off the figure: between «دست‌کم یک» and «دست‌کم دو» the gap goes from 37 points (at 1) to 15 (at 3), but between «دو» and «سه» it **grows**, from 18 to 22.
Corrected: «در شکل ۷۲٫۴ هر چه به راست برویم، منحنی دوم سهم بزرگ‌تری از منحنی اول می‌شود: در میانگین ۰٫۵ کمتر از یک‌چهارم آن، و در میانگین ۳ بیش از چهارپنجم آن.»

**U4 (UNCLEAR)** p16: «صرفه‌جویی سالانه برد، که ۳۳۰ ساعت حساب شد». Until this page the board had only 336 h (p09, p14). Corrected: «صرفه‌جویی سالانه نخستین برد، که با معادله ۷۲٫۳ برابر ۳۳۰ ساعت است».

**U5 (UNCLEAR)** p17: the 2.5 % with a yearly test appears without a source; from Equation 72.4 it cannot be found. Add: «چون به طور میانگین نیم سال از آخرین آزمون گذشته است: $0.05\times 0.5 = 0.025$ (بخش ۷۲٫۱۸).»

**U6 (UNCLEAR)** p19: 84 % and «۱۰ برد» are far out of the reader's reach, and there is no pointer to 72.18 here. Add: «این حساب در بخش ۷۲٫۱۸ است؛ اینجا فقط شکل را بخوانید.»

**U7 (UNCLEAR)** p20 and p21: in Equation 72.5 the symbols t_r and t_v are defined only on the next page. Put the definition line before the equation. Say also why it is 2 − p: «یک سفر همیشه لازم است و با احتمال $1-p$ یکی دیگر.»

**U8 (UNCLEAR)** p21, Figure 72.9: in the lower path every first trip leads to «قطعه نادرست»; the 30 % that succeed have no arrow. In the upper path the second trip has no box. So the two paths cannot be compared by eye. See "Hardest picture".

**U9 (UNCLEAR)** p33, studio: three points.
1. Condition 1 says that the repeated test is never shortened, but proposal «ح» cuts «کار و آزمون» from 6 to 2 h. Is it forbidden or only useless? The answer table simply gives it 0.3. Change the row to: «کار ماژول کوتاه‌تر می‌شود: کار و آزمون از ۶ به ۲ ساعت؛ آزمون کامل می‌ماند».
2. The three machines are in three cities and the shelf brings the wait to zero. Where is the shelf? In 72.4 the trip cost 4 h. Add: «راه انبار را صفر بگیرید».
3. The board is out of production, but its wait is still 672 h. Add: «تا پایان مهلت سفارش».

### WISH

**V1 (WISH)** p14 gives part of the answer away: «خرید این فصل بر چنین قراردادی تکیه دارد» (so the RF module is bought). Corrected: «زمان تحویل ۱۴۴ ساعت برای این ماژول در جدول ۷۲٫۱ فقط با چنین قراردادی درست است.»
**V2 (WISH)** p10: the cold head story uses 336 h, the same number as the board on p09, for a different thing. I first thought they were connected. Another invented value, for example 300 (0.25 × 300 = 75), removes this.
**V3 (WISH)** p28: say from which rate the table controller replaces the RF module. My calculation: about 0.18 per year. Then «نرخ را از سازنده بپرسید» becomes a question with a decision: the answer of self-test 72.5 (0.16) is just below it.
**V4 (WISH)** p22: a contains «زیان ساعت‌های ازکارافتادگی» in money units, but the chapter never says how hours become money. One sentence is enough: «ارزش یک ساعت کار دستگاه را مرکز تعیین می‌کند.»
**V5 (WISH)** p09, Figure 72.3: the red rectangle covers the foot of the blue one, so the visible blue area is 3.5 × 30, not 4 × 30. Make the fills transparent or draw the blue outline to the axis.
**V6 (WISH)** p32, example 72.2: that the minimum lies where the two terms are equal is stated, not shown. A small table (Q = 12, 24, 48: 15, 12, 15) would show it.

## 1. My answer to the opening question, step by step

| After | My answer | Sentence that changed it |
|---|---|---|
| Opening page | 2 fans, 1 power supply, 1 pump, 1 board, 1 RF module; 45 units; about 1092 h | own idea: failures × delivery time ÷ price |
| 72.2 | the same | none; it confirmed my method |
| 72.3 | the same parts, 1078 h | «پمپ دوم هفتاد بار کمتر از پمپ اول می‌ارزد» |
| 72.4 | the same parts, about 1045 h | «راه انبار تا مرکز هم هر بار ۴ ساعت است» |
| 72.5 | the same; the table controller became a rival | «به هر شمارش نیم خرابی بیفزاییم» |
| 72.6 | the same, if the board is tested; otherwise 31 h less | «از هر یازده بار نیاز، یک بار برد خراب برمی‌داریم» |
| 72.7 | unsure whether the board costs 8 or 0 (M3) | «یک برد از همین سفارش برای قفسه امسال کافی است» |
| 72.8 to 72.10 | the same | none |
| 72.11 (book) | 5 parts, 44 units, 1077 h, about 1040 with the trip | agrees |

**So a reader who multiplies the two columns of Table 72.1 has the right parts on the first page.** The lessons change the hours by 5 % and tell how far to trust the
answer. That is worth saying. Suggested first sentence of 72.11: «شاید همین پنج قطعه را در صفحه نخست نوشته باشید. آنچه درس‌ها افزودند این است که بدانید کدام چهار تا محکم‌اند و چرا پنجمی نیست.»

Given away early? The contents page, headings, map and captions do not. The text does, slowly: p10 (fan and board «هر دو جای خود را روی قفسه دارند»),
p11 (pump, first yes, second no), p14 (RF module). After p14 only the power supply is open. Only p14 needs a change (V1).

## 2. Numbers

Recalculated and right: Table 72.1 products (120, 101, 216, 180, 240, 108, 336; sum 1301); all first-copy savings in Figure 72.12; second pump 3.2 and second fan 0.8; Table 72.2;
1.6, 6.4, 8.4; 1.8, 173, 11 and 19 %; intervals 0.06 to 1.8 and 41 to 1100 h; 125; 0.09, 31, 8, 248; 65, 97, 84 % and 10 boards; 20.4, 15.4; 1.7, 100, 180; 1077, 609, 107, 224, 33;
all of Table 72.6; 944 and 180; 13 m; the three examples; the whole studio; all exercises. Copper 2900 kg is right with the densities of 72.19.
My search over all purchases (up to two of each) gives the same five parts, plus the second fan: 1077.9 h.

Numbers whose origin the reader cannot see where they stand: 330 (U4), 1.6 and 6.4 (U1), 2.5 % (U5), 84 % and 10 (U6), the interval ends in 72.5 (method in ?@sec-ch71),
66 %, 3 % and 19 % in 72.11 (a program with a thousand draws; acceptable, it is said), 23 times the air limit (from ?@sec-ch26).

## 3. My own case: three printers in a school

Invented: toner 12 per year, 48 h, price 1; roller 1 per year, 240 h, price 1; fuser 2 per year, 48 h, price 3. H₀: 576, 240, 96 h. Per unit: 576, 240, 32.
So one toner and one roller first; a second toner still saves about 18 h, more per unit than most parts of the chapter.
What was missing:
1. **How to choose w** when another printer can do the work. The chapter gives 0.2 ready-made. One sentence: «از خود بپرسید اگر این دستگاه بایستد، چند درصد کارش همان روز جای دیگری انجام نمی‌شود.»
2. Toner is used up regularly, not at random. The Poisson sum exaggerates the need for the second one. The filter example (p31) says this, but only there.
3. **When to stop buying.** The chapter always has a fixed budget. With no budget I need the value of one hour (V4).
4. Calendar or working hours: said in one line on p27, but a school closed at night and at weekends needs it at the start.
5. A rate, if I have no logbook at all: ask the maker (p16). Good.

## 4. The studio, done with the printed page only

My answers: 105, 100, 156, 82, 173, sum 616; savings 90, 48, 144, 84, 100.8, 30, 36.5, 2; pairs 102 and 144; purchase الف، ب، پ، چ for 10 units, 318.5 h, 297.5 h left;
runner-up الف، ب، پ، ج for 9 units, 312 h; largest remainder the board, 171 h. **All agree with the model answer, and it accepts the runner-up too. This is the best page of the chapter.**
Ambiguous: see U9. Also: does preventive fan replacement (ت) need any stopped hours of its own? The model takes zero.
A good answer that could lose marks: a group that refuses «ح» because it shortens the test; a group that buys «ت» because ageing fans fail together, as 72.3 itself warns. The marking scheme has no line for a defended different assumption.
Suggested: «پاسخی که فرض دیگری را بنویسد و با آن درست حساب کند، نمره کامل می‌گیرد.»

## 5. The rule of thumb I take away

"Failures per year × delivery time × share of work stopped ÷ price; buy one of each from the top." It would mislead me when:
the last part does not fit the money that is left (p27 says so); parts age together or one event breaks two (p13); the count is 0, 1 or 2 (p16);
the harm of being late is not proportional to the hours, such as the cold head (p10); there are many machines, so that second copies matter (p12);
an emergency patient cannot go elsewhere (p40, only in the last section). The last one deserves a line in 72.11.

## 6. Could anybody think they may switch off, warm up, open or transport a magnet?

For the superconducting magnet: **no.** The box on p08, the bold sentence on p24, the four-sentence certificate on p25 and exercise 72.8 are clear.
For the permanent magnet: **yes, in two places**, M5 (open) and M6 (send by air). On p24, «هلیوم را یا … بازیابی می‌کنند یا از لوله تخلیه گاز بیرون می‌فرستند» has no subject until the next sentence;
begin it with «سرویس مجاز، هلیوم را …».
On p28, «شاید در اتاق کناری باشد» could send somebody to the old machine with a screwdriver; the condition is there, but add «آن را فقط سرویس‌کار مجاز بیرون می‌آورد».

## 7. Hardest picture

**Figure 72.13** (p29): two logarithmic axes, a blue and a red point without names, and the most important place, where the line meets the limit at 13 m, is not marked.
I would mark it «۱۳ متر», and put «۲۳ برابر» on a vertical arrow between the two points. Caption: «خط آبی: میدان مکعب‌های هم‌جهت. در ۴٫۶ متر (نقطه آبی) ۲۳ برابر حد هواپیماست (نقطه قرمز) و تازه در ۱۳ متر به حد می‌رسد.»
**Figure 72.9** (p21): I would draw two time bars from the same start, 12 + 12 h with 70 % on the second part, and 1 + 12 + 12 h with 20 % on the second part, and mark the means 20.4 and 15.4.
Captions: 72.3, 72.6, 72.7, 72.8, 72.10 and 72.11 say what is seen. 72.2 («مسیر درس‌ها») and 72.9 («دو راه پاسخ») only name the subject.

## 8. Self-tests, steps and exercises: disagreements

All 32 self-test questions, 3 steps and 8 exercises agree with my answers, except for these nuances:
- 72.7, question 2 (shelf life of four years): the book says ten boards. I also marked «شش برد», because its own row in Table 72.4 requires a shelf life over six years. Ask «کدام سطرها، و کدام بیشتر؟».
- 72.4, question 1: I wrote «the same centre must need two within four weeks»; the book gives the same reason after «چهار برد موجودی بیشتری است». Fine.
- Exercise 72.4: four boards give 94.7 %. A pupil who rounds gets 95 and writes 4. Change the target to 90 or 97 %, or say «بدون گرد کردن».

## 9. The story, the lessons, and where I lost interest

Story in six sentences: Four centres have 45 units for a shared store. Waiting hours are failures times delivery time, not failures alone. One of each is almost always enough here, and one store can serve four centres.
A few counted failures give a wide range, and a part on the shelf may be dead. When production ends, the same count covers all remaining years. The old machine goes away with five hand-overs, and five parts save about 1040 h.
Breaks: the board that comes from another budget (M3) and the fan beside the machine or in the store (M2).

| Lesson | Idea as I understood it | New use? | First stop |
|---|---|---|---|
| 72.2 | area = failures × delivery time | yes, printers | none |
| 72.3 | a second part works only while the first is on order | yes | G₂ on a calculator (U2) |
| 72.4 | share dear, slow parts; a repair loop is a long delivery time | yes | 1.6 h (U1) |
| 72.5 | zero seen is not zero rate | yes | «اغلب» (W1) |
| 72.6 | a spare can be dead without a sign | yes | 2.5 % (U5) |
| 72.7 | the remaining years replace the delivery time | yes | 84 % (U6) |
| 72.8 | read first if it raises p by more than t_r/t_v | yes | undefined symbols (U7) |
| 72.9 | compare costs per year | yes | none |
| 72.10 | five things, five owners, five papers | as a list | none |
| 72.11 | four parts are firm, the fifth is not | yes | table controller 0 h (M4) |

The opening question carries me to 72.7; in 72.8 to 72.10 I read out of interest in the machine, not in the answer. I lost interest in 72.12, at Table 72.7 (rules of three places in small cells). I would not have stopped before it.

Could be cut without loss: example 72.2 (filters; it does not use anything from the lessons); the psi paragraph on helium (p29) down to «کار شرکت گاز است»; the paragraph on IEC 63077 (p30);
in Table 72.5 nothing; the code listing on p39 could stay in the companion. Too thin: how to choose w. Too dense: p14, lower half (repair loop, three remedies, contract, Palm's theorem in eleven lines).

## Ten changes that help most, in order

1. M5 and M6: the two sentences on the permanent magnet.
2. W1 and W2: «اغلب».
3. M3: is the board inside the 45 units?
4. U1 and U2: shortage = H₀ − G₁, and μ²/2 in the lesson.
5. M1: do not compare one low end with one middle value.
6. M4: the table controller in Figure 72.12.
7. M2: where the second fan is kept.
8. U9: three words in the studio table.
9. Figure 72.9 as two time bars.
10. The first sentence of 72.11: most readers had the parts already; the gain is knowing what is firm.

## Not checked

Laws, regulations, dates and all sources (no web). Everything said to come from other chapters (134 and 156 h, 600 N, 11 MJ, 3143 kg, 23 times, 102.5 h). The program with a thousand random rates (66 %, 3 %, 19 %) and the 50 000-year simulation.
Whether the invented delivery times and prices are realistic.
