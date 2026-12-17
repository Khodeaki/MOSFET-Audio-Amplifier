# Multistage MOSFET–BJT Audio Amplifier

**Electronics II — Amirali Akbari | Sharif University of Technology**

A two-phase undergraduate analog circuit design project using LTspice: from a high-gain open-loop differential amplifier to a feedback-controlled, quasi-complementary Class-AB audio power amplifier. The work focuses on bias design, small-signal analysis, interstage loading, voltage feedback, distortion and power delivery.

[Read the English design report (PDF)](docs/Amplifier_Design_Report.pdf)

## Phase I — Differential amplifier

The first circuit combines an NMOS input pair with resistive loads, BJT buffering, a PMOS gain stage, current mirrors and a Darlington output buffer. It operates from ±10 V supplies and drives a 500 Ω load.

![Phase I schematic](docs/latex/figures/p1_02_1.png)

| Metric | Original reported result |
|---|---:|
| Differential gain | 69.7 dB |
| Common-mode rejection ratio | 118.6 dB |
| Output swing | 6 V peak-to-peak |
| Quiescent power, unloaded | 32.8 mW |
| Component cost, course units | 127 |

## Phase II — Class-AB power amplifier with global feedback

The final design uses an NMOS differential input, PNP voltage-amplification stage and a quasi-complementary output stage: an NPN emitter follower for the positive half-cycle and a PNP/NPN Sziklai pair for the negative half-cycle. Diode-connected BJTs provide bias. Global voltage feedback sets the midband closed-loop gain; the load is reduced to 50 Ω.

![Phase II schematic](docs/latex/figures/p2_03_1.png)

| Metric | Original reported result |
|---|---:|
| Closed-loop gain at 1 kHz | 20.65 V/V (26.3 dB) |
| Output DC offset (detailed operating-point test) | 31.41 mV |
| Ordinary THD | 0.375% |
| THD with injected bias noise | 0.374% |
| Power-supply rejection (10 mV ripple test) | 21.94 dB |
| Total power at 50 mV, 1 kHz (detailed test) | 178.5 mW |
| Reported unloaded output resistance | 5 Ω |
| Efficiency calculated from detailed reported powers | 69.36% |

### Why feedback matters

The original report compares a sinusoidal closed-loop output with the heavily clipped open-loop output under a large input. Negative feedback controls gain and extends the useful linear input range.

| With feedback | Without feedback |
|---|---|
| ![Closed loop](docs/latex/figures/p2_10_1.png) | ![Open loop](docs/latex/figures/p2_10_2.png) |

## Repository structure

```text
.
├── phase1/
│   └── amplifier.asc
├── phase2/
│   ├── amplifier.asc
│   └── audio/
│       └── synthetic_input.wav
├── docs/
│   ├── Amplifier_Design_Report.pdf
│   └── latex/
│       ├── report.tex
│       └── figures/
├── results/
│   └── verification.md
├── tools/
│   ├── generate_test_audio.py
│   └── prepare_audio.py
├── requirements.txt
└── README.md
```

## Reproduction

1. Install LTspice and open either `phase1/amplifier.asc` or `phase2/amplifier.asc`. The two editable schematics are unchanged from the supplied submissions; the BJT aliases reference the standard LTspice 2N3904 and 2N3906 models.
2. Run the existing transient analysis. Phase I has a 4 ms transient, with operating-point and AC commands commented out. Phase II has a 5 ms transient, a 1 kHz Fourier directive and average-power measurement commands. The phase-II circuit uses a sine input by default.
3. For AC, common-mode, DC operating-point, output-impedance or ripple tests, save a separate schematic copy and set the appropriate stimulus and analysis. The original `.meas AC Rout` uses load current and is not sufficient for an unloaded output-impedance measurement. Use a separate test source after removing the load.
4. For audio tests, use a WAV source in a separate phase-II schematic copy, set a suitable transient duration, and check its input voltage scaling and output clipping. An original synthetic multitone file is supplied for portability. It is an input fixture, not speech and not an LTspice result.

Optional Python utilities:

```bash
python -m pip install -r requirements.txt
python tools/generate_test_audio.py
python tools/prepare_audio.py my_input.wav phase2/audio/my_input_mono.wav --rate 44100 --peak 0.06
```

The new preprocessing script mixes channels, resamples, normalizes amplitude and saves 16-bit PCM. The original notebook only converted PCM encoding; the new utility is a separate reproducibility improvement, not evidence that these exact preprocessing steps were performed in the initial submission. The original audio recordings are not redistributed because their publication permissions are unknown.

## Verification and limitations

This repository documents simulation coursework, not a fabricated or bench-tested amplifier. No new LTspice runs are claimed. Reported plots are extracted from the original reports. Python audio utilities were executed and basic format/peak checks passed.

The original reports include conflicting specifications and numerical results. For example, the phase-II resistor value of 9 kΩ is below the 10 kΩ requirement; ordinary THD of 0.375% exceeds the stricter 0.08% target; component cost 221 exceeds the cap of 200; and the detailed power figures imply a load swing different from the nominal 16 Vpp target. The English report retains these distinctions rather than claiming that every specification was met. See [verification notes](results/verification.md).

The model's large-signal behavior is not a hardware safety or reliability qualification. Device current ratings, thermal behavior, loop stability and safe operating area should be evaluated before implementation.

## Author and context

Amirali Akbari — undergraduate Electrical Engineering, Sharif University of Technology. Original work completed as an Electronics II course project in 2026. English report and repository organization are a later portfolio adaptation of the two supplied Persian reports.
