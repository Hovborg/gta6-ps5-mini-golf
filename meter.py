"""Read the PS5 mini golf power arc on a single 720p BGR frame.

The caller must check that the power prompt is visible and the frame is fresh.
This module has no video, network or controller connection.
"""

import numpy as np


# HUD position in our 1280 x 720 capture. Angles run from top to bottom.
_ANGLES = np.linspace(0, np.pi, 101)
_RADII = np.array([23, 25, 27])[:, None]
_Y = np.rint(489 - np.cos(_ANGLES) * _RADII).astype(int)
_X = np.rint(776 + np.sin(_ANGLES) * _RADII).astype(int)


def read_power(frame: np.ndarray) -> int:
    """Estimate filled arc in percent. Zero can also mean the HUD is absent."""
    if frame.shape != (720, 1280, 3) or frame.dtype != np.uint8:
        raise ValueError("Expected a 1280 x 720 BGR frame with uint8 channels")
    blue, green, red = np.median(frame[_Y, _X], axis=0).T
    white = (blue > 129) & (green > 126) & (red > 145)
    pink = (red > 164) & (red - green > 48) & (blue > 77)
    return min(100, int(np.count_nonzero(white | pink)))
