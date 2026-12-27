# Chapter 71: expert review

Counts: WRONG 4, MISLEADING 11, UNCLEAR 5, WISH 5.

My program: `_render/review-ch71-expert/calc.py` (nothing imported from the companion); downloads in `_render/review-ch71-expert/dl/`.

**Verdict.** The arithmetic is right: I reproduce 34, 138, 343; 1.8 and 0.2 %; 43 and 3 %; 15, 96, 31 %; 8 to 39 % and 26 to 88 %; 152.9, 7.8, 2.8 h; 0.17; 0.008, 0.15
and all exercises. What fails is what some numbers are said to mean. The 0.2 % leaves out exactly the risk that struck the second laboratory (W1). One dot of the
test table is physically wrong (W2). The American law is two months out of date (W3). «The bad line was worse than none» follows from the story, not from bad lines as such (M1).

## WRONG

**W1 (WRONG)** `_71-c-allgood.qmd`, opening, @tbl-ch71-hidden, key idea; summary row «چه خطری می‌ماند؟».
Now: «احتمال اینکه با وجود آن چیزی خراب باشد چقدر است؟» … «آزمون‌های جور با سطرها | 2 | 0.2 %».
Problem: only NEW faults brought by the exchange (4 %) are counted. The original fault, hidden by reseating, is not in the sum. In the story of this very chapter that is what came back.
How I know: with the chapter's own numbers (7 modules, 3 contacts, reseating heals 0.8), of 9.4 "good" exchanges 2.4 still carry the bad contact: $2.4/9.4=26$ %. Fourteen good pictures on the
same day do not lower it, because the contact is good that day. 26 % against 0.2 %: the table answers question 3 of lesson a and is presented as the answer to all three.
Corrected opening sentence: «احتمال اینکه **خود تعویض** خرابی تازه‌ای آورده باشد و آزمون‌ها آن را ندیده باشند چقدر است؟ این فقط پرسش سوم @sec-ch71-a-finished است.»
Caption: «خطر **خرابی تازه** پس از آزمون‌های خوب. خطر ماندن خرابی نخست در این جدول نیست.»
Paste after @eq-ch71-hidden:
«این جدول یک خطر دیگر را نمی‌شمارد: خرابی نخست شاید فقط برای مدتی پنهان شده باشد. فرض کنید، مانند مثال @sec-ch70-g-swap، از هر ۱۰ خرابی ۷ مورد از ماژول و ۳ مورد از اتصال آن باشد و جا زدن دوباره، اتصال بد را در ۸۰ درصد موردها موقتاً خوب کند. از ۹٫۴ تعویضی که خوب به نظر می‌رسد، در ۲٫۴ مورد اتصال بد مانده است: ۲۶ درصد، نه ۰٫۲ درصد. آزمون‌های همان روز این را کم نمی‌کنند. شاهد علت و پیگیری هفته‌های بعد آن را کم می‌کنند.»
Summary cell: «خرابی تازه: $1.8$ یا $0.2$ درصد؛ خرابی نخستِ پنهان‌شده: تا $26$ درصد، اگر علت شاهد ندارد».
Handover: `hidden_after_good_tests` needs the note "new faults only".

**W2 (WRONG)** `_71-b-touched.qmd`, `fig-ch71-matrix`, row 5; `retest.py`, `TOUCHED["blanking"]`.
Now: «کابل خاموش‌کننده گیرنده، که هنگام پالس ورودی گیرنده را می‌بندد» is covered by «نوفه، فرستنده آماده» (a record **without** pulse).
Problem: the fault to fear is that the input does NOT close during the pulse. Without a pulse the noise is the same with this cable plugged in or lying on the table. The test sees only the opposite fault
(input always closed). So the row has no dot for the fault that destroys the next preamplifier, and by the chapter's own rule the job may not be accepted.
Corrected: give the row a test of its own, 5 minutes (assumed): «بسته شدن ورودی هنگام پالس». Paste after the list of order:
«بسته شدن ورودی گیرنده را فقط با پالس می‌توان دید. این آزمون پیش از رسیدن هر پالسی به سیم‌پیچ انجام می‌شود: فرستنده، با کمترین توان، به بار آزمون وصل است و پیش‌تقویت‌کننده در مدار نیست. ثبت نوفه بدون پالس این عیب را نشان نمی‌دهد.»
Numbers with this and M2: list 15 tests, 348 min; sets 49 and 153 min; repair and its tests 183 min = 3.1 h; old line 153.2, empty 8.1, good 3.1 h. The verdict does not change.

