# Chapter 22: rulings on the three reviews (2026-12-24)

Do every item. If you disagree, show the calculation. Ready texts are in `ch22-review-expert.md` (E), `ch22-review-student.md`
(S), `ch22-review-language.md` (L). After pasting, read the paragraph as a whole. No published value changes: `handover.json` keeps
its values; only the note of `clinical_homogeneity_45cm` gets E's addition (section 6).

## Science

1. **E-W1** (= L on z:143 and g:48): E's text; the cause in main coil 3 is the same (S-U10). **E-W2**: caption, text and the MgB₂
   conductor of the published design. **E-W3**: E's text.
2. **E-M1**: table to 0.01 mm. S wants the table out of the lesson: the lesson keeps turns, layers and kilometres; the exact table
   stands in the data section with E's sentence on rounding, and lesson i uses it as its opening ("why does 0.05 mm matter?").
   **E-M2, M3, M4, M5, U1**: accepted. **E-S1, S2, S3**: accepted.
3. Reference `cosmus2011advances`: look up the DOI at Crossref (search by title), check authors, year and pages, open the
   preprint, add with `add_ref.py`. If it cannot be opened, cite nothing and say so in the log.

## The chain of decisions (the main fault for the student)

4. **S-M2 = "does the wire tolerate it?"** Every check gets its limit, with its source or marked «فرض طراحی»: current on the load line
   (Parizh 2017, about 70 %), hoop stress (50 to 100 MPa typical, and what the conductor itself bears), temperature margin,
   stray field 5 × 3 m, 10 ppm. End of lesson g: a small table «خواسته، نتیجه، تصمیم»; the specification sheet in the summary gets a
   column «خواسته». S-U8 falls into it. S-H4: name the charging time the group accepts.
5. **S-M1**: 11.1 MJ is not printed before the guess of lesson h; it leaves lesson e (E-U1's sentence moves to lesson h as well).
6. **S-M3**: the sentence on the single pair. **S-M4**: say which cells were allowed and why; do not say that the computer
   discovered the radii.

## Teaching

7. **S-U1 to U12**: accepted. U5: the figure on length moves to the end of the lesson on peak field (it uses the arrow of the map).
   U9: second critical curve at 6.0 K. U11: small sensitivity table. U12: the spring picture, the functional goes to the key
   derivations.
8. **S-H1 to H6**: accepted. Exercises 3, 5, 11, 12: give what is missing or a hint.
9. **Shorter**: lesson j (finite elements) to about one page: check with a method that can disagree, watch the trend. The box on
   singular values: two sentences. Magnetic pressure: two sentences. Table of published magnets: at most four rows; the rest is
   in the data section. A question stays open after 11.1 MJ: will the built magnet still be uniform (lesson i)?

## Language

10. **L**: every row, read in its context, except rows on text that leaves by the rulings above. z:143, g:48: E-W1.
11. Glossary: done by the coordinator («کره یکنواختی» = homogeneity volume, DSV is its diameter; sensitivity matrix; sharing
    temperature; new rows صفحه میانی, پوشش غیرفعال, حاشیه دمایی, تونل گرم, قالب سیم‌پیچ). Introduce each in bold with its English.
    «حجم هم‌ارز»: not bold.
12. Tables 22.3 and 22.6: wider columns. The broken brackets of citations are repaired in `theme/ltr.lua`; nothing to do.
13. Read the end of `outline/writer-brief.md` (faults from the reviews of 1, 2, 7, 12 and 22) and search the chapter for them.

## Round-two log (writer, 2026-12-24)

Done: 1 to 13. Points that differ from a ready text, each with its calculation (`companion/ch22/expected/`):

- **1, E-W1**: layers pushed inwards (mean Bz over the length): main 1 25 %, main 2 31 %, main 3 41 %, shield 26 %. The text says
  «حدود ۴۰ درصد» for main 3, not «حدود نصف». The reversed field of the shield is also weaker: last layer about -78 MPa against -178 MPa (one-off run with `field_inside`, not in expected/).
- **1, E-W2**: own run with free cells at 140 cm (radii 0.50 to 0.66 m, ±4 ppm): 65 kA km, 82 cells of reversed current. Conductor named.
- **2**: exact table in the data section; rounding to 0.01 mm gives 9.8 ppm, to 0.1 mm 35.3 ppm (recalculated).
- **2, E-U1**: recalculated: 7.39 MJ, 0.5 mT at 12.4 m; main coils alone 7740 ppm. Sideways shifts and force parts recalculated: they agree.
- **3**: DOI 10.1109/TASC.2010.2084981 from Crossref (authors, 21(3), 2104-2109, 2011 agree); preprint ST196 opened, Table I read.
- **4**: limits: load line 0.70, hoop 100 MPa (Parizh 2017); margin 1 K and charging 2 h are design assumptions (A-446). Parizh names 70 % of
  the critical current; the chapter applies it on the load line and says that this is the stricter choice. With this limit the length closes:
  155 cm gives 0.704, 150 cm 0.741. With Jc = 2500 A/mm2 the design itself would be at 0.708, above the limit; the text says so.
- **6, S-M4**: 1200 cells were allowed. With all 3600 cells open the volume is the same (0.3940 m3) and one cell lies between 0.60 and
  0.90 m, so the restriction did not decide the result.
- **8, exercise 3**: «امکان خاموش شدن» and the energy with iron were removed, because the lesson does not teach them.
- **9**: table of the mesh removed (its three energies stand in the text); figure kept. Published magnets: four rows, two more in the data section.
- L30: the text went to key derivation 6; the minimum principle is stated there, not proved.

Not done: nothing left open. Still unverified: Xu 2000 beyond the abstract; the reason for 7.1 MJ in exercise 12 (two ratios are named,
their shares were not separated).
