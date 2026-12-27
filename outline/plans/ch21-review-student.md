# Chapter 21, student review

Read: p08 to p46 (image numbers; printed page = image minus 1), once, in order. All guesses, self-tests, "گام شما" and the exercises
were done before opening the answers, except 21.2, 21.4 and 21.11, which I only read with their answers. My arithmetic: `_render/review-ch21-student/s.py`, `t.py` (own code from equations 21.5 and 21.6).
I did not read the plan, the chapter source, chapter 22, sources or other reviews.

**Counts: WRONG 0, MISLEADING 5, UNCLEAR 11, WISH 4.**

## Findings

### MISLEADING

**M1 (MISLEADING)** p36, summary, last paragraph; also p34, «چه چیزی پاسخ را عوض می‌کند؟», item 1.
Now: «پاسخ عوض می‌شود اگر میدان در محل سیم به حدود ۱۲ تسلا یا بیشتر برسد».
Problem: the chapter's own rule is at most 70 percent on the load line. By that rule NbTi fails much earlier. Example 21.3, half a page above the
summary, shows it already failing at 10 T and 1.9 K (0.78).
How I know: the load-line ratio can never be below B/B_c2. With 0.7 the limit is 0.7 × 10.68 = 7.5 T at 4.2 K and 0.7 × 13.5 = 9.5 T at 1.9 K,
even with unlimited superconductor. 12 T is reached only by giving up the rule. I would have told Hadi "12 T" and been refuted by example 21.3.
Corrected, summary: «پاسخ در دو حالت عوض می‌شود. حالت نخست میدان قوی‌تر است: با حد ۷۰ درصد روی خط بار، نایوبیوم–تیتانیوم در ۴٫۲ کلوین حداکثر تا حدود ۷٫۵ تسلا و در ۱٫۹ کلوین تا حدود ۹٫۵ تسلا در محل سیم به کار می‌آید. با حاشیه کمتر تا نزدیک ۱۲ تسلا هم به کار رفته است. حالت دوم دمای کار بالاتر، مانند ۲۰ کلوین، است.»
Add to item 1 on p34: «نسبت روی خط بار هرگز از $B/B_{c2}$ کمتر نمی‌شود؛ پس حد ۷۰ درصد، میدان را در ۴٫۲ کلوین به $0.7\times10.68=7.5$ تسلا محدود می‌کند.»

**M2 (MISLEADING)** p29 to p31, the comparison with Hadi's sheet.
Now: «پس نزدیک چهار برابر از اختلاف هادی فقط اختلاف مقدار مس است. عامل دوم جهت میدان است.» Two pages later the 3400 of the sheet turns out to be a
tape in *perpendicular* field («برگه روی میز بهترین نوار بود»).
Problem: field direction therefore explains nothing of Hadi's factor. I had already explained the gap to myself with the parallel curve, and had to undo it. The real
second factor is the 2018 tape against the best tape of 2025.
How I know: 1190/316 = 3.8 (copper); 3400/1190 = 2.9 (newer tape, same perpendicular field); 3.8 × 2.9 ≈ 10.8, about the 10.3 of the sheets.
Corrected, after the sentence about the best tape: «اکنون اختلاف ده برابری هادی روشن است: حدود ۳٫۸ برابر آن از مقدار مس است و حدود ۲٫۹ برابر از برتری بهترین نوار ۲۰۲۵ بر نوار ۲۰۱۸، هر دو در میدان عمود. جهت میدان در این اختلاف نقشی ندارد، ولی در مقایسه برگه‌های دیگر باید آن را پرسید.»
Also change «عامل دوم جهت میدان است.» to «شرط دومی که هر برگه باید بگوید جهت میدان است.»

