import numpy as np


def contrast_stretch(image, lower_percent=2, upper_percent=98):
    """
    Apply percentile-based contrast stretching.

    Parameters
    ----------
    image : ndarray
        Input image.

    lower_percent : int
        Lower percentile.

    upper_percent : int
        Upper percentile.

    Returns
    -------
    ndarray
        Contrast enhanced image.
    """

    low = np.percentile(image, lower_percent)
    high = np.percentile(image, upper_percent)

    image = np.clip(image, low, high)

    image = (image - low) / (high - low)

    return image
