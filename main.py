"""This script implements the audio effects on a signal."""

from audio_signal import Signal
from filters import design_lowpass, design_highpass, design_bandpass
import effects as eff

view = True

sig = Signal()
sig.load('song.wav')

if view:
    sig.view_spectrum(wait=True)
    sig.view_waveform(num_samples=500, wait=True)
coefs = design_lowpass(1001, 200, 300, sig.fs)
# coefs = design_bandpass(1001, 650, 700, 800, 850, sig.fs)
# coefs = design_highpass(1001, 6000, 6100, sig.fs)
sig.apply_effect(eff.fir_filter, coefs=coefs)
sig.apply_effect(eff.gain, gain=2.0)
if view:
    sig.view_spectrum(wait=True)
    sig.view_waveform(num_samples=500)

sig.save('altered_song.wav')
