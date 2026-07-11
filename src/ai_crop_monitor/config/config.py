"""
Project Configuration File

All project-wide constants live here.
"""

# Coordinate Reference System (Nashik, Maharashtra)
CRS = "EPSG:32643"

# Sentinel-2 RGB Bands
RED_BAND = "B04"
GREEN_BAND = "B03"
BLUE_BAND = "B02"

# Near Infrared
NIR_BAND = "B08"

# Short Wave Infrared
SWIR1_BAND = "B11"
SWIR2_BAND = "B12"

# Vegetation Indices
VEGETATION_INDICES = [
    "NDVI",
    "EVI",
    "SAVI",
    "NDWI",
    "GNDVI",
    "NDMI"
]

# Machine Learning
RANDOM_STATE = 42
TEST_SIZE = 0.2

# Visualization
FIG_SIZE = (10, 10)
DPI = 150

# NoData Value
NODATA = 0
