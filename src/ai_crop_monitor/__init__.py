"""
AI Crop Monitor
================

AI-powered crop monitoring platform using Sentinel-2 satellite imagery.

Modules
-------
preprocessing : Sentinel-2 band reading, resampling, RGB composites
features      : Vegetation indices (NDVI, EVI, SAVI, GNDVI, NDWI, NDMI)
utils         : File utilities, logging, raster I/O
config        : Project-wide constants (bands, CRS, ML params)
paths         : Centralised path management
"""

__version__ = "0.1.0"
