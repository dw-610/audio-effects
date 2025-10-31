"""This module contains function for designing FIR filters."""


from scipy.signal import remez


def design_lowpass(numtaps: int, passband_cutoff: float, stopband_cutoff: float,
                   fs: float):
    """Designs a lowpass FIR filter using scipy's remez function."""
    coefs = remez(numtaps, [0, passband_cutoff, stopband_cutoff, fs/2],
                  [1, 0], fs=fs)
    return coefs


def design_highpass(numtaps: int, stopband_cutoff: float,
                    passband_cutoff: float, fs: float):
    """Designs a lowpass FIR filter using scipy's remez function."""
    coefs = remez(numtaps, [0, stopband_cutoff, passband_cutoff, fs/2],
                  [0, 1], fs=fs)
    return coefs


def design_bandpass(numtaps: int, lower_stopband_cutoff: float,
                    lower_passband_cutoff: float, upper_passband_cutoff: float,
                    upper_stopband_cutoff: float, fs: float):
    """Designs a bandpass FIR filter using scipy's remez function."""
    coefs = remez(numtaps, [0, lower_stopband_cutoff, lower_passband_cutoff,
                            upper_passband_cutoff, upper_stopband_cutoff, fs/2],
                  [0, 1, 0], fs=fs)
    return coefs
