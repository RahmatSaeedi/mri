# Chapter 69, student review

Print read: `_render/accept-ch69/p-p08.png` to `p-p44.png`, once, in order. **Page numbers below are printed pages (image minus 1).** The images were
refreshed while I read (after printed p. 37); all page files kept their exact byte sizes, so I did not re-read the earlier pages.

**Counts: WRONG 4, MISLEADING 5, UNCLEAR 11, WISH 3.**

## WRONG

**W1** p. 7, against pp. 18, 22 (Fig. 69.8). Now: «و ۹ تا ۱۲ هفته بعد ماژول تازه هم خراب شد» and «پیش از این سه خرابی، یک ماژول ۶۲ هفته بی‌خرابی کار کرده بود».
Problem: the opening makes me believe that a *different*, better module ran for 62 weeks, and that three fresh ones died after 9 to 12 weeks. Fig. 69.8 and p. 22
(«حتی برای ماژولی که ۶۲ هفته آرام کار کرده بود») show that failure 1 *is* the 62-week module, 9 weeks after week 0. Only two fresh modules failed, both after
about 12 weeks (Fig. 69.3: 12.4). This is also the best clue of the chapter (the slope changed in a module nobody had touched), and the opening hides it.
Corrected: «ماژول در ۳۴ هفته سه بار خراب شده است. ماژول اول پیش از آن ۶۲ هفته بی‌خرابی کار کرده بود. هر بار سرویس‌کار مجاز آن را تعویض کرد و دستگاه دوباره کار
کرد، ولی دو ماژول تازه هم هر کدام پس از حدود ۱۲ هفته خراب شدند.» Then p. 7, second paragraph: delete «پیش از این سه خرابی، یک ماژول ۶۲ هفته بی‌خرابی کار کرده
بود.» p. 18: «ماژول اول پیش از هفته صفر چه شیبی داشت؟»

**W2** p. 7 against p. 28, caption of Table 69.11. Now p. 7: «گزارش سازنده هر سه بار یک جمله دارد: «ترانزیستور خروجی سوخته است.»»; p. 28: «در داستان، گزارش‌های سازنده وضعیت لایه را هم ثبت کرده‌اند.»
Problem: a report of one sentence cannot also record the layer. Two rows of the evidence table rest on evidence that appears for the first time in a caption, after the verdict.
Corrected p. 7: «نتیجه‌گیری گزارش سازنده هر سه بار یک جمله است: «ترانزیستور خروجی سوخته است.»» And p. 27, before the chain: «گروه گزارش‌های سازنده را دوباره
می‌خواند. زیر آن یک جمله، هر سه گزارش نوشته‌اند که لایه تماس جابه‌جا شده بود.» (Coordinator: only if the story should have it.)

**W3** p. 17, eqs. 69.1 and 69.2, and p. 30. Now: b = 1.17 K, s_b = 0.07 K, b = 0.08 ± 0.10 K. Problem: a slope is not a temperature; the text beside it says «کلوین در هفته» and
Table 69.9 has the right unit. In the lesson where I learn what a slope is, the unit is wrong in both main equations.
How I know: numerator K·week = 11.70, denominator week² = 10. Corrected: `1.17 K/week`, `0.07 K/week`, `(0.08 ± 0.10) K/week`; p. 30 then goes on «در برابر ۱٫۱۷ پیش از آن».

**W4** p. 21. Now: «7.3 = 0.7 − 8.0 … یعنی ۰٫۹ هفته. پس سفارش باید پیش از هفته ۶٫۳ داده شود». From the printed numbers: 7.3 − 0.9 = 6.4 (with 156/168 = 0.93: 6.37). Perhaps right before
rounding, but the reader who checks it gets another number. Corrected: «پس سفارش باید پیش از هفته ۶٫۴ داده شود» or, better, «پس سفارش باید تا هفته ۶ داده شود».

## MISLEADING

**M1** pp. 19–21 and 38: date of *failure* or date of the *action limit*? Now: title «تاریخ خرابی یک بازه است، نه یک روز»; main idea «پیش‌بینی خرابی یک بازه است»; but the band 8.0–9.6
is for reaching 30 K. By p. 19 failure came 3.5 to 4.3 weeks later. I answered self-test 3 («خرابی در هفته ۸٫۷ رخ می‌دهد») with: "8.7 is the week of the limit, not of the failure, and
the band is missing." The printed answer does not mention the first, which is the biggest error in the vendor's sentence.
Corrected title: «تاریخ رسیدن به حد یک بازه است، نه یک روز». Main idea: «پیش‌بینی تاریخ رسیدن به حد اقدام یک بازه است و …». Answer 3: «بازه تاریخ؛ و اینکه ۸٫۷ هفته رسیدن به حد اقدام است، نه
هفته خرابی. آزمون روش روی مواردی که پایانشان معلوم است هم کم است.»

