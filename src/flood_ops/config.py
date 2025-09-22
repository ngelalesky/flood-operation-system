"""Configuration models and loader for the Flood Operations System.

The default configuration is intentionally minimal. It can be extended as the
system grows. Supports loading from a YAML or JSON file path when needed.
"""

from __future__ import annotations

import json
import os
from dataclasses import dataclass, field
from typing import Any, Dict


try:
    import yaml  # type: ignore
except Exception:  # pragma: no cover - optional dependency
    yaml = None  # type: ignore


@dataclass
class DataIngestConfig:
    source_kind: str = "file"  # e.g., file, kafka, http
    source_uri: str = "data/source.csv"
    polling_interval_seconds: float = 5.0


@dataclass
class AlertingConfig:
    enabled: bool = True
    channel: str = "console"  # e.g., console, email, slack, webhook


@dataclass
class AppConfig:
    environment: str = "dev"
    data_ingest: DataIngestConfig = field(default_factory=DataIngestConfig)
    alerting: AlertingConfig = field(default_factory=AlertingConfig)


def _load_text(path: str) -> str:
    with open(path, "r", encoding="utf-8") as f:
        return f.read()


def load_config(path: str) -> AppConfig:
    """Load configuration from a YAML or JSON file path.

    Falls back to environment variable overrides if present.
    """
    text = _load_text(path)

    data: Dict[str, Any]
    if path.lower().endswith((".yml", ".yaml")):
        if yaml is None:
            raise RuntimeError("PyYAML is not installed. Cannot read YAML config.")
        data = yaml.safe_load(text) or {}
    else:
        data = json.loads(text or "{}")

    config = AppConfig(
        environment=data.get("environment", os.getenv("FLOOD_OPS_ENV", "dev")),
        data_ingest=DataIngestConfig(**(data.get("data_ingest", {}) or {})),
        alerting=AlertingConfig(**(data.get("alerting", {}) or {})),
    )
    return config

