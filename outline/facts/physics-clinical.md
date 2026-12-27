# Facts: physics constants, tissue values, clinical practice (state of December 2026)

For the writers of chapters 1 to 19, 32 to 37, 44 to 49, 60, 73, 74, 77.
Line format: statement | source [@key in references/refs.bib] | date opened | old chapter value, or "new".
All sources were opened on 2026-12-24 ("24 Dec"). "Abstract" means that only the abstract could be opened. "Computed" means worked out here from the cited numbers. "Teaching value" means a rounded choice made here inside the cited range.
The old-chapter list covers the claims found by search, not a line-by-line reading.

## 1. Relaxation table shared by all chapters

Use these values in every chapter, exercise and figure. Say "about". An empty cell means that no source was confirmed: do not fill it from memory.

### 1.1 T1 teaching values (ms)

| Tissue | 50-64 mT | 0.55 T | 1.5 T | 3 T | 7 T |
|---|---|---|---|---|---|
| White matter | 290 | 490 | 650 | 840 | 1150 |
| Grey matter (cortex) | 330 | 720 | 1100 | 1330 | 1900 |
| CSF | 3700 | 4300 | 4300 | 4300 | 4300 |
| Arterial blood (7 T corrected 2026-12-24: 2100 was venous; 3 T from bovine blood in a circuit) | - | 1120 | 1350 | 1650 | 2300 |
| Subcutaneous fat | 130 | 190 | 290 | 380 | 580 |
| Skeletal muscle | 170 | - | 980 | 1250 | 1550 |
| Liver | - | 340 | 600 | 810 | 1380 |
| Cartilage | - | 460 | 1050 | 1200 | 1570 |

### 1.2 T2 teaching values (ms)

| Tissue | 50-64 mT | 0.55 T | 1.5 T | 3 T | 7 T |
|---|---|---|---|---|---|
| White matter | 100 | 90 | 80 | 70 | - |
| Grey matter | 100 | 110 | 95 | 90 | - |
| CSF | 1600 | - | 2000 | 2000 | 900 |
| Arterial blood | - | 260 | 250 | - | - |
| Subcutaneous fat | 90 | 90 | 70 | 68 | 46 |
| Skeletal muscle | 39 | - | 36 | 29 | 23 |
| Liver | - | 65 | 46 | 34 | - |
| Cartilage | - | 33 | 37 | 39 | 32 |

### 1.3 T2* teaching values (ms). They depend on shim and voxel size, so state both limits in the text

| Tissue | 0.55 T | 1.5 T | 3 T | 7 T |
|---|---|---|---|---|
| White matter | 72 | 50 (49-66) | 46 (45-48) | 27 |
| Grey matter | 86 | 70 (68-84) | 47 (42-52) | 33 |
| Liver | 43 | 31 | - | - |
| Skeletal muscle | - | - | 28 | 17 |

### 1.4 Proton density relative to water

- CSF 1.0, grey matter 0.82, white matter 0.70 (water content by mass: 99.4, 81.6, 69.5 %) | [@itis2025v5] | 24 Dec | use in all contrast examples
- Water content of others: blood 80.4, muscle 76.2, liver 76.3, cartilage 71.8, fat 24.4, cortical bone 17.6 %. Fat still gives strong signal, because its lipid protons add to the water protons | [@itis2025v5] | 24 Dec | new

### 1.5 Where the table comes from

