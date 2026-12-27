# Chapter 10, student review

Print: `_render/accept-ch10/p-p08.png` to `p-p55.png`, read once in order. Pages are printed page numbers.
Counts: **WRONG 2, MISLEADING 5, UNCLEAR 11, WISH 4** (22). I redid the studio and the helium count with my own short program.

**Verdict.** The question of the litres carries the main path to the end; I wanted the answer on every page to p33. The studio is
solvable with what is given. The weakest point is the lower limit of the helium range, which the chapter's own advice breaks.

## 1. The story in six sentences

1. Zohreh needs 567 MJ removed, divides by the heat of evaporation and gets 220,000 litres; Maryam doubts the table values.
2. The first law is fine, but the specific heat falls because the vibration steps become taller than k_BT: 384 MJ, not 567.
3. Cold helium gas can take 73 times more than evaporation, if it leaves warm.
4. The second law says: take heat at the highest possible temperature; so nitrogen does 293 to 77 K.
5. Supports, radiation and gas leak about 0.5 to 1.3 W, small beside the metal's heat.
6. Order: 1370 L to cool from 77 K, 3600 L with filling and transfer loss, on the assumption η = 0.5.

Breaks: the promised "error" in Zohreh's sentence never returns (M1); the "physical" limits do not hold for the recommended slow
filling (W1); after p33 the thread is gone until the studio, which is about another machine (the text says so honestly).

## 2. The lessons

| Lesson | The idea as I understood it | Opening question answered? | First stop | New use? |
|---|---|---|---|---|
| 10.2 First law | Draw the border, count what crosses; at constant pressure heat = change of enthalpy | No: error announced, never shown | p9, "Q depends on path, but…" | Yes (175 g/h) |
| 10.3 Boltzmann | Each extra k_BT divides the probability by e | Yes | p11–12, steps 3–4 | Yes |
| 10.4 Heat capacity | Vibrations with steps above k_BT take no heat | Yes | p14–15, Θ_D = 344.5 K > 293 K | Yes |
| 10.5 Helium | The cooling power is in the cold gas | Yes | p19, h_g only as a drawing | Partly (U6) |
| 10.6 Second law | Cold heat costs at least (T0−T)/T | Yes | p21, dS = dQ/T | Yes, by the formula |
| 10.7 Conduction | (A/L) times an integral that needs only the end temperatures | Yes | p25, figure with RRR | Yes |
| 10.8 Radiation | T⁴, so a shield in between wins | Yes | p28, ε12 is given, not derived | Yes |
| 10.9 Litres | The metal decides the order; η is assumed | Yes | p31, "two physical limits" | Yes |
| 10.10 Counting | Entropy = log of the number of microstates | Yes | p35, second derivative of ln Z | Only repeat |
| 10.11 Noise | 4k_BTRΔf | Yes | none | Yes (studio) |
| 10.12 Below 4.2 K | Two kinds of particle; the field moves entropy | Yes | p39, formula with μ | Only B/T |

**Guesses.** Right: 10.3 (<1e-10), 10.5 (tens of times), 10.6 (70), 10.7 (20), 10.8 (<1/1000), 10.9 (<1 %), 10.10 (20),
10.11 (half a µV), 10.12 (heat spreads). Partly: 10.2 (I said "some pushes the air", no number). Wrong: 10.4 (I said one tenth;
it is under 7 %). This was the most useful one. My self-test answers agree with 10.17, as do exercises 1–11 and 13.
Not done: 12 and 14.

**Can I tell the four apart?** Internal energy, heat and enthalpy: yes, after p9 (the litre of helium with 646 J of pushing work is
what made it clear). Entropy: on the main path only as a bookkeeping number; it gets a meaning on p34, after the main path ends.

**Do I believe 1370 L?** Yes as an order of magnitude. Law: energy balance, gas not warmer than the metal, (T0−T)/T. Table: c(T),
gas enthalpy, L_v. Assumption: η = 0.5, uniform metal temperature, all parts copper or steel, estimated mass; the 0.8 is from one report.
I had to collect this from p31–33 and p52–53 (U8).

## 3. Findings

### WRONG

