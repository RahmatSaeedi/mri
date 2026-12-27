# Chapter 68, language review

Counts: WRONG 13, MISLEADING 22, UNCLEAR 16, WISH 5 (56 rows). Read: every sentence, the words of the 12 `.tex` files, print p08 to p42 (each page once).
Place = letter of the file in `chapters/68/` and line (`j:25` = `_68-j-answer.qmd`, line 25; `m` = main file). Corrected texts already use the table of terms below, which is binding for 69 to 72.

## The eight questions in short

1. **New words.** Five names for one act (زودهنگام، زودتر، سالم، پیش از خرابی، برنامه‌ریزی‌شده), two for the hold time, «راه» for a kind of maintenance, «پیر» after its paragraph. Settled in the table.
2. **Question.** Word for word the same in m:11 and z:3; the answer j:25 and j:27 takes up all three parts. The map gives nothing away. Figure `scene` (52 to 8, 52 to 55) already shows WHICH part gains; the open part is age and reason, and that carries the chapter. No change needed. The quantity (hours) comes only after the question, and the counts of the scene do not follow from the log as lesson e describes it (W1).
3. **For how many machines?** Clear in m:7, d:73, e:7, j:5, figures `split`, `best`, `plans`. Missing: c:39, table `ten`, table `other`, z:5, e:27 (U1).
4. **Permission.** W2, W3, M1, M2, M3, M4. Everything else near cold head, vessel and vent is a reading, not a step.
5. **Assumed numbers.** Named where they first stand: lives, 54 and 6 h, 4 per cent, 42 days, drift, waits. Not named: 23 h in j:31 (U13). Table `calendar` holds no interval and says so: good. The one sentence that reads as a plan is f:34 (M8).
6. **Key ideas.** f good. a wrong (W4), j wrong (W5), b, c, d, e, g, h, i lose a condition or a word (M9 to M14, U2).
7. **Title and headings.** Table below.
8. **Persian inside formulas.** None: I searched every `$…$` and `$$…$$`. `\text{}` occurs twice, both English: d:66 `\text{h/month}` (good) and f:19 `\text{share}` (U3). Units with `\mathrm` (j:10, j:18, n:34, z:14, z:17, z:18) are good.

## WRONG

**W1** e:3 against m:7, m:9. Now: «در دفتر می‌نویسند: «خرابی اتصال». هیچ‌کس آن را به نگه‌داری نسبت نمی‌دهد.» Problem: if the log says "connection", this failure is not among the 55 of the board, and lesson e cannot rebuild 55 = 50 + 5. The opening says «خرابی‌های مربوط به» and never explains it. Corrected e:3: «در دفتر، این خرابی زیر نام همان برد نوشته می‌شود. هیچ‌کس نمی‌نویسد که سه روز پیش برد را تعویض کرده بودند.» Add to m:9, after the two counts: «این عددها همه خرابی‌هایی است که در دفتر زیر نام آن قطعه نوشته شده است.»

**W2** m:19. Now: «هیچ‌کس نباید روی سر سرد، …، لوله تخلیه یا کابینت برق‌دار کار کند، مگر کسی که … آموزش دیده و مجاز است. یخ، فشار و کمبود اکسیژن می‌توانند بکشند». Problem: read as permission for a trained person to work on a LIVE cabinet, and silent about the cabinet that is off and still charged. "Ice can kill" is not meant; electricity is missing. Corrected: «هیچ‌کس نباید به سر سرد، کمپرسور، مخزن هلیوم، لوله تخلیه گاز یا درون کابینت دست بزند، مگر کسی که برای همان دستگاه آموزش دیده و مجاز است، و او هم فقط با رویه سازنده. کابینت خاموش ممکن است هنوز برق‌دار باشد؛ نبود انرژی باید اثبات شود (@sec-ch64-g-isolate). سرمای بسیار شدید، فشار، کمبود اکسیژن و برق می‌توانند بکشند (@sec-ch64، @sec-ch65). این فهرست خطرها کامل نیست.» Sentence before it: «تصمیم با رویه سازنده و افراد مجاز است.»

**W3** h:45, warning box. Now: «هیچ‌کس نباید برای نجات هلیوم، شیری را باز یا بسته کند یا به لوله تخلیه دست بزند، مگر افراد مجاز سازنده.» Problem: the prohibition holds only for the purpose "to save helium"; for another purpose the valve seems free. Corrected: «هیچ‌کس نباید شیری را باز یا بسته کند، به سر سرد یا کمپرسور دست بزند یا به لوله تخلیه گاز نزدیک شود، مگر افراد مجاز سازنده. نجات هلیوم هم دلیل این کار نیست.»

**W4** a:66, key idea; also a:46. Now: «نرخ خرابی در هر سن، تعداد خرابی‌ها بخش بر زمان کار قطعه‌هایی است که به آن سن رسیده‌اند.» Problem: "the operating time of the parts that reached that age" is their whole life. A reader who does this for the board in its second year gets 2/218 = 0.009 instead of 2/57 = 0.035. a:46 calls the mean over twelve months "the rate at age a". Corrected a:66: «نرخ خرابی در یک بازه سن برابر است با تعداد خرابی‌های آن بازه بخش بر مجموع زمانی که همه قطعه‌ها **در همان بازه** کار کرده‌اند. این نرخ می‌تواند با سن کم شود، ثابت بماند یا زیاد شود. میانگین عمر نمی‌گوید کدام یک رخ می‌دهد.» a:46, first two sentences: «آنچه حساب کردیم، میانگین **نرخ خرابی** در یک بازه سن است. اگر بازه را بسیار کوتاه کنیم، به نرخ خرابی در سن $a$ می‌رسیم: $\lambda(a)$. در مخرج فقط زمان کار قطعه‌هایی می‌آید که تا آن سن سالم مانده‌اند.»

