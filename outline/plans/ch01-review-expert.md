# Chapter 1: subject expert's review

**Counts: 2 WRONG, 6 MISLEADING, 6 UNCLEAR, 3 WISH.**

All printed numbers of the text, tables, self-tests, examples and exercises were recalculated and none is wrong. Own route:
`_render/review-ch01-expert/check.py`. The field beside the axis comes from complete elliptic integrals, the derivatives on the
axis from a contour integral, the field lines from their conserved flux. None of these is a route of the chapter's program.
The faults below are in what the results are said to mean.

## WRONG

**W1 (WRONG)** `_01-i-curl.qmd:42`, caption of `fig-ch01-answer`. Now: «خط‌های میدان با دور شدن از سیم‌پیچ از هم باز می‌شوند؛ به همین
دلیل میدان در محل ظرف کمی ضعیف‌تر از میدان روی محور است و با آن زاویه ۱۳ درجه می‌سازد.»
Problem: the cause is false for the size. Spreading lines make the field weaker *along* the axis and tilt it. Whether the field
*beside* the axis is weaker or stronger is decided by the sign of the second derivative, which is what the lesson has just proved.
How I know: at z = 3 cm the lines also spread (slope negative), but the field 3 cm beside the axis is **stronger**: 2.886 mT
against 2.761 mT on the axis. At z = 10 cm it is weaker, 1.082 against 1.111. The caption's reason would give "weaker" in both.
Corrected: «خط‌های میدان با دور شدن از سیم‌پیچ از هم باز می‌شوند، پس میدان در محل ظرف با محور زاویه ۱۳ درجه می‌سازد. میدان آنجا کمی ضعیف‌تر از
میدان روی محور است، چون مشتق دوم میدان محوری در این فاصله مثبت است.»

**W2 (WRONG)** `_01-b-rules.qmd:106`, self-test 2. Now: «چرا مشتق میدان در مرکز سیم‌پیچ صفر است، با اینکه میدان آنجا از همه جا بزرگ‌تر است؟»
Problem: the centre is the maximum only **along the axis**. In the middle plane the field grows towards the wire, and the chapter
says so itself (i-curl:60, 7 % at 3 cm; j-potential:43). A component of a static field in a current-free region cannot have a
maximum at an interior point at all.
How I know: 3.373 mT at 3 cm in the middle plane, 3.142 mT at the centre.
Corrected: «چرا مشتق میدان در مرکز سیم‌پیچ صفر است، با اینکه میدان آنجا از همه نقطه‌های دیگر محور بزرگ‌تر است؟»
Same limit in `_01-b-rules.qmd:77`: «یعنی میدان در مرکز بیشینه است» → «یعنی میدان در مرکز، در مقایسه با نقطه‌های دیگر محور، بیشینه است».

## MISLEADING

**M1 (MISLEADING)** `_01-g-divergence.qmd:68` and the warning at line 82. Now: «خط‌های میدان مغناطیسی نه آغاز دارند و نه پایان» / «فقط می‌گوید
این خط‌ها آغاز و پایان ندارند».
Problem: the usual "closed loops" error was removed, but the replacement still lacks its condition. At a point where **B = 0** a
line has no direction, and lines can begin or end there although the divergence is zero. The reader meets a counterexample in
this chapter: in `fig-ch01-linear` (B_z = Gz, B_ρ = −Gρ/2) the axis lines leave the origin in both directions, and the lines of
the middle plane end in it. What div B = 0 does say is that no net flux begins or ends.
Corrected, line 68: «معنای آن این است که شار مغناطیسی در هیچ نقطه‌ای پدید نمی‌آید و از میان نمی‌رود. پس خط میدان در نقطه‌ای که میدان صفر
نیست، نه آغاز می‌شود و نه پایان می‌یابد. همین قید در طراحی هر آهنربا و هر سیم‌پیچ گرادیان برقرار است.»
Corrected, second sentence of the warning: «قانون $\nabla\cdot\mathbf B=0$ فقط می‌گوید شار آغاز و پایان ندارد. خط میدان تنها در نقطه‌ای می‌تواند
پایان یابد که میدان آنجا صفر است، مانند مرکز @fig-ch01-linear.»

