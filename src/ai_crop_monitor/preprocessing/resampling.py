import rasterio
from rasterio.enums import Resampling


def resample_band(source_path, target_shape):
    """
    Resample a raster to match the target shape.
    """

    with rasterio.open(source_path) as src:

        data = src.read(
            1,
            out_shape=target_shape,
            resampling=Resampling.bilinear
        )

    return data
