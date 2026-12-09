<!-- Generated from specs/json/architecture/projectkoios/docs/renderers/latex/index.json. -->

# Module projectkoios.docs.renderers.latex

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/renderers/latex/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/renderers/latex/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/renderers/latex/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.renderers.latex`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `33281409dc5fd19e82dbdf2440cc2869f46fc4726f4703c647dfdf4bfd45fc75`

## Current responsibility

The module derives deterministic standalone LaTeX from SemanticDocument, escaping prose while retaining explicitly LaTeX-notated math as opaque expressions. It emits a plain thebibliography environment and does not implement BibLaTeX or PDF compilation.

## Navigation

- [`LatexDocumentRenderer`](LatexDocumentRenderer/index.md)
- [Renderer package](../index.md)

## Source mapping

- `python/src/projectkoios/docs/renderers/latex.py`
