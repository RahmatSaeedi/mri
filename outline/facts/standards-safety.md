# Facts: standards, regulation, safety (checked December 2026)

For chapters 27, 37, 54, 56-72, 75, 76.

How to read a line: `fact | source, year [@key] | opened | old book says`. The key gives title and URL in `references/refs.bib`. "MHRA" is [@mhra2026mri], the UK guideline of July 2026 (file v5-0-04).
Rules for writers:

- We have no copy of any IEC or ISO standard. State an IEC 60601-2-33 limit as "as given by MHRA 2026". Never quote or cite a clause number of a standard we did not open.
- A catalogue page proves only the edition and date, not a limit.
- `fda_mri_industry` supports no limit, fee or standard in the old text. Do not use it for them.

## 1. Editions

- IEC 60601-1: current is edition 3.2 (2005 + A1:2012 + A2:2020), published 2020-08-20 | IEC catalogue [@iec60601_1_2020] | 2026-12-24 | new (the amendments were not dated)
- IEC 60601-1 edition 4: still being written, not expected for several years | Intertek, 28 Sep 2026 [@intertek2026_60601ed4] | 2026-12-24 | new
- IEC 60601-2-33: current is edition 4.0, 2022-08-04; corrected version 2025-11 includes Interpretation Sheets 1 (2023) and 2 (2025); no amendment listed | IEC catalogue [@iec60601233ed4] | 2026-12-24 | ch 63, 37: "edition 3 (2010) + A1:2013 + A2:2015". Wrong.
- Main changes in edition 4: B0 hazard limit 0.9 mT; rules for the emergency field shut-down unit; coil heating tests; site-planning document; patient alert to operator; MR Conditional operating mode (MROC) for 1.5 T and 3 T, unless the maker excludes scanning of patients with MR Conditional devices; noise declaration inside the room | publisher preview, foreword [@iec60601_2_33_preview] | 2026-12-24 | new
- Interpretation Sheet 2 (2025): noise passes if 99 + rated hearing protection (dB) is above the measured hourly level; B0 disclosed to ±5 %; gradient amplitude and slew rate stated per single axis | [@iec60601_2_33_ish2] | 2026-12-24 | new
- IEC 60601-1-2 (EMC): edition 4.1 (2014 + A1:2020), 2020-09-01 | [@iec60601_1_2_2020] | 2026-12-24 | new
- IEC 60601-1-8 (alarms): 2006 + A1:2012 + A2:2020 consolidated | [@iec60601_1_8_2020] | 2026-12-24 | new
- IEC 62304 (software): edition 1.1 (2006 + A1:2015) is in force | [@iec62304_2015] | 2026-12-24 | same, edition not given
- IEC 62304 edition 2: not published. The draft replaces classes A/B/C by two process rigour levels. Sources disagree on the stage, so write only "under revision" | VDE, 22 Jul 2026 [@vde2026_62304] | 2026-12-24 | new
- IEC 62366-1 (usability): edition 1.1 (2015 + A1:2020), 2020-06-17 | [@iec62366_1_2020] | 2026-12-24 | new
- IEC 62353 (recurrent test): edition 2.0, 2014-09-04 | [@iec62353_2014] | 2026-12-24 | new
- IEC 61010-1 (lab equipment): edition 3.1 (2010 + A1:2016), 2017-01-10 | [@iec61010_1_2017] | 2026-12-24 | new
- IEC 62464-1 (MR image quality): edition 2.0, 2018-12-13, replaces 2007. Covers SNR, uniformity, slice thickness, 2-D geometric distortion, resolution, ghosting. Methods are tested on phantoms, not patients | [@iec62464_1_2018] | 2026-12-24 | ch 57-61: no edition
- ISO 14971 (risk): edition 3, 2019, confirmed 2025 | [@iso14971_2019] | 2026-12-24 | same
- ISO/TR 24971 (risk guidance): edition 2, 2020, marked for revision | [@iso24971_2020] | 2026-12-24 | new
- ISO 13485 (quality system): edition 3, 2016, confirmed 2025 | [@iso13485_2016] | 2026-12-24 | same
- ISO/TS 10974 (active implants): edition 2, 2018, valid; ISO/DIS 10974 is under development to replace it | [@iso10974_2018] | 2026-12-24 | ch 37: no edition
- ASTM F2503-26 marking (MR Safe / Conditional / Unsafe) | [@astm_f2503_26] | 2026-12-24 | ch 53, 63, 66: no edition
- ASTM F2052-26 displacement force; the title now also covers items other than medical devices | [@astm_f2052_26] | 2026-12-24 | no edition
- ASTM F2182-19e2 RF heating of passive implants | [@astm_f2182_19] | 2026-12-24 | no edition
- ASTM F2213-25 torque | [@astm_f2213_25] | 2026-12-24 | new
- ASTM F2119-24 image artifacts | [@astm_f2119_24] | 2026-12-24 | new
- NEMA MS list: MS 1 SNR; 2 distortion; 3 uniformity; 4 acoustic noise; 5 slice thickness; 6 single-channel coils; 8 SAR; 9 phased-array coils; 10 local SAR; 12 distortion mapping for special applications | FDA MR guidance, 2023 [@fda2023mr510k] | 2026-12-24 | ch 60, 61: "MS 9 = EPI stability". Wrong. Edition years: section 12.

