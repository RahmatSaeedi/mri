# Chapter 6, student review

Read once, in order, printed pages 7–52 (page numbers below are the ones printed at the foot). Guesses, self-tests and the
unfinished step were done before their answers. Numbers marked "recomputed" were checked with a short program of my own.

**Counts:** WRONG 0, MISLEADING 3, UNCLEAR 12, WISH 7.

**Verdict on the opening question.** The plastic block carried me to p. 38. The best moment is p. 37: the red pixel falls to 3 and
an unnoticed 16 becomes 19. The thread is thin on pp. 23–25 (new cable) and pp. 29–31 (another part, from last month).

**Do I believe "about 98 percent"?** The first half, yes: the pixel is real signal with more than 99 percent, I can recompute it, and
the text shows that another prior changes little. The second half (water, not resin), only partly: it rests on a chosen 10 to 1
and a printed 6.7 that I could not rebuild (M2, U1).

**The first place where I could only believe:** p. 10, $1/\sqrt{2(N-1)}$, which has no pointer to its proof (U5). The first
place where this hurt: p. 28, equation 6.15 (U8). The hardest: p. 33, Fisher information (U9).

## 1. The story in six sentences

Zohreh's plastic part may hide a wet crack, and one pixel of Niloofar's image is bright. Noise has a mean and a spread, and among a
hundred pixels a large value is ordinary. Repetition reduces independent noise but not a shared error, so Hadi removes the shared
error by alternating the sign of the signal. A magnitude image of nothing is not zero, so 45 percent of dry parts show a pixel this
bright. A second coil removes most of the outside noise, sixteen complex images are averaged, and a threshold of 10 is written down
first. The bright pixel vanishes, another stands at 18.6, a second echo favours water, and the probability of water is about 98 percent.

Breaks: (a) p. 37 forbids choosing a threshold after seeing the data, but p. 35 does exactly that (M1). (b) The crack found is 3.7
microlitres, and the smallest that matters is 4 (U4).

## 2. Lessons

| Lesson | The idea as I understood it | Question answered? | First stop or re-read | New use or repetition |
|---|---|---|---|---|
| 6.2 mean, spread | Mean says where, σ says how wide | yes | p. 10, error of $s$ | New |
| 6.3 Gaussian | Sums become bell-shaped; rare in one is common in a hundred | yes (132) | p. 13, rounding of a converter | New: daily alarm |
| 6.4 averaging | Variances add; a shared error stays | yes | p. 16, the number 96 | New: the ruler |
| 6.5 thermal noise | Resistance and temperature make noise; small sources hardly count | yes, very well | p. 17, «هر نوسان» | New: 10 and 3 nV |
| 6.6 magnitude | The length of noise is never negative | yes, best lesson | p. 21, $I_0$ | New: threshold 40 |
| 6.7 SNR | Same signal over σ; subtract two images | yes | p. 24–25, table 6.6 | Difference method: new. Table: only repeat |
| 6.8 channels | A coil without signal can cancel noise | yes, by p. 26 | p. 28, eq. 6.15 | Two channels: new. General case: only repeat |
| 6.9 likelihood | Turn the question round: which A makes these data likely | yes, with a wide curve | p. 31, 6.7 and 6.9 | Gaussian: new. Rice: only repeat |
| 6.10 bound | Second echo neither too near nor too far | yes | p. 33, eq. 6.19 | Two echoes: new. Fisher: only repeat |
| 6.11 Bayes | Count the parts, then divide | yes | p. 35, 54 percent | New: half the parts wet |
| 6.12 window | Smoothing links neighbours, a large mean gains nothing | yes | p. 39, 0.319 | New: two-pixel mean |
| 6.13 prior | A prior acts like one more reading | yes | none | New: 16 readings |

**One reading, a mean, a magnitude, an image: can I tell their noise apart?** One reading and a mean: yes. Magnitude against one
part: yes, after p. 21. The image: no. The text moves between "spread over repetitions" and "spread over pixels" without
saying so (M3, U2).

## 3. Guesses, self-tests, exercises

| Place | My answer | Result |
|---|---|---|
| p. 12, hundred readings | more than 20 percent | right |
| p. 14, two errors | 14 for the sum and the difference | right; table 6.2 is an excellent explanation |
| p. 26, factor 1 or 0.6 | 0.6, as a guess without a reason | right; the three lines of numbers gave the reason |
| p. 32, second echo | in between | right |
| p. 35, first image | about 25 percent | wrong, and the counting convinced me at once |
| Self-tests | all solved | agree with pp. 46–47 |
| Unfinished step, p. 43 | $A/\sigma=3.3$, bias $0.15\sigma$, keep it | agrees |
| Exercises 6.4, 6.5, 6.7, 6.8, 6.10, 6.11 | solved | agree |
| Exercises 6.6, 6.9, 6.12 | only by copying a formula or a table row that the lessons do not teach | see U10 |