**W1 (WRONG)** p20 table 10.3, p31 table 10.9, p33, p46. Now: «هر دو ستون حدند؛ مصرف واقعی میان آن‌ها است»، «ستون نخست و آخر دو حد فیزیکی‌اند»، «حدود ممکن ۷۴۰ تا ۱۰۲۰۰ لیتر».
Problem: η = 1 in eq. 10.8 is the lower limit only if the whole metal has one temperature at each moment. Figure 10.7 (right), the
recommended method, shows the opposite: cold below, warm on top, and the gas leaves at the temperature of the *warm top*. Then the
consumption can fall below the "limit". Self-test 10.5-2 itself says "the *warmest* part of the metal". Table 10.13 («فلز هم‌دما») and p53 admit
the condition; the pages where the decision is made do not.
How I know: if all gas leaves at the starting temperature, 26.0 MJ/(20.56+386.5 kJ/kg) = 63.9 kg = **510 L** from 77 K (not 740), and
383.6 MJ/1526.6 kJ/kg = 251 kg = **2020 L** from 293 K (not 3910). For 1 kg copper: 0.41 and 0.11 L (not 0.80 and 0.15).
Corrected, caption 10.9: «ستون نخست حد بالا است. ستون آخر کمترین مصرف است اگر دمای همه فلز در هر لحظه یکسان باشد. اگر پایین فلز سرد و بالای آن گرم بماند، گاز از بخش گرم بیرون می‌رود و مصرف می‌تواند از این هم کمتر شود.»
After the table: «کمترین مقدار ممکن وقتی است که همه گاز تا پایان در دمای آغازین فلز خارج شود: حدود ۵۱۰ لیتر از ۷۷ کلوین و ۲۰۲۰ لیتر از ۲۹۳ کلوین.»
Zohreh's sheet, p33: «برای فلز هم‌دما، محدوده ۷۴۰ تا ۱۰۲۰۰ لیتر». Same change on p20 and p46.

**W2 (WRONG, small)** p26. Now: «بقیه گرما، یعنی ۱٫۰۳ وات، در ۵۰ کلوین گرفته می‌شود.»
Problem: 1.03 W is what *arrives* at 50 K through the upper half (146.6 × 0.007). 0.07 W of it goes on to 4.2 K, so the cooler takes 0.96 W.
"The rest" is 1.10 − 0.07, a different sum: 1.10 W is the rod without the connection. In a chapter about balances I tried to close this one and could not.
Corrected: «از دیواره گرم ۱٫۰۳ وات به نقطه ۵۰ کلوین می‌رسد. سردساز ۰٫۹۶ وات آن را می‌گیرد و فقط ۰٫۰۷ وات به ۴٫۲ کلوین می‌رود، یعنی ۶ درصد مقدار میله بدون اتصال.»

### MISLEADING

**M1 (MISLEADING)** p8. Now: «این جمله عادی به نظر می‌رسد، ولی خطایی در آن هست که بعداً در شمارش هلیوم خود را نشان می‌دهد.»
Problem: it never does. The count failed because of constant c and the ignored gas (p33 lists the three causes), and p11 says her calculation
was right by the first law. The book also goes on speaking like Zohreh: «گرمای فلز چقدر است؟» (fig. 10.1), «گرمای جرم سرد بالاتر از … قرار دارد» (fig. 10.5).
Corrected: «این جمله عادی به نظر می‌رسد، ولی از نظر فیزیک دقیق نیست. آیا فلز گرم، «گرما» در خود دارد؟» And after «ولی «گرما در خود» ندارد»:
«در این فصل «گرمای فلز» کوتاه‌شده این عبارت است: گرمایی که باید از فلز گرفت تا به ۴٫۲ کلوین برسد.»

**M2 (MISLEADING)** p9. Now: «Q و W به مسیر بستگی دارند، ولی تفاضل آن‌ها فقط به آغاز و پایان بستگی دارد. همین ویژگی به زهره اجازه می‌دهد گرمای لازم را بدون دانستن برنامه سرد کردن حساب کند.»
Problem: if Q depends on the path, she may *not* compute Q without the path. The real reason comes one paragraph later: at constant pressure Q = ΔH.
Corrected: keep the first sentence, delete the second. After «گرما برابر تغییر آنتالپی است» add: «آنتالپی فقط به آغاز و پایان بستگی دارد. به همین دلیل زهره می‌تواند گرمای لازم را بدون دانستن برنامه سرد کردن حساب کند.»

