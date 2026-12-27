# Chapter 8: rulings on the three reviews (2026-12-24)

Do every item. If you disagree, show the calculation. Ready texts are in `ch08-review-expert.md` (E), `ch08-review-student.md` (S),
`ch08-review-language.md` (L). After pasting, read the paragraph as a whole. Where E and L touch one place: E's facts in L's words.
The answer (0.50 and 0.91) is confirmed by three independent routes.

## Science

1. **E-M1 is the most important item.** The question is limited to the wall in the opening («در این فصل فقط اثر همین دیواره را حساب می‌کنیم»), and
   just before the decision a second shell stands behind the steel. Add the cold aluminium shield to your own ring model, with
   a test, and print your number (E: 0.59 at 1 ms, 0.62 at 10 ms). The decision then reads: thin steel alone is not enough, active shielding is
   necessary. Say that the shield's data are a teaching assumption of exercise 6.
2. **E-W1, W2** (= shared facts, already corrected): fat about −8.4, bone −11.3 ppm. Open one source for fat yourself and Hopkins 1997 (abstract)
   and add them with `tools/add_ref.py`. Exercise 5 with +0.6 ppm. Correct the plan's table too. **S 6**: three unrelated remarks after the
   table become one that is needed later.
3. **E-W3 (with L-W3)**: E's text. The scene of Hadi's false relief must stay: before it the text may say only what the depth means in a thick
   conductor. The table of E (tubes at 1 kHz) is good material for the lesson on the tube, in two rows at most.
4. **E-W4 (= L-W1), W5 (= L-W4), W6, W7, W8 (= S-M1, L-M3)**: accepted. W7: E's points for the curve.
5. **E-M2 to M6, U1 to U4**: accepted. M3: recalculate everything that depends on 37 cm.
6. **E-S1, S3, S4**: accepted, one sentence each. **S2**: only if you open the patent or another source that says it.

## Teaching

7. **S-U1, U2**: accepted, central: aluminium is worked out on the page, steel in one line or a table row; the reason for α stands
   where α first appears.
8. **S-U3**: a figure for the Lorentz sphere. **S-U4 to U12, M2**: accepted. U7: a 1.5 T row and curve. U5: chapter 7 has the
   dipole field; look up what form it prints and refer to it by label.
9. **S-S3 (lesson 8.7 is where the reader leaves)**: E at the skin, the left panel of the figure and charge relaxation move to the supplementary
   lesson; what stays is tied to the wall in its first sentence. **S-S1**: aluminium at 1 kHz in the table. **S-S2, S4**: out. **S-S5**: accepted.
10. **S 6 and 7** (numbers that hide the idea, repetition, what can go): accepted. Target: at most 43 pages.

## Language

11. **L**: every row in its context, except on text that leaves by the rulings above; layout 1 to 4.
12. Words settled for the whole book (glossary changed by the coordinator): conductivity «رسانندگی», never «رسانایی» (lessons e, f, h, i, l,
    closing); initial condition «شرط آغازین»; «پوشش فعال» is the method, «سیم‌پیچ پوششی» the coil; thermal shield «سپر گرمایی».
13. `diagrams/ch08-pre.tex` was corrected and rebuilt by the coordinator.

## At the end

`python tools/accept.py 08`, view every page, a log at the end of this file: item, done / not done, why.

## Log of round two (writer, 2026-12-24)

Result: 43 pages (draft count, with the reference list), 12 lessons, 15 figures, 18 tests.

| Item | Done | Remark |
|---|---|---|
| 1 (E-M1) | done | Own ring model with a second shell (`with_shield`): steel wall 0.585 at 1 ms, 0.619 at 10 ms, 0.737 at 50 ms; aluminium 0.496. Second route with endless tubes agrees within 0.02 (test, step). Table 8.8 has a row for wall plus shield with active shielding: shortfall 2.1 %. Ledger A-168. |
| 2 (E-W1, W2, S 6) | done | Bone −11.3 (hopkins1997bone, abstract only), fat about −8.4 (ong2015fat, PDF opened: mouse fat −8.83 and −8.69, oils about −8.3). The number −8.4 is a choice near that range, and the data table says so. keskin2026 is no longer cited here. The remark on nuclear magnetization (factor 2300, L-W8) left the lesson. |
| 3 (E-W3) | done | Own calculation 0.4 % and 13 %, as one column of the table in lesson h. |
| 4 (W4 to W8) | done | W7: E's points, with a test only at the four table frequencies. W8: Zohreh's drawing now has 10 degrees to the surface, so that it is the calculated case. |
| 5 (M2 to M6, U1 to U4) | done | Own values: 29.8 and 1.00 ms; foil 0.47 ms; Q 656. |
| 6 (S1, S3, S4, S2) | done | S1 own values 0.60/0.93 and 0.39/0.89. S2: patent US 7,962,019 opened; it says that the warm bore is typically stainless steel. |
| 7 (S-U1, U2) | done | With the unrounded time constants the shares are 0.297, 0.218, −0.017 (S: 0.299, 0.220, −0.017, without the loss during the ramp). |
| 8 (S-U3 to U12, M2) | done | New figure `ch08-lorentz`. |
| 9 (S-S1 to S5) | done | New figure `ch08-efield` in lesson l. zulf2025review is not cited at all (the row in the data table was cut for length). |
| 10 (S 6, 7; length) | done | To reach 43 pages also removed: table of B, H, M; exercises on the steel report, two exponentials, silver, slits; the derivation of the slab series (now one sentence); the check by bound currents in derivation 2 (still a test). |
| 11 (L) | done | Except rows on removed text (W8, U10 changed as above, part of M14 merged). |
| 12, 13 | done | |

Not checked: Hopkins 1997 beyond the abstract; the Cole–Cole points of E between the table frequencies; the factor 1/20; printed
references to other chapters (they resolve only in the whole book). wapler2014materials was added to the references and is not cited.
