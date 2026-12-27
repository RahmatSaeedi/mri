Chapter 44: two raw files of one phantom (simulated, bench machine).

file1_lines.csv   64 lines of 128 samples. Order: the 128 samples of the first line (ky = -250), then the next line.
                  kx starts at -250 and rises by 3.90625; ky rises by 7.8125.
file2_spokes.csv  101 spokes of 128 samples. Order: the 128 samples of the first spoke, then the next spoke.
                  Spoke number n (from 0) has the angle n * 180/101 degrees, measured from the kx axis.
                  Its first sample lies at -250 along the spoke, the step is 3.90625, the last lies at +246.09.
Columns           kx, ky: turns per metre. re, im: signal in square millimetres
                  (water has the signal 1 per square millimetre of its cross-section).
Sign              s(k) = integral of rho(r) exp(-i 2 pi k r).
Noise             normal, independent, the same in every part of every sample: 14.48 square millimetres.
Seed              numpy default_rng(44): first all of file 1 (re, then im), then all of file 2.
Phantom           signal of the water 1. Discs: x, y, radius in millimetres, signal inside
                     0.00    0.00  50.00  1.0
                   -20.00   18.00  12.00  1.5
                    22.00   16.00   8.00  0.0
                   -24.00  -14.00   4.00  1.8
                    22.00  -18.00   1.50  3.0
                    27.00  -18.00   1.50  3.0
                    -1.25  -30.00   1.00  5.0
                     1.25  -30.00   1.00  5.0
Not included      signal loss during the readout, field error, gradient delay.
