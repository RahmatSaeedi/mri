# Chapter 66: rulings of the coordinator (2026-12-24)

Sources: `ch66-review-student.md` (S), `ch66-review-expert.md` (E), `ch66-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it: acts, guides, forces and sources after E, wording after L. The network (157, 52, 62 s) was rebuilt twice independently and stays. A safety sentence is printed only in a form that E's reading of the two guides supports. A number in a proposed sentence comes from your own program first.

## The biggest items

1. **Quench with a patient in the bore (S-M1, E-W2, L-M2, M12).** All three found it. The box after E's text, beginning with L's sentence that all leave the room and the space around it; nobody goes BACK; a patient still inside is brought out only if that is safe (MHRA); who, on which sign and how far is decided in the procedure of the centre before the first patient. Lesson f says openly that the two guides differ and that neither tells how the rescuer knows. The same in the table, the studio and the answers. This chapter invents no rule of its own here.
2. **The guard (S-M2, E-W1, L-W4).** Never beside the open door. Place outside the evacuated space; door open until the last person is out, then closed (ACR). All five places.
3. **Resuscitation (E-M1, M2; L-W1, M14; S-M3).** Both signs. Say who compresses and when, that moving out interrupts it, and that "out sooner" alone is not the goal. In the studio nobody leaves the patient without compressions; solve the 5 seconds of the lock.
4. **The button (E-W5, L-W2, W7).** "Danger to a life because of the field"; only ACR says that cardiac arrest is normally no reason; the release is not shortened AFTER the button is pressed.
5. **Fire (E-W4, L-M11).** E's text; all doors closed behind the last person; one order in table and studio. I have adapted `_63-i`.
6. **The screw lesson (E-W3).** 614 N is a repulsion: I checked the output of Ch 26 (`g_forces.txt`: + = repulsion). Rewrite the lesson and its figure after E: a nut on each side of the ring, because the force changes from repulsion to attraction on the way (up to 87 N). L-M10 with it: the first test is done without magnets. I have corrected 26, 65 and the story file.
7. **Locks (E-M9, L-W3).** Before a door is locked somebody has seen that the room is empty; it opens from inside.
8. **The studio (E-W6, S-M4, M5, L-W9).** The defibrillator is the worst single failure: 100 s. The choice is then defended with its inspection, or another option is chosen; say which goal is missed. One slow run does not reject a plan.

## Decisions

- **Title:** «آمادگی برای موقعیت اضطراری: نخستین کار، شبکه کارها و تمرین اضطراری» (`chapters.yml` done; change the main file).
- **36 per cent (E-M4, S-W1):** print that it goes from 3 to 99 per cent with other spreads, in three rows of E's table from your own program; what survives is that the old sheet takes more than two and a half times as long. S-W1 (gain of the nearer trolley) is recalculated with random times.
- **Published times (E-M5, S-M6, L-M6):** best cases; add Czekajlo 2017 as the other end.
- **Accident of 2023 (E-M6):** stays, with the MAUDE record; the sentence on the silent alarm after E. Nothing from the trade podcast. Technical search by record number only; no private data in requests.
- **E-V1 (wheelchair 2010):** yes, short, factual. **V2** (2025): only if one sentence is needed; no duration, nothing about the button. V3, V4: yes. V5: one sentence.
- **E-M3 (table that undocks):** in the scene, as E writes.
- **Words:** L's terms; «همکار» becomes «کارشناس دوم»; drill «تمرین اضطراری», one run «اجرا» (L-M3).
- **S (answer given away on p. 14):** the network figure may show the chain; the sentence that names the cause waits for the answer.
- **Glossary:** done (critical path and slack widened).

## Refused

- Nothing.

## Frame

At most 41 pages (37 now). Order: program and handover, figures, text. The computer is shared and at full load: at most 4 processes, `MRI_JOBS=4`. Only your chapter, its companion, its diagrams (`python tools/build_diagrams.py 'ch66-*'`), its ledger; new sources with `tools/add_ref.py`; no glossary, no other chapters, no git, no agents, no private data in requests. Read the last sections of `outline/writer-brief.md` again. If a calculation or a guide contradicts a ruling, follow it and tell me. Run `tools/accept.py 66` in the background, view every page, write a log at the end of this file. Final message under 250 words: what changed, contradictions, handover values that changed, what you did not check.

## Log of round two (writer, 2026-12-24)

- **Done:** all eight big items and all decisions, in program, handover, figures, text, plan and ledger (A-1601 and A-1603 rewritten, A-1605 new). 41 pages, 18 tests, no overflow, no lost glyph; one lint warning (the `MR Conditional` span, as in round one).
- **Program:** six spreads of the random factors, nearer trolley (median 58 s, 63 % up to 60 s), eight single failures of the studio, force on the ring at 154 mm (read again by a test from `ch26/expected/g_forces.txt`), nut torque 0.087 and 0.61 N m.
- **Follows the program, not the ruling:** the 5 seconds of the lock are solved in the night network: the first person stays with the patient, the second locks and then fetches the defibrillator. All night connection times grow by 5 s (122, 100, 78, 78). The dead defibrillator therefore costs 105 s, not 100; the missing trolley 72 and 95, so both goals are missed. With all failures compared, trolley + defibrillator still has the mildest worst case.
- **Old sheet, third spread:** median 221 s; the ratio of the medians is 2.7 to 3.0 in all six rows.
- **Answer kept back:** lesson c asks why task 7 follows task 6; the sample card is the FIRST card of the second operator.
- **Sources opened and added:** `czekajlo2017insitu` (full text), `rcuk2025bls` (page), `maude2023bed`, `maude2010wheelchair` (whole records by key). V2 (2025) was not needed.
- **Handover:** `bench_screw_torque` removed; new `bench_nut_torque` 0.09 and `bench_nut_torque_repulsion` 0.6 N m. All others unchanged.
- **Open for the coordinator:** short author name for `acr2026mrsafety` (breaks inside Persian lines; shared entry). `check_handover` fails for ch 47 (`fruit_share_measured`), not this chapter.
- **Not checked:** the tension strength of non-magnetic rods and nuts; AHA and ERC 2025 texts on special circumstances; Iranian rules; the web edition.
