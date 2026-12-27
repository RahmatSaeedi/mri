# Chapter 71: plan

Proposed title: «تعمیر، آزمون دوباره و دفتر تعمیر» (the old title is a formula of arrows and contains «علامت» and «درمان», both refused by the language reviews).

## The chapter in four lines
- Opening: a partner laboratory with a second bench machine has read our old line «نوفه زیاد. پیش‌تقویت‌کننده تعویض شد. درست شد.», waited 144 h for the part, exchanged it, took one good picture; three weeks later the fault is back. **Which few lines in the log would have saved hours, and how many?**
- Answer: four lines (words and share of the symptom; cause with its evidence; what was tested, with numbers; state with a link to the later row). The second machine would have been out of work 3.1 h instead of 153.2 h; an EMPTY log would have cost 8.1 h (round two). In this story the bad line was worse than no line; not a law.
- This contradicts the coordinator's first example (which tests to repeat): that question becomes lessons a to c and a part of the answer, because a table of tests has no riddle and 70 ends with the question of the log.
- For later chapters: `log_hours_second_machine`, `hidden_after_good_tests`, `retest_minutes`, `entry_fields` (appendix F), `entry_worth_from`.

## Proposed fact for the story
A partner laboratory (no name) owns a second bench machine built from the same drawings. Invented for this chapter.

## Items of the book plan
| Item | Lesson |
|---|---|
| Structured entries symptom, cause, repair; corrective-action workflow | h, i, j, k; workflow in a, f, j (corrective action itself: 56) |
| Part replacement and re-verification | a to g |

## Lessons
| Lesson | The one question | The one idea | Natural wrong guess | Picture |
|---|---|---|---|---|
| a-finished | When is a repair finished? | three questions: symptom, cause, everything touched | picture good = repaired | |
| b-touched | Which tests? | touched, what can it have changed, which test shows it | test all, or only the image | matrix |
| c-allgood | All tests good: how sure? | what the tests did not look at remains; every more test can also cry wolf | all good = sound | missed |
| d-healthy | Is a large improvement enough? | compare with the baseline, not with the bad day | 48 to 92 is repaired | healthy |
| e-rare | Fault in some pictures | the share is itself uncertain; write counts | 14 pictures always | good |
| f-temporary | The part comes in two weeks | end date, limit of use, a name | works = repaired | |
| g-part | The new part differs | calibration of the part, of the place; new baseline | new part = good part | |
| h-entry | What must an entry contain? | a stranger must find it, judge it, repeat it | more fields = better | entry |
| i-finding | Found: how far to trust it? | a log can confirm itself; an entry orders the tests, it does not replace them | most frequent = cause | counts |
| j-answer | the opening question | | | hours |
| k-samples (suppl.) | Three complete entries | module of 69, plug of 70, a temporary solution | | |
| l-outside (suppl.) | Hospital: papers, right to documents, language models | | | |

## Inventory of the old chapter
| Item | New home |
|---|---|
| Anatomy of an entry, table of fields, YAML example, JSON schema, relational model, pipeline | h (eight lines), k; formats and code dropped: a shared table is enough for the idea |
| Bayes, naive Bayes, log-odds | 70 f |
| Traps in writing entries | a, h, i |
| Eight-stage corrective action, repair against workaround against CAPA | f, j, pointer to 56 |
| Poisson test of repetition, overdispersion, Bonferroni | example 2 |
| Replaceable units, three service levels, MTTR, availability | 67 |
| Projectile force, electrostatic discharge, stored energy, cryogen | 63, 64, 65; warning box |
| Serial numbers, traceability | 56; g, h |
| Torque and preload | 50, 53 |
| Exchange checklist, reference photo | b (record before touching) |
| Re-verification, three layers, control limits | a to d; 60 |
| Two-sample z before and after, error kinds, sample size | d, example 1, derivation |
| Correlation trap | d (each reading with the bottle placed anew), 60 |
| Maturity of an entry, Wilson interval, conflicting entries | i |
| First-time-fix rate, repeat rate, coverage | exercise 7 |
| Money model | dropped: numbers without source |
| Sample entries: cryo, gradient, RF, console | k (three of the bench machine); clinical ones dropped: they told how to work on energised or cold parts |
| State of the field: remote service, language models, augmented reality, open knowledge base | l (only opened sources) |
| 18 exercises | 8 new ones |

## Corrected statements
| Old statement | What is wrong | New |
|---|---|---|
| before and after differ by z = 9, so the repair is accepted | shows change, not health | d: baseline |
| approved entry = truth | an entry is one case | i |
| workaround: keep the system warm, limit protocols | no end date, no person | f |
| overdispersion makes the Poisson test conservative | the opposite: more alarms than stated | example 2 |
| constant phase from clock drift as cause of an N/2 ghost | unsupported (70 corrected table) | dropped |
| prior of 12 cases in 1000 fleet hours; dollars of a stopped day | invented without saying so | dropped |
| ISO 13485 and IEC clause claims, uncited repositories | not opened | only opened sources |
| بازتأیید, علامت, درمان | language reviews 67, 70 | آزمون دوباره، نشانه خرابی، تعمیر |

## Programs and second route
`companion/ch71/retest.py`: shortest set of tests by trying all sets; chance of a hidden fault; intervals; hours. Second routes: sums by hand, 400,000 simulated repairs, binomial sums for the intervals, simulated search for a wrong lead.

## Sources opened 2026-12-24
Sexton 2019 (paper), Rossi 2026 (preprint, ships), FDA guidance 2024, Copyright Office summary 2026, Directive 2024/1799 with Annex II, Regulation 2017/745 article 23 and Annex I 23.4(k), Steers 2022 (abstract). Not opened: Federal Register text of the exemption (site refused); searched without result: a published list "after this repair these tests" for MRI.
