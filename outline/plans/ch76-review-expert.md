# Chapter 76, expert review (cost engineering, finance of devices, open hardware licences)

Date: 2026-12-24. **Counts: WRONG 3, MISLEADING 8, UNCLEAR 5, WISH 4.** Short file names: `chapters/76/_76-X-*.qmd`.
"Opened" = I read the text itself today. "Search only" = seen in a search result, not opened. My programs: `_render/review-ch76-expert/calc.py`, `calc2.py`.

**In one paragraph.** The arithmetic is right: I got every printed sum of lessons a to g, i and the exercises again by my own dated list of payments.
The company figures agree with their sources, including the third quarter of 2026. The weak place is the end of lesson j. The "seven machines" has no
margin at all and rests on an interest figure that belongs to another case, and the decision rule contradicts the calendar of the account. The chapter also
says that no price of the Hyperfine system was found, but the company has stated one. The main gap is the duties of a seller of a non-medical product.

---

## WRONG

**W1 (WRONG)** `j-answer`, «قیمتی که می‌نویسیم»; also the answer box, «یک چیز را حساب نشان نمی‌دهد», `z-closing` summary (line 5), plan.
Now: «حدود ۷ هزار یورو سود وام … پس $F=133000$ … نقطه سربه‌سر $133000/(55000-36000)=7$ دستگاه است.»
Problem: the 7 thousand is the interest of the account WITHOUT the delay (6930 EUR for ten machines, 6950 for eight). The same paragraph assumes six months
of delay. With eight machines, half in advance and all deliveries six months later, simple interest at 8 % is 11,690 EUR. Then F is about 138,000 and
138/19 = 7.3, that is the EIGHTH machine. Even with 133,000 the quotient is exactly 7.000: one euro more gives eight.
How I know: `calc.py`, rows "55e3 0.5 8 shift 0 / shift 6".
Corrected: «سه پیش‌بینی محتاطانه: هشت فروش پس از سفارش؛ شش ماه دیرکرد، یعنی ۶ هزار یورو کرایه؛ و حدود ۱۲ هزار یورو سود وام با نرخ ۸ درصد. سود وام را کد محاسبه برای همین حالت، هشت دستگاه با شش ماه دیرکرد، ماه به ماه جمع زده است. پس $F=138000$ یورو:

$$
36000+\frac{138000}{8}=53250
$$

گروه ۵۵ هزار یورو می‌نویسد، و نیمی از آن با سفارش. نقطه سربه‌سر $138000/(55000-36000)=7.3$ است، یعنی فروش هشتم. اگر دیرکرد و وامی نباشد، $120000/19000=6.3$ است، یعنی فروش هفتم.»
Then in the box and in the summary: «پس از هفت فروش» → «پس از هفت فروش، و با شش ماه دیرکرد پس از هشت فروش،». The program needs an account with delay.

**W2 (WRONG)** `j-answer`, the decision rule: «پیش از خرج کردن ۱۲۰ هزار یورو … اگر هفت سفارش با پیش‌پرداخت نرسید، تولید آغاز نمی‌شود.»
Problem: in the account each advance payment arrives two months before ITS delivery (months 11, 12, 13 …). None can have arrived before the
120,000 is spent. If seven advances really came at the start (7 × 27.5 = 192.5 thousand), the deepest balance would be −32.5, not −104.5 thousand, and the
printed need of 120,000 would be wrong. The rule also stops "production", although 96,000 EUR of the money goes into the year BEFORE production.
How I know: `calc.py`, "seven deposits before month 1".
Corrected: «پس گروه پیش از خرج کردن این پول، پیشنهاد مکتوب می‌فرستد و قاعده‌ای می‌گذارد: **اگر هشت سفارش امضاشده نرسید، آماده‌سازی هم آغاز نمی‌شود.** در این سفارش‌ها، نیمی از قیمت دو ماه پیش از تحویل هر دستگاه پرداخت می‌شود، همان‌طور که در حساب بالا آمد. اگر خریداران بپذیرند پیش‌پرداخت را همان روز اول بدهند، پول لازم بسیار کمتر می‌شود؛ ولی آنگاه گروه بیش از یک سال به آن‌ها بدهکار است.»
Also «آیا هفت دانشگاه حاضرند» → «آیا هشت دانشگاه حاضرند».

