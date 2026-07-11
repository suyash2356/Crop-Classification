"""
Centralised Path Management

All project paths are resolved relative to the project root.
The project root is detected by walking up from this file's location
to find the directory containing ``pyproject.toml``.
"""

from pathlib import Path


def _find_project_root() -> Path:
    """Walk upward from this file to find the project root (contains pyproject.toml)."""
    current = Path(__file__).resolve().parent
    while current != current.parent:
        if (current / "pyproject.toml").exists():
            return current
        current = current.parent
    raise RuntimeError(
        "Could not locate project root (no pyproject.toml found in parent directories)."
    )


# Project Root
ROOT_DIR = _find_project_root()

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

# BreizhCrops Dataset
BREIZHCROPS_DIR = DATA_DIR / "breizhcrops"

# Outputs
OUTPUT_DIR = ROOT_DIR / "outputs"
IMAGES_DIR = OUTPUT_DIR / "images"
INDICES_DIR = OUTPUT_DIR / "indices"
MAPS_DIR = OUTPUT_DIR / "maps"
REPORTS_DIR = OUTPUT_DIR / "reports"
MODELS_DIR = OUTPUT_DIR / "models"

# Documents
DOCS_DIR = ROOT_DIR / "docs"

# Notebooks
NOTEBOOK_DIR = ROOT_DIR / "notebooks"

# Configs (for future YAML/JSON configs)
CONFIGS_DIR = ROOT_DIR / "configs"
