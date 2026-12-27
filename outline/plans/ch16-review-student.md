# Chapter 16, review by the student

Read: images p08 to p49 (printed pages 7 to 48), once, in order. Page numbers below are the **printed** ones.
Not read: plan, sources, other reviews, companion code. After reading I recalculated some printed numbers from the
chapter's own equations and data (Tables 16.12, 16.16); where I did, it is said.

**Counts:** WRONG 0, MISLEADING 4, UNCLEAR 10, WISH 5.

## The three questions of the coordinator

**1. Could I choose TR, TE, TI and angle for a new pair without the text? Partly: TE and TI yes, TR and angle no.**
My trial pair: A with T1 600, T2 50; B with T1 900, T2 70 ms; equal water; 3 T; closed book, then checked by calculation.

| Choice | What I could do | Checked |
|---|---|---|
| TE for T2 contrast | Eq. 16.4: 59 ms, TR "several T1" | right |
| TI to null A | 600 ln 2 = 416 ms, less with a short TR | right |
| TR for T1 contrast | "near T1" (Table 16.2), "shorter in fixed time": I guessed 400 to 500 | best is about 340; the chapter gives only the result 380 for one pair |
| Angle, TR = 10 | "larger than the Ernst angle" (10.4° and 8.5°): I guessed 15 to 20 | 16.3°; the chapter gives only 16.6° for one pair |

The chapter gives the criterion and one numerical result, not a rule or a worked case. See U1: two short rules close the gap.
The last sentence of the core («آنچه منتقل می‌شود روش انتخاب است», p. 33) promises a method that is never written down.

**2. Leftover transverse magnetization.** Why it is a problem: **yes**. "The gradient spreads but does not destroy", the
drop of the difference from 0.0085 to 0.0007, and "the extra signal depends on T2 and is larger in grey" are the best
passage of the chapter. Why a constant phase step does not help: yes ("like a frequency error"). Why a growing step does:
**only half**. I believed that the shares cancel, but not why the signal is still the same in every period, nor why 117
is good and 120 bad. Both are answered on p. 43, and p. 21 does not send me there. See U2.

**3. Do 15 figures and the names stay distinguishable?** The figures: **yes**; each has one job. Weak ones are 16.9 and
16.13 (U5, U8). The names: **no**. I met FLAIR, MPRAGE, TSE, STIR, Dixon, EPI, bSSFP, TRAPS and EPG, plus SE, GRE and IR
in the title only. After p. 26 I mixed up STIR and FLAIR (both are inversion). No figure of the 15 shows a sequence in time,
and no table puts the names side by side. See U3.

## What I answered before opening the answers

| Page | My answer | Result |
|---|---|---|
| 9, guess | longer TE | right |
| 11 | TR sets T1, TE sets T2; opposite signs; yes, TE is short | right |
| 13 | 5; more repeats; 76.6 ms | right |
| 16, test | 263 ms; starts less negative; inflow, second cause not found | 2.5 of 3 |
| 16, guess | larger, because the Ernst angle of grey is smaller still | right |
| 18 | water; both signals rise; √2 | right |
| 20, test | interval × lines; both approach the steady state; sooner | right |
| 20, guess | no, the vectors are still there | right |
| 22 | wrong phase from line to line; same as a frequency offset; no | right |
| 25 | centre line's echo; stored along z; less | right |
| 27 | Dixon; field error near air; 2.30 ms | right |
| 29 | spin echo; less variation inside a voxel; double TE | right |
| 33, 35, 37 | all | right |
| Exercises | 1, 3 to 11 done; **2 could not be done** | see M4 |

The self-tests are mostly recall. Only p. 13 no. 3 and p. 18 no. 3 use a new case.

## MISLEADING

**M1.** p. 14, under Eq. 16.5. Now: «$q=0.95$ یعنی ۹۵ درصد مغناطش وارونه شده است.»
Problem: if 95 % is inverted and 5 % is not, the net value is −0.90, not −0.95. How I know: the equation gives
$M_z=-q\times$(value before the pulse), so q is the ratio of the sizes. I first calculated with −0.90.
Corrected: «$q$ می‌گوید مغناطش طولی درست پس از پالس چه کسری از مقدار پیش از پالس است، با علامت منفی. در وارونگی کامل $q=1$ است. با $q=0.95$، مقدار $M$ به $-0.95M$ می‌رسد.»

