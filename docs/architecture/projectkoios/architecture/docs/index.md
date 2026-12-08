<!-- Generated from specs/json/architecture/projectkoios/architecture/docs/index.json. -->

# Subpackage projectkoios.architecture.docs

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/architecture/docs/index.json`](../../../../../specs/json/architecture/projectkoios/architecture/docs/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/architecture/docs/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.architecture.docs`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `964a05f9634462592787a992a3daf5c4d6dacc8798603399931c09399602965d`

## Current responsibility

The subpackage reconstructs authoritative Architecture JSON as typed `BaseDocument` specializations, correlates those semantic documents with exact authoritative source bytes and configuration-derived routing, and produces deterministic generated Markdown with containment, checking, and writing.

## Dependency flow

```mermaid
flowchart TD
    SRC[Architecture JSON] --> JV[JsonDocumentValidator]
    JV --> AD[ArchitectureDocumentIndex]
    AD --> AS[ArchitectureDocumentSection]
    AS --> DS[DocumentSection components]
    AD --> V[ValidatedArchitectureDocument]
    V --> R[ArchitectureDocumentRenderer]
    R --> OUT[Generated Markdown]
    V --> BYTES[Exact authoritative source bytes]
```

## Public symbols

| Module | Public symbol | Responsibility |
| --- | --- | --- |
| `index.py` | `ArchitectureDocumentSection`, `ArchitectureDocumentIndex` | Specialize universal section/document boundaries and reconstruct exact Architecture mappings. |
| `validator.py` | `ValidatedArchitectureDocument`, `ArchitectureDocumentValidator` | Correlate semantic reconstruction, strict schema validation, exact source evidence, and configured rendering context. |
| `renderer.py` | `ArchitectureDocumentRenderer` | Add provenance to semantic Markdown and own output containment, byte-current checks, and exact writes. |

## Navigation

- [Architecture semantic documents](index/index.md)
- [Architecture validation](validator/index.md)
- [Architecture rendering](renderer/index.md)
- [Parent package](../index.md)

## Source mapping

- `python/src/projectkoios/architecture/docs/__init__.py`
- `python/src/projectkoios/architecture/docs/index.py`
- `python/src/projectkoios/architecture/docs/validator.py`
- `python/src/projectkoios/architecture/docs/renderer.py`
