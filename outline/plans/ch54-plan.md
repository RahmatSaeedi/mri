# Chapter 54: plan

## The chapter in four lines
- Opening puzzle: the copper room of the hospital's 3 T scanner passed its test with 100 dB. Weeks later one steady line stands in the images. It stays with gradients and transmitter off, keeps its frequency when the reference is moved, comes and goes with a sender outside, and is there only while the lead of a thermometer goes through the pipe in the wall. **The copper is far thicker than needed. Why does one thin wire spoil the room, and how much of the 100 dB is left?**
- Facts that decide it: allowed field at the coil 0.20 uV/m (noise of ONE pixel, chapters 32, 34, 36), 3.5 mV/m outside, so 85 dB; copper of 1.6 um would do; field enters where the current of the wall must go round (length cubed) and along any conductor, because a pipe with a wire has no cutoff.
- Answer (g-answer): the wire carries 5.2 uA through the pipe; 16 dB are left at 1 m, field 2700 times too large. 1 nF on a 5 cm lead: 30 dB; 1 nF all around the wire: 60 dB; 1 nF, 1 uH, 1 nF: 117 dB; no conductor (fibre): the pipe keeps 192 dB.
- Robustness: 0.5 to 3 m of wire on both sides: 10 to 64 dB left, middle 25; never 85.

## Lessons
| Lesson | Question | Idea | Wrong guess | Picture |
|---|---|---|---|---|
| a-need | How much attenuation? | one steady wave against the noise of one pixel | "100 dB, everybody says so" | ladder of fields |
| b-sheet | How thick must the copper be? | reflection does most; not the static field, not the earth lead | thicker is better; the cage keeps the field of the magnet; earth makes the shield | loss against thickness |
| c-slot | Why does the length count and not the area? | the current goes round, partly on the inner face | same open area, same leak | current lines, slot and holes |
| d-door | How do door and window follow? | many short contacts; a missing strip is a long slot | | loss against length |
| e-pipe | How does air enter? | below cutoff 32 dB per diameter; with a wire no cutoff | a hole is a hole | field in the pipe, empty and with a wire |
| f-room | How is the room tested? | reference without wall; echoes spread the readings by 17 dB; the test sees only that day | one place is enough | two set-ups |
| g-answer | Answer | current through the wall; filter with a connection all around | a condenser is a condenser | four cases |
| h-bench (suppl.) | 50 mT without a room | tunnel + body = pipe + wire; second receiver | | bench |
| i-magnet (suppl.) | Where may the magnet stand? | lines, moving iron, load, plate (ch28) | | section of the building |
| j-people (suppl.) | What must the room do in an emergency? | pressure outlet, oxygen, pipe outside | "the door must open outward" | |

I contradict the brief in one point: it asked for "door that opens outward or a pressure outlet". MHRA 2026 (6.2.1, 6.2.3) wants the pressure outlet independent of the direction of the door; the text follows it.

## Knowledge inventory
| Item in the old chapter | New home |
|---|---|
| noise budget, induced voltage, peak/rms, narrow and broad band | a |
| definition of the attenuation in dB | a |
| Schelkunoff R + A + B, transmission-line derivation, skin depth | b; derivation 1; chapter 8 |
| near-field impedance | b (last subsection), exercise |
| slot, Babinet, n holes | c; derivation 2 |
| mesh, window, materials | d |
| waveguide below cutoff, honeycomb | e; derivation 3 |
| architecture, door contacts, panel, filters, single earth point | b, d, g |
| eddy currents of the gradients in the wall | b (closed ball) |
| acceptance, IEEE 299, antennas | f |
| two Python programs | tools (new program) |
| stray field, dipole, r^3 against r^5, plate, saturation | i; chapters 20, 22, 28 |
| zones, two-way disturbance, floor load, delivery | i |
| quench pipe, helium, oxygen, ventilation, hazard table, emergencies | j; chapters 24, 25, 64 |
| portable MRI, reference coils, correlation limit, learned removal | h; chapter 48 for learned methods |
| open-source machines | chapter 26, 40 |
| 33 exercises | 9 exercises, 3 examples |

## Corrected statements
| Old | What is wrong | New | Source |
|---|---|---|---|
| required attenuation from an invented 50 mV, 140 dB, then "100 dB" | no source, no criterion | 85 dB for 3.5 mV/m; table 65 to 106 dB | program; cfr87_131; ch34, ch36 |
| copper 5.96e7 S/m | chapter 8 uses 5.80e7 | 5.80e7 | ch08 |
| slot: 20 log(lambda/2l) | gives no distance, wrong power of l | polarizability, l^3, distance; Babinet with a wire model | program, two ways |
| n holes: square-root rule, 21 dB for a net | small holes act in step; a net is a sheet with a small reactance | 56 dB for 2 mm net, two layers 100 dB | program |
| 27.3 dB per width "with an engineering margin" | 27.3 belongs to the wide side of a rectangular pipe, 32.0 to the round one | 32.0 | derivation 3 |
| IEEE 299 as the valid standard | the 2006 edition is inactive-reserved since 30 March 2023, revision under way | status stated | ieee299_2006, ieee_p299_2025 |
| 0.5 mT as the line of the hazard zone | 0.9 mT in edition 4 (chapter 20) | both | ch20 |
| shielded magnet falls with r^3 | r^5 | chapter 22 | ch22 |
| the door must open outward | the pressure outlet must not depend on the door | | mhra2026mri |
| 0.2 kPa and oxygen monitor "near the ceiling" | chapter 24: no height is safe | | ch24 |
| 100 dB decides about images | 45 % of 40 rooms had a value below 80 dB, no line in any image | measured values | small2026cage |

## Terms (first chapter 54)
shielded room, attenuation of the room, cutoff frequency, feed-through filter, contact strip, penetration panel, magnetic polarizability of a hole, reference receiver.

## Carry notes
- @sec-ch64 electrical safety of the earth connection; @sec-ch65, @sec-ch66 acceptance and service; @sec-ch48 learned removal of interference.
