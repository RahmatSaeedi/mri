# Chapter 74: expert review (clinical MRI physics, neuroradiology protocols), 2026-12-24

**Counts: WRONG 5, MISLEADING 10, UNCLEAR 2, WISH 6.** Own programs: `_render/review-ch74-expert/` (`calc.py` + `calc.out`, `ball.py`, `small.py`; nothing imported from the companion). Persian texts are ready to paste.

## Verdict on the main claim (question 1)

All signals, noise values, times (372.4 and 316.4 s) and the smallest margin 1.24 were reproduced with a brute-force isochromat echo train instead of the phase graph. The ten pairs, the lost pairs and the order table (2-4-8-10; 7-9-10-10) agree. A few larger margins differ by up to 0.2 because worst cases were sampled differently; no verdict changes.

| Assumption changed alone | Pair lost with three series | With all four |
|---|---|---|
| base SNR 40, 45, 55, 100 | none | none |
| base SNR 35 | H-F (0.96) | H-F |
| base SNR 30 | H-F (0.83), W-P (0.92) | **H-F only: here T2 does save W-P** |
| D of F up to 0.58 / 0.60 / 0.62 | none (1.09) / H-F (0.91) / H-F (0.73) | the same |
| contrast limit 12.5 or 15 % instead of 10 % | H-F (0.99, 0.96) | the same |
| noise of the difference (factor √2); 5 sd alone; 10 % alone; 3 sd and 5 % | none | none |
| **healthy tissue with a scatter** (D 0.65-0.75, T1 800-880, T2 66-74, water 0.68-0.72) | **H-F (0.66)** | **H-F (0.66)** |
| fluid share from 0.05 instead of 0.15 | H-P (0.84) | the same |
| milder W (T1 from 900, T2 from 80, D from 0.8) | W-P (0.83) | the same |
| T2* of blood up to 25 ms / up to 35 ms | none (1.12) / H-B and F-B | none / the same |
| b = 0 picture not used as a channel | none | none |

So «T2 adds nothing» is robust: in 27 variations it saved a pair once, at base SNR 30. What is **not** robust is «ten pairs stay separate»: that hangs on H-F, on the 10 % rule (the 1.24 is a 12.4 % contrast in the b = 1000 picture, not a noise margin) and on healthy tissue being a single point. The paper exercise is defensible; its bounds are too thin (M1, M2).

## WRONG

**F1 (WRONG)** `_74-d-blood.qmd`, «اگر آهن را خودمان تزریق کنیم». Now: «به کار بردن آن در MRI خارج از برچسب دارو است.»
Problem: out of date. The FDA approved a ferumoxytol product (FeraBright, NDA 219868) for MRI of the brain in adults with known or suspected malignant neoplasms. How I know: the official label opened through openFDA, effective 2025-10-14; maker's release of 17 Oct 2025. Its boxed warning names **fatal** reactions. The text also leaves out the reactions in the registry it cites: 83 of 4240 injections, 75 mild and 8 moderate.
Paste: «یکی از آن‌ها، فروموکسیتول، نخست داروی کم‌خونی ناشی از کمبود آهن بود. در اکتبر ۲۰۲۵ سازمان غذا و داروی آمریکا فرآورده‌ای از آن را برای MRI مغز بزرگسالانی تأیید کرد که تومور بدخیم مغز دارند یا به آن مشکوک‌اند [@fda2025ferabright]. کاربردهای دیگر آن در MRI در آمریکا هنوز خارج از برچسب است. برچسب، هشدار جدی درباره واکنش حساسیتی شدید و حتی کشنده دارد. در یک ثبت چندمرکزی پیش از این تأیید، ۳۲۱۵ بیمار ۴۲۴۰ تزریق گرفتند. ۸۳ واکنش، ۷۵ خفیف و ۸ متوسط، به دارو نسبت داده شد و هیچ عارضه شدید یا کشنده‌ای گزارش نشد [@nguyen2019ferumoxytol].» Keep the sentence on 0.07 %, but «در هر تزریق».
New reference: FeraBright label, Azurity, NDA 219868, 2025, set id ac666008-a14f-43b4-9d06-ec70f45a4234.

**F2 (WRONG)** `_74-f-small.qmd`, table and text. The voxel shares come from a raster of 12 points per side and are off. Exact integration over the ball:

