<!-- Generated from specs/json/architecture/projectkoios/architecture/docs/index/ArchitectureDocumentSection/index.json. -->

# Class ArchitectureDocumentSection

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/architecture/docs/index/ArchitectureDocumentSection/index.json`](../../../../../../../specs/json/architecture/projectkoios/architecture/docs/index/ArchitectureDocumentSection/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/architecture/docs/index/ArchitectureDocumentSection/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.architecture.docs.index.architecture-document-section`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `6ad88ebc768ad09e88ee6f34fb234e6f4141039d3c55d4ad9ecd3c81b5cbf928`

## Current contract

`ArchitectureDocumentSection` inherits `DocumentSection` and restricts content to the Architecture schema's paragraph, bullet list, numbered list, table, code, Mermaid diagram, and recursive Architecture section vocabulary. It delegates the shared exact Architecture/Policy block mapping to `StructuredDocumentSectionCodec` without inventing fields or another base class.

## Rendering

Inherited `to_md()` and `to_tex()` operations preserve semantic order. Architecture Markdown is used by generated documentation; LaTeX is an available universal semantic output and does not alter configured output routing.

## Evidence

- `python/test/projectkoios/architecture/docs/test__ArchitectureDocumentIndex.py` covers inheritance, every Architecture block type, recursive sections, exact mapping round trips, and Markdown/LaTeX availability.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/architecture/docs/index.py`
