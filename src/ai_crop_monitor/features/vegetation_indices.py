"""
Vegetation Indices Module

Author : Suyash
Project : AI Crop Monitoring
"""

import numpy as np
import pandas as pd


# ======================================================
# Helper Functions
# ======================================================

def safe_divide(numerator, denominator):
    """
    Safely divide two arrays.

    Division by zero returns 0.
    """

    return np.divide(
        numerator,
        denominator,
        out=np.zeros_like(numerator, dtype=np.float32),
        where=denominator != 0
    )


def clip_index(index):
    """
    Clip vegetation index values between -1 and 1.
    """

    return np.clip(index, -1.0, 1.0)


# ======================================================
# Vegetation Indices
# ======================================================

def ndvi(nir, red):
    """
    Normalized Difference Vegetation Index
    """

    nir = nir.astype(np.float32)
    red = red.astype(np.float32)

    index = safe_divide(
        nir - red,
        nir + red
    )

    return clip_index(index)


# GNDVI
def gndvi(nir, green):
    """
    Green Normalized Difference Vegetation Index
    """

    nir = nir.astype(np.float32)
    green = green.astype(np.float32)

    index = safe_divide(
        nir - green,
        nir + green
    )

    return clip_index(index)

# SAVI
def savi(nir, red, L=0.5):
    """
    Soil Adjusted Vegetation Index (SAVI)

    Parameters
    ----------
    nir : ndarray
        Sentinel-2 Band 8 (NIR)

    red : ndarray
        Sentinel-2 Band 4 (Red)

    L : float
        Soil adjustment factor.
        Default = 0.5
    """

    nir = nir.astype(np.float32)
    red = red.astype(np.float32)

    numerator = (nir - red) * (1 + L)
    denominator = nir + red + L

    index = safe_divide(
        numerator,
        denominator
    )

    return clip_index(index)

# EVI
def evi(nir, red, blue, G=2.5, C1=6.0, C2=7.5, L=1.0):
    """
    Enhanced Vegetation Index
    """

    nir = nir.astype(np.float32) / 10000.0
    red = red.astype(np.float32) / 10000.0
    blue = blue.astype(np.float32) / 10000.0

    numerator = G * (nir - red)

    denominator = (
        nir +
        C1 * red -
        C2 * blue +
        L
    )

    index = safe_divide(numerator, denominator)

    return clip_index(index)

# NDWI
def ndwi(green, nir):
    """
    Normalized Difference Water Index
    """

    green = green.astype(np.float32)
    nir = nir.astype(np.float32)

    index = safe_divide(
        green - nir,
        green + nir
    )

    return clip_index(index)

# NDMI
def ndmi(nir, swir):
    """
    Normalized Difference Moisture Index
    """

    nir = nir.astype(np.float32)
    swir = swir.astype(np.float32)

    index = safe_divide(
        nir - swir,
        nir + swir
    )

    return clip_index(index)

# ======================================================
# Statistics
# ======================================================

def calculate_statistics(index):
    """
    Calculate statistics of a vegetation index.
    """

    valid = index[~np.isnan(index)]

    return {
        "Minimum": float(valid.min()),
        "Maximum": float(valid.max()),
        "Mean": float(valid.mean()),
        "Median": float(np.median(valid)),
        "Standard Deviation": float(valid.std())
    }


# ======================================================
# NDVI Classification
# ======================================================

def classify_ndvi(index):
    """
    NDVI Classification

    0 : Water / Clouds
    1 : Bare Soil
    2 : Sparse Vegetation
    3 : Moderate Vegetation
    4 : Dense Vegetation
    """

    classified = np.zeros_like(index, dtype=np.uint8)

    classified[(index >= 0.0) & (index < 0.2)] = 1
    classified[(index >= 0.2) & (index < 0.4)] = 2
    classified[(index >= 0.4) & (index < 0.6)] = 3
    classified[(index >= 0.6)] = 4

    return classified


# ======================================================
# Area Statistics
# ======================================================

def calculate_class_area(classified, class_names):
    """
    Calculate pixel count and percentage
    for classified vegetation map.
    """

    pixel_counts = np.bincount(
        classified.ravel(),
        minlength=len(class_names)
    )

    percentages = (
        pixel_counts / pixel_counts.sum()
    ) * 100

    summary = pd.DataFrame({

        "Class": class_names,

        "Pixels": pixel_counts,

        "Percentage (%)": percentages.round(2)

    })

    return summary
