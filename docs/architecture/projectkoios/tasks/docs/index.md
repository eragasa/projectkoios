<!-- Generated from specs/json/architecture/projectkoios/tasks/docs/index.json. -->

# Subpackage projectkoios.tasks.docs

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/docs/index.json`](../../../../../specs/json/architecture/projectkoios/tasks/docs/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/docs/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.docs`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `9745b06ec6eefecf6718d3e5568953a6fefdadd209bec1138b809d8ccfdd6dd5`

## Current responsibility

The subpackage owns inherited semantic Tasks documents, immutable task-specific records, correlated identity and graph validation, exact requirements-source evidence, and deterministic one-way Markdown rendering. It does not schedule, dispatch, execute, track progress, or authorize task work.

The TypeScript source mirror implements only the six task records and two validation classes. Python remains the owner of universal semantic sections and Markdown or LaTeX rendering; those rendering concerns are intentionally absent from @projectkoios/tasks.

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

- `python/src/projectkoios/tasks/docs/`
- `src/typescript/projectkoios/tasks/docs/`
