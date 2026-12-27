# Chapter 73: plan

Title: «بدن از دید مهندس MRI: از بافت تا تصویر» (old: آناتومی/فیزیولوژی و زمینه بالینی موردنیاز مهندس MRI).

## The chapter in four lines
- Opening puzzle, and the ONE quantity it asks about: the brightness of one piece of tendon in a numerical ankle (echo 10 ms, 3 T) has grown 26 times between two pictures. What in the body changed, and which three measurements show it?
- The fact that decides it, and the lesson where the reader meets that fact: transverse relaxation of water on parallel collagen depends on (3cos²θ−1)²; lesson g.
- The answer on the last page (number and choice): the angle of the fibres (18° to 55°), not water, oxygen, breath or coil. Same amount of water at 0.1 ms (ratio 1.03; added fluid would give 1.57), dark again with the foot back, bright again with the foot bent.
- What later chapters need from this one: handover of ch73 (tendon T2* at two angles, vein shift, cobalt ball pole, liver motion, false-alarm share).

The puzzle of the task (two regions, blood oxygen/water/fibre/breath) is kept but made one region followed in time, so that every rival predicts a number for the SAME quantity.

## Items of the book plan

| Item | Lesson |
|---|---|
| Cover the anatomy/physiology an MRI engineer must understand | a–i |
| Link tissue properties to contrast | a, b, c, g, h |

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms |
|---|---|---|---|---|---|
| a | Does the picture show the amount of water? | Two tissues of the same water differ, and the order turns with the sequence | bright = more water; bone dark = no water | table | بافت |
| b | Why has water two times in one tissue? | Exchange between compartments gives a mean rate | one tissue, one molecule time | compartments | بخش، آب درون/برون‌سلولی |
| c | What does oxygen change? | Field of deoxygenated blood depends on angle | oxygen itself gives signal | vein | هموگلوبین، هماتوکریت، خون‌ریزی |
| d | What is hard in the brain? | Small difference, thin sheet, long still time | brain is the easy organ | organs | ماده خاکستری |
| e | How much of a beat can be used? | Data are collected from many beats | one beat is enough | beat | سیستول، دیاستول، دوره آرامش |
| f | Is a stronger field better for the abdomen? | Air error grows with field, T2* shortens | yes | air | – |
| g | Why does the same tendon change? | Dipole average along the fibre | tendon is always dark | fibre, joint | تاندون، کلاژن، غضروف، زاویه جادویی |
| h | Is a mean a limit? | Healthy people exceed any limit made of spread | value above mean = disease | threshold | – |
| i | What does the person on the table do to the machine? | Time and comfort are image quality | a still patient is a still body | table | ترس از فضای بسته |
| j | Opening answer | – | – | answer | – |
| k (supplementary) | Why does the picture fail beside metal? | Slice and pixel are both chosen by frequency | only a dark hole | metal | VAT, تصویربرداری چندبسامدی |

Ways in: a table of two tissues; a person's sentence; a calculation; guess; a dispute; guess; the moved foot; a false alarm; a visit; the scene; the promise of chapter 45.

## Knowledge inventory

| Old item | Kind | New home |
|---|---|---|
| hierarchy of tissue, four tissue types | data | a (one paragraph) |
| body water, intra/extracellular | data | b, qualitative; the shares of the whole body dropped (not needed for a voxel) |
| proton count, polarization | derivation | duplicate of 11 |
| SNR against field | result | duplicate of 11, 32 |
| fat shift, Dixon, in/opposed phase | result | duplicate of 16; consequence in g |
| BPP, minimum of T1 | derivation | duplicate of 12; limit in b |
| bound water, two-pool MT | derivation | b, derivations |
| relaxation table | data | duplicate of 12, 16; four values in a |
| FLAIR, TR effects | result | duplicate of 16 |
| brain anatomy, iron, sinus | data | d |
| barrier and gadolinium | result | duplicate of 16 |
| BOLD, VENC, diffusion | result | duplicate of 17; mechanism in b, c |
| muscle and joint table, magic angle | data | g |
| metal implants | result | k |
| liver phases, breathing strategies | data | f; protocol to 74 |
| ghosts | derivation | duplicate of 45 |
| heart cycle, gating | result | e |
| voltage of flowing blood | derivation | e, derivations |
| breast, neck, fetus, whole body | data | 74 (protocols) |
| dielectric table, SAR, wavelength | data | duplicate of 32, 33, 37 |
| oedema, tumour, stroke, haemorrhage, MS, abscess | data | mechanism of stroke, blood in b, c; reading to 74 |
| bore, claustrophobia, children | data | i |
| nerve stimulation | data | duplicate of 15, 63 |
| state of the art | history | dropped; citations did not support the text |

## Corrected

| Old statement | What is wrong | New | Source |
|---|---|---|---|
| muscle T1 1400 at 3 T, GM 920 at 1.5 T, WM 600, fat T2 80 | differ from the book's table | values of 12, 16 | facts/physics-clinical |
| bound water explains T1 exactly | at one field one correlation time (11 ns) does give both rates; the same time gives T1 0.41 s at 1.5 T against 0.98 s in Ch 12, so several motions are needed | mean of rates, stated limit | 12; computed |
| tendon has T2 of microseconds | only near 0°, one old value (0.25 ms); newer T2* 1.9–2.9 ms | both given | fullerton1985tendon, du2009achilles, wu2020tendon |
| magic angle matters within ±10° | at ±15° T2 is still 4 ms of 22 | rule and the range 40–75° at 10 ms | fullerton1985tendon, computed |
| supraspinatus is a tendon of the leg | it is in the shoulder | dropped | – |
| stages of haemorrhage as a clock | order varies | mechanism with uncertainty | bradley1993hemorrhage |
| sensitivity to blood grows with the field squared | R2* about linear, phase linear | linear phase | vein formula |
| bright spot means a disease | not from one picture | a; box in i | – |
| fall of diffusion in stroke is settled (0.4) | mechanism debated | 0.5 example of 17; debated | blackband2020stroke |

## Sources: read in full or not
Full text: wu2020tendon, hargreaves2011metal, kramer2020cmr. In part: wang2026atlas (results), fischl2000cortex (first page), nhs2026mri (page). Abstract: all others of this chapter.

## Programs, and the second route
`companion/ch73/body.py`: ankle, angle rule, exchange, vein, heart, air, spread, metal ball. Second routes: angle rule fitted at two angles and compared with three measured ones; vein against a sum of dipoles; sphere against chapters 8 and 27; spread by counting.

## Symbols
θ angle of fibre or vein with the field; p share near large molecules; Y oxygen saturation; h hematocrit (written in the line); R radius; no new meaning for k.

## Not done, and why
No picture of a person. No reading of disease (74). No safety of implants (63). Breast, neck, fetus: only different sizes and motions of the same problems. No measured rest period at several rates: not opened.
