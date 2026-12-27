# Facts: hardware and software (state of December 2026)

For the writers of chapters 14 to 19, 28 to 49, 51, 52, 55, 57.
Line format: statement | source [@key in references/refs.bib, or URL] | date opened | old chapter value, or "new".
All pages were opened on 2026-12-24 ("24 Dec"). "Maker" = the maker's own claim. "Record only" = only the bibliographic record or abstract was opened: cite the paper for its subject, take no numbers from it.
"chNN:LLL" = line in `_first_draft/chapters`. Versions change monthly: print a version with its date, or leave it out. The old chapters were searched for names and numbers, not read line by line.
Swoop, low-helium magnets, 5 T and 7 T systems: see `magnets-systems.md`. Clearance rules: see `standards-safety.md`.

## 1. Gradient systems (ch 15, 17, 29, 30, 31)

- Connectome 2.0 (3 T, head): 500 mT/m, 600 T/m/s per axis | [@huang2025connectome2] | 24 Dec | numbers right; the reference has the wrong first author, see section 14
- Connectome 2.0 drive: two amplifiers per axis, 1,200 A peak, 2,250 V; sensitivity 0.42 mT/m/A | same, Table 1 | 24 Dec | ch31:781 "> 1500 A": wrong
- Connectome 2.0 coil: three layers, inner diameter 44 cm, outer 81 cm, length 160 cm; patient bore 40 cm at isocentre; receive arrays of 72 channels (in vivo) and 64 (ex vivo) | same | 24 Dec | new
- Connectome 1.0: 300 mT/m, 200 T/m/s, four amplifiers per axis, 900 A, 2,250 V, 0.34 mT/m/A, bore 56 cm | same | 24 Dec | new
- MAGNUS research coil (GE, head, 42 cm inner diameter): 200 mT/m and 500 T/m/s with a 1 MVA driver per axis; 300 mT/m and 730 T/m/s with 2 MVA | [@foo2018magnus] | 24 Dec | ch15:710, ch30:856, ch31:772 give 200/500 without saying that it is the research design with a small driver
- MAGNUS journal paper: Foo et al., Magn Reson Med 2020;83(6):2356-2369 | [@foo2020magnus] (record only) | 24 Dec | new
- SIGNA MAGNUS (product, 3 T, head only): 300 mT/m, 750 T/m/s; bore 74 cm at the entry, 37 cm at isocentre; FDA K241242, decision 17 Oct 2024 | [@fda2024k241242] | 24 Dec | ch29:619, 626 right
- SIGNA MAGNUS driver: 930 A, 2,150 V, about 2 MVA per axis | [@ge2025signapulse] (maker) | 24 Dec | new
- EPI echo spacing: 340-370 us on MAGNUS, about 600-800 us on a whole-body scanner | same (maker) | 24 Dec | new
- A whole-body scanner needs 1-2 MVA per axis for 40-80 mT/m; a whole-body 300 mT/m coil would need about 8 MVA per axis | same (maker estimate) | 24 Dec | new; good example for ch29 and ch31
- Impulse, 7 T head gradient coil (Feinberg et al. 2023): 200 mT/m, 900 T/m/s; 1,200 A, 2,250 V; inner diameter 60 cm narrowing to 44 cm; 1,060 kg | [@feinberg2023impulse] | 24 Dec | new. In ch31:544 "impulse" means impulse response (GIRF), not this coil
- Same scanner: 128-channel receiver, 64- and 96-channel arrays; the paper compares with a conventional 7 T gradient of 80 mT/m, 200 T/m/s | same | 24 Dec | new
- Magnetom Cima.X, whole-body 3 T: 200 mT/m and 200 T/m/s | [@siemens2024cimax] (maker) | 24 Dec | ch31 table stops at 40-80 mT/m for clinical whole-body systems: now incomplete
- Cima.X clearance: K231587, 18 Dec 2023; Cima.X Fit: K232765, 29 Feb 2024 | [@openfda510k] | 24 Dec | new
- SIGNA Bolt, whole-body 3 T, 70 cm bore: 80 mT/m and 200 T/m/s, or 65 mT/m and 200 T/m/s; K253780, 6 Feb 2026 | [@fda2026k253780] | 24 Dec | new
- uMR Ultra, whole-body 3 T: 100 mT/m, 200 T/m/s; K243547, 17 July 2025 | [@fda2025k243547] | 24 Dec | new
- uMR Jupiter, whole-body 5 T: 120 mT/m, 200 T/m/s, proton frequency 210.794 MHz; K250246, 5 Aug 2025 | [@fda2025k250246] | 24 Dec | new
- Safe wording for clinical whole-body scanners: usually 40-80 mT/m at up to 200 T/m/s; the strongest cleared one reaches 200 mT/m | the lines above | 24 Dec | ch15 and ch29 "about 40 mT/m"

