# Appendices C and D: log of the rewrite (24 December 2026)

Files: `appendices/C-reference-tables.qmd`, `appendices/D-tools-software.qmd`, `companion/appC/` (check program and test).
The old text is unchanged in `_first_draft/appendices/`.

## Appendix C: numbers and statements of the old text that were wrong

| Old | New | Basis |
|---|---|---|
| Water-fat 3.5 ppm; 224 and 448 Hz | 3.4 ppm; 217, 434, 1013 Hz (range 3.3 to 3.5 stated) | ch 11 |
| First-Level local SAR 10/10/20 W/kg | 20 head and trunk, 40 limbs | MHRA 2026, ch 37 |
| T2 never above T1 | general limit T2 ≤ 2 T1; T2 ≤ T1 in tissue | ch 12 |
| 1/T2' about γΔB0 | half-width form for a Lorentzian distribution | ch 12 |
| T1 white 560/830/1100, CSF 4000, muscle 1010/1420, liver 580, fat 260/370, blood 1440 with T2 290 and 275; others | tables of ch 12 | ch 12 |
| Nuclei: 40.078, 11.262, 17.235, 11.777 (two kinds of list mixed); 1H 99.98 %; sign hidden | IUPAC 2001 frequency ratios × 42.5775; 99.99 %; signs shown | Harris 2001 |
| Constants without the year of the list | CODATA 2022, exact or measured marked | NIST |
| Room temperature 300 K | 293 K | the chapters |
| "SNR grows faster than B0", "SAR goes with B0 squared" without conditions | conditions given | ch 32, 14 |
| Clinical gradient "30–80 / 150–200"; Connectome 2.0 called a head insert | removed; the two designs of the book are listed | ch 29 |
| Second-Level column | removed: no numbers of the standard seen | ch 63 |

Removed: proofs and repeated explanations; old terms; 23 references to labels that no longer exist.
Added: letters with several meanings, 2H, 3He and 129Xe, a condition and a lesson for every formula, limits, helium,
materials, the two machines, five worked examples.

## Appendix D: wrong or removed

- PyPulseq: AGPL, `imr-framework` -> MIT since 1.5.0.post1 (earlier releases AGPL), repository `pulseq/pypulseq`.
- MaRCoS: GPL -> MIT. BART: main repository is on Codeberg, the GitHub one is archived.
- OCRA1 gradient board "18/20 bit" -> removed, licence and state of the board not found.
- "OCRA 2018", the Red Pitaya description, a duplicated Siemens entry: removed. Firmware is now سفت‌افزار.
- Removed because no finished chapter uses them: CuPy, Numba, PyTorch, MONAI, magpylib, MRIReco, Tyger and others; the
  colophon section.

## Sources opened on 24 December 2026

NIST CODATA 2022 ASCII table; Harris 2001 (copy at princeton.edu); GitHub API and licence files, PyPI pages; Codeberg
(BART); gmsh.info; getdp.info; kicad.org; Pulseq `specification.tex` (1.5.2, marked draft); fastmri.med.nyu.edu;
gitlab.com/osii; opensourceimaging.org; shimming-toolbox.org; itis.swiss.

## Not checked

- FEMM: page refused (406); the text says so, no licence given.
- Elmer: licence page refused (403), licence taken from the repository. Zenodo refused (403).
- IT'IS database: terms of use not found; the table tells the reader to look.
- PyOpenCL: version used in ch 48 not recorded.
- IEC 60601-2-33: text not seen; values quoted from the MHRA guide.
- Except for the packages of the book, and FINUFFT and SigPy (ch 44), no tool was run.
- Measured inputs (relaxation times, conductivity, susceptibility, contraction) are copied from the chapters; their own
  papers were not opened again.

## Differences between finished chapters (not changed)

1. **Local SAR, scope.** `chapters/63/_63-e-limits.qmd:21` (caption) states that local SAR applies to local transmit
   coils only; `chapters/37/_37-b-averages.qmd:40` says the guide itself is not consistent and leaves it open. The
   appendix follows ch 37.
2. **Word for a software licence.** «مجوز» in `chapters/19/_19-j-public.qmd:13` and `chapters/28/_28-j-software.qmd:22,32`;
   «پروانه» in `chapters/40/_40-d-open.qmd` and the glossary.
3. **Condition of μ0σd²/π².** `chapters/08/_08-z-closing.qmd:17`: field arrives from both sides;
   `chapters/28/_28-z-closing.qmd:24`: field changes on one side. Same formula, opposite conditions in words. Left out of
   the appendix.
4. **Helium loss with the cooler off.** 45 litres a day in `chapters/10/_10-m-examples.qmd` (maker's 3 % of 1500 L),
   98 litres in `chapters/25/_25-z-closing.qmd:115` (our design); the 4 K load is 0.49 W and 0.96 W in the same two
   chapters. `chapters/25/_25-j-hold.qmd:71` compares the two losses. Not in the appendix.
5. **Elmer version.** `chapters/28/_28-j-software.qmd:26` gives 26.2; 26.2.1 (July 2026) is current. Not an error.
6. **23Na receptivity.** 0.093 in `chapters/11/_11-a-moment.qmd:53`, 0.0927 here: rounding only.
7. **Effective length r of the gradient.** 0.34 m (`chapters/15/_15-f-nerve.qmd:40`) and 0.363 m
   (`chapters/63/_63-f-nerve.qmd:40`): different quantities, explained in ch 63 line 57.