**M2** pp. 28, 31, 36: the setting is proved, the *temperature swing* is not. Now p. 28: «در زنجیر نخست، پیوند ۳ به ۴ با آزمایش سنجیده شد». The experiments changed the setting and measured the
slope. Nobody measured the temperature between scans, and nobody made a swing without the cut. So link 4 to 2 was tested as a whole, and step 3 was passed over. On p. 28 I could
not exclude another explanation: switching the output on again before every scan could damage the module electrically. Table 69.11 is honest («فقط در نوسان بزرگ‌تر»), but the bold answers on pp. 31 and
36 state the swing in the same tone as the setting.
Corrected p. 28: «در زنجیر نخست، اثر پاسخ ۴ بر فرسودگی لایه با آزمایش سنجیده شد. اینکه این اثر از راه نوسان دما می‌گذرد، هنوز فقط محتمل است.»
Corrected p. 31: «**علت، یک تنظیم در نسخه تازه است: قطع خروجی ماژول میان دو اسکن.** محتمل‌ترین راه آن نوسان دماست، که از ۶ به ۲۰ کلوین رسید و لایه تماس را فرسوده کرد.»
Add to «آنچه هنوز نمی‌دانیم» p. 33: «نوسان دما را جدا از قطع و وصل خروجی نیازموده‌ایم. برای اقدام ما فرقی ندارد، چون تنظیم هر دو را با هم برمی‌دارد.»

**M3** p. 22, question 3, and Table 69.8. The question is «وقتی نبود، نتیجه هم نبود؟» (candidate absent). The answer for the afternoon is the opposite case: candidate *present* for 62 weeks, result absent.
The table has the same fault: room heat «نه: خرابی در ۱۹ درجه» fits the column, afternoon «نه: ۶۲ هفته بی‌خرابی» does not.
Corrected question: «**۳. آیا نتیجه با آن می‌آید و با آن می‌رود؟** بعدازظهر در آن ۶۲ هفته هم هر روز بود، ولی نتیجه نبود. …» Column head: «با آن آمد و بدون آن نبود؟»; afternoon: «نه: ۶۲ هفته بود، بی‌خرابی».
Main idea p. 23: «… و نتیجه با آن بیاید و بدون آن نباشد.»

**M4** p. 34 against p. 42. Now p. 34: «از هر ۱۰۰ هشدار مدل اول در آن داده، ۵۹ هشدار درست است.» Eight pages later: the paper itself reports 90 of 100, and the difference is unexplained. Whoever stops at p. 34 takes 59 for the
result of the paper. My check from the printed rates also gives 59. Corrected p. 34: «با شمارش بخش 69.4 و نرخ‌های همین جدول، از هر ۱۰۰ هشدار ۵۹ هشدار درست است. خود مقاله ۹۰ گزارش می‌کند
و تفاوت را توضیح نمی‌دهد (بخش 69.18).»

**M5** p. 21. Now: «ازکارافتادگی ناگهانی حذف شد.» Sounds like a promise; p. 33 says a module at 20 K may fail tomorrow from another cause. Corrected: «اگر خرابی از همین راه بیاید، دیگر ناگهانی نیست.»

## UNCLEAR

**U1** p. 21, the solution is given away. «لایه بدتر، نوسان دمای بزرگ‌تری می‌سازد و نوسان بزرگ‌تر، لایه را تندتر خراب می‌کند» tells the mechanism before section 69.7 has asked the question. The discovery «میانگین یا نوسان؟» on p. 27 was no
longer one for me. Corrected: «دلیل در خود داده‌ها دیده می‌شود: شیب با گذشت هفته‌ها زیاد می‌شود. چرا، در بخش 69.9 می‌آید.»

**U2** p. 24. The prediction speaks of «دوره‌های ۱ و ۴» and «۲ و ۴», but the schedule comes on p. 25, already with the results. I could not check the prediction or make my own. Put a table of the four periods (software, furnace, empty slope column)
before «پیش از آغاز، سه چیز نوشته می‌شود», with «شیب هر دوره را اگر علت نسخه تازه باشد حدس بزنید».

**U3** pp. 25–26, 0.29. This was **the first place where I could only believe**. Not said: where 0.29 comes from, and why an *effect* has the same uncertainty as *one slope*. Missing number: S of one two-week period.
Corrected, after Table 69.9: «هر دوره ده صبح دارد و برای آن‌ها S = 2.9 است؛ پس 0.5/√2.9 = 0.29.» After the effects: «میانگین دو شیب √2 بار کمتر پراکنده است و تفاوت دو میانگین √2 بار بیشتر؛ پس عدم قطعیت هر اثر دوباره ۰٫۲۹ است.»

