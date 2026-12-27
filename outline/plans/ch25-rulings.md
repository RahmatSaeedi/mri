# Chapter 25: rulings on the three reviews (coordinator)

Reviews: `ch25-review-student.md` (S), `ch25-review-expert.md` (E), `ch25-review-language.md` (L). Everything not named here is accepted, unless your own check says it is
wrong; then write why in the log. Pasted texts are proposals: keep the idea, fit the words.

## A. Design and numbers

1. **Axial straps (E-W1, S-W1): option (b).** The requirement of 3 g in every direction stays; the axial straps become thicker (about 370 mm2; calculate) because only two of four pull. A
   requirement is not lowered because the design misses it. Follow it through budget, tables, hold time, data, assumption, program, handover.
2. **Cooling tightens the straps (E-W2).** Accept, with the cold preload of about 100 MPa. The spring pack is from the reviewer's memory: the GE patent says how the preload is applied; use what a
   source says, otherwise name it as one possible solution.
3. **Hold time (E-W3, M1, M2, M7; S-M1, U1, U2, U3; L-36).** One consistent story: (i) S-U1, the chain from 29 to 10 days: with the right load and the right volume Hadi's method gives about 29
   days again, and the whole difference is the warming shield; (ii) the table of what other assumptions give (E-M2, at most six rows); (iii) the answer everywhere as "about ten days, range 6 to 18", with "3.7 days if the
   vapour does not cool the shield at all" said once; (iv) the word «محتاطانه» goes. The T^4 branch for the foil in the program. The maker's 70 to 80 % concerns transport: not a source for 500 L.
4. E-W4, W5, M3 to M6, M8, M9 accepted. Blanket: E-M3 with S-M2, M3, M4, L-6, L-7, L-49. S-M3 (how much worse contact must become for 60 layers): your own calculation, short.
5. E-S1 to S3 accepted: they are safety. S3 (end plates 11 to 14 mm) also in the design table; the strip estimate is named as an estimate.
6. S-U4 guided reading of the map, numbers on the lines (L-3 of the print faults); S-U5 say how a 0.6 m strap fits; S-U9 = L-12: draw the next line.
7. S-U10: one value for one load; say from which shield temperature.

## B. Chapter 10

Both hold times are right for their magnet. Chapter 10 is changed by the coordinator with the texts of E; you add the reference in lesson j (E, end of section 3).

## C. Language

8. All L rows accepted. Title: «مهندسی کرایوستات و سرماسازی: سردساز و آهنرباهای کم‌هلیوم» (coordinator changes `chapters.yml` and `_quarto.yml`; you change the main file).
   Words: «از کار افتادن» (event), «خاموش» (state); «عایق چندلایه»; «انتهای سرد» of a lead, «سر سرد» of the cooler; «پمپ‌کردن سرمایی»; «آهنربای با حمام هلیوم»; «عمق پوستی».
   $\eta$ = «بازده خنک شدن سپر با بخار».
9. Safety sentences L-14 to L-20: accepted without exception.
10. The glossary is changed by the coordinator (done).

## D. Handover

New keys of E, section 4, by name; the ones that changed get their new values. The permitted pressure of the helium vessel: state an assumed value with its reason, or say plainly that chapter 24 needs it from the maker.
The vent line itself is sized in 65.

At most 41 pages.

## Log of round two (writer)

Date 2026-12-24. Sources reopened: GE patent (web), Tobler table 2a (page image), Parma, MHRA, Wirths (local copies).

| Ruling | Done |
|---|---|
| A1 | 3 g kept in every direction. Axial straps 370 mm2 (72.1 kN, 195 MPa); total 35.6 cm2, 0.094 / 2.17 W. Budget at 50 K 26.3 / 1.30 W; working point 26.4 / 0.96 W (new), 1.06 W (aged, margin 0.39 W); hold 10.2 days. Followed through program, tests, tables, figures, exercises, ledger, handover |
| A2 | Cold preload 100 MPa. Own contraction 1.16 mm, 119 MPa between fixed ends (own calculation, NIST fit for G-10 along the warp, coefficients checked on the NIST page). The part of the patent page that I read mentions no springs (its last 14 000 characters were not read): the place of the trunnion on the cold vessel and a nut at the warm end set the tension, reached when the vessel is full of helium. Text says this; a spring is named only as "another possible way" |
| A3 | Chain 29 -> 28 (right load and volume) -> 10; table of six assumptions; "about ten days, range 6 to 18" in lesson, key idea, summary; 3.7 days once in the prose (it also stands in the table and curve for eta = 0); «محتاطانه» gone; T^4 foil in program with a test; maker's 70 to 80 % removed |
| A4 | W4, W5, M3 to M9 done. Contact must become 6.6 times worse (38.1 instead of 5.8) for 60 layers to equal 30 |
| A5 | S1 to S3 in lessons j, e, b; end plates in the design table, named as an estimate |
| A6 | Guided reading; numbers on the dashed lines; 80 W line drawn (right panel; outside the drawn range in the left); strap runs across the end face |
| A7 | 0.96 new, 1.06 aged, 1.03 with the cooler off and the shield still at 43 K; each says which |
| B | Reference to exm-ch10-hold added in lesson j |
| C, D | All rows done; title changed; new handover keys below. Permitted pressure of the helium vessel: not stated here, the text says it must come from the maker |

**My own change:** the contract for the part is now 5 days, not 7. With a range that starts at 6 days, and 5.2 days from a vessel with 1000 L, 7 days did not follow from the numbers.

**Refused or changed**
- L-15: the source says "should be visually checked annually" for the external pipe; the text says exactly that.
- L-47 «نشتی برابر کوچک‌ترین مقداری که نشت‌یاب نشان می‌دهد»: replaced by the number, because E-M4 shows that it is not the limit of the instrument.
- L-32/49: the caption does not call the gap "contact" (S-M2 is right: most of it is radiation).
- E-W1 option (a) and E's "14 % stays behind" as a separate day value: the latter is named as part of eta.
- Table of gas heat (three rows) and the listing of `operate` removed for space.

**For the coordinator:** chapter 10 should say 1.30 W (not 1.29 W), «برآورد» instead of «محتاطانه» in exm-ch10-hold, and «تنش» as in E. `check_terms` takes «بودجه گرما» in a caption for a picture word.

**Not checked:** heat of a real stopped cold head; a maker's lowest level at field and hold time of a 3 T bath magnet; end plate only as a strip; preload of a real magnet; capacity of charcoal for helium at 4.2 K; EN 17527 beyond the catalogue page; 60 Hz map not used in a calculation; HTML and e-book not looked at. The last part of the patent page. The old program of the first draft was not run.

**State at the end:** `accept.py 25` all exit 0, 41 pages, 0 overflows, all pages viewed. One readability "look" is left: a paragraph with 10 numbers in lesson g.
