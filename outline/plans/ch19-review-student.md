# Chapter 19, student review

Counts: WRONG 2, MISLEADING 4, UNCLEAR 11, WISH 5. Page = printed page (image number minus 1).
Read once in page order, 34 pages. I had a calculator, a few lines of Python, and the companion commands the chapter tells me to run.

## Findings

**W1 (WRONG)** p. 23, «یک دستور عملی», bullets 1 and 2. Now: «N را چنان بگیرید که با تعداد دورها مقسوم‌علیه مشترکی جز ۱ نداشته باشد» and then «مانند ۸، ۱۱ و ۱۶».
Problem: the group's spoiler gives 2 turns; 8 and 16 share the divisor 2 with it, so two of the three examples break the rule just given. How I know: table 19.6 itself gives 8 spins only 4 phases.
Corrected bullet 2: «محاسبه را با دو یا سه N دیگر تکرار کنید که آن‌ها هم با تعداد دورها مقسوم‌علیه مشترکی جز ۱ ندارند؛ برای ۲ دور، مانند ۹، ۱۱ و ۱۳.»

**W2 (WRONG)** p. 27, field deviation. Now: «در فاصله ۳۹ میلی‌متر، ۵۳۰ هرتز می‌شود.» Problem: 3406 × (39/100)² = 518, not 530. A student who checks gets another number. 530 needs about 39.4 mm.
Corrected (coordinator: take the distance from the program): «در مرکز لوله سفید، در فاصله ۳۹٫۴ میلی‌متر، حدود ۵۳۰ هرتز می‌شود.»

**M1 (MISLEADING)** pp. 18, 22-24: the central puzzle has a hole. p. 18 says the spoiler «باید پیکان‌های هر پیکسل را در دو دور کامل پخش کند تا جمع آن‌ها صفر شود». So I expected: with enough spins the residual is zero and the formula's 0.075 is right. Then the answer is 0.193, and p. 24 says the residual is the cause. Nothing says why a residual whose sum is zero still matters. Fig. 19.8 shows the curve but not the reason. I also tried averaging the simple R/(1 − E1E2 cos φ) and got 0.116, not 0.193, so eq. 19.2 cannot be extended by guessing; only derivation 2 shows the missing part (the component along the pulse axis).
Add after «سیگنال پیکسل واقعی، میانگین این منحنی روی همه فازهاست: ۰٫۱۹۳.»:
«جمع پیکان‌ها پیش از پالس بعدی صفر است، ولی خود پیکان‌ها صفر نشده‌اند. پالس بعدی روی هر اسپین جداگانه اثر می‌کند: بخشی از باقی‌مانده را که بر محور پالس عمود است به راستای طولی می‌برد و بخش موازی با محور پالس را در صفحه عرضی باقی می‌گذارد. افزایش سیگنال نزدیک فاز صفر بسیار بیشتر از کاهش آن نزدیک ۱۸۰ درجه است؛ پس میانگین از ۰٫۰۷۵ بالاتر می‌ماند.»

**M2 (MISLEADING)** p. 28, diffusion bullet. Now: «سیگنال پرونده نخست را به ۰٫۱۸ می‌رساند». Problem: four lines above, 0.18 is the liquid-to-white RATIO of the SECOND file. I read this as "diffusion makes both files equal", which would destroy the prediction.
Corrected: «سیگنال مایع در پرونده نخست را از ۰٫۱۹۳ به ۰٫۱۸ می‌رساند؛ نسبت مایع به سفید از ۰٫۴۸ به حدود ۰٫۴۵ می‌رسد.» (0.18/0.40)

**M3 (MISLEADING)** p. 32, «وارسی». The example command is `--studio 200 12 26`: it names plan A and the final number of averages before the suggested answer. Corrected listing: `python companion/ch19/lab.py --studio TR TE N`, with: «به جای TR، TE و N عددهای طرح خودتان را بگذارید.»

