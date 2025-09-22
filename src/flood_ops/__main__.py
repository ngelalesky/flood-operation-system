"""Command-line interface for the Flood Operations System.

Run as:
    python -m flood_ops --help
"""

from __future__ import annotations

import argparse
import sys

from . import __version__
from .config import AppConfig, load_config
from .logging import configure_logging
from .pipelines.realtime import run_realtime_pipeline


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        prog="flood-ops",
        description="Flood Operations System CLI",
    )
    parser.add_argument(
        "--config",
        type=str,
        default=None,
        help="Path to a YAML/JSON config file (optional)",
    )
    parser.add_argument(
        "--log-level",
        type=str,
        default="INFO",
        help="Logging level: DEBUG, INFO, WARNING, ERROR, CRITICAL",
    )

    subparsers = parser.add_subparsers(dest="command")

    subparsers.add_parser("version", help="Show version and exit")

    realtime = subparsers.add_parser(
        "realtime", help="Run the real-time processing pipeline"
    )
    realtime.add_argument(
        "--dry-run", action="store_true", help="Initialize and exit without running"
    )

    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    try:
        args = parser.parse_args(argv)
    except SystemExit as exc:  # --help exits; convert to return code for programmatic use
        return int(exc.code)

    configure_logging(level_name=args.log_level)

    if args.command == "version":
        print(__version__)
        return 0

    # Load configuration (optional path)
    app_config: AppConfig = load_config(args.config) if args.config else AppConfig()

    if args.command == "realtime":
        if args.dry_run:
            return 0
        run_realtime_pipeline(app_config)
        return 0

    parser.print_help()
    return 0


if __name__ == "__main__":  # pragma: no cover
    raise SystemExit(main(sys.argv[1:]))