**W3 (WRONG)** `z-closing`, «آنچه پیدا نشد. قیمت اعلام‌شده دستگاه Hyperfine»; `i-company`: «این خارج‌قسمت دو رقم است، نه قیمت اعلام‌شده دستگاه».
Problem: the company has stated prices. Opened: transcript of its call on the fourth quarter of 2025, https://www.fool.com/earnings/call-transcripts/2026/03/19/hyperfine-hypr-q4-2025-earnings-call-transcript :
list price (MSRP) 590,000 USD since the beginning of 2026, before that 550,000, mainly for US hospitals. Search only: press release of 15 October 2025
(https://www.businesswire.com/news/home/20251015870091/en), mean selling price about 360,000 USD in the third quarter of 2025. The cited Hartford article
itself reports an intended price of about 50,000 USD. Device revenue divided by systems in 2025 is 0.300 million.
Corrected, `z-closing`: delete «قیمت اعلام‌شده دستگاه Hyperfine؛».
Corrected, `i-company`, after «حدود ۱۴۹ هزار دلار»: «این مانده هر فروش است، نه قیمت. قیمت فهرست را مدیر شرکت در مارس ۲۰۲۶ برای بیمارستان‌های آمریکا ۵۹۰ هزار دلار گفت [@hyperfine2026call]. درآمد دستگاه تقسیم بر تعداد در ۲۰۲۵ حدود ۳۰۰ هزار دلار است؛ پس قیمت فهرست با پولی که واقعاً می‌رسد یکی نیست.»
New record: Hyperfine, Q4 2025 earnings call transcript, The Motley Fool, 19 March 2026, the address above.

## MISLEADING

**M1** `j-answer`, «گروه باید پیش از آغاز حدود ۱۲۰ هزار یورو داشته باشد»; also box and summary.
104.5 + 13 leaves 2.5 thousand for everything unforeseen. My account, 55,000 EUR and half in advance: parts one third dearer, −125.5; wage one third higher, −121.2;
rest of the price three months late, −123.5; both parts and wage, −142.2 thousand. So 120 is the need when nothing goes wrong.
Corrected, add: «این عدد جای هیچ خطایی ندارد. اگر قطعه‌ها یک‌سوم گران‌تر شوند یا خریداران سه ماه پس از تحویل بپردازند، پول لازم، پیش از سود وام، به حدود ۱۲۵ هزار یورو می‌رسد؛ اگر قطعه و دستمزد هر دو یک‌سوم گران شوند، به ۱۴۲ هزار. گروه محتاط حدود ۱۵۰ هزار یورو فراهم می‌کند یا آغاز نمی‌کند.»

**M2** `j-answer`, table and figure of sensitivity.
The ranges are unequal: parts −35/+50 %, hours −40/+60 %, sales halved or doubled. The order of the bars shows the chosen ranges, not only the importance of an assumption, and the text
never says which one decides. With one third up or down for all (lowest price, ten sold, thousand EUR): **parts 41.0 to 55.0; number sold 54.0 to 45.0; wage per hour 43.3 to 52.7**;
hours per machine 44.7 to 51.3; preparation 44.8 to 51.2; room 47.2 to 48.8; transport 47 to 49; guarantee 47.3 to 48.7. Parts and number sold decide.
At eight sales with W1's old F, dearer parts alone need 59,600, a higher wage 57,600: 55,000 fails. The verdict on 24,000 is very robust: with every cost one third
lower and any number of sales, the cost of one machine is still exactly 24,000. With all assumptions drawn evenly from ±1/3 the lowest price lies between 39 and 58 thousand in 90 % of 40,000 draws.
Corrected, after the table: «دامنه ردیف‌ها یکسان نیست، پس بلندی میله‌ها را مستقیم با هم مقایسه نکنید. اگر هر فرض را فقط یک‌سوم کم و زیاد کنیم، دو فرض بیشترین اثر را دارند: قیمت قطعه (۴۱ تا ۵۵ هزار یورو) و تعداد فروش (۵۴ تا ۴۵ هزار یورو). دستمزد هر ساعت پس از آن‌هاست (۴۳ تا ۵۳ هزار یورو). پس پیش از هر چیز باید از فروشنده قطعه قیمت مکتوب و از دانشگاه‌ها سفارش گرفت. نتیجه درباره ۲۴ هزار یورو محکم‌تر است: حتی اگر **همه** هزینه‌ها یک‌سوم کمتر باشد، ساخت یک دستگاه به‌تنهایی ۲۴ هزار یورو می‌شود و برای هزینه یک‌باره چیزی نمی‌ماند.»

**M3** `j-answer`, «طرح متن‌باز کمترین قیمت را … یک‌پنجم کمتر»; `z-closing` summary.
The fifth is only the invented 3000 hours. With 2000 or 4000 hours it is 14 % or 25 %. The box says «با فرض ما», but no range is given.
Corrected, add: «این عدد به ۳۰۰۰ ساعت فرضی ما وابسته است: با ۲۰۰۰ ساعت صرفه‌جویی ۱۴ درصد و با ۴۰۰۰ ساعت ۲۵ درصد کمترین قیمت است.»

**M4** `b-once` («این‌ها هزینه یک وسیله آموزشی‌اند») and `j-answer`: duties of a product that is not a medical device are missing.
The reader learns only that medical evidence is absent. Chapter 75 (`a-sentence`, `j-answer`) says that electrical safety and radio emission still apply; chapter 76 does not connect. In the EU the group is the manufacturer:
low voltage and EMC rules, RoHS, registration for electronic waste, and product liability. Opened: Directive (EU) 2024/2853, art. 2(1), 4(10), 5, 6, 15: for products placed on the market
after 9 December 2026, a natural person who is harmed has a claim against the manufacturer, and a contract cannot exclude it. That is this project's calendar. The exceptions for research equipment are narrow (opened: Directive 2012/19/EU art. 2(4)(f);
2014/30/EU art. 2(2)(e); Commission FAQ on WEEE 3.15: standard equipment usable outside research does not benefit). None names teaching equipment, so the group must ask.
Corrected, `b-once` after the table: «وسیله آموزشی از همه مقررات آزاد نیست. در اروپا، فروشنده این دستگاه سازنده به شمار می‌آید. باید ایمنی برق و سازگاری الکترومغناطیسی آن را نشان دهد، مدرک آن را نگه دارد و درباره مواد خطرناک و پسماند الکترونیک هم وظیفه دارد. اگر دستگاه معیوب به کسی آسیب بزند، بر پایه دستورنامه تازه اروپا برای محصول‌هایی که پس از ۹ دسامبر ۲۰۲۶ عرضه می‌شوند، سازنده پاسخ‌گوست و قرارداد نمی‌تواند این مسئولیت را حذف کند [@eu2024_2853]. ردیف ۳۰ هزار یورویی ما فقط آزمون بیرونی را می‌پوشاند. هزینه بیمه مسئولیت و ثبت‌نام‌ها را باید از بیمه‌گر و مرجع همان کشور پرسید.»
New record: Directive (EU) 2024/2853 on liability for defective products, 2024, https://eur-lex.europa.eu/eli/dir/2024/2853/oj/eng .