**M2.** Tables 16.4 (p. 15) and the «۴۳ درصد مایع» of p. 13. The numbers do not follow from the equations given.
How I know: with the data of Tables 16.12 and 16.16, Eq. 16.1 at 9000/100 gives fluid 0.831 (printed 0.719), lesion 0.356 (0.343),
white 0.201 (0.205). At 4000/100 the mixed pixel comes to 38 % fluid, not 43 %. With Eq. 16.5 the cavity of p. 15 gives
0.15 of white matter, not 0.11. I suspect the tables use the train of 120° pulses, which comes only on p. 23; I could not
confirm it from the text. A reader who checks will think the equation is wrong.
If that is the cause, add below Table 16.4: «این عددها برای قطاری از پالس‌های ۱۲۰ درجه حساب شده‌اند که در درس قطار اکوها می‌آید. به همین دلیل با معادله 16.1 کمی فرق دارند؛ در مایع این فرق از همه بیشتر است.» Put the same half sentence at the 43 percent. If it is not the cause, recalculate.

**M3.** p. 19 to 20. Table 16.5 gives grey 0.0238 at 900 ms; the bullet on p. 20 gives grey «۰٫۰۲۲» for the same image.
Problem: the table is "without T2* decay" and the bullet evidently with it, but the bullet does not say so. The point of
the bullet is that lesion (0.023) and grey are alike, so the reader compares with 0.0238 and is lost.
Corrected (if that is the reason): «با احتساب افت $T_2^*$، سیگنال ضایعه ۰٫۰۲۳ و خاکستری ۰٫۰۲۲ است.»

**M4.** p. 39, Exercise 16.2 asks for the null time of fat at 7 T. The answer uses T1 = 580 ms, which I found nowhere in
the chapter; Table 16.12 has 50 mT, 1.5 T and 3 T only. The exercise cannot be solved.
Corrected: «زمان صفر چربی را در ۱٫۵ و ۷ تسلا بیابید ($T_R$ طولانی). در ۷ تسلا $T_1$ چربی را ۵۸۰ میلی‌ثانیه بگیرید.»

## UNCLEAR

**U1. The method of choice is missing.** Pages 12, 16 and 33. For two tissues with equal water and T1 not far apart, the
chapter's own equations give short rules. I checked them numerically: for white and grey with equal water they give 1048 ms and
13.6°, and the text says 1050 and 13.7.
Ready to paste at the end of the core (p. 33), before «ایده اصلی»:

> **برای یک جفت تازه.** اول $T_1$، $T_2$ و آب دو بافت را بنویسید و ببینید کدام تفاوت بزرگ‌تر است.
>
> 1. **تفاوت $T_2$:** $T_R$ را چند برابر $T_1$ بلندتر بگیرید و $T_E$ را از معادله 16.4 حساب کنید.
> 2. **تفاوت $T_1$ در اکوی اسپینی:** $T_E$ را کوتاه بگیرید. برای یک بار اندازه‌گیری، بهترین $T_R$ میان دو $T_1$ است؛ در زمان ثابت، حدود نصف آن.
> 3. **تفاوت $T_1$ در اکوی گرادیانی با $T_R$ کوتاه:** از حدود ۱٫۷ برابر زاویه ارنست آغاز کنید.
> 4. **خاموش کردن یک بافت:** $T_I$ را از معادله 16.12 حساب کنید.
>
> قاعده‌های ۲ و ۳ برای آب برابر و $T_1$های نزدیک‌اند. اگر آب دو بافت فرق دارد، این‌ها فقط نقطه آغازند: دو سیگنال را حساب کنید، زمان‌ها را کمی تغییر دهید و علامت تفاوت را وارسی کنید.

Then one exercise with a new pair (mine above works: TE 59, TI 416, TR about 340, angle about 16°).
Warning to keep: with unequal water the shift is real (white and grey: 380 instead of about 530).

