# audio-effects

A Python toolkit for audio signal processing and effects.

## Features

- Load and save WAV audio files (mono and stereo)
- Apply audio effects with per-channel control for stereo signals
- Design FIR filters (lowpass, highpass, bandpass)
- Visualize audio in time domain (waveform) and frequency domain (FFT spectrum)
- Multiple filtering methods (zero-phase, causal, convolution-based)

## Installation

1. Clone the repository
2. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   source venv/bin/activate  # On Windows: venv\Scripts\activate
   ```
3. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

## Usage

### Basic Example

```python
from audio_signal import Signal
import effects as eff
from filters import design_lowpass

# Load audio file
sig = Signal()
sig.load('song.wav')

# View original spectrum
sig.view_spectrum(db_scale=True)

# Design and apply a lowpass filter
coefs = design_lowpass(numtaps=1001, passband_cutoff=200,
                       stopband_cutoff=300, fs=sig.fs)
sig.apply_effect(eff.fir_filter, coefs=coefs)

# Apply gain
sig.apply_effect(eff.gain, gain=2.0)

# View processed spectrum
sig.view_spectrum(db_scale=True)

# Save result
sig.save('output.wav')
```

### Stereo Processing

```python
# Apply effects to specific channels
sig.apply_effect(eff.gain, channel='left', gain=1.5)
sig.apply_effect(eff.gain, channel='right', gain=0.5)
sig.apply_effect(eff.clip, channel='both', level=0.8)
```

## Modules

### audio_signal.py

Core `Signal` class for audio handling.

**Methods:**
- `load(filepath)` - Load WAV file
- `apply_effect(effect, channel='both', **kwargs)` - Apply effect function
- `view_waveform(num_samples=1000, wait=True)` - Display time-domain plot
- `view_spectrum(db_scale=False, wait=True)` - Display frequency-domain plot
- `save(filepath)` - Save processed audio to WAV

### effects.py

Audio effects implementations.

**Effects:**
- `gain(samples, gain=1.0)` - Volume control/amplification
- `clip(samples, level=1.0)` - Hard clipping distortion
- `fir_filter(samples, coefs, method='filtfilt')` - Apply FIR filter
  - Methods: `'filtfilt'` (zero-phase), `'lfilter'` (causal), `'convolve'`

### filters.py

FIR filter design using the Remez exchange algorithm.

**Functions:**
- `design_lowpass(numtaps, passband_cutoff, stopband_cutoff, fs)`
- `design_highpass(numtaps, stopband_cutoff, passband_cutoff, fs)`
- `design_bandpass(numtaps, lower_stopband_cutoff, lower_passband_cutoff,
                   upper_passband_cutoff, upper_stopband_cutoff, fs)`

All frequencies in Hz. Returns filter coefficients as numpy array.

## Dependencies

- Python 3.12+
- NumPy 2.3.4
- SciPy 1.16.2
- Matplotlib 3.10.7

## Attribution

**song.wav - Lost Without You (Instrumental)**
- Artist: Anthem of Rain
- Source: [Free Music Archive](https://freemusicarchive.org/)
- License: [CC BY](https://creativecommons.org/licenses/by/4.0/)