# Chapter 7: review by the subject expert

**Counts:** WRONG 3, MISLEADING 7, UNCLEAR 4, WISH 2.

The answer of the chapter (0.38 mV) is right, and so is every printed number except the ratio in W3. All formulas, cross
products and signs were re-derived; none is wrong. Own programs: `_render/review-ch07-expert/calc.py`, `c2.py` (vector potential by
scipy quadrature; the chapter's code was not imported). "e:59" means `chapters/07/_07-e-*.qmd`, line 59.

## WRONG

**W1 (WRONG)** d:83, and the reason for the pair in e:3. Now: «میدان یک حلقه تنها در این گستره یکنواخت نیست. هادی به همین دلیل دو حلقه گذاشته است.»
Problem: the receive loop lies in the plane parallel to the large loops, 5 cm from each. In that plane each of the two loops gives, by
symmetry, exactly the same $B_z$. So over the receive loop one loop alone is **exactly as uniform** as the pair. The gain of the pair is
along the axis: the voltage hardly depends on where the receiver is placed.
How I know: at the edge of the receiver ($\rho=1$ cm, 5 cm from the plane) one loop gives −43.6 ppm against the axis, the pair −43.6 ppm.
With the receiver moved 1 cm along the axis: one loop +11.9 % / −11.9 %, the pair −114 ppm.
Corrected, d:83: «حلقه گیرنده را نمی‌توان بی‌خطا در ۵ سانتی‌متری گذاشت. اگر یک سانتی‌متر روی محور جابه‌جا شود، میدان یک حلقه تنها ۱۲ درصد تغییر می‌کند و ولتاژ هم به همین نسبت. هادی به همین دلیل دو حلقه گذاشته است.»
Corrected, e:3, last sentences: «او میدان قوی نمی‌خواهد؛ میدانی می‌خواهد که اگر گیرنده کمی روی محور جابه‌جا شد، تقریباً تغییر نکند. چه فاصله‌ای بهتر است؟»

**W2 (WRONG)** e:59. Now: «در لبه گیرنده $z/R=0.1$ است و خطای میدان حدود ۱۱۵ قسمت در میلیون می‌شود.»
Problem: the edge of the receiver is at $\rho=1$ cm, $z=0$, not at $z=1$ cm. @eq-ch07-fourth holds on the axis only. The box at e:76 gives
the correct value for the edge, 43 ppm, so the lesson contradicts itself.
How I know: direct integration off the axis: −43.6 ppm at the edge; −114 ppm on the axis at $z=1$ cm.
Corrected: «یک سانتی‌متر دور از وسط و روی محور، $z/R=0.1$ است و میدان حدود ۱۱۵ قسمت در میلیون ([ppm]{.ltr}) کمتر از میدان وسط است. پس اگر گیرنده یک سانتی‌متر جابه‌جا شود، ولتاژ تقریباً تغییری نمی‌کند. @tbl-ch07-pair این عدد را با فاصله‌های دیگر مقایسه می‌کند.»

**W3 (WRONG)** z:115, answer 11. Now: «فاصله‌ها چند هزار برابر کوچک‌تر از طول موج است.»
Problem and check: $\lambda=110.0$ m; 110/0.30 = 367, and 110/0.15 = 733. Hundreds, not thousands.
Corrected: «قطر سیم‌پیچ حدود ۳۷۰ برابر کوچک‌تر از طول موج است.»

## MISLEADING

**M1 (MISLEADING)** e:70. Now: «یک خطای یک سانتی‌متری مزیت جفت را از بین می‌برد.»
Problem: by the lesson's own table, a gap wrong by 1 cm gives about 2000 ppm, still 7 times better than touching loops (14815). For Hadi's
voltage 0.2 % is nothing. What the wrong gap does change is the field itself.
How I know: field at the centre with gap 0.9 R: +6.0 %; with 1.1 R: −6.0 %.
Corrected: «از این جدول دو نتیجه می‌گیریم. هادی فاصله را برابر شعاع انتخاب می‌کند. همچنین فاصله را باید با دقت بسازد: یک خطای یک سانتی‌متری ناهمگنی نزدیک وسط را ۱۵ تا ۱۸ برابر می‌کند. همین خطا میدان وسط، و در نتیجه ولتاژ گیرنده، را هم ۶ درصد تغییر می‌دهد.»

**M2 (MISLEADING)** `diagrams/ch07-force.tex`, left panel, caption c:31. The oblique $\mathbf B$ arrows are meant to go into the page, but nothing says so. In
print they look like a field in the plane of the page, up and to the right. Then $\mathbf F=I\boldsymbol\ell\times\mathbf B$ would point out of the page, not up. The
figure is right only for $\mathbf B$ into the page ($\hat x\times\hat y_{\text{in}}=\hat z$).
Correction: replace the oblique arrows by a row of ⊗ symbols labelled $\mathbf B$ (the right panel already uses ⊗ for a current: use the
colour of $\mathbf B$). Caption: «چپ: جریان به سوی راست و میدان به درون صفحه است؛ نیرو رو به بالا، یعنی بر هر دو عمود است. راست: دو نیروی هم‌اندازه و مخالف، حلقه را می‌چرخانند تا محور آن هم‌جهت با میدان شود.»

**M3 (MISLEADING)** k:3. Now: Maxwell put «دو عدد» side by side, Weber–Kohlrausch and Fizeau. The two numbers are quoted correctly. But the same page of the paper also gives
Foucault, 298,000,000, which Maxwell calls "more accurate", and 308,000,000 from aberration. Fizeau was not the only value, and the
printed pair hides a spread of 5 %.
How I know: Part VI opened on Wikisource.
Corrected: «ماکسول در سال ۱۸۶۵ عددی را که وبر و کولراوش فقط با اندازه‌گیری‌های برقی و مغناطیسی یافته بودند، ۳۱۰٬۷۴۰٬۰۰۰ متر بر ثانیه، کنار سرعت نور گذاشت. سرعت نور در اندازه‌گیری فیزو ۳۱۴٬۸۵۸٬۰۰۰ و در اندازه‌گیری دقیق‌تر فوکو ۲۹۸٬۰۰۰٬۰۰۰ متر بر ثانیه بود. عددها چند درصد با هم اختلاف داشتند، ولی نزدیکی آن‌ها چشمگیر بود. او نتیجه گرفت که نور یک آشفتگی الکترومغناطیسی است [@maxwell1865].»

**M4 (MISLEADING)** g:64. Now: «در @eq-ch07-faraday فقط یک عامل در اختیار نیلوفر است: مساحت.»
Problem: the example has just used the distance from the centre: $dB_y/dt=200\times0.2$. The place and the direction of the loop, and the slew rate of the
protocol, count as well. A safety reader would drop a real measure.
Corrected: «نیلوفر می‌تواند دو چیز را کم کند: فاصله سیم‌ها از مرکز آهنربا و مساحت حلقه. مساحت مؤثرتر است. اگر سیم‌ها به هم تابیده شوند و مساحت به ۲ سانتی‌متر مربع برسد، ولتاژ ۸ میلی‌ولت می‌شود.»

**M5 (MISLEADING)** m:7, m:13, m:31. The field of 1 µT is the amplitude of a **linear** field along the axis of the cylinder. The book's convention (`story.md`) is that $B_1$ means the rotating
component and that a linear field must be announced. A linear field of 1 µT has $B_1^+=0.5$ µT. A reader who compares 0.53 W/kg with the $B_1$ of
chapter 11 is wrong by a factor of 4 for a linear field.
Corrected, after the first sentence of m:7: «این میدان خطی است: در یک راستا نوسان می‌کند و نمی‌چرخد. مؤلفه چرخان آن، که در @sec-ch11 آن را $B_1$ نامیدیم، نصف این دامنه است.»

**M6 (MISLEADING)** k:51 and @fig-ch07-regimes. At 127.7 MHz the circumference of the loop, 0.63 m, is 0.27 λ, and at 298 MHz 0.62 λ. The current of a plain loop is then
not equal along the wire, so 4.4 % (and the 22 % of the figure) is the error from the delay alone, not «خطای بیو–ساوار» for a real loop. The condition stands two sentences earlier, but the reader is not told that it fails here.
Corrected, k:51: «اگر همین حلقه‌ها با ۱۲۷٫۷ مگاهرتز کار می‌کردند، خطای بیو–ساوار فقط به سبب تأخیر ۴٫۴ درصد بود. در این بسامد محیط حلقه بیش از یک‌چهارم طول موج است و جریان حلقه ساده دیگر در همه جای آن یکسان نیست؛ پس خطای واقعی می‌تواند بیشتر باشد.»

**M7 (MISLEADING)** i:73, the box on limits. Now it can be read as if reciprocity itself failed at high field. It does not: reciprocity holds at any frequency in linear matter that is not
magnetically biased. What fails is the simple form with one real field $\mathbf B_c$ in phase with the current: transmission uses one rotating component and reception the other.
Corrected: «@eq-ch07-signal با شبه‌ایستایی به دست آمد: ابعاد دستگاه بسیار کوچک‌تر از طول موج. خود اصل تقابل در میدان‌های بالا هم برقرار است، ولی این شکل ساده آن کافی نیست. فرستنده با یک مؤلفه چرخان میدان سیم‌پیچ کار می‌کند و گیرنده با مؤلفه دیگر، و نقشه این دو درون بدن متفاوت است (@sec-ch32).»

## UNCLEAR

**U1 (UNCLEAR)** `chapters/07-classical-em-maxwell.qmd`, opening. The two currents are not said to run in the same direction. With opposite currents the answer is zero (the chapter says so itself in e, self-test 3).
Corrected: «از هر دو حلقه بزرگ، در یک جهت و هم‌زمان، جریانی متناوب با دامنه ۱۰ میلی‌آمپر می‌گذرد.»

**U2 (UNCLEAR)** f:74 and g:56. «۲۰ سانتی‌متری مرکز» does not say in which direction. $B_y=Gz$ grows only along $z$. A loop 20 cm to the side at $z=0$ sees no $B_y$ from an ideal $y$ gradient. The curl also gives only
the slope; that $B_y$ is zero at the centre comes from symmetry.
Corrected, f:74: «$B_y$ در مرکز به سبب تقارن صفر است. با ۴۵ میلی‌تسلا بر متر، در ۲۰ سانتی‌متری مرکز و در امتداد محور $z$، به ۹ میلی‌تسلا می‌رسد.»
Corrected, g:56: «فرض کنید این حلقه ۱۰ در ۱۰ سانتی‌متر باشد و در امتداد محور $z$، ۲۰ سانتی‌متر از مرکز فاصله داشته باشد.»

**U3 (UNCLEAR)** f:64. Now: «هیچ آهنربایی بدون آن نیست.» A closed ring has practically none, and the same lesson names the ring («چنبره») at f:78. True for a magnet with an open bore.
Corrected: «این **میدان پراکنده** را می‌توان کم کرد، ولی هیچ آهنربایی با تونل باز بدون آن نیست (@sec-ch20).»

**U4 (UNCLEAR)** b:85. Now: «خط‌های میدان الکتریکی از بار مثبت آغاز می‌شوند و به بار منفی پایان می‌یابند.» The lines of the single charge in @fig-ch07-gauss end on no charge, and the induced field of lesson g has closed lines.
Corrected: «خط‌های میدان الکتریکی فقط روی بار مثبت می‌توانند آغاز شوند و فقط روی بار منفی می‌توانند پایان یابند.»

## WISH

**S1 (WISH)** n:31. «گرمای پیوسته ۱٫۲ کیلووات خنک‌کاری با آب می‌خواهد» is not shown. The inner and outer faces of the winding have about 1.24 m², so 950 W/m²: too hot in still air (roughly 100 K), but a fan could be enough.
Corrected: «گرمای پیوسته ۱٫۲ کیلووات خنک‌کاری فعال می‌خواهد، با هوای دمیده یا آب.»

**S2 (WISH)** h:72. Ten turns: 19 V is the upper limit (all flux shared by all turns). For a bundle of 2 mm radius I get 15.6 V.
Corrected: «القاوری حداکثر صد برابر و ولتاژ لازم برای همان **جریان** حداکثر حدود ۱۹ ولت می‌شد.»

## What was checked and is right

| Item | My value, own route |
|---|---|
| Pair at the receiver; voltage | 89.92 nT; 377.85 µV (flux by quadrature over the disc) |
| M, both directions | 2.8248 nH, equal; ratio to the water signal 654; 15.3 µA |
| Inductance of the pair in series, same direction | 0.6738 µH each, mutual 0.0494 µH, total 1.446 µH; 0.193 V |
| Table of the pair | all eight numbers |
| Quasistatic formula on the axis | $\lvert(1-ikr)e^{ikr}\rvert$: 1.0000124; 1.0438; 1.2197. 4 cm at 7 T: 3.07 %. 1 % at λ/44.3 |
| Finite solenoid | 0.8000, 0.7489: 6.4 % |
| Displacement current | 8.03 A; 9.27 A; 11.84 mA and 42.0 nT |
| ECG | 0.40 V; 8 mV |
| Tissue | 40.1 and 0.669 V/m; 0.531 W/kg; mean one half; wavelength in muscle 24.5 cm |
| Copper magnet | 26.7 kA-turns, 2.47 A/mm², 1.18 kW |
| Exercises 1 to 14, examples 2 and 3 | all right except W3 |
| Directions | Lenz (clockwise from above, own field down), ⊙/⊗ of loop and solenoid, sense of the Ampère path, torque, **E** clockwise for **B** out and rising, **A** counter-clockwise, wave **E**×**B** along $+x$, Poynting vector inward: all right |
| Derivations | dipole, 144/125, mean over a ball, energy proof of $M_{12}=M_{21}$, Neumann, Poynting theorem: all right |

Agreement with lesson h of chapter 11: same 0.58 µV, same formula, same $B_0^2$. The plan's items are all present. I found nothing in its «corrected» table to object to.

**Sources opened.** Maxwell 1865, Part VI (M3). Zhang 2015, full abstract: limb leads, 3 T, 0.7–1.0 V peak to peak, as printed. MHRA 2026: 2 W/kg whole body, Normal Mode, 6 min, as printed.
NBS Handbook 100: 1.7241 µΩ cm at 20 °C. CODATA 2022: µ0, ε0, c, γ.

## Not checked

- The IT'IS files themselves: my request to their density page returned no muscle value. The 0.719 S/m was reproduced from the published four-term Cole–Cole parameters of muscle, typed from memory (0.7191 S/m, permittivity 63.5). The density 1090 kg/m³ was not verified.
- Faraday's 1831 has no citation in the text; the date agrees with what I know, but I opened no source for it.
- Print was checked on contact sheets of the first 24 of the 57 pages and on nine enlarged pages, not on every page. The figures of lessons j, l and m, and the wave figure, were checked in their `.tex` source.
- The first draft was compared through its list of headings and the plan's inventory, not line by line.
