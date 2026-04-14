import numpy as np
from scipy.ndimage import generic_filter

def majority_filter(window):
    values, counts = np.unique(window, return_counts=True)
    return values[np.argmax(counts)]

def apply_ca(raster):
    # Apply 3x3 neighborhood smoothing
    result = generic_filter(raster, majority_filter, size=3)
    return result