- Brain T1 by power law, T1 in s, B0 in T: white matter 0.583 B0^0.382; internal grey matter 0.857 B0^0.376; blood 1.35 B0^0.340; CSF 4.3 +/- 0.2 s, no dependence from 0.2 to 7 T | [@rooney2007t1] | 24 Dec | ch12, ch74 use other starting values
- Computed from it: white matter 464, 681, 887, 1226 ms and grey matter 684, 998, 1295, 1781 ms at 0.55, 1.5, 3, 7 T. At 64 mT the law gives 204 and 305 ms, below the measured values: do not extrapolate it to 64 mT
- Brain T1 at 1.5 / 3 / 7 T: white matter 646 / 838 / 1126 ms; cortex 1197 / 1607 / 1939 ms | [@wright2008t1] | 24 Dec | cortex at 3 T is 1300 to 1600 ms by method
- 3 T: T1 grey 1331, white 832 ms; T2 grey 80, white 110 ms (occipital); T2* grey 42-52, white 45-48 ms. Here white-matter T2 is longer than grey, against most sources | [@wansapura1999t1] abstract | 24 Dec | ch16 GM 1300
- The spread at 3 T is mostly method: white-matter T1 reported from 699 to 1735 ms, fat T2 from 41 to 371 ms | [@bojorquez2017] abstract | 24 Dec | good box: "why tables disagree"
- 50 mT: T1 grey 327, white 275, CSF 3695, muscle 171, fat 130 ms; T2 brain 102, CSF 1584, muscle 39, fat 90 ms | [@oreilly2022invivo] | 24 Dec | ch12 says T1 becomes "very short and very close"
- 64 mT, six sites, 60 volunteers: T1 white 290 +/- 6, cortex 332 +/- 8 ms | [@lena2025t1] | 24 Dec | ch77 250 to 400 ms: consistent
- 64 mT, one site: T1 white 254-294, grey 377-460; T2 white 81, grey 105 ms. Its CSF T1 (2073 ms) is an underestimate of the method | [@jordanova2023] | 24 Dec | new
- 0.55 T, T1/T2/T2*: white 493/89/72; grey 717/112/86; myocardium 701/58/47; arterial blood 1122/263/-; liver 339/66/43; lung 971/61/10; kidney cortex 651/129/82; spleen 843/123/97; fat 187/92/- ms | [@campbell2019ismrm] | 24 Dec | new
- The same table quotes for 1.5 T: white 660/76/49; grey 1304/93/68; myocardium 1008/45/37; liver 576/46/31; fat 288/70; spleen 1057/79/44 ms; blood T2 250 ms | [@campbell2019ismrm] | 24 Dec | secondary source for 1.5 T
- 0.55 T against 1.5 T: T1 32 % shorter, T2 26 % longer, T2* 40 % longer on average | [@campbell2019] abstract | 24 Dec | new
- 0.55 T by fingerprinting, 19 people: white 492/48, grey 881/77 ms (T1/T2). Fingerprinting T2 is lower than spin-echo T2 | [@campbell2021mrf] | 24 Dec | shows the method effect
- 0.55 T knee cartilage: T1 460 +/- 45, T2 33 +/- 4 ms; reference sequences gave 394 and 44 ms | [@garrido2026knee] | 24 Dec | new
- 3 T body, T1/T2: liver 809/34; spleen 1328/61; paraspinal muscle 898/29; fat 382/68; prostate 1597/74; kidney cortex 1142/76, medulla 1545/81 ms | [@bazelaire2004] abstract | 24 Dec | ch16 fat 380
- 3 T to 7 T, T1: cartilage 1016 to 1568; fat 404 to 583; marrow 381 to 549; calf muscle 1256 to 1553; synovial fluid 2565 to 4813 ms. T2: cartilage 39 to 32; fat 48 to 46; muscle 29 to 23 ms | [@jordan2013] | 24 Dec | ch12, ch73 muscle 1400 at 3 T
- 7 T body T1: liver 1378, paraspinal muscle 1954, kidney cortex 1829, medulla 2619, spleen 1770 ms | [@bulanov2026] | 24 Dec | muscle differs by site and method: 1550 to 1950 ms
- Compiled means at 1.5 / 3 T (range): white T1 1000 (612-1587) / 867; grey 1261 / 1433; muscle 981 (782-1130) / 1233 (898-1420); liver 662 (576-720) / 811; cartilage 1046 / 1201 ms. Its white mean falls with field, which is an artefact of mixing methods: do not copy it | [@itis2025v5] | 24 Dec | source of muscle and cartilage cells
- Compiled T2 at 1.5 / 3 T: muscle 36 / 37; liver 57 (46-72) / 38; cartilage 37 / 44; fat 117 / 98 ms. Fat T2 depends on echo spacing | [@itis2025v5] | 24 Dec | ch73 fat T2 80
- 7 T: white T1 1.13-1.22 s, grey 1.95-2.0 s; T2* white 27, grey 32-33 ms | [@caan2019mp2ragme] | 24 Dec | ch77 "1100 to 1300" right
- T2* 1.5 T to 7 T: grey 84 to 33, white 66 to 27 ms, as quoted by a survey; R2* rises about linearly with field | [@more2024ute] (secondary), [@peters2007t2star] abstract | 24 Dec | new
- Muscle R2*: 35.2 /s at 3 T, 60.2 /s at 7 T, that is 28 and 17 ms | [@towse2016muscle] | 24 Dec | new
- Brain 1/T2 rises about linearly from 4 to 7 T | [@bartha2002] abstract | 24 Dec | ch16 "T2 nearly constant" holds only up to about 3 T, and not for liver
- CSF T2 is shorter at 7 T than at 3 T | [@spijkerman2018] abstract. The values 2000 and 900 ms come from a survey | [@more2024ute] | 24 Dec | ch12, ch16, ch73 give 1500 to 2200
- Blood T1 at 3 T, 37 C, haematocrit 0.42: arterial 1664, venous 1584 ms; about +22 ms per degree | [@lu2004blood] | 24 Dec | ch12 1650: right
- Blood T1 at 1.5 T: 1350 ms (perfusion consensus), 1412 ms (line fit), about 1550 ms (power law). 1350 is chosen so that the table and the perfusion formula agree | [@alsop2015asl], [@lin2012blood], [@rooney2007t1] | 24 Dec | ch12 1200 (venous), ch16 1450, ch73 1440
- Blood T1 at 7 T: 2.1 s venous in one study; arterial 2.29, venous 2.45 s in vivo in another | [@zhang2013blood], [@rane2013blood] abstracts | 24 Dec | new