## 4. Findings

### MISLEADING

**M1 (MISLEADING)** p. 35 against p. 37. Now (p. 35): «تصویر نخست احتمال را از ۵ درصد به ۵٫۹ درصد رساند.» and (p. 37): «اگر آن را پس از دیدن
روشن‌ترین پیکسل انتخاب کنیم، این احتمال‌ها دیگر درست نیست. نیلوفر در آغاز فصل ناخواسته همین کار را کرده بود.»
Problem: the 5.9 uses the threshold 32, which is the observed maximum. By the rule of p. 37, this 5.9 is itself not correct.
How I know: recomputed with the probability density that the brightest pixel is *exactly* 32 (dry against one pixel of 20). The
ratio is 0.97 and the result 4.9 percent. The lesson "the image says almost nothing" survives, but "raised to 5.9" does not. The
same number is in the summary, p. 43. Corrected, p. 35, ready to paste:
«با این شمارش، احتمال از ۵ به ۵٫۹ درصد می‌رسد؛ یعنی تصویر نخست تقریباً چیزی به ما نگفته است. این حساب فقط تقریبی است، چون مرز ۳۲ را
پس از دیدن تصویر برگزیدیم. اگر به جای «۳۲ یا بیشتر»، چگالی احتمال خود مقدار ۳۲ را به کار ببریم، حدود ۴٫۹ درصد به دست می‌آید. نتیجه همان است.»
Page 43: «احتمال وجود آب را تقریباً تغییر نداد و نزدیک همان ۵ درصد گذاشت.»

**M2 (MISLEADING)** p. 38, repeated on p. 43. Now: «گروه نسبت پیشین آب به رزین را، با احتیاط، ۱۰ به ۱ می‌گیرد. … روی هم، احتمال وجود آب
حدود **۹۸ درصد** است.» Problem: the text tests the 5 percent with 2 and 10 percent, but it does not test the 10 to 1, and that is the
input that matters. Recomputed with the printed 6.7: 3 to 1 gives about 95, 1 to 1 about 86 percent. A reader leaves with
"98" as if it were measured. Corrected, after the 98:
«این عدد به نسبت پیشین آب به رزین وابسته است: با نسبت ۳ به ۱ حدود ۹۵ درصد و با نسبت ۱ به ۱ حدود ۸۶ درصد می‌شد. در هر سه حالت، بریدن قطعه
تصمیم درستی است.» Page 43: «حدود ۹۸ درصد، اگر آب را از پیش ده برابر محتمل‌تر از رزین بدانیم».

**M3 (MISLEADING)** pp. 13–16, figure 6.5. Now: «انحراف معیار میانگین تصویرهای بدون جسم» and «پس از ۲۵۶ تصویر، خطای میانگین ۲٫۰ واحد است».
Problem: standard deviation of what, over what? Until here it was the spread of *repetitions* of one reading. An error that is the
same in every repetition has no spread over repetitions, so I expected 0.6. The 2.0 makes sense only as the spread over the *pixels* of the
mean image, and this is never said. Corrected, before the figure:
«در هر پیکسل، ۲۵۶ خوانش را میانگین می‌گیریم. مقدار درست همه پیکسل‌ها صفر است؛ پس انحراف معیار میان **پیکسل‌های** تصویر میانگین، اندازه
خطای باقی‌مانده است. خطایی که در همه تکرارهای یک پیکسل یکسان است، در تکرارهای آن پیکسل دیده نمی‌شود، ولی از پیکسلی به پیکسل دیگر فرق دارد
و در این سنجش دیده می‌شود.»

### UNCLEAR

**U1 (UNCLEAR)** p. 38. Now: «چگالی احتمال این خوانش با آب ۶٫۷ برابر رزین است.» Problem: this step carries the final answer, and no
distribution, signal or formula is named. With the measured 18.6 I get 7.7; only the assumed 20 gives about 6.7. Corrected:
«اگر آب باشد، سیگنال اکوی دوم باید حدود $20e^{-1.1}=6.7$ واحد باشد. چگالی رایس (معادله ۶٫۱۰) با $\sigma=2$ در ۵٫۷ حدود ۰٫۱۷ است. اگر رزین باشد،
سیگنال تقریباً صفر است و چگالی رایلی در ۵٫۷ حدود ۰٫۰۲۵ می‌شود. نسبت این دو درست‌نمایی حدود ۶٫۷ است.»
(6.7 then stands for a signal and for a ratio; say so, or print the signal with one more digit.)

