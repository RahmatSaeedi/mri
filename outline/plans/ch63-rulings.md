# Chapter 63: rulings of the coordinator (2026-12-24)

Sources: `ch63-review-student.md` (S), `ch63-review-expert.md` (E), `ch63-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it. Physics, limits and medicine after E, wording after L. The puzzle (40 times, 0.18 s) was recalculated independently and stays. Numbers in proposed sentences are calculated by your program before they are printed. In this chapter a wrong sentence can hurt somebody: when in doubt, the more careful sentence.

## The seven biggest items

1. **The button (E-M6, L-W2).** It does not stop an object in flight; when a person is pinned it may be the only way to free them. E's text with the settled name «دکمه خاموش کردن اضطراری میدان», in agreement with chapter 24 (lesson j), read again by you.
2. **Emergencies (E-M7).** The paragraph on cardiac arrest and firefighters, from the opened guides; procedures stay in 66.
3. **Why 40 and not 459 (S-W1, U1, U2; E-M1, M2).** Partly magnetised at 2.5 m, nearly saturated at 1.5 m: said in lesson a and in the summary with the right reason. Active shielding: 11 without it; it takes the warning away. The upright cylinder: calculate it, one sentence.
4. **The time (L-W6, S-U3, E-U3).** Say which point arrives. My preference: the front end, 0.17 s, everywhere, if the program confirms it; otherwise "the middle". Show the steps by which the reader can repeat it. "No barrier is faster than a human" is replaced by E's sentence; L-M6 and M7.
5. **Heart limit (E-W4, L-M4, M5; S-U4).** No square root: decided; I have corrected the facts file. Open Klein 2022 and cite both. The box becomes three sentences. The key idea carries its conditions (one axis; all three axes 0.46, 167 T/s, E-U2). S-W3 falls away or is printed right.
6. **Medicine (E-M3, M4, M5; S-M3; L-M12, W11).** Both pregnancy studies, with the comparison group and, if the opened source gives it, the base risk in absolute numbers; if not, say that a ratio without it says little. Groups of agents with the ACR manual of 2026 opened by you; allergic reactions as a row. No advice to a patient; no sentence from which a frightened reader would refuse a needed examination.
7. **Implants (L-W3, M1, M2, M14, M18; S-U5, U6; E-WISH 4, 5).** The question "is the condition met?" gets the answer "this cannot be decided from the value on the axis; the responsible professionals decide with the maker's text". No reassurance about a quench. The pacemaker's reasons in one place.

## Decisions

- **Title:** «ایمنی بیمار: نیروی آهنربا، گرما، صدا و ایمپلنت» (`chapters.yml` done; change the main file).
- **«کپسول»** everywhere, figures included. L-table binding; glossary done (projectile, implant, screening, noise exposure, MR zones; "projectile field" deleted).
- **Thread example (E-W1), torque (E-W2), chain (E-W3 = L-W4; option "delete the sentence" preferred), bench tool (E-M8, L-M3):** as E wrote.
- **S-W2 («جبران»), S-M1 (final check), L-W5, L-W7 to W13, L-M8 to M23:** accepted.
- **Noise (L-M10):** look in the guide whose advice 80 and 85 dB(A) is, and use the owner of chapter 30 if it is right; tell me if chapter 30 is wrong. Chapter 30 now says «گوش‌گیر و روگوشی». E-WISH 1, 2 accepted.
- **Constants (E):** iron, titanium, aluminium with E's sources through `add_ref.py`, each page opened by you. Delfino: 46(12):5562-5571 (`--replace`).
- **Claustrophobia, tattoos:** one or two sentences each, only from the opened guide.
- **ICNIRP 2 T for workers (L-M9, E-WISH 3):** with the time over which it is taken, from an opened source, or only the sentence that MHRA prints.
- **Burns (L-M23):** say that the two counts sort differently.

## Refused

- Nothing.

## Frame

At most 39 pages (36 now). Order: program and handover, figures, text. At most 8 processes. Only your chapter, its companion, its diagrams (`python tools/build_diagrams.py 'ch63-*'`), its ledger; no glossary, no shared files, no other chapters, no git, no agents, no private data in requests. Read the last sections of `outline/writer-brief.md` again. If a calculation contradicts a ruling, follow the calculation and tell me both numbers. At the end `python tools/accept.py 63` in the background, look at every page, write a log below this line, final message under 250 words.

---

## Log of round two (chapter writer, 2026-12-24)

**Done:** every ruling; nothing refused. 39 pages (45 with front matter), 0 overflows, 10 figures built, 12 tests pass. `accept.py 63`: tests, lint, terms, readability, figures, coverage, ledger, render exit 0. **Handover (all chapters) exit 1, not from this chapter:** `companion/ch47/test_ch47.py:100` reads 'fruit_share_measured', which ch47 does not publish.

**Numbers that differ from a ruling or review (calculation followed):**

- All three axes: r = 0.635 m, 168 T/s, 0.46 of the heart limit (ruling: 167 T/s; E: 0.634 m).
- Mean magnetisation grows ×1.4, 69 % to 98 % (S: ×1.5); field × slope is ×470 (S: 460/459).
- Without shielding coils: ×11.2 (ruling: 11), front end after 0.127 s.
- Front end: 0.167 s at 17.3 m/s; middle 0.181 s at 27.3 m/s. By hand in five steps: 0.158 s.
- Upright cylinder at 2.5 m: 0.07 weights (simple estimate).
- Titanium alloys in the opened abstract: 181 to 189 ppm (E: 194).

**Noise:** MHRA gives 80 and 85 dB(A) as its own advice and refers to ICNIRP 2004: chapter 30 is right. **ICNIRP 2 T:** MHRA prints no time for it; the text says so.

**To reach 39 pages:** the contrast table became paragraphs with bold beginnings; the code listing, the implant-heating review (Winter 2021) and two rows of the data table were taken out; figures were made smaller, with labels enlarged in three of them (some axis numbers print at about 6 pt).

**Not checked in the original:** the texts of IEC, ISO and ASTM; the study of 11 million pregnancies (only as quoted by the gadobutrol label). Ray, Weinreb, Woods, Ward and Delfino: abstracts only. The initial slope 1000 of steel is an assumption without a source.

**For the coordinator:** references added: smith2016implantmetals, aluminum2022table163, acr2026contrast; replaced: delfino2019, klein2022pig. `winter2021implants` is no longer cited in this chapter. The note of the shared entry mhra2026mri names fewer sections than are now used. behrendt1972iron carries NTRS address 19720014383; I opened 19720015089: compare the two.
