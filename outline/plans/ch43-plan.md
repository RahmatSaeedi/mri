# Chapter 43: plan

## The chapter in four lines
- Opening puzzle: a test object is simulated, reconstructed, saved and opened in a viewer. The picture is sharp, sizes and bytes are right, but the capsule at (30, -12, 20) mm is shown at (-30, -12, -20).
  **Which number or label, at which station, took the capsule to the other side, and how can the group be sure that left is left?**
- Facts that decide it: DICOM axes belong to the patient; the machine knows only its own axes; the link is a label typed by a person.
- Clue: x AND z changed (the electronics engineer says "only left and right"). A body can only be rotated, so two signs change; one sign alone is a mirror image.
- Answer (i-side): lay feet first, sheet said head first. Correct the label, not the pixels. Only a marker with a known place, and a look at the real position, can show it.

## Lessons
| Lesson | The one question | The one idea | Natural wrong guess | Picture |
|---|---|---|---|---|
| a-label | What does a number without label mean? | wrong labels can give a perfect wrong picture | a wrong label spoils the picture | three images from the same numbers |
| b-buffer | How big a buffer? | worst pause, not average | 60 % idle is enough | level against time |
| c-lost | A readout is lost? | mark, count, tell; never fill silently | fill and go on | three images |
| d-raw | How do two programs understand each other? | each readout carries its labels | order of arrival | readouts and steps |
| e-file | What is in the file? | elements and unique identifiers | file name is enough | tree |
| f-value | Is 3663 brighter than 2071? | slope of the same slice | stored number is brightness | table |
| g-pixel | Where is a pixel? | first pixel + steps, by hand on 3 x 4 | first spacing belongs to columns | grid; axes |
| h-direction | Any direction? | two arrows | order of files is order of slices | axes, table |
| i-side | Answer | label of the position; marker | a checksum finds it | four positions |
| k-archive, l-privacy, m-storage (suppl.) | | | | chain; tables |

## Knowledge inventory
| Item in the old chapter | New home |
|---|---|
| receiver chain, decimation, data rate | duplicate of 36, 38; used in b |
| buffering, double and ring buffer, back pressure | b, c, derivation 1 |
| queue model M/M/1 | replaced by worst pause |
| DMA, descriptor ring, PCIe, cache coherence | one box in b; rest belongs to 41, 48 |
| ISMRMRD/MRD, flags, lab | d, tools |
| noise prewhitening | duplicate of 34, 6; row in d |
| vendor formats, product list | removed |
| network topology, TCP | removed (41); C-services in k |
| DICOM model, UID, tags, VR, private | e |
| geometry | g, h, i |
| IOD, SOP, enhanced | e, f |
| transfer syntax, compression | one sentence in k |
| PACS, VNA, DIMSE, DICOMweb, worklist | k |
| storage tiers, capacity, RAID, erasure coding, durability | m (capacity, back-up); the rest removed |
| security, de-identification | l; security belongs to 72, 75 |
| state of the art 2023-26 | 40, 47, 48, 75 |

## Corrected statements
| Old statement | What is wrong | New statement | Source |
|---|---|---|---|
| buffer from a queue with random arrivals, called conservative | arrivals are regular, pauses are rare and long; an average says nothing about one pause | places = (pause + save time)/interval, rounded up | derivation 1, test_buffer_rule_against_simulation |
| MRD is the modern name of ISMRMRD | true for the documents of v1; MRD v2 is a successor with other files | both named | mrd2026doc |
| Type 2 = conditional | 1C and 2C are conditional; 2 = present, may be empty | left out | PS3.5 ch. 7 |
| Image Position as corner of the image | centre of the first voxel | g | PS3.3 C.7.6.2 |
| -120 for the first pixel with 256 pixels of 0.9375 mm without convention | N/2 and (N-1)/2 differ by half a pixel | both named, rule of chapter 44 | h |
| rescale slope always in MR files | not part of the classic MR object, part of the enhanced one | f | PS3.3 A.4.3, C.7.6.16 |
| UID built from serial number and time, read back | must not be parsed | e | PS3.5 ch. 9 |
| keep data 7 to 10 years | no source, depends on the law | local law | |
| latency claims, products | no source | removed | |

## Programs, and the second route that could disagree with them
`archive.py`, `studio.py`, `measure_disk.py`, `mrd_rows.py`, `send.py`; `test_ch43.py`: direct sum over points, random simulation of the buffer, nibabel as a public reader, every error alone, 48 axis changes, a second plan and seven faulty plans for the studio.

## Symbols
$P$ pause, $S$ time to save, $I$ interval, $N_b$ places; $s$, $m$, $b$, $v$ stored number, slope, constant, value; $\mathbf p_0$ first pixel, $\mathbf u$, $\mathbf v$ row and column direction, $\mathbf n$ normal, $d_c$, $d_r$ spacings, $i$, $j$ column and row; $X, Y, Z$ machine axes, $x, y, z$ patient axes.

## Not done, and why
Lying on the side (codes exist; $x$ and $y$ exchange), animals, compression, security: outside the question.

## Round two (what differs from the plan above)

- Title: «مسیر داده: از خوانش تا پرونده DICOM و بایگانی». Second slice: largest value 1.092, slope 0.000273, stored water 3663 (77 % more than 2071).
- Lesson i: table of signatures first, then the scan form, machine axes, calculation, rule and its limit, correction of the label, box on images already sent, tests.
- Studio: all conditions of the checker printed; the marker is tested by its PLACE, so other sound geometries pass.
