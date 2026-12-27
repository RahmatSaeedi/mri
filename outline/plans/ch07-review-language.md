# Chapter 7, review of the Persian editor

**Counts:** 9 WRONG, 25 MISLEADING, 21 UNCLEAR, 2 WISH; 57 rows.

`main` is `chapters/07-classical-em-maxwell.qmd`; `a:43` is line 43 of `chapters/07/_07-a-charge.qmd`, and so on for `b` to
`n` and `z`. Text after «Corrected» is ready to paste; where a row gives part of a sentence, the rest stays, with its
references. Page numbers are the printed ones.

**General judgement.** Natural, short, clear Persian. The scenes (the two loops, the balloon, the ECG, the swapped cables,
Maryam's puzzle), the guess boxes and the marked hill comparison work and should stay. The faults form five families:
«می‌گردد» for a field whose lines are closed; «هادی» after «حلقه», which reads as "conducting"; noun chains without ezafe;
headings and summary cells that do not name their quantity; a condition or a point in space that was left out.

## WRONG

**1 (WRONG)** e:59. Now: «در لبه گیرنده $z/R=0.1$ است و خطای میدان حدود ۱۱۵ قسمت در میلیون می‌شود.» Problem: the receiver lies in the mid-plane, so at its edge $z=0$ and $\rho=0.1R$. The box at e:76 says so itself and gives 43 ppm for the same place. Corrected: «روی محور، در ۱ سانتی‌متری وسط، $z/R=0.1$ است و میدان حدود ۱۱۵ قسمت در میلیون ([ppm]{.ltr}) از میدان وسط کمتر است. لبه گیرنده در صفحه وسط است، نه روی محور؛ انحراف میدان در آن‌جا از این هم کمتر است. @tbl-ch07-pair عدد روی محور را با فاصله‌های دیگر مقایسه می‌کند.»

**2 (WRONG)** z:115, answer 11. Now: «فاصله‌ها چند هزار برابر کوچک‌تر از طول موج است.» Problem: 110 m divided by 0.15 m is about 730, not several thousand; also «برابر کوچک‌تر» is not a defined operation. Corrected: «شعاع سیم‌پیچ، ۱۵ سانتی‌متر، حدود یک‌هفتصدم طول موج است. پس قانون بیو–ساوار در هر لحظه، همراه با قانون فارادی، کافی است.»

**3 (WRONG)** j:30. Now: «جریان هیچ‌جا انباشته نمی‌شود. ولی بار روی صفحه خازن انباشته می‌شود.» Problem: a current cannot accumulate; what $\nabla\cdot\mathbf J=0$ forbids is the accumulation of charge. The contrast with the next sentence is lost. Corrected: «…، پس از این صورت نتیجه می‌شود $\nabla\cdot\mathbf J=0$، یعنی بار در هیچ نقطه‌ای انباشته نمی‌شود. ولی روی صفحه خازن بار انباشته می‌شود. پایستگی بار، رابطه دیگری می‌خواهد:»

**4 (WRONG)** h:27. Now: «نسبت $L/R$ … فقط زمان رسیدن جریان به مقدار نهایی را با **ولتاژ ثابت** نشان می‌دهد و حد سرعت نیست.» Problem: after $L/R$ the current is at 63 per cent, not at its final value. Corrected: «نسبت $L/R$، که این‌جا ۳ میلی‌ثانیه است، **ثابت زمانی** سیم‌پیچ است: اگر ولتاژ منبع ثابت بماند، جریان پس از این زمان به ۶۳ درصد مقدار نهایی خود می‌رسد. این نسبت حد آهنگ تغییر جریان را تعیین نمی‌کند، چون ولتاژ منبع را می‌توان بزرگ‌تر گرفت.»

**5 (WRONG)** a:23, caption 7.2. Now: «جابه‌جایی روی یک کمان کاری ندارد؛ فقط تغییر فاصله کار می‌خواهد.» Problem: «کار می‌خواهد» says that we must do the work; the label in the same figure says «میدان کار انجام می‌دهد». «کاری ندارد» also means "is easy". Corrected: «میدان بار مثبت رو به بیرون است و اندازه آن در فاصله دو برابر، یک‌چهارم می‌شود. در جابه‌جایی روی کمان، کار میدان صفر است؛ میدان فقط هنگام تغییر فاصله کار انجام می‌دهد.»

**6 (WRONG)** b:75. Now: «خط‌های میدان الکتریکی از بار مثبت آغاز می‌شوند و به بار منفی پایان می‌یابند.» Problem: untrue for the induced electric field of this chapter, whose lines are closed (g:22, figures 7.14 and 7.15). Corrected: «این نخستین معادله از چهار معادله ماکسول است: خط‌های میدان الکتریکی فقط در بار مثبت آغاز می‌شوند و فقط در بار منفی پایان می‌یابند. در جایی که بار نیست، هیچ خطی آغاز یا پایان ندارد.»

**7 (WRONG)** i:57. Now: «مغناطش آن … با بسامد $\omega$ می‌چرخد.» Problem: $\omega$ is the angular frequency, a factor $2\pi$. Corrected: «مغناطش آن پس از پالس $M=1.641\times10^{-4}$ آمپر بر متر است و با بسامد زاویه‌ای $\omega$ حرکت تقدیمی دارد.»

**8 (WRONG)** k:45. Now: «حل کامل معادله‌ها میدان روی محور را فقط در یک ضریب ضرب می‌کند.» Problem: a solution does not multiply a field, and «فقط» is untrue: the phase changes too (z:172, factor $(1-ikr)e^{ikr}$). @eq-ch07-retarded is a ratio of amplitudes. Corrected: «اگر جریان در همه جای حلقه یکسان باشد، از حل کامل معادله‌ها نسبت دامنه واقعی میدان روی محور به دامنه‌ای که قانون بیو–ساوار می‌دهد به دست می‌آید (@sec-ch07-derivations):»

**9 (WRONG)** c:41, heading. Now: «حلقه در میدان می‌چرخد». Problem: the loop does not go round; a torque acts on it, and it is zero when $\mathbf m$ is along $\mathbf B$. In this book «می‌چرخد» is precession. Corrected: «گشتاور نیروی وارد بر حلقه جریان»

## MISLEADING

**10 (MISLEADING)** main:3 and e:33, e:82. The text never says that the two currents have the same direction; with opposite directions the field in the middle is zero (e:89). «هم‌جریان» in the key idea says only "with the same current". Corrected, main:3: «از هر دو حلقه بزرگ جریانی متناوب با دامنه ۱۰ میلی‌آمپر، در یک جهت، می‌گذرد.» e:33: «این چیدمان، دو حلقه هم‌محور با جریان‌های برابر و هم‌جهت در فاصله‌ای برابر با شعاع، **جفت هلمهولتس** ([Helmholtz pair]{.ltr}) نام دارد.» e:82: «اگر دو حلقه یکسان و هم‌محور جریان‌های برابر و هم‌جهت داشته باشند و فاصله آن‌ها برابر شعاعشان باشد، مشتق دوم میدان در وسط صفر است و نخستین جمله تغییر میدان روی محور با توان چهارم فاصله از وسط متناسب است.»

**11 (MISLEADING)** f:7, f:58, g:22, l:29, l:31, m:15. Now: «میدان به دور سیم می‌گردد»؛ «میدانی الکتریکی … که به دور شار متغیر می‌گردد»؛ «$\mathbf A$ به دور آن می‌گردد». Problem: reads as a field that rotates in time. This book has real rotating fields ($B_1$). Corrected:
- f:7: «از قانون بیو–ساوار به دست می‌آید که خط‌های میدان، دایره‌هایی به مرکز سیم‌اند و اندازه میدان در فاصله $r$ از سیم برابر است با $\mu_0I/2\pi r$ (تمرین‌ها).»
- f:58: «خط‌های میدان هر تکه سیم نیز حلقه‌هایی بسته به دور امتداد آن تکه‌اند.»
- g:22: «میدان مغناطیسی متغیر، میدانی الکتریکی به وجود می‌آورد که خط‌های آن حلقه‌هایی بسته به دور شار متغیرند.»
- l:29: «بیرون سیملوله، خط‌های $\mathbf A$ دایره‌هایی به دور محور آن‌اند.»
- l:31: «میدان مغناطیسی فقط درون سیملوله است، ولی پتانسیل برداری و میدان الکتریکی القایی بیرون آن هم هستند: خط‌های آن‌ها دایره‌هایی به دور محورند و اندازه آن‌ها با وارون فاصله از محور متناسب است.»
- m:15: «خط‌های میدان الکتریکی القایی در استوانه بافت، دایره‌هایی به دور محورند و اندازه میدان با فاصله از محور زیاد می‌شود؛ پس توان گرمایی در لبه بیشترین است.»

**12 (MISLEADING)** «هادی» after a noun of apparatus reads as "conducting" (settled rule). Worst: b:89 «در حلقه‌های هادی بارها حرکت می‌کنند» and a:51 «در حلقه کوچک هادی باتری و بار ساکنی نیست». Corrected:
- a:51: «در حلقه کوچکی که هادی گذاشته است، نه باتری هست و نه بار ساکن. اگر میان دو سر آن ولتاژی هست، باید میدان الکتریکی دیگری در کار باشد که از بار ساکن پدید نیامده است.»
- b:89: «تا این‌جا بارها ساکن بودند. در سیم حلقه‌ها بار حرکت می‌کند، و میدان مغناطیسی به بار متحرک نیروی دیگری وارد می‌کند.» («نیروی دیگری هم می‌شناسد» is a nickname.)
- c:69: «میدان مغناطیسی به سیم حامل جریان نیرو وارد می‌کند. جریان نیز به نوبه خود میدان مغناطیسی می‌سازد. میدان دو حلقه بزرگ چقدر است؟»
- d:38: «میدان یک حلقه بزرگ در محل گیرنده»؛ e:43: «برای دو حلقه آزمایش:»؛ g:7: «میان دو حلقه بزرگ آزمایش»؛ g:36: «ولتاژ دو سر حلقه گیرنده»؛ g:90: «مولد جریان برای این کار چه ولتاژی باید بدهد؟»؛ h:64: «ولتاژ لازم مولد جریان»؛ k:3 and k:43: «دو حلقه بزرگ»؛ n:55: «هر یک از دو حلقه بزرگ اکنون سه دور دارد».

**13 (MISLEADING)** g:76. Now: «کار میدان الکتریکی در یک دور دیگر صفر نیست». Problem: read first as "in another turn it is not zero". Corrected: «پس هرگاه میدان مغناطیسی با زمان تغییر کند، کار میدان الکتریکی روی یک مسیر بسته دیگر لزوماً صفر نیست، و پتانسیل الکتریکی درس نخست به‌تنهایی برای توصیف این میدان کافی نیست. میدان الکتریکی القایی در هر رسانایی، از جمله بدنه آهنربا، جریان گردابی به راه می‌اندازد؛ موضوع @sec-ch08.»

**14 (MISLEADING)** z:216, a sentence about safety. Now: «معیار ایمنی هیچ بیماری نیست». Problem: «بیماری» reads as "disease". Corrected: «مثال نوار قلب و تخمین SAR فقط مرتبه بزرگی را نشان می‌دهد و نباید با آن درباره ایمنی یک بیمار تصمیم گرفت.»

**15 (MISLEADING)** c:59 (key idea), g:12. Now: «مؤلفه عمود بر سیم میدان مغناطیسی»؛ «مؤلفه عمود بر سطح میدان». Problem: without an ezafe mark this is "perpendicular to the wire of the magnetic field", "to the surface of the field". Corrected, c:59: «اندازه نیروی مغناطیسی وارد بر سیم راست در میدان یکنواخت برابر است با حاصل‌ضرب جریان، طول سیم و آن مؤلفه از میدان مغناطیسی که بر سیم عمود است؛ این نیرو هم بر سیم و هم بر میدان عمود است.» g:12: «مؤلفه‌ای از میدان که بر سطح عمود است، ضرب در مساحت.»

**16 (MISLEADING)** f:5, heading. Now: «گردش میدان جریان را می‌شمارد». Problem: read as «گردش میدان جریان»; «می‌شمارد» is a picture word in a heading. Corrected: «قانون آمپر: رابطه گردش میدان مغناطیسی با جریان»

**17 (MISLEADING)** k:66, caption of table 7.3. Now: «طول موج را با ابعاد دستگاه مقایسه کنید، نه با یک بسامد ثابت.» Problem: a wavelength cannot be compared with a frequency. Corrected: «قانون کافی برای هر بخش دستگاه. معیار، نسبت ابعاد دستگاه به طول موج است؛ هیچ بسامدی به‌تنهایی مرز شبه‌ایستایی نیست.»

**18 (MISLEADING)** d:36 (caption), d:73 (key idea). Now: «بر خط دید آن عمود است». Problem: «خط دید» is a nickname that the lesson never defines; the text has $\mathbf r$. Corrected, d:36: «میدان هر تکه سیم بر خطی که آن تکه را به نقطه وصل می‌کند عمود است و در جمع فقط مؤلفه موازی محور می‌ماند.» d:73: «میدان مغناطیسی هر تکه سیم هم بر آن تکه و هم بر خط میان تکه و نقطه عمود است؛ میدان روی محور حلقه‌ای به شعاع $R$، در فاصله $z$ از مرکز، برابر است با $\mu_0IR^2/2(R^2+z^2)^{3/2}$.»

**19 (MISLEADING)** f:74, g:56. Now: «$B_y$ در ۲۰ سانتی‌متری مرکز ۹ میلی‌تسلا است»؛ «در ۲۰ سانتی‌متری مرکز». Problem: true only for 20 cm along $z$; at 20 cm along $x$ or $y$ this $B_y$ is zero. Corrected, f:74: «با گرادیان ۴۵ میلی‌تسلا بر متر، $B_y$ در نقطه‌ای روی محور آهنربا به فاصله $z=20$ سانتی‌متر از مرکز، ۹ میلی‌تسلا است.» g:56: «فرض کنید این حلقه ۱۰ در ۱۰ سانتی‌متر باشد و در راستای محور آهنربا ۲۰ سانتی‌متر از مرکز فاصله داشته باشد.»

**20 (MISLEADING)** j:52-59, table 7.2 (page 37). Seen on the page: in the last row the two formulas nearly touch and the integral is squeezed; the first column wraps in all four rows and «$\mathbf E$ متغیر، $\mathbf B$ می‌سازند» breaks in the middle. Also, the caption says that Faraday's law "simplifies to the field". Corrected (names only in the first column, new widths, the meaning after the table):

```markdown
| قانون | روی یک رویه یا مسیر بسته | در یک نقطه |
|----------------|----------------------------------------------|--------------------------------------|
| گاوس | $\oint\mathbf E\cdot d\mathbf S=Q/\varepsilon_0$ | $\nabla\cdot\mathbf E=\rho/\varepsilon_0$ |
| شار مغناطیسی | $\oint\mathbf B\cdot d\mathbf S=0$ | $\nabla\cdot\mathbf B=0$ |
| فارادی | $\oint\mathbf E\cdot d\boldsymbol\ell=-d\Phi/dt$ | $\nabla\times\mathbf E=-\partial\mathbf B/\partial t$ |
| آمپر–ماکسول | $\oint\mathbf B\cdot d\boldsymbol\ell=\mu_0(I_{\text{enc}}+\varepsilon_0\,d\Phi_E/dt)$ | $\nabla\times\mathbf B=\mu_0(\mathbf J+\varepsilon_0\,\partial\mathbf E/\partial t)$ |

: معادلات ماکسول در خلأ. اگر هیچ کمیتی با زمان تغییر نکند، سمت راست قانون فارادی صفر می‌شود و قانون آمپر–ماکسول به قانون آمپر تبدیل می‌شود. {#tbl-ch07-maxwell}

معنای چهار معادله، به ترتیب: بار الکتریکی سرچشمه میدان الکتریکی است؛ میدان مغناطیسی سرچشمه‌ای از این نوع ندارد؛ میدان مغناطیسی متغیر، میدان الکتریکی می‌سازد؛ جریان و میدان الکتریکی متغیر، میدان مغناطیسی می‌سازند.
```

**21 (MISLEADING)** a:47. Now: «علامت $\nabla\phi$، گرادیان پتانسیل، بردار تندترین افزایش آن است». Problem: right after $-\nabla\phi$, «علامت» reads as the minus sign. The size of the field is also not any rate of decrease but the largest one. Corrected: «جهت میدان از پتانسیل بالا به پتانسیل پایین است و اندازه آن برابر است با بیشترین آهنگ کاهش پتانسیل در یکای طول: $\mathbf E=-\nabla\phi$. نماد $\nabla\phi$ گرادیان پتانسیل است، یعنی برداری در جهت تندترین افزایش پتانسیل (@sec-ch01).»

**22 (MISLEADING)** a:21. Now: «میدان یک بار مثبت از آن دور می‌شود». Problem: reads as a field that travels away. Corrected: «جهت میدان یک بار مثبت در هر نقطه رو به بیرون است، یعنی از بار به سوی آن نقطه (@fig-ch07-charge).»

**23 (MISLEADING)** a:32, a:61. Now: «حرکت روی کمانی به مرکز بار کاری ندارد». Problem: in everyday Persian «کاری ندارد» means "is easy"; whose work is not said. Corrected, a:32: «پس در حرکت روی کمانی به مرکز بار، کار میدان صفر است و فقط تغییر فاصله $dr$ به حساب می‌آید.» a:61: «چرا در حرکت روی دایره‌ای به مرکز یک بار نقطه‌ای، کار میدان صفر است؟»

**24 (MISLEADING)** d:83, f:78. Now: «میدان یک حلقه تنها در این گستره یکنواخت نیست». Problem: read as "only in this range is it not uniform". Corrected, d:83: «میدان یک حلقه به‌تنهایی در این گستره یکنواخت نیست.» f:78: «برای میدان یک تک‌حلقه، قانون بیو–ساوار لازم است.»

**25 (MISLEADING)** f:58, j:70. Now: «کدام یک از چهار معادله می‌گوید بار مغناطیسی تنها وجود ندارد؟» Problem: read as "only magnetic charge does not exist"; the term is missing. Corrected, f:58: «**تک‌قطبی مغناطیسی** ([magnetic monopole]{.ltr})، یعنی ذره‌ای که فقط قطب شمال یا فقط قطب جنوب باشد، هرگز دیده نشده است.» j:70: «کدام یک از چهار معادله می‌گوید تک‌قطبی مغناطیسی وجود ندارد؟» (new glossary row)

**26 (MISLEADING)** z:7, e:9. Now: «در فاصله‌ای برابر با شعاع، میدان دو حلقه در وسط یکنواخت است.» Problem: read as "at a point one radius away"; the field is nearly, not exactly, uniform. Corrected, z:7: «اگر فاصله دو حلقه برابر شعاع آن‌ها باشد، میدان نزدیک وسط تقریباً یکنواخت است.» e:9: «اگر فاصله دو حلقه برابر شعاع آن‌ها باشد، نمودار میدان در وسط تخت است؛ با فاصله کمتر یک قله و با فاصله بیشتر یک فرورفتگی دیده می‌شود.»

**27 (MISLEADING)** z:7. Now: «با عوض کردن فرستنده و گیرنده، ولتاژ تغییر نمی‌کند.» Problem: true only with the same current. Corrected: «اگر جای فرستنده و گیرنده را عوض کنیم و جریان و بسامد همان بماند، ولتاژ تغییر نمی‌کند.» In the sentence before: «ولتاژ لازم مولد از القاوری حلقه‌ها به دست می‌آید.»

**28 (MISLEADING)** z:11-20, summary table. Now: «وسط جفت هلمهولتس»، «سیملوله بلند»، «سیملوله کوتاه، روی محور», in a column named «کمیت»: places and objects, not quantities. The condition $r\ll\lambda$ uses a letter that the table does not explain. Corrected first cells: «میدان روی محور حلقه»؛ «میدان وسط جفت هلمهولتس»؛ «میدان درون سیملوله بلند»؛ «میدان روی محور سیملوله کوتاه»؛ «شار گشتاور $\mathbf m$ که از سیم‌پیچ می‌گذرد». First condition: «سیم نازک؛ فاصله از سیم بسیار کوچک‌تر از طول موج». Second condition: «فاصله دو حلقه برابر شعاع؛ جریان‌ها هم‌جهت».

**29 (MISLEADING)** z:5. Now: «جریان را ۶۵۴ برابر کم می‌کند». Problem: «… برابر کم» is not a defined operation (standard, first traps). Corrected: «پس هادی برای تقلید سیگنال آب، جریان را بر ۶۵۴ تقسیم می‌کند و دامنه **۱۵ میکروآمپر** را برمی‌گزیند.»

**30 (MISLEADING)** e:71. Now: «یک خطای یک سانتی‌متری مزیت جفت را از بین می‌برد». Problem: the table shows 1734 to 2068 ppm against 14815 for touching loops, so a large part of the advantage remains. Corrected: «همچنین فاصله را باید با دقت بسازد: با یک سانتی‌متر خطا در فاصله، انحراف میدان تا ۱ سانتی‌متری وسط ۱۵ تا ۱۸ برابر می‌شود.»

**31 (MISLEADING)** e:68, caption of table 7.1. Now: «خطای میدان نزدیک وسط بیش از ده برابر می‌شود. عددها بزرگ‌ترین انحراف از میدان وسط روی محورند.» Problem: tenfold holds in the first column only (5512/1763 is 3); «میدان وسط روی محورند» is a chain without its joints. Corrected: «با ده درصد تغییر در فاصله دو حلقه، انحراف میدان تا $z=0.1R$ بیش از ده برابر می‌شود. هر عدد، بزرگ‌ترین انحراف میدان نقطه‌های روی محور از میدان نقطه وسط است، در بازه‌ای که سرستون می‌گوید.»

**32 (MISLEADING)** m:60. Now: «بردار درشت $\mathbf S$ در این درس مساحت نیست. **بردار پوینتینگ** است، یعنی توانی که از یکای سطح می‌گذرد». Problem: «درشت» reads as "large"; the second sentence has no subject; a vector is not a power. Corrected: «در این درس، نماد پررنگ $\mathbf S$ بردار مساحت نیست، بلکه **بردار پوینتینگ** ([Poynting vector]{.ltr}) است. جهت آن جهت شارش انرژی است و اندازه آن برابر است با توانی که از یکای سطح عمود بر این جهت می‌گذرد:»

**33 (MISLEADING)** h:40. Now: «شار پیوندی $N$ برابر $BS$ است». Problem: reads as "the linkage $N$ equals $BS$" (known fault of «برابر»). Corrected: «میدان آن $\mu_0NI/\ell$ است و شار پیوندی برابر است با حاصل‌ضرب $N$ در $BS$.» The same in z:36: «میدان یک سیم راست بسیار بلند در فاصله $r$ از آن برابر است با $\mu_0I/2\pi r$».

**34 (MISLEADING)** c:31, caption 7.4. Now: «حلقه را می‌چرخانند تا محور آن هم‌جهت با میدان شود». Problem: an axis is a line and has no sense; the arrow in the figure is $\mathbf m$. Corrected: «دو نیروی هم‌اندازه و با جهت مخالف، گشتاور نیرویی می‌سازند که $\mathbf m$ را به سوی جهت میدان می‌چرخاند.»

## UNCLEAR

**35 (UNCLEAR)** h:7. Now: «جریان یک سیم‌پیچ از دورهای خود آن شار می‌گذراند. شار همه دورها را جمع می‌زنیم و شار پیوندی می‌نامیم.» A current does not pass a flux through something, and the term is not marked. Corrected: «جریان یک سیم‌پیچ میدانی می‌سازد که از دورهای همان سیم‌پیچ هم می‌گذرد. جمع شار همه دورها را **شار پیوندی** ([flux linkage]{.ltr}) می‌نامند.»

**36 (UNCLEAR)** h:5, heading. Now: «سیم‌پیچ شار خودش را هم می‌بیند». A picture word in a heading. Corrected: «القاوری: شار ناشی از جریان خود سیم‌پیچ»

**37 (UNCLEAR)** l:53, heading. Now: «دو سیم‌پیچ، بار دیگر». In this chapter «بار» is charge; the subject is not named. Corrected: «القاوری متقابل با پتانسیل برداری»

**38 (UNCLEAR)** e:75, title of the box. Now: «عمیق‌تر: زبان یکنواختی میدان». Corrected: «عمیق‌تر: هماهنگ‌های کروی و ناهمگنی میدان»

**39 (UNCLEAR)** j:28, m:38, headings. Now: «بار گم نمی‌شود»؛ «توان در فضا چگونه می‌گذرد». Corrected: «دلیل عمیق‌تر: پایستگی بار»؛ «پایستگی انرژی و بردار پوینتینگ»

**40 (UNCLEAR)** f:66, heading, and f:74. Now: «گرادیان همیشه مؤلفه دیگری همراه دارد». The reader will look for the term that chapters 15 and 27 use. Corrected heading: «میدان همراه سیم‌پیچ گرادیان». Add after «با همان گرادیان» in f:74: «این مؤلفه ناخواسته را **میدان همراه** ([concomitant field]{.ltr}) می‌نامند.»

**41 (UNCLEAR)** k:5-19. Now: «دو قانون روی دو قاب کوچک»؛ «قابی در صفحه …». The lesson on Ampère called the same thing a rectangular closed path. Corrected heading: «از قانون فارادی و قانون آمپر–ماکسول تا معادله موج». k:11: «قانون فارادی و قانون آمپر–ماکسول را روی دو مسیر بسته مستطیلی و باریک می‌نویسیم و یکی از دو میدان را حذف می‌کنیم.» k:13: «مسیری مستطیلی در صفحه $xy$ به پهنای $dx$ و بلندی $h$ می‌گیریم.» k:19: «مسیری مشابه در صفحه $xz$ می‌گیریم.»

**42 (UNCLEAR)** f:13, 19, 23, 35, 83, 89; j:52. Now: «راه بسته». The glossary and chapters 1 and 2 (14 times) have «مسیر بسته». Corrected: «مسیر بسته» at each place. f:13 also calls a sum a product: «برای مسیر بسته‌ای با هر شکل، مؤلفه میدان در امتداد هر تکه مسیر را در طول آن تکه ضرب می‌کنیم و همه را جمع می‌زنیم. این جمع **گردش** ([circulation]{.ltr}) میدان نام دارد.»

**43 (UNCLEAR)** f:68. Now: «که $\mathbf J$ جریان بر واحد سطح است». The term is missing here, though m:19 uses it. Corrected: «که $\mathbf J$ **چگالی جریان** ([current density]{.ltr}) است: جریانی که از یکای سطح عمود بر آن می‌گذرد.»

**44 (UNCLEAR)** i:48. Now: «پس **اصل تقابل** … برای سیگنال تشدید مغناطیسی چنین نوشته می‌شود». The bold term arrives without its statement. Corrected, at the end of i:29: «برابری این دو القاوری متقابل را **اصل تقابل** ([reciprocity]{.ltr}) می‌نامند: با جریان یکسان، جابه‌جا کردن فرستنده و گیرنده ولتاژ را تغییر نمی‌دهد.» i:48: «پس اصل تقابل، سیگنال تشدید مغناطیسی را چنین می‌دهد:»

**45 (UNCLEAR)** i:12, i:37, i:41. Now: «شار پیوندی سیم‌پیچ ۲ که از جریان سیم‌پیچ ۱ می‌آید»؛ «شار حلقه کوچک در سیم‌پیچ»؛ «القاوری متقابل از سوی آسان آن حساب می‌شود» (translated word by word). Corrected, i:12: «جریان سیم‌پیچ ۱ از سیم‌پیچ ۲ شاری می‌گذراند که با این جریان متناسب است.» i:37: «جریان حلقه کوچک چه شاری از سیم‌پیچ می‌گذراند؟» i:41: «چون $M$ در هر دو جهت یکی است، آن را از راه آسان‌تر حساب می‌کنیم: میدان سیم‌پیچ در سطح کوچک حلقه تقریباً یکنواخت است، پس $M=\mathbf B_c\cdot\mathbf S/I_c$.»

**46 (UNCLEAR)** i:69. Now: «حلقه کوچک نزدیک را بهتر می‌بیند و حلقه بزرگ دور را.» Nickname in place of the term just taught; «حلقه ۱۰ سانتی‌متری» leaves radius or diameter open. Corrected: «در سطح پوست، حساسیت حلقه‌ای به شعاع ۵ سانتی‌متر دو برابر حساسیت حلقه‌ای به شعاع ۱۰ سانتی‌متر است.» و «پس حلقه کوچک در عمق کم حساسیت بیشتری دارد و حلقه بزرگ در عمق زیاد.»

**47 (UNCLEAR)** i:73. Now: «میدان فرستنده و میدان گیرنده یک سیم‌پیچ درون بدن دو نقشه متفاوت دارند». Also a clause without a verb before it. Corrected: «@eq-ch07-signal فقط در شبه‌ایستایی درست است، یعنی وقتی ابعاد دستگاه بسیار کوچک‌تر از طول موج باشد. در میدان‌های قوی، نقشه میدانی که سیم‌پیچ هنگام فرستادن درون بدن می‌سازد با نقشه حساسیت همان سیم‌پیچ هنگام دریافت یکی نیست.»

**48 (UNCLEAR)** l:27. Now: «قانون فارادی هم … چنین می‌شود: $\mathbf E=-\partial\mathbf A/\partial t$ به اضافه میدان بارهای ساکن، $-\nabla\phi$.» An equation is stated and then changed in words. Corrected: «با این پتانسیل، میدان الکتریکی کل دو جمله دارد، یکی از تغییر میدان مغناطیسی و دیگری از بارها:» then the display $\mathbf E=-\dfrac{\partial\mathbf A}{\partial t}-\nabla\phi$

**49 (UNCLEAR)** b:26, b:29, b:36, b:37. Now: «گستره‌ای … که از محل بار دیده می‌شود»؛ «هر راستایی که به سطح وارد می‌شود از آن خارج هم می‌شود». A direction does not enter a surface; «راستا» is a line, a solid angle counts directions. Corrected, b:26: «شار هر تکه سطح فقط به زاویه‌ای بستگی دارد که آن تکه از محل بار می‌پوشاند.» b:29: «$\cos\theta\,dS$ مساحت تصویر این تکه بر صفحه‌ای است که بر خط میان بار و تکه عمود است.» b:36: «زاویه فضایی همه جهت‌ها به دور یک نقطه $4\pi$ است.» b:37: «اگر بار بیرون سطح باشد، هر مخروط باریکی با رأس در محل بار که وارد سطح شود، از آن خارج هم می‌شود. شار دو تکه‌ای که مخروط روی سطح می‌بُرد، هم‌اندازه و با علامت مخالف است و جمع آن‌ها صفر است.» In d:63 also: «به جهت بستگی دارد».

**50 (UNCLEAR)** a:31, e:53, d:25, d:26. Now: «بخشی از جابه‌جایی»؛ «مشتق‌های فرد»؛ «پس کج است»؛ «مؤلفه عمود مخالفی می‌سازد». Corrected, a:31: «این ضرب داخلی فقط مؤلفه‌ای از جابه‌جایی را به حساب می‌آورد که در امتداد میدان است.» e:53: «به دلیل تقارن دو حلقه، همه مشتق‌های مرتبه فرد میدان در وسط صفرند.» d:25: «میدان هر تکه بر $\mathbf r$ عمود است، پس با محور زاویه می‌سازد.» d:26: «مؤلفه عمود بر محور تکه روبه‌رو، در سوی دیگر حلقه، هم‌اندازه و در جهت مخالف است.»

**51 (UNCLEAR)** c:39, c:45. Now: «با وزن ۴۶ کیلوگرم برابر است»؛ «فقط ۷٫۵ نیوتن نیرو می‌بیند»؛ «حلقه به جایی کشیده نمی‌شود». Corrected, c:39: «این نیرو برابر است با وزن جسمی به جرم ۴۶ کیلوگرم.» و «در میدان ۵۰ میلی‌تسلای دستگاه رومیزی، نیروی وارد بر همان سیم فقط ۷٫۵ نیوتن است.» c:45: «نیروی وارد بر هر یک از این دو ضلع $IbB$ است. جهت جریان در آن‌ها مخالف است، پس نیروها هم در جهت مخالف‌اند و جمع آن‌ها صفر است.»

**52 (UNCLEAR)** Clauses without a verb, all on the right hand: c:49, f:19, g:32; also c:7. Corrected, c:49: «اگر انگشتان دست راست را در جهت جریان خم کنید، شست جهت $\mathbf m$ را نشان می‌دهد.» f:19: «اگر انگشتان در جهت پیمودن مسیر خم شوند، شست جهت جریان مثبت را نشان می‌دهد.» g:32: «نخست جهت مثبت را انتخاب می‌کنیم. شست دست راست را در جهتی می‌گیریم که شار را مثبت می‌شماریم؛ آن‌گاه انگشتان خم‌شده جهت مثبت پیمودن حلقه را نشان می‌دهند.» c:7: «اگر نیروی میدان الکتریکی را هم بیفزاییم، **نیروی لورنتس** ([Lorentz force]{.ltr}) به دست می‌آید:»

**53 (UNCLEAR)** g:3, g:64, g:70, l:41. Now: «ولت‌سنج … دو سر حلقه گیرنده را می‌خواند»؛ «در سیم‌های دست و پا»؛ «معادله به یک نقطه می‌رسد»؛ «باید قانون بیو–ساوار بازگردد». Corrected, g:3: «یک ولت‌سنج حساس، ولتاژ دو سر حلقه گیرنده را می‌خواند.» g:64: «در سیم‌های نوار قلب که به دست‌ها و پاها وصل بودند». g:70: «اگر قانون فارادی را برای حلقه‌ای ساکن و بسیار کوچک بنویسیم، صورت نقطه‌ای آن به دست می‌آید:» l:41: «کرل $\mathbf A$ را حساب می‌کنیم؛ نتیجه باید همان قانون بیو–ساوار باشد.»

**54 (UNCLEAR)** f:33, f:54, h:60. Now: «سیم معمولی این جریان را در این تعداد دور بدون گرم شدن شدید نمی‌برد»؛ «تصویربرداری چند [ppm]{.ltr} می‌خواهد»؛ «خاموش شدن ناگهانی یک آهنربای ابررسانا». The last reads as switching it off; the glossary has «کوئنچ». Corrected, f:33: «سیم مسی با این جریان و این تعداد دور به‌شدت گرم می‌شود». f:54: «برای تصویربرداری، ناهمگنی میدان باید در حد چند [ppm]{.ltr} باشد.» h:60: «به همین دلیل کوئنچ، یعنی از دست رفتن ناگهانی ابررسانایی آهنربا، رویدادی جدی است.»

**55 (UNCLEAR)** Exercises, answers, data: z:32, 56, 93, 109, 192, 194, 209; n:25. Corrected:
- z:32: «این جمله را اصلاح کنید.» («درست کنید» also means "make".)
- z:56: «بر اثر لرزش، زاویه این محور با بسامد ۱ کیلوهرتز و دامنه یک‌هزارم رادیان نوسان می‌کند.»
- z:93: «(۳) پادساعتگرد؛ میدان جریان القایی درون حلقه رو به بالاست و با کاهش شار مخالفت می‌کند.» The caption g:34 also: «ساعتگرد» (chapters 1, 2 and 11 write it without a half-space, 50 times).
- z:109: «میدان هر سیم در محل سیم دیگر ۶٫۰ میلی‌تسلا است و نیروی وارد بر هر متر سیم ۱٫۸ نیوتن.»
- z:192: «ورودی‌های فصل و منشأ آن‌ها. تاریخ مراجعه به منابع: ۲۴ دسامبر ۲۰۲۶.»
- z:194: «القاوری و مقاومت سیم‌پیچ گرادیان و زمان برقرار شدن جریان آن، که سیم‌پیچ @sec-ch29 نیست».
- z:209 gives no result: «میدان سیملوله کوتاه با جمع میدان ۳۰۰۰ حلقه مقایسه شد؛ تفاوت نسبی کمتر از یک میلیونیم است.» (my own sum: below $2\times10^{-8}$; the program's test asks for $10^{-6}$)
- n:25 and z:187: «۲۰ درجه سلسیوس».

## WISH

**56 (WISH)** «واحد» and «یکای» stand for one thing: a:47, f:68, i:47, m:19, m:78, n:25 «در واحد …»; a:31, a:55, g:22, g:68, i:53, m:60 «یکای …». Write «یکای» everywhere, as most of the glossary rows of this chapter do. In z:190 the values (۵۰ میکروتسلا، ۱ میلی‌ولت) belong in the column «مقدار».

**57 (WISH)** k:3. Now: «نور یک آشفتگی الکترومغناطیسی است». "Disturbance" word by word; «آشفتگی» is turbulence for a reader of physics. Corrected: «او نتیجه گرفت که نور، تغییری الکترومغناطیسی است که در فضا منتشر می‌شود [@maxwell1865].» k:51 «پاسخ … دست نمی‌خورد»: «پاسخ ۰٫۳۸ میلی‌ولت با این دقت تغییر نمی‌کند.»

## New recurring faults for all writers (now → better)

1. **A field does not «می‌گردد».** Closed field lines are not a field that rotates in time. «میدان به دور سیم می‌گردد» → «خط‌های میدان دایره‌هایی به دور سیم‌اند». Keep «چرخان» for $B_1$.
2. **«کاری ندارد» means "is easy".** For zero work: «کار میدان صفر است». Always say whose work it is; «کار می‌خواهد» is work done by us.
3. **«مؤلفه عمود بر سیم میدان» is a broken chain.** → «مؤلفه‌ای از میدان که بر سیم عمود است».
4. **«دیگر» and «بار دیگر» have two readings.** «در یک دور دیگر صفر نیست» → «روی مسیر بسته، دیگر صفر نیست»; in a text about charge, «بار» for "time" is a trap.
5. **«در ۲۰ سانتی‌متری مرکز» has no direction.** Say along which axis; for a pair of currents say whether they have the same direction.
6. **«در فاصله‌ای برابر با شعاع» does not say whose distance.** → «اگر فاصله دو حلقه برابر شعاع آن‌ها باشد».

## Nicknames used as names (for `outline/picture-words.yml`)

| Nickname | Term |
|---|---|
| خط دید | خط میان تکه سیم و نقطه؛ بردار $\mathbf r$ |
| قاب (k) | مسیر بسته مستطیلی |
| نیرو می‌بیند؛ شار خودش را می‌بیند؛ نزدیک را بهتر می‌بیند | نیرو به آن وارد می‌شود؛ شار پیوندی؛ حساسیت |
| نیرو می‌شناسد | به آن نیرو وارد می‌شود |
| بار گم نمی‌شود | پایستگی بار |
| بردار درشت | نماد پررنگ |
| بار مغناطیسی تنها | تک‌قطبی مغناطیسی |
| زبان یکنواختی | هماهنگ‌های کروی |

## For the coordinator

- Glossary: no row for شار پیوندی (although the row of «القاوری متقابل» uses it), چگالی جریان, تک‌قطبی مغناطیسی, هماهنگ‌های کروی, میدان همراه. Chapter 15 now writes «هم‌راه», chapter 29 «هم‌نگهبان»: settle one word.
- Glossary row «اصل تقابل»: "equality of the transmit and receive patterns" is exactly what the box i:73 says fails at high field. Suggested: «برابری القاوری متقابل دو سیم‌پیچ در هر دو جهت؛ در شبه‌ایستایی، حساسیت گیرنده با میدان همان سیم‌پیچ بر یکای جریان برابر است.»
- Figures: the labels agree with the glossary. Two small ones: `ch07-gauss.tex`:18 needs its verb («شار فقط از وجه پایینی قوطی می‌گذرد»); the vertical axes of `ch07-faraday.tex`:14 and `ch07-tissue.tex`:22 need a noun («مقدار تقسیم بر دامنه»، «مقدار تقسیم بر مقدار لبه»).

## Checked on the page, and not checked

- All 50 printed pages (7 to 56) were read as images. No broken bidi order, no sign on the wrong side; of the five tables only 7.2 has cells that nearly touch.
- Not checked: the HTML version; the corrected table 7.2 on a printed page (no rendering allowed); sources and citations; numbers, except those that a row needed (rows 1, 2, 30, 31, 55).