## 2. Nuclei

- Proton 42.577 478 461 MHz/T for the free proton; 42.576 385 43 MHz/T in water at 25 C. Use 42.577 in text | [@nist_codata2022] | 24 Dec | ok
- Proton gamma 2.675 221 8708e8 rad/s/T; k = 1.380649e-23 J/K and hbar = 1.054571817e-34 J s are exact | [@nist_codata2022] | 24 Dec | ok
- Electron: 28 024.95 MHz/T; electron to proton moment ratio 658.21 in size, negative sign | [@nist_codata2022] | 24 Dec | ok

| Nucleus | Spin | MHz/T | Natural abundance | Old book |
|---|---|---|---|---|
| 1H | 1/2 | 42.577 | 99.99 % | ch9 99.98 % |
| 3He | 1/2 | -32.434 (shielded) | 0.0002 % | missing |
| 13C | 1/2 | 10.708 | 1.07 % | ch9 1.1 % |
| 19F | 1/2 | 40.069 | 100 % | ch9 40.078 |
| 23Na | 3/2 | 11.269 | 100 % | ch9 11.262 |
| 31P | 1/2 | 17.241 | 100 % | ch9 17.235 |
| 129Xe | 1/2 | -11.860 | 26.4 % | missing |

- Source of the table: [@nmrtable_kherb] (bare nuclei) and, for 3He, [@nist_codata2022] | 24 Dec | the older values are for shielded nuclei: small difference, but use one set. The sign is the sense of precession

## 3. Fat, water, susceptibility, diffusion

- Water to main fat peak: 3.4 ppm at 37 C. The water line moves by -0.01 ppm per degree, so the distance is about 3.5 ppm in a room-temperature phantom | [@hernando2014] | 24 Dec | most chapters 3.5
- Computed at 3.4 ppm: 217 Hz at 1.5 T, 434 Hz at 3 T, 1013 Hz at 7 T. Use these in all chapters | computed | 24 Dec | ch45, ch60 224 and 448; ch13, ch74 220 and 440 to 447; ch77 1020
- Fat has several peaks; 8.6 % of the fat signal lies under the water peak, so fat saturation never removes all fat | [@hamilton2011fat] abstract | 24 Dec | new
- A one-peak fat model gives a slope of 0.67 against spectroscopy, a multi-peak model 0.96 | [@yu2009fat] abstract | 24 Dec | new
- Susceptibility (SI, volume, ppm): water and soft tissue -9.05; cortical bone -11.3 (Hopkins and Wehrli 1997, doi 10.1002/mrm.1910370404, abstract); fat about -8.4 (measured -8.7 to -8.3, abstracts); air +0.36; titanium +182; cobalt-chromium 900 | [@keskin2026], which cites Schenck 1996. CORRECTED after the review of Ch 8: its -8.86 (bone) and -5.55 (fat) are inputs of a simulator, not measurements; -5.55 is probably -9.05 plus the 3.5 ppm chemical shift | 24 Dec | ch8 bone -11: right; ch8 water -9.0, air +0.4, titanium +180: fine
- Step from tissue to air: about 9.4 ppm | computed | 24 Dec | ch8 "about 9": fine
- Free water diffusion: 2.30 at 25 C, 2.60 at 30 C, about 3.0 at 37 C, 3.2 at 40 C (1e-3 mm2/s) | [@waterdiffusion_dtrx] | 24 Dec | ch12 exercise near line 1127 calls 1.0e-3 "free water at 37 C": wrong
- Mean diffusivity of brain tissue: about 0.70e-3 mm2/s, nearly the same in grey and white matter (trace 2.1e-3) | [@pierpaoli1996] abstract | 24 Dec | ch17 0.8 to 0.93; ch12, ch73 0.7
- Stroke core: best threshold ADC <= 0.62e-3 mm2/s, sensitivity 69 %, specificity 78 %, small study | [@purushotham2015] | 24 Dec | ch73 0.4, ch74 0.5: usable as example values below the threshold, make them equal
- QSM of the brain has an ISMRM consensus: monopolar 3D multi-echo gradient echo, phase images saved | [@qsm2024consensus] abstract | 24 Dec | new

