# Chapter 43, student review

Read in print order from p08 to p45. Page = image number (printed page is one less). Guesses, self-tests and the studio were done before the page with the answer was opened, except that four rows of the studio's answer table share p37 with the tasks and were seen first.

**Counts:** WRONG 2, MISLEADING 4, UNCLEAR 7, WISH 4.

## Findings

**W1 (WRONG)** p22, caption of figure 43.8. Now: «راست: برش عرضی، … چپ: همان محورها از پهلوی چپ بیمار.» Problem: the panels are the other way round in print. The axial slice is on the LEFT, the side view on the RIGHT. How I know: enlarged the page. This is the figure that teaches left and right. Corrected, ready to paste: «چپ: برش عرضی، چنان که رادیولوژیست می‌بیند، از سوی پا به سر. چپ بیمار در سمت راست این برش است. راست: همان محورها از پهلوی چپ بیمار.» (Or swap the panels and keep the caption.)

**W2 (WRONG)** p22, first sentence of 43.8, against p24 «پیکسل نیلوفر». Now: «سؤال نیلوفر ساده است: "پیکسل روشن در ستون ۴۷ و سطر ۲۶ است. این کجای جسم است؟"» Problem: on p24 Nilufar's pixel is in column 17, and 47 is only what the drawing predicts. In figure 43.1 the capsule is also on the left of the image, so column 17. I took 47 as the observed pixel and had to go back. Corrected: «سؤال نیلوفر ساده است: «پیکسل روشن در ستون ۱۷ و سطر ۲۶ است. این کجای جسم است؟»»

**M1 (MISLEADING)** p24. Now: «از نقشه، پیکسل کپسول باید در ستون ۴۷ … باشد.» Problem: p28 says «پیکسل‌ها درست‌اند» and p29 cures the label while the capsule stays in column 17. So 47 is expected only if the phantom went in head first. Corrected: «اگر برچسب‌ها درست باشند و سطرها واقعاً به سوی چپ بیمار بروند، پیکسل کپسول باید در ستون 47 … باشد.» Keep the two calculations.

**M2 (MISLEADING)** p37, studio. Now: «طرح‌های دیگری را هم که شرط‌ها را داشته باشند می‌پذیرد.» Problem: not for geometry. I gave `studio.py` first pixel (−64, −64, −15), row direction +x, marker column 44, row 37. This puts the marker at (24, 10, −15), as required, but three lines FAIL (`first_x`, `row_x`, `column`). Nothing in the data says that column numbers must grow with the machine's X. Corrected, add to task 5: «ستون‌ها را در جهت +X دستگاه و سطرها را در جهت +Y بشمارید؛ پیکسل شماره ۳۲ روی مرکز است.» Or let the program test the position of the marker instead of three fixed numbers.

**M3 (MISLEADING)** p29, «هیچ محاسبه‌ای نمی‌تواند بفهمد ورودی با واقعیت فرق دارد», and the main-idea box «هیچ محاسبه بعدی خطای آن را پیدا نمی‌کند». Problem: the paper cited just below is titled "Computer Automated Detection of Head Orientation for Prevention of Wrong-Side Treatment Errors". By its title a calculation on the image can find some of these errors. I know only the title; the expert should open the paper. Corrected: «هیچ محاسبه‌ای که فقط برچسب‌ها و بایت‌های همین پرونده را وارسی کند، نمی‌فهمد که ورودی با واقعیت فرق دارد.» Box: «وارسی بایت‌ها و برچسب‌ها خطای آن را پیدا نمی‌کند.»

**M4 (MISLEADING)** p29, «درمان». Problem: after the cure the picture does not change: the capsule stays on the left of the screen, and that side is now correctly called the patient's left. The text never says so. A reader of figure 43.1 expects the capsule to move to the right. Add after the calculation: «خود تصویر عوض نشد و کپسول هنوز در سمت چپ صفحه است. ولی حالا پرونده می‌گوید سمت چپ صفحه، چپ جسم است.»

**U1 (UNCLEAR)** p17, «آزمایش»: «x=30 و y=−12 میلی‌متر». The axes come only on p22, so the minus sign for "towards the front" looks like an error. Corrected: «کپسول همان‌جا بود که نقشه می‌گوید: ۳۰ میلی‌متر به سوی چپ و ۱۲ میلی‌متر به سوی روبه‌رو.»

**U2 (UNCLEAR)** p19, ten bytes. It is never said that the bytes are hexadecimal; only «4 × 16 = 64» hints at it. A school leaver reads 40 as forty. Add before the bytes: «هر بایت با دو رقم در مبنای ۱۶ نوشته شده است؛ مثلاً 40 یعنی 4 × 16 + 0 = 64.»

**U3 (UNCLEAR)** p36, table 43.12. All data are there except the constant that turns k into a gradient: 42.577 kHz/mT appears only in the answer (p38). I took it from memory. Add a row: «نسبت ژیرومغناطیسی پروتون | 42.577 kHz/mT».

**U4 (UNCLEAR)** p36, tasks 1 and 2. Whether «روشن شدن گرادیان» is the beginning of the ramp or its end is decided only by the words «رشد می‌کند» in the answer. 200 µs hang on it. Add: «لحظه روشن شدن گرادیان، آغاز رشد آن است و لحظه خاموش شدن، آغاز کاهش آن.»

**U5 (UNCLEAR)** p37, the file `studio-empty.csv`. The 23 English names (`lobes_up`, `places`, `label_minus`, `row_x`, …) are not explained in print. Levels must be entered without sign: my −5.634 and −6.239 mT/m failed, 5.63 and 6.24 passed, though the answer says «در جهت مخالف». Add one line: «بزرگی گرادیان‌ها را بی‌علامت بنویسید» and put the file's name beside each row of table 43.13.

