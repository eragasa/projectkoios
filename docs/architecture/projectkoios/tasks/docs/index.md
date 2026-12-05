<!-- Generated from specs/json/architecture/projectkoios/tasks/docs/index.json. -->

# Subpackage projectkoios.tasks.docs

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/docs/index.json`](../../../../../specs/json/architecture/projectkoios/tasks/docs/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/docs/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.docs`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `e4d613539c35d7cabc7f262295777f5e0f08bd06b007d25d778ae0639f821fc3`

## Current responsibility

The subpackage owns inherited semantic Tasks documents, immutable task-specific records, correlated identity and graph validation, exact requirements-source evidence, and deterministic one-way Markdown rendering. It does not schedule, dispatch, execute, track progress, or authorize task work.

## Module map

| Module | Responsibility |
| --- | --- |
| `index` | Task-specific records and graph invariants plus `BaseDocument` and `DocumentSection` specializations. |
| `validator` | Configured schema, semantic graph, and exact source-evidence validation. |
| `renderer` | Exact-source provenance, output containment, checks, and writes around document-owned Markdown. |

## Navigation

- [Tasks semantic documents](index/index.md)
- [Tasks validation](validator/index.md)
- [Tasks rendering](renderer/index.md)
- [Parent package](../index.md)

## Source mapping

- `src/python/projectkoios/tasks/docs/`