**M3 (MISLEADING)** p14–15. Now: «اگر دما بالا باشد، هر نوسانگر به طور میانگین k_BT انرژی دارد»، used at 293 K; on the next page Θ_D of copper is 344.5 K.
Problem: the condition was k_BT ≫ hf. At 293 K the fastest vibrations have hf = 1.18 k_BT, so the condition fails and I did not know why 393 fits 389.
From eq. 10.6 at x = 1.18 the energy is only 0.52 k_BT, but its *derivative* is 0.89 k_B. The heat capacity recovers much earlier than the energy.
Corrected, after Θ_D: «دمای اتاق از دمای دبای مس بالاتر نیست. با این حال ظرفیت گرمایی به مقدار کلاسیک نزدیک است: حتی برای تندترین نوسان، مشتق معادله ۱۰.۶ در ۲۹۳ کلوین ۸۹ درصد k_B است. نوسان‌های کندتر از این هم به k_B نزدیک‌ترند.»

**M4 (MISLEADING)** p31 and answer 10.9-1. Now: «نسبت این دو کمتر از ۱ درصد است. پس هلیوم سفارش را فلز تعیین می‌کند، نه نشت.»
Problem: the comparison is in joules, the order in litres. The chapter has just taught that a joule taken at 4.2 K costs far more helium than one at 77 K.
0.22 MJ is 4 L if the gas leaves at 77 K, but 88 L if it only evaporates, i.e. 6 % of 1370 L. The conclusion stands; the reason as printed does not prove it.
Corrected: «نسبت این دو کمتر از ۱ درصد است. این گرما حتی اگر فقط با تبخیر گرفته شود، ۸۸ لیتر هلیوم می‌خواهد. پس بخش بزرگ سفارش را فلز تعیین می‌کند، نه نشت.»
Answer 1: «… حتی اگر فقط با تبخیر گرفته شود، ۴۴ لیتر است: حدود ۳ درصد مصرف.»

**M5 (MISLEADING)** p44–45, check of the studio. Now: «یک حلقه سرد آزمایشی بسازید و Q آن را اندازه بگیرید» with limit Q ≥ 410.
Problem: 410 belongs to R + R_s, i.e. the loop *with the sample inside*. An empty test loop has Q = ωL/R and must reach 4.91/0.0110 = 445. An empty loop with
Q = 420 would be accepted although it fails the group's condition.
Corrected, p44: «یک حلقه سرد آزمایشی بسازید و Q آن را با نمونه درون حلقه اندازه بگیرید.» p45, add: «اگر حلقه بدون نمونه اندازه‌گیری شود، حد پذیرش ۴۴۵ است، چون R_s در مدار نیست.»

### UNCLEAR

**U1 (UNCLEAR)** p10, eq. 10.3. **The first place where I could only believe.** Eq. 10.1 has U, Q, W; suddenly mass flow carries *enthalpy*, not internal energy, and no line connects them.
Add before the equation: «هلیومی که وارد می‌شود، افزون بر انرژی درونی خود، با کار pV به درون رانده می‌شود؛ هنگام خروج هم همین‌طور. پس هر کیلوگرم با خود U+pV، یعنی آنتالپی، می‌آورد و می‌برد.»

**U2 (UNCLEAR)** p12, step 4. Now: «تابع پیوسته‌ای که جمع را به ضرب تبدیل می‌کند تابع نمایی است: f(E)=e^{−βE}.» Where does the minus come from? A growing exponential also turns sums into products.
Add: «علامت منفی از تجربه می‌آید: در تعادل، حالت‌های پرانرژی‌تر کم‌احتمال‌ترند.»