**M4 (MISLEADING)** p. 21 against fig. 19.7. Text: the mean of 100 random spins is «حدود ۰٫۱». The dotted curve reaches about 0.26 near 25 ms, after T2 decay. I thought either the figure or the text was wrong.
Add: «این مقدار، میانگین چینش‌های بسیار است؛ یک چینش معین گاهی چند برابر آن می‌شود، مانند قله نقطه‌چین شکل 19.7.»

**U1 (UNCLEAR)** pp. 21-23: why two spins fall BELOW the formula. I could say why one spin is too high (the residual adds). For two spins I had to combine p. 21 (half a turn) with the plus sign in R/(1+E1E2) myself.
Add after «مریم فقط دره را»: «پیکان باقی‌مانده نیم دور چرخیده است و وارونه به پالس بعدی می‌رسد. پس در z = R + yE₁ علامت y منفی است: باقی‌مانده این بار از مغناطش طولی کم می‌کند و سیگنال از مقدار رابطه کمتر می‌شود.»

**U2 (UNCLEAR)** p. 12 and p. 38: installation. The chapter never says how to install anything. I ran the third command: it ends in a bare `ModuleNotFoundError: No module named 'pypulseq'` traceback. The install command exists only inside the source file.
Add on p. 12 and before the commands: «برای اجرای همه فصل، پایتون و NumPy لازم است. فقط ساختن پرونده تازه به PyPulseq نیاز دارد: pip install pypulseq==1.5.0.post2. بدون آن، write_seq.py با خطای ModuleNotFoundError متوقف می‌شود، ولی شبیه‌ساز و پرونده‌های آماده کار می‌کنند.» (Coordinator: confirm that the pinned version installs; I did not install it.)

**U3 (UNCLEAR)** p. 13, main loop. `before`, `after`, `spoil`, `rest`, `steps`, `dummies` and `t1` are never introduced. `t1` is a duration here but was T1 in the listing on p. 10. Also unexplained: why both y gradients have area `-ky`, and why the 180° phase is `phase + pi/2`.
Add: «before و after گرادیان‌های بلوک ۲ و ۴، spoil گرادیان بلوک ۶ و rest انتظار بلوک ۷ است. steps فهرست سطح‌های کدگذاری فاز و t1 مدت بلوک ۲ است، نه زمان واهلش. پالس ۱۸۰ درجه علامت فاز پیشین را برمی‌گرداند؛ پس gy با سطح ‎−ky‎ پس از پالس همان ‎+ky‎ می‌شود و back آن را صفر می‌کند.»

**U4 (UNCLEAR)** p. 10, `step`. `TURN` is not defined (I guessed 2π), nor is the reason for `np.where(size > 0, size, 1.0)`. The three middle lines I had to take on faith.
Add: «TURN برابر 2π است. خط np.where فقط از تقسیم بر صفر جلوگیری می‌کند، وقتی نه پالس هست و نه انحراف بسامد.»

**U5 (UNCLEAR)** p. 17, order of the method. For the rectangular pulse, 60 times smaller steps reduce the error 50 times (first order); a paragraph later «روش اینجا از مرتبه دو است». I could not tell which holds for this program. "One third of the change" is also given without reason.
Add: «اگر خطا با هر نصف کردن از e به e/4 برسد، نتیجه به اندازه 3e/4 تغییر کرده است؛ پس خطای باقی‌مانده یک‌سوم این تغییر است.» And one sentence saying which error dominates in the shaped pulse (expert to supply).

**U6 (UNCLEAR)** p. 27: «جابه‌جایی یک‌سوم پیکسل» (0.7 mm), then «تا ۰٫۹ میلی‌متر جابه‌جا شده‌اند». Which is right? I suppose tube centre against tube edge.
Corrected, if so: «لوله‌ها کمی کج شده‌اند؛ جابه‌جایی در مرکز لوله‌ها تا ۰٫۷ و در لبه آن‌ها تا ۰٫۹ میلی‌متر است.»

