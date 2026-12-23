<!-- Generated from specs/json/architecture/projectkoios/docs/renderers/markdown/MarkdownDocumentRenderer/index.json. -->

# Class MarkdownDocumentRenderer

> **GENERATED MARKDOWN.**
> [`specs/json/architecture/projectkoios/docs/renderers/markdown/MarkdownDocumentRenderer/index.json`](../../../../../../../specs/json/architecture/projectkoios/docs/renderers/markdown/MarkdownDocumentRenderer/index.json) is authoritative.
> Render this file with `python3.14 -m tools.render_documents --family Architecture --source specs/json/architecture/projectkoios/docs/renderers/markdown/MarkdownDocumentRenderer/index.json --write`; do not edit it independently.

- Architecture ID: `projectkoios.architecture.docs.renderers.markdown.markdown-document-renderer`
- Architecture version: `0.2.0`
- Status: **Draft**
- Source SHA-256: `371e3671d270de8cbf5cfef689a4807647fe0160562111337c469b5568e81fee`

## Current contract

MarkdownDocumentRenderer returns deterministic portable Markdown from SemanticDocument v1 or SemanticDocumentV2. It supports version-matched recursive sections and proofs, prose, citations, v1 opaque math, lists, tables, code, diagrams, canonical Task records, and stable bibliography footnotes. V2 TaggedDisplayMath is emitted as one projectkoios-display-math fence whose payload is the complete unmodified TaggedDisplayMath.to_json() UTF-8 text, including its trailing newline. It does not mutate or reinterpret the document, introduce a second codec, claim generic Markdown visual rendering, or own publication.

## Evidence

- `python/test/projectkoios/docs/renderers/test__document_renderers.py`

## Navigation

- [Module](../index.md)
- [Renderer package](../../index.md)

## Source mapping

- `python/src/projectkoios/docs/renderers/markdown.py`
