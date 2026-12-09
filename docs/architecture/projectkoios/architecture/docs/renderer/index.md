<!-- Generated from specs/json/architecture/projectkoios/architecture/docs/renderer/index.json. -->

# Module projectkoios.architecture.docs.renderer

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/architecture/docs/renderer/index.json`](../../../../../../specs/json/architecture/projectkoios/architecture/docs/renderer/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/architecture/docs/renderer/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.architecture.docs.renderer`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `ab446ccfb40671201a0b34058c0df4380dd4cc54b52977b3815212fc2e61f53c`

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

- `python/src/projectkoios/architecture/docs/renderer.py`