**M5** The offer of 55,000 EUR does not say what is outside it: VAT, customs, exchange rate, returned machines, the hours spent selling. «پیش از مالیات» stands only on the first page.
An example: 21 % VAT adds 11,550 EUR for a buyer who cannot recover it. Each extra 1000 EUR per machine moves W1's old break-even from 7.0 to 7.4; 3000 EUR moves it to 8.3.
Corrected, `j-answer` after «گروه ۵۵ هزار یورو می‌نویسد…»: «در پیشنهاد باید نوشته شود که مالیات بر ارزش افزوده، گمرک و تغییر نرخ ارز در این مبلغ نیست. دو هزینه را هم نشمرده‌ایم: ساعت‌هایی که صرف گفت‌وگو با خریداران می‌شود، و دستگاهی که پس فرستاده شود. هر هزار یورو هزینه فراموش‌شده در هر دستگاه، کمترین قیمت را هم هزار یورو بالا می‌برد.»

**M6** `h-open`, table of licences, row GPL-3.0: «اگر نرم‌افزار تغییریافته را بدهید، کد آن را هم با همین پروانه بدهید».
The duty to give the source also holds for UNCHANGED software installed in a machine that is sold (GPL-3.0, sections 4 to 6; from memory, not reopened). A maker who copies the design unchanged would read this row as "nothing to do".
Corrected: «اگر نرم‌افزار را به دیگری بدهید، چه تغییر داده باشید و چه نه، باید کد آن را هم در دسترس او بگذارید؛ نسخه تغییریافته هم با همین پروانه عرضه شود». Chapter 40, `d-open` line 9, has the same narrow wording.

