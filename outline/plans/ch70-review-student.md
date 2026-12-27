# Chapter 70, review by the student

Counts: WRONG 3, MISLEADING 7, UNCLEAR 9, WISH 6. Page numbers are the printed ones. I opened the companion program only after
my own answer and all exercises were fixed, to find out why I could not reach one number (W1).

## WRONG

**W1 (WRONG)** p. 25 to 27, `_70-j-answer.qmd`, heading «ارزش همه آزمون‌ها», fig. 70.8, and «میانگین زمان … ۱۵ دقیقه».
Problem: the figure does not show all tests. The mean of 15 min needs two more: noise with only the gradient amplifier on, and noise with
only the transmit amplifier on (4 min each). None of the twelve printed tests separates suspect 7 from suspect 8, so with the printed
tests "until one suspect is left" cannot be reached. The bars also carry counts but no suspect numbers, and no table gives the
predictions, so the reader cannot repeat the plan. How I know: by hand I was stuck at 7 against 8; the program has 14 tests. With the two
missing ones the pocket calculator gives 2 + 0.6×13.17 + 0.3×13.5 + 0.1×10 = 14.95.
Corrected: add two rows to fig. 70.8 and write suspect numbers in the pieces (see "hardest picture"). Then add after «… ۱۵ دقیقه است»:
«حساب آن را می‌توان دنبال کرد. پس از دو پرونده، گروه ۱ و ۲ و ۴ (سهم ۰٫۳) به طور میانگین ۱۳٫۵ دقیقه دیگر می‌خواهد، گروه پنج‌تایی نوفه (سهم ۰٫۶) ۱۳٫۲ دقیقه و گروه ۳ و ۹ (سهم ۰٫۱) ۱۰ دقیقه: $2+0.3\times13.5+0.6\times13.2+0.1\times10=15$.»

**W2 (WRONG)** p. 14, `_70-d-minutes.qmd`. Now: «یک دقیقه بها دارد و گاهی چهارده دقیقه یا بیشتر صرفه‌جویی می‌کند».
Problem: from the two printed orders the saving is always the same. Phantom missing: 1 min instead of 16, saving 15. Pulse: 16 instead of
15, loss 1. Cable or frequency: 26 both ways. Check: (1×15 − 4×1)/8 = 1.375 = 19.25 − 17.875.
Corrected: «دلیل: اگر فانتوم نباشد (۱ مورد از ۸)، کار به جای ۱۶ دقیقه در ۱ دقیقه تمام می‌شود. اگر پالس خراب باشد (۴ مورد)، فقط یک دقیقه از دست می‌رود. در ۳ مورد دیگر فرقی نیست.»

**W3 (WRONG)** p. 33, `_70-l-published.qmd`, main idea. Now: «شمارش‌های منتشرشده کم‌اند و هر کدام به یک یا دو دستگاه تعلق دارند».
Problem: the third count of the same lesson is 3581 repair requests for the equipment of a whole hospital, not of one or two machines.
Corrected: «شمارش‌های منتشرشده‌ای که برای [MRI]{.ltr} یافتیم کم‌اند و هر کدام به یک یا دو دستگاه تعلق دارند.»

## MISLEADING

**M1 (MISLEADING, safety)** p. 30, table 70.8, last row. Suspect «جرقه از اتصال شل», test «همان توالی با گرادیان ضعیف‌تر».
Problem: p. 10 says that with the sound of an arc nothing is repeated «برای دیدن دوباره». Here the suspicion is an arc and the test is to run
the machine again. A reader would do it.
Corrected test cell: «جای نمونه خراب در داده خامی که از پیش ذخیره شده است». Below the table: «اگر به جرقه در مدار گرادیان شک دارید، اسکن را تکرار نکنید: داده موجود را بخوانید و سرویس‌کار مجاز را خبر کنید.»