**U6 (UNCLEAR)** p39, marking table. Task 6 («دفاع») has no points, and the table does not say so. Suggest last row: «جای نخستین پیکسل، راستاها، پیکسل نشانه و پاسخ دفاع | 2».

**U7 (UNCLEAR)** p10. The heading says «چهار شماره‌گذاری», the figure has three panels, and the missing one is the guess the reader has just made. Add to the caption: «حالت چهارم، همه شماره‌ها یکی بیشتر، در اندازه تصویر با تصویر راست یکی است و کشیده نشده است.»

**S1 (WISH)** p28, table 43.8 comes after the answer has been given on the same page. The reader only checks it. Put the table, without its last row, before Zohreh fetches the holder, with: «کدام خطا هر سه عدد نیلوفر را می‌سازد؟ پیش از ادامه، ردیف‌ها را یکی‌یکی کنار بگذارید.»

**S2 (WISH)** p26. The method for an unknown image is never stated in one sentence. Add to 43.9: «برای یافتن چپ بیمار، عدد اول u را ببینید: اگر مثبت باشد، با رفتن به راست صفحه به چپ بیمار نزدیک می‌شوید؛ اگر منفی باشد، به راست او. اگر صفر باشد، چپ و راست در طول سطر عوض نمی‌شود.»

**S3 (WISH)** p13. The 3 T design never uses the buffer formula, and self-test 3 needs «rate × pause», which was not shown. Add: «برای توقف 1.7 ثانیه، 33 × 1.7 ≈ 56 مگابایت لازم است.»

**S4 (WISH)** print: table 43.1 breaks after two rows (p11 to p12), so the loss of readout 7 is on another page than the pause; the main-idea box of 43.3 breaks after two lines (p13 to p14).

## The special questions

1. **Left and right: yes.** Opening: first pixel x = −64, u = (1, 0, 0), step 2. Column 17 gives −30, column 47 gives +30, so x grows to the right of the page and the right edge is the patient's left *according to the file*. My own case: p0 = (90, −70, 10), u = (−1, 0, 0), step 2. Column 0 is x = 90, column 80 is −70, so the left edge is the patient's left. A side slice, u = (0, 1, 0), has no left and right along the row; x of p0 gives its side. I used only "x grows to the left", no picture rule. The lesson also taught me that this is what the file claims, not what is true.
2. **The label.** I guessed it on p08: left/right and head/foot both changed, front did not, so a half turn about the front-back axis, so head first/feet first. It was confirmed on p27. Readout numbering can be excluded from p10 on, because it cannot change head/foot; the network by Maryam's byte check on p08; the pixel formula on p24. The wrong Fourier sign and prone position are excluded only by the table on p28. The clues are fair. p19 («همه اشتباه این فصل در همین کمتر از هزار بایت است») narrows it further.
3. **Buffer: yes.** Own numbers: one readout each 5 ms, storing 2 ms, pause 120 ms: 122/5 = 24.4, so 25 places; 25/(1/2 − 1/5) ≈ 83 ms to empty. Self-tests 7 and 0.64 MB correct, exercise 2 correct.
4. **Supplementary lessons.** I would miss the archive (43.11), above all "received is not kept", and the privacy lesson (43.12). I would miss least the year of data (43.13): only the separate backup and the tested restore stayed with me. The thread survives, because the question is closed before them (p30) and each returns to the capsule or the label. The studio is a different thread (timing of chapter 38); it closes the volume, not this chapter.
5. **Studio.** Worked completely. All my times passed the program although several differ from the printed ones; so did 8 places instead of 4. My answers for buffer (4), time (170 µs), geometry (64, −64, −15), pixel (20, 37) and the defence (−24, 10, 15) equal the printed ones. Missing or unclear data: U3, U4, U5. Not fair to a sound second geometry: M2. The program cannot test the behaviour on overrun or the defence. My guess for a reader of this level: 60 to 90 minutes, more if chapter 38 is not fresh. This is a guess, not a measurement.
6. **The pixel lesson (43.7).** Needed: 2071 and 3810, the two factors, the result 1.00. Useful once: 4000. Not needed: 84 percent, 0.00024, 0.0076. The last two also compare a half step with a whole step. One sentence «گرد کردن بسیار کوچک‌تر از نوفه است» would do.

## Reading record

- **Story:** A capsule drawn on the left appears on the right and towards the feet. Numbers need labels; a wrong label can give a perfect picture. The buffer must survive the worst pause, and a lost readout must be reported. The raw file and the DICOM file carry the labels; the scale factor gives the value. Three labels give the place in the body. The scan sheet said head first while the phantom went in feet first, and only a marker known from outside shows it. Breaks: W2 and M1.
- **Does the question carry?** Yes, to 43.10. It is weakest in 43.6 and 43.7, where the capsule is hardly present.
- **First place I could only believe:** p13, the disk table and the 205 and 33 MB/s, taken from other chapters. In the main thread there was none; every line of the geometry could be recalculated.
- **Figures before words:** good at 43.3, 43.5 and 43.9. Figure 43.10 is the best of the chapter.
- **Too dense:** p13 (3 T design). **Too short:** the machine axes on p27; X is defined only by «x = X» for head first.
- **Where I would have stopped:** p13 on a first reading; otherwise p36, at the table of the studio.
- **Derivations:** all four on p42 could be followed.

## The ten changes that help most

1. W1. 2. W2. 3. M1. 4. M4. 5. M2. 6. S1. 7. U1 and U2. 8. U3, U4 and U5. 9. M3. 10. S2.

## Not checked

Citations (only the title of Christensen 2006 was used), the disk measurement, the simulated percentages of table 43.3, and references to other chapters. Of the companion only `studio.py` was run, with five plans kept in `_render/review-ch43-student/`; its code was not read.
