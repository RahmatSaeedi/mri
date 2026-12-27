# Chapter 25: plan

## The chapter in four lines
- Opening question, and the ONE quantity: if the cooler stops, how many days does the 3 T magnet stay at field? (from the stop to
  the lowest permitted level, 1000 L later). Hadi: 1.5 W, 51 L/day, 29 days.
- Deciding facts: all bridges and surfaces (a to f), the working point of a real cooler (g), what the bath is for (h), the margin
  that scanning uses (i), and the shield, which warms when nobody cools it (j).
- Answer: about ten days, range 6 to 18 (3.7 if the vapour does not cool the shield; 22 at a maker's 3 % per day).
- Choice: bath of 1500 L, 1.8 W cooler, withdrawable leads, 8 + 4 glass-epoxy straps, repair contract of 5 days, controlled ramp-down.

## Items of the book plan

| Item | Lesson that covers it |
|---|---|
| Design the vacuum vessel, thermal shields, and helium bath | a, b, c, d, h |
| Conduction-cooled / helium-free magnets, cryocoolers, quench venting | e (vent), g, h, j |

## Lessons

| Lesson | The one question | The one idea | Natural wrong guess | Picture | Terms |
|---|---|---|---|---|---|
| a-layers | What does each shell do? | three shells, three bridges, every bridge touches the shield | - | longitudinal section | vacuum vessel, neck |
| b-vessel | Which wall is in danger? | bore tube in tension, outer shell buckles | the thin bore tube | arrows; collapse pressure | buckling |
| c-supports | How to hold 4.7 t with 0.1 W? | small ratio conductivity integral / allowable stress; intercept | strength / 4 is safe | end view; strap | suspension strap, heat intercept |
| d-blanket | Why do more layers not help? | contact between layers; below 50 K contact and seams rule | 60 tight layers | flux against layers | - |
| e-vacuum | Does the smallest visible leak matter? | helium is not pumped by cold; getter; vent for loss of vacuum | a tiny leak is harmless | pressure against time | outgassing, cryopumping, getter, relief valve, rupture disc |
| f-leads | Thick or thin? | Wiedemann-Franz ties both heats: 45 mW/A | the best size is small enough | heat against length/area | current lead |
| g-cooler | Is 1.5 W at 4.2 K enough for 1.29 W? | both stages at once, ageing | the leaflet number | two maps with points | capacity map, pulse tube cryocooler |
| h-sealed | What are the other 1493 L for? | transport needs litres, reserve needs volume | 7 L cannot cool | three architectures | recondensation, thermosiphon, sealed magnet |
| i-gradient | Why does the pressure rise by day? | eddy currents, multiplied by vibration in B0 | only the gradient counts | heat used against time | - |
| j-hold | How many days? | the shield warms; the vapour can hold it | 29 days or more | level and shield temperature | ride-through time |

The ways in, in order: a something to draw; b an objection; c two demands that fight; d a failed trial; e a leak detector; f a quarrel;
g a sales leaflet; h a catalogue; i a curve beside a list; j back to the scene.

## Knowledge inventory (old chapter)

| Item | New home |
|---|---|
| table of layers, materials, contraction, welds, permeability | a, b |
| radiation, emissivity, shield, 1/(N+1), floating shield 246 K | Ch 10 (taught there); d builds on it |
| Lockheed equation, optimum density | d, with the LHC equation instead (measured on an installed blanket) |
| conduction integral, intercept, factor of Carnot cost | Ch 10; c |
| mean free path, gas conduction, Knudsen | Ch 10; table in e |
| cryopumping, getter, leak test, relief of the outer vessel | e |
| buckling of a long tube, end plates, rings, knock-down | b, derivations |
| McFee optimum, vapour cooling, withdrawable, HTS leads | f, derivations |
| budget, boil-off, usable volume, two phases of the hold time | g, j |
| load map, ageing, GM and pulse tube, regenerator | g (regenerator: Ch 10) |
| recondensation, saturation pressure | h |
| bath, sealed, dry; copper link; contact resistance | h |
| cool-down | Ch 10; h for sealed magnets |
| vibration, eddy heat | i |
| vent, choked flow, burst disc | e as principle with EN 17527; quench flow Ch 24 |
| oxygen deficiency, room, people | Ch 65 |
| HTS dry magnets, low field | Ch 21, 26 |
| news 2023 to 2026 | table in h |
| 40 exercises | 10 exercises, 3 examples |

## Corrected

| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| low-helium 1.5 and 3 T are the industry standard | false for 3 T | 1.5 T established; no adult whole-body 3 T cleared (Dec 2026) | facts, philips2026horizon |
| almost all MRI magnets use pulse-tube coolers | contradicted by a maker's catalogue | Gifford-McMahon is usual | SHI catalogue, voss2026blueseal |
| least heat of a lead when the gradient is zero at the COLD end | reversed | no heat enters at the WARM end | derivation, ballarino2014leads |
| buckling: division by t | not needed for a strip of unit width | P = 3EI/R^3 | derivation |
| long-tube formula used for the vessel | end plates raise the pressure 20 times | Windenburg and Trilling | windenburg1934 |
| load map 3.6 + 0.55 Q | invented | nodes of two maps of a maker | shi2019map415, shi2019map418 |
| strap allowable from strength | fatigue at a fifth of the strength | 200 MPa assumed at 3 g | tobler1975fatigue |
| cooling loosens the straps (own round one) | the cold mass shrinks away from the warm wall | cooling tightens them; preload is set for the cold state | laskaris1988suspension |
| conductivity normal to the fibres for straps | load runs along the fibres | measured support bands | hust1984bands |
| blanket on 4 K always helps | installed blankets carry more than a clean foil at 50 K | it is for loss of vacuum | parma2015cryostat |
| latent heat 20.9; expansion 757; 1700 L | rounded or without temperature | 20.56 kJ/kg; 750 at 20 C; 1500 L | story.md |
| conduction cooling preferred at 11.7 T | the 11.7 T magnet has a superfluid bath | removed | boulant2023commissioning |
| Nb3Sn or HTS needed at 9.4 to 11.7 T | NbTi reaches 11.7 T | removed | facts |

## Programs and second route
`companion/ch25/cryostat.py`; tests: NIST composite against measured bands; Wiedemann-Franz against copper data and a march along the lead;
Windenburg against the general formula of von Mises; map against the leaflet; steady state and litre balance of the hold time.

## Symbols
Q heat (W) in lead and strap; p_c collapse pressure; b field amplitude at the shield; eta share of the cold of the vapour.

## Differences from other chapters
- Ch 10: cold load 0.49 W (clean foil, 14 cm2 straps at 100 MPa, no seams, no gas in the neck); here 1.30 W at 50 K, 1.06 W at the working
  point; the text says why (d, g). Ch 10 exercise 6 (45.8 and 7.8 W) agrees.
- Ch 22: cold mass 4714 kg is a rough estimate; used as it is, plus 187 kg of helium.

## Not done, and why
- Size of the vent line: only the principle; a number without the quench flow of Ch 24 would mislead.
- Amount of getter for helium: capacity for helium at 1e-4 Pa was not found in an opened source.