**U4** p. 26, "one more step". Was the furnace on or off? If off, a combined effect of setting and furnace is not excluded. Also: are the two weeks here (−0.05 ± 0.29) part of the four weeks on p. 30 (0.08 ± 0.10)? Fig. 69.12 suggests yes. Say both, e.g.
«کوره در این دو هفته روشن است» (coordinator: check the program) and p. 30 «چهار هفته پس از اقدام، با همان دو هفته نخست، …».

**U5** p. 26, negative slopes and an effect of 1.48, larger than the whole slope 1.17. Does the layer heal? Add: «شیب منفی یعنی نوفه، نه ترمیم لایه: −۰٫۲۴ از عدم قطعیت خود کوچک‌تر است. اثر ۱٫۴۸ هم با ۱٫۱۷ سازگار است، چون فاصله آن‌ها حدود یک عدم قطعیت است.»

**U6** pp. 12–16, alarms a year. I can say 13.5 false alarms a year (40 readings, single, 3σ) and 9 right of 29 (1000 weeks, 2 %), but these are two different systems and nobody links them. 1000 weeks are 19 years: about 1.5 alarms a year, one of
them right every two years. Add on p. 14: «۱۰۰۰ هفته حدود ۱۹ سال است: سالی یک یا دو هشدار، و هر دو سال حدود یک هشدار درست.»

**U7** pp. 13, 15, 37, limit 2 or 3? Hadi and Table 69.2 use 3σ, Fig. 69.4 and Table 69.3 use 2, the summary gives «۲ انحراف معیار» as the number of the chapter. A reader takes 2 as the rule for the module. Corrected p. 37: «۲ انحراف معیار، فقط برای بهای جدول 69.3».

**U8** p. 9 to p. 11, «ذخیره حلقه». In Table 69.1 the early reading is the *effort* of a loop (heater power, pump speed). The temperature rise of the module is not the effort of its voltage loop. I accepted the rule but could not fit the main example into it. Add:
«در ماژول ما ذخیره، فاصله دمای ترانزیستور تا دمای مجاز آن است؛ گرم شدن بیشتر، این فاصله را کم می‌کند.»

**U9** p. 27, Table 69.10. «تا دمای هوا سرد می‌شود» needs a pause longer than the "few minutes" of p. 9. With short pauses the swing is below 20 K. Add: «فاصله اسکن‌ها را چند برابر زمان سرد شدن ماژول گرفته‌ایم؛ با فاصله کوتاه‌تر، نوسان کمتر از ۲۰ کلوین است.»
The number of swings a week is also missing.

**U10** p. 21, Table 69.7 has modules 2 and 3 only. Where is module 1? A reader suspects that the bad case was left out. Add: «ماژول اول در آزمون نیست، چون از ۲۲٫۶ کلوین آغاز کرد، نه از ۲۰.»

**U11** p. 28, Fig. 69.10: "contributing condition" has no name. The chapter names نتیجه, راه‌انداز, هم‌زمان and علت ریشه‌ای, but the dashed arrow only gets a description, and answer 5 («آزمون فقط تصویر را می‌سنجید») is called a root cause. With the definition on p. 27 I could not decide whether «کسی نگاه نکرد»
is one too. Name it once: «چنین چیزی **شرط کمک‌کننده** است: خرابی را نمی‌سازد، ولی راه آن را باز می‌گذارد.»

## WISH

**H1** pp. 38 and 40, exercise 69.8: «هر بار یکی را برگردانید» asks to put a suspect cable back into a machine. See question 7. Corrected: «هر بار فقط یکی را سرویس‌کار مجاز برگرداند، در دستگاه خاموش و طبق رویه سازنده».

**H2** p. 26: the most convincing single number is never pointed at. Period 1: new version, furnace *off*, slope 1.13. Add before the effects: «دوره ۱ به‌تنهایی گویاست: کوره خاموش است و شیب تقریباً کامل.»

**H3** Rounding: p. 12, 13.5 becomes «حدود ۱۳» («۱۳ تا ۱۴»); p. 30, 5/0.28 = 17.9 becomes «حدود ۱۷» («حدود ۱۸»); p. 31 «برای هر کدام یک عدد داریم», but Hadi's row has no number.

## The special questions

**1. The opening.** Caution: the task message had already told me "swing 20 K against 6 K" and the two effects, so I was not a naive reader here; the page where I became sure is probably too early. After p. 8 I wrote: transistor = result; new version = cause (likely, not sure); furnace = simultaneous; warm afternoon = at most helps. The sentence «ولی تصویرها هیچ فرقی نکرده‌اند» sounded like a planted objection and pointed me to the software. I never changed
my mind, only became surer: p. 18 (30 times faster) removed the room; p. 21 named the swing (given away, U1); p. 23 («خروجی ماژول را قطع می‌کند») completed it. I was sure at p. 23, two pages before the experiment. The argument on p. 23 is a fair clue; the
sentence on p. 21 is not. The furnace never became a serious rival: one weak sentence («شاید ولتاژ برق ورودی را ناآرام کند») against a full mechanism.