## 2. Gradient amplifiers, SiC and GaN (ch 31)

- SiC prototype (GE, 2016): two cascaded H-bridges with 1,700 V SiC MOSFETs, 31.25 kHz per module, 125 kHz output ripple, efficiency about 99.5 % | [@wang2016sic] | 24 Dec | ch31 "SiC at 50-100 kHz": no source found
- SiC prototype (GE, 2018): 1,300 A peak, 300 A RMS, more than 3.5 MVA peak, 31.25 kHz; power-stage loss half of the predicted silicon version; volunteer scan on a 3 T system | [@wang2018sic] | 24 Dec | new
- The papers on Connectome 2.0 and MAGNUS that were opened give voltage and current but do not name the switch material | [@huang2025connectome2], [@ge2025signapulse] | 24 Dec | ch31 says both rely on multi-kV SiC: delete
- GaN gradient amplifier for low field (2024): H-bridge, under 80 USD, 120 V, 15 A DC, 150 kHz bandwidth | [@bolding2024gan] (abstract) | 24 Dec | new; good example for ch31 and ch39
- eGaN gradient amplifier (2025): switching frequency set near, but not at, the Larmor frequency to keep noise out of the image | [@bolding2025egan] (abstract) | 24 Dec | new
- GPA-FHDO (open gradient board with linear output stage): four channels, +/-10 A, 16-bit DAC80504, about 100 kS/s per channel with four channels in parallel; reads back the current; boards under 400 USD | [@marcos2023] | 24 Dec | ch31, ch40: use these values

## 3. RF power parts (ch 35)

- NXP is withdrawing its RF power line. Notice 202603037DN (31 Mar 2026) covers about 60 parts, among them MRFX1K80H, MRF1K50H, MRF300AN and MRF101AN: last order 30 Sep 2026, last delivery 30 Sep 2027, no replacement named | [@nxp2026pcn] | 24 Dec | ch35:270 recommends NXP parts: they can no longer be ordered from NXP
- NXP also closes its GaN fab in Chandler; last GaN wafers in the first quarter of 2027 | [@altium2026rfpower] | 24 Dec | new
- Skyworks completed its purchase of Qorvo in early October 2026; MACOM runs the former Wolfspeed GaN-on-SiC RF fab | same | 24 Dec | new
- Ampleon BLF188XR (LDMOS, 50 V, 1,400 W, up to 600 MHz): transferred from Ampleon to Flip Electronics, a supplier of parts at end of life | [@ampleon_blf188xr] | 24 Dec | ch35:270 "NXP/Ampleon BLF": do not recommend for a new design
- Ampleon ART2K0FE: LDMOS, 2,000 W, 1-400 MHz, up to 65 V; listed as a current product. Covers 64 and 128 MHz | [@ampleon_art2k0fe] | 24 Dec | ch35 "LDMOS 50 V, some GaN 65 V": 65 V LDMOS exists too
- RF transmitter of a current 3 T scanner (SIGNA Bolt): 36 kW peak; the 30 kW in the same document belongs to the older predicate device | [@fda2026k253780] | 24 Dec | use as a check on the power estimate in ch35
- Advice for writers: teach selection by voltage, power, gain, ruggedness and thermal resistance. Name a part only as a dated example | derived from the lines above | 24 Dec | ch35:270

## 4. Preamplifiers, diodes, converters, digital chips (ch 34, 36, 38, 40)