**U3 (UNCLEAR)** p21, eq. 10.9. «برگشت‌پذیر» is used without explanation, and dS = dQ/T falls from the sky; the meaning comes on p34. The example of one joule (p22) is what convinced me.
Put it *before* the definition, and add: «فرایند برگشت‌پذیر فرایندی است که با تغییری بسیار کوچک در دما یا فشار وارونه می‌شود؛ مثلاً گرما میان دو جسم با دمای تقریباً برابر. معنای آنتروپی را، که شمارش حالت‌ها است، بخش ۱۰.۱۰ می‌گوید؛ اینجا فقط حساب آن را لازم داریم.»

**U4 (UNCLEAR)** p25, fig. 10.9. The most visible thing in the figure, the hump of copper near 20 K and the fall below it, is not explained. The text says only impurities remain, so I expected a flat line.
Add: «زیر حدود ۲۰ کلوین مانع‌ها دیگر کم نمی‌شوند، ولی گرمایی که هر الکترون می‌برد با T کم می‌شود. پس رسانندگی دوباره پایین می‌آید.»

**U5 (UNCLEAR)** p25 and p40: figures before their words. Fig. 10.9 stands directly under the heading and is labelled «RRR برابر ۳۰۰»; RRR is explained below it. Fig. 10.14 stands *above* the heading «جابه‌جا کردن آنتروپی با میدان»: spins, two steps and fields without one word. Move both after their first paragraph. All other figures come after their words.

**U6 (UNCLEAR)** p19–20. h_g(T) appears only as a drawn line, so I could check the column η = 0 but not η = 1, the number that matters. The line is almost straight: 1506/288.8 = 5.2.
With this one number I got 3860 L and 730 L (print: 3910 and 740).
Add under fig. 10.6: «خط تقریباً راست است: هر کیلوگرم گاز برای هر کلوین حدود ۵٫۲ کیلوژول می‌گیرد، پس h_g ≈ 5.2 (T − 4.2) کیلوژول بر کیلوگرم.»

**U7 (UNCLEAR)** p16. «فولاد در سردترین بخش بیست برابر مس گرما می‌گیرد.» Why? By the lesson's explanation (frozen vibrations) both metals should fall alike. One sentence with the cause is needed; I cannot give it from this chapter. If it is left out on purpose, say so.

**U8 (UNCLEAR)** p33. Which part of 1370 is law, table or assumption is spread over p31–33 and p52–53. Add after Zohreh's note: «در این عدد سه نوع ورودی هست. قانون: موازنه انرژی، و اینکه گاز از فلز گرم‌تر نمی‌شود. جدول: گرمای ویژه، آنتالپی گاز و گرمای تبخیر. فرض: η برابر ۰٫۵، فلز هم‌دما، و جرم قطعات غیررسانا. فرض η از همه نامطمئن‌تر است: با ۰٫۲۵ عدد به ۲۳۸۰ لیتر می‌رسد.»

**U9 (UNCLEAR)** p35–38. C is heat capacity on p35 and, one page later, a capacitor; h is Planck's constant (p13) and enthalpy (p10, p19). I stopped at «ظرفیت خازن حذف می‌شود». On p36 write: «در این درس C ظرفیت خازن است، نه ظرفیت گرمایی.» On p13: «h ثابت پلانک است، نه آنتالپی.»

**U10 (UNCLEAR)** p13. Now: «اختلاف ۱۵ درصدی بیشتر از آن است که گرمای تبخیر در دمای پایین‌تر کمی بزرگ‌تر است.» I first read "greater than that…". Corrected: «علت اصلی این اختلاف ۱۵ درصدی این است که گرمای تبخیر در دمای پایین‌تر کمی بزرگ‌تر است.»

**U11 (UNCLEAR)** p35, eq. 10.16. The two derivatives of ln Z are only stated, and section 10.18 does not contain them. Either two lines there, or cut (section 6 below).

### WISH

**S1 (WISH)** p33. The three causes are in words only. A four-row ladder would be the best table of the chapter:

| گام | هلیوم (لیتر) | چند برابر کمتر |
|---|---|---|
| حساب نخست: گرمای ویژه ثابت، فقط تبخیر | ۲۲۱۰۰۰ | |
| گرمای ویژه واقعی | ۱۴۹۶۰۰ | ۱٫۵ |
| نیتروژن تا ۷۷ کلوین | ۱۰۲۰۰ | ۱۵ |
| نیمی از ظرفیت گاز سرد | ۱۳۷۰ | ۷ |

