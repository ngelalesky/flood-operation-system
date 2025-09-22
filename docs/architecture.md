Architecture
============

Modules
-------

- `config`: central configuration models and loader
- `logging`: logging configuration utilities
- `pipelines.realtime`: entry point for realtime processing

Planned modules
---------------

- `ingest`: adapters for sources (file, http, kafka, etc.)
- `processors`: transforms (hydrology models, thresholds, geospatial ops)
- `alerts`: sinks (console, email, Slack, webhooks)
- `storage`: persistence (local fs, s3, db)