## 2. Static field

- Patient, IEC 60601-2-33:2022: Normal Mode up to 3 T; First Level above 3 to 8 T; Second Level above 8 T | MHRA, App. 2 [@mhra2026mri] | 2026-12-24 | same
- Patient, ICNIRP 2009: up to 4 T normal, 4-8 T controlled, above 8 T experimental | [@icnirp2009mr] | 2026-12-24 | new
- Hazard line: **0.9 mT (9 G)**. Reason: devices such as pacemakers must withstand 1.0 ± 0.1 mT (ISO 14117) | MHRA, App. 2 [@mhra2026mri]; foreword [@iec60601_2_33_preview] | 2026-12-24 | ch 54, 63, 65: "5 G / 0.5 mT per FDA and IEC". Old value. Ch 66 has 0.9 mT with a wrong reason (magnet mode).
- FDA uses 0.9 mT for the controlled access area and accepts 0.5 mT as a more cautious choice | [@fda2023mr510k] | 2026-12-24 | ch 63: "FDA: 5 G"
- ACR uses 9 G as the edge of the MR environment; places above 9 G outside Zone IV are Zone III | ACR Manual, March 2026 [@acr2026mrsafety] | 2026-12-24 | ch 63: 5 G
- 0.5 mT is still in EU and UK law as a worker action level for active implants; 3 mT is the action level for projectile risk near sources above 100 mT | Directive 2013/35/EU, Annex II [@eu2013_35] | 2026-12-24 | new
- FDA "significant risk" study: above 8 T for ages over 1 month; above 4 T for newborns up to 1 month | FDA guidance, 2014 [@fda2014mrsigrisk] | 2026-12-24 | ch 63: "8 T for all ages". Not true for newborns.
- Workers, ICNIRP 2009: 2 T head and trunk, up to 8 T in controlled work, 8 T limbs; public 400 mT | [@icnirp2009static] | 2026-12-24 | new
- Workers, EU: 2 T normal, 8 T limbs, 8 T controlled conditions. Article 10 lets MRI for patients exceed the exposure limits under stated conditions | [@eu2013_35] | 2026-12-24 | new
- Movement near the magnet: patients moved into the bore, dB/dt not above 3 T/s; IEC gives workers the same 3 T/s; ICNIRP gives ΔB below 2 T, which controlled exposures may exceed | MHRA, App. 2 [@mhra2026mri] | 2026-12-24 | new

## 3. Gradients and nerve stimulation