| Diameter | share: printed → exact | difference %: printed → exact | ideal ratio |
|---|---|---|---|
| 2 | 0.17 → **0.18** | 16 → **18** | 13 → **14** |
| 3 | 0.28 → **0.29** | 27 → **28** | 33 → **34** |
| 4 | 0.42 → **0.39** | 40 → **38** | 62.5, stays 63 |
| 8 | 0.83 → **0.80** | 80 → **77** | 258 |

Also: centred 3 mm ball 0.56 → **0.58**; self-test 1 «۵۶ درصد … ۲۸ درصد» → «۵۸ … ۲۹»; time from 4 to 2 mm «۲۳ برابر» → **۲۰ برابر**; `tbl-ch74-demands` «سهم ۰٫۲۸» → «۰٫۲۹». Check by hand, 4 mm: mean chord over the middle pixel 3.92 mm, half in each slice, 1.96/5 = 0.39. The companion's test allows 6 %, so it could not catch this. Use `fine` of 60 or more, or chords.

**F3 (WRONG)** `_74-j-organs.qmd`, liver row. Now: «چند مرحله پس از تزریق، دیفیوژن، تصویر هم‌فاز و ناهم‌فاز». Problem: T2 is missing, in a chapter whose result is that T2 can go. How I know: ACR LI-RADS v2018, chapter 12, opened: required are multiphase T1, in- and out-of-phase T1 and **T2-weighted imaging**; diffusion is **optional**.
Paste: «وزن $T_1$ پیش از تزریق و در چند مرحله پس از آن، هم‌فاز و ناهم‌فاز، وزن $T_2$؛ دیفیوژن اغلب افزوده می‌شود»

**F4 (WRONG, story)** `_74-g-chance.qmd`:3 «زهره، برنامه‌نویس گروه» and main file «هادی، مهندس کنترل». `outline/story.md`: زهره is «مهندس مکانیک» (so in other chapters), هادی «مهندس الکترونیک». «کاوه» is a fifth **named** person; the story file says other experts are named by their job. He occurs in no other chapter.
Paste: «زهره، مهندس مکانیک، گزارشی خوانده است»؛ «هادی، مهندس الکترونیک، می‌گوید»؛ «پزشک رادیولوژی» for کاوه everywhere, or the coordinator adds him to the story file.

**F5 (WRONG)** `_74-f-small.qmd` «پس بدترین جا را حساب می‌کنیم». Only the position across the slice is the worst; in the plane the ball is centred on a pixel, the **best** place. At the corner of four pixels the largest share is 0.105 instead of 0.18 (2 mm) and 0.25 instead of 0.29 (3 mm), and the smallest ball with $d'=5$ is 1.4 mm, not 1.2.
Paste: «پس بدترین جا را در راستای برش حساب می‌کنیم. در صفحه تصویر، مرکز لکه را وسط پیکسل گرفته‌ایم؛ اگر روی گوشه چهار پیکسل بیفتد، سهم پرترین وکسل برای لکه ۲ میلی‌متری از ۰٫۱۸ به ۰٫۱۱ می‌رسد.» And: «قطر ۱٫۲ تا ۱٫۴ میلی‌متر، بسته به جای لکه، کافی است تا $d'$ به ۵ برسد.»

## MISLEADING

**M1** `_74-i-answer.qmd`, «این پاسخ چقدر محکم است؟». Healthy tissue is a point while every rival has a range, and nothing says so. With an ordinary scatter of healthy tissue H-F is lost **with all four series**. This is the largest hidden assumption.
Paste after the table: «یک فرض دیگر مهم‌تر است: بافت سالم را یک نقطه گرفته‌ایم، نه یک بازه. اگر $D$ ماده سفید سالم از ۰٫۶۵ تا ۰٫۷۵ باشد و $T_1$، $T_2$ و مقدار آب آن هم چند درصد تغییر کند، خفیف‌ترین ایسکمی مدل از بافت سالم جدا نمی‌شود، چه با سه سری و چه با چهار سری. پس نتیجه محکم این است که **تصویر وزن $T_2$ در این مدل چیزی نمی‌افزاید**، نه اینکه سه سری هر ایسکمی را نشان می‌دهند. حاشیه ۱٫۲۴ هم از معیار ۱۰ درصد می‌آید، نه از نوفه.»
Add a row to `tbl-ch74-robust`: «بافت سالم با پراکندگی چند درصد | $H$ با $F$»; the caption then says «در سه سطر آخر».

