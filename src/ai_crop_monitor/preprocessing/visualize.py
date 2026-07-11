"""
Visualization utilities.
"""

import matplotlib.pyplot as plt


def show_band(
    image,
    title="Sentinel Band",
    cmap="gray",
    figsize=(8, 8)
):
    """
    Display a single Sentinel band.
    """

    plt.figure(figsize=figsize)

    plt.imshow(image, cmap=cmap)

    plt.title(title)

    plt.colorbar(label="Reflectance")

    plt.axis("off")

    plt.tight_layout()

    plt.show()
