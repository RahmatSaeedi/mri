# Chapter 28: student review

Counts: WRONG 2, MISLEADING 5, UNCLEAR 8, WISH 4. Page = printed page (image minus 1).

How I read: every page image from p08 to p48 in order, once; guesses, self-tests, «گام شما» and the exercises before their
answers. I did not open the plan, the ledger or another review. One departure from the rule: I had opened the
readability standard together with the review brief, before reading. An agent's reading does not prove that a beginner learns.

## The six special questions

**1. 823 against 2.7.** After **p17** I could say half of it: the program gives 823 without the plate too, so 823 is mesh
error. After **p27** I could say all of it: «برنامه میدان را با خطایی حدود یک در هزار می‌دهد. این خطا برای انرژی ناچیز است
ولی خود ۸۰۰ ppm است. خطا با صفحه و بدون صفحه یکسان است؛ پس دو میدان را نقطه به نقطه کم می‌کنم. ۰٫۵ به دست می‌آید، و راه دوم
نشان می‌دهد که آینه صفحه را دو برابر کرده بود؛ پاسخ ۲٫۷ است.» How I would notice it myself: change the steel to air
and keep the mesh (p17); then three meshes; then ask whether the shape of the difference fits one plate on one side (p25).
This is clear and it is the best thing in the chapter.

**2. The small mesh by hand.** Yes, to the end. One node: A0 = 1/3, and 5.2e-5 Wb/m and 10.5 mT for the 5 mm bar. Nine
nodes: I wrote the three equations from the figure before turning the page and got 11/12, 5/4, 17/24 and 0.3125. The one
thing I had to believe is the bold rule «چهار برابر مقدار گره…» (U1). The 3 × 3 table of p13 and exercise 28.3 also came out.

**3. One story?** One story: each check passes and the wrong number stays, until the fifth. The mirror is announced
openly on p8 («فقط نیمه سمت دیوار حساب می‌شود») and I did not suspect it, which makes p25 work. I would miss **28.6 (far
boundary)** least: Zohreh's boundary was already at 15 m, so nothing in the story changes. Its first row (a mesh
study that converges to the wrong problem) is worth keeping. Inside 28.3, the part from «برنامه چه می‌کند؟» to «شکل ضعیف» is
the least needed for the story.

**4. The program.** I ran it on a copy outside the project. `python -m ch28.numbers` from `companion` works: 1 min 52 s with
two threads, all text outputs identical to the stored ones, handover values different only in the last digits; 13 tests
pass. Python 3.14.1, numpy 2.5.4, scipy 1.18.1. But the statement about what it needs is wrong (W1), and exercise 28.11 does
not say where to change the thickness (U7).

**5. The studio.** All tasks can be done from the two tables. My results: 0.66 and 1.06 m; 72 and 511 nT; 70 and 31 kPa. Not
given: 21.6 kg/s, used by the model answer (U8). Time: I estimate 60 to 80 minutes for a student, so 75 is
believable; I cannot measure it. Another valid plan passes: I would take A with the corridor moved (elevator at 22 m:
1000 × (5/22)³ = 12 nT, below 37; six weeks of twelve), and the marking gives it full points. The argument for B has a hole (W2).

**6. What a simulation does not prove.** Clear, and said where it matters: p8, p28 (corridor), p35 (verification and
validation), p40, p46. p35 is the clearest, but it is in a supplementary lesson (H3).

## The story in six sentences

A 4 cm mesh shows 823 ppm and Zohreh blames the steel plate. The method is a search for the least energy among functions that
are linear in triangles. Currents and a known problem are correct, yet 823 stays. Without the plate it is still 823: mesh error,
harmless for energy, eighty times the limit for homogeneity. Subtracting two fields on one mesh gives 0.5 ppm, but
a second route gives 2.5, and the forgotten mirror explains it. The answer is 2.7 ppm, mostly a gradient that can be removed; the plate may
stay for the image, but nothing is decided about the corridor.

No contradiction in it. The opening question carried me to 28.8.

| Lesson | Idea as I understood it | New use? | First stop |
|---|---|---|---|
| 28.2 | the best pyramid is the one with least energy | yes | none |
| 28.3 | each node gives one equation; more triangles, same method | yes, by hand | bold rule, p11 |
| 28.4 | sum the currents, then solve a known problem | yes | why −25 % when the figure shows +15 %, p15 |
| 28.5 | the mesh must be judged for the quantity asked | yes, 60.7 | none; the honest 3.9, 3.1, 3.3, 2.6 on p19 helped |
| 28.6 | the boundary is a box; refining does not show it | yes | 1.89, 2.06, 1.86, p21 |
| 28.7 | permeability follows the field; iterate, then test other steel | half | why 0.1 T in the steel, p22 |
| 28.8 | subtract fields, then use an independent route | yes | table 28.7, p24 |
| 28.9 | same triangles for heat; what enters must leave | yes | 3.6 K, p30 |
| 28.10 | thick metal needs several layers of triangles | yes, 0.29 ms | none |
| 28.11 | question first, software second | yes | none |

