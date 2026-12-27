# Chapter 61: plan

## The chapter in four lines
- Opening puzzle: a record sheet of the bench machine with eight demands, each linked to an accepted test (all lines green), and a log of three changes. Which demand has no evidence for the machine of day 72, and which line or daily reading would show it if that demand were not met?
- The fact that decides it: evidence belongs to the machine and the version on which it was gained. Each line is asked: through which parts did this reading go, and has one of them changed since?
- The answer on the last page: the length. Read from an image on day 12, reconstruction replaced on day 70, only tests of brightness and noise repeated; daily readings still use version 3. No line would show it. The new test gives 155.1 instead of 159.1 mm (demand 160 +- 4): the calibration factor of the bore gradient stayed behind in the settings of version 3.
- What later chapters need: handover `ch61` (lengths, accepted error, counts for 95/95, studio); ch75 takes the tracing of demands.

## Items of the book plan
| Item | Lesson |
|---|---|
| Trace tests to requirements; document V&V evidence | a, b, c, d, f, g, h, e, j |
| Prepare records for regulatory submission | h (record), i (evidence by calculation), k (documents, end of 2026); the submission itself belongs to 75 |

## Lessons
| Lesson | The one question | The one idea | Natural wrong guess | Picture |
|---|---|---|---|---|
| a need | The demand is met; is the user served? | verification asks for the written demand, validation for the need | verified is validated | two loops |
| b demand | Can two people test this sentence and agree? | quantity, limit, condition, way of reading | "good geometry" is a demand | table: one machine, two conditions |
| c table | What is missing in a list? | read in both directions | a list of passed tests is enough | small table with a gap on each side |
| d strength | What does 100 % coverage say? | repeats remove chance, not blindness | more tests, more certainty | miss against repeats |
| f count | How many for 95/95? | the count comes from the claim, before the data | 97 of 100 shows 95 % | chance of acceptance; HARDEST: compute 0.95^59 by hand first |
| i calculation | When may a calculation be evidence? | a calculation moves the question to its assumptions; they become demands | simulation proves / simulation is worthless | table |
| g agreement | Do two methods agree? | look at differences, limit first | r = 0.99 | two panels |
| h deviation | What if something happens during a test? | the rule of repetition does not depend on whether the result is welcome; the first record stays | repeat the bad one only | table; toy check numbers |
| e change | Which tests after a change? | follow the change to every reading that passes through it | repeat what the change was meant for / repeat all | chain of the cable |
| j answer | | | brightness only; repeat all | two profiles from the same data |
| k supplementary | documents at the end of 2026 | | | table |
| s studio | does an orange lose 5 % of its volume in ten weeks? | decision with a budget of hours | tighten the gradient limit | tables |

e stands directly before j and does not name reconstruction. Contradiction to the task: none; order changed (simulation before agreement) so that record and change stand together.

Rivals in j: the warm amplifier (58), the field, the new reconstruction. Same raw data in both versions separates them.

## Knowledge inventory
| Old item | New home |
|---|---|
| Definitions of verification and validation, V model | a (drawing of the V dropped: two loops say it) |
| Writing demands, "shall", testability | b |
| Traceability matrix, forwards and backwards, orphans | c |
| Coverage 100 % as goal | d, corrected |
| Test protocol, deviation, retest | h; rule before data belongs to 59 |
| Uncertainty budget, guard band, TUR | 57; dropped here |
| Sample size, confidence/reliability | f |
| Bland-Altman | g (taught nowhere else) |
| Software verification, IEC 62304 classes | k; 47 and 75 own it |
| Hash chain, Git, Part 11, Annex 11 | h, k |
| Simulation as evidence, V&V 40 | i, k |
| 510(k) records, IR-FDA, risk file | 75, 62; one line in k |
| Process validation, IQ/OQ/PQ | 56 |

## Corrected statements
| Old | Corrected | Basis |
|---|---|---|
| Design control = 21 CFR 820.30 | since 2 February 2026 21 CFR 820.10(c) makes clause 7.3 of ISO 13485 binding for class II, III and some class I | ecfr2026part820 |
| cost of a late fault grows tenfold per step | dropped, no source | - |
| coverage 100 % shows completeness | shows that a link is written, not that the test can see the fault | calculation d |
| TUR of at least 4 as a rule | 57 | jcgm106_2012 |
| "hash chain/Git makes the record tamper-proof" | shows a change only if the last number is kept elsewhere; does not show a false entry | h |
| Annex 11 = European Part 11 | Annex 11 is a guideline for medicinal products; signatures: Regulation 910/2014 | eu2026eudralex4, eu2014eidas |
| recognised standard = validated method | dropped | - |
| CSA guidance as draft | final September 2025, reissued 3 February 2026; not for device software | fda2026csa |

## Studio of volume 8
Decision: how to spend 6 hours before the first week and 15 minutes a week so that a decline of 5 % is seen. Data from 57, 58, 60 by name; assumed: edge scatter 0.6 %, hours. Check that can disagree: volume by displaced water. Open end: orange and bottle lie at different places in a field that is not even.