- Mean stimulation threshold: dB/dt = 20 × (1 + 0.36/ts) T/s, ts in ms. Normal Mode 80 %, First Level 100 % | MHRA, App. 2 [@mhra2026mri] | 2026-12-24 | ch 63: same
- Axis weights AP 1.0, LR 0.8, HF 0.7, added as root-sum-square. The maker may measure volunteers instead | MHRA, App. 2 [@mhra2026mri] | 2026-12-24 | new
- Second Level: MHRA section 3.3.2 says 120 %; its appendix says there is no direct limit. Do not print a Second Level value | [@mhra2026mri] | 2026-12-24 | new
- Cardiac limit: dB/dt < 20 / (1 − exp(−ts/3)) T/s, ts in ms, in every mode, all gradient units together, largest value on a cylinder of radius 20 cm; the same as E < 2 / (1 − exp(−ts/3)) V/m in the heart | IEC 60601-2-33 as quoted in Klein 2026 [@klein2026cardiac] and Klein 2022 [@klein2022pig], full texts; Klein 2022 gives 144 T/s at 0.45 ms | 2026-12-24 | MHRA 2026, Equation 2, prints a square root over the denominator: a misprint, it would give 54 T/s. Do not copy it.
- EU workers: internal field 1.1 V/m peak, 1 Hz to 3 kHz | [@eu2013_35] | 2026-12-24 | new

## 4. RF heating (SAR), average over 6 minutes, W/kg

| Mode | Whole body | Head | Partial body | Local head | Local trunk | Local limbs |
|---|---|---|---|---|---|---|
| Normal | 2 | 3.2 | 2 to 10 | 10 | 10 | 20 |
| First Level | 4 | 3.2 | 4 to 10 | 20 | 20 | 40 |
| Second Level | >4 | >3.2 | > First Level | >20 | >20 | >40 |

- The table above, IEC 60601-2-33:2022 | MHRA, App. 2 [@mhra2026mri] | 2026-12-24 | ch 63 First Level local "10 / 10 / 20". Wrong; ch 37 is right.
- Partial body: 10 − 8r (Normal), 10 − 6r (First Level); r = exposed mass / body mass | same | 2026-12-24 | new
- Local values: 10 g of tissue, local transmit coils | same | 2026-12-24 | new
- Any 10 s: not above 2 × the 6-minute limit | same | 2026-12-24 | new
- First Level whole body in a warm room: reduce 0.25 W/kg per °C above 25 °C, down to 2 W/kg | same | 2026-12-24 | ch 63: "limit falls", no number
- Core temperature rise, IEC: 0.7 °C Normal, 1.3 °C First Level. ICNIRP: 0.5 and 1 °C | MHRA, Table A2.6 [@mhra2026mri] | 2026-12-24 | ch 63, 37: 0.5 and 1 °C as IEC. (MHRA section 3.3 also prints 0.5 and 1; cite the table.)
- Local tissue maximum: head 38, trunk 39, limbs 40 °C, the same in Normal and First Level | MHRA, Table A2.6 | 2026-12-24 | ch 63: "39 Normal, 40 First Level". Wrong: it depends on the body part.
- B1+rms on the console is the highest 10 s average | MHRA [@mhra2026mri] | 2026-12-24 | new
- MROC peak B1+: body coil 30 µT at 1.5 T, 24 µT at 3 T; other volume coils 45 and 35 µT | MHRA, App. 2 [@mhra2026mri] | 2026-12-24 | new
- FDA significant risk: whole body above 4 W/kg over 15 min; head above 3.2 W/kg over 10 min. Averaging times differ from the 6 min of IEC | [@fda2014mrsigrisk] | 2026-12-24 | new
- ICNIRP 2020 whole body: 0.4 W/kg workers, 0.08 W/kg public, over 30 min | [@icnirp2020rf] | 2026-12-24 | new

## 5. Acoustic noise

