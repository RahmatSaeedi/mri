# Chapter 10: rulings of the coordinator for round two (2026-12-24)

S = `ch10-review-student.md`, E = `ch10-review-expert.md`, L = `ch10-review-language.md`. Every finding not named here is accepted as its
reviewer wrote it. Paste-ready texts are proposals: the chapter must read as one voice.

## Biggest changes

1. **The lower limit (S-W1, E-W1).** 740 L and 3910 L hold only for metal at ONE temperature. The ideal, with gas leaving at the starting temperature
   to the end, is 513 L from 77 K and about 2010 L from 293 K. Checked by the coordinator with a third calculation (energy balance; and blocks in
   series: 1 block 750, 3: 612, 10: 556, 40: 539 L). The model of one temperature stays as the first, simple case; the idea that slow filling
   from below BEATS it is a gain for the lesson, not a footnote: it is the reason for the advice. Zohreh's sheet: 1370 L, lower limit 510, upper limit
   10 200. Change tables, captions, summary, exercises 10 and 14, self-test 3, ledger, hand-over file, tests (add the block model).
2. **What 0.5 means and what supports it (E-M1, S-U8, S-S1).** Say that $\eta$ refers to the temperature of the metal at that moment. Add the two
   laboratory cool-downs, after opening both sources yourself; give the starting temperature with each (Kolkata: about 100 K, not 77; Argonne: not
   stated) and say that they support the size, not the value. Then S's ladder table (221 000, 149 600, 10 200, 1370) with S-U8's "law, table,
   assumption".
3. **"Heat in the metal" (S-M1, L-M11, M12, M13, W1).** L-M12's defining sentence, S-M1's opening. L-W1: the key idea now says the reverse of the
   physics.
4. **Vapour pressure (E-W2, W3, S-U10, L-M14).** E's text; remove $10^{-64}$. Look for a primary source of solid nitrogen (Fray and Schmitt 2009); if it cannot
   be opened, print only "less than a ten-billionth" without the $10^{-12}$ value. E explains the 15 % by TWO causes, which overrides S and L.
5. **Studio (S-M5, L-M15, M16, M17, U58, E-M3).** The limit on Q names the state of the loop: about 410 with the sample inside, about 446 empty (print what
   your unrounded numbers give, rounded up). Radius of the cold loop is $a+d$, said in the data. Effective emissivity 0.8 for a glass or composite dewar, and why
   metal walls are not allowed; about 3.5 L in eight hours. E-S2's measured example in one sentence, if you can open it. State a time only as
   an estimate.
6. **Length: 42 pages or fewer.** Cut in this order: derivatives of ln Z, fluctuations, two-state peak (regenerator: two sentences in the lesson on cryocoolers);
   magnetic cooling to five lines without figure and derivation; the formula with $\mu$; example 3; noise figure (Ch 6 and 34 have it; keep the definition of
   $T_n$ that the studio needs); code listing at most ten lines; the numbers of p28 to 30 that table 10.8 repeats; the second gas ratio.

## Other rulings

7. S-W2 = L-W9: 1.03 W arrives, 0.96 W is taken at 50 K, 0.07 W goes on.
8. S-M2, M3, M4, U1 to U5, U7, U9 accepted. U7: give the cause for steel only with a source (electronic heat capacity of the alloy and its magnetism); otherwise say
   openly that the lattice picture of this lesson does not explain it.
9. E-M2: 150 MPa for steel with Parma; composite: «فرض». E-M4, U1, U2, U3, U4 accepted. E-M5: 6.04 K by name from the hand-over file of Ch 22.
10. E-S1, S3, S4 accepted. Safety stands where the work is described.
11. RRR is resistivity at **273 K** over that near 4 K, in the whole book (`decisions.md`).
12. Words: «جرم سرد» stays, as an object; stage of a cryocooler and of an amplifier «طبقه», «مرحله» for steps; «بهره» only gain; energy level «تراز»,
    never «پله»; cooling power «توان سرمایشی»; limits «حد پایین», «حد بالا». L-U50 «درشت‌حالت» only if the word is still needed after the cuts.
13. L-M7 of the list "two meanings": h:3, the supplier asks one question, how many litres.
14. The rewritten and new glossary rows are already in `glossary/terms-fa-en.csv`; use the same definitions.
15. Print faults of L accepted; label digits: one kind per figure.

## Not to do

No new lessons. Do not touch chapters 6, 22 or shared files other than through the two tools.

## Log of round two (writer)

| Item | Done | Remark |
|---|---|---|
| 1 lower limit | yes | Program: energy balance 513 L (77 K), 2015 (293 K), 35 (25 K). Own block model from 77 K, litres until 99 % of the heat is out: 1: 713, 3: 576, 10: 523, 40: 509. The coordinator's series (750, 612, 556, 539) and the expert's (711, 612, 547, 524, 511 for N = 1, 2, 5, 10, 30) differ in the stopping rule; mine agrees with the expert's. Text prints "about 520 L for ten parts, until 99 %". New test. |
| 2 the 0.5 | yes | Both sources opened. Kolkata 0.20 L/kg from about 100 K, Argonne 0.33 L/kg. The Argonne report is dated February 1973, not 1972. Ladder table and "law, table, assumption" added. The Kolkata page carries no date; its reference has the year of opening. |
| 3 heat in the metal | yes | |
| 4 vapour pressure | yes | Fray and Schmitt not openable (the server answers with a web page): only "less than a ten-billionth" is printed, no 1e-12 and no 800 K. Hydrogen cited (Baglin). |
| 5 studio | yes | 409.7 rounds to 410 with the sample, 447.0 empty (the 446 of the ruling comes from rounded input). Emissivity 0.8, 3.5 L. ISMRM 2008 opened and used; ISMRM 2024 only seen in a search result, not used. Marks as a list instead of a table. |
| 6 length | yes, 42 pages | All cuts of the ruling were not enough (47 pages). Also cut: figures heat, gas, noise circuit; the expansion of the entropy and the proof for floating layers (one sentence each stays); table for 1 kg of copper (numbers in the text); exercises 5 and 12; second-route cooler time; four rows of the data table; self-test answers set as in Ch 9. |
| 7 to 9 | yes | U7: no source for the cause in steel was looked for beyond the reviews; the text says that the lattice picture does not explain it. 6.04 K read by name from Ch 22: about 0.2 mJ for 1 cm of wire (alloy scaled with T^4). |
| 10 sources, safety | yes | Balibar, Terada opened and cited. Lebrun and Tavian not opened, not cited. Year of the Terada manuscript (2025) is uncertain. |
| 11 to 15 | yes | «درشت‌حالت» not needed. |
| Language rows | yes | Rows whose sentence was cut fell away: W8, H59, part of U39, part of W5. |
| check_terms, "25 برابر کمتر" | false alarm | The words belong to two phrases («۲۵ برابر» and «کمترین کار»). |