**M3 (MISLEADING)** p32, «ایده اصلی» of lesson 21.9.
Now: «… سیم NbTi با مس کم از نوار سال ۲۰۱۸ در میدان عمود عقب نمی‌ماند.»
Problem: Hadi's tape is not from 2018. The page before says today's tapes carry 1700 to 3400, so 1.4 to 2.9 times that NbTi wire. The box to remember gives the
old race and hides that the tape wins it. The honest and stronger point comes one lesson later: winning it is of no use here.
Corrected: «مقایسه چگالی جریان دو رسانا فقط با میدان، دما، جهت میدان و مقدار مس یکسان معنا دارد. با این شرط‌ها، برتری ده برابری نوار روی برگه به کمتر از سه برابر می‌رسد.»

**M4 (MISLEADING)** p34, table 21.7 (decision table).
Problem: p33 says in bold that force and protection, not critical current, limit this coil, and the main idea names «تنش، حفاظت». The table has neither row. From the table
alone the tape loses only on joints, length and price, so the strongest argument against Hadi is missing where the decision is made. The current row gives «بله» to all three.
Corrected, two rows (NbTi | Nb₃Sn | REBCO):
«گرما هنگام کوئنچ در ۵۰۰ آمپر | ۲۰ وات بر متر | به مقدار مس بستگی دارد | ۵۳۰ وات بر متر؛ ۲۷ برابر مس لازم است»
«تنش در سیم‌پیچ ده برابر نازک‌تر | — | — | حدود ۸۰۰ مگاپاسکال؛ بیش از مقاومت تسلیم نوار»

**M5 (MISLEADING)** p10, end of lesson 21.2.
Now: «چهار برداشت نادرست رایج است:» followed by four *true* bold sentences («جریان بی‌حد نمی‌برد» …).
Problem: read literally, the true sentences are called wrong. I re-read to see which side was meant.
Corrected: «ابررسانا چهار محدودیت دارد که اغلب فراموش می‌شوند:»

### UNCLEAR

**U1 (UNCLEAR)** p16, load line. Now: «این خط در ۷۴۴ آمپر و ۷٫۶۲ تسلا به منحنی $I_c$ می‌رسد».
Problem: the most important number of the lesson (0.67) appears without a method, and no figure shows the line. Example 21.1 again states 452 A and
6.03 T without a step. The temperature margin I could calculate for a new wire; the load-line ratio only after inventing a method. **This is the first place where I could not do the work myself.**
How I know: trial works in two lines and gives 744 A.
Add: «نقطه برخورد را با آزمایش پیدا می‌کنیم. در ۷۰۰ آمپر میدان ۷٫۱۷ تسلا و $I_c=866$ آمپر است؛ هنوز ۱۶۶ آمپر جا داریم. در ۷۵۰ آمپر میدان ۷٫۶۸ تسلا و $I_c=729$ آمپر است؛ ۲۱ آمپر از حد گذشته‌ایم. با درون‌یابی خطی: $700+50\times166/(166+21)=744$ آمپر.»
Also add a figure: I against B, the falling I_c curve at 4.2 K, the straight line from the origin, points (5.12 T, 500 A) and (7.62 T, 744 A), and the vertical distance to 1514 A.

**U2 (UNCLEAR)** p13, figure 21.3 and «نقص‌ها گردابه را نگه می‌دارند».
Problem: only 4 of 17 vortices sit on defects. Why do the other 13 not move? The caption says only the pinned ones withstand the force, and the bold sentence says no vortex may move.
Add: «گردابه‌ها یکدیگر را می‌رانند و آرایشی نسبتاً سفت می‌سازند. پس گردابه‌های میخکوب‌شده همسایه‌های خود را هم نگه می‌دارند.» (the expert should confirm the wording)

**U3 (UNCLEAR)** p13, «قانون فاراده در این حالت میدان الکتریکی $E=vB$ … می‌دهد».
Problem: the first place where I could only believe. The whole idea "motion means voltage" rests on this line, and it has no step.
Add: «مسیری به طول $\ell$ در راستای جریان بگیرید. در زمان $dt$ گردابه‌های نواری به پهنای $v\,dt$ از آن می‌گذرند. شار این نوار $d\Phi=B\,\ell\,v\,dt$ است؛ پس ولتاژ $d\Phi/dt=B\ell v$ و میدان الکتریکی $E=vB$ است.»