- IEC: never above 140 dB(C) peak; not above 99 dB(A) hourly level at the ear with protection on | MHRA, App. 2 [@mhra2026mri] | 2026-12-24 | ch 63: 99 dB(A) is right
- MHRA advice for patients: offer protection above 80 dB(A), always wear it above 85 dB(A) | [@mhra2026mri] | 2026-12-24 | new
- Plugs plus muffs add only about 5 to 6 dB over the better one | [@mhra2026mri] | 2026-12-24 | ch 63 "+5 dB": fine
- UK workers: 80 lower action, 85 upper action, 87 dB(A) limit | [@mhra2026mri] | 2026-12-24 | new

## 6. Helium, oxygen, quench

- 1 litre of liquid helium gives about 754 litres of gas (the page says at 0 °C, but NIST densities give 699 at 0 °C and 750 at 20 °C: coordinator). Write "about 750 at 20 °C" | Air Products Safetygram 5 [@airproducts_helium] | 2026-12-24 | ch 54: 750; ch 65: 700 to 757
- Oxygen-deficient air: below 19.5 %; enriched: above 23.5 % | 29 CFR 1910.146 [@osha1910_146] | 2026-12-24 | same. This rule is for confined spaces; it is not an MRI rule.
- UK advice: room monitor required; 19.5 % is a suitable alarm level; check yearly; below 18 % may be dangerous | MHRA [@mhra2026mri] | 2026-12-24 | ch 65: same levels
- ODH fatality factor: zero above 18 % oxygen, 1e-7 at 18 %, rising to 1 at 8.8 % | SLAC, 2020, from Fermilab FESHM 4240 [@slac_odh] | 2026-12-24 | ch 65: 1e-4 to 1e-2 at 15-18 %, and 1e-3 at 17 % in the worked example. Far too high; redo the example. A log-linear line between the two points gives about 6e-7 at 17 % (our calculation).
- ODH classes by fatality rate per hour: 0 below 1e-7; 1 to 1e-5; 2 to 1e-3; 3 to 1e-1; 4 above | [@slac_odh] | 2026-12-24 | ch 65: same numbers. Name SLAC, not CERN.
- The notice at the emergency magnet-off button should state how long the field takes to fall to a safe level, for example 20 mT | MHRA [@mhra2026mri] | 2026-12-24 | new

## 7. Electrical safety

- Earth leakage, IEC 60601-1:2005, 8.7.3 d: **5 mA normal, 10 mA single fault**, for all types. Permanently installed equipment on a supply circuit of its own: **a higher value is allowed, no number given** | text of the standard, partial copy [@iec60601_1_2005] | 2026-12-24 | ch 64: same, right. Delta's "500 µA / 1 mA, and 5 / 10 mA if permanently installed" does not agree with the 2005 text (memory: it is the scheme of the second edition). Do not use it.
- Touch current, 8.7.3 c: 100 / 500 µA. Patient leakage a.c., table 3: B and BF 100 / 500 µA, CF 10 / 50 µA; d.c. 10 / 50 µA for all types. Total for several applied parts, a.c.: B and BF 500 / 1000 µA, CF 50 / 100 µA. Any leakage, any frequency: at most 10 mA | same | 2026-12-24 | same
- Single fault for earth leakage is one interrupted **supply** conductor. An open protective conductor counts for touch and patient current, except in permanently installed equipment | same, 8.1 b and 8.7.2 | 2026-12-24 | new
- Amendments: the limits as amended were **not opened**. The contents list of IEC TR 62348:2012 shows that amendment 1 changed 8.7.3 for current in a **functional** earth conductor. No source seen changes the values above. Amendment 2: nothing found, so write "2005 text".
- National versions may be stricter, for example in the United States (memory).

## 8. ACR phantom tests and quality control

