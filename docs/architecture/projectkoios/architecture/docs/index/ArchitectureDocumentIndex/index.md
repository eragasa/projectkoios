<!-- Generated from specs/json/architecture/projectkoios/architecture/docs/index/ArchitectureDocumentIndex/index.json. -->

# Class ArchitectureDocumentIndex

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/architecture/docs/index/ArchitectureDocumentIndex/index.json`](../../../../../../../specs/json/architecture/projectkoios/architecture/docs/index/ArchitectureDocumentIndex/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/architecture/docs/index/ArchitectureDocumentIndex/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.architecture.docs.index.architecture-document-index`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `1914519b21ccdbecadf312d3b2fb836a79b7b8a1ec963b8a4607ed47ee267fca`

## Current contract

`ArchitectureDocumentIndex` is a frozen `BaseDocument[ArchitectureDocumentSection]` and shared typed record representing one complete Architecture source. It retains the exact schema, Architecture identity/version, status, title, and nonempty specialized sections.

The family-specific `architecture_id` supplies the inherited document identity. Author and bibliography are absent as direct optional components. Shared typed-record methods own canonical reconstruction; exact authoritative source bytes remain in `ValidatedArchitectureDocument`.

## Rendering

`to_md()` and `to_tex()` render complete semantic documents. The external renderer adds source links, commands, exact source-byte hashes, containment, checking, and writing without moving those contextual responsibilities into the document model.

## Evidence

- `python/test/projectkoios/architecture/docs/test__ArchitectureDocumentIndex.py` covers BaseDocument inheritance, exact mapping/JSON reconstruction, optional-component absence, and Markdown/LaTeX semantics.
- Architecture validator and renderer tests cover exact source evidence and byte-current generated outputs.

## Navigation

- [Module](../index.md)
- [Package](../../index.md)

## Source mapping

- `python/src/projectkoios/architecture/docs/index.py`
