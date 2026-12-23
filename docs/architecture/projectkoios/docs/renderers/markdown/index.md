<!-- Generated from specs/json/architecture/projectkoios/docs/renderers/markdown/index.json. -->

# Module projectkoios.docs.renderers.markdown

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/renderers/markdown/index.json`](../../../../../../specs/json/architecture/projectkoios/docs/renderers/markdown/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/renderers/markdown/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.renderers.markdown`
- Architecture version: `0.2.0`
- Status: **Draft**
- Source SHA-256: `b8999c624ed3cb7c9aa6c6ebb6c12ecc421d84bfc612ae761a8864f5fb4f1cf8`

## Current responsibility

The module derives portable deterministic Markdown, safe code fences, recursive headings, citation footnotes, bibliography definitions, opaque v1 LaTeX math delimiters, and canonical Task presentations from SemanticDocument v1 or SemanticDocumentV2 values. V2 TaggedDisplayMath uses one projectkoios-display-math fence containing its complete canonical multiline JSON bytes, including the payload trailing newline, without a Markdown-local semantic codec.

## Navigation

- [`MarkdownDocumentRenderer`](MarkdownDocumentRenderer/index.md)
- [Renderer package](../index.md)

## Source mapping

- `python/src/projectkoios/docs/renderers/markdown.py`
