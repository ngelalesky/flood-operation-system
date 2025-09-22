"""Real-time processing pipeline skeleton.

This module wires together ingestion, processing, and alerting. The initial
implementation is a no-op pipeline to establish structure for future work.
"""

from __future__ import annotations

import logging
from dataclasses import dataclass

from ..config import AppConfig


logger = logging.getLogger(__name__)


@dataclass
class PipelineStats:
    processed_messages: int = 0


def run_realtime_pipeline(config: AppConfig) -> PipelineStats:
    logger.info("Starting real-time pipeline", extra={"env": config.environment})

    # TODO: wire ingestion -> processing -> alerting
    stats = PipelineStats(processed_messages=0)

    logger.info("Pipeline finished", extra={"processed": stats.processed_messages})
    return stats

