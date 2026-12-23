<!-- Generated from specs/json/architecture/projectkoios/docs/renderers/latex/LatexDocumentRenderer/index.json. -->

# Class LatexDocumentRenderer

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/renderers/latex/LatexDocumentRenderer/index.json`](../../../../../../../specs/json/architecture/projectkoios/docs/renderers/latex/LatexDocumentRenderer/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/renderers/latex/LatexDocumentRenderer/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.renderers.latex.latex-document-renderer`
- Architecture version: `0.2.0`
- Status: **Draft**
- Source SHA-256: `4b719e16160da1ef41a804649b590d290c72c3b8b811ffa0bad6c78561ed7655`

## Current contract

LatexDocumentRenderer returns deterministic standalone LaTeX from SemanticDocument v1 or SemanticDocumentV2. It supports version-matched recursive sections and proofs, escaped prose, citations, opaque LaTeX math, lists, tables, verbatim code and diagrams, canonical Task records, and a plain bibliography. V1 DisplayMath bytes remain exact. V2 tagged rows use starred equation-family environments, unchanged expression text, structural row separators, and explicit safe tag and optional label commands only for tagged rows. Unsafe identifiers, contradictory row state, and verbatim terminators fail closed.

## Evidence

- `python/test/projectkoios/docs/renderers/test__document_renderers.py`

## Navigation

- [Module](../index.md)
- [Renderer package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/renderers/latex.py`