**W5** j:54, key idea. Now: «اگر نرخ خرابی با سن بالا نرود، سمت اول صفر است.» Problem: false for the falling rate; there the exchange adds failures (c:39: 52 to 127). «سمت اول» has no owner. Corrected: «برای هر قطعه دو چیز را بسنجید: ساعت‌هایی که تعویض پیش از خرابی حذف می‌کند، و ساعت‌هایی که خود تعویض و خرابی‌های ناشی از آن می‌سازند. اگر نرخ خرابی ثابت باشد، چیزی حذف نمی‌شود. اگر نرخ با سن کم شود، تعداد خرابی‌ها حتی زیاد می‌شود.»

**W6** i:5, i:9, figure `choice`, z:57, z:82, heading. Now: «چهار پرسش برای هر قطعه». Problem: the figure has THREE questions; the fourth box is «هیچ‌کدام». The key idea i:58 also asks three. Exercise 9 asks the reader for four answers. Corrected: heading «سه پرسش برای هر قطعه»; z:57 «سه پرسش @fig-ch68-choice»; z:82 «سه پرسش را بپرسید».

**W7** e:17, last sentence. Now: «برای پمپ، بخش آبی تقریباً ناپدید می‌شود و تکه‌های قرمز و سبز بهای آن‌اند: ۱۰٫۲ ساعت.» Problem: says that red and green are 10.2. They are 2.18 + 5.80 = 8.0; 10.2 includes the blue part. Corrected: «برای پمپ، بخش آبی از ۲۷ به حدود ۲ ساعت می‌رسد. بخش‌های قرمز و سبز، بهای این کاهش، روی هم ۸ ساعت است. مجموع سه بخش ۱۰٫۲ ساعت می‌شود.»

**W8** f:12 and glossary. Now: «زمان میان نخستین لحظه دیده شدن نشانه و خود خرابی». Problem: "seen" is the act of a person. If somebody sees the sign on day 20, the warning time by this definition is 22 days, and the formula fails. Corrected: «**مهلت نشانه** ([warning time]{.ltr}) زمان میان لحظه‌ای است که نشانه خرابی قابل دیدن می‌شود و لحظه خرابی، حتی اگر کسی هنوز نشانه را ندیده باشد.»

**W9** f:50. Now: «آزمون سالانه آن را ۱۰ درصد زمان بی‌خبر خراب نگه می‌دارد». Problem: the test keeps the device broken. Corrected: «اگر به طور میانگین هر پنج سال یک بار خراب شود، با آزمون سالانه در ۱۰ درصد زمان خراب است و کسی نمی‌داند. با آزمون ماهانه این نسبت حدود ۰٫۸ درصد است.»

**W10** f:3. Now: «زمان کار را نشانه اندازه‌گیری‌شده تعیین می‌کند، نه تقویم.» Problem: «زمان کار» is the operating time in the denominator of the whole chapter; and a sound that somebody hears is not measured. Corrected: «زمان تعویض را وضع خود قطعه تعیین می‌کند، که دیده یا اندازه‌گیری می‌شود، نه تقویم.»

**W11** h:23. Now: «اگر زمان باقی‌مانده واقعاً ۱۰ روز باشد، ۳٫۷ روز می‌ماند.» Problem: 10 − 6.5 = 3.5. The 3.7 comes from the unrounded 244.8 h, which is not printed. Corrected: «اگر زمان ماندگاری ۱۰ روز باشد، ۳٫۵ روز می‌ماند. اگر ۶ روز باشد، قطعه نیم روز دیر رسیده است.»

**W12** a:12 against a:76 and b:3. Now: «هادی عمر ده برد را از دفتر درمی‌آورد»; then «هادی این عمرها را آماده در دفتر نداشت». b:3 then says that nobody can answer a question that the page before has answered. Corrected a:12: «هادی عمر ده برد را به دست آورده است. عددها ماه‌اند:». a:76: «به دست آوردن این عمرها آسان نبود. در دفتر فقط تاریخ خرابی‌ها نوشته شده بود. درس بعد نشان می‌دهد چرا تاریخ کافی نیست.» b:3: «به روزی برگردیم که عمرها هنوز معلوم نبود. نیلوفر …».

**W13** z:181. Now: «مدل فصل همین سه تابع است». The printed code has four functions (`scale`, `sound`, `mean_stay`, `hours_per_month`). Corrected: «مدل فصل همین چهار تابع است:».

## MISLEADING

**M1** i:23, table `calendar`. Now: «بیرون لوله تخلیه | … | توری و راه خروج، از فاصله و بدون دست زدن». Problem: tells the reader how to go there (roof, mouth of the pipe), so it is a permission. Corrected: «دهانه بیرونی لوله تخلیه گاز | آزمون خرابی نهفته | سابقه بازدید مسئول تعیین‌شده؛ هیچ‌کس دیگری به دهانه نزدیک نمی‌شود». For the owner of this act see @sec-ch65.

**M2** g:50. Now: «ریختن هلیوم سطح را بالا می‌برد، ولی علت را درمان نمی‌کند.» Problem: "pouring" is an act anybody could do; «درمان» is medical. Corrected: «پر کردن مخزن، که فقط کار افراد مجاز است (@sec-ch65)، سطح را بالا می‌برد، ولی علت را برطرف نمی‌کند.»

