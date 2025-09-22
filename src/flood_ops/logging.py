"""Logging utilities for the Flood Operations System."""

from __future__ import annotations

import logging
import os
from typing import Optional


def configure_logging(level_name: Optional[str] = None) -> None:
    level_str = (level_name or os.getenv("FLOOD_OPS_LOG_LEVEL", "INFO")).upper()
    level = getattr(logging, level_str, logging.INFO)

    logging.basicConfig(
        level=level,
        format="%(asctime)s | %(levelname)s | %(name)s | %(message)s",
    )

