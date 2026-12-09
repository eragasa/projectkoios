<!-- Generated from specs/json/architecture/projectkoios/docs/latex/index.json. -->

# Deprecated subpackage projectkoios.docs.latex

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/latex/index.json`](../../../../../specs/json/architecture/projectkoios/docs/latex/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/latex/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.latex`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `7774f21ef3c70044a65bc66f3586a2184d6c08818f9ada63b528bc0029468835`

## Current responsibility

The subpackage retains legacy LaTeX section, equation, and inline-text helpers for compatibility. New semantic-document rendering uses projectkoios.docs.renderers.latex.LatexDocumentRenderer; legacy classes expose deprecation metadata and are not removed by this migration.

## Navigation

- [Canonical LaTeX renderer](../renderers/latex/index.md)
- [Legacy LaTeX sections](section/index.md)
- [Legacy LaTeX equations](equation_rendering_model/index.md)
- [Parent package](../index.md)

## Source mapping

- `python/src/projectkoios/docs/latex/__init__.py`
- `python/src/projectkoios/docs/latex/section.py`
- `python/src/projectkoios/docs/latex/equation_rendering_model.py`
- `python/src/projectkoios/docs/latex/text.py`