**M7** `h-open`, «همه خطر استفاده با گیرنده پروانه است».
In the table above, «گیرنده» is the buyer of the machine. Here it is the maker who takes the design. A reader can conclude that the buyer carries the risk and the group none.
Opened, CERN-OHL-W-2.0: 6.1 and 6.2 protect the licensor "to the maximum extent permitted by law"; 4.3 lets the seller choose the terms of the product. The licence says nothing about safety of the machine.
Corrected: «همان پروانه یک جمله دیگر هم دارد: پدیدآور نقشه را «همان‌گونه که هست» می‌دهد، بدون ضمانت، و خطر استفاده از آن را، تا جایی که قانون اجازه می‌دهد، نمی‌پذیرد [@cernohlw2020]. این جمله از پدیدآور نقشه در برابر **سازنده** محافظت می‌کند. از سازنده در برابر خریدار محافظت نمی‌کند: وقتی گروه دستگاه را می‌فروشد، ضمانت و ایمنی آن با خود گروه است.»

**M8** `g-hospital`, Shiraz: «در آن مرکز، قیمت دستگاه حدود یک‌چهارم هزینه بود».
All numbers agree with table 1 (opened: 146,798; 146,638; 88,493; 400,747; 532,104 USD). But the row is depreciation of all medical equipment, and the source has no row for a service contract
or for helium, and gives 372 USD of electricity for the year. So the list cannot stand as "the real bill" of an MRI centre today, and the quarter depends on it.
Corrected last two sentences: «این عددها برای یک مرکز و یک سال‌اند و آن‌ها را به قیمت امروز تبدیل نکرده‌ایم. جدول مقاله ردیفی برای قرارداد سرویس یا هلیم ندارد و برق آن سال را فقط ۳۷۲ دلار نوشته است؛ پس همه هزینه‌ها در آن دیده نمی‌شود. با این حال یک چیز را نشان می‌دهد: سهم سالانه خرید تجهیزات پزشکی حدود یک‌چهارم این جمع بود، نه همه آن.»

## UNCLEAR

**U1** `h-open`: patents, trade marks and data are missing. The lesson speaks of three licences only. Opened, CERN-OHL-W-2.0: 7.1 gives a licence for the licensor's own patents; 6.1 makes no
promise about the patents of others; trade marks occur only as notices to be kept.
Add after the paragraph on reciprocal licences: «پروانه نقشه همه حق‌ها را نمی‌دهد. پدیدآور در [CERN-OHL-W-2.0]{.ltr} اجازه استفاده از ثبت اختراع‌های **خودش** را می‌دهد، ولی نمی‌گوید شخص سومی ثبت اختراعی بر آن ندارد. این پروانه اجازه فروش با نام و نشان پدیدآور را هم نمی‌دهد. داده تصویرها هم پروانه جداگانه می‌خواهد، و اگر داده انسان باشد، رضایت او هم لازم است. پروانه متن‌باز مدرک ایمنی یا اجازه مقرراتی هم نیست.»
Also name the other family once, with chapter 40's word: «پروانه آسان‌گیر چنین شرطی ندارد: سازنده می‌تواند تغییر خود را بسته نگه دارد.»

