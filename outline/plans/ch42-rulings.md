# Chapter 42: rulings of the coordinator (2026-12-24)

Sources: `ch42-review-student.md` (S), `ch42-review-expert.md` (E), `ch42-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it. Physics and state of the programs after E, wording after L. The puzzle was reproduced with an independent program and stays. Numbers in proposed sentences are calculated by your program before they are printed.

## The six biggest items

1. **The test must do what the text says (E-W1, L-W3, M1, M13, E-S2, S3).** Extend `wish()` and `report()` to all three gradients, the receive window and the gain command; then test your test: swapped axes, reversed read gradient, late window, missing phase gradient must each be found, one pytest for each. What stays hidden because both programs share the parser and the list of machine numbers is said in lesson g, in the key idea, in the answer and in the summary. «خواننده دوم» for one thing only. The parser refuses the four cases of E-S2.
2. **Why the gradient delay is excluded (E-M1, S-S6).** Not by "grows with distance" alone: a delay near 270 us copies the pattern, but damages the slice at the centre too, and that slice was healthy. This makes the clue "0 mm is healthy" necessary; a gain for the puzzle.
3. **The rule was already printed (E-M6, L-M3).** Maryam reads the paragraph of chapter 38 to Hadi; recalled, not discovered. "Each followed the other's convention" is corrected (L-W8).
4. **Phase, not angle (L-W1; E-M5, L-M4; S-S1).** «فاز پالس» against «زاویه چرخش». One sign convention: the turns carry the minus; one sentence on the sign of chapter 38 (chapter 38 has got its counterpart from me).
5. **The state of the programs (E-W2, W3, M2, M3, M4, M9).** As E wrote. "We ran one of them on a computer" only if you have repeated E's run yourself (own directory, outside the project, `python -I`); otherwise describe what its source does.
6. **Simulated, everywhere (L-W4, M11, M12; E-M8).** "Shown in the simulation", not "on the bench". The five good images of the single echo are calculated with all lines, or the sentence goes. Headings that forbid instead of describing.

## Decisions

- **Title:** «از پرونده توالی تا داده: مفسّر Pulseq و آزمون آن» (`chapters.yml` done; change the main file).
- **S-S7 (half a turn is healthy too):** into the main lesson, after table 42.8. **S-S9:** the thickness 7.5 mm at the first place where the two gradients differ. **S-S10:** prose for the ladder, what each stage finds that the one before cannot; «مرحله», not «پله» (L-M6).
- **25 us (E-W4):** E's answer. **E-M7, U1, U2, S1, S4:** accepted.
- **S-S5, S8, S11 to S18; L all others:** accepted. S-S19 (shorten lesson j): yes, the questions and the table; this gives you the room for the rest.
- **0.002 per cent, 20,946 (S-S2, S3):** or print the constant with the digits you use.
- **Glossary:** done (sequence interpreter, event delay, RF phase). `layton2017pulseq`: last author added by me.

## Refused

- Nothing.

## Frame

At most 38 pages (36 now). Order: program and handover, figures, text. The computer is shared and at full load: at most 4 processes. Only your chapter, its companion, its diagrams (`python tools/build_diagrams.py 'ch42-*'`), its ledger; no glossary, no shared files, no other chapters, no git, no agents, no private data in requests. Handover keys that chapter 55 (being written) reads keep their names. Read the last sections of `outline/writer-brief.md` again. If a calculation contradicts a ruling, follow the calculation and tell me both numbers. At the end `python tools/accept.py 42` in the background, look at every page, write a log below this line, final message under 250 words.

---

## Log of round two (writer, 2026-12-24)

**Item 1.** `report()` compares pulses, three gradients, gain, receive window and the time in which the file asks for nothing. Six wiring faults, one pytest case each, all found. One further test proves the blind spot: a fault of the shared parser gives no difference. Parser refuses unknown section, `RequiredExtensions`, revision above 2, event longer than its block. Shared parts named in g, key idea, answer, summary.
**Item 2, calculation against the ruling.** Second echo over healthy at 0, 5, 10, 15, 20 mm: gradient 270 us LATE 0.66 0.35 0.35 0.66 0.35 (as the expert; excluded by the centre slice); gradient 134 us EARLY 0.98 0.60 0.61 0.98 0.60 (half a turn at 15 mm: nearly the scene, centre healthy). So the images exclude a late gradient (Hadi's guess), not an early one; that is excluded by the record (lateness 0.0). Printed so in e and h, tested.
**Own error found.** The table of the 13 us delay was calculated in steps of 5 us, which made 15 us of it. With 1 us: second echo 0.99 0.99 0.98 0.96 0.94 (was 0.99 0.99 0.97 0.95 0.92); the row «33 us» of the matrix 0.98 (was 0.97).
**Items 3, 4, 6.** Done as ruled. The single-echo file now has all 64 lines of each slice; its images are calculated (brightness 1.000 of healthy).
**Item 5.** marga_pulseq 0.2.2 run by the writer on `train.seq` (own directory, `python -I`): stops with a ValueError in the old shape reader. The offset, 500 us and flat-part statements read in its source, not run. OCRA and FLOCRA dates from the GitHub record.
**20,946** printed with the constant 42.577; the program itself uses 42.57748 and gives 20945.
**Shortened for the frame:** two listings (rounding, receiver setting) left the text; the programs keep them. Lesson j: table and five questions.
**Not done:** no reference to `simRf.m` or `calcRfCenter.m` (offered under U1 as an extra); the text rests on the specification and `writeTSE.m`. Nexus read, not run.