- QC manual in force: 2015 edition. Technologist tests at least **weekly**; physicist survey yearly, gap up to 14 months | ACR article [@acr2025mriqc] | 2026-12-24 | ch 60: daily. More often than required.
- Phantoms: large 148 mm long, 190 mm diameter; medium 134 and 165 mm; filled with 10 mM NiCl2 and 75 mM NaCl | ACR guidance, 19 Oct 2022 [@acr2022phantom] | 2026-12-24 | medium phantom is new
- ACR series: T1 TR/TE 500/20 ms; T2 2000/80 ms, single echo since 2021 (double echo allowed); 11 slices, 5 mm thick, 5 mm gap; FOV 250 mm; matrix 256; no deep-learning reconstruction in the two ACR series (rule of the web page, 2023, clarified 6 Feb 2026, NOT in the 2022 guidance; not written for the two site series) | [@acr2022phantom] | 2026-12-24 | ch 60: double echo

Limits (source of every row: [@acr2022phantom], opened 2026-12-24):

| Test | Limit | Old book |
|---|---|---|
| Geometric accuracy | ±3 mm large, ±2 mm medium | ch 60: ±2 mm for large. Wrong. |
| High-contrast resolution | 1.0 mm or better | same |
| Slice thickness | 5.0 ± 0.7 mm; fails beyond ±1.0 mm | ch 59: ±0.7 only |
| Slice position | bar difference 5 mm or less; up to 7 mm accepted; the difference is twice the shift | ch 60: "5, newer 4". 4 mm is only advice for a good low-contrast score. |
| Uniformity, large, below 3 T | 87.5 % or more; fails below 85 % | ch 59, 60: 87.5 only |
| Uniformity, large, 3 T | 82 % or more; fails below 80 % | 82 only |
| Uniformity, medium | 90 % below 3 T; 85 % at 3 T | new |
| Ghosting | 3.0 % or less | ch 60: 2.5 %, and calls 3 % "stricter". Wrong. |
| Low contrast, spokes, below 1.5 T | 7 or more, both series | ch 60: 9 for everything below 3 T. Wrong. |
| Low contrast, 1.5 T to below 3 T | T1 30, T2 25 | same error |
| Low contrast, 3 T | 37, both series | ch 60 table and text disagree |

- ACR limits are for accreditation. A maker's acceptance limits are its own; NEMA methods set no pass limits and FDA sets none | [@fda2023mr510k] | 2026-12-24 | ch 68: "gradient linearity < 2 % (ACR)". ACR has no such limit.
- ACR advises ferromagnetic detectors as an addition to screening, never a replacement | [@acr2026mrsafety] | 2026-12-24 | ch 66: "engineering-control layer"

## 9. United States

- MRI: 21 CFR 892.1000, class II, 510(k) route | [@ecfr892_1000] | 2026-12-24 | same
- Product codes: LNH imaging system; LNI spectroscopy system; MOS specialty coil; OIM disposable kit (exempt); SJY low-field portable MR (new) | openFDA [@openfda892_1000] | 2026-12-24 | ch 75: LNI "special organ MR". Wrong; SJY missing.
- Image-processing software QIH is 21 CFR 892.2050, class II | openFDA record, same service | 2026-12-24 | ch 75: "regulation varies"
- First SJY clearance: K260616 (Multiwave MGNTQv0), received 25 Feb 2026, cleared 16 Nov 2026; the only SJY record on the day we looked | [@fda2026k260616] | 2026-12-24 | new
- Predicate example: Hyperfine Swoop K262622 used K253489. Field 63.3 ± 2.0 mT, predicate 64.9 mT nominal | [@fda2026k262622] | 2026-12-24 | new
- FY2027 fees (1 Oct 2026 to 30 Sep 2027): 510(k) $28,653, small business $7,163; De Novo $191,020 / $47,755; PMA $636,732 / $159,183; 513(g) $8,596 / $4,298 | Federal Register 2026-15335 [@fda2026mdufafees] | 2026-12-24 | ch 75: $24,335 / $6,084; PMA about $540,000
- Small business: receipts up to $100 million; get the decision at least 60 days before | [@fda2026mdufafees] | 2026-12-24 | new
- 510(k) time, radiological office, FY2025: average 149.8 days (FDA 77.9, applicant 71.9); 80 % done in 231 days. All of CDRH: 141.2 days | MDUFA report to 30 Jun 2026 [@fda2026mdufaperf] | 2026-12-24 | ch 75: 210 days from a model. Use the measured value.
- FDA goal: 95 % decided within 90 FDA days. FDA days exclude time waiting for the applicant | [@fda2026mdufaperf] | 2026-12-24 | same goal
- QMSR in force since 2 Feb 2026. 21 CFR 820 now refers to ISO 13485:2016. Sections 820.20 to 820.30 are reserved, so design control is ISO 13485 clause 7.3 | [@fda2026qmsr] | 2026-12-24 | ch 56, 61: cite 820.30. Outdated.
- AI change plan (PCCP) guidance: current final version August 2025 | [@fda2025pccp] | 2026-12-24 | ch 61, 75: December 2024
- AI lifecycle guidance (draft of January 2025): still a draft in October 2026 | [@raps2026fdaagenda] | 2026-12-24 | new
- Cyber devices: section 524B in effect since 29 March 2023; current guidance February 2026 | [@fda2026cyber] | 2026-12-24 | ch 75: date right, guidance old
- Manufacturer event reports: 30 calendar days; 5 work days in special cases | 21 CFR 803 [@fda2024mdr803] | 2026-12-24 | new