## 4. Dielectric properties

Computed from the Cole-Cole parameters of the IT'IS database v5.0 (August 2025) [@itis2025v5], opened 24 Dec. The parameters go back to [@gabriel1996iii]. Each cell: conductivity in S/m / relative permittivity.

| Tissue | 2.13 MHz | 63.9 MHz | 127.7 MHz | 298 MHz | kg/m3 |
|---|---|---|---|---|---|
| Blood | 0.935 / 1575 | 1.207 / 86.5 | 1.248 / 73.2 | 1.315 / 65.7 | 1050 |
| Muscle | 0.551 / 768 | 0.688 / 72.3 | 0.719 / 63.5 | 0.770 / 58.2 | 1090 |
| Fat | 0.045 / 46 | 0.066 / 13.6 | 0.070 / 12.4 | 0.076 / 11.7 | 911 |
| Grey matter | 0.183 / 641 | 0.511 / 97.5 | 0.586 / 73.6 | 0.691 / 60.1 | 1045 |
| White matter | 0.113 / 331 | 0.291 / 67.9 | 0.342 / 52.6 | 0.413 / 43.8 | 1041 |
| CSF | 2.00 / 109 | 2.066 / 97.3 | 2.143 / 84.1 | 2.224 / 72.8 | 1007 |
| Liver | 0.229 / 779 | 0.448 / 80.6 | 0.511 / 64.3 | 0.609 / 53.6 | 1079 |
| Heart | 0.386 / 1028 | 0.678 / 107 | 0.766 / 84.3 | 0.903 / 69.4 | - |
| Cartilage | 0.282 / 770 | 0.452 / 63.0 | 0.488 / 52.9 | 0.552 / 46.8 | - |
| Skin | 0.040 / 842 | 0.435 / 92.3 | 0.522 / 65.5 | 0.640 / 49.9 | - |
| Cortical bone | 0.029 / 102 | 0.060 / 16.7 | 0.067 / 14.7 | 0.082 / 13.4 | 1908 |

- Fat: ch37 and ch73 pair permittivity 6 / 5.9 / 5.6 with conductivity 0.04 / 0.07 / 0.09. Replace the row by the one above
- At 2.73 MHz (64 mT) muscle 0.564 / 581, grey matter 0.192 / 585, fat 0.045 / 44; at 23.4 MHz (0.55 T) muscle 0.649 / 102, grey matter 0.395 / 181, fat 0.060 / 19 | 24 Dec | new
- Wavelength in tissue, computed with loss: muscle 40, 24.5, 12.4 cm and grey matter 40, 24.5, 12.3 cm at 1.5, 3, 7 T. Without loss: 13.0 to 13.2 cm at 7 T | 24 Dec | ch77 12 cm, ch37 13 cm: both right, say which one
- v4.2 (June 2024) added a second fit by Sasaki, v5.0 water content. Tissue values are uncertain, above all at low frequency | [@itis2025v5] | 24 Dec | cite the version used

## 5. Perfusion without contrast agent (ASL)