**M3** i:35. Now: «پس از تعویض ماژول تقویت‌کننده RF، کالیبراسیون توان پیشین دیگر اعتبار ندارد.» True, but the consequence for people is missing. Add: «تا کالیبراسیون و آزمون دوباره پایان نیافته است، هیچ‌کس نباید در دستگاه تصویربرداری شود.»

**M4** n:22, n:37. The heater example says «باید همان روز به سازنده گزارش شود»; the helium example, which is later and worse, says nothing. Add to n:37: «پایین آمدن سطح را باید همان روز به سازنده گزارش کرد، بدون انتظار برای هیچ مرزی.»

**M5** h:16 to h:23 against g:3 and n:37. The tank of the story stands at 70 per cent = 1050 L, so 550 L are usable. The 10 days hold for a full tank (1000 L usable, 1500 to 500). Chapter 25 (`_25-j-hold`, line 83) says: with 1000 L in the tank, 5 days. The reader who remembers "70 per cent" takes twice the time that is there; with the middle estimate (5 days) the factory part (6.5 days) comes too late. Row 1 of the table: «حمام پر، 1500 لیتر | حدود 10 روز (6 تا 18)». Add to h:23: «این زمان برای مخزن پر است. با ۷۰ درصد هلیوم، زمان ماندگاری حدود نصف می‌شود (@sec-ch25-j-hold)، و با برآورد میانی، یعنی ۵ روز، قطعه کارخانه دیر می‌رسد.» (Expert: confirm.)

**M6** i:50, i:54, z:80, column «خرابی‌های ۳۰ روز بعد → $\theta$». Problem: a board with a constant rate fails in any 30 days with a probability of 4 per cent, exactly as large as the assumed $\theta$. The column alone therefore doubles $\theta$. Corrected cell: «برآورد $\theta$، پس از کم کردن خرابی‌هایی که در هر ۳۰ روز دیگر هم رخ می‌دهند». z:80, question 3: «برای برآورد خرابی‌هایی که خود تعویض ساخته است. باید خرابی‌های معمول ۳۰ روز را از آن کم کرد.» i:54: «این هشت ستون» are rows in print, and they do not give the warning time: «این هشت مقدار، بیشتر عددهای مدل ما را می‌سازند: …. مهلت نشانه را باید جداگانه ثبت کرد: روزی که نشانه دیده شد و روز خرابی.»

**M7** c:33. Now: «تنها چیز تازه، ساعت‌های خود تعویض است.» Problem: contradicts lesson e, whose subject is the other new thing. Corrected: «آنچه اضافه می‌شود، ساعت‌های خود تعویض است و خطر خطایی که هنگام کار رخ دهد.» Same in d:5: «آن وقت خرابی نداریم» → «آن وقت خود پمپ تقریباً هیچ‌گاه خراب نمی‌شود».

**M8** f:34. Now: «قطعه‌ای با عمر ده سال و مهلت دو هفته، بازدید هفتگی می‌خواهد یا حسگری که همیشه نگاه کند.» Problem: a prescription; true only if preparation takes less than a week. «مهلت» stands without its noun. Corrected: «اگر مهلت نشانه دو هفته و زمان آماده شدن سه روز باشد، فاصله بازدید باید از ۱۱ روز کمتر باشد، حتی اگر عمر قطعه ده سال باشد. حسگری که پیوسته اندازه می‌گیرد راه دیگری است.» Also the next sentence and formula: for $t_w<t_n$ the formula gives a negative number; add below it «این رابطه برای $t_w>t_n$ است.»

**M9** Key idea b:35. Now: «تاریخ خرابی‌ها فرسودگی را نشان نمی‌دهد.» Problem: only because the parts were installed on different days; parts installed together would show it. Corrected: «وقتی قطعه‌ها در روزهای مختلف نصب شده‌اند، تاریخ خرابی‌ها به تنهایی فرسودگی را نشان نمی‌دهد. …»

**M10** Key idea c:43. Now: «تعویض قطعه سالم فقط وقتی خرابی‌ها را کم می‌کند که … نرخ خرابی با سن بالا برود». Reads as sufficient, and the next two lessons add two more conditions. Corrected: «تعویض قطعه سالم فقط وقتی می‌تواند خرابی‌های خود قطعه را کم کند که نرخ خرابی آن با سن زیاد شود. این شرط لازم است، ولی کافی نیست: ساعت‌های تعویض و خرابی‌های ناشی از آن را هم باید حساب کرد. دو قطعه با میانگین عمر برابر می‌توانند نتیجه متفاوت بدهند.»

**M11** Key idea e:31. Now: «هر مداخله‌ای می‌تواند … تعویض زودهنگام فقط وقتی سود دارد که خرابی‌هایی که از میان می‌برد، بیش از این دو بهای آن ساعت بگیرند.» Problem: «بیش از این دو بهای آن ساعت» is read "more than these two, the price of that hour". Corrected: «هر تعویض ساعت می‌گیرد و گاهی خرابی تازه‌ای می‌سازد. تعویض پیش از خرابی فقط وقتی سود دارد که ساعت‌های حذف‌شده از مجموع این دو بیشتر باشد.»