**U7 (UNCLEAR)** p. 32: the program's promised output is really `L 0.241, G 0.315, cnr 5.01, relative 0.235, time 336, ok True`. L, G and cnr are explained nowhere.
Add: «در خروجی، L لوله ضایعه، G لوله خاکستری و cnr نسبت اختلاف به نوفه است؛ ok True یعنی هر سه شرط برقرار است.»

**U8 (UNCLEAR)** p. 19, step 2: the longitudinal part starts from −y, yet +yE₁ is added. I stopped here and re-read.
Corrected: «M_z از ‎−y‎ آغاز می‌کند و پالس ۱۸۰ درجه علامت آن را عوض می‌کند؛ پس ‎+yE₁‎ به آن اضافه می‌شود.»

**U9 (UNCLEAR)** p. 38, `voxel`: pulses written as `1e-9, 0, .25e9`. Add: «پالس لحظه‌ای را با یک نانوثانیه و دامنه ۰٫۲۵ گیگاهرتز ساخته‌ایم: حاصل ضرب آن‌ها یک‌چهارم دور است.»

**U10 (UNCLEAR)** p. 25: the 117° step makes the liquid 0.071 but the chapter gives no picture of why, only a pointer to chapter 16. It is the repair of the whole story.
Add: «با این قاعده، فاز باقی‌مانده نسبت به هر پالس تازه در هر تکرار فرق دارد؛ پس سهم آن گاهی اضافه و گاهی کم می‌شود و در میانگین تقریباً از میان می‌رود.» (Expert to confirm wording.)

**U11 (UNCLEAR)** p. 16, self-test 3: «کدام آزمون نخست اعتراض می‌کند؟» "First" in list order, or most strongly? By my calculation free rotation also shifts by 0.01, exactly the table's threshold.
Corrected: «کدام آزمون خطا را آشکارتر نشان می‌دهد؟»

**H1 (WISH)** p. 20: «با هشت اسپین … ۰٫۱۹۳ می‌ماند» gives the final answer one lesson early. Say only «با هشت اسپین در هر پیکسل، سیگنال تغییر نمی‌کند».
**H2 (WISH)** p. 15, table 19.3: the last row «یک اسپین در هر وکسل» names the culprit before the investigation. It could be introduced after the table.
**H3 (WISH)** p. 13: the first listing begins with `return` without its `def` line; show the `def`.
**H4 (WISH)** p. 23, last paragraph (p and 2p spins) is too dense and I could not use it. Give one number, or move it to the supplementary lesson.
**H5 (WISH)** The studio's grading list is good; add the pass mark for a different but valid plan (the program accepts it, the 10 points do not).

## Guesses, self-tests, unfinished steps (answered before the answer page)

- Guess p. 14 (forgotten area 250): "no, only times are checked". Right. Guess p. 19: "turns the single arrow, does not shorten it". Right.
- Self-tests: 30 questions. All agree with the answers, except 19.5 no. 3, where I hesitated between two tests (U11).
- Your turn 19.1: 250 m⁻¹. 19.2: 7.5 Hz, 133 ms, inside the range. Both right.
- Exercises 1-8 done: 1 to 7 as printed; 8: I got T1 about 1300 ms from the full formula, book 1350. Exercise 9 I could only half answer (D = 0, and 2Dt).
- **Studio.** I did all seven tasks. Step 1: 9.17 mT/m, 0.68 mm. Step 2: 2129 Hz, 2.50 mT/m, 2.5 mm. Then A 0.245/0.316, B 0.379/0.272; 28 averages and 362 s against 13 and 1696 s; 11 spins; 57 averages; plan A. All agree with the book. The decision, data and limits are clear, and a calculator is enough.

## The story in six sentences