- 2015 consensus: pCASL, label 1800 ms, background suppression, segmented 3D readout, 3 T when available | [@alsop2015asl] | 24 Dec | ch17 example uses 1500 ms
- Post-label delay: 1500 ms children; 1800 ms healthy under 70; 2000 ms healthy over 70, newborns, and all adult patients | [@alsop2015asl] | 24 Dec | ch17 1800 ms is right only for healthy people under 70
- Constants: partition coefficient 0.9 mL/g; blood T1 1650 ms at 3 T, 1350 ms at 1.5 T; efficiency 0.85 (pCASL), 0.98 (PASL) | [@alsop2015asl] | 24 Dec | ch17 right
- Normal grey-matter blood flow: 40 to 100 mL/100 g/min | [@alsop2015asl] | 24 Dec | ch17 40 to 70
- 2024 recommendations for several delays: they correct for arrival time; blood T1 1.65 s at 3 T | [@woods2024asl] | 24 Dec | new
- 2022 recommendations for velocity-selective labelling, useful when arrival is slow; an erratum exists (10.1002/mrm.30099) | [@qin2022vsasl] abstract | 24 Dec | new
- The kinetic model is Buxton 1998 | [@buxton1998] record only | 24 Dec | ch17 right

## 6. Quantitative MRI

- QIBA is no longer the current name: QMIC was formed in 2025 as its successor; documents are now "Technical Guidelines" | [@qmic2026] | 24 Dec | ch17, ch57 write QIBA as current
- A real change of mean ADC (95 % confidence), **lesions only, same scanner and protocol**: the update PROPOSED in 2024 says 8 % in brain (the profile in force: 11 %), 27 % in liver, 27 % in prostate, 15 % in breast; not for healthy tissue and not for two scanners | [@qiba2024adc] abstract | 24 Dec | new
- Fat fraction in a phantom, many centres: slope 0.97, intercept -0.27 % | [@hu2021pdff]; slopes 0.99 at 1.5 T and 1.00 at 3 T | [@pdff2024] abstracts | 24 Dec | new
- T1 and T2 agreed across four 0.55 T systems with one open sequence | [@keenan2025] abstract | 24 Dec | new
- Extracellular volume in the heart: SCMR consensus, written in per cent (25 %, not 0.25) | [@messroghli2017] | 24 Dec | ch74 gives 25-28 % as normal: the range itself was not confirmed

## 7. Contrast agents

- r1 in plasma at 37 C, 1.5 / 3 / 7 T (L/mmol/s): gadobutrol 4.78 / 4.97 / 3.83; gadoteridol 3.80 / 3.28 / 3.21; gadoterate 3.32 / 3.00 / 2.84 | [@szomolanyi2019] abstract | 24 Dec | ch16 3.5 to 5, ch74 4 at 1.5 T: fine for these agents
- r1 at 0.55 / 1.5 T: gadobutrol 5.2 / 5.5; gadoterate 3.4 / 4.6; ferumoxytol 35.7 / 18.0 | [@campbell2019ismrm] | 24 Dec | new
- Gadopiclenol: r1 in serum 12.8 at 1.41 T and 11.6 at 3 T | [@robic2019] abstract | 24 Dec | new
- Gadopiclenol dose is 0.05 mmol/kg, half the usual dose, from 2 years of age in the 2022 label | [@fda2022gadopiclenol]; not inferior to gadobutrol 0.1 mmol/kg | [@picture2023] abstract | 24 Dec | check the current label for the age limit
- Gadoquatrane (Ambelvist): FDA approval 12 June 2026; 0.04 mmol Gd/kg, adults and children including term newborns; r1 47 (1.5 T) and 41 (3 T) per molecule with four Gd, so about 11.8 and 10.3 per Gd | [@fda2026gadoquatrane] | 24 Dec | new
- Phase 3 in the central nervous system, 303 patients: not inferior with 60 % less gadolinium | [@quanticns2026] abstract | 24 Dec | new
- Europe, 2017: intravenous gadodiamide, gadopentetate and gadoversetamide suspended; gadoxetate and gadobenate kept for liver only | [@ema2017gbca] | 24 Dec | ch74 says that EMA and FDA restricted linear agents: right for EMA only. The FDA pages could not be opened (section 12)
- Group II agents in 4931 administrations with eGFR below 30: no NSF case, upper 95 % limit 0.07 % | [@weinreb2021] abstract | 24 Dec | soften the old text on kidney screening
- Gadopiclenol is in ACR group II since 2023 | [@ar2023elucirem] | 24 Dec | new. Group of gadoquatrane: not found
- Hyperpolarized xenon-129 (Xenoview): approved December 2022, now from 6 years; lung ventilation only, 75 to 100 mL dose equivalent; not evaluated for lung perfusion | [@fda2025xenoview] | 24 Dec | missing in the book
- Hyperpolarized 13C-pyruvate: 2025-2026 papers still describe it as research. No approval was found | search, no single page | 24 Dec | do not call it clinical

