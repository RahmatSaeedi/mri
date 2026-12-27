# Chapter 2: rulings on the three reviews (2026-12-24)

Do every item unless this file says otherwise. If you disagree, show the calculation. Texts ready to paste are in
`ch02-review-expert.md` (E), `ch02-review-student.md` (S), `ch02-review-language.md` (L). After pasting, read the
paragraph as a whole.

## Science

1. **E-W1** mirror line, both texts. The sign of the spectrum (kernel $e^{-i\omega t}$) is shared with Ch 4.
2. **E-W2** the letter figure: one scale for all three panels. Not the caption solution.
3. **E-W3** source of 3.4 ppm. **E-M1** decay in the tube of water. **E-M2** one frequency in a pixel. **E-M3** the
   transverse field, all texts. **E-M4** loss inside the band. **E-M5** the opposite sign.
4. **E-U1 to U4, E-S2**: paste. E-S1 = S-M1: one warning at the place where Q changes its meaning.
5. **S-W1** every number with a sign stands in `$…$`, in tables AND prose. `lint_chapter.py 02` now lists them (19).
6. **S-U1** $f_0=\bar\gamma B_0$ and the name of $\bar\gamma$. **S-U2** two real multiplications; use exactly the factors
   $2\cos$, $2\sin$ of chapter 11, lesson h, and check the sign of $Q$ against it.
7. **S-U3** 10 kHz and 4 degrees. **S-U4, U5, U6, U8** missing lines of derivation: paste.

## Teaching

8. **S-M1** the current is $I$ elsewhere, but $I$ is a channel here: write the current as $i_c$? No: keep $j$, and say
   BEFORE the three laws that $j$ is the current in this lesson and $i$ stays the imaginary unit.
9. **S-M2** paste both: no claim that division avoids trigonometry.
10. **S-U7** k-space: less content, one figure. Keep: a gradient makes the angle grow along the sample; a row of arrows for
    two values of $k$; the sum is one reading; pointer to @sec-ch13 and @sec-ch04. The integral, $\Delta k$ and the
    field-of-view number leave the lesson (Ch 13 owns them); follow with exercise 2.10 (replace it), summary, coverage, plan.
11. **S-U9** caption and time of the image. **S-U10** one sentence each for مغناطش and پالس. **S-U11** where the observer
    stands: use the wording of chapter 11, lesson b. **S-U12** delete, keep the pointer. **S-U13** the box on the analytic
    signal moves wholly into the section of key derivations. **S-U14** one sentence for each part of the circuit.
12. **S-H1 to H4** accepted (H2: shorten to the example and the pointer; H4: half a sentence for each person).

## Language (L)

13. Accept every row, read in its context, with these exceptions: L2 = ruling 5 (prose too); L3 = the sentence that settles
    the sign, and it must agree with the new section «Sign of a frequency offset» at the end of `outline/story.md`; L6 = E-U1 (L's
    wording); L16 follows the box to the derivations (ruling 11); L19 = S-U11; L23 falls with ruling 2 (one scale); L27, L46 =
    rulings 4 and 8; L30 = E-M3; L31, L39 = E-M4 and S-U4 combined; L32, L33 fall with ruling 10 where the text leaves;
    L13 stays for what remains of k-space; L25 = E-S2; L47 = S-U2.
14. The conductor is «رسانا»; glossary repaired. Add «قضیه دموآور» (with its English name) and «موج مرجع» with `add_term.py`.
15. Read the seven new faults at the end of `outline/writer-brief.md` and search the chapter for them.

## Round-two log (writer, 2026-12-24)

- Rulings 1 to 15: all carried out; no ruling disputed, no item left open.
- 1: mirror line stated as "the other side of the reference"; the sign of the spectrum stands in lesson j after the integral.
- 2: letter figure redrawn, 42 mm per unit in all three panels; the caption states the factor 2.5.
- 6: `Q = -sin((w0 - w_ref) t)` from the wave `2 sin(w_ref t)`: same sign as chapter 11, lesson h.
- 7: 10 kHz = one turn in 0.1 ms; 0.12 % per degree of 2.129 MHz = 2.6 kHz, hence about 4 degrees.
- 10: new figure `ch02-kspace` (k = 0 and 5 per metre, 10 cm sample; the drawn sum of nine arrows is 0.640, exact 2/pi). The
  Fourier integral, the step of k (4.26 per metre) and the field of view (235 mm) left the lesson: Ch 13 must bring them. Exercise 10
  is new (two samples told apart by two readings).
- 11: the box on the analytic signal is now key derivation 2; coverage and plan follow.
- 12: H2: the pole variable is now p, because s is already the signal. H1: the value 0.64 is derived.
- Own changes beyond the list: labels of the beat figure moved into a legend (the longer label crossed a curve); answers 13 and 14
  are now computed by the program; one new test (13 in all); one half sentence on why (1 + x/n)^n tends to e^x (student, section 3).
- Program: exercise 14 factors 0.967 and 0.972 and the edges 0.89 and 0.71 of the circuit agree with the expert's numbers.
- Sources were not reopened: Hernando 2014 is cited on the expert's reading.
- Checks: `accept.py 02` clean (13 tests; lint, terms, figures, coverage 10/10, ledger; 0 lost glyphs, 0 overflows; three
  "look" notes of the readability report left: numbers in lesson c, cross-references in lessons e and j). 43 pages, every page viewed.
- Not checked: HTML version; links to other chapters (a single-chapter draft cannot resolve them); promises to chapters not yet rewritten.