**M12** Key idea g:54. Now: «تا وقتی سردساز از گرمای رسیده بیشتر می‌گیرد، سطح هلیوم ثابت است … کاهش توان گرم‌کن در وضع یکسان، نشانه زودتر است.» Problem: false with a leak (its own table, last row). Corrected: «تا وقتی توان سرمایشی از گرمای رسیده بیشتر است و گازی نشت نمی‌کند، سطح هلیوم ثابت می‌ماند و ضعیف شدن سردساز را نشان نمی‌دهد. در آهنربای با حمام هلیوم و گرم‌کن، توان گرم‌کن زودتر از سطح تغییر می‌کند، به شرط آنکه در وضع یکسان خوانده شود. خرابی ناگهانی ممکن است هیچ نشانه‌ای ندهد.»

**M13** Key idea h:50. Now: «هلیوم کمتر یعنی هلیوم کمتری از دست می‌رود، نه اینکه سرمایش نگه‌داری نمی‌خواهد؛ زمان باقی‌مانده کوتاه‌تر است.» Problem: tautology and double negation. Corrected: «پس از خاموش شدن سردساز، زمان ماندگاری را با مجموع زمان آگاهی و زمان رسیدن سرویس‌کار و قطعه مقایسه کنید. آهنربای کم‌هلیوم هم نگه‌داری سرمایش می‌خواهد: هلیوم کمتری از دست می‌دهد، ولی زمان ماندگاری آن بسیار کوتاه‌تر است.»

**M14** e:13, bold. Now: «نیمی از خرابی‌های باقی‌مانده پمپ را خود نگه‌داری ساخته است.» Stated as a finding; it is the assumed 4 per cent. Corrected: «**با فرض ۴ درصد، نیمی از خرابی‌هایی که پس از تعویض سالانه می‌ماند، ناشی از خود تعویض است.**»

**M15** «زمان باقی‌مانده» h (9 uses), z:18, figure `wait`; «زمان ماندگاری» h:25, z:164. Two names for one quantity, and the first is needed for another one: what is left at a given moment (self-test h3). Write «زمان ماندگاری» for the whole span from the moment the cooler stops, «زمان باقی‌مانده» only for that span minus the time already passed. Header h:16 and caption of `wait`: «زمان ماندگاری».

**M16** h:33. Now: «قطع برق یا آب چند ساعته، که حمام هلیوم به‌راحتی تحمل می‌کند، اینجا میدان را از میان می‌برد.» Problem: «چند ساعته» includes two hours, which is within 3.5; and "easily tolerates" is a promise. Corrected: «اگر برق یا آب بیش از ۳٫۵ ساعت قطع باشد، آهنربای مهروموم کاغذی ما میدان خود را پایین می‌آورد. آهنربای با حمام در همین مدت فقط مقداری هلیوم از دست می‌دهد.» Same in z:78: begin with «در مدل ما،».

**M17** a:42, a:46. Now: «برد یک‌ساله یا سه‌ساله، در ماه بعد، همان شانس خرابی برد نو را دارد … پمپ سه‌ساله هر ماه در خطر است.» Problem: a law from ten boards, which b:31 withdraws; no pump of the list reached three years (oldest 35 months); every part is "at risk" each month. Corrected: «ستون برد تقریباً ثابت است: در این ده برد، افزایشی با سن دیده نمی‌شود. ستون پمپ از صفر آغاز می‌شود و بالا می‌رود: پس از دوسالگی، در هر ۵ تا ۶ ماه کار یک خرابی رخ داده است.» a:46, end: «از ده پمپ فقط پنج تا از دوسالگی می‌گذرند و زمان کار آن‌ها پس از آن کوتاه است. اگر فقط خرابی‌ها را بشماریم، سال سوم از سال دوم پرخطرتر به نظر نمی‌رسد: هر دو ۵ خرابی دارند.»

**M18** b:19. Now: «اگر قطعه‌های سالم را دور بریزیم، چه می‌شود؟» In a chapter where sound parts really are thrown away (c:12), this is read literally. Corrected: «اگر زمان کار قطعه‌های سالم را در حساب نیاوریم، چه می‌شود؟»

**M19** m:5. Now: «کاری که پیش از خرابی انجام می‌شود تا خرابی رخ ندهد.» Problem: a promise, refuted by the 8 and the 55 failures below; predictive maintenance (f:3) fits the same words. Corrected: «نگه‌داری‌ای که پیش از خرابی و بر پایه زمان یا کارکرد انجام می‌شود تا احتمال خرابی کم شود.»

**M20** z:53, z:104, z:162, j:46. Now: «میانگین عمر ۴۰ ماه و شکل ۴»؛ «با شکل ۴: حدود ۲۴ ماه». Problem: «شکل ۴» is "Figure 4". Corrected: term «پارامتر شکل»: «با $\beta=4$». j:46: «$\beta$ پارامتر شکل توزیع عمر پمپ است: هر چه بزرگ‌تر باشد، نرخ خرابی تندتر زیاد می‌شود.» z:124, add: «$\beta$ را **پارامتر شکل** می‌نامیم.»

**M21** g:29. «سازنده دیگری … ۴۰٬۰۰۰ ساعت می‌نویسد»: of what? In the data table it is a MEAN time between maintenance, here it stands beside a maintenance interval as if both were one quantity. Corrected: «سازنده دیگری برای سردساز لوله‌ضربانی آزمایشگاهی خود «میانگین زمان میان دو نگه‌داری» را ۴۰٬۰۰۰ ساعت می‌نویسد. این عدد میانگین است، نه فاصله نگه‌داری.» Last sentence: «فاصله نگه‌داری یک مدل برای مدل دیگر معتبر نیست.»