**U2 (UNCLEAR)** pp. 20–24. Problem: from the same σ = 10 the chapter makes several spreads, and never puts them side by side. Then σ becomes
9.8, 10, 8, 4 and 2. I had to build this table myself. Ready to paste at the end of 6.6:

| چه چیزی را می‌سنجیم؟ (هر بخش $\sigma=10$) | انحراف معیار |
|---|---|
| یک خوانش، بخش حقیقی | $\sigma = 10$ |
| میانگین ۱۶ خوانش مستقل، بخش حقیقی | $\sigma/\sqrt{16} = 2.5$ |
| اندازه یک پیکسل خالی | $0.655\,\sigma = 6.55$ |
| اندازه یک پیکسل با سیگنال بزرگ | تقریباً $\sigma = 10$ |
| میانگین اندازه صد پیکسل خالی | $6.55/\sqrt{100} = 0.66$ |
| تفاضل دو خوانش، بخش حقیقی | $\sqrt2\,\sigma = 14.1$ |

**U3 (UNCLEAR)** p. 35. Now: «۴۵ درصد قطعه‌های خشک و ۵۴ درصد قطعه‌های آب‌دار پیکسلی به روشنی ۳۲ یا بیشتر دارند» and «به دو صورت نوشته می‌شود: … پس:».
Problem: (a) 45 is known from p. 21, 54 comes from nowhere. (b) The step to equation 6.20 needs $P(D)$, which is never written: the
denominator appears by itself. Corrected (a): «در قطعه آب‌دار، پیکسل ۲۰ واحدی خودش با احتمال ۱۶ درصد از ۳۲ می‌گذرد (توزیع رایس) و ۹۹ پیکسل خالی هم هستند:
$1-(1-0.16)(1-0.006)^{99}\approx 0.54$.»
Corrected (b): «داده $D$ یا در قطعه آب‌دار رخ می‌دهد یا در قطعه خشک (همان ۲۷ و ۴۲۸): $P(D)=P(D\mid W)P(W)+P(D\mid\overline W)P(\overline W)$. دو سو را بر $P(D)$ تقسیم کنید:»

**U4 (UNCLEAR)** p. 38. Now: «حجم آب $18.6/5=3.7$ میکرولیتر است، با انحراف معیار ۰٫۴». Problem: p. 7 says that the smallest crack that matters is
4. I asked at once: then why cut? Corrected, add: «این مقدار با ۴ میکرولیتر سازگار است: فاصله آن‌ها کمتر از یک انحراف معیار است.»

**U5 (UNCLEAR)** p. 10. Now: «خطای نسبی معمول $s$ حدود $1/\sqrt{2(N-1)}$ است.» Problem: believed only. The proof exists on p. 49, but no
pointer leads there. Corrected: add «(اثبات در بخش ۶٫۱۸)».

**U6 (UNCLEAR)** p. 16. Now: «همان مقداری که برای خطاهای مستقل … انتظار داریم: $\sqrt{2\times96/128}=1.22$». Problem: 96 is used three
sentences before its reason (100 − 4), and «یعنی $\rho=0.04$» comes without the division. Corrected order:
«میانگین ۲۵۶ تصویر نشان داد که خطای ثابت حدود ۲ است، پس واریانس آن ۴ است. از واریانس کل ۱۰۰، بخش مستقل $100-4=96$ می‌ماند و $\rho=4/100=0.04$. اگر چنین
باشد، تفاضل دو میانگین ۱۲۸تایی باید انحراف معیار $\sqrt{2\times96/128}=1.22$ داشته باشد. هادی ۱٫۲ می‌خواند.»

**U7 (UNCLEAR)** pp. 24–25, table 6.6. Problem: «نسبت مقدار سنجیده‌شده به مقدار درست» does not say which quantity (it is the SNR, not the noise). Its third
row uses eight channels and «ریشه جمع مجذورها», but channels come only in 6.8. Sixteen numbers carry one message. Corrected caption:
«نسبت **SNR** سنجیده‌شده به SNR درست؛ عدد ۱ یعنی روش درست است». Move the eight-channel row and its paragraph («خطای بزرگ ۰٫۳۲ …») to the end of 6.8.

