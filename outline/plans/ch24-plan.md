# Chapter 24 plan: quench physics and protection

Opening question: where does the field energy go after a quench, in how many seconds, how hot is the hottest point, and does the closed magnet survive without an outside resistor? Answered in lesson j.

| Lesson | Question | Wrong guess | Figure |
|---|---|---|---|
| a energy | what mass takes the energy? | all in the first centimetres | ch24-energy |
| b front | why does the zone grow, how fast? | purer copper is faster | ch24-front |
| c hotspot | how hot is the start point? | length matters | ch24-miits |
| d dump | is 1 ohm outside enough? | slow is safe | - |
| e coils | closed magnet, no protection | worst where the field is highest | ch24-spread |
| f voltage | terminals show zero | no voltage inside | ch24-voltage |
| g protection | how does a quench reach all coils? | quenching healthy coils is bad | ch24-circuit |
| g2 resistance | 1, 100 or 300 ohm? | the lowest voltage is best | ch24-split |
| g3 faults | switch, dead circuit | diodes solve it | - |
| h detection | when is the bridge needed? | lower threshold is better | ch24-bridge |
| i helium | litres, pressure, room | only the magnet is at risk | ch24-helium |
| j button | when to press; answer | - | - |

## Inventory of the first draft

| Old item | Home |
|---|---|
| current sharing, Stekly, Maddock equal area, MQE | ch 21 (not repeated) |
| MPZ estimate and exact; velocity; transverse ratio; ellipsoid | b, derivations |
| MIITs, U(T), RRR, limits | c, data |
| time budget, dump resistor, V = 2E/(I tau) | d, examples |
| energy sharing dump/coil; subdivision | d, e, g |
| bridge, threshold, validation, co-wound sensor | h |
| heaters, diodes | g |
| 1.5 T design | replaced by the 3 T magnet of the book |
| hazards table | f, g, i, j |
| simulator | e, tools (new program) |
| helium-free, HTS, no-insulation coils | h, scope |

## Corrected

| Old statement | Wrong because | New | Source |
|---|---|---|---|
| MRI magnets use detection, active heaters and dump as the norm | closed magnets have no leads; passive heaters across coil pairs are documented | passive protection | US 6147844; Zhang 2011 |
| 4 MJ, 50 H magnet | not the magnet of the book | 11.06 MJ, 88.4 H | ch 22 |
| resistance from the length and the hot-spot temperature | cells have different temperatures; volume unused | cell model, energy balance within 1.1 % | companion/ch24 |
| subdivision without mutual inductance | the neighbour's current rises to 600 A | 8 x 8 matrix | companion/ch24 |
| all quench energy boils helium | 1500 L take only 35 % | upper limit 0.35 | ch 10 |
| table of typical velocities without source | - | Guo 2009, ten Kate 2013 | opened |
| "quench eliminates suffocation" | gas in the room is the hazard | lesson i | MHRA 2026 |