**U2.** p. 21, «سهم دوره‌های مختلف با فازهای پراکنده جمع می‌شود». The decisive step is only asserted.
Add after it: «این اختلاف فاز فقط به سن مسیر وابسته است، نه به شماره پالس. پس سیگنال هر دوره با دوره قبل یکی می‌ماند، ولی سهم مسیرهای ۱، ۲ و ۳ دوره‌ای به اندازه $\varphi_0$، $4\varphi_0$ و $9\varphi_0$ می‌چرخد. با ۱۲۰ درجه این فازها فقط ۱۲۰ یا صفرند و جمعشان بزرگ می‌ماند. با ۱۱۷ درجه پراکنده‌اند. اثبات در بخش اشتقاق‌های کلیدی است.»

**U3. No sequence is shown in time, and the names are never put side by side.** Before p. 14 I needed one drawing with
rows for spin echo, inversion (FLAIR), MPRAGE and the echo train: pulses, TI, TE, TR, readout. «قطار» is used on p. 13
and 14 and explained on p. 23. Also paste a table at the start of p. 30:

| نام | آماده‌سازی | خوانش | برای چه |
|---|---|---|---|
| FLAIR | وارونگی، صفر مایع | قطار اکو | ضایعه کنار مایع |
| STIR | وارونگی، صفر چربی | معمولاً قطار اکو | حذف چربی، بدون نیاز به بسامد |
| MPRAGE | وارونگی | پالس‌های کوچک | مرز سفید و خاکستری |
| اکوی اسپینی توربو | ندارد | قطار اکو | وزن $T_2$ سریع |
| اکوی گرادیانی | ندارد | یک اکو | خون مانده و آهن |
| اکوپلنار | هر کدام | یک قطار گرادیانی | سرعت |
| متعادل | ندارد | مغناطش باقی‌مانده حفظ می‌شود | مایع روشن |

SE, GRE, IR and bSSFP stand in the chapter title and are never tied to the Persian names in the text.

**U4. The data come 23 pages late.** Table 16.12 (T1, T2) is on p. 32 and the water contents on p. 44, but I needed them
from p. 12 on (grey matter has no numbers at all when Fig. 16.4 appears). Move the 3 T values with a water column to
lesson 16.2; leave the comparison of fields on p. 32.

**U5.** p. 24, Fig. 16.9. The dashed line and the dotted lines are not explained, and the figure does not show the stored
part joining echo 2, which is the whole answer to «چرا اکوی دوم بزرگ‌تر است؟». Add to the caption: «خط‌چین، بخشی است که پالس آن را تغییر نداده است. پالس سوم خط افقی را هم به صفحه عرضی برمی‌گرداند و این بخش در اکوی ۲ به اکوی اسپینی می‌پیوندد.» An arrow from the end of the blue line to the start of the last line would do more.

**U6.** p. 23, Table 16.7. (a) 1.21 pixels with no decay is unexplained; I expected 1. (b) Four rows are "from the centre
outwards", where the centre is echo 1 and the effective echo time 10 ms; the text above has just put the centre at echo 10. Which row is
Nilufar's image? Add: «حتی بدون افت، ثبت محدود فضای $k$ به هر نقطه پهنای ۱٫۲۱ پیکسل می‌دهد. خواندن از وسط به بیرون $T_E$ مؤثر را ۱۰ میلی‌ثانیه می‌کند؛ برای وزن $T_2$، ترتیب ردیف آخر نزدیک‌تر است.»

**U7.** p. 14. Fig. 16.5 says 2461 "with TR = 9000"; Table 16.3 says 2481 for TR = 9000 and 2462 with the train. Say in the
caption that the train of 170 ms is included, and print one number. The curve of fluid starts at about −0.77, not −1, while the
caption says «وارونگی کامل»; the reason comes only after the figure. Also Eq. 16.5 is not derived. Add before it: «درست پیش از وارونگی، مغناطش به $M_0(1-e^{-(T_R-T_I-T_\text{train})/T_1})$ رسیده است، چون پس از قطار از صفر آغاز کرده بود. پالس آن را در $-q$ ضرب می‌کند.»