**U8 (UNCLEAR)** p. 28, equation 6.15. Problem: a formula with $\mathbf C^{-1}$ on both sides of a fraction, only «چنین می‌دهد (بخش ۶٫۱۸)». I could check
it but not see where it comes from. Corrected, before it: «پس از سفیدسازی، نوفه همه کانال‌ها هم‌اندازه و مستقل است. پس همان
برازش یک‌ضریبی فصل ۳ کافی است: داده را بر الگوی سفیدشده $\mathbf q=\mathbf L^{-1}\mathbf s$ تصویر می‌کنیم، $\hat A=\mathbf q^T\mathbf y/(\mathbf q^T\mathbf q)$ با $\mathbf y=\mathbf L^{-1}\mathbf x$. با برگشت به $\mathbf x$:»

**U9 (UNCLEAR)** p. 33, equation 6.19. Now: «هر چه سیگنال با تغییر θ بیشتر تغییر کند، داده اطلاعات بیشتری درباره آن دارد.» Problem: the square, the sum and the
$1/\sigma^2$ are not motivated. One reading is enough to see all three. Corrected, before the formula:
«با یک خوانش آغاز کنید. اگر خوانش به اندازه $\sigma$ خطا داشته باشد، $\theta$ به اندازه $\sigma/|ds/d\theta|$ خطا می‌گیرد. وارون واریانس آن $(ds/d\theta)^2/\sigma^2$ است. مانند
وزن‌های درس پیش، وارون واریانس خوانش‌های مستقل با هم جمع می‌شود:»

**U10 (UNCLEAR)** pp. 44–45, table 6.11, exercises 6.9 and 6.12. Problem: «نمایی»، «پواسون» and «کی، ۸ کانال» appear for the first time in the *summary*; I
learned nothing from their rows. Corrected: keep only uniform, Gaussian, Rayleigh and Rice, and give the 3.94σ inside exercise 6.9.

**U11 (UNCLEAR)** pp. 37–38. Now: «پس از آن بزرگ‌ترین مقدار فقط ۵٫۷ است» and, on the next page, «در اکوی دوم، همین پیکسل ۵٫۷ واحد است». Problem: the same number
for two things. I turned back to see whether it was the same pixel. Corrected, p. 37: «و هیچ پیکسل دیگری به ۶ نمی‌رسد»; keep 5.7 for the echo.

**U12 (UNCLEAR)** p. 21. Now: «پس زمینه تصویر همان است که از نوفه انتظار داریم.» Problem: I read «پس‌زمینه» (background) and lost the "therefore".
Corrected: «بنابراین زمینه تصویر همان است که از نوفه انتظار داریم.»

### WISH

**S1 (WISH)** p. 26. The 40 percent of p. 18 is promised («وقت حذف آن است») and then not closed. Add: «از ۱۰۰ واحد واریانس، ۴۰ واحد بیرونی بود؛ ۳۶ واحد آن حذف شد.»

**S2 (WISH)** p. 31. Now: «ریشه میانگین مجذور خطای دو روش تقریباً برابر است، ۶٫۷ و ۶٫۹.» Which is which? Corrected: «۶٫۷ برای میانگین ساده و ۶٫۹ برای بیشینه درست‌نمایی».

**S3 (WISH)** p. 36, figure 6.13. 50 of 81 is 62 percent, not the printed 61. The unrounded 31.3 gives 61. Corrected: «حدود ۶۱ درصد (پیش از گرد کردن: ۵۰ از ۸۱٫۳)».

**S4 (WISH)** p. 39. $0.319\,\sigma$ cannot be got from the lines before it. Add: «در جمع ۹ پیکسل، هفت پیکسل میانی ضریب ۱ می‌گیرند، دو پیکسل
لبه ضریب ۳/۴ و دو همسایه بیرونی ضریب ۱/۴: $\sqrt{7+2(9/16)+2(1/16)}/9=0.319$.»

**S5 (WISH)** Figures before their words: p. 37 (figure 6.14 stands directly under «نتیجه») and p. 15 (figure 6.5 directly under «عددهای هادی», two pages after its
mention). One sentence before figure 6.14: «شانزده تصویر گرفته شد. نخست به کادر قرمز نگاه کنید، سپس به کادر سبز.»

**S6 (WISH)** p. 41, figure 6.16. The peak of the combined curve has a tick but no number. Print 14.8.

**S7 (WISH)** pp. 7 and 29. The title in this print says «تخمین», the text says «برآورد». (The chapter source already has the new title.) The definition on
p. 29 should follow: «در **برآورد** (estimation)، از داده‌های دارای نوفه …».

