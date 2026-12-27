# Chapter 33 plan: the RF transmit coil

**Opening question.** Which arrangement of conductors turns all spins of a head or an abdomen by the same angle, how many watts do the pulses of
chapter 14 need at 3 T, and why has the abdomen two dark places although the empty coil is perfect? Open until lesson j.
Clues: oil phantom even (coil and drive are sound); the map is a ratio of images (receive coils cancel); the dark places turn with the body.

**Lessons.** a cosine and N rungs; b modes of the ladder; c capacitors; d quadrature; e shield; f watts, volts; g cable: match, balun, burns;
h bench and B1 map; i waves in the body; j shimming and answer. Supplements: k 7 T (TEM, kT-points); l detuning; m bench machine; n examples.

**Inventory of the old chapter.** See `ch33-coverage.yml`: every method has a home.

| Old text | Corrected |
|---|---|
| each port of a quadrature coil gets a quarter; channel field falls by the root of 2 | total power is half; each port gets half of that; each port makes half of the linear field |
| bright centre is "dielectric resonance" | interference of waves from all sides [collins2005interference], [vandemoortele2005destructive] |
| 16 rungs with 30 nH and 8 nH give the capacitor | mutual inductance, shield and charge on the strips change it; calculated and compared with four published coils |
| capacitor voltage from the rung current | from the ring current, 1.5 times the rung current here |
| matching: series and parallel part mixed up | L match calculated and tested |
| high-pass for high, low-pass for low field, without reason | the charge on the conductors decides: at 128 MHz the low-pass body coil has no capacitor left in the model |
| 0.30 uT per root watt "typical" | measured 0.243 empty, 0.154 loaded [boskamp2016ptx] |
| the more even shim is the better | the smallest spread at 7 T has a hole (6 % of the mean) |
| «واهم‌بندی» for detuning | «خارج کردن از تشدید» (coordinator, 24 Dec) |

**Checks.** `companion/ch33/test_transmit.py`: Biot-Savart, power balance, Bessel functions with refined grid, Kemper's built coil, GE coil.
