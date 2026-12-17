"""Convert a user-owned audio file to mono PCM16, optionally resampling and scaling."""
import argparse
from math import gcd
from pathlib import Path
import numpy as np
import soundfile as sf
from scipy.signal import resample_poly


def prepare(input_path, output_path, rate=44100, peak=0.06):
    if rate <= 0 or not 0 < peak <= 1:
        raise ValueError('rate must be positive and peak must be in (0, 1]')
    data, original_rate = sf.read(input_path, always_2d=True)
    mono = data.mean(axis=1)
    if original_rate != rate:
        g = gcd(rate, original_rate)
        mono = resample_poly(mono, rate // g, original_rate // g)
    amplitude = np.max(np.abs(mono)) if mono.size else 0
    if amplitude:
        mono *= peak / amplitude
    sf.write(output_path, mono, rate, subtype='PCM_16')
    return sf.info(output_path)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('input', type=Path)
    parser.add_argument('output', type=Path)
    parser.add_argument('--rate', type=int, default=44100)
    parser.add_argument('--peak', type=float, default=0.06)
    args = parser.parse_args()
    print(prepare(args.input, args.output, args.rate, args.peak))