## 5. Derivation lines I could not get from the line before

p. 10 $1/\sqrt{2(N-1)}$ (U5); p. 16 the 96 (U6); p. 21 mean 1.25σ and spread 0.655σ (stated only; one integral by parts would do);
p. 28 eq. 6.15 (U8); p. 33 eq. 6.19 (U9); p. 35 54 percent and the denominator (U3); p. 38 6.7 (U1); p. 39 0.319 (S4). In 6.18: the thermal-noise
proof needs a transmission line and its characteristic impedance, which I have not met.

**From likelihood to Bayes.** The two are far apart (p. 30 to p. 35), with the Cramér–Rao lesson between them. Page 30 says well
that likelihood is not the probability of A. But on p. 35 the word likelihood does not return, so I did not see that $P(D\mid W)$ is the same thing. It
comes back only on p. 38, inside the hardest sentence. One sentence on p. 35 repairs it:
«$P(D\mid W)$ همان درست‌نمایی درس بیشینه درست‌نمایی است: احتمال داده، اگر فرض درست باشد. قاعده بیز آن را با دانش پیشین به احتمال خود فرض تبدیل می‌کند.»

## 6. Words and symbols used before they are explained

«تصویر اندازه» (p. 7, explained p. 20); $h$ and $f$ (p. 17); «بار تطبیق‌شده» (p. 19); «ردیف هشت کاناله» (p. 24); «نقشه حساسیت» (p. 28);
«فانتوم» (p. 25); exponential, Poisson and chi distributions (p. 44).

## 7. Numbers that hide the idea, and what I could lose

Too many numbers: p. 16 (first paragraph), p. 25 (table 6.6), p. 34 (the four bullets), pp. 37–38 (table 6.8 to 98 percent, about forty numbers).
On p. 38 two lines would help: "real signal: 99.3 percent" and "if real, water: 98.5 percent", then the product.

| Passage | Length (pages) | Cut or move |
|---|---|---|
| p. 13, rounding error and the warning box | 0.4 | move to chapter 36; keep one sentence |
| p. 17, «ضریب ۴ به قرارداد …»; p. 19, noise figure box | 0.3 | move to chapter 34, with exercise 6.6 |
| p. 25, eight channels and the measured percentages | 0.3 | shorten |
| pp. 27–28, Cholesky and the general formula | 1.2 | move to a supplementary lesson; the story needs only $w=0.6$ |
| p. 31, table 6.7 and its paragraph | 0.3 | shorten to two sentences |
| pp. 33–34, Fisher information and the four bullets | 0.9 | move to a supplementary lesson; the two-echo error is enough for the story |
| pp. 42–43, example 6.2 | 0.6 | cut to the last echo and two table rows |
| pp. 44–45, table 6.11 | 0.3 | cut three rows |
| p. 51, program code | 0.3 | cut |

Together about 4.6 of 46 pages; about 2.1 of these move inside the chapter. Do not cut: table 6.2, figure 6.7, the three lines with $w$, the
count of a thousand parts, «اگر پیکسلی از آستانه نمی‌گذشت». Repetition was not a problem. Too thin: the step to 98 percent.

## 8. Where I would have stopped

Page 28, after equation 6.15: the crack was already served by $w=0.6$, and then a matrix formula, a phased array and a box of conditions follow. Second
place: p. 34, the four bullets. I never wanted to stop in 6.6 or 6.11.

## 9. The ten changes that would help most, in order

1. M1: make p. 35 obey the rule of p. 37. 2. U1: show the two densities behind 6.7. 3. M2: show how 98 percent depends on the 10 to 1.
4. M3: say "spread over pixels". 5. U2: the table of spreads. 6. U3: the 54 percent, the denominator, and "this is the likelihood".
7. Move Cholesky and Fisher to supplementary lessons (with U8 and U9). 8. U7: name the SNR in table 6.6 and move the eight-channel row.
9. U6: the order of the 96. 10. U4 and U11: 3.7 against 4, and the double 5.7.

## 10. What I could not check

- The citations and what they are said to show (pp. 25, 28, 29, 42, 51), and the simulated tables 6.6 and 6.9 (not repeated).
- The proof of thermal noise, and that the function $G(u)$ determines a distribution: believed.
- The recomputed 4.9 percent (M1) and the 95 and 86 percent (M2) are my own; the expert should confirm them.
- I saw the first lines of the chapter source by accident (title and first paragraph) while checking file dates. The print has the
  older title, so other sentences may also have changed since. I did not read the plan or the other reviews.