Two simulators and a formula give 0.78, 0.11 and 0.19 for one tube. The file, the single step and the step length are cleared one after another. One spin per pixel cannot dephase with itself, so the spoiler does nothing and the liquid is too bright. Two spins separated by exactly one turn point the same way again, reversed, so the liquid is too dark. With enough different phases the first file gives 0.48, and the formula fails because it assumes no transverse remainder. Changing the pulse phase by the 117° rule makes the prediction 0.18, which a measurement can later refute.
Break in the story: only M1.

## Lessons

| Lesson | What I understood | First stop | Something new I can do |
|---|---|---|---|
| 19.2 step | turn about the effective field, then relax | middle lines of the listing | yes, by hand; not write the lines |
| 19.3 file | a list of blocks, nothing about the object | none | yes, read a gradient event |
| 19.4 PyPulseq | timing check is not a check of purpose | main loop | only change numbers |
| 19.5 tests | a test excludes only errors it can show | self-test 3 | yes |
| 19.6 halving | convergence to the model, not to the truth | second order | yes |
| 19.7 one spin | no phase spread in one arrow | sign in step 2 | yes |
| 19.8 how many | count different phases, N/gcd | «چهار اسپین یعنی دو فاز» | yes |
| 19.9 formula | impose the assumption, see the gap vanish | why a zero sum matters (M1) | yes, the method is general |
| 19.10 answer | verification now, validation later | 0.18 twice (M2) | yes |
| 19.11 tools | spins or phase groups | none | choose a tool, not run one |

## The special questions

- **Three wrong numbers:** yes, I wanted to know why; the best opening device of the chapter. Each exclusion step follows, and table 19.9 collects them well. 0.48 satisfies as a number, but its reason is missing (M1). 0.18 satisfies as a decision, less as an explanation (U10).
- **One spin / two spins, in my words:** one arrow has nobody to differ from, so its remainder returns in full and adds. Two arrows differ by one full turn, so they are again one arrow, but upside down, and the remainder subtracts. The second half I had to complete myself (U1).
- **Programs:** `step`: I could have written the first two and the last line; the three middle ones on faith. Events: yes, after seeing one. Loop: the `add_block` lines yes, the phase lines no. `voxel`: most of it, not the 1e-9 pulses.
- **Shown a simulation, can I say what it cannot reveal?** Yes: anything its tests do not vary (number of spins), anything left out of the model (field, diffusion, coil, delays), and wrong input T1 and T2. Lessons 19.5, 19.6 and 19.10 teach this well.

## General

- The opening question carries me to 19.10. First place where I could only believe: the three middle lines of `step`, p. 10; in the argument itself, 0.193 on p. 23.
- Figures before words: figs. 19.7 and 19.8 stand together on p. 22, but the text for 19.8 comes on p. 23; I saw «میانگین همه فازها» before it was explained. The others are in good order.
- Numbers hide the idea: p. 17 «وقتی گام مهم می‌شود» (eight numbers in one paragraph) and p. 27 field deviation.
- Too short: the 117° repair, installation. Too dense: end of p. 23, derivation 2.
- I would have stopped at the main loop on p. 13, if I had wanted to write it myself; not in the story.

## Derivation lines I could not get from the one before

Derivation 1: the complex form of the cross product (stated). Derivation 2: the mean of 1/(A + B cos φ) (stated), and from there to eq. 19.4 without the splitting step. Derivation 3: why the terms shrink by ρ.

## Ten changes that help most

1. M1. 2. U1. 3. W1. 4. M2. 5. U2. 6. U3. 7. M3. 8. U10. 9. W2 with U6. 10. U5.

## Not checked

The third command with PyPulseq (not installed on this machine), so also the file it writes, the 480 timing errors and `calculate_kspace`. The second command and the plain `lab.py` run. The images, noise constant, 14 / 10 / 35 percent darkening, the diffusion figure, all citations and the table of public simulators. References to other chapters print as `?@sec-…`, so I could not follow them.
