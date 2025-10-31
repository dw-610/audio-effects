"""This module contains code implementing various audio effects."""


import numpy as np
from scipy.signal import filtfilt, lfilter, convolve


def gain(samples: np.ndarray, gain: float = 1.0):
    """Applies a gain to all samples for volume control."""
    return samples * gain


def clip(samples: np.ndarray, level: float = 1.0):
    """Clips audio level to a specified level. level should be positive."""
    if level < 0:
        raise ValueError("Clipping level should be positive")
    return np.clip(samples, -level, level)


def fir_filter(samples: np.ndarray, coefs: np.ndarray, method='filtfilt'):
    """Applies the FIR filter defined by coefs to samples."""
    if method == 'filtfilt':
        return filtfilt(coefs, 1, samples)
    elif method == 'lfilter':
        return lfilter(coefs, 1, samples)
    elif method == 'convolve':
        return convolve(samples, coefs, mode='same')
    else:
        raise ValueError("method must be 'filtfilt', 'lfilter' or 'convolve'")
