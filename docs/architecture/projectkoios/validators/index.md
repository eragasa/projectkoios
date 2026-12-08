<!-- Generated from specs/json/architecture/projectkoios/validators/index.json. -->

# Subpackage projectkoios.validators

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/validators/index.json`](../../../../specs/json/architecture/projectkoios/validators/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/validators/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.validators`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `4e69cef47b92861bf2135f92ea9da49f23ba3494ff566e7c61a833cd74573da0`

## Current responsibility

The subpackage owns explicit deterministic repository checks whose inputs and diagnostics are immutable DataObjects. It performs no ambient repository discovery or mutation. The initial tests subtree validates caller-supplied Python test paths against filename and sole owner-class conventions.

## Navigation

- [Python test validators](tests/index.md)
- [Parent package](../index.md)

## Source and evidence mapping

- `src/python/projectkoios/validators/`
- `tests/projectkoios/validators/`
