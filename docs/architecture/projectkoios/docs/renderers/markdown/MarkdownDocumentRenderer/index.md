<!-- Generated from specs/json/architecture/projectkoios/docs/renderers/markdown/MarkdownDocumentRenderer/index.json. -->

# Class MarkdownDocumentRenderer

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/renderers/markdown/MarkdownDocumentRenderer/index.json`](../../../../../../../specs/json/architecture/projectkoios/docs/renderers/markdown/MarkdownDocumentRenderer/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/renderers/markdown/MarkdownDocumentRenderer/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.renderers.markdown.markdown-document-renderer`
- Architecture version: `0.1.0`
- Status: **Draft**
- Source SHA-256: `af9e0fcf03fc51ce8972015178d631fc9e4cd3323ab689391c96609bea62a800`

## Current contract

MarkdownDocumentRenderer returns deterministic portable Markdown from SemanticDocument. It supports recursive sections, prose, citations, opaque math, proofs, lists, tables, code, diagrams, canonical Task records, and stable bibliography footnotes. It does not mutate the document or own publication.

## Evidence

- `python/test/projectkoios/docs/renderers/test__document_renderers.py`

## Navigation

- [Module](../index.md)
- [Renderer package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/renderers/markdown.py`
