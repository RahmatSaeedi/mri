# Chapter 1: rulings on the three reviews (2026-12-24)

Do every item unless this file says otherwise. If you disagree, show the calculation. Texts ready to paste are in
`ch01-review-expert.md` (E), `ch01-review-student.md` (S), `ch01-review-language.md` (L). After pasting, read the
paragraph as a whole.

## Science

1. **E-W1** caption of the answer figure. **E-W2 = S-M1** the maximum is along the axis only: three places (rules, self-test 2, p. 38).
2. **E-M1** beginning and end of field lines. **E-M2 = S-M2** Ampère's law is shown for the straight cable and accepted for the
   coil (E's text). **E-M3** which gradient, and symmetry. **E-M4** validity of the Taylor series and the full series of e^x.
   **E-M5** 4 µT/cm is a rate. **E-M6 = S-U11** exercise 16, both roots, decision 1.8 cm.
3. **E-U1 to U6**: all. For E-U3 also use the symbols $B_z(0,z)$ in the derivation, so that lesson, summary and exercises agree.
4. **E-S1, S2, S3**: accepted; S1 goes where the cross product already exists. S2 into derivation 5.
5. **S-W1** Table 1.1 with four decimals from the program; the text then subtracts exactly those numbers (also p. 11).
   **S-W2** correct the promise. **S-M3** Zohreh writes 3.37 from the direct sum, and the text says why not 3.35.

## Teaching

6. **S-U1** a new figure: axis closed by a large half circle, the turns pass through it once. The tangent substitution
   moves to the key derivations.
7. **S-U4** curl in numbered steps, like the rectangle; use the space won by the cuts below.
8. **S-U2, U3, U7, U8, U9, U10, U12**: accepted. U7: one worked line for each of the two rules.
9. **S-U5, U6** symbols and words: one clause each at first use; «دستگاه رومیزی» and the four people are introduced here,
   because this is the first chapter (half a sentence each: name and work). Announce the change from $r$ to $\rho$.
10. Section 4 of S (lines that do not follow): give the missing line for 1, 5, 6, 9, 10, 11; items 2 and 4 get one sentence.
11. **S-H1** another question (where is the angle 10°?). **H2** one sentence in the gradient lesson. **H5** accepted; also name
    programming where the prerequisites stand.

## Cuts

12. Leave out: the box on automatic differentiation (Ch 47 explains it when needed), the uniqueness part of Helmholtz's
    theorem (keep one sentence with the splitting form E-S3), the spherical Laplacian eq. 1.53 with its proof only if
    no later chapter cites it (`grep` first; Ch 7 uses cos θ/r²: then keep it in the derivations). The identities 1.55, 1.56 stay
    in the derivations, marked «برای @sec-ch07».
    Correct plan and coverage. The aim is a chapter that is not longer than now.

## Language (L)

13. Accept every row, read in its context, with these exceptions: L4 = E-W1 (E's cause: sign of the second derivative); L8, L9 =
    E-M5; L42 = E-U2; L34 as L gives it; L17 = E-U1 opening (L's nouns, and E's two conditions: symmetry and air). The first two
    paragraphs of the book: take L's version as the base, and check that the four people get name and work somewhere in the
    chapter (ruling 9).
14. «مشتق دوم», never «خمیدگی». «میدان روی محور» (place) and «مؤلفه محوری» (component) in every sentence.
15. Glossary: add «کران بالا» (upper bound) with `add_term.py`; the other two words get no row.
16. Layout: keep «در این فصل یاد می‌گیرید» with its list (make the first figure a little smaller).
17. Read the new faults at the end of `outline/writer-brief.md` (reviews of Ch 2 and Ch 1) and search the chapter for them.

## Round-two log (writer, 2026-12-24)

- Rulings 1 to 17: carried out; none disputed. One check stays red until the coordinator edits the glossary (last bullet but two).
- 2: E-M6: roots 0.020 and 0.49 m; the current sum gives 1.8 cm, and 5.46 degrees at 2.0 cm. Decision 1.8 cm.
- 3: `B_z(0,z)`, `B_z(rho,z)` in lesson i, its figure, the disc mean, the summary; the lesson before (g) keeps `dB_z/dz` "on the axis".
- 6: new figure `ch01-loop`; the tangent substitution is key derivation 7.
- 11: new example 3, label `exm-ch01-angle` (was `exm-ch01-five`): 10 degrees at 4.8 and 20.7 cm, current sum 4.3 and 21.0 cm.
- 12: automatic differentiation and the uniqueness part of Helmholtz are out. Spherical Laplacian kept in derivation 5 with
  z/r^3 = cos(theta)/r^2, because Ch 7 uses it. Plan corrected; coverage needed no change.
- 13: the "Now" texts of all 57 rows were searched in the chapter by script: only harmless matches are left.
- 15: «کران بالا» added.
- Own changes beyond the list: «چگالی جریان» introduced with its English name; circles of the gradient figure now stand for equal
  steps of the field; most figures a little smaller; two worked integrals displayed instead of inline; three new tests (23 in all).
- Program: new outputs for the 5 and 10 degree places, the series about the centre, the cable at 6 and 7 cm.
- For the coordinator: glossary row "automatic differentiation" has first_chapter 1, and the chapter no longer uses it, so
  `check_terms` reports one error. The word stands in the text of Ch 5; ruling 12 names Ch 47. The Helmholtz note may still
  mention uniqueness. The ledger check fails on two missing entries used in `companion/ch03/mixing.py`, not on this chapter.
- Checks: `accept.py 01`: tests, lint, figures, coverage 10/10 clean; 0 lost glyphs, 0 overflows; 51 pages (53 before), every page
  viewed. Two figures (1.8, 1.12) float between a sentence or step and the equation after it.
- Not checked: HTML version; links to other chapters; what those chapters promise in return; the sources were not reopened.