**U2** `g-hospital`, table of present value against table of costs. The cost per examination divides the price by ten years with no interest, and the next page teaches that this is not neutral. With 3.5 % the two results
become 136 and 96 EUR instead of 130 and 90: the conclusion stays. Add after the table of present value: «در @tbl-ch76-hospital سود پول را نشمردیم. با ۳٫۵ درصد، هزینه هر آزمون به حدود ۱۳۶ و ۹۶ یورو می‌رسد؛ ترتیب دو دستگاه همان می‌ماند.»

**U3** `g-hospital`, helium is absent from the total cost. Add to the definition's paragraph: «در آهنربایی که هلیم مایع مصرف می‌کند، پر کردن دوباره هم یک ردیف است؛ اینجا آن را در «سرویس» گذاشته‌ایم. قیمت هلیم را باید در روز خرید پرسید (@sec-ch25).»

**U4** `a-parts`, list item «حمل و گمرک»: the paper gives 2700 USD for the main shipment and another 1100 USD for the glue (dangerous goods), exemption 6 weeks, clearance 2 weeks (opened).
Corrected: «حدود ۲۷۰۰ دلار کرایه، ۱۱۰۰ دلار دیگر برای بسته چسب که کالای خطرناک است، ۶ هفته انتظار برای معافیت مالیاتی و ۲ هفته برای ترخیص.»

**U5** `i-company`, «۳۸ دستگاه»: the release says "sold NET 38"; and the 2026 sentence gives revenue without machines. Systems sold in the first nine months of 2026: 10 + 12 + 14 = 36 (12 and 14 from the releases, 10 from a news page). It is fair to the company to say so beside the 288.
Corrected: «در ۹ ماه اول ۲۰۲۶ شرکت ۳۶ دستگاه فروخت و درآمد آن ۱۳٫۸ میلیون دلار بود، بیش از کل ۲۰۲۵؛ زیان عملیاتی ۲۴٫۳ میلیون دلار بود [@hyperfine2026q3].»

## WISH

**S1** `a-parts`: the 2025 paper already cited calls the same machine a scanner of about 30 k$ (after its electronics were revised; what is counted is not said). It is the best real answer to «آیا این دستگاه ۱۳٬۱۵۰ یورو تمام شد؟».
Add: «همان گزارش بعدی، پس از بازسازی بخش الکترونیک، هزینه دستگاه را حدود ۳۰ هزار دلار می‌نویسد، ولی نمی‌گوید چه چیزهایی را شمرده است.»
**S2** `b-once`: one machine a month means 250 hours a month, almost two full-time people with lesson f's own 1600 hours a year. Say it once: «هر ماه یک دستگاه یعنی ۲۵۰ ساعت کار در ماه، نزدیک به دو نفر تمام‌وقت.»
**S3** `h-open`, Open Imaging: the news says that the scanner is being developed for brain imaging and does not give its regulatory status. Add: «خبر نمی‌گوید این دستگاه در کدام کشور اجازه استفاده برای بیمار دارد.» Otherwise the reader may take it as an example of selling an open machine for patients without evidence.
**S4** `i-company`: beside the fee for the file there is the yearly fee for registration of the establishment. The same notice lists it. One clause is enough: «هزینه ثبت سالانه کارخانه جداست.»

---

## Special questions, short

