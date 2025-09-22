Flood Operations System
=======================

A modular, scalable foundation for real-time flood operations: ingesting hydro-meteorological data streams, running processing/threshold logic, and emitting alerts for operations teams and systems.

Project description
-------------------

Flood Operations System (FOS) is an open, extensible platform for building and operating real-time flood monitoring and response pipelines. It connects to diverse data sources (rainfall, river gauges, radar, forecasts), applies configurable processing and decision logic (e.g., thresholds, rate-of-change, simple hydrologic transforms), and routes actionable alerts to human operators and downstream systems.

Problem it solves
-----------------

- Fragmented data: Telemetry arrives from different systems, formats, and cadences.
- Slow response: Manual monitoring introduces delay between threshold exceedance and action.
- Inconsistent logic: Thresholds and escalation paths are often hard-coded per site.
- Auditability: It’s difficult to reproduce “what did we know and when” during events.

FOS provides a unified, testable, and automatable backbone so teams can respond faster with consistent policy and clear traceability.

Solution approach and method
---------------------------

- Event-driven streaming: Treat each observation/update as an event through an ingest → process → alert pipeline.
- Config-first policy: Encode thresholds, sites, channels, and escalation rules in config instead of code.
- Modular adapters: Pluggable ingest (file, HTTP, Kafka), processors (transform/aggregate), and outputs (console, email, Slack, webhooks).
- Observability by default: Structured logs, counters, and simple pipeline stats for operations visibility.
- Incremental complexity: Start with thresholds and rate-of-change checks; evolve toward hydrologic models and geospatial joins as needed.

High-level architecture
-----------------------

1. Ingest: Read observations from configured sources at a polling or streaming cadence.
2. Process: Apply transforms, QA/QC, windowed stats, and policy checks (thresholds/heuristics/models).
3. Decide: Determine alert severity, deduplicate, add context (site metadata, recent history).
4. Alert: Send to configured channels (console/email/Slack/webhook), with rate limits and aggregation.
5. Observe: Emit logs/metrics and persist summaries for audit and after-action review.

Data flow (baseline)
--------------------

- Input: time-stamped observations (e.g., rainfall mm, stage m, discharge m³/s) plus site metadata.
- Transform: validation, unit normalization, rolling aggregates (e.g., 15-min rain), trend detection.
- Decision: compare against configured thresholds and rules; compute severity and recommended actions.
- Output: alerts with context and links to dashboards or SOPs.

Non-functional goals
--------------------

- Reliability: predictable behavior and clear failure modes; conservative defaults.
- Extensibility: add new adapters and policies without changing core.
- Testability: deterministic unit tests for policy rules and transforms.
- Operability: human-friendly logs, simple CLI, CI checks.

Current status (MVP skeleton)
-----------------------------

- CLI and configuration wiring with a placeholder realtime pipeline.
- Ready to add concrete ingest/process/alert modules as the next step.

What this repository provides
-----------------------------

- A `src`-based Python package with a simple CLI (`flood-ops`)
- Clear modular boundaries to grow into: config, logging, pipelines
- Dev tooling: ruff, black, mypy, pytest, pre-commit
- CI (GitHub Actions) for lint, type-check, and tests
- Docs scaffold (MkDocs Material)

Use cases
---------

- Prototyping a real-time flood monitoring pipeline end-to-end
- Integrating new data sources (file, HTTP, message bus) and processors
- Emitting alerts to multiple channels (console, email, Slack, webhook)
- Packaging and deploying a repeatable operations tool

Example workflow
----------------

1. Configure sites, thresholds, and channels in a YAML/JSON config.
2. Run `flood-ops realtime` to start polling or streaming data.
3. As observations arrive, the pipeline computes aggregates and evaluates rules.
4. Alerts are emitted with severity and context to the selected channels.
5. Logs and simple stats are available for operations monitoring.

Installation
------------

```
python -m venv .venv && source .venv/bin/activate
pip install -e .[dev]
```

Optional YAML config support:

```
pip install -e .[yaml]
```

Configuration
-------------

The CLI accepts an optional JSON/YAML config via `--config`. Example:

```
environment: dev
data_ingest:
  source_kind: file
  source_uri: data/source.csv
  polling_interval_seconds: 5.0
alerting:
  enabled: true
  channel: console
```

CLI usage
---------

```
python -m flood_ops --help
flood-ops --help
flood-ops version
flood-ops realtime --log-level DEBUG
flood-ops realtime --config config.yml
```

Development
-----------

- Run linters/formatters:

```
ruff check . && ruff format . && black .
```

- Type check:

```
mypy src
```

- Tests:

```
pytest -q
```

- Install pre-commit hooks (recommended):

```
pre-commit install
```

Docs
----

Build and preview docs locally (optional):

```
pip install -e .[dev]
mkdocs serve
```

Project structure
-----------------

```
.
├── src/flood_ops/            # package code
│   ├── __main__.py           # CLI entrypoint
│   ├── __init__.py           # version and exports
│   ├── config.py             # config models and loader
│   ├── logging.py            # logging setup
│   └── pipelines/
│       └── realtime.py       # realtime pipeline skeleton
├── tests/                    # unit tests
├── notebooks/                # research notebooks
├── docs/                     # MkDocs docs
├── .github/workflows/ci.yml  # CI pipeline
├── pyproject.toml            # packaging + tooling config
└── README.md
```

Roadmap
-------

- Add `ingest` adapters (HTTP, Kafka), `processors`, `alerts`, and `storage`
- Implement sample data flows and alert policies
- Containerize and provide deployment examples

Contributing
------------

Please see `CONTRIBUTING.md`. By participating, you agree to the `CODE_OF_CONDUCT.md`.

License
-------

MIT

