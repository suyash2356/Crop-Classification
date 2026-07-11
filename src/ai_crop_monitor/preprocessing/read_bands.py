"""
Read Sentinel-2 bands using Rasterio.

Author : Suyash
Project : AI Crop Monitoring
"""

from pathlib import Path
import rasterio

from ai_crop_monitor.config.paths import SENTINEL_DIR


def get_safe_folder():
    """
    Returns the first Sentinel-2 SAFE folder.
    """

    safe_folders = list(SENTINEL_DIR.glob("*.SAFE"))

    if not safe_folders:
        raise FileNotFoundError(
            f"No Sentinel SAFE folder found inside:\n{SENTINEL_DIR}"
        )

    return safe_folders[0]


def get_granule_path():
    """
    Returns GRANULE folder path.
    """

    safe_folder = get_safe_folder()

    granules = list((safe_folder / "GRANULE").iterdir())

    if not granules:
        raise FileNotFoundError("No GRANULE folder found.")

    return granules[0]


def get_band_path(band_name, resolution="10m"):
    """
    Returns full path of requested Sentinel band.

    Example
    -------
    get_band_path("B04")
    """

    granule = get_granule_path()

    image_folder = granule / "IMG_DATA" / f"R{resolution}"

    band_files = list(image_folder.glob(f"*{band_name}*.jp2"))

    if not band_files:
        raise FileNotFoundError(
            f"{band_name} not found inside {image_folder}"
        )

    return band_files[0]


def read_band(band_name, resolution="10m"):
    """
    Read Sentinel band.

    Parameters
    ----------
    band_name : str

    Example:
        B02
        B03
        B04
        B08
        B11

    Returns
    -------
    image
    metadata
    """

    band_path = get_band_path(band_name, resolution)

    with rasterio.open(band_path) as src:

        image = src.read(1)

        metadata = {
            "shape": image.shape,
            "dtype": image.dtype,
            "crs": src.crs,
            "bounds": src.bounds,
            "resolution": src.res,
            "transform": src.transform,
            "count": src.count,
            "driver": src.driver,
            "profile": src.profile
        }

    return image, metadata