**M2** Same lesson, «فقط برای این پرسش». The reader is not told that real brain protocols keep T2. The ACR-ASNR-SPR brain parameter (revised 2024, opened) says that a typical protocol includes sagittal T1, axial T2, axial FLAIR and diffusion.
Paste as its first paragraph: «پروتکل معمول مغز تصویر وزن $T_2$ را **نگه می‌دارد**. راهنمای کالج رادیولوژی آمریکا، بازنگری ۲۰۲۴، وزن $T_1$، وزن $T_2$، FLAIR و دیفیوژن را اجزای یک پروتکل معمول می‌شمارد [@acr2024brain]. مدل ما دلیل‌های آن را ندارد: ناحیه پشتی و پایینی مغز، جریان خون در رگ‌های بزرگ، آرتیفکت در سری‌های دیگر، یافته‌ای که کسی دنبالش نبوده است و مقایسه با تصویرهای پیشین. در هیچ بیماری از روی این تمرین سری‌ای حذف نمی‌شود.» The list of reasons is my professional knowledge, not the ACR text.

**M3** Same place, [@lecler2019posterior]. The source is used against its own result: its best sequence was an **optimised 3D FLAIR** with 7.5 lesions, more than T2 (5.8, P = .04). The abstract gives no test between T2 and standard FLAIR. A better source is Wang et al. 2018, Clin Imaging 51:229 (10.1016/j.clinimag.2018.05.017), 85 scans, abstract opened: 2D FLAIR is poor below the tentorium against T2 spin echo; 3D FLAIR beats both.
Paste: «در ناحیه پشتی و پایینی مغز، FLAIR دوبعدی، مانند سری ما، ضایعه‌های مولتیپل اسکلروزیس را بدتر از تصویر وزن $T_2$ نشان می‌دهد. FLAIR سه‌بعدی این ضعف را برطرف می‌کند: در ۸۵ تصویربرداری از هر دو ضایعه بیشتری نشان داد [@wang2018infratentorial]. پس پاسخ به نوع FLAIR هم بستگی دارد.»

**M4** `_74-g-chance.qmd`, `tbl-ch74-summary`, example 1: «۱۶ درصد» [@alkhiri2024negative]. Full text opened: 16 % has very large heterogeneity (I² = 99 %) and includes studies restricted to minor stroke. Without them it is **11 % (8 to 15)**; in minor stroke 24 % (12 to 42). Median time to the scan ran from about 2 hours to 12 days, so this is not «in the first hours».
Paste: «تصویر دیفیوژن ۱۶ درصد آن‌ها ضایعه‌ای نشان نداد، با بازه اطمینان ۱۰ تا ۲۴ درصد. بدون پژوهش‌هایی که فقط سکته خفیف را بررسی کرده بودند، ۱۱ درصد شد، با بازه ۸ تا ۱۵. اختلاف پژوهش‌ها زیاد بود و زمان تصویربرداری از چند ساعت تا چند روز فرق می‌کرد.» Summary row: «۱۱ تا ۱۶ درصد». «ناحیه پشتی مغز» → «ناحیه‌ای که از رگ‌های پشتی خون می‌گیرد» (posterior circulation).

**M5** `_74-i-answer.qmd` [@sheng2025abbreviated]. Only sensitivities are printed, one lesson after the chapter teaches that sensitivity alone means little. The same abstract gives specificities 86, 84 and **62 %**.
Paste after the sensitivities: «ویژگی آن ۸۶، ۸۴ و ۶۲ درصد بود، کمتر از رادیولوژیست‌ها. یعنی در حدود چهار نفر از هر ده نفر بی‌تومور، به اشتباه تومور گزارش کرد.»

**M6** The 372 s buy only **10 cm** of head: 20 slices of 5 mm. Ch 16 says so (`_16-j-answer.qmd`:63); this chapter never does, though the lower back of the brain is one of its topics.
Paste under the first figure: «این زمان‌ها برای ۲۰ برش ۵ میلی‌متری است، یعنی ۱۰ سانتی‌متر از سر (@sec-ch16). همه مغز برش یا زمان بیشتری می‌خواهد.»

