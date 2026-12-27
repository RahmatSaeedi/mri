# Chapter 54: rulings of the coordinator (2026-12-24)

Sources: `ch54-review-student.md` (S), `ch54-review-expert.md` (E), `ch54-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it. Physics and sources after E, wording after L. Numbers in proposed sentences are recalculated by your program before they are printed.

## The five biggest items

1. **Helium: nobody waits, and the gas goes to a protected place (E-W1, E-M6, L-W1, M8 to M12).** The table row that reads "leave after the pressure has fallen" goes. The lesson says at its first number: everybody leaves at once, as chapter 24 says. Where the outlet leads, emergency exhaust, sign, door held open during evacuation. An opening for gas also needs its shield; the resistance of narrow pipes to the flow is part of its design by the maker and a specialist: no instruction. Open the ACR edition of March 2026 for the two sentences, or cite the 2024 edition that E opened and add it as a reference.
2. **How far the puzzle carries (E-M1, E-M2, S-M1).** The bore is a pipe below cutoff too. Say it as E wrote: the verdict holds for the wire of the story with 16 + 40 = 56 < 85, not for all lengths. The line of the opening: choose a weaker sender or say that walls of the building weaken it, so that a THIN line is right; then recalculate everything from it, or keep the sender and print E's paragraph. Your choice, with the reason in the log. S's bridge 69 - 10 = 59 stays in any case.
3. **Water (E-W2, L-W11, L-W7).** Salt water spoils most, not all; a narrow metal pipe filled with water keeps nearly everything. Text, box, exercise 5 and answer lesson agree. This is how water does enter a room.
4. **One table "what may pass, and how" (S, special question 4).** One row each for air, gas hose, fibre, large air opening, water, shielded cable, other conductors, gradient cables, mains, window, door, pressure outlet and exhaust, **helium vent pipe** (find an opened source for its treatment at the wall, or say that the maker supplies it), new crossings. It replaces the scattered sentences and ends the answer lesson.
5. **Decibels (S-U1, L-W4, M1, M2, M4).** S's paragraph before step one; every number says of what and against what; 14 dB is one fifth of the field, not "no effect". The opening question without "times smaller".

## Decisions

- **Title:** «اتاق محافظ در برابر موج رادیویی، و محل نصب دستگاه» (`chapters.yml` done; change the main file). **Words:** L-table; «اتاق محافظ», «موج تک‌بسامد», «مد», «بازتاب», «آرتیفکت زیپی». **«راکتانس»** (not «واکنش القایی»), as in 33 and 52, with one clause of meaning.
- **Hand near the coil (L-W3), body and shell (L-W2, M14):** accepted; a tube of salt water shows it, with E's estimate checked by you.
- **Arc shields (E-M3), 51 rooms (E-W3), P.372 edition (E-M4), E-M5, single earth point (E-U1), distance to the wall and radius (E-U2, S-U5, S-U6), formulas (E-U3; Luukkonen as reference), E-U4, H1 to H4:** accepted. The protective conductor is never omitted: chapter 64 (being written) treats it.
- **Lesson on the magnetic part (54.10):** S would miss it least and calls it a second chapter. Cut it to what a site plan must ask (one table with links to 20, 22, 24, 28) and open lesson 54.11 with its link to the shell. The reference receiver shrinks to one paragraph with a link.
- **S-M2 (vibration), S-U2 to U9, N1, N2; L all:** accepted.
- **References:** `skeie2016noise` is corrected.

## Refused

- Nothing.

## Frame

At most 38 pages (37 now). Order: program and handover, figures, text. At most 8 processes. Only your chapter, its companion, its diagrams (`python tools/build_diagrams.py 'ch54-*'`), its ledger; no glossary, no shared files, no other chapters, no git, no agents, no private data in requests. Read the last sections of `outline/writer-brief.md` again. If a calculation contradicts a ruling, follow the calculation and tell me both numbers. At the end `python tools/accept.py 54` in the background, look at every page, write a log below this line, final message under 250 words.

## Log of round two (writer, 2026-12-24)

- **Sender: kept** (10 W, 5 km, free sight). Reason: the opening says "a bright line", not a thin one; `clinical_required_attenuation` stays 84.6 dB; and the line is visible in both limits: 59 dB over one pixel without the bore, 19 dB (9 times the noise) if the empty bore takes away 39 dB. E's paragraph is printed in this form.
- **Helium:** ACR manual, 2024 edition updated March 2026, opened (page 135) and cited; both sentences are in it. The warning "everybody leaves at once" stands before the first number. Row "leave after the pressure has fallen" is gone.
- **Vent pipe at the wall:** source UFGS-13 49 21 (November 2020), opened: no continuous conductor through the shell, piece in the wall strong enough for the quench, joined to the shell. The text says: only with the design of the maker of the magnet.
- **Water, single table (`tbl-ch54-pass`), decibels, title, words, single earth point, arcs, 51 rooms, P.372, vibration, reference receiver, lesson 54.10:** done as ruled. Lesson 54.10 is one figure and one table.
- **Tube of salt water:** the review of E contains no estimate of it; mine (three capacitances) gives total noise about 3 times in a city, printed as order of magnitude.

Numbers that differ from the reviews (the calculation is followed):

| Quantity | Review | Program |
|---|---|---|
| place of 127.65 MHz, columns from the centre | -105.0, 73 columns with wings | -105.5 (Larmor frequency 127.7324 MHz), all 256; at -105.0: 29. Printed: "tens of columns or all" |
| amplitude of the line over the noise | 890 or 900 | 843 (58.5 dB). Printed: "more than 800" |
| wire and empty bore | 56 dB (16 + 40) | 55 dB (16 + 39) |
| hose of tap water, 12 mm | 57 dB | 58 dB (exact field equations agree within 2.5 dB) |
| wire of radius 0.25 to 0.5 mm | 20 to 18 dB | 20 to 19 dB, only in the program |

Not done, or done otherwise:

- E-H2 (makers still refer to the edition of 2006) and the 1000 ohm of GE: the site of GE refuses automated access, so I have no address to cite. The 1000 ohm and the single point are cited from UFGS; the sentence H2 is left out.
- To stay within 38 pages: the mass of 5500 to 8000 kg, the two studies on subtraction (`srinivas2022editer`, `liu2021ulf`), the tables of subtraction and of the stray lines, and the loads under the feet are no longer printed.
- UFGS 13 49 21: a newer general section on shielding of May 2026 is reported by a search result; whether it replaces this one was not checked.
- The three references `srinivas2022editer`, `liu2021ulf`, `foo2018compact3t` are no longer cited in this chapter; the entries stay in the shared file.
- Slot figure: the current on the inner face is 2.46 cm on each side in the program; the text had 2.48 and is corrected.

Still open: the text of IEEE 299 was not read (official pages only); the current edition 18 of P.372 was not opened (edition 9 is used); both are printed in lesson 54.17. No room, wire or filter was measured.

Checks: `accept.py 54` exit 0 in every step, 17 tests, 0 errors, 0 overflow, 38 pages (references included). The last full run follows the last change.
