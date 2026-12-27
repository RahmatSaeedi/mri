# Chapter 37: plan

## The chapter in four lines
- Opening puzzle: two scans at 3 T show the same 2.0 W/kg for the whole body. In the second one hand touches the thigh. **How many times more heat does the hottest ten grams take in the second scan, how many degrees does that place warm up in 15 minutes, and why does the console not show it?**
- The facts that decide it: E makes the heat and grows away from the axis (a); limits are averages (b); one current through a narrow contact (c); the calculated body (d, e); blood flow and conduction (f); what the console measures (g); the port whose field passes through the loop (h).
- The answer (j-answer): 23 against 116 W/kg, five times; +5 K against +18 K after 15 min at 2 W/kg. Contact of 16 instead of 4 cm2: 30 W/kg. No average on the console contains it.
- For later chapters (handover): hottest ten grams with and without contact, rise after 15 min, limits as given by MHRA, time and length of blood flow.

Tested against neighbours: 14 asks which pulses meet a B1rms criterion, 33 why the field is uneven and how many watts; 63 owns practice. None asks where the heat sits.

## Points of the launch brief, decided
- "10 s, factor 2 only for local coils" (status row from chapter 14): MHRA section 3.3.3 states it generally, beside the 6-minute mean; appendix A2.1.7 repeats it for local coils. The chapter states it as general.
- Local ten-gram limits (10/20/20/40 W/kg): given by MHRA for LOCAL transmit coils only. Printed with that condition, never as a judgement of the body coil.
- openEMS is not installed: not run. Own programs in numpy: slice (listing in the text) and a whole body in space.
- Old programs (cylinder, openEMS birdcage, ten-gram function): dropped, reasons below.

## Division of labour
- Chapter 28 keeps: finite elements and their weak form, magnetostatics, shim and thermal labs, mesh refinement with Richardson, choice of programs, eddy currents of the structure. Its old text only points to openEMS here.
- This chapter keeps: finite differences in TIME for the RF field, time step, absorbing edge, test against the round body, averaging over ten grams.
- Chapter 63: practice of the whole machine, implants, screening, record keeping. Here only the principle of the wire.

## Lessons
| Lesson | The one question | The one idea | Natural wrong guess | Picture |
|---|---|---|---|---|
| a-field | Where does the pulse heat a round body? | E = wB1r: nothing on the axis, most at the edge | most heat where the picture is bright | cylinder and curve |
| b-averages | What does "2 W/kg" mean? | a limit belongs to its average | the number is the hottest place | chain of bars |
| c-contact | Why does a touch heat? | same current, small area: heat with 1/area squared | touching skin is harmless | loop |
| d-steps | How does a computer find E? | E and H in turn, cell by cell; test against the exact case | finer is automatically right | grid; curve |
| e-body | Where is the hottest ten grams? | same mean, five times the hottest ten grams | same number, same heat | two bodies |
| f-degrees | How warm does it get? | heat capacity decides minutes, blood and conduction the end | W/kg is a temperature | curves |
| g-console | What does the machine know? | it measures watts, everything else is a model | the console measures SAR | chain of watts |
| h-ports | Does the total power protect? | two ports, one matrix per place, largest eigenvalue | less total power is always safer | two field directions; cloud |
| i-wires | When does a cable burn? | half a wave, heat at the end | only bare metal, only loops | standing wave |
| j-answer | The two scans | the contact is removed, not calculated | – | table |
| k-bench (suppl.) | Is 2.13 MHz harmless? | small for these pulses; not a permission | low field needs no check | – |

Ways in: question to Niloufar, reading of a screen, a rule nobody explains, a program, a picture, a decision, a fault, an accident report.

## Knowledge inventory
| Item in the old chapter | New home |
|---|---|
| E from Faraday, mean and edge | a; derivation 1 |
| split of ionic and dielectric conductivity | dropped: invented share, no use |
| scalar potential, charges at borders | c (current must go through the neck); chapter 8 |
| averages, whole, partial, head, local, 10 s | b |
| watts to W/kg, duty | g; chapter 14 |
| Pennes, thermal length, limits of time | f; derivation 2 |
| dielectric table | chapter 8, 12; data section |
| sequence example, B1rms, implant ceiling | chapter 14; 63 |
| Q matrices, eigenvalue, VOP | h; derivation 3 |
| ten-gram averaging | b, e; data section |
| FDTD, MoM, finite elements | d; MoM in one sentence |
| Yee, update coefficients, time step (numerical dispersion left out: 24 cells and more per wavelength in tissue) | d; derivation 4 |
| absorbing layer | d |
| cylinder lab, openEMS lab | d by own program; openEMS dropped |
| supervision | g, h |
| resonant wire | i |
| exercises | new |

## Corrected statements
| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| local limits 10/20/40 W/kg for the body coil | given for local transmit coils | table with that condition | mhra2026mri, table A2.3 |
| edition 3 of the standard | edition 4.0, 2022 | as given by MHRA 2026; text of the standard not seen | iec60601233ed4 |
| core rise 0.5/1 degC as IEC | MHRA prints 0.7/1.3 for IEC and 0.5/1 for ICNIRP | both | mhra2026mri |
| B1+rms averaged over the sequence or 6 min | highest 10 s mean | chapter 14 | mhra2026mri |
| B1 in the cylinder formula left open: linear or turning | factor 2 in E, 4 in heat | turning transverse field, rectangle | own derivation |
| "ten-gram cube equals the thermal length, no accident" | no source, and the cube is an agreed mass | dropped | – |
| "nearly all burns are resonant wires" | contact with an object, then skin on skin, then the bore wall are the most frequent reported places | numbers of the review | tang2023rfreview |
| ten-gram function: grows the cube past ten grams | mass and mean do not belong together | last layer counted in part | own test |
| openEMS listing: ports with `excite=1j`, capacitors missing | does not run | own solver, tested | – |
| low field "practically immune" | 1.1 W/kg in the head at 47 mT with short pulses | condition stated | parsa2023sar |
| every watt goes to image or heat | the signal takes no share of that size; watts go to body, coil, cable, radiation | power account | chapter 33 |
| a device limit of 2 uT for all implants | belongs to one device's label | principle only | – |

## Programs, and the second route
`slice_time.py` (against Bessel functions and the matrix solution of chapter 33), `body3d.py` (watts supplied by the coil current against watts absorbed; about 20 minutes for the six cases with 2 processes, results kept in `companion/ch37/data`), `averages.py`, `degrees.py` (against the exact exponential and the thermal length), `heat.py` (all numbers, one minute).

## Symbols
$E$ peak field; $B_1$ amplitude of the turning field; $r$ distance from the axis; $\sigma$, $\rho_m$; $A$ area; $h$ cell; $\Delta t$ step; $\mathbf Q$ matrix of W/kg per square ampere, $\mathbf w$ weights of the ports; $W$ blood cooling per kilogram and kelvin.

## Not done, and why
- openEMS not run; no fat, skin or organs in the body; no measurement at all behind the six body maps.
- Thermal dose: one sentence with the source's result, no design rule.
- Implants: chapter 63.
