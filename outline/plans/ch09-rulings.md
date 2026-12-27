# Chapter 9: rulings on the three reviews (2026-12-24)

Do every item. If you disagree, show the calculation. Ready texts are in `ch09-review-expert.md` (E), `ch09-review-student.md` (S),
`ch09-review-language.md` (L). After pasting, read the paragraph as a whole. Where E and L touch one place: E's facts in L's words.

## Science

1. **E-W1 with L-W8 and S-M3**: the two mixtures are drawn spin by spin, the condition of independence is stated, and the last sentence
   says that the two jars of the opening were different, because their matrices were. One text for the three findings.
2. **E-M1** (confirmed by a second full four-proton calculation: at 1.5 and 3 T inverted, at 50 mT not): the condition $J\ll\Delta f$ stands
   beside the Hamiltonian, the scene names the 3 T scanner, and 50 mT is the counterexample. Add the four-proton calculation to the companion with
   a test. Look up the two shifts in a source or cite Edden for them. **E-M2, U3**: accepted.
3. **E-M3**: accepted, with the source opened by you and added through `tools/add_ref.py`. S-S3 (3:4:3 without proof; 5/4) accepted.
4. **E-M4 = S-M1**: "largest possible signal" is defined beside the opening table; line 3 is changed too.
5. **E-U1, U2, U4, U5, H1 to H5**: accepted. H1: only the scatter, about one part in a hundred thousand; the comparison with coil noise goes
   out unless Ch 11 prints the number. U4: cite arXiv 1504.05787.
6. **S-M5**: S's text is right: with weak coupling the two vectors suffice because we know from outside that the pulse also turns the neighbour.
   Use it in L's words (two sets of molecules, not two methyl groups).

## Teaching

7. **S-W1, W2, W3, M2, M4, U1 to U10**: accepted. U1 and U2 are where the reader could only believe: the rule is named as a law and at once tested with
   numbers; the trace rule is used on the two jars. U6: add the group +y to the figure if there is room.
8. **S-S1, S2**: accepted. **S 5**: p. 28 shorter; p. 23 less dense.
9. The key ideas (S-M2, L) keep their condition. Target: at most 41 pages.

## Language

10. **L**: every row, read in its context, except on text that leaves by the rulings above; the print faults 1 to 9. Fault 7 (row spacing of
    tables) belongs to the theme: leave it.
11. Settled for the whole book (glossary already changed): coherence «همدوسی», incoherence «ناهمدوسی», never «انسجام»; stationary state «حالت مانا»;
    «دامنه احتمال»; in the text «ماتریس چگالی»; a sign needs «جهت», not «راستا».

## At the end

`python tools/accept.py 09`, view every page, a log at the end of this file: item, done / not done, why.

## Log of round two (writer of chapter 9, 2026-12-24)

| Item | State | Note |
|---|---|---|
| 1 | done | Mixtures spin by spin, condition of independence, scatter 14 of 1000, last sentence on the two jars; f, figure 9.7. |
| 2 | done | Condition beside the Hamiltonian, 3 T scanner, 50 mT counterexample. Own four-proton calculation: +0.70 at 50 mT, -0.95 at 0.55 T, -0.99 at 1.5 T, -0.998 at 3 T; shifts and 360 Hz from Edden. M2 and U3 pasted. |
| 3 | done | `zaric2021sodium` (first half read), `ridley2018sodium` added for "one rate in free water, faster outer part in tissue" (passages read). 3:4:3 without proof, 5/4 explained. |
| 4 | done | Line 3, sentence after the opening table, repeated in the caption of the answer table (not as a separate paragraph). |
| 5 | done | U1, U2, U4 (`singh2015decay`), U5 (`nist_h2_distance`), H1 without coil noise, H2 to H5. |
| 6 | done | In the words of L, two sets of molecules. |
| 7 | done | 9.7 named as a law and tested; trace rule on the two jars, its index proof moved to derivation 3; group +y in figure 9.3. |
| 8 | done | S1 as a deeper box; figures moved after the paragraph that names them; lessons f and h less dense. |
| 9 | done | Key ideas keep their condition. |
| 10 | done | Rows of L; print faults 1 to 6, 8, 9. Fault 7 left to the theme, as ruled. The pairs of matrices in figure 9.8 now show P/2, the number is in the caption. |
| 11 | done | No old word for coherence is left; stationary state and direction or line as ruled. |

Beyond the rulings: ledger ids 200 to 202 became A-180 to A-182 (the old ones collided with chapter 10); the printed listing is
shorter (density, vector); one row (schematic quadrupole shift) left the data table and its meaning went to the caption of figure 9.11.
Open: `accept.py` reports one ledger error, because `ch09-review-expert.md:91` still names the old id 200; that file is not mine.
