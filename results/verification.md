# Verification notes

## Evidence and provenance

- Original phase-I report: 13 pages; phase-II report: 23 pages.
- Both `amplifier.asc` files are byte-for-byte copies of the original submitted circuits.
- LTspice was unavailable in the preparation environment. All electrical simulation numbers and plots are from the supplied reports, not from a new simulation run.
- Python checks exercised both newly added audio utilities. The generated synthetic input contains 88,200 mono samples at 44,100 Hz with a peak of approximately 0.06; converting the archived stereo input to mono 44,100 Hz PCM16 also passed the peak check.

## Numerical consistency

- Phase I: 69.7 dB differential gain and −48.1 dB common-mode gain imply 117.8 dB CMRR; the original summary reports 118.6 dB. The input-resistance summary and detailed result conflict. The reported output-resistance calculation includes the load, so unloaded output resistance is not independently established.
- Phase II: the midband ideal gain from the actual 180 kΩ and 9 kΩ resistors is 21; simulated gain is reported as 20.65. The 9 kΩ resistor violates the stated 10 kΩ minimum.
- At 16 Vpp into 50 Ω, peak current is 160 mA and sinusoidal load power is 0.64 W. The reported 786.56 mW and 1.134 W give 69.36% overall efficiency; for a zero-offset sine wave, that load power would correspond to 17.74 Vpp. The summary instead lists 74.5%. Do not treat these as measurements at one verified operating point.
- Power at 50 mV and 1 kHz: 165 mW in the summary, 178.5 mW in the detailed section.
- THD target: 0.08% on the requirements page, 0.8% in the test section. The 0.375% reported result passes only the latter.
- Ripple rejection: 20 log10(10/0.8) = 21.94 dB.
- Cost: the report counts two capacitors, while the provided phase-II schematic contains one explicit capacitor. Its stated total of 221 is over budget and gives a 10% penalty using the stated ceiling rule, not 8%. No bonus claim is independently supported.
- Original input.wav and audio.wav: 48,000 Hz, stereo, 3.32 seconds; original output.wav: 44,100 Hz, mono, 4 seconds. The source report describes the input as mono at 44.1 kHz, but the notebook only changes PCM encoding. The exact audio test bench and alignment are not supplied.
