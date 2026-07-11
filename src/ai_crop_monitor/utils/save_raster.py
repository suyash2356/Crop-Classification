import numpy as np
import rasterio


def save_index(output_path, image, profile):

    profile = profile.copy()

    profile.update(
        driver="GTiff",
        dtype=rasterio.float32,
        count=1,
        compress="lzw",
        nodata=np.nan
    )

    with rasterio.open(
        output_path,
        "w",
        **profile
    ) as dst:

        dst.write(
            image.astype(rasterio.float32),
            1
        )