**M2 (MISLEADING)** `_01-h-circulation.qmd:39`. Now: «هر مسیر بسته‌ای را می‌توان با کمان‌ها و پاره‌خط‌های کوچک ساخت. به این ترتیب قانون آمپر برای
جریان‌های ثابت به دست می‌آید».
Problem: the argument proves the law only for **long straight wires**. The lesson then applies it to a round coil, where this
proof does not hold. The chapter map says rightly that the law is accepted here and built in Chapter 7.
Corrected: «هر مسیر بسته‌ای به دور سیم راست را می‌توان با کمان‌ها، پاره‌خط‌های شعاعی و پاره‌خط‌های موازی با سیم به هر دقتی ساخت. پس نتیجه برای سیم
راست و بلند به شکل مسیر بستگی ندارد. آزمایش نشان می‌دهد که همین رابطه برای جریان ثابت در سیمی با هر شکل، از جمله سیم‌پیچ، درست است. این
**قانون آمپر** ([Ampère's law]{.ltr}) است و در این فصل آن را می‌پذیریم:»

**M3 (MISLEADING)** `_01-j-potential.qmd:7–15`. Now: «@eq-ch01-radial می‌گوید میدان واقعی چه چیز دیگری باید داشته باشد», and the caption
«ناگزیر مؤلفه‌ای رو به محور دارد».
Problem: (a) div B = 0 forces *some* transverse part, but the form −Gρ/2 needs **symmetry about the axis**. The field (−Gx, 0, Gz)
also has zero divergence and zero curl, with B_z = Gz. (b) «در دستگاه بالینی با گرادیان ۴۵ میلی‌تسلا بر متر» does not say *which*
gradient. For the y gradient Chapter 7 (`_07-f-ampere.qmd:74`) gives 9 mT at the same 45 mT/m and the same 20 cm. Both are right,
but together they look like a contradiction.
Corrected, line 7: «دیورژانس این میدان $\partial B_z/\partial z=G$ است و صفر نیست. پس چنین میدانی وجود ندارد و هیچ سازنده‌ای نمی‌تواند آن را بسازد.
اگر سیم‌پیچ به دور محور متقارن باشد، @eq-ch01-radial مؤلفه دیگر را تعیین می‌کند:»
Corrected, line 13: «در دستگاه بالینی، وقتی گرادیان $z$ برابر ۴۵ میلی‌تسلا بر متر است، این مؤلفه در ۲۰ سانتی‌متری محور ۴٫۵ میلی‌تسلا است.» Add after
the 3.4 µT sentence: «گرادیان‌های $x$ و $y$ مؤلفه همراه دیگری دارند که در @sec-ch07 حساب می‌شود.»
Caption: «در سیم‌پیچ متقارن، میدانی که مؤلفه $z$ آن یکنواخت زیاد می‌شود ناگزیر مؤلفه‌ای شعاعی دارد. پیکان‌ها بر خط‌های پتانسیل ثابت عمودند.»

**M4 (MISLEADING)** `_01-c-taylor.qmd:37–43`. The infinite series is written with «=» for any function and any step.
Problem: the equality needs a condition, and the reader's own coil breaks it. Expanded about the centre, the series of
`eq-ch01-axis` converges only for |z| < a = 10 cm. At z = 12 cm the sums up to orders 0, 2, 4, 6 are 3.14, −3.64, 8.57 and
−11.95 mT; the true value is 0.824 mT. More terms make it worse. (About z₀ = 10 cm the limit is |h| < 14.1 cm, so the chapter's own
table is safe.) Chapter 2 needs the other half: `_02-z-closing.qmd:125` uses the full series of e^x and cites this chapter, which
gives only three terms and no statement of validity.
Corrected, add after line 43: «این تساوی برای هر تابع و هر گامی درست نیست. برای $e^x$، $\sin x$ و $\cos x$ در هر فاصله‌ای درست است، چون $n!$
سرانجام از $\lvert h\rvert^n$ بسیار سریع‌تر بزرگ می‌شود. ولی برای میدان سیم‌پیچ هادی، بسط به دور مرکز فقط تا فاصله‌ای برابر با شعاع، ۱۰ سانتی‌متر، به مقدار
درست می‌رسد. در ۱۲ سانتی‌متری، افزودن جمله‌های بیشتر خطا را بزرگ‌تر می‌کند.»
And after `eq-ch01-smallangle`: «بسط کامل تابع نمایی $e^x=1+x+\dfrac{x^2}{2!}+\dfrac{x^3}{3!}+\cdots$ است.»

**M5 (MISLEADING)** `_01-e-gradient.qmd:83`. Now: «هر سانتی‌متر حدود ۴ میکروتسلا از میدان کابل کم می‌کند.»
Problem: 4 µT/cm is the rate at that point only. How I know: the field at 5, 6, 7 cm is 20.0, 16.7, 14.3 µT, so the first
centimetre removes 3.3 and the second 2.4. The Taylor lesson has just taught why.
Corrected: «آهنگ کاهش در این نقطه ۴ میکروتسلا بر سانتی‌متر است. نخستین سانتی‌متر در عمل ۳٫۳ میکروتسلا کم می‌کند، چون شیب با دور شدن کوچک‌تر می‌شود.»

**M6 (MISLEADING)** `_01-z-closing.qmd:135`, answer 16. The answer gives 0.020 m from the formula and 1.8 cm from the direct sum,
without a decision, and drops the second root.
How I know: at 2.02 cm the true angle is **5.5°**, over Zohreh's limit; the true limit is 1.82 cm. The quadratic also has the root
0.494 m: beyond about 49 cm the angle is again under 5° (true values 5.05° at 49 cm, 4.95° at 50 cm).
Corrected, replace the last two sentences: «معادله $z^2-0.514z+0.01=0$ دو پاسخ دارد: ۰٫۰۲۰ و ۰٫۴۹ متر. نزدیک صفحه وسط، پاسخ نخست حد را می‌دهد.
جمع میدان تکه‌های سیم حد را ۱٫۸ سانتی‌متر نشان می‌دهد و در ۲ سانتی‌متری زاویه واقعی ۵٫۵ درجه است. پس زهره باید ۱٫۸ سانتی‌متر را به کار ببرد. دورتر از ۴۹
سانتی‌متر نیز زاویه کمتر از ۵ درجه است، ولی میدان آنجا بسیار ضعیف است.»

## UNCLEAR

**U1 (UNCLEAR)** `_01-g-divergence.qmd:18–33`; also the opening file, line 11. The symmetry that the whole answer rests on is stated only in the summary. Step 2
multiplies the wall's area by *one* B_ρ, which is allowed only if B_ρ is the same all around. Without symmetry, axis readings do
not determine the field: adding (Gz, 0, Gx) changes nothing in B_z on the axis but changes the field beside it.
Corrected, add before «نقشه راه»: «سیم‌پیچ گرد به دور محور خود متقارن است. پس $B_\rho$ در همه نقطه‌های دیواره که $z$ یکسان دارند برابر است.»
Opening, line 11: «شاید عجیب باشد، ولی چون سیم‌پیچ گرد است و اطراف ظرف فقط هواست، اندازه‌گیری‌های روی محور برای پاسخ کافی است.»

**U2 (UNCLEAR)** `_01-c-taylor.qmd:59`. Now: «جمله‌های $h^2$ حذف می‌شوند و خطای باقی‌مانده از مرتبه $h^2$ است». The two h² are different things;
the division by 2h is not mentioned.
Corrected: «جمله‌های $h^2$ حذف می‌شوند و نخستین جمله مزاحم با $h^3$ متناسب است. پس از تقسیم بر $2h$، خطای مشتق از مرتبه $h^2$ می‌شود، در حالی که خطای
تفاضل یک‌سویه از مرتبه $h$ است.»

**U3 (UNCLEAR)** Notation $B_z(0)$. In `_01-c-taylor.qmd:87` $B''_z(0)$ means the **centre** (z = 0); in the rectangle, the disc mean, the
summary (`_01-z-closing.qmd:23`) and exercise 16 $B_z(0)$ means **on the axis** (ρ = 0). In exercise 16 a reader can take 3.14 mT.
Corrected, summary: «$B_\rho(\rho,z)\approx-\frac\rho2\,B'_z(0,z),\qquad B_z(\rho,z)\approx B_z(0,z)-\frac{\rho^2}{4}\,B''_z(0,z)$» and exercise 16:
«با نسبت $B_\rho/B_z$، که $B_z$ میدان روی محور در همان $z$ است،». Taylor self-test: «مشتق دوم در مرکز $-942$ میلی‌تسلا بر متر مربع است.»

**U4 (UNCLEAR)** `_01-i-curl.qmd:60`. «کاملاً درست» is concluded from a formula that is only a first term. The conclusion is true, but for
another reason: symmetry.
Corrected: «حرف هادی درباره جهت میدان، در این صفحه کاملاً درست است، نه فقط تقریبی: دو سوی صفحه وسط قرینه یکدیگرند و مؤلفه شعاعی باید در خود صفحه صفر باشد.»

**U5 (UNCLEAR)** `diagrams/ch01-gradient.tex:7` and its caption. «هرچه سطح‌های هم‌تراز به هم نزدیک‌تر باشند، گرادیان بزرگ‌تر است» holds only if
neighbouring levels differ by the **same** step. The circles (8, 12, 17, 24 mm) have steps of 1/r in the ratio 2.4 : 1.4 : 1.
Corrected: radii 8, 10, 13.3, 20 mm (equal steps of B), arrows starting on the new circles with length ∝ 1/r²; caption: «اگر
سطح‌ها با گام‌های برابر رسم شوند، هرچه به هم نزدیک‌تر باشند گرادیان بزرگ‌تر است.»

**U6 (UNCLEAR)** Conditions missing in proofs and definitions.
- `_01-z-closing.qmd:145`: the area argument is for 0 < h < π/2. Add: «برای $h$ منفی نیز نسبت همان است، چون صورت و مخرج هر دو علامت عوض می‌کنند.»
- `_01-z-closing.qmd:188`: add «در اینجا $c$ عددی مثبت است.»
- `_01-j-potential.qmd:19`: «در ناحیه بدون جریان، گردش میدان صفر است» contradicts the warning at line 62. Corrected: «در ناحیه‌ای بدون جریان و بدون
  سوراخ، گردش میدان ثابت روی هر مسیر بسته صفر است.»

## WISH: what Chapters 2, 7 and 11 use and do not find here

**S1 (WISH)** Derivative of a **vector** in time. Chapter 11 uses it in `_11-b-precession.qmd:15–40` (constant length because the
change is perpendicular) and in the rotating-frame proof (`_11-z-closing.qmd:190`, product rule for number times vector). Chapter 1 defines the derivative of
numbers only. Add in e-gradient after `eq-ch01-dot`: «مشتق بردار، بردار مشتق مؤلفه‌هاست: $d\mathbf a/dt=(\dot a_x,\dot a_y,\dot a_z)$. قاعده حاصل‌ضرب برای
ضرب عدد در بردار، ضرب داخلی و ضرب برداری نیز برقرار است. از $\mathbf a\cdot\mathbf a=a^2$ به دست می‌آید $2\,\mathbf a\cdot d\mathbf a/dt=d(a^2)/dt$. پس اگر
تغییر بردار همیشه بر خودش عمود باشد، طول آن ثابت می‌ماند.» (The cross product is defined one lesson later: put that word there if needed.)

**S2 (WISH)** Two rules for Chapter 7 (`_07-l-potential.qmd:43–44`, `_07-z-closing.qmd:135–143`), to add to derivation 5: «برای تابع $f$ و میدان
$\mathbf F$: $\nabla\times(f\mathbf F)=\nabla f\times\mathbf F+f\,\nabla\times\mathbf F$. همچنین $\nabla(1/r)=-\mathbf r/r^3$، چون
$\partial r/\partial x=x/r$ است.» Chapter 7 also uses the solution cos θ/r² of Laplace's equation; `eq-ch01-sphlap` covers only
functions of r. Either Chapter 7 checks it in Cartesian form (z/r³), or this chapter gives the θ term. Chapter 7 writes
B = −∇ψ and this chapter B = +∇ψ; line 25 here allows both, but Chapter 7 should say that it uses the minus sign.

**S3 (WISH)** Knowledge lost from the first draft, one line each: the **splitting** form of Helmholtz's theorem, F = −∇φ + ∇×A (only
uniqueness is kept), and the reading of ∇ as an operator, which explains the signs · and ×. Add to j-potential after line 68:
«شکل دیگر همین قضیه می‌گوید هر چنین میدانی جمع یک گرادیان و یک کرل است: $\mathbf F=-\nabla\phi+\nabla\times\mathbf A$.» Add after `eq-ch01-divergence`:
«نماد $\nabla\cdot\mathbf F$ یادآور ضرب داخلی است: سه مشتق جزئی به جای مؤلفه‌های بردار نخست نشسته‌اند.» The other removals in the plan are right.

## Checked and correct

- Near-axis expansion: both formulas, the sign of B_ρ, and the next terms +ρ³B'''/16 and +ρ⁴B''''/64. Error at the vessel 0.38 %, with
  the next terms 0.045 %. Exact: 1.0817 mT, 13.14°.
- Taylor table, central difference, quadrature table. Simpson's factor 16 appears from 48 to 96 steps (−0.0049 to −0.00035 %). Slopes in exercise 17: 1.0, 2.0, 4.0.
- Exercise 18: total error reaches 1 % at 3.98 cm.
- Concomitant part 4.5 mT and 3.37 µT; disc means 1.083 and 1.092 mT; count of turns 100.
- Cylindrical and spherical formulas; all derivations, line by line (conditions in U6); Helmholtz uniqueness; the "no hole" condition; half the curl for the wheel.
- Figures: field lines keep their flux to 2×10⁻⁵; arrows, angles, circulation directions, equal areas and the wheel's sense agree with the text.
- The plan's table «Corrected statements»: every row re-derived is right, except "div B = 0 only forbids ends" (see M1). The row on the Gaussian line shape is also right: Chapter 2 derives the Lorentzian from a single exponential decay.
- Sources: NIST pages opened (μ₀ and γ/2π = 42.577478461 MHz/T, CODATA 2022); PDG review opened, it supports the sentence on monopoles.

## Not checked

- Chapters 15, 27, 29, 31, 47 are still old text, so the forward references to them were not tested.
- The printed page layout was not reviewed; the figures were viewed from their PDF files.