**M2 (MISLEADING, safety)** p. 20 and 21, `_70-g-swap.qmd`. Heading and first sentence give the order «ماژول پیشین را، با همان دقت، دوباره وصل کنید»;
the ban on burnt, wet or hot modules and the limit to authorised service follow a page later. The main idea box says «اگر بی‌خطر است» and leaves the judgement to me.
Corrected first sentence: «این کار فقط برای ماژول کم‌توانی است که هیچ نشانه‌ای از گرما، بو، دود یا آب ندارد و کلید یا فیوزی را قطع نکرده است؛ در دستگاه بیمارستان فقط سرویس‌کار مجاز آن را انجام می‌دهد. با این شرط، ماژول پیشین را با همان دقت دوباره وصل می‌کنیم (@fig-ch70-swap).»
In the box: «در مدار کم‌توان، و فقط اگر هیچ‌یک از نشانه‌های هشدار بالا نیست، ماژول پیشین را برگردانید …».

**M3 (MISLEADING, safety)** p. 27. Now: «برای باز کردن یک دوشاخه کافی است؛ برای بستن پرونده نه.»
Problem: it sounds as if a probability gives permission to open a connector. The conditions come only in the next paragraph.
Corrected: «این سهم کافی است تا آزمون بعدی را روی همین کابل بگذاریم، نه برای بستن پرونده. اجازه دست زدن به دوشاخه از این عدد نمی‌آید؛ از خاموش و جدا بودن فرستنده می‌آید.»

**M4 (MISLEADING)** p. 27, paragraph «اگر پیش‌تقویت‌کننده در دفتر ۲۰۰ بار …».
Problem: it says that the 50 ohm test would come first. By the chapter's own rule it would not. H per minute with 200 and 14 cases:
two files (6, 206, 2) 0.130; 50 ohm (200, 13, 1) 0.037. The two files still win by the rule; 50 ohm wins only in the full calculation of
all orders. The next paragraph then says we chose by the greatest separation per minute.
Corrected (or delete the paragraph): «… باز هم تعویض آن نخست نمی‌آمد. قاعده $H$ در دقیقه همچنان دو پرونده را پیشنهاد می‌کرد، ولی حساب همه ترتیب‌ها مقاومت ۵۰ اهم به جای سیم‌پیچ را نخست می‌گذاشت: ۱۰ دقیقه، و در بیشتر موردها کار تمام می‌شد. این هم نمونه‌ای است که قاعده یک‌گامی بهترین ترتیب را نمی‌یابد.»

**M5 (MISLEADING)** p. 27, share 0.87 with the row «علت ناشناخته», repeated in table 70.12.
Problem: p. 19 says: after **every** answer multiply the weight by the chance of that answer, 0.5 for the unknown cause. Before step three
there were two answers already. By that rule the unknown weight is 0.5³ = 0.125 and the share is 3.6/3.775 = 0.95. 0.87 comes out only with the weight 1 that it had before step one.
Corrected: either print 0.95 with «وزن علت ناشناخته در سه پاسخ سه بار نصف شده است: ۰٫۱۲۵», or say «اگر، برای احتیاط، علت ناشناخته را در این گام از نو با وزن ۱ وارد کنیم، ۰٫۸۷».

**M6 (MISLEADING)** p. 30, table 70.9, last row: suspects «قطع بهره؛ کلید فرستنده و گیرنده», test «نوفه با تقویت‌کننده خاموش و روشن».
Problem: for both suspects I predict the same answer, quiet when off and noisy when on. The row breaks the main idea of 70.4, although the lesson promises a separating test.
Corrected (expert to confirm): «نوفه، وقتی خروجی فرستنده طبق رویه سازنده به بار ساختگی رفته است و کلید در حالت دریافت است»; or add «این آزمون فقط منشأ را به زنجیره فرستنده محدود می‌کند؛ دو مظنون را از هم جدا نمی‌کند».

**M7 (MISLEADING)** p. 19, main idea. Now: «پاسخ معمول وزن را کم می‌کند، ولی به صفر نمی‌رساند.»
Problem: in the example the normal answer raises the share of the pulse from 0.67 to 0.95. Only the suspect that predicts "weak" loses.
Corrected: «پاسخ معمول، سهم مظنونی را که پاسخ ضعیف پیش‌بینی می‌کرد کم می‌کند، ولی به صفر نمی‌رساند؛ سهم بقیه بیشتر می‌شود.»

## UNCLEAR