## 8. Clinical guidance

- Multiple sclerosis, 2024 McDonald criteria (published 2025): the optic nerve is a fifth location; central vein sign, paramagnetic rim lesions and kappa free light chains can support the diagnosis | [@montalban2025] abstract | 24 Dec | new
- MRI for these criteria: brain and spinal cord, a susceptibility-sensitive sequence, fat-suppressed optic nerve images | [@magnims2025] abstract | 24 Dec | ch74 protocol: add SWI and cord
- Prostate: PI-RADS v2.1 is still the current standard | [@ponsiglione2026] | 24 Dec | ok
- Prostate without contrast (PRIME, 490 men): cancer found in 29.2 % with biparametric and 29.6 % with multiparametric MRI, not inferior, with good image quality | [@prime2025] abstract | 24 Dec | new
- Breast: the edition is called "ACR BI-RADS v2025", not "6th edition"; it replaces the 2013 edition and covers abbreviated MRI protocols | [@acr2025birads] | 24 Dec | update
- Abbreviated breast MRI, 1444 women with dense breasts: invasive cancer 11.8 against 4.8 per 1000 with tomosynthesis; sensitivity 95.7 against 39.1 %, specificity 86.7 against 97.4 % | [@comstock2020] abstract | 24 Dec | new
- BRAID 2025, extra imaging in dense breasts, cancers per 1000: abbreviated MRI 17.4, contrast mammography 19.2, ultrasound 4.2 | [@braid2025] abstract | 24 Dec | new
- Liver: diagnostic CT/MRI LI-RADS is still v2018; treatment response and ultrasound surveillance are v2024 | [@acr2026lirads] | 24 Dec | ok
- Abbreviated liver MRI for cancer surveillance: sensitivity 94.6 against 51.4 % for ultrasound, one centre, interim result | [@gupta2026hcc] abstract | 24 Dec | new
- Whole-body MRI has reporting systems for prostate cancer, myeloma and screening; evidence for screening is limited | [@parillo2025] | 24 Dec | new
- Whole-body MRI in 2064 people without symptoms: 2.1 % had a finding of category 4 or higher | [@hu2024wbmri] abstract | 24 Dec | new

### Stroke

- WAKE-UP 2018: lesion on DWI but not on FLAIR allows thrombolysis at unknown onset; good outcome 53.3 against 41.8 %, symptomatic bleeding 2.0 against 0.4 % | [@wakeup2018] abstract | 24 Dec | new
- EXTEND 2019, 4.5 to 9 h with perfusion selection: 35.4 against 29.5 %; bleeding 6.2 against 0.9 % | [@extend2019] abstract | 24 Dec | new
- DEFUSE 3, thrombectomy at 6 to 16 h: core under 70 mL, ratio 1.8 or more, odds ratio 2.77 | [@defuse3] abstract | 24 Dec | new
- DAWN, 6 to 24 h: independent at 90 days 49 against 13 % | [@dawn2018] abstract | 24 Dec | new
- 2026 AHA/ASA guideline: DWI-FLAIR mismatch "can be useful" when onset is unknown; DWI-perfusion MRI is useful for thrombectomy selection at 6 to 24 h | [@aha2026stroke] | 24 Dec | a formal correction exists (10.1161/str.0000000000000530) and was not read: do not print recommendation classes

### ARIA (brain swelling or bleeding under amyloid antibodies): not in the old book

