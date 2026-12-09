<!-- Generated from specs/json/architecture/projectkoios/docs/renderers/latex/LatexDocumentRenderer/index.json. -->

# Class LatexDocumentRenderer

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/renderers/latex/LatexDocumentRenderer/index.json`](../../../../../../../specs/json/architecture/projectkoios/docs/renderers/latex/LatexDocumentRenderer/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/renderers/latex/LatexDocumentRenderer/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.renderers.latex.latex-document-renderer`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `440ff8278f829e863aa7a0f40ec40743aed7edbe2c104054c2081c1d6c98ad3d`

## Current contract

LatexDocumentRenderer returns deterministic standalone LaTeX from SemanticDocument. It supports recursive sections, escaped prose, citations, opaque LaTeX math, proofs, lists, tables, verbatim code and diagrams, canonical Task records, and a plain bibliography. Unsafe identifiers and verbatim terminators fail closed.

## Evidence

- `python/test/projectkoios/docs/renderers/test__document_renderers.py`

## Navigation

- [Module](../index.md)
- [Renderer package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/renderers/latex.py`
