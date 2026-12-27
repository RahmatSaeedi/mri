# Chapter 49: plan

Title (proposed for `outline/chapters.yml`): «پس از بازسازی: کاهش نوفه، پیکسل ریزتر، مرز و حجم».

## The chapter in four lines
- Opening puzzle, one quantity: a program reports 22.62 mL for a gel object and 21.78 mL one year later, 3.7 % less. Overlap index with a hand outline 0.94 both times; same-day repeats differ by less than 2.3 % in 95 % of pairs. Between the dates a noise-reducing step was added. Has the gel become smaller, and by how much?
- Deciding fact: smoothing moves a curved edge inward by s^2/(2R), a few hundredths to a tenth of a pixel, and takes 2.7 % of the volume; neither the index nor the repeat test shows it.
- Answer: with one processing for both raw files -0.8 % (limit 2.3) and +1.0 % (limit 3.5): no shrinkage shown, more than about 3.1 % not compatible with the old processing. Truth in the simulation: -1 %. In 200 repetitions mixed steps give -3.6 %, equal steps -1.0 %.
- Published: `companion/ch49/expected/handover.json`.

Not asked again: "is this detail real?" (46, 47, 59). The object is a simulated gel, nobody is scanned; the hand outline is simulated too. The seed was not chosen by the result (first pair of generator 2026).

## Items of the book plan
See `ch49-coverage.yml`.

## Lessons

| Lesson | Question | Idea | Wrong guess | Picture | Terms |
|---|---|---|---|---|---|
| a count | how does a picture become a volume? | a yes or no for each pixel, then counting | the program measures the volume | chance map and outline | segmentation |
| b edge | how far must the edge move for 4 %? | volume = shift x surface | 4 % is a visible shift | same shift, large and small gel | |
| c overlap | what does 0.94 promise? | overlap allows 0.87 to 1.15 of the volume at 0.93; not place of the error | 0.9 = 90 % right volume | five outlines | overlap index, edge distance |
| d noise | what does noise reduction do to the volume? | scatter against systematic error; size and training | less noise, better number | three small pictures, bars | |
| e pixels | do finer pixels show more? | zero filling, shifted slices, trained rule: only new data separate two objects | finer pixels show more | two scenes, one set of slices | super-resolution |
| f learn | how does a program learn to outline, and does it hold elsewhere? | examples decide; brightness 10 % moves the volume 13 to 17 % | tested once, valid everywhere | bars | augmentation |
| g repeat | when is a difference larger than chance? | repeats show scatter only; same method; mean of n | exceeding the limit proves the change | points of two steps | smallest detectable change |
| h answer | | both raw files, one processing | | three intervals | |
| k (suppl.) floor | do more averages remove the floor? | mean of squares minus noise | averages remove all noise | table | |
| l (suppl.) today | what was tested by the end of 2026? | published numbers have the same two limits | large general model needs no test | table | foundation model |

Hardest pictures: one edge shift on a large and a small object (b); scatter against systematic error in repeated measurements (g).

## Knowledge inventory of the old chapter

| Item | New home |
|---|---|
| AI after reconstruction, no data step | a (text), d |
| Rice distribution, limits, bias of ADC | duplicate of 6 and 17; floor and mean of squares in k |
| several receivers: larger floor | k, one sentence |
| noise that varies over the picture (g-factor) | d, one sentence; duplicate of 18 |
| denoising adds no information; Wiener gain | d (weighted mean); derivation deleted: duplicate of 6 |
| Gaussian, median, anisotropic, non-local, wavelet, BM3D | d: one family, weighted mean; list deleted, 59 tests the mean of similar neighbours |
| DnCNN, Noise2Noise, Noise2Void, diffusion | duplicate of 47 |
| PSNR and SSIM example | c, warning: similarity index of 47 is not the task |
| super-resolution model, time and noise of thin slices | e |
| architectures SRCNN ... SwinIR, pixel shuffle, batch norm | deleted: names without a use |
| perception against distortion | e, one sentence with source |
| SMORE, slice profile | e |
| semantic, instance, panoptic | a, one sentence (each object its own number) |
| U-Net, skip connections, receptive field | l; formula of the receptive field deleted (wrong for two convolutions per level) |
| losses: cross entropy, Dice, Tversky, boundary | f (cross entropy used), derivations (Dice as goal) ; Tversky deleted |
| Dice, intersection over union, Hausdorff, volume, count | c, derivations |
| labs 1 to 3 (PyTorch) | replaced by own programs that run in two minutes without a graphics card |
| augmentation with physics | f |
| nnU-Net, TotalSegmentator, SAM, MedSAM | l |
| low field: SNR, noise reduction, products | l; numbers without source deleted (6 to 9 dB; "64 mT to 1.5 T quality") |
| hallucination, uncertainty, calibration | duplicate of 47, 60; one sentence in f |
| federated learning, fairness | l one sentence (differences between groups); federated deleted: duplicate of 72 |
| FDA change plan | duplicate of 75 |

## Errors of the old text
- "8.5 = 8 - 1/2"; receptive field formula; citations without reading; 64 mT "to 1.5 T quality"; unsourced dB numbers of products; in-plane super-resolution from shifted pictures (carries no new data).

## Decisions on the task's points
1. Opening as suggested, with a noise-reducing step as the change; the index is 0.94, not 0.93 (first pair, not selected).
2. "Rice floor" is supplementary: it does not act on this gel (signal/noise 9).
3. Studio: processing chain for a gel study on the bench machine, tasks on edge shift, repeats, time, storage, tests.

## Coordinator's points from the reviews of 47
- Term table of `ch47-review-language.md` is binding (sample, reference picture, goal of training, false detail, neural network in full).
- The old claim "an uncertainty map warns exactly where false details stand" is wrong: small spread does not show that a detail is right (47, lesson i). Not repeated; said once in f.
- Raw data stay beside the volumes (h, studio): new processing, and the residual shows a detail that the picture lacks.
