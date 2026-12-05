<!-- Generated from specs/json/architecture/projectkoios/tasks/docs/renderer/index.json. -->

# Module projectkoios.tasks.docs.renderer

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/tasks/docs/renderer/index.json`](../../../../../../specs/json/architecture/projectkoios/tasks/docs/renderer/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/tasks/docs/renderer/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.tasks.docs.renderer`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `b8d2fce38a2c92eef64828cb5636870beb29754922acc599e7c23765710b554c`

## Current responsibility

The module adds exact-source provenance to one validated semantic Tasks document, enforces output containment beneath `docs/tasks`, and owns exact writes and byte-current checks. Task and graph Markdown semantics remain document-owned.

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| `TasksDocumentRenderer` | Add provenance to semantic Markdown, then write or check the configured Tasks mirror. |

## Navigation

- [`TasksDocumentRenderer`](TasksDocumentRenderer/index.md)
- [Parent package](../index.md)

## Source mapping

- `src/python/projectkoios/tasks/docs/renderer.py`