**M7** `_74-c-shine.qmd` and `tbl-ch74-data`: «۱۲ تا $b=1000$» without directions. White matter is anisotropic (Ch 17); a single $D$ holds only for the mean of three perpendicular directions. With one direction healthy white matter itself gives bright regions.
Paste: «دوازده تصویر $b=1000$ چهار تکرار در سه راستای عمود بر هم است و $D$ میانگین سه راستاست. در یک راستا، ماده سفید سالم هم بسته به جهت رشته‌ها روشن یا تاریک می‌شود (@sec-ch17).»

**M8** `_74-d-blood.qmd`, table and model. (a) Bradley (abstract opened) gives **long T1** for both oxy- and deoxyhaemoglobin, so not only «نزدیک به بافت». (b) Field and sequence are missing: the source says that susceptibility shortening is stronger at higher field and in gradient echo, weaker in fast spin echo. (c) $B$ is deoxygenated blood. Oxygenated blood of the first hours has no such short $T_2^*$; with $T_2^*$ up to 35 ms the model loses H-B and F-B even with this series.
Paste: rows 1 and 2, T1: «نزدیک به بافت یا کمی تاریک». After the table: «تاریکی سطرهای دوم، سوم و پنجم در میدان قوی‌تر و در اکوی گرادیانی بیشتر و در اسپین اکوی سریع کمتر است.» After the definition of $B$: «$B$ خونی است که دست‌کم بخشی از اکسیژن خود را از دست داده است. خون کاملاً اکسیژن‌دار در آغاز ممکن است در این تصویر هم تاریک نباشد.»
Without dates the table is safe; Alemany (abstract opened) supports leaving them out.

**M9** `_74-i-answer.qmd`, self-test 1: haemorrhage excluded by CT, so the T2* series is not needed. In the chapter's own source (Kidwell) four patients had acute bleeding on MRI that CT did not show; one had subarachnoid blood on CT that MRI missed.
Paste into the answer: «در مدل ما وزن $T_2^*$، چون بدون رقیب $B$ جفتی نمی‌ماند که فقط این سری جدا کند. در بیمار چنین نیست: در پژوهش ۲۰۰ بیمار، MRI در چهار نفر خون‌ریزی تازه‌ای نشان داد که CT نشان نداده بود، و در یک نفر برعکس.»

**M10** `tbl-ch74-summary`, row 1: the belief is about signal-to-noise, the answer about contrast-to-noise. By signal-to-noise T2 does **not** win: in healthy white matter 54 against 115 in the T2* series.
Paste: «بهترین تصویر بیشترین نسبت **کنتراست** به نوفه را دارد».

## UNCLEAR

**U1** T2 blackout is absent. A very short $T_2$ makes a spot dark in the diffusion picture without fast diffusion, common in blood; only the closing hints at it. Paste in lesson c: «عکس آن هم رخ می‌دهد: اگر $T_2$ بسیار کوتاه باشد، مانند بعضی خون‌ریزی‌ها، لکه در تصویر دیفیوژن تاریک می‌شود، بی‌آنکه دیفیوژن آن زیاد باشد. در چنین لکه‌ای نقشه هم پرنوفه و نامطمئن است.» Term: [T2 blackout]{.ltr}.

**U2** `_74-i-answer.qmd` «آب میان سلول‌ها می‌ماند»: add «از میان این چهار علت». Lesson c itself says that old ischaemia can look the same, and Hagen's paper gives 1.76 for gliosis, inside the range of $W$.

## WISH

**S1** Stroke and time. The chapter says nothing wrong about treatment, but omits the best-known second use of FLAIR. Paste in lesson g or i: «FLAIR در سکته مغزی کار دیگری هم دارد. ضایعه‌ای که در دیفیوژن هست و در FLAIR هنوز نیست، نشانه‌ای از تازگی است. راهنمای ۲۰۲۶ آمریکا این ناهمخوانی را وقتی زمان آغاز معلوم نیست، برای انتخاب درمان سودمند می‌شمارد [@wakeup2018; @aha2026stroke]. تصمیم با پزشک است.» I opened only the abstracts; the guideline wording is from `facts/physics-clinical.md`. A correction to the guideline exists: print no recommendation class.
**S2** Gadolinium in two sentences; Ch 16 and 63 hold the rest, Ch 17 and 24 need nothing: «بسیاری از پرسش‌ها، مانند تومور و عفونت، تصویر وزن $T_1$ پیش و پس از عامل کنتراست گادولینیوم می‌خواهند. نوع عامل، ماندن گادولینیوم در بدن و خطر در نارسایی کلیه در @sec-ch16 و @sec-ch63 است؛ تزریق تصمیم پزشک است.»
**S3** Alemany supports the main result and is not used for it: all 82 haematomas were seen on T2* gradient echo, T2 and FLAIR each missed five, and FLAIR showed the same pattern as T2.
**S4** Burdette: in the first two days diffusion dominated the brightness, on day 3 the two were equal, then T2 dominated. One sentence makes the lesson stronger.
**S5** Prostate: PI-RADS v2.1 (2019) is still current in 2026 reviews; a «PI-RADS Pathway 2026» is announced as forthcoming and I found no published document. One dated sentence with [@ponsiglione2026]. PRIME holds for adequate image quality; add that.
**S6** `decisions.md` asks for «ریشه دوم», not «جذر» (`_74-e-minutes.qmd`, `_74-f-small.qmd`).

