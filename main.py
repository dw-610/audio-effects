"""This script implements the audio effects on a signal."""

from audio_signal import Signal
import effects as eff

view = False

sig = Signal()
sig.load('song.wav')

if view:
    sig.view_spectrum(wait=True)
    sig.view_waveform(num_samples=500, wait=True)
sig.apply_effect(eff.clip, channel='both', level=0.5)
sig.apply_effect(eff.gain, channel='both', gain=2.0)
if view:
    sig.view_spectrum(wait=True)
    sig.view_waveform(num_samples=500)

sig.save('altered_song.wav')
