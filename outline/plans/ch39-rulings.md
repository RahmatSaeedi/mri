# Chapter 39: rulings of the coordinator (2026-12-24)

Sources: `ch39-review-student.md` (S), `ch39-review-expert.md` (E), `ch39-review-language.md` (L). Everything not named below is accepted as the reviewers wrote it. Where two correct the same sentence, the physics is E's and the wording L's.

## The five biggest items

1. **Where the circuit rests (E-W1, S-W1): 1887.** Two reviewers found it independently, one in the netlist. 511 wrong combinations, 503 inside the pulse; row 768 stays. Change `firmware.py`, `expected/`, text, figure and every number that follows.
2. **What makes the 9 hours (E-M1, E-M3, E-M4, S-U5, S-M3, L-M2, L-M3).** The path from the start register to the memory address has 0.1 ns only because three wires are about 2.2 ns long; say it in lesson g and i as an assumption of the story, with the sentence that at 0.5 ns per wire the fault would never have been seen, though the design was equally wrong. Separate this fault from a raw wire that goes to several places (one start in 16). «حدود ۹ ساعت» always with its assumed margin; one row or sentence with E's other margins. No published constant exists for this generation of chip: said under the table. The path with 0.69 ns is the critical path of the sequencer estimate, not of Hadi's circuit.
3. **The circuit itself (E-W2, E-W4, E-M6, L-M24).** Address with one bit more; a full table without an end row ends safely; tenth test; initial values SAFE and `run` 0; the text says what holds before the firmware is loaded. The printed circuit does not stream beyond 8192 rows. Run everything again after the change.
4. **Phase (E-W3).** The place of the edge inside the tick has no effect if transmitter and receiver start from the same event. Only separately noticed starts jump, by one tick: 6.1 and 100 degrees. Tables, captions, key idea, self-test and exercise 6 follow; check the 0.05 rad and 50 degrees yourself.
5. **Say what was simulated and what was set by hand (S-M2, L-M6, L-M7).** Early in the chapter: Hadi's story is invented, 9 hours comes from a model. Address 768 was put in by hand.

## Decisions

- **Yosys:** E's result may enter the text, after YOU have run it on the changed files with `_render/venv-ch39` (yowasp-yosys 0.72): reading, latch check, the comparison of the gate netlist with the rules, the proof. Name exactly what was proven and what was not (timing, placement, board, hesitation). Put the script into the companion as an optional check that is skipped without the package. The sentence that no tool was ever run on the files disappears.
- **Terms (L-M1, M10, M11, M20 to M22):** «لبه ساعت» / «گام ساعت», «ردیف» / «خط» / «سطر», «شمارنده انتظار», «شبه‌پایدار». The first picture (a register that has not settled) may stand once, before the definition. Glossary done; «حوزه ساعت», «زمان نگه‌داشت».
- **Hidden or found (S-M1, L-M8):** one sentence under table 39.4 with both reasons: comparison «رسیده یا گذشته» and first wait 0.
- **Code (S-U2, S table):** the block of 20 lines is read in Persian like the four wires; a small table of signs before it. This is where the student would have stopped: the most useful repair for a beginner.
- **Counting of the start (S-U3, S-W2, L-W1):** one convention in equation, table and exercise; 40790 and 1,132,478.
- **Cure (E-M5):** two conditions, minimum length and one tick of uncertainty. **Report (E-M2):** the second list of the tool, with its source. **Loss of the computer (E-U1):** accepted.
- **6.9 ns, halves, ramp (S-U4, U6, U7):** the sums are printed.
- **E-S1, S2, S3, S5:** one or two sentences each; S2 is needed by chapter 40 and 41. **E-S4:** accepted.
- **Handover:** E's list completely, without renaming a key that is read. Chapter 41 (in review) uses 8192 rows and `late`, `empty`.
- **Title:** stays.

## Refused

- No sentence that the circuit is proven "safe" or "correct": it is proven that one named property holds for every table.

## Frame

At most 38 pages with references. Order: circuit and tests, handover, figures, then text. At most 8 processes, programs about a minute. If your calculation contradicts a ruling or a reviewer, tell me with the numbers. End with `accept.py 39`, view every page, write the log below.

## Log of round two (writer, 2026-12-24)

- **Circuit:** `sequencer.v` with 14-bit address, guarded writing, initial values SAFE and `run` 0. `minisim.py` reads initial values. Tenth test (full memory, no end row) and a seventh deliberate fault (13-bit address), because a test that finds no fault shows nothing. Rest address 1887, 511 and 503.
- **Yosys 0.72, own run on the changed files (`check_yosys.py`, output `expected/k_yosys.txt`):** 10 modules, no warning, latch or loop; 30 memory blocks, 173 registers, 180 logic tables, 24 carry cells; 243 runs from 3 starting states (as written, 2 random) and one full memory: no difference to `model.py`. Proven for every table: gain only while `run`; output SAFE while `run` is 0 (after one tick of stop from any state, and from the initial values without a stop); after a stop SAFE; `gate` start one tick long. A deliberately broken circuit is not proven. The test is skipped without the tool. Not checked: timing, placement, vendor tool, board, metastability.
- **Counting:** the start pulse is tick 0 everywhere; table 39.2, `--waits` and exercise 9 (5, 6, 10, 12) follow equation 39.1.
- **Phase, recalculated with 4000 irregular starts:** one common start 0; start noticed apart in half of the rows 3.1 degrees = 0.053 rad and 49.9 degrees; one side restarted alone: all angles.
- **Handover:** old keys keep their names; 13 new ones (see `expected/handover.json`).
- **References:** `amd_checktiming`, `yosys2026`. Ledger A-791, A-793 changed, A-795 new.
- **Differences from the reviews:** margin 5.14 ns gives 10^43.6 years, not 10^43 (not printed). Self-test 2 of lesson i now has 1 ns (1 in 8), because 1 in 16 is in the text. UG901 says nothing about placing the two registers together, so the text gives it as a wish to the tool, without the source. Derivation 3 and the listing of `model.py` left out to stay within 38 pages.
- **`accept.py 39`:** all parts of chapter 39 exit 0, 38 pages, 0 overflows, all pages viewed. Whole-book handover check: 0 errors.