**M22** g:38 (table `daily`, water temperature). Now: «خنک‌سازی ساختمان، نه خود سر سرد». Clears the cold head by one reading. Corrected: «نخست خنک‌سازی ساختمان یا چیلر؛ وضع سر سرد را این عدد نشان نمی‌دهد». g:33: column «تغییر کوچک» contains «می‌ایستد» and «پایین می‌آید» → «تغییر».

## UNCLEAR

**U1** Whole of "hours a year". c:39: «خرابی‌های آن از ۵۲ به ۱۲۷ می‌رسد» → «خرابی‌های آن، باز برای ۲۰ دستگاه در پنج سال، از ۵۲ به ۱۲۷ می‌رسد». d:35 header → «ساعت در سال برای هر دستگاه». j:46 → «ازکارافتادگی هر دستگاه، ساعت در سال، …». z:5 → «۲۸٫۱ ساعت ازکارافتادگی هر دستگاه در سال». e:27: «۸۱ ساعت» of what → «ازکارافتادگی در سال: ۸۱ ساعت …» (check in the source).
**U2** Key idea d:91: «سنی هست که مجموع ازکارافتادگی را کمینه می‌کند» does not say when it beats waiting for the failure → «… سنی هست که ازکارافتادگی را به کمترین مقدار می‌رساند. این سن به پراکندگی عمرها، به دو زمان ازکارافتادگی و به $\theta$ بستگی دارد، نه فقط به میانگین عمر.»
**U3** f:19, f:16. English «share» in a Persian chapter; «بخت لازم است» → symbol $p$: «نسبت خرابی‌هایی که به‌موقع آشکار می‌شوند، $p$، برابر است با:» and $p=\min(\dots)$. f:16: «اگر بیشتر باشد، بازدید ممکن است پیش از آغاز نشانه و پس از پایان این ۳۹ روز بیفتد.» Header f:25 → «خرابی‌های آشکارشده به‌موقع (درصد همه خرابی‌ها)».
**U4** e:9. «هر دو سال یک خرابی» reads "both years" → «هر دستگاه به طور میانگین در هر ۲۴ ماه یک خرابی برد دارد: در ۱۰۰ سال کار دستگاه، ۵۰ خرابی و ۵۰ تعویض. چهار درصد این تعویض‌ها، یعنی ۲ تا، خرابی دیگری می‌سازد.»
**U5** a:7. The guess is never settled → add after a:42: «پس پاسخ حدس این است: از «یک سال سالم کار کرده» به تنهایی چیزی نمی‌توان گفت. برای پمپ احتمال بیشتر است و برای برد تقریباً برابر.»
**U6** f:48 heading «وقتی هیچ نشانه‌ای نیست» mixes a hidden failure (has happened, nobody knows) with a sudden one (gives no sign before) → «خرابی نهفته: فاصله آزمون». i:9 «خرابی پنهان» → «خرابی نهفته».
**U7** g:46, last sentence is a riddle («… یعنی حاشیه‌ای که ماه‌ها طول کشید تا تمام شود، دیگر نیست») → «پس وقتی سطح حتی آهسته پایین می‌آید، حاشیه‌ای که در چند ماه کم شده بود به صفر رسیده است.» First sentence → «اگر توان سرمایشی ۱ وات از گرمای رسیده کمتر باشد، روزی ۳۴ لیتر هلیوم مایع تبخیر می‌شود.»
**U8** g:7. «سردساز نو ۰٫۷۵ وات بیشتر از گرمای رسیده به هلیوم توان سرمایشی دارد» → «توان سرمایشی سردساز نو ۰٫۷۵ وات بیشتر از گرمایی است که به هلیوم می‌رسد. این اختلاف را **حاشیه** می‌نامیم.» Then «بخار دوباره مایع می‌شود» → «همه بخار دوباره مایع می‌شود».
**U9** g:39, i:17, i:18. «ساعت کار سردساز می‌ایستد»: working hours or a clock → «شمارنده ساعت‌های کار سردساز | جلو نمی‌رود».
**U10** h:18. «شاید: از کمترین مقدار بازه 12 ساعت بیشتر است»؛ «می‌رسد / نمی‌رسد» → «به‌موقع»، «دیر»، «نامطمئن: 12 ساعت دیرتر از کوتاه‌ترین زمان بازه».
**U11** h:39. «همان فکر درس پیش است: خرابی‌ای که رخ داده در برابر نشانه‌ای که مهلت می‌دهد» → «دلیل تفاوت را از درس @sec-ch68-f-check می‌شناسیم: هر چه زمان میان نشانه و زیان کوتاه‌تر باشد، مهلت پاسخ هم باید کوتاه‌تر باشد.» Add: «این مهلت‌ها برای دستگاه‌های همان سازنده است؛ برای آهنربایی با ۳٫۵ ساعت زمان ماندگاری، ۴ ساعت دیر است.»
**U12** j:50. «سر سرد: گرم‌کن هر روز، فاصله سازنده همیشه.» reads "the heater every day" → «سر سرد: توان گرم‌کن را هر روز بخوانید؛ فاصله نگه‌داری سازنده را همیشه رعایت کنید.» «پمپ: سالانه، همراه بازدید دیگر» → «پمپ: تعویض سالانه …».
**U13** j:31. «انتظار ۳۰ ساعته قطعه و یک سفر دوم حذف می‌شود … از ۵۴ به ۲۳»: 54 − 30 = 24; the missing hour is not named, nor that it is assumed → «انتظار ۳۰ ساعته برای قطعه و یک ساعت جدا کردن دوباره انرژی حذف می‌شود. با همان فرض‌ها، هر خرابی از ۵۴ به ۲۳ ساعت می‌رسد.»
**U14** j:48. «ستون‌های برد هیچ‌گاه جای خود را عوض نمی‌کنند» → «در هر ردیف، برد با تعویض سالانه بیشتر از کار می‌افتد تا با تعویض پس از خرابی». «بدتر از هیچ» (also d:85) → «بدتر از نداشتن هیچ تعویض پیش از خرابی». Rows «خرابی 12 ساعت» → «هر خرابی: 12 ساعت به جای 54».
**U15** z:92, z:96. «$360/520=69$ درصد»، «$(30-6)/48=50$ درصد» are false equations → «$100\times360/520=69$ درصد».
**U16** Summary z:12 to z:18: the column «عدد این فصل» contains a sentence; «$52\to55$» has a direction that a Persian reader takes from the right; «$10$ روز یا $3.5\ \mathrm h$» does not say of which magnet → header «نتیجه در این فصل»; «خرابی‌های برد از 52 به 55»; «حمام پر: حدود 10 روز؛ مهروموم: 3.5 ساعت». z:7, end: «اگر هر خرابی پمپ کوتاه باشد، بهترین سن تعویض بالاتر می‌رود.»