**U4 (UNCLEAR)** p08, p30, p31: Nb₃Sn.
Problem: the sheet says 1100 at 5 T; figure 21.10 and table 21.5 begin at 12 T with 1755 and print «—» at 5 T. More current in more field contradicts lesson 21.4. The
explanation (another wire, copper 1 to 1) is only in table 21.9, p43.
Add under table 21.5: «برگه Nb₃Sn در آغاز فصل، ۱۱۰۰ آمپر در ۵ تسلا، برای سیمی دیگر با مس ۱ به ۱ است و با ۱۷۵۵ آمپر این جدول مقایسه‌پذیر نیست.»

**U5 (UNCLEAR)** p21 to p23: three energies, no verdict on Zohreh's question.
Problem: 0.26 mJ (slip of 1 cm), 0.20 mJ (margin of 1 cm), 0.6 mJ (minimum quench energy). Does the 10 µm slip quench the magnet or not? p21 suggests yes; 0.26 < 0.6 on p23 suggests no.
How I know: per 2 cm the slip gives at most 0.52 mJ, just under 0.6 mJ.
Add on p23: «پاسخ به زهره: لغزش ۱۰ میکرومتری یک سانتی‌متر سیم حداکثر ۰٫۲۶ میلی‌ژول می‌دهد و به تنهایی کافی نیست. اگر دو سانتی‌متر یا بیشتر با هم بلغزد، گرما به مرتبه ۰٫۶ میلی‌ژول می‌رسد. پس حرکت سیم باید به چند میکرومتر محدود بماند.»

**U6 (UNCLEAR)** p09, p21, p25: three resistivities of cold copper, 1.55, 3.4 and 1.24 × 10⁻¹⁰ Ω m.
Problem: I took one for an error. The magnetic field raises the first to the second; nothing on p21 says so. The third is lower than copper itself and is explained only in the last line of derivation 4 (p42).
Add p21: «این مقدار بیش از دو برابر ۱٫۵۵ در آغاز فصل است، چون میدان مغناطیسی مقاومت ویژه مس سرد را زیاد می‌کند.»
Add p25: «$\rho_t$ از مقاومت ویژه خود مس، ۱٫۵۵، کمتر است، چون جریان عرضی بخشی از راه را بدون مقاومت از درون رشته‌ها می‌رود. مقدار بدون میدان را گذاشته‌ایم تا اتلاف کمتر از واقع برآورد نشود.»

**U7 (UNCLEAR)** p16 and p27: two different limits of 70 percent.
Problem: 70 percent of the *load line* (p16) and about 70 percent of *I_c at fixed field* for n above 35 (p27); p33 uses 70 percent of I_c once more for the price. After the warning box on p17 that these must not be mixed, I mixed them.
Add p27: «این درصدها نسبت $I/I_c$ در میدان ثابت‌اند و با حد ۷۰ درصد روی خط بار یکی نیستند.»

**U8 (UNCLEAR)** p17, p19: «دمای بحرانی در همین میدان ۷٫۱ کلوین» and «$T_c=8.03$».
Problem: no line says how. The student must notice that equation 21.5 is to be inverted.
Add p17: «این دما از معادله ۲۱٫۵ با شرط $B_{c2}(T)=B$ به دست می‌آید: $T_c(B)=9.2\,(1-B/14.5)^{1/1.7}$.»

**U9 (UNCLEAR)** p33, «سیم واقعی ما حاشیه بیشتری دارد و با همین قیمت حدود ۱۶۰ هزار دلار می‌شود».
Problem: I multiplied 1514 A × 76 km × 1.7 and got 196 thousand. The price holds at 6 T, so I_c at 6 T is needed.
Corrected: «سیم واقعی ما حاشیه بیشتری دارد: جریان بحرانی آن در ۶ تسلا حدود ۱۲۱۰ آمپر است. پس $1.21\times76000\times1.7$، یعنی حدود ۱۶۰ هزار دلار، می‌شود.»