## 10. European Union

- MRI scanner: class IIa under Rule 10 | MDCG 2021-24 Rev.1, April 2026 [@mdcg2021_24] | 2026-12-24 | ch 75: same; now has a source
- Old-directive devices: 31 Dec 2027 for class III and implantable IIb; 31 Dec 2028 for other IIb, IIa and lower. Needs an application by 26 May 2024 and a contract by 26 Sep 2024 | HPRA [@hpra_mdr_transition] | 2026-12-24 | ch 56: same dates
- EUDAMED: four modules mandatory since 28 May 2026 | European Commission [@ec2026eudamed] | 2026-12-24 | ch 75: "not mandatory"
- EUDAMED vigilance module: not mandatory before 2028 | Emergo, 2026 [@emergo2026vigilance] | 2026-12-24 | ch 75: 2025-26
- MDR reform (proposal of 16 Dec 2025): Parliament voted its position on 16 Dec 2026; talks with the Council follow. **Not law** | [@ep2026mdrreform] | 2026-12-24 | new
- AI Act, high-risk AI inside medical devices: applies from 2 Aug 2028; Annex III systems from 2 Dec 2027 | Regulation (EU) 2026/1744 [@eu2026_1744] | 2026-12-24 | new

## 11. Iran, Afghanistan, contrast agents, accidents

- Iran, 1394 (2015) regulation: registration needed for production (Art. 32) and import (Arts 47-50); used equipment may not be imported (56); after-sales service (62); recall duty (78) | full text [@iran1394devices] | 2026-12-24 | ch 75: general. See the warning in section 12.
- Iran, 23 Tir 1398 (2019): Cabinet regulation on the list of medical goods and their standards | [@iran1398standards] | 2026-12-24 | new
- Afghanistan: Official Gazette 916 (2007); an importer needs an activity licence and an import permit from the pharmacy affairs directorate of the health ministry | WTO record [@wto_afg_import] | 2026-12-24 | new
- EMA 2017: gadodiamide, gadopentetate (i.v.) and gadoversetamide suspended; gadoxetate and gadobenate for liver only; macrocyclic agents stay, at the lowest dose. No harm shown from gadolinium kept in the brain | [@ema2017gbca] | 2026-12-24 | ch 74: "from about 2017", no decision named
- FDA reports 2008-2017: 1568 received, 1548 analysed; thermal 59 %, mechanical 11 %, projectile 9 %, acoustic 6 % | Delfino 2019 [@delfino2019] | 2026-12-24 | new. These are shares of reports, not risk per scan.
- Burns are the MRI incident most often reported in the UK | MHRA [@mhra2026mri] | 2026-12-24 | new
- 2001, Westchester Medical Center, New York: an oxygen cylinder pulled into the magnet killed a 6-year-old | CBS News [@cbs2001mri]; MHRA lists it | 2026-12-24 | ch 63: no source
- July 2025, Westbury, New York: a 61-year-old with a heavy metal neck chain entered the room without permission and died | BBC, quoting police [@bbc2025mri] | 2026-12-24 | new
- Philips Panorama 1.0T HFO, Nov 2023, FDA Class I recall Z-0505-2024: helium pressure may burst the magnet in a quench if the vent is blocked; one explosion in 22 years, no injury; 150 units in the US, 192 elsewhere | [@fda2023panorama] | 2026-12-24 | new
- GE magnet rundown unit, Feb 2015: at some sites it was not connected, so the emergency button would not quench | Medsafe [@medsafe_ge_mru] | 2026-12-24 | new
- GE SIGNA Premier, Feb 2026, Class II recall Z-1767-2026: steel instead of brass fittings at the rear of the magnet, a danger to service staff | [@fda2026signapremier] | 2026-12-24 | new