- Mini-Circuits SAV-541+: pHEMT, 45-6,000 MHz, SOT-343, listed by the maker | [@minicircuits_sav541] | 24 Dec | ch34:472 names the ATF family; see section 12
- WanTcom low-noise amplifiers for MRI are sold through Richardson RFPD (news of 23 Aug 2017). Present stock not confirmed | https://www.electronicdesign.com/technologies/test-measurement/article/21207675/ | 24 Dec | new; do not say "available"
- PIN diodes: the old text names no part numbers, so there was nothing to test | - | 24 Dec | -
- OCRA1 gradient board: four 18-bit DACs (AD5781 family), one SPI bus each, clock up to 35 MHz, about 400 kS/s; +/-10 V single-ended or +/-20 V differential; no power stage | [@marcos2023], [@ocra1_2020] | 24 Dec | ch40:312, 321 "or 20-bit AD5791": delete
- AMD Zynq UltraScale+ RFSoC, converters per chip: Gen 1: 8 ADCs at 4.096 GS/s or 16 at 2.058 GS/s, with 8 or 16 DACs at 6.554 GS/s; Gen 3: 8 ADCs at 5.0 GS/s or 16 at 2.5 GS/s, with 8 or 16 DACs at 9.85 GS/s | [@amd_rfsoc] | 24 Dec | ch36:950 "tens of ADCs": wrong, 16 at most; ch38:748 "about 5 GS/s ADC, 10 GS/s DAC": right for Gen 3 with 8 ADCs
- AMD Versal RF series: 14-bit converters, ADC at 8 or 32 GS/s, DAC up to 16 GS/s, input up to 18 GHz | [@amd_versalrf] | 24 Dec | new; far more than MRI needs
- No peer-reviewed MRI console built on RFSoC was found in this search | search only | 24 Dec | ch36, ch38: write "possible", not "used"

## 5. Red Pitaya (ch 26, 36, 38, 39, 40, 42)

