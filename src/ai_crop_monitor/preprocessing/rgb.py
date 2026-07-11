"""
RGB Composite Utilities
"""

import numpy as np
import matplotlib.pyplot as plt
from ai_crop_monitor.preprocessing.image_processing import contrast_stretch

def normalize_band(band):
    """
    Normalize band between 0 and 1.
    """

    band = band.astype(np.float32)

    band = (band - band.min()) / (band.max() - band.min())

    return band


def create_rgb(red, green, blue):
    """
    Create RGB composite.
    """

    red = normalize_band(red)
    green = normalize_band(green)
    blue = normalize_band(blue)

    rgb = np.dstack((red, green, blue))

    return rgb


def show_rgb(
    rgb,
    title="True Color Composite",
    figsize=(10, 10)
):
    """
    Display RGB image.
    """

    plt.figure(figsize=figsize)

    plt.imshow(rgb)

    plt.title(title)

    plt.axis("off")

    plt.tight_layout()

    plt.show()

def create_enhanced_rgb(red, green, blue):
    """
    Create contrast-enhanced RGB composite.
    """

    red = contrast_stretch(red)
    green = contrast_stretch(green)
    blue = contrast_stretch(blue)

    rgb = np.dstack((red, green, blue))

    return rgb


def create_false_color(nir, red, green):
    """
    Create False Color Composite (FCC).

    Channel Mapping:
    R = NIR
    G = Red
    B = Green
    """

    nir = contrast_stretch(nir)
    red = contrast_stretch(red)
    green = contrast_stretch(green)

    fcc = np.dstack((nir, red, green))

    return fcc