## Table of organs, row by row (question 7)

| Row | Source opened | Verdict |
|---|---|---|
| Knee | ACR-SPR-SSR knee parameter (PDF, ACR portal) | right as a base. The guide adds at least one T1 plane for marrow and slices of 4 mm or less. «پیکسل زیر ۰٫۵» not confirmed |
| Spine | none | usual practice, from memory |
| Liver | ACR LI-RADS v2018, chapter 12 | wrong, F3 |
| Bile ducts, vessels | none | usual practice, from memory |
| Heart | Kramer 2020, full text | right: cine, late enhancement at least 10 min after injection, inversion time set to null normal muscle |
| Prostate | PRIME abstract; Ponsiglione 2026 abstract | right |
| Breast | Comstock abstract | right: 22 of 23, 11.8 against 4.8, 86.7 against 97.4 % |

Caption: «سطر کبد از LI-RADS، زانو از راهنمای کالج رادیولوژی آمریکا و قلب از @kramer2020cmr؛ بقیه دانش عمومی است.»

## Every reference (question 8)

Record and claim agree unless noted. Full text opened: alkhiri (M4), wardlaw (T2 separates lacunes; cavity fluid not always nulled: both right), kramer, glidehurst. Abstract opened: hagen, burdette (S4), lansberg, atlas (14 of 17 had intact cells), kidwell (M9), bradley (M8), alemany, nguyen (F1), burgess, comstock, vernooij, nejad, lecler (M3), sheng (M5), nael, prime2025, magnims2025, johnson, borkar, qiba, duering, schaefer, messroghli.
TG-284: treatment position, skin inside the field of view and a readout bandwidth chosen for a shift of 1 mm are there. «برش‌ها فاصله ندارند» I did not find in its text: drop it or give another source. It adds a useful fact: beyond 10 cm from the centre more than 1 mm can remain even **after** the maker's 3D correction.
PRIME and messroghli have published corrections; I did not see their content.

## Other checked points

- FLAIR: CSF null at 2377 ms for 95 % inversion (2380 used); with CSF $T_1$ of 4000 to 4600 ms at most 3 % of its magnetization remains. STIR 263 and 201 ms, 19 % left: right.
- $D$ values: 0.70, 0.45 and 1.20 are plausible examples; 1.1 to 1.8 covers Hagen's oedema.
- 25.8 Hz per pixel, 11.6 mm, 13 Hz, 0.10 and 2.0 ppm; blood ratio 0.21, 0.43, 0.19; predictive values 10 and 64 %; 6.7 (9.8 to 4.3) and 14 %; extracellular volume 31.3, 34.1 and 26 %; false spots 228, 13, 0.003; all exercises: right.
- Ideal ratio against Ch 59 (threshold 5, independent noise) and Ch 46 (limit from the search over many places): consistent. Ch 46 uses «عمق» for the difference; no conflict.
- Safety: no sentence permits scanning a person with the bench machine and none gives a diagnosis. The points that could mislead are M2 and M9.
- Old text: most omissions are covered elsewhere (STIR after contrast in Ch 16). Missing: the short check list «which weighting, which side, noise, uniformity, artefact, does the finding agree in several series»; five lines in lesson b would serve «basic image interpretation». The T1 series before and after contrast is missing too (S2).

## Not checked

ACR spine and MRA parameters; full texts behind a paywall; the wording of the 2026 stroke guideline and its correction; PI-RADS on the ACR site itself; the companion was read, not run; only eight print images were looked at (p08, 11, 13, 18, 21, 23, 29, 30), figures otherwise only through their captions and data.