- Lecanemab, FDA 28 Aug 2025: MRI within one year before start, then before infusions 3, 5, 7 and 14. The scan before the 3rd is the new one | [@fda2025lecanemab] | 24 Dec | new
- Donanemab: baseline, then before infusions 2, 3, 4 and 7 | [@donanemab_label] | 24 Dec | new
- British recommendations of 2026 differ for lecanemab: before 1, 5, 7 and 14 (10.1136/jnnp-2025-336597, not in refs.bib) | 24 Dec | say "in the USA"
- ASNR gives a three-sequence imaging protocol | [@asnr2025aria] abstract | 24 Dec | for engineers: ARIA-H needs a T2*-sensitive sequence with the same settings at each visit

## 9. Low field: clinical evidence

- 64 mT found the infarct in 45 of 50 patients with ischaemic stroke (90 %), down to 4 mm | [@yuen2022] abstract | 24 Dec | new
- 0.05 T whole-body scanner on a wall outlet, no shielded room, deep learning removes interference | [@zhao2024] abstract | 24 Dec | new. Research system
- ARIA-E at 64 mT: 54 treated patients, sensitivity 100 %, specificity 93.1 %, only 7 positive scans, conference abstract | [@sorby2026aria] | 24 Dec | not enough to replace 1.5 or 3 T
- Multiple sclerosis at 64 mT: all cases found, but false positives occur (10.1111/jon.70005, abstract, not in refs.bib) | 24 Dec | new
- Two 2026 reviews of 11 studies each: small studies, high risk of bias, mostly one institution (10.3390/brainsci16080788; 10.1007/s10140-026-02558-z; not in refs.bib) | 24 Dec | ch49, ch77: add this limit
- Field-cycling MRI saw subacute stroke by T1 contrast at fields down to 0.2 mT; nine participants | [@fci2024stroke] abstract | 24 Dec | new

## 10. "Frontier of knowledge" boxes: one result, one honest sentence

1. **Many markers in one scan.** Multiplexed MRI maps many structural, metabolic and molecular markers of the whole brain; the university news page gives 22 markers in about 14 minutes [@mrx2026]. *Honest: one group; other centres have to repeat it.* (ch17, ch77)
2. **11.7 T in people.** First in vivo brain images: 0.2 x 0.2 x 1 mm in about 4 to 8 min; magnet 132 t [@boulant2024iseult]. *Honest: healthy volunteers, no proof yet of benefit for patients.* Old ch77 "tens of tons" undersells it. (ch11, ch77)
3. **14 T.** A high-temperature superconducting magnet is being wound; installation in Nijmegen is planned for 2027 [@radboud2026magnet14t]. *Honest: no image exists.* (ch10, ch77)
4. **Connectome 2.0.** 500 mT/m and 600 T/m/s in a head scanner [@huang2025connectome2]. *Honest: cell-size maps rest on tissue models, and nerve stimulation limits the use.* (ch17)
5. **NexGen 7 T.** 200 mT/m and 900 T/m/s, fMRI at 0.35 to 0.45 mm [@feinberg2023impulse]. *Honest: a research machine.* (ch17, ch77)
6. **Receive arrays at 10.5 T.** 63-channel arrays reach about 90 % of the ultimate central SNR at 7 T but only about 65 % at 10.5 T [@waks2024]. *Honest: more field alone does not give all the SNR.* (ch32, ch34)
7. **Direct imaging of nerve activity (DIANA).** The 2022 claim was not upheld: a 2024 study traced such signals to the sequence [@diana2024], and the original group wrote in 2025 that a neuronal reading is premature [@diana2025]. *Honest: a good example of how science corrects itself.* (ch17)
8. **Veins inside the cortex.** 0.35 mm, whole brain, 7 min at 7 T [@uq2026veins]. *Honest: read from a university news page; cite the paper before printing.* (ch17)
9. **Less gadolinium.** A four-gadolinium molecule gives the same visibility with 60 % less metal [@quanticns2026]. *Honest: not inferior is not the same as better.* (ch16, ch74)
10. **MRI at 0.2 mT.** Field cycling shows stroke by T1 changes that no fixed-field scanner sees [@fci2024stroke]. *Honest: nine people.* (ch12, ch77)
11. **MRI at the bedside for Alzheimer therapy.** 64 mT and ARIA-E [@sorby2026aria]. *Honest: seven positive scans.* (ch49, ch77)

- 7 T clinical use: first FDA clearance 12 October 2017 [@fda2017terra] | 24 Dec | ch77 2017: right