**U10 (UNCLEAR)** p22, figure 21.7.
Problem: above about 7.9 K the cooling line is above the heat again. So the wire does not run away in this figure; it stops at 7.9 K. «بالاتر از ۶٫۸ کلوین گرما از خنک‌سازی بیشتر است» is untrue on the right-hand end of the figure.
How I know: 4.2 + 20/(9.1e-3 × 600) = 7.86 K.
Corrected caption end: «میان ۶٫۸ و ۷٫۹ کلوین گرما از خنک‌سازی بیشتر است؛ سیمی که از ۶٫۸ کلوین بگذرد خودبه‌خود به ۴٫۲ کلوین بازنمی‌گردد.»

**U11 (UNCLEAR)** p15, p16: $J_0$ is «مقدار سیم در ۵ تسلا و ۴٫۲ کلوین», 3000.
Problem: putting B = 5, T = 4.2 into 21.6 gives 2931. A careful reader tests exactly this first and suspects an own mistake. The remark is only on p43.
Add p16: «خود رابطه در ۵ تسلا و ۴٫۲ کلوین ۲۹۳۱ می‌دهد؛ این دو درصد اختلاف از گرد شدن ضریب‌های برازش است و در خطای آن جا می‌گیرد.» (the expert should confirm the cause)

### WISH

**S1 (WISH)** p33 to p34: two answers to Hadi are missing. (a) "Then keep the supply connected, as at 11.7 T." The text calls driven mode possible, then counts «با لحیم نه» against the tape. (b) "No liquid helium", the second half of the opening claim, gets only a clause in item 2. One sentence each before the decision.

**S2 (WISH)** p33: say what 27 times the copper means. 27 × 0.16 = 4.25 mm² is exactly the copper of the NbTi wire, so the coil becomes as large as before. This is the best argument of the chapter and it is left unsaid.
«یعنی حدود ۴٫۲۵ میلی‌متر مربع، درست به اندازه مس سیم نایوبیوم–تیتانیوم؛ سیم‌پیچ دوباره به همان بزرگی می‌شود.»

**S3 (WISH)** p18: the guess (which wire warms first) is never answered in words. After table 21.2: «پاسخ حدس: هسته یک‌تکه، چون هر گرم شدن کوچک در آن گرمای بسیار بیشتری آزاد می‌کند.»

**S4 (WISH)** p12: 1/√(2.5×10¹⁵) gives 20 nm, the text 22 nm. The triangular pattern is explained only in exercise 21.3. Add «(در آرایش مثلثی)».

## The points asked about

| Point | Verdict |
|---|---|
| Perfect conductor against superconductor | Settled. I guessed "the field stays"; equation 21.1 confirmed it for one, figure 21.2 refuted it for the other. The best lesson. Self-test 2 made me see why the order of cooling matters |
| Moving vortex, defects | Force and pinning energy clear. The voltage is believed, not understood (U3); the unpinned vortices are a hole (U2) |
| Critical surface and load line | I/I_c and temperature margin: yes, for another wire. Load line: not with the text alone (U1) |
| Flux jump as a loop | Clear; the four steps could be retold without the page. The 88 against 0.47 convinces. The last paragraph of p19 is too dense: a new argument (full jump, 17 mJ, 6 K) in three lines without its calculation |
| What copper does and does not do | The three tasks are clear, and so is that it does not carry current normally. That clinical wire is *not* cryostable is said well. The verdict on the slip is missing (U5) |
| Hysteresis and coupling | Hysteresis derivation can be followed. Coupling: figure clear, formula believed until derivation 4. Table 21.3 separates the two very well |
| Index n and closed circuit | Good; figure 21.9 does the work. Confusion of the two 70 percent (U7) |
| Five conductors | Too many numbers on p31: four paragraphs repeat values that the table also gives. Keep in the text one weakness for each conductor and leave numbers to the table |
| Final decision | Follows for joints, length and price. For force and protection it follows from the text but not from the table (M4). I could defend it against Hadi on size and price, not on driven mode or helium (S1) |

