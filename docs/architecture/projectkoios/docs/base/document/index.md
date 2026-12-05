<!-- Generated from specs/json/architecture/projectkoios/docs/base/document/index.json. -->

# Module projectkoios.docs.base.document

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/base/document/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/base/document/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/base/document/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.base.document`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `5ba430c041698d7568d518b95ebf1e638f64f5c75528b52010fbcd791049657c`

## Current responsibility

The module defines `BaseDocument[SectionT: DocumentSection]`, the specialization-only boundary for complete semantic documents. It retains direct document identity, title, optional author, an immutable tuple of family-specialized sections, an optional bibliography, shared final typed-record JSON reconstruction, and Markdown and LaTeX rendering obligations.

## Navigation

- [`BaseDocument`](BaseDocument/index.md)
- [Parent package](../index.md)

## Source mapping

- `src/python/projectkoios/docs/base/document.py`