## 11. Contradictions between old chapters

Use section 1 to 4 to settle all of them.

| Quantity | Old values | Use |
|---|---|---|
| T1 white, 1.5 T | ch12 560; ch16, ch73 600; ch74 560 | 650 |
| T1 white, 3 T | ch74 729; others 830 to 850 | 840 |
| T1 grey, 1.5 T | ch12 1100; ch16 950; ch73 920 | 1100 |
| T1 grey, 3 T | ch12, ch73 1330; ch16 1300 and 1100 in one example | 1330 |
| T1 CSF | ch12 4000; ch16 3500 and 4300; ch73 3800 to 4500; ch74 3000 | 4300 |
| T2 CSF, 1.5 to 3 T | 1500, 2000, 1500 to 2200 | 2000 |
| T1 muscle, 1.5 / 3 T | ch12 1000 / 1400; ch16 870 / 1100; ch73 870 / 1400 | 980 / 1250 |
| T1 blood, 1.5 T | ch3 1500; ch12 1200 venous; ch16 1450; ch73 1440 | 1350 |
| T2 blood, 1.5 T | ch3 200; ch12 150 venous; ch16 250; ch73 290 | 250 arterial |
| T1 fat, 1.5 / 3 T | 260 / 380; 250 / 380; 250 / 370 | 290 / 380 |
| T2 white, 1.5 T | 80, 80, 70 | 80 |
| Fat shift, 1.5 / 3 / 7 T | 224 / 448; 220 / 440; 1020 | 217 / 434 / 1013 Hz |
| ADC of white matter | ch12, ch73 0.7; ch17 0.8 to 0.93 | 0.70e-3 mm2/s |
| Free water diffusion, 37 C | ch12 1.0; ch5, ch17 3.0 | 3.0e-3 mm2/s |
| ADC in acute stroke | ch73 0.4; ch74 0.5 | 0.5e-3 as an example |
| Blood conductivity, 128 MHz | ch37, ch73: 1.25 and 1.3 | 1.25 S/m |
| Connectome 2.0 against a clinical gradient | ch17 "about 12 times"; ch77 "more than six times" | give 500 mT/m and name the machine compared |

- The examples built on changed values must be computed again: ch74 T1 scaling from 560 ms, ch16 inversion example with grey 1100 ms, ch12 exercise on free water, ch13, ch45, ch60 and ch74 fat-shift examples

## 12. Old claims or references that could not be confirmed: delete

- "FDA restricted linear agents" (ch74). Several FDA addresses for the 2017 notice returned "not found". A hospital pharmacy page on the notice says that linear agents leave more gadolinium and that repeated scans should be kept to a minimum. Write only that
- "Free water at 37 C has 1.0e-3 mm2/s" (ch12): wrong, delete
- Fat permittivity near 6 beside whole-fat conductivity (ch37, ch73): delete
- Bone susceptibility: -11.3e-6 is the measured value; -8.86e-6 and fat -5.55e-6 are simulator inputs, never use them
- "2024 review" for [@lowfield2024review] (ch49): the paper is of 2025. The same for [@heliumfree2024review]; its entry already says to cite [@alenezi2025heliumfree]
- [@lowfield2024review], [@heliumfree2024review], [@clinical7t2024] and [@hyperfine_swoop] stand beside physics statements that they do not support. Cite the primary source from this file
- "T1 contrast vanishes at 64 mT" (ch12): too strong. Grey and white matter still differ (332 against 290 ms)

## 13. Not verified: do not write as fact

- T2 of brain tissue at 7 T as a number; blood T2 at 3 T (sources give 93 to 275 ms); muscle at 0.55 T; blood, liver and cartilage at 50 to 64 mT
- Saturation of iron, and permeability of steels: no source was opened for this file
- Normal range of myocardial extracellular volume; temperature coefficient of T1 in doped phantoms (ch60, "1 to 2 % per degree"); r1 of nickel chloride (ch60, 0.6)
- "Two thirds of the world lack MRI" (ch77): the source text was searched and the number was not found
- A new PI-RADS version for 2026 is announced, but only search results were seen
- [@stanisz2005t1t2]: only the abstract was opened, so no numbers are taken from it
- In refs.bib the year of [@messroghli2017] may show 2016 (publisher record); the consensus was published in volume 19, 2017