**U8.** p. 31, Fig. 16.13 stands before its text. «زمان‌های بالینی» has no numbers, neither in the picture nor in the
caption, so I could not say what the lower left picture proves. Give TR and TE there, and one sentence in the text: in this picture which two tubes cannot be told apart.

**U9.** p. 9, Eq. 16.1 «حل معادله بلوخ … چنین است»: the first place where I could only believe. The derivation exists
(p. 42) but nothing points to it. Same for Eq. 16.7. Add: «(اشتقاق در پایان فصل)». Eqs. 16.4 and 16.10 have no derivation anywhere; for 16.4 one line is enough: «مشتق $e^{-T_E/T_{2A}}-e^{-T_E/T_{2B}}$ را برابر صفر بگذارید.»

**U10.** p. 30, Table 16.10. The gradient echo with TR 600 and 60° appears without a reason, although lesson 16.5 was about
choosing the angle. Bold numbers in Table 16.11 are not explained. Caption: «عدد پررنگ، تصویری است که برای آن جفت به کار می‌رود.»

## WISH

- **S1.** p. 12, κ: the values 28 and 227 for other receivers hide the idea; one sentence «$\kappa$ یعنی کیفیت گیرنده و میدان» first, and the other two numbers to p. 44.
- **S2.** p. 11, «زمان هر دو تقریباً یکسان است»: 2 × 380 is 13 % longer than 670. The conclusion holds (I get about 13 % more contrast to noise after correcting for time); say so.
- **S3.** p. 26, methods: four definitions in a row without a picture of the vectors for water excitation, which is the nicest of them.
- **S4.** p. 38, Example 16.2 asks about grey **and** lesion, and answers grey only, then concludes about the lesion. By Eq. 16.5 with q = 1 and no train the lesion is 0.59 against 0.70.
- **S5.** «جذر» on p. 12 and 38; the book's word is «ریشه دوم».

## The course of reading

- **Story in six sentences.** Three images of one lesion disagree. Signal is a product of water, recovery and decay, which can cancel.
  In limited time, contrast over noise decides. Inversion silences fluid; small pulses are fast but need preparation and spoiling.
  Echo trains save time, fat needs its own method, gradient echo sees iron. MPRAGE and FLAIR solve the four pairs at 3 T; at 50 mT one inversion on the negative side does it.
- **Does the opening question carry?** Yes, to the last core lesson, and the answer to Hadi is satisfying. The thread is thinnest in 16.9 and 16.10,
  where the four pairs are not mentioned. The negative-side trick at 50 mT is the best surprise of the chapter.
- **First place I could only believe:** Eq. 16.1, p. 9.
- **Figures before words:** good in general; 16.5 and 16.13 come before what explains them.
- **Numbers hide the idea:** p. 12 (κ), p. 19 (Table 16.5 and three more differences below it), p. 30.
- **Too dense:** p. 23 to 24 (echo train, blurring, energy, EPG, TRAPS, fat in two pages; TRAPS can go or be one clause). **Too thin:** choice of angle; why TR is 9000 in FLAIR; echo-planar contrast.
- **Where I would have stopped:** p. 23, at the list of three parts of EPG. A second time at p. 36 to 37, where drug regulation replaces physics.

## Ten changes that help most, in order

1. The method for a new pair, with one exercise (U1). 2. Tissue data in the first lesson (U4). 3. One timing figure and the table of names (U3).
4. Why the growing phase works, in the lesson itself (U2). 5. Agreement of Table 16.4 and the 43 percent with the equations (M2).
6. Meaning of q (M1) and one step to Eq. 16.5 (U7). 7. Fig. 16.9 (U5). 8. Grey 0.0238 against 0.022 (M3) and T1 at 7 T (M4).
9. Table 16.7 (U6). 10. Pointers to the derivations (U9).

## Not checked

Sources and citations; T2* values, Fig. 16.8, the sphere table, the RF field values and the bench contrast-to-noise values; the cause of M2 and M3 (inferred,
not seen in the program); whether the drug statements are current; language in detail.