My guesses: p15 «۵ درصد» (wrong, 25); p20 «نه» (right). The self-tests agreed with the answers, except that I
would not have known why the wall steel holds 0.1 T.

## WRONG

**W1 (WRONG)** p46, `chapters/28/_28-z-closing.qmd:179`. Now: «برنامه‌های فصل در `companion/ch28/` هستند و فقط به numpy و scipy نیاز
دارند … همه عددها و منحنی‌ها را … می‌سازد.» Problem: (a) the programs also import `contourpy` (`numbers.py`), `yaml` (through `bookdata.py`), and
the folders `ch22` and `ch08`. (b) «همه عددها» is too much: the output has no corridor field with the boundary at 5 m (1.89 against
2.06, p21) and no 0.2 ppm for the wall at 4.7 m (p36). How I know: imports; with only `ch28` copied the command stops
at `ModuleNotFoundError: No module named 'bookdata'`. My own calls to the same modules confirm both values (1.890 and 2.055 mT; 0.209 ppm),
so the numbers are right and only the promise is not. Corrected, ready to paste:
«برنامه‌های فصل در `companion/ch28/` هستند. کل پوشه `companion` و پوشه `data` لازم است، چون برنامه‌ها از فصل‌های ۸ و ۲۲ نیز می‌خوانند. کتابخانه‌های لازم [numpy]{.ltr}، [scipy]{.ltr}، [PyYAML]{.ltr} و [contourpy]{.ltr} هستند.»
And add the two missing results to `numbers.py`, or write «بیشتر عددها».

**W2 (WRONG)** p39, `_28-s-studio.qmd:84`. Now: «دلیل این است که تنها عدد نامعلوم آن را می‌توان پیش از امضای قرارداد اندازه گرفت.»
Problem: room B has a second open point, named by the same model answer 20 lines earlier: its 250 mm pipe needs 51 kPa
and the valve is set at 50. The table of choices also omits it, for A and for B. A student who rejects C for its pipe must
apply the same rule to B. Corrected, ready to paste:
«دلیل این است که عدد نامعلوم ویژه این اتاق، تغییر میدان آسانسور، را می‌توان پیش از امضای قرارداد اندازه گرفت. لوله ۲۵۰ میلی‌متری اتاق‌های الف و ب با ۵۱ کیلوپاسکال از ۵۰ می‌گذرد؛ پس در هر دو اتاق، تأیید سازنده یا لوله‌ای قطورتر نیز شرط قرارداد است.»
In the table: «الف، با راهروی تغییریافته و تأیید لوله» and «ب، مشروط به اندازه‌گیری و تأیید لوله».

## MISLEADING

**M1 (MISLEADING)** p24, table 28.7. p19 says that subtracting two deviations is not correct. Then all three rows allow exactly
that: 823.1 − 822.6 = 0.5, 279.6 − 279.1 = 0.5, 94.9 − 94.4 = 0.5, beside 0.485, 0.475, 0.472. A student concludes that the forbidden
way works. The program already prints the case that settles it: whole room, 4 cm, 587.3 without and 588.5 with the plate, so
the subtraction gives 1.2 while the point-by-point difference is 2.67. Ready to paste after table 28.8:
«اکنون می‌توان هشدار @sec-ch28-d-mesh را دید. در مدل همه اتاق با خانه ۴ سانتی‌متری، انحراف بدون صفحه ۵۸۷٫۳ و با صفحه ۵۸۸٫۵ است. تفاوت این دو عدد فقط ۱٫۲ ppm است، ولی تفاوت نقطه به نقطه دو میدان ۲٫۷ ppm است. در مدل آینه‌ای اندازه این دو تفاوت تصادفاً نزدیک بود.»