## The story in six sentences

Three sheets offer wire for a 3 T magnet and the tape carries ten times more. A superconductor carries steady current without loss as long as defects hold its vortices, and temperature, field and current
together set the limit. A real wire is split into thin twisted filaments in much copper, because thick ones jump and untwisted ones couple. A closed circuit also needs a high n and almost perfect joints.
Compared under equal conditions the tape loses most of its lead, and force and protection would not let the coil use the rest. So NbTi is ordered, until field or temperature rise.
Breaks: M1 (when the answer changes) and M2 (where the factor ten comes from). The opening question does carry the reader to the last main lesson.

## Lessons

| Lesson | Idea as understood | New use possible? |
|---|---|---|
| 21.2 | Zero resistance keeps flux; a superconductor expels weak field | Yes |
| 21.3 | Current is loss-free only while vortices stand still | Partly (U2, U3) |
| 21.4 | Critical current needs a field and a temperature; two margins | Temperature yes, load line no |
| 21.5 | Released heat grows as d², so thin filaments | Yes |
| 21.6 | Copper takes over current; the clinical magnet relies on no motion | Yes |
| 21.7 | One loss depends on filament, the other on twist and speed | Yes |
| 21.8 | "Superconducting" is not enough for a closed circuit | Yes |
| 21.9 | Compare only under equal conditions | Yes, after untangling M2 |
| 21.10 | Choose from the needs of the magnet | Yes, with M4 corrected |

## My answers before the printed ones

- Guess p10: stays (right for the perfect conductor only). Guess p18: the thick core (right).
- Self-tests: all 27 agree in substance. For lesson 21.9 no. 3 I asked for piece length instead of temperature.
- «گام شما», p36: 0.092 ppm/h; barely accepted. Agrees.
- Exercises (without 21.2, 21.4, 21.11): agree, including 21.5 (4.0 K, 0.52), 21.8 (33 kJ, 13 l, below 3.7 T), 21.9 (same power, half energy), 21.12 (2720 A, 0.59, 2.3 K, 22 W/m). In 21.12 I chose 4 to 1, because all margins improve and heat rises only 11 percent; the printed answer decides by the cost of superconductor. Good exercise, but it weakens «نسبت ۸ به ۱ برای این سه کار انتخاب شده است» on p23: 4 to 1 does these jobs almost as well at the same cross-section.

## Figures, density, where I would stop

- Figures before their words: 21.2 is cited on p10 and stands on p11, acceptable. Figure 21.4 names 940 A/mm² without its origin; add «(۵۰۰ آمپر بر ۰٫۵۳۲ میلی‌متر مربع)».
- Too dense: p19 last paragraph, p24, p31. Too short: load line (p16), voltage of moving vortices (p13).
- I would have stopped on p31, at the tenth current density on one page, and paused on p16 at the load line.

## The ten changes that help most

1. A figure and a two-line method for the load line (U1).
2. The field limit in the summary consistent with the 70 percent rule (M1).
3. The factor ten split into copper 3.8 and newer tape 2.9 (M2).
4. Rows for force and quench heat in the decision table (M4), with the 4.25 mm² sentence (S2).
5. The step from moving flux to E = vB (U3).
6. Why unpinned vortices also stay (U2).
7. The answer to Zohreh's 10 µm (U5).
8. The main idea of 21.9 without the 2018 tape (M3).
9. The three copper resistivities (U6) and the two 70 percents (U7).
10. Fewer numbers in the running text of p31, and the Nb₃Sn note (U4).

## Not checked

Sources and citations, prices, 2025 and 2026 facts, the stress of 80 MPa, the minimum quench energy beyond its order of magnitude, the companion program (not run), agreement with chapter 22.
References to other chapters print as `?@sec-…`, which is normal in a draft.