- SDRlab 122-16 (the board for MaRCoS): two 16-bit ADCs and two 14-bit DACs at 122.88 MS/s, Zynq 7020, 512 MB RAM, 50 ohm, AC-coupled | [@redpitaya_sdrlab] | 24 Dec | ch36:948 "STEMlab 122.88-14, 14-bit ADC": wrong name and wrong ADC
- SDRlab 122-16 bandwidth: input 300 kHz to 550 MHz (undersampling above 61 MHz), output 300 kHz to 60 MHz; full scale 0.5 Vpp | [@redpitaya_compare] | 24 Dec | ch40 "0.3-60 MHz input": that is the output range
- STEMlab 125-14 (original): two 14-bit ADCs and two 14-bit DACs at 125 MS/s, DC to 60 MHz, Zynq 7010, 512 MB RAM | same | 24 Dec | ch40 "DC-50 MHz"
- The original STEMlab 125-14 line was to be phased out by the end of 2026 and replaced by Gen 2 boards; the Low Noise and External Clock kits stopped in December 2025 | [@redpitaya2025gen2] (maker) | 24 Dec | ch40 presents the original board as current
- STEMlab 125-14 PRO Z7020 Gen 2 starter kit: 899 EUR; PRO Gen 2 starter kit: 649 EUR (maker's notice, 2025) | [@redpitaya2025eol] | 24 Dec | replace old prices or drop them
- The Gen 2 plan covers only the 125-14 line. No end-of-life notice for SDRlab 122-16 was found; not proof that it stays | [@redpitaya2025gen2] | 24 Dec | new

## 6. Open consoles (ch 36, 38, 39, 40, 42, 55)

- MaRCoS = MAgnetic Resonance COntrol System: SDRlab 122-16, 122.88 MHz clock, ADC LTC2185, DAC AD9767, 50 MHz analogue bandwidth; pulse jitter below 1 ns | [@marcos2023] | 24 Dec | ch38, ch39 "125 MS/s": wrong
- MaRCoS cost: about 1,000 USD for SDRlab plus gradient board | same (paper written 2022) | 24 Dec | give the year with the price
- MaRCoS limit: sequence plus acquired data must fit in about 500 MB of server memory | same | 24 Dec | new
- MaRCoS code: gateware renamed from flocra to marga; client, server and marga last changed 13 Apr 2026; licence MIT | https://github.com/vnegnev/marcos_client | 24 Dec | say marga, not flocra
- MaRGE, graphical program for MaRCoS: MIT, changed 3 Dec 2026 | https://github.com/josalggui/MaRGE | 24 Dec | new
- flocra-pulseq, the converter used in ch42: last change 1 June 2021, written before format 1.4.1 and 1.5; it does not read [VERSION] | https://github.com/stockmann-lab/flocra-pulseq | 24 Dec | ch42 feeds it files of a newer format: not safe
- OCRA: active (changed 6 May 2026), GPL-3.0; repository from 2017 | https://github.com/OpenMRI/ocra | 24 Dec | "OCRA 2018" in the old text: say 2017 for the code
- Nexus console (Schote et al. 2025): 4 transmit and 8 receive channels, Spectrum PCIe cards (16-bit, 40 MS/s), Python, reads Pulseq, writes ISMRMRD, below 12,000 EUR | [@schote2025nexus] | 24 Dec | new; second open route besides Red Pitaya
- OSI2 ONE: 50 mT, bore about 30 cm, about 150 kg, 230 V/16 A; material 25,000-60,000 EUR; hardware licence CERN-OHL-W, software mostly GPL-3.0 | [@osii_one] | 24 Dec | check the cost in ch55
- MRI4ALL hackathon (Oct 2023): more than 50 volunteers, one week on site after weeks of remote preparation; first images came after a two-week break | https://cai2r.net | 24 Dec | ch36, ch38, ch55 "complete scanner and image in a few days": overstated

## 7. Pulseq file format (ch 19, 41, 42)

- Versions: 1.4.0 (July 2021), 1.4.1 (Feb 2023), 1.5.0 (Feb 2025), 1.5.1 (Aug 2025), 1.5.2 (Apr 2026); licence MIT | [@pulseqspec] | 24 Dec | ch42 treats 1.4 as current
- [TRAP]: rise, flat, fall and delay are in microseconds. Only the ADC dwell is in nanoseconds | same | 24 Dec | ch42 near line 104 says nanoseconds, and writes 100000 for 100 us: wrong by a factor of 1000
- [RF] from 1.5.0: id amp mag_id phase_id time_id center delay freq_ppm phase_ppm freq_off phase_off use (center and delay in us) | same | 24 Dec | ch42 table is the 1.4 form
- [GRADIENTS] from 1.5.0: id amp first last shape_id time_id delay | same | 24 Dec | ch42
- [ADC] from 1.5.0: id num dwell(ns) delay(us) freq_ppm phase_ppm freq phase phase_shape_id | same | 24 Dec | ch42
- [BLOCKS]: id dur rf gx gy gz adc ext; dur counts BlockDurationRaster units | same | 24 Dec | same as in 1.4
- Four raster times must be in [DEFINITIONS] (RF, gradient, ADC, block) | same | 24 Dec | check ch42
- Extensions: soft delays from 1.5.0; rotation (as a unit quaternion), RF shimming and RequiredExtensions from 1.5.1 | same | 24 Dec | ch42 describes rotation as a 3x3 matrix: wrong
- Unknown extension: the interpreter must detect it and may ignore it; if it is listed as required, it must stop with an error | same | 24 Dec | new
- Shapes: derivative, then run-length coding. A shape is uncompressed when the number of stored values equals num_samples; there is no flag | same | 24 Dec | ch42 says a flag at the start: wrong
- Interpreters named by the PyPulseq project: Siemens, GE, Bruker, Philips | [@pypulseq2026] | 24 Dec | check vendor lists
- Pulseq paper: Layton et al., Magn Reson Med 2017;77:1544-1552 | [@layton2017pulseq] (record only) | 24 Dec | add; the old text cites only the web page

## 8. PyPulseq (ch 19, 42)

- Version 1.5.0.post2, 24 Nov 2026; Python 3.10 or later; writes format 1.5.0; the 1.5.1 features are not yet supported | [@pypulseq2026] | 24 Dec | update install notes
- Licence MIT since 1.5.0.post1 (29 Jan 2026), AGPL-3.0 before; repository now pulseq/pypulseq | same | 24 Dec | old address imr-framework
- Paper: Ravi et al., JOSS 2019;4(42):1725 | [@ravi2019pypulseq] (record only) | 24 Dec | add
- make_sinc_pulse returns the slice gradients only with return_gz=True | installed package, signatures inspected | 24 Dec | use in all code
- RF functions take use='excitation', 'refocusing', 'inversion', 'saturation', 'preparation', 'other' or 'undefined'; default 'undefined' | same | 24 Dec | set it always: k-space calculation needs it
- check_timing() returns (bool, list of objects). The list items are not strings | same | 24 Dec | ch42 joins them with "\n".join(...): fails when there is an error
- write(name, create_signature=True, remove_duplicates=True, check_timing=True, v141_compat=False) | same | 24 Dec | v141_compat=True for older interpreters
- calculate_kspace() returns five values; test_report() returns a string; test_report_dict() is new; calculate_pns(hardware) exists | same | 24 Dec | names in the old code are right
- make_label(label, type, value); make_soft_delay and calc_rf_center exist; make_sigpy_pulse needs the sigpy extra | same | 24 Dec | -

Old code, run with PyPulseq 1.5.0.post2 on 24 Dec:
- ch19 GRE: FAILS. 256 raster errors; block lengths of 3.795 ms and 8.795 ms are not multiples of 10 us, and write() stops with an AssertionError. Round every delay to block_duration_raster.
- ch42 GRE: runs. 768 blocks, 6.4 s, TE 9.99 ms (10 asked), TR 50 ms, flip 15 degrees. Peak per axis 49.97 mT/m and 119 T/m/s; vector sum 67.2 mT/m and 205 T/m/s. State both.
- ch42 FID: runs, with a warning that the RF delay is raised to the 100 us dead time. The file header says 1.5.0.
- ch42 MaRCoS part (lines 607, 648, 662): will fail. The flocra-pulseq PSInterpreter has no adc_pad and no orientation argument; it wants grad_max in Hz/m (old code gives T/m) and tx_warmup in us (old code gives s). Found by reading its source; not run on hardware.
- ch42 ISMRMRD part: not run.

## 9. Simulators (ch 19, 41)

- KomaMRI 0.15.0 (14 Oct 2026): Julia, MIT, CPU and GPU, reads Pulseq, writes ISMRMRD; paper Magn Reson Med 2023;90(1):329-342 | [@castillo2023koma] (paper: record only), https://github.com/JuliaHealth/KomaMRI.jl | 24 Dec | new or update
- MRzero-Core 1.6.1 (23 Nov 2026): AGPL-3.0, PyTorch and Rust, differentiable. From 1.0 it reads Pulseq 1.5 and has the opposite signal sign, so reconstruct with ifft, not fft | [@mrzerocore2026] | 24 Dec | ch19:895 names "Zaiss and Jakob": the second name is not confirmed
- JEMRIS 2.9.2 (3 Jan 2025): GPL-2.0 | https://github.com/JEMRIS/jemris | 24 Dec | update

## 10. Reconstruction software and data (ch 41, 43 to 48)

- BART 1.0.00 (2026), then 1.0.01 (4 July 2026); BSD-3; moved to codeberg.org/mrirecon/bart, the GitHub copy is archived | [@bart2026] | 24 Dec | update the address
- SigPy 0.1.27 (11 Jan 2025); little change since | https://pypi.org/project/sigpy/ | 24 Dec | say "slow development"
- MRIReco.jl 0.9.2; paper Magn Reson Med 2021;86(3):1633-1646 | [@knopp2021mrireco] (record only) | 24 Dec | new
- MRpro 0.261214 (15 Dec 2026): Apache-2.0, PyTorch, from PTB | [@mrpro2026] | 24 Dec | new
- Gadgetron: last numbered GitHub release 4.1 (Nov 2019), code still changed in Aug 2026 | https://github.com/gadgetron/gadgetron | 24 Dec | ch41, ch43: do not call it dead, do not give 4.1 as recent
- ISMRMRD 1.15.0 (27 Jan 2026); Python package 1.15.0 (14 May 2026) | https://github.com/ismrmrd/ismrmrd | 24 Dec | update
- Tyger 0.14.6 (Microsoft, 18 Sep 2026, MIT): runs reconstruction on remote computers with streamed data | https://github.com/microsoft/tyger | 24 Dec | new
- NUFFT: finufft and cufinufft 2.6.0 (2 Dec 2026); torchkbnufft 1.5.2 (4 Dec 2024) | https://pypi.org/project/finufft/ | 24 Dec | ch46, ch48
- Python packages, Dec 2026: PyTorch 2.16.0, CuPy 14.3.0, Numba 0.68.1, pydicom 3.0.2, pynetdicom 3.0.4, magpylib 6.3.0 | https://pypi.org | 24 Dec | update version notes
- fastMRI data: raw k-space of more than 1,500 knee and 6,970 brain scans, 312 prostate and 300 breast exams; also DICOM images of 10,000 knee scans | [@fastmridata] | 24 Dec | ch47:417 is right but lacks breast
- fastMRI licence: data sharing agreement with NYU; internal research or education only, no redistribution, application needed | same | 24 Dec | ch47 does not state it: add
- fastMRI code: MIT, repository archived | https://github.com/facebookresearch/fastMRI | 24 Dec | ch47: say archived
- 2020 fastMRI challenge: 7,299 brain scans, 19 submissions from 8 groups; the authors list common failure modes | [@muckley2021fastmri] (abstract) | 24 Dec | new numbers
- GPU: the old text (ch48) names no model and gives round values (20 TFLOP/s, 1.5 TB/s). Mark them "example values" | - | 24 Dec | not tested

## 11. Electromagnetic and design tools (ch 5, 8, 22, 26, 28, 32, 33, 37, 52)

- openEMS 0.37.0 (9 Oct 2026), the release after 0.0.36: GPL-3.0; SAR calculation reworked to IEC/IEEE 62704-1 | [@openems2026] | 24 Dec | update ch28, ch32, ch37
- Gmsh 5.0.0 (18 Dec 2026): breaks some old scripts (QuadTri removed); new mesh format 4.2 | [@gmsh2026] | 24 Dec | test every .geo file of ch28 and state the version used
- GetDP 3.5.0 (13 May 2022) is still the stable version | https://getdp.info | 24 Dec | ch28
- Elmer FEM 26.2 (28 Apr 2026) and 26.2.1 (29 Apr 2026); numbers now follow year.issue, after 9.0 | [@elmer2026] | 24 Dec | update ch28
- FEMM 4.2: the site refused the request, so the build date is not confirmed. pyfemm 0.1.3 (2021) | https://pypi.org/project/pyfemm/ | 24 Dec | write "FEMM 4.2" without a date
- KiCad 10.0.9 (12 Dec 2026) is the stable version; 10.0.0 appeared 20 Mar 2026; 11.0.0 RC1 on 16 Dec 2026 | [@kicad2026] | 24 Dec | update ch52
- The pcbnew (SWIG) Python interface is deprecated since KiCad 9.0; the plan is to remove it in 11.0. Use the IPC interface with the kicad-python package | [@kicad_pcbnew] | 24 Dec | ch52:764-778, 984 build on pcbnew: rewrite
- kicad-cli makes manufacturing files without Python: `kicad-cli pcb export gerbers`, `pcb export drill`, `pcb export pos`, `sch export bom` | KiCad command-line documentation | 24 Dec | better example for ch52

## 12. Deep-learning reconstruction (ch 47, 49)

- AIR Recon DL (GE): a CNN in the reconstruction of raw data that reduces noise and ringing | [@lebel2020airrecon] | 24 Dec | ch47:623 right
- AIR Recon DL clearances: K193282 (10 Apr 2020); K213717 (8 June 2022, 3D and PROPELLER); K252379 (23 Dec 2025, phase correction for diffusion); K253808 (13 Aug 2026) | [@openfda510k] | 24 Dec | ch47 "2020" right
- Sonic DL (GE), reconstruction of highly undersampled data: K223523 (30 May 2023), K243667 (5 June 2025), K261527 (25 Nov 2026) | same | 24 Dec | new
- Deep Resolve Boost (Siemens), 2D TSE from k-space: K220939 (29 Apr 2022); 3D VIBE and SPACE: K252838 (19 Dec 2025) | same | 24 Dec | ch47:624 has no dates
- SmartSpeed Precise (Philips): K251397 (4 June 2025) | same | 24 Dec | ch47: add
- Canon AiCE for MR: latest file seen K253625 (27 Mar 2026) | same | 24 Dec | new
- Image-based products that work after reconstruction: SubtleMR K191688 (16 Sep 2019); SwiftMR K210999 (14 Oct 2021) and K261349 (24 July 2026) | same | 24 Dec | contradicts ch47 "all products work on raw data", if read for the whole market
- Instability: Antun et al., PNAS 2020;117(48):30088-30095 | [@antun2020instabilities] (record only) | 24 Dec | ch47 describes it without a reference: add
- Hallucination maps: Bhadra et al., IEEE Trans Med Imaging 2021;40(11):3249-3260 | [@bhadra2021hallucinations] (record only) | 24 Dec | new
- Case report 2024: deep-learning reconstruction of undersampled hip arthrography in a healthy 30-year-old showed false cartilage delamination | [@bosbach2024false] (abstract) | 24 Dec | new; the best real example for ch47
- FDA authors, 2026: AI reconstruction adds new failure modes and can separate perceived quality from diagnostic content | [@delfino2026quality] (abstract) | 24 Dec | new
- Review of 263 brain studies (preprint, Aug 2026): 18 (6.8 %) reported both a fidelity metric and a reader assessment on the same data. Erasing a 100 mm3 infarct changes global PSNR by 0.03 dB in their error model | [@mai2026safety] (abstract) | 24 Dec | new; strong example for why PSNR is not enough
- A positive result for balance: 170 patients, 3 T knee; accelerated deep-learning images were diagnostically equivalent to conventional ones | [@johnson2023knee] (abstract) | 24 Dec | new
- Diffusion models: Chung and Ye, score-based model with a data-consistency step; trained on magnitude images only, works with any sampling pattern | [@chung2022score] (abstract) | 24 Dec | ch47: add as the basic reference
- Foundation models for reconstruction are research, not products: cardiac model and database (preprint, Dec 2025, revised Apr 2026) | [@wang2025cardiomm] (abstract) | 24 Dec | write "research stage"; no cleared product was found

## 13. Segmentation and DICOM (ch 43, 49)

- nnU-Net v2, 2.9.2 (23 Dec 2026); paper Nat Methods 2021;18:203-211 | [@isensee2021nnunet] (record only) | 24 Dec | ch49: cite
- TotalSegmentator 2.18.0 (12 Aug 2026): code Apache-2.0; the main CT task has 117 classes; "not a medical device" by its own statement | [@totalseg_repo] | 24 Dec | ch49 "more than 100": right for CT
- TotalSegmentator MRI: 80 structures, trained on 616 MRI and 527 CT scans less the test set; Dice 0.839 on the internal test | [@akinci2025totalseg] (abstract) | 24 Dec | ch49 says only "MRI versions exist"
- SAM: more than 1 billion masks on 11 million images | [@kirillov2023sam] (abstract) | 24 Dec | ch49:767 right
- MedSAM: 1,570,263 image-mask pairs, 10 imaging modalities | [@ma2024medsam] | 24 Dec | ch49 "more than a million": right
- MedSAM2 (preprint, Apr 2025): for 3D images and video; more than 455,000 3D image-mask pairs | [@ma2025medsam2] (abstract) | 24 Dec | ch49 calls SAM and MedSAM 2D: true, but add this successor
- SAM 3 (Meta) exists; no medical claim checked | https://github.com/facebookresearch/sam3 | 24 Dec | optional
- MONAI 1.6.2 (18 Nov 2026) | https://pypi.org/project/monai/ | 24 Dec | update
- DICOM: current edition 2026e; the standard is reissued several times a year, so cite "current edition" with the date | [@dicom2026e] | 24 Dec | ch43 gives no edition
- Enhanced MR Image Storage: UID 1.2.840.10008.5.1.4.1.1.4.1; its modules are in PS3.3 section C.8.13 | same | 24 Dec | check ch43

## 14. Old references with wrong data (corrected in refs.bib by the coordinator, 2026-12-24)

- huang2025connectome2: first author is Ramos-Llorden, not Huang; Nat Biomed Eng 2026;10(2):309-324, online 16 July 2025, doi 10.1038/s41551-025-01457-x
- ptxpulseq2025: real title "pTx-Pulseq in hybrid sequences: Accessible and advanced hybrid open-source MRI sequences on Philips scanners", Roos et al., Magn Reson Med 2025;94(5):1946-1962, doi 10.1002/mrm.30601. It is about Philips, not a general extension by the Pulseq team
- lowfield2024review: Kravchenko et al., Eur Radiol Exp, year 2025 (not 2024), doi 10.1186/s41747-025-00638-2
- heliumfree2024review: Alenezi et al., Cureus 2025;17(11):e96615 (not 2024), doi 10.7759/cureus.96615; also present as alenezi2025heliumfree, so keep one
- marcos2023: Negnevitsky et al., J Magn Reson 2023;350:107424, doi 10.1016/j.jmr.2023.107424: right
- Checked and right: clinical7t2024, dlrecon2025review, dlrecon2024review, opensourcemri2024, muckley2021fastmri

## Old claims or references that could not be confirmed: delete

- ch31: Connectome 2.0 and MAGNUS "rely on multi-kV SiC cascaded multilevel" amplifiers; no opened source names SiC
- ch31:781: "more than 1500 A" for Connectome 2.0 (the paper gives 1,200 A)
- ch31: SiC gradient amplifiers switching at 50-100 kHz as the state of the art (opened papers: 31.25 kHz)
- ch40:312, 321: 20-bit AD5791 on the OCRA board
- ch36:948: a board named "STEMlab 122.88-14"
- ch36:950: "tens of ADCs" in one RFSoC; ch36, ch38: any wording that MRI consoles already use RFSoC
- ch19:895: "Jakob" as a source group of MRzero
- ch47:629: scan time shorter by 30-50 %, up to 60 %, "in published studies": no reference given, none found that supports the general range
- ch47:627: "all these products" are unrolled networks with data consistency. The published description of AIR Recon DL is a CNN for noise and ringing. Also delete the conclusion that this lowers the risk of hallucination
- ch36, ch38, ch55: MRI4ALL finished a scanner "in a few days"
- ch34:472: ATF transistor family as a current choice. Distributor listings call ATF-54143 obsolete, but the pages could not be opened; name no ATF part for a new design
- ch35:270: "STMicro PD" family for MRI: the maker's page did not open, status unknown
- Life-cycle status of AD5781, AD8318, AD9528, AD9361, GC4016, AD6620, LMK04xxx: maker pages did not open. Do not call them current; describe the function instead

## Contradictions between old chapters

- MAGNUS: 200 mT/m and 500 T/m/s (ch15:710, ch30:856, ch31:772) against 300 and 750 (ch29:619, 626), all with the same reference. Use 300/750 for the product, 200/500 for the 1 MVA research design
- ch31 table gives 200-300 mT/m and about 500 T/m/s for head systems; ch29 gives 300 and 750
- Red Pitaya for MaRCoS: 14-bit ADC (ch36) against 16-bit (ch40). Right: 16-bit ADC, 14-bit DAC
- MaRCoS clock: 125 MS/s (ch38, ch39) against 122.88 MHz (ch40, ch42). Right: 122.88
- MRI4ALL: "a few days" (ch36, ch38, ch55) against "one week" (ch39). Right: one week on site, long preparation, images later
- Clinical whole-body gradients: about 40 mT/m (ch15, ch29) against 40-80 (ch31). See the safe wording in section 1
- RFSoC: "tens of ADCs", then "8-16 channels per chip" in the same ch36. Right: at most 16
- Pulseq: ch42 text describes format 1.4, while its own code now writes 1.5.0
