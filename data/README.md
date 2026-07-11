# Data Directory

This directory contains all datasets used in the AI Crop Monitoring project.

## Structure

```
data/
├── raw/
│   ├── sentinel/      ← Sentinel-2 .SAFE folders (downloaded)
│   ├── ground_truth/  ← Ground truth shapefiles / CSVs
│   └── weather/       ← Weather station data
│
├── processed/         ← Cleaned, resampled, or feature-extracted data
│
└── breizhcrops/       ← BreizhCrops time-series classification dataset
```

## Notes

- **Raw data is gitignored** — it is too large to version control.
- To download Sentinel-2 data, use Copernicus Open Access Hub or the
  `ai_crop_monitor.scripts.download_data` module.
- Processed outputs (GeoTIFFs, CSVs) go into `processed/`.