**W3 (WRONG, outdated)** `_71-l-outside.qmd`, «آمریکا»; summary of the legal state «در دسامبر ۲۰۲۶».
Now: «این استثنا در ۲۰۲۴ تمدید شد، و دادگاه تجدیدنظر در ۲۰۲۶ شکایت … را نپذیرفت.» Problem: the last step is missing. On 28 October 2026 the Copyright Office proposed to renew all existing exemptions
**except this one** by the short procedure: it found "meaningful opposition" to "the current medical device repair exemption" and will judge it again as a proposed new exemption (class 8). Comments until 22 March 2027.
How I know: document 2026-21939, docket 2026-4, sections II.S and III.H, opened (https://public-inspection.federalregister.gov/2026-21939.pdf). Each exemption lasts three years.
Corrected, after «… نپذیرفت»: «ولی تمدید بعدی قطعی نیست. اداره حق نشر آمریکا در ۲۸ اکتبر ۲۰۲۶ پیشنهاد کرد همه استثناهای موجود با روش کوتاه تمدید شوند، **جز همین یکی**. چون با مخالفتی جدی روبه‌رو شده است، از نو و مانند استثنایی تازه بررسی می‌شود [@copyrightoffice2026nprm]. هر استثنا فقط سه سال اعتبار دارد. استثنای کنونی از ۲۸ اکتبر ۲۰۲۴ است؛ وضع آن را پیش از تکیه کردن بر آن دوباره بخوانید.»
New record needed: `copyrightoffice2026nprm`.
The text that the site refused is open at govinfo: 89 FR 85437 to 85450, 28 Oct 2024, https://www.govinfo.gov/content/pkg/FR-2024-10-28/html/2024-24563.htm; rule 37 CFR 201.40(b)(17). It confirms the text and says besides that the exemption does not free anyone from other laws. Cite it for the renewal.

**W4 (WRONG)** `_71-k-samples.qmd`, @tbl-ch71-two, against `sec-ch69-j-answer` and `sec-ch69-i-proof`.
Now: «ده دقیقه با ۴۰ وات: ۲۰ کلوین، برابر مبنا» and «ماژول تازه: ۲۰ کلوین، از روز تعویض».
Problem: in chapter 69 the fifth module was worn during the eight-week experiment and **stays at 25 K** («گرم شدن از ۲۵ کلوین کمتر هم نمی‌شود»). Whoever opens this entry later reads 20, measures 25 and sees a new
fault. The entry also waits for 36 weeks, while chapter 69 teaches that the slope shows the effect in four: $0.08\pm0.10$ K per week. The share of the repair is missing: three burnt modules, one exchanged before failure, one running.
Corrected rows:
«| آزمون‌ها | روز تعویض: ۲۰ کلوین با ۴۰ وات پس از ده دقیقه. **اکنون ۲۵ کلوین**، چون همین ماژول در آزمایش هشت‌هفته‌ای فرسوده شد. شیب پیش از اقدام ۱٫۱۷ (ماژول چهارم)، چهار هفته پس از آن $0.08\pm0.10$ کلوین در هفته |»
«| مبنا | ۲۵ کلوین، از روز برگرداندن تنظیم؛ دلیل: فرسودگی در آزمایش. ماژول نو: ۲۰ کلوین |»
«| وضعیت و پیوند | باز. شیب نشان می‌دهد گرم شدن کند شده است؛ برای خود خرابی ۳۶ هفته بی‌خرابی لازم است. حد اقدام: ۳۰ کلوین. … |»

## MISLEADING

**M1** `_71-j-answer.qmd`, @tbl-ch71-robust and the text after it; summary «سطر «تعویض شد، درست شد» از هیچ بدتر بود»; key idea. (Question 1.)
Now: «ترتیب سه دفتر در هیچ سطری تغییر نمی‌کند.»
In the model the old line is worse by construction: old minus empty is always waiting + 60 + 8 minutes, because the preamplifier is never the cause. The table varies time and search and never the input that
decides. If $p$ is the chance that the preamplifier really is bad, the old line saves the search of 5 h when right and loses waiting + 1.13 h when wrong. It is worse than an empty log only if

| wait for the part | old line worse than empty if $p$ is below |
|:--:|:--:|
| 0 h | 0.18 |
| 12 h | 0.72 |
| 30 h | 0.86 |
| 144 h | 0.97 |

With the chapter's own 7 of 10 and the part on the shelf, the old line is **better** than an empty log (5.0 against 8.2 h on average). Three more choices of the story decide:
(a) 144 h is the gradient module from the factory in chapter 67; an ordinary part there takes 30 h. (b) Nobody searches while waiting; if they do, the old line costs 7.8 h like the empty log (self-test 1 says so). (c) The
machine stands idle although four of five pictures are good; if it is used for phantoms, 8.9 h. So: true for this machine and this cause; robust against search time; not a law.
Also: the good entry against the empty one saves 5 h only because the search takes 5 h. Chapter 70 finds a **steady** fault with the same cause in 19 minutes; then it is 3.1 against 2.8 h. The text must say why 5 h: the fault is intermittent.
Paste after the table:
«همه این سطرها فرض می‌کنند که پیش‌تقویت‌کننده سالم بوده است. اگر گاهی واقعاً خراب باشد، سطر قدیمی گاهی درست راهنمایی می‌کند و ۵ ساعت جست‌وجو را حذف می‌کند. با ۱۴۴ ساعت انتظار، سطر قدیمی باز هم به طور میانگین از دفتر خالی بدتر است، مگر آنکه در بیش از ۹۷ درصد موردها درست باشد. اگر قطعه در انبار باشد، همین مرز فقط ۱۸ درصد است. پس «بدتر از هیچ» درباره سطری است که خواننده را بی‌آزمون منتظر نگه می‌دارد، نه درباره هر سطر ناقص. جست‌وجو را هم ۵ ساعت گرفته‌ایم چون خرابی گهگاهی است؛ خرابی همیشگی در @sec-ch70-j-answer در ۱۹ دقیقه پیدا شد.»
Summary: replace «سطر «تعویض شد، درست شد» از هیچ بدتر بود» by «در این داستان سطر «تعویض شد، درست شد» از دفتر خالی بدتر بود». In the data section add that a sound cable is on the shelf in all three cases.

**M2** `_71-b-touched.qmd`, row «کابل خروجی فرستنده» covered by reflected power only. A plug that loses power in the forward path sends LESS back: reflected power looks good or better. Loss changes the
flip angle; 1 dB less turns 90° into 80° and costs 1.5 % of the signal, invisible in one picture. The list already has the right test (pulse calibration, 10 min) and the companion accepts it as an alternative, which hides the point.
Corrected: two dots, both required: «توان بازگشتی، اتصال قطع یا ناجور را نشان می‌دهد. اتلاف در دوشاخه را نشان نمی‌دهد، چون موج برگشتی را هم کم می‌کند. برای همین کالیبراسیون پالس هم تکرار می‌شود.» Numbers with W2.

**M3** `_71-c-allgood.qmd`, «پس دو کار می‌کنیم. فقط آزمون‌هایی را انجام می‌دهیم که سطری را می‌پوشانند» and key idea «آزمون بی‌ربط این سهم را کم نمی‌کند».
Self-test 3 says the list itself is the weakest assumption. A test that covers no line is what finds the line nobody wrote (the jaws of the accelerator in lesson l were found that way). If one of ten faults lies outside
the list, 0.2 % becomes 0.6 %; one of five, 1.0 %.
Corrected: «پس همه فهرست را تکرار نمی‌کنیم. آزمون‌های جور با سطرها را انجام می‌دهیم، و همیشه آزمون کوتاه روزانه را هم، حتی اگر سطری از آن نام نبرد: شاید چیزی دست خورده و نوشته نشده باشد. اگر از هر ده خرابی یکی بیرون از فهرست باشد، ۰٫۲ درصد به ۰٫۶ درصد می‌رسد.»

**M4** `_71-b-touched.qmd`, «آنچه این جدول نیست» (question 2). For a clinical machine the text only says "the manufacturer's procedure". The reader leaves without knowing what a phantom picture cannot see. Chapter 67 has a longer list, and the
protective conductor, the lesson of chapter 64, is missing here. Paste as a table after the paragraph:

| چه چیزی دست خورد؟ | پرسشی که مرکز پیش از پذیرش می‌پرسد |
|:--|:--|
| برق، کابینت یا فن | رسانای حفاظتی و جریان نشتی سنجیده شد؟ (@sec-ch64) |
| در، قفل ایمنی، دکمه توقف، زنگ بیمار، گفت‌وگو، حرکت اضطراری تخت | هر کدام آزموده شد و کار کرد؟ |
| فرستنده، سیم‌پیچ بدنه، سنجه توان | کالیبراسیون پالس و پایش [SAR]{.ltr} با سنجه‌ای مستقل مقایسه شد؟ (@sec-ch37) |
| سیم‌پیچ گیرنده یا دوشاخه آن | خارج کردن از تشدید هنگام پالس، در همه حلقه‌ها، آزموده شد؟ نوفه و تصویر هر کانال؟ (@sec-ch34) |
| گرادیان یا تقویت‌کننده آن | مقیاس، علامت و جهت تصویر، جریان گردابی، شبح، نشت آب؟ (@sec-ch67-h-plug) |
| آهنربا، شیم یا هر چیز آهنی نزدیک آن | یکنواختی میدان و بسامد مرکزی؟ |
| آهنربا، کرایوستات یا لوله خروج گاز | واحد خاموش کردن اضطراری میدان وصل است، لوله باز است و اکسیژن‌سنج کار می‌کند؟ (@sec-ch65) |
| نرم‌افزار یا رایانه | نسخه، حدهای ایمنی، جهت‌ها، پرونده بیمار و ارتباط با بایگانی؟ |

: پرسش‌هایی برای تحویل گرفتن دستگاه، نه دستور آزمون. فهرست کامل نیست و جای رویه سازنده را نمی‌گیرد.

Then: «تصویر خوب فانتوم به هیچ‌یک از پرسش‌های ایمنی این جدول پاسخ نمی‌دهد.»
The search sentence should name what does exist: «استاندارد فنی کالج رادیولوژی آمریکا و انجمن فیزیک پزشکی آمریکا می‌خواهد هر سیم‌پیچ تازه یا جانشین پیش از کار بالینی ارزیابی شود، و می‌گوید پس از تعمیرهای بزرگ شاید پایش بیشتری لازم باشد؛ برای هر تعمیر فهرستی نمی‌دهد [@acraapm2024performance].» (opened; the record is in `refs.bib`; the same standard has the service log reviewed every year.)

**M5** `_71-j-answer.qmd`, «آنچه شک می‌ساخت آزمون برگشت … با آن هم تصویر خوب می‌ماند و معلوم می‌شد تعویض ماژول علت بهبود نبوده است.»
Three faults. With an intermittent fault one good picture shows nothing (lesson e): the test needs fourteen again, 112 min. The outcome is not certain: the contact may be bad again (0.2 in chapter 70), and then the sound module looks guilty. And the condition of
chapter 70 is missing: a part that smelt, was hot or wet, or tripped a protection is never plugged in again. The same condition is missing in lesson a, question 2.
Corrected: «آنچه شک می‌ساخت آزمون برگشت با قطعه پیشین بود (@sec-ch70-g-swap)، اگر آن قطعه هیچ نشانه‌ای از سوختن، گرما، رطوبت یا قطع حفاظت نداشت. به احتمال زیاد با آن هم چهارده تصویر خوب می‌بود، و این می‌گفت شاید تعویض ماژول علت بهبود نبوده است. قطعی نیست: اگر اتصال در همین جابه‌جایی دوباره بد می‌شد، ماژول سالم مقصر به نظر می‌رسید.»

**M6** `_71-j-answer.qmd`, «از این چهار، آخری بیشترین سهم را دارد … یک پیوند، ۱۴۴ ساعت انتظار را حذف می‌کرد.»
The program gives the same 2.8 h for "cause with its evidence" alone and "link" alone; no line has a "largest share". And the cause could not have been written on the day of the repair. What an honest writer could have written that day is «علت: فرض»: that alone gives the empty-log case, 7.8 h.
Corrected: «روز تعمیر، علت درست را کسی نمی‌دانست. آنچه همان روز می‌شد نوشت «علت: فرض» بود؛ همین یک واژه خواننده را به جست‌وجو می‌فرستاد: ۷٫۸ ساعت. علت و پیوند پنج هفته بعد دانسته شد، و هر کدام به‌تنهایی زمان را به ۲٫۸ ساعت می‌رساند. تنها چیزی که کم بود برگشتن به سطر اول بود.»

**M7** `_71-f-temporary.qmd`, «کجا هیچ راه‌حل موقتی نیست؟» (question 4). Missing by name: the detuning of a coil, protective conductor, room door switch, stop button, patient bell and speech, emergency release of the table, emergency run-down of the magnet, relief valve and vent pipe. «مدار حفاظت» will not make a user think of them.
It really happens: in 2015 one maker had to check its machines because the emergency run-down unit «may not be connected to the magnet» [@medsafe_ge_mru] (opened; already used in chapters 24, 62, 65, 68). News reports add that service staff or users had disabled it on some machines; I read this only in the trade press.
On the other side "never" hides a legal case: a manufacturer may itself issue a limit of use with a recall. That is not a workaround of the hospital.
Corrected: «مدار حفاظت و زنجیره توقف، کلید در، رسانای حفاظتی، زنگ بیمار و گفت‌وگو با او، حرکت اضطراری تخت، واحد خاموش کردن اضطراری میدان، شیر اطمینان و لوله خروج گاز، حسگر اکسیژن، پایش [SAR]{.ltr} و خارج کردن سیم‌پیچ از تشدید راه‌حل موقت ندارند. فهرست کامل نیست: هر چیزی که انسان را حفظ می‌کند همین حکم را دارد. دستگاه بدون آن‌ها از کار بیرون می‌ماند. در سال ۲۰۱۵ سازنده‌ای اعلام کرد در برخی مراکز شاید واحد خاموش کردن اضطراری میدان به آهنربا وصل نباشد [@medsafe_ge_mru]؛ تصویر چنین دستگاهی کاملاً خوب است. اگر خود سازنده برای دستگاه بالینی محدودیتی موقت و نوشته اعلام کند، همان رویه سازنده است، نه ابتکار مرکز.»

**M8** `_71-f-temporary.qmd`, `_71-z-closing.qmd` «مدل نوفه», ledger A-7104. Chapter 70 now prints the contact model WITH the preamplifier's noise (1.3 dB): the ratio halves at **129 Ω**, not 150.
At 250 Ω the ratio is 0.36 and four averages give 72, not 41 and 82.
Corrected: «فرض کنید مقاومت تماس از ۱۳۰ به ۲۵۰ اهم برسد. بدون میانگین، نسبت به ۳۶ درصد مبنا می‌رسد. با چهار میانگین عدد ۷۲ است. کسی که فقط ۷۲ را می‌بیند، خرابی بزرگی را کوچک می‌بیند.» Data: «عددهای ۳۶ و ۷۲ درصد … از مدار @sec-ch70-derivations با نوفه پیش‌تقویت‌کننده است.»
The 12 Ω and 11 % of lesson g concern the signal alone and stay.

**M9** `_71-l-outside.qmd`, frontier box, against Rossi 2026 (full text). (a) «با صد پرسش … آزمودند. در بهترین ترکیب، ۶۴ درصد پاسخ‌ها …»: the percentages of table 6 come from the reading by hand, one group of **25** questions per condition: 16, 7 and 2 answers.
95 % interval of 16 of 25: 43 to 82 %. A chapter that teaches "write 6 of 10, not 60 %" must do so here. (b) The 64 % holds only for precise questions with context; for imprecise questions without context it is 24 % complete and 56 % wrong.
(c) «مدل در بیشتر موردها نگفت «نمی‌دانم»»: the paper does not count such answers. (d) The authors, not the ship's crews, judged.
Corrected: «در بهترین ترکیب و با پرسش دقیق، از ۲۵ پاسخ ۱۶ پاسخ همه گام‌های رویه درست را داشت، ۷ پاسخ بخشی از آن‌ها را و ۲ پاسخ نادرست بود. بخشی از پاسخ‌های کامل گام‌هایی اضافه هم داشت. با پرسش مبهم و بدون توضیح وضعیت، بیش از نیمی از پاسخ‌ها نادرست بود. داوری را خود پژوهشگران کردند، نه کاربران کشتی.»
«سپس رویه درست را از سندها **برداشتند**. با همان پرسش‌های دقیق، ۱۳ تا ۱۵ پاسخ از ۲۵ پاسخ نادرست بود: …»

**M10** Safety of the exchange, `_71-b-touched.qmd`, list «هنگام کار» (question 6). «کابل خروجی فرستنده جدا شد تا هیچ پالسی نرسد» and «زنجیره توقف یک بار باز و بسته شد» read as if a cable pulled off were the protection and a stop chain may be opened for work.
Chapter 64: the stop chain is not a means of isolation; chapter 70: transmitter AND supply of the preamplifier off and separated first. A transmitter that fires into an open plug can be damaged and leaves voltage at the plug.
Corrected: «- نخست فرستنده و تغذیه پیش‌تقویت‌کننده خاموش و از برق جدا شدند، طبق قاعده‌های @sec-ch70-b-safe؛ سپس کابل خروجی فرستنده جدا شد؛» and «- هنگام خاموش کردن، زنجیره توقف عمل کرد و سپس دوباره برقرار شد. هیچ بخشی از آن پل نشد؛»
Paste as a warning before «ترتیب»: «**آزمون با پالس فقط وقتی آغاز می‌شود که همه پوشش‌ها و حفاظت‌ها سر جای خود باشند، هیچ‌کس دست یا سر در تونل نداشته باشد و همه کسانی که روی دستگاه کار می‌کردند خبر داده باشند که کارشان تمام است. اگر آزمونی معیار را برآورده نکند، فرستنده خاموش می‌شود و روی دستگاه برچسب «به کار نبرید» می‌ماند. دود، بو، جرقه، گرما یا شوک آزمون را پایان می‌دهد و آزمون تکرار نمی‌شود (@sec-ch70-b-safe).**»
I found no sentence that asks for live measurement or a bridged interlock.

**M11** `_71-a-finished.qmd`, @tbl-ch71-ends and definition of release (question 4). «آزمون‌های لازم معیار را برآورده کرده‌اند» is not enough as a basis: a machine can be released with an unknown cause, says the next paragraph, "if it meets all requirements". Not for every fault: an unexplained shock, burn, smell or a protection that
tripped does not become acceptable by good tests. And the person who repaired should not be the only one who releases.
Corrected row: «| اجازه استفاده | فهرست دست‌خورده‌ها و نتیجه آزمون‌ها خوانده شده، آزمون‌های ایمنی و کارایی معیار را برآورده کرده‌اند، و آنچه هنوز نامعلوم است نوشته و پذیرفته شده است | مسئول تعیین‌شده، غیر از تعمیرکار، با نام و تاریخ |»
Paste after «هر روز پایش می‌شود»: «این برای خرابی‌ای است که فقط به کیفیت تصویر یا زمان مربوط باشد. اگر نشانه، گرما، شوک، بو یا عمل کردن یک حفاظت بوده و علت آن معلوم نیست، آزمون خوب کافی نیست و دستگاه به کار برنمی‌گردد.»

## UNCLEAR

**U1** `_71-d-healthy.qmd`, «در @sec-ch57-c-limit حد پذیرش این نسبت ۸۶ بود. عدد ۹۲ از آن بیشتر است.» In chapter 57, 86 is a **ratio** (requirement 80), here 92 is **per cent** of the baseline. They may be compared only because the ratio on the day of acceptance was 100. Add: «نسبت روز پذیرش ۱۰۰ بود؛ پس در این دستگاه ۹۲ درصد مبنا یعنی نسبت ۹۲.»
**U2** Clock. 144 h is calendar time, 5 h and 168 min are working time; a night between them is not counted. Add in lesson j: «انتظار را با ساعت شبانه‌روز می‌شماریم و کار را با ساعت کار؛ شب میان دو روز کاری شمرده نشده است.»
**U3** `_71-e-rare.qmd`. From «شاید ۸ درصد» the reader learns 36 as if it were the needed number. 8 % is the lower edge. Averaged over the uncertainty (uniform prior), the chance of 14 good pictures without repair is 5.8 % and 15 pictures reach 5 %. So 14 is hardly wrong on average; 36 is the cautious choice. Add: «۳۶ انتخاب محتاطانه است، برای بدترین مرز این بازه.»
Also carry over from chapter 70: «این ۴٫۴ درصد احتمال ماندن خرابی نیست؛ احتمال دیدن این تصویرهاست اگر تعمیر هیچ اثری نکرده باشد.» And the 95 % for the row «تماس گهگاهی» holds only at 20 %: with 8 % fourteen pictures find 69 %.
**U4** `_71-j-answer.qmd`, «تعمیر بعدی آن هم آماده است»: which repair? And the five-week row says the receive cable of our machine was exchanged; yesterday the same plug failed again on the NEW cable. That is the strongest argument for a corrective action and it is not said. Paste: «کابل دستگاه ما یک بار تعویض شده بود و فنر کابل تازه هم شل شد. پس تعویض کابل خرابی را برطرف می‌کند، ولی علت آن را نه.»
**U5** `_71-l-outside.qmd`, EU: «آزمون‌های کالیبراسیون» is not in the text. Annex I 23.4(k) (opened): nature and frequency of maintenance, consumable components and how to replace them, "information on any necessary calibration", and methods for eliminating the risks for persons who install, calibrate or service. Corrected: «نوع و زمان نگه‌داری، قطعه‌های مصرفی و روش تعویض آن‌ها، اطلاعات کالیبراسیون لازم و راه حذف خطر برای نصاب و سرویس‌کار».

## WISH

**S1** Question 5, `_71-g-part.qmd`: used, repaired and counterfeit parts, handling, and the way back of the old part are missing. Paste after «عیب‌های خودش»:
«**سرگذشت.** قطعه از کجا آمده است؟ قطعه کارکرده، تعمیرشده یا بی‌نام ممکن است همان برچسب را داشته باشد. منبع، سابقه تعمیر و شماره سریال با سند فروشنده مقایسه می‌شود؛ اگر نخواند، قطعه نصب نمی‌شود. برد الکترونیکی فقط با حفاظت در برابر تخلیه الکتریسیته ساکن دست زده می‌شود. قطعه پیشین هم برچسب می‌خورد، «مشکوک» یا «خراب»، و به انبار قطعه‌های سالم برنمی‌گردد. اگر حافظه دارد، پیش از فرستادن، داده بیمار آن طبق رویه مرکز پاک می‌شود.»
**S2** Chapter 67 (`_67-k-life.qmd`) promises: «چگونه چنین رویه‌ای را بنویسیم و بیازماییم، موضوع @sec-ch71 است.» Chapter 71 teaches the entry, not the procedure; the old chapter had a checklist. Either change chapter 67 or paste in lesson b: «همین جدول هسته یک رویه تعمیر است: پیش‌شرط‌های ایمنی، ویرایش دستگاه، آنچه دست می‌خورد، آزمون هر کدام با حد آن، و آنچه در صورت برآورده نشدن معیار انجام می‌شود. رویه را کسی می‌آزماید که آن را ننوشته است، نخست با دستگاه خاموش و جداشده از برق. هر جا او پرسید «منظور چیست؟»، رویه ناقص است.»
**S3** Example 2, overdispersion: the direction is right (the Poisson sum alarms too often). Put a number: if variance is twice the mean, 0.008 becomes 0.04; if the long-term rate itself comes from only 4 failures in 40 years, 0.012. Paste: «اگر پراکندگی دو برابر این مدل باشد، احتمال از ۰٫۰۰۸ به حدود ۰٫۰۴ می‌رسد.»
**S4** Lesson h, item 4, following chapter 70: a cause is a failure mode, not a part. Add: «علت را به صورت حالت خرابی بنویسید: «فنر دوشاخه شل»، نه «کابل».»
**S5** Lesson i: the weights of chapter 70 (six preamplifiers in twenty) come from the same log. One sentence: «شش خرابی پیش‌تقویت‌کننده در دفتر @sec-ch70 هم تا وقتی شاهد آن‌ها دیده نشده، شاید چند دوشاخه در خود پنهان کرده باشد.»

## The three sample entries (question 8)

Would I accept them in a service organisation?

- **Entry 1 (cable): not yet.** No revision or serial number of old and new cable; no share before («چهارده تصویر: ۰ خراب» without "before", against lesson e); the strongest evidence of chapter 70 is missing (the fault went and came with the cable, there and back); the numbers of chapter 70 are missing; suspects excluded without their test. Rows to paste:
  «| نشانه | «تصویر برفکی»، در ۲ تصویر از ۲ تصویر آن صبح. نسبت نصف مبنا؛ در داده خام سیگنال ۰٫۴۴ و نوفه ۰٫۸۷ مقدار هفته پیش. شکل و جای فانتوم معمول |»
  «| علت و شاهد | فنر شل در دوشاخه؛ **با شاهد**: با کابل سالم خرابی رفت، با کابل پیشین برگشت و با کابل سالم باز رفت؛ فنر شل زیر ذره‌بین دیده شد. علت شل شدن: **نامعلوم**. کنار گذاشته شد: منشأهای نوفه (دو پرونده خام)، فانتوم (برچسب)، پالس ضعیف (سیگنال معلوم) |»
  Machine row, add: «شماره سریال کابل پیشین و تازه». Chapter 70 has the fault in both pictures of the morning, hence 2 of 2; and because two pictures do not exclude an intermittent fault, the fourteen afterwards make sense.
- **Entry 2 (module): no**, because of W4; with the new rows yes. Its best feature stays: evidence and assumption are separated.
- **Entry 3 (temporary): yes, with two additions.** Versions must be written, not «نوشته شده است». The effect of the workaround has no measure: 4 failures in 20 days mean that 15 days without failure are needed before chance falls to 5 %. Paste in the state row: «تا ۱۵ روز بدون قطع شدن، نمی‌گوییم کمک کرده است.»

## Other answers to the coordinator's questions

- **Question 3.** z of 16 (old chapter: 9) taken as health: the new lesson d is right and clear. Three failures in a year: right, with S3. Repeating a slightly bad number once lowers the false alarm for 12 numbers from 43 to 2.5 % if both must be outside; correctly forbidden for safety tests.
- **What follows from chapter 70:** M8 (129 Ω, 0.36, 0.72), M1 (19 minutes), M5 (conditions of the test there and back), M10 (safe state), entry 1, S4. The wait of 144 h, the 7 : 3 and the 0.8 are the same in both.

## References, all opened

| Record | Claim against source |
|---|---|
| copyrightoffice2026mita | agrees; outdated by W3 |
| 89 FR 85437 (2024), 37 CFR 201.40(b)(17) | now opened at govinfo and eCFR; agrees |
| fda2024remanufacturing, section IX | agrees: labeling "should include" the items; nonbinding. Omitted and useful: warnings for servicing, version and date of the software |
| eu2024repair, article 22, Annex II | agrees: applies from 31 July 2026, goods bought by consumers, no medical device (text read through the EU Publications Office; the EUR-Lex page gave my program an empty page) |
| eu2017_745_text, article 23 | agrees; Annex I 23.4(k): U5. The note of the record does not name article 23 or Annex I |
| iec62353_2014 | agrees; the catalogue still lists edition 2.0 of 2014 as the published one; I found no edition 3 |
| steers2022aqa | agrees |
| sexton2019workorders | agrees; one of the three authors is not from NIST: «پژوهشگران مؤسسه … و همکارشان» |
| rossi2026procedure | M9 |

Missing: the notice of October 2026 (W3); the ACR-AAPM standard (M4). A search for a study of language models on maintenance logs of MRI, with confirmed causes, found none; the sentence in the box stands.

## Not checked

- IEC 62353 itself, the full judgment of 2026, and the version of the October notice printed in the Federal Register (I read the public inspection copy).
- The FDA record of the run-down unit: I read the Medsafe record and one trade report. State the disabling by service staff only with a source of your own.
- Page images: I looked at pages 7 to 12 and 19 to 24 at reduced size; the other figures only in their source.
- The table in M4, the used and counterfeit parts (S1) and the behaviour of plugs, blanking and open transmitter outputs (W2, M2, M10) are professional knowledge from memory, without a published count.
- Iranian law on release after repair and on used parts was not examined.