1. **Account.** All confirmed: 36,000; 120,000; break-even 5 / 7 / 10 / 30; −187 in month 13, back in month 21, end 120; −97; −104.5; 51,000; 60,000; exercises 2, 3, 4, 5, 8. Robustness: M1, M2. Exception: W1, W2.
2. **Missing costs:** M4, M5, S2. Guarantee of 2000 EUR is 10 % of the parts: plausible, invented, small effect. Six months of delay with the idle hours of lesson e (80 a month) cost 25,200, not 6,000 EUR; the text says so in words, which is enough.
3. **Learning.** Right: definition, 249 h, 119 h, 30,800 against 13,600 EUR, 23 % against 66 %. Hirschmann opened: 80 % for three quarters assembly, 85 % for half, 90 % for one quarter, direct labour; interruptions and model changes as stated.
4. **Hospital.** Factors 8.317 and 6.145 and equality at 8.14 % confirmed. M8, U2, U3. The 102.5 hours agree with chapter 67; its own source was not reopened.
5. **Licences.** CERN text agrees with the table (3.3, 4.1, 4.2). M6, M7, U1.
6. **Companies.** GE HealthCare 10-K 2025 opened: 13,661 / 6,964 / 8,942 / 3,436 million, single-source and rare-earth sentences correct. Hyperfine 2025 opened: every row correct. Third quarter of 2026 (same release at stocktitan.net, opened): nine-month operating loss 24.284, accumulated deficit 353.918 million; no later quarter exists yet. Nothing unfair except U5; the 288 is marked as no forecast.
7. **References.** Agree with their sources: obungoloch2023onsite, guallart-naval2025mbarara, osii_one, hirschmann1964learning, redpitaya2025gen2, gehc2026tenk, bayati2015mricost (M8), cernohlw2020 (M7), osii2026magnetrepo (last commit 27 March 2026; 16 rings; 20 to 30 min; 100 % control), schote2026reference, osii2026commons, osii2026mdrdoc, leiden2026openimaging, hartford2021hyperfine, hyperfine2025fy, hyperfine2026q3, fda2026mdufafees (28,653 and 7,163), huang2024ezymri.
   `opensourcemri2024` supports the sentence (page 3: a licence that forbids commercial use is not open source). Corrected record (Crossref):

```bibtex
@article{opensourcemri2024,
  author  = {Winter, Lukas and Periquito, Jo{\~a}o and Kolbitsch, Christoph and Pellicer-Guridi, Ruben and Nunes, Rita G. and H{\"a}uer, Martin and Broche, Lionel and O'Reilly, Tom},
  title   = {Open-source magnetic resonance imaging: Improving access, science, and education through global collaboration},
  journal = {NMR in Biomedicine},
  year    = {2024},
  volume  = {37},
  number  = {7},
  pages   = {e5052},
  doi     = {10.1002/nbm.5052},
  note    = {First online 20 November 2023; opened 2026-12-24: open copy eprints.whiterose.ac.uk/205957}
}
```

8. **Advice and people.** No sentence is investment or tax advice, and none suggests using the bench machine on people. The new legal sentences (M4) must stay general and dated. S3 closes the one opening.

## Not checked

- The SEC and Morningstar pages refused my client; the third-quarter figures come from the same release on another site. The mean price of 360,000 USD is from a search result only.
- Directive (EU) 2024/2853 was read through a page-reading tool that quotes extracts, not article by article; check articles 2, 15 and 21 before printing.
- GPL-3.0 and the list of duties under the low voltage directive and RoHS are from memory; I read only the exceptions named in M4. National law, insurance prices and Iranian rules for non-medical products were not looked for.
- `companion/ch76/test_ch76.py` was not opened and no program of the book was run; I compared with the printed expected output. The first draft was not compared line by line, so I give no verdict on what the plan calls dropped or corrected, except the learning curve and the funding round, which are right.
- The page images were seen only as two contact sheets (printed pages 18 to 41); figures 1 to 6 were read from their source files, not in print. Chapters 54, 56 and 72 were only searched.