## WISH

**S1** Pictures that return after their paragraph: «پیر می‌شود» (a:58, a:62, b:3, z:11) → «فرسوده می‌شود»; «قیچی» (c:10, c:18) → «خط ۱۲ ماه»; «مسابقه» (h:12, h:21, h:27) → «مقایسه»; «شانس» → «احتمال»; «از بر کرده است» (d:45) → «جدول فقط همین ده عمر را می‌شناسد»; «جمله‌ای آرام نشسته بود» (d:101) → «در @eq-ch68-cost جمله $\theta d_f$ را هنوز توضیح نداده‌ایم.»
**S2** a:60, z:171 «قلم‌ها» (a pen; "item") → «قطعه‌ها و مجموعه‌های بررسی‌شده».
**S3** z:82 «خرابی ارزان‌تر است»: no price in this chapter → «کوتاه‌تر است». z:74 «خرابی را … نمی‌توان گرفت» → «پیشگیری از خرابی ممکن نیست». z:102 «سرما از دست می‌رود» → «سردساز که خاموش شود، آهنربا گرم می‌شود».
**S4** f:56 «آن خرابی‌ها را پیشگیری نکرد، … آشکار کرد: ۱۷ درصد» → «بازدید صبح از این ۱۱ خرابی، ۱۷ درصد همه، پیشگیری نکرد، ولی آن‌ها را پیش از رسیدن بیمار آشکار کرد.» f:70 «مهم‌ترین نشانه … بیشتر مردم عدد دیگری را نگاه می‌کنند» is a claim without source → «یکی از نشانه‌های زودهنگام دستگاه ۳ تسلا عددی است که کمتر به آن نگاه می‌کنند: توان گرم‌کن.» (this names it; or drop the sentence).
**S5** Bold a second time in the book: «نرخ خرابی» a:46, «زمان ازکارافتادگی» d:9, «رانش» f:40, «خرابی نهفته» f:50. The rule of the decisions file is once.

## Title and headings

Title now: «نگه‌داری پیشگیرانه: سن تعویض، فاصله بازدید، سر سرد و هلیوم». A list of four things of three kinds; in print the first line ends with «سر» and the second begins with «سرد» (p08). Proposal: **«نگه‌داری پیشگیرانه: سن تعویض، فاصله بازدید و نگه‌داری سردساز»**.

| Place | Now | Judgement | Proposal |
|---|---|---|---|
| a | آیا قطعه کهنه آسان‌تر خراب می‌شود؟ | «آسان‌تر» is not the quantity | آیا نرخ خرابی با سن زیاد می‌شود؟ |
| a:58 | آیا بیشتر قطعه‌ها پیر می‌شوند؟ | nickname | آیا بیشتر قطعه‌ها فرسوده می‌شوند؟ |
| b | دفتر خرابی: تاریخ کافی نیست | good | keep |
| b:7 | چرا تاریخ‌ها شبیه‌اند؟ | similar to what? | چرا تاریخ خرابی‌ها فرسودگی را نشان نمی‌دهد؟ |
| c | دو قطعه با یک میانگین، تعویض در یک سن | mean of what? | دو قطعه با میانگین عمر برابر: اثر تعویض در ۱۲ ماهگی |
| c:10 | قیچی چه چیزی را می‌برد؟ | riddle | کدام عمرها کوتاه می‌شوند؟ |
| d | در چه سنی تعویض کنیم؟ | good | keep, or «بهترین سن تعویض» |
| e | تعویضی که خود خرابی می‌آورد | gives its answer, but not that of the chapter | خرابی‌های ناشی از تعویض |
| f | هر چند وقت یک بار نگاه کنیم؟ | «هر چند» trap; the term is missing | فاصله بازدید: هر چند روز یک بار؟ |
| f:48 | U6 | | خرابی نهفته: فاصله آزمون |
| g | سر سرد و هلیوم: هر روز چه می‌خوانیم؟ | good | keep |
| g:11 | خط را رسم کنیم | which line? | کاهش توان گرم‌کن با کارکرد |
| g:23 | خط ما مجوز دیر کردن نیست | nearly good | این خط جای فاصله نگه‌داری سازنده را نمی‌گیرد |
| h | سرمایش قطع شد: چقدر زمان داریم؟ | "we have time" | زمان ماندگاری در برابر زمان انتظار |
| h:27 | آهنربای مهروموم: مسابقه‌ای دیگر | nickname | آهنربای مهروموم: ۳٫۵ ساعت |
| i | تقویم دستگاه و دفتری که آن را بهتر می‌کند | nearly good | انتخاب روش نگه‌داری و ثبت آن در دفتر |
| i:5, i:13 | W6؛ جدولی برای خواندن | | سه پرسش برای هر قطعه؛ نمونه تقسیم قطعه‌ها |
| j | پاسخ: کدام قطعه، در چه سنی؟ | good | keep |
| n:17 | گرم‌کن از خط بیرون می‌رود | a heater leaves the line | کاهش تندتر از انتظار توان گرم‌کن |
| z:138 | نرخ ثابت هیچ‌گاه سود نمی‌دهد | a rate pays no profit | با نرخ ثابت، تعویض پیش از خرابی هیچ‌گاه سود ندارد |
| map | «راه فصل» | settled in 56 | مسیر درس‌ها، از راست به چپ |