No official investigation report of a fatal accident could be opened. Describe these cases as reported by press or regulator.

## 12. Old claims or references that could not be confirmed: delete

- Every use of `fda_mri_industry` as source for a limit, fee, date or standard (about 30 chapters).
- Ch 63: "First Level was 4 T until amendment A2:2015 raised it to 8 T for all ages".
- Ch 65: fatality-factor table for 10-15 % and 15-18 % oxygen; CERN as source; NFPA labels and any NFPA 99 or 70E clause.
- Ch 64: 2.5 mm and 4 mm clearance and creepage values; any IEC 62353 pass limit. No openable source.
- Ch 66: ACR "moved to FMDS as an engineering-control layer"; ACR collecting incident data through MAUDE.
- Ch 68: "gradient linearity < 2 %, ACR criterion".
- Ch 60, 61: NEMA MS 9 as EPI stability; daily ACR phantom test as a requirement.
- Ch 75: Iran "class B or C for MRI" and IRC code details. No official text opened gives the class.
- Ch 75: PSUR every 2 years and vigilance 2 / 10 / 15 days. Not checked: MDR text did not open. Confirm in Regulation (EU) 2017/745 or delete.
- Ch 37: IEC 62704-1 without edition. Not checked.
- NEMA MS edition years: the NEMA pages did not open. Give the number and title only.
- FDA boxed warning on NSF, the eGFR 30 limit, ACR agent groups I to III: not opened. Do not print from memory.
- Iran, 1397 regulation on activity in medical equipment: seen only in search results, and may replace the 1394 text above. Before printing any Iranian article number, check it with IMED.

## 13. Contradictions between old chapters

- Local SAR, First Level: ch 63 (10 / 10 / 20) against ch 37 (20 / 20 / 40). Use ch 37.
- Hazard line: ch 54, 63, 65 (5 G) against ch 66 (9 G). Use 9 G = 0.9 mT; mention 5 G as the older line, still in EU worker law.
- IEC 60601-2-33: ch 37, 63 (edition 3) against ch 66 (edition 4). Use edition 4.
- Helium expansion: ch 54 (750) against ch 65 (700 to 757). Use about 750.
- Ghosting inside ch 60: 2.5 % against 3 %. Use 3.0 %.
- Low contrast inside ch 60: 9 spokes in the table against 37 at 3 T in the text. Use the table in section 8.
- Geometry: ch 60 (±2 mm) against ch 68 (< 2 %). Use ±3 mm for the large phantom.
- 510(k) time inside ch 75: 3 to 6 months against 210 days. Use the measured average of about 150 days.
- Who sets image limits: ch 60 mixes ACR, NEMA and maker limits. ACR: accreditation. NEMA: methods. Maker: specification.