It also shows what the text hides: the falling heat capacity, the longest lesson, is directly the *smallest* factor; it matters because it makes nitrogen so effective.

**S2 (WISH)** p42. The studio promises no time. Say: «با ماشین حساب حدود ۹۰ دقیقه» (my estimate, not tested on people).
**S3 (WISH)** p47, exercise 14. The printed functions need coefficients and a gas table that are not printed; say where the program file is.
**S4 (WISH)** p17, p22, p28–30: numbers hide the idea. P17 has about 20 numbers in two paragraphs; keep 9 K against 3.9 K and the 0.5 mJ. On p28–30 radiation passes through 384, 540, 0.26, 626, 0.35, 1, 21; table 10.8 alone would carry it.

## 4. The studio, done before reading the answer

| Task | Mine | Print |
|---|---|---|
| δ warm, cold | 44.8 and 15.7 µm | 44.9 and 15.7 |
| R, four cases | 4.52, 2.64, 22.6, 8.99 mΩ | same |
| R_s | 0.010, 0.004, 1.28, 1.00 mΩ | same |
| Gain small, large | 1.36 and 2.16 | same |
| Largest gap (2× condition) | between 12.5 and 13 mm | 12.7, rounded to 12 |
| Q and bandwidth | 492 and 4.3 kHz | same |
| Nitrogen, 8 h | 0.91 L | same |
| Smallest Q | 409 with sample, 445 without | 410 (M5) |

Every formula is on p43–44, so it is solvable. R_s and L are given without origin: I could use them, not judge them. Task 4 needs trial and error; say so.
The result (small coil warm, large coil cold) surprised me and is the best part.

## 5. Derivation lines I could not get from the line before

Eq. 10.3 (U1); the sign in f(E) (U2); eq. 10.9 (U3); "number of waves below f grows as f³" (p15, believed; the picture of counting points in a ball is missing);
ε12 (p28); 2.13 (p29, from a source); eq. 10.16 (U11); eq. 10.20 (p39); dF (p52). All other lines I could follow. Eq. 10.8, 10.10 and 10.11 are very clear.

## 6. What I could lose without missing it (about 4 pages)

| Passage | Length |
|---|---|
| p35–36 derivatives of ln Z, fluctuations, two-state peak, regenerator (exercise 12 and self-test 3 go too) | 1.2 pages |
| p40 magnetic cooling with fig. 10.14 (or five lines) and p52 derivation 4: step 4 alone gives the result, free energy is used nowhere else | 1.2 pages |
| p39 formula with μ, and the free-electron value 0.50 against 0.695 | 0.3 page |
| p53 the code listing (keep the two paragraphs on checking) | 0.4 page |
| p22 «۴۳۰۰ تا ۴۸۰۰ وات بر وات», p32 «۸۹ روز», p13 the check at 63 K | 0.2 page |
| p28–30 numbers that table 10.8 repeats | 0.4 page |
| p20–21 the two ratios 749 and 700 (keep 749) | 0.1 page |

Too thin: entropy on the main path (U3), h_g (U6). Too dense: p17, p28–30, p39.
**Where I would have stopped:** not before p33. On p35, because the main question is answered and ln Z serves nothing I still want to know. I would have jumped to the studio.

## 7. The ten changes that would help most, in order

1. W1 lower limit. 2. M5 Q with or without sample. 3. S1 ladder table with U8. 4. M2 why the path does not matter. 5. M1 the promised error.
6. U1 enthalpy of the flow. 7. U3 entropy: example first, "reversible" explained. 8. M3 room temperature against Θ_D. 9. U5 and U4 figures 10.9 and 10.14. 10. The cuts of section 6.

## 8. Not checked

The sources; the table values (specific heat, enthalpy, emissivity); the integrals behind table 10.4 and the upper nitrogen figure of 1430 L;
exercises 12 and 14; the cause for steel (U7). My helium program interpolates table 10.2 coarsely (373 MJ against 384), so it confirms η = 1 only to a few percent; the 510 and 2020 L use the printed 26.0 and 383.6 MJ. References to other chapters print as `?@sec`.