**2. The proof.** For "software, not furnace, makes most of the slope": yes, it convinced me (periods 1 and 2 are enough). For "this setting": yes, if the furnace state is told (U4). For "through the swing": no (M2). Also not excluded: each combination was
run in one period only, on one module, and 0.29 contains only the scatter of the readings, not differences from one period to the next. The limit for the furnace (0.7) is stated well, and I liked it.

**3. By hand.** Swing: 40 × 0.5 = 20; 28 × 0.5 = 14; 20 − 14 = 6; 20 − 0 = 20. Correct; the averages 17 and 10 also. Effects: 1.26 − (−0.22) = 1.48; 0.575 − 0.465 = 0.11. Correct. The ± 0.29 cannot be got from the pages around it; I took the ten days from Fig. 69.9 and
found S = 2.91, 0.5/1.71 = 0.29. "K per week" to me: in the same morning test the body is 1.48 K hotter above the air every week than it would be with the old version. It is a speed of wear, not a temperature. Missing: S, or the sentence in U3.

**4. The band, from memory.** Draw the best line; its height is uncertain in the middle, its slope turns it like a seesaw, so the uncertainty grows with distance; draw two uncertainties above and below; where the upper edge meets the limit is the earliest date, the lower edge the latest.
Take the earliest, subtract the largest delay seen in old cases, subtract delivery and travel time, order before that. I could do this for a new case (example 69.1 and exercise 69.2 came out right). Weak: "largest delay seen" is from two modules.

**5. Alarms.** Partly; see U6. The share that is right I can now calculate for any numbers; this is the lesson I would tell a friend.

**6. The words on a new case.** My case: a 3D printer clogs three times. New filament and dry winter air began in the same week. Clogged nozzle = result; long print on Sunday = trigger; filament or dry air = confounded; test = old filament in dry air, new one in damp air; root cause = the
filament, and nobody checks a new brand. All words worked except "contributing condition", which I had to bring with me (U11).

**7. Safety.** The box on p. 8 is clear. I found no sentence that sends a reader into a live cabinet. The nearest is exercise 69.8 (H1). Second: p. 26 «همان یک تنظیم را به حالت پیشین برمی‌گرداند» does not say who may change a setting of a bought module; p. 24 says that both *versions* were tested for
this machine, but new version with old setting is a third combination. Add: «سازنده این ترکیب را برای دستگاه تأیید کرده است» or say that the authorised technician does it.

**8. Where I would have stopped.** At p. 15 (Table 69.3): after three lessons on alarms the module story had stood still since p. 13. At p. 33 the story is over; I read 69.12 only from duty. Least missed: 69.12 except Table 69.14 and the five questions. Next: example 69.2.

## Does the opening question carry to the last main lesson?

Yes. The change from "when" to "why" works because the same reading serves both. It is weakest on pp. 13–16. Figures come before their words in 69.7 and 69.8, after them in 69.2 (Fig. 69.3 stands one page after its discussion, on a page that is half empty) and 69.3. The guess on p. 9 has its answer directly below on the same page. Too dense: p. 26
(five ideas on half a page). Too short: the link from swing to layer, p. 27. The first equation I had to believe on the spot, 69.4, is proved well on p. 40; all lines there followed.

Guesses and self-tests: I worked out before the printed answers those of lessons 69.2 to 69.8 (21 questions), 69.10 no. 1 and 69.11 no. 2, and exercises 1 to 6. All agreed except 69.6 no. 3 (M1). The other self-tests (69.9, 69.10 nos. 2 and 3, 69.11 nos. 1 and 3, 69.12),
the "your step" parts of the examples and exercises 7 and 8 I only read with their answers. For the guess on p. 9 I had no firm answer before I saw the solution below it.

## The ten changes that help most

1. W1, tell that failure 1 is the 62-week module. 2. M2, separate setting (proved) from swing (probable). 3. M1, limit date is not failure date. 4. U3, where 0.29 comes from. 5. U1, do not give the mechanism away on p. 21. 6. M3, repair question 3. 7. U2, schedule before prediction.
8. W3, units of the slope. 9. W2, the reports. 10. U6, alarms a year.

## Not checked

Sources and citations; the companion program; glossary; the source file; the other reviews and the plan (not opened). The cost column of Table 69.3 I recalculated and found right, but not the random-number checks of p. 42. Chapter references print as `?@sec-…` and were not followed. An AI reading as a student finds gaps; it does not prove that people learn.