m:31 «بخش نخست … بخش دوم» beside «بخش 68.2» (p09): fault U5 of chapter 67 again → «نیمه نخست … نیمه دوم».

## Terms: additions to the table of volume 10 (binding for 69 to 72)

| Concept | Write | Meaning in one line | Never / remark |
|---|---|---|---|
| age | سن | operating time of THIS part since it was installed | پیری، کهنه |
| life; mean life | عمر؛ میانگین عمر | age at failure; mean over many parts | «عمر میانگین» (d:3) |
| age at exchange | سن تعویض | the age chosen in advance | «روز تعویض» for it |
| age replacement | تعویض در سن معین | the rule: at this age or at failure, whichever comes first | |
| planned exchange of a sound part | **تعویض پیش از خرابی** | takes $d_p$ | «تعویض زودهنگام» (7), «تعویض زودتر» (3); «تعویض سالم» (7) = "a sound exchange": table column «تعویض قطعه سالم» |
| exchange after a failure | تعویض پس از خرابی | takes $d_f$ | |
| early failure | خرابی آغازین | failure of a young part, rate falls with age | «زودهنگام» for it |
| rate that rises / constant / falls | نرخ خرابی زیادشونده / ثابت / کم‌شونده؛ verb «با سن زیاد می‌شود» | | «قطعه پیر می‌شود» |
| renewal; cycle | دور (از نصب تا بیرون آمدن)؛ «قطعه تازه مثل نو است» | no noun for "renewal" is needed | تجدید، نوسازی |
| operating time | زمان کار؛ ماه کار | denominator of the rate | never the time or date of maintenance work |
| failure caused by the exchange; its ratio | خرابی ناشی از تعویض؛ $\theta$ | ratio of exchanges that bring a new failure to all exchanges | «مداخله» (medical) → «کار نگه‌داری» |
| kind of maintenance | روش نگه‌داری | after failure, at a given age, by condition, test of a hidden failure | «راه» (nickname; also «راه خروج») |
| inspection interval | فاصله بازدید | time between two inspections | |
| test interval | فاصله آزمون | as in 62, for hidden failures | |
| maintenance interval of the maker | فاصله نگه‌داری سازنده | | «فاصله سازنده» (7) = distance of the maker |
| warning time | مهلت نشانه | from the moment the sign can be seen until the failure | «مهلت» alone |
| preparation time | زمان آماده شدن | from seeing the sign until part and person are there | «قطعه آماده» for قطعه یدکی (3 uses, figures `choice`, `plans`) |
| response time of an alarm | مهلت پاسخ | from the alarm until somebody must act | |
| hold time, ride-through time | زمان ماندگاری | from the stop of the cooler until the field must go down (25) | «زمان نگه‌داشت» (39: flip-flop), «زمان نگه‌داری» |
| time left | زمان باقی‌مانده | hold time minus the time already passed | as a synonym of hold time |
| waiting time | زمان انتظار | person plus part (67) | |
| cooling power; margin | توان سرمایشی؛ حاشیه | margin = cooling power minus heat that arrives | «سرمای اضافه» |
| heater power | توان گرم‌کن | electric power that holds the pressure; equals the margin | «گرم‌کن» alone; «گرم‌کن کوئنچ» is another one |
| action level | مرز اقدام | value at which work is ordered; chosen by us | حد پذیرش |
| cold head / cryocooler | سر سرد / سردساز | the part in the neck / head, compressor and hoses together | one for the other |
| cryocooler not running | سردساز خاموش | | «سردساز می‌ایستد» |
| boil-off | تبخیر هلیوم؛ «هلیوم تبخیرشده در روز، لیتر» | | «بخار کردن», «کم آوردن» |
| refill | پر کردن مخزن | work of authorised persons | «ریختن هلیوم» |
| quench pipe | لوله تخلیه گاز | as in 65 | «لوله تخلیه» (m:19, f:52, h:45, i:23) |
| hour counter | شمارنده ساعت‌های کار | | «ساعت کار» |
| no scan running | بدون اسکن | | «اسکن خاموش» |
| shape parameter | پارامتر شکل، $\beta$ | | «شکل ۴» |

## Glossary

