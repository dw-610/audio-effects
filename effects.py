"""This module contains code implementing various audio effects."""


import numpy as np


def gain(samples: np.ndarray, gain: float = 1.0):
    """Applies a gain to all samples for volume control."""
    return samples * gain


def clip(samples: np.ndarray, level: float = 1.0):
    """Clips audio level to a specified level. level should be positive."""
    if level < 0:
        raise ValueError("Clipping level should be positive")
    return np.clip(samples, -level, level)