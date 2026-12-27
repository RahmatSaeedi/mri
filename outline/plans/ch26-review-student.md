# Chapter 26, review by the student

Read: every page image p08 to p48, once, in order. Every guess, self-test, unfinished step and exercise 26.2 to 26.8 was answered
before the page with the answer was opened. Page numbers are **printed** numbers (image minus 1).
One check by calculation: `_render/review-ch26-student/t.py` (my own dipole sum, 25 **equal** rings, not the chapter's final radii).

**Counts: WRONG 4, MISLEADING 5, UNCLEAR 9, WISH 3.**

## The four questions of the coordinator

| Question | Could I? | Why |
|---|---|---|
| Magnetization turns twice as fast as the position | **Half.** | I can say why the side cubes must point down (four cubes, p. 15: excellent) and check that 2φ makes every share positive. I cannot say why 2φ and not, say, 1.8φ in between: the rule is put in and checked, not found. The real reason (only k = 2 leaves a term without position) is in 26.16 in complex numbers (U1). |
| Random errors partly cancel, a common turn does not | **No, not from the text.** | "Partly cancel" is stated with no reason or size (U2). For the common turn, the text gave me a wrong picture: all cubes turned by the same angle in the same sense. That does almost nothing (W1). |
| Paper and built magnet differ by ten | **Yes.** | 270 is what remains after large contributions of the rings were balanced against each other, for perfect cubes. Building errors are not in the program and add their own 1800; the turn left after clamping takes it to 2800. This is the best part of the chapter. |
| Estimate another ring by hand | **Yes, but I had to assemble it.** | From the unit on p. 15 and the average 1.5 I got 3.5 mT for 54 cubes at 163 mm. The formula for one ring is never printed (U3). A whole cylinder I can do with Example 26.1. |

## The story in six sentences

Zohreh's program says 270 ppm and she wants to drop the shim. A cube is a magnet without power, but it lives in a reverse field, so the
grade is chosen by coercivity at the hottest moment. Far away a cube is a dipole; turned by twice its position angle, every cube helps
the centre. Gaps cost three quarters of the ideal field, and different ring radii repair the open ends down to 270 ppm on paper. The cubes
pull, twist and warm up. The twist turns loose cubes in their pockets, so the built magnet has about 2800 ppm if they are clamped and about 18,000 if not, and the shim stays.

The opening question carries me to the last main lesson (26.10): yes, and the sentence on p. 24 «این جمله را به یاد بسپارید» helps.
My opening guess was 5,000 to 25,000; before p. 32 it was 2,000 to 3,000 clamped and 10,000 to 18,000 loose. The answer felt earned.

## WRONG

**W1 (WRONG)** p. 30, heading and text; also «چرخش مشترک» in Fig. 26.14, Table 26.9, Fig. 26.15, pp. 32-33.
Now: «خطایی که هم‌علامت است» … «جهت چرخش را گشتاور تعیین می‌کند، نه تصادف. در هر حلقه الگوی آن منظم است».
Problem: the reader understands "all cubes turn by the same angle in the same sense". That is harmless: by derivation 1 of 26.16 an equal
extra angle δ multiplies the field by a constant phase, so the uniform field only turns. The turn is **not** of one sign around the
ring; the pattern is never described.
How I know: own sum for 25 equal rings, change of the field over the 20 cm sphere, 0.95°:

| Turn of 0.95° | Change of B_z, peak to peak |
|---|---|
| all cubes, same sense | about 170 ppm |
| each cube in the direction of its torque | about 24,500 ppm |
| random sense for each cube (median of 20) | about 3,400 ppm |

(The chapter's 17,500 is for its final radii.) The torque changes sign in every quarter: as sin 2φ in all rings I looked at (0, 6, 12, both layers).
With b_z of p. 15 the change of a share is −½ sin 2φ · δ. The turn has the sign of sin 2φ, so **every cube loses**: that is the missing "same sign".
Corrected, ready to paste (heading and paragraph):
«**خطایی که الگو دارد**»
«جهت چرخش را گشتاور تعیین می‌کند، نه تصادف. اگر همه مکعب‌ها به یک اندازه و در یک سو می‌چرخیدند، تقریباً فقط جهت میدان کمی عوض می‌شد و یکنواختی می‌ماند. ولی علامت گشتاور در هر ربع دایره عوض می‌شود: میان ۰ و ۹۰ درجه، مغناطش بیش از ۲φ می‌چرخد و در ربع بعد کمتر از آن. نتیجه این است که سهم هر مکعب در میدان مرکز یا کم می‌شود یا ثابت می‌ماند و هیچ‌کدام دیگری را جبران نمی‌کند. همین الگو در همه حلقه‌ها تکرار می‌شود، پس اثرها با هم جمع می‌شوند.»
Replace «چرخش مشترک» by «چرخش منظم» (or «چرخش در جهت گشتاور») everywhere. Expert: confirm the sign pattern for the final radii.
A small ring with the turn arrows in the four quarters would do more than the paragraph.

**W2 (WRONG)** p. 12, Fig. 26.3. Caption: N48 lines meet at 87°. In the figure they meet at about 90°.
How I know: the one blue line starts at 495, the value for N45H. For N48 the text uses 514. With 514 I get 87.4°, with the drawn line 90°.
Corrected: draw a second blue line for N48, or add to the caption: «خط آبی برای N45H رسم شده است؛ میدان وارونه در N48 حدود ۴ درصد بزرگ‌تر است، پس برخورد واقعی آن در ۸۷ درجه است.»

**W3 (WRONG)** p. 11: «زانو پیش از H_cJ آغاز می‌شود (شکل 26.3)». Fig. 26.3 shows coercivity against temperature; it has no knee. See U4: the
figure that is needed does not exist.

**W4 (WRONG)** p. 25: «تا ۴۷ سانتی‌متری مرکز، یعنی ۲۰ سانتی‌متر بیرون از لبه تونل، میدان بیش از ۳ میلی‌تسلا است».
Problem: Table 26.7 just above has the field already down to 0.9 mT at 0.42 m along B0 and at 0.31 m across. The sentence can hold only along the tunnel.
Corrected: «در امتداد تونل، تا ۴۷ سانتی‌متری مرکز، یعنی تا ۲۰ سانتی‌متر بیرون از لبه تونل، میدان بیش از ۳ میلی‌تسلا است.»

## MISLEADING

**M1** p. 20: «حلقه‌های میانی بیش از اندازه قوی‌اند». The rings are equal; the *place* in the middle is stronger because it has rings on both sides.
Corrected: «در آهنربای ما نقطه‌های میانی از هر دو سو حلقه دارند و نقطه‌های نزدیک دو انتها فقط از یک سو؛ پس میدان به سوی دو انتها کم می‌شود. اگر شعاع حلقه‌های میانی را بزرگ‌تر کنیم، سهم آن‌ها در مرکز کم می‌شود.»

**M2** p. 33: sorting improves «از ۱۱۰۰ به ۴۷۰», strength error only. Table 26.8 gives a median of 800 for strength only (1130 is the 95 % value). I took it for a contradiction.
Say which magnet it is, for example (if true): «در یک نمونه که از میانه بدتر بود، …».

**M3** p. 18 «ماده میان شعاع‌های ۱۵۶٫۹ و ۱۸۸٫۶» against p. 37 «نزدیک‌ترین گوشه مکعب ۴٫۵ میلی‌متر بیرون از تونل آزاد», that is 154.5 mm. From 163 and side 12 I expect 157 to 188.5. The rule behind 156.9 and 188.6 is not given. Add half a sentence on how the two radii were chosen.

**M4** p. 37, Example 26.1: cubes fill «مانند طرح فصل، ۲۶٫۶۵ درصد»; p. 18 gives 0.265. I searched for the difference. Use 26.5 % in both, or say where 26.65 comes from.

**M5** p. 30: «تا اینجا زهره تقریباً درست می‌گوید: هیچ یک از این خطاها، در میانه، از ۱۶۰۰ بیشتر نشد». Two pages later the same random errors together have a median of 1830 and only a third of the magnets pass. Add: «ولی این‌ها با هم رخ می‌دهند.»

## UNCLEAR

**U1** p. 15, why twice. (a) b_z falls from the sky; one line is missing: «میدان دوقطبی با 3(m·r̂)r̂ − m متناسب است؛ مؤلفه رو به بالای آن را می‌نویسیم.» (b) «اگر β = 2φ باشد» is a trial, not a reason. Ready to paste:
«چرا درست دو برابر؟ در لوله بلند، میدان هر ستون در مرکز زاویه 2φ − β با راستای بالا می‌سازد. اگر β = 2φ باشد، این زاویه برای همه ستون‌ها صفر است: همه میدان‌ها در مرکز رو به بالا هستند.»
(From step 1 of 26.16; it needs no complex numbers to believe. It also shows why the text goes from a ring to a tube.)

**U2** pp. 29-30, why random errors partly cancel. No reason, no size. The argument on p. 29 (near cube, 150 ppm) says why they do *not* cancel at the edge. Ready to paste:
«خطاهای تصادفی گاهی مثبت و گاهی منفی‌اند. جمع N خطای مستقل با √N بزرگ می‌شود، نه با N (?@sec-ch06). خطای منظم با خود N بزرگ می‌شود.»

**U3** p. 15, field of one ring. All parts are there, the result is not. Ready to paste after the average 1.5:
«پس میدان مرکز یک حلقه با N مکعب برابر است با B = 1.5 N B_r a³/(4πR³). برای ۵۴ مکعب در شعاع ۱۶۳ میلی‌متر: ۳٫۵ میلی‌تسلا.»
(1.5 × 54 × 2.333e-6 / (4π × 0.004331) = 3.47 mT.) Then an exercise with another ring.

**U4** p. 10-11, **the first place where I could only believe**. The demagnetization curve, the knee, polarization against H, B against H and the operating line come in five short paragraphs without one picture. "Nearly flat" (polarization) and "slope 1.05 μ0" (B) sound like two contradictory statements about one curve. Needed: one figure with both curves, the knee, H_cJ, the line of the cube through the origin, and N48 at 20° and 80°. For the line, add: «برای مکعب تنها μ₀H = −B_r/3 و B = 2B_r/3، پس B = −2μ₀H: خطی که از مبدأ می‌گذرد.»

**U5** p. 14: «یک مکعب در ۱۶۳ میلی‌متری» and «۱٫۵ برابر ضلع» between neighbours. Neither 163 nor the 18 mm distance has been introduced; 163 is explained on p. 21. Add: «(شعاع حلقه درونی؛ جای دیواره و تونل ۳۰ سانتی‌متری را در بخش 26.7 می‌بینیم)».

**U6** p. 25: rings repel each other along the tunnel, no reason. Add: «چون مکعب‌های روبه‌روی هم در دو حلقه هم‌جهت‌اند و کنار هم قرار دارند، نه پشت سر هم.»

**U7** Distances: Table 26.2 counts from the centre, Table 26.6 between surfaces (only Fig. 26.10 says so). Write «فاصله میان دو سطح» in the heads of Table 26.6.

**U8** p. 40, Exercise 26.8: the formula contains ρ, which is not given; I used 1.7e-8 from memory. The answer uses 1200 W and the ratio of g instead. Add «راهنمایی: توان سیملوله قبلی ۱٫۲ کیلووات بود؛ فقط نسبت g را به کار ببرید.»

**U9** p. 33-34, last piece «خطا چه شکلی دارد؟» and Table 26.11: orders, non-zonal terms, parts that do not add up to 2790. It comes after the answer and I skimmed it. Say that peak-to-peak values of orders do not add, or move it to 26.17.

## WISH

**H1** Page 26 holds one figure and is otherwise empty, in the middle of the safety list (items on p. 25 and p. 27). The list must stay together; place Fig. 26.11 before it.
**H2** Fig. 26.13 and 26.14 come after their words (p. 31 for p. 30). The pocket figure should stand beside equation 26.7.
**H3** The function on p. 21 calls `directions`, which is not shown. One comment line: `# directions(b): unit vectors (0, sin b, cos b)`.

## Lesson by lesson

| Lesson | The idea as I understood it | First stop | New use? |
|---|---|---|---|
| 26.2 | A steady field needs no power; inside a lone magnet H points backwards | none | Yes, thin plate: B near 0 |
| 26.3 | Choose the grade by coercivity at the hottest moment | the knee (U4) | Yes, Exercise 26.2 right |
| 26.4 | From two sides away a cube is a dipole | 163 mm (U5) | Yes |
| 26.5 | Side cubes must point down; twice the angle | origin of b_z (U1) | Checks yes, derive no |
| 26.6 | Ideal field ln(r_o/r_i); gaps cost most | 156.9 mm (M3) | Yes, best lesson for calculation |
| 26.7 | Unequal radii let errors of near and far rings cancel | «میانی قوی‌اند» (M1) | Mostly repeat; the computer does it |
| 26.8 | Finished magnet quiet outside, its parts dangerous | why rings repel (U6) | Yes |
| 26.9 | 0.12 % per degree; even warming is repaired by frequency | none | Yes, Exercise 26.7 right |
| 26.10 | The built magnet is decided by how the cubes are held | what the "common" turn is (W1) | Yes for looseness, no for the reason |
| 26.11 | Other magnets trade mass, access and power | none | Yes |

Self-tests: all 30 right in substance. Exercises 26.2 to 26.8 right (26.8 only with ρ from memory).

**Figures before words:** good in 26.2 and 26.5. Missing in 26.3 (U4), late in 26.10 (H2).
**Numbers hide the idea:** p. 18 (four costs with eleven numbers in one list; Fig. 26.7 should come first), p. 30 (Table 26.8 plus three turns plus three published values before the pattern is understood).
**Too short:** the knee; why twice; why random errors cancel; the pattern of the turn. **Too dense:** p. 18, p. 30, end of p. 33.
**Where I would have stopped:** p. 11, at the knee and the operating line. Later only p. 33, after the answer.
**Derivations 26.16:** I could follow 1 to 4; in 1, step 1 (the complex form of the 2D dipole) I had to accept.

## The ten changes that help most

1. Describe the real pattern of the turn and drop «مشترک» (W1), with a ring figure.
2. A figure of the demagnetization curve with knee and operating line (U4, W3).
3. Why exactly twice, in two sentences (U1).
4. √N against N (U2).
5. The formula of one ring, with 3.5 mT (U3) and an exercise.
6. Correct Fig. 26.3 or its caption (W2).
7. «در امتداد تونل» in the 3 mT sentence (W4).
8. Fig. 26.7 before the list of four costs; explain 156.9 and 188.6 (M3).
9. Middle places, not middle rings, are strong (M1); reason for the repulsion of the rings (U6).
10. Keep the safety list on one page (H1).

## Not checked

Sources and citations, companion programs, plan, `_first_draft`, earlier chapters behind `?@sec-…`. The ppm results of the chapter were not
reproduced; my sum uses equal rings and dipoles, so its numbers show the effect and its sign, not the values for the final design.
