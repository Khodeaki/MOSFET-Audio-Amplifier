"""Generate an original, deterministic multitone test signal (not speech or SPICE output)."""
from pathlib import Path
import numpy as np
import soundfile as sf

fs = 44100
t = np.arange(2 * fs) / fs
signal = (0.65*np.sin(2*np.pi*220*t) + 0.25*np.sin(2*np.pi*440*t)
          + 0.1*np.sin(2*np.pi*880*t)) * (0.6 + 0.4*np.sin(2*np.pi*2*t)**2)
signal *= 0.06 / np.max(np.abs(signal))
path = Path(__file__).resolve().parents[1] / 'phase2' / 'audio' / 'synthetic_input.wav'
path.parent.mkdir(parents=True, exist_ok=True)
sf.write(path, signal, fs, subtype='PCM_16')
print(path)
