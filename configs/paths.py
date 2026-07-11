from pathlib import Path

# Project Root
ROOT_DIR = Path(__file__).resolve().parent.parent

# Data
DATA_DIR = ROOT_DIR / "data"
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"

# Sentinel Data
SENTINEL_DIR = RAW_DATA_DIR / "sentinel"

# Ground Truth
GROUND_TRUTH_DIR = RAW_DATA_DIR / "ground_truth"

# Weather Data
WEATHER_DIR = RAW_DATA_DIR / "weather"

# Outputs
OUTPUT_DIR = ROOT_DIR / "outputs"

# Models
MODEL_DIR = ROOT_DIR / "models"

# Documents
DOCS_DIR = ROOT_DIR / "docs"

# Notebooks
NOTEBOOK_DIR = ROOT_DIR / "notebooks"