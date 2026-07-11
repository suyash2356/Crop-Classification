#!/usr/bin/env python3
"""
Download the BreizhCrops FRH04 dataset using the official Python package.
"""

import os
import sys

from ai_crop_monitor.config.paths import BREIZHCROPS_DIR


def main():
    try:
        import breizhcrops as bzh
    except ImportError:
        print("breizhcrops is not installed. Install it first:")
        print("    pip install breizhcrops")
        sys.exit(1)

    # Choose region and root folder
    region = "frh04"          # main dataset split used in examples
    root_dir = str(BREIZHCROPS_DIR)

    print(f"Initializing BreizhCrops dataset for region='{region}'...")
    dataset = bzh.BreizhCrops(
        region,
        root=root_dir,
        year=2017,          # default year used in the paper/package
        level="L1C",        # Sentinel-2 level; default in examples
        verbose=True
    )

    print("\nDataset initialized.")
    print(f"Root data folder: {os.path.abspath(root_dir)}")
    print(f"Number of samples: {len(dataset)}")

    # Access the first sample to force any lazy downloads
    x, y, field_id = dataset[0]
    print(f"First sample loaded: field_id={field_id}, label={y}")
    print("Time series shape (bands × time):", x.shape)

    # Show approximate folder size (Unix-like; optional)
    try:
        import subprocess
        size_output = subprocess.check_output(
            ["du", "-sh", root_dir], stderr=subprocess.STDOUT
        ).decode().strip()
        print(f"\nApproximate dataset folder size: {size_output}")
    except Exception:
        print("\nFolder size check skipped (du not available on this OS).")

if __name__ == "__main__":
    main()