**U1** p. 6 and 8. The test runs «هر صبح», but today is compared with «هفته پیش». What did it print yesterday? «از امروز صبح» and «میان این دو روز» depend on it, and so does the suspicion of yesterday's software.
Add on p. 6: «آزمون از هفته پیش تا امروز انجام نشده بود»; and on p. 8: «از کی؟ میان هفته پیش و امروز صبح؛ دقیق‌تر نمی‌دانیم.» (Then «هر صبح» becomes «هر صبحی که دستگاه روشن می‌شود».)

**U2** p. 2, 7 and 24: answers given too early. The heading «پاسخ: دو دقیقه، بدون دست زدن به دستگاه» stands in the contents (p. 2), so a reader who starts there knows before page 6 that the answer is something without touching. (I began at p. 6.) Box five of the map («… و داده ذخیره‌شده») finishes the hint.
Heading: «پاسخ: کدام آزمون نخست؟»; map box and heading 70.6: «وارد کردن چیزی معلوم در وسط زنجیره». Likewise heading 70.5 «محتمل‌ترین مظنون همیشه نخست نیست» answers the question «کدام نخست؟» one line above it; better «دقیقه‌ها هم حساب می‌شوند».

**U3** p. 9 and 14: «وزن» is used for the count in the logbook («وزن مظنون‌های تکه») but never introduced; until then the text says «مورد» and «تعداد».
Before eq. 70.1: «**وزن** هر مظنون در این فصل تعداد آن در دفتر خرابی است.» In 70.7: «وزن لازم نیست عدد درست باشد؛ فقط نسبت وزن‌ها مهم است.»

**U4** p. 20. Now: «و دستگاهی که رفته، اتصال بد خود را هنوز دارد». No machine went anywhere, the module did; and the contact was just healed in the calculation.
«و در این موردها، اتصال بد هنوز در دستگاه است و ممکن است دوباره خراب شود.»

**U5** p. 15. Now: «اگر کمتر بیاید، برعکس.» The opposite of what? This is the most important reading of the test.
«اگر کمتر بیاید، خرابی میان سیم‌پیچ و مبدل است و نیمه اول فعلاً مظنون نیست.»

**U6** p. 6. The engineer says «بیشتر وقت‌ها همان خراب بوده است»; the logbook says 6 of 20, thirty percent. The sentence reads like more than half.
«در دفتر خرابی بیش از هر بخش دیگری نام آن آمده است.»

**U7** p. 28, self-test 70.10, question 2 «از پیش‌بینی‌ها آغاز کنید». The predictions are printed nowhere (W1). I got 9 and 3 only by guessing that amplifiers and averaging give "normal". Give them in the question: «با دو تقویت‌کننده خاموش، نوفه فقط برای ۵ و ۶ زیاد می‌ماند؛ با ۵۰ اهم فقط برای ۵.»

**U8** p. 34 and 37, your step in example 70.2 asks for «دو مظنون تازه»; the answer names three (flow meter, coil twice as hot, thermometer). My two were flow meter and outlet thermometer. Ask «سه مظنون تازه», and give the thermometer the same rank in the answer.

**U9** p. 36, exercise 70.7: both means (17.5 and 16.4) and the choice of the rule are already printed on p. 15. Nothing is left to find. Remove them from p. 15 («تمرین ۷ نمونه‌ای دارد») or ask for 8 minutes instead of 6 (then 19.25 against 17.1; 0.59/8 = 0.074 still beats 0.066).

## WISH

**H1** The method says how to list suspects, but never how to **find tests** for them (see "my own fault"). Add to 70.4: «آزمون‌ها از کجا می‌آیند؟ از هر مظنون بپرسید: بدون آن زنجیره کار می‌کند؟ به جای آن چه چیز سالمی می‌توان گذاشت؟ کدام عدد فقط با خرابی آن عوض می‌شود؟»
**H2** A card of seven lines at the end of 70.9: safe? ; symptom; list with weights; tests with predictions and minutes; choose; multiply; confirm. Table 70.12 gives rules, not an order of work.
**H3** p. 6: give the software proposal its time too, or say that it has none; the other three have one.
**H4** p. 15: «معمولاً به بهترین ترتیب نزدیک است» I can only believe. One sentence in 70.10 would show it: for the ten suspects the one-step rule and the best order both need 14.95 minutes.
**H5** p. 25, steps one to three: say once that the transmitter is off and disconnected for step three; rule 3 is fifteen pages back.
**H6** What can go: the paragraph on 200 entries (p. 27) if M4 is not repaired; the first of the two assistants on p. 32 (no numbers); table 70.10 could move to an appendix. Pages 14 and 29 print half empty.

