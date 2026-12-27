# Chapter 63: plan

## The chapter in four lines
- Opening puzzle, and the ONE quantity it asks about: a steel bottle beside the 3 T magnet (paper) is pulled with about half its weight when its middle is 2.5 m from the centre. How many times stronger is the pull one metre nearer, and if it slips at 2.0 m, how much time is left before it is at the mouth of the bore?
- The fact that decides it, and the lesson: the pull goes with magnetization times gradient, and both grow (lesson a); a long steel body is saturated early (lesson b). Nothing in the field of the hand warns before the last step (lesson j).
- The answer on the last page: 40 times (field only 17 times); 0.18 s from 2.0 m, shorter than the mean time to a mere key press after a light (0.21 s). So no barrier can stand behind the door; the object must stay outside, and that is what zones and screening are for (lesson i).
- What later chapters need: `bottle_pull_weights`, `bottle_fall_2m0`, `steel_pull_per_gradient`, `largest_axis_gradient`, `largest_spatial_gradient_r00/r20/r35`, `cardiac_formula`, `compliance_field_per_gradient`, `hard_stop_nerve_heart`, `dual_hearing_rule`, `bench_pull_1cm`.

## Items of the book plan

| Item | Lesson that covers it |
|---|---|
| Apply IEC 60601-1/-2-33; static/gradient/RF bioeffects, SAR/acoustic limits, PNS | d, e, f, g |
| Implants, MR-conditional labelling, pregnancy, contrast, projectile hazard, zones I to IV | a, b, c, h, i, k, l |

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms taught |
|---|---|---|---|---|---|
| a-pull | What does the pull depend on? | magnetization times gradient; no gradient, no pull | strongest where the field is strongest | ch63-axis | spatial field gradient |
| b-shape | Why is a bottle pulled earlier than a ball? | shape decides at which field steel is full; and it turns | weight decides | ch63-shape | |
| c-metals | Does "not magnetic" mean no force? | two different forces: weak material, and currents in a moving sheet | titanium means safe | table | |
| d-motion | What does a person feel who only moves? | speed times gradient, the same law as in lesson f | nothing is on, so nothing happens | table | |
| e-limits | What does a limit say? | each quantity has its own limit and mode; a limit is not a border between safe and unsafe | below it nothing can happen | table | |
| f-nerve | Is the hard stop near the limit of the heart? | nerve and heart have different time constants | stronger is always worse | ch63-strength | strength-duration curve, chronaxie |
| g-sound | Why do two protections not add? | the weakest path decides | 25 + 20 = 45 | ch63-sound | |
| h-implant | Why does a label carry so many conditions? | each condition belongs to one mechanism, all together | Conditional is a kind of safe; lower field is always better | ch63-map3 | MR Safe, Conditional, Unsafe |
| i-barriers | What does each barrier catch? | different barriers for different errors, all before the door | the detector sees everything | ch63-zones | zones, ferromagnetic detector |
| j-answer | How much time is left? | 0.18 s | I would feel it in time | ch63-fall | |
| k-groups (extra) | who is not covered by the usual numbers? | known and unknown apart | | table | macrocyclic, linear, NSF |
| l-bench (extra) | Is 50 mT harmless? | force near a surface depends on gradient, not on the name of the magnet | weak magnet is harmless | table | |

Ways in: observation, wrong expectation, claim to test, body feeling, table to read, question left by chapter 31, calculation that fails, label to read, one object on its way, return to the scene.

## Knowledge inventory

| Item in the old chapter | Kind | New home |
|---|---|---|
| Frame of 60601-1, -2-33, modes | limit | e, data |
| B0 effects, vertigo, limits by mode | data, limit | d, e |
| PNS formula, SRmin, dGmin, example | derivation, limit | f; ch 15, 29 |
| SAR, B1rms, temperature | limit | e; ch 37 |
| RF burns, loops | mechanism | e, h; ch 37 |
| Sound, protection | limit | g |
| Force and torque, 5 G | derivation | a, b, derivations 1 to 3; hazard line 0.9 mT ch 20 |
| Implants, labels, conditions | data | h |
| Pregnancy, contrast | data | k |
| Zones, access | data | i |
| Integrated table | limit | e |
| Progress 2023 to 2026 | data | data section |

## Corrected against the old text

| Old | Wrong because | New | Source |
|---|---|---|---|
| IEC 60601-2-33 edition 3 | replaced | edition 4.0, 2022, corrected version 2025 | preview |
| 5 G as the line | replaced | 0.9 mT | MHRA 2026, ACR 2026 |
| local SAR first level 10/10/20 | wrong mode | 20/20/40 | MHRA 2026 |
| local temperature 39/40 by mode | by body part | 38 head, 39 trunk, 40 limbs | MHRA 2026 |
| slew example with radius 0.20 m | radius of the cylinder, not of the field | coil field on the 20 cm cylinder: 0.36 m x gradient | ch 29 coils |
| force "B times gradient" for steel | steel is saturated | gradient only | derivation 1 |
| protection values add | leak path | better one + 5 dB | MHRA 2026 |

## Programs, and the second route that could disagree with them
`companion/ch63/safety.py`: bottle as rings of poles with a nonlinear curve; second route: force on the poles, and stepping in time for the fall. Coil field on the 20 cm cylinder from the wires of ch 29; second route: the electric field of ch 29. Cardiac formula: two printings (with and without a square root) tested with the ratios of the measurement in pigs.

## Symbols
$J_s$ saturation polarization, $G_s=|\nabla B|$ spatial gradient (never $G$, which is the imaging gradient), $a_w$ pull over weight, $N$ demagnetizing factor, $t_s$, $E_r$ as in 15 and 29.

## Not done, and why
No checklist, no form, no decision table for implants: the task forbids it. Quench and helium: 65; emergency: 66; electrical: 64. No eGFR classes of the ACR: only the text of one label opened.
