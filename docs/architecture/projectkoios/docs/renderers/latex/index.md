<!-- Generated from specs/json/architecture/projectkoios/docs/renderers/latex/index.json. -->

# Module projectkoios.docs.renderers.latex

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/renderers/latex/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/renderers/latex/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/renderers/latex/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.renderers.latex`
- Architecture version: `0.2.0`
- Status: **Draft**
- Source SHA-256: `262168153e751cdff29d98a91536c416a501fa8a5f4c257114e97fdaa9ef4070`

## Current responsibility

The module derives deterministic standalone LaTeX from SemanticDocument v1 or SemanticDocumentV2, escaping prose while retaining explicitly LaTeX-notated math as opaque expressions. V1 DisplayMath output remains exact. V2 TaggedDisplayMath maps only to starred equation*, align*, or gather* environments and emits explicit tag and optional label commands solely from tagged rows, so suppressed rows never acquire automatic numbering. The module emits a plain thebibliography environment and does not implement BibLaTeX or PDF compilation.

## Navigation

- [`LatexDocumentRenderer`](LatexDocumentRenderer/index.md)
- [Renderer package](../index.md)

## Source mapping

- `python/src/projectkoios/docs/renderers/latex.py`