**M2 (MISLEADING)** p15, `_28-c-axis.qmd:26`. Now: «در سیم‌پیچ نخست جریان ۱۵ درصد بیشتر و در بعضی سیم‌پیچ‌های دیگر کمتر می‌شود.» Problem:
the figure shows +15 % and the result is −25 %; the sentence suggests that lost current in other coils explains it. I
summed each coil on the even mesh: +15, −23, −6 and, for the shield coil with reversed current, **+30 %**. Of the missing 1.21 MA,
0.71 comes from the extra reverse current. Corrected, ready to paste:
«در سیم‌پیچ نخست جریان ۱۵ درصد بیشتر می‌شود و در دو سیم‌پیچ اصلی دیگر ۲۳ و ۶ درصد کمتر. در سیم‌پیچ حفاظ، که جریان آن وارونه است، ۳۰ درصد بیشتر می‌شود و از مجموع بیشتر می‌کاهد. در مجموع آهنربا، جریان برنامه $3.657$ میلیون آمپر می‌شود، ۲۵ درصد کمتر، …»

**M3 (MISLEADING)** p30, table 28.12, and p29, figure 28.11. The table says «بالا منهای پایین» 1.82 and 0.44 K. The figure beside it shows, top minus
bottom on the inner face, about 3.5 K and 0.8 K. Both are right, but the table is the upper quarter of the body minus
the lower quarter. Column head, ready to paste: «میانگین یک‌چهارم بالایی بدنه منهای یک‌چهارم پایینی ($\mathrm K$)». Add to the caption of the
figure: «این منحنی دمای خود سطح داخلی است؛ اختلاف میانگین یک‌چهارم بالایی و پایینی بدنه کوچک‌تر است.»

**M4 (MISLEADING)** p21, corridor. The boundary at 5 m gives 1.89, at 15 m 2.06, and the correct value is 1.86. So the worse boundary
gives the better number, and a student may keep it. Two errors of opposite sign cancel, and the text does not say so. Ready to
paste after «برنامه 1.88 می‌دهد.»: «عدد $1.89$ با مرز ۵ متری فقط تصادفاً به مقدار درست نزدیک بود: خطای مرز نزدیک میدان را کم و خطای خانه‌های درشت آن را زیاد کرده بود.»

**M5 (MISLEADING)** p28, caption of table 28.10. Now: «برای یکنواختی همه سطرها یک پاسخ دارند». The column shows 2.7, 1.6, 2.9 and 2.1. What
is meant is one decision. Corrected: «اثر در کره در همه سطرها کمتر از ۳ ppm است و حکم تصویر را عوض نمی‌کند؛ حکم راهرو به فولاد بستگی دارد.»

## UNCLEAR

**U1 (UNCLEAR)** p11, the bold rule «چهار برابر مقدار گره، منهای …». This is the first place where I could only believe. Section 28.17 derives the general
table, not this rule. Two lines are enough: «در مثلث قائم‌الزاویه با ضلع $h$، انرژی میدان برابر است با $\frac{1}{4\mu_0}$ ضرب در مجموع مجذور
تفاوت $A$ در دو سر هر یک از دو ضلع قائم. هر ضلع درونی میان دو مثلث مشترک است؛ پس سهم آن در انرژی $\frac{1}{2\mu_0}$ ضرب در مجذور تفاوت است. مشتق نسبت به مقدار یک گره، مجموع تفاوت‌های آن با چهار همسایه را می‌دهد.»

**U2 (UNCLEAR)** p22, figure 28.8. The field at the wall is about 2 mT, but the steel holds 20 to 100 mT. Nothing says why, and self-test
1 depends on it. My estimate, which the expert should check: the flux entering a disc of radius 1 m leaves through its rim, so B in the steel is about
2 mT × 1 m / (2 × 10 mm) = 100 mT. Ready to paste: «میدان نزدیک دیوار حدود ۲ میلی‌تسلاست، ولی صفحه شار سطحی بزرگ را در ضخامت ۱۰ میلی‌متر خود جمع می‌کند؛ پس میدان درون فولاد ده‌ها برابر می‌شود.»
It also prepares exercise 28.11: with 5 mm the program gives 0.197 T instead of 0.103.

**U3 (UNCLEAR)** p30, «فرض کنید زهره بگوید ۳٫۶ کلوین». The previous page gave 1.8 K, and 3.6 is also the power in watts, twice in the same
paragraph. I re-read it three times. Corrected: «فرض کنید برنامه زهره برای همین بدنه، به جای ۱٫۸ کلوین، ۳٫۶۴ کلوین نشان داده بود. شبکه ریزتر باز همان ۳٫۶۴ را می‌دهد.»

**U4 (UNCLEAR)** p36, example 28.1. At 3.5 m the ideal mirror gives 7.8 and the plate 2.7 (a third); at 4.7 m 1.8 and 0.2 (a ninth).
The second value is right (I get 0.209), but the reader expects a third. Say that the ratio is not constant, and give
the reason only after it is tested. I did not test one.

