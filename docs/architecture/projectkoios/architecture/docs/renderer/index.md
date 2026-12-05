<!-- Generated from specs/json/architecture/projectkoios/architecture/docs/renderer/index.json. -->

# Module projectkoios.architecture.docs.renderer

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/architecture/docs/renderer/index.json`](../../../../../../specs/json/architecture/projectkoios/architecture/docs/renderer/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/architecture/docs/renderer/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.architecture.docs.renderer`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `3d89f84080051fa31396fd6dc1097e226842231698429528fce5082510924612`

## Current responsibility

The module owns deterministic rendering of one validated semantic Architecture document to its configuration-derived Markdown mirror, narrow output containment beneath `docs/architecture`, exact writes, and regular non-symlinked byte-current checks.

## Public symbols

| Public symbol | Responsibility |
| --- | --- |
| `ArchitectureDocumentRenderer` | Add provenance and exact-source metadata to document-owned semantic Markdown, then check or write the contained output. |

## Navigation

- [`ArchitectureDocumentRenderer`](ArchitectureDocumentRenderer/index.md)
- [Parent package](../index.md)

## Source mapping

- `src/python/projectkoios/architecture/docs/renderer.py`
