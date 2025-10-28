"""This module contains code for implementing the base Signal object."""


import numpy as np
from scipy.io import wavfile
import matplotlib.pyplot as plt


class Signal:
    """Class for handling audio signals loaded from .wav files"""

    def __init__(self):
        """Initializes the Signal object"""
        self.samples = None  # audio samples if mono
        self.fs = None  # sampling frequency
        self.is_stereo = False  # boolean indicating stereo or not
        self.l_samples = None  # left samples if stereo
        self.r_samples = None  # right samples if stereo

    def load(self, filepath: str):
        """Loads a .wav file"""
        self.fs, self.samples = wavfile.read(filepath)
        self.samples = self.samples.astype(float) / 32767.0  # normalize (int16)
        if len(self.samples.shape) == 2 and self.samples.shape[1] == 2:
            self.is_stereo = True
            self.l_samples = self.samples[:, 0]
            self.r_samples = self.samples[:, 1]

    def apply_effect(self, effect):
        """Applies an audio effect to the signal"""

    def view_spectrum(self, db_scale: bool = False):
        """Plots the frequency spectrum of the signal"""
        ylabel = 'Magnitude (dB)' if db_scale else 'Magnitude'

        if self.is_stereo:
            n = len(self.l_samples)
            l_spec = np.abs(np.fft.fft(self.l_samples))[:n // 2]
            r_spec = np.abs(np.fft.fft(self.r_samples))[:n // 2]
            if db_scale:
                l_spec = 20 * np.log10(l_spec + 1e-9)
                r_spec = 20 * np.log10(r_spec + 1e-9)
            f = np.linspace(0, self.fs / 2, n // 2, endpoint=False)

            _, axs = plt.subplots(1, 2, figsize=(12, 4))
            axs[0].plot(f, l_spec)
            axs[0].set_title('Left')
            axs[0].set_xlabel('Frequency (Hz)')
            axs[0].set_ylabel(ylabel)
            axs[0].grid(True, alpha=0.3)
            axs[1].plot(f, r_spec)
            axs[1].set_title('Right')
            axs[1].set_xlabel('Frequency (Hz)')
            axs[1].set_ylabel(ylabel)
            axs[1].grid(True, alpha=0.3)
        else:
            n = len(self.samples)
            spec = np.abs(np.fft.fft(self.samples))[:n // 2]
            if db_scale:
                spec = 20 * np.log10(spec + 1e-9)
            f = np.linspace(0, self.fs / 2, n // 2, endpoint=False)

            plt.figure(figsize=(10, 4))
            plt.plot(f, spec)
            plt.title('Spectrum')
            plt.xlabel('Frequency (Hz)')
            plt.ylabel(ylabel)
            plt.grid(True, alpha=0.3)

        plt.show()

    def save(self, filepath: str):
        """Saves the signal to a .wav file"""
        if self.is_stereo:
            to_save = np.column_stack([self.l_samples, self.r_samples])
        else:
            to_save = self.samples.copy()
        to_save = np.clip(to_save, -1.0, 1.0)  # clip to preserve volume
        to_save = (to_save * 32767.0).astype('int16')
        wavfile.write(filepath, self.fs, to_save)


if __name__ == "__main__":
    s = Signal()
    s.load('song.wav')
    s.view_spectrum(db_scale=True)
