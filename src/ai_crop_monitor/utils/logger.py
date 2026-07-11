"""
Project-wide logger.

Usage
-----
    from ai_crop_monitor.utils.logger import logger

    logger.info("Reading Sentinel image...")
    logger.warning("Cloud cover is high.")
    logger.error("Band not found.")
"""

import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger("ai_crop_monitor")