- wear → «تغییر قطعه بر اثر کارکرد که انباشته می‌شود و نرخ خرابی آن را با سن زیاد می‌کند.»
- age replacement → «قاعده‌ای که هر قطعه را هنگام رسیدن به سنی از پیش تعیین‌شده، یا هنگام خرابی اگر زودتر رخ دهد، تعویض می‌کند.»
- early failure → «خرابی قطعه‌ای که از آغاز عیبی داشته است؛ نرخ این خرابی‌ها با سن کم می‌شود.»
- Weibull distribution → «توزیعی برای عمر قطعه که در آن نرخ خرابی با توانی از سن متناسب است؛ پارامتر شکل تعیین می‌کند این نرخ کم شود، ثابت بماند یا زیاد شود.»
- warning time → «زمان میان لحظه‌ای که نشانه خرابی قابل دیدن می‌شود و لحظه خرابی.» (W8)
- preventive maintenance (row 59) → «نگه‌داری پیش از خرابی، بر پایه زمان یا کارکرد، برای کم کردن احتمال خرابی.»
- predictive maintenance (row 62), now "planning of maintenance" → «نگه‌داری پیش از خرابی که زمان آن را وضع اندازه‌گیری‌شده یا دیده‌شده خود قطعه تعیین می‌کند.»
- New: corrective maintenance, «نگه‌داری پس از خرابی», 68: «کاری که پس از خرابی، دستگاه را دوباره آماده کار می‌کند.» The table of 67 announced it for 68, but the chapter never uses it: put it in i:11, with the names of the other methods: «سه پاسخ نخست به نگه‌داری پیش از خرابی می‌رسند. ردیف آخر **نگه‌داری پس از خرابی** ([corrective maintenance]{.ltr}) است.» New: shape parameter, «پارامتر شکل», 68. «reliability» was also announced for 68 and is not taught: $S(a)$ is exactly it; add to d:49: «این احتمال را **قابلیت اطمینان** ([reliability]{.ltr}) هم می‌نامند.»

## Print (page = number of the image)

- p08: title breaks inside «سر سرد» (see title).
- p12: figure `record` alone on a page; p14, p20 and p34 one fifth to one quarter empty; p25/p26: the key idea of g breaks after the second line; p26/p27: h:23 is cut by figure `wait`.
- p17: the last paragraph is stretched («یعنی    ۱۰٫۲    ساعت»), because the formula falls to the next line: put the formula in a display.
- p20: figure `split`: caption without a conclusion → add «تعویض سالانه بخش آبی را برای پمپ تقریباً حذف می‌کند، برای برد نه.»
- Figure `plans`: «همان، با برد آماده در مرکز» → «فقط پمپ هر سال، با برد یدکی در مرکز»; «هر دو هر سال» → «تعویض سالانه هر دو». Figure `best`: «کمترین» → «کمترین ازکارافتادگی». Figure `heater`: axis «کارکرد سر سرد»: good. Figure `choice`: last box → «تعویض پس از خرابی، با قطعه یدکی در مرکز».
- No number or unit on the wrong side was seen. Risk: `@tbl-ch68-hours، $\theta=0.04$` (z:162) printed correctly.

## New recurring faults for all writers

1. A count in the opening says what is counted under which name; a later scene must not write the same event under another name.
2. "Rate at an age" is failures in an interval over the time worked IN that interval, not over the time of the parts that got there.
3. A test or an inspection does not "keep" a device broken: say how long it is broken with this interval.
4. A key idea on one case (constant rate: zero gain) is tested on the other cases of the chapter (falling rate: loss).
5. Count the questions in a decision figure; «هیچ‌کدام» is not a question.
6. A time calculated from a full tank is not used beside a tank that the story has at 70 per cent.
7. A column "failures in the N days after" needs the failures that would have happened anyway.
8. «شکل ۴» for a parameter is Figure 4.
9. A warning that forbids an act "in order to …" allows it for every other purpose.
10. "Nobody may work on a live cabinet except trained people" permits live work: the prohibition names the cabinet, not its state.
11. A sum in the text covers the same parts of the bar as the sentence names.
12. «هر دو سال» is "both years" and "every two years": «هر ۲۴ ماه».

## For `picture-words.yml`

Run each on the whole book first.
«قطعه(?:‌ها)? پیر|پیر می‌شو» → فرسوده؛ نرخ خرابی با سن زیاد می‌شود; «تعویض زودهنگام|تعویض زودتر» → تعویض پیش از خرابی; «تعویض(?:‌های)? سالم» → تعویض قطعه سالم; «فاصله(?:‌های)? سازنده» → فاصله نگه‌داری سازنده; «ریختن هلیوم» → پر کردن مخزن; «اسکن خاموش» → بدون اسکن; «عمر میانگین» → میانگین عمر; «لوله تخلیه(?! گاز)» → لوله تخلیه گاز; «مسابقه دو زمان» → مقایسه دو زمان; «شکل [۰-۹]+(?= تکرار|:| و تعویض)» → پارامتر شکل (try first).
Not as a pattern: «راه», «مهلت», «ساعت کار» (many correct uses).

## Not checked

No source was opened. I calculated only the numbers used in corrected sentences (2/218; 2.18 + 5.80; 10 − 6.5; 27/5; 4.0 per cent in 30 days at one failure in 24 months; 54 − 31). The program was not run; 127, 7.5 and the table `other` are taken as printed. W2, W3, M1 to M5, M16 and U11 change safety or technical sentences: the expert should confirm them. Chapters 69 to 72 were only searched for words. In the first two thirds of `outline/writer-brief.md` long lines were read only in their first 260 characters; the lists of recurring faults at its end were read in full. The web edition was not looked at. No other review of this chapter was read.