**U5 (UNCLEAR)** p23, «۶۰ درصد راه را می‌رود، در مقیاس لگاریتمی». A beginner cannot use the last three words. End the sentence at «می‌رود» and move the
rest to section 28.19.

**U6 (UNCLEAR)** p17, table 28.3. The side is halved from 8 to 4 cm and the nodes only double (1720 to 3363), while p18 uses 31
times more nodes for a side 5.6 times smaller. One sentence under the table: «در شبکه‌های درشت، خط‌هایی که از لبه سیم‌پیچ‌ها می‌گذرند بخش بزرگی از گره‌ها را می‌سازند؛ پس تعداد گره هنوز چهار برابر نمی‌شود.»

**U7 (UNCLEAR)** p42, exercise 28.11: «در برنامه بخش 28.19 ضخامت صفحه را ۵ میلی‌متر کنید.» There are two programs. The obvious place, `PLATE` in `room.py`,
is the disc and gives 2.67 → **2.48**; the printed answer 2.35 is the rectangular wall of `sheet.py`. Also, `numbers.py`
already prints the line «wall 5 mm», so the answer appears before any change. Corrected: «در `sheet.py`، راه دوم، دیوار را با ضخامت ۵ میلی‌متر حساب کنید (تابع `magnetize`، ورودی `t`).» and
choose a thickness that is not printed, such as 3 mm, with its own answer.

**U8 (UNCLEAR)** p39, answer 4: 21.6 kg/s and «حد بالای برآورد» are not in the data tables (p38 has only 12 kg/s). Add a row to table 28.17: «آهنگ گاز در برآوردی بالاتر | 21.6 kg/s | @sec-ch24».

## WISH

**H1 (WISH)** p46. The central experiment of the chapter needs five lines, but the text offers only the two-minute run of everything. I ran this from
`companion`; it prints 822.6 and 823.1. My script took under 20 s together with another calculation:

```python
from ch28 import room as R
m = R.mesh(0.04, R.PLATE)
for plate in (R.PLATE, None):
    a = R.magnet(m, plate)
    print(round(R.spread(R.on_sphere(m, a.psi)), 1))
```

**H2 (WISH)** p12 to p14. Four things in two pages: the 3 × 3 table, the big system, the convergence table, the weak form. Mark the weak form as
«عمیق‌تر»; nothing in the main lessons uses it.

**H3 (WISH)** p35. The distinction between verification and validation answers the first page of the chapter, but a reader of the main route never
meets it. Put one sentence into the key idea of 28.8: «هم‌خوانی دو راه نشان می‌دهد که مسئله احتمالاً درست حل شده است؛ اینکه فولاد واقعی همین منحنی را دارد فقط با اندازه‌گیری معلوم می‌شود.»

**H4 (WISH)** p21. Shorten 28.6 to the box, the table, the guess and the corridor (see special question 3).

## Reading experience

- Figures before words: good in 28.2 and 28.3. Late in 28.4, where figure 28.5 comes a page after its text, and in 28.8, where figures 28.9 and 28.10
  come after the explanation of p25.
- Numbers hide the idea on p21 (seven corridor and boundary values in two paragraphs), p30 and p27.
- Too dense: p13, p30. Too short: the reason for the field in the steel (U2).
- Where I would have stopped: p13, at the table with b and d, had p17 not been promised. After 28.8 the question is
  answered, and 28.9 to 28.11 feel like a second chapter; they are marked as supplementary, so this is acceptable.
- Derivation lines I could not get from the one before: only the rule in U1.

## The ten changes that help most, in order

1. M1: show 587.3 and 588.5, the case where subtraction fails.
2. W2: the pipe of rooms A and B in the studio.
3. M2: the shield coil explains the −25 %.
4. U1: two lines for the bold rule.
5. U2: why the steel holds 0.1 T.
6. M3: what «بالا منهای پایین» is.
7. W1 and U7: what the program needs, and where to change the thickness.
8. H1: the short script.
9. M4 and U3: the accidental 1.89 and the double 3.6.
10. H3: one sentence on validation in the main route.

## Not checked

Sources and software versions; numbers taken from other chapters; the physics of the steel curve and of the heat assumptions. The run
time of «دو دقیقه» holds with two threads; with default threads a small script of the second route passed 60 s against 28 s for the same script with two,
but other jobs were loading this two-processor machine, so I draw no conclusion. Whether real beginners need 75 minutes for the studio.