## 1. My first test, lesson by lesson

| After | What I believed | What changed it |
|:--|:--|:--|
| Opening | Look at the two raw files: nearly free, and not yet tried. | «داده خام هر دو روز ذخیره شده است». |
| 70.2 | The same, less sure of the preamplifier. | «از هر ده ردیف یک عدد می‌آید: نصف», and 6 of 20. |
| 70.3 | The same; reading beats touching. | «خواندن یک پرونده هیچ چیز را به هم نمی‌زند». |
| 70.4 | A third picture is worthless. | Last row of table 70.2, four times «تاریک». |
| 70.5 | Minutes count as much as the split. | 19.3 against 17.9. |
| 70.6 | Stored files can test a part alone; last week's file with today's program (5 min) is a second candidate. | Table 70.4. |
| 70.7 | Unchanged; no answer is final. | One third to nine tenths, not 1. |
| 70.8 | Exchange of the preamplifier is the worst start. | 0.65. |
| 70.9 | Write numbers, not good or bad. | 0.25 to 0.5. |
| 70.10 | Confirmed, and now I know why: 6, 12, 2 in 2 min. | Table 70.6. |

I expected suspect 10 in a group of its own (nothing changed in the raw data); table 70.6 puts it with the noise sources. One clause would help: is the noise read after averaging by the program?
The opening question carried me to 70.10. First place where I only believed: table 70.6, row 4 (why the noise falls to 0.8); 70.17 explains it well.

## 2. Pocket calculator

Reached: 19.3, 17.9, 17.5, 16.4; every H of 70.5, table 70.3 and fig. 70.8; the shares 0.90, 0.05, 0.72, 0.65, 0.90, 0.99; 0.055 and 0.044; 18 min; weight 14; 0.65 per minute for the label;
150 ohm, 0.40, 0.80; 0.50; 0.17 and 0.33; 0.067, 0.13 and −23.5 dB; 27 L/min; 76 kW; 25 %; all of table 70.11; 19 %. Not as printed: "fourteen minutes or more" (W2) and 0.87 (M5).
**Not reachable from the print:** 15, 15.4, 54, 65 and 88.5 min (W1). The program's stored results agree with the print for these and for 57, 94 and 21 %.

## 3. My own fault: a page does not open on my laptop

Safe: yes. Symptom: one page, since this evening; telephone calls work. Suspects, equal weights: laptop, wireless link, modem, provider, the site itself.
Tests: another site (half a minute, splits 1 and 4), telephone on the same wireless network (1 min, 1 and 4), laptop by cable (5 min), restart of the modem (5 min). The rule chooses the other site, then the telephone. It works,
and lesson 70.8 warned me about the restart: it changes modem, link and time together. Missing: how to invent the tests (H1) and in what order to work (H2). With equal weights I managed at once.

## 4. Self-tests and exercises

All solved before the answers. Agreement everywhere except U8; U7 only by guessing; self-test 70.7, question 1 gives 0.994 as printed, but 0.86 if the unknown row that was just introduced is kept: say «بدون ردیف علت ناشناخته».

## 5. Hardest picture

Fig. 70.8: twelve bars with counts only; I had to work out who sits in each piece. Draw instead ten columns of fixed order (suspects 1 to 10, width = count) and one row for each of the 14 tests, coloured by the predicted answer, with minutes and value at the edge.
Then the picture **is** the prediction table, the three colours of the first row show 6, 12 and 2, and the plan can be followed with a finger. Easiest and best: fig. 70.5.

## Not checked

The published papers, the physics of tables 70.7 to 70.10 beyond the rows named, the earlier chapters behind the cross-references. Every page image from 6 to 41 was seen, with the source beside it.